<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 整理 GitHub 评审意见

分类：开发工具

Skill ID：`gh-address-comments`

[打开 Agent 使用的 SKILL.md](../../gh-address-comments/SKILL.md)

把 PR 的评审意见整理成可执行的修改清单。先确认 PR 和分支，再区分未解决、已经处理和待讨论事项。

## 适用场景

- 把多轮 PR 评审意见集中整理
- 交接尚未完成的评审待办

## 开始前准备

- 确认仓库、分支和 PR 编号
- 说明是否只需汇总，或也要修改已确认事项
- 需要已登录并有项目访问权限的 GitHub CLI，以及当前项目对应的 PR。

## 怎么使用

1. **对准上下文**　先核对当前分支的 PR。
2. **分类评论**　记录文件、位置和预期修改。
3. **标记待定**　为需要作者确认的意见列出原因。

## 可复制示例

> 整理这个 PR 尚未解决的评审意见。按文件分组并标原评论位置，列出候选修复。需要讨论的项单列。

## 预期输出

一份可回到原评论核对的评审待办。

## 结果怎么核对

- 确认没有把已解决线程列为待办
- 核对行号变动后的评论上下文

## 项目来源

[OpenAI · gh-address-comments](https://github.com/openai/skills/tree/main/skills/.curated/gh-address-comments)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
