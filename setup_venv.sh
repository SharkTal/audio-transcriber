#!/bin/bash

echo "🔧 设置Python虚拟环境"
echo "========================"

# 检查是否已有虚拟环境
if [ -d "venv" ]; then
    echo "✅ 虚拟环境已存在"
else
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    echo "✅ 虚拟环境创建完成"
fi

# 激活虚拟环境
echo "🚀 激活虚拟环境..."
source venv/bin/activate

# 升级pip
echo "📈 升级pip..."
pip install --upgrade pip

# 安装依赖
echo "📚 安装项目依赖..."
pip install openai pydub requests

# 检查安装结果
if [ $? -eq 0 ]; then
    echo "✅ 依赖安装成功！"
    
    # 显示安装的包
    echo "📦 已安装的包："
    pip list | grep -E "(openai|pydub|requests)"
    
    echo ""
    echo "🎉 虚拟环境设置完成！"
    echo ""
    echo "使用方法："
    echo "1. 激活虚拟环境: source venv/bin/activate"
    echo "2. 设置API密钥: export OPENAI_API_KEY='your-key'"
    echo "3. 运行程序: python audio_transcriber.py audio.mp3"
    echo "4. 退出环境: deactivate"
else
    echo "❌ 依赖安装失败"
    echo "请检查网络连接或手动安装"
fi