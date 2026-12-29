<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 排查 GitHub Actions 失败

分类：开发工具

Skill ID：`gh-fix-ci`

[打开 Agent 使用的 SKILL.md](../../gh-fix-ci/SKILL.md)

适合本地通过但 PR 检查失败时定位原因。先从失败的 job 和第一条有用的错误走到方案，再确认是否改代码。

## 适用场景

- 定位 PR 为什么在安装依赖时失败
- 区分测试失败和 CI 环境配置问题

## 开始前准备

- 准备仓库、PR 编号及有权限的 GitHub CLI
- 记录本地运行的命令和环境版本
- 需要 GitHub CLI 已登录，并有权限访问该 PR 的 Actions 检查和日志。

## 怎么使用

1. **找失败检查**　在 PR 上确认 GitHub Actions 的失败任务。
2. **读关键日志**　标出出错步骤、首条相关错误及其上下文。
3. **给修复方案**　提出可验证的最小改动，等确认后实施。

## 可复制示例

> 检查当前 PR 失败的 GitHub Actions。列出 job、步骤和第一条有效错误，解释是在哪个阶段失败，先给出修复与验证方案。

## 预期输出

一份带失败检查入口、日志摘要和修复建议的记录。

## 结果怎么核对

- 确认记录指向正确的 PR 和运行批次
- 区分已由日志证实的事实和待验证的原因

## 项目来源

[OpenAI · gh-fix-ci](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
