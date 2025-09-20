#!/usr/bin/env python3
"""
彻底修复字幕工具
专门处理时间轴错误和长分段问题
"""

import os
import re
from pathlib import Path
from typing import List, Optional

def format_time_srt(seconds: float) -> str:
    """将秒数转换为SRT时间格式"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}".replace('.', ',')

def parse_time_srt(time_str: str) -> float:
    """将SRT时间格式转换为秒数"""
    time_str = time_str.replace(',', '.')
    parts = time_str.split(':')
    hours = int(parts[0])
    minutes = int(parts[1])
    seconds = float(parts[2])
    return hours * 3600 + minutes * 60 + seconds

def extract_all_text_from_srt(srt_content: str) -> str:
    """从SRT文件中提取所有文本"""
    lines = srt_content.strip().split('\n')
    text_lines = []
    
    for line in lines:
        line = line.strip()
        # 跳过序号行和时间轴行
        if line.isdigit() or '-->' in line or not line:
            continue
        text_lines.append(line)
    
    return ''.join(text_lines)

def smart_segment_text(text: str, target_length: int = 18) -> List[str]:
    """智能分割文本为短段落"""
    # 首先按明显的标点符号分割
    sentences = re.split(r'([。！？，,、;；])', text)
    
    segments = []
    current_segment = ""
    
    i = 0
    while i < len(sentences):
        sentence = sentences[i] if i < len(sentences) else ""
        punct = sentences[i + 1] if i + 1 < len(sentences) else ""
        
        sentence_with_punct = sentence + punct
        
        # 如果当前句子本身就很长，需要进一步分割
        if len(sentence) > target_length * 1.5:
            # 保存当前段落（如果有的话）
            if current_segment.strip():
                segments.append(current_segment.strip())
                current_segment = ""
            
            # 对长句子进行强制分割
            long_parts = []
            temp_part = ""
            for char in sentence:
                temp_part += char
                if len(temp_part) >= target_length and char in "的了呢吗啊呀":
                    long_parts.append(temp_part)
                    temp_part = ""
            if temp_part:
                long_parts.append(temp_part)
            
            # 添加分割后的部分
            for j, part in enumerate(long_parts):
                if j == len(long_parts) - 1:
                    part += punct  # 最后一部分加标点
                segments.append(part)
        else:
            # 正常长度的句子
            if len(current_segment + sentence_with_punct) <= target_length:
                current_segment += sentence_with_punct
            else:
                # 保存当前段落
                if current_segment.strip():
                    segments.append(current_segment.strip())
                current_segment = sentence_with_punct
        
        i += 2  # 跳过标点符号
    
    # 添加最后一个段落
    if current_segment.strip():
        segments.append(current_segment.strip())
    
    # 过滤掉过短的段落，合并到前一个
    filtered_segments = []
    for segment in segments:
        if len(segment) < 3 and filtered_segments:
            # 合并到前一个段落
            filtered_segments[-1] += segment
        else:
            filtered_segments.append(segment)
    
    return filtered_segments if filtered_segments else [text]

def create_perfect_segments(text: str, total_duration: float, target_length: int = 18) -> List[dict]:
    """创建完美的短段落，带正确的时间轴"""
    # 智能分割文本
    text_segments = smart_segment_text(text, target_length)
    
    if not text_segments:
        return [{'start': 0.0, 'end': total_duration, 'text': text}]
    
    segments = []
    total_chars = sum(len(seg) for seg in text_segments)
    current_time = 0.0
    
    for i, segment_text in enumerate(text_segments):
        # 根据字符数比例分配时间
        char_ratio = len(segment_text) / total_chars if total_chars > 0 else 1.0 / len(text_segments)
        
        # 基础时长分配
        base_duration = total_duration * char_ratio
        
        # 调整时长（1.5-6秒之间）
        segment_duration = max(1.5, min(6.0, base_duration))
        
        # 根据文本特点微调
        if len(segment_text) > 25:  # 较长文本
            segment_duration *= 1.3
        elif len(segment_text) < 8:  # 较短文本
            segment_duration *= 0.7
        
        # 如果文本包含问号或感叹号，增加停顿时间
        if any(punct in segment_text for punct in "？！?!"):
            segment_duration *= 1.1
        
        start_time = current_time
        end_time = min(current_time + segment_duration, total_duration)
        
        # 确保最后一段结束时间正确
        if i == len(text_segments) - 1:
            end_time = total_duration
        
        segments.append({
            'start': start_time,
            'end': end_time,
            'text': segment_text
        })
        
        current_time = end_time
    
    return segments

def estimate_duration_from_srt(srt_content: str) -> float:
    """从SRT文件中估算总时长"""
    lines = srt_content.strip().split('\n')
    max_time = 0.0
    
    for line in lines:
        if '-->' in line:
            try:
                parts = line.split('-->')
                if len(parts) >= 2:
                    end_time_str = parts[1].strip()
                    end_time = parse_time_srt(end_time_str)
                    max_time = max(max_time, end_time)
            except:
                continue
    
    return max_time if max_time > 0 else 180.0  # 默认3分钟

def fix_subtitle_completely(input_srt: str, output_srt: Optional[str] = None, 
                           target_length: int = 18):
    """
    彻底修复字幕文件
    
    Args:
        input_srt: 输入SRT文件路径
        output_srt: 输出SRT文件路径
        target_length: 目标分段长度（字符数）
    """
    print(f"🔧 彻底修复字幕文件: {input_srt}")
    print(f"🎯 目标分段长度: {target_length} 字符")
    
    # 读取原始文件
    with open(input_srt, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 提取所有文本
    full_text = extract_all_text_from_srt(content)
    print(f"📝 提取文本长度: {len(full_text)} 字符")
    
    # 估算总时长
    estimated_duration = estimate_duration_from_srt(content)
    print(f"⏱️  估算总时长: {estimated_duration:.1f} 秒")
    
    # 创建完美的短段落
    segments = create_perfect_segments(full_text, estimated_duration, target_length)
    print(f"📊 生成段落数: {len(segments)}")
    
    # 设置输出路径
    if output_srt is None:
        input_path = Path(input_srt)
        output_srt = str(input_path.with_stem(f"{input_path.stem}_perfect"))
    
    # 生成字幕文件
    with open(output_srt, 'w', encoding='utf-8') as f:
        for i, segment in enumerate(segments, 1):
            start_time = format_time_srt(segment['start'])
            end_time = format_time_srt(segment['end'])
            text = segment['text']
            
            f.write(f"{i}\n")
            f.write(f"{start_time} --> {end_time}\n")
            f.write(f"{text}\n\n")
    
    print(f"✅ 彻底修复完成: {output_srt}")
    
    # 显示统计信息
    durations = [seg['end'] - seg['start'] for seg in segments]
    lengths = [len(seg['text']) for seg in segments]
    
    print(f"\n📊 修复结果:")
    print(f"  • 总段落数: {len(segments)}")
    print(f"  • 平均时长: {sum(durations)/len(durations):.1f} 秒")
    print(f"  • 时长范围: {min(durations):.1f} - {max(durations):.1f} 秒")
    print(f"  • 平均长度: {sum(lengths)/len(lengths):.1f} 字符")
    print(f"  • 长度范围: {min(lengths)} - {max(lengths)} 字符")
    
    # 显示前几个段落的预览
    print(f"\n📖 完美字幕预览:")
    for i, segment in enumerate(segments[:6], 1):
        start_time = format_time_srt(segment['start'])
        end_time = format_time_srt(segment['end'])
        duration = segment['end'] - segment['start']
        text_len = len(segment['text'])
        print(f"  {i}")
        print(f"  {start_time} --> {end_time} ({duration:.1f}s, {text_len}字符)")
        print(f"  {segment['text']}")
        print()
    
    if len(segments) > 6:
        print(f"  ... 还有 {len(segments) - 6} 个段落")
    
    return output_srt

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='彻底修复字幕工具')
    parser.add_argument('input_srt', help='输入的SRT字幕文件')
    parser.add_argument('-o', '--output', help='输出的SRT字幕文件')
    parser.add_argument('-l', '--length', type=int, default=18, help='目标分段长度（字符数，默认18）')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_srt):
        print(f"❌ 文件不存在: {args.input_srt}")
        return
    
    try:
        fix_subtitle_completely(args.input_srt, args.output, args.length)
    except Exception as e:
        print(f"❌ 修复失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()