# 30×16

> 完整能力矩阵：30 列 × 16 行，适合 80×24 等小终端（默认尺寸）。

- 包含 82 个 capability-matrix 变体（ASCII / Braille / 最优双色 Braille / 半块 / 马赛克），以及 3 个经典线画文件（`legacy-lineart`）。
- 亮色、暗色终端分别取色和适配；单色文件集中放在 `mono/`，主题无关。
- 推荐首选：暗色终端 `dark/brailleopt-fgbg` 的 `tc`，亮色终端 `light/brailleopt-fgbg` 的 `tc`。

## 主题

| 主题 | 方法数 | 文件数 | 说明 |
| --- | ---: | ---: | --- |
| [`light`（亮色终端）](light/README.md) | 10 | 46 | 按亮色页面取色。彩色变体保留源图的亮色填充，深色墨线压在亮色背景上。 |
| [`dark`（暗色终端）](dark/README.md) | 8 | 36 | 按暗色页面（默认假设 `#1e1e1e`）重新取色；亮色内部填充保留，透明区域由终端暗色页面承担。 |
| [`mono`（单色）](mono/README.md) | 3 | 3 | 不含任何 ANSI 颜色，同一文件在亮色和暗色终端上通用。 |

## 转换方法一览

- **light**：[`brailleopt-fgbg`](light/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](light/halfblock-fgbg/README.md) · [`braille-fgbg`](light/braille-fgbg/README.md) · [`ascii-fgbg`](light/ascii-fgbg/README.md) · [`braille-fg`](light/braille-fg/README.md) · [`ascii-fg`](light/ascii-fg/README.md) · [`mosaic-bgonly`](light/mosaic-bgonly/README.md) · [`braille-bgonly`](light/braille-bgonly/README.md) · [`ascii-bgonly`](light/ascii-bgonly/README.md) · [`legacy-lineart`](light/legacy-lineart/README.md)
- **dark**：[`brailleopt-fgbg`](dark/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](dark/halfblock-fgbg/README.md) · [`braille-fgbg`](dark/braille-fgbg/README.md) · [`ascii-fgbg`](dark/ascii-fgbg/README.md) · [`braille-fg`](dark/braille-fg/README.md) · [`ascii-fg`](dark/ascii-fg/README.md) · [`mosaic-bgonly`](dark/mosaic-bgonly/README.md) · [`legacy-lineart`](dark/legacy-lineart/README.md)
- **mono**：[`ascii-mono`](mono/ascii-mono/README.md) · [`braille-mono`](mono/braille-mono/README.md) · [`legacy-lineart`](mono/legacy-lineart/README.md)

## 预览

![30x16 亮色总览](../../previews/30x16/overview-light.png)

![30x16 暗色总览](../../previews/30x16/overview-dark.png)

每个方法目录的 README 还包含该方法的全部深度 / 主题预览；颜色深度损失和无前景色场景见 [`previews/30x16/`](../../previews/30x16/README.md)。

## 生成与验证

```bash
python tools/compact/generate_compact.py --sizes 30x16   # 重新生成全部 30×16 变体和预览
python tools/compact/verify_compact.py --sizes 30x16     # cowsay/cowthink + 能力断言
python tools/compact/benchmark_compact.py --sizes 30x16  # 指标与颜色深度损失
```

经典线画由 `tools/classic/` 单独生成：

```bash
python tools/classic/fit_ascii.py --lineart
python tools/classic/fit_ascii.py --lineart --dark
python tools/classic/preview.py
python tools/classic/preview.py --dark
python tools/classic/verify.py
python tools/classic/verify.py --dark
```

## 相关

- [`cowfiles` 总览](../README.md)
- [`data/`](../../data/README.md) · [`previews/`](../../previews/README.md) · [`tools/`](../../tools/README.md)
