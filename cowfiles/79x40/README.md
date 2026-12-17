# 79×40

> 早期大尺寸实验：79 列 × 40 行，13 个变体，保留作对照。

- 不是当前推荐；79 列在 80 列终端中基本占满一行。
- 只提供 truecolor（`tc`）文件，没有 16-bit / 8-bit / ANSI 16 / 8 色降级版本。
- 方法背景、指标和失败方案见 [`docs/large-sizes-report.md`](../../docs/large-sizes-report.md)。

## 主题

| 主题 | 方法数 | 文件数 | 说明 |
| --- | ---: | ---: | --- |
| [`light`（亮色终端）](light/README.md) | 6 | 6 | 按亮色页面取色。彩色变体保留源图的亮色填充，深色墨线压在亮色背景上。 |
| [`dark`（暗色终端）](dark/README.md) | 5 | 5 | 按暗色页面（默认假设 `#1e1e1e`）重新取色；亮色内部填充保留，透明区域由终端暗色页面承担。 |
| [`mono`（单色）](mono/README.md) | 2 | 2 | 不含任何 ANSI 颜色，同一文件在亮色和暗色终端上通用。 |

## 转换方法一览

- **light**：[`braille-opt`](light/braille-opt/README.md) · [`halfblock`](light/halfblock/README.md) · [`braille-bg`](light/braille-bg/README.md) · [`ascii-bg`](light/ascii-bg/README.md) · [`braille-fg`](light/braille-fg/README.md) · [`lineart`](light/lineart/README.md)
- **dark**：[`braille-opt`](dark/braille-opt/README.md) · [`braille-bg`](dark/braille-bg/README.md) · [`ascii-bg`](dark/ascii-bg/README.md) · [`braille-fg`](dark/braille-fg/README.md) · [`lineart`](dark/lineart/README.md)
- **mono**：[`braille-mono`](mono/braille-mono/README.md) · [`lineart-mono`](mono/lineart-mono/README.md)

## 预览

![大尺寸浅色终端对比](../../previews/compare/compare-light.png)

![大尺寸暗色终端对比](../../previews/compare/compare-dark.png)

59×30 暗色终端对照：

![59x30 暗色终端对比](../../previews/compare/compare-59x30-dark.png)

这些图同时包含 30×16 基线和 79×40 / 59×30 变体；细节见 [`docs/large-sizes-report.md`](../../docs/large-sizes-report.md)。

## 生成与验证

```bash
python tools/large/generate.py        # 重新生成 24 个大尺寸变体和预览
python tools/large/verify_variants.py # cowsay/cowthink 校验
python tools/large/benchmark.py       # 指标
```

## 相关

- [`cowfiles` 总览](../README.md)
- [`data/`](../../data/README.md) · [`previews/`](../../previews/README.md) · [`tools/`](../../tools/README.md)
