#!/usr/bin/env node

const assert = require('node:assert/strict')
const { existsSync, mkdirSync, readFileSync, readdirSync, unlinkSync, writeFileSync } = require('node:fs')
const { join, posix, resolve } = require('node:path')

const projectArgument = process.argv[2]
if (!projectArgument || process.argv.length !== 3) {
  console.error('用法：node scripts/export-catalog.cjs /path/to/mini-program')
  process.exit(1)
}

const project = resolve(projectArgument)
const { categories, homeScenes, skills } = require(join(project, 'data/skills.js'))
const guides = require(join(project, 'data/skill-guides.js'))
const catalogDirectory = join(__dirname, '..', 'catalog')
const guidesDirectory = join(catalogDirectory, 'guides')
const readmeFile = join(catalogDirectory, '..', 'README.md')
const generatedNotice = '<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->'
const categoryById = new Map(categories.filter(({ id }) => id !== 'all').map((category) => [category.id, category]))

function hasText(value) {
  return typeof value === 'string' && value.trim().length > 0
}

function validateGuide(id, guide) {
  assert.ok(guide, `缺少指南：${id}`)
  for (const key of ['overview', 'example', 'output']) {
    assert.ok(hasText(guide[key]), `指南 ${id} 缺少 ${key}`)
  }
  for (const key of ['scenarios', 'preparation', 'checks']) {
    assert.ok(Array.isArray(guide[key]) && guide[key].length > 0 && guide[key].every(hasText),
      `指南 ${id} 的 ${key} 无效`)
  }
  assert.ok(Array.isArray(guide.steps) && guide.steps.length > 0 &&
    guide.steps.every((step) => hasText(step.title) && hasText(step.body)), `指南 ${id} 的步骤无效`)
}

const ids = new Set(skills.map(({ id }) => id))
assert.equal(ids.size, skills.length, 'Skill ID 重复')
assert.deepEqual(Object.keys(guides).sort(), [...ids].sort(), 'Skill ID 和指南 ID 不匹配')

const entries = skills.map((skill) => {
  const { id, title, category, summary, keywords, aliases, publisher, source, upstreamLabel, requirements } = skill
  assert.match(id, /^[a-z0-9][a-z0-9-]*$/, `Skill ID 不适合文件名：${id}`)
  assert.ok(categoryById.has(category), `未知分类：${category}`)
  assert.ok(hasText(title) && hasText(summary), `Skill ${id} 缺少中文名或简介`)
  assert.ok(Array.isArray(keywords) && keywords.every(hasText), `Skill ${id} 的关键词无效`)
  const url = new URL(source)
  assert.ok(url.protocol === 'https:' && url.hostname === 'github.com' &&
    !url.username && !url.password && !url.search && !url.hash, `来源不是公开 GitHub 路径：${id}`)
  const guide = guides[id]
  validateGuide(id, guide)

  return {
    id, title, category, summary, keywords,
    ...(aliases && aliases.length ? { aliases } : {}),
    ...(publisher ? { publisher } : {}),
    ...(upstreamLabel ? { upstreamLabel } : {}),
    ...(hasText(requirements) ? { requirements } : {}),
    source,
    guidePath: `guides/${id}.md`,
    ...(existsSync(join(catalogDirectory, '..', id, 'SKILL.md')) ? { skillPath: `../${id}/SKILL.md` } : {}),
    guide: {
      overview: guide.overview,
      scenarios: guide.scenarios,
      preparation: guide.preparation,
      steps: guide.steps.map(({ title, body }) => ({ title, body })),
      example: guide.example,
      output: guide.output,
      checks: guide.checks,
    },
  }
})

const entryById = new Map(entries.map((entry) => [entry.id, entry]))
const scenes = homeScenes.filter(({ id }) => id !== 'all').map(({ id, name, stages, includeCategories, flow }) => {
  const stageById = new Map(Object.entries(stages || {}))
  for (const skillId of stageById.keys()) {
    assert.ok(ids.has(skillId), `场景 ${id} 引用了未知 Skill：${skillId}`)
  }
  for (const entry of entries) {
    if (includeCategories && includeCategories.includes(entry.category) && !stageById.has(entry.id)) {
      stageById.set(entry.id, '')
    }
  }
  return {
    id, name,
    ...(flow ? { flow } : {}),
    skills: [...stageById].map(([skillId, stage]) => ({ id: skillId, ...(stage ? { stage } : {}) })),
  }
})

function escapeMarkdown(text) {
  return text.replace(/[\\`*_[\]<>|]/g, '\\$&')
}

function tableCell(text) {
  return escapeMarkdown(text).replace(/\r?\n/g, ' ')
}

function renderGuide(entry) {
  const { id, title, category, guide, publisher, source, upstreamLabel, requirements } = entry
  const preparation = [...guide.preparation]
  if (requirements && !preparation.includes(requirements)) preparation.push(requirements)

  return [
    generatedNotice, '',
    `# ${escapeMarkdown(title)}`, '',
    `分类：${categoryById.get(category).name}`, '',
    `Skill ID：\`${id}\``, '',
    ...(entry.skillPath ? [`[打开 Agent 使用的 SKILL.md](../${entry.skillPath})`, ''] : []),
    guide.overview, '',
    '## 适用场景', '', ...guide.scenarios.map((text) => `- ${text}`), '',
    '## 开始前准备', '', ...preparation.map((text) => `- ${text}`), '',
    '## 怎么使用', '',
    ...guide.steps.map(({ title, body }, index) => `${index + 1}. **${escapeMarkdown(title)}**　${body}`), '',
    '## 可复制示例', '', ...guide.example.split(/\r?\n/).map((line) => `> ${line}`), '',
    '## 预期输出', '', guide.output, '',
    '## 结果怎么核对', '', ...guide.checks.map((text) => `- ${text}`), '',
    '## 项目来源', '',
    `[${publisher ? escapeMarkdown(publisher) + ' · ' : ''}${id}](${source})`,
    ...(upstreamLabel ? ['', `原始来源：${escapeMarkdown(upstreamLabel)}`] : []),
    '', '安装方式、运行条件和许可证见上游项目。', '',
    '[返回技能目录](../README.md)', '',
  ].join('\n')
}

function renderDirectory(prefix = '') {
  const lines = ['## 按使用场景查找', '']
  for (const scene of scenes) {
    lines.push(`### ${scene.name}（${scene.skills.length}）`, '')
    if (scene.flow) lines.push(scene.flow, '')
    for (const { id, stage } of scene.skills) {
      const entry = entryById.get(id)
      lines.push(`- [${escapeMarkdown(entry.title)}](${posix.join(prefix, entry.guidePath)})${stage ? ` · ${escapeMarkdown(stage)}` : ''}`)
    }
    lines.push('')
  }
  lines.push('## 按分类浏览全部技能', '', `共 **${entries.length} 个 Skill**。`, '')
  for (const { id, name } of categoryById.values()) {
    const items = entries.filter(({ category }) => category === id)
    lines.push(`### ${name}（${items.length}）`, '', '| Skill 指南 | 用途 | 安装文件 | 来源 |', '| --- | --- | --- | --- |')
    for (const entry of items) {
      const installLink = entry.skillPath ? `[SKILL.md](${posix.join(prefix, entry.skillPath)})` : '待整理'
      lines.push(`| [${tableCell(entry.title)}](${posix.join(prefix, entry.guidePath)}) | ${tableCell(entry.summary)} | ${installLink} | [上游](${entry.source}) |`)
    }
    lines.push('')
  }
  return lines
}

const indexLines = [
  generatedNotice, '',
  '# Skill 好用指南', '',
  '微信小程序「Skill 好用指南」的公开目录。每条包含中文使用指南、可复制的示例和 GitHub 来源。', '',
  '[返回个人 Skills 仓库](../README.md) · [查看 JSON 数据](skills.json)', '',
  '表中的 SKILL.md 是给 Agent 加载的工作流程。安装时使用对应的完整目录，浏览用途和示例可直接打开中文指南。', '',
  ...renderDirectory(),
]
indexLines.push('## 更新目录', '',
  '在可访问小程序源代码的电脑上运行以下命令。需要 Node.js。', '',
  '\`\`\`sh', 'node scripts/export-catalog.cjs /path/to/mini-program', '\`\`\`', '',
  '脚本从小程序的 \`data/skills.js\` 和 \`data/skill-guides.js\` 生成此索引、仓库首页的目录、中文指南和 JSON。', '',
  '第三方 Skill 的安装文件和许可证以各条目的上游项目为准。', '')

const startMarker = '<!-- SKILL-CATALOG:START -->'
const endMarker = '<!-- SKILL-CATALOG:END -->'
const readme = readFileSync(readmeFile, 'utf8')
const sections = readme.split(startMarker)
assert.equal(sections.length, 2, 'README.md 缺少唯一的目录起始标记')
const directorySections = sections[1].split(endMarker)
assert.equal(directorySections.length, 2, 'README.md 缺少唯一的目录结束标记')
const updatedReadme = [
  sections[0] + startMarker, '', ...renderDirectory('catalog'),
  endMarker + directorySections[1],
].join('\n')

mkdirSync(guidesDirectory, { recursive: true })
for (const entry of entries) {
  writeFileSync(join(catalogDirectory, entry.guidePath), renderGuide(entry))
}
for (const file of readdirSync(guidesDirectory)) {
  if (!/^[a-z0-9][a-z0-9-]*\.md$/.test(file) || ids.has(file.slice(0, -3))) continue
  const path = join(guidesDirectory, file)
  if (readFileSync(path, 'utf8').startsWith(generatedNotice)) unlinkSync(path)
}
writeFileSync(join(catalogDirectory, 'README.md'), indexLines.join('\n'))
writeFileSync(readmeFile, updatedReadme)
writeFileSync(join(catalogDirectory, 'skills.json'),
  JSON.stringify({ version: 1, categories: [...categoryById.values()], scenes, skills: entries }, null, 2) + '\n')
console.log(`已生成 ${entries.length} 条指南、${scenes.length} 个使用场景和 JSON 目录。`)
