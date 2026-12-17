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

![braille-mono 预览](../../../../previews/79x40/mono/braille-mono/mutsumi-braille-mono-79x40.png)

| 文件 | 大小 |
| --- | ---: |
| [`mutsumi-braille-mono-79x40.cow`](mutsumi-braille-mono-79x40.cow) | 5,683 B |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/mono/braille-mono/mutsumi-braille-mono-79x40.cow" "Hello"
```

## 说明

- 需要 Unicode Braille（U+2800–U+28FF）字体覆盖。
- 没有 ANSI 转义，主题无关。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`mono`（单色）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/79x40/mono/braille-mono/`](../../../../previews/79x40/mono/braille-mono/)
