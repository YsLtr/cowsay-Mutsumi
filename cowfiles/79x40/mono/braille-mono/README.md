# Braille 单色线画（79×40 · 单色）

> Braille 点阵线画，无 ANSI 颜色；需要 Unicode Braille 字体覆盖。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 单色（`mono`） |
| 转换方法 | `braille-mono` |
| 字符集 | Unicode Braille |
| 颜色通道 | 无颜色（mono） |
| 颜色深度 | mono（无颜色） |
| 文件数 | 1 |

## 文件与预览

| 文件 | 大小 | 亮色页面 | 暗色页面 |
| --- | ---: | --- | --- |
| [`mutsumi-braille-mono.cow`](mutsumi-braille-mono.cow) | 5,770 B | ![亮色页面](../../../../previews/79x40/mono/braille-mono/mutsumi-braille-mono-light.png) | ![暗色页面](../../../../previews/79x40/mono/braille-mono/mutsumi-braille-mono-dark.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/mono/braille-mono/mutsumi-braille-mono.cow" "Hello"
```

## 说明

- 需要 Unicode Braille（U+2800–U+28FF）字体覆盖。
- 没有 ANSI 转义，主题无关。
- 点阵线条比 ASCII 线画更细。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`mono`（单色）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --fg none --bg none --unicode`
- 预览目录：[`previews/79x40/mono/braille-mono/`](../../../../previews/79x40/mono/braille-mono/)
