# previews

所有 PNG 预览与总览图。**目录结构与 [`cowfiles/`](../cowfiles/README.md) 一一对应**：

```text
previews/<size>/<theme>/<method>/<cowfile 同名>.png
```

例如：

```text
cowfiles/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.cow
previews/30x16/dark/brailleopt-fgbg/mutsumi-brailleopt-fgbg-dark-tc.png
```

- 单色文件没有主题后缀，但会生成亮色 / 暗色两张预览：
  `previews/30x16/mono/ascii-mono/mutsumi-ascii-mono-{light,dark}.png`。
- 每个尺寸的目录都包含 `overview-light.png`、`overview-dark.png`、`no-fg*.png`、`depth-loss.png` 和 `bright-target.png`。
- 每个方法目录的 README 已经嵌入该方法的全部深度预览，通常不需要手动翻目录。

各尺寸：

- [`30x16/`](30x16/README.md)：30×16 的逐文件预览与总览图。
- [`59x30/`](59x30/README.md)：59×30 的逐文件预览与总览图。
- [`79x40/`](79x40/README.md)：79×40 的逐文件预览与总览图。
- [`compare/`](compare/README.md)：能力矩阵统一之前的方法调查对照图（历史快照）。

渲染说明：

- 逐文件预览由字符网格、颜色和字体重新渲染（每格 24×48 px）；不是终端截图。
- 预览用本机等宽字体（MesloLGS Nerd Font Mono）近似终端显示；Ghostty 用内部 sprite 绘制 Braille / 半块字符，实机字形可能与 Pillow 渲染略有差异。
- 30×16 经典线画（`legacy-lineart`）预览由 [`tools/classic/preview.py`](../tools/classic/preview.py) 生成（Adwaita Mono 40px），尺寸为 728×776。
- 预览**不包含** cowsay 自动生成的气泡和文字；实际终端输出通常更高。

```bash
# 重新生成
python tools/compact/generate_compact.py    # previews/<size>/**（三种尺寸）
python tools/classic/preview.py             # previews/30x16/*/legacy-lineart/portrait-color.png 等
python tools/classic/preview.py --dark
```
