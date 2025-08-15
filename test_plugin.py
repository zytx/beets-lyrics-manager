#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple test script to verify the plugin can be loaded.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from beetsplug.lyricsmanager import LyricsManagerPlugin
    print("✓ Plugin imported successfully")
    
    # Try to create an instance
    plugin = LyricsManagerPlugin()
    print("✓ Plugin instance created successfully")
    
    # Check configuration
    print(f"✓ Lyrics extensions: {plugin.lyrics_extensions}")
    print(f"✓ Copy lyrics: {plugin.copy_lyrics}")
    print(f"✓ Move lyrics: {plugin.move_lyrics}")
    
    print("\n🎉 Plugin test passed!")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1) 