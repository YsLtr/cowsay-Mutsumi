# Braille 线画 · 仅前景色（79×40 · 亮色终端）

> Braille 点阵线画 + 仅前景色，不输出背景 SGR。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `braille-fg` |
| 字符集 | Unicode Braille |
| 颜色通道 | 仅前景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

![braille-fg 预览](../../../../previews/79x40/light/braille-fg/mutsumi-braille-fg-79x40.png)

| 文件 | 大小 |
| --- | ---: |
| [`mutsumi-braille-fg-79x40.cow`](mutsumi-braille-fg-79x40.cow) | 24,495 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/braille-fg/mutsumi-braille-fg-79x40.cow" "Hello"
```

## 说明

- 只输出前景色，无背景填充；`dark` 版本用浅色墨线。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/79x40/light/braille-fg/`](../../../../previews/79x40/light/braille-fg/)
