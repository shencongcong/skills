<!-- 由 scripts/export-catalog.cjs 生成，请在小程序数据中编辑。 -->

# 查看公开数据集

分类：办公文档

Skill ID：`huggingface-datasets`

[打开 Agent 使用的 SKILL.md](../../huggingface-datasets/SKILL.md)

在下载或使用数据集前，先查字段、划分、样例和来源，帮助判断数据是否覆盖要研究的问题。

## 适用场景

- 查看公开影评数据训练集和验证集结构
- 比较两个文本分类数据集的标签和语言范围

## 开始前准备

- 提供数据集名或 Hugging Face 链接，指出所需语言和任务
- 说明只查元数据还是需要少量样例
- 需要网络访问。访问受限数据集还需要对应的 Hugging Face 权限。

## 怎么使用

1. **确认版本**　记下仓库名、配置和要看的划分。
2. **检查结构**　查看字段类型、记录数和代表性样例。
3. **记录限制**　注明许可、访问状态和不能确认的覆盖范围。

## 可复制示例

> 查看我给的公开数据集链接，只检查数据卡和少量样例。列出各划分行数、字段类型、标签取值与许可证入口，并标明查不到的内容。

## 预期输出

一份能回到上游页面核查的数据概览。

## 结果怎么核对

- 确认没有把不同配置的统计混用
- 打开数据卡核对数据来源和许可描述

## 项目来源

[Hugging Face · huggingface-datasets](https://github.com/huggingface/skills/tree/main/skills/huggingface-datasets)

安装方式、运行条件和许可证见上游项目。

[返回技能目录](../README.md)
