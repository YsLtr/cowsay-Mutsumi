# 半块像素画 · 前景 + 背景（79×40 · 亮色终端）

> Unicode 上下半块字符拼像素画，色块最完整；适合像素风。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `halfblock-fgbg` |
| 字符集 | Unicode 半块 |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-halfblock-fgbg-light-tc.cow`](mutsumi-halfblock-fgbg-light-tc.cow) | 50,501 B | ![mutsumi-halfblock-fgbg-light-tc](../../../../previews/79x40/light/halfblock-fgbg/mutsumi-halfblock-fgbg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-halfblock-fgbg-light-16.cow`](mutsumi-halfblock-fgbg-light-16.cow) | 48,119 B | ![mutsumi-halfblock-fgbg-light-16](../../../../previews/79x40/light/halfblock-fgbg/mutsumi-halfblock-fgbg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-halfblock-fgbg-light-8.cow`](mutsumi-halfblock-fgbg-light-8.cow) | 27,136 B | ![mutsumi-halfblock-fgbg-light-8](../../../../previews/79x40/light/halfblock-fgbg/mutsumi-halfblock-fgbg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-halfblock-fgbg-light-16c.cow`](mutsumi-halfblock-fgbg-light-16c.cow) | 16,357 B | ![mutsumi-halfblock-fgbg-light-16c](../../../../previews/79x40/light/halfblock-fgbg/mutsumi-halfblock-fgbg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-halfblock-fgbg-light-8c.cow`](mutsumi-halfblock-fgbg-light-8c.cow) | 14,872 B | ![mutsumi-halfblock-fgbg-light-8c](../../../../previews/79x40/light/halfblock-fgbg/mutsumi-halfblock-fgbg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/halfblock-fgbg/mutsumi-halfblock-fgbg-light-tc.cow" "Hello"
```

## 说明

- 只使用 U+2580 / U+2584 半块字符与前景/背景色。
- 色块完整，线条感弱于 Braille；适合像素画风格。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --theme light --unicode --fg tc --bg tc --style pixel`
- 预览目录：[`previews/79x40/light/halfblock-fgbg/`](../../../../previews/79x40/light/halfblock-fgbg/)
