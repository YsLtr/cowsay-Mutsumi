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
- 30×16 的 `previews/30x16/` 目录还包含总览图与对比图；大尺寸的对比图在 [`compare/`](compare/README.md)。
- 每个方法目录的 README 已经嵌入该方法的全部深度预览，通常不需要手动翻目录。

各尺寸：

- [`30x16/`](30x16/README.md)：当前主交付的逐文件预览、总览图与颜色深度损失图。
- [`59x30/`](59x30/README.md)：59×30 历史实验的逐文件预览。
- [`79x40/`](79x40/README.md)：79×40 历史实验的逐文件预览。
- [`compare/`](compare/README.md)：跨尺寸方法对比图。

渲染说明：

- 30×16 与 59×30 / 79×40 的逐文件预览由字符网格、颜色和字体重新渲染（720×768 或等效比例）；不是终端截图。
- 预览用本机等宽字体（MesloLGS Nerd Font Mono）近似终端显示；Ghostty 用内部 sprite 绘制 Braille / 半块字符，实机字形可能与 Pillow 渲染略有差异。
- 经典线画预览由 [`tools/classic/preview.py`](../tools/classic/preview.py) 生成（Adwaita Mono 40px），尺寸为 728×776。
- 预览**不包含** cowsay 自动生成的气泡和文字；实际终端输出通常更高。

```bash
# 重新生成
python tools/compact/generate_compact.py   # previews/30x16/**
python tools/large/generate.py            # previews/{59x30,79x40}/** + previews/compare/**
python tools/classic/preview.py           # previews/30x16/*/legacy-lineart/portrait-color.png 等
python tools/classic/preview.py --dark
```
