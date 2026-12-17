# ASCII 单色线画（79×40 · 单色）

> 纯 ASCII 线画，无 ANSI；仅 79×40 提供。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 单色（`mono`） |
| 转换方法 | `lineart-mono` |
| 字符集 | 7-bit ASCII |
| 颜色通道 | 无颜色（mono） |
| 颜色深度 | mono（无颜色） |
| 文件数 | 1 |

## 文件与预览

![lineart-mono 预览](../../../../previews/79x40/mono/lineart-mono/mutsumi-lineart-mono-79x40.png)

| 文件 | 大小 |
| --- | ---: |
| [`mutsumi-lineart-mono-79x40.cow`](mutsumi-lineart-mono-79x40.cow) | 2,869 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/mono/lineart-mono/mutsumi-lineart-mono-79x40.cow" "Hello"
```

## 说明

- 纯 ASCII 线画，无 ANSI；只提供 79×40。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`mono`（单色）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/79x40/mono/lineart-mono/`](../../../../previews/79x40/mono/lineart-mono/)
