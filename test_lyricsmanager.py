#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for the beets lyrics manager plugin.
"""

import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch

# Import the plugin
from beetsplug.lyricsmanager import LyricsManagerPlugin


def create_test_files(test_dir):
    """Create test music and lyrics files."""
    # Create test music files
    music_files = [
        "song1.mp3",
        "song2.flac",
        "album_track.wav"
    ]
    
    # Create test lyrics files
    lyrics_files = [
        "song1.lrc",
        "song2.lrc",
        "album_track.lrc"
    ]
    
    for file in music_files + lyrics_files:
        file_path = test_dir / file
        file_path.write_text(f"Test content for {file}")
    
    return music_files, lyrics_files


def test_find_lyrics_file():
    """Test finding lyrics files."""
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        music_files, lyrics_files = create_test_files(temp_path)
        
        plugin = LyricsManagerPlugin()
        
        # Test finding existing lyrics file
        music_path = temp_path / "song1.mp3"
        lyrics_path = plugin.find_lyrics_file(music_path)
        assert lyrics_path == temp_path / "song1.lrc"
        
        # Test finding non-existing lyrics file
        music_path = temp_path / "nonexistent.mp3"
        lyrics_path = plugin.find_lyrics_file(music_path)
        assert lyrics_path is None


def test_get_lyrics_destination():
    """Test getting lyrics destination path."""
    plugin = LyricsManagerPlugin()
    
    # Test basic path conversion
    music_path = Path("/music/artist/album/song.mp3")
    lyrics_path = Path("/music/artist/album/song.lrc")
    dest_path = plugin.get_lyrics_destination(music_path, lyrics_path)
    
    expected = Path("/music/artist/album/song.lrc")
    assert dest_path == expected
    
    # Test with different music filename
    music_path = Path("/music/artist/album/01 - Song.mp3")
    dest_path = plugin.get_lyrics_destination(music_path, lyrics_path)
    
    expected = Path("/music/artist/album/01 - Song.lrc")
    assert dest_path == expected


def test_plugin_initialization():
    """Test plugin initialization."""
    plugin = LyricsManagerPlugin()
    
    # Check default configuration
    assert '.lrc' in plugin.lyrics_extensions
    assert plugin.copy_lyrics is True
    assert plugin.move_lyrics is True


def test_configuration():
    """Test plugin configuration."""
    # Mock configuration
    mock_config = Mock()
    mock_config.get.return_value.as_str_seq.return_value = ['.lrc', '.txt']
    mock_config.get.return_value.get.return_value = True
    
    with patch('beetsplug.lyricsmanager.BeetsPlugin.__init__'):
        plugin = LyricsManagerPlugin()
        plugin.config = mock_config
        
        # Test custom extensions
        plugin.lyrics_extensions = plugin.config.get('extensions', ['.lrc']).as_str_seq()
        assert '.lrc' in plugin.lyrics_extensions
        assert '.txt' in plugin.lyrics_extensions


def main():
    """Run all tests."""
    print("Running lyrics manager plugin tests...")
    
    try:
        test_find_lyrics_file()
        print("✓ test_find_lyrics_file passed")
        
        test_get_lyrics_destination()
        print("✓ test_get_lyrics_destination passed")
        
        test_plugin_initialization()
        print("✓ test_plugin_initialization passed")
        
        test_configuration()
        print("✓ test_configuration passed")
        
        print("\nAll tests passed! 🎉")
        
    except Exception as e:
        print(f"✗ Test failed: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main()) 