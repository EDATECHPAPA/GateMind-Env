"""Public-CLI tests for the Pi RTL workflow state machine."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / 'remote/workflow/rtl-workflow.py'


class WorkflowProject(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='rtl-workflow-test-')
        self.project = Path(self.temp.name)
        subprocess.run(['git', 'init', '-q'], cwd=self.project, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Workflow Test'], cwd=self.project, check=True)
        subprocess.run(['git', 'config', 'user.email', 'workflow-test@example.invalid'], cwd=self.project, check=True)
        (self.project / 'README.md').write_text('test project\n')
        subprocess.run(['git', 'add', 'README.md'], cwd=self.project, check=True)
        subprocess.run(['git', 'commit', '-qm', 'initial'], cwd=self.project, check=True)
        self.env = os.environ.copy()
        self.env['PYTHONIOENCODING'] = 'utf-8'

    def tearDown(self):
        self.temp.cleanup()

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(WORKFLOW), *args],
            cwd=self.project,
            env=self.env,
            capture_output=True,
            text=True,
            encoding='utf-8',
        )

    @staticmethod
    def result(command):
        return json.loads(command.stdout)

    def create_task(self):
        return self.cli('task', 'rcc-regs', '--title', 'RCC register simulation', '--require', 'simulation')

    def add_successful_simulation(self, job_id='0123456789ab'):
        self.assertEqual(self.cli('async-start', job_id, '--kind', 'simulation').returncode, 0)
        return self.cli('async-finish', job_id, '--exit-code', '0')

    def test_task_node_creates_and_selects_task(self):
        result = self.result(self.create_task())
        self.assertEqual(result['task_id'], 'rcc-regs')
        self.assertEqual(result['task']['required'], ['simulation'])
        self.assertEqual(result['task']['status'], 'pending')

    def test_next_node_names_first_missing_artifact_and_skill(self):
        self.create_task()
        missing = self.result(self.cli('next'))['recommendation']
        self.assertEqual(missing['phase_number'], 1)
        self.assertEqual(missing['skill'], 'rtl-spec-research')
        self.assertIn('specs', missing['missing'])

        (self.project / 'specs').mkdir()
        (self.project / 'specs' / 'spec.md').write_text('RCC register requirements\n')
        ready = self.result(self.cli('next'))['recommendation']
        self.assertEqual(ready['action'], 'advance')
        self.assertEqual(ready['skill'], 'rtl-architecture')

    def test_skill_and_criterion_nodes_require_all_criteria(self):
        self.create_task()
        self.assertEqual(self.cli('skill', 'rtl-architecture', '--require', 'review', '--require', 'artifacts').returncode, 0)
        self.assertEqual(self.cli('criterion', 'review', '--done').returncode, 0)
        incomplete = self.cli('skill-done')
        self.assertEqual(incomplete.returncode, 2)
        self.assertIn('Skill criteria remain: artifacts', incomplete.stderr)
        self.assertEqual(self.cli('criterion', 'artifacts', '--done').returncode, 0)
        self.assertEqual(self.cli('skill-done').returncode, 0)

    def test_phase_node_rejects_skips_and_gates_review_on_fresh_check(self):
        self.create_task()
        skipped = self.cli('phase', 'implementation')
        self.assertEqual(skipped.returncode, 2)
        self.assertIn('advance one step at a time', skipped.stderr)
        self.assertEqual(self.cli('phase', 'design').returncode, 0)
        self.assertEqual(self.cli('phase', 'implementation').returncode, 0)
        self.assertEqual(self.cli('phase', 'verification').returncode, 0)
        blocked = self.cli('phase', 'review')
        self.assertEqual(blocked.returncode, 2)
        self.assertIn('missing current checks: simulation', blocked.stderr)

    def test_async_check_node_records_fresh_evidence(self):
        self.create_task()
        self.assertEqual(self.add_successful_simulation().returncode, 0)
        status = self.result(self.cli('status'))
        self.assertEqual(status['fresh_checks'], ['simulation'])
        self.assertEqual(status['issues'], [])

    def test_async_check_ignores_generated_eda_outputs(self):
        self.create_task()
        job_id = 'fedcba987654'
        self.assertEqual(self.cli('async-start', job_id, '--kind', 'simulation').returncode, 0)
        for relative in ('coverage/runs/job-1/result.fsdb', 'csrc/compile.out', '.fsm.sch.verilog.xml'):
            output = self.project / relative
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(b'generated output\n')
        self.assertEqual(self.cli('async-finish', job_id, '--exit-code', '0').returncode, 0)
        self.assertEqual(self.result(self.cli('status'))['fresh_checks'], ['simulation'])

    def test_status_json_escapes_undecodable_git_filenames(self):
        self.assertEqual(self.cli('status').returncode, 0)
        bad_name = os.fsencode(self.project) + b'/bad-\x8c-name.log'
        descriptor = os.open(bad_name, os.O_CREAT | os.O_WRONLY, 0o600)
        try:
            os.write(descriptor, b'legacy filename\n')
        finally:
            os.close(descriptor)
        subprocess.run(['git', 'add', '-A'], cwd=self.project, check=True)
        subprocess.run(['git', 'commit', '-qm', 'add byte filename'], cwd=self.project, check=True)
        command = self.cli('status')
        self.assertEqual(command.returncode, 0, command.stderr)
        status = self.result(command)
        self.assertTrue(any('\udc8c' in name for name in status['changed_files']))

    def test_async_check_node_marks_evidence_stale_when_sources_change(self):
        self.create_task()
        job_id = 'abcdef012345'
        self.assertEqual(self.cli('async-start', job_id, '--kind', 'simulation').returncode, 0)
        (self.project / 'rtl').mkdir()
        (self.project / 'rtl' / 'top.sv').write_text('module top; endmodule\n')
        self.assertEqual(self.cli('async-finish', job_id, '--exit-code', '0').returncode, 0)
        status = self.result(self.cli('status'))
        self.assertEqual(status['fresh_checks'], [])
        self.assertIn('Missing current check: simulation', status['issues'])

    def test_delegation_node_clears_running_count_when_failed(self):
        self.create_task()
        call_id = 'call-test-123'
        self.assertEqual(self.cli('delegate-start', call_id, '--agent', 'scout').returncode, 0)
        running = self.result(self.cli('status'))
        self.assertEqual(running['delegation_progress']['running'], 1)
        self.assertEqual(self.cli('delegate-end', call_id, '--failed').returncode, 0)
        closed = self.result(self.cli('status'))
        self.assertEqual(closed['delegation_progress']['running'], 0)
        self.assertEqual(closed['delegation_progress']['failed'], 1)
        self.assertFalse(any('Delegated task still running' in issue for issue in closed['issues']))

    def test_review_node_requires_review_artifacts(self):
        self.create_task()
        self.assertEqual(self.add_successful_simulation().returncode, 0)
        self.assertEqual(self.cli('task', 'rcc-regs', '--status', 'done').returncode, 0)
        for phase in ('design', 'implementation', 'verification', 'review'):
            self.assertEqual(self.cli('phase', phase).returncode, 0)
        missing = self.cli('review', 'p6')
        self.assertEqual(missing.returncode, 2)
        self.assertIn('Phase 6 review documents missing', missing.stderr)
        review_dir = self.project / 'reviews' / 'phase-6-review'
        review_dir.mkdir(parents=True)
        for name in ('code-review.md', 'design-review.md', 'improvements.md', 'design-note-rcc.md'):
            (review_dir / name).write_text('review artifact\n')
        self.assertEqual(self.cli('review', 'p6').returncode, 0)

    def test_finish_node_requires_current_check_done_phase_and_done_status(self):
        self.create_task()
        self.assertEqual(self.cli('finish').returncode, 3)
        self.assertEqual(self.add_successful_simulation().returncode, 0)
        self.assertEqual(self.cli('task', 'rcc-regs', '--status', 'done').returncode, 0)
        for phase in ('design', 'implementation', 'verification', 'review', 'done'):
            command = self.cli('phase', phase)
            self.assertEqual(command.returncode, 0, command.stderr)
        self.assertEqual(self.cli('finish', 'rcc-regs').returncode, 0)
        self.assertTrue(self.result(self.cli('status'))['ready'])


if __name__ == '__main__':
    unittest.main()
