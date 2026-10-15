#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件自动分类整理工具
根据文件类型（扩展名）将文件移动到对应分类文件夹
"""

import os
import shutil
import argparse
from pathlib import Path

# 文件类型分类规则
CATEGORIES = {
    "图片": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"],
    "文档": [".pdf", ".doc", ".docx", ".txt", ".md", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
    "视频": [".mp4", ".avi", ".mkv", ".mov", ".flv", ".wmv", ".webm", ".m4v"],
    "音频": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "压缩包": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "程序": [".exe", ".msi", ".apk", ".dmg", ".pkg", ".deb", ".rpm"],
    "代码": [".py", ".js", ".ts", ".java", ".c", ".cpp", ".h", ".html", ".css", ".json", ".xml", ".go", ".rs", ".sh", ".bat"],
    "字体": [".ttf", ".otf", ".woff", ".woff2"],
}


def get_category(filepath):
    """根据扩展名获取分类"""
    ext = filepath.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "其他"


def organize_files(folder, dry_run=False):
    """整理文件"""
    folder = Path(folder)
    if not folder.is_dir():
        print(f"[错误] 目录不存在: {folder}")
        return

    stats = {}
    for f in folder.iterdir():
        if not f.is_file():
            continue

        category = get_category(f)
        target_dir = folder / category

        if dry_run:
            print(f"[预览] {f.name}  ->  {category}/")
        else:
            target_dir.mkdir(exist_ok=True)
            target_path = target_dir / f.name

            # 避免重名
            n = 1
            while target_path.exists():
                stem = f.stem
                target_path = target_dir / f"{stem}_{n}{f.suffix}"
                n += 1

            shutil.move(str(f), str(target_path))
            print(f"[移动] {f.name}  ->  {category}/")

        stats[category] = stats.get(category, 0) + 1

    print(f"\n{'=' * 40}")
    print("统计:")
    for cat, count in sorted(stats.items(), key=lambda x: x[1], reverse=True):
        print(f"  {cat}: {count} 个文件")


def main():
    parser = argparse.ArgumentParser(description="文件自动分类整理工具")
    parser.add_argument("folder", help="目标文件夹路径")
    parser.add_argument("--dry-run", action="store_true", help="仅预览，不实际移动")
    args = parser.parse_args()

    organize_files(args.folder, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
