# 经典线画（根目录版本）（30×16 · 单色）

> 根目录经典版：由 `tools/classic/fit_ascii.py` 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 30 列 × 16 行 |
| 终端主题 | 单色（`mono`） |
| 转换方法 | `legacy-lineart` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 无颜色（mono） |
| 颜色深度 | mono（无颜色） |
| 文件数 | 1 |

## 文件与预览

| 文件 | 大小 | 亮色页面 | 暗色页面 |
| --- | ---: | --- | --- |
| [`portrait-mono.cow`](portrait-mono.cow) | 625 B | ![亮色页面](../../../../previews/30x16/mono/legacy-lineart/portrait-mono-light.png) | ![暗色页面](../../../../previews/30x16/mono/legacy-lineart/portrait-mono-dark.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow" "Hello"
```

## 说明

- 与 compact 矩阵是两套独立生成流水线：经典版只保留 ASCII 线画 + 前景色。
- `light` / `dark` 彩色版输出真彩色前景；`mono` 版无 ANSI。
- 生成脚本：`python tools/classic/fit_ascii.py --lineart`（暗色加 `--dark`）。
- 详细设计、颜色与指标见 [`docs/30x16-report.md`](../../../../docs/30x16-report.md)

## 相关

- 上级目录：[`mono`（单色）](../README.md) · [`30x16` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/30x16/mono/legacy-lineart/`](../../../../previews/30x16/mono/legacy-lineart/)
