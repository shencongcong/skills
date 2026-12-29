# 个人 Skills 仓库

收录我在 Codex 日常开发中使用的 Skills。每个 Skill 在仓库根目录下有独立目录，使用说明见对应的 `SKILL.md`。

## 小程序技能目录

[查看「Skill 好用指南」](catalog/README.md)，按程序员、办公提效、公众号创作等场景查找 Skill。每条都链接到仓库根目录下的独立 `SKILL.md`，也提供中文指南、可复制示例和出处。

安装时使用对应的完整 Skill 目录。新增的中文工作流程由本仓库整理编写，相关项目和来源见各条指南。已有 Skill 的支持文件、依赖和许可证说明请查阅原目录。

## 目前收录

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
