# cowsay-Mutsumi：能力矩阵报告（30×16 / 59×30 / 79×40）

> **历史方法调查**：能力矩阵统一之前的 59×30 / 79×40 方法调查（`lineart`、`ascii-bg`、`braille-bg`、`braille-opt`、`halfblock` 等旧名称、失败方案和当时的指标）保留在 [`large-sizes-report.md`](large-sizes-report.md)；历史数据在 [`data/large/metrics.md`](../data/large/metrics.md) / [`metrics.json`](../data/large/metrics.json)，旧方法到当前 profile 的映射见该文文首。历史报告写于能力矩阵统一之前，**当前结论以本报告为准**。

30×16、59×30、79×40 三种尺寸共享同一套字符画方法、profile、颜色处理和终端能力矩阵。每个尺寸生成 82 个 capability 变体 + 3 个 `legacy-lineart` 经典线画，共 85 个；全仓库共 255 个 cowfile。所有能力矩阵文件都已用真实 `cowsay` / `cowthink` 和能力断言校验。

- 每个尺寸的元数据见 `data/<size>/manifest.json`，指标见 `data/<size>/metrics.md` / `metrics.json`。
- 每个 profile 目录的 README 按终端主题和颜色深度展示对应的 PNG 预览；每个尺寸还有总览、无前景色、颜色深度损失和暗色 target 图。
- 当前报告覆盖全部三个尺寸；30×16 的旧版专用报告已由本报告取代（git 历史中仍可查）。

## 1. 尺寸与范围

三种尺寸使用同一套能力矩阵，同一 profile 在三个尺寸下都有对应文件，区别只在字符网格的分辨率。

| 尺寸 | 网格 / 字符数 | 显示宽高比（单元格 2:1） | 终端占用 | 定位 |
| --- | --- | ---: | --- | --- |
| 30×16 | 30×16 / 480 | 0.9375（比源图窄约 4.5%） | 适配 80×24 小终端（含气泡） | 小终端默认 |
| 59×30 | 59×30 / 1,770 | 0.9833（比源图宽约 0.2%） | 加气泡后约 35 行 | 中等窗口 |
| 79×40 | 79×40 / 3,160 | 0.9875（比源图宽约 0.6%） | 79 列占满 80 列终端；加气泡后约 45 行 | 大窗口 / 展示 |

- 源图裁剪为 955×973（宽高比约 0.9815）；上表的显示宽高比按终端单元格高宽比 2:1 估算。
- **30×16** 是默认尺寸，短消息加气泡可以放进 80×24 终端，兼容性最好。
- **59×30** 用更多终端行换取细节，适合常见的高一些的终端窗口。
- **79×40** 的 79 列正好填满 80 列终端，左右没有留白；字符画本身已占 40 行，加上气泡约 45 行。消息较长时可用 `cowsay -W` 调整气泡宽度，避免气泡在默认 40 列宽度下产生过多行。
- 预览图只渲染角色主体，**不包含** cowsay 自动生成的气泡和文字；实际终端输出的总行数会更高。

## 2. 当前设计要点

- **一套流程覆盖三个尺寸**：`tools/compact/generate_compact.py` 默认生成 `30x16,59x30,79x40`；profile 语义、鲜艳度、暗色 target、`bgonly` 策略和选择器规则在三个尺寸上保持一致，只有网格尺寸不同。大尺寸的每格对应更小的源图区域，因此细节更多。
- **亮色变体**：保留原始构图和源图的亮色填充，并对 82 个 capability 变体中的所有彩色 profile 做统一的**鲜艳度提升**：Lab 色度 a/b ×3.5（`VIVID_FACTOR=3.5`）。头发是明显的浅绿、眼睛偏暖橙、领结偏蓝，不再是一张低饱和粉彩图。3 个 `legacy-lineart` 文件不使用鲜艳度提升，保留经典取色。
- **暗色变体**：共享“**亮色内部 + 暗色页面**”的目标。背景色块保持亮色（源图填充 + 鲜艳度提升），不压暗；页面外部由终端深色背景透出（按 `#1e1e1e` 假设）。亮块上的线条使用深色墨线，透明暗页面上的线条使用浅色墨线。`brailleopt-fgbg` 在亮内部 + 暗页面的 target 上重新优化 256 种点阵/双色；`ascii-fgbg` / `braille-fgbg` 按所在位置分别选深色或浅色墨线。`halfblock-fgbg` 与 `mosaic-bgonly` 直接复用自己的亮色像素/色块内容（见 §4.2）。
- **背景色块不使用暗色**：暗色只来自终端页面和透明 cutout。暗色文字类 profile 的填充仍来自源图的亮色。
- **无前景色（bgonly）**：亮色终端使用亮色背景块 + 默认深色文字（线稿）；暗色终端上“亮色背景块 + 默认浅色文字”无法同时保证可读，因此暗色 no-fg 的需求由 **`mosaic-bgonly-*-dark`**（纯亮背景色块、不画字符）承担；`bgonly` 线稿版本身只生成 light。
- **颜色深度**：后缀表示**位深**，不是 ANSI 调色板的颜色数。`tc`（24-bit）、`16`（16-bit RGB565）、`8`（8-bit，256 色）；固定 ANSI 调色板兜底档显式命名为 `16c`（4-bit，16 色）和 `8c`（3-bit，8 色）。所有档位都只取最接近的颜色，不做空间混色或抖动。旧的 `256` 等价于 `8`。
- **经典线画单独成组**：`legacy-lineart` 不属于 82 个 capability 变体。30×16 由 `tools/classic/fit_ascii.py` 生成（保持原文件不变），59×30 / 79×40 由 `tools/compact/generate_compact.py` 用同一骨架/PCA 算法生成；两者都使用经典颜色处理（不做鲜艳度提升），文件名沿用 `portrait-*`。
- **三种尺寸共享同一矩阵**：`tools/compact/choose.py` 通过 `--size` 切换尺寸；`verify_compact.py` 和 `benchmark_compact.py` 也接受 `--sizes` 并覆盖全部尺寸。

## 3. 能力矩阵

下表的路径都位于 `cowfiles/<size>/<theme>/<profile>/`，其中：

- `<size>`：`30x16` / `59x30` / `79x40`
- `{theme}`：`light` / `dark`
- `{depth}`：`tc` / `16` / `8` / `16c` / `8c`

| 终端能力 / 场景 | 文件模式 | 说明 |
| --- | --- | --- |
| 真彩色前景与背景 + Unicode | `mutsumi-brailleopt-fgbg-{light,dark}-{depth}.cow` | 每格最优双色 Braille；综合指标最好 |
| 线稿感 + Unicode | `mutsumi-braille-fgbg-{light,dark}-{depth}.cow` | Braille 线稿 + 亮色背景 |
| 纯 ASCII + 真彩色 | `mutsumi-ascii-fgbg-{light,dark}-{depth}.cow` | 7-bit ASCII 线稿 + 亮色背景 |
| 不支持背景色块（只有前景色） | `mutsumi-{ascii,braille}-fg-{light,dark}-{depth}.cow` | 不输出任何 `48` 背景 SGR |
| 不支持文字颜色（亮色终端） | `mutsumi-{ascii,braille}-bgonly-light-{depth}.cow` | 不输出 `38` 前景 SGR；默认深色文字 + 亮色背景 |
| 不支持文字颜色（暗色终端） | `mutsumi-mosaic-bgonly-dark-{depth}.cow` | 亮色背景块、无字符（无前景色需求）；默认浅色文字不再参与 |
| 没有颜色 / 不支持 ANSI | `mutsumi-ascii-mono.cow` / `mutsumi-braille-mono.cow` | 无 ESC；mono 无主题 |
| 不支持 Unicode | 用 `ascii-*` | 全部 7-bit ASCII |
| 不支持 24-bit 真彩色 | 把 `-tc` 换成 `-16` / `-8`（位深）或 `-16c` / `-8c`（ANSI 调色板） | 16-bit 近乎无损；8-bit（256 色）取最接近色；16c / 8c 是固定 16 / 8 色兜底档 |
| 亮/暗主题 | 带 `-light` / `-dark` 的文件 | mono 没有主题；`fg` / `fgbg` / `brailleopt` / `mosaic` / `halfblock` 都有 light/dark；`bgonly` 只有 light |

`legacy-lineart` 是额外的经典线画组，不在这 82 个能力变体内：每个尺寸有 `light/legacy-lineart/portrait-color.cow`（亮色 tc）、`dark/legacy-lineart/portrait-dark-color.cow`（暗色 tc）和 `mono/legacy-lineart/portrait-mono.cow`（mono）各 1 个。详见 §6。

### 3.1 选择器

`tools/compact/choose.py` 根据你提供的终端能力返回匹配的 cowfile；它不会自动探测终端。`--size` 默认 `30x16`，不传时行为与旧版一致；同样也可以传 `--size 59x30` / `--size 79x40`。CLI 打印仓库内的绝对路径，下面的注释省略仓库前缀。

```bash
# 默认 30×16：暗色终端、Unicode、真彩色 fg+bg
python tools/compact/choose.py --unicode --theme dark --fg tc --bg tc
# → cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow

# 79×40 的同一能力
python tools/compact/choose.py --size 79x40 --unicode --theme dark --fg tc --bg tc
# → cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow

# 59×30：只支持前景色、8-bit（256 色）
python tools/compact/choose.py --size 59x30 --unicode --fg 8 --bg none

# 亮色终端、无前景色：选 *-bgonly-light
python tools/compact/choose.py --theme light --fg none --bg 8

# 不依赖终端默认文字颜色（或暗色终端）：改用 mosaic-bgonly
python tools/compact/choose.py --theme light --fg none --bg 8 --no-default-fg

# 无颜色、无 ANSI、无 Unicode
python tools/compact/choose.py --fg none --bg none --ascii
```

选择规则：

- `--fg none --bg none` → `braille-mono`（有 `--unicode`）或 `ascii-mono`；
- 只有前景色 → `braille-fg` / `ascii-fg`；
- 只有背景色：亮色终端且依赖默认文字色 → `braille-bgonly` / `ascii-bgonly`（仅 light）；暗色终端或 `--no-default-fg` → `mosaic-bgonly`；
- 前景色和背景色都指定 → `fgbg`；Unicode 下 `--style auto|opt` 选 `brailleopt-fgbg`，`--style lineart` 选 `braille-fgbg`，`--style pixel` 选 `halfblock-fgbg`；`--ascii` 选 `ascii-fgbg`；
- 矩阵中 fg 与 bg 必须使用同一深度；指定不同深度会报错，因为没有生成混合深度文件。

## 4. 颜色与主题

### 4.1 鲜艳度

`compactlib.vivid_color()` 对每个颜色做 Lab 色度放大：

```text
L* 不变，a/b × 3.5，再转回 sRGB 并 clamp
```

- 适用于 82 个 capability 变体中的所有彩色 profile；单色文件不受影响；3 个 `legacy-lineart` 文件例外（保留经典取色，不做鲜艳度提升）。
- 同时对前景与背景应用；保持色相与明度关系。
- 头发、皮肤、眼睛、领结都比源图的粉彩色更鲜明。
- `VIVID_FACTOR` 在 `tools/compact/compactlib.py` 顶部，可按需调整（例如改回 `1.0` 恢复粉彩）；三个尺寸共用该常量。
- 代价是对源图的色差指标 ΔE 会变大（见 §5），这是为了满足“颜色需要鲜艳”而有意做的色彩增强。

### 4.2 暗色模式

暗色版本不是把亮色版原样贴在暗背景上，也不是把背景块压暗：背景块保持亮色，但前景线色按所在背景重新选择（亮块上用深色墨线，透明暗页面上用浅色墨线）。

- 页面外部：透明，由终端深色背景承担（`#1e1e1e` 假设）；
- 角色内部填充：**亮色**（源图填充 + 鲜艳度提升），形成清晰的亮色背景块；
- 背景块上的 foreground：使用**深色墨线**（从源图墨迹取色并保色相），必要时压暗到与背景至少 4.5:1；
- 透明页面上的 foreground：使用**浅色墨线**（Lab L*≈90，色相来自原墨迹），保证与 `#1e1e1e` 至少 4.5:1；
- 眼部高光等被轮廓包围的近白区域保持亮色；
- `brailleopt-fgbg`：在“亮内部 + 暗页面”的 target 上重新优化 256 种点阵/双色；
- `ascii-fgbg` / `braille-fgbg`：在亮内部 + 暗页面 target 上分别选深色墨线或浅色墨线；
- `fg-only`：只有浅色墨线，无背景块；
- `bgonly`：不生成暗色线稿版（默认浅色文字与亮背景块冲突）；使用 `mosaic-bgonly-dark`；
- `halfblock-fgbg` / `mosaic-bgonly`：它们的字符画内容是亮色像素/背景块本身，light 与 dark 文件内容相同（仅主题标记不同）。halfblock 靠 cutout 让深色终端页面从透明区域透出；mosaic 在暗色无前景色场景中保留亮色块。它们不依赖终端默认文字颜色。

当前亮色终端背景假设：`#fff`，默认前景色 `#1e1e1e`。
暗色终端背景假设：`#1e1e1e`，默认前景色 `#e6e6e6`。用户实际 Ghostty 主题为 `#0f131c` / `#dfe2ef`，按 `#1e1e1e` 计算更保守。

### 4.3 对比度

- 暗色 `fgbg`：亮背景块上的深色线条经 `ensure_dark_contrast` 约束到至少 4.5:1；透明暗页面上的浅色线条与 `#1e1e1e` 至少 4.5:1。
- 暗色 `fg-only`：浅色线条与 `#1e1e1e` 至少 4.5:1。
- 亮色 `bgonly` 使用终端默认深色文字 + 亮背景，按默认前景色适配；暗色 `bgonly` 不生成。
- `mosaic` / `halfblock` 不绘制依赖默认文字颜色的 glyph，因此不存在“默认文字 vs 亮背景块”的冲突。
- 亮度对比和鲜艳度是两回事：鲜艳度只增加色度，不改变 L*，所以不会破坏上述亮度对比（实际取色后再做对比度约束）。
- 三个尺寸使用同一套对比度约束；`legacy-lineart` 的暗色版本沿用经典拟合的颜色/对比度处理。

### 4.4 颜色深度与最近色匹配

后缀的语义：

| 后缀 | 位深 | 颜色表示 | SGR |
| --- | ---: | --- | --- |
| `tc` | 24 | truecolor，16,777,216 色 | `38;2` / `48;2` |
| `16` | 16 | RGB565，65,536 色 | `38;2` / `48;2`，R/B 32 级、G 64 级 |
| `8` | 8 | 256 色调色板 | `38;5` / `48;5` |
| `16c` | 4 | ANSI 16 色调色板 | 30–37 / 90–97 |
| `8c` | 3 | ANSI 8 色调色板 | 仅在 30–37 / 40–47 |

- **不做空间混色**：低像素下抖动/棋盘混色会制造高频噪点，且不增加实际颜色数；每个字符单元只取一个最接近的颜色。
- **8-bit 避开 0–15 号色**：xterm 调色板的 0–15 号是终端主题可重定义的颜色（本项目测试机的 Ghostty Noctalia 主题就把它们换成了另一套色）。`-8` 只使用固定的 16–255 号（240 色），因此在定制主题上结果一致。
- **8-bit 匹配**：先按 CIELAB ΔE76 找最近色，再加 `0.5 × |ΔC|` 的色度保持项。对浅绿头发，这个很小的约束把选色从米白 (255,255,215) 改成薄荷绿 (215,255,215)，ΔE 仅从 10.98 增加到约 11.4，但色相被保留。
- **16c / 8c 匹配**：用纯 CIELAB ΔE76 最近色，尽量保留线条的色相；固定调色板只有 16 / 8 个槽位，浅绿和肤色仍会落入灰白/橄榄，这是调色板本身的限制，不是取整误差。
- **16-bit**：直接量化到 RGB565，不做调色板搜索。虽然用 24-bit SGR 写出（终端没有独立的 16-bit SGR），颜色值只占 16 位精度。
- 三个尺寸共用同一套深度语义和匹配规则；矩阵中 fg/bg 使用同一深度，不生成混合深度文件。

## 5. 指标

### 5.1 指标定义与可比性

指标定义与历史报告一致：

- **SSIM-L**：灰度结构相似度；
- **SSIM-E**：归一化 Sobel 梯度幅值的 SSIM，专门看线结构；
- **ΔE76(fg)**：Lab 空间 CIE76 平均色差，只统计源图前景（非近白页面）像素；
- **归一化版**：把候选渲染和源图都缩放到 512 px 宽再算一遍。低分辨率候选在这里不会因为“画布更大、像素更多”占便宜，更接近同一屏幕宽度下的观看效果。

候选由 Pillow + MesloLGS 渲染，不是终端截图；Ghostty 用内部 sprite 绘制 Braille / 半块字符，实机点形可能与 Pillow 略有差异。由于色彩被有意增强，ΔE 相对源图会比历史调查更大，这是“鲜艳”带来的取舍。

**跨尺寸比较请注意**：原生指标在各自画布上计算——30×16 为 720×768 px，59×30 为 1416×1440 px，79×40 为 1896×1920 px（每格 24×48 px）。59×30 / 79×40 的原生 SSIM 会因为画布更大、像素更多而偏高，原生指标**不能与 30×16 直接比较绝对值**；公平的跨尺寸比较看**归一化 512-px 列**。下表覆盖 11 个 capability profile；`legacy-lineart` 没有单独的 SSIM / ΔE 行。

以下各尺寸的指标直接来自 `data/<size>/metrics.md`：

### 5.2 亮色终端、真彩色（30×16）

| profile | 能力 | SSIM-L | SSIM-E | ΔE76(fg) | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ascii-mono | mono | 0.7108 | 0.6894 | 25.49 | 0.6683 | 0.6309 | 25.19 |
| braille-mono | mono | 0.6718 | 0.6452 | 24.36 | 0.6493 | 0.6175 | 23.82 |
| ascii-fg | fg | 0.7143 | 0.6913 | 25.03 | 0.6736 | 0.6341 | 24.77 |
| braille-fg | fg | 0.6781 | 0.6475 | 23.45 | 0.6589 | 0.6237 | 22.97 |
| ascii-bgonly | bg | 0.7038 | 0.6668 | 29.88 | 0.6569 | 0.6092 | 29.63 |
| braille-bgonly | bg | 0.6916 | 0.6545 | 28.33 | 0.6688 | 0.6245 | 27.93 |
| mosaic-bgonly | bg | 0.7554 | 0.6966 | 27.28 | 0.7057 | 0.6262 | 27.20 |
| ascii-fgbg | fg/bg | 0.7092 | 0.6695 | 29.63 | 0.6638 | 0.6136 | 29.53 |
| braille-fgbg | fg/bg | 0.7120 | 0.6714 | 27.48 | 0.6865 | 0.6371 | 27.30 |
| brailleopt-fgbg | fg/bg | 0.7322 | 0.6434 | 26.97 | 0.7037 | 0.5947 | 26.86 |
| halfblock-fgbg | fg/bg | 0.7343 | 0.6367 | 27.34 | 0.6829 | 0.5621 | 27.27 |

观察：

- 30×16 下 `mosaic-bgonly` 的归一化 SSIM 最高（0.7057），但它是无文字颜色、无字形线稿的亮色块方案；在有线条的彩色 profile 中，`brailleopt-fgbg`（0.7037）与 `halfblock-fgbg`（0.6829）的综合表现最好，两者各有优势。
- `ascii-bgonly` / `braille-bgonly` 的 ΔE 较大，主要因为背景填充被提高鲜艳度；它们仍是不支持前景色场景的亮色终端选择。
- 暗色版本不在这张亮色纸面表里；暗色页面的视觉对比见 `overview-dark.png`。颜色深度损失见 §5.5。
- 亮色 `bgonly` 的默认文字色是终端提供的深色，因此其线稿可读性还取决于终端主题的默认前景色；本报告假设亮色终端默认前景为 `#1e1e1e`。

### 5.3 亮色终端、真彩色（59×30）

| profile | 能力 | SSIM-L | SSIM-E | ΔE76(fg) | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ascii-mono | mono | 0.7892 | 0.7755 | 24.64 | 0.7073 | 0.6668 | 24.20 |
| braille-mono | mono | 0.7065 | 0.6897 | 23.74 | 0.6577 | 0.6368 | 22.45 |
| ascii-fg | fg | 0.7899 | 0.7760 | 24.50 | 0.7090 | 0.6686 | 24.15 |
| braille-fg | fg | 0.7171 | 0.6947 | 22.47 | 0.6830 | 0.6541 | 21.49 |
| ascii-bgonly | bg | 0.7900 | 0.7530 | 28.63 | 0.7075 | 0.6509 | 28.23 |
| braille-bgonly | bg | 0.7271 | 0.6997 | 27.75 | 0.6858 | 0.6559 | 26.60 |
| mosaic-bgonly | bg | 0.8380 | 0.7688 | 25.51 | 0.7518 | 0.6463 | 25.36 |
| ascii-fgbg | fg/bg | 0.8035 | 0.7614 | 27.73 | 0.7190 | 0.6571 | 27.57 |
| braille-fgbg | fg/bg | 0.7837 | 0.7450 | 25.65 | 0.7311 | 0.6834 | 25.28 |
| brailleopt-fgbg | fg/bg | 0.8242 | 0.7469 | 24.92 | 0.7809 | 0.6799 | 24.69 |
| halfblock-fgbg | fg/bg | 0.8298 | 0.7388 | 24.78 | 0.7640 | 0.6259 | 24.63 |

观察：

- `brailleopt-fgbg` 的归一化 SSIM 最高（0.7809），`halfblock-fgbg` 次之（0.7640）；`halfblock-fgbg` 的 ΔE 略低（24.63 vs 24.69），观感更接近像素画。
- `mosaic-bgonly` 的归一化 SSIM（0.7518）仍高于线稿类 profile，但同样是无字形线稿的亮色块方案。
- 原生 SSIM 明显高于 30×16（例如 `ascii-mono` 从 0.7108 升到 0.7892），但其中一部分来自更大的画布；跨尺寸比较请看归一化列。

### 5.4 亮色终端、真彩色（79×40）

| profile | 能力 | SSIM-L | SSIM-E | ΔE76(fg) | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ascii-mono | mono | 0.8057 | 0.7838 | 24.55 | 0.7163 | 0.6595 | 23.98 |
| braille-mono | mono | 0.7201 | 0.7010 | 23.43 | 0.6639 | 0.6433 | 21.92 |
| ascii-fg | fg | 0.8063 | 0.7841 | 24.46 | 0.7170 | 0.6600 | 24.06 |
| braille-fg | fg | 0.7316 | 0.7069 | 22.10 | 0.6969 | 0.6665 | 21.16 |
| ascii-bgonly | bg | 0.8133 | 0.7643 | 28.17 | 0.7387 | 0.6612 | 27.59 |
| braille-bgonly | bg | 0.7397 | 0.7096 | 27.53 | 0.7065 | 0.6754 | 26.02 |
| mosaic-bgonly | bg | 0.8704 | 0.7914 | 24.33 | 0.7933 | 0.6876 | 24.16 |
| ascii-fgbg | fg/bg | 0.8357 | 0.7776 | 26.30 | 0.7549 | 0.6735 | 26.11 |
| braille-fgbg | fg/bg | 0.8267 | 0.7750 | 24.61 | 0.7744 | 0.7209 | 24.21 |
| brailleopt-fgbg | fg/bg | 0.8609 | 0.7820 | 24.02 | 0.8255 | 0.7409 | 23.77 |
| halfblock-fgbg | fg/bg | 0.8630 | 0.7711 | 23.90 | 0.8183 | 0.6849 | 23.73 |

观察：

- `brailleopt-fgbg` 的归一化 SSIM 最高（0.8255）、边缘 SSIM 也最高（0.7409）；`halfblock-fgbg` 的 ΔE 最低（23.73）而归一化 SSIM 为 0.8183；`mosaic-bgonly` 为 0.7933。
- 尺寸从 30×16 增大到 59×30、79×40 时，归一化指标整体提升但并非线性：例如 `brailleopt-fgbg` 的归一化 SSIM 为 0.7037 → 0.7809 → 0.8255，归一化 ΔE 为 26.86 → 24.69 → 23.77；`halfblock-fgbg` 为 0.6829 → 0.7640 → 0.8183，ΔE 27.27 → 24.63 → 23.73。纯线稿 `ascii-fg` 只从 0.6736 升到 0.7090、0.7170，说明仅增加分辨率不能补上背景/填充和子像素表示能力，这与历史方法调查的结论一致。
- 这些数字都来自亮色纸面、真彩色（`tc`）渲染；暗色版本请结合对应尺寸的 `overview-dark.png` 查看。

### 5.5 颜色深度损失（相对同 profile 的 tc 版本）

同一个 profile、同一个主题，把 16-bit / 8-bit / ANSI 16 色 / ANSI 8 色与 tc 比较，按各自尺寸的画布统计；数值越低越好。三个尺寸的趋势几乎一致。

#### 30×16

| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |
| --- | ---: | ---: | ---: |
| 16-bit（RGB565） | 1.07 | 1.46 | 0.9998 |
| 8-bit（256 色） | 7.50 | 11.04 | 0.9784 |
| ANSI 16 色（4-bit） | 18.93 | 26.28 | 0.9543 |
| ANSI 8 色（3-bit） | 21.13 | 28.57 | 0.9472 |

代表 profile 的逐深度 ΔE76：

| profile / theme | 16-bit | 8-bit | ANSI 16 色 | ANSI 8 色 |
| --- | ---: | ---: | ---: | ---: |
| brailleopt-fgbg / light | 1.37 | 9.53 | 23.92 | 26.01 |
| brailleopt-fgbg / dark | 1.35 | 10.62 | 25.24 | 27.03 |
| halfblock-fgbg / light | 1.41 | 9.07 | 24.37 | 26.21 |
| halfblock-fgbg / dark | 1.41 | 9.07 | 24.37 | 26.21 |
| braille-fg / light | 0.15 | 2.14 | 4.12 | 4.17 |
| braille-fg / dark | 0.17 | 0.67 | 5.08 | 7.26 |
| ascii-bgonly / light | 1.41 | 8.78 | 23.23 | 26.16 |

#### 59×30

| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |
| --- | ---: | ---: | ---: |
| 16-bit（RGB565） | 1.04 | 1.44 | 0.9998 |
| 8-bit（256 色） | 7.47 | 10.97 | 0.9757 |
| ANSI 16 色（4-bit） | 18.58 | 25.59 | 0.9526 |
| ANSI 8 色（3-bit） | 20.75 | 27.71 | 0.9452 |

代表 profile 的逐深度 ΔE76：

| profile / theme | 16-bit | 8-bit | ANSI 16 色 | ANSI 8 色 |
| --- | ---: | ---: | ---: | ---: |
| brailleopt-fgbg / light | 1.34 | 10.17 | 24.70 | 26.97 |
| brailleopt-fgbg / dark | 1.33 | 10.88 | 25.59 | 27.33 |
| halfblock-fgbg / light | 1.37 | 9.58 | 24.31 | 26.42 |
| halfblock-fgbg / dark | 1.37 | 9.58 | 24.31 | 26.42 |
| braille-fg / light | 0.14 | 2.02 | 3.85 | 3.96 |
| braille-fg / dark | 0.15 | 0.58 | 4.61 | 6.56 |
| ascii-bgonly / light | 1.41 | 8.81 | 23.49 | 26.35 |

#### 79×40

| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |
| --- | ---: | ---: | ---: |
| 16-bit（RGB565） | 1.03 | 1.42 | 0.9998 |
| 8-bit（256 色） | 7.48 | 11.30 | 0.9736 |
| ANSI 16 色（4-bit） | 18.49 | 25.52 | 0.9515 |
| ANSI 8 色（3-bit） | 20.64 | 27.82 | 0.9442 |

代表 profile 的逐深度 ΔE76：

| profile / theme | 16-bit | 8-bit | ANSI 16 色 | ANSI 8 色 |
| --- | ---: | ---: | ---: | ---: |
| brailleopt-fgbg / light | 1.35 | 10.32 | 24.75 | 27.12 |
| brailleopt-fgbg / dark | 1.34 | 10.90 | 25.52 | 27.30 |
| halfblock-fgbg / light | 1.37 | 9.82 | 24.48 | 26.67 |
| halfblock-fgbg / dark | 1.37 | 9.82 | 24.48 | 26.67 |
| braille-fg / light | 0.14 | 1.94 | 3.73 | 3.84 |
| braille-fg / dark | 0.14 | 0.57 | 4.39 | 6.22 |
| ascii-bgonly / light | 1.40 | 8.87 | 23.50 | 26.26 |

![30×16 颜色深度损失](../previews/30x16/depth-loss.png)

59×30 / 79×40 的对应图：[`previews/59x30/depth-loss.png`](../previews/59x30/depth-loss.png)、[`previews/79x40/depth-loss.png`](../previews/79x40/depth-loss.png)。

`16-bit` 的误差已接近量化下限；`8-bit` 的 ΔE 从旧 RGB 最近色的 9.87 降到 7.50（30×16），浅绿头发不再被拉成米白，同时保持无抖动、单色单格的输出。`16c` / `8c` 的误差主要来自固定 ANSI 调色板缺少粉彩色：这一档只能保留线条色相，填充色仍会趋近灰白或橄榄。需要更好颜色时应使用 `8-bit` 以上，或为终端自定义 16 色调色板后重新取色。

各转换方法目录的 README 给出了全部文件在各自支持的明暗主题与颜色深度下的单独预览；这里只列出代表 profile 的对照。

### 5.6 无前景色场景

![30×16 无前景色版本（亮色页面）](../previews/30x16/no-fg.png)

![30×16 无前景色版本（暗色页面）](../previews/30x16/no-fg-dark.png)

59×30 / 79×40 的对应图：[`previews/59x30/no-fg.png`](../previews/59x30/no-fg.png)、[`previews/59x30/no-fg-dark.png`](../previews/59x30/no-fg-dark.png)、[`previews/79x40/no-fg.png`](../previews/79x40/no-fg.png)、[`previews/79x40/no-fg-dark.png`](../previews/79x40/no-fg-dark.png)。

- 亮色终端：`*-bgonly-light-tc` 保留亮背景色块，使用终端默认深色文字绘制线稿（不输出前景 SGR）。
- 暗色终端：没有 `bgonly-dark` 线稿版；使用 `mosaic-bgonly-dark-tc`，它只输出亮背景色块，不画字符，因此既不依赖前景色，也没有“浅色文字压在亮块上”的对比度问题。
- 如果只支持背景色但不支持前景色，且需要线稿，可以使用 `fgbg` 版本——但那要求终端支持前景色；否则只能使用 mosaic 的纯色块。
- 三个尺寸的无前景色策略相同；对应图片在各尺寸的 `previews/<size>/no-fg*.png`。

### 5.7 总览图

**30×16 · 亮色终端（`tc`）**

![30×16 亮色总览](../previews/30x16/overview-light.png)

**30×16 · 暗色终端（`tc`）**

![30×16 暗色总览](../previews/30x16/overview-dark.png)

**59×30 · 暗色终端（`tc`）**

![59×30 暗色总览](../previews/59x30/overview-dark.png)

**79×40 · 暗色终端（`tc`）**

![79×40 暗色总览](../previews/79x40/overview-dark.png)

59×30 / 79×40 的亮色总览见 [`previews/59x30/overview-light.png`](../previews/59x30/overview-light.png)、[`previews/79x40/overview-light.png`](../previews/79x40/overview-light.png)。暗色 target 图见各尺寸的 `bright-target.png`。

## 6. 文件、计数与使用

### 6.1 数量

每个尺寸 85 个文件 = 82 个 capability 变体 + 3 个 `legacy-lineart`；三个尺寸共 255 个。

| 尺寸 | capability 变体 | legacy-lineart | 文件合计 | `data/<size>/manifest.json` |
| --- | ---: | ---: | ---: | --- |
| 30×16 | 82 | 3 | 85 | 82 个；3 个 classic 不在 manifest 中 |
| 59×30 | 82 | 3 | 85 | 85 个（含 legacy-lineart） |
| 79×40 | 82 | 3 | 85 | 85 个（含 legacy-lineart） |
| 合计 | 246 | 9 | 255 | 252 个 |

82 个 capability 变体的构成（每个尺寸相同）：

- `ascii-mono` / `braille-mono`：2 个（无主题、无深度）
- `{ascii,braille}-fg`：2 个 profile × 2 个主题 × 5 个深度 = 20 个
- `{ascii,braille}-bgonly`：2 个 profile × 1 个主题（light）× 5 个深度 = 10 个
- `mosaic-bgonly`：2 个主题 × 5 个深度 = 10 个
- `{ascii,braille}-fgbg`：2 个 profile × 2 个主题 × 5 个深度 = 20 个
- `brailleopt-fgbg`：2 个主题 × 5 个深度 = 10 个
- `halfblock-fgbg`：2 个主题 × 5 个深度 = 10 个

合计：2 + 20 + 10 + 10 + 20 + 10 + 10 = 82 个。

`legacy-lineart` 每个尺寸 3 个：`light/portrait-color.cow`（tc）、`dark/portrait-dark-color.cow`（tc）、`mono/portrait-mono.cow`（mono）。30×16 的这 3 个文件由 `tools/classic/fit_ascii.py` 独立生成并校验；59×30 / 79×40 的 3 个文件由 `tools/compact/generate_compact.py` 生成并写入各自 manifest。

### 6.2 文件模式

文件位于 `cowfiles/<size>/<theme>/<profile>/`。生成矩阵时 `{theme}` = `light` / `dark`，`{depth}` = `tc` / `16` / `8` / `16c` / `8c`：

| 形状 | 文件模式 |
| --- | --- |
| ASCII mono | `mono/ascii-mono/mutsumi-ascii-mono.cow` |
| Braille mono | `mono/braille-mono/mutsumi-braille-mono.cow` |
| ASCII fg | `mutsumi-ascii-fg-{theme}-{depth}.cow` |
| Braille fg | `mutsumi-braille-fg-{theme}-{depth}.cow` |
| ASCII bgonly（默认 fg，仅 light） | `mutsumi-ascii-bgonly-light-{depth}.cow` |
| Braille bgonly（默认 fg，仅 light） | `mutsumi-braille-bgonly-light-{depth}.cow` |
| 无文字颜色 mosaic（亮块） | `mutsumi-mosaic-bgonly-{theme}-{depth}.cow` |
| ASCII fg+bg | `mutsumi-ascii-fgbg-{theme}-{depth}.cow` |
| Braille fg+bg | `mutsumi-braille-fgbg-{theme}-{depth}.cow` |
| 最优双色 Braille fg+bg | `mutsumi-brailleopt-fgbg-{theme}-{depth}.cow` |
| 半块 fg+bg（像素画） | `mutsumi-halfblock-fgbg-{theme}-{depth}.cow` |

`mono` 没有 `{theme}` 和 `{depth}`；`bgonly` 只有 `light`；其余都有 `{theme}` 和 `{depth}`。`legacy-lineart` 使用 `portrait-*.cow` 命名。

### 6.3 在终端中使用

```bash
# 30×16 默认推荐
cowsay -f "$PWD/cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"
cowthink -f "$PWD/cowfiles/30x16/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.cow" "Hello"

# 同一文件名换尺寸
cowsay -f "$PWD/cowfiles/59x30/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"
cowsay -f "$PWD/cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"

# 79×40 + 较长消息：用 -W 控制气泡宽度
cowsay -W 70 -f "$PWD/cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "a longer message"

# 经典线画
cowsay -f "$PWD/cowfiles/79x40/dark/legacy-lineart/portrait-dark-color.cow" "大尺寸经典线画"
```

`cowsay -f` 请使用绝对路径，或先把文件复制到 cowsay 的 cow 目录；相对路径会因 Perl `do` 的 `@INC` 规则失败。

## 7. 校验与命令

依赖 Python 3 + NumPy + Pillow + scikit-image + SciPy，见仓库根目录 [`requirements.txt`](../requirements.txt)。

### 7.1 生成、校验与基准

```bash
# 默认生成三个尺寸：每尺寸 82 个 capability 变体，以及 59×30 / 79×40 各 3 个
# legacy-lineart（30×16 的 3 个 classic 由 tools/classic 单独生成）；
# 同时写出逐文件预览、总览/无前景色/深度损失图和 data/<size>/manifest.json
python tools/compact/generate_compact.py

# 只生成指定尺寸 / 深度；--no-sheets 跳过总览等拼图
python tools/compact/generate_compact.py --sizes 59x30,79x40
python tools/compact/generate_compact.py --sizes 30x16 --depths tc,16,8
python tools/compact/generate_compact.py --no-sheets

# 真实 cowsay/cowthink 与能力断言（--sizes 可选，默认全部）
python tools/compact/verify_compact.py
python tools/compact/verify_compact.py --sizes 79x40

# 各尺寸指标与颜色深度损失
python tools/compact/benchmark_compact.py
python tools/compact/benchmark_compact.py --sizes 30x16
```

当前 `verify_compact.py` 的结果：

```text
All 82 30x16 cowfiles pass cowsay + cowthink and the capability assertions.
All 85 59x30 cowfiles pass cowsay + cowthink and the capability assertions.
All 85 79x40 cowfiles pass cowsay + cowthink and the capability assertions.
All 252 cowfiles pass cowsay + cowthink and the capability assertions.
```

30×16 的 3 个 classic 文件由 `tools/classic/verify.py` 单独校验；亮色和 `--dark` 都通过（几何和 ANSI 存在性）：

```bash
python tools/classic/verify.py
python tools/classic/verify.py --dark
```

`verify_compact.py` 除几何外还检查：

- mono 文件无 ESC；
- `fg` 文件不出现 background SGR；
- `bgonly` 文件不出现 foreground SGR；
- `tc` 与 `16` 使用 `38;2` / `48;2`（`16` 的 R/B 只能落在 5-bit 的 32 级、G 只能落在 6-bit 的 64 级）；`8` 使用 `38;5` / `48;5` 且索引限制在 16–255；`16c` 使用标准 30–97；`8c` 只使用 30–37 / 40–47；
- ASCII profile 的字符画全部是 7-bit ASCII。
- 三个尺寸的 capability 集合（profile / theme / depth）完全一致；磁盘上的 cowfile 与 manifest 一一对应（30×16 的 3 个 classic 文件除外）。

### 7.2 经典 30×16 场景的命令

```bash
# 30×16 经典线画：亮色 / 暗色配色
python tools/classic/fit_ascii.py --lineart
python tools/classic/fit_ascii.py --lineart --dark

# 字体 / 方向表 / 对比度自检
python tools/classic/fit_ascii.py --check

# 经典版预览与校验
python tools/classic/preview.py
python tools/classic/preview.py --dark
python tools/classic/verify.py
python tools/classic/verify.py --dark
```

59×30 / 79×40 的 `legacy-lineart` 不需要单独运行 classic 脚本，由 `tools/compact/generate_compact.py` 用同一骨架/PCA 算法生成。

### 7.3 历史方法调查

```bash
python tools/large/benchmark.py   # → data/large/metrics.md / metrics.json（历史方法调查）
```

`tools/large/generate.py` 和 `tools/large/verify_variants.py` 已随旧实验移除；`data/large/manifest.json` 已删除。历史对比图保留在 `previews/compare/`（3 张），历史报告见 [`large-sizes-report.md`](large-sizes-report.md)。

## 8. 局限

- **鲜艳度是主动的艺术增强**：`VIVID_FACTOR=3.5` 会拉高相对源图的 ΔE；要更接近源图粉彩色，把 `VIVID_FACTOR` 调回 `1.0` 后重新生成。`legacy-lineart` 不做该增强。
- **暗色无前景色线稿不可得**：亮背景块 + 默认浅色文字在暗色终端上无法同时保证对比度；本矩阵用 `mosaic-bgonly-dark` 作为无前景色的暗色版本，牺牲线稿保留亮色块。
- **ANSI 16 / 8 色**：固定调色板只有 16 / 8 个槽位，且 0–15 号可被终端主题重定义；颜色保真度受限，属于老终端兜底档。要鲜艳和细节请用 8-bit（256 色）或 16-bit / tc。
- **8-bit 调色板的粉彩限制**：xterm 256 色是 6×6×6 立方 + 灰度，缺少连续的粉彩绿；`-8` 用 CIELAB 最近色加少量色度保持项，能保住头发/肤色的色相，但不可能逐格等于真彩色。
- **16-bit 仍要求 truecolor SGR**：终端没有独立的 16-bit 颜色能力档；`-16` 只是把 24-bit SGR 的数值量化到 RGB565。
- **Unicode 支持**：Braille / 半块需要字库覆盖；Ghostty 内部 sprite 已验证，无 Unicode 时用 `ascii-*`。
- **混合颜色深度**：矩阵中 fg/bg 使用同一深度；例如前景 24-bit、背景仅 8-bit 的组合未生成。
- **尺寸取舍**：30×16 保留原裁剪，仍有约 4.5% 的横向比例压缩；59×30 约宽 0.2%，79×40 约宽 0.6%，后两者基本匹配源图比例。更大的字符画需要更多终端行，79×40 的 79 列在 80 列终端中已没有左右边距；小终端仍应使用 30×16，长消息配合 `-W`。
- **半块 / mosaic 的明暗差异**：`halfblock-fgbg` 和 `mosaic-bgonly` 的 light / dark 文件在字符画与颜色内容上相同，只有主题标记不同；暗色终端下由 cutout 和终端页面承担明暗差异。若需要按暗色 target 重新取色的半块/色块版本，目前没有生成。
- **单色**：`ascii-mono` 的归一化指标通常更好，`braille-mono` 点阵更细；两者都不含 ANSI 颜色，mono 不区分主题。
- **预览与终端差异**：预览由 Pillow + MesloLGS 渲染，不是终端截图；Ghostty 的内部 sprite 点形可能略有差异，终端字体/主题也会影响 `bgonly` 的实际可读性。

## 9. 文件清单

```text
cowsay-Mutsumi/
├── cowfiles/
│   ├── 30x16/
│   │   ├── light/<profile>/*.cow          # 含 bgonly、fg、fgbg、brailleopt、halfblock、mosaic 和 legacy-lineart
│   │   ├── dark/<profile>/*.cow           # 不含 bgonly 线稿
│   │   └── mono/{ascii-mono,braille-mono,legacy-lineart}/*.cow
│   ├── 59x30/...                          # 与 30x16 同样的矩阵 + 3 个 legacy-lineart
│   └── 79x40/...                          # 与 30x16 同样的矩阵 + 3 个 legacy-lineart
├── previews/
│   ├── 30x16/                             # 逐文件 PNG + overview-{light,dark}.png、no-fg*.png、depth-loss.png、bright-target.png
│   ├── 59x30/                             # 同上
│   ├── 79x40/                             # 同上
│   └── compare/                           # 3 张历史方法调查对比图（能力矩阵统一前）
├── data/
│   ├── 30x16/{manifest.json,metrics.md,metrics.json}
│   ├── 59x30/{manifest.json,metrics.md,metrics.json}
│   ├── 79x40/{manifest.json,metrics.md,metrics.json}
│   ├── classic/{portrait.txt,colors.json,colors-dark.json}
│   └── large/{metrics.md,metrics.json}    # 历史方法调查指标；manifest 已删除
├── tools/
│   ├── compact/{compactlib.py,generate_compact.py,choose.py,verify_compact.py,benchmark_compact.py}
│   ├── classic/{fit_ascii.py,preview.py,verify.py}
│   ├── large/benchmark.py                 # 历史方法调查基准
│   ├── textart.py                         # 核心字符画算法
│   ├── metrics.py                         # 两个 benchmark 共用的指标函数
│   └── build_readmes.py                   # 生成 cowfiles/ 下的分类 README
├── docs/
│   ├── capability-matrix-report.md        # 本文件（当前）
│   ├── large-sizes-report.md              # 历史方法调查
│   └── README.md
├── assets/                                # 参考插画（第三方版权）
├── requirements.txt
└── README.md
```

## 10. 相关入口

- [`README.md`](../README.md)：项目总览、推荐、颜色深度和快速开始。
- [`cowfiles/`](../cowfiles/README.md)：按尺寸 / 主题 / 方法分类的 cowfile 与各目录 README。
- [`previews/`](../previews/README.md)：逐文件预览、各尺寸总览图和 `compare/` 历史对比图。
- [`data/`](../data/README.md)：各尺寸 manifest、metrics 和 classic 中间产物。
- [`tools/`](../tools/README.md)：生成器、选择器、校验器、基准和 README 生成脚本。
- [`large-sizes-report.md`](large-sizes-report.md)：能力矩阵统一前的历史方法调查。
