# 经典线画（59×30 · 暗色终端）

> 经典版：骨架/PCA 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 暗色终端（`dark`） |
| 转换方法 | `legacy-lineart` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

![legacy-lineart 预览](../../../../previews/59x30/dark/legacy-lineart/portrait-dark-color.png)

| 文件 | 大小 |
| --- | ---: |
| [`portrait-dark-color.cow`](portrait-dark-color.cow) | 7,793 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/dark/legacy-lineart/portrait-dark-color.cow" "Hello"
```

## 说明

- 经典版只保留 ASCII 线画 + 前景色，无背景块，也不做鲜艳度提升。
- `light` / `dark` 彩色版输出真彩色前景；`mono` 版无 ANSI。
- 59×30 版本由 `python tools/compact/generate_compact.py --sizes 59x30` 用同一骨架/PCA 算法生成。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`dark`（暗色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/59x30/dark/legacy-lineart/`](../../../../previews/59x30/dark/legacy-lineart/)
