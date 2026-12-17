# 79×40

> 完整能力矩阵：79 列 × 40 行，80 列终端内基本占满一行。

- 与 30×16 使用同一套能力矩阵：82 个 capability-matrix 变体 + 3 个 `legacy-lineart` 文件。
- 亮/暗主题、`tc` / `16` / `8` / `16c` / `8c` 深度与 30×16 一一对应。
- 加气泡后约 45 行；79 列字符画本身占满 80 列终端，消息较长时用 `-W` 收窄气泡。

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

![79x40 亮色总览](../../previews/79x40/overview-light.png)

![79x40 暗色总览](../../previews/79x40/overview-dark.png)

每个方法目录的 README 还包含该方法的全部深度 / 主题预览；颜色深度损失和无前景色场景见 [`previews/79x40/`](../../previews/79x40/README.md)。

## 生成与验证

```bash
python tools/compact/generate_compact.py --sizes 79x40   # 重新生成全部 79×40 变体和预览
python tools/compact/verify_compact.py --sizes 79x40     # cowsay/cowthink + 能力断言
python tools/compact/benchmark_compact.py --sizes 79x40  # 指标与颜色深度损失
```

79×40 的 `legacy-lineart` 也由同一个生成器一并生成，无需单独运行 `tools/classic/`。

## 相关

- [`cowfiles` 总览](../README.md)
- [`data/`](../../data/README.md) · [`previews/`](../../previews/README.md) · [`tools/`](../../tools/README.md)
