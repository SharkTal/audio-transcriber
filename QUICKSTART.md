# 🎵 音频转录程序 - 快速开始指南

## 🚀 快速安装（推荐）

```bash
# 1. 设置虚拟环境和依赖
./setup_venv.sh

# 2. 激活虚拟环境
source venv/bin/activate

# 3. 设置API密钥
export OPENAI_API_KEY='your-openai-api-key'

# 4. 开始使用
python simple_transcriber.py your_audio.mp3
```

## 📋 程序版本选择

### 🌟 简化版转录器（推荐 - Python 3.13+）
- **文件**: `simple_transcriber.py`
- **优点**: 不依赖pydub，兼容性好，启动快
- **限制**: 单个文件25MB，不支持自动分割

```bash
python simple_transcriber.py audio.mp3
```

### 🔧 完整版转录器（需要pydub支持）
- **文件**: `audio_transcriber.py`
- **优点**: 支持音频分割，处理大文件，音频预处理
- **限制**: 在Python 3.13+可能有兼容性问题

```bash
python audio_transcriber.py audio.mp3
```

## 💡 使用示例

### 基本转录
```bash
# 转录音频为字幕
python simple_transcriber.py recording.mp3

# 指定输出文件
python simple_transcriber.py recording.mp3 -o my_subtitle.srt

# 使用特定API密钥
python simple_transcriber.py -k "sk-..." recording.mp3
```

### 查看音频信息
```bash
# 查看音频文件信息（大小、格式、是否符合API限制）
python simple_transcriber.py recording.mp3 --info
```

### 演示程序
```bash
# 运行演示程序，了解功能
python demo_simple.py
```

## 📁 支持的音频格式

✅ **推荐格式**
- MP3 (最常用)
- WAV (高质量)
- M4A (Apple设备)

✅ **其他支持格式**
- MP4 (视频音轨)
- AAC, OGG, FLAC

## 📐 文件大小限制

- **25MB以内**: 直接转录 ✅
- **25MB以上**: 需要分割文件 ⚠️

### 如何处理大文件

1. **使用音频编辑软件分割**:
   - Audacity (免费)
   - Adobe Audition
   - GarageBand (Mac)

2. **使用FFmpeg命令行**:
   ```bash
   # 分割为10分钟片段
   ffmpeg -i large_audio.mp3 -f segment -segment_time 600 -c copy output_%03d.mp3
   ```

## 🛠️ 故障排除

### Python 3.13 兼容性问题
```
ERROR: No module named 'audioop'
```
**解决方案**: 使用简化版转录器
```bash
python simple_transcriber.py audio.mp3
```

### 虚拟环境问题
```
ERROR: externally-managed-environment
```
**解决方案**: 使用虚拟环境
```bash
./setup_venv.sh
source venv/bin/activate
```

### API模型访问错误
```
Error code: 403 - Project does not have access to model 'whisper-1'
```
**原因**: 免费账户没有Whisper API访问权限
**解决方案**: 
1. 访问 https://platform.openai.com/account/billing
2. 添加付款方式并充值$5+
3. 等待几分钟后重试
```bash
# 检查可用模型
python check_models.py
# 查看详细指南
cat MODEL_ERROR_GUIDE.md
```

### API密钥问题
```
ERROR: No API key provided
```
**解决方案**: 设置环境变量或在命令行提供
```bash
export OPENAI_API_KEY='your-key'
# 或
python simple_transcriber.py -k 'your-key' audio.mp3
```

## 💰 费用说明

OpenAI Whisper API 按音频时长收费：
- 每分钟 $0.006 USD
- 10分钟音频约 $0.06 USD
- 1小时音频约 $0.36 USD

详细价格: https://openai.com/pricing

## 📞 获得帮助

```bash
# 查看帮助信息
python simple_transcriber.py --help

# 运行演示
python demo_simple.py

# 查看音频指南
cat audio_guidelines.md

# 查看详细文档  
cat README.md
```

## 🎯 最佳实践

1. **音频质量**: 清晰录音，减少噪音
2. **文件大小**: 控制在25MB以内
3. **格式选择**: 优先使用MP3或WAV
4. **语速**: 正常语速，避免过快或过慢
5. **环境**: 安静环境录音

---

**开始使用**: `python simple_transcriber.py your_audio.mp3` 🚀