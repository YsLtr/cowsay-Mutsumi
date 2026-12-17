# cowsay-Mutsumi

把一张动漫角色插画**算法拟合**成 cowsay / cowthink 可用的 `.cow` 文件：纯 ASCII 线画，外加 ANSI 真彩色版本，明暗两种终端背景各有配色。

角色是《BanG Dream!》MyGO!!!!! 的**若叶睦**（Wakaba Mutsumi / 若葉睦）。

```
            /__--------___
         ////             \\\\
       ///    /              |
     ///     //
   ///      |/       |
  //       ||       ||
 |/        )   |    |\
 | |/    //|__ |    | \\  |
 |)/    ()((__||    (--\\\|
 /(     |||   |    |(----)(
  |    /||   /|    |     ||\ |
   |   | \\--/     |\\ //)|  |
  |(\  \\            --- |  //
 || \\  )\\__           || //
_|   |\\)   ---|-(____)(////
/|   |      /)(()(---)|))|
```

## 用法

```bash
cowsay -f ./portrait-color.cow       "Hello"
cowsay -f ./portrait-dark-color.cow  "暗色终端用这个"
cowthink -f ./portrait-mono.cow      "黑白"
```

装了 cowsay 后也可以把 `.cow` 放进 cowsay 的 cow 目录（`cowsay -l` 可查看路径），之后直接 `cowsay -f portrait-color`。

## 文件

| 文件 | 说明 |
| --- | --- |
| `portrait-mono.cow` | 黑白线画，明暗终端通用 |
| `portrait-color.cow` | 真彩色，亮色背景终端 |
| `portrait-dark-color.cow` | 真彩色，暗色背景终端 |
| `portrait.txt` | 拟合出的字符画本体（16 行 × 30 列） |
| `Mutsumi.jpg` | 参考插画，仅作演示输入，不在 MIT 许可范围内 |
| `colors.json` / `colors-dark.json` | 每格的采样颜色，预览用 |
| `fit_ascii.py` | 生成器：从图片拟合出上述所有文件 |
| `preview.py` | 把字符画渲染回位图，便于检查效果 |
| `verify.py` | 用真实 cowsay/cowthink 校验几何与颜色 |

## 生成

需要 Python 3 + Pillow + NumPy + scikit-image，以及一个等宽字体。

```bash
python3 fit_ascii.py --lineart          # 线画版（当前采用），亮色配色
python3 fit_ascii.py --lineart --dark   # 线画版，暗色配色
python3 fit_ascii.py                     # 字母表版：用 85 个字符做覆盖率匹配
python3 preview.py [--dark]              # 出 PNG 预览
python3 verify.py  [--dark]              # 校验
python3 fit_ascii.py --check             # 自检：方向表 + 字形图集 + 对比度
```

脚本顶部的 `SOURCE` / `CROP` / `COLS` / `ROWS` 决定输入图片与网格分辨率，换图时改这四个值。

## 两种拟合方式

**线画（`--lineart`）**：先二值化取墨迹，用 skeletonize 取一像素宽中心线，再对每格内的中心线点做 PCA 求切线方向，得到 `| / \ _ -`；比较笔画前后两半的切线夹角，超过 25° 就用 `( )` 表示弯曲；小而实的墨块用 `o`。

**字母表（默认）**：把 85 个候选字符（标点、小写、大写、数字）按真实格子像素尺寸渲染，各降采样成 8×8 墨量向量，与图像格子比**墨量分布**（长度归一化），取最近者。附加墨量惩罚，避免 `M Q W #` 吃满画面。

两种方式共用同一套取色，所以彩色 cow 与黑白 cow 逐格对齐。

## 暗色终端

源图是亮背景插画，直接搬到暗色终端会有两个问题，因此 `--dark` 做了两件事：

1. **反过来取色**：不再取墨迹最暗的 25%，而取最亮的 40%（周边填充色）。深色终端本身已经提供了深色轮廓，线条应该用浅色填充。随后二分法把每个颜色提亮到与 `#1e1e1e` 对比度 ≥ 4.5:1（WCAG AA），混合方向朝白，保留色相。
2. **加饱和度**：源图是低饱和粉彩，实测平均饱和度只有 10%，提亮后几乎变白，所以按亮度为中轴放大色度 2.2 倍（灰仍是灰，色相不变）。

实测暗色版全部着色的格对比度落在 4.50–16.29；同一套颜色放在深色背景上最低只有 1.1，等于看不见。

## 已知限制

- 30×16 的网格下，一格常同时穿过两条笔画，会出现 `||`、`)(` 这类叠加，无法分辨成单一干净线条。这是格子密度本身的限制，换更多字符也消不掉。
- 眼睛在原图是两个实心圆瞳，线画模式没有填充字符，只能画成一圈轮廓，中间是空的。字母表版用 `j%`、`@`、`M` 能填实，但观感更像"文字拼贴"。
- 暗色版整体仍偏亮：源图本身就是浅色粉彩，2.2 倍饱和已接近可读与不失真的平衡点。
- 对比度目标固定 4.5:1，假设终端背景是 `#1e1e1e`。若你的配色不同（纯黑、solarized 等），改 `fit_ascii.py` 的 `DARK_PAPER` 与 `preview.py` 的 `paper` 后重跑。

## 30×16 兼容变体（当前方向）

此前 59×30/79×40 的实验保留在 [`research/REPORT.md`](research/REPORT.md)；当前只研究 **30×16**。完整能力矩阵、指标与 30×16 预览见 [`research/compact/REPORT.md`](research/compact/REPORT.md)。

66 个变体全部为 30×16，位于 `research/compact/variants/`，并在真实 cowsay/cowthink 上验证通过：

- **真彩色 + Unicode（本机深色 Ghostty 推荐）**：`mutsumi-brailleopt-fgbg-dark-tc.cow`；亮色终端用 `-light-tc`。
- **线稿感**：`braille-fgbg-{light,dark}-tc.cow`；**纯 ASCII**：`ascii-fgbg-{light,dark}-tc.cow`。
- **不支持背景色块**：`braille-fg-...` / `ascii-fg-...`（不输出 `48` 背景 SGR）。
- **不支持文字颜色**：亮色终端用 `braille-bgonly-light-...` / `ascii-bgonly-light-...`（不输出 `38` 前景 SGR，默认深色文字 + 亮背景）；暗色终端用 `mosaic-bgonly-dark-tc.cow`（亮背景色块、无字符，不依赖默认前景色）。
- **完全没有颜色/ANSI**：`braille-mono.cow` 或 `ascii-mono.cow`。
- **不支持 Unicode**：用 `ascii-*`。
- **不支持 24-bit**：把 `-tc` 换成 `-256`/`-16`/`-8`（粉彩色会明显损失；优先 `256`，`16/8` 仅兜底）。
- **亮/暗主题**：`-light` / `-dark`；`mono` 没有主题；`bgonly` 只有 light；`mosaic`/`halfblock` 也有 light/dark。
- **鲜艳度**：所有彩色 profile 做 Lab 色度 ×3.5（`VIVID_FACTOR`），头发/眼睛/领结等颜色明显更鲜艳。
- **暗色版本**：背景色块使用**亮色**（源图亮填充 + 鲜艳度提升），不是压暗成深色块；亮色块上的线用深色墨线（≥4.5:1），透明暗页面上的线用浅色墨线（≥4.5:1），高光保持亮色；`brailleopt`/`halfblock` 在“亮内部 + 暗页面”target 上重新取色。

按能力选择文件：

```bash
python research/compact/choose.py --unicode --theme dark --fg tc --bg tc
python research/compact/choose.py --unicode --fg 256 --bg none
python research/compact/choose.py --fg none --bg 256 --no-default-fg
python research/compact/choose.py --fg none --bg none --ascii
```

重新生成与校验：

```bash
python research/compact/generate_compact.py    # 默认生成 tc/256/16/8 共 66 个 cow
python research/compact/verify_compact.py      # cowsay/cowthink + 能力断言
python research/compact/benchmark_compact.py   # SSIM/边缘/ΔE 与颜色深度损失
```

30×16 加气泡/thoughts 后约 21–23 行，适合 24 行终端；保留原裁剪，因此仍有约 4.5% 的横向比例压缩。把 `.cow` 放进 cowsay 的 cow 目录后，可省略路径直接 `cowsay -f mutsumi-brailleopt-fgbg-dark-tc "Hello"`。

## 许可

MIT，见 [LICENSE](LICENSE)。

本仓库的**代码与拟合出的 ASCII 字符画**采用 MIT 许可，见 [LICENSE](LICENSE)。

`Mutsumi.jpg` 是第三方插画（角色为若叶睦，来自《BanG Dream!》企划），**不属于 MIT 许可范围**，仅作为演示输入随仓库提供；其版权归原作者及企划方所有，本仓库不主张任何权利。若需移除请直接删除该文件，`fit_ascii.py` 改指自己的图片即可。
