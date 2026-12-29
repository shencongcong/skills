<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# Obsidian 笔记数据库

分类：自动化

Skill ID：`obsidian-bases`

[打开 Agent 使用的 SKILL.md](../../obsidian-bases/SKILL.md)

将具有共同属性的 Obsidian 笔记显示成表格或卡片。重点是统一字段类型，从而让筛选和排序稳定工作。

## 适用场景

- 把读书笔记做成可筛选的阅读列表
- 将项目笔记按状态和时间汇总

## 开始前准备

- 准备一批带属性字段的笔记及副本
- 确定需展示的字段、筛选条件和排序方式
- 查看或使用特定视图需要支持相应 Bases 功能的 Obsidian 版本。

## 怎么使用

1. **核对字段**　统一名称与数据类型，标注字段缺失的记录。
2. **建立视图**　按状态和日期设置筛选及排序。
3. **抽查显示**　用近期、缺失和归档样例验证。

## 可复制示例

> 基于读书笔记建一个 Bases 视图，显示书名、状态和完成日期。添加在读视图，另设全部视图按完成日期倒序。

## 预期输出

一组能在 Obsidian 内使用的属性视图设置。

## 结果怎么核对

- 确认笔记漏填字段时仍有可预期的显示
- 核对日期排序和状态筛选是否符合要求

## 项目来源

[Obsidian · obsidian-bases](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
