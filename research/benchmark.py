"""Quantitative comparison of the candidate character-art renderers.

Metrics (all against the same crop, rendered at the candidate's real cell
resolution and also normalised to 512 px wide so different grid sizes can be
compared at one viewing size):

* SSIM-L      : structural similarity of luminance.
* SSIM-E      : SSIM of normalised Sobel gradient magnitude (line structure).
* dE76(fg)    : mean CIE76 colour difference over foreground pixels, in Lab.
* norm*       : the same after rescaling candidate and source to 512 px wide.

Run with the research venv (Pillow, NumPy, scikit-image, SciPy).  It writes
``metrics.json`` and a Markdown table next to this file.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image
from skimage import color, filters
from skimage.metrics import structural_similarity as ssim

import textart as ta

HERE = Path(__file__).resolve().parent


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


def evaluate(candidate: ta.Candidate) -> dict:
    img = ta.render(candidate)
    src = ta.image.resize(img.size, Image.LANCZOS)
    m = metric(img, src)
    c512, s512 = resize_pair(img, src)
    n = metric(c512, s512)
    out = {
        'mode': candidate.mode,
        'cols': candidate.cols,
        'rows': candidate.rows,
        'dark': candidate.dark,
        'unicode': candidate.unicode,
        'colored': candidate.colored,
        'nonblank_cells': int(sum(ch != ' ' for line in candidate.art for ch in line)),
        'total_cells': candidate.cols * candidate.rows,
        'native': m,
        'norm512': n,
    }
    return out


# Names are chosen to match the filenames produced by generate.py where
# applicable.  The benchmark intentionally uses light-paper renderings so that
# the source crop and the candidate share the same page colour.
CANDIDATES = [
    ('current-lineart-30x16',       'legacy-lineart', 30, 16, False),
    ('current-lineart-30x16-mono',  'lineart-mono',   30, 16, False),
    ('alphabet-30x16',              'alphabet',       30, 16, False),
    ('lineart-59x30',               'lineart',        59, 30, False),
    ('lineart-79x40',               'lineart',        79, 40, False),
    ('lineart-mono-59x30',          'lineart-mono',   59, 30, False),
    ('lineart-mono-79x40',          'lineart-mono',   79, 40, False),
    ('ascii-bg-30x16',              'ascii-bg',       30, 16, False),
    ('ascii-bg-59x30',              'ascii-bg',       59, 30, False),
    ('ascii-bg-79x40',              'ascii-bg',       79, 40, False),
    ('braille-bg-59x30',            'braille-bg',     59, 30, False),
    ('braille-bg-79x40',            'braille-bg',     79, 40, False),
    ('braille-fg-59x30',            'braille-fg',     59, 30, False),
    ('braille-fg-79x40',            'braille-fg',     79, 40, False),
    ('braille-mono-59x30',          'braille-mono',   59, 30, False),
    ('braille-mono-79x40',          'braille-mono',   79, 40, False),
    ('braille-opt-59x30',           'braille-opt',    59, 30, False),
    ('braille-opt-79x40',           'braille-opt',    79, 40, False),
    ('halfblock-59x30',             'halfblock',      59, 30, False),
    ('halfblock-79x40',             'halfblock',      79, 40, False),
]


def main():
    rows = []
    for name, mode, cols, rows_n, dark in CANDIDATES:
        candidate = ta.make_candidate(mode, cols, rows_n, dark=dark)
        data = evaluate(candidate)
        data['name'] = name
        rows.append(data)
        m, n = data['native'], data['norm512']
        print(f"{name:28s} cells={data['total_cells']:5d} "
              f"SSIM={m['ssim_l']:.4f} edge={m['ssim_edge']:.4f} "
              f"dE={m['de76_fg']:5.2f} | norm: "
              f"SSIM={n['ssim_l']:.4f} edge={n['ssim_edge']:.4f} dE={n['de76_fg']:5.2f}")
    (HERE / 'metrics.json').write_text(json.dumps(rows, indent=2, ensure_ascii=False),
                                      encoding='utf-8')
    # Markdown table
    lines = [
        '| 方法 | 网格 | 非空格 | SSIM-L | SSIM-E | ΔE76(fg) | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |',
        '| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |',
    ]
    for d in rows:
        m, n = d['native'], d['norm512']
        lines.append(
            f"| {d['name']} | {d['cols']}×{d['rows']} | {d['nonblank_cells']} | "
            f"{m['ssim_l']:.4f} | {m['ssim_edge']:.4f} | {m['de76_fg']:.2f} | "
            f"{n['ssim_l']:.4f} | {n['ssim_edge']:.4f} | {n['de76_fg']:.2f} |")
    (HERE / 'metrics.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\nwrote metrics.json and metrics.md')


if __name__ == '__main__':
    main()
