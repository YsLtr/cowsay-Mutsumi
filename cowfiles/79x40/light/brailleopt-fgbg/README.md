# 最优双色 Braille · 前景 + 背景（79×40 · 亮色终端）

> 每格从 Braille 点阵与前景/背景双色组合中优化选择；综合指标最好，首选推荐。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `brailleopt-fgbg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-brailleopt-fgbg-light-tc.cow`](mutsumi-brailleopt-fgbg-light-tc.cow) | 48,409 B | ![mutsumi-brailleopt-fgbg-light-tc](../../../../previews/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-brailleopt-fgbg-light-16.cow`](mutsumi-brailleopt-fgbg-light-16.cow) | 46,037 B | ![mutsumi-brailleopt-fgbg-light-16](../../../../previews/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-brailleopt-fgbg-light-8.cow`](mutsumi-brailleopt-fgbg-light-8.cow) | 24,776 B | ![mutsumi-brailleopt-fgbg-light-8](../../../../previews/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-brailleopt-fgbg-light-16c.cow`](mutsumi-brailleopt-fgbg-light-16c.cow) | 14,056 B | ![mutsumi-brailleopt-fgbg-light-16c](../../../../previews/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-brailleopt-fgbg-light-8c.cow`](mutsumi-brailleopt-fgbg-light-8c.cow) | 12,830 B | ![mutsumi-brailleopt-fgbg-light-8c](../../../../previews/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.cow" "Hello"
```

## 说明

- 每格从 Braille 点阵与前景/背景双色组合中优化选择。
- 本机 Ghostty 暗色终端首选；亮色终端同样推荐。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --theme light --unicode --fg tc --bg tc --style opt`
- 预览目录：[`previews/79x40/light/brailleopt-fgbg/`](../../../../previews/79x40/light/brailleopt-fgbg/)
