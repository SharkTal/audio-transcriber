# 📁 文件管理系统说明

## 🗂️ 目录结构

```
speech-lab2/
├── audio/                    # 音频文件存储
│   └── *.mp4, *.mp3, *.wav  # 所有音频文件
├── subtitles/               # 字幕文件存储
│   ├── original/            # 原始转录字幕
│   ├── fixed/               # 修复后的字幕
│   └── exports/             # 导出的字幕文件
├── temp/                    # 临时文件
├── projects.json            # 项目管理数据
└── project_summary.json     # 项目摘要
```

## 🚀 使用方法

### 基本操作

```bash
# 查看项目状态
python file_manager.py --status

# 列出所有项目
python file_manager.py --list-projects

# 列出音频文件
python file_manager.py --list-audio

# 列出字幕文件
python file_manager.py --list-subtitles
```

### 添加文件

```bash
# 添加音频文件到项目
python file_manager.py --add-audio path/to/audio.mp4 --project-name my-project

# 添加原始字幕
python file_manager.py --add-subtitle path/to/subtitle.srt --project-name my-project --subtitle-type original

# 添加修复后的字幕
python file_manager.py --add-subtitle path/to/fixed.srt --project-name my-project --subtitle-type fixed

# 添加导出字幕
python file_manager.py --add-subtitle path/to/export.srt --project-name my-project --subtitle-type export
```

### 维护操作

```bash
# 清理临时文件
python file_manager.py --cleanup

# 导出项目摘要
python file_manager.py --export-summary
```

## 🎯 工作流程

### 1. 新项目流程

```bash
# 1. 添加音频文件
python file_manager.py --add-audio new_audio.mp4 --project-name project1

# 2. 转录音频（自动保存到 subtitles/original/）
python simple_transcriber.py audio/new_audio.mp4

# 3. 修复字幕时间轴
python fix_subtitle_timing.py subtitles/original/project1_original.srt

# 4. 添加修复后的字幕到管理系统
python file_manager.py --add-subtitle subtitles/original/project1_original_fixed.srt --project-name project1 --subtitle-type fixed
```

### 2. 批量处理

```bash
# 转录多个音频文件
for file in audio/*.mp4; do
    python simple_transcriber.py "$file"
done

# 批量修复字幕
for file in subtitles/original/*.srt; do
    python fix_subtitle_timing.py "$file"
done
```

## 📊 项目管理

### 项目状态

- **imported**: 已导入音频文件
- **transcribed**: 已完成转录
- **fixed**: 已修复字幕时间轴
- **exported**: 已导出最终字幕

### 自动化管理

文件管理器会自动：
- 📝 记录所有文件操作
- 🏷️ 维护项目元数据
- 📊 生成统计报告
- 🧹 管理临时文件

## 🔧 高级功能

### 自定义脚本

```python
from file_manager import FileManager

# 创建管理器
manager = FileManager()

# 获取项目信息
project = manager.get_project("project-name")

# 列出特定类型的字幕
fixed_subtitles = manager.list_subtitle_files("fixed")

# 获取统计信息
stats = manager.get_project_status()
```

### 集成转录工具

修改后的 `simple_transcriber.py` 现在会：
- 🎯 自动将字幕保存到正确的目录
- 📁 遵循文件夹结构约定
- 🏷️ 使用标准的命名规则

## 💡 最佳实践

1. **命名规范**：
   - 项目名称使用小写和连字符
   - 音频文件保持原始名称
   - 字幕文件自动添加类型后缀

2. **版本管理**：
   - `original/`: 保存原始转录结果
   - `fixed/`: 保存修复时间轴的版本
   - `exports/`: 保存最终导出的字幕

3. **定期维护**：
   - 定期清理临时文件
   - 导出项目摘要作为备份
   - 检查项目状态和完整性

## 🛠️ 故障排除

### 常见问题

1. **文件重复**: 系统会自动处理重名文件，添加序号
2. **路径错误**: 使用相对路径，确保在项目根目录运行
3. **权限问题**: 确保对目录有写权限

### 数据恢复

如果 `projects.json` 丢失：
```bash
# 重新初始化项目（会重新扫描文件）
python file_manager.py --init
```

---

**提示**: 使用 `python file_manager.py --help` 查看所有可用选项！