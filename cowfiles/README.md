# cowfiles

所有 cowfile 按 **尺寸 → 终端主题 → 转换方法** 分类，目录结构为：

```text
cowfiles/<size>/<theme>/<method>/<cowfile>
```

- **size**：`30x16`（当前主交付）、`59x30` / `79x40`（早期大尺寸实验）。
- **theme**：`light`（亮色终端）、`dark`（暗色终端）、`mono`（主题无关的单色文件）。
- **method**：转换方式与颜色通道的组合，如 `brailleopt-fgbg`、`halfblock-fgbg`、`ascii-fg`、`legacy-lineart`。
- **深度**：写在文件名里，位深为 `tc`（24-bit）/ `16`（16-bit）/ `8`（8-bit），ANSI 调色板档为 `16c`（16 色）/ `8c`（8 色）；单色文件没有深度后缀。

每个尺寸、主题和方法目录都有一份 README，说明能力、文件、预览和注意事项。推荐首选是 `30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow`（亮色终端用 `light` 版本）。

## 30×16

当前主交付：30 列 × 16 行，按终端能力提供完整兼容矩阵。（共 85 个文件）

| 主题 | 方法 | 文件数 |
| --- | --- | ---: |
| [`light`](30x16/light/README.md) | [`brailleopt-fgbg`](30x16/light/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](30x16/light/halfblock-fgbg/README.md) · [`braille-fgbg`](30x16/light/braille-fgbg/README.md) · [`ascii-fgbg`](30x16/light/ascii-fgbg/README.md) · [`braille-fg`](30x16/light/braille-fg/README.md) · [`ascii-fg`](30x16/light/ascii-fg/README.md) · [`mosaic-bgonly`](30x16/light/mosaic-bgonly/README.md) · [`braille-bgonly`](30x16/light/braille-bgonly/README.md) · [`ascii-bgonly`](30x16/light/ascii-bgonly/README.md) · [`legacy-lineart`](30x16/light/legacy-lineart/README.md) | 46 |
| [`dark`](30x16/dark/README.md) | [`brailleopt-fgbg`](30x16/dark/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](30x16/dark/halfblock-fgbg/README.md) · [`braille-fgbg`](30x16/dark/braille-fgbg/README.md) · [`ascii-fgbg`](30x16/dark/ascii-fgbg/README.md) · [`braille-fg`](30x16/dark/braille-fg/README.md) · [`ascii-fg`](30x16/dark/ascii-fg/README.md) · [`mosaic-bgonly`](30x16/dark/mosaic-bgonly/README.md) · [`legacy-lineart`](30x16/dark/legacy-lineart/README.md) | 36 |
| [`mono`](30x16/mono/README.md) | [`ascii-mono`](30x16/mono/ascii-mono/README.md) · [`braille-mono`](30x16/mono/braille-mono/README.md) · [`legacy-lineart`](30x16/mono/legacy-lineart/README.md) | 3 |

尺寸总览：[`30x16/README.md`](30x16/README.md)

## 59×30

早期大尺寸实验：59 列 × 30 行，11 个变体，保留作对照。（共 11 个文件）

| 主题 | 方法 | 文件数 |
| --- | --- | ---: |
| [`light`](59x30/light/README.md) | [`braille-opt`](59x30/light/braille-opt/README.md) · [`halfblock`](59x30/light/halfblock/README.md) · [`braille-bg`](59x30/light/braille-bg/README.md) · [`ascii-bg`](59x30/light/ascii-bg/README.md) · [`braille-fg`](59x30/light/braille-fg/README.md) · [`lineart`](59x30/light/lineart/README.md) | 6 |
| [`dark`](59x30/dark/README.md) | [`braille-opt`](59x30/dark/braille-opt/README.md) · [`braille-bg`](59x30/dark/braille-bg/README.md) · [`ascii-bg`](59x30/dark/ascii-bg/README.md) · [`braille-fg`](59x30/dark/braille-fg/README.md) · [`lineart`](59x30/dark/lineart/README.md) | 5 |

尺寸总览：[`59x30/README.md`](59x30/README.md)

## 79×40

早期大尺寸实验：79 列 × 40 行，13 个变体，保留作对照。（共 13 个文件）

| 主题 | 方法 | 文件数 |
| --- | --- | ---: |
| [`light`](79x40/light/README.md) | [`braille-opt`](79x40/light/braille-opt/README.md) · [`halfblock`](79x40/light/halfblock/README.md) · [`braille-bg`](79x40/light/braille-bg/README.md) · [`ascii-bg`](79x40/light/ascii-bg/README.md) · [`braille-fg`](79x40/light/braille-fg/README.md) · [`lineart`](79x40/light/lineart/README.md) | 6 |
| [`dark`](79x40/dark/README.md) | [`braille-opt`](79x40/dark/braille-opt/README.md) · [`braille-bg`](79x40/dark/braille-bg/README.md) · [`ascii-bg`](79x40/dark/ascii-bg/README.md) · [`braille-fg`](79x40/dark/braille-fg/README.md) · [`lineart`](79x40/dark/lineart/README.md) | 5 |
| [`mono`](79x40/mono/README.md) | [`braille-mono`](79x40/mono/braille-mono/README.md) · [`lineart-mono`](79x40/mono/lineart-mono/README.md) | 2 |

尺寸总览：[`79x40/README.md`](79x40/README.md)

## 命名与深度

| 后缀 | 含义 |
| --- | --- |
| `-tc` | 24-bit truecolor（`38;2` / `48;2`） |
| `-16` | 16-bit RGB565（`38;2` / `48;2`，每通道 5/6/5 位） |
| `-8` | 8-bit，256 色调色板（`38;5` / `48;5`，使用固定索引 16–255） |
| `-16c` | ANSI 16 色 / 4-bit（标准 30–97 / 40–107） |
| `-8c` | ANSI 8 色 / 3-bit（仅 30–37 / 40–47） |
| `-mono` | 无 ANSI 颜色，主题无关 |

`-16` / `-8` 是**位深**档；`-16c` / `-8c` 才是固定 ANSI 调色板档。旧名称 `-256` 等价于 `-8`（选择器仍接受 `--fg 256` 作为别名）。所有档位都只取最接近的颜色，不做空间混色或抖动。

单色文件没有主题后缀；紧凑矩阵没有暗色 `bgonly` 线稿版（暗色无前景色场景由 `mosaic-bgonly` 承担）。大尺寸 `59x30` / `79x40` 只提供 truecolor（`79x40` 另有 2 个 mono 文件），没有 16-bit / 8-bit / ANSI 16 / 8 色降级版本。

## 相关

- [`previews/`](../previews/README.md)：所有 cowfile 的 PNG 预览与总览图
- [`data/`](../data/README.md)：manifest、metrics 和经典版中间产物
- [`tools/`](../tools/README.md)：生成、选择、校验和基准脚本
- [`docs/`](../docs/README.md)：方法报告和指标解读
