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

## 早期收录与来源

| Skill | 版本 | 用途 |
| --- | --- | --- |
| [self-improvement](self-improvement/SKILL.md) | `3.0.24-lite.1` | 把重要报错、用户纠正和已验证的经验写入当前项目，方便以后查找和复用。 |
| [playwright-cli](playwright-cli/SKILL.md) | `0.1.27`（CLI） | 操作浏览器、复现网页问题、检查页面和网络请求，以及编写回归测试。 |
| [skill-installer](skill-installer/SKILL.md) | Codex 内置版 | 列出可安装的 Skills，并从 OpenAI 精选目录或指定 GitHub 仓库安装 Skill。 |
| [wechat-draft](wechat-draft/SKILL.md) | 自建版 | 将已有文章与封面存入指定公众号的草稿箱，并读回核对标题、正文和封面。 |
| [universal-file-converter](universal-file-converter/SKILL.md) | `1.0.4` | 批量处理 PDF、图片和结构化数据，以及从 Word、Excel、PPT 中提取内容。 |

### 项目经验记录 · `self-improvement`

- `.learnings/ERRORS.md` 记录报错、处理办法和验证结果。
- `.learnings/LEARNINGS.md` 记录用户纠正、项目规则和已验证的经验。
- 按需创建日志，遇到重复问题时补充已有条目。精简版无需 OpenClaw 或自动钩子。

在 Codex 中可以这样调用：`$self-improvement 把刚解决的报错和验证结果记到当前项目。`

来源为 [pskoett 的 Self-Improving Agent](https://skillhub.cn/skills/clawhub_pskoett/self-improving-agent)，原包标注 MIT-0。

### 万能文件转换 · `universal-file-converter`

- 把 PDF 指定页转换为图片，拆分或合并 PDF，也可以把多张图片合成 PDF。
- 从 Word、Excel 和 PPT 中提取内容，或进行 JSON 与 CSV 等数据格式转换。
- 批量处理后查看 `converted_report.csv`，确认每个文件是否成功。部分转换需要 PyMuPDF、Pillow 或 Playwright 等依赖。Office 内容提取与保留原版式的转换是不同功能。

在 Codex 中可以这样调用：`$universal-file-converter 把 report.pdf 的第 1–3 页转成 PNG。`

来源为 [ReadyKit 在 SkillHub 发布的版本](https://skillhub.cn/skills/user_0a920786/universal-file-converter)。转换范围和依赖见[支持矩阵](universal-file-converter/references/matrix.md)。

### 网页自动化 · `playwright-cli`

- 在浏览器中打开页面、点击按钮、填写表单、读取结果和截图。
- 用控制台、网络请求和操作追踪复现网页问题，也可以把常用流程写成 Playwright 测试。
- 运行前需准备 Playwright CLI 和受支持的浏览器。当前收录的 Skill 来自 CLI `0.1.27` 对应的源码。

在 Codex 中可以这样调用：`$playwright-cli 打开本地工作台，检查省钱日报的文章预览。`

来源为 [Microsoft Playwright CLI](https://github.com/microsoft/playwright-cli/tree/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/skills/playwright-cli)，遵循 [Apache-2.0 许可证](playwright-cli/LICENSE)。

### 安装 Skill · `skill-installer`

- 列出 OpenAI 精选目录里的可安装 Skills，标明已安装项。
- 根据 GitHub 仓库或目录链接安装指定 Skill。安装脚本会检查目标目录，避免覆盖现有 Skill。
- 在 Codex 中可以这样调用：`$skill-installer 列出可以安装的 Skills。`

来源为 [OpenAI Codex 内置 Skill](https://github.com/openai/skills/tree/main/skills/.system/skill-installer)，随附 [Apache-2.0 许可证](skill-installer/LICENSE.txt)。

### 微信公众号草稿 · `wechat-draft`

- 使用已有文章和封面，保存前核对公众号的真实账号与 AppID。
- 用工作台或已授权的公众号连接存入草稿，读回确认内容。重试前先查现有草稿，避免重复创建。
- 在 Codex 中可说：`$wechat-draft 把这篇文章和封面存入我指定的公众号草稿箱，并核对结果。`

工作台接入细节见[接口与核验方法](wechat-draft/references/workbench.md)。
