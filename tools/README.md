# tools

生成、选择、校验、基准和文档脚本。除特别说明外，命令都从仓库根目录运行；脚本会根据自身位置解析仓库根，不依赖当前目录。

依赖：Python 3 + NumPy + Pillow + scikit-image + SciPy，见根目录 [`requirements.txt`](../requirements.txt)。
例如：

```bash
uv venv /tmp/cowsay-venv --python 3.12
uv pip install --python /tmp/cowsay-venv/bin/python -r requirements.txt
# 之后把下面的 python 换成 /tmp/cowsay-venv/bin/python
```

## 30×16 当前版本 · `compact/`

| 文件 | 作用 |
| --- | --- |
| [`compact/compactlib.py`](compact/compactlib.py) | 30×16 profile 定义、Lab 鲜艳度提升、亮/暗取色、能力矩阵参数。 |
| [`compact/generate_compact.py`](compact/generate_compact.py) | 生成 82 个 cowfile（`cowfiles/30x16/<theme>/<profile>/`）、逐文件预览、总览图和 `data/30x16/manifest.json`。 |
| [`compact/choose.py`](compact/choose.py) | 按终端能力选择文件；打印仓库内的绝对路径。 |
| [`compact/verify_compact.py`](compact/verify_compact.py) | 用真实 `cowsay` / `cowthink` 校验几何与能力断言（mono 无 ESC、fg 无背景 SGR 等）。 |
| [`compact/benchmark_compact.py`](compact/benchmark_compact.py) | 计算 SSIM / ΔE 指标与颜色深度损失，写入 `data/30x16/metrics.*`。 |

```bash
python tools/compact/choose.py --unicode --theme dark --fg tc --bg tc
python tools/compact/generate_compact.py
python tools/compact/verify_compact.py
python tools/compact/benchmark_compact.py
```

选择器参数：

- `--theme light|dark`（默认 `dark`）
- `--fg` / `--bg`：`tc|16|8|16c|8c|none`（`256` 仍可作为 `8` 的别名）
- `--unicode` 或 `--ascii`
- `--style auto|opt|lineart|pixel`
- `--no-default-fg`：无前景色时返回 `mosaic-bgonly`，不依赖终端默认文字颜色

## 59×30 / 79×40 历史实验 · `large/`

| 文件 | 作用 |
| --- | --- |
| [`textart.py`](textart.py) | 共享核心：ASCII 线画、ASCII + 背景、Braille、最优双色 Braille、半块像素画、预览渲染和 cow 写出。 |
| [`large/generate.py`](large/generate.py) | 生成 24 个 59×30 / 79×40 变体、逐文件预览、对比图和 `data/large/manifest.json`。 |
| [`large/verify_variants.py`](large/verify_variants.py) | 用真实 `cowsay` / `cowthink` 校验 24 个变体。 |
| [`large/benchmark.py`](large/benchmark.py) | 计算跨尺寸指标，写入 `data/large/metrics.*`。 |
| [`metrics.py`](metrics.py) | 两个 benchmark 共用的 `metric()` / `resize_pair()`。 |

```bash
python tools/large/generate.py
python tools/large/verify_variants.py
python tools/large/benchmark.py
```

这些是大尺寸历史实验，不是当前推荐；方法背景见 [`docs/large-sizes-report.md`](../docs/large-sizes-report.md)。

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

## 文档生成

[`build_readmes.py`](build_readmes.py) 读取 `data/` 下的 manifest 和 classic 文件，生成 `cowfiles/` 下 **57 个分类 README**（尺寸、主题、方法各一份，加上 `cowfiles/README.md`）。增加或删除变体后重新运行即可：

```bash
python3 tools/build_readmes.py
```

根目录 [`README.md`](../README.md) 以及 `data/`、`previews/`、`docs/`、`assets/` 的 README 是手写的说明文档，不由该脚本生成。
