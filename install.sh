#!/bin/bash

# Get the absolute path of the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
GIPPO_PATH="$SCRIPT_DIR/gippo.py"

# Ensure the script is executable
chmod +x "$GIPPO_PATH"

# Define the local bin directory
LOCAL_BIN="$HOME/.local/bin"
mkdir -p "$LOCAL_BIN"

# Create a symlink
ln -sf "$GIPPO_PATH" "$LOCAL_BIN/gippo"

echo "Success! 'gippo' has been installed to $LOCAL_BIN/gippo."
echo ""
echo "Make sure $LOCAL_BIN is in your PATH."
echo "You can add this to your .bashrc or .zshrc:"
echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
echo ""
echo "Dependency Check:"
if ! command -v wl-copy &> /dev/null; then
    echo "Warning: 'wl-copy' not found. Please install 'wl-clipboard' for clipboard support."
fi
