# docs

方法报告。当前使用入口是根目录 [`README.md`](../README.md) 和 [`cowfiles/`](../cowfiles/README.md) 的分类 README；报告保留设计推导、失败方案和指标解读。

| 文档 | 内容 |
| --- | --- |
| [`30x16-report.md`](30x16-report.md) | **当前 30×16 版本**：能力矩阵、亮/暗主题、颜色深度、鲜艳度、对比度、指标和逐项限制。 |
| [`large-sizes-report.md`](large-sizes-report.md) | 59×30 / 79×40 方法调查：纯 ASCII、ASCII + 背景、Braille、最优双色 Braille、半块像素画，以及失败方案和按场景的推荐。 |

相关数据：

- 30×16：[`data/30x16/manifest.json`](../data/30x16/manifest.json)、[`metrics.md`](../data/30x16/metrics.md) / [`metrics.json`](../data/30x16/metrics.json)
- 大尺寸：[`data/large/manifest.json`](../data/large/manifest.json)、[`metrics.md`](../data/large/metrics.md) / [`metrics.json`](../data/large/metrics.json)

> 两份报告写于项目整理之前；文件现已按 `tools/`、`cowfiles/<size>/<theme>/<method>/`、`previews/`、`data/` 分类。报告中的路径已更新到新位置，`fit_ascii.py:NN` 形式的行号仍指整理前版本。
