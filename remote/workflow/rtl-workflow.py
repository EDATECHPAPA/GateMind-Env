#!/usr/bin/env python3
"""Remote workflow state; no model runtime or automatic EDA execution."""
import argparse
import fnmatch
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path.cwd().resolve()
STATE = ROOT / '.rtl-workflow'
GENERATED_PREFIXES = ('.rtl-workflow/', 'coverage/runs/', 'sim/runs/', 'csrc/',
                      'simv.daidir/', 'simv.vdb/', 'urgReport/')
GENERATED_FILES = {'simv', '.fsm.sch.verilog.xml', 'ucli.key', 'vc_hdrs.h'}

def snapshot():
    result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], capture_output=True, check=True)
    files = {}
    for raw in result.stdout.split(b'\0'):
        if not raw:
            continue
        name = os.fsdecode(raw)
        # EDA products are outputs of a check, not source changes that should
        # invalidate the check's own fingerprint.
        if name.startswith(GENERATED_PREFIXES) or name in GENERATED_FILES:
            continue
        p = ROOT / name
        if p.is_symlink():
            files[name] = hashlib.sha256(os.fsencode(os.readlink(p))).hexdigest()
        elif p.is_file():
            h = hashlib.sha256()
            with p.open('rb') as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b''):
                    h.update(block)
            files[name] = h.hexdigest()
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    digest = hashlib.sha256(json.dumps([head, files], sort_keys=True).encode()).hexdigest()
    return {'fingerprint': digest, 'head': head, 'files': files}

def save(state, filename='state.json'):
    fd, name = tempfile.mkstemp(dir=STATE, prefix='.state-')
    try:
        with os.fdopen(fd, 'w') as stream:
            # Git paths can contain undecodable bytes represented as surrogate escapes.
            # Escaping non-ASCII keeps the UTF-8 state file writable and round-trips via json.load.
            json.dump(state, stream, ensure_ascii=True, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, STATE / filename)
    finally:
        if os.path.exists(name):
            os.unlink(name)

def load_template(path):
    data = json.loads(path.read_text())
    for key in ('started_at', 'updated_at'):
        if key in data:
            data[key] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    return data

def confined(name):
    p = (ROOT / name).resolve()
    p.relative_to(ROOT)
    if p == ROOT or p == STATE or STATE in p.parents:
        raise ValueError('Path must be a project file outside .rtl-workflow')
    return p

def fresh_compliance_report(skill):
    if not skill or skill.get('upstream_name') not in ('p2-arch-design', 'rtl-p3-uarch-design', 'rtl-p4-implement', 'rtl-p5-verify', 'rtl-p5a-functional-closure', 'rtl-p5b-silicon-validation', 'rtl-p6-design-review'):
        return None
    marker = STATE / 'compliance-state.json'
    if not marker.is_file() or marker.is_symlink():
        return None
    try:
        marker_data = json.loads(marker.read_text())
        if marker_data.get('phase') != skill.get('upstream_name'):
            return None
        marker_mtime = marker.stat().st_mtime
    except (OSError, json.JSONDecodeError):
        return None
    reports = [STATE / 'compliance-report.json', ROOT / '.rat/state/compliance-report.json', ROOT / '.rtl-agent-team/state/compliance-report.json']
    for report in reports:
        if not report.is_file() or report.is_symlink():
            continue
        try:
            if report.stat().st_mtime < marker_mtime:
                continue
            if json.loads(report.read_text()).get('summary', {}).get('verdict') == 'PASS':
                return report
        except (OSError, json.JSONDecodeError):
            continue
    return None

def recommend_next(state):
    """Recommend one workflow action from registered artifacts and task evidence."""
    task_id = state.get('active_task')
    task = state.get('tasks', {}).get(task_id) if task_id else None
    if not task:
        return {
            'action': 'create-task', 'skill': 'rtl-flow-coordination',
            'command': 'rtl-task <ID> --title "<goal>"',
            'reason': 'No active task is selected; record the goal so the workflow can choose its first phase.',
            'missing': [],
        }
    if task.get('phase', 'spec') == 'done':
        return {'action': 'complete', 'skill': '', 'command': 'rtl-finish', 'reason': 'Task is marked done; run the final completion check.', 'missing': []}

    workflow_dir = Path(__file__).resolve().parent
    registry = json.loads((workflow_dir / 'phase-registry.json').read_text())
    phases = registry.get('phases', {})
    aliases_path = workflow_dir / 'pi-skill-aliases.json'
    aliases = json.loads(aliases_path.read_text()) if aliases_path.is_file() else {}
    skill_for_phase = {
        1: 'rtl-spec-research', 2: 'rtl-architecture', 3: 'rtl-microarchitecture',
        4: 'rtl-implementation', 5: 'rtl-functional-verification',
        6: 'rtl-system-design-note', 7: 'rtl-design-space-exploration',
    }
    task_phase = task.get('phase', 'spec')
    stage = {'spec': 1, 'design': 3, 'implementation': 4, 'verification': 5, 'review': 6, 'done': 6}.get(task_phase, 1)

    def exists(pattern):
        if '**' in pattern or '*' in pattern or '?' in pattern:
            return any(path.exists() for path in ROOT.glob(pattern))
        return (ROOT / pattern).exists()

    def missing_for(number):
        record = phases.get(str(number), {})
        return [item['path'] for item in record.get('required', []) if not exists(item['path'])]

    # P6 review artifacts are written only after current verification evidence exists.
    artifact_stage = 5 if task_phase == 'review' else stage
    # Find the earliest incomplete upstream phase before checking task evidence.
    for number in range(1, artifact_stage + 1):
        missing = missing_for(number)
        if missing:
            skill = skill_for_phase[number]
            upstream = aliases.get(skill, skill)
            return {
                'action': 'complete-phase-artifacts', 'phase_number': number,
                'skill': skill, 'upstream_skill': upstream,
                'command': f'Invoke skill {skill}',
                'reason': f'Phase {number} has required artifacts missing; complete this phase before later work.',
                'missing': missing,
            }

    order = ['spec', 'design', 'implementation', 'verification', 'review', 'done']
    fresh = {entry.get('kind') for entry in state.get('evidence', [])
             if entry.get('fingerprint') == state.get('snapshot', {}).get('fingerprint')
             and entry.get('stable') and entry.get('exit_code') == 0 and entry.get('task') == task_id}
    required = task.get('required', ['simulation'])
    if task_phase in ('verification', 'review') and any(kind not in fresh for kind in required):
        missing_checks = [kind for kind in required if kind not in fresh]
        return {
            'action': 'run-required-checks', 'skill': 'rtl-eda-execution',
            'command': 'rtl-job start -- <EDA command>',
            'reason': 'Required checks are missing fresh successful evidence for the current source revision.',
            'missing': missing_checks,
        }

    if task_phase == 'review':
        missing = missing_for(6)
        if missing:
            skill = skill_for_phase[6]
            return {
                'action': 'complete-phase-artifacts', 'phase_number': 6,
                'skill': skill, 'upstream_skill': aliases.get(skill, skill),
                'command': f'Invoke skill {skill}',
                'reason': 'Phase 6 review artifacts are missing after the required checks are current.',
                'missing': missing,
            }

    next_phase = order[min(order.index(task_phase) + 1, len(order) - 1)]
    next_number = {'spec': 1, 'design': 2, 'implementation': 4, 'verification': 5, 'review': 6, 'done': 6}[next_phase]
    skill = skill_for_phase[next_number]
    upstream = aliases.get(skill, skill)
    return {
        'action': 'advance', 'phase': next_phase, 'phase_number': next_number,
        'skill': skill, 'upstream_skill': upstream,
        'command': f'Invoke skill {skill}',
        'reason': f'Current task phase is {task_phase}; the registered artifacts through that phase are present.',
        'missing': [],
    }

def append_audit_event(session, event, actor, detail, status):
    if not re.fullmatch(r'[a-f0-9-]{36}', session):
        raise ValueError('Invalid audit session ID')
    if not re.fullmatch(r'[a-z0-9_]+', event):
        raise ValueError('Invalid audit event name')
    if len(actor) > 64 or len(detail) > 256 or len(status) > 32:
        raise ValueError('Audit field exceeds its size limit')
    if any(ch in value for value in (actor, detail, status) for ch in '\x00\r'):
        raise ValueError('Audit fields must not contain NUL or carriage return characters')
    if not ((ROOT / '.rat').is_dir() or (ROOT / '.rtl-agent-team').is_dir()):
        return {'recorded': False, 'reason': 'project is not RAT initialized'}
    audit_root = STATE / 'audit'
    if audit_root.is_symlink():
        raise ValueError('Audit directory must not be a symlink')
    audit_root.mkdir(mode=0o700, exist_ok=True)
    os.chmod(audit_root, 0o700)
    session_dir = audit_root / session
    if session_dir.is_symlink():
        raise ValueError('Audit session directory must not be a symlink')
    session_dir.mkdir(mode=0o700, exist_ok=True)
    os.chmod(session_dir, 0o700)
    trace = session_dir / 'trace.jsonl'
    lock_path = session_dir / 'trace.lock'
    if trace.is_symlink() or lock_path.is_symlink():
        raise ValueError('Audit trace files must not be symlinks')
    with lock_path.open('a') as lock:
        os.chmod(lock_path, 0o600)
        fcntl.flock(lock, fcntl.LOCK_EX)
        if trace.exists():
            with trace.open('r', errors='replace') as stream:
                sequence = sum(1 for _ in stream) + 1
        else:
            sequence = 1
        payload = {'ts': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'seq': sequence, 'event': event, 'actor': actor, 'detail': detail, 'status': status}
        fd = os.open(trace, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        try:
            os.write(fd, (json.dumps(payload, ensure_ascii=True) + '\n').encode())
        finally:
            os.close(fd)
        os.chmod(trace, 0o600)
        fcntl.flock(lock, fcntl.LOCK_UN)
    sessions = sorted((p for p in audit_root.iterdir() if p.is_dir() and not p.is_symlink()), key=lambda p: p.stat().st_mtime, reverse=True)
    for old in sessions[10:]:
        if old.name != session:
            shutil.rmtree(old)
    size = sum(p.stat().st_size for p in audit_root.rglob('*') if p.is_file() and not p.is_symlink())
    if size > 50 * 1024 * 1024:
        for old in reversed(sessions):
            if old.name == session:
                continue
            if old.exists():
                shutil.rmtree(old)
            size = sum(p.stat().st_size for p in audit_root.rglob('*') if p.is_file() and not p.is_symlink())
            if size <= 50 * 1024 * 1024:
                break
    return {'recorded': True, 'session': session, 'sequence': sequence}

def ppa_scope_violations(changed):
    """Report RTL edits outside an active upstream PPA loop's allowed scope."""
    rat_root = ROOT / '.rat' if (ROOT / '.rat').is_dir() else ROOT / '.rtl-agent-team'
    state_path = rat_root / 'state/ppa-loop-state.json'
    if not state_path.is_file() or state_path.is_symlink():
        return None
    try:
        ppa_state = json.loads(state_path.read_text())
    except (OSError, json.JSONDecodeError):
        return None
    if ppa_state.get('mode') != 'ppa-loop':
        return None
    scopes = ppa_state.get('allowed_edit_scope', [])
    if not isinstance(scopes, list) or any(not isinstance(item, str) for item in scopes):
        scopes = []

    def matches(path, pattern):
        if '**' not in pattern:
            return fnmatch.fnmatchcase(path, pattern)
        parts = []
        for part in pattern.split('/'):
            if part == '**':
                parts.append('.*')
            else:
                translated = fnmatch.translate(part).replace(r'\Z', '').replace(r'\z', '').replace(r'(?s:', '').rstrip(')')
                parts.append(translated)
        expression = '^' + '/'.join(part for part in parts if part) + '$'
        expression = expression.replace('/.*/', '(/.*)?/')
        return re.match(expression, path) is not None

    rtl_files = [name for name in changed if name.lower().endswith(('.sv', '.svh', '.v', '.vh'))]
    return sorted(name for name in rtl_files if not any(matches(name, pattern) for pattern in scopes))

def detected_eda_config(template_path, existing_path=None):
    """Build PATH-only EDA metadata; never evaluate project-provided env_source."""
    config = json.loads(template_path.read_text())
    if existing_path and existing_path.is_file():
        existing = json.loads(existing_path.read_text())

        if not isinstance(existing, dict) or any(not isinstance(existing.get(key, {}), dict) for key in ('project', 'tools', 'preferences', 'technology', 'coverage', 'waivers')):
            raise ValueError('rat_config.json must contain valid project/tools/preferences/configuration objects')
        if any(not isinstance(existing['tools'].get(category, {}), dict) for category in config['tools'] if category != '_comment'):
            raise ValueError('rat_config.json tool categories must be JSON objects')

        def preserve(target, source, path=()):
            for key, value in source.items():
                current_path = path + (key,)
                if path[:1] == ('tools',) and key in ('detected', 'path'):
                    continue
                if isinstance(target.get(key), dict) and isinstance(value, dict):
                    preserve(target[key], value, current_path)
                else:
                    target[key] = value

        if not isinstance(existing, dict):
            raise ValueError('rat_config.json must contain a JSON object')
        preserve(config, existing)
    config['project']['name'] = ROOT.name
    binaries = {
        'simulators': {'vcs': 'vcs', 'xrun': 'xrun', 'vsim': 'vsim', 'verilator': 'verilator', 'iverilog': 'iverilog'},
        'synthesis': {'yosys': 'yosys', 'dc_shell': 'dc_shell', 'genus': 'genus'},
        'lint': {'verilator': 'verilator', 'verible': 'verible-verilog-lint', 'slang': 'slang', 'sg_shell': 'sg_shell'},
        'formal': {'sby': 'sby', 'jg': 'jg', 'vcf': 'vcf'},
        'cdc': {'svlens': 'svlens', 'sg_shell': 'sg_shell', 'vc_cdc': 'vc_cdc', 'questa_cdc': 'questa_cdc'},
        'equivalence': {'fm_shell': 'fm_shell', 'lec': 'lec'},
        'debug': {'verdi': 'verdi', 'simvision': 'simvision'},
        'coverage': {'urg': 'urg', 'imc': 'imc', 'vcover': 'vcover'},
    }
    for category, tools in binaries.items():
        for key, binary in tools.items():
            tool_config = config['tools'][category][key]
            if not isinstance(tool_config, dict):
                raise ValueError(f'Invalid EDA tool configuration: {category}.{key}')
            configured_path = tool_config.get('path', '')
            candidate = Path(configured_path).expanduser() if isinstance(configured_path, str) and configured_path else None
            if candidate and not candidate.is_absolute():
                candidate = ROOT / candidate
            path = str(candidate.resolve()) if candidate and candidate.is_file() and os.access(candidate, os.X_OK) else (shutil.which(binary) or '')
            tool_config.update({'detected': bool(path), 'path': path})
            tool_config.setdefault('env_source', '')
    config['tools']['cdc']['structural'].update({'detected': True, 'path': '(built-in)', 'env_source': ''})

    preferences = {
        'simulator': ('simulators', ('vcs', 'xrun', 'vsim', 'verilator', 'iverilog')),
        'synthesis': ('synthesis', ('dc_shell', 'genus', 'yosys')),
        'lint': ('lint', ('sg_shell', 'slang', 'verilator', 'verible')),
        'formal': ('formal', ('jg', 'vcf', 'sby')),
        'cdc': ('cdc', ('sg_shell', 'vc_cdc', 'questa_cdc', 'svlens', 'structural')),
        'equivalence': ('equivalence', ('fm_shell', 'lec')),
    }
    for name, (category, candidates) in preferences.items():
        config['preferences'].setdefault(name, '')
        if not isinstance(config['preferences'][name], str):
            raise ValueError(f'Invalid EDA preference: {name}')
        if not config['preferences'][name]:
            config['preferences'][name] = next((key for key in candidates if config['tools'][category][key]['detected']), '')

    make_names = {'dc_shell': 'dc', 'jg': 'jasper', 'vsim': 'questa', 'sg_shell': 'spyglass'}
    formal_pref = config['preferences']['formal']
    if formal_pref in ('jg', 'vcf') and config['tools']['formal']['sby']['detected']:
        formal_pref = 'sby'
    raw_seeds = config.get('coverage', {}).get('seeds', '42 123 456 789 1337')
    seed_items = str(raw_seeds).split()
    seeds = ' '.join(seed.lstrip('0') or '0' for seed in seed_items) if seed_items and all(re.fullmatch(r'[0-9]+', seed) for seed in seed_items) else ''
    make_values = {
        'PREF_SIM': config['preferences']['simulator'],
        'PREF_SYN': config['preferences']['synthesis'],
        'PREF_LINT': config['preferences']['lint'],
        'PREF_FORMAL': formal_pref,
        'PREF_CDC': config['preferences']['cdc'],
        'PREF_EQUIV': config['preferences']['equivalence'],
        'FILELIST': config['project'].get('filelist', 'rtl/filelist_top.f'),
        'SEEDS': seeds,
        'LIBERTY': config.get('technology', {}).get('liberty', ''),
        'SDC_FILE': config.get('technology', {}).get('sdc_file', 'syn/constraints/design.sdc'),
    }
    make_values = {key: make_names.get(value, value) for key, value in make_values.items()}
    safe_make_values = {}
    for key, value in make_values.items():
        if not isinstance(value, str) or not value:
            continue
        allowed = r'[A-Za-z0-9_./:+,@% -]+' if key in ('LIBERTY', 'SDC_FILE') else (r'[0-9 ]+' if key == 'SEEDS' else r'[A-Za-z0-9_./:+,@%-]+')
        if re.fullmatch(allowed, value):
            safe_make_values[key] = value.replace(' ', r'\ ') if key in ('LIBERTY', 'SDC_FILE') else value
    makefile = '# Generated by rtl-workflow using PATH-only detection; edit rat_config.json and refresh explicitly.\n' + ''.join(
        f'{key} ?= {value}\n' for key, value in safe_make_values.items()
    )
    tool_summary = {category: {key: tool['path'] for key, tool in config['tools'][category].items() if isinstance(tool, dict) and tool.get('detected')} for category in binaries}
    return json.dumps(config, ensure_ascii=False, indent=2) + '\n', makefile, tool_summary

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    audit = commands.add_parser('audit', help='Append metadata-only session audit event')
    audit.add_argument('session')
    audit.add_argument('event')
    audit.add_argument('--actor', default='pi')
    audit.add_argument('--detail', default='')
    audit.add_argument('--status', default='recorded')
    commands.add_parser('status')
    commands.add_parser('next', help='Recommend the next workflow phase and skill without running it')
    delegate_start = commands.add_parser('delegate-start')
    delegate_start.add_argument('id')
    delegate_start.add_argument('--agent', required=True)
    delegate_end = commands.add_parser('delegate-end')
    delegate_end.add_argument('id')
    delegate_end.add_argument('--complete', action='store_true')
    delegate_end.add_argument('--failed', action='store_true')
    review = commands.add_parser('review')
    review.add_argument('phase', choices=['p6'])
    cascade = commands.add_parser('cascade-pass')
    cascade.add_argument('phase', type=int, choices=[1, 2, 3])
    cascade.add_argument('--report', required=True)
    phase = commands.add_parser('phase')
    phase.add_argument('name', choices=['spec', 'design', 'implementation', 'verification', 'review', 'done'])
    skill = commands.add_parser('skill')
    skill.add_argument('name')
    skill.add_argument('--require', action='append', help='Completion criterion; repeat for multiple criteria')
    criterion = commands.add_parser('criterion')
    criterion.add_argument('name')
    criterion.add_argument('--done', action='store_true', required=True)
    commands.add_parser('skill-done')
    init_templates = commands.add_parser('init-templates', help='Preview or create missing upstream EDA runner templates')
    init_templates.add_argument('--apply', action='store_true', help='Create files that do not already exist')
    eda_config = commands.add_parser('eda-config', help='Inspect or explicitly refresh PATH-detected EDA config')
    eda_config.add_argument('--refresh', action='store_true', help='Prepare a refreshed config while preserving user fields')
    eda_config.add_argument('--apply', action='store_true', help='Atomically write rat_config.json and config.mk')
    exclude = commands.add_parser('exclude')
    exclude.add_argument('bin')
    exclude.add_argument('--reason', required=True)
    exclude.add_argument('--approved-by', required=True)
    finish = commands.add_parser('finish')
    finish.add_argument('id', nargs='?')
    task = commands.add_parser('task')
    task.add_argument('id')
    task.add_argument('--title')
    task.add_argument('--owner')
    task.add_argument('--status', choices=['pending', 'running', 'blocked', 'done'])
    task.add_argument('--require', action='append', help='Required check kind; repeat to replace the list')
    check = commands.add_parser('check')
    check.add_argument('--kind', required=True)
    check.add_argument('command', nargs=argparse.REMAINDER)
    async_start = commands.add_parser('async-start', help='record the baseline for a managed asynchronous check')
    async_start.add_argument('job_id')
    async_start.add_argument('--kind', required=True)
    async_finish = commands.add_parser('async-finish', help='record the completed result of a managed asynchronous check')
    async_finish.add_argument('job_id')
    async_finish.add_argument('--exit-code', type=int, required=True)
    doc = commands.add_parser('document')
    doc.add_argument('path')
    write = commands.add_parser('write')
    write.add_argument('path')
    commands.add_parser('patch')
    execute = commands.add_parser('exec')
    execute.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    # Refuse external state symlinks before writing anything.
    if STATE.is_symlink():
        raise ValueError('.rtl-workflow must not be a symlink')
    STATE.mkdir(mode=0o700, exist_ok=True)
    os.chmod(STATE, 0o700)
    lock_path = STATE / 'lock'
    if lock_path.is_symlink() or any((STATE / name).is_symlink() for name in ('state.json', 'compliance-state.json')):
        raise ValueError('Workflow state files must not be symlinks')
    with lock_path.open('a') as lock:
        os.chmod(lock_path, 0o600)
        fcntl.flock(lock, fcntl.LOCK_EX)
        state_path = STATE / 'state.json'
        state = json.loads(state_path.read_text()) if state_path.exists() else {'schema': 1, 'tasks': {}, 'evidence': [], 'documents': {}}
        if args.action == 'audit':
            print(json.dumps(append_audit_event(args.session, args.event, args.actor, args.detail, args.status), ensure_ascii=True))
            return 0
        active_index = state.get('active_skill')
        active_skills = state.get('skills', [])
        if active_index is not None and active_index < len(active_skills):
            active_record = active_skills[active_index]
            if active_record.get('criteria', {}).get('compliance-pass') is False and fresh_compliance_report(active_record):
                active_record['criteria']['compliance-pass'] = True
                active_record['compliance_report'] = 'fresh PASS'
        before = snapshot()
        previous = state.get('snapshot', before)
        changed = sorted(k for k in set(previous['files']) | set(before['files']) if previous['files'].get(k) != before['files'].get(k))
        code = 0
        extra_result = {}
        if args.action == 'delegate-start':
            if not args.id or any(ch in args.id for ch in '\r\n'):
                raise ValueError('Invalid delegation ID')
            state.setdefault('delegations', {})[args.id] = {'agent': args.agent, 'status': 'running', 'started': time.time()}
        elif args.action == 'async-start':
            if not re.fullmatch(r'[0-9a-f]{12}', args.job_id):
                raise ValueError('Invalid asynchronous job ID')
            if not re.fullmatch(r'[a-z][a-z0-9_-]{0,31}', args.kind):
                raise ValueError('Invalid check kind')
            jobs = state.setdefault('async_jobs', {})
            if args.job_id in jobs:
                raise ValueError('Asynchronous job ID already exists in workflow state')
            jobs[args.job_id] = {
                'kind': args.kind,
                'task': state.get('active_task'),
                'fingerprint': before['fingerprint'],
                'status': 'running',
                'started': time.time(),
            }
        elif args.action == 'async-finish':
            if not re.fullmatch(r'[0-9a-f]{12}', args.job_id):
                raise ValueError('Invalid asynchronous job ID')
            if not 0 <= args.exit_code <= 255:
                raise ValueError('Exit code must be between 0 and 255')
            record = state.get('async_jobs', {}).get(args.job_id)
            if not record or record.get('status') != 'running':
                raise ValueError('No running asynchronous check with this job ID')
            stable = record.get('fingerprint') == before['fingerprint']
            record.update({'status': 'complete' if args.exit_code == 0 else 'failed',
                           'ended': time.time(), 'exit_code': args.exit_code,
                           'stable': stable})
            state.setdefault('evidence', []).append({
                'kind': record['kind'],
                'task': record.get('task'),
                'fingerprint': record['fingerprint'],
                'stable': stable,
                'exit_code': args.exit_code,
                'time': record['ended'],
                'source': 'rtl-job',
                'job_id': args.job_id,
            })
        elif args.action == 'delegate-end':
            record = state.setdefault('delegations', {}).setdefault(args.id, {'agent': 'unknown', 'started': time.time()})
            record['status'] = 'failed' if args.failed else 'complete'
            record['ended'] = time.time()
        elif args.action == 'task':
            record = state['tasks'].setdefault(args.id, {'title': args.id, 'status': 'pending', 'required': ['simulation']})
            for field in ['title', 'owner', 'status']:
                value = getattr(args, field)
                if value is not None:
                    record[field] = value
            if args.require is not None:
                record['required'] = args.require
            state['active_task'] = args.id
        elif args.action == 'review':
            review_dir = ROOT / 'reviews/phase-6-review'
            required = ['code-review.md', 'design-review.md', 'improvements.md']
            missing_docs = [name for name in required if not (review_dir / name).is_file()]
            if not list(review_dir.glob('design-note*.md')):
                missing_docs.append('design-note*.md')
            if missing_docs:
                raise ValueError('Phase 6 review documents missing: ' + ', '.join(missing_docs))
            stale = state.get('p6_review_stale')
            if stale:
                required_paths = [review_dir / name for name in required] + list(review_dir.glob('design-note*.md'))
                outdated = [str(path.relative_to(ROOT)) for path in required_paths if path.stat().st_mtime < stale.get('source_mtime', 0)]
                if outdated:
                    raise ValueError('Update these Phase 6 documents after RTL changed: ' + ', '.join(outdated))
            state['p6_review'] = {'fingerprint': before['fingerprint'], 'time': time.time()}
            state.pop('p6_review_stale', None)
        elif args.action == 'cascade-pass':
            report_path = confined(args.report)
            pending = state.get('spec_cascade', [])
            phase_items = [item for item in pending if item['phase'] == args.phase and item.get('validated_fingerprint') != before['fingerprint']]
            if not phase_items:
                raise ValueError(f'No pending P{args.phase} specification cascade')
            report_lines = report_path.read_text(errors='replace').splitlines() if report_path.is_file() else []
            latest_spec_mtime = max((ROOT / item['path']).stat().st_mtime for item in phase_items if (ROOT / item['path']).exists())
            if 'Verdict: PASS' not in report_lines or report_path.stat().st_mtime < latest_spec_mtime:
                raise ValueError('Cascade report must be newer than the changed spec and contain an exact “Verdict: PASS” line')
            for item in phase_items:
                item['validated_fingerprint'] = before['fingerprint']
                item['report'] = str(report_path.relative_to(ROOT))
            state['spec_cascade'] = pending
        elif args.action == 'phase':
            task_id = state.get('active_task')
            if not task_id or task_id not in state['tasks']:
                raise ValueError('Create/select a task before setting its phase')
            order = ['spec', 'design', 'implementation', 'verification', 'review', 'done']
            current = state['tasks'][task_id].get('phase', 'spec')
            if order.index(args.name) > order.index(current) + 1:
                raise ValueError(f'Phase transition must advance one step at a time (current: {current})')
            if args.name in ['review', 'done']:
                fresh_kinds = {e['kind'] for e in state['evidence'] if e['fingerprint'] == before['fingerprint'] and e['stable'] and e['exit_code'] == 0 and e.get('task') == task_id}
                missing = [kind for kind in state['tasks'][task_id].get('required', ['simulation']) if kind not in fresh_kinds]
                if missing:
                    raise ValueError('Cannot enter review/done; missing current checks: ' + ', '.join(missing))
                if state['tasks'][task_id].get('status') != 'done':
                    raise ValueError('Set task status to done after completing the implementation')
            state['tasks'][task_id]['phase'] = args.name
            state['skills'] = state.get('skills', [])
        elif args.action == 'skill':
            short_name = args.name.split(':')[-1]
            compliance_bootstrapped = False
            current_index = state.get('active_skill')
            current_skills = state.get('skills', [])
            workflow_dir = Path(__file__).resolve().parent
            criteria_file = workflow_dir / 'skill-completion-criteria.json'
            registry_file = workflow_dir / 'phase-registry.json'
            aliases_file = workflow_dir / 'pi-skill-aliases.json'
            aliases = json.loads(aliases_file.read_text()) if aliases_file.is_file() else {}
            upstream_name = aliases.get(short_name, short_name)
            same_active_skill = current_index is not None and current_index < len(current_skills) and current_skills[current_index].get('upstream_name', current_skills[current_index].get('name', '').split(':')[-1]) == upstream_name and not current_skills[current_index].get('completed')
            criteria_registry = json.loads(criteria_file.read_text()) if criteria_file.is_file() else {}
            phase_registry = json.loads(registry_file.read_text()) if registry_file.is_file() else {}
            defaults = criteria_registry.get(upstream_name, '').split('|')
            registry = phase_registry.get('skills', {}).get(upstream_name, {})
            if registry.get('completion_criteria'):
                defaults = registry['completion_criteria'].split('|')
            required = args.require if args.require is not None else [name for name in defaults if name]
            warnings = []
            initialized = (ROOT / '.rat').is_dir() or (ROOT / '.rtl-agent-team').is_dir()
            if not initialized and upstream_name not in ('rat-init-project', 'rat-setup', 'systemverilog', 'systemverilog-assertion', 'systemc', 'uvm', 'rtl-orchestrate') and not upstream_name.endswith('-policy'):
                warnings.append('RTL project setup marker is absent; initialize the project before relying on project-specific rules.')
            phase_number = registry.get('phase')
            if phase_number:
                phase_state = {'skill': short_name, 'upstream_skill': upstream_name, 'phase': phase_number, 'upstream_iron': registry.get('iron_upstream', []), 'open_requirements': registry.get('open_requirements', ''), 'time': time.time()}
                state['phase_state'] = phase_state
                for upstream in phase_state['upstream_iron']:
                    if not (ROOT / upstream).is_file():
                        warnings.append(f'Upstream iron requirements missing: {upstream}')
                open_path = phase_state['open_requirements']
                if open_path and not (ROOT / open_path).is_file():
                    warnings.append(f'Upstream open requirements missing: {open_path}')
                if phase_state['upstream_iron'] or open_path:
                    if ((ROOT / '.rat').is_dir() or (ROOT / '.rtl-agent-team').is_dir()) and not same_active_skill:
                        state['compliance_state'] = {
                            'phase': upstream_name,
                            'upstream_iron_paths': phase_state['upstream_iron'],
                            'open_requirements_path': open_path,
                            'activated_at': time.time(),
                            'report_required': True,
                        }
                        state.pop('compliance_report', None)
                        compliance_bootstrapped = True
                    elif not same_active_skill:
                        warnings.append('RAT project setup marker is absent; compliance state was not bootstrapped.')
            if upstream_name.startswith(('rtl-p4-', 'rtl-p4s-', 'rat-p4p5-')) and not any((ROOT / 'docs').glob('phase-3-*')):
                warnings.append('Phase 3 uArch documents not found; P4 work expects upstream uArch artifacts.')
            is_p5_skill = upstream_name.startswith(('rtl-p5-', 'rtl-p5s-', 'rtl-p5a-', 'rtl-p5b-'))
            rtl_root = ROOT / 'rtl'
            has_rtl_sources = rtl_root.is_dir() and any(
                path.suffix in ('.sv', '.v') for path in rtl_root.rglob('*') if path.is_file()
            )
            if is_p5_skill and not has_rtl_sources:
                warnings.append('RTL sources not found under rtl/; P5 work expects Phase 4 artifacts.')
            if upstream_name.startswith('rtl-p6-') and not (ROOT / 'reviews/phase-5-verify/final-compliance.md').is_file():
                warnings.append('Phase 5 final-compliance.md not found; P6 expects Phase 5 PASS evidence.')
            if upstream_name == 'rtl-p4-rapid-impl':
                state.setdefault('p4_state', load_template(workflow_dir / 'templates/p4-state.json'))
            if upstream_name == 'rtl-p5a-functional-closure':
                state.setdefault('p5a_state', load_template(workflow_dir / 'templates/p5a-state.json'))
            if upstream_name == 'rtl-p5b-silicon-validation':
                p5a = state.get('p5a_state')
                if not p5a:
                    raise ValueError('P5B requires P5A functional closure state with PASS verdict')
                p5a_verdict = p5a.get('gates', {}).get('p5a_exit', {}).get('verdict', p5a.get('verdict', '')).lower()
                if p5a_verdict != 'pass' or p5a.get('fingerprint') != before['fingerprint']:
                    raise ValueError('P5A handoff is missing or stale; rerun P5A functional closure before P5B')
                state.setdefault('p5b_state', load_template(workflow_dir / 'templates/p5b-state.json'))
                state['p5b_state']['precondition']['p5a_functional_closure_pass'] = True
            if same_active_skill:
                record = current_skills[current_index]
                record['warnings'] = warnings
                record['last_seen'] = time.time()
                state['active_skill'] = current_index
            else:
                record = {'name': args.name, 'upstream_name': upstream_name, 'task': state.get('active_task'), 'criteria': {name: False for name in required}, 'warnings': warnings, 'time': time.time()}
                state.setdefault('skills', []).append(record)
                state['active_skill'] = len(state['skills']) - 1
            state['_compliance_bootstrapped_this_action'] = compliance_bootstrapped
        elif args.action == 'skill-done':
            index = state.get('active_skill')
            if index is None or index >= len(state.get('skills', [])):
                raise ValueError('No active skill')
            record = state['skills'][index]
            pending = [name for name, done in record.get('criteria', {}).items() if not done]
            if pending:
                raise ValueError('Skill criteria remain: ' + ', '.join(pending))
            record['completed'] = True
            state['active_skill'] = None
        elif args.action == 'init-templates':
            workflow_dir = Path(__file__).resolve().parent
            template_root = (workflow_dir / 'project-templates').resolve(strict=True)
            manifest = json.loads((workflow_dir / 'project-template-manifest.json').read_text())
            created = []
            updated = []
            skipped = []
            directories_created = []
            directories_existing = []
            for name in manifest.get('directories', []):
                destination_path = ROOT / name
                if destination_path.is_symlink():
                    raise ValueError(f'Refusing symlink project directory: {name}')
                target = confined(name)
                if target.exists():
                    if not target.is_dir():
                        raise ValueError(f'Project directory path is not a directory: {name}')
                    directories_existing.append(name)
                    continue
                directories_created.append(name)
                if args.apply:
                    target.mkdir(parents=True, exist_ok=True)
            for item in manifest.get('templates', []):
                source = (template_root / item['source']).resolve(strict=True)
                source.relative_to(template_root)
                if not source.is_file():
                    raise ValueError(f'Template source is not a regular file: {item["source"]}')
                destination_path = ROOT / item['destination']
                if destination_path.is_symlink():
                    raise ValueError(f'Refusing symlink template destination: {item["destination"]}')
                target = confined(item['destination'])
                if item['destination'] == 'AGENTS.md' and target.exists():
                    if not target.is_file() or target.stat().st_nlink > 1:
                        raise ValueError('AGENTS.md must be a regular file with a single link')
                    start_marker = '<!-- RTL-DOTFILES:START -->'
                    end_marker = '<!-- RTL-DOTFILES:END -->'
                    with target.open('r', encoding='utf-8', newline='') as stream:
                        original_text = stream.read()
                    with source.open('r', encoding='utf-8', newline='') as stream:
                        template_text = stream.read()
                    if template_text.count(start_marker) != 1 or template_text.count(end_marker) != 1 or template_text.index(start_marker) > template_text.index(end_marker):
                        raise ValueError('AGENTS.md template has invalid managed-section markers')
                    starts = original_text.count(start_marker)
                    ends = original_text.count(end_marker)
                    if starts == 0 and ends == 0:
                        separator = '' if not original_text else ('' if original_text.endswith(('\n', '\r')) else '\n')
                        separator += '' if not original_text else '\n'
                        updated_text = original_text + separator + template_text
                    elif starts == 1 and ends == 1 and original_text.index(start_marker) < original_text.index(end_marker):
                        prefix, remainder = original_text.split(start_marker, 1)
                        _, suffix = remainder.split(end_marker, 1)
                        managed = template_text[template_text.index(start_marker):template_text.index(end_marker) + len(end_marker)]
                        updated_text = prefix + managed + suffix
                    else:
                        raise ValueError('AGENTS.md has malformed RTL-DOTFILES managed-section markers; refusing to modify it')
                    if updated_text == original_text:
                        skipped.append(item['destination'])
                    else:
                        updated.append(item['destination'])
                        if args.apply:
                            target.parent.mkdir(parents=True, exist_ok=True)
                            fd, temporary = tempfile.mkstemp(dir=target.parent, prefix='.rtl-template-')
                            try:
                                with os.fdopen(fd, 'w', encoding='utf-8', newline='') as stream:
                                    stream.write(updated_text)
                                    stream.flush()
                                    os.fsync(stream.fileno())
                                os.chmod(temporary, target.stat().st_mode & 0o777)
                                with target.open('r', encoding='utf-8', newline='') as stream:
                                    if stream.read() != original_text:
                                        raise ValueError('AGENTS.md changed during initialization; refusing to overwrite concurrent edits')
                                os.replace(temporary, target)
                            finally:
                                if os.path.exists(temporary):
                                    os.unlink(temporary)
                    continue
                if target.exists() or target.is_symlink():
                    skipped.append(item['destination'])
                    continue
                created.append(item['destination'])
                if not args.apply:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                fd, temporary = tempfile.mkstemp(dir=target.parent, prefix='.rtl-template-')
                try:
                    with os.fdopen(fd, 'wb') as stream:
                        stream.write(source.read_bytes())
                        stream.flush()
                        os.fsync(stream.fileno())
                    os.chmod(temporary, int(item.get('mode', '0755'), 8))
                    try:
                        os.link(temporary, target)
                    except FileExistsError:
                        created.remove(item['destination'])
                        skipped.append(item['destination'])
                finally:
                    if os.path.exists(temporary):
                        os.unlink(temporary)
            eda_config_paths = ['rat_config.json', 'config.mk']
            eda_config_preview = []
            eda_config_created = []
            eda_config_skipped = []
            if any((ROOT / name).exists() or (ROOT / name).is_symlink() for name in eda_config_paths):
                eda_config_skipped = [name for name in eda_config_paths if (ROOT / name).exists() or (ROOT / name).is_symlink()]
            else:
                config_text, makefile_text, eda_tools = detected_eda_config(template_root / 'rat_config.example.json')
                eda_outputs = [('rat_config.json', config_text), ('config.mk', makefile_text)]
                eda_config_preview = [name for name, _ in eda_outputs]
                if args.apply:
                    eda_config_preview = []
                    for name, content in eda_outputs:
                        fd, temporary = tempfile.mkstemp(dir=ROOT, prefix='.rtl-config-')
                        try:
                            with os.fdopen(fd, 'w', encoding='utf-8') as stream:
                                stream.write(content)
                                stream.flush()
                                os.fsync(stream.fileno())
                            os.chmod(temporary, 0o644)
                            try:
                                os.link(temporary, ROOT / name)
                                eda_config_created.append(name)
                            except FileExistsError:
                                eda_config_skipped.append(name)
                        finally:
                            if os.path.exists(temporary):
                                os.unlink(temporary)
            extra_result = {
                'template_preview': created if not args.apply else [],
                'template_update_preview': updated if not args.apply else [],
                'templates_created': created if args.apply else [],
                'templates_updated': updated if args.apply else [],
                'templates_skipped': skipped,
                'eda_config_preview': eda_config_preview,
                'eda_config_created': eda_config_created,
                'eda_config_skipped': eda_config_skipped,
                'eda_tools': eda_tools if not eda_config_skipped else {},
                'directory_preview': directories_created if not args.apply else [],
                'directories_created': directories_created if args.apply else [],
                'directories_existing': directories_existing,
                'templates_applied': args.apply,
            }
            after = snapshot()
            changed += [name for name in set(before['files']) | set(after['files']) if before['files'].get(name) != after['files'].get(name)]
            before = after
        elif args.action == 'eda-config':
            if args.apply and not args.refresh:
                raise ValueError('Use --refresh --apply to write EDA configuration')
            template_path = Path(__file__).resolve().parent / 'project-templates/rat_config.example.json'
            config_path = ROOT / 'rat_config.json'
            make_path = ROOT / 'config.mk'
            if config_path.is_symlink() or make_path.is_symlink():
                raise ValueError('EDA config files must not be symlinks')
            if any(path.exists() and not path.is_file() for path in (config_path, make_path)):
                raise ValueError('EDA config paths must be regular files')
            config_text, makefile_text, detected_tools = detected_eda_config(template_path, config_path if config_path.is_file() else None)
            destinations = [('rat_config.json', config_path, config_text), ('config.mk', make_path, makefile_text)]
            written = []
            if args.apply:
                temporary_paths = []
                try:
                    for name, target, content in destinations:
                        fd, temporary = tempfile.mkstemp(dir=ROOT, prefix='.rtl-eda-config-')
                        temporary_paths.append(temporary)
                        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
                            stream.write(content)
                            stream.flush()
                            os.fsync(stream.fileno())
                        mode = target.stat().st_mode & 0o777 if target.exists() else 0o644
                        os.chmod(temporary, mode)
                    for (_, target, _), temporary in zip(destinations, temporary_paths):
                        os.replace(temporary, target)
                        written.append(target.name)
                    temporary_paths.clear()
                finally:
                    for temporary in temporary_paths:
                        if os.path.exists(temporary):
                            os.unlink(temporary)
                after = snapshot()
                changed += [name for name in set(before['files']) | set(after['files']) if before['files'].get(name) != after['files'].get(name)]
                before = after
            extra_result = {
                'eda_config_refreshed': bool(args.apply),
                'eda_config_paths': [name for name, _, _ in destinations],
                'eda_config_existing': [name for name, path, _ in destinations if path.exists()],
                'eda_config_would_write': [name for name, path, _ in destinations if not path.exists()] if not args.refresh else [name for name, _, _ in destinations],
                'eda_config_written': written,
                'eda_tools': detected_tools,
                'preferences': json.loads(config_text).get('preferences', {}),
                'preserves_existing_user_fields': True,
                'env_source_evaluated': False,
            }
        elif args.action == 'criterion':
            index = state.get('active_skill')
            if index is None or index >= len(state.get('skills', [])):
                raise ValueError('Activate a skill before completing its criteria')
            record = state['skills'][index]
            if args.name not in record.get('criteria', {}):
                raise ValueError(f'Unknown criterion for active skill: {args.name}')
            if args.name == 'compliance-pass' and not fresh_compliance_report(record):
                raise ValueError('A fresh compliance-report.json with summary.verdict=PASS is required; the report must be as new as the active compliance-state.json')
            record['criteria'][args.name] = True
            if record.get('upstream_name', record.get('name', '').split(':')[-1]) == 'rtl-p5a-functional-closure' and args.name == 'functional-closure-pass':
                state['p5a_state'] = state.get('p5a_state', {})
                state['p5a_state'].setdefault('gates', {}).setdefault('p5a_exit', {})['verdict'] = 'pass'
                state['p5a_state']['fingerprint'] = before['fingerprint']
                state['p5a_state']['verdict'] = 'PASS'
        elif args.action == 'exclude':
            bin_name = args.bin.strip()
            if not bin_name or any(ch in bin_name for ch in '\r\n') or not args.reason.strip() or not args.approved_by.strip():
                raise ValueError('A bin label, reason, and confirmed approver are required')
            state.setdefault('exclusions', []).append({'bin': bin_name, 'reason': args.reason, 'approved_by': args.approved_by, 'fingerprint': before['fingerprint'], 'time': time.time()})
        elif args.action in ['exec', 'check', 'patch', 'write']:
            if args.action == 'write':
                path = confined(args.path)
                data = sys.stdin.buffer.read()
                path.parent.mkdir(parents=True, exist_ok=True)
                mode = path.stat().st_mode & 0o777 if path.exists() else 0o644
                fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.rtl-write-')
                try:
                    with os.fdopen(fd, 'wb') as stream:
                        stream.write(data)
                    os.chmod(tmp, mode)
                    os.replace(tmp, path)
                finally:
                    if os.path.exists(tmp):
                        os.unlink(tmp)
            else:
                command = ['git', 'apply', '--whitespace=nowarn', '-'] if args.action == 'patch' else args.command
                if command and command[0] == '--':
                    command = command[1:]
                if not command:
                    raise ValueError('Missing program after --')
                code = subprocess.run(command).returncode
            after = snapshot()
            changed += [k for k in set(before['files']) | set(after['files']) if before['files'].get(k) != after['files'].get(k)]
            if args.action == 'check':
                state['evidence'].append({'kind': args.kind, 'task': state.get('active_task'), 'fingerprint': before['fingerprint'], 'stable': before['fingerprint'] == after['fingerprint'], 'exit_code': code, 'time': time.time()})
            before = after
        elif args.action == 'document':
            path = confined(args.path)
            if not path.is_file():
                raise ValueError('Document does not exist')
            state['documents'][args.path] = before['fingerprint']
        changed = sorted(set(changed))
        current_ppa_scope = ppa_scope_violations(changed)
        if current_ppa_scope is None:
            ppa_scope_outside = []
            state.pop('ppa_scope_violations', None)
        else:
            previous_violations = state.get('ppa_scope_violations', [])
            if not isinstance(previous_violations, list):
                previous_violations = []
            ppa_scope_outside = sorted({name for name in previous_violations if isinstance(name, str)} | set(current_ppa_scope))
            state['ppa_scope_violations'] = ppa_scope_outside
        if changed:
            state['last_changes'] = {'files': changed, 'time': time.time()}
            for name in changed:
                phase_num = None
                for candidate in (1, 2, 3):
                    if name.startswith(f'docs/phase-{candidate}-'):
                        phase_num = candidate
                        break
                if phase_num and (ROOT / 'rtl').exists():
                    pending = state.setdefault('spec_cascade', [])
                    if not any(item['path'] == name and item.get('fingerprint') == before['fingerprint'] for item in pending):
                        pending.append({'phase': phase_num, 'path': name, 'fingerprint': before['fingerprint'], 'time': time.time()})
            p6_dir = ROOT / 'reviews/phase-6-review'
            p6_exists = (p6_dir / 'code-review.md').is_file() and (p6_dir / 'design-review.md').is_file()
            if p6_exists and any(name.endswith(('.sv', '.svh', '.v', '.vh')) for name in changed):
                rtl_changed = [name for name in changed if name.endswith(('.sv', '.svh', '.v', '.vh'))]
                source_mtime = max(((ROOT / name).stat().st_mtime for name in rtl_changed if (ROOT / name).exists()), default=0)
                state['p6_review_stale'] = {'fingerprint': before['fingerprint'], 'files': rtl_changed, 'source_mtime': source_mtime, 'time': time.time()}
        state['snapshot'] = before
        compliance_bootstrapped = state.pop('_compliance_bootstrapped_this_action', False)
        save(state)
        if args.action == 'skill' and compliance_bootstrapped:
            save(state['compliance_state'], 'compliance-state.json')
        if args.action in ['status', 'next', 'finish', 'task', 'document', 'phase', 'skill', 'exclude', 'review', 'cascade-pass', 'criterion', 'delegate-start', 'delegate-end', 'init-templates', 'eda-config']:
            task_id = getattr(args, 'id', None) or state.get('active_task')
            task = state['tasks'].get(task_id)
            fresh = sorted(set(e['kind'] for e in state['evidence'] if e['fingerprint'] == before['fingerprint'] and e['stable'] and e['exit_code'] == 0 and e.get('task') == task_id))
            missing = [kind for kind in (task or {}).get('required', ['simulation']) if kind not in fresh]
            stale_docs = [p for p, fingerprint in state['documents'].items() if fingerprint != before['fingerprint']]
            exclusions = state.get('exclusions', [])
            stale_exclusions = [e.get('bin', e.get('path', '(unknown bin)')) for e in exclusions if e['fingerprint'] != before['fingerprint']]
            approved_exclusions = {e.get('bin', e.get('path', '')) for e in exclusions if e['fingerprint'] == before['fingerprint'] and e.get('approved_by') and e.get('reason')}
            unapproved = [e.get('bin', e.get('path', '(unknown bin)')) for e in exclusions if e['fingerprint'] == before['fingerprint'] and not (e.get('approved_by') and e.get('reason'))]
            explicitly_approved = {e.get('bin', e.get('path', '')) for e in exclusions if e['fingerprint'] == before['fingerprint'] and e.get('approved_by') and e.get('reason')}
            coverage_pending = []
            review_dir = ROOT / 'reviews/phase-5-verify'
            if review_dir.is_dir():
                report_files = list(review_dir.glob('*-coverage-exclusions.md')) + ([review_dir / 'system-coverage-exclusions.md'] if (review_dir / 'system-coverage-exclusions.md').is_file() else [])
                for report_file in set(report_files):
                    for line in report_file.read_text(errors='replace').splitlines():
                        if not line.lstrip().startswith('|'):
                            continue
                        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
                        category_indices = [i for i, cell in enumerate(cells) if 'unimplemented' in cell.lower() or 'ambiguous spec' in cell.lower()]
                        if not category_indices:
                            continue
                        category_index = category_indices[0]
                        bin_name = next((cell for i, cell in enumerate(cells) if i != category_index and cell and not set(cell) <= set('-: ')), '')
                        if bin_name and bin_name.lower() not in ('bin', 'example', 'category') and bin_name not in explicitly_approved:
                            coverage_pending.append({'bin': bin_name, 'report': str(report_file.relative_to(ROOT))})
            phase_number = (task or {}).get('phase') or state.get('phase_state', {}).get('phase')
            phase_name = (task or {}).get('phase', 'spec')
            active_delegations = {key: value for key, value in state.get('delegations', {}).items() if value.get('status') == 'running'}
            delegation_progress = {status: sum(1 for item in state.get('delegations', {}).values() if item.get('status') == status) for status in ('running', 'complete', 'failed')}
            active_index = state.get('active_skill')
            active_skill = state.get('skills', [])[active_index] if active_index is not None and active_index < len(state.get('skills', [])) else None
            missing_skill_criteria = [name for name, done in (active_skill or {}).get('criteria', {}).items() if not done]
            pending_cascades = [item for item in state.get('spec_cascade', []) if item.get('validated_fingerprint') != before['fingerprint']]
            p5a_state = state.get('p5a_state')
            p5a_verdict = p5a_state.get('gates', {}).get('p5a_exit', {}).get('verdict', p5a_state.get('verdict', '')).lower() if p5a_state else ''
            p5a_stale = p5a_state and p5a_verdict == 'pass' and p5a_state.get('fingerprint') != before['fingerprint']
            p6_stale = state.get('p6_review_stale') and state['p6_review_stale'].get('fingerprint') == before['fingerprint']
            issues = ([] if task else ['No task selected']) + ['Missing current check: ' + k for k in missing] + ['Stale document: ' + p for p in stale_docs] + ['Coverage exclusion needs approval: ' + p for p in unapproved] + [f'Coverage bin needs explicit user approval via /rtl-exclude {item["bin"]} --reason ... ({item["report"]})' for item in coverage_pending] + ['Coverage exclusion needs reapproval after source change: ' + p for p in stale_exclusions] + [f'P{item["phase"]} specification changed; run cross-phase validation and record a PASS report: {item["path"]}' for item in pending_cascades] + (["Phase 6 review is stale after RTL changes: " + ', '.join(state['p6_review_stale']['files'])] if p6_stale else []) + (['Skill criterion incomplete: ' + name for name in missing_skill_criteria] if active_skill else []) + ['Delegated task still running: ' + key for key in active_delegations] + (["P5A functional closure PASS is stale after source change; rerun P5A before P5B."] if p5a_stale else []) + ['PPA loop edit outside allowed_edit_scope: ' + name for name in ppa_scope_outside]
            if args.action == 'finish':
                if task and phase_name != 'done':
                    issues.append('Task phase must be done (currently: ' + phase_name + ')')
                if task and task.get('status') != 'done':
                    issues.append('Task status must be done')
            result = {'project': str(ROOT), 'task_id': task_id, 'task': task, 'tasks': state['tasks'], 'phase': phase_name, 'phase_number': phase_number, 'phase_state': state.get('phase_state'), 'compliance_state': state.get('compliance_state'), 'rtl_agent_project': (ROOT / '.rat').is_dir() or (ROOT / '.rtl-agent-team').is_dir(), 'skills': [x['name'] for x in state.get('skills', []) if x.get('task') == task_id], 'active_skill': active_skill, 'delegations': state.get('delegations', {}), 'delegation_progress': delegation_progress, 'warnings': (active_skill or {}).get('warnings', []), 'ppa_scope_violations': ppa_scope_outside, 'approved_exclusions': sorted(approved_exclusions), 'coverage_pending': coverage_pending, 'pending_spec_cascades': pending_cascades, 'p6_review_stale': bool(p6_stale), 'p5a_stale': bool(p5a_stale), 'fingerprint': before['fingerprint'], 'changed_files': changed, 'fresh_checks': fresh, 'issues': issues, 'ready': not issues}
            if args.action == 'next':
                recommendation_state = dict(state)
                recommendation_state['snapshot'] = before
                result = {'project': str(ROOT), 'task_id': task_id, 'task_phase': phase_name, 'recommendation': recommend_next(recommendation_state)}
            result.update(extra_result)
            print(json.dumps(result, ensure_ascii=True, indent=2))
            if args.action == 'finish' and issues:
                code = 3
        return code if code >= 0 else 128 - code

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as error:
        print('rtl-workflow: ' + str(error), file=sys.stderr)
        sys.exit(2)
