# previews/79x40

79×40 历史实验的逐文件预览，结构与 [`cowfiles/79x40/`](../../cowfiles/79x40/README.md) 对应：

```text
previews/79x40/<theme>/<method>/<cowfile 同名>.png
```

- `light/`：6 种方法（`braille-opt`、`halfblock`、`braille-bg`、`ascii-bg`、`braille-fg`、`lineart`）。
- `dark/`：5 种方法（没有 `halfblock` 暗色版）。
- `mono/`：2 种方法（`lineart-mono`、`braille-mono`）。
- `light/halfblock/` 额外包含 `-darkpaper.png`，用于查看半块像素画在暗色页面上的效果。

跨尺寸对照见 [`previews/compare/`](../compare/README.md)；`halfblock` 的暗色页面版本只在预览中提供，没有对应的 cowfile。

```bash
python tools/large/generate.py   # 重新生成
```
