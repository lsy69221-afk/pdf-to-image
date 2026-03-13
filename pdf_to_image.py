#!/usr/bin/env python3
"""
PDF to Image Converter
将 PDF 文件转换为图片（PNG/JPG）
"""

import argparse
import os
import sys
from pathlib import Path
from pdf2image import convert_from_path
from PIL import Image


def pdf_to_images(pdf_path, output_dir, dpi=300, format='png', quality=95):
    """
    将 PDF 转换为图片
    
    Args:
        pdf_path: PDF 文件路径
        output_dir: 输出目录
        dpi: 分辨率（默认 300）
        format: 输出格式 png 或 jpg
        quality: JPG 质量（1-100，默认 95）
    
    Returns:
        转换成功的图片路径列表
    """
    try:
        # 检查 PDF 文件是否存在
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF 文件不存在: {pdf_path}")
        
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        # 获取 PDF 文件名（不含扩展名）
        pdf_name = Path(pdf_path).stem
        
        print(f"正在转换 {pdf_path}...")
        print(f"DPI: {dpi}, 格式: {format.upper()}")
        
        # 转换 PDF 为图片
        images = convert_from_path(pdf_path, dpi=dpi)
        
        saved_files = []
        total_pages = len(images)
        
        for i, image in enumerate(images, start=1):
            # 生成输出文件名
            output_filename = f"{pdf_name}_page_{i:03d}.{format}"
            output_path = os.path.join(output_dir, output_filename)
            
            # 保存图片
            if format.lower() == 'jpg' or format.lower() == 'jpeg':
                # JPG 需要转换为 RGB 模式
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                image.save(output_path, 'JPEG', quality=quality)
            else:
                image.save(output_path, 'PNG')
            
            saved_files.append(output_path)
            print(f"  [{i}/{total_pages}] 已保存: {output_filename}")
        
        print(f"\n✓ 转换完成！共 {total_pages} 页")
        print(f"输出目录: {output_dir}")
        
        return saved_files
        
    except Exception as e:
        print(f"✗ 错误: {str(e)}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='将 PDF 文件转换为图片',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 基本用法
  python pdf_to_image.py input.pdf
  
  # 指定输出目录和格式
  python pdf_to_image.py input.pdf -o output_images -f jpg
  
  # 高分辨率转换
  python pdf_to_image.py input.pdf --dpi 600
  
  # JPG 格式并设置质量
  python pdf_to_image.py input.pdf -f jpg --quality 90
        """
    )
    
    parser.add_argument('pdf_path', help='PDF 文件路径')
    parser.add_argument('-o', '--output', default='output',
                        help='输出目录（默认: output）')
    parser.add_argument('--dpi', type=int, default=300,
                        help='分辨率 DPI（默认: 300）')
    parser.add_argument('-f', '--format', choices=['png', 'jpg', 'jpeg'],
                        default='png', help='输出格式（默认: png）')
    parser.add_argument('--quality', type=int, default=95,
                        help='JPG 质量 1-100（默认: 95）')
    
    args = parser.parse_args()
    
    # 验证参数
    if args.quality < 1 or args.quality > 100:
        print("错误: JPG 质量必须在 1-100 之间", file=sys.stderr)
        sys.exit(1)
    
    # 执行转换
    pdf_to_images(
        pdf_path=args.pdf_path,
        output_dir=args.output,
        dpi=args.dpi,
        format=args.format,
        quality=args.quality
    )


if __name__ == '__main__':
    main()
