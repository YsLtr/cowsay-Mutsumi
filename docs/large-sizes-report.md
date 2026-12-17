# cowsay-Mutsumi：从 30×16 线画到高还原字符画

> **历史报告（仅作方法调查归档）**：本文写于能力矩阵统一之前，记录 30×16 → 59×30 / 79×40 的表示方法调查、失败方案与当时的指标。**当前版本的权威说明是 [`capability-matrix-report.md`](capability-matrix-report.md)**：30×16、59×30、79×40 三种尺寸现已共享同一套能力矩阵（每尺寸 85 个 cowfile，共 255 个），本文中的旧方法名和旧实验文件已被当前 profile / 文件取代。本文保留研究过程与历史数据，供回溯方法选择。

> **路径说明**：本报告写于项目整理与能力矩阵统一之前。早期实验的 `tools/large/generate.py`、`tools/large/verify_variants.py`、`data/large/manifest.json`，以及 `cowfiles/<size>/<theme>/<mode>/` 下的 24 个旧变体均已移除；当前结构为 `cowfiles/<size>/<theme>/<profile>/`。`tools/large/benchmark.py` 与 `data/large/metrics.*` 保留，用于复现本文的指标表；`tools/classic/fit_ascii.py:NN` 的行号指整理前版本。当前入口见 [`capability-matrix-report.md`](capability-matrix-report.md) 与根目录 [README](../README.md)。

## 旧方法 / 旧文件 → 当前矩阵的映射

下表用于把本文中的旧方法名和旧实验文件对应到当前能力矩阵（`<size>` 为 `30x16` / `59x30` / `79x40`，`<theme>` 为 `light` / `dark`）。当前同一 profile 还提供 `16` / `8` / `16c` / `8c` 颜色深度；这里给出 `tc` 代表路径。

| 旧方法 / 旧文件 | 当前矩阵等价物 |
| --- | --- |
| `lineart`（亮色） | `cowfiles/<size>/light/ascii-fg/mutsumi-ascii-fg-light-tc.cow`；需要经典粉彩取色（不做鲜艳度提升）时用 `cowfiles/<size>/light/legacy-lineart/portrait-color.cow` |
| `lineart`（暗色） | `cowfiles/<size>/dark/ascii-fg/mutsumi-ascii-fg-dark-tc.cow`；经典暗色取色用 `cowfiles/<size>/dark/legacy-lineart/portrait-dark-color.cow` |
| `lineart-mono` | `cowfiles/<size>/mono/legacy-lineart/portrait-mono.cow`（经典）或 `cowfiles/<size>/mono/ascii-mono/mutsumi-ascii-mono.cow`（矩阵版） |
| `ascii-bg` | `cowfiles/<size>/<theme>/ascii-fgbg/mutsumi-ascii-fgbg-<theme>-tc.cow` |
| `braille-bg` | `cowfiles/<size>/<theme>/braille-fgbg/mutsumi-braille-fgbg-<theme>-tc.cow` |
| `braille-opt` | `cowfiles/<size>/<theme>/brailleopt-fgbg/mutsumi-brailleopt-fgbg-<theme>-tc.cow` |
| `halfblock` | `cowfiles/<size>/<theme>/halfblock-fgbg/mutsumi-halfblock-fgbg-<theme>-tc.cow` |
| `braille-fg` | `cowfiles/<size>/<theme>/braille-fg/mutsumi-braille-fg-<theme>-tc.cow`（profile 不变） |
| `braille-mono` | `cowfiles/<size>/mono/braille-mono/mutsumi-braille-mono.cow`（profile 不变） |

文中的旧实验文件名示例及其当前对应物：

| 旧实验文件 | 当前矩阵等价物 |
| --- | --- |
| `mutsumi-braille-opt-79x40-dark.cow` | `cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow` |
| `mutsumi-braille-bg-79x40-dark.cow` | `cowfiles/79x40/dark/braille-fgbg/mutsumi-braille-fgbg-dark-tc.cow` |
| `mutsumi-ascii-bg-79x40-dark.cow` | `cowfiles/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-tc.cow` |
| `mutsumi-lineart-79x40.cow` / `mutsumi-lineart-79x40-dark.cow` | `cowfiles/79x40/{light,dark}/ascii-fg/mutsumi-ascii-fg-{light,dark}-tc.cow`；经典取色用 `cowfiles/79x40/{light,dark}/legacy-lineart/portrait-{color,dark-color}.cow` |
| `mutsumi-lineart-mono-79x40.cow` | `cowfiles/79x40/mono/legacy-lineart/portrait-mono.cow`（或 `cowfiles/79x40/mono/ascii-mono/mutsumi-ascii-mono.cow`） |
| `mutsumi-halfblock-79x40.cow` | `cowfiles/79x40/{light,dark}/halfblock-fgbg/mutsumi-halfblock-fgbg-{light,dark}-tc.cow` |

本报告分析现有 `tools/classic/fit_ascii.py` 的转换流程，调查并实测了几类更合适的图像 → 字符画方法，最后给出按使用场景分层的建议。所有实验都使用同一张 `assets/Mutsumi.jpg` 和同一个裁剪区域，因此数字可以直接横向比较。

## 0. 结论摘要

- **当前方案的主要瓶颈不是“拟合算法差”，而是表示能力**：30×16 只有 480 个格子，每格只能放一个细笔画 ASCII 字形，且没有背景/填色，原图的粗线稿、眼睛实心区域、腮红和高光很难被保留。
- **纯 ASCII 内最有效的提升是“真彩色背景 + 线稿”**：`ascii-bg` 在 79×40 下把前景平均 ΔE76 从 24.2 降到 9.4，归一化 SSIM 从 0.674 升到 0.755，同时文件里所有可见字符仍然是 7-bit ASCII。
- **线稿结构还原最好的是 Braille**：每格 2×4 个点，相当于每格有 8 个方形子像素。`braille-bg-79x40` 达到归一化 SSIM 0.775、边缘 SSIM 0.722、ΔE 5.93；每格最优双色的 `braille-opt-79x40` 进一步达到归一化 SSIM 0.824、边缘 0.741、ΔE 4.06。
- **整体色彩/连续色调还原最好的是 half-block**：`halfblock-79x40` 为归一化 SSIM 0.815、ΔE 3.90，但边缘 SSIM 只有 0.683，观感更接近像素画而不是线画。
- **强烈建议保留纯 ASCII 版本作为兼容性默认，同时提供 Unicode/truecolor 的高还原变体**。当前机器是 Ghostty + MesloLGS Nerd Font Mono，Ghostty 用内部 sprite 渲染 Braille、方块、制表符等字符（`ghostty +show-face --cp=0x2800` 会报告 internal sprites），因此这些变体在本机没有缺字/字体回退风险；换到其他终端则需要确认 Unicode 与 truecolor 支持。

当时的推荐文件（旧实验文件已移除；下表同时给出它们在当前矩阵中的等价物，实际路径为 `cowfiles/<size>/<theme>/<profile>/...-<theme>-tc.cow`）：

| 目标 | 当时推荐（旧文件） | 当前矩阵等价物 |
| --- | --- | --- |
| 最大还原度，仍是字符画 | `mutsumi-braille-opt-79x40-dark.cow` | `cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow`（59×30 同 profile） |
| 线稿感 + 色彩 | `mutsumi-braille-bg-79x40-dark.cow` | `cowfiles/79x40/dark/braille-fgbg/mutsumi-braille-fgbg-dark-tc.cow`；只要前景则用 `.../dark/braille-fg/...` |
| 坚持纯 ASCII 字符 | `mutsumi-ascii-bg-79x40-dark.cow` | `cowfiles/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-tc.cow`；无背景块用 `.../dark/ascii-fg/...` |
| 最大色彩还原（像素画） | `mutsumi-halfblock-79x40.cow` | `cowfiles/79x40/dark/halfblock-fgbg/mutsumi-halfblock-fgbg-dark-tc.cow`（亮色终端用 `light` 目录） |
| 原项目兼容/小终端 | 现有的 `portrait-*.cow`（30×16） | `cowfiles/30x16/{light,dark,mono}/legacy-lineart/portrait-*.cow`；59×30 等价物在 `cowfiles/59x30/...` |

对比图：

![浅色终端对比](../previews/compare/compare-light.png)

![深色终端对比](../previews/compare/compare-dark.png)

59×30 紧凑版（深色终端）：

![59x30 深色对比](../previews/compare/compare-59x30-dark.png)

> 预览中 ASCII/Braille 用 Pillow + MesloLGS 绘制；half-block 按终端单元格语义直接合成上下两半（Ghostty 内部 sprite 会严格填满单元格）。Ghostty 的 Braille sprite 点形和 Pillow 字体可能略有差异，但字符本身一致。

---

## 1. 现有项目分析

### 1.1 仓库结构

| 文件 | 作用 |
| --- | --- |
| `tools/classic/fit_ascii.py` | 生成器：线稿拟合、字母表拟合、取色、写出 `.cow` |
| `tools/classic/preview.py` | 把 `data/classic/portrait.txt` + `data/classic/colors*.json` 渲染回 PNG |
| `tools/classic/verify.py` | 用真实 cowsay/cowthink 校验几何和 ANSI 存在性 |
| `cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow` | 30×16 纯 ASCII 单色 cow |
| `cowfiles/30x16/light/legacy-lineart/portrait-color.cow` / `cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow` | 30×16 真彩色前景、亮/暗背景配色 |
| `data/classic/portrait.txt` / `data/classic/colors*.json` | 中间产物：字符画本体与每格取色 |
| `assets/Mutsumi.jpg` | 参考插画（第三方版权，不在 MIT 范围） |

### 1.2 当前生成流水线（`tools/classic/fit_ascii.py`）

1. **裁剪**：`CROP=(245,255,1200,1228)`，即 955×973 像素（`tools/classic/fit_ascii.py:20`）。
2. **网格**：`COLS, ROWS = 30, 16`（`tools/classic/fit_ascii.py:21`），每格约 31.8×60.8 源像素。
3. **墨迹提取**：灰度阈值 `gray < 170`，`remove_small_objects(max_size=30)`；随后 `skeletonize` 得到一像素中心线（`build`，`tools/classic/fit_ascii.py:239` 起）。
4. **逐格字形选择（线稿模式）**：对格内骨架点做 PCA 求切线方向，按方向映射 `| / \ _ -`；比较前后两半的切线夹角判断弯曲，映射为 `( )`；小而实的墨块用 `o`（`cell_glyph`，`tools/classic/fit_ascii.py:130`）。
5. **逐格取色**：默认取非白像素里最暗的 25% 的中位数作为前景色；暗色模式改用较亮的填充色，并将颜色保色相地提亮到与 `#1e1e1e` 的 WCAG 对比度 ≥ 4.5:1，同时放大饱和度 2.2 倍（`build` 中的 `DARK_BG` 分支）。
6. **写出 cow**：组装 Perl heredoc `$the_cow = <<EOC;`，对 `\`、`$`、`@` 做转义，颜色用 `\e[38;2;...m`。
7. **校验**：`tools/classic/verify.py` 只检查 cowsay/cowthink 输出是否以 `data/classic/portrait.txt` 结尾，以及是否存在 ANSI 转义。

### 1.3 做得好的地方

- 线稿模式的结果干净、可读，作为纯 ASCII 的“手绘轮廓”审美是合理的。
- 取色、暗色对比度处理有明确的 WCAG 目标，并写了 `--check` 自检。
- 输出是真正的 cowfile，不是仅在终端里展示的截图；`tools/classic/verify.py` 用真实 cowsay/cowthink 验证几何。
- README 对已知限制（眼睛空心、格子叠加、暗色偏亮）很诚实。

### 1.4 实测发现的问题

以下问题按影响排序。前两项是**可复现的工程缺陷**，已在本仓库修复；其余是表示能力/设计上的限制，属于本次调查的核心。

#### A. 硬编码字体在当前机器上不存在（已修复）

`tools/classic/fit_ascii.py` 原来固定使用：

```python
FONT_PATH = '/usr/share/fonts/gnu-free/FreeMono.otf'
```

当前 Arch 系统没有 `gnu-free` 目录，`fc-match FreeMono` 会回退到 MesloLGS Nerd Font Mono。结果是：

- `python3 tools/classic/fit_ascii.py`（默认 alphabet 模式）直接 `OSError: cannot open resource`；
- `python3 tools/classic/fit_ascii.py --check` 也在 `ImageFont.truetype(...)` 处崩溃；
- 只有 `--lineart` 不依赖字体，所以已提交的 `portrait-*.cow` 不受影响，但 README 中的默认用法和 `--check` 实际不可运行。

已做的修复（`tools/classic/fit_ascii.py:25-38, 170-231`）：

- 用候选列表解析等宽字体，并支持 `FONT_PATH` 环境变量覆盖；
- 自检根据字体的垂直度量自动选择能通过方向测试的字号/字体（本机用 DejaVu Sans Mono @30px 做方向测试，atlas 仍用解析到的 FONT_PATH）；
- 实测 `python3 tools/classic/fit_ascii.py --check` 通过，`python3 tools/classic/fit_ascii.py --lineart` 生成的 `data/classic/portrait.txt`、`portrait-*.cow` 与原文件逐字节一致。

注意：alphabet 模式的结果依赖字体。本次基准里 `alphabet-30x16` 的数字使用的是回退后的 Meslo atlas，与原 README 用 FreeMono 生成的结果可能有细微差异。

#### B. 30×16 的显示比例有约 4.5% 的横向压缩

源裁剪宽高比 `955/973 ≈ 0.9815`。终端单元格高宽比按 2:1 计算时，显示宽高比为 `cols / (2 × rows)`：

| 网格 | 显示宽高比 | 相对源图 |
| --- | --- | --- |
| 30×16 | 0.9375 | 窄约 4.5% |
| 59×30 | 0.9833 | 宽约 0.2% |
| 79×40 | 0.9875 | 宽约 0.6% |

`CELL_ASPECT = 2.0` 是终端格子的假设，用在线稿方向计算里是合理的；但 30×16 的列数本身没有选到与源图匹配的比例。换到 59×30 即可基本消除这个几何误差。现有 30×16 输出不一定要改（改了会破坏已发布的字符画），但 README 应说明；高分辨率变体应使用 59×30 或 79×40。

#### C. 信息预算太小

30×16 = 480 个字符。原图是 955×973 的粗线稿，脸部细节（眼白高光、腮红两条线、眼睛轮廓、领结）在 30×16 下大多被压成 1–2 格。把网格提高到：

- 59×30：1770 格（3.7×）
- 79×40：3160 格（6.6×）

纯 ASCII 线稿的**原生** SSIM 从 0.715 升到 0.806，但归一化到同一显示宽度后的 SSIM 只从 0.674 升到 0.717：说明“多给字符”能增加细节，但单笔画字形对粗线/色块的表达能力仍是天花板。真正的大幅提升来自换表示（背景色、Braille 子像素、半块像素）。

#### D. 单字形线画无法表达填充和颜色分区

- `gray < 170` 的阈值把眼睛的大部分浅棕填充和高光排除，线稿模式下眼睛只能画成圈；`o` 只用于很小的实心块，不能填满眼睛/领结。
- 线稿模式只有 `| / \ _ - ( ) o` 等细字形；原图的粗线宽约 10 源像素，在 30×16 下接近一格的 1/3，ASCII 单笔画无法表现粗线，更不能表现色块。
- 大字表模式（`alphabet`）用 85 个字符做 8×8 ink-coverage 最近邻，能在同一分辨率下填出更多色调；实测它的 SSIM/ΔE 反而略好于线稿模式（见下表 `alphabet-30x16`），但结果看起来像文字拼贴，视觉上不如线稿模式。这正说明“像素误差指标”和“线画审美”不是同一件事。

#### E. 每个格子只有一种前景色，没有背景/填充色

当前彩色 cow 只设置 glyph 的前景色，且取非白像素最暗的 25% 中位数。一个格子里同时有头发、皮肤和轮廓时，只能留下一种颜色；大片浅色区域（头发、脸、眼睛）是空白的。给每个格子加上采样得到的背景色，是把“颜色信息”补回来的最直接办法，也是 `ascii-bg` 变体的出发点。

#### F. 线稿预处理只用了灰度阈值

深色墨线以外的颜色边缘——腮红、眼白高光、两种浅色填充之间的边界——不会被 `gray < 170` 捕获。本次实验用 Lab 空间三通道 Sobel 的较大值提取颜色边缘（`E`），在 Braille 中明显提升了细节；但把它直接塞回纯 ASCII 线稿，会在低分辨率下增加杂乱笔画（见 3.1）。

#### G. 预览、校验与真实终端环境的偏差

- `tools/classic/preview.py` 用 Adwaita Mono 40px 渲染，`tools/classic/fit_ascii.py` 的 atlas 用 FreeMono（现回退到 MesloLGS），而用户终端是 Ghostty + MesloLGS。三者字体不同，预览不是终端的精确模拟。
- `tools/classic/verify.py` 只验证几何和 ANSI 存在性，没有验证颜色、对比度或视觉还原度；本次新增了独立基准（SSIM/边缘/ΔE）和 UTF-8/背景色的校验。
- `cowsay -f cowfiles/xxx.cow` 使用相对路径时，Perl 的 `do` 在新版本中不再搜索 `.`，会失败；需要绝对路径，或把文件复制进 cowsay 的 cow 目录。`tools/classic/verify.py` 使用绝对路径，所以原项目未暴露此问题。

#### H. 原始实现已经正确处理的部分

- cowfile 是 Perl heredoc，`\`、`$`、`@` 必须转义；原项目 `escape()` 已处理。本报告扩展的手写 writer 在早期版本漏掉了“非彩色模式下对 `\o` 的转义”，cowsay 报 `Missing braces on \o{}`，现已修复并通过校验。当时这也是 `tools/large/verify_variants.py` 要对每个文件跑真实 cowsay/cowthink 的原因；该脚本已随旧实验移除，当前由 `tools/compact/verify_compact.py` 校验全部矩阵文件。
- `$thoughts` 只在 cowfile 头部出现，替换为 `\` 或 `o`；字符画行不含变量引用（除非转义后的 `$`）。
- cowsay 只对消息做气泡排版，不会重新排版 cow；因此 79 列字符画可以放进 80 列终端，但气泡/终端宽度仍由用户消息决定。

---

## 2. 评估方法

### 2.1 渲染与对比

- 参考图：同一裁剪（955×973）。
- 候选图：按候选网格在 24×48 px/格的画布上渲染（与项目预览一致的 2:1 单元格）；ASCII/Braille 用 MesloLGS 40px 绘制，half-block 按终端上下半格语义直接合成颜色。
- 源图缩放到候选画布大小，然后计算：
  - **SSIM-L**：灰度结构相似度；
  - **SSIM-E**：归一化 Sobel 梯度幅值的 SSIM，专门看线结构；
  - **ΔE76(fg)**：Lab 空间 CIE76 平均色差，只统计源图前景（非近白页面）像素；
  - **归一化版本**：把候选渲染和源图都缩放到 512 px 宽再算一遍。低分辨率候选在这里不会被“画布更大所以像素更多”影响，更接近在同一屏幕宽度下观看的效果。

### 2.2 指标的局限

- 指标偏好“填满颜色/位置对齐”，不一定偏好“像一张干净的线画”。例如 `alphabet` 的指标高于线稿模式，但观感是文字拼贴。
- ΔE76 对浅色差异不如 CIEDE2000 敏感；它是相对快速的 proxy。
- Braille 指标用 Pillow 字体渲染；Ghostty 的内部 sprite 点形略有不同，但字符级内容相同。
- 30×16 的源图被缩放到 0.9375 宽高比的画布，前面提到的约 4.5% 压缩也进入了指标；这对所有 30×16 行一致，不影响同尺寸方法间的比较。

### 2.3 指标总表

数据由 `tools/large/benchmark.py` 生成，原始 JSON 在 `data/large/metrics.json`。

| 方法 | 网格 | 非空格 | SSIM-L | SSIM-E | ΔE76(fg) | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| current-lineart-30x16 | 30×16 | 184 | 0.7149 | 0.6917 | 24.22 | 0.6744 | 0.6351 | 24.20 |
| current-lineart-30x16-mono | 30×16 | 184 | 0.7108 | 0.6894 | 25.49 | 0.6683 | 0.6309 | 25.19 |
| alphabet-30x16 | 30×16 | 162 | 0.7195 | 0.6813 | 22.47 | 0.6895 | 0.6377 | 22.49 |
| lineart-59x30 | 59×30 | 363 | 0.7901 | 0.7762 | 24.01 | 0.7093 | 0.6691 | 23.83 |
| lineart-79x40 | 79×40 | 484 | 0.8064 | 0.7842 | 24.06 | 0.7171 | 0.6602 | 23.91 |
| lineart-mono-59x30 | 59×30 | 363 | 0.7892 | 0.7755 | 24.64 | 0.7073 | 0.6668 | 24.20 |
| lineart-mono-79x40 | 79×40 | 484 | 0.8057 | 0.7838 | 24.55 | 0.7163 | 0.6595 | 23.98 |
| ascii-bg-30x16 | 30×16 | 184 | 0.7098 | 0.6702 | 14.09 | 0.6646 | 0.6151 | 14.22 |
| ascii-bg-59x30 | 59×30 | 363 | 0.8038 | 0.7617 | 11.53 | 0.7188 | 0.6583 | 11.55 |
| ascii-bg-79x40 | 79×40 | 484 | 0.8361 | 0.7781 | 9.41 | 0.7545 | 0.6738 | 9.46 |
| braille-bg-59x30 | 59×30 | 670 | 0.7850 | 0.7450 | 7.57 | 0.7311 | 0.6843 | 7.73 |
| braille-bg-79x40 | 79×40 | 1095 | 0.8280 | 0.7749 | 5.79 | 0.7747 | 0.7220 | 5.93 |
| braille-fg-59x30 | 59×30 | 725 | 0.7184 | 0.6954 | 20.14 | 0.6845 | 0.6562 | 20.12 |
| braille-fg-79x40 | 79×40 | 1172 | 0.7330 | 0.7077 | 19.83 | 0.6987 | 0.6694 | 20.14 |
| braille-mono-59x30 | 59×30 | 725 | 0.7065 | 0.6897 | 23.74 | 0.6577 | 0.6368 | 22.45 |
| braille-mono-79x40 | 79×40 | 1172 | 0.7201 | 0.7010 | 23.43 | 0.6639 | 0.6433 | 21.92 |
| braille-opt-59x30 | 59×30 | 749 | 0.8228 | 0.7452 | 5.30 | 0.7793 | 0.6795 | 5.34 |
| braille-opt-79x40 | 79×40 | 1207 | 0.8599 | 0.7803 | 4.05 | 0.8244 | 0.7405 | 4.06 |
| halfblock-59x30 | 59×30 | 1553 | 0.8275 | 0.7366 | 5.31 | 0.7610 | 0.6256 | 5.34 |
| halfblock-79x40 | 79×40 | 2766 | 0.8611 | 0.7683 | 3.89 | 0.8148 | 0.6831 | 3.90 |

读表要点：

- 当前 30×16 线稿（`current-lineart-30x16`）为归一化 SSIM 0.674、ΔE 24.2。
- **只增加分辨率、不换表示**（`lineart-79x40`）归一化 SSIM 只到 0.717，ΔE 几乎不变（24.06）——色彩/填充的信息缺失没有解决。
- **纯 ASCII + 背景**（`ascii-bg-79x40`）归一化 SSIM 0.755、ΔE 9.46；是所有纯 ASCII 行里颜色最好的。
- **Braille 线稿 + 背景**（`braille-bg-79x40`）归一化 SSIM 0.775、边缘 0.722、ΔE 5.93：线结构和颜色都明显优于纯 ASCII。
- **每格最优双色 Braille**（`braille-opt-79x40`）归一化 SSIM 0.824、边缘 0.741、ΔE 4.06：结构指标最好；色彩略逊于 half-block。
- **Half-block**（`halfblock-79x40`）归一化 SSIM 0.815、ΔE 3.90：色彩/整体最接近位图，但边缘指标最低，视觉是像素画。
- `alphabet-30x16` 的归一化 SSIM 0.690 和 ΔE 22.5 高于当前线稿，但它是文字拼贴；这提醒我们指标需要结合主观目标。

### 2.4 文件大小

| 变体 | 文件大小 |
| --- | ---: |
| 现有 `cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow` | 625 B |
| 现有 `cowfiles/30x16/light/legacy-lineart/portrait-color.cow` | 2,603 B |
| 现有 `cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow` | 2,925 B |
| `lineart-79x40` | 8,471 B |
| `ascii-bg-79x40` | 25,443 B |
| `braille-bg-79x40` | 34,746 B |
| `braille-opt-79x40` | 50,219 B |
| `halfblock-79x40` | 52,157 B |

表中 `lineart-*` / `ascii-bg-*` / `braille-*` / `halfblock-*` 是当时旧实验文件的大小；这些文件已移除，当前矩阵对应物的字节数见各尺寸 manifest（路径与数值不完全相同）。

Unicode/truecolor 变体因为每格有 BMP 字形和多组 SGR 颜色，文件大于原 ASCII 版本，但最大也只有约 52 KB；对 cowsay 没有实际压力。

---

## 3. 方法调查与实验

### 3.1 纯 ASCII 路线

#### 3.1.1 直接提高分辨率

用同一套骨架 + PCA 字形选择，把网格从 30×16 提到 59×30、79×40：

- 原生 SSIM 0.715 → 0.806，线条细节明显增加；
- 但归一化 SSIM 只到 0.717，ΔE 仍在 24 左右；
- 原因：每格仍然只有一个细笔画字形，图像越大，线相对越细，粗线稿和色块问题反而更突出。

结论：**纯线稿适合作为“风格化/兼容性”方案，不适合作为“最高还原度”方案**。如果坚持纯 ASCII 线稿，30×16 仍是紧凑默认，59×30 是可接受的细节折中；79×40 的收益已经边际化。

#### 3.1.2 边缘细节注入

尝试在骨架线稿之外，把 `D`（深色墨迹）之外的 Lab 颜色边缘（腮红、眼白轮廓、高光边界）注入为空单元中的字形。结果：

- 59×30 下确实多出眼睛内轮廓和腮红；
- 但归一化 SSIM 反而从约 0.707 降到 0.663，原项目/观众喜欢的干净线稿被大量 `()`、`\` 弄碎。

结论：颜色边缘对 Braille/高分辨率表示有价值，但低分辨率单字形 ASCII 承受不了。

#### 3.1.3 Chamfer / 字形形状匹配

尝试把每个候选 ASCII 字符渲染成格内 mask，对目标骨架/墨量做对称 Chamfer 距离，再逐格取最优。结果：

- 目标粗线在格内覆盖大，优化器偏好 `@`、`#`、`8`、`%` 这类高覆盖字形；
- 最终结果像密集文字拼贴，线稿感更差；
- 和“每个格子的最佳字形覆盖”相比没有带来干净的线画。

结论：这类逐格优化适合**色调/阴影**，不适合**线条**；也说明单纯用像素 L2/Chamfer 驱动不会自动得到“好看”的线画。

#### 3.1.4 色调 ASCII 与 dither

把亮度映射到 ` .:-=+*#%@` 或 85 字符灰度表并做 Floyd–Steinberg 抖动。原图是亮背景、浅粉彩的插画，头发填充的亮度也会被映射为较密字形，导致头发区域变成文字噪声；必须先做“局部背景扣除/墨迹化”才有意义。

结论：不采用。对亮色动漫插画，绝对亮度 tonal ASCII 很容易失败。

#### 3.1.5 混合填充字形

尝试在空白单元中，用按墨量排序的 `@#0Oo;:~` 字形填充眼睛、领结等色块，并用对应颜色着色。结果是大量 `@` 覆盖了线稿，变成文字拼贴；和 README 对 alphabet 模式的评价一致。

结论：不采用；填充更适合交给背景色或 Braille 子像素。

#### 3.1.6 矢量/轮廓路线

思路是用 potrace/vtracer 把线稿矢量化，再栅格化成更干净的曲线。它主要改善“曲线平滑度/去锯齿”，不能解决单字形 ASCII 的粗线/色块表示问题；对 Braille/half-block 这类高分辨率输出，收益会更大。作为后续优化可以加入，但不作为本次推荐方案。相关工具：potrace、vtracer。

### 3.2 纯 ASCII + 真彩色背景（`ascii-bg`）

做法：

- 字符仍是当前骨架/PCA 的 ASCII 线稿；
- 为每格计算背景填充色：取该格内位于角色内部的非墨迹像素中位数；
- 用 **cutout**：先对源图的近白连通背景做 flood fill，角色外部的格子不加背景色，让终端背景透出来；角色内部的白高光（眼睛/脸部）保留背景色；
- 输出 `\e[38;2;...m`（glyph 前景）+ `\e[48;2;...m`（格背景）。文件仍是纯 ASCII 字节（除了已转义的 `$@\`）。
- 暗色版本：有背景色的格子保留原线稿色；只有落在终端背景上的透明单元把 glyph 颜色提升到与 `#1e1e1e` 对比度 4.5:1。背景填充色保持原图粉彩，作为角色发光。

效果（79×40）：归一化 SSIM 0.755、边缘 0.674、ΔE 9.46；相比当前 30×16 线稿，颜色还原提升巨大，观感是“彩色纸上的 ASCII 线稿”。优点：

- 可见字符仍是 7-bit ASCII，兼容老终端/字体；
- 前景色 + 背景色每格两种颜色，代码量可控；
- 角色轮廓可从终端背景中“抠”出来，深色主题不会出现白色大矩形。

缺点：

- 背景色是每格 1 个颜色，79×40 下相当于 79×40 的低分辨率色块；眼睛/头发渐变仍然粗；
- 依赖 truecolor 背景转义（Ghostty 支持，其他终端需确认）；
- 它仍不是“纯线画”，而是“线画 + 彩色底”。

### 3.3 Braille

#### 3.3.1 线稿 Braille（`braille-fg` / `braille-bg` / `braille-mono`）

每个 Braille 字符（U+2800–U+28FF）编码 2×4 个点，一个终端格 2:1 时点阵正好是方形子像素，因此：

- 水平分辨率 ×2、垂直分辨率 ×4；
- 每个点只有 on/off，但可以用前景色/背景色做双色；
- 对线稿来说，2×4 点阵可以画出连续的斜线、曲线和填充。

具体流程：

1. 墨迹 mask = 深色线 `D` ∪ Lab 颜色边缘 `E`（`E` 是 Sobel 幅值超过 `max(1.5, p80)` 的像素，去掉小连通块）；
2. 把 mask 用面积平均（`Image.BOX`）缩到 `(2*cols) × (4*rows)`；
3. 覆盖率 > 阈值（背景版 0.4；仅前景/单色版 0.2）就点亮该点；
4. 每格：
   - 前景色 = 格内 mask 像素中位数；
   - 背景色 = 角色内部、非 mask 像素的中位数（cutout 阈值：内部覆盖率 ≥0.2 才加背景）；
   - 单色变体不输出颜色，直接用 UTF-8 Braille 字符。

实测（79×40）：

| 变体 | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |
| --- | ---: | ---: | ---: |
| `braille-bg-79x40` | 0.7747 | 0.7220 | 5.93 |
| `braille-fg-79x40` | 0.6987 | 0.6694 | 20.14 |
| `braille-mono-79x40` | 0.6639 | 0.6433 | 21.92 |

线稿 Braille 的**背景色版本**兼顾了结构和颜色，是“线画感”首选；`braille-fg` 更轻量（无背景色，只有点和前景色），适合想保持透明背景的用户。阈值和颜色细节可以通过 `tools/textart.py` 的参数调节；对这张图，0.4 的点阈值在“线条连续性”和“点密度”之间比较平衡。

#### 3.3.2 每格最优双色 Braille（`braille-opt`）

既然每格有 8 个可独立开关的点，可以把“选点 + 选前景色/背景色”看成一个每格的小优化问题：

- 把源图缩到每格 2×4 个子像素；
- 枚举全部 256 个 Braille 图案；
- 对每个图案，用两组像素的均值作为前景色/背景色，计算组内平方 RGB 误差；
- 加一点每点惩罚（本图取 `dot_penalty=1.0`，否则会选过多点，实际 Braille 点并不能填满子像素）；
- 取误差最小的图案 + 颜色；对全点图案令背景色=前景色，避免黑缝；
- 角色外部 cutout；暗色版对透明单元的前景色做 4.5:1 提升。

实测：

- 归一化 SSIM 0.8244、边缘 SSIM 0.7405、ΔE 4.06（79×40）；
- 59×30 也达到归一化 SSIM 0.7793、ΔE 5.34；
- 对比 line-art Braille 的背景版，它明显更好地保留了眼部渐变、头发边界和腮红，观感像“点阵照片”；
- 代价：它不再追求“干净轮廓”，而更像高保真点阵图；优点是没有引入 ASCII 大字表的文字拼贴感。

**这是本次调查中综合结构指标最高的字符画方法**。它比 half-block 的归一化 SSIM 略高（0.824 vs 0.815）、边缘 SSIM 明显更高（0.741 vs 0.683），颜色 ΔE 只差一点（4.06 vs 3.90）。如果你的目标是“尽可能还原原人物，同时仍是终端字符画”，它是最值得推荐的。

### 3.4 Half-block 真彩色（`halfblock`）

每个终端格用 U+2580 `▀` / U+2584 `▄` 表示上下两个像素，前景色 + 背景色可以分别指定；Ghostty 的内部 sprite 会严格填满上下半格。因此：

- 79×40 格 = 79×80 个颜色像素，接近一张小尺寸像素画；
- 对颜色和连续色调最精确；实测归一化 SSIM 0.815、ΔE 3.90；
- 但每个颜色像素只有 1×2 的拆分，线条/抗锯齿结构不如 Braille，边缘 SSIM 只有 0.683；
- 观感是像素画，不是 ASCII 线画。

实现细节：

- 源图按 `Image.BOX` 面积平均缩到 `(cols, 2*rows)`；实测 BOX 比 LANCZOS/BILINEAR 更准确（LANCZOS 有负 lobe/振铃，SSIM 约 0.843 vs BOX 0.861）；
- 子像素内部覆盖率 >0.5 才不透明，角色外部透明：上下都透明用空格；只有一半不透明时用 `▀`（上半色）或 `▄`（下半色）并省略背景色；两半都不透明时 `▀` + 前景上/背景下；
- 无暗色专用版：它是位图式表示，外轮廓的深色在深色终端上可能不显眼，但浅色填充仍使角色可辨；在深色主题下更推荐 Braille/ASCII 变体。

### 3.5 制表符/连接线（box drawing）试验

尝试过把骨架连接关系映射到 `─│┌┐└┘├┤┬┴┼` 等（以及 heavy/rounded/diagonal 变体），也试过把 box 字符做成 atlas 用 Chamfer 选字。结果：

- 连接关系法能画出连续的“像素化直线图”，但所有曲线都被迫走直角楼梯，斜线损失明显；
- atlas 法会选出很多 `╳`、半线等字符，显得杂乱；
- 与 Braille 相比，点阵的 2×4 子像素在曲线/斜线/抗锯齿上严格更优，且 Braille 同样兼容 Ghostty 内部 sprite。

结论：不采用。若未来要“纯 ASCII 以外的制表符风格”，需要更复杂的矢量走线/连接一致性优化，收益不如 Braille。

### 3.6 其它可选工具/方法

- **chafa**：成熟的 C 库/命令行工具，支持 ANSI/Unicode 字符画、truecolor、Braille/半块/六分块等多种符号集。如果不想自己维护转换器，可以把 chafa 当作前端，再把输出包进 cowfile；本项目选择自实现是为了把“逐格优化/配色/暗色对比度”直接嵌入现有生成流程。
  - 参考：<https://hpjansson.org/chafa/>，源码 <https://github.com/hpjansson/chafa>
- **ascii-image-converter**：Go 工具，支持 `--braille`、`--color`、`--dither`、`--complex` 等；和本次 Braille/半块方向一致，可作为交叉验证工具（本机未安装）。
  - 参考：<https://github.com/TheZoraiz/ascii-image-converter>
- **libcaca / img2txt**：本机已安装 `/usr/bin/img2txt`，经典的 ASCII/Unicode 渲染器；其思路偏色调/字符密度，和当前“线稿优先”的目标不同，本次未作为主方案。
- **机器学习方法**：论文 *Evaluating Machine Learning Approaches for ASCII Art Generation*（arXiv:2503.14375）比较了 CNN 与 k-NN/SVM/RF 等经典方法，发现经典分类器在 ASCII art 生成上可与 CNN 竞争。对本项目这种逐格低维问题，确定性的按格匹配/优化更简单、可复现，不需要训练模型。
  - 参考：<https://arxiv.org/abs/2503.14375>
- **六分块（sextant）/象限块**：同样支持每格两种颜色和更高子像素数；Ghostty 内部 sprite 也支持。但它们不是方形子像素（单元格 1:2 时六分块子像素约 0.5×0.667），颜色分辨率也低于 half-block 的“每格两个独立颜色像素”；本次没有继续深挖，作为后续可探索方向。

---

## 4. 推荐方案

### 4.1 按目标选

#### 坚持纯 ASCII 字符

1. **小终端/保持原项目兼容**：继续使用现有 `portrait-*.cow`（30×16）。这是最紧凑、可移植、审美的基线。当前矩阵中 30×16 位于 `cowfiles/30x16/{light,dark,mono}/legacy-lineart/`，59×30 / 79×40 的同类文件位于各自尺寸目录。
2. **想要更好的纯 ASCII 还原**：使用 `cowfiles/79x40/dark/ascii-fgbg/mutsumi-ascii-fgbg-dark-tc.cow`（亮色终端用 `light` 目录下的同名文件）。字符仍是 ASCII，新增的是 truecolor 背景；颜色和整体相似度提升最大。
3. **只要线稿、不要色块**：`cowfiles/79x40/dark/ascii-fg/mutsumi-ascii-fg-dark-tc.cow`（或 59×30 同路径）。当时 79×40 的暗色细线偏淡是正常的——旧暗色模式用的是“浅色填充色”而不是深墨色；当前矩阵的暗色 `ascii-fg` 会约束墨线与 `#1e1e1e` 的对比度，需要背景色块时用 `ascii-fgbg`。
4. **纯单色**：`cowfiles/79x40/mono/legacy-lineart/portrait-mono.cow`（纯 ASCII，无 ANSI，跟随终端默认前景色），或 `cowfiles/79x40/mono/ascii-mono/mutsumi-ascii-mono.cow`（矩阵版）。

#### 接受 Unicode（但仍然想要线画感）

1. **综合推荐**：`cowfiles/79x40/dark/braille-fgbg/mutsumi-braille-fgbg-dark-tc.cow`；59×30 终端用 `cowfiles/59x30/dark/braille-fgbg/mutsumi-braille-fgbg-dark-tc.cow`。
2. **只要线、不要背景填充**：`cowfiles/79x40/dark/braille-fg/mutsumi-braille-fg-dark-tc.cow`。
3. **最大还原度、点阵照片感**：`cowfiles/79x40/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow`（或 59×30 同 profile）。

#### 接受像素画（最大色彩/整体还原）

- `cowfiles/79x40/dark/halfblock-fgbg/mutsumi-halfblock-fgbg-dark-tc.cow`（亮色终端用 `light` 目录），小窗口用 59×30 对应文件。旧实验只有亮色 halfblock；当前矩阵的 `halfblock-fgbg` 同时提供 light / dark。它在亮/暗终端都能显示（透明背景 cutout），但深色主题下最外圈深色轮廓对比度较低是位图表示的固有特性。

### 4.2 暗色终端注意事项

- 本机 Ghostty 主题背景为 `#0f131c`，但项目原有暗色假设是 `#1e1e1e`，本报告继续用 `#1e1e1e` 计算 4.5:1 对比度（更保守，在更暗的 `#0f131c` 上对比度只会更高）。
- `-dark` 变体已经做了：
  - 纯线稿/Braille fg：用浅色填充色/提亮颜色，保色相；
  - 带背景色的变体：只提升落在透明终端背景上的 glyph；有浅色背景的单元保持深墨线，避免“白字盖在浅色块上”；
  - cutout 透明背景：不把原图的白页面渲染成大矩形。
- half-block 在当时的旧实验中没有单独的 dark 变体；它是源图颜色的像素表示，透明区域用终端背景，深色轮廓在深色背景上的可见性由原图颜色决定。当前矩阵的 `halfblock-fgbg` 已有 light / dark 两套，但两套的像素内容相同（仅主题标记不同），暗色差异来自终端暗页面和透明区域；需要更强轮廓时请用 Braille/ASCII 的 fgbg 版本。

### 4.3 分辨率选择

| 场景 | 建议 |
| --- | --- |
| 经典 80 列 × 24 行小终端 | 保持 30×16 原版（59×30 加气泡后约 35 行，放不下 24 行终端） |
| 80 列 × 40+ 行常见终端 | 59×30 平衡；79×40 的宽度正好 80 列，但加气泡后总高度约 45 行 |
| 大窗口/截图/展示 | 79×40 的 `brailleopt-fgbg` 或 `halfblock-fgbg` |
| CI/脚本嵌入 | 30×16 原版或 `cowfiles/79x40/mono/legacy-lineart/portrait-mono.cow`（旧 `lineart-mono-79x40`；文件小、无 ANSI） |

79 列字符画本身占满 80 列终端（无左右边距），气泡在上方独立排版；如果终端只有 79 列或消息很长，需要 `-W` 控制气泡宽度或改用 59×30。

### 4.4 把方法并回 `tools/classic/fit_ascii.py` 的建议

本次把核心算法放在 `tools/textart.py`，生成/校验/基准脚本分开。若要并入主生成器，建议：

1. 把 `cols`/`rows`、`mode`、`dark`、`paper`、`dot_threshold` 参数化，不要把 30×16 写死成全局；
2. 抽出一个 `Candidate`/`render`/`write_cow` 抽象（已在 `textart.py` 给出）；
3. 如果保留 `alphabet` 默认，用可配置字体；`--check` 的方向测试不要绑定某一字体的固定字号；
4. 给 `tools/classic/verify.py` 增加 UTF-8 解码、ANSI 去除、背景色/透明背景支持，以及至少一个无颜色的校验分支；
5. 在 CI 里运行 `benchmark.py` 的指标，防止换图/换字体后回退；再加真实 cowsay/cowthink 校验（当时建议的 `verify_variants.py` 已移除，当前由 `tools/compact/verify_compact.py` 承担）。

---

## 5. 复现

### 5.1 环境

本机测试环境：

- Python 3.12（uv 虚拟环境），NumPy 2.5、Pillow 13、scikit-image 0.26、SciPy 1.18；
- 字体：MesloLGS Nerd Font Mono（预览/atlas），DejaVu Sans Mono（`--check` 方向测试）；
- 终端：Ghostty 1.4.0-arch2 / Wayland，主题 `noctalia`，背景 `#0f131c`；
- `cowsay`/`cowthink`：系统 3.8.4。

### 5.2 命令

```bash
# 需要 Pillow + NumPy + scikit-image + SciPy；例如用 uv 建一个临时环境：
uv venv /tmp/cowsay-venv --python 3.12
uv pip install --python /tmp/cowsay-venv/bin/python numpy pillow scikit-image scipy
# 下面的命令把 python 视为 /tmp/cowsay-venv/bin/python，或直接写全路径

# 历史方法调查指标（本文表格）→ data/large/metrics.json / metrics.md
python tools/large/benchmark.py

# 当时生成 / 校验 24 个旧实验变体的脚本已移除；当前矩阵改用：
python tools/compact/generate_compact.py     # 三种尺寸的矩阵、预览与 manifest
python tools/compact/verify_compact.py       # 真实 cowsay/cowthink + 能力断言
python tools/compact/benchmark_compact.py    # data/<size>/metrics.*

python tools/classic/fit_ascii.py --check        # 原生成器自检（已修复字体问题）
python tools/classic/fit_ascii.py --lineart      # 复现原 30×16 输出；应保持原文件内容
```

当时 `tools/large/generate.py` 生成的 24 个旧变体与 `data/large/manifest.json` 已移除；本文的指标保留在 `data/large/metrics.*`。当前 255 个 cowfile 的清单、校验结果和指标见 [`capability-matrix-report.md`](capability-matrix-report.md)。

### 5.3 本报告新增/修改的文件

| 路径 | 状态 / 说明 |
| --- | --- |
| `tools/textart.py` | 仍保留；核心算法（ASCII 线稿、ASCII+bg、Braille、最优双色 Braille、half-block、cutout、暗色对比度、cow 写出），当前 compact 生成器也复用它 |
| `tools/large/benchmark.py` | 仍保留；指标计算与表格 |
| `tools/large/generate.py` | **已删除**；由 `tools/compact/generate_compact.py` 取代 |
| `tools/large/verify_variants.py` | **已删除**；由 `tools/compact/verify_compact.py` 取代 |
| 旧实验的 24 个 cowfile（59×30 / 79×40） | 已移除；当前为 `cowfiles/<size>/<theme>/<profile>/` 下的 255 个文件 |
| `previews/compare/compare-*.png` | 历史快照，仍保留 |
| `data/large/metrics.json` / `metrics.md` | 历史指标，仍保留 |
| `data/large/manifest.json` | **已删除**；当前文件元数据见 `data/{30x16,59x30,79x40}/manifest.json` |
| `tools/classic/fit_ascii.py` | 修复字体回退和自检；线稿输出不变 |
| [`README.md`](../README.md) | 已随当前矩阵重写；当前文档见 [`capability-matrix-report.md`](capability-matrix-report.md) |

---

## 6. 参考

- 项目原实现：`tools/classic/fit_ascii.py`、`tools/classic/preview.py`、`tools/classic/verify.py`、`README.md`
- Ghostty 内部 sprite 验证命令（本机）：
  ```bash
  ghostty +show-face --font-family="MesloLGS Nerd Font Mono" --cp=0x2800
  # U+2800 « ⠀ » is handled by Ghostty's internal sprites.
  ghostty +show-face --font-family="MesloLGS Nerd Font Mono" --cp=0x2580
  ```
- chafa：<https://hpjansson.org/chafa/>，源码 <https://github.com/hpjansson/chafa>
- ascii-image-converter：<https://github.com/TheZoraiz/ascii-image-converter>
- *Evaluating Machine Learning Approaches for ASCII Art Generation*：<https://arxiv.org/abs/2503.14375>
- potrace：<https://potrace.sourceforge.net/>；vtracer：<https://github.com/visioncortex/vtracer>
