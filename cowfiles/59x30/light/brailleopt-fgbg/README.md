# 最优双色 Braille · 前景 + 背景（59×30 · 亮色终端）

> 每格从 Braille 点阵与前景/背景双色组合中优化选择；综合指标最好，首选推荐。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `brailleopt-fgbg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-brailleopt-fgbg-light-tc.cow`](mutsumi-brailleopt-fgbg-light-tc.cow) | 30,557 B | ![mutsumi-brailleopt-fgbg-light-tc](../../../../previews/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-brailleopt-fgbg-light-16.cow`](mutsumi-brailleopt-fgbg-light-16.cow) | 28,899 B | ![mutsumi-brailleopt-fgbg-light-16](../../../../previews/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-brailleopt-fgbg-light-8.cow`](mutsumi-brailleopt-fgbg-light-8.cow) | 16,147 B | ![mutsumi-brailleopt-fgbg-light-8](../../../../previews/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-brailleopt-fgbg-light-16c.cow`](mutsumi-brailleopt-fgbg-light-16c.cow) | 9,336 B | ![mutsumi-brailleopt-fgbg-light-16c](../../../../previews/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-brailleopt-fgbg-light-8c.cow`](mutsumi-brailleopt-fgbg-light-8c.cow) | 8,308 B | ![mutsumi-brailleopt-fgbg-light-8c](../../../../previews/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.cow" "Hello"
```

## 说明

- 每格从 Braille 点阵与前景/背景双色组合中优化选择。
- 本机 Ghostty 暗色终端首选；亮色终端同样推荐。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 59x30 --theme light --unicode --fg tc --bg tc --style opt`
- 预览目录：[`previews/59x30/light/brailleopt-fgbg/`](../../../../previews/59x30/light/brailleopt-fgbg/)
