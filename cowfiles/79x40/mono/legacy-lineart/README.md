# 经典线画（79×40 · 单色）

> 经典版：骨架/PCA 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 单色（`mono`） |
| 转换方法 | `legacy-lineart` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 无颜色（mono） |
| 颜色深度 | mono（无颜色） |
| 文件数 | 1 |

## 文件与预览

| 文件 | 大小 | 亮色页面 | 暗色页面 |
| --- | ---: | --- | --- |
| [`portrait-mono.cow`](portrait-mono.cow) | 2,949 B | ![亮色页面](../../../../previews/79x40/mono/legacy-lineart/portrait-mono-light.png) | ![暗色页面](../../../../previews/79x40/mono/legacy-lineart/portrait-mono-dark.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/mono/legacy-lineart/portrait-mono.cow" "Hello"
```

## 说明

- 经典版只保留 ASCII 线画 + 前景色，无背景块，也不做鲜艳度提升。
- `light` / `dark` 彩色版输出真彩色前景；`mono` 版无 ANSI。
- 79×40 版本由 `python tools/compact/generate_compact.py --sizes 79x40` 用同一骨架/PCA 算法生成。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`mono`（单色）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/79x40/mono/legacy-lineart/`](../../../../previews/79x40/mono/legacy-lineart/)
