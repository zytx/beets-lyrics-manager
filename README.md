# beets-lyrics-manager

一个beets插件，用于在导入音乐文件时自动管理歌词文件（.lrc），并在移动歌曲时同步移动歌词文件。

## 功能特性

- **导入时复制歌词**: 在导入音乐文件时，自动查找同名的歌词文件（.lrc）并复制到目标目录
- **移动时同步**: 当使用beets移动音乐文件时，自动移动对应的歌词文件
- **重命名歌词**: 根据新的音乐文件名自动重命名歌词文件
- **支持多种操作**: 支持复制、移动、链接、硬链接、重链接等所有beets文件操作
- **可配置**: 支持自定义歌词文件扩展名和其他选项

## 安装

### 方法1: 从源码安装

```bash
git clone https://github.com/yourusername/beets-lyrics-manager.git
cd beets-lyrics-manager
pip install -e .
```

### 方法2: 直接复制插件文件

将 `beetsplug/lyricsmanager.py` 文件复制到你的beets插件目录中。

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

插件监听以下beets事件：

- `item_imported`: 导入时复制歌词文件
- `before_item_moved`: 移动前记录歌词文件位置
- `item_moved`: 移动时同步移动歌词文件
- `item_copied`: 复制时复制歌词文件
- `item_linked`: 链接时复制歌词文件
- `item_hardlinked`: 硬链接时复制歌词文件
- `item_reflinked`: 重链接时复制歌词文件

## 文件匹配规则

插件会查找与音乐文件同名的歌词文件：

- 音乐文件: `song.mp3` → 查找: `song.lrc`
- 音乐文件: `album_track.flac` → 查找: `album_track.lrc`

支持多个扩展名，按配置顺序查找。

## 日志

插件会记录详细的操作日志：

- `INFO` 级别: 成功复制/移动歌词文件
- `DEBUG` 级别: 详细的操作信息
- `ERROR` 级别: 操作失败的错误信息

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

### 权限错误

确保beets有权限读取源歌词文件和写入目标目录。

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 致谢

- 参考了 [beets-extrafiles](https://github.com/Holzhaus/beets-extrafiles) 插件的设计思路
- 基于 [beets](https://beets.io/) 插件开发框架 