# gippo - GitHub Token Local Manager

A simple CLI tool for managing GitHub tokens locally on Wayland.

## Features
- **`gippo cp`**: Copy the stored token to the clipboard.
- **`gippo update <token>`**: Save/update the GitHub token locally.
- **`gippo display`**: Print the stored token.
- **`gippo`**: Show help message.

## Installation

1. **Prerequisites**: Ensure you have `wl-clipboard` installed for Wayland clipboard support:
   ```bash
   sudo apt install wl-clipboard  # For Debian/Ubuntu
   sudo pacman -S wl-clipboard    # For Arch Linux
   sudo dnf install wl-clipboard   # For Fedora
   ```

2. **Run the installation script**:
   ```bash
   ./install.sh
   ```

3. **Verify PATH**: Ensure `~/.local/bin` is in your `PATH`.
   If not, add this to your `~/.bashrc` or `~/.zshrc`:
   ```bash
   export PATH="$HOME/.local/bin:$PATH"
   ```

## Security
Tokens are stored in `~/.config/gippo/token` with restricted permissions (`600`).
Only your user can read/write the file.
