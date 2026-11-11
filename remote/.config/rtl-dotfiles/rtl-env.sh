# Sourced from the user's shell by install-remote.sh.
export RTL_DOTFILES_ROOT="${RTL_DOTFILES_ROOT:-$HOME/.local/share/rtl-dotfiles}"
export RTL_PROJECT_ROOT="${RTL_PROJECT_ROOT:-$HOME/work/rtl}"
case ":$PATH:" in
  *":$HOME/.local/bin:"*) ;;
  *) export PATH="$HOME/.local/bin:$PATH" ;;
esac
