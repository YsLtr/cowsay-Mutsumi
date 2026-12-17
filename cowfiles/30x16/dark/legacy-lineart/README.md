# 经典线画（根目录版本）（30×16 · 暗色终端）

> 根目录经典版：由 `tools/classic/fit_ascii.py` 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 30 列 × 16 行 |
| 终端主题 | 暗色终端（`dark`） |
| 转换方法 | `legacy-lineart` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

![legacy-lineart 预览](../../../../previews/30x16/dark/legacy-lineart/portrait-dark-color.png)

| 文件 | 大小 |
| --- | ---: |
| [`portrait-dark-color.cow`](portrait-dark-color.cow) | 2,925 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow" "Hello"
```

## 说明

- 与 compact 矩阵是两套独立生成流水线：经典版只保留 ASCII 线画 + 前景色。
- `light` / `dark` 彩色版输出真彩色前景；`mono` 版无 ANSI。
- 生成脚本：`python tools/classic/fit_ascii.py --lineart`（暗色加 `--dark`）。
- 详细设计、颜色与指标见 [`docs/30x16-report.md`](../../../../docs/30x16-report.md)

## 相关

- 上级目录：[`dark`（暗色终端）](../README.md) · [`30x16` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/30x16/dark/legacy-lineart/`](../../../../previews/30x16/dark/legacy-lineart/)
