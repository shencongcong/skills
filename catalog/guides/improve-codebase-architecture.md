<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 寻找代码重构点

分类：开发工具

Skill ID：`improve-codebase-architecture`

[打开 Agent 使用的 SKILL.md](../../improve-codebase-architecture/SKILL.md)

先盘点现有结构，按变更成本与收益筛选候选点，便于逐项讨论是否实施。

## 适用场景

- 发现列表和详情分别维护的分类规则
- 整理多个功能共用但边界模糊的数据访问逻辑

## 开始前准备

- 说明哪类改动最耗时或容易漏改
- 准备典型调用路径和项目约定
- 向 Agent 提供项目代码和希望改善的使用场景。

## 怎么使用

1. **追踪使用路径**　定位重复决策、共享代码及其调用方。
2. **整理候选改进**　列出模块边界、影响范围和可测收益。
3. **讨论首个改动**　挑一个能独立实施并对照验证的候选。

## 可复制示例

> 检查列表、搜索与详情如何读取分类。给出两个重构候选，每个列影响文件、应保留的旧行为与验收办法。

## 预期输出

一份架构改进候选清单，附相关模块和验证建议。

## 结果怎么核对

- 核对每个建议引用的实际文件和调用方
- 检查首个候选能独立验证旧功能

## 项目来源

[Matt Pocock · improve-codebase-architecture](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
