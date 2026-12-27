---
name: "universal-file-converter"
version: 1.0.4
display_name: "万能文件转换 · 文件格式转换全家桶（PDF/图片/Office 离线互转）"
display_name_en: "Universal File Converter · Format Conversion Suite (Offline PDF/Image/Office)"
description: "万能文件转换 · 本地离线的文件格式转换工具，把文件在 80+ 种格式之间互转，免费免 API Key、文件不出电脑。当用户要文件格式转换、文件转换、格式转换、批量转换、批量转格式、图片批量转换、PDF转图片、图片转PDF、PDF转Word、Word转PDF、PDF转Excel、Excel转PDF、图片格式互转、图片转Word、Word转Markdown、Markdown转PDF、HTML转PDF、Excel转CSV、CSV转JSON、JSON转CSV、HEIC转JPG、EPUB转PDF、文件互转、文档转换、格式转换工具、修复文件编码，或处理合同/证件/财务等隐私敏感文件时触发。核心能力：PDF↔图片（JPG/PNG/WEBP/TIFF/GIF）、PDF→PPTX、HTML/Markdown→PDF、Word/Excel/PPT 内容提取、Office→PDF、iWork→PDF、EPUB/TXT 互转、PSD/AI→PNG、JSON/CSV/YAML/XML/TOML 数据互转、TTF/OTF/WOFF 字体转换、SRT/VTT/ASS 字幕转换、GPX/KML/SHP→GeoJSON、VCF/ICS/SQLite/邮件(.eml/.msg)解析、GBK/UTF-8/BIG5 编码修复；批量转换输出逐文件成功/失败清单。全程本地处理、不联网上传（联网通道需逐次确认）；HEIC、音视频(ffmpeg)、OCR 为依赖解锁项，加密文件与位图转矢量明确拒绝，不支持项如实报告不造假。"
description_zh: "万能文件转换 · 本地离线的文件格式转换工具，把文件在 80+ 种格式之间互转，免费免 API Key、文件不出电脑。当用户要文件格式转换、文件转换、格式转换、批量转换、批量转格式、图片批量转换、PDF转图片、图片转PDF、PDF转Word、Word转PDF、PDF转Excel、Excel转PDF、图片格式互转、图片转Word、Word转Markdown、Markdown转PDF、HTML转PDF、Excel转CSV、CSV转JSON、JSON转CSV、HEIC转JPG、EPUB转PDF、文件互转、文档转换、格式转换工具、修复文件编码，或处理合同/证件/财务等隐私敏感文件时触发。核心能力：PDF↔图片（JPG/PNG/WEBP/TIFF/GIF）、PDF→PPTX、HTML/Markdown→PDF、Word/Excel/PPT 内容提取、Office→PDF、iWork→PDF、EPUB/TXT 互转、PSD/AI→PNG、JSON/CSV/YAML/XML/TOML 数据互转、TTF/OTF/WOFF 字体转换、SRT/VTT/ASS 字幕转换、GPX/KML/SHP→GeoJSON、VCF/ICS/SQLite/邮件(.eml/.msg)解析、GBK/UTF-8/BIG5 编码修复；批量转换输出逐文件成功/失败清单。全程本地处理、不联网上传（联网通道需逐次确认）；HEIC、音视频(ffmpeg)、OCR 为依赖解锁项，加密文件与位图转矢量明确拒绝，不支持项如实报告不造假。"
description_en: "Fully offline universal file conversion suite with 80+ conversion paths: PDF-images, batch image conversion (JPG/PNG/WEBP/TIFF/GIF), PDF to PPTX, HTML/Markdown to PDF, Office content extraction, PSD to PNG, AI to PNG, iWork to PDF, EPUB conversions, JSON/CSV/YAML/XML/TOML data interchange, TTF/OTF/WOFF font conversion, SRT/VTT/ASS subtitle conversion, GPX/KML/SHP to GeoJSON, VCF/ICS/SQLite/email parsing, GBK/UTF-8/BIG5 encoding fixes. HEIC, Office to PDF layout conversion, audio/video (ffmpeg) and OCR are dependency-unlocked; GSP/WPS legacy formats require per-use online confirmation; encrypted files and bitmap-to-vector are explicitly refused. This all-in-one suite covers documents, images, data, fonts, subtitles and GIS files. Use for any file conversion task, especially privacy-sensitive documents (contracts, IDs, financial files) - everything is processed locally with per-file success/failure results. Unsupported items are reported honestly, never faked."
---

# 万能文件转换 · 文件格式转换全家桶（universal-file-converter）

本地离线文件格式互转全家桶。覆盖文档、图片、数据、字体、字幕、GIS 六大类 80+ 条转换路径。全程本地处理，文件不出电脑；不支持的项如实报告，绝不造假转换结果。

## 快速开始

```bash
# PDF 转图片（默认 DPI 150，可指定页码）
python scripts/convert.py --input 样例.pdf --to png

# 图片转 PDF（多张合并）
python scripts/convert.py --input 1.png --input 2.jpg --to pdf

# 任意互转：--to 指定目标格式（png/jpg/webp/pdf/txt/md/csv/json/geojson/...）
python scripts/convert.py --input data.json --to csv

# 指定输出目录与页码范围
python scripts/convert.py --input report.pdf --to jpg --output ./out --pages 1-3 --dpi 200
```

## 工作流程

1. **识别输入**：接收一个或多个输入文件（`--input` 可重复），按扩展名+文件头识别类型
2. **查矩阵**：在支持矩阵中查找「输入类型 → 目标格式」路径（见 references/matrix.md），未收录的路径进入拒绝清单并说明原因
3. **依赖探测**：B 级路径自动探测依赖（PIL/pymupdf/fonttools 等），缺失时输出 DEGRADED 与安装指引，绝不假成功
4. **执行转换**：调用对应处理器，输出到 `--output`（默认输入文件同目录的 converted/ 子目录）
5. **逐文件报告**：输出成功/失败/跳过清单（文件名、输入输出、耗时、失败原因），退出码 0=全部成功，1=存在失败，2=参数或路径不支持

## 红线

1. 只做本地转换，不联网、不上传；联网通道（GSP/WPS 旧格式）默认关闭，须用户逐次明确确认后由 AI 引导走浏览器自动化
2. 加密/密码保护文件：除非用户主动提供密码，直接拒绝
3. 位图转矢量（PNG→SVG）、DWG/CAD 原生、RAW 相机格式：明确拒绝，不做有损伪装转换
4. 失败如实报告失败原因，不伪造输出文件
5. 不修改输入文件，只读输入

## 资源

- references/matrix.md：完整支持矩阵（A/B/B+/C 四级）与拒绝规则
- scripts/convert.py：转换引擎入口（路由 + 各类处理器）
- examples/：纯文本样例（json/md），可直接用于自测；其余格式自备样例文件即可
