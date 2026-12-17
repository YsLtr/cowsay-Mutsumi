# previews/compare

能力矩阵统一之前、大尺寸方法调查阶段留下的跨尺寸对照图（历史快照）。这些图不对应某个当前 cowfile，也不会被当前生成器重绘；当前每个尺寸的逐文件预览与总览见 [`previews/`](../README.md)。

| 文件 | 内容 |
| --- | --- |
| [`compare-light.png`](compare-light.png) | 亮色页面：参考图、30×16 经典线画、79×40 的 `ascii-bg` / `braille-bg` / `braille-opt` / `halfblock`。 |
| [`compare-dark.png`](compare-dark.png) | 暗色页面：30×16 经典线画与 79×40 的 `lineart` / `ascii-bg` / `braille-bg` / `braille-opt` / `halfblock`。 |
| [`compare-59x30-dark.png`](compare-59x30-dark.png) | 暗色页面：30×16 基线、59×30 的 `ascii-bg` / `braille-bg` / `braille-opt` / `halfblock` / `lineart`。 |

图中的旧方法名称现在对应能力矩阵的 profile：`lineart` → `ascii-fg` / `legacy-lineart`，`ascii-bg` → `ascii-fgbg`，`braille-bg` → `braille-fgbg`，`braille-opt` → `brailleopt-fgbg`，`halfblock` → `halfblock-fgbg`。方法与指标说明见 [`docs/large-sizes-report.md`](../../docs/large-sizes-report.md)。
