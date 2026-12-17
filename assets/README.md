# assets

本目录只存放生成字符画所用的第三方参考图，**不属于 MIT 许可范围**。

| 文件 | 说明 |
| --- | --- |
| [`Mutsumi.jpg`](Mutsumi.jpg) | 参考插画的裁剪输入。角色拟合脚本统一从这里读取，`CROP=(245, 255, 1200, 1228)`（955×973 像素）。 |
| [`Mutsumi_with_textbox.jpeg`](Mutsumi_with_textbox.jpeg) | 带空白气泡的完整参考插画，仅用于 README 展示。 |

- 角色：若叶睦（《BanG Dream!》MyGO!!!!!）。版权归原作者及企划方所有。
- 代码与拟合出的 ASCII 字符画采用 MIT 许可，见根目录 [`LICENSE`](../LICENSE)。
- 更换自己的图片时，把图片放到本目录并修改 `SOURCE` / `CROP`（以及需要时的网格尺寸）：
  - [`tools/classic/fit_ascii.py`](../tools/classic/fit_ascii.py)
  - [`tools/textart.py`](../tools/textart.py)
  - 三种尺寸的网格定义在 [`tools/compact/compactlib.py`](../tools/compact/compactlib.py) 的 `SIZES`。
