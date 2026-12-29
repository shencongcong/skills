<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# Vue 与 Pinia 单元测试

分类：开发工具

Skill ID：`unit-test-vue-pinia`

[打开 Agent 使用的 SKILL.md](../../unit-test-vue-pinia/SKILL.md)

为 Vue 组件和 Pinia 状态行为写测试。关注用户操作可观察的变化，避免过度依赖内部实现。

## 适用场景

- 验证购物清单添加和删除功能
- 测试空数据、加载中和错误状态

## 开始前准备

- 提供目标组件、Store 和测试配置
- 定义预期行为与典型测试数据
- 适用于 Vue 3 和 Pinia 项目，执行测试需要项目中的 Vitest 等测试依赖。

## 怎么使用

1. **列行为**　逐一明确操作前状态与预期。
2. **编排测试**　设置 Store、组件和必要的模拟依赖。
3. **执行检查**　查看测试在预期和异常条件下的表现。

## 可复制示例

> 为 Vue 购物清单补添加、删除和空列表用例。按现有 Vitest 约定设置 Pinia，每项从用户行为或可见状态断言。

## 预期输出

一组可运行、能解释预期行为的单元测试。

## 结果怎么核对

- 确认测试之间不会共享残留 Store 状态
- 验证断言针对的是可观察行为

## 项目来源

[GitHub Copilot · unit-test-vue-pinia](https://github.com/github/awesome-copilot/tree/main/skills/unit-test-vue-pinia)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
