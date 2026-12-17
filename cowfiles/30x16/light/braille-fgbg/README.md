# Braille 线画 · 前景 + 背景（30×16 · 亮色终端）

> Braille 点阵线稿 + 前景色 + 背景色块；比最优双色版更“线稿”。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 30 列 × 16 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `braille-fgbg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-braille-fgbg-light-tc.cow`](mutsumi-braille-fgbg-light-tc.cow) | 6,107 B | ![mutsumi-braille-fgbg-light-tc](../../../../previews/30x16/light/braille-fgbg/mutsumi-braille-fgbg-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-braille-fgbg-light-16.cow`](mutsumi-braille-fgbg-light-16.cow) | 5,489 B | ![mutsumi-braille-fgbg-light-16](../../../../previews/30x16/light/braille-fgbg/mutsumi-braille-fgbg-light-16.png) |
| 8-bit（256 色） | [`mutsumi-braille-fgbg-light-8.cow`](mutsumi-braille-fgbg-light-8.cow) | 3,689 B | ![mutsumi-braille-fgbg-light-8](../../../../previews/30x16/light/braille-fgbg/mutsumi-braille-fgbg-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-braille-fgbg-light-16c.cow`](mutsumi-braille-fgbg-light-16c.cow) | 2,225 B | ![mutsumi-braille-fgbg-light-16c](../../../../previews/30x16/light/braille-fgbg/mutsumi-braille-fgbg-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-braille-fgbg-light-8c.cow`](mutsumi-braille-fgbg-light-8c.cow) | 2,192 B | ![mutsumi-braille-fgbg-light-8c](../../../../previews/30x16/light/braille-fgbg/mutsumi-braille-fgbg-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/30x16/light/braille-fgbg/mutsumi-braille-fgbg-light-tc.cow" "Hello"
```

## 说明

- 同时输出前景 SGR 与背景 SGR；Braille 点阵勾勒线稿。
- 比 `brailleopt-fgbg` 更接近传统线稿观感，但整体指标略低。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`30x16` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --theme light --unicode --fg tc --bg tc --style lineart`
- 预览目录：[`previews/30x16/light/braille-fgbg/`](../../../../previews/30x16/light/braille-fgbg/)
