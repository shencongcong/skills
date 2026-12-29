<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# Codex 技能安装助手

分类：开发工具

Skill ID：`skill-installer`

[打开 Agent 使用的 SKILL.md](../../skill-installer/SKILL.md)

用于在 Codex 中发现和安装 Skill。可以先查看官方精选目录，也可以给出具体的 GitHub 仓库和目录。安装前核对名称、来源和已有条目，安装后验证 Codex 能找到它。

## 适用场景

- 查看 OpenAI 精选目录里有哪些技能已经安装。
- 从你确认的 GitHub 源安装一个指定 Skill。

## 开始前准备

- 使用支持 Skills 的 Codex 环境，确认可以访问目标 GitHub 仓库。
- 安装第三方 Skill 前，先核对仓库作者、对应目录和使用说明。

## 怎么使用

1. **定位目标**　说清楚是查看精选清单，还是安装你选中的项目。指定仓库时给出含 SKILL.md 的目录。
2. **核对安装状态**　确认显示的来源和技能名称正确。如果目标已经存在，先查看现有版本，再决定是否更新。
3. **安装并验证**　确认目标后安装。重新启动 Codex，使它重新加载技能，再用一个简单请求验证。

## 可复制示例

> 用 skill-installer 列出 OpenAI 精选目录里的可安装技能，并标出已安装的条目。帮我定位 jupyter-notebook，说明它来自哪个目录，等我确认后再安装。

## 预期输出

一份标明安装状态的清单，以及选中技能的来源和安装结果。

## 结果怎么核对

- 确认实际安装的是选中的技能名称和仓库路径。
- 重新启动 Codex 后，检查该技能是否可被识别。

## 项目来源

[shencongcong · skill-installer](https://github.com/shencongcong/skills/tree/main/skill-installer)

原始来源：OpenAI · Codex 内置 Skill

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
