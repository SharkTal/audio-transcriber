#!/usr/bin/env python3
"""
文件管理工具
自动管理音频和字幕文件的存储结构
"""

import os
import shutil
from pathlib import Path
from typing import List, Dict, Optional
import json
from datetime import datetime

class FileManager:
    """文件管理器类"""
    
    def __init__(self, base_dir: str = "."):
        """
        初始化文件管理器
        
        Args:
            base_dir: 基础目录路径
        """
        self.base_dir = Path(base_dir)
        self.audio_dir = self.base_dir / "audio"
        self.subtitles_dir = self.base_dir / "subtitles"
        self.temp_dir = self.base_dir / "temp"
        self.projects_file = self.base_dir / "projects.json"
        
        # 创建必要的目录
        self.setup_directories()
        
        # 加载项目数据
        self.projects = self.load_projects()
    
    def setup_directories(self):
        """创建必要的目录结构"""
        directories = [
            self.audio_dir,
            self.subtitles_dir,
            self.temp_dir,
            self.subtitles_dir / "original",
            self.subtitles_dir / "fixed",
            self.subtitles_dir / "exports"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            
        print(f"📁 目录结构已创建:")
        print(f"  • 音频文件: {self.audio_dir}")
        print(f"  • 字幕文件: {self.subtitles_dir}")
        print(f"  • 临时文件: {self.temp_dir}")
        print(f"  • 原始字幕: {self.subtitles_dir}/original")
        print(f"  • 修复字幕: {self.subtitles_dir}/fixed")
        print(f"  • 导出字幕: {self.subtitles_dir}/exports")
    
    def load_projects(self) -> Dict:
        """加载项目数据"""
        if self.projects_file.exists():
            try:
                with open(self.projects_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {"projects": [], "last_updated": ""}
        return {"projects": [], "last_updated": ""}
    
    def save_projects(self):
        """保存项目数据"""
        self.projects["last_updated"] = datetime.now().isoformat()
        with open(self.projects_file, 'w', encoding='utf-8') as f:
            json.dump(self.projects, f, ensure_ascii=False, indent=2)
    
    def add_audio_file(self, source_path: str, project_name: Optional[str] = None) -> str:
        """
        添加音频文件到管理系统
        
        Args:
            source_path: 源音频文件路径
            project_name: 项目名称（可选）
            
        Returns:
            新的音频文件路径
        """
        source = Path(source_path)
        if not source.exists():
            raise FileNotFoundError(f"音频文件不存在: {source_path}")
        
        # 生成项目名称
        if project_name is None:
            project_name = source.stem
        
        # 目标路径
        target_path = self.audio_dir / source.name
        
        # 如果文件已存在，添加序号
        counter = 1
        while target_path.exists():
            name_parts = source.stem, counter, source.suffix
            target_path = self.audio_dir / f"{name_parts[0]}_{name_parts[1]}{name_parts[2]}"
            counter += 1
        
        # 复制文件
        shutil.copy2(source, target_path)
        
        # 添加到项目记录
        project_info = {
            "name": project_name,
            "audio_file": str(target_path.name),
            "audio_path": str(target_path),
            "created_at": datetime.now().isoformat(),
            "subtitles": [],
            "status": "imported"
        }
        
        self.projects["projects"].append(project_info)
        self.save_projects()
        
        print(f"✅ 音频文件已添加: {target_path}")
        return str(target_path)
    
    def add_subtitle_file(self, source_path: str, project_name: str, 
                         subtitle_type: str = "original") -> str:
        """
        添加字幕文件到管理系统
        
        Args:
            source_path: 源字幕文件路径
            project_name: 项目名称
            subtitle_type: 字幕类型 (original/fixed/export)
            
        Returns:
            新的字幕文件路径
        """
        source = Path(source_path)
        if not source.exists():
            raise FileNotFoundError(f"字幕文件不存在: {source_path}")
        
        # 确定目标目录
        if subtitle_type == "original":
            target_dir = self.subtitles_dir / "original"
        elif subtitle_type == "fixed":
            target_dir = self.subtitles_dir / "fixed"
        elif subtitle_type == "export":
            target_dir = self.subtitles_dir / "exports"
        else:
            target_dir = self.subtitles_dir
        
        # 目标路径
        target_path = target_dir / f"{project_name}_{subtitle_type}{source.suffix}"
        
        # 复制文件
        shutil.copy2(source, target_path)
        
        # 更新项目记录
        for project in self.projects["projects"]:
            if project["name"] == project_name:
                subtitle_info = {
                    "type": subtitle_type,
                    "file": str(target_path.name),
                    "path": str(target_path),
                    "created_at": datetime.now().isoformat()
                }
                project["subtitles"].append(subtitle_info)
                break
        
        self.save_projects()
        
        print(f"✅ 字幕文件已添加: {target_path}")
        return str(target_path)
    
    def list_projects(self) -> List[Dict]:
        """列出所有项目"""
        return self.projects["projects"]
    
    def get_project(self, project_name: str) -> Optional[Dict]:
        """获取特定项目信息"""
        for project in self.projects["projects"]:
            if project["name"] == project_name:
                return project
        return None
    
    def list_audio_files(self) -> List[str]:
        """列出所有音频文件"""
        audio_files = []
        for ext in ['.mp3', '.wav', '.m4a', '.mp4', '.mov', '.avi']:
            audio_files.extend(list(self.audio_dir.glob(f'*{ext}')))
            audio_files.extend(list(self.audio_dir.glob(f'*{ext.upper()}')))
        return [str(f) for f in audio_files]
    
    def list_subtitle_files(self, subtitle_type: Optional[str] = None) -> List[str]:
        """列出字幕文件"""
        if subtitle_type:
            search_dir = self.subtitles_dir / subtitle_type
        else:
            search_dir = self.subtitles_dir
        
        subtitle_files = []
        for ext in ['.srt', '.vtt', '.json', '.txt']:
            subtitle_files.extend(list(search_dir.glob(f'**/*{ext}')))
        return [str(f) for f in subtitle_files]
    
    def cleanup_temp_files(self):
        """清理临时文件"""
        if self.temp_dir.exists():
            for file in self.temp_dir.iterdir():
                if file.is_file():
                    file.unlink()
                elif file.is_dir():
                    shutil.rmtree(file)
            print(f"🧹 临时文件已清理: {self.temp_dir}")
    
    def get_project_status(self):
        """获取项目状态统计"""
        total_projects = len(self.projects["projects"])
        audio_files = len(self.list_audio_files())
        subtitle_files = len(self.list_subtitle_files())
        
        status_count = {}
        for project in self.projects["projects"]:
            status = project.get("status", "unknown")
            status_count[status] = status_count.get(status, 0) + 1
        
        return {
            "total_projects": total_projects,
            "audio_files": audio_files,
            "subtitle_files": subtitle_files,
            "status_distribution": status_count,
            "last_updated": self.projects.get("last_updated", "")
        }
    
    def export_project_summary(self, output_file: str = "project_summary.json"):
        """导出项目摘要"""
        summary = {
            "projects": self.projects["projects"],
            "statistics": self.get_project_status(),
            "directory_structure": {
                "audio": str(self.audio_dir),
                "subtitles": str(self.subtitles_dir),
                "temp": str(self.temp_dir)
            },
            "exported_at": datetime.now().isoformat()
        }
        
        output_path = self.base_dir / output_file
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        
        print(f"📊 项目摘要已导出: {output_path}")


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='文件管理工具')
    parser.add_argument('--init', action='store_true', help='初始化目录结构')
    parser.add_argument('--add-audio', help='添加音频文件')
    parser.add_argument('--add-subtitle', help='添加字幕文件')
    parser.add_argument('--project-name', help='项目名称')
    parser.add_argument('--subtitle-type', choices=['original', 'fixed', 'export'], 
                       default='original', help='字幕类型')
    parser.add_argument('--list-projects', action='store_true', help='列出所有项目')
    parser.add_argument('--list-audio', action='store_true', help='列出音频文件')
    parser.add_argument('--list-subtitles', action='store_true', help='列出字幕文件')
    parser.add_argument('--status', action='store_true', help='显示项目状态')
    parser.add_argument('--cleanup', action='store_true', help='清理临时文件')
    parser.add_argument('--export-summary', action='store_true', help='导出项目摘要')
    
    args = parser.parse_args()
    
    # 创建文件管理器
    manager = FileManager()
    
    if args.init:
        print("📁 目录结构已初始化")
    
    elif args.add_audio:
        project_name = args.project_name or Path(args.add_audio).stem
        manager.add_audio_file(args.add_audio, project_name)
    
    elif args.add_subtitle:
        if not args.project_name:
            print("❌ 添加字幕文件需要指定项目名称 (--project-name)")
            return
        manager.add_subtitle_file(args.add_subtitle, args.project_name, args.subtitle_type)
    
    elif args.list_projects:
        projects = manager.list_projects()
        print(f"📋 项目列表 ({len(projects)} 个):")
        for project in projects:
            print(f"  • {project['name']} - {project['status']}")
            print(f"    音频: {project.get('audio_file', 'N/A')}")
            print(f"    字幕: {len(project.get('subtitles', []))} 个")
    
    elif args.list_audio:
        audio_files = manager.list_audio_files()
        print(f"🎵 音频文件 ({len(audio_files)} 个):")
        for file in audio_files:
            print(f"  • {Path(file).name}")
    
    elif args.list_subtitles:
        subtitle_files = manager.list_subtitle_files()
        print(f"📝 字幕文件 ({len(subtitle_files)} 个):")
        for file in subtitle_files:
            print(f"  • {Path(file).relative_to(manager.subtitles_dir)}")
    
    elif args.status:
        status = manager.get_project_status()
        print(f"📊 项目状态:")
        print(f"  总项目数: {status['total_projects']}")
        print(f"  音频文件: {status['audio_files']}")
        print(f"  字幕文件: {status['subtitle_files']}")
        print(f"  状态分布: {status['status_distribution']}")
        print(f"  最后更新: {status['last_updated']}")
    
    elif args.cleanup:
        manager.cleanup_temp_files()
    
    elif args.export_summary:
        manager.export_project_summary()
    
    else:
        print("🗂️  文件管理器已启动")
        print("使用 --help 查看可用选项")


if __name__ == "__main__":
    main()