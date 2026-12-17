# ASCII 线画 + 背景（59×30 · 亮色终端）

> ASCII 线画 + 真彩色背景填充。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `ascii-bg` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

![ascii-bg 预览](../../../../previews/59x30/light/ascii-bg/mutsumi-ascii-bg-59x30.png)

| 文件 | 大小 |
| --- | ---: |
| [`mutsumi-ascii-bg-59x30.cow`](mutsumi-ascii-bg-59x30.cow) | 16,416 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/light/ascii-bg/mutsumi-ascii-bg-59x30.cow" "Hello"
```

## 说明

- 在 ASCII 线画基础上增加真彩色背景填充。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/59x30/light/ascii-bg/`](../../../../previews/59x30/light/ascii-bg/)
