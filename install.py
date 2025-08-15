#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Installation script for beets lyrics manager plugin.
"""

import os
import sys
import shutil
from pathlib import Path


def get_beets_plugin_dir():
    """Get the beets plugin directory."""
    # Try to find beets plugin directory
    possible_paths = [
        # User's home directory
        Path.home() / ".config" / "beets" / "plugins",
        # System-wide installation
        Path("/usr/local/lib/python3.*/site-packages/beetsplug"),
        Path("/usr/lib/python3.*/site-packages/beetsplug"),
        # Virtual environment
        Path(sys.prefix) / "lib" / "python3.*" / "site-packages" / "beetsplug",
    ]
    
    for path in possible_paths:
        if path.exists():
            return path
    
    # If not found, create in user's home directory
    user_plugin_dir = Path.home() / ".config" / "beets" / "plugins"
    user_plugin_dir.mkdir(parents=True, exist_ok=True)
    return user_plugin_dir


def install_plugin():
    """Install the lyrics manager plugin."""
    print("Installing beets lyrics manager plugin...")
    
    # Get plugin directory
    plugin_dir = get_beets_plugin_dir()
    print(f"Plugin directory: {plugin_dir}")
    
    # Copy plugin file
    plugin_file = Path("beetsplug/lyricsmanager.py")
    if not plugin_file.exists():
        print("Error: Plugin file not found!")
        return False
    
    dest_file = plugin_dir / "lyricsmanager.py"
    shutil.copy2(plugin_file, dest_file)
    print(f"✓ Copied plugin to: {dest_file}")
    
    # Create __init__.py if it doesn't exist
    init_file = plugin_dir / "__init__.py"
    if not init_file.exists():
        init_file.write_text("# beetsplug namespace package\n")
        print(f"✓ Created __init__.py")
    
    print("\nInstallation completed!")
    print("\nNext steps:")
    print("1. Add 'lyricsmanager' to your plugins list in ~/.config/beets/config.yaml")
    print("2. Optionally configure the plugin settings")
    print("3. Test with: beet config -e")
    
    return True


def uninstall_plugin():
    """Uninstall the lyrics manager plugin."""
    print("Uninstalling beets lyrics manager plugin...")
    
    plugin_dir = get_beets_plugin_dir()
    plugin_file = plugin_dir / "lyricsmanager.py"
    
    if plugin_file.exists():
        plugin_file.unlink()
        print(f"✓ Removed plugin file: {plugin_file}")
    else:
        print("Plugin file not found, nothing to remove.")
    
    print("\nUninstallation completed!")
    print("Remember to remove 'lyricsmanager' from your plugins list in config.yaml")


def main():
    """Main function."""
    if len(sys.argv) > 1 and sys.argv[1] == "uninstall":
        uninstall_plugin()
    else:
        install_plugin()


if __name__ == "__main__":
    main() 