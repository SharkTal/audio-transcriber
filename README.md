# 🎵 音频转录为字幕程序

一个简单高效的音频转录工具，使用OpenAI Whisper API将音频文件转换为带时间轴的字幕文件。

## ✨ 主要特性

- 🎵 支持多种音频格式（MP3, WAV, M4A, MP4等）
- 🕒 自动生成精确的时间轴
- 📝 智能文本分割和标点添加
- 🔧 自动修复长分段字幕
- 📁 完整的文件管理系统
- 🚀 一键式转录体验

## 🚀 快速开始

### 1. 安装依赖

```bash
# 使用pip安装
pip install openai

# 或者运行安装脚本
./install.sh
```

### 2. 设置API密钥

```bash
export OPENAI_API_KEY='your-api-key-here'
```

### 3. 转录音频

```bash
# 基本使用
python simple_transcriber.py audio.mp3

# 指定输出文件
python simple_transcriber.py audio.mp3 -o subtitle.srt

# 使用特定模型
python simple_transcriber.py audio.mp3 -m whisper-1
```

## 📁 核心文件说明

### 主程序
- [`simple_transcriber.py`](simple_transcriber.py) - 主要转录程序，集成自动修复功能
- [`text_processor.py`](text_processor.py) - 智能文本处理和分段
- [`file_manager.py`](file_manager.py) - 文件管理和项目追踪

### 工具程序
- [`perfect_subtitle_fix.py`](perfect_subtitle_fix.py) - 完美字幕修复工具
- [`check_models.py`](check_models.py) - 检查可用的API模型

### 配置和文档
- [`requirements.txt`](requirements.txt) - Python依赖列表
- [`install.sh`](install.sh) - 安装脚本
- [`setup_venv.sh`](setup_venv.sh) - 虚拟环境设置脚本

## 🎯 功能特点

### 自动字幕修复
程序会自动检测转录结果的质量：
- ✅ 如果API返回完整的时间段信息，直接使用
- 🔧 如果缺少时间轴，自动调用智能修复算法
- 📏 自动分割长段落为合适的短段（平均3秒/段）
- 🎯 智能添加标点符号和合理分段

### 文件管理
- 📂 自动创建规范的目录结构
- 📝 记录转录历史和元数据
- 🔍 支持项目追踪和文件组织

## 📊 使用示例

### 基本转录
```bash
# 转录音频文件
python simple_transcriber.py interview.mp3

# 输出: interview.srt (带时间轴的字幕文件)
```

### 修复现有字幕
```bash
# 修复长分段的字幕文件
python perfect_subtitle_fix.py long_subtitle.srt -l 15

# 输出: long_subtitle_perfect.srt (优化后的短分段字幕)
```

### 检查模型可用性
```bash
# 查看你的账户可以使用哪些模型
python check_models.py
```

## 🔧 高级配置

### 自定义分段长度
```bash
# 生成更短的字幕段落（12字符/段）
python perfect_subtitle_fix.py subtitle.srt -l 12

# 生成较长的字幕段落（25字符/段）
python perfect_subtitle_fix.py subtitle.srt -l 25
```

### 使用特定模型
```bash
# 使用whisper-1模型（推荐）
python simple_transcriber.py audio.mp3 -m whisper-1

# 使用gpt-4o-transcribe模型（需要更高权限）
python simple_transcriber.py audio.mp3 -m gpt-4o-transcribe
```

## 🆘 常见问题

### API权限错误
如果遇到模型访问错误：
1. 访问 https://platform.openai.com/account/billing
2. 添加付款方式并充值至少 $5
3. 等待几分钟让权限生效
4. 重新运行程序

### 音频文件太大
- OpenAI API限制：25MB
- 解决方案：使用音频编辑软件压缩或分割音频
- 推荐格式：MP3, 64kbps, 单声道

### Python版本兼容性
- 推荐：Python 3.8+
- 已测试：Python 3.13+
- 不依赖：pydub, ffmpeg等复杂依赖

## 💰 费用参考

- Whisper API: $0.006/分钟
- 10分钟音频: 约 $0.06
- 1小时音频: 约 $0.36
- 最小充值: $5（够用很久）

## 📋 项目结构

```
speech-lab2/
├── simple_transcriber.py      # 主转录程序
├── text_processor.py          # 文本处理
├── file_manager.py            # 文件管理
├── perfect_subtitle_fix.py    # 字幕修复工具
├── check_models.py            # 模型检查
├── requirements.txt           # 依赖列表
├── install.sh                 # 安装脚本
├── audio/                     # 音频文件目录
│   └── (音频文件)
├── subtitles/                 # 字幕文件目录
│   ├── original/              # 原始字幕
│   ├── fixed/                 # 修复后字幕
│   └── exports/               # 导出字幕
└── docs/                      # 文档目录
```

## 🎉 更新日志

### v2.0 (当前版本)
- ✅ 集成自动字幕修复功能
- ✅ 移除复杂依赖（pydub, ffmpeg）
- ✅ 优化项目结构，删除冗余文件
- ✅ 改进错误处理和模型回退机制
- ✅ 完善的文件管理系统

### v1.0
- ✅ 基本音频转录功能
- ✅ 支持多种音频格式
- ✅ SRT字幕文件生成

## 📞 支持

如有问题，请：
1. 查看 [`MODEL_ERROR_GUIDE.md`](MODEL_ERROR_GUIDE.md) 解决常见错误
2. 查看 [`QUICKSTART.md`](QUICKSTART.md) 快速开始指南
3. 运行 `python check_models.py` 检查配置

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件。

---

⭐ **享受一键式音频转录的便利！** ⭐

## 功能特点

- 🎵 支持多种音频格式（MP3、WAV、M4A、AAC、OGG、FLAC等）
- ⏱️ 生成带精确时间轴的字幕
- 📝 支持多种字幕格式（SRT、VTT、JSON、TXT）
- 🔧 智能音频分割，处理长音频文件
- 🎚️ 音频预处理和优化
- 📊 字幕统计和分析功能

## 安装依赖

### 方法1: 使用虚拟环境（推荐）

1. 确保你的系统已安装Python 3.7+

2. 运行设置脚本：
```bash
./setup_venv.sh
```

3. 激活虚拟环境：
```bash
source venv/bin/activate
```

### 方法2: 手动设置虚拟环境

1. 创建虚拟环境：
```bash
python3 -m venv venv
```

2. 激活虚拟环境：
```bash
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```

### 方法3: 系统级安装（不推荐）

如果你确定要系统级安装，可以使用：
```bash
pip install --user -r requirements.txt
```

3. 安装FFmpeg（用于音频处理）：

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
下载FFmpeg并添加到系统PATH中：https://ffmpeg.org/download.html

## 配置

### OpenAI API密钥

你需要获取OpenAI API密钥才能使用转录功能：

1. 访问 https://platform.openai.com/api-keys
2. 创建新的API密钥
3. 设置环境变量或在命令行中提供密钥

**设置环境变量（推荐）:**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

**或者在命令行中直接提供:**
```bash
python audio_transcriber.py -k "your-api-key-here" audio_file.mp3
```

## 使用方法

### 激活虚拟环境（如果使用）

每次使用前需要激活虚拟环境：
```bash
source venv/bin/activate
```

### 基本用法

**推荐：使用简化版转录器（适用于Python 3.13+）**
```bash
source venv/bin/activate  # 激活虚拟环境
python simple_transcriber.py audio_file.mp3
```

**完整版转录器（需要pydub支持）**

转录音频文件为SRT字幕：
```bash
python audio_transcriber.py audio_file.mp3
```

**如果遇到pydub兼容性问题（Python 3.13+），请使用简化版：**
```bash
python simple_transcriber.py audio_file.mp3
```

指定输出文件：
```bash
python simple_transcriber.py audio_file.mp3 -o output_subtitle.srt
```

使用特定的API密钥：
```bash
python simple_transcriber.py -k "your-api-key" audio_file.mp3
# 或使用完整版
python audio_transcriber.py -k "your-api-key" audio_file.mp3
```

### 音频预处理

查看音频文件信息：
```bash
python audio_processor.py audio_file.mp3 --info
```

转换音频格式为MP3：
```bash
python audio_processor.py audio_file.wav --convert -o converted.mp3
```

优化音频质量：
```bash
python audio_processor.py audio_file.mp3 --optimize -o optimized.wav
```

### 字幕处理

将JSON格式转换为SRT：
```bash
python subtitle_generator.py subtitle_data.json --format srt
```

合并短字幕段落：
```bash
python subtitle_generator.py subtitle.srt --merge --format srt
```

分割长字幕段落：
```bash
python subtitle_generator.py subtitle.srt --split --format srt
```

查看字幕统计信息：
```bash
python subtitle_generator.py subtitle.srt --stats
```

## 程序化使用

### 基本转录示例

```python
from audio_transcriber import AudioTranscriber

# 创建转录器
transcriber = AudioTranscriber(api_key="your-api-key")

# 转录音频文件
subtitle_path = transcriber.transcribe_audio("audio_file.mp3")
print(f"字幕已生成: {subtitle_path}")
```

### 高级使用示例

```python
from audio_transcriber import AudioTranscriber
from audio_processor import AudioPreprocessor
from subtitle_generator import SubtitleGenerator

# 1. 预处理音频
processor = AudioPreprocessor()
optimized_audio = processor.optimize_for_transcription("input_audio.wav")

# 2. 转录音频
transcriber = AudioTranscriber(api_key="your-api-key")
subtitle_path = transcriber.transcribe_audio(optimized_audio)

# 3. 后处理字幕
generator = SubtitleGenerator()
generator.load_from_srt(subtitle_path)

# 合并短段落和分割长段落
generator.merge_short_segments(min_duration=2.0)
generator.split_long_segments(max_duration=8.0)

# 生成多种格式
generator.generate_srt("final_subtitle.srt")
generator.generate_vtt("final_subtitle.vtt")
generator.generate_json("final_subtitle.json")

# 查看统计信息
stats = generator.get_statistics()
print(f"字幕统计: {stats}")
```

## 文件结构

```
speech-lab2/
├── simple_transcriber.py   # 简化版转录器（推荐）
├── audio_transcriber.py    # 主转录程序（完整版）
├── audio_processor.py      # 音频预处理模块
├── subtitle_generator.py   # 字幕生成器
├── quick_start.py          # 快速开始脚本
├── setup_venv.sh           # 虚拟环境设置脚本
├── install.sh              # 安装脚本
├── config_template.py      # 配置文件模板
├── requirements.txt        # Python依赖
├── pyproject.toml         # 项目配置
├── README.md              # 使用说明
├── example.py             # 使用示例
└── test_transcriber.py    # 测试脚本
```

## 支持的音频格式

- MP3
- WAV
- M4A
- AAC
- OGG
- FLAC
- WMA
- MP4（音频）
- MOV（音频）
- AVI（音频）

## 支持的字幕格式

- **SRT** - SubRip字幕格式（最常用）
- **VTT** - WebVTT格式（用于网页）
- **JSON** - 结构化数据格式
- **TXT** - 纯文本格式

## 技术细节

### 音频分割策略

对于超过25MB或10分钟的音频文件，程序会自动：
1. 将音频分割为10分钟的片段
2. 分别转录每个片段
3. 合并转录结果，保持时间轴连续性

### API使用优化

- 自动重试机制
- 请求间隔控制，避免API限制
- 错误处理和日志记录
- 临时文件自动清理

### 字幕质量优化

- 智能合并过短的字幕段落
- 分割过长的字幕段落
- 时间轴精度保持到毫秒级
- 支持多语言字符编码

## 常见问题

### Q: 为什么转录很慢？
A: 程序需要将音频上传到OpenAI服务器进行处理，速度取决于网络连接和音频长度。长音频文件会被分割处理，这会增加总时间。

### Q: 转录准确度如何？
A: 准确度取决于音频质量。建议：
- 使用清晰的录音
- 减少背景噪音
- 确保说话人声音清晰

### Q: 支持哪些语言？
A: OpenAI Whisper支持多种语言的自动检测和转录，包括中文、英文、日文等。

### Q: Python 3.13 兼容性问题？
A: Python 3.13 中 audioop 模块被移除，导致 pydub 无法正常工作。解决方案：
- 使用简化版转录器：`python simple_transcriber.py audio.mp3`
- 或安装兼容版本：`pip install pyaudioop`（如果可用）
- 简化版转录器功能完整，推荐使用

### Q: 文件大小限制？
A: OpenAI API单个文件限制25MB。程序会自动分割大文件。

### Q: 费用如何计算？
A: OpenAI按音频时长收费。详见：https://openai.com/pricing

## 许可证

此项目仅供学习和研究使用。请遵守OpenAI API的使用条款。

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。

## 更新日志

### v1.0.0
- 初始版本发布
- 支持基本音频转录功能
- 支持多种字幕格式输出
- 包含音频预处理功能