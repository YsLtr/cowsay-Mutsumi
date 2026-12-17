# Braille 线画 · 仅背景色（79×40 · 亮色终端）

> Braille 线画 + 仅背景色；不输出前景 SGR，依赖终端默认深色文字，只提供亮色终端版本。

## 能力

| 项目 | 值 |
| --- | --- |
| 尺寸 | 79 列 × 40 行 |
| 终端主题 | 亮色终端（`light`） |
| 转换方法 | `braille-bgonly` |
| 字符集 | Unicode Braille |
| 颜色通道 | 仅背景色 |
| 颜色深度 | tc（24-bit） / 16-bit（RGB565） / 8-bit（256 色） / ANSI 16 色（4-bit） / ANSI 8 色（3-bit） |
| 文件数 | 5 |

## 文件与预览

| 深度 | 文件 | 大小 | 预览 |
| --- | --- | ---: | --- |
| tc（24-bit） | [`mutsumi-braille-bgonly-light-tc.cow`](mutsumi-braille-bgonly-light-tc.cow) | 17,985 B | ![mutsumi-braille-bgonly-light-tc](../../../../previews/79x40/light/braille-bgonly/mutsumi-braille-bgonly-light-tc.png) |
| 16-bit（RGB565） | [`mutsumi-braille-bgonly-light-16.cow`](mutsumi-braille-bgonly-light-16.cow) | 16,598 B | ![mutsumi-braille-bgonly-light-16](../../../../previews/79x40/light/braille-bgonly/mutsumi-braille-bgonly-light-16.png) |
| 8-bit（256 色） | [`mutsumi-braille-bgonly-light-8.cow`](mutsumi-braille-bgonly-light-8.cow) | 10,997 B | ![mutsumi-braille-bgonly-light-8](../../../../previews/79x40/light/braille-bgonly/mutsumi-braille-bgonly-light-8.png) |
| ANSI 16 色（4-bit） | [`mutsumi-braille-bgonly-light-16c.cow`](mutsumi-braille-bgonly-light-16c.cow) | 8,051 B | ![mutsumi-braille-bgonly-light-16c](../../../../previews/79x40/light/braille-bgonly/mutsumi-braille-bgonly-light-16c.png) |
| ANSI 8 色（3-bit） | [`mutsumi-braille-bgonly-light-8c.cow`](mutsumi-braille-bgonly-light-8c.cow) | 7,746 B | ![mutsumi-braille-bgonly-light-8c](../../../../previews/79x40/light/braille-bgonly/mutsumi-braille-bgonly-light-8c.png) |

## 用法

```bash
cowsay -f "$PWD/cowfiles/79x40/light/braille-bgonly/mutsumi-braille-bgonly-light-tc.cow" "Hello"
```

## 说明

- 不输出前景 SGR（38/39），文字使用终端默认深色前景；因此只提供 `light` 版本。
- 暗色终端无前景色时的替代是 `mosaic-bgonly` 的 `dark` 版本。
- 详细设计、颜色与指标见 [`docs/capability-matrix-report.md`](../../../../docs/capability-matrix-report.md)

## 相关

- 上级目录：[`light`（亮色终端）](../README.md) · [`79x40` 尺寸](../../README.md) · [`cowfiles` 总览](../../../README.md)
- 选择器：`python tools/compact/choose.py --size 79x40 --theme light --unicode --fg none --bg tc`
- 预览目录：[`previews/79x40/light/braille-bgonly/`](../../../../previews/79x40/light/braille-bgonly/)
