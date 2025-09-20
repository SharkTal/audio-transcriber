#!/usr/bin/env python3
"""
文本预处理工具
处理没有标点符号的转录文本，智能添加标点和分段
"""

import re
from typing import List

class TextProcessor:
    """文本处理器"""
    
    def __init__(self):
        # 常见的句子结束词汇
        self.sentence_endings = [
            '了', '啊', '吧', '呢', '哦', '呀', '的',
            '是', '有', '要', '会', '能', '可以', '应该',
            '不', '没', '别', '请', '让', '给', '把'
        ]
        
        # 疑问词
        self.question_words = [
            '什么', '为什么', '怎么', '如何', '哪里', '哪个', 
            '谁', '多少', '几个', '吗', '呢'
        ]
        
        # 连接词
        self.connectors = [
            '因为', '所以', '但是', '不过', '然后', '接着',
            '而且', '另外', '还有', '除了', '如果', '虽然'
        ]
    
    def add_punctuation(self, text: str) -> str:
        """
        为没有标点的文本智能添加标点符号
        
        Args:
            text: 原始文本
            
        Returns:
            添加标点后的文本
        """
        if not text:
            return text
        
        # 移除可能存在的多余空格
        text = re.sub(r'\s+', '', text)
        
        result = []
        i = 0
        current_sentence = ""
        
        while i < len(text):
            char = text[i]
            current_sentence += char
            
            # 检查是否应该在这里添加标点
            if self._should_add_punctuation(text, i, current_sentence):
                # 确定标点类型
                if self._is_question(current_sentence):
                    current_sentence += "？"
                else:
                    current_sentence += "。"
                
                result.append(current_sentence.strip())
                current_sentence = ""
            
            i += 1
        
        # 处理最后一个句子
        if current_sentence.strip():
            if not current_sentence.endswith(('。', '？', '！')):
                current_sentence += "。"
            result.append(current_sentence.strip())
        
        return ''.join(result)
    
    def _should_add_punctuation(self, text: str, pos: int, current_sentence: str) -> bool:
        """判断是否应该在当前位置添加标点"""
        if len(current_sentence) < 8:  # 太短的句子不分割
            return False
        
        if len(current_sentence) > 50:  # 太长的句子强制分割
            return True
        
        # 检查当前位置的上下文
        if pos >= len(text) - 1:  # 文本结尾
            return True
        
        # 检查是否遇到句子结束词
        for ending in self.sentence_endings:
            if current_sentence.endswith(ending):
                # 检查下一个词是否是新句子的开始
                next_chars = text[pos+1:pos+6] if pos+1 < len(text) else ""
                if self._is_sentence_start(next_chars):
                    return True
        
        # 检查是否遇到连接词，可能需要分句
        for connector in self.connectors:
            if pos + len(connector) < len(text):
                next_word = text[pos+1:pos+1+len(connector)]
                if next_word == connector and len(current_sentence) > 15:
                    return True
        
        return False
    
    def _is_question(self, sentence: str) -> bool:
        """判断句子是否是疑问句"""
        for word in self.question_words:
            if word in sentence:
                return True
        return False
    
    def _is_sentence_start(self, text: str) -> bool:
        """判断文本是否可能是句子开头"""
        if not text:
            return False
        
        # 常见的句子开头词汇
        start_words = [
            '目前', '现在', '这', '那', '我们', '他们', '它们',
            '如果', '因为', '所以', '但是', '然后', '接着',
            '华为', '张', '向', '尊敬', '听说', '你看'
        ]
        
        for word in start_words:
            if text.startswith(word):
                return True
        
        return False
    
    def smart_segment(self, text: str, target_length: int = 30) -> List[str]:
        """
        智能分段，将长文本分成合适长度的段落
        
        Args:
            text: 输入文本
            target_length: 目标段落长度
            
        Returns:
            分段后的文本列表
        """
        if len(text) <= target_length:
            return [text]
        
        # 首先添加标点符号
        punctuated_text = self.add_punctuation(text)
        
        # 按标点符号分割
        sentences = re.split(r'[。？！]', punctuated_text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # 合并短句，分割长句
        result = []
        current_segment = ""
        
        for sentence in sentences:
            # 如果当前段落加上新句子不会太长，就合并
            if len(current_segment + sentence) <= target_length * 1.5:
                if current_segment:
                    current_segment += sentence + "。"
                else:
                    current_segment = sentence + "。"
            else:
                # 保存当前段落
                if current_segment:
                    result.append(current_segment.rstrip('。'))
                
                # 如果这个句子本身太长，需要进一步分割
                if len(sentence) > target_length:
                    sub_segments = self._split_long_sentence(sentence, target_length)
                    result.extend(sub_segments)
                    current_segment = ""
                else:
                    current_segment = sentence + "。"
        
        # 添加最后一个段落
        if current_segment:
            result.append(current_segment.rstrip('。'))
        
        return result
    
    def _split_long_sentence(self, sentence: str, target_length: int) -> List[str]:
        """分割过长的句子"""
        if len(sentence) <= target_length:
            return [sentence]
        
        result = []
        current_pos = 0
        
        while current_pos < len(sentence):
            end_pos = min(current_pos + target_length, len(sentence))
            
            # 尝试在合适的位置断句
            if end_pos < len(sentence):
                # 向前查找合适的断点
                for i in range(end_pos, max(current_pos + target_length // 2, end_pos - 10), -1):
                    if sentence[i] in ['的', '了', '在', '有', '是', '和', '与', '或']:
                        end_pos = i + 1
                        break
            
            segment = sentence[current_pos:end_pos].strip()
            if segment:
                result.append(segment)
            
            current_pos = end_pos
        
        return result

from typing import List, Optional

def process_subtitle_text(input_text: str, estimated_duration: Optional[float] = None) -> List[str]:
    """
    处理字幕文本，添加标点和适当分段
    
    Args:
        input_text: 输入的原始文本
        estimated_duration: 估算的音频时长
        
    Returns:
        处理后的文本
    """
    processor = TextProcessor()
    
    # 智能分段（每段约25-35字符）
    segments = processor.smart_segment(input_text, target_length=30)
    
    return segments

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='文本预处理工具')
    parser.add_argument('input_file', help='输入的SRT文件或文本文件')
    parser.add_argument('-o', '--output', help='输出文件路径')
    parser.add_argument('-d', '--duration', type=float, help='音频时长（秒）')
    
    args = parser.parse_args()
    
    # 读取输入文件
    with open(args.input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 如果是SRT文件，提取文本内容
    if args.input_file.endswith('.srt'):
        lines = content.strip().split('\n')
        text_lines = []
        for line in lines:
            line = line.strip()
            if not line.isdigit() and '-->' not in line and line:
                text_lines.append(line)
        input_text = ' '.join(text_lines)
    else:
        input_text = content
    
    print(f"📝 原始文本长度: {len(input_text)} 字符")
    
    # 处理文本
    segments = process_subtitle_text(input_text, args.duration)
    
    print(f"📊 分段结果: {len(segments)} 个段落")
    
    # 生成输出
    if args.output:
        output_path = args.output
    else:
        output_path = args.input_file.replace('.srt', '_processed.txt')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for i, segment in enumerate(segments, 1):
            f.write(f"{i}. {segment}\n")
    
    print(f"✅ 处理完成，输出文件: {output_path}")
    
    # 显示预览
    print(f"\n📖 预览:")
    for i, segment in enumerate(segments[:5], 1):
        print(f"  {i}. {segment}")
    if len(segments) > 5:
        print(f"  ... 还有 {len(segments) - 5} 个段落")

if __name__ == "__main__":
    main()