<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# Obsidian 双链笔记

分类：自动化

Skill ID：`obsidian-markdown`

[打开 Agent 使用的 SKILL.md](../../obsidian-markdown/SKILL.md)

用于整理 Obsidian 里的 Markdown 笔记，包括双向链接、属性、标签和嵌入。适合先从少量笔记试做，确认链接规则后再扩大处理范围。

## 适用场景

- 把散乱的读书摘记统一成一套标题、标签和主题链接。
- 为一组会议或项目笔记补上属性和关联页面。

## 开始前准备

- 准备要整理的几份 Markdown 笔记，以及主题页的文件名或所在目录。
- 要直接修改现有库时，给运行 Skill 的工具访问相关目录的权限，并先备份或在副本中测试。
- 直接修改现有笔记时，需要让 Agent 访问相应的 Obsidian 库目录。

## 怎么使用

1. **约定命名和属性**　说明要统一的标签、日期或来源字段，并明确主题页的文件名。
2. **先整理少量笔记**　让工具保留原内容，只调整结构和属性。用 Obsidian 双链把相关笔记指向主题页。
3. **导入后检查链接**　把整理后的 Markdown 放进库，在 Obsidian 中点开链接，确认能跳到预期页面。

## 可复制示例

> 请整理这三份读书摘记，保留原文和引用，把属性统一为主题、作者、来源和标签。用双链把每份笔记连到「阅读笔记索引」。如果无法确定某个目标文件，请标出待核对，先给我三份新 Markdown 的草稿。

## 预期输出

一组带统一属性和主题双链的 Markdown 笔记。

## 结果怎么核对

- 在 Obsidian 中打开每份笔记，确认双链能跳转到正确文件。
- 检查标签和属性能被识别，原引文和文件链接仍然可用。

## 项目来源

[Obsidian · obsidian-markdown](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
