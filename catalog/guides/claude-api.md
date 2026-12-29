<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# Claude API 开发参考

分类：开发工具

Skill ID：`claude-api`

[打开 Agent 使用的 SKILL.md](../../claude-api/SKILL.md)

为 Claude API 接入查找官方 SDK 和接口用法。先确认语言、现有版本与功能，再给符合项目结构的示例。

## 适用场景

- 在 Python 项目里添加流式回复
- 为现有调用补充超时和错误处理

## 开始前准备

- 注明语言、SDK 版本和调用场景
- 使用环境变量管理密钥，提供去除密钥的错误信息

## 怎么使用

1. **查文档**　按语言与版本定位官方接口说明。
2. **写最小示例**　演示正常调用和必要的错误处理。
3. **本地检查**　区分连接成功、超时和配置问题。

## 可复制示例

> 为我现有的 Python 工具写 Claude 流式输出的最小示例，密钥从环境变量读取，给出依赖、运行方式和超时处理。

## 预期输出

一份与项目语言匹配的 SDK 示例与配置说明。

## 结果怎么核对

- 检查示例的接口名称和参数出自对应版本文档
- 确认日志不包含密钥

## 项目来源

[Anthropic · claude-api](https://github.com/anthropics/skills/tree/main/skills/claude-api)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
