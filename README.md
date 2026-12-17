# cowsay-Mutsumi

**若叶睦（《BanG Dream!》MyGO!!!!!）的终端肖像，提供 30×16 / 59×30 / 79×40 三种分辨率。**
把一张插画拟合为 `cowsay` / `cowthink` 可用的 `.cow` 文件：三种尺寸共享同一套字符画方法和能力矩阵，再按终端能力导出不同字符集、颜色深度和明暗配色。

仓库当前包含 **255 个 cowfile**：30×16、59×30、79×40 各 85 个，即每个尺寸 **82 个 capability-matrix 变体 + 3 个 `legacy-lineart` 经典线画**。所有 cowfile 都按 **尺寸 → 终端主题 → 转换方法** 分类，每个类别目录都有自己的 README。

| 尺寸 | 暗色终端 · 推荐 tc | 亮色终端 · 推荐 tc |
| --- | --- | --- |
| 30×16 | ![30×16 暗色终端推荐效果](previews/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.png) | ![30×16 亮色终端推荐效果](previews/30x16/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.png) |
| 59×30 | ![59×30 暗色终端推荐效果](previews/59x30/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.png) | ![59×30 亮色终端推荐效果](previews/59x30/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.png) |
| 79×40 | ![79×40 暗色终端推荐效果](previews/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.png) | ![79×40 亮色终端推荐效果](previews/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.png) |

> 上表是 `brailleopt-fgbg` profile 在暗色 / 亮色终端上的真彩色效果；参考插画见 [`assets/Mutsumi_with_textbox.jpeg`](assets/Mutsumi_with_textbox.jpeg) 与 [`assets/Mutsumi.jpg`](assets/Mutsumi.jpg)。预览只渲染角色主体，**不包含** cowsay 自动生成的气泡和文字；实际输出行数会比字符画本身更高。

## 快速开始

```bash
# 暗色终端，支持 Unicode 与 24-bit 真彩色：推荐（30×16）
cowsay -f "$PWD/cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"

# 亮色终端
cowsay -f "$PWD/cowfiles/30x16/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.cow" "Hello"

# 更大的尺寸：同一个文件名，只改尺寸目录
cowsay -f "$PWD/cowfiles/59x30/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"
cowsay -f "$PWD/cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"

# cowthink 同样可用
cowthink -f "$PWD/cowfiles/79x40/light/brailleopt-fgbg/mutsumi-brailleopt-fgbg-light-tc.cow" "Hmm..."
```

`cowsay -f` 建议使用绝对路径，或先把 `.cow` 复制到 `cowsay -l` 显示的 cow 目录；相对路径会因 Perl `do` 的 `@INC` 规则失败。

按终端能力和需要的尺寸选择文件：

```bash
python tools/compact/choose.py --unicode --theme dark --fg tc --bg tc
# → .../cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow

python tools/compact/choose.py --size 79x40 --unicode --theme dark --fg tc --bg tc
# → .../cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow

python tools/compact/choose.py --size 59x30 --unicode --fg 8 --bg none
# 仅前景色，8-bit（256 色）

python tools/compact/choose.py --fg none --bg 8 --no-default-fg
# 不能依赖默认前景色：返回纯背景色块版本

python tools/compact/choose.py --fg none --bg none --ascii
# 无颜色、无 ANSI、无 Unicode
```

## 目录导航

| 目录 | 内容 |
| --- | --- |
| [`cowfiles/`](cowfiles/README.md) | **所有 cowfile**，按尺寸 / 主题 / 方法分类；每个类别都有 README |
| [`cowfiles/30x16/`](cowfiles/30x16/README.md) | 30×16 完整矩阵：82 个 capability 变体 + 3 个经典线画（小终端默认） |
| [`cowfiles/59x30/`](cowfiles/59x30/README.md) | 59×30 完整矩阵：82 个 capability 变体 + 3 个 `legacy-lineart` |
| [`cowfiles/79x40/`](cowfiles/79x40/README.md) | 79×40 完整矩阵：82 个 capability 变体 + 3 个 `legacy-lineart` |
| [`previews/`](previews/README.md) | 与 `cowfiles/` 对应的 PNG 预览、各尺寸总览图；`compare/` 保留早期方法调查对照图 |
| [`data/`](data/README.md) | 各尺寸 manifest、metrics，以及 classic 中间产物和历史方法调查指标 |
| [`tools/`](tools/README.md) | 生成器、选择器、校验器、基准与 README 生成脚本 |
| [`docs/`](docs/README.md) | 能力矩阵报告与 59×30 / 79×40 方法调查历史 |
| [`assets/`](assets/README.md) | 参考插画（第三方版权，见许可） |

分类规则：

```text
cowfiles/<size>/<theme>/<method>/<cowfile>
```

- **size**：`30x16`（小终端默认）、`59x30`、`79x40`；三种尺寸共享同一套能力矩阵。
- **theme**：`light`（亮色终端）、`dark`（暗色终端）、`mono`（无 ANSI 的单色文件，亮暗通用）。
- **method**：转换方式与颜色通道的组合，如 `brailleopt-fgbg`、`halfblock-fgbg`、`ascii-fg`、`mosaic-bgonly`、`legacy-lineart`。
- **深度**：写在文件名里，位深档为 `tc`（24-bit）/ `16`（16-bit）/ `8`（8-bit），
  ANSI 调色板档为 `16c`（16 色）/ `8c`（8 色）；单色文件没有深度后缀。

## 终端能力选择

把下表路径中的 `<size>` 换成 `30x16`、`59x30` 或 `79x40`；也可以直接调用 `tools/compact/choose.py --size <size>`。

| 场景 | 目录 / 文件模式 | 说明 |
| --- | --- | --- |
| 暗色终端，Unicode，24-bit | `cowfiles/<size>/dark/brailleopt-fgbg/` | 推荐首选；亮色终端用 `light` 版本 |
| 亮色终端，Unicode，24-bit | `cowfiles/<size>/light/brailleopt-fgbg/` | 背景色块使用亮色，深色墨线 |
| 不支持背景色块 | `cowfiles/<size>/{light,dark}/braille-fg/`、`ascii-fg/` | 不输出任何 `48` 背景 SGR |
| 不支持文字颜色，亮色终端 | `cowfiles/<size>/light/braille-bgonly/`、`light/ascii-bgonly/` | 只输出背景色；使用终端默认深色文字 |
| 不支持文字颜色，暗色终端 | `cowfiles/<size>/dark/mosaic-bgonly/` | 亮色背景块、无字符、无前景色依赖 |
| 没有颜色 / 不支持 ANSI | `cowfiles/<size>/mono/braille-mono/` 或 `mono/ascii-mono/` | 完全无 ESC 序列 |
| 不支持 Unicode | `ascii-*` 方法 | 全部为 7-bit ASCII |
| 不支持 24-bit | 把文件名里的 `tc` 换成 `16` / `8`（位深）或 `16c` / `8c`（ANSI 调色板） | 16-bit 近乎无损；8-bit（256 色）取最接近色；16c / 8c 是固定 16 / 8 色调色板，限制明显 |
| 像素画风格 | `cowfiles/<size>/<theme>/halfblock-fgbg/` | 上下半块字符，色块完整 |
| 线稿风格 | `cowfiles/<size>/<theme>/braille-fgbg/` | Braille 点阵轮廓 + 背景块 |
| 经典线画（无背景） | `cowfiles/<size>/<theme>/legacy-lineart/` | 仅前景色 / 黑白；30×16 由 `tools/classic/` 生成，大尺寸由 compact 生成器生成 |

其中 `{theme}` 为 `light` / `dark`，`{depth}` 为 `tc` / `16` / `8` / `16c` / `8c`。`mono` 没有主题和深度；`bgonly` 的线稿版只有 `light`；`mosaic` 和 `halfblock` 同时有 `light` / `dark`。旧名称 `256` 等价于 `8`。

## 效果总览

下面两张总览图展示 30×16 真彩色（`tc`）下的主要 profile；59×30 / 79×40 的对应总览见 [`previews/59x30/`](previews/59x30/README.md) 与 [`previews/79x40/`](previews/79x40/README.md)。完整 82 个 capability 变体在每个深度下的预览见各方法目录的 README。

**30×16 · 亮色终端（`tc`）**

![亮色终端 30×16 总览](previews/30x16/overview-light.png)

**30×16 · 暗色终端（`tc`）**

![暗色终端 30×16 总览](previews/30x16/overview-dark.png)

**59×30 · 暗色终端（`tc`）**

![暗色终端 59×30 总览](previews/59x30/overview-dark.png)

**79×40 · 暗色终端（`tc`）**

![暗色终端 79×40 总览](previews/79x40/overview-dark.png)

### 经典线画（`legacy-lineart`）

`legacy-lineart` 是项目最初的 ASCII 线画实现：只保留 ASCII 线画 + 前景色，不含背景块，也不做鲜艳度提升。30×16 版本由 `tools/classic/fit_ascii.py` 独立生成；59×30 / 79×40 版本由 `tools/compact/generate_compact.py` 用同一骨架/PCA 算法生成，文件名沿用 `portrait-*`。

| 版本 | 亮色终端 | 暗色终端 |
| --- | --- | --- |
| 黑白 | ![黑白亮色终端](previews/30x16/mono/legacy-lineart/portrait-mono-light.png) | ![黑白暗色终端](previews/30x16/mono/legacy-lineart/portrait-mono-dark.png) |
| 彩色 | ![彩色亮色终端](previews/30x16/light/legacy-lineart/portrait-color.png) | ![彩色暗色终端](previews/30x16/dark/legacy-lineart/portrait-dark-color.png) |

| 文件 | 说明 |
| --- | --- |
| [`cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow`](cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow) | 黑白线画，明暗终端通用 |
| [`cowfiles/30x16/light/legacy-lineart/portrait-color.cow`](cowfiles/30x16/light/legacy-lineart/portrait-color.cow) | 真彩色前景，亮色背景终端 |
| [`cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow`](cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow) | 真彩色前景，暗色背景终端 |
| [`data/classic/portrait.txt`](data/classic/portrait.txt) | 拟合出的字符画本体（16 行 × 30 列） |
| [`data/classic/colors.json`](data/classic/colors.json) / [`colors-dark.json`](data/classic/colors-dark.json) | 每格采样颜色，预览用 |

```bash
cowsay -f "$PWD/cowfiles/30x16/light/legacy-lineart/portrait-color.cow" "Hello"
cowsay -f "$PWD/cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow" "暗色终端用这个"
cowthink -f "$PWD/cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow" "黑白"
cowsay -f "$PWD/cowfiles/79x40/dark/legacy-lineart/portrait-dark-color.cow" "大尺寸经典线画"
```

## 颜色深度与技术细节

### 颜色深度

![颜色深度损失](previews/30x16/depth-loss.png)

这里的深度后缀是**位深**，不是 ANSI 调色板的颜色数：

| 后缀 | 含义 | 输出方式 |
| --- | --- | --- |
| `-tc` | 24-bit truecolor | `38;2` / `48;2`，每通道 8 位 |
| `-16` | 16-bit RGB565（65536 色） | `38;2` / `48;2`，R/B 5 位、G 6 位 |
| `-8` | 8-bit（256 色调色板） | `38;5` / `48;5`，取最接近的 xterm 颜色 |
| `-16c` | ANSI 16 色（4-bit） | 30–37 / 90–97 |
| `-8c` | ANSI 8 色（3-bit） | 仅 30–37 / 40–47 |

`-8` 只使用 xterm 中索引 16–255 的 240 个固定颜色，避开会被终端主题改写的 0–15 号色，
因此在定制主题（例如本项目测试机的 Ghostty Noctalia 主题）上也能得到预期的颜色。
匹配采用 CIELAB 最近色，并额外轻微约束色度，避免低饱和的浅绿被拉成米白；每一步只选
一个最接近的调色板颜色，**不做空间混色或抖动**。旧名称 `-256` 对应现在的 `-8`，
选择器仍接受 `--fg 256` / `--bg 256` 作为别名。

16-bit 档仍用 24-bit SGR 写出，只是颜色值被限制为 RGB565 的 32/64/32 级，因此它要求
终端支持 truecolor 序列；它表达的是色深档，而不是“只支持 16-bit 的终端”这种独立能力档。
真正只支持固定 ANSI 调色板的终端请用 `16c` / `8c`。

三个尺寸的 16-bit / 8-bit / ANSI 16 色 / ANSI 8 色档都由同一套 profile 生成。相对同 profile 的 `tc` 版本，30×16 按 720×768 画布、59×30 与 79×40 按各自预览画布统计；30×16 的结果如下（其他尺寸见 [`data/59x30/metrics.md`](data/59x30/metrics.md)、[`data/79x40/metrics.md`](data/79x40/metrics.md)）：

| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |
| --- | ---: | ---: | ---: |
| 16-bit（RGB565） | 1.07 | 1.46 | 0.9998 |
| 8-bit（256 色） | 7.50 | 11.04 | 0.9784 |
| ANSI 16 色（4-bit） | 18.93 | 26.28 | 0.9543 |
| ANSI 8 色（3-bit） | 21.13 | 28.57 | 0.9472 |

`16-bit` 几乎与 `tc` 无法区分；`8-bit` 能从 256 色中选到相近色，头发、肤色、眼睛和领结的
色相基本保留，是低颜色深度下的推荐档。`16c` / `8c` 受固定 ANSI 调色板限制（只有 16 / 8 个
槽位，且每个终端主题可以重新定义），浅绿和肤色只能落入灰白/橄榄等有限色，属于老终端的
兜底档。

### 暗色终端：亮色内部 + 暗色页面

暗色变体不是把亮色版直接叠到暗背景上：角色内部的背景色块保持**亮色**，透明区域由终端暗色页面承担，线条再根据所在位置换色。

| 拟合输入 | 暗色适配目标 |
| --- | --- |
| ![拟合输入裁剪](assets/Mutsumi.jpg) | ![亮色填充与暗色页面](previews/30x16/bright-target.png) |

- 源图填充保持亮色，并应用鲜艳度提升；暗色只来自终端页面和透明 cutout。
- 亮背景块上的线条使用深色墨线，与背景至少保持 4.5:1 对比度。
- 透明暗页面上的线条使用浅色墨线，与 `#1e1e1e` 至少保持 4.5:1 对比度；高光保持亮色。
- `brailleopt` 在“亮内部 + 暗页面”的 target 上重新取色和优化，而非简单换背景。
- `halfblock` / `mosaic` 的内容本身是亮色像素 / 背景块，外部由 cutout 和终端页面承担，因此 light / dark 文件除主题标记外内容相同；`halfblock` 在亮 / 暗终端都可直接显示。
- 本机 Ghostty 主题背景是 `#0f131c`，本项目按 `#1e1e1e` 做更保守的对比度假设；换其他主题时可修改 `DARK_PAPER` 后重新生成。
- 三个尺寸使用同一个 target 流程；59×30 / 79×40 只是格子更小、采样更细。

### 颜色鲜艳度

源图是低饱和粉彩。所有彩色 profile 都在 Lab 空间对色度 a/b 乘以 `VIVID_FACTOR = 3.5`（在 [`tools/compact/compactlib.py`](tools/compact/compactlib.py) 中），并保持 L* 与色相关系：

- 头发变成明显的浅绿，眼睛偏暖橙，领结偏蓝；
- 亮色和暗色变体都应用同样的鲜艳度增强；
- 这是有意的艺术增强，因此相对源图的 ΔE 会变大；想回到粉彩观感可把 `VIVID_FACTOR` 改回 `1.0` 后重新生成。

### 无前景色场景

![无前景色版本](previews/30x16/no-fg.png)

![无前景色版本（暗色页面）](previews/30x16/no-fg-dark.png)

- 亮色终端：`*-bgonly-light-tc` 保留亮背景色块，使用终端默认深色文字绘制线稿，不输出前景 SGR。
- 暗色终端：没有 `bgonly-dark` 线稿版。亮背景块 + 默认浅色文字无法同时保证可读，因此改用 `mosaic-bgonly-dark-tc`：只画亮色背景块，不画字符，也不依赖默认前景色。
- 三个尺寸的无前景色策略相同；对应图片在各尺寸的 `previews/<size>/no-fg*.png`。

## 生成与验证

依赖 Python 3 + NumPy + Pillow + scikit-image + SciPy（见 [`requirements.txt`](requirements.txt)）；预览使用本机的等宽字体（生成脚本默认 MesloLGS，缺失时可替换 `LABEL_FONT`）。

```bash
# 三种尺寸：82 个 capability 变体 × 3 + 大尺寸 legacy-lineart，及预览与 manifest
python tools/compact/generate_compact.py
python tools/compact/generate_compact.py --sizes 79x40      # 只生成一个尺寸
python tools/compact/generate_compact.py --depths tc,16,8   # 只生成部分深度

# 真实 cowsay + cowthink 与能力断言（--sizes 可选）
python tools/compact/verify_compact.py

# 各尺寸指标与颜色深度损失
python tools/compact/benchmark_compact.py

# 30×16 经典线画
python tools/classic/fit_ascii.py --lineart          # 亮色配色
python tools/classic/fit_ascii.py --lineart --dark   # 暗色配色
python tools/classic/preview.py
python tools/classic/preview.py --dark
python tools/classic/verify.py
python tools/classic/verify.py --dark

# 能力矩阵统一之前的大尺寸方法调查（历史）
python tools/large/benchmark.py

# 重新生成 cowfiles/ 下的分类 README
python3 tools/build_readmes.py
```

当前校验结果：

```text
All 82 30x16 cowfiles pass cowsay + cowthink and the capability assertions.
All 85 59x30 cowfiles pass cowsay + cowthink and the capability assertions.
All 85 79x40 cowfiles pass cowsay + cowthink and the capability assertions.
All 252 cowfiles pass cowsay + cowthink and the capability assertions.
```

- 30×16 的 3 个经典线画（`light` / `dark` / `mono`）同样通过 `tools/classic/verify.py` 的真实 `cowsay` / `cowthink` 校验。
- `verify_compact.py` 断言 mono 无 ESC、`fg` 无背景 SGR、`bgonly` 无前景 SGR，并检查 `tc` / `16` / `8` / `16c` / `8c` 各自使用的 SGR 形式与 ASCII profile 的字符集；其中 `8` 的索引必须在 16–255，`16` 的三个通道必须分别属于 RGB565 的 32/64/32 级；三种尺寸逐项校验，并检查三个尺寸的 capability 集合完全一致、磁盘上的 cowfile 与 manifest 一一对应（30×16 的 3 个 classic 除外）。
- `data/<size>/manifest.json` 记录每个文件的能力、字节数、`expected_art` 和对应预览；`data/<size>/metrics.md` / `metrics.json` 保存该尺寸的基准结果。
- 生成器为所有深度生成单独预览；完整设计说明与指标表见 [`docs/capability-matrix-report.md`](docs/capability-matrix-report.md)。

## 研究资料

- [`docs/capability-matrix-report.md`](docs/capability-matrix-report.md)：三个尺寸共享的能力矩阵、颜色设计、指标和逐项限制。
- [`docs/large-sizes-report.md`](docs/large-sizes-report.md)：能力矩阵统一之前的 59×30 / 79×40 方法调查与失败方案记录（历史）。
- [`cowfiles/`](cowfiles/README.md)：按尺寸 / 主题 / 方法分类的 cowfile 与对应 README。
- [`previews/`](previews/README.md)：每个文件的 PNG 预览、各尺寸总览图与对比图。

## 许可

本仓库的**代码与拟合出的 ASCII 字符画**采用 MIT 许可，见 [LICENSE](LICENSE)。

`assets/Mutsumi.jpg` 与 `assets/Mutsumi_with_textbox.jpeg` 是第三方插画（角色为若叶睦，来自《BanG Dream!》企划），**不属于 MIT 许可范围**，仅作为演示输入随仓库提供；其版权归原作者及企划方所有，本仓库不主张任何权利。若需移除请直接删除这两个文件，`tools/classic/fit_ascii.py` 改指自己的图片即可。
