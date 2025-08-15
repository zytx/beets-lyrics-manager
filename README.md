# beets-lyrics-manager

一个beets插件，用于在导入音乐文件时自动管理歌词文件（.lrc），并在移动歌曲时同步移动歌词文件。

## 功能特性

- **导入时复制歌词**: 在导入音乐文件时，自动查找同名的歌词文件（.lrc）并复制到目标目录
- **移动时同步**: 当使用beets移动音乐文件时，自动移动对应的歌词文件
- **重命名歌词**: 根据新的音乐文件名自动重命名歌词文件
- **支持多种操作**: 支持复制、移动、链接、硬链接、重链接等所有beets文件操作
- **统一处理逻辑**: 所有歌词文件操作使用统一的方法，确保一致的行为和错误处理
- **可配置**: 支持自定义歌词文件扩展名和其他选项

## 安装

### 方法1: 使用pip安装（推荐）

```bash
git clone https://github.com/yourusername/beets-lyrics-manager.git
cd beets-lyrics-manager
pip install -e .
```

这是最推荐的安装方式，因为它会正确地将插件安装到 beets 的 namespace package 中。

### 方法2: 使用安装脚本

```bash
git clone https://github.com/yourusername/beets-lyrics-manager.git
cd beets-lyrics-manager
python install.py
```

### 方法3: 手动安装

将 `beetsplug/lyricsmanager.py` 文件复制到你的beets插件目录中：

```bash
# 查找beets插件目录
python -c "import beets; print(beets.__file__)"
# 然后将插件文件复制到 beets/plugins/ 目录
cp beetsplug/lyricsmanager.py /path/to/beets/plugins/
```

### 卸载

```bash
# 如果使用pip安装
pip uninstall beets-lyrics-manager

# 如果使用安装脚本
python install.py uninstall
```

### 验证安装

安装完成后，检查beets是否能找到插件：

```bash
beet config -e
```

如果看到 `lyricsmanager` 在插件列表中，说明安装成功。

## 配置

在你的beets配置文件（通常是 `~/.config/beets/config.yaml`）中添加：

```yaml
plugins:
  - lyricsmanager

# 可选：自定义配置
lyricsmanager:
  # 支持的歌词文件扩展名（默认: [.lrc]）
  extensions: [.lrc, .txt]
  
  # 是否在导入时复制歌词文件（默认: true）
  copy_lyrics: true
  
  # 是否在移动时移动歌词文件（默认: true）
  move_lyrics: true
```

## 使用方法

安装并配置插件后，它会自动工作：

### 导入音乐文件

```bash
beet import /path/to/music/directory
```

如果音乐文件旁边有同名的.lrc文件，插件会自动复制歌词文件到目标目录。

### 移动音乐文件

```bash
beet move artist:"Artist Name"
```

当音乐文件被移动时，对应的歌词文件也会被移动到新位置。

### 复制音乐文件

```bash
beet copy artist:"Artist Name" /new/destination
```

歌词文件也会被复制到新位置。

## 工作原理

插件监听以下beets事件，并使用统一的歌词文件处理逻辑：

- `item_imported`: 导入时复制歌词文件
- `item_moved`: 移动时同步移动歌词文件
- `item_copied`: 复制时复制歌词文件
- `item_linked`: 链接时复制歌词文件
- `item_hardlinked`: 硬链接时复制歌词文件
- `item_reflinked`: 重链接时复制歌词文件

所有操作都通过统一的 `_handle_lyrics_operation` 方法处理，确保一致的行为和错误处理。

## 文件匹配规则

插件会查找与音乐文件同名的歌词文件：

- 音乐文件: `song.mp3` → 查找: `song.lrc`
- 音乐文件: `album_track.flac` → 查找: `album_track.lrc`

支持多个扩展名，按配置顺序查找。

## 日志

插件会记录详细的操作日志：

- `INFO` 级别: 成功复制/移动歌词文件，格式为 "操作类型 lyrics file: 源路径 -> 目标路径"
- `DEBUG` 级别: 详细的操作信息，包括歌词文件已存在的情况
- `ERROR` 级别: 操作失败的错误信息，包含具体的错误原因

使用 `beet -v` 查看详细日志。

## 示例

假设你有以下文件结构：

```
/music/
  ├── song1.mp3
  ├── song1.lrc
  ├── song2.flac
  └── song2.lrc
```

运行 `beet import /music` 后：

```
/beets_library/
  ├── Artist/
  │   └── Album/
  │       ├── 01 - Song1.mp3
  │       ├── 01 - Song1.lrc
  │       ├── 02 - Song2.flac
  │       └── 02 - Song2.lrc
```

## 故障排除

### 歌词文件没有被复制/移动

1. 检查歌词文件是否与音乐文件同名（除了扩展名）
2. 检查歌词文件扩展名是否在配置的 `extensions` 列表中
3. 检查插件是否正确加载：`beet config -e`
4. 使用 `beet -v` 查看详细日志
5. 检查配置项 `copy_lyrics` 和 `move_lyrics` 是否设置为 `true`

### 权限错误

确保beets有权限读取源歌词文件和写入目标目录。

### 日志信息

- 如果看到 "Lyrics file already in correct location" 的DEBUG信息，说明歌词文件已经在正确位置，无需操作
- 如果看到 "Failed to copy/move lyrics file" 的ERROR信息，检查文件权限和磁盘空间

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 致谢

- 参考了 [beets-extrafiles](https://github.com/Holzhaus/beets-extrafiles) 插件的设计思路
- 基于 [beets](https://beets.io/) 插件开发框架 