# Braille 线画 · 仅前景色（30×16 · 亮色终端）

> Braille 点阵线画 + 仅前景色，不输出背景 SGR。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 30 列 × 16 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `braille-fg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） / 256 色 / 16 色 / 8 色 |
| 文件数 | 4 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-braille-fg-light-tc.cow`](mutsumi-braille-fg-light-tc.cow) | 4,459 B | ![mutsumi-braille-fg-light-tc](../../../../previews/30x16/light/braille-fg/mutsumi-braille-fg-light-tc.png) |
| 256 色 | [`mutsumi-braille-fg-light-256.cow`](mutsumi-braille-fg-light-256.cow) | 2,793 B | ![mutsumi-braille-fg-light-256](../../../../previews/30x16/light/braille-fg/mutsumi-braille-fg-light-256.png) |
| 16 色 | [`mutsumi-braille-fg-light-16.cow`](mutsumi-braille-fg-light-16.cow) | 2,110 B | ![mutsumi-braille-fg-light-16](../../../../previews/30x16/light/braille-fg/mutsumi-braille-fg-light-16.png) |
| 8 色 | [`mutsumi-braille-fg-light-8.cow`](mutsumi-braille-fg-light-8.cow) | 1,999 B | ![mutsumi-braille-fg-light-8](../../../../previews/30x16/light/braille-fg/mutsumi-braille-fg-light-8.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/30x16/light/braille-fg/mutsumi-braille-fg-light-tc.cow" "Hello"
```

## 说明

- 只输出前景色，无背景填充；`dark` 版本用浅色墨线。
- 详细设计、颜色与指标见 [`docs/30x16-report.md`](../../../../docs/30x16-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`30x16` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --theme light --unicode --fg tc --bg none`
- 预览目录：[`previews/30x16/light/braille-fg/`](../../../../previews/30x16/light/braille-fg/)
