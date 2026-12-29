<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# Git 进阶操作与恢复

分类：开发工具

Skill ID：`git-advanced-workflows`

[打开 Agent 使用的 SKILL.md](../../git-advanced-workflows/SKILL.md)

Git 有不同工具处理不同问题。想挑一个修复到另一条分支、定位哪个提交引入回归，或找回移动分支前的提交时，先判断处于哪类情况。

## 适用场景

- 用 cherry-pick 把一个修复带到维护分支
- 用 bisect 定位最早引入回归的提交，或用 reflog 找回旧提交

## 开始前准备

- 准备问题前后的已知提交、目标分支和可复跑的检查
- 查看当前分支是否共享、工作区是否干净，并记录起点
- 需要访问 Git 完整历史。涉及共享分支、改写历史或推送时，先确认操作范围和协作要求。

## 怎么使用

1. **界定目标**　确认要拣选、找回、诊断，还是整理历史。
2. **核对前置条件**　检查提交范围、分支关系和验证方法，先用只读命令确认判断。
3. **执行后复核**　按授权执行选定操作，核对新的分支指向和验证结果。

## 可复制示例

> 主分支修好了一个 Bug，要补到维护分支。请先查目标提交依赖哪些改动，说明可否单独 cherry-pick，并给出本地验证方案，等我确认再执行。

## 预期输出

一份带起点、目标提交及验证方式的操作方案或执行记录。

## 结果怎么核对

- 核对目标分支只包含预期提交及必要依赖
- 若需修改共享历史，单独复核授权和回退依据

## 项目来源

[wshobson · git-advanced-workflows](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/git-advanced-workflows)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
