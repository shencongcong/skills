<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 文档转 Markdown

分类：办公文档

Skill ID：`convert-documents-to-markdown`

[打开 Agent 使用的 SKILL.md](../../convert-documents-to-markdown/SKILL.md)

把办公文档转换成可搜索、可引用的 Markdown。适合把内容放入笔记库，转换后需要核对表格、脚注和图注。

## 适用场景

- 将供应商说明书纳入知识库
- 从旧培训课件提取标题、要点和练习题

## 开始前准备

- 准备原文的副本，注明哪些表格和链接必须保留
- 说明图片要保留原文件、写图注还是只加占位

## 怎么使用

1. **拆分输入**　按文档分别转换，保留原文件名。
2. **重建层级**　区分标题、列表、引文和表格。
3. **对照抽查**　选一页复杂表格和一页图文混排，与原件对照。

## 可复制示例

> 把这份活动手册 DOCX 和培训 PPT 分别转成 Markdown。保留标题层级、编号与链接，表格尽量保持列对应，无法还原的图片写图注并标记原页。

## 预期输出

两个可独立查看的 Markdown 文件，以及需手工核对的内容清单。

## 结果怎么核对

- 确认超链接仍指向原地址
- 检查表格数字是否串列

## 项目来源

[convert-documents-to-markdown](https://github.com/anbeime/skill/tree/main/skills/convert-documents-to-markdown)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
