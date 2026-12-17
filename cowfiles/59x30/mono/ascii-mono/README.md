# ASCII 单色线画（59×30 · 单色）

> 纯 ASCII 线画，无 ANSI 颜色；亮/暗终端共用。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 单色（`mono`） |
| 转换方法 | `ascii-mono` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 无颜色（mono） |
| 颜色深度 | mono（无颜色） |
| 文件数 | 1 |

## 文件与预览

| 文件 | 大小 | 亮色页面 | 暗色页面 |
| --- | ---: | --- | --- |
| [`mutsumi-ascii-mono.cow`](mutsumi-ascii-mono.cow) | 1,822 B | ![亮色页面](../../../../previews/59x30/mono/ascii-mono/mutsumi-ascii-mono-light.png) | ![暗色页面](../../../../previews/59x30/mono/ascii-mono/mutsumi-ascii-mono-dark.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/mono/ascii-mono/mutsumi-ascii-mono.cow" "Hello"
```

## 说明

- 全部字符为 7-bit ASCII，不依赖 Unicode 字体。
- 没有 ANSI 转义，亮色和暗色终端共用同一文件。
- 只保留线稿，不含背景填充。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`mono`（单色）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 59x30 --fg none --bg none --ascii`
- 预览目录：[`previews/59x30/mono/ascii-mono/`](../../../../previews/59x30/mono/ascii-mono/)
