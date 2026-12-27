# 个人 Skills 仓库

收录我在 Codex 日常开发中使用的 Skills。每个 Skill 在仓库根目录下有独立目录，使用说明见对应的 `SKILL.md`。

## 目前收录

| Skill | 版本 | 用途 |
| --- | --- | --- |
| [self-improvement](self-improvement/SKILL.md) | `3.0.24-lite.1` | 把重要报错、用户纠正和已验证的经验写入当前项目，方便以后查找和复用。 |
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
