# cowsay-Mutsumi：30×16 兼容变体矩阵（当前版本）

本报告只研究 **30×16**（30 列 × 16 行）的小范围版本，并提供按终端能力分层的 cowfile。上一轮 59×30 / 79×40 实验保留在 [`large-sizes-report.md`](large-sizes-report.md)，不是当前推荐。

当前 82 个 30×16 cowfile 按主题和转换方法分类位于 `cowfiles/30x16/`，已通过真实 `cowsay` / `cowthink` 和能力断言校验。完整元数据见 [`data/30x16/manifest.json`](../data/30x16/manifest.json)，指标见 [`data/30x16/metrics.md`](../data/30x16/metrics.md) / [`metrics.json`](../data/30x16/metrics.json)。每个转换方法目录下的 README 按主题和颜色深度展示对应的 PNG 预览。

## 1. 当前设计要点

- **亮色变体**：保留原始构图和源图的亮色填充，并对所有彩色 profile 做统一的 **鲜艳度提升**：Lab 色度 a/b ×3.5（`VIVID_FACTOR`）。这样头发是明显的浅绿、眼睛偏暖橙、领结偏蓝，不再是一张低饱和粉彩图。
- **暗色变体**：背景色块**使用亮色**（源图填充 + 鲜艳度提升），而不是压暗成暗色块；页面外部由终端背景透出。
  - 背景亮块上的线条使用**深色墨线**，通过对比度约束保证可读；
  - 落在透明深色页面上的线条使用**浅色墨线**，与 `#1e1e1e` 保持对比；
  - Braille 最优版 / 半块 / mosaic 直接在“亮色内部 + 深色页面”的 target 上重新取色，不是把亮色版直接叠加。
- **背景色块不使用暗色**：之前尝试过把深色填充压到 L*≈32–45，用户指出应当使用亮色，现已改为亮色填充。暗色只来自终端页面和透明 cutout。
- **无前景色（bgonly）**：亮色终端使用亮色背景块 + 默认深色文字（线稿）；暗色终端上“亮色背景块 + 默认浅色文字”无法同时保证可读，因此暗色 no-fg 的需求由 **`mosaic-bgonly-*-dark`**（纯亮背景色块、不画字符）承担，`bgonly` 本身只生成 light 版本。
- **颜色深度**：后缀表示**位深**，不是 ANSI 调色板的颜色数。`tc`（24-bit）、`16`（16-bit RGB565）、`8`（8-bit，256 色）；固定 ANSI 调色板兜底档显式命名为 `16c`（4-bit，16 色）和 `8c`（3-bit，8 色）。所有档位都只取最接近的颜色，不做空间混色或抖动。旧的 `256` 等价于 `8`。
- **当前矩阵只生成 30×16**：59×30 / 79×40 的旧实验仍保留在 `cowfiles/` 下作为对照，不属于本次矩阵；本报告只讨论 30×16。

## 2. 能力矩阵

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
| 亮/暗主题 | 带 `-light` / `-dark` 的文件 | mono 没有主题；`fg`/`fgbg`/`brailleopt`/`mosaic`/`halfblock` 都有 light/dark；`bgonly` 只有 light |

选择器：

```bash
python tools/compact/choose.py --unicode --theme dark --fg tc --bg tc
# → cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow

python tools/compact/choose.py --unicode --fg 8 --bg none
# 前景色 only，8-bit（256 色）

python tools/compact/choose.py --fg none --bg 8 --no-default-fg
# 亮背景无文字；暗色终端会自动走 mosaic

python tools/compact/choose.py --fg none --bg none --ascii
# ascii-mono
```

## 3. 颜色与主题

### 3.1 鲜艳度

`compactlib.vivid_color()` 对每个颜色做 Lab 色度放大：

```text
L* 不变，a/b × 3.5，再转回 sRGB 并 clamp
```

- 同时对前景与背景应用；
- 保持色相与明度关系；
- 头发、皮肤、眼睛、领结都比源图的粉彩色更鲜明；
- `VIVID_FACTOR` 在 `tools/compact/compactlib.py` 顶部，可按需调整（例如改回 1.0 恢复粉彩）；
- 代价是对源图的色差指标 ΔE 会变大（见 §4），这是为了满足“颜色需要鲜艳”而有意做的色彩增强。

### 3.2 暗色模式

暗色版本不是把亮色版原样贴在暗背景上，也不是把背景块压暗：背景块保持亮色，但前景线色按所在背景重新选择（亮块上用深色墨线，透明暗页面上用浅色墨线）。

- 页面外部：透明，由终端深色背景承担（`#1e1e1e` 假设）；
- 角色内部填充：**亮色**（源图填充 + 鲜艳度提升），形成清晰的亮色背景块；
- 背景块上的 foreground：使用**深色墨线**（从源图墨迹取色并保色相），必要时压暗到与背景至少 4.5:1；
- 透明页面上的 foreground：使用**浅色墨线**（Lab L*≈90，色相来自原墨迹），保证与 `#1e1e1e` 至少 4.5:1；
- 眼部高光等被轮廓包围的近白区域保持亮色；
- 暗色 `brailleopt`：在“亮内部 + 暗页面”的 target 上重新优化 256 种点阵/双色；
- 暗色 `halfblock`：在亮内部 + 暗页面 target 上重新取像素；
- 暗色 `mosaic`：在亮内部上重新取每格中位色；
- 暗色 `fg-only`：只有浅色墨线，无背景块；
- 暗色 `bgonly`：不生成线稿版（默认浅色文字与亮背景块冲突）；使用 `mosaic-bgonly-dark`。

当前亮色终端背景假设：#fff，默认前景色 #1e1e1e。
暗色终端背景假设：#1e1e1e，默认前景色 #e6e6e6。用户实际 Ghostty 主题为 #0f131c / #dfe2ef，按 #1e1e1e 计算更保守。

### 3.3 对比度

- 暗色 `fgbg`：亮背景块上的深色线条经 `ensure_dark_contrast` 约束到至少 4.5:1；透明暗页面上的浅色线条与 `#1e1e1e` 至少 4.5:1。
- 暗色 `fg-only`：浅色线条与 `#1e1e1e` 至少 4.5:1。
- 暗色 `bgonly` 不生成；亮色 `bgonly` 使用终端默认深色文字 + 亮背景，按默认前景色适配。
- 暗色 `mosaic` / `halfblock` 不绘制依赖默认文字颜色的 glyph，因此不存在“默认文字 vs 亮背景块”的冲突。
- 亮度对比和鲜艳度是两回事：鲜艳度只增加色度，不改变 L*，所以不会破坏上述亮度对比（实际取色后再做对比度约束）。

### 3.4 颜色深度与最近色匹配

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

## 4. 指标

### 4.1 亮色终端、真彩色（30×16）

指标定义与上一份报告一致：SSIM-L（灰度）、SSIM-E（Sobel 边缘）、前景 CIE76 平均色差；归一化版是缩到 512 px 宽后再算。由于现在色彩被有意增强，ΔE 相对源图会比之前更大，这是“鲜艳”带来的取舍。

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

![30x16 亮色总览](../previews/30x16/overview-light.png)

![30x16 暗色总览](../previews/30x16/overview-dark.png)

观察：

- `brailleopt-fgbg` / `halfblock-fgbg` 仍有最好的整体结构/色彩覆盖；两者在 30×16 下各有优势。
- `ascii-bgonly`/`braille-bgonly` 的 ΔE 变大主要是因为背景填充被提高鲜艳度；它们仍是不支持前景色场景的亮色终端选择。
- 暗色版本不在这张亮色纸表里；暗色页面的视觉对比见 overview-dark.png。颜色深度损失见下一节。
- 亮色 `bgonly` 的默认文字色是终端提供的深色，因此其线稿可读性还取决于终端主题的默认前景色；本报告假设亮色终端默认前景为 #1e1e1e。

### 4.2 颜色深度损失（相对同 profile 的 tc 版本）

同一个 profile、同一个主题，把 16-bit / 8-bit / ANSI 16 色 / ANSI 8 色与 tc 比较，按 720×768 画布统计。

| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |
| --- | ---: | ---: | ---: |
| 16-bit（RGB565） | 1.07 | 1.46 | 0.9998 |
| 8-bit（256 色） | 7.50 | 11.04 | 0.9784 |
| ANSI 16 色（4-bit） | 18.93 | 26.28 | 0.9543 |
| ANSI 8 色（3-bit） | 21.13 | 28.57 | 0.9472 |

代表 profile：

| profile / theme | 16-bit | 8-bit | ANSI 16 色 | ANSI 8 色 |
| --- | ---: | ---: | ---: | ---: |
| brailleopt-fgbg / light | 1.37 | 9.53 | 23.92 | 26.01 |
| brailleopt-fgbg / dark | 1.35 | 10.62 | 25.24 | 27.03 |
| halfblock-fgbg / light | 1.41 | 9.07 | 24.37 | 26.21 |
| halfblock-fgbg / dark | 1.41 | 9.07 | 24.37 | 26.21 |
| braille-fg / light | 0.15 | 2.14 | 4.12 | 4.17 |
| braille-fg / dark | 0.17 | 0.67 | 5.08 | 7.26 |
| ascii-bgonly / light | 1.41 | 8.78 | 23.23 | 26.16 |

![颜色深度损失](../previews/30x16/depth-loss.png)

`16-bit` 的误差已接近量化下限；`8-bit` 的 ΔE 从旧 RGB 最近色的 9.87 降到 7.50，浅绿头发
不再被拉成米白，同时保持无抖动、单色单格的输出。`16c` / `8c` 的误差主要来自固定 ANSI
调色板缺少粉彩色：这一档只能保留线条色相，填充色仍会趋近灰白或橄榄。需要更好颜色时
应使用 `8-bit` 以上，或为终端自定义 16 色调色板后重新取色。

各转换方法目录的 README 给出了全部 82 个文件在各自支持的明暗主题与颜色深度下的单独预览；这里只列出代表 profile 的对照。

### 4.3 无前景色场景

![无前景色版本](../previews/30x16/no-fg.png)

![无前景色版本（暗色页面）](../previews/30x16/no-fg-dark.png)

- 亮色终端：`*-bgonly-light-tc` 保留亮背景色块，使用终端默认深色文字绘制线稿（不输出前景 SGR）。
- 暗色终端：没有 `bgonly-dark` 线稿版；使用 `mosaic-bgonly-dark-tc`，它只输出亮背景色块，不画字符，因此既不依赖前景色，也没有“浅色文字压在亮块上”的对比度问题。
- 如果只支持背景色但不支持前景色，且需要线稿，可以使用 `fgbg` 版本——但那要求终端支持前景色；否则只能使用 mosaic 的纯色块。

## 5. 文件与使用

82 个文件（30×16）按 `cowfiles/30x16/<theme>/<profile>/` 分类：

- `mutsumi-ascii-mono.cow`
- `mutsumi-braille-mono.cow`
- `mutsumi-{ascii,braille}-fg-{light,dark}-{tc,16,8,16c,8c}.cow`（20 个）
- `mutsumi-{ascii,braille}-bgonly-light-{tc,16,8,16c,8c}.cow`（10 个，仅 light）
- `mutsumi-mosaic-bgonly-{light,dark}-{tc,16,8,16c,8c}.cow`（10 个）
- `mutsumi-{ascii,braille}-fgbg-{light,dark}-{tc,16,8,16c,8c}.cow`（20 个）
- `mutsumi-brailleopt-fgbg-{light,dark}-{tc,16,8,16c,8c}.cow`（10 个）
- `mutsumi-halfblock-fgbg-{light,dark}-{tc,16,8,16c,8c}.cow`（10 个）

合计：2（mono）+ 20（fg）+ 10（bgonly）+ 10（mosaic）+ 20（ascii/braille fgbg）+ 10（brailleopt）+ 10（halfblock）= 82 个。

```bash
cowsay -f "$PWD/cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"
cowthink -f "$PWD/cowfiles/30x16/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.cow" "Hello"
```

`cowsay -f` 请使用绝对路径，或先把文件复制到 cowsay 的 cow 目录；相对路径会因 Perl `do` 的 `@INC` 规则失败。

## 6. 校验

```bash
python tools/compact/verify_compact.py
python tools/compact/benchmark_compact.py
python tools/compact/generate_compact.py --depths tc,16,8
```

当前校验结果：

```text
All 82 compact cowfiles pass cowsay + cowthink and the capability assertions.
```

`verify_compact.py` 除几何外还检查：

- mono 文件无 ESC；
- `fg` 文件不出现 background SGR；
- `bgonly` 文件不出现 foreground SGR；
- `tc` 与 `16` 使用 `38;2`/`48;2`（`16` 的 R/B 只能落在 5-bit 的 32 级、G 只能落在 6-bit 的 64 级）；
  `8` 使用 `38;5`/`48;5` 且索引限制在 16–255；`16c` 使用标准 30-97；`8c` 只使用 30-37/40-47；
- ASCII profile 的字符画全部是 ASCII。

## 7. 局限

- **鲜艳度是主动的艺术增强**：`VIVID_FACTOR=3.5` 会拉高相对源图的 ΔE；要更接近源图粉彩色，把 `VIVID_FACTOR` 调回 1.0 后重新生成。
- **暗色无前景色线稿不可得**：亮背景块 + 默认浅色文字在暗色终端上无法同时保证对比度；本矩阵用 `mosaic-bgonly-dark` 作为无前景色的暗色版本，牺牲线稿保留亮色块。
- **ANSI 16 / 8 色**：固定调色板只有 16 / 8 个槽位，且 0–15 号可被终端主题重定义；颜色保真度受限，属于老终端兜底档。要鲜艳和细节请用 8-bit（256 色）或 16-bit / tc。
- **8-bit 调色板的粉彩限制**：xterm 256 色是 6×6×6 立方 + 灰度，缺少连续的粉彩绿；`-8` 用 CIELAB 最近色加少量色度保持项，能保住头发/肤色的色相，但不可能逐格等于真彩色。
- **16-bit 仍要求 truecolor SGR**：终端没有独立的 16-bit 颜色能力档；`-16` 只是把 24-bit SGR 的数值量化到 RGB565。
- **Unicode 支持**：Braille/半块需要字库覆盖；Ghostty 内部 sprite 已验证，无 Unicode 时用 `ascii-*`。
- **混合颜色深度**：矩阵中 fg/bg 使用同一深度；例如前景 24-bit、背景仅 8-bit 的组合未生成。
- **仅 30×16**：保留原裁剪，因此仍有约 4.5% 的横向比例压缩；59×30 / 79×40 的旧实验见 [`large-sizes-report.md`](large-sizes-report.md)，不属于本次范围。
- **单色**：`ascii-mono` 指标更好，`braille-mono` 点阵更细；两者都不含 ANSI 颜色。

## 8. 文件清单

```text
cowsay-Mutsumi/
├── cowfiles/30x16/<theme>/<profile>/*.cow   # 82 个 30x16 cowfile
├── cowfiles/30x16/<theme>/legacy-lineart/   # 根目录经典线画（3 个）
├── previews/30x16/                          # 每个 cowfile 的预览 + 总览图
├── data/30x16/manifest.json                 # 元数据 + expected_art
├── data/30x16/metrics.md / metrics.json     # 指标
├── tools/compact/compactlib.py              # 30x16 profile、鲜艳度、亮色背景/暗色描边适配
├── tools/compact/choose.py                  # 按能力参数选文件
├── tools/compact/generate_compact.py        # 生成 82 个 cow + 预览
├── tools/compact/verify_compact.py          # cowsay/cowthink + 能力断言
├── tools/compact/benchmark_compact.py       # 指标 / 颜色深度损失
└── docs/30x16-report.md                     # 本文件
```

生成矩阵（`{theme}` = `light` / `dark`，`{depth}` = `tc` / `16` / `8` / `16c` / `8c`；文件位于 `cowfiles/30x16/{theme}/{profile}/`）：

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

`mono` 没有 `{theme}` 和 `{depth}`；`bgonly` 只有 `light`；其余都有 `{theme}` 和 `{depth}`。
