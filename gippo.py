#!/usr/bin/env python3
import os
import sys
import subprocess
import shutil
from pathlib import Path

# Configuration
CONFIG_DIR = Path.home() / ".config" / "gippo"
TOKEN_FILE = CONFIG_DIR / "token"
LOCAL_BIN = Path.home() / ".local" / "bin"

def ensure_config_dir():
    """Ensure the config directory exists with correct permissions."""
    if not CONFIG_DIR.exists():
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        CONFIG_DIR.chmod(0o700)

def update_token(token: str):
    """Save the GitHub token to the local storage."""
    ensure_config_dir()
    TOKEN_FILE.write_text(token.strip())
    TOKEN_FILE.chmod(0o600)
    print(f"Token updated successfully in {TOKEN_FILE}.")

def get_token() -> str:
    """Retrieve the stored GitHub token."""
    if not TOKEN_FILE.exists():
        print("Error: No GitHub token stored yet. Use 'update <token>' first.")
        sys.exit(1)
    return TOKEN_FILE.read_text().strip()

def check_and_install_dependency(cmd: str, package_name: str):
    """Check if a dependency is installed and offer to install it."""
    if shutil.which(cmd):
        return True
    
    print(f"\nWarning: '{cmd}' is not found but is required for this action.")
    print(f"I can try to install '{package_name}' for you, or you can do it manually.")
    
    choice = input(f"Would you like me to install '{package_name}' using sudo? [y/N]: ").lower()
    
    if choice == 'y':
        print(f"Attempting to install {package_name}...")
        try:
            # We assume a Debian-based system (apt) for now as requested.
            # In a more advanced version, we could detect the package manager.
            subprocess.run(["sudo", "apt", "update"], check=True)
            subprocess.run(["sudo", "apt", "install", "-y", package_name], check=True)
            print(f"Successfully installed {package_name}!")
            return True
        except subprocess.CalledProcessError:
            print(f"Failed to install {package_name}. Please install it manually.")
            sys.exit(1)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            sys.exit(1)
    else:
        print(f"Please install '{package_name}' manually and try again.")
        sys.exit(1)

def copy_to_clipboard():
    """Copy the stored GitHub token to the Wayland clipboard."""
    # Ensure wl-copy is available
    check_and_install_dependency("wl-copy", "wl-clipboard")
    
    token = get_token()
    try:
        # Using wl-copy for Wayland
        subprocess.run(["wl-copy"], input=token.encode(), check=True)
        print("Token copied to clipboard!")
    except subprocess.CalledProcessError as e:
        print(f"Error copying to clipboard: {e}")
        sys.exit(1)

def display_token():
    """Print the stored GitHub token to the terminal."""
    token = get_token()
    print(f"GitHub Token: {token}")

def rename_command(new_name: str):
    """Rename the current command to something else for security or personalization."""
    # current script path
    script_path = Path(__file__).resolve()
    current_invocation = sys.argv[0]
    
    # Determine the old link if it exists in LOCAL_BIN
    old_command_name = Path(current_invocation).name
    
    if old_command_name == new_name:
        print(f"The command is already named '{new_name}'.")
        return

    new_bin_path = LOCAL_BIN / new_name
    
    # Create LOCAL_BIN if it doesn't exist
    LOCAL_BIN.mkdir(parents=True, exist_ok=True)
    
    # Check if the new name already exists
    if new_bin_path.exists():
        print(f"Error: A command named '{new_name}' already exists in {LOCAL_BIN}.")
        sys.exit(1)
        
    try:
        # Create the new symlink
        new_bin_path.symlink_to(script_path)
        print(f"Success! Your assistant has been renamed to '{new_name}'.")
        print(f"From now on, use: {new_name}")
        
        # Remove the old symlink if it was in LOCAL_BIN
        old_link = LOCAL_BIN / old_command_name
        if old_link.is_symlink() and old_link.resolve() == script_path:
            old_link.unlink()
            print(f"Note: The old name '{old_command_name}' has been disabled for security.")
            
        print("\n(If your shell doesn't recognize the new name immediately, try running 'hash -r' or opening a new terminal.)")
    except Exception as e:
        print(f"Error during rename: {e}")
        sys.exit(1)

def show_help(cmd_name: str):
    """Display help information for the command."""
    help_text = f"""
{cmd_name} - Your tech-savvy personal assistant for GitHub secrets.

Usage:
  {cmd_name} cp             Copy the stored token to the clipboard.
  {cmd_name} update <token> Update (or create) the stored GitHub token.
  {cmd_name} display        Display the stored GitHub token.
  {cmd_name} rename <name>  Rename this command for security/personalization.
  {cmd_name}                Show this help message.

Features:
  - Securely stores GitHub tokens with 600 permissions.
  - Automatically handles missing dependencies.
  - Wayland-ready clipboard support.
"""
    print(help_text.strip())

def main():
    cmd_name = Path(sys.argv[0]).name
    if len(sys.argv) < 2:
        show_help(cmd_name)
        sys.exit(0)

    command = sys.argv[1].lower()

    if command == "cp":
        copy_to_clipboard()
    elif command == "update":
        if len(sys.argv) < 3:
            print(f"Error: Please provide a GitHub token. Usage: {cmd_name} update <token>")
            sys.exit(1)
        token = sys.argv[2]
        update_token(token)
    elif command == "display":
        display_token()
    elif command == "rename":
        if len(sys.argv) < 3:
            print(f"Error: Please provide a new name. Usage: {cmd_name} rename <new_name>")
            sys.exit(1)
        new_name = sys.argv[2]
        rename_command(new_name)
    elif command in ["help", "--help", "-h"]:
        show_help(cmd_name)
    else:
        print(f"Error: Unknown command '{command}'.")
        show_help(cmd_name)
        sys.exit(1)

if __name__ == "__main__":
    main()
#https://github.com/settings/tokens/new
