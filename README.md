# Skill 好用指南

「丛哥说AI技能」维护的个人 Agent Skills 仓库，与微信小程序「Skill 好用指南」共用技能目录。仓库收录 **85 个 Skill**，每个都有独立目录和 `SKILL.md`，可按任务选择后安装到 Codex 等支持 Agent Skills 的工具。

[浏览完整技能目录](catalog/README.md) · [查看 JSON 数据](catalog/skills.json)

## 按任务找 Skill

| 分类 | 数量 | 代表 Skill |
| --- | ---: | --- |
| 办公文档 | 14 | [Excel 表格清洗](xlsx/SKILL.md)、[PDF 表格提取](pdf-processing-pro/SKILL.md)、[从大纲生成 PPT](ppt-generator/SKILL.md) |
| 内容创作 | 16 | [公众号选题](wewrite-topic/SKILL.md)、[从素材写初稿](wewrite-write/SKILL.md)、[保存公众号草稿](wechat-draft/SKILL.md) |
| 图像视频 | 15 | [小红书图卡](baoyu-xhs-images/SKILL.md)、[文章封面](baoyu-cover-image/SKILL.md)、[短视频字幕](remotion-captions/SKILL.md) |
| 开发工具 | 32 | [解决 Git 合并冲突](merge-conflict-resolution/SKILL.md)、[代码改动审查](code-review/SKILL.md)、[修复后验证](verification-before-completion/SKILL.md) |
| 自动化 | 8 | [技能目录体检](skill-auditor/SKILL.md)、[Obsidian 笔记整理](obsidian-skills-integrated/SKILL.md)、[邮件整理与回复草稿](email-concierge/SKILL.md) |

如果你在找 Git 工具，可以从[解决合并冲突](merge-conflict-resolution/SKILL.md)、[整理提交](git-commit/SKILL.md)、[Worktree 并行开发](using-git-worktrees/SKILL.md)开始。也可以去 [完整目录](catalog/README.md#按使用场景查找) 找「程序员」分类，里面有 21 个 Skill。

## 安装并使用

使用 Node.js 22.20 或更新版本，在你要使用这个 Skill 的项目目录里执行。下面只安装「解决 Git 合并冲突」这一项。

```sh
npx skills add shencongcong/skills --skill merge-conflict-resolution -a codex
```

安装后，在 Codex 中用下面这条指令。先确认工作区里正在处理的分支，再核对合并后的行为和测试结果。

```text
$merge-conflict-resolution 先列出冲突文件，说明两边分别改了什么。解决冲突后运行相关测试，把需要我决定的业务取舍单列，暂不提交或推送。
```

手动安装时，可以将对应的完整 Skill 目录复制到项目的 `.agents/skills/`。有些 Skill 会用到项目现有的开发环境、CLI 或平台账号，运行条件见对应的 `SKILL.md`。 [Skills CLI 文档](https://github.com/vercel-labs/skills) · [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

## 文件怎么找

- `<skill-id>/SKILL.md` 是 Agent 加载的工作流程，随附资源位于同一 Skill 目录。
- [中文指南](catalog/README.md) 提供按场景索引、可复制示例和上游来源。
- [导出脚本](scripts/export-catalog.cjs) 用小程序里的分类和指南数据生成 GitHub 索引。目录的维护命令见[更新目录](catalog/README.md#更新目录)。

新增的中文工作流程由本仓库整理编写。第三方来源及相应的运行条件、许可证见各 Skill 的中文指南和上游项目。
