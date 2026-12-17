# ASCII 线画 · 仅前景色（59×30 · 亮色终端）

> 纯 ASCII 线画 + 仅前景色，不输出背景 SGR。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `ascii-fg` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-ascii-fg-light-tc.cow`](mutsumi-ascii-fg-light-tc.cow) | 5,317 B | ![mutsumi-ascii-fg-light-tc](../../../../previews/59x30/light/ascii-fg/mutsumi-ascii-fg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-ascii-fg-light-16.cow`](mutsumi-ascii-fg-light-16.cow) | 4,964 B | ![mutsumi-ascii-fg-light-16](../../../../previews/59x30/light/ascii-fg/mutsumi-ascii-fg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-ascii-fg-light-8.cow`](mutsumi-ascii-fg-light-8.cow) | 3,553 B | ![mutsumi-ascii-fg-light-8](../../../../previews/59x30/light/ascii-fg/mutsumi-ascii-fg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-ascii-fg-light-16c.cow`](mutsumi-ascii-fg-light-16c.cow) | 3,023 B | ![mutsumi-ascii-fg-light-16c](../../../../previews/59x30/light/ascii-fg/mutsumi-ascii-fg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-ascii-fg-light-8c.cow`](mutsumi-ascii-fg-light-8c.cow) | 3,020 B | ![mutsumi-ascii-fg-light-8c](../../../../previews/59x30/light/ascii-fg/mutsumi-ascii-fg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/light/ascii-fg/mutsumi-ascii-fg-light-tc.cow" "Hello"
```

## 说明

- 不输出任何背景 SGR（48/49）。
- `light` 主题取原图墨色；`dark` 主题改用浅色墨线，以适应暗色页面。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 59x30 --theme light --ascii --fg tc --bg none`
- 预览目录：[`previews/59x30/light/ascii-fg/`](../../../../previews/59x30/light/ascii-fg/)
