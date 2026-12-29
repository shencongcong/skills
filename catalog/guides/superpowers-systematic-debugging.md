<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 按证据定位程序故障

分类：开发工具

Skill ID：`superpowers-systematic-debugging`

[打开 Agent 使用的 SKILL.md](../../superpowers-systematic-debugging/SKILL.md)

用复现和证据定位程序故障。对比正常和异常输入，先形成可证伪的假设，再处理根因。

## 适用场景

- 排查同一关键词偶尔搜索为空
- 追踪本地缓存更新后界面没有刷新

## 开始前准备

- 提供复现条件、日志和至少一份样例输入
- 说明最近变动及能否稳定复现
- 最好提供可复现步骤、日志或失败的测试。

## 怎么使用

1. **建立对照**　记录正常和异常各一条路径。
2. **验证假设**　逐步追踪输入、状态和输出，缩小范围。
3. **检查修复**　用原始复现和邻近场景确认。

## 可复制示例

> 排查为什么笔记搜索有时为空。先比对同一关键词在正常与异常路径中的筛选输入和索引状态，再报告根因证据。

## 预期输出

一份包含复现、定位证据和验证方式的记录。

## 结果怎么核对

- 确认修复能覆盖原始输入
- 复核是否引入新的空结果或状态错误

## 项目来源

[Superpowers · superpowers-systematic-debugging](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
