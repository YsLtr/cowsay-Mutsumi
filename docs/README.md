# docs

方法报告与设计说明。当前使用入口是根目录 [`README.md`](../README.md) 和 [`cowfiles/`](../cowfiles/README.md) 的分类 README；这里保留设计推导、指标解读和历史方法调查。

| 文档 | 内容 |
| --- | --- |
| [`capability-matrix-report.md`](capability-matrix-report.md) | **当前（30×16 / 59×30 / 79×40）**：三个尺寸共享的能力矩阵、亮/暗主题、颜色深度、鲜艳度、对比度、逐尺寸指标和限制。 |
| [`large-sizes-report.md`](large-sizes-report.md) | **历史（能力矩阵统一前）**：59×30 / 79×40 的方法调查、失败方案和旧指标；文首有旧方法名到当前 profile 的映射。 |

相关数据：

- 30×16：[`data/30x16/manifest.json`](../data/30x16/manifest.json)、[`metrics.md`](../data/30x16/metrics.md) / [`metrics.json`](../data/30x16/metrics.json)
- 59×30：[`data/59x30/manifest.json`](../data/59x30/manifest.json)、[`metrics.md`](../data/59x30/metrics.md) / [`metrics.json`](../data/59x30/metrics.json)
- 79×40：[`data/79x40/manifest.json`](../data/79x40/manifest.json)、[`metrics.md`](../data/79x40/metrics.md) / [`metrics.json`](../data/79x40/metrics.json)
- 历史方法调查：[`data/large/metrics.md`](../data/large/metrics.md) / [`metrics.json`](../data/large/metrics.json)（`data/large/manifest.json` 已删除；`tools/large/benchmark.py` 仍可复现该指标）

> `capability-matrix-report.md` 是当前版本。`large-sizes-report.md` 写于项目整理和能力矩阵统一之前，其中 `tools/classic/fit_ascii.py:NN` 形式的行号仍指整理前版本；旧实验文件已移除，映射见该文文首。
