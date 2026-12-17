# 纯背景色马赛克（59×30 · 亮色终端）

> 仅用背景色块（空格 + 背景 SGR）拼出马赛克，无字符、无前景色；暗色终端无前景色时的兜底。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 59 列 × 30 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `mosaic-bgonly` |
| 字符集 | 仅空格 |
| 颜色通道 | 仅背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-mosaic-bgonly-light-tc.cow`](mutsumi-mosaic-bgonly-light-tc.cow) | 12,215 B | ![mutsumi-mosaic-bgonly-light-tc](../../../../previews/59x30/light/mosaic-bgonly/mutsumi-mosaic-bgonly-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-mosaic-bgonly-light-16.cow`](mutsumi-mosaic-bgonly-light-16.cow) | 11,287 B | ![mutsumi-mosaic-bgonly-light-16](../../../../previews/59x30/light/mosaic-bgonly/mutsumi-mosaic-bgonly-light-16.png) |
| 8-bit（256 色） | [`mutsumi-mosaic-bgonly-light-8.cow`](mutsumi-mosaic-bgonly-light-8.cow) | 6,706 B | ![mutsumi-mosaic-bgonly-light-8](../../../../previews/59x30/light/mosaic-bgonly/mutsumi-mosaic-bgonly-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-mosaic-bgonly-light-16c.cow`](mutsumi-mosaic-bgonly-light-16c.cow) | 4,268 B | ![mutsumi-mosaic-bgonly-light-16c](../../../../previews/59x30/light/mosaic-bgonly/mutsumi-mosaic-bgonly-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-mosaic-bgonly-light-8c.cow`](mutsumi-mosaic-bgonly-light-8c.cow) | 3,988 B | ![mutsumi-mosaic-bgonly-light-8c](../../../../previews/59x30/light/mosaic-bgonly/mutsumi-mosaic-bgonly-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/59x30/light/mosaic-bgonly/mutsumi-mosaic-bgonly-light-tc.cow" "Hello"
```

## 说明

- 画面由空格和背景色块组成，没有可见字符。
- 不依赖终端默认前景色，适合未知主题或无前景色能力的终端。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`59x30` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 59x30 --theme light --fg none --bg tc --no-default-fg`
- 预览目录：[`previews/59x30/light/mosaic-bgonly/`](../../../../previews/59x30/light/mosaic-bgonly/)
