# 支持矩阵（A/B/B+/C 四级）

约定：A=开箱即用；B=装依赖解锁（引擎自动探测，缺失输出 DEGRADED）；B+=联网确认通道（默认关闭）；C=明确拒绝。

## A 级 · 离线开箱

| 类别 | 路径 | 说明 |
|---|---|---|
| PDF | pdf → png/jpg/webp/tiff | `--dpi` 控制清晰度，`--pages 1-3,5` 选页 |
| PDF | pdf → txt/md/html | 按页分隔提取文本 |
| PDF | pdf → pptx | 每页高清渲染成幻灯片 |
| PDF | 多 pdf → merge/pdf；pdf → split | `--mode merge` / `--mode split` |
| 图片 | jpg/png/webp/bmp/tiff/gif/ico/tga/pcx 互转 | `--to` 任选 |
| 图片 | 多图 → pdf | 合并为一个 PDF |
| 图片 | png/jpg → ico | 自动输出 16~256 全套尺寸 |
| Office | docx → txt/md/html | 内容提取（非版式） |
| Office | xlsx → csv/json/md | 多 Sheet 自动拆分 |
| Office | pptx → txt/md / images | 文本与媒体提取 |
| 文档 | rtf → txt；epub → txt/html/pdf | epub→pdf 渲染首章节 |
| 文档 | pages/key/numbers → pdf | Apple iWork 内嵌预览提取 |
| 文档 | md/html → pdf/png | Playwright 本地渲染（离线） |
| 文档 | ai → png/jpg/pdf | Illustrator 文件（PDF 容器） |
| 数据 | json ↔ csv ↔ yaml ↔ xml ↔ toml ↔ md | 任意互转 |
| 数据 | sqlite → csv/json | 全表导出 |
| 字幕 | srt ↔ vtt ↔ ass ↔ txt | 时间轴保留 |
| GIS | gpx/kml → geojson/csv/json | 轨迹与标注 |
| GIS | shp → geojson/csv（需 pyshp，pip 纯库） | 属性表完整 |
| 日历 | ics → csv/json；vcf → csv/json | 批量导入用 |
| 邮件 | eml → txt；msg → txt；winmail.dat → 附件 | msg/tnef 需 pip 纯库 |
| 字体 | ttf ↔ otf ↔ woff ↔ woff2（需 fonttools） | woff2 需 brotli |
| 编码 | txt → utf-8/gbk/big5/gb18030 | 自动识别源编码 |
| 归档 | zip/tar/gz/tgz → extract；文件 → zip | 7z 需 py7zr |

## B 级 · 依赖解锁

1. HEIC/HEIF → 任意图片：`pip install pillow-heif`
2. Office → PDF 版式转换：安装 LibreOffice 或 MS Word 后由 AI 调用
3. 音视频：mp4/mov/avi/mkv/webm/wmv/flv ↔ mp3/wav/m4a/flac/ogg/aac、抽帧、视频→GIF：安装 ffmpeg
4. OCR：扫描件 → 可搜索文本：安装 tesseract/paddleocr
5. 7z 解压：`pip install py7zr`；rar：系统安装 unrar

## B+ 级 · 联网确认通道

1. GSP（几何画板）→ PDF/PNG：仅在线服务可转；须用户逐次确认（文件将上传第三方网站），交互性丢失
2. WPS 旧格式 .wps/.et → PDF：同上

## C 级 · 明确拒绝

1. 位图 → svg（png/jpg/webp/bmp/gif → svg）：有损伪装转换
2. DWG/CAD 原生格式、RAW 相机格式（.dng/.cr2/.nef/.arw/.raf）
3. 加密/密码保护文件（除非用户主动提供密码）
4. 未知扩展名：如实报告未收录，指向本矩阵

## 判定红线

1. 依赖缺失一律输出 DEGRADED + 安装指引，不假成功
2. 拒绝项输出 REFUSED + 原因，退出码 2
3. 逐文件结果写入 converted_report.csv，退出码 0 仅代表「本次执行成功」，不代表转换质量人工验收通过
