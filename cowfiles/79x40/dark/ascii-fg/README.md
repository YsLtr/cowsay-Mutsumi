# ASCII 线画 · 仅前景色（79×40 · 暗色终端）

> 纯 ASCII 线画 + 仅前景色，不输出背景 SGR。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 暗色终端（`dark`） |
| 转换方法 | `ascii-fg` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-ascii-fg-dark-tc.cow`](mutsumi-ascii-fg-dark-tc.cow) | 8,027 B | ![mutsumi-ascii-fg-dark-tc](../../../../previews/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-tc.png) |
| 16-bit（RGB565） | [`mutsumi-ascii-fg-dark-16.cow`](mutsumi-ascii-fg-dark-16.cow) | 7,587 B | ![mutsumi-ascii-fg-dark-16](../../../../previews/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-16.png) |
| 8-bit（256 色） | [`mutsumi-ascii-fg-dark-8.cow`](mutsumi-ascii-fg-dark-8.cow) | 5,668 B | ![mutsumi-ascii-fg-dark-8](../../../../previews/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-ascii-fg-dark-16c.cow`](mutsumi-ascii-fg-dark-16c.cow) | 4,756 B | ![mutsumi-ascii-fg-dark-16c](../../../../previews/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-ascii-fg-dark-8c.cow`](mutsumi-ascii-fg-dark-8c.cow) | 4,147 B | ![mutsumi-ascii-fg-dark-8c](../../../../previews/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-tc.cow" "Hello"
```

## 说明

- 不输出任何背景 SGR（48/49）。
- `light` 主题取原图墨色；`dark` 主题改用浅色墨线，以适应暗色页面。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`dark`（暗色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --theme dark --ascii --fg tc --bg none`
- 预览目录：[`previews/79x40/dark/ascii-fg/`](../../../../previews/79x40/dark/ascii-fg/)
