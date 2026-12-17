# 半块像素画（59×30 · 亮色终端）

> Unicode 半块字符真彩色像素画；只生成亮色版本。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `halfblock` |
| 字符集 | Unicode 半块 |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

| 文件 | 大小 | 亮色页面 | 暗色页面 |
| --- | ---: | --- | --- |
| [`mutsumi-halfblock-59x30.cow`](mutsumi-halfblock-59x30.cow) | 32,769 B | ![亮色页面](../../../../previews/59x30/light/halfblock/mutsumi-halfblock-59x30.png) | ![暗色页面](../../../../previews/59x30/light/halfblock/mutsumi-halfblock-59x30-darkpaper.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/light/halfblock/mutsumi-halfblock-59x30.cow" "Hello"
```

## 说明

- Unicode 半块字符真彩色像素画；只生成亮色版本。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/59x30/light/halfblock/`](../../../../previews/59x30/light/halfblock/)
