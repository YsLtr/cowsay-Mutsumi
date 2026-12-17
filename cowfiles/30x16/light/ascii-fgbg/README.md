# ASCII 线画 · 前景 + 背景（30×16 · 亮色终端）

> 纯 ASCII 线画 + 前景色 + 背景色块。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 30 列 × 16 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `ascii-fgbg` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-ascii-fgbg-light-tc.cow`](mutsumi-ascii-fgbg-light-tc.cow) | 5,027 B | ![mutsumi-ascii-fgbg-light-tc](../../../../previews/30x16/light/ascii-fgbg/mutsumi-ascii-fgbg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-ascii-fgbg-light-16.cow`](mutsumi-ascii-fgbg-light-16.cow) | 4,369 B | ![mutsumi-ascii-fgbg-light-16](../../../../previews/30x16/light/ascii-fgbg/mutsumi-ascii-fgbg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-ascii-fgbg-light-8.cow`](mutsumi-ascii-fgbg-light-8.cow) | 2,631 B | ![mutsumi-ascii-fgbg-light-8](../../../../previews/30x16/light/ascii-fgbg/mutsumi-ascii-fgbg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-ascii-fgbg-light-16c.cow`](mutsumi-ascii-fgbg-light-16c.cow) | 1,531 B | ![mutsumi-ascii-fgbg-light-16c](../../../../previews/30x16/light/ascii-fgbg/mutsumi-ascii-fgbg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-ascii-fgbg-light-8c.cow`](mutsumi-ascii-fgbg-light-8c.cow) | 1,414 B | ![mutsumi-ascii-fgbg-light-8c](../../../../previews/30x16/light/ascii-fgbg/mutsumi-ascii-fgbg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/30x16/light/ascii-fgbg/mutsumi-ascii-fgbg-light-tc.cow" "Hello"
```

## 说明

- 同时输出前景 SGR 与背景 SGR；背景为源图采样填充色。
- 背景亮块上的线条使用深色墨线；透明区域由终端页面透出。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`30x16` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --theme light --ascii --fg tc --bg tc`
- 预览目录：[`previews/30x16/light/ascii-fgbg/`](../../../../previews/30x16/light/ascii-fgbg/)
