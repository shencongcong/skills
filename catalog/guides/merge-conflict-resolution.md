<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 解决 Git 合并冲突

分类：开发工具

Skill ID：`merge-conflict-resolution`

[打开 Agent 使用的 SKILL.md](../../merge-conflict-resolution/SKILL.md)

解决冲突时，先了解两边为什么改同一段代码。Git 冲突标记消失后，还要检查调用参数、配置和业务规则是否互相兼容。

## 适用场景

- 合并分支后，同一页面同时出现新的分类和搜索改动
- 变基过程中，两个提交对同一个函数的入参有不同修改

## 开始前准备

- 先确认当前操作是 merge 还是 rebase，并区分已有的未提交改动
- 准备双方提交说明、需求背景和可运行的测试
- 需要能访问 Git 工作区和提交历史。验证合并结果需要项目的测试或可重复运行的检查。

## 怎么使用

1. **盘点冲突**　用 git status 确认当前操作和未合并文件，记录两侧都改了什么。
2. **逐处合并**　对照共同基线及双方改动，按预期行为修改。遇到无法判断的业务决定，明确列出两种结果。
3. **验证并汇报**　确认冲突标记和未合并文件都已清理，再运行相关测试，说明哪些行为得到验证。

## 可复制示例

> 查看当前 Git 冲突，先确认处于 merge 还是 rebase。逐个说明双方修改的意图，保留仍然需要的功能。运行相关测试，把需要我判断的规则单列，等我确认后再完成提交或推送。

## 预期输出

已处理的冲突文件、关键取舍、测试结果和仍需确认的事项。

## 结果怎么核对

- 查看 git status 和 git diff --check，确认冲突状态及残留标记
- 沿双方各自的用户路径跑一遍，核实必要行为没有丢失

## 项目来源

[MLOps Community · merge-conflict-resolution](https://github.com/mlopscommunity/Coding-Agents-Conference-skills/tree/master/skills/merge-conflict-resolution)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
