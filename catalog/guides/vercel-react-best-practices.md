<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# React 页面性能检查

分类：开发工具

Skill ID：`vercel-react-best-practices`

[打开 Agent 使用的 SKILL.md](../../vercel-react-best-practices/SKILL.md)

检查 React 或 Next.js 项目中可能拖慢加载和更新的代码。先根据调用关系找热点，再用观测数据确认。

## 适用场景

- 排查列表页的请求串行
- 检查常用路由的客户端打包体积

## 开始前准备

- 提供源码、框架版本和性能目标
- 准备慢页面和可重复采样的基准环境
- 让 Agent 访问 React 或 Next.js 项目的源码。

## 怎么使用

1. **识别关键路径**　追踪页面从请求到绘制的依赖。
2. **检查候选点**　定位重复渲染、过大依赖或串行加载。
3. **加入对照**　验证前后指标并检查页面行为。

## 可复制示例

> 帮我审查本地商品列表页。重点找请求瀑布和不必要的客户端依赖，列出文件位置、证据和用于验证的指标。

## 预期输出

一份有具体代码位置和验证方法的优化清单。

## 结果怎么核对

- 确认建议没有改变数据新鲜度或页面行为
- 在相同条件下比较加载指标

## 项目来源

[Vercel · vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
