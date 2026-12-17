# 30×16 · 单色

> 不含任何 ANSI 颜色，同一文件在亮色和暗色终端上通用。

预览同时给出亮色页面和暗色页面两种效果。

本目录包含 **3** 种转换方法、**3** 个 cowfile。

## 转换方法

| 转换方法 | 字符集 | 颜色通道 | 深度 | 文件数 | 说明 |
| --- | --- | --- | --- | ---: | --- |
| [`ASCII 单色线画`](ascii-mono/README.md) | 7-bit ASCII | 无颜色（mono） | mono（无颜色） | 1 | 纯 ASCII 线画，无 ANSI 颜色；亮/暗终端共用。 |
| [`Braille 单色线画`](braille-mono/README.md) | Unicode Braille | 无颜色（mono） | mono（无颜色） | 1 | Braille 点阵线画，无 ANSI 颜色；需要 Unicode Braille 字体覆盖。 |
| [`经典线画（根目录版本）`](legacy-lineart/README.md) | 7-bit ASCII | 无颜色（mono） | mono（无颜色） | 1 | 根目录经典版：由 `tools/classic/fit_ascii.py` 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。 |

## 相关

- [`30x16` 尺寸总览](../README.md)
- [`cowfiles` 总览](../../README.md)
