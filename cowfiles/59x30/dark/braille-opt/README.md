# 最优双色 Braille（59×30 · 暗色终端）

> 每格最优双色 Braille，真彩色前景 + 背景。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 暗色终端（`dark`） |
| 转换方法 | `braille-opt` |
| 字符集 | Unicode Braille |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

![braille-opt 预览](../../../../previews/59x30/dark/braille-opt/mutsumi-braille-opt-59x30-dark.png)

| 文件 | 大小 |
| --- | ---: |
| [`mutsumi-braille-opt-59x30-dark.cow`](mutsumi-braille-opt-59x30-dark.cow) | 31,489 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/dark/braille-opt/mutsumi-braille-opt-59x30-dark.cow" "Hello"
```

## 说明

- 每格最优双色 Braille，真彩色前景 + 背景。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`dark`（暗色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/59x30/dark/braille-opt/`](../../../../previews/59x30/dark/braille-opt/)
