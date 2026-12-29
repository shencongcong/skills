<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 创建和测试你的 Skill

分类：自动化

Skill ID：`skill-creator`

[打开 Agent 使用的 SKILL.md](../../skill-creator/SKILL.md)

把重复做法写成可复用的 Skill，并用触发和输出用例判断说明是否清晰。先写可靠流程，再根据实测修改。

## 适用场景

- 为读书笔记整理建立专用 Skill
- 优化一个经常触发错误的操作指南

## 开始前准备

- 准备真实任务案例及样例输入输出
- 说明目标 Agent、可用工具和不适用场景

## 怎么使用

1. **写触发说明**　列任务特征和应排除的情况。
2. **编写流程**　定义输入、操作和可验证输出。
3. **验证并迭代**　用正例、反例及边界例调整表述。

## 可复制示例

> 把每周收集读书笔记的流程写成 Skill。给三种应触发、两种不应触发的输入，并检查每个例子输出是否齐全。

## 预期输出

一份可安装的 Skill 草稿及评测用例。

## 结果怎么核对

- 确认反例不会触发该流程
- 在两组不同输入中核对输出格式

## 项目来源

[Anthropic · skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
