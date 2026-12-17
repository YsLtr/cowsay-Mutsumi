# cowsay-Mutsumi

**若叶睦（《BanG Dream!》MyGO!!!!!）的 30×16 终端肖像。**
把一张插画拟合为 cowsay / cowthink 可用的 `.cow` 文件：30 列 × 16 行的字符画，再按终端能力导出不同字符集、颜色深度和明暗配色。

当前版本收敛到 **30×16**，共 **66 个兼容变体**：ASCII / Braille / 半块字符；单色、仅前景色、仅背景色、前后景；亮色 / 暗色终端；真彩色与 256 / 16 / 8 色。所有文件都通过真实 `cowsay`、`cowthink` 与能力断言校验。

| 参考插画（含空白气泡） | 暗色终端 · 推荐 tc | 亮色终端 · 推荐 tc |
| --- | --- | --- |
| ![含空白气泡的参考插画](Mutsumi_with_textbox.jpeg) | ![暗色终端推荐效果](research/compact/previews/mutsumi-brailleopt-fgbg-dark-tc.png) | ![亮色终端推荐效果](research/compact/previews/mutsumi-brailleopt-fgbg-light-tc.png) |

> 左图是含空白气泡的参考插画；中、右是 `brailleopt` profile 在暗色 / 亮色终端上的 30×16 真彩色效果。预览只渲染角色主体，**不包含** cowsay 自动生成的气泡和文字；实际输出通常为 21–23 行。

## 快速开始

```bash
# 暗色终端、支持 Unicode 与 24-bit 真彩色：推荐
cowsay -f "$PWD/research/compact/variants/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hello"

# 亮色终端
cowsay -f "$PWD/research/compact/variants/mutsumi-brailleopt-fgbg-light-tc.cow" "Hello"

# cowthink 同样可用
cowthink -f "$PWD/research/compact/variants/mutsumi-brailleopt-fgbg-dark-tc.cow" "Hmm..."
```

`cowsay -f` 建议使用绝对路径，或先把 `.cow` 复制到 `cowsay -l` 显示的 cow 目录。仓库中 `research/compact/variants/` 的 66 个文件是主交付，根目录的 `portrait-*.cow` 则是最初的线画版本。

按终端能力选择文件：

```bash
python research/compact/choose.py --unicode --theme dark --fg tc --bg tc
# → .../variants/mutsumi-brailleopt-fgbg-dark-tc.cow

python research/compact/choose.py --unicode --fg 256 --bg none
# 仅前景色，256 色

python research/compact/choose.py --fg none --bg 256 --no-default-fg
# 不能依赖默认前景色：返回纯背景色块版本

python research/compact/choose.py --fg none --bg none --ascii
# 无颜色、无 ANSI、无 Unicode
```

## 终端能力选择

| 场景 | 文件模式 | 说明 |
| --- | --- | --- |
| 暗色终端，Unicode，24-bit | [`mutsumi-brailleopt-fgbg-dark-tc.cow`](research/compact/variants/mutsumi-brailleopt-fgbg-dark-tc.cow) | 本机首选；亮色终端用同名的 `-light-` 版本 |
| 亮色终端，Unicode，24-bit | [`mutsumi-brailleopt-fgbg-light-tc.cow`](research/compact/variants/mutsumi-brailleopt-fgbg-light-tc.cow) | 背景色块使用亮色，深色墨线 |
| 不支持背景色块 | `mutsumi-{ascii,braille}-fg-{light,dark}-{depth}.cow` | 不输出任何 `48` 背景 SGR |
| 不支持文字颜色，亮色终端 | `mutsumi-{ascii,braille}-bgonly-light-{depth}.cow` | 只输出背景色；使用终端默认深色文字 |
| 不支持文字颜色，暗色终端 | `mutsumi-mosaic-bgonly-dark-{depth}.cow` | 亮色背景块、无字符、无前景色依赖 |
| 没有颜色 / 不支持 ANSI | [`mutsumi-braille-mono.cow`](research/compact/variants/mutsumi-braille-mono.cow) / [`mutsumi-ascii-mono.cow`](research/compact/variants/mutsumi-ascii-mono.cow) | 完全无 ESC 序列 |
| 不支持 Unicode | `mutsumi-ascii-*.cow` | 全部为 7-bit ASCII |
| 不支持 24-bit | 把文件名里的 `tc` 换成 `256` / `16` / `8` | 256 色较稳；16 / 8 色会明显降级 |
| 像素画风格 | `mutsumi-halfblock-fgbg-{light,dark}-{depth}.cow` | 上下半块字符，色块完整 |
| 线稿风格 | `mutsumi-braille-fgbg-{light,dark}-{depth}.cow` | Braille 点阵轮廓 + 背景块 |

其中 `{theme}` 为 `light` / `dark`，`{depth}` 为 `tc` / `256` / `16` / `8`。`mono` 没有主题和深度；`bgonly` 的线稿版只有 `light`；`mosaic` 和 `halfblock` 同时有 `light` / `dark`。

## 效果总览

下面两张总览图展示真彩色（`tc`）下所有 profile 的效果；完整 66 个文件的 256 / 16 / 8 色版本见下一节。

**亮色终端（`tc`）**

![亮色终端 30×16 总览](research/compact/previews/overview-light.png)

**暗色终端（`tc`）**

![暗色终端 30×16 总览](research/compact/previews/overview-dark.png)

## 逐文件效果

每个 profile 用一张表展示：行是终端主题 `light` / `dark`，列是颜色深度 `tc` / `256` / `16` / `8`。标题下的文件名模式与表头组合即可得到完整文件名，例如

```text
mutsumi-brailleopt-fgbg-{light,dark}-{tc,256,16,8}.cow
```

中的 `light` + `tc` 对应 `mutsumi-brailleopt-fgbg-light-tc.cow`。单色文件没有主题和深度，所以分别展示它在亮色、暗色终端上的效果。

预览图由各 `.cow` 实际使用的字符网格、字体和 ANSI 颜色渲染成 PNG（720×768）；Ghostty 用内部 sprite 绘制 Braille / 半块字符，实机字形可能与 Pillow 渲染略有差异。**`16` / `8` 色仅作兼容兜底**：鲜艳色会被标准调色板压成灰绿或灰色，这是预期结果。

### 推荐首选 · Unicode 最优双色 Braille

`mutsumi-brailleopt-fgbg-{light,dark}-{tc,256,16,8}.cow`

每格从 256 种 Braille 点阵与前后景组合中优化；综合观感最好，本机 Ghostty 暗色终端首选。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-brailleopt-fgbg-light-tc](research/compact/previews/mutsumi-brailleopt-fgbg-light-tc.png) | ![mutsumi-brailleopt-fgbg-light-256](research/compact/previews/mutsumi-brailleopt-fgbg-light-256.png) | ![mutsumi-brailleopt-fgbg-light-16](research/compact/previews/mutsumi-brailleopt-fgbg-light-16.png) | ![mutsumi-brailleopt-fgbg-light-8](research/compact/previews/mutsumi-brailleopt-fgbg-light-8.png) |
| dark | ![mutsumi-brailleopt-fgbg-dark-tc](research/compact/previews/mutsumi-brailleopt-fgbg-dark-tc.png) | ![mutsumi-brailleopt-fgbg-dark-256](research/compact/previews/mutsumi-brailleopt-fgbg-dark-256.png) | ![mutsumi-brailleopt-fgbg-dark-16](research/compact/previews/mutsumi-brailleopt-fgbg-dark-16.png) | ![mutsumi-brailleopt-fgbg-dark-8](research/compact/previews/mutsumi-brailleopt-fgbg-dark-8.png) |

### 像素画 · 半块字符

`mutsumi-halfblock-fgbg-{light,dark}-{tc,256,16,8}.cow`

用上下半块字符拼出像素画，色块最完整；适合喜欢像素风、不要求线条轮廓的场景。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-halfblock-fgbg-light-tc](research/compact/previews/mutsumi-halfblock-fgbg-light-tc.png) | ![mutsumi-halfblock-fgbg-light-256](research/compact/previews/mutsumi-halfblock-fgbg-light-256.png) | ![mutsumi-halfblock-fgbg-light-16](research/compact/previews/mutsumi-halfblock-fgbg-light-16.png) | ![mutsumi-halfblock-fgbg-light-8](research/compact/previews/mutsumi-halfblock-fgbg-light-8.png) |
| dark | ![mutsumi-halfblock-fgbg-dark-tc](research/compact/previews/mutsumi-halfblock-fgbg-dark-tc.png) | ![mutsumi-halfblock-fgbg-dark-256](research/compact/previews/mutsumi-halfblock-fgbg-dark-256.png) | ![mutsumi-halfblock-fgbg-dark-16](research/compact/previews/mutsumi-halfblock-fgbg-dark-16.png) | ![mutsumi-halfblock-fgbg-dark-8](research/compact/previews/mutsumi-halfblock-fgbg-dark-8.png) |

### 线稿感 · Braille 轮廓 + 背景块

`mutsumi-braille-fgbg-{light,dark}-{tc,256,16,8}.cow`

点阵线条保留线稿气质，同时有亮色背景填充；比最优双色版更“线稿”。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-braille-fgbg-light-tc](research/compact/previews/mutsumi-braille-fgbg-light-tc.png) | ![mutsumi-braille-fgbg-light-256](research/compact/previews/mutsumi-braille-fgbg-light-256.png) | ![mutsumi-braille-fgbg-light-16](research/compact/previews/mutsumi-braille-fgbg-light-16.png) | ![mutsumi-braille-fgbg-light-8](research/compact/previews/mutsumi-braille-fgbg-light-8.png) |
| dark | ![mutsumi-braille-fgbg-dark-tc](research/compact/previews/mutsumi-braille-fgbg-dark-tc.png) | ![mutsumi-braille-fgbg-dark-256](research/compact/previews/mutsumi-braille-fgbg-dark-256.png) | ![mutsumi-braille-fgbg-dark-16](research/compact/previews/mutsumi-braille-fgbg-dark-16.png) | ![mutsumi-braille-fgbg-dark-8](research/compact/previews/mutsumi-braille-fgbg-dark-8.png) |

### 纯 ASCII 线稿 + 背景块

`mutsumi-ascii-fgbg-{light,dark}-{tc,256,16,8}.cow`

完全 7-bit ASCII，不需要 Unicode；在不支持 Braille / 半块的终端上使用。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-ascii-fgbg-light-tc](research/compact/previews/mutsumi-ascii-fgbg-light-tc.png) | ![mutsumi-ascii-fgbg-light-256](research/compact/previews/mutsumi-ascii-fgbg-light-256.png) | ![mutsumi-ascii-fgbg-light-16](research/compact/previews/mutsumi-ascii-fgbg-light-16.png) | ![mutsumi-ascii-fgbg-light-8](research/compact/previews/mutsumi-ascii-fgbg-light-8.png) |
| dark | ![mutsumi-ascii-fgbg-dark-tc](research/compact/previews/mutsumi-ascii-fgbg-dark-tc.png) | ![mutsumi-ascii-fgbg-dark-256](research/compact/previews/mutsumi-ascii-fgbg-dark-256.png) | ![mutsumi-ascii-fgbg-dark-16](research/compact/previews/mutsumi-ascii-fgbg-dark-16.png) | ![mutsumi-ascii-fgbg-dark-8](research/compact/previews/mutsumi-ascii-fgbg-dark-8.png) |

### 仅前景色 · Braille 线稿

`mutsumi-braille-fg-{light,dark}-{tc,256,16,8}.cow`

只输出前景 SGR，不输出任何背景色块；适合不支持背景色的终端。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-braille-fg-light-tc](research/compact/previews/mutsumi-braille-fg-light-tc.png) | ![mutsumi-braille-fg-light-256](research/compact/previews/mutsumi-braille-fg-light-256.png) | ![mutsumi-braille-fg-light-16](research/compact/previews/mutsumi-braille-fg-light-16.png) | ![mutsumi-braille-fg-light-8](research/compact/previews/mutsumi-braille-fg-light-8.png) |
| dark | ![mutsumi-braille-fg-dark-tc](research/compact/previews/mutsumi-braille-fg-dark-tc.png) | ![mutsumi-braille-fg-dark-256](research/compact/previews/mutsumi-braille-fg-dark-256.png) | ![mutsumi-braille-fg-dark-16](research/compact/previews/mutsumi-braille-fg-dark-16.png) | ![mutsumi-braille-fg-dark-8](research/compact/previews/mutsumi-braille-fg-dark-8.png) |

### 仅前景色 · ASCII 线稿

`mutsumi-ascii-fg-{light,dark}-{tc,256,16,8}.cow`

只输出前景 SGR；无 Unicode、无背景色。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-ascii-fg-light-tc](research/compact/previews/mutsumi-ascii-fg-light-tc.png) | ![mutsumi-ascii-fg-light-256](research/compact/previews/mutsumi-ascii-fg-light-256.png) | ![mutsumi-ascii-fg-light-16](research/compact/previews/mutsumi-ascii-fg-light-16.png) | ![mutsumi-ascii-fg-light-8](research/compact/previews/mutsumi-ascii-fg-light-8.png) |
| dark | ![mutsumi-ascii-fg-dark-tc](research/compact/previews/mutsumi-ascii-fg-dark-tc.png) | ![mutsumi-ascii-fg-dark-256](research/compact/previews/mutsumi-ascii-fg-dark-256.png) | ![mutsumi-ascii-fg-dark-16](research/compact/previews/mutsumi-ascii-fg-dark-16.png) | ![mutsumi-ascii-fg-dark-8](research/compact/previews/mutsumi-ascii-fg-dark-8.png) |

### 仅背景色 · 马赛克色块

`mutsumi-mosaic-bgonly-{light,dark}-{tc,256,16,8}.cow`

只画亮色背景方块，不画字符、不使用前景色；亮/暗终端都可用，也是暗色终端无前景色时的兜底。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-mosaic-bgonly-light-tc](research/compact/previews/mutsumi-mosaic-bgonly-light-tc.png) | ![mutsumi-mosaic-bgonly-light-256](research/compact/previews/mutsumi-mosaic-bgonly-light-256.png) | ![mutsumi-mosaic-bgonly-light-16](research/compact/previews/mutsumi-mosaic-bgonly-light-16.png) | ![mutsumi-mosaic-bgonly-light-8](research/compact/previews/mutsumi-mosaic-bgonly-light-8.png) |
| dark | ![mutsumi-mosaic-bgonly-dark-tc](research/compact/previews/mutsumi-mosaic-bgonly-dark-tc.png) | ![mutsumi-mosaic-bgonly-dark-256](research/compact/previews/mutsumi-mosaic-bgonly-dark-256.png) | ![mutsumi-mosaic-bgonly-dark-16](research/compact/previews/mutsumi-mosaic-bgonly-dark-16.png) | ![mutsumi-mosaic-bgonly-dark-8](research/compact/previews/mutsumi-mosaic-bgonly-dark-8.png) |

### 仅背景色 · Braille 线稿（仅亮色终端）

`mutsumi-braille-bgonly-light-{tc,256,16,8}.cow`

只输出背景 SGR，文字依赖终端默认深色前景色；因此只提供 light 版本。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-braille-bgonly-light-tc](research/compact/previews/mutsumi-braille-bgonly-light-tc.png) | ![mutsumi-braille-bgonly-light-256](research/compact/previews/mutsumi-braille-bgonly-light-256.png) | ![mutsumi-braille-bgonly-light-16](research/compact/previews/mutsumi-braille-bgonly-light-16.png) | ![mutsumi-braille-bgonly-light-8](research/compact/previews/mutsumi-braille-bgonly-light-8.png) |

### 仅背景色 · ASCII 线稿（仅亮色终端）

`mutsumi-ascii-bgonly-light-{tc,256,16,8}.cow`

只输出背景 SGR，文字依赖终端默认深色前景色；因此只提供 light 版本。

| 终端 | tc（24-bit） | 256 | 16 | 8 |
| --- | --- | --- | --- | --- |
| light | ![mutsumi-ascii-bgonly-light-tc](research/compact/previews/mutsumi-ascii-bgonly-light-tc.png) | ![mutsumi-ascii-bgonly-light-256](research/compact/previews/mutsumi-ascii-bgonly-light-256.png) | ![mutsumi-ascii-bgonly-light-16](research/compact/previews/mutsumi-ascii-bgonly-light-16.png) | ![mutsumi-ascii-bgonly-light-8](research/compact/previews/mutsumi-ascii-bgonly-light-8.png) |

### 单色 · Braille

`mutsumi-braille-mono.cow`

无 ANSI、无主题；同一文件在亮色和暗色终端上的效果：

| 亮色终端 | 暗色终端 |
| --- | --- |
| ![mutsumi-braille-mono-light](research/compact/previews/mutsumi-braille-mono-light.png) | ![mutsumi-braille-mono-dark](research/compact/previews/mutsumi-braille-mono-dark.png) |

### 单色 · ASCII

`mutsumi-ascii-mono.cow`

无 ANSI、无主题；同一文件在亮色和暗色终端上的效果：

| 亮色终端 | 暗色终端 |
| --- | --- |
| ![mutsumi-ascii-mono-light](research/compact/previews/mutsumi-ascii-mono-light.png) | ![mutsumi-ascii-mono-dark](research/compact/previews/mutsumi-ascii-mono-dark.png) |

## 颜色深度与技术细节

### 颜色深度

![颜色深度损失](research/compact/previews/depth-loss.png)

相对同 profile 的 `tc` 版本，按 720×768 画布统计：

| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |
| --- | ---: | ---: | ---: |
| 256 | 9.87 | 14.08 | 0.9845 |
| 16 | 21.25 | 28.85 | 0.9469 |
| 8 | 21.65 | 29.20 | 0.9391 |

`256` 能保留大部分鲜艳色，是推荐降级档；`16` / `8` 会明显失去色相和层次，仅用于确实只支持这些调色板的终端。

### 暗色终端：亮色内部 + 暗色页面

暗色变体不是把亮色版直接叠到暗背景上：角色内部的背景色块保持**亮色**，透明区域由终端暗色页面承担，线条再根据所在位置换色。

| 拟合输入 | 暗色适配目标 |
| --- | --- |
| ![拟合输入裁剪](Mutsumi.jpg) | ![亮色填充与暗色页面](research/compact/previews/bright-target.png) |

- 源图填充保持亮色，并应用鲜艳度提升；暗色只来自终端页面和透明 cutout。
- 亮背景块上的线条使用深色墨线，与背景至少保持 4.5:1 对比度。
- 透明暗页面上的线条使用浅色墨线，与 `#1e1e1e` 至少保持 4.5:1 对比度；高光保持亮色。
- `brailleopt` / `halfblock` 在“亮内部 + 暗页面”的 target 上重新取色和优化，而非简单换背景。
- 本机 Ghostty 主题背景是 `#0f131c`，本项目按 `#1e1e1e` 做更保守的对比度假设；换其他主题时可修改 `DARK_PAPER` 后重新生成。

### 颜色鲜艳度

源图是低饱和粉彩。所有彩色 profile 都在 Lab 空间对色度 a/b 乘以 `VIVID_FACTOR = 3.5`（在 `research/compact/compactlib.py` 中），并保持 L* 与色相关系：

- 头发变成明显的浅绿，眼睛偏暖橙，领结偏蓝；
- 亮色和暗色变体都应用同样的鲜艳度增强；
- 这是有意的艺术增强，因此相对源图的 ΔE 会变大；想回到粉彩观感可把 `VIVID_FACTOR` 改回 `1.0` 后重新生成。

### 无前景色场景

![无前景色版本](research/compact/previews/no-fg.png)

![无前景色版本（暗色页面）](research/compact/previews/no-fg-dark.png)

- 亮色终端：`*-bgonly-light-tc` 保留亮背景色块，使用终端默认深色文字绘制线稿，不输出前景 SGR。
- 暗色终端：没有 `bgonly-dark` 线稿版。亮背景块 + 默认浅色文字无法同时保证可读，因此改用 `mosaic-bgonly-dark-tc`：只画亮色背景块，不画字符，也不依赖默认前景色。

## 生成与验证

依赖 Python 3 + NumPy + Pillow + scikit-image + SciPy；预览使用本机的等宽字体（生成脚本默认 MesloLGS，缺失时可替换 `LABEL_FONT`）。

```bash
# 默认生成 tc / 256 / 16 / 8 共 66 个 cowfile 和每个文件的 PNG 预览
python research/compact/generate_compact.py

# 真实 cowsay + cowthink 与能力断言
python research/compact/verify_compact.py

# 指标、颜色深度损失
python research/compact/benchmark_compact.py

# 查看生成摘要
cat research/compact/metrics.md
```

当前校验结果：

```text
All 66 compact cowfiles pass cowsay + cowthink and the capability assertions.
```

- `verify_compact.py` 断言 mono 无 ESC、`fg` 无背景 SGR、`bgonly` 无前景 SGR，并检查 `tc` / `256` / `16` / `8` 各自使用的 SGR 形式与 ASCII profile 的字符集。
- `manifest.json` 记录每个文件的能力、字节数、`expected_art` 和对应预览；`metrics.md` / `metrics.json` 保存基准结果。
- 生成器为所有深度生成单独预览；完整设计说明与指标表见 [`research/compact/REPORT.md`](research/compact/REPORT.md)。

## 根目录经典版本

根目录仍保留最初的 30×16 线画实现和输出，适合不放背景色、只需要轻量线画的场景。

| 版本 | 亮色终端 | 暗色终端 |
| --- | --- | --- |
| 黑白 | ![黑白亮色终端](ascii-preview.png) | ![黑白暗色终端](ascii-preview-dark.png) |
| 彩色 | ![彩色亮色终端](ascii-preview-color.png) | ![彩色暗色终端](ascii-preview-dark-color.png) |

| 文件 | 说明 |
| --- | --- |
| `portrait-mono.cow` | 黑白线画，明暗终端通用 |
| `portrait-color.cow` | 真彩色前景，亮色背景终端 |
| `portrait-dark-color.cow` | 真彩色前景，暗色背景终端 |
| `portrait.txt` | 拟合出的字符画本体（16 行 × 30 列） |
| `colors.json` / `colors-dark.json` | 每格采样颜色，预览用 |
| `fit_ascii.py` | 根目录版本的生成器 |
| `preview.py` / `verify.py` | 根目录版本的预览与校验脚本 |
| `Mutsumi.jpg` | 拟合输入裁剪；第三方参考插画，见许可 |
| `Mutsumi_with_textbox.jpeg` | 带空白气泡的完整参考插画；第三方，见许可 |

```bash
cowsay -f "$PWD/portrait-color.cow" "Hello"
cowsay -f "$PWD/portrait-dark-color.cow" "暗色终端用这个"
cowthink -f "$PWD/portrait-mono.cow" "黑白"
```

根目录版本的生成方法：

```bash
python3 fit_ascii.py --lineart          # 线画版（当前采用），亮色配色
python3 fit_ascii.py --lineart --dark   # 线画版，暗色配色
python3 fit_ascii.py                     # 字母表版：用 85 个字符做覆盖率匹配
python3 preview.py [--dark]              # 出 PNG 预览
python3 verify.py  [--dark]              # 校验
python3 fit_ascii.py --check             # 自检：方向表 + 字形图集 + 对比度
```

脚本顶部的 `SOURCE` / `CROP` / `COLS` / `ROWS` 决定输入图片与网格分辨率，换图时改这四个值。

### 两种拟合方式

**线画（`--lineart`）**：先二值化取墨迹，用 skeletonize 取一像素宽中心线，再对每格内的中心线点做 PCA 求切线方向，得到 `| / \ _ -`；比较笔画前后两半的切线夹角，超过 25° 就用 `( )` 表示弯曲；小而实的墨块用 `o`。

**字母表（默认）**：把 85 个候选字符（标点、小写、大写、数字）按真实格子像素尺寸渲染，各降采样成 8×8 墨量向量，与图像格子比**墨量分布**（长度归一化），取最近者。附加墨量惩罚，避免 `M Q W #` 吃满画面。

两种方式共用同一套取色，所以彩色 cow 与黑白 cow 逐格对齐。

根目录版本的已知限制：

- 30×16 的网格下，一格常同时穿过两条笔画，会出现 `||`、`)(` 这类叠加；这是格子密度本身的限制。
- 眼睛在原图是两个实心圆瞳，线画模式没有填充字符，只能画成一圈轮廓；字母表版可以填实，但观感更像文字拼贴。
- 根目录暗色版通过提亮与 2.2 倍饱和度适配深色终端；当前 compact 版本在 Lab 空间把色度放大 3.5 倍，并改用亮色内部块。
- 根目录版本的对比度目标固定为 4.5:1，假设暗色页面是 `#1e1e1e`；若终端配色不同，修改 `DARK_PAPER` 与 `preview.py` 的 `paper` 后重跑。

## 研究资料

- [`research/compact/REPORT.md`](research/compact/REPORT.md)：当前 30×16 能力矩阵、颜色设计、指标和逐项限制。
- [`research/REPORT.md`](research/REPORT.md)：先前 59×30 / 79×40 的方法调查与失败方案记录。
- `research/compact/variants/`：66 个主交付 cowfile；`research/compact/previews/`：每个文件的 PNG 预览与对比图。
- `research/variants/` 与 `research/previews/`：历史大尺寸实验，保留作对照，不属于当前 30×16 推荐。

## 许可

本仓库的**代码与拟合出的 ASCII 字符画**采用 MIT 许可，见 [LICENSE](LICENSE)。

`Mutsumi.jpg` 与 `Mutsumi_with_textbox.jpeg` 是第三方插画（角色为若叶睦，来自《BanG Dream!》企划），**不属于 MIT 许可范围**，仅作为演示输入随仓库提供；其版权归原作者及企划方所有，本仓库不主张任何权利。若需移除请直接删除这两个文件，`fit_ascii.py` 改指自己的图片即可。
