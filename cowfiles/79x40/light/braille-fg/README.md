# Braille 线画 · 仅前景色（79×40 · 亮色终端）

> Braille 点阵线画 + 仅前景色，不输出背景 SGR。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `braille-fg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-braille-fg-light-tc.cow`](mutsumi-braille-fg-light-tc.cow) | 22,891 B | ![mutsumi-braille-fg-light-tc](../../../../previews/79x40/light/braille-fg/mutsumi-braille-fg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-braille-fg-light-16.cow`](mutsumi-braille-fg-light-16.cow) | 20,975 B | ![mutsumi-braille-fg-light-16](../../../../previews/79x40/light/braille-fg/mutsumi-braille-fg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-braille-fg-light-8.cow`](mutsumi-braille-fg-light-8.cow) | 13,132 B | ![mutsumi-braille-fg-light-8](../../../../previews/79x40/light/braille-fg/mutsumi-braille-fg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-braille-fg-light-16c.cow`](mutsumi-braille-fg-light-16c.cow) | 8,795 B | ![mutsumi-braille-fg-light-16c](../../../../previews/79x40/light/braille-fg/mutsumi-braille-fg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-braille-fg-light-8c.cow`](mutsumi-braille-fg-light-8c.cow) | 8,420 B | ![mutsumi-braille-fg-light-8c](../../../../previews/79x40/light/braille-fg/mutsumi-braille-fg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/braille-fg/mutsumi-braille-fg-light-tc.cow" "Hello"
```

## 说明

- 不输出任何背景 SGR（48/49）。
- `dark` 版本使用浅色墨线；透明区域由终端页面透出。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --theme light --unicode --fg tc --bg none`
- 预览目录：[`previews/79x40/light/braille-fg/`](../../../../previews/79x40/light/braille-fg/)
