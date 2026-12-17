# 半块像素画（79×40 · 亮色终端）

> Unicode 半块字符真彩色像素画；只生成亮色版本。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `halfblock` |
| 字符集 | Unicode 半块 |
| 颜色通道 | 前景色 + 背景色 |
| 颜色深度 | tc（24-bit） |
| 文件数 | 1 |

## 文件与预览

| 文件 | 大小 | 亮色页面 | 暗色页面 |
| --- | ---: | --- | --- |
| [`mutsumi-halfblock-79x40.cow`](mutsumi-halfblock-79x40.cow) | 52,162 B | ![亮色页面](../../../../previews/79x40/light/halfblock/mutsumi-halfblock-79x40.png) | ![暗色页面](../../../../previews/79x40/light/halfblock/mutsumi-halfblock-79x40-darkpaper.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/halfblock/mutsumi-halfblock-79x40.cow" "Hello"
```

## 说明

- Unicode 半块字符真彩色像素画；只生成亮色版本。
- 这是早期大尺寸实验，不属于当前 30×16 推荐。
- 详细设计、颜色与指标见 [`docs/large-sizes-report.md`](../../../../docs/large-sizes-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 预览目录：[`previews/79x40/light/halfblock/`](../../../../previews/79x40/light/halfblock/)
