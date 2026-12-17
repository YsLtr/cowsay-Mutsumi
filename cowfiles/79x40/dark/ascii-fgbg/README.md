# ASCII 线画 · 前景 + 背景（79×40 · 暗色终端）

> 纯 ASCII 线画 + 前景色 + 背景色块。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 暗色终端（`dark`） |
| 转换方法 | `ascii-fgbg` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-ascii-fgbg-dark-tc.cow`](mutsumi-ascii-fgbg-dark-tc.cow) | 16,954 B | ![mutsumi-ascii-fgbg-dark-tc](../../../../previews/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-tc.png) |
| 16-bit（RGB565） | [`mutsumi-ascii-fgbg-dark-16.cow`](mutsumi-ascii-fgbg-dark-16.cow) | 15,236 B | ![mutsumi-ascii-fgbg-dark-16](../../../../previews/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-16.png) |
| 8-bit（256 色） | [`mutsumi-ascii-fgbg-dark-8.cow`](mutsumi-ascii-fgbg-dark-8.cow) | 9,462 B | ![mutsumi-ascii-fgbg-dark-8](../../../../previews/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-ascii-fgbg-dark-16c.cow`](mutsumi-ascii-fgbg-dark-16c.cow) | 6,791 B | ![mutsumi-ascii-fgbg-dark-16c](../../../../previews/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-ascii-fgbg-dark-8c.cow`](mutsumi-ascii-fgbg-dark-8c.cow) | 6,441 B | ![mutsumi-ascii-fgbg-dark-8c](../../../../previews/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-tc.cow" "Hello"
```

## 说明

- 同时输出前景 SGR 与背景 SGR；背景为源图采样填充色。
- 背景亮块上的线条使用深色墨线；透明区域由终端页面透出。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`dark`（暗色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --theme dark --ascii --fg tc --bg tc`
- 预览目录：[`previews/79x40/dark/ascii-fgbg/`](../../../../previews/79x40/dark/ascii-fgbg/)
