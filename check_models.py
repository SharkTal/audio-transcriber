#!/usr/bin/env python3
"""
检查OpenAI可用模型的脚本
"""

import os
import sys
import openai

def check_available_models(api_key):
    """检查可用的模型"""
    try:
        client = openai.OpenAI(api_key=api_key)
        
        print("🔍 正在获取可用模型...")
        models = client.models.list()
        available_models = [model.id for model in models.data]
        
        print(f"\n📊 总共找到 {len(available_models)} 个模型")
        
        # 查找Whisper相关模型
        whisper_models = [m for m in available_models if 'whisper' in m.lower()]
        print(f"\n🎵 Whisper音频模型 ({len(whisper_models)} 个):")
        if whisper_models:
            for model in sorted(whisper_models):
                print(f"  ✅ {model}")
        else:
            print("  ❌ 未找到Whisper模型")
        
        # 查找音频相关模型
        audio_models = [m for m in available_models if any(word in m.lower() for word in ['audio', 'speech', 'tts'])]
        if audio_models:
            print(f"\n🔊 其他音频模型 ({len(audio_models)} 个):")
            for model in sorted(audio_models):
                if model not in whisper_models:
                    print(f"  ✅ {model}")
        
        # 显示常用模型的状态
        common_models = ['whisper-1', 'gpt-3.5-turbo', 'gpt-4', 'text-davinci-003']
        print(f"\n📋 常用模型可用性检查:")
        for model in common_models:
            status = "✅ 可用" if model in available_models else "❌ 不可用"
            print(f"  {model}: {status}")
        
        return whisper_models
        
    except Exception as e:
        print(f"❌ 获取模型列表失败: {e}")
        if "401" in str(e):
            print("🔑 请检查API密钥是否正确")
        elif "403" in str(e):
            print("🚫 账户权限不足或API密钥无效")
        return []

def suggest_solutions(whisper_models):
    """提供解决方案建议"""
    print(f"\n💡 解决方案建议:")
    
    if whisper_models:
        print(f"✅ 找到可用的Whisper模型，建议使用:")
        for model in whisper_models[:3]:  # 显示前3个
            print(f"   python simple_transcriber.py -m {model} audio.mp3")
    else:
        print("❌ 未找到Whisper模型，可能的原因:")
        print("   1. 免费试用账户可能没有Whisper访问权限")
        print("   2. 需要升级到付费账户")
        print("   3. 账户需要充值")
        print("   4. API密钥权限不足")
        
        print(f"\n🔧 建议尝试:")
        print("   1. 检查OpenAI账户状态: https://platform.openai.com/account/usage")
        print("   2. 确保账户有余额: https://platform.openai.com/account/billing")
        print("   3. 检查API密钥权限: https://platform.openai.com/api-keys")
        print("   4. 联系OpenAI支持获取帮助")

def main():
    """主函数"""
    print("🔍 OpenAI模型可用性检查工具")
    print("=" * 40)
    
    # 获取API密钥
    api_key = os.getenv('OPENAI_API_KEY')
    
    if len(sys.argv) > 1:
        api_key = sys.argv[1]
    
    if not api_key:
        print("❌ 未找到API密钥")
        print("\n使用方法:")
        print("1. 设置环境变量: export OPENAI_API_KEY='your-key'")
        print("2. 作为参数传入: python check_models.py 'your-key'")
        return
    
    print(f"🔑 使用API密钥: {api_key[:8]}...{api_key[-4:]}")
    
    # 检查模型
    whisper_models = check_available_models(api_key)
    
    # 提供建议
    suggest_solutions(whisper_models)
    
    print(f"\n" + "=" * 40)
    print("检查完成!")

if __name__ == "__main__":
    main()