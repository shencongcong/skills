# Skill 好用指南

「丛哥说AI技能」维护的个人 Agent Skills 仓库，与微信小程序「Skill 好用指南」共用技能目录。每个 Skill 都有独立目录和 `SKILL.md`，可按任务选择后安装到 Codex 等支持 Agent Skills 的工具。

[按使用场景查找](#按使用场景查找) · [浏览全部技能](#按分类浏览全部技能) · [查看 JSON 数据](catalog/skills.json)

## 按任务找 Skill

| 分类 | 代表 Skill |
| --- | --- |
| 办公文档 | [Excel 表格清洗](xlsx/SKILL.md)、[PDF 表格提取](pdf-processing-pro/SKILL.md)、[从大纲生成 PPT](ppt-generator/SKILL.md) |
| 内容创作 | [公众号选题](wewrite-topic/SKILL.md)、[从素材写初稿](wewrite-write/SKILL.md)、[保存公众号草稿](wechat-draft/SKILL.md) |
| 图像视频 | [小红书图卡](baoyu-xhs-images/SKILL.md)、[文章封面](baoyu-cover-image/SKILL.md)、[短视频字幕](remotion-captions/SKILL.md) |
| 开发工具 | [解决 Git 合并冲突](merge-conflict-resolution/SKILL.md)、[代码改动审查](code-review/SKILL.md)、[修复后验证](verification-before-completion/SKILL.md) |
| 自动化 | [技能目录体检](skill-auditor/SKILL.md)、[Obsidian 笔记整理](obsidian-skills-integrated/SKILL.md)、[邮件整理与回复草稿](email-concierge/SKILL.md) |

如果你在找 Git 工具，可以从[解决合并冲突](merge-conflict-resolution/SKILL.md)、[整理提交](git-commit/SKILL.md)、[Worktree 并行开发](using-git-worktrees/SKILL.md)开始。也可以在本页的[使用场景目录](#按使用场景查找)找「程序员」分类。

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

<!-- SKILL-CATALOG:START -->

## 按使用场景查找

### 公众号创作（12）

选题 → 写稿 → 审稿 → 排版 → 存草稿 → 复盘

- [公众号选题与热点整理](catalog/guides/wewrite-topic.md) · 选题
- [资料调研与写作](catalog/guides/content-research-writer.md) · 找资料
- [从素材写成公众号初稿](catalog/guides/wewrite-write.md) · 写稿
- [让草稿更自然](catalog/guides/humanizer.md) · 润色
- [公众号文章审稿与事实核对](catalog/guides/wewrite-review.md) · 审稿
- [为文章设计配图](catalog/guides/article-illustrator.md) · 配图
- [文章封面生成](catalog/guides/baoyu-cover-image.md) · 封面
- [公众号文章排版](catalog/guides/baoyu-format-markdown.md) · 排版
- [公众号排版与推送草稿箱](catalog/guides/wewrite-publish.md) · 排版与草稿
- [微信公众号草稿保存](catalog/guides/wechat-draft.md) · 存草稿
- [公众号草稿与发布](catalog/guides/baoyu-post-to-wechat.md) · 发布
- [公众号文章数据复盘](catalog/guides/wewrite-stats.md) · 复盘

### 小红书创作（9）

改写文案 → 拆分图卡 → 制作封面

- [一稿改成小红书或抖音版](catalog/guides/wewrite-rewrite.md) · 文案
- [小红书图卡](catalog/guides/baoyu-xhs-images.md) · 图卡
- [文章封面生成](catalog/guides/baoyu-cover-image.md) · 封面
- [一键做信息图](catalog/guides/baoyu-infographic.md) · 信息图
- [海报与静态视觉设计](catalog/guides/canvas-design.md) · 海报
- [产品卖点文案](catalog/guides/product-marketing-copywriter.md) · 卖点
- [手绘插画风格提示词](catalog/guides/handraw-style.md) · 插画
- [用代码生成图案](catalog/guides/algorithmic-art.md) · 图案
- [应用 Anthropic 品牌样式](catalog/guides/brand-guidelines.md) · 视觉规范

### 短视频制作（8）

- [一稿改成小红书或抖音版](catalog/guides/wewrite-rewrite.md) · 文案
- [视频关键帧提取](catalog/guides/video-frame-extractor.md) · 取帧
- [音频转文字](catalog/guides/qwen3-asr-assistant.md) · 转写
- [给短视频添加字幕](catalog/guides/remotion-captions.md) · 字幕
- [创建可复用的短视频模板](catalog/guides/remotion-create.md) · 视频模板
- [字幕转白板动画](catalog/guides/srt-whiteboard-animation.md) · 白板动画
- [视频字幕长图](catalog/guides/native-subtitle-quote-image.md) · 字幕长图
- [制作 Slack 动图](catalog/guides/slack-gif-creator.md) · 动图

### 办公提效（18）

- [Excel 表格清洗](catalog/guides/xlsx.md) · 表格对账
- [PDF 表格提取](catalog/guides/pdf-processing-pro.md) · 提取表格
- [从大纲生成 PPT](catalog/guides/ppt-generator.md) · 做 PPT
- [万能文件转换](catalog/guides/universal-file-converter.md) · 文件转换
- [按岗位整理简历](catalog/guides/tailored-resume-generator.md) · 整理简历
- [团队通知与工作周报](catalog/guides/internal-comms.md) · 写周报
- [给文档和演示统一主题](catalog/guides/theme-factory.md) · 统一版式
- [帮你审视 AI 生成的方案](catalog/guides/discernment-nudge.md) · 检查方案
- [文档转 Markdown](catalog/guides/convert-documents-to-markdown.md)
- [把数据讲清楚](catalog/guides/data-storytelling.md)
- [论文阅读助手](catalog/guides/paper-analysis-assistant.md)
- [协作撰写方案与说明](catalog/guides/doc-coauthoring.md)
- [创建和编辑 Word 文档](catalog/guides/docx.md)
- [PDF 阅读与页面整理](catalog/guides/pdf.md)
- [编辑已有 PPT 演示稿](catalog/guides/pptx.md)
- [创建 Jupyter Notebook](catalog/guides/jupyter-notebook.md)
- [查看公开数据集](catalog/guides/huggingface-datasets.md)
- [查找 AI 论文和项目](catalog/guides/huggingface-papers.md)

### 程序员（21）

需求 → 实现 → 调试与测试 → 审查与交付

- [用项目文档澄清需求](catalog/guides/grill-with-docs.md) · 澄清需求
- [梳理业务术语与模型](catalog/guides/domain-modeling.md) · 业务建模
- [把需求写成实施计划](catalog/guides/superpowers-writing-plans.md) · 开发计划
- [前端界面设计](catalog/guides/frontend-design.md) · 页面设计
- [React 组件组合模式](catalog/guides/composition-patterns.md) · 组件设计
- [用 Git Worktree 并行开发](catalog/guides/using-git-worktrees.md) · 分支开发
- [测试驱动开发](catalog/guides/tdd.md) · 测试驱动开发
- [按证据定位程序故障](catalog/guides/superpowers-systematic-debugging.md) · 故障排查
- [解决 Git 合并冲突](catalog/guides/merge-conflict-resolution.md) · 解决代码冲突
- [Git 进阶操作与恢复](catalog/guides/git-advanced-workflows.md) · Git 进阶与恢复
- [Vue 与 Pinia 单元测试](catalog/guides/unit-test-vue-pinia.md) · 单元测试
- [Playwright 网页自动化](catalog/guides/playwright-cli.md) · 网页验证
- [修复后验证](catalog/guides/verification-before-completion.md) · 修复后验证
- [整理 Git 提交](catalog/guides/git-commit.md) · 整理 Git 提交
- [代码改动审查](catalog/guides/code-review.md) · 代码审查
- [整理 GitHub 评审意见](catalog/guides/gh-address-comments.md) · 处理评审反馈
- [排查 GitHub Actions 失败](catalog/guides/gh-fix-ci.md) · 排查 CI
- [开发分支收尾与交付](catalog/guides/finishing-a-development-branch.md) · 合并与 PR
- [React 页面性能检查](catalog/guides/vercel-react-best-practices.md) · 性能检查
- [寻找代码重构点](catalog/guides/improve-codebase-architecture.md) · 寻找重构点
- [为项目写 README](catalog/guides/create-readme.md) · 项目文档

### 开发与自动化（40）

- [把流程画成图](catalog/guides/diagram-design.md)
- [项目架构可视化](catalog/guides/archify.md)
- [前端界面设计](catalog/guides/frontend-design.md)
- [拆解开发任务](catalog/guides/superpowers.md)
- [技能目录体检](catalog/guides/skill-auditor.md)
- [Obsidian 笔记整理](catalog/guides/obsidian-skills-integrated.md)
- [多 Agent 任务分工](catalog/guides/agent-team.md)
- [邮件整理与回复草稿](catalog/guides/email-concierge.md)
- [Claude 学习指南](catalog/guides/academy-guide.md)
- [Claude API 开发参考](catalog/guides/claude-api.md)
- [开发 MCP 服务](catalog/guides/mcp-builder.md)
- [创建和测试你的 Skill](catalog/guides/skill-creator.md)
- [制作交互式网页作品](catalog/guides/web-artifacts-builder.md)
- [测试网页交互](catalog/guides/webapp-testing.md)
- [Obsidian 双链笔记](catalog/guides/obsidian-markdown.md)
- [Obsidian 画布](catalog/guides/json-canvas.md)
- [Obsidian 笔记数据库](catalog/guides/obsidian-bases.md)
- [React 组件组合模式](catalog/guides/composition-patterns.md)
- [React 页面性能检查](catalog/guides/vercel-react-best-practices.md)
- [网页界面可用性检查](catalog/guides/web-design-guidelines.md)
- [排查 GitHub Actions 失败](catalog/guides/gh-fix-ci.md)
- [整理 GitHub 评审意见](catalog/guides/gh-address-comments.md)
- [整理 Git 提交](catalog/guides/git-commit.md)
- [为项目写 README](catalog/guides/create-readme.md)
- [Vue 与 Pinia 单元测试](catalog/guides/unit-test-vue-pinia.md)
- [用 Git Worktree 并行开发](catalog/guides/using-git-worktrees.md)
- [开发分支收尾与交付](catalog/guides/finishing-a-development-branch.md)
- [修复后验证](catalog/guides/verification-before-completion.md)
- [把需求写成实施计划](catalog/guides/superpowers-writing-plans.md)
- [按证据定位程序故障](catalog/guides/superpowers-systematic-debugging.md)
- [寻找代码重构点](catalog/guides/improve-codebase-architecture.md)
- [代码改动审查](catalog/guides/code-review.md)
- [测试驱动开发](catalog/guides/tdd.md)
- [用项目文档澄清需求](catalog/guides/grill-with-docs.md)
- [梳理业务术语与模型](catalog/guides/domain-modeling.md)
- [解决 Git 合并冲突](catalog/guides/merge-conflict-resolution.md)
- [Git 进阶操作与恢复](catalog/guides/git-advanced-workflows.md)
- [项目经验与报错记录](catalog/guides/self-improvement.md)
- [Playwright 网页自动化](catalog/guides/playwright-cli.md)
- [Codex 技能安装助手](catalog/guides/skill-installer.md)

## 按分类浏览全部技能

共 **85 个 Skill**。

### 办公文档（14）

| Skill 指南 | 用途 | 安装文件 | 来源 |
| --- | --- | --- | --- |
| [Excel 表格清洗](catalog/guides/xlsx.md) | 清理重复数据、补齐公式，把多份台账整理成可核对的表格。 | [SKILL.md](xlsx/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/xlsx) |
| [PDF 表格提取](catalog/guides/pdf-processing-pro.md) | 批量提取 PDF 表单和表格，也可处理需要 OCR 的扫描件。 | [SKILL.md](pdf-processing-pro/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/pdf-processing-pro) |
| [从大纲生成 PPT](catalog/guides/ppt-generator.md) | 把主题和文字大纲整理成有页面结构的演示文稿。 | [SKILL.md](ppt-generator/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/ppt-generator) |
| [文档转 Markdown](catalog/guides/convert-documents-to-markdown.md) | 提取 Word、PPT、Excel 或 PDF 的文字与结构，方便整理成笔记。 | [SKILL.md](convert-documents-to-markdown/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/convert-documents-to-markdown) |
| [把数据讲清楚](catalog/guides/data-storytelling.md) | 用图表和业务背景把分析结果组织成便于理解的汇报。 | [SKILL.md](data-storytelling/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/data-storytelling) |
| [论文阅读助手](catalog/guides/paper-analysis-assistant.md) | 梳理论文的研究问题、方法和结论，辅助整理阅读笔记。 | [SKILL.md](paper-analysis-assistant/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/paper-analysis-assistant) |
| [协作撰写方案与说明](catalog/guides/doc-coauthoring.md) | 把写文档分为梳理背景、组织草稿和检查读者能否理解几个步骤。 | [SKILL.md](doc-coauthoring/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) |
| [创建和编辑 Word 文档](catalog/guides/docx.md) | 整理 Word 内容与样式，处理标题层级、表格、目录和页码。 | [SKILL.md](docx/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/docx) |
| [PDF 阅读与页面整理](catalog/guides/pdf.md) | 提取 PDF 文字和图片，合并文件或按指定页码拆分、调整页面。 | [SKILL.md](pdf/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/pdf) |
| [编辑已有 PPT 演示稿](catalog/guides/pptx.md) | 读取和修改 PowerPoint 文件，调整页面布局、替换内容或整理演讲备注。 | [SKILL.md](pptx/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/pptx) |
| [创建 Jupyter Notebook](catalog/guides/jupyter-notebook.md) | 将数据分析或教学练习组织成有说明、有代码的 Notebook。 | [SKILL.md](jupyter-notebook/SKILL.md) | [上游](https://github.com/openai/skills/tree/main/skills/.curated/jupyter-notebook) |
| [查看公开数据集](catalog/guides/huggingface-datasets.md) | 查看 Hugging Face 数据集的字段、样例、数据划分和统计。 | [SKILL.md](huggingface-datasets/SKILL.md) | [上游](https://github.com/huggingface/skills/tree/main/skills/huggingface-datasets) |
| [查找 AI 论文和项目](catalog/guides/huggingface-papers.md) | 查询论文的作者、摘要及关联的模型、数据集和项目。 | [SKILL.md](huggingface-papers/SKILL.md) | [上游](https://github.com/huggingface/skills/tree/main/skills/huggingface-papers) |
| [万能文件转换](catalog/guides/universal-file-converter.md) | 把 PDF 页面导出为图片，批量拆合文件，或转换常用数据格式。 | [SKILL.md](universal-file-converter/SKILL.md) | [上游](https://github.com/shencongcong/skills/tree/main/universal-file-converter) |

### 内容创作（16）

| Skill 指南 | 用途 | 安装文件 | 来源 |
| --- | --- | --- | --- |
| [资料调研与写作](catalog/guides/content-research-writer.md) | 把已有资料整理成提纲和草稿，并保留关键出处。 | [SKILL.md](content-research-writer/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/content-research-writer) |
| [为文章设计配图](catalog/guides/article-illustrator.md) | 判断文章哪些段落需要插图，给出配图主题和构图。 | [SKILL.md](article-illustrator/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/article-illustrator) |
| [让草稿更自然](catalog/guides/humanizer.md) | 清理套话和生硬表达，保留原稿里的事实与语气。 | [SKILL.md](humanizer/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/humanizer) |
| [产品卖点文案](catalog/guides/product-marketing-copywriter.md) | 从产品资料中提炼有依据的卖点，给出不同长度的文案。 | [SKILL.md](product-marketing-copywriter/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/product-marketing-copywriter) |
| [按岗位整理简历](catalog/guides/tailored-resume-generator.md) | 根据目标岗位调整简历重点，突出已有项目和经历。 | [SKILL.md](tailored-resume-generator/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/tailored-resume-generator) |
| [帮你审视 AI 生成的方案](catalog/guides/discernment-nudge.md) | 针对一份草稿或建议提出复核问题，帮助发现关键假设和待确认的事实。 | [SKILL.md](discernment-nudge/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/discernment-nudge) |
| [团队通知与工作周报](catalog/guides/internal-comms.md) | 把团队工作信息整理为进度更新、内部通知或常见问题。 | [SKILL.md](internal-comms/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/internal-comms) |
| [公众号文章排版](catalog/guides/baoyu-format-markdown.md) | 整理文章的标题、段落和列表，将中文稿件排成便于发布的 Markdown。 | [SKILL.md](baoyu-format-markdown/SKILL.md) | [上游](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-format-markdown) |
| [公众号草稿与发布](catalog/guides/baoyu-post-to-wechat.md) | 将 Markdown 或 HTML 稿件整理到微信公众号发布流程。 | [SKILL.md](baoyu-post-to-wechat/SKILL.md) | [上游](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-post-to-wechat) |
| [公众号选题与热点整理](catalog/guides/wewrite-topic.md) | 结合受众、热点与历史文章提出选题，按相关性排序并查重。 | [SKILL.md](wewrite-topic/SKILL.md) | [上游](https://github.com/imraywang/wewrite/tree/main/skills/wewrite-topic) |
| [从素材写成公众号初稿](catalog/guides/wewrite-write.md) | 先明确读者、文章结构和主要观点，再把素材写成带来源线索的初稿。 | [SKILL.md](wewrite-write/SKILL.md) | [上游](https://github.com/imraywang/wewrite/tree/main/skills/wewrite-write) |
| [公众号文章审稿与事实核对](catalog/guides/wewrite-review.md) | 检查稿件的事实、引用和表达，标出待补证据的内容和修改建议。 | [SKILL.md](wewrite-review/SKILL.md) | [上游](https://github.com/imraywang/wewrite/tree/main/skills/wewrite-review) |
| [一稿改成小红书或抖音版](catalog/guides/wewrite-rewrite.md) | 按目标平台重新组织重点和节奏，把长文改成图文笔记或口播稿。 | [SKILL.md](wewrite-rewrite/SKILL.md) | [上游](https://github.com/imraywang/wewrite/tree/main/skills/wewrite-rewrite) |
| [公众号排版与推送草稿箱](catalog/guides/wewrite-publish.md) | 把文章排成公众号兼容的 HTML，配置接口后可推送到草稿箱。 | [SKILL.md](wewrite-publish/SKILL.md) | [上游](https://github.com/imraywang/wewrite/tree/main/skills/wewrite-publish) |
| [公众号文章数据复盘](catalog/guides/wewrite-stats.md) | 回填阅读数据，回顾不同内容的表现并整理下一轮选题建议。 | [SKILL.md](wewrite-stats/SKILL.md) | [上游](https://github.com/imraywang/wewrite/tree/main/skills/wewrite-stats) |
| [微信公众号草稿保存](catalog/guides/wechat-draft.md) | 将已有文章和封面存入指定公众号的草稿箱，并读回核对。 | [SKILL.md](wechat-draft/SKILL.md) | [上游](https://github.com/shencongcong/skills/tree/main/wechat-draft) |

### 图像视频（15）

| Skill 指南 | 用途 | 安装文件 | 来源 |
| --- | --- | --- | --- |
| [视频字幕长图](catalog/guides/native-subtitle-quote-image.md) | 从有权使用的视频中选取带字幕的画面，组合成可阅读的长图。 | [SKILL.md](native-subtitle-quote-image/SKILL.md) | [上游](https://github.com/chengyi-ai/native-subtitle-quote-image) |
| [视频关键帧提取](catalog/guides/video-frame-extractor.md) | 按给定的时间点从视频取帧，便于记录镜头和挑选封面。 | [SKILL.md](video-frame-extractor/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/video-frame-extractor) |
| [字幕转白板动画](catalog/guides/srt-whiteboard-animation.md) | 按字幕的时间轴组织手绘解说内容，辅助制作白板式视频。 | [SKILL.md](srt-whiteboard-animation/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/srt-whiteboard-animation) |
| [手绘插画风格提示词](catalog/guides/handraw-style.md) | 为主题选择相应的手绘质感、构图和色彩，形成生图描述。 | [SKILL.md](handraw-style/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/handraw-style) |
| [音频转文字](catalog/guides/qwen3-asr-assistant.md) | 将提供的录音转写成文本，方便回查和后续整理。 | [SKILL.md](qwen3-asr-assistant/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/qwen3-asr-assistant) |
| [用代码生成图案](catalog/guides/algorithmic-art.md) | 用 p5.js 绘制生成式图案，支持调节颜色、密度等参数。 | [SKILL.md](algorithmic-art/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) |
| [应用 Anthropic 品牌样式](catalog/guides/brand-guidelines.md) | 将 Anthropic 的品牌色和字体规则应用于演示或设计稿。 | [SKILL.md](brand-guidelines/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/brand-guidelines) |
| [海报与静态视觉设计](catalog/guides/canvas-design.md) | 从主题和文案出发，制作可导出的海报或静态设计稿。 | [SKILL.md](canvas-design/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/canvas-design) |
| [制作 Slack 动图](catalog/guides/slack-gif-creator.md) | 制作适合在 Slack 中使用的轻量循环 GIF。 | [SKILL.md](slack-gif-creator/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/slack-gif-creator) |
| [给文档和演示统一主题](catalog/guides/theme-factory.md) | 给演示、文档或网页应用一致的色彩与字体，也可以为内容定制主题。 | [SKILL.md](theme-factory/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/theme-factory) |
| [小红书图卡](catalog/guides/baoyu-xhs-images.md) | 把一篇文章拆成多张信息卡片，统一封面、配色与排版。 | [SKILL.md](baoyu-xhs-images/SKILL.md) | [上游](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-xhs-images) |
| [一键做信息图](catalog/guides/baoyu-infographic.md) | 把步骤、对比或时间线组织成一张易读的信息图。 | [SKILL.md](baoyu-infographic/SKILL.md) | [上游](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-infographic) |
| [文章封面生成](catalog/guides/baoyu-cover-image.md) | 根据主题生成文章封面，可调整构图、配色和画面比例。 | [SKILL.md](baoyu-cover-image/SKILL.md) | [上游](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-cover-image) |
| [创建可复用的短视频模板](catalog/guides/remotion-create.md) | 从素材和脚本创建 Remotion 项目或视频场景，便于系列内容沿用同一套版式。 | [SKILL.md](remotion-create/SKILL.md) | [上游](https://github.com/remotion-dev/skills/tree/main/skills/remotion-create) |
| [给短视频添加字幕](catalog/guides/remotion-captions.md) | 把带时间信息的字幕做成 Remotion 字幕层，控制位置、换行和高亮。 | [SKILL.md](remotion-captions/SKILL.md) | [上游](https://github.com/remotion-dev/skills/tree/main/skills/remotion-captions) |

### 开发工具（32）

| Skill 指南 | 用途 | 安装文件 | 来源 |
| --- | --- | --- | --- |
| [把流程画成图](catalog/guides/diagram-design.md) | 将文字里的步骤、角色和关系整理成流程图或时序图。 | [SKILL.md](diagram-design/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/diagram-design) |
| [项目架构可视化](catalog/guides/archify.md) | 根据项目说明梳理模块和接口，生成便于讨论的系统图。 | [SKILL.md](archify/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/archify) |
| [前端界面设计](catalog/guides/frontend-design.md) | 把页面需求拆成内容层级、组件、交互状态和布局方案。 | [SKILL.md](frontend-design/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/frontend-design) |
| [拆解开发任务](catalog/guides/superpowers.md) | 整理需求、实现步骤与验证方式，帮助推进软件改动。 | [SKILL.md](superpowers/SKILL.md) | [上游](https://github.com/obra/superpowers) |
| [Claude 学习指南](catalog/guides/academy-guide.md) | 按学习目标查找 Claude Academy 的课程和教程。 | [SKILL.md](academy-guide/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/academy-guide) |
| [Claude API 开发参考](catalog/guides/claude-api.md) | 查询 Claude API 和 SDK 的用法，辅助接入流式响应、工具调用等功能。 | [SKILL.md](claude-api/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/claude-api) |
| [开发 MCP 服务](catalog/guides/mcp-builder.md) | 为 AI 工具接入外部数据或服务，设计 MCP 工具接口与输入结构。 | [SKILL.md](mcp-builder/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) |
| [制作交互式网页作品](catalog/guides/web-artifacts-builder.md) | 用前端组件制作包含筛选、切换和状态联动的 HTML 作品。 | [SKILL.md](web-artifacts-builder/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) |
| [测试网页交互](catalog/guides/webapp-testing.md) | 用 Playwright 验证本地网页的交互流程，记录截图和异常。 | [SKILL.md](webapp-testing/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) |
| [React 组件组合模式](catalog/guides/composition-patterns.md) | 用组件组合与状态上移整理复杂组件接口，减少难懂的参数组合。 | [SKILL.md](composition-patterns/SKILL.md) | [上游](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) |
| [React 页面性能检查](catalog/guides/vercel-react-best-practices.md) | 检查 React 和 Next.js 项目的数据请求、加载体积和重复渲染。 | [SKILL.md](vercel-react-best-practices/SKILL.md) | [上游](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) |
| [网页界面可用性检查](catalog/guides/web-design-guidelines.md) | 从界面代码检查表单、键盘导航、响应式布局和可访问性。 | [SKILL.md](web-design-guidelines/SKILL.md) | [上游](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) |
| [排查 GitHub Actions 失败](catalog/guides/gh-fix-ci.md) | 读取 PR 失败检查和日志，定位出错步骤并提出修复方案。 | [SKILL.md](gh-fix-ci/SKILL.md) | [上游](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci) |
| [整理 GitHub 评审意见](catalog/guides/gh-address-comments.md) | 读取当前分支关联的 PR 评论，归纳需要跟进的修改。 | [SKILL.md](gh-address-comments/SKILL.md) | [上游](https://github.com/openai/skills/tree/main/skills/.curated/gh-address-comments) |
| [整理 Git 提交](catalog/guides/git-commit.md) | 查看暂存区与工作区的差异，按改动目的分组，生成清楚的提交说明。 | [SKILL.md](git-commit/SKILL.md) | [上游](https://github.com/github/awesome-copilot/tree/main/skills/git-commit) |
| [为项目写 README](catalog/guides/create-readme.md) | 根据现有项目结构整理用途、安装、运行和示例。 | [SKILL.md](create-readme/SKILL.md) | [上游](https://github.com/github/awesome-copilot/tree/main/skills/create-readme) |
| [Vue 与 Pinia 单元测试](catalog/guides/unit-test-vue-pinia.md) | 为 Vue 组件、组合式函数和 Pinia 状态编写可读的单元测试。 | [SKILL.md](unit-test-vue-pinia/SKILL.md) | [上游](https://github.com/github/awesome-copilot/tree/main/skills/unit-test-vue-pinia) |
| [用 Git Worktree 并行开发](catalog/guides/using-git-worktrees.md) | 为另一个分支开独立工作目录，在保留当前修改的情况下处理其他任务。 | [SKILL.md](using-git-worktrees/SKILL.md) | [上游](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees) |
| [开发分支收尾与交付](catalog/guides/finishing-a-development-branch.md) | 交付前核对测试和分支状态，再选择本地合并、发 PR 或保留分支。 | [SKILL.md](finishing-a-development-branch/SKILL.md) | [上游](https://github.com/obra/superpowers/tree/main/skills/finishing-a-development-branch) |
| [修复后验证](catalog/guides/verification-before-completion.md) | 按验收条件重新执行检查，记录哪些结果已验证、哪些仍需在目标环境确认。 | [SKILL.md](verification-before-completion/SKILL.md) | [上游](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) |
| [把需求写成实施计划](catalog/guides/superpowers-writing-plans.md) | 把已经确认的需求拆成具体改动、文件位置和验证步骤。 | [SKILL.md](superpowers-writing-plans/SKILL.md) | [上游](https://github.com/obra/superpowers/tree/main/skills/writing-plans) |
| [按证据定位程序故障](catalog/guides/superpowers-systematic-debugging.md) | 从复现步骤、日志和输入输出定位故障，再验证修复。 | [SKILL.md](superpowers-systematic-debugging/SKILL.md) | [上游](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) |
| [寻找代码重构点](catalog/guides/improve-codebase-architecture.md) | 梳理模块职责与依赖，找出便于单独验证的架构改进候选。 | [SKILL.md](improve-codebase-architecture/SKILL.md) | [上游](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) |
| [代码改动审查](catalog/guides/code-review.md) | 以基准提交和需求为参照，审查改动是否符合项目规范和验收条件。 | [SKILL.md](code-review/SKILL.md) | [上游](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) |
| [测试驱动开发](catalog/guides/tdd.md) | 用失败测试锁定目标行为，最小实现让测试通过，再整理代码。 | [SKILL.md](tdd/SKILL.md) | [上游](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) |
| [用项目文档澄清需求](catalog/guides/grill-with-docs.md) | 结合项目已有决策和术语，通过提问澄清边界条件。 | [SKILL.md](grill-with-docs/SKILL.md) | [上游](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs) |
| [梳理业务术语与模型](catalog/guides/domain-modeling.md) | 明确代码里的业务对象、状态和边界，整理成团队可查的定义。 | [SKILL.md](domain-modeling/SKILL.md) | [上游](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) |
| [解决 Git 合并冲突](catalog/guides/merge-conflict-resolution.md) | 对照冲突两侧的提交意图，合并应保留的行为，再用测试检查结果。 | [SKILL.md](merge-conflict-resolution/SKILL.md) | [上游](https://github.com/mlopscommunity/Coding-Agents-Conference-skills/tree/master/skills/merge-conflict-resolution) |
| [Git 进阶操作与恢复](catalog/guides/git-advanced-workflows.md) | 按目标选择变基、拣选提交、二分排查或历史恢复，操作前后核对状态。 | [SKILL.md](git-advanced-workflows/SKILL.md) | [上游](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/git-advanced-workflows) |
| [项目经验与报错记录](catalog/guides/self-improvement.md) | 把有复用价值的报错、用户纠正和已验证经验整理进项目日志。 | [SKILL.md](self-improvement/SKILL.md) | [上游](https://github.com/shencongcong/skills/tree/main/self-improvement) |
| [Playwright 网页自动化](catalog/guides/playwright-cli.md) | 操作浏览器复现网页交互，记录页面结果、截图和测试步骤。 | [SKILL.md](playwright-cli/SKILL.md) | [上游](https://github.com/shencongcong/skills/tree/main/playwright-cli) |
| [Codex 技能安装助手](catalog/guides/skill-installer.md) | 列出可安装的 Skills，按名称或 GitHub 目录安装指定技能。 | [SKILL.md](skill-installer/SKILL.md) | [上游](https://github.com/shencongcong/skills/tree/main/skill-installer) |

### 自动化（8）

| Skill 指南 | 用途 | 安装文件 | 来源 |
| --- | --- | --- | --- |
| [技能目录体检](catalog/guides/skill-auditor.md) | 盘点 Skill 文件，定位重复项、来源缺失和许可线索。 | [SKILL.md](skill-auditor/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/skill-auditor) |
| [Obsidian 笔记整理](catalog/guides/obsidian-skills-integrated.md) | 按 Obsidian 的双链和属性格式维护笔记库。 | [SKILL.md](obsidian-skills-integrated/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/obsidian-skills-integrated) |
| [多 Agent 任务分工](catalog/guides/agent-team.md) | 把复杂任务分配给不同角色，规定它们的交付和复核方式。 | [SKILL.md](agent-team/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/agent-team) |
| [邮件整理与回复草稿](catalog/guides/email-concierge.md) | 分类邮件，提取待办，并为需要回应的消息起草回复。 | [SKILL.md](email-concierge/SKILL.md) | [上游](https://github.com/anbeime/skill/tree/main/skills/email-concierge) |
| [创建和测试你的 Skill](catalog/guides/skill-creator.md) | 把重复任务写成可复用的 Skill，并用测试用例检查触发与输出。 | [SKILL.md](skill-creator/SKILL.md) | [上游](https://github.com/anthropics/skills/tree/main/skills/skill-creator) |
| [Obsidian 双链笔记](catalog/guides/obsidian-markdown.md) | 按 Obsidian 语法整理双链、属性、提示框和嵌入内容。 | [SKILL.md](obsidian-markdown/SKILL.md) | [上游](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown) |
| [Obsidian 画布](catalog/guides/json-canvas.md) | 用节点、分组和连线整理知识关系，生成可编辑的画布文件。 | [SKILL.md](json-canvas/SKILL.md) | [上游](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/json-canvas) |
| [Obsidian 笔记数据库](catalog/guides/obsidian-bases.md) | 用笔记属性创建表格或卡片视图，并设置筛选和排序。 | [SKILL.md](obsidian-bases/SKILL.md) | [上游](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases) |

<!-- SKILL-CATALOG:END -->
