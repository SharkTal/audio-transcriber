"""
简化版音频转录器
不依赖pydub，适用于Python 3.13+
"""

import os
import json
import logging
import tempfile
import time
from typing import List, Dict, Optional
from pathlib import Path

import openai


class SimpleAudioTranscriber:
    """简化版音频转录器，不依赖pydub"""
    
    def __init__(self, api_key: str, model: str = "gpt-4o-transcribe"):
        """
        初始化转录器
        
        Args:
            api_key: OpenAI API密钥
            model: 使用的模型，默认为gpt-4o-transcribe
        """
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model
        self.max_file_size = 25 * 1024 * 1024  # 25MB，OpenAI API限制
        
        # 设置日志
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
        # 验证模型可用性
        self._verify_model_access()
    
    def _verify_model_access(self):
        """验证模型访问权限"""
        try:
            # 尝试列出可用模型来验证访问权限
            models = self.client.models.list()
            available_models = [model.id for model in models.data]
            
            if self.model not in available_models:
                self.logger.warning(f"模型 {self.model} 不在可用模型列表中")
                self.logger.info(f"可用的转录模型: {[m for m in available_models if any(word in m.lower() for word in ['transcribe', 'whisper', 'audio'])]}")
                
                # 尝试找到可用的转录模型
                transcribe_models = [m for m in available_models if any(word in m.lower() for word in ['transcribe', 'whisper', 'audio'])]
                if transcribe_models:
                    # 优先选择whisper-1，因为它经过验证可用
                    if "whisper-1" in transcribe_models:
                        self.model = "whisper-1"
                        self.logger.info(f"自动切换到验证可用的模型: {self.model}")
                    else:
                        self.model = transcribe_models[0]
                        self.logger.info(f"自动切换到模型: {self.model}")
                else:
                    self.logger.warning("未找到可用的转录模型，将使用默认模型尝试")
                    
        except Exception as e:
            self.logger.warning(f"无法验证模型访问权限: {e}")
            self.logger.info("将使用默认模型继续")
    
    def _create_timed_segments(self, text: str, total_duration: float) -> List[Dict]:
        """
        将文本智能分割为带时间轴的字幕段落
        
        Args:
            text: 完整的转录文本
            total_duration: 音频总时长（秒）
            
        Returns:
            包含时间信息的字幕段落列表
        """
        if not text or total_duration <= 0:
            return [{'start': 0.0, 'end': 0.0, 'text': text}]
        
        # 按标点符号分割文本
        import re
        sentences = re.split(r'[。！？；.!?;]', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if not sentences:
            return [{'start': 0.0, 'end': total_duration, 'text': text}]
        
        segments = []
        total_chars = sum(len(s) for s in sentences)
        current_time = 0.0
        
        for i, sentence in enumerate(sentences):
            # 根据字符数估算这个句子的时长
            char_ratio = len(sentence) / total_chars if total_chars > 0 else 1.0 / len(sentences)
            segment_duration = total_duration * char_ratio
            
            # 确保每个段落至少1秒，最多15秒
            segment_duration = max(1.0, min(15.0, segment_duration))
            
            start_time = current_time
            end_time = min(current_time + segment_duration, total_duration)
            
            # 如果是最后一个段落，确保结束时间是总时长
            if i == len(sentences) - 1:
                end_time = total_duration
            
            segments.append({
                'start': start_time,
                'end': end_time,
                'text': sentence
            })
            
            current_time = end_time
        
        return segments
    
    def _create_advanced_segments(self, text: str, total_duration: float) -> List[Dict]:
        """
        使用高级算法创建字幕段落（集成文本处理）
        
        Args:
            text: 完整的转录文本
            total_duration: 音频总时长（秒）
            
        Returns:
            包含时间信息的字幕段落列表
        """
        if not text or total_duration <= 0:
            return [{'start': 0.0, 'end': 0.0, 'text': text}]
        
        try:
            # 导入文本处理器
            from text_processor import TextProcessor
            processor = TextProcessor()
            
            self.logger.info("使用高级字幕处理功能")
            
            # 智能分段
            segments_text = processor.smart_segment(text, target_length=35)
            
            if not segments_text:
                return [{'start': 0.0, 'end': total_duration, 'text': text}]
            
            # 分配时间
            segments = []
            total_chars = sum(len(s) for s in segments_text)
            current_time = 0.0
            
            for i, segment_text in enumerate(segments_text):
                # 根据字符数和语速估算时长
                char_ratio = len(segment_text) / total_chars if total_chars > 0 else 1.0 / len(segments_text)
                
                # 基础时长分配
                base_duration = total_duration * char_ratio
                
                # 调整时长（最少1.5秒，最多12秒）
                segment_duration = max(1.5, min(12.0, base_duration))
                
                # 根据文本复杂度微调
                if len(segment_text) > 40:  # 长文本
                    segment_duration *= 1.2
                elif len(segment_text) < 15:  # 短文本
                    segment_duration *= 0.8
                
                start_time = current_time
                end_time = min(current_time + segment_duration, total_duration)
                
                # 最后一个段落确保结束时间正确
                if i == len(segments_text) - 1:
                    end_time = total_duration
                
                segments.append({
                    'start': start_time,
                    'end': end_time,
                    'text': segment_text
                })
                
                current_time = end_time
            
            self.logger.info(f"高级处理完成，生成 {len(segments)} 个段落")
            return segments
            
        except ImportError:
            self.logger.warning("无法导入文本处理器，使用基础分割")
            return self._create_timed_segments(text, total_duration)
        except Exception as e:
            self.logger.error(f"高级字幕处理失败: {e}，使用基础分割")
            return self._create_timed_segments(text, total_duration)
    
    def check_file_size(self, audio_path: str) -> bool:
        """检查文件大小是否符合API限制"""
        file_size = os.path.getsize(audio_path)
        return file_size <= self.max_file_size
    
    def transcribe_audio_file(self, audio_path: str) -> Dict:
        """
        转录单个音频文件
        
        Args:
            audio_path: 音频文件路径
            
        Returns:
            转录结果
        """
        self.logger.info(f"开始转录音频文件: {audio_path}")
        
        # 检查文件大小
        if not self.check_file_size(audio_path):
            file_size_mb = os.path.getsize(audio_path) / 1024 / 1024
            self.logger.warning(f"文件大小 {file_size_mb:.1f}MB 超过25MB限制，可能需要分割")
        
        try:
            with open(audio_path, 'rb') as audio_file:
                # 根据模型选择合适的响应格式
                if "gpt-4o" in self.model:
                    # gpt-4o 模型只支持 json 或 text 格式
                    transcript = self.client.audio.transcriptions.create(
                        model=self.model,
                        file=audio_file,
                        response_format="json"
                    )
                    # 对于 gpt-4o 模型，segments 可能不直接可用
                    return {
                        'text': transcript.text if hasattr(transcript, 'text') else str(transcript),
                        'segments': [],  # gpt-4o 可能不提供详细的时间段信息
                        'duration': 0,
                        'language': getattr(transcript, 'language', 'unknown')
                    }
                else:
                    # whisper 模型支持 verbose_json 格式
                    transcript = self.client.audio.transcriptions.create(
                        model=self.model,
                        file=audio_file,
                        response_format="verbose_json",
                        timestamp_granularities=["segment"]
                    )
                    return {
                        'text': transcript.text,
                        'segments': transcript.segments if hasattr(transcript, 'segments') else [],
                        'duration': transcript.duration if hasattr(transcript, 'duration') else 0,
                        'language': getattr(transcript, 'language', 'unknown')
                    }
            
        except Exception as e:
            error_msg = str(e)
            
            # 处理模型不可用的错误
            if "model_not_found" in error_msg or "does not have access to model" in error_msg or "invalid model" in error_msg:
                self.logger.error(f"❌ 模型 {self.model} 不可用")
                
                # 如果不是whisper-1，尝试自动回退到whisper-1
                if self.model != "whisper-1":
                    self.logger.info("尝试自动回退到 whisper-1 模型...")
                    try:
                        with open(audio_path, 'rb') as audio_file:
                            transcript = self.client.audio.transcriptions.create(
                                model="whisper-1",
                                file=audio_file,
                                response_format="verbose_json",
                                timestamp_granularities=["segment"]
                            )
                        
                        self.logger.info("✅ 回退到 whisper-1 成功!")
                        self.model = "whisper-1"  # 更新当前模型
                        return {
                            'text': transcript.text,
                            'segments': transcript.segments if hasattr(transcript, 'segments') else [],
                            'duration': transcript.duration if hasattr(transcript, 'duration') else 0,
                            'language': transcript.language if hasattr(transcript, 'language') else 'unknown'
                        }
                    except Exception as fallback_error:
                        self.logger.error(f"回退到 whisper-1 也失败: {fallback_error}")
                
                print(f"\n🚨 模型访问错误")
                print(f"你的OpenAI账户无法访问 '{self.model}' 模型")
                print(f"\n💡 可能的原因:")
                print(f"1. gpt-4o-transcribe 可能需要更高的账户权限")
                print(f"2. 该模型可能需要付费账户或更高级订阅")
                print(f"3. 账户可能没有该模型的访问权限")
                print(f"\n🛠️  建议尝试:")
                print(f"1. 使用 whisper-1 模型: python simple_transcriber.py -m whisper-1 audio.mp4")
                print(f"2. 检查可用模型: python check_models.py")
                print(f"3. 确认账户余额: https://platform.openai.com/account/billing")
                print(f"4. 联系OpenAI支持获取gpt-4o-transcribe访问权限")
                
                return {
                    'text': '',
                    'segments': [],
                    'duration': 0,
                    'error': f"模型 {self.model} 不可用。请检查你的OpenAI账户权限。查看 MODEL_ERROR_GUIDE.md 获取详细解决方案。"
                }
            
            self.logger.error(f"转录音频文件失败: {audio_path}, 错误: {error_msg}")
            return {
                'text': '',
                'segments': [],
                'duration': 0,
                'error': error_msg
            }
    
    def generate_srt(self, segments: List[Dict], output_path: str):
        """
        生成SRT格式的字幕文件
        
        Args:
            segments: 转录段落列表
            output_path: 输出文件路径
        """
        def format_time(seconds: float) -> str:
            """将秒数转换为SRT时间格式"""
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            secs = seconds % 60
            return f"{hours:02d}:{minutes:02d}:{secs:06.3f}".replace('.', ',')
        
        with open(output_path, 'w', encoding='utf-8') as f:
            for i, segment in enumerate(segments, 1):
                start_time = format_time(segment['start'])
                end_time = format_time(segment['end'])
                text = segment['text']
                
                f.write(f"{i}\n")
                f.write(f"{start_time} --> {end_time}\n")
                f.write(f"{text}\n\n")
    
    def transcribe_to_subtitle(self, audio_path: str, output_path: Optional[str] = None, 
                              use_file_manager: bool = True) -> str:
        """
        转录音频文件为字幕
        
        Args:
            audio_path: 输入音频文件路径
            output_path: 输出字幕文件路径（可选）
            use_file_manager: 是否使用文件管理系统
            
        Returns:
            输出字幕文件路径
        """
        self.logger.info(f"开始转录音频文件: {audio_path}")
        
        # 设置输出路径
        if output_path is None:
            audio_file = Path(audio_path)
            if use_file_manager:
                # 使用文件管理系统的目录结构
                output_path = f"subtitles/original/{audio_file.stem}_original.srt"
            else:
                output_path = str(audio_file.with_suffix('.srt'))
        
        # 转录音频文件
        result = self.transcribe_audio_file(audio_path)
        
        if 'error' in result:
            raise Exception(f"转录失败: {result['error']}")
        
        # 生成字幕段落
        segments = []
        if result['segments'] and len(result['segments']) > 0:
            # 如果有详细的时间段信息，直接使用
            for segment in result['segments']:
                segments.append({
                    'start': segment['start'],
                    'end': segment['end'],
                    'text': segment['text'].strip()
                })
        else:
            # 如果没有时间段信息，需要智能分割文本并估算时间
            text = result['text'].strip()
            if text:
                # 尝试估算音频时长（如果没有提供）
                estimated_duration = result.get('duration', 0)
                if estimated_duration <= 0:
                    # 根据文本长度估算时长（中文大约4-5个字/秒）
                    estimated_duration = max(len(text) / 4.5, 10.0)  # 最少10秒
                    self.logger.info(f"估算音频时长: {estimated_duration:.1f}秒")
                
                # 使用高级字幕修复功能
                segments = self._create_advanced_segments(text, estimated_duration)
            else:
                segments = [{
                    'start': 0.0,
                    'end': result.get('duration', 10.0),
                    'text': text
                }]
        
        # 生成SRT字幕文件
        self.generate_srt(segments, output_path)
        
        self.logger.info(f"转录完成，字幕文件已保存到: {output_path}")
        return output_path
    
    def get_audio_info(self, audio_path: str) -> Dict:
        """
        获取音频文件基本信息
        
        Args:
            audio_path: 音频文件路径
            
        Returns:
            音频信息字典
        """
        file_size = os.path.getsize(audio_path)
        file_ext = Path(audio_path).suffix.lower()
        
        return {
            'file_path': audio_path,
            'file_size': file_size,
            'file_size_mb': round(file_size / 1024 / 1024, 2),
            'format': file_ext,
            'api_compatible': file_size <= self.max_file_size
        }


def main():
    """主函数，提供命令行接口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='简化版音频转录为字幕')
    parser.add_argument('audio_file', nargs='?', help='输入音频文件路径')
    parser.add_argument('-o', '--output', help='输出字幕文件路径')
    parser.add_argument('-k', '--api-key', help='OpenAI API密钥')
    parser.add_argument('-m', '--model', default='gpt-4o-transcribe', help='使用的模型')
    parser.add_argument('--info', action='store_true', help='只显示音频文件信息')
    parser.add_argument('--list-models', action='store_true', help='列出可用模型')
    
    args = parser.parse_args()
    
    # 获取API密钥
    api_key = args.api_key or os.getenv('OPENAI_API_KEY')
    if not api_key and not args.info and not args.list_models:
        print("错误：请提供OpenAI API密钥，使用 -k 参数或设置 OPENAI_API_KEY 环境变量")
        return
    
    # 列出可用模型
    if args.list_models:
        if not api_key:
            print("错误：需要API密钥来查看可用模型")
            return
            
        try:
            client = openai.OpenAI(api_key=api_key)
            models = client.models.list()
            available_models = [model.id for model in models.data]
            whisper_models = [m for m in available_models if 'whisper' in m.lower()]
            
            print("可用的Whisper模型:")
            if whisper_models:
                for model in whisper_models:
                    print(f"  - {model}")
            else:
                print("  未找到Whisper模型")
                
            print(f"\n当前默认模型: {args.model}")
            print(f"模型是否可用: {'Yes' if args.model in available_models else 'No'}")
            
        except Exception as e:
            print(f"获取模型列表失败: {e}")
        return
    
    # 检查输入文件是否存在
    if not args.audio_file and not args.list_models:
        print("错误：请提供音频文件路径")
        return
        
    if args.audio_file and not os.path.exists(args.audio_file):
        print(f"错误：音频文件不存在: {args.audio_file}")
        return
    
    # 创建转录器
    transcriber = SimpleAudioTranscriber(api_key or "dummy", args.model)
    
    # 显示音频信息
    audio_info = transcriber.get_audio_info(args.audio_file)
    print("音频文件信息:")
    for key, value in audio_info.items():
        print(f"  {key}: {value}")
    
    if args.info:
        return
    
    if not audio_info['api_compatible']:
        print(f"\n警告：文件大小 {audio_info['file_size_mb']}MB 超过25MB限制")
        print("建议使用视频编辑软件将音频分割为较小的片段")
        response = input("是否继续尝试转录？(y/N): ")
        if response.lower() != 'y':
            return
    
    try:
        output_path = transcriber.transcribe_to_subtitle(args.audio_file, args.output)
        print(f"\n转录完成！字幕文件已保存到: {output_path}")
        
        # 显示字幕预览
        print("\n字幕预览:")
        with open(output_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:12]  # 显示前12行
            for line in lines:
                print(f"  {line.rstrip()}")
            if len(lines) >= 12:
                print("  ...")
                
    except Exception as e:
        print(f"转录失败: {str(e)}")


if __name__ == "__main__":
    main()