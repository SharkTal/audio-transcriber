#!/bin/bash

# 音频转录程序安装脚本

echo "===========================================" 
echo "音频转录程序安装脚本"
echo "==========================================="

# 检查Python版本
echo "检查Python版本..."
python3 --version
if [ $? -ne 0 ]; then
    echo "错误: 未找到Python3，请先安装Python 3.7或更高版本"
    exit 1
fi

# 检查pip
echo "检查pip..."
python3 -m pip --version
if [ $? -ne 0 ]; then
    echo "错误: 未找到pip，请先安装pip"
    exit 1
fi

# 创建虚拟环境
echo "创建Python虚拟环境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ 虚拟环境已创建"
else
    echo "✅ 虚拟环境已存在"
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 升级pip
echo "升级pip..."
python -m pip install --upgrade pip

# 安装Python依赖
echo "安装Python依赖包..."
python -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Python依赖安装成功"
else
    echo "❌ Python依赖安装失败"
    echo "请手动运行以下命令:"
    echo "  source venv/bin/activate"
    echo "  pip install -r requirements.txt"
    exit 1
fi

# 检查FFmpeg
echo "检查FFmpeg..."
ffmpeg -version > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ FFmpeg已安装"
else
    echo "⚠️  FFmpeg未安装，音频处理功能可能受限"
    echo "请安装FFmpeg:"
    echo "  macOS: brew install ffmpeg"
    echo "  Ubuntu: sudo apt install ffmpeg"
    echo "  Windows: 下载并安装 https://ffmpeg.org/download.html"
fi

# 创建配置文件
if [ ! -f "config.py" ]; then
    echo "创建配置文件..."
    cp config_template.py config.py
    echo "✅ 配置文件已创建: config.py"
    echo "请编辑 config.py 文件，添加你的OpenAI API密钥"
else
    echo "✅ 配置文件已存在: config.py"
fi

# 运行基础测试
echo "运行基础测试..."
python test_transcriber.py

if [ $? -eq 0 ]; then
    echo "✅ 基础测试通过"
else
    echo "⚠️  基础测试有问题，但程序应该仍然可用"
fi

echo "==========================================="
echo "安装完成!"
echo ""
echo "下一步:"
echo "1. 激活虚拟环境: source venv/bin/activate"
echo "2. 编辑 config.py 文件，添加你的OpenAI API密钥"
echo "3. 或者设置环境变量: export OPENAI_API_KEY='your-key'"
echo "4. 运行程序: python audio_transcriber.py your_audio.mp3"
echo ""
echo "查看使用说明: cat README.md"
echo "=========================================="