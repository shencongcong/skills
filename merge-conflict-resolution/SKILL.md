---
name: merge-conflict-resolution
description: "解决 Git merge、rebase 或 cherry-pick 中的冲突，核对双方行为与合并后的测试。"
---

# 解决 Git 合并冲突

## 工作流程

1. 先查 git status 和未合并项，对照共同基线与两侧版本。
2. 按需求逐段解决，遇到行为矛盾记录决策。测试同时覆盖改动两侧。
3. 确认冲突标记、已暂存状态和业务验证后，在授权范围内完成操作。

## 本地检查

```sh
git status --short
git diff --name-only --diff-filter=U
git diff --cc
git diff --check
```

若仍存在未合并条目，可用 `git show :1:path/to/file`、`git show :2:path/to/file` 和 `git show :3:path/to/file` 查看共同基线和两侧版本。添加或删除冲突可能缺一侧。变基时，依据提交和内容识别两侧，避免仅凭 ours、theirs 的字样作取舍。完成暂存前先检查工作区和暂存区的差异。

## 交付与核对

已处理的冲突文件、关键取舍、测试结果和仍需确认的事项。

- 查看 git status 和 git diff --check，确认冲突状态及残留标记
- 沿双方各自的用户路径跑一遍，核实必要行为没有丢失

## 调用示例

> 查看当前 Git 冲突，先确认处于 merge 还是 rebase。逐个说明双方修改的意图，保留仍然需要的功能。运行相关测试，把需要我判断的规则单列，等我确认后再完成提交或推送。
