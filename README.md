# beets-lyrics-manager

A beets plugin for automatically managing lyrics files (.lrc) when importing music files and synchronizing lyrics files when moving songs.

[中文文档](README_CN.md) | [English](README.md)

## Features

- **Copy lyrics on import**: Automatically find and copy lyrics files (.lrc) with the same name when importing music files
- **Synchronize on move**: Automatically move corresponding lyrics files when using beets to move music files
- **Rename lyrics**: Automatically rename lyrics files according to new music file names
- **Support multiple operations**: Support all beets file operations including copy, move, link, hardlink, reflink
- **Unified processing logic**: All lyrics file operations use unified methods to ensure consistent behavior and error handling
- **Configurable**: Support custom lyrics file extensions and other options

## Installation

### Method 1: Install from PyPI (Recommended)

```bash
pip install beets-lyrics-manager
```

This is the most recommended installation method as it installs the plugin directly from PyPI.

### Method 2: Install from source

```bash
git clone https://github.com/yourusername/beets-lyrics-manager.git
cd beets-lyrics-manager
pip install -e .
```

This method installs the plugin from the source code, which is useful for development or when you want the latest version.

### Uninstall

```bash
# If installed from PyPI or source
pip uninstall beets-lyrics-manager
```

### Verify installation

After installation, check if beets can find the plugin:

```bash
beet config -e
```

If you see `lyricsmanager` in the plugins list, the installation was successful.

## Configuration

Add the following to your beets configuration file (usually `~/.config/beets/config.yaml`):

```yaml
plugins:
  - lyricsmanager

# Optional: Custom configuration
lyricsmanager:
  # Supported lyrics file extensions (default: [.lrc])
  extensions: [.lrc, .txt]
  
  # Whether to copy lyrics files on import (default: true)
  copy_lyrics: true
  
  # Whether to move lyrics files on move (default: true)
  move_lyrics: true
```

## Usage

After installing and configuring the plugin, it will work automatically:

### Import music files

```bash
beet import /path/to/music/directory
```

If there are .lrc files with the same name next to music files, the plugin will automatically copy the lyrics files to the target directory.

### Move music files

```bash
beet move artist:"Artist Name"
```

When music files are moved, the corresponding lyrics files will also be moved to the new location.

### Copy music files

```bash
beet copy artist:"Artist Name" /new/destination
```

Lyrics files will also be copied to the new location.

## How it works

The plugin listens to the following beets events and uses unified lyrics file processing logic:

- `item_imported`: Copy lyrics files on import
- `item_moved`: Synchronize and move lyrics files on move
- `item_copied`: Copy lyrics files on copy
- `item_linked`: Copy lyrics files on link
- `item_hardlinked`: Copy lyrics files on hardlink
- `item_reflinked`: Copy lyrics files on reflink

All operations are handled through the unified `_handle_lyrics_operation` method to ensure consistent behavior and error handling.

## Public API reference (Plugin + Developer API)

This project exposes **one public “component”**: the beets plugin class `LyricsManagerPlugin` in `beetsplug/lyricsmanager.py`.

In normal usage, you **do not call methods directly**—beets calls the event handlers for you. For testing or custom scripting, the helper methods are also usable as a small “developer API”.

### Configuration keys (public)

Configure under the `lyricsmanager:` section in your beets config:

- **`lyricsmanager.extensions`**: List of lyrics extensions to search, in order.
  - **Type**: list of strings
  - **Default**: `['.lrc']`
  - **Example**: `extensions: [.lrc, .txt]`
- **`lyricsmanager.copy_lyrics`**: Whether to copy lyrics on copy/link/hardlink/reflink operations (and on import handler).
  - **Type**: boolean
  - **Default**: `true`
- **`lyricsmanager.move_lyrics`**: Whether to move lyrics on move operations.
  - **Type**: boolean
  - **Default**: `true`

### Event handlers (public integration points)

The plugin registers the following listeners:

- **`item_imported` → `on_item_imported(lib, item)`**
  - If `copy_lyrics` is true, tries to find a matching lyrics file and copy it to the destination next to the imported music file (same directory, same stem, lyrics suffix preserved).
- **`item_moved` → `on_item_moved(item, source, destination)`**
  - If `move_lyrics` is true, moves the matching lyrics file from `source` side to `destination` side.
- **`item_copied` → `on_item_copied(item, source, destination)`**
  - If `copy_lyrics` is true, copies the matching lyrics file from `source` side to `destination` side.
- **`item_linked` / `item_hardlinked` / `item_reflinked`**
  - Implemented as “copy lyrics” semantics when `copy_lyrics` is true.

### Helper methods (developer API)

#### `LyricsManagerPlugin.find_lyrics_file(music_path) -> pathlib.Path | None`

Find the first existing lyrics file next to `music_path`, using configured `extensions` in order.

- **Parameters**: `music_path` (bytes/str/Path-like accepted; internally normalized)
- **Returns**: a `Path` to the found lyrics file, or `None`

Example:

```python
from pathlib import Path
from beetsplug.lyricsmanager import LyricsManagerPlugin

p = LyricsManagerPlugin()
p.config['extensions'].set(['.lrc', '.txt'])
p.lyrics_extensions = list(p.config['extensions'].as_str_seq())

print(p.find_lyrics_file(Path('/music/song1.mp3')))  # /music/song1.lrc (if exists)
```

#### `LyricsManagerPlugin.get_lyrics_destination(music_path, lyrics_path) -> pathlib.Path`

Compute the destination lyrics path for a given destination music path and a source lyrics path.

- **Rule**: destination directory and stem come from `music_path`; suffix comes from `lyrics_path`.

Example:

```python
from pathlib import Path
from beetsplug.lyricsmanager import LyricsManagerPlugin

p = LyricsManagerPlugin()
music_dst = Path('/library/Artist/Album/01 - Song.flac')
lyrics_src = Path('/downloads/Song.lrc')
print(p.get_lyrics_destination(music_dst, lyrics_src))
# /library/Artist/Album/01 - Song.lrc
```

## File matching rules

The plugin looks for lyrics files with the same name as music files:

- Music file: `song.mp3` → Look for: `song.lrc`
- Music file: `album_track.flac` → Look for: `album_track.lrc`

Supports multiple extensions, searched in the order specified in the configuration.

## Logging

The plugin records detailed operation logs:

- `INFO` level: Successfully copied/moved lyrics files, formatted as "Operation type lyrics file: source path -> target path"
- `DEBUG` level: Detailed operation information, including cases where lyrics files already exist
- `ERROR` level: Error information for failed operations, including specific error reasons

Use `beet -v` to view detailed logs.

## Examples

Suppose you have the following file structure:

```
/music/
  ├── song1.mp3
  ├── song1.lrc
  ├── song2.flac
  └── song2.lrc
```

After running `beet import /music`:

```
/beets_library/
  ├── Artist/
  │   └── Album/
  │       ├── 01 - Song1.mp3
  │       ├── 01 - Song1.lrc
  │       ├── 02 - Song2.flac
  │       └── 02 - Song2.lrc
```

## Troubleshooting

### Lyrics files are not copied/moved

1. Check if the lyrics file has the same name as the music file (except for the extension)
2. Check if the lyrics file extension is in the configured `extensions` list
3. Check if the plugin is loaded correctly: `beet config -e`
4. Use `beet -v` to view detailed logs
5. Check if the configuration items `copy_lyrics` and `move_lyrics` are set to `true`

### Permission errors

Ensure beets has permission to read source lyrics files and write to target directories.

### Log information

- If you see "Lyrics file already in correct location" DEBUG message, it means the lyrics file is already in the correct location and no operation is needed
- If you see "Failed to copy/move lyrics file" ERROR message, check file permissions and disk space

## Contributing

Issues and Pull Requests are welcome!

## License

MIT License

## Acknowledgments

- Inspired by the design approach of [beets-extrafiles](https://github.com/Holzhaus/beets-extrafiles) plugin
- Based on the [beets](https://beets.io/) plugin development framework 