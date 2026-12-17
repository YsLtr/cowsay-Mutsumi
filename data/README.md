# data

生成与校验用的元数据、指标和经典版中间产物。所有 manifest 中的 `file` / `previews` 路径都相对于仓库根目录。

| 路径 | 说明 |
| --- | --- |
| [`30x16/manifest.json`](30x16/manifest.json) | 82 个 30×16 capability 变体的元数据：`file`、`previews`、`profile`、`theme`、`depth`、`depth_bits`、`depth_colors`、`fg_mode`、`bg_mode`、`ansi`、`unicode`、`kind`、`cols`、`rows`、`bytes`、`nonblank_cells`、`expected_art`。30×16 的 3 个 `legacy-lineart` 由 `tools/classic/` 单独生成，不在 manifest 中。 |
| [`59x30/manifest.json`](59x30/manifest.json) / [`79x40/manifest.json`](79x40/manifest.json) | 每个大尺寸 85 个文件：82 个 capability 变体 + 3 个 `legacy-lineart`，字段与 30×16 相同。 |
| [`30x16/metrics.md`](30x16/metrics.md) / [`metrics.json`](30x16/metrics.json) | 30×16 profile 的 SSIM / 边缘 / ΔE 指标，以及 16-bit / 8-bit / ANSI 16 色 / ANSI 8 色相对 `tc` 的颜色深度损失。 |
| [`59x30/metrics.md`](59x30/metrics.md) / [`metrics.json`](59x30/metrics.json) | 59×30 的同类指标（画布更大，ΔE 与 30×16 不完全可比）。 |
| [`79x40/metrics.md`](79x40/metrics.md) / [`metrics.json`](79x40/metrics.json) | 79×40 的同类指标。 |
| [`large/metrics.md`](large/metrics.md) / [`metrics.json`](large/metrics.json) | 能力矩阵统一之前的大尺寸方法调查指标（历史对照，由 `tools/large/benchmark.py` 生成）。 |
| [`classic/portrait.txt`](classic/portrait.txt) | 30×16 经典版拟合出的字符画本体（16 行 × 30 列）。 |
| [`classic/colors.json`](classic/colors.json) / [`colors-dark.json`](classic/colors-dark.json) | 经典版每格的前景采样颜色，预览用；暗色版文件名带 `-dark`。 |

这些文件由以下脚本生成：

```bash
python tools/compact/generate_compact.py             # → data/<size>/manifest.json + 预览（三种尺寸）
python tools/compact/benchmark_compact.py            # → data/<size>/metrics.*（三种尺寸）
python tools/large/benchmark.py                      # → data/large/metrics.*（历史方法调查）
python tools/classic/fit_ascii.py --lineart          # → data/classic/portrait.txt + colors.json
python tools/classic/fit_ascii.py --lineart --dark   # → data/classic/colors-dark.json
```

`verify_compact.py` 用 `expected_art` 与真实 `cowsay` / `cowthink` 输出逐尺寸比对；`tools/classic/verify.py` 校验 30×16 的 3 个经典线画文件。修改生成逻辑后请重新生成 manifest 并运行校验。
