# data

生成与校验用的元数据、指标和经典版中间产物。所有 manifest 中的 `file` / `previews` 路径都相对于仓库根目录。

| 路径 | 说明 |
| --- | --- |
| [`30x16/manifest.json`](30x16/manifest.json) | 82 个 30×16 兼容变体的元数据：`file`、`previews`、`profile`、`theme`、`depth`、`depth_bits`、`depth_colors`、`fg_mode`、`bg_mode`、`ansi`、`unicode`、`kind`、`cols`、`rows`、`bytes`、`nonblank_cells`、`expected_art`。 |
| [`30x16/metrics.md`](30x16/metrics.md) / [`metrics.json`](30x16/metrics.json) | 30×16 profile 的 SSIM / 边缘 / ΔE 指标，以及 16-bit / 8-bit / ANSI 16 色 / ANSI 8 色相对 `tc` 的颜色深度损失。 |
| [`large/manifest.json`](large/manifest.json) | 24 个 59×30 / 79×40 历史变体的元数据（字段与 30×16 类似，另含 `mode`、`dark`、`preview`）。 |
| [`large/metrics.md`](large/metrics.md) / [`metrics.json`](large/metrics.json) | 大尺寸方法调查的指标表，包含 30×16 / 59×30 / 79×40 的对照行。 |
| [`classic/portrait.txt`](classic/portrait.txt) | 根目录经典版拟合出的字符画本体（16 行 × 30 列）。 |
| [`classic/colors.json`](classic/colors.json) / [`colors-dark.json`](classic/colors-dark.json) | 经典版每格的前景采样颜色，预览用；暗色版文件名带 `-dark`。 |

这些文件由以下脚本生成：

```bash
python tools/compact/generate_compact.py   # → data/30x16/manifest.json + 预览
python tools/compact/benchmark_compact.py  # → data/30x16/metrics.*
python tools/large/generate.py             # → data/large/manifest.json + 预览
python tools/large/benchmark.py            # → data/large/metrics.*
python tools/classic/fit_ascii.py --lineart          # → data/classic/portrait.txt + colors.json
python tools/classic/fit_ascii.py --lineart --dark   # → data/classic/colors-dark.json
```

`verify_compact.py` 和 `verify_variants.py` 都用 `expected_art` 与真实 `cowsay` / `cowthink` 输出比对；修改生成逻辑后请重新生成 manifest 并运行校验。
