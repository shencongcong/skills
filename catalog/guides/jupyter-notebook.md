<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 创建 Jupyter Notebook

分类：办公文档

Skill ID：`jupyter-notebook`

[打开 Agent 使用的 SKILL.md](../../jupyter-notebook/SKILL.md)

将分析变成可以逐格执行的 Notebook，读者可以查看输入、复现中间结果并重新绘图。

## 适用场景

- 用模拟销量 CSV 演示按月汇总
- 把数据清洗过程交给同学重跑

## 开始前准备

- 提供数据样例、字段解释及预期结果
- 确定输入文件名和希望展示的图表
- 生成辅助脚本需要 Python，执行分析单元还需相应的 Jupyter 环境和依赖。

## 怎么使用

1. **先写说明**　把目标、依赖和输入放在开头。
2. **分单元实现**　按读取、清洗、统计和绘图编排。
3. **从头运行**　重启内核后按顺序执行，记录仍需提供的文件。

## 可复制示例

> 用模拟销售 CSV 生成一个 Notebook。将日期解析、缺失值统计、月度汇总和趋势图分别放在独立单元，并给出一段读图说明。

## 预期输出

一份可继续编辑的 ipynb 文件和运行说明。

## 结果怎么核对

- 检查重启内核后能否顺序运行
- 核对图表汇总是否和原始 CSV 的统计口径一致

## 项目来源

[OpenAI · jupyter-notebook](https://github.com/openai/skills/tree/main/skills/.curated/jupyter-notebook)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
