"""Core image-to-text-art experiments for cowsay-Mutsumi.

The original project fits one ASCII glyph per 2:1 terminal cell with a
skeleton/PCA line-art solver.  This module keeps that solver as the baseline
and adds three families that trade compatibility for fidelity:

* ``ascii-bg``   -- same 7-bit ASCII line-art glyphs, but every cell also gets
                    a truecolor background sampled from the fill colour.
* ``braille-*``  -- Unicode Braille (2x4 dots per cell) for a much finer line
                    drawing, optionally with truecolor foreground/background.
* ``halfblock``  -- Unicode half blocks (1x2 truecolor pixels per cell), the
                    highest-fidelity "character" rendering.

Everything is deterministic and only needs Pillow, NumPy, scikit-image and
SciPy.  The module doubles as a small library for the benchmark and for the
cowfile generator.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional
from functools import lru_cache
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import label
from skimage import color, filters
from skimage.morphology import remove_small_objects, skeletonize

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'assets' / 'Mutsumi.jpg'
CROP = (245, 255, 1200, 1228)

# The user's terminal is Ghostty with MesloLGS Nerd Font Mono.  Ghostty draws
# Braille and block characters with internal sprites, so the preview font only
# needs to be a reasonable approximation for ASCII glyphs.
FONT_PATH = '/usr/share/fonts/TTF/MesloLGSNerdFontMono-Regular.ttf'
FONT_SIZE = 40
CELL_W, CELL_H = 24, 48  # preview cell in pixels, 2:1 like a terminal cell
LUMA = np.array([0.299, 0.587, 0.114])
DARK_PAPER = (30, 30, 30)  # project's dark-terminal assumption (#1e1e1e)

# ---------------------------------------------------------------------------
# Source and masks
# ---------------------------------------------------------------------------
image = Image.open(SOURCE).convert('RGB').crop(CROP)
rgb = np.asarray(image)
gray = np.asarray(image.convert('L'), dtype=np.float32)
H, W = gray.shape

# Exterior paper: a connected near-white, low-chroma region touching the crop
# border.  White highlights inside the eyes/face are enclosed by outlines and
# stay part of the character.
def _exterior_mask() -> np.ndarray:
    mn, mx = rgb.min(axis=2), rgb.max(axis=2)
    candidate = (mn >= 245) & ((mx - mn) <= 8)
    labels, _ = label(candidate)
    border = (set(labels[0, :]) | set(labels[-1, :]) |
              set(labels[:, 0]) | set(labels[:, -1]))
    border.discard(0)
    if not border:
        return np.zeros(candidate.shape, dtype=bool)
    return np.isin(labels, list(border))


EXT = _exterior_mask()
INTERIOR = ~EXT

# Dark ink (thick outlines, bow, dark pupils).
D = remove_small_objects(gray < 170, max_size=30)
# Color-aware edge map: catches blush, eye highlights and boundaries between
# two light fills that a luminance threshold misses.
_lab = color.rgb2lab(rgb)
_edge = np.max([np.abs(filters.sobel(_lab[:, :, i])) for i in range(3)], axis=0)
E = remove_small_objects(_edge > max(1.5, np.percentile(_edge, 80)), max_size=10)

SK_D = skeletonize(D)
SK_E = skeletonize(E)

LB = [0x01, 0x02, 0x04, 0x40]   # left column dots, top -> bottom
RB = [0x08, 0x10, 0x20, 0x80]   # right column dots, top -> bottom


# ---------------------------------------------------------------------------
# Baseline pure-ASCII line art (same algorithm as fit_ascii.py --lineart)
# ---------------------------------------------------------------------------
def straight_glyph(angle: float, low: bool) -> str:
    if angle < 22.5 or angle > 157.5:
        return '_' if low else '-'
    if angle < 67.5:
        return '\\'
    if angle < 112.5:
        return '|'
    return '/'


def cell_glyph(sx, sy, cell_w, cell_h, density,
               aspect=2.0, curve=25.0) -> Optional[str]:
    """Pick one glyph for a cell from its skeleton pixels (cells are 2:1)."""
    if len(sx) < 2:
        return None
    fx = (sx + 0.5) / cell_w
    fy = (sy + 0.5) / cell_h
    pts = np.column_stack([fx, fy * aspect])
    centred = pts - pts.mean(axis=0)
    values, vectors = np.linalg.eigh(centred.T @ centred / len(pts))
    axis = vectors[:, int(np.argmax(values))]
    elongation = float(np.sqrt(values.max() / (values.min() + 1e-9)))
    angle = np.degrees(np.arctan2(axis[1], axis[0]))

    if len(sx) < 4:                      # stray skeleton hair: not a stroke
        return 'o' if density > 0.55 else None
    if elongation < 1.2:
        return 'o' if density > 0.06 else None
    if elongation < 1.35:
        return straight_glyph(angle % 180.0, fy.mean() > 0.55)

    order = pts @ axis
    halves = np.argsort(order)
    first, second = halves[:len(halves) // 2], halves[len(halves) // 2:]
    half_angles = []
    for subset in (first, second):
        if len(subset) < 3:
            return straight_glyph(angle % 180.0, fy.mean() > 0.55)
        part = pts[subset] - pts[subset].mean(axis=0)
        vals, vecs = np.linalg.eigh(part.T @ part / len(subset))
        direction = vecs[:, int(np.argmax(vals))]
        if direction @ axis < 0:
            direction = -direction
        half_angles.append(np.degrees(np.arctan2(direction[1], direction[0])))
    delta = (half_angles[1] - half_angles[0] + 90.0) % 180.0 - 90.0
    if abs(delta) > curve:
        return ')' if delta > 0 else '('
    return straight_glyph(angle % 180.0, fy.mean() > 0.55)


def lineart_art(cols: int, rows: int) -> list[str]:
    """Skeleton + per-cell PCA line art, one glyph per terminal cell."""
    cell_w, cell_h = W / cols, H / rows
    grid = []
    for r in range(rows):
        line = []
        y0, y1 = int(r * cell_h), int((r + 1) * cell_h)
        for c in range(cols):
            x0, x1 = int(c * cell_w), int((c + 1) * cell_w)
            sy, sx = np.nonzero(SK_D[y0:y1, x0:x1])
            glyph = None
            if len(sx) >= 2:
                glyph = cell_glyph(sx, sy, cell_w, cell_h,
                                   float(D[y0:y1, x0:x1].mean()))
            line.append(glyph or ' ')
        grid.append(''.join(line))
    return grid


# ---------------------------------------------------------------------------
# Colour sampling
# ---------------------------------------------------------------------------
def colors_current(cols: int, rows: int) -> list[list[tuple[int, int, int]]]:
    """The original project's colour sampling: darkest 25% of non-paper ink."""
    cw, ch = W / cols, H / rows
    out = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            cell = rgb[y0:y1, x0:x1].reshape(-1, 3)
            page = cell.min(axis=1) >= 240
            fill = cell[~page]
            if len(fill):
                luma = fill @ LUMA
                stroke = fill[luma <= np.percentile(luma, 25)]
                col = tuple(int(v) for v in np.median(stroke, axis=0))
            else:
                col = (120, 130, 110)
            row.append(col)
        out.append(row)
    return out


def colors_ink(cols: int, rows: int, mask: Optional[np.ndarray] = None) -> list[list[tuple[int, int, int]]]:
    """Median colour of the ink mask in each cell (stable against fill)."""
    if mask is None:
        mask = D
    cw, ch = W / cols, H / rows
    out = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            cell = rgb[y0:y1, x0:x1].reshape(-1, 3)
            m = mask[y0:y1, x0:x1].ravel()
            ink = cell[m]
            row.append(tuple(int(v) for v in np.median(ink, axis=0)) if len(ink)
                       else (30, 45, 30))
        out.append(row)
    return out


def fill_colors(cols: int, rows: int, mask: Optional[np.ndarray] = None,
                opaque_threshold: float = 0.2):
    """Per-cell background fill median, with interior cutout (None = paper)."""
    if mask is None:
        mask = D
    cw, ch = W / cols, H / rows
    bg = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            it = INTERIOR[y0:y1, x0:x1].ravel()
            cell = rgb[y0:y1, x0:x1].reshape(-1, 3)
            m = mask[y0:y1, x0:x1].ravel()
            if it.mean() < opaque_threshold:
                row.append(None)
                continue
            fill = cell[it & ~m]
            if len(fill) == 0:
                fill = cell[it]
            row.append(tuple(int(v) for v in np.median(fill, axis=0)))
        bg.append(row)
    return bg


def saturate(rgb_col, factor: float):
    """Push channels away from their luma, keeping hue (the original dark-mode trick)."""
    c = np.asarray(rgb_col, dtype=np.float64)
    luma = float(c @ LUMA)
    return tuple(int(v) for v in np.clip(luma + factor * (c - luma), 0, 255))


def colors_wash(cols: int, rows: int, sat: float = 2.2):
    """The original project's dark-mode line colour: the light wash beside the ink.

    A dark terminal already supplies the dark contour, so the strokes should be
    drawn in the light fill colour and lifted until they reach 4.5:1.
    """
    cw, ch = W / cols, H / rows
    out = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            cell = rgb[y0:y1, x0:x1].reshape(-1, 3)
            page = cell.min(axis=1) >= 240
            fill = cell[~page]
            if len(fill):
                luma = fill @ LUMA
                wash = fill[luma >= np.percentile(luma, 60)]
                col = ensure_contrast(saturate(np.median(wash, axis=0), sat),
                                      DARK_PAPER)
            else:
                col = (120, 130, 110)
            row.append(tuple(int(v) for v in col))
        out.append(row)
    return out


# ---------------------------------------------------------------------------
# Baseline alphabet mode (kept for the benchmark; now with a usable font)
# ---------------------------------------------------------------------------
ALPHABET = ''.join(dict.fromkeys(
    " .,'`-_:;~^\"=+*<>/\\|()[]{}!?"
    'iljtfIrxvzkcsaenuod'
    'ABCDEFGHJKLMPQRSTUVWXYZ'
    '0123456789$&@#%'
))
RES = 8


def coverage(patch: np.ndarray) -> np.ndarray:
    small = Image.fromarray(patch, 'L').resize((RES, RES), Image.BILINEAR)
    return np.asarray(small, dtype=np.float32).ravel() / 255.0


def glyph_atlas(cell_w: float, cell_h: float):
    px_w, px_h = int(round(cell_w)), int(round(cell_h))
    font = ImageFont.truetype(FONT_PATH,
                              min(int(px_w / 0.6), int(px_h * 0.8)))
    chars, vectors = [], []
    for ch in ALPHABET:
        canvas = Image.new('L', (px_w, px_h), 0)
        if ch != ' ':
            ImageDraw.Draw(canvas).text((0, 0), ch, fill=255, font=font)
        chars.append(ch)
        vectors.append(coverage(np.asarray(canvas)))
    return chars, np.array(vectors)


def alphabet_art(cols: int, rows: int) -> list[str]:
    cw, ch = W / cols, H / rows
    chars, vectors = glyph_atlas(cw, ch)
    shaped = vectors / (np.linalg.norm(vectors, axis=1, keepdims=True) + 1e-9)
    grid = []
    for r in range(rows):
        line = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            g = gray[y0:y1, x0:x1]
            dark = np.clip((255.0 - g - 45.0) / 150.0, 0.0, 1.0)
            if dark.sum() < 1.5:
                line.append(' ')
                continue
            wanted = coverage((dark * 255).astype(np.uint8))
            wanted /= np.linalg.norm(wanted) + 1e-9
            cost = ((shaped - wanted) ** 2).sum(axis=1) + 0.9 * vectors.mean(axis=1)
            line.append(chars[int(np.argmin(cost))])
        grid.append(''.join(line))
    return grid


# ---------------------------------------------------------------------------
# Braille 2x4 dots
# ---------------------------------------------------------------------------
def braille_art(cols: int, rows: int, threshold: float = 0.4,
                opaque_threshold: float = 0.2):
    """Return art, fg, bg.

    The binary mask is downsampled to a 2*cols x 4*rows dot grid with area
    averaging.  A dot is printed when its coverage exceeds ``threshold``.
    """
    mask = D | E
    cov = np.asarray(
        Image.fromarray((mask * 255).astype(np.uint8)).resize((cols * 2, rows * 4), Image.BOX),
        dtype=np.float32) / 255.0
    dots = cov > threshold
    cw, ch = W / cols, H / rows
    art, fg, bg = [], [], []
    for r in range(rows):
        line, frow, brow = [], [], []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            bits = 0
            for dy in range(4):
                for dx in range(2):
                    if dots[r * 4 + dy, c * 2 + dx]:
                        bits |= (LB if dx == 0 else RB)[dy]
            x0, x1 = int(c * cw), int((c + 1) * cw)
            cell = rgb[y0:y1, x0:x1].reshape(-1, 3)
            m = mask[y0:y1, x0:x1].ravel()
            it = INTERIOR[y0:y1, x0:x1].ravel()
            ink = cell[m]
            fill = cell[it & ~m]
            f = tuple(int(v) for v in np.median(ink, axis=0)) if len(ink) else (30, 45, 30)
            if it.mean() >= opaque_threshold:
                if len(fill) == 0:
                    fill = cell[it]
                b = tuple(int(v) for v in np.median(fill, axis=0))
            else:
                b = None
            line.append(chr(0x2800 + bits) if bits else ' ')
            frow.append(f)
            brow.append(b)
        art.append(''.join(line))
        fg.append(frow)
        bg.append(brow)
    return art, fg, bg


# 256 possible Braille patterns, row-major over the 4x2 dot matrix.
# M[pattern, subpixel] == 1 means that subpixel is a dot.
def _braille_pattern_matrix() -> np.ndarray:
    m = np.zeros((256, 8), dtype=np.float32)
    for p in range(256):
        for r in range(4):
            for c in range(2):
                bit = (LB if c == 0 else RB)[r]
                if p & bit:
                    m[p, r * 2 + c] = 1.0
    return m


_BRAILLE_M = _braille_pattern_matrix()
_BRAILLE_ON = _BRAILLE_M.sum(axis=1)


def braille_opt_art(cols: int, rows: int, dot_penalty: float = 1.0,
                    opaque_threshold: float = 0.5, source_image=None,
                    interior_mask=None):
    """Per-cell optimal two-colour Braille encoding.

    Every cell is downsampled to its 2x4 Braille subpixels.  For each of the
    256 dot patterns we solve the optimal foreground/background colours (the
    per-group means) and keep the pattern with the smallest squared RGB error.
    A small per-dot penalty discourages dense dot patterns; because real
    Braille glyphs do not fill the whole subpixel, this regulariser matters a
    lot (1.0 is a good value for this illustration).

    This is the most faithful character-only method in this study, at the cost
    of looking more like a dot-matrix photograph than a hand-drawn outline.
    """
    src_image = image if source_image is None else source_image
    inter = INTERIOR if interior_mask is None else interior_mask
    small = np.asarray(src_image.resize((cols * 2, rows * 4), Image.BOX),
                       dtype=np.float32)
    # (rows, cols, 4, 2, 3) -> (cell, 8 subpixels, rgb)
    p = (small.reshape(rows, 4, cols, 2, 3)
         .transpose(0, 2, 1, 3, 4)
         .reshape(rows * cols, 8, 3))
    total = p.sum(axis=1)                         # (N, 3)
    sq = (p * p).sum(axis=2)                      # (N, 8)
    total_sq = sq.sum(axis=1)                     # (N,)
    m = _BRAILLE_M
    sum_on = np.einsum('mp,npc->nmc', m, p)       # (N, 256, 3)
    sum_on_sq = np.einsum('mp,np->nm', m, sq)     # (N, 256)
    n_on = _BRAILLE_ON[None, :, None]             # (1, 256, 1)
    n_off = 8.0 - n_on
    fg = sum_on / np.maximum(n_on, 1.0)
    sum_off = total[:, None, :] - sum_on
    bg = sum_off / np.maximum(n_off, 1.0)
    err = np.where(n_on[:, :, 0] > 0,
                   sum_on_sq - np.maximum(n_on[:, :, 0], 1.0) * (fg * fg).sum(axis=2),
                   0.0)
    err += np.where(n_off[:, :, 0] > 0,
                    (total_sq[:, None] - sum_on_sq) -
                    np.maximum(n_off[:, :, 0], 1.0) * (bg * bg).sum(axis=2),
                    0.0)
    err += dot_penalty * _BRAILLE_ON[None, :]
    best = np.argmin(err, axis=1)                 # (N,)

    ic = np.asarray(
        Image.fromarray((inter * 255).astype(np.uint8))
        .resize((cols, rows), Image.BOX), dtype=np.float32) / 255.0
    art, fg_rows, bg_rows = [], [], []
    for r in range(rows):
        line, frow, brow = [], [], []
        for c in range(cols):
            i = r * cols + c
            pattern = int(best[i])
            f = tuple(int(max(0, min(255, round(v)))) for v in fg[i, pattern])
            b = tuple(int(max(0, min(255, round(v)))) for v in bg[i, pattern])
            if pattern == 0:
                ch = ' '
            else:
                ch = chr(0x2800 + pattern)
            if pattern == 255:
                # The model assumes a full cell; make the gaps blend with the dots.
                b = f
            if ic[r, c] < opaque_threshold:
                b = None
            line.append(ch)
            frow.append(f)
            brow.append(b)
        art.append(''.join(line))
        fg_rows.append(frow)
        bg_rows.append(brow)
    return art, fg_rows, bg_rows


# ---------------------------------------------------------------------------
# Half-block truecolor (1x2 pixels per cell)
# ---------------------------------------------------------------------------
def halfblock_art(cols: int, rows: int, cutout: bool = True,
                  opaque_threshold: float = 0.5, source_image=None,
                  interior_mask=None):
    """Return art, fg, bg: upper/lower pixel colours, or just one half.

    Character semantics (also what Ghostty's internal sprites implement):
      both opaque  -> U+2580 fg=top, bg=bottom
      top only     -> U+2580 fg=top, transparent bottom
      bottom only  -> U+2584 fg=bottom, transparent top
      neither      -> space
    """
    # BOX (area average) proved more faithful than LANCZOS/BILINEAR for this
    # flat-colour illustration (no ringing halos at colour boundaries).
    src_image = image if source_image is None else source_image
    inter = INTERIOR if interior_mask is None else interior_mask
    small = np.asarray(src_image.resize((cols, 2 * rows), Image.BOX), dtype=np.uint8)
    ic = np.asarray(
        Image.fromarray((inter * 255).astype(np.uint8)).resize((cols, 2 * rows), Image.BOX),
        dtype=np.float32) / 255.0
    op = ic > opaque_threshold if cutout else np.ones((2 * rows, cols), dtype=bool)
    art, fg, bg = [], [], []
    for r in range(rows):
        line, frow, brow = [], [], []
        for c in range(cols):
            top, bottom = small[2 * r, c], small[2 * r + 1, c]
            ot, ob = bool(op[2 * r, c]), bool(op[2 * r + 1, c])
            if ot and ob:
                line.append('\u2580')
                frow.append(tuple(int(v) for v in top))
                brow.append(tuple(int(v) for v in bottom))
            elif ot:
                line.append('\u2580')
                frow.append(tuple(int(v) for v in top))
                brow.append(None)
            elif ob:
                line.append('\u2584')
                frow.append(tuple(int(v) for v in bottom))
                brow.append(None)
            else:
                line.append(' ')
                frow.append(None)
                brow.append(None)
        art.append(''.join(line))
        fg.append(frow)
        bg.append(brow)
    return art, fg, bg


# ---------------------------------------------------------------------------
# Contrast helpers (same WCAG logic as the original project)
# ---------------------------------------------------------------------------
def rel_luminance(rgb_col) -> float:
    c = np.asarray(rgb_col, dtype=np.float64) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return float(c @ np.array([0.2126, 0.7152, 0.0722]))


def ensure_contrast(rgb_col, bg_rgb, min_ratio: float = 4.5):
    """Lighten toward white until contrast against a dark background passes."""
    bg = rel_luminance(bg_rgb)
    want = min_ratio * (bg + 0.05) - 0.05
    if rel_luminance(rgb_col) >= want:
        return tuple(int(v) for v in rgb_col)
    low, high = 0.0, 1.0
    for _ in range(24):
        mid = (low + high) / 2
        trial = np.asarray(rgb_col, dtype=np.float64) + mid * (255.0 - np.asarray(rgb_col, dtype=np.float64))
        low, high = (mid, high) if rel_luminance(trial) < want else (low, mid)
    return tuple(int(np.ceil(v)) for v in
                 np.asarray(rgb_col, dtype=np.float64) +
                 high * (255.0 - np.asarray(rgb_col, dtype=np.float64)))


def ensure_contrast_dark(rgb_col, min_ratio: float = 4.5):
    return ensure_contrast(rgb_col, DARK_PAPER, min_ratio)


# ---------------------------------------------------------------------------
# Candidate assembly
# ---------------------------------------------------------------------------
@dataclass
class Candidate:
    name: str
    mode: str
    cols: int
    rows: int
    dark: bool
    art: list[str]
    fg: list[list[Optional[tuple[int, int, int]]]]
    bg: list[list[Optional[tuple[int, int, int]]]]
    kind: str = 'text'        # 'text' or 'halfblock'
    colored: bool = False
    unicode: bool = False
    meta: dict = field(default_factory=dict)

    def padded_art(self) -> list[str]:
        return [line.ljust(self.cols)[:self.cols] for line in self.art]


def _blank(cols: int, rows: int):
    return [[None] * cols for _ in range(rows)]


def make_candidate(mode: str, cols: int, rows: int, dark: bool = False,
                   dot_threshold: Optional[float] = None) -> Candidate:
    if mode == 'lineart':
        art = lineart_art(cols, rows)
        fg = colors_wash(cols, rows) if dark else colors_ink(cols, rows)
        bg = _blank(cols, rows)
        return Candidate(f'lineart-{cols}x{rows}' + ('-dark' if dark else ''),
                         mode, cols, rows, dark, art, fg, bg,
                         kind='text', colored=True, unicode=False)
    if mode == 'lineart-mono':
        art = lineart_art(cols, rows)
        return Candidate(f'lineart-mono-{cols}x{rows}', mode, cols, rows, dark,
                         art, _blank(cols, rows), _blank(cols, rows),
                         kind='text', colored=False, unicode=False)
    if mode == 'legacy-lineart':
        art = lineart_art(cols, rows)
        return Candidate(f'legacy-lineart-{cols}x{rows}', mode, cols, rows, dark,
                         art, colors_current(cols, rows), _blank(cols, rows),
                         kind='text', colored=True, unicode=False)
    if mode == 'alphabet':
        art = alphabet_art(cols, rows)
        fg = colors_wash(cols, rows) if dark else colors_ink(cols, rows)
        return Candidate(f'alphabet-{cols}x{rows}' + ('-dark' if dark else ''),
                         mode, cols, rows, dark, art, fg, _blank(cols, rows),
                         kind='text', colored=True, unicode=False)
    if mode == 'ascii-bg':
        art = lineart_art(cols, rows)
        fg = colors_ink(cols, rows)
        bg = fill_colors(cols, rows, D)
        if dark:
            # Only glyphs standing on the terminal paper need to be lifted.  A
            # glyph over a light sampled fill already has contrast there.
            fg = [[(ensure_contrast_dark(fg[y][x]) if bg[y][x] is None and art[y][x] != ' '
                   else fg[y][x]) for x in range(cols)] for y in range(rows)]
        return Candidate(f'ascii-bg-{cols}x{rows}' + ('-dark' if dark else ''),
                         mode, cols, rows, dark, art, fg, bg,
                         kind='text', colored=True, unicode=False)
    if mode in ('braille-bg', 'braille-fg', 'braille-mono'):
        threshold = dot_threshold if dot_threshold is not None else (0.4 if mode == 'braille-bg' else 0.2)
        art, fg, bg = braille_art(cols, rows, threshold=threshold)
        if mode == 'braille-fg':
            bg = _blank(cols, rows)
            if dark:
                fg = colors_wash(cols, rows)
            return Candidate(f'braille-fg-{cols}x{rows}' + ('-dark' if dark else ''),
                             mode, cols, rows, dark, art, fg, bg,
                             kind='text', colored=True, unicode=True)
        if mode == 'braille-mono':
            return Candidate(f'braille-mono-{cols}x{rows}', mode, cols, rows, False,
                             art, _blank(cols, rows), _blank(cols, rows),
                             kind='text', colored=False, unicode=True)
        if dark:
            fg = [[(ensure_contrast_dark(fg[y][x]) if bg[y][x] is None and art[y][x] != ' '
                   else fg[y][x]) for x in range(cols)] for y in range(rows)]
        return Candidate(f'braille-bg-{cols}x{rows}' + ('-dark' if dark else ''),
                         mode, cols, rows, dark, art, fg, bg,
                         kind='text', colored=True, unicode=True)
    if mode == 'braille-opt':
        art, fg, bg = braille_opt_art(cols, rows)
        if dark:
            fg = [[(ensure_contrast_dark(fg[y][x]) if bg[y][x] is None and art[y][x] != ' '
                   else fg[y][x]) for x in range(cols)] for y in range(rows)]
        return Candidate(f'braille-opt-{cols}x{rows}' + ('-dark' if dark else ''),
                         mode, cols, rows, dark, art, fg, bg,
                         kind='text', colored=True, unicode=True)
    if mode == 'halfblock':
        art, fg, bg = halfblock_art(cols, rows)
        return Candidate(f'halfblock-{cols}x{rows}', mode, cols, rows, False,
                         art, fg, bg, kind='halfblock', colored=True, unicode=True)
    raise ValueError(f'unknown mode: {mode}')


# ---------------------------------------------------------------------------
# Rendering for previews and metrics
# ---------------------------------------------------------------------------
def default_ink(paper) -> tuple[int, int, int]:
    # For monochrome art on a light paper use black; on dark paper use near-white.
    return (230, 230, 230) if rel_luminance(paper) < 0.2 else (0, 0, 0)


def render(candidate: Candidate, paper=(255, 255, 255),
           cell_w: int = CELL_W, cell_h: int = CELL_H,
           font_size: int = FONT_SIZE) -> Image.Image:
    cols, rows = candidate.cols, candidate.rows
    img = Image.new('RGB', (cols * cell_w, rows * cell_h), paper)
    draw = ImageDraw.Draw(img)
    art = candidate.padded_art()
    if candidate.kind == 'halfblock':
        # Draw the cell semantics directly: this matches Ghostty's internal
        # sprites better than Pillow's block glyph metrics.
        for y in range(rows):
            for x in range(cols):
                ch = art[y][x]
                if ch == ' ':
                    continue
                f = candidate.fg[y][x]
                b = candidate.bg[y][x]
                if ch == '\u2580':
                    draw.rectangle([x * cell_w, y * cell_h, (x + 1) * cell_w, y * cell_h + cell_h // 2], fill=f)
                    if b is not None:
                        draw.rectangle([x * cell_w, y * cell_h + cell_h // 2, (x + 1) * cell_w, (y + 1) * cell_h], fill=b)
                elif ch == '\u2584':
                    draw.rectangle([x * cell_w, y * cell_h + cell_h // 2, (x + 1) * cell_w, (y + 1) * cell_h], fill=f)
                    if b is not None:
                        draw.rectangle([x * cell_w, y * cell_h, (x + 1) * cell_w, y * cell_h + cell_h // 2], fill=b)
        return img
    font = ImageFont.truetype(FONT_PATH, font_size)
    ink = default_ink(paper)
    for y in range(rows):
        for x in range(cols):
            if candidate.bg[y][x] is not None:
                draw.rectangle([x * cell_w, y * cell_h, (x + 1) * cell_w, (y + 1) * cell_h],
                               fill=candidate.bg[y][x])
            ch = art[y][x]
            if ch != ' ':
                f = candidate.fg[y][x] or ink
                draw.text((x * cell_w + 2, y * cell_h), ch, fill=f, font=font)
    return img


# ---------------------------------------------------------------------------
# ANSI cowfile writer
# ---------------------------------------------------------------------------
ANSI16_RGB = np.array([
    (0, 0, 0), (128, 0, 0), (0, 128, 0), (128, 128, 0),
    (0, 0, 128), (128, 0, 128), (0, 128, 128), (192, 192, 192),
    (128, 128, 128), (255, 0, 0), (0, 255, 0), (255, 255, 0),
    (0, 0, 255), (255, 0, 255), (0, 255, 255), (255, 255, 255),
], dtype=np.float32)
ANSI8_RGB = ANSI16_RGB[:8]


def _xterm256_palette() -> np.ndarray:
    colors = [tuple(int(v) for v in c) for c in ANSI16_RGB]
    levels = (0, 95, 135, 175, 215, 255)
    for r in levels:
        for g in levels:
            for b in levels:
                colors.append((r, g, b))
    for i in range(24):
        v = 8 + 10 * i
        colors.append((v, v, v))
    return np.array(colors, dtype=np.float32)


XTERM256_RGB = _xterm256_palette()
# The lower 16 xterm entries are the terminal's theme-dependent ANSI palette.
# An 8-bit (256-colour) variant should look the same on every terminal, so it
# quantises against the 240 deterministic entries 16..255 only.  This is the
# "240-colour mode" recommended by chafa for the same reason.
XTERM240_RGB = XTERM256_RGB[16:]
XTERM_INDEX_BASE = 16

# Depth suffixes in this project mean bit depths, not ANSI palette sizes:
#   16 = 16-bit RGB565, 8 = 8-bit (xterm 256-colour palette),
#   16c = 4-bit ANSI 16-colour palette, 8c = 3-bit ANSI 8-colour palette.
PALETTES = {
    '8': XTERM240_RGB,
    '16c': ANSI16_RGB,
    '8c': ANSI8_RGB,
}
# CIELAB coordinates of each palette, used for perceptual nearest-colour
# matching.  RGB Euclidean distance collapses pastel greens to grey; Lab
# distance keeps hue/chroma differences better.
PALETTE_LAB = {
    name: color.rgb2lab(palette.astype(np.float64) / 255.0)
    for name, palette in PALETTES.items()
}
COLOR_MODES = ('none', '8c', '16c', '8', '16', 'tc')


def rgb_to_lab(rgb_col) -> np.ndarray:
    """sRGB tuple -> CIELAB (D65) 3-vector."""
    rgb = np.asarray(rgb_col, dtype=np.float64).reshape(1, 1, 3) / 255.0
    return color.rgb2lab(rgb).reshape(3)


def _quantize_channel(value, levels: int) -> int:
    """Round one 8-bit channel to ``levels`` evenly spaced values."""
    value = max(0, min(255, int(value)))
    return int(round(round(value * (levels - 1) / 255.0) * 255.0 / (levels - 1)))


def quantize_rgb565(rgb_col):
    """Quantise RGB to 16-bit RGB565 and return the 8-bit RGB values.

    The terminal still receives 24-bit SGR values (there is no 16-bit SGR
    sequence); the values are simply restricted to 32/64/32 levels so the
    rendered colour depth is exactly 16 bit.
    """
    if rgb_col is None:
        return None
    r, g, b = (int(v) for v in rgb_col)
    return (_quantize_channel(r, 32), _quantize_channel(g, 64),
            _quantize_channel(b, 32))


def palette_distances(rgb_col, mode: str, chroma_weight: float = 0.0):
    """Perceptual distances to every palette entry.

    The base metric is CIELAB ΔE76.  For the 8-bit xterm cube, a small
    extra term on the chroma difference stops pastel greens from collapsing
    to a lighter cream/grey entry; the actual weighted mismatch is tiny
    (see docs/capability-matrix-report.md), while hue and colourfulness survive better.
    Set ``chroma_weight=0`` for a plain ΔE76 nearest-colour mapping.
    """
    lab = rgb_to_lab(rgb_col)
    palette_lab = PALETTE_LAB[mode]
    distance = np.sqrt(((palette_lab - lab) ** 2).sum(axis=1))
    if chroma_weight:
        target_chroma = float(np.hypot(lab[1], lab[2]))
        palette_chroma = np.hypot(palette_lab[:, 1], palette_lab[:, 2])
        distance = distance + chroma_weight * np.abs(palette_chroma - target_chroma)
    return distance


@lru_cache(maxsize=16384)
def _nearest_palette_index(rgb_tuple, mode: str) -> int:
    return int(np.argmin(palette_distances(rgb_tuple, mode)))


def escape_art_char(ch: str) -> str:
    """Escape Perl heredoc metacharacters, exactly as the original generator."""
    return ch.replace('\\', '\\\\').replace('$', '\\$').replace('@', '\\@')


def quantize_color(rgb_col, mode: str):
    """Return a colour representation for a colour-capability mode.

    ``tc`` keeps the RGB tuple; ``16`` returns the RGB565-quantised tuple;
    ``8``/``16c``/``8c`` return a palette index; ``none`` returns None (use
    the terminal default).  Palette matching is nearest in CIELAB, never a
    spatial dither.
    """
    if mode not in COLOR_MODES:
        raise ValueError(f'unknown colour mode: {mode}')
    if mode == 'none' or rgb_col is None:
        return None
    if mode == 'tc':
        return tuple(int(v) for v in rgb_col)
    if mode == '16':
        return quantize_rgb565(rgb_col)
    rgb_tuple = tuple(int(v) for v in rgb_col)
    return _nearest_palette_index(rgb_tuple, mode)


def palette_rgb(value, mode: str):
    """Convert a quantised value back to RGB (for previews/metrics)."""
    if value is None or mode == 'none':
        return None
    if mode in ('tc', '16'):
        return tuple(int(v) for v in value)
    if mode == '8':
        return tuple(int(v) for v in
                     XTERM256_RGB[XTERM_INDEX_BASE + int(value)])
    return tuple(int(v) for v in PALETTES[mode][int(value)])


def sgr_fg(value, mode: str) -> str:
    if mode in ('tc', '16'):
        return '\\e[38;2;%d;%d;%dm' % value
    if mode == '8':
        return '\\e[38;5;%dm' % (XTERM_INDEX_BASE + int(value))
    if mode in ('16c', '8c'):
        i = int(value)
        if mode == '16c' and i >= 8:
            return '\\e[%dm' % (90 + i - 8)
        return '\\e[%dm' % (30 + i)
    raise ValueError(mode)


def sgr_bg(value, mode: str) -> str:
    if mode in ('tc', '16'):
        return '\\e[48;2;%d;%d;%dm' % value
    if mode == '8':
        return '\\e[48;5;%dm' % (XTERM_INDEX_BASE + int(value))
    if mode in ('16c', '8c'):
        i = int(value)
        if mode == '16c' and i >= 8:
            return '\\e[%dm' % (100 + i - 8)
        return '\\e[%dm' % (40 + i)
    raise ValueError(mode)


def ansi_line(chars: str, fg_row, bg_row, fg_mode: str = 'tc',
              bg_mode: str = 'tc') -> str:
    """One art line with the requested SGR foreground/background modes."""
    out = ['\\e[0m']
    cur_fg = None
    cur_bg = None
    for x, ch in enumerate(chars):
        b = quantize_color(bg_row[x], bg_mode)
        if b != cur_bg:
            out.append('\\e[49m' if b is None else sgr_bg(b, bg_mode))
            cur_bg = b
        if ch != ' ':
            f = quantize_color(fg_row[x], fg_mode)
            if f != cur_fg:
                out.append('\\e[39m' if f is None else sgr_fg(f, fg_mode))
                cur_fg = f
            out.append(escape_art_char(ch))
        else:
            out.append(' ')
    out.append('\\e[0m')
    return ''.join(out)


def quantized_candidate(candidate: Candidate, fg_mode: str = 'tc',
                        bg_mode: str = 'tc') -> Candidate:
    """Copy a candidate with colours reduced to the requested colour depth.

    Used for previews and metrics; cowfile writing reduces colours directly
    so that it can emit 38;5/30-37/38;2 codes rather than re-quantising RGB.
    """
    if fg_mode not in COLOR_MODES or bg_mode not in COLOR_MODES:
        raise ValueError((fg_mode, bg_mode))
    if fg_mode == 'tc' and bg_mode == 'tc':
        return candidate
    fg = [[palette_rgb(quantize_color(c, fg_mode), fg_mode) for c in row]
          for row in candidate.fg]
    bg = [[palette_rgb(quantize_color(c, bg_mode), bg_mode) for c in row]
          for row in candidate.bg]
    return Candidate(candidate.name + f'-{fg_mode}-{bg_mode}',
                     candidate.mode, candidate.cols, candidate.rows,
                     candidate.dark, candidate.art, fg, bg,
                     kind=candidate.kind,
                     colored=(fg_mode != 'none' or bg_mode != 'none'),
                     unicode=candidate.unicode, meta=dict(candidate.meta))


def _has_colours(candidate: Candidate, fg_mode: str, bg_mode: str) -> bool:
    if fg_mode != 'none' and any(c is not None for row in candidate.fg for c in row):
        return True
    if bg_mode != 'none' and any(c is not None for row in candidate.bg for c in row):
        return True
    return False


def cow_lines(candidate: Candidate, fg_mode: str = 'tc',
              bg_mode: str = 'tc') -> list[str]:
    art = candidate.padded_art()
    if not _has_colours(candidate, fg_mode, bg_mode):
        # Plain text: the terminal's default foreground adapts to light/dark.
        # The art still has to be escaped for the Perl heredoc ("\" in line
        # art would otherwise start a Perl escape such as "\o").
        return [escape_art_char(line.rstrip()) for line in art]
    return [ansi_line(art[y], candidate.fg[y], candidate.bg[y], fg_mode, bg_mode)
            for y in range(candidate.rows)]


def write_cow(candidate: Candidate, path: Path, title: str,
              fg_mode: str = 'tc', bg_mode: str = 'tc'):
    body = cow_lines(candidate, fg_mode=fg_mode, bg_mode=bg_mode)
    header = (
        f'# {title}\n'
        '# Generated by tools/textart.py; see docs/capability-matrix-report.md\n'
        '$the_cow = <<EOC;\n'
        '        $thoughts\n'
        '         $thoughts\n'
    )
    text = header + '\n'.join(body) + '\nEOC\n'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')
    return path


# ---------------------------------------------------------------------------
# Verification helper
# ---------------------------------------------------------------------------
ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')


def plain_output(text: str, colored: bool) -> list[str]:
    if colored:
        text = ANSI_RE.sub('', text)
    return text.splitlines()
