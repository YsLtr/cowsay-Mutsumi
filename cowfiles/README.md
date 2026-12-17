# cowfiles

所有 cowfile 按 **尺寸 → 终端主题 → 转换方法** 分类，目录结构为：

```text
cowfiles/<size>/<theme>/<method>/<cowfile>
```

- **size**：`30x16`（小终端默认）、`59x30`（中等窗口）、`79x40`（大窗口）；三种尺寸共享同一套能力矩阵。
- **theme**：`light`（亮色终端）、`dark`（暗色终端）、`mono`（主题无关的单色文件）。
- **method**：转换方式与颜色通道的组合，如 `brailleopt-fgbg`、`halfblock-fgbg`、`ascii-fg`、`legacy-lineart`。
- **深度**：写在文件名里，位深为 `tc`（24-bit）/ `16`（16-bit）/ `8`（8-bit），ANSI 调色板档为 `16c`（16 色）/ `8c`（8 色）；单色文件没有深度后缀。

每个尺寸、主题和方法目录都有一份 README，说明能力、文件、预览和注意事项。推荐首选是各尺寸的 `dark/brailleopt-fgbg/*-dark-tc.cow`（亮色终端用 `light` 版本）。

## 30×16

完整能力矩阵：30 列 × 16 行，适合 80×24 等小终端（默认尺寸）。（共 85 个文件）

| 主题 | 方法 | 文件数 |
| --- | --- | ---: |
| [`light`](30x16/light/README.md) | [`brailleopt-fgbg`](30x16/light/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](30x16/light/halfblock-fgbg/README.md) · [`braille-fgbg`](30x16/light/braille-fgbg/README.md) · [`ascii-fgbg`](30x16/light/ascii-fgbg/README.md) · [`braille-fg`](30x16/light/braille-fg/README.md) · [`ascii-fg`](30x16/light/ascii-fg/README.md) · [`mosaic-bgonly`](30x16/light/mosaic-bgonly/README.md) · [`braille-bgonly`](30x16/light/braille-bgonly/README.md) · [`ascii-bgonly`](30x16/light/ascii-bgonly/README.md) · [`legacy-lineart`](30x16/light/legacy-lineart/README.md) | 46 |
| [`dark`](30x16/dark/README.md) | [`brailleopt-fgbg`](30x16/dark/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](30x16/dark/halfblock-fgbg/README.md) · [`braille-fgbg`](30x16/dark/braille-fgbg/README.md) · [`ascii-fgbg`](30x16/dark/ascii-fgbg/README.md) · [`braille-fg`](30x16/dark/braille-fg/README.md) · [`ascii-fg`](30x16/dark/ascii-fg/README.md) · [`mosaic-bgonly`](30x16/dark/mosaic-bgonly/README.md) · [`legacy-lineart`](30x16/dark/legacy-lineart/README.md) | 36 |
| [`mono`](30x16/mono/README.md) | [`ascii-mono`](30x16/mono/ascii-mono/README.md) · [`braille-mono`](30x16/mono/braille-mono/README.md) · [`legacy-lineart`](30x16/mono/legacy-lineart/README.md) | 3 |

尺寸总览：[`30x16/README.md`](30x16/README.md)

## 59×30

完整能力矩阵：59 列 × 30 行，适合较高的终端窗口。（共 85 个文件）

| 主题 | 方法 | 文件数 |
| --- | --- | ---: |
| [`light`](59x30/light/README.md) | [`brailleopt-fgbg`](59x30/light/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](59x30/light/halfblock-fgbg/README.md) · [`braille-fgbg`](59x30/light/braille-fgbg/README.md) · [`ascii-fgbg`](59x30/light/ascii-fgbg/README.md) · [`braille-fg`](59x30/light/braille-fg/README.md) · [`ascii-fg`](59x30/light/ascii-fg/README.md) · [`mosaic-bgonly`](59x30/light/mosaic-bgonly/README.md) · [`braille-bgonly`](59x30/light/braille-bgonly/README.md) · [`ascii-bgonly`](59x30/light/ascii-bgonly/README.md) · [`legacy-lineart`](59x30/light/legacy-lineart/README.md) | 46 |
| [`dark`](59x30/dark/README.md) | [`brailleopt-fgbg`](59x30/dark/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](59x30/dark/halfblock-fgbg/README.md) · [`braille-fgbg`](59x30/dark/braille-fgbg/README.md) · [`ascii-fgbg`](59x30/dark/ascii-fgbg/README.md) · [`braille-fg`](59x30/dark/braille-fg/README.md) · [`ascii-fg`](59x30/dark/ascii-fg/README.md) · [`mosaic-bgonly`](59x30/dark/mosaic-bgonly/README.md) · [`legacy-lineart`](59x30/dark/legacy-lineart/README.md) | 36 |
| [`mono`](59x30/mono/README.md) | [`ascii-mono`](59x30/mono/ascii-mono/README.md) · [`braille-mono`](59x30/mono/braille-mono/README.md) · [`legacy-lineart`](59x30/mono/legacy-lineart/README.md) | 3 |

尺寸总览：[`59x30/README.md`](59x30/README.md)

## 79×40

完整能力矩阵：79 列 × 40 行，80 列终端内基本占满一行。（共 85 个文件）

| 主题 | 方法 | 文件数 |
| --- | --- | ---: |
| [`light`](79x40/light/README.md) | [`brailleopt-fgbg`](79x40/light/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](79x40/light/halfblock-fgbg/README.md) · [`braille-fgbg`](79x40/light/braille-fgbg/README.md) · [`ascii-fgbg`](79x40/light/ascii-fgbg/README.md) · [`braille-fg`](79x40/light/braille-fg/README.md) · [`ascii-fg`](79x40/light/ascii-fg/README.md) · [`mosaic-bgonly`](79x40/light/mosaic-bgonly/README.md) · [`braille-bgonly`](79x40/light/braille-bgonly/README.md) · [`ascii-bgonly`](79x40/light/ascii-bgonly/README.md) · [`legacy-lineart`](79x40/light/legacy-lineart/README.md) | 46 |
| [`dark`](79x40/dark/README.md) | [`brailleopt-fgbg`](79x40/dark/brailleopt-fgbg/README.md) · [`halfblock-fgbg`](79x40/dark/halfblock-fgbg/README.md) · [`braille-fgbg`](79x40/dark/braille-fgbg/README.md) · [`ascii-fgbg`](79x40/dark/ascii-fgbg/README.md) · [`braille-fg`](79x40/dark/braille-fg/README.md) · [`ascii-fg`](79x40/dark/ascii-fg/README.md) · [`mosaic-bgonly`](79x40/dark/mosaic-bgonly/README.md) · [`legacy-lineart`](79x40/dark/legacy-lineart/README.md) | 36 |
| [`mono`](79x40/mono/README.md) | [`ascii-mono`](79x40/mono/ascii-mono/README.md) · [`braille-mono`](79x40/mono/braille-mono/README.md) · [`legacy-lineart`](79x40/mono/legacy-lineart/README.md) | 3 |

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

单色文件没有主题后缀；所有尺寸的矩阵都没有暗色 `bgonly` 线稿版（暗色无前景色场景由 `mosaic-bgonly` 承担）。`30x16` / `59x30` / `79x40` 各有 82 个 capability 变体和 3 个 `legacy-lineart` 文件，共 85 个。

## 相关

- [`previews/`](../previews/README.md)：所有 cowfile 的 PNG 预览与总览图
- [`data/`](../data/README.md)：manifest、metrics 和经典版中间产物
- [`tools/`](../tools/README.md)：生成、选择、校验和基准脚本
- [`docs/`](../docs/README.md)：方法报告和指标解读
