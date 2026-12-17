# 30×16 · 暗色终端

> 按暗色页面（默认假设 `#1e1e1e`）重新取色；亮色内部填充保留，透明区域由终端暗色页面承担。

没有 `bgonly` 暗色线稿版：亮色背景块 + 默认浅色文字无法同时保证对比度，改用 `mosaic-bgonly` 作为无前景色兜底。

本目录包含 **8** 种转换方法、**36** 个 cowfile。

## 转换方法

| 转换方法 | 字符集 | 颜色通道 | 深度 | 文件数 | 说明 |
| --- | --- | --- | --- | ---: | --- |
| [`最优双色 Braille · 前景 + 背景`](brailleopt-fgbg/README.md) | Unicode Braille | 前景色 + 背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | 每格从 Braille 点阵与前景/背景双色组合中优化选择；综合指标最好，首选推荐。 |
| [`半块像素画 · 前景 + 背景`](halfblock-fgbg/README.md) | Unicode 半块 | 前景色 + 背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | Unicode 上下半块字符拼像素画，色块最完整；适合像素风。 |
| [`Braille 线画 · 前景 + 背景`](braille-fgbg/README.md) | Unicode Braille | 前景色 + 背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | Braille 点阵线稿 + 前景色 + 背景色块；比最优双色版更“线稿”。 |
| [`ASCII 线画 · 前景 + 背景`](ascii-fgbg/README.md) | 7-bit ASCII | 前景色 + 背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | 纯 ASCII 线画 + 前景色 + 背景色块。 |
| [`Braille 线画 · 仅前景色`](braille-fg/README.md) | Unicode Braille | 仅前景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | Braille 点阵线画 + 仅前景色，不输出背景 SGR。 |
| [`ASCII 线画 · 仅前景色`](ascii-fg/README.md) | 7-bit ASCII | 仅前景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | 纯 ASCII 线画 + 仅前景色，不输出背景 SGR。 |
| [`纯背景色马赛克`](mosaic-bgonly/README.md) | 仅空格 | 仅背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | 仅用背景色块（空格 + 背景 SGR）拼出马赛克，无字符、无前景色；暗色终端无前景色时的兜底。 |
| [`经典线画（根目录版本）`](legacy-lineart/README.md) | 7-bit ASCII | 仅前景色 | tc（24-bit） | 1 | 根目录经典版：由 `tools/classic/fit_ascii.py` 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。 |

## 预览

![30x16 dark 总览](../../../previews/30x16/overview-dark.png)


## 相关

- [`30x16` 尺寸总览](../README.md)
- [`cowfiles` 总览](../../README.md)
