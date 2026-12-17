# tools

生成、选择、校验、基准和文档脚本。除特别说明外，命令都从仓库根目录运行；脚本会根据自身位置解析仓库根，不依赖当前目录。

依赖：Python 3 + NumPy + Pillow + scikit-image + SciPy，见根目录 [`requirements.txt`](../requirements.txt)。
例如：

```bash
uv venv /tmp/cowsay-venv --python 3.12
uv pip install --python /tmp/cowsay-venv/bin/python -r requirements.txt
# 之后把下面的 python 换成 /tmp/cowsay-venv/bin/python
```

## 能力矩阵 · `compact/`

同一套能力矩阵同时用于 `30x16` / `59x30` / `79x40` 三种尺寸。

| 文件 | 作用 |
| --- | --- |
| [`compact/compactlib.py`](compact/compactlib.py) | 三种尺寸共用的 profile 定义、Lab 鲜艳度提升、亮/暗取色、能力矩阵参数。 |
| [`textart.py`](textart.py) | 三种尺寸共用的核心算法：ASCII 线画、ASCII + 背景、Braille、最优双色 Braille、半块像素画、预览渲染与 cow 写出。 |
| [`compact/generate_compact.py`](compact/generate_compact.py) | 默认生成三种尺寸：每个尺寸 82 个 capability 变体（`cowfiles/<size>/<theme>/<profile>/`）＋大尺寸的 3 个 `legacy-lineart` 文件、逐文件预览、总览/无前景色/深度损失图和 `data/<size>/manifest.json`。30×16 的 `legacy-lineart` 仍由 `tools/classic/` 生成。 |
| [`compact/choose.py`](compact/choose.py) | 按终端能力（和 `--size`）选择文件；打印仓库内的绝对路径。 |
| [`compact/verify_compact.py`](compact/verify_compact.py) | 用真实 `cowsay` / `cowthink` 校验三种尺寸的几何与能力断言（mono 无 ESC、fg 无背景 SGR 等）。 |
| [`compact/benchmark_compact.py`](compact/benchmark_compact.py) | 计算各尺寸的 SSIM / ΔE 指标与颜色深度损失，写入 `data/<size>/metrics.*`。 |

```bash
python tools/compact/choose.py --unicode --theme dark --fg tc --bg tc
python tools/compact/choose.py --size 79x40 --unicode --theme dark --fg tc --bg tc
python tools/compact/generate_compact.py                      # 三种尺寸全部生成
python tools/compact/generate_compact.py --sizes 59x30,79x40  # 只生成大尺寸
python tools/compact/verify_compact.py
python tools/compact/benchmark_compact.py
```

生成器参数：

- `--sizes` / `--size`：`30x16`、`59x30`、`79x40` 的逗号分隔列表（默认全部）。
- `--depths`：默认 `tc,16,8,16c,8c`；`256` 仍可作为 `8` 的别名。
- `--no-sheets`：不生成总览、无前景色和深度损失图。

选择器参数：

- `--size 30x16|59x30|79x40`（默认 `30x16`）
- `--theme light|dark`（默认 `dark`）
- `--fg` / `--bg`：`tc|16|8|16c|8c|none`（`256` 仍可作为 `8` 的别名）
- `--unicode` 或 `--ascii`
- `--style auto|opt|lineart|pixel`
- `--no-default-fg`：无前景色时返回 `mosaic-bgonly`，不依赖终端默认文字颜色

## 历史方法调查 · `large/`

| 文件 | 作用 |
| --- | --- |
| [`large/benchmark.py`](large/benchmark.py) | 计算 30×16 / 59×30 / 79×40 的跨尺寸方法指标，写入 `data/large/metrics.*`。 |
| [`metrics.py`](metrics.py) | 两个 benchmark 共用的 `metric()` / `resize_pair()`。 |

```bash
python tools/large/benchmark.py
```

这是能力矩阵统一之前的方法调查基准，输出只用于复现 [`docs/large-sizes-report.md`](../docs/large-sizes-report.md)；当前 cowfile 的生成、校验和指标都在 `compact/`。早期实验使用的 `tools/large/generate.py` 与 `verify_variants.py` 已随旧文件一起移除。

## 经典线画 · `classic/`

| 文件 | 作用 |
| --- | --- |
| [`classic/fit_ascii.py`](classic/fit_ascii.py) | 用线稿（`--lineart`）或字母表（默认）拟合 30×16 字符画；输出 classic 数据与 `cowfiles/30x16/*/legacy-lineart/`。 |
| [`classic/preview.py`](classic/preview.py) | 由 `data/classic/portrait.txt` + `colors*.json` 渲染 PNG 预览。 |
| [`classic/verify.py`](classic/verify.py) | 校验经典版 mono / color 文件的几何和 ANSI 存在性。 |

```bash
python tools/classic/fit_ascii.py --lineart          # 亮色配色
python tools/classic/fit_ascii.py --lineart --dark   # 暗色配色
python tools/classic/fit_ascii.py --check            # 字体 / 方向表 / 对比度自检
python tools/classic/preview.py [--dark]
python tools/classic/verify.py [--dark]
```

59×30 / 79×40 的 `legacy-lineart` 不需要单独运行 classic 脚本，由 `compact/generate_compact.py` 用同一骨架/PCA 算法生成。

## 文档生成

[`build_readmes.py`](build_readmes.py) 读取各尺寸的 `data/<size>/manifest.json` 和 30×16 的 classic 文件，生成 `cowfiles/` 下 **76 个分类 README**（`cowfiles/README.md`、每个尺寸/主题/方法各一份）。增加或删除变体后重新运行即可：

```bash
python3 tools/build_readmes.py
```

根目录 [`README.md`](../README.md) 以及 `data/`、`previews/`、`docs/`、`assets/` 的 README 是手写的说明文档，不由该脚本生成。
