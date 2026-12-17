"""Metrics for the capability matrix of every supported size.

Writes data/<size>/metrics.md and metrics.json.  The light-paper table
compares each profile with the reference illustration; the colour-depth table
compares the 16-bit / 8-bit / ANSI 16 / ANSI 8 versions with the same profile's
truecolor render (so it measures colour loss, not image fidelity).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from skimage import color
from skimage.metrics import structural_similarity as ssim

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import compactlib as cl  # noqa: E402
import textart as ta  # noqa: E402
from metrics import metric, resize_pair  # noqa: E402

WHITE = (255, 255, 255)
DARK = cl.DARK_PAPER


def paper(profile, theme):
    if profile in cl.PROFILES and cl.PROFILES[profile]['theme']:
        return DARK if theme == 'dark' else WHITE
    return WHITE


def img_diff(a: Image.Image, b: Image.Image):
    ag = np.asarray(a.convert('L'), dtype=np.float32)
    bg = np.asarray(b.convert('L'), dtype=np.float32)
    s = float(ssim(ag, bg, data_range=255))
    la = color.rgb2lab(np.asarray(a.convert('RGB'), dtype=np.float32) / 255.0)
    lb = color.rgb2lab(np.asarray(b.convert('RGB'), dtype=np.float32) / 255.0)
    de = np.sqrt(((la - lb) ** 2).sum(axis=2))
    return s, float(de.mean())


def run_size(size: str):
    cols, nrows = cl.SIZES[size]
    # ---------------- light-paper truecolor profile table -----------------
    rows = []
    for profile in cl.PROFILES:
        cand = cl.render_candidate(profile, 'light', 'tc', cols=cols, rows=nrows)
        img = ta.render(cand, paper=WHITE)
        src = ta.image.resize(img.size, Image.LANCZOS)
        m = metric(img, src)
        c512, s512 = resize_pair(img, src)
        n = metric(c512, s512)
        rows.append({'profile': profile, 'native': m, 'norm512': n})
        print(f"{profile:17s} SSIM {m['ssim_l']:.4f} edge {m['ssim_edge']:.4f} "
              f"dE {m['de76_fg']:.2f} | norm {n['ssim_l']:.4f} "
              f"{n['ssim_edge']:.4f} {n['de76_fg']:.2f}")

    # ---------------- colour depth loss vs truecolor ----------------------
    # 16 and 8 are bit depths (16-bit RGB565 / 8-bit 256-colour palette);
    # 16c and 8c are the ANSI palette fallbacks.
    DEPTHS = ('16', '8', '16c', '8c')
    depth_rows = []
    for profile, info in cl.PROFILES.items():
        if not (info['fg'] or info['bg']):
            continue
        themes = (('light', 'dark') if info['theme'] and
                  profile not in cl.LIGHT_ONLY_PROFILES else ('light',))
        for theme in themes:
            tc = ta.render(cl.render_candidate(profile, theme, 'tc',
                                               cols=cols, rows=nrows),
                           paper=paper(profile, theme))
            for depth in DEPTHS:
                q = ta.render(cl.render_candidate(profile, theme, depth,
                                                  cols=cols, rows=nrows),
                              paper=paper(profile, theme))
                s, de = img_diff(q, tc)
                depth_rows.append({'profile': profile, 'theme': theme,
                                   'depth': depth, 'ssim': s, 'de76': de})
    depth_summary = {}
    for depth in DEPTHS:
        vals = [r for r in depth_rows if r['depth'] == depth]
        depth_summary[depth] = {
            'mean_de76': float(np.mean([r['de76'] for r in vals])),
            'max_de76': float(np.max([r['de76'] for r in vals])),
            'mean_ssim': float(np.mean([r['ssim'] for r in vals])),
        }
        print(depth, depth_summary[depth])

    # ---------------- write markdown -------------------------------------
    lines = [
        '| profile | 能力 | SSIM-L | SSIM-E | ΔE76(fg) | 归一化 SSIM | 归一化 SSIM-E | 归一化 ΔE76 |',
        '| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |',
    ]
    for r in rows:
        p = cl.PROFILES[r['profile']]
        cap = ('/'.join(x for x, on in (('fg', p['fg']), ('bg', p['bg'])) if on)
               or 'mono')
        m, n = r['native'], r['norm512']
        lines.append(
            f"| {r['profile']} | {cap} | {m['ssim_l']:.4f} | {m['ssim_edge']:.4f} | "
            f"{m['de76_fg']:.2f} | {n['ssim_l']:.4f} | {n['ssim_edge']:.4f} | "
            f"{n['de76_fg']:.2f} |")
    lines += ['', '颜色深度相对同 profile 真彩色版本的损失（越高越差）：', '',
              '| 深度 | 平均 ΔE76 | 最大 ΔE76 | 平均 SSIM |',
              '| --- | ---: | ---: | ---: |']
    depth_label = {'16': '16-bit (RGB565)', '8': '8-bit (256-colour)',
                   '16c': 'ANSI 16-colour (4-bit)', '8c': 'ANSI 8-colour (3-bit)'}
    for depth in DEPTHS:
        s = depth_summary[depth]
        lines.append(f"| {depth_label[depth]} | {s['mean_de76']:.2f} | {s['max_de76']:.2f} | "
                     f"{s['mean_ssim']:.4f} |")
    lines += ['', '代表 profile 的逐深度 ΔE76（越低越好）：', '',
              '| profile / theme | 16-bit | 8-bit | ANSI 16 色 | ANSI 8 色 |',
              '| --- | ---: | ---: | ---: | ---: |']
    for profile in ('brailleopt-fgbg', 'halfblock-fgbg', 'braille-fg',
                    'ascii-bgonly'):
        info = cl.PROFILES[profile]
        themes = (('light', 'dark') if info['theme'] and
                  profile not in cl.LIGHT_ONLY_PROFILES else ('light',))
        for theme in themes:
            vals = []
            for depth in DEPTHS:
                d = [r for r in depth_rows if r['profile'] == profile
                     and r['theme'] == theme and r['depth'] == depth][0]
                vals.append(f"{d['de76']:.2f}")
            lines.append(f"| {profile} / {theme} | " + ' | '.join(vals) + ' |')
    out = ROOT / 'data' / size
    out.mkdir(parents=True, exist_ok=True)
    (out / 'metrics.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    (out / 'metrics.json').write_text(
        json.dumps({'profiles': rows, 'depth_loss': depth_rows,
                    'depth_summary': depth_summary}, indent=2),
        encoding='utf-8')
    print(f'wrote data/{size}/metrics.md and metrics.json')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sizes', '--size', dest='sizes',
                    default=','.join(cl.SIZES),
                    help='comma separated sizes (default: all)')
    args = ap.parse_args()
    sizes = tuple(dict.fromkeys(
        s.strip().replace('\u00d7', 'x') for s in args.sizes.split(',')
        if s.strip()))
    for size in sizes:
        if size not in cl.SIZES:
            raise SystemExit(f'unknown size: {size}')
    for size in sizes:
        print(f'== {size} ==')
        run_size(size)


if __name__ == '__main__':
    main()
