<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 万能文件转换

分类：办公文档

Skill ID：`universal-file-converter`

[打开 Agent 使用的 SKILL.md](../../universal-file-converter/SKILL.md)

适合在本地批量转换常见文件，例如把 PDF 页面导出为图片、拆合 PDF，或在 CSV 和 JSON 之间转换。Office 文档的内容提取与保留原版式的转换是不同任务，选操作前先看仓库的支持矩阵。

## 适用场景

- 把 PDF 的指定页面导出为 PNG，发给别人逐页查看。
- 合并多份 PDF，或把一批结构化文件转成统一格式。

## 开始前准备

- 准备输入文件、目标格式、页码或文件顺序，以及输出目录。
- 先核对上游支持矩阵。根据任务，可能需要 PyMuPDF、Pillow 等依赖。

## 怎么使用

1. **先确定转换目标**　写清希望保留页面外观还是提取可编辑内容，再指定目标格式、范围和输出命名规则。
2. **先转换一个样本**　挑一页或一个文件试跑，检查方向、清晰度和输出路径，再处理剩余文件。
3. **检查批量结果**　核对输出数量和顺序。如果本次批量流程生成了 converted_report.csv，用它查看成功、失败和待重试的文件。

## 可复制示例

> 用 universal-file-converter 把 report.pdf 的第 1–3 页分别转成 PNG，存到新文件夹，按 report-01.png、report-02.png、report-03.png 命名。请保留原 PDF，完成后逐张检查方向和页码。

## 预期输出

三张按页码排列的 PNG，附转换结果和异常说明。

## 结果怎么核对

- 确认文件数量与请求的页数一致，图片顺序和方向正确。
- 打开文件抽查图像清晰度，并确认源文件仍可打开。

## 项目来源

[shencongcong · universal-file-converter](https://github.com/shencongcong/skills/tree/main/universal-file-converter)

原始来源：ReadyKit · SkillHub 发布版

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
