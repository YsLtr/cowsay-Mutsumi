"""Shared image-quality metrics for the large-size and 30x16 benchmarks.

Metrics (all against the same crop, rendered at the candidate's real cell
resolution and also normalised to 512 px wide so different grid sizes can be
compared at one viewing size):

* SSIM-L      : structural similarity of luminance.
* SSIM-E      : SSIM of normalised Sobel gradient magnitude (line structure).
* dE76(fg)    : mean CIE76 colour difference over foreground pixels, in Lab.
* norm*       : the same after rescaling candidate and source to 512 px wide.
"""
from __future__ import annotations

import numpy as np
from PIL import Image
from skimage import color, filters
from skimage.metrics import structural_similarity as ssim


def metric(candidate_img: Image.Image, src_img: Image.Image) -> dict:
    a = np.asarray(candidate_img.convert('RGB'), dtype=np.float32)
    b = np.asarray(src_img.convert('RGB'), dtype=np.float32)
    ag = np.asarray(candidate_img.convert('L'), dtype=np.float32)
    bgray = np.asarray(src_img.convert('L'), dtype=np.float32)

    s_l = float(ssim(ag, bgray, data_range=255))

    # "Foreground" = everything that is not the near-white page.
    fgmask = (b.min(axis=2) < 245) | ((b.max(axis=2) - b.min(axis=2)) > 8)

    ea = np.abs(filters.sobel(ag / 255.0))
    eb = np.abs(filters.sobel(bgray / 255.0))
    ea /= max(float(ea.max()), 1e-9)
    eb /= max(float(eb.max()), 1e-9)
    s_e = float(ssim(ea, eb, data_range=1.0))

    smap = ssim(ag, bgray, data_range=255, full=True)[1]
    s_fg = float(smap[fgmask].mean()) if fgmask.any() else 0.0

    lab_a = color.rgb2lab(a / 255.0)
    lab_b = color.rgb2lab(b / 255.0)
    de = np.sqrt(((lab_a - lab_b) ** 2).sum(axis=2))
    de_fg = float(de[fgmask].mean()) if fgmask.any() else 0.0
    de_all = float(de.mean())
    return dict(ssim_l=s_l, ssim_edge=s_e, ssim_fg=s_fg,
                de76_fg=de_fg, de76_all=de_all,
                active=float(fgmask.mean()))


def resize_pair(candidate_img: Image.Image, src_img: Image.Image, width: int = 512):
    w, h = candidate_img.size
    nh = round(width * h / w)
    return (candidate_img.resize((width, nh), Image.LANCZOS),
            src_img.resize((width, nh), Image.LANCZOS))
