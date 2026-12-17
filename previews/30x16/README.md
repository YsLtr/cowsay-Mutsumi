# previews/30x16

30×16 完整能力矩阵的预览。逐文件预览按主题和方法镜像 [`cowfiles/30x16/`](../../cowfiles/30x16/README.md)：

```text
previews/30x16/<theme>/<method>/<cowfile 同名>.png
```

例如 `light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.png`。

## 总览与对比图

| 文件 | 说明 |
| --- | --- |
| [`overview-light.png`](overview-light.png) | 亮色终端、真彩色（`tc`）下主要 profile 的总览（含参考图与经典线画）。 |
| [`overview-dark.png`](overview-dark.png) | 暗色终端、真彩色（`tc`）下主要 profile 的总览。 |
| [`no-fg.png`](no-fg.png) | 无前景色场景：`bgonly` 与 `mosaic-bgonly`（亮色页面）。 |
| [`no-fg-dark.png`](no-fg-dark.png) | 无前景色场景在暗色页面上的效果。 |
| [`depth-loss.png`](depth-loss.png) | 同 profile 的 16-bit / 8-bit（256 色）/ ANSI 16 色 / ANSI 8 色相对 `tc` 的颜色深度损失。 |
| [`bright-target.png`](bright-target.png) | 暗色适配目标：亮色内部填充 + 暗色页面（`#1e1e1e`）。 |

## 目录

- [`light/`](light/)：亮色终端，10 种方法。
- [`dark/`](dark/)：暗色终端，8 种方法。
- [`mono/`](mono/)：单色文件，3 种方法；每个文件有亮 / 暗两张预览。

对应 cowfile 目录：[`cowfiles/30x16/light/`](../../cowfiles/30x16/light/README.md)、[`dark/`](../../cowfiles/30x16/dark/README.md)、[`mono/`](../../cowfiles/30x16/mono/README.md)。

```bash
python tools/compact/generate_compact.py --sizes 30x16   # 重新生成整个 previews/30x16/
python tools/classic/preview.py                          # 重新生成 legacy-lineart 预览
python tools/classic/preview.py --dark
```
