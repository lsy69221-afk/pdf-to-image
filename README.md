# PDF to Image Converter

一个简单易用的 PDF 转图片工具，支持批量转换和多种输出格式。

## 功能特性

- ✅ 将 PDF 的每一页转换为独立图片
- ✅ 支持 PNG 和 JPG 格式输出
- ✅ 可自定义分辨率（DPI）
- ✅ JPG 格式支持质量调节
- ✅ 批量处理多页 PDF
- ✅ 详细的进度提示

## 安装依赖

### macOS

```bash
# 安装 poppler（pdf2image 的依赖）
brew install poppler

# 安装 Python 依赖
pip install -r requirements.txt
```

### Ubuntu/Debian

```bash
# 安装 poppler
sudo apt-get install poppler-utils

# 安装 Python 依赖
pip install -r requirements.txt
```

### Windows

```bash
# 下载 poppler for Windows
# https://github.com/oschwartz10612/poppler-windows/releases/

# 解压后将 bin 目录添加到 PATH

# 安装 Python 依赖
pip install -r requirements.txt
```

## 使用方法

### 基本用法

```bash
# 转换 PDF 为 PNG（默认）
python pdf_to_image.py input.pdf
```

### 指定输出目录和格式

```bash
# 输出为 JPG 格式
python pdf_to_image.py input.pdf -o my_images -f jpg

# 输出为 PNG 格式到指定目录
python pdf_to_image.py input.pdf -o output_images
```

### 高分辨率转换

```bash
# 使用 600 DPI（更清晰，文件更大）
python pdf_to_image.py input.pdf --dpi 600

# 使用 150 DPI（更小，适合预览）
python pdf_to_image.py input.pdf --dpi 150
```

### JPG 质量控制

```bash
# 高质量 JPG（文件较大）
python pdf_to_image.py input.pdf -f jpg --quality 95

# 压缩 JPG（文件较小）
python pdf_to_image.py input.pdf -f jpg --quality 70
```

## 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `pdf_path` | PDF 文件路径（必需） | - |
| `-o, --output` | 输出目录 | `output` |
| `--dpi` | 分辨率（DPI） | `300` |
| `-f, --format` | 输出格式（png/jpg） | `png` |
| `--quality` | JPG 质量（1-100） | `95` |

## 输出示例

```
正在转换 document.pdf...
DPI: 300, 格式: PNG
  [1/5] 已保存: document_page_001.png
  [2/5] 已保存: document_page_002.png
  [3/5] 已保存: document_page_003.png
  [4/5] 已保存: document_page_004.png
  [5/5] 已保存: document_page_005.png

✓ 转换完成！共 5 页
输出目录: output
```

## 常见问题

### Q: 提示找不到 poppler？

A: 需要先安装 poppler：
- macOS: `brew install poppler`
- Ubuntu: `sudo apt-get install poppler-utils`
- Windows: 下载并配置 PATH

### Q: 转换速度慢？

A: 可以降低 DPI 来加快速度：
```bash
python pdf_to_image.py input.pdf --dpi 150
```

### Q: 图片文件太大？

A: 使用 JPG 格式并降低质量：
```bash
python pdf_to_image.py input.pdf -f jpg --quality 70
```

## 许可证

MIT License

## 作者

Created by OpenClaw AI Assistant 🦐
