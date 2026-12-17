# 59×30 · 亮色终端

> 按亮色页面取色。彩色变体保留源图的亮色填充，深色墨线压在亮色背景上。

`bgonly` 只提供亮色版本：它不输出前景 SGR，依赖终端默认的深色文字。

本目录包含 **6** 种转换方法、**6** 个 cowfile。

## 转换方法

| 转换方法 | 字符集 | 颜色通道 | 深度 | 文件数 | 说明 |
| --- | --- | --- | --- | ---: | --- |
| [`最优双色 Braille`](braille-opt/README.md) | Unicode Braille | 前景色 + 背景色 | tc（24-bit） | 1 | 每格最优双色 Braille，真彩色前景 + 背景。 |
| [`半块像素画`](halfblock/README.md) | Unicode 半块 | 前景色 + 背景色 | tc（24-bit） | 1 | Unicode 半块字符真彩色像素画；只生成亮色版本。 |
| [`Braille 线画 + 背景`](braille-bg/README.md) | Unicode Braille | 前景色 + 背景色 | tc（24-bit） | 1 | Braille 点阵线画 + 真彩色背景填充。 |
| [`ASCII 线画 + 背景`](ascii-bg/README.md) | 7-bit ASCII | 前景色 + 背景色 | tc（24-bit） | 1 | ASCII 线画 + 真彩色背景填充。 |
| [`Braille 线画 · 仅前景色`](braille-fg/README.md) | Unicode Braille | 仅前景色 | tc（24-bit） | 1 | Braille 点阵线画 + 仅前景色，不输出背景 SGR。 |
| [`ASCII 线画 · 仅前景色`](lineart/README.md) | 7-bit ASCII | 仅前景色 | tc（24-bit） | 1 | ASCII 线画 + 仅前景真彩色；大尺寸早期实验。 |

## 预览

大尺寸对照图见 [`previews/compare/`](../../../previews/compare/README.md)。


## 相关

- [`59x30` 尺寸总览](../README.md)
- [`cowfiles` 总览](../../README.md)
