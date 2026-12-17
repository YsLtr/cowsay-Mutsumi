# 最优双色 Braille（79×40 · 亮色终端）

> 每格最优双色 Braille，真彩色前景 + 背景。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `braille-opt` |
| 字符集 | Unicode Braille |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

![braille-opt 预览](../../../../previews/79x40/light/braille-opt/mutsumi-braille-opt-79x40.png)

| 文件 | 大小 |
| --- | ---: |
| [`mutsumi-braille-opt-79x40.cow`](mutsumi-braille-opt-79x40.cow) | 50,224 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/braille-opt/mutsumi-braille-opt-79x40.cow" "Hello"
```

## 说明

- 每格最优双色 Braille，真彩色前景 + 背景。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/79x40/light/braille-opt/`](../../../../previews/79x40/light/braille-opt/)
