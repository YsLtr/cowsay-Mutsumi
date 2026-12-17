# 30×16 · 亮色终端

> 按亮色页面取色。彩色变体保留源图的亮色填充，深色墨线压在亮色背景上。

`bgonly` 只提供亮色版本：它不输出前景 SGR，依赖终端默认的深色文字。

本目录包含 **10** 种转换方法、**46** 个 cowfile。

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
| [`Braille 线画 · 仅背景色`](braille-bgonly/README.md) | Unicode Braille | 仅背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | Braille 线画 + 仅背景色；不输出前景 SGR，依赖终端默认深色文字，只提供亮色终端版本。 |
| [`ASCII 线画 · 仅背景色`](ascii-bgonly/README.md) | 7-bit ASCII | 仅背景色 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） | 5 | 纯 ASCII 线画 + 仅背景色；不输出前景 SGR，依赖终端默认深色文字，只提供亮色终端版本。 |
| [`经典线画（根目录版本）`](legacy-lineart/README.md) | 7-bit ASCII | 仅前景色 | tc（24-bit） | 1 | 根目录经典版：由 `tools/classic/fit_ascii.py` 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。 |

## 预览

![30x16 light 总览](../../../previews/30x16/overview-light.png)


## 相关

- [`30x16` 尺寸总览](../README.md)
- [`cowfiles` 总览](../../README.md)
