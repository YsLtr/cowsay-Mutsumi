# Braille 线画 · 仅前景色（30×16 · 暗色终端）

> Braille 点阵线画 + 仅前景色，不输出背景 SGR。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 30 列 × 16 行 |
| 终端主题 | 暗色终端（`dark`） |
| 转换方法 | `braille-fg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-braille-fg-dark-tc.cow`](mutsumi-braille-fg-dark-tc.cow) | 4,910 B | ![mutsumi-braille-fg-dark-tc](../../../../previews/30x16/dark/braille-fg/mutsumi-braille-fg-dark-tc.png) |
| 16-bit（RGB565） | [`mutsumi-braille-fg-dark-16.cow`](mutsumi-braille-fg-dark-16.cow) | 4,630 B | ![mutsumi-braille-fg-dark-16](../../../../previews/30x16/dark/braille-fg/mutsumi-braille-fg-dark-16.png) |
| 8-bit（256 色） | [`mutsumi-braille-fg-dark-8.cow`](mutsumi-braille-fg-dark-8.cow) | 3,047 B | ![mutsumi-braille-fg-dark-8](../../../../previews/30x16/dark/braille-fg/mutsumi-braille-fg-dark-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-braille-fg-dark-16c.cow`](mutsumi-braille-fg-dark-16c.cow) | 2,051 B | ![mutsumi-braille-fg-dark-16c](../../../../previews/30x16/dark/braille-fg/mutsumi-braille-fg-dark-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-braille-fg-dark-8c.cow`](mutsumi-braille-fg-dark-8c.cow) | 1,466 B | ![mutsumi-braille-fg-dark-8c](../../../../previews/30x16/dark/braille-fg/mutsumi-braille-fg-dark-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/30x16/dark/braille-fg/mutsumi-braille-fg-dark-tc.cow" "Hello"
```

## 说明

- 不输出任何背景 SGR（48/49）。
- `dark` 版本使用浅色墨线；透明区域由终端页面透出。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`dark`（暗色终端）](../README.md) · [`30x16` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --theme dark --unicode --fg tc --bg none`
- 预览目录：[`previews/30x16/dark/braille-fg/`](../../../../previews/30x16/dark/braille-fg/)
