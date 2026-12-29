<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 修复后验证

分类：开发工具

Skill ID：`verification-before-completion`

[打开 Agent 使用的 SKILL.md](../../verification-before-completion/SKILL.md)

在原出错环境复测用户操作，避免把一次构建结果当成完整验收。

## 适用场景

- 修复小程序详情页白屏后检查首页、详情和返回
- 合并前确认原失败测试已通过

## 开始前准备

- 记下原失败的操作、输入和报错
- 区分能够在终端执行的检查和需要模拟器的检查
- 准备原始复现步骤、预期结果和可运行的目标环境。

## 怎么使用

1. **列验收条件**　写清需要验证的页面行为、检查项和出错环境。
2. **重做原步骤**　运行对应命令或重新操作页面，记录新结果。
3. **对照报告**　说明实际通过、失败或因环境限制未验证的项目。

## 可复制示例

> 用原有的微信基础库版本复测「首页搜索 Excel → 打开详情 → 返回」。分别记录编译、页面内容、搜索状态和控制台新增错误。

## 预期输出

一份按验收条件整理的验证记录，明确已通过和未验证的项目。

## 结果怎么核对

- 逐项核对验证是否覆盖原报错路径
- 检查通过结论是否有对应的实测结果

## 项目来源

[Superpowers · verification-before-completion](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
