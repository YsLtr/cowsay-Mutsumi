"""Capability profiles shared by every supported cowfile size.

The same matrix is generated for 30x16, 59x30 and 79x40; only the grid
resolution changes.  Profiles differ in what the terminal must support:

* ``*-mono``      : no ANSI at all, no colour.
* ``*-fg``        : foreground colour only (no background blocks).
* ``*-bgonly``    : background blocks only; text uses the terminal's default
                    foreground.  Light/dark variants assume a dark/light
                    default foreground respectively.
* ``*-fgbg``      : foreground + background colour.
* ``mosaic``      : spaces + background colours only (no text colour, no
                    glyphs, no Unicode); has light/dark colour re-authoring.
* ``*-halfblock`` : Unicode half blocks, foreground + background colour;
                    has light/dark colour re-authoring.
* ``brailleopt``  : per-cell optimal two-colour Braille; best overall compact
                    fidelity when both colours are available.

Colour depth is chosen separately.  The suffixes are bit depths:
``tc`` (24-bit), ``16`` (16-bit RGB565), ``8`` (8-bit, 256-colour xterm
palette).  The two ANSI-palette fallbacks are named explicitly: ``16c``
(4-bit ANSI, 16 colours) and ``8c`` (3-bit ANSI, 8 colours).  ``ansi_line``
in textart.py emits the corresponding SGR codes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Optional

import numpy as np
from PIL import Image
from skimage.color import lab2rgb, rgb2lab

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import textart as ta  # noqa: E402

SIZES = {'30x16': (30, 16), '59x30': (59, 30), '79x40': (79, 40)}
DEFAULT_SIZE = '30x16'
COLS, ROWS = SIZES[DEFAULT_SIZE]
DEPTHS = ('tc', '16', '8', '16c', '8c')
# ``256`` was the old name for the 8-bit/256-colour tier.  Keep it as an
# input alias so existing commands keep working, but never generate a
# duplicate -256 file.
DEPTH_ALIASES = {'256': '8'}
DEPTH_BITS = {'tc': 24, '16': 16, '8': 8, '16c': 4, '8c': 3, 'mono': 0}
DEPTH_COLORS = {'tc': 16777216, '16': 65536, '8': 256,
                '16c': 16, '8c': 8, 'mono': 1}


def normalize_depth(depth: str) -> str:
    """Return the canonical suffix for a colour depth (``256`` -> ``8``)."""
    return DEPTH_ALIASES.get(depth, depth)

# Assumed terminal defaults when the profile does not set a colour.
DEFAULT_LIGHT_FG = (30, 30, 30)     # dark text on a light terminal
DEFAULT_DARK_FG = (230, 230, 230)   # light text on a dark terminal
LIGHT_PAPER = (255, 255, 255)
DARK_PAPER = ta.DARK_PAPER          # #1e1e1e, same assumption as fit_ascii.py

# The source illustration is very pastel.  The compact variants apply a Lab
# chroma boost so the colours read as vivid on a terminal; this is applied to
# both light and dark colour profiles (mono is unaffected).
VIVID_FACTOR = 3.5

# Profile metadata:
#   backend: ascii/braille/brailleopt/halfblock/mosaic
#   fg/bg  : whether the profile uses ANSI foreground/background colours
#   theme  : whether there are separate light/dark files
PROFILES = {
    'ascii-mono':       dict(backend='ascii',       fg=False, bg=False, theme=False),
    'braille-mono':     dict(backend='braille',     fg=False, bg=False, theme=False),
    'ascii-fg':         dict(backend='ascii',       fg=True,  bg=False, theme=True),
    'braille-fg':       dict(backend='braille',     fg=True,  bg=False, theme=True),
    'ascii-bgonly':     dict(backend='ascii',       fg=False, bg=True,  theme=True),
    'braille-bgonly':   dict(backend='braille',     fg=False, bg=True,  theme=True),
    'mosaic-bgonly':    dict(backend='mosaic',      fg=False, bg=True,  theme=True),
    'ascii-fgbg':       dict(backend='ascii',       fg=True,  bg=True,  theme=True),
    'braille-fgbg':     dict(backend='braille',     fg=True,  bg=True,  theme=True),
    'brailleopt-fgbg':  dict(backend='brailleopt',  fg=True,  bg=True,  theme=True),
    'halfblock-fgbg':   dict(backend='halfblock',   fg=True,  bg=True,  theme=True),
}

# With no foreground colour, a bright background block and the terminal's
# light default text cannot both be readable on a dark terminal.  These
# profiles are therefore light-terminal only; the dark no-fg fallback is the
# bright background-only mosaic.
LIGHT_ONLY_PROFILES = frozenset({'ascii-bgonly', 'braille-bgonly'})


def contrast(a, b) -> float:
    la, lb = ta.rel_luminance(a), ta.rel_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def ensure_dark_contrast(color, bg, min_ratio: float = 4.5):
    """Darken a foreground until it contrasts with a bright background."""
    if color is None:
        return None
    if contrast(color, bg) >= min_ratio:
        return tuple(int(v) for v in color)
    lo, hi = 0.0, 1.0
    for _ in range(24):
        mid = (lo + hi) / 2
        trial = tuple(int(round(v * mid)) for v in color)
        if contrast(trial, bg) >= min_ratio:
            lo = mid
        else:
            hi = mid
    return tuple(int(round(v * lo)) for v in color)


def _lab_to_rgb(lab):
    rgb = lab2rgb(np.asarray(lab, dtype=np.float64).reshape(1, 1, 3)).reshape(3) * 255.0
    return tuple(int(np.clip(round(v), 0, 255)) for v in rgb)


def vivid_color(rgb, factor: float = VIVID_FACTOR):
    """Boost Lab chroma, keeping hue and lightness (vivid but not neon)."""
    if rgb is None:
        return None
    lab = rgb2lab(np.asarray(rgb, dtype=np.float64).reshape(1, 1, 3) / 255.0).reshape(3)
    lab = lab.astype(np.float64)
    lab[1:] *= factor
    return _lab_to_rgb(lab)


# ---------------------------------------------------------------------------
# Dark-mode target
# ---------------------------------------------------------------------------
# Dark mode is not "the light colours placed on a dark background".  We
# build a second target image: ink/outlines become light, fills become dark
# tinted regions, and the near-white enclosed highlights stay bright.  The
# existing shape solvers are then re-run/re-coloured against this target.
#
# The masks still come from the light illustration so the geometry does not
# change; only colours are re-authored for the dark terminal.
DARK_INK_MASK = ta.D | ta.E
_min_rgb = ta.rgb.min(axis=2)
_chroma_rgb = ta.rgb.max(axis=2) - _min_rgb
HIGHLIGHT_MASK = (ta.INTERIOR & (_min_rgb >= 248) &
                  (_chroma_rgb <= 10) & ~DARK_INK_MASK)

# Tuning: L* of ink/outlines, fill base, chroma boosts.  The exact values were
# checked against the source and the #1e1e1e dark paper.
DARK_TARGET_PARAMS = dict(
    L_ink=90.0,
    ink_chroma=1.0,
    L_base=45.0,
    L_slope=0.35,
    fill_chroma=2.5,
    highlight=True,
)


def dark_target_rgb(ink_mask=None, L_ink=90.0, ink_chroma=1.0,
                    L_base=45.0, L_slope=0.35, fill_chroma=2.5,
                    highlight=True, paper=DARK_PAPER):
    """Re-author the source colours for a dark terminal.

    * ink/outline pixels: light, hue-preserving, high chroma (readable lines);
    * interior fill pixels: dark, slightly varied by source lightness, hue
      kept and chroma boosted (so the character is not a grey silhouette);
    * near-white enclosed highlights (eye glints etc.): keep bright;
    * exterior page: dark paper (the cowfile itself still cuts it out).
    """
    if ink_mask is None:
        ink_mask = DARK_INK_MASK
    lab = rgb2lab(ta.rgb / 255.0).astype(np.float64)
    out = lab.copy()
    # Ink: lift L* into the light range, preserve a little of the source
    # variation, and boost chroma so dark green/blue outlines stay coloured.
    out[..., 0] = np.clip(L_ink + (lab[..., 0] - 20.0) * 0.15, 0.0, 100.0)
    out[..., 1:] = lab[..., 1:] * ink_chroma
    # Fill: darken into the dark palette.  A gentle slope preserves the
    # relative light/dark ordering of hair, skin, eyes, etc.
    fill_l = np.clip(L_base + (lab[..., 0] - 80.0) * L_slope, 20.0, 55.0)
    out[..., 0] = np.where(ink_mask, out[..., 0], fill_l)
    out[..., 1:] = np.where(ink_mask[..., None], out[..., 1:],
                            lab[..., 1:] * fill_chroma)
    if highlight:
        out[..., 0] = np.where(HIGHLIGHT_MASK, 92.0, out[..., 0])
        out[..., 1:] = np.where(HIGHLIGHT_MASK[..., None],
                                lab[..., 1:] * 0.5, out[..., 1:])
    out[~ta.INTERIOR] = rgb2lab(
        np.asarray(paper, dtype=np.float64).reshape(1, 1, 3) / 255.0).reshape(3)
    rgb = lab2rgb(out) * 255.0
    return np.clip(rgb, 0, 255).astype(np.uint8)


DARK_TARGET_RGB = dark_target_rgb()
DARK_TARGET_IMAGE = Image.fromarray(DARK_TARGET_RGB)

# For the user's requested bright-background dark mode, the *background blocks*
# keep the original bright/pastel fills.  Only the page is made dark (for
# cutout transparency) and foregrounds are chosen per cell: dark ink on a
# bright fill, light ink on the dark terminal paper.  This target keeps the
# original interior colours and paints the exterior with the dark paper.
BRIGHT_TARGET_RGB = ta.rgb.copy()
BRIGHT_TARGET_RGB[~ta.INTERIOR] = np.asarray(DARK_PAPER, dtype=np.uint8)
BRIGHT_TARGET_IMAGE = Image.fromarray(BRIGHT_TARGET_RGB)


def _target_cell_median(target_rgb, cols, rows, mask, fallback):
    cw, ch = ta.W / cols, ta.H / rows
    out = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            m = mask[y0:y1, x0:x1].ravel()
            pixels = target_rgb[y0:y1, x0:x1].reshape(-1, 3)[m]
            if len(pixels):
                row.append(tuple(int(v) for v in np.median(pixels, axis=0)))
            else:
                row.append(tuple(int(v) for v in fallback))
        out.append(row)
    return out


def dark_ink_colors(mask, cols=COLS, rows=ROWS):
    """Per-cell median of the re-authored light ink colour."""
    return _target_cell_median(DARK_TARGET_RGB, cols, rows, mask,
                               fallback=DARK_PAPER)


def dark_fill_colors(exclude_mask, cols=COLS, rows=ROWS,
                     opaque_threshold=0.2):
    """Per-cell median of dark fill colours; None for exterior cells.

    Highlights and lines are excluded so background blocks stay dark and
    readable with light glyphs / the terminal default foreground.
    """
    cw, ch = ta.W / cols, ta.H / rows
    out = []
    base_mask = ta.INTERIOR & ~exclude_mask & ~HIGHLIGHT_MASK
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            it = ta.INTERIOR[y0:y1, x0:x1]
            if it.mean() < opaque_threshold:
                row.append(None)
                continue
            m = base_mask[y0:y1, x0:x1].ravel()
            pixels = DARK_TARGET_RGB[y0:y1, x0:x1].reshape(-1, 3)[m]
            if len(pixels) == 0:
                # Only ink/highlight in this cell: use the dark paper as the
                # block colour so a light glyph stays readable (not its own
                # light colour).
                row.append(DARK_PAPER)
            else:
                row.append(tuple(int(v) for v in np.median(pixels, axis=0)))
        out.append(row)
    return out


def bright_fill_colors(exclude_mask, cols=COLS, rows=ROWS,
                       opaque_threshold=0.2):
    """Per-cell bright fill colour from the original illustration.

    Used for the background blocks of the dark variants after the user's
    correction: dark mode must keep the bright fills rather than darkening
    them.  The page is still cut out; only interior fill pixels are sampled.
    """
    cw, ch = ta.W / cols, ta.H / rows
    fill_mask = ta.INTERIOR & ~exclude_mask
    out = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            it = ta.INTERIOR[y0:y1, x0:x1]
            if it.mean() < opaque_threshold:
                row.append(None)
                continue
            m = fill_mask[y0:y1, x0:x1].ravel()
            pixels = ta.rgb[y0:y1, x0:x1].reshape(-1, 3)[m]
            if len(pixels) == 0:
                # Ink-only cell: leave the cell transparent so the dark
                # foreground (light ink) is drawn on the dark paper, not on
                # an ink-coloured "fill".
                row.append(None)
            else:
                row.append(tuple(int(v) for v in np.median(pixels, axis=0)))
        out.append(row)
    return out


def adapt_bg_for_default_fg(bg, theme: str, min_ratio: float = 4.5):
    """Make a background readable with the terminal's default foreground.

    The terminal default foreground is the only text colour available in
    ``bgonly`` profiles.  Light terminals are assumed to have dark text, dark
    terminals light text.  Hue is kept in Lab while L* is moved until the
    contrast target is met; dark variants also get a chroma boost so the
    result does not become neutral grey.
    """
    if bg is None:
        return None
    fg = DEFAULT_LIGHT_FG if theme == 'light' else DEFAULT_DARK_FG
    if contrast(fg, bg) >= min_ratio:
        return tuple(int(v) for v in bg)
    lab = rgb2lab(np.asarray(bg, dtype=np.float64).reshape(1, 1, 3) / 255.0).reshape(3)
    lab = lab.astype(np.float64)
    if theme == 'dark':
        lab[1:] *= 2.0
        l_values = np.linspace(lab[0], 0.0, 96)
    else:
        l_values = np.linspace(lab[0], 100.0, 96)
    for L in l_values:
        trial = lab.copy()
        trial[0] = L
        rgb = _lab_to_rgb(trial)
        if contrast(fg, rgb) >= min_ratio:
            return rgb
    return (0, 0, 0) if theme == 'dark' else (255, 255, 255)


def mosaic_bg(cols: int = COLS, rows: int = ROWS, threshold: float = 0.2,
              target_rgb=None):
    """Colour mosaic: median of all interior pixels per cell.

    Unlike ``fill_colors`` this deliberately includes ink pixels, so dark
    eyes/outlines survive as darker cells instead of disappearing.
    """
    source = ta.rgb if target_rgb is None else target_rgb
    cw, ch = ta.W / cols, ta.H / rows
    bg = []
    for r in range(rows):
        row = []
        y0, y1 = int(r * ch), int((r + 1) * ch)
        for c in range(cols):
            x0, x1 = int(c * cw), int((c + 1) * cw)
            it = ta.INTERIOR[y0:y1, x0:x1].ravel()
            if it.mean() < threshold:
                row.append(None)
                continue
            pixels = source[y0:y1, x0:x1].reshape(-1, 3)[it]
            row.append(tuple(int(v) for v in np.median(pixels, axis=0)))
        bg.append(row)
    return bg


def _all_none(cols: int, rows: int):
    return [[None] * cols for _ in range(rows)]


def _no_fg(candidate: ta.Candidate, bg=None) -> ta.Candidate:
    """Copy a candidate using only background colours and the default fg."""
    return ta.Candidate(candidate.name + '-bgonly', candidate.mode,
                        candidate.cols, candidate.rows,
                        candidate.dark, candidate.art,
                        _all_none(candidate.cols, candidate.rows),
                        [row[:] for row in bg] if bg is not None else [row[:] for row in candidate.bg],
                        kind=candidate.kind, colored=True,
                        unicode=candidate.unicode, meta=dict(candidate.meta))


def snap_to_palette(color, depth: str, against=None, min_ratio: float = 4.5):
    """Perceptually nearest palette colour, optionally constrained by
    contrast against ``against``.

    Used only for the palette depths (8-bit / ANSI 16 / ANSI 8).  For bgonly
    profiles the contrast against the assumed terminal default foreground is
    preserved even after palette reduction.  There is deliberately no
    dithering: every cell gets one nearest palette colour.  The 8-bit xterm
    cube adds a small chroma-preservation term so pastel greens stay green
    instead of collapsing to cream; the ANSI fallback levels use plain ΔE76.
    """
    if color is None or depth in ('tc', '16', 'none'):
        return color
    palette = ta.PALETTES[depth]
    distance = ta.palette_distances(color, depth,
                                    chroma_weight=0.5 if depth == '8' else 0.0)
    order = np.argsort(distance)
    for idx in order:
        rgb = tuple(int(v) for v in palette[idx])
        if against is None or contrast(against, rgb) >= min_ratio:
            return rgb
    return tuple(int(v) for v in palette[int(order[0])])


def _mosaic_candidate(theme: str = 'light', name: str = 'mosaic-bgonly',
                      cols: int = COLS, rows: int = ROWS) -> ta.Candidate:
    bg = mosaic_bg(cols, rows,
                   target_rgb=(DARK_TARGET_RGB if theme == 'dark' else None))
    art = [' ' * cols for _ in range(rows)]
    return ta.Candidate(name, 'mosaic', cols, rows, False, art,
                        _all_none(cols, rows), bg,
                        kind='text', colored=True, unicode=False)


def current_candidate(theme: str = 'light') -> ta.Candidate:
    """The committed 30x16 portrait, for comparison sheets."""
    classic = ROOT / 'data' / 'classic'
    art = (classic / 'portrait.txt').read_text(encoding='ascii').splitlines()
    art = [line.ljust(COLS) for line in art]
    colours = json.loads(
        (classic / ('colors-dark.json' if theme == 'dark' else 'colors.json'))
        .read_text(encoding='ascii'))
    colours = [[tuple(c) for c in row] for row in colours]
    return ta.Candidate('current-30x16' + ('-dark' if theme == 'dark' else ''),
                        'current', COLS, ROWS, theme == 'dark', art, colours,
                        _all_none(COLS, ROWS), kind='text', colored=True,
                        unicode=False)


def build_dark_candidate(profile: str, cols: int = COLS,
                         rows: int = ROWS) -> ta.Candidate:
    """Re-author a profile against the dark-terminal target image.

    Shapes (the skeleton/edge masks) stay identical to the light drawing,
    but ink becomes light coloured lines, fills become dark tinted regions,
    and enclosed white highlights stay bright.  This is the dark-mode redraw,
    not the light palette pasted on #1e1e1e.
    """
    if profile == 'ascii-fg':
        art = ta.lineart_art(cols, rows)
        fg = dark_ink_colors(ta.D, cols, rows)
        bg = _all_none(cols, rows)
        return ta.Candidate('dark-ascii-fg', profile, cols, rows, True, art, fg, bg,
                            kind='text', colored=True, unicode=False)
    if profile == 'braille-fg':
        art, _, _ = ta.braille_art(cols, rows, threshold=0.2)
        fg = dark_ink_colors(ta.D | ta.E, cols, rows)
        bg = _all_none(cols, rows)
        return ta.Candidate('dark-braille-fg', profile, cols, rows, True, art, fg, bg,
                            kind='text', colored=True, unicode=True)
    if profile == 'ascii-bgonly':
        art = ta.lineart_art(cols, rows)
        bright = bright_fill_colors(ta.D | ta.E, cols, rows)
        dark_fill = [[adapt_bg_for_default_fg(v, 'dark') for v in row]
                     for row in dark_fill_colors(ta.D | ta.E, cols, rows)]
        # Blank cells show the bright fill; glyph cells need a dark block so
        # the terminal's default light foreground stays readable.
        bg = [[(bright[y][x] if art[y][x] == ' '
                 else (dark_fill[y][x] if dark_fill[y][x] is not None
                       else DARK_PAPER))
               for x in range(cols)] for y in range(rows)]
        return ta.Candidate('dark-ascii-bgonly', profile, cols, rows, True, art,
                            _all_none(cols, rows), bg, kind='text',
                            colored=True, unicode=False)
    if profile == 'braille-bgonly':
        art, _, _ = ta.braille_art(cols, rows, threshold=0.4)
        bright = bright_fill_colors(ta.D | ta.E, cols, rows)
        dark_fill = [[adapt_bg_for_default_fg(v, 'dark') for v in row]
                     for row in dark_fill_colors(ta.D | ta.E, cols, rows)]
        bg = [[(bright[y][x] if art[y][x] == ' '
                 else (dark_fill[y][x] if dark_fill[y][x] is not None
                       else DARK_PAPER))
               for x in range(cols)] for y in range(rows)]
        return ta.Candidate('dark-braille-bgonly', profile, cols, rows, True, art,
                            _all_none(cols, rows), bg, kind='text',
                            colored=True, unicode=True)
    if profile == 'ascii-fgbg':
        art = ta.lineart_art(cols, rows)
        bg = bright_fill_colors(ta.D | ta.E, cols, rows)
        fg_dark = ta.colors_ink(cols, rows, ta.D)
        fg_light = dark_ink_colors(ta.D, cols, rows)
        fg = [[(fg_dark[y][x] if bg[y][x] is not None else fg_light[y][x])
               for x in range(cols)] for y in range(rows)]
        return ta.Candidate('dark-ascii-fgbg', profile, cols, rows, True, art, fg, bg,
                            kind='text', colored=True, unicode=False)
    if profile == 'braille-fgbg':
        art, _, _ = ta.braille_art(cols, rows, threshold=0.4)
        mask = ta.D | ta.E
        bg = bright_fill_colors(mask, cols, rows)
        fg_dark = ta.colors_ink(cols, rows, mask)
        fg_light = dark_ink_colors(mask, cols, rows)
        fg = [[(fg_dark[y][x] if bg[y][x] is not None else fg_light[y][x])
               for x in range(cols)] for y in range(rows)]
        return ta.Candidate('dark-braille-fgbg', profile, cols, rows, True, art, fg, bg,
                            kind='text', colored=True, unicode=True)
    if profile == 'brailleopt-fgbg':
        art, fg, bg = ta.braille_opt_art(
            cols, rows, source_image=BRIGHT_TARGET_IMAGE,
            interior_mask=ta.INTERIOR)
        return ta.Candidate('dark-brailleopt-fgbg', profile, cols, rows, True,
                            art, fg, bg, kind='text', colored=True, unicode=True)
    if profile == 'halfblock-fgbg':
        art, fg, bg = ta.halfblock_art(cols, rows)
        return ta.Candidate('dark-halfblock-fgbg', profile, cols, rows, True,
                            art, fg, bg, kind='halfblock', colored=True,
                            unicode=True)
    if profile == 'mosaic-bgonly':
        c = _mosaic_candidate('light', cols=cols, rows=rows)
        return ta.Candidate(c.name, profile, cols, rows, True, c.art, c.fg, c.bg,
                            kind='text', colored=True, unicode=False)
    raise ValueError(profile)


def _vivid_candidate(c: ta.Candidate) -> ta.Candidate:
    fg = [[vivid_color(v) if v is not None else None for v in row]
          for row in c.fg]
    bg = [[vivid_color(v) if v is not None else None for v in row]
          for row in c.bg]
    return ta.Candidate(c.name, c.mode, c.cols, c.rows, c.dark, c.art, fg, bg,
                        kind=c.kind, colored=c.colored, unicode=c.unicode,
                        meta=dict(c.meta))


def _enforce_dark_contrast(c: ta.Candidate) -> ta.Candidate:
    """Keep dark-mode glyphs readable: dark ink on bright fill, light on paper."""
    if c.kind != 'text':
        return c
    fg = [row[:] for row in c.fg]
    for y in range(c.rows):
        for x in range(c.cols):
            if c.art[y][x] == ' ' or fg[y][x] is None:
                continue
            if c.bg[y][x] is not None:
                fg[y][x] = ensure_dark_contrast(fg[y][x], c.bg[y][x], 4.5)
            else:
                fg[y][x] = ta.ensure_contrast(fg[y][x], DARK_PAPER, 4.5)
    return ta.Candidate(c.name, c.mode, c.cols, c.rows, c.dark, c.art, fg, c.bg,
                        kind=c.kind, colored=c.colored, unicode=c.unicode,
                        meta=dict(c.meta))


def build_candidate(profile: str, theme: str = 'light',
                    name: Optional[str] = None,
                    cols: int = COLS, rows: int = ROWS) -> ta.Candidate:
    """Build a candidate of the given grid size for a capability profile.

    ``theme`` is ignored only by the theme-independent mono profiles; all
    colour profiles, including mosaic and halfblock, have light/dark variants.
    """
    info = PROFILES[profile]
    theme = theme if info['theme'] else 'light'
    dark = theme == 'dark'
    if dark:
        c = build_dark_candidate(profile, cols, rows)
    elif profile == 'ascii-mono':
        c = ta.make_candidate('lineart-mono', cols, rows)
    elif profile == 'braille-mono':
        c = ta.make_candidate('braille-mono', cols, rows)
    elif profile == 'ascii-fg':
        # Keep the committed light-theme colours for the light variant.
        c = ta.make_candidate('legacy-lineart', cols, rows)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg,
                         _all_none(cols, rows), kind='text', colored=True,
                         unicode=False)
    elif profile == 'braille-fg':
        c = ta.make_candidate('braille-fg', cols, rows, dark=False)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg,
                         _all_none(cols, rows), kind='text', colored=True,
                         unicode=True)
    elif profile == 'ascii-bgonly':
        base = ta.make_candidate('ascii-bg', cols, rows, dark=False)
        bg = [[adapt_bg_for_default_fg(v, theme) for v in row] for row in base.bg]
        c = _no_fg(base, bg)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg, c.bg,
                         kind='text', colored=True, unicode=False)
    elif profile == 'braille-bgonly':
        base = ta.make_candidate('braille-bg', cols, rows, dark=False)
        bg = [[adapt_bg_for_default_fg(v, theme) for v in row] for row in base.bg]
        c = _no_fg(base, bg)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg, c.bg,
                         kind='text', colored=True, unicode=True)
    elif profile == 'mosaic-bgonly':
        c = _mosaic_candidate(theme, cols=cols, rows=rows)
    elif profile == 'ascii-fgbg':
        c = ta.make_candidate('ascii-bg', cols, rows, dark=dark)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg, c.bg,
                         kind='text', colored=True, unicode=False)
    elif profile == 'braille-fgbg':
        c = ta.make_candidate('braille-bg', cols, rows, dark=dark)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg, c.bg,
                         kind='text', colored=True, unicode=True)
    elif profile == 'brailleopt-fgbg':
        c = ta.make_candidate('braille-opt', cols, rows, dark=dark)
        c = ta.Candidate(c.name, profile, cols, rows, dark, c.art, c.fg, c.bg,
                         kind='text', colored=True, unicode=True)
    elif profile == 'halfblock-fgbg':
        c = ta.make_candidate('halfblock', cols, rows)
        c = ta.Candidate(c.name, profile, cols, rows, False, c.art, c.fg, c.bg,
                         kind='halfblock', colored=True, unicode=True)
    else:
        raise ValueError(profile)
    if info['fg'] or info['bg']:
        c = _vivid_candidate(c)
        if dark and info['fg'] and c.kind == 'text':
            c = _enforce_dark_contrast(c)
    if name:
        c.name = name
    return c


def modes_for(profile: str, depth: str):
    """Return (fg_mode, bg_mode) SGR modes for a profile and colour depth."""
    info = PROFILES[profile]
    depth = normalize_depth(depth)
    if depth == 'mono':
        if info['fg'] or info['bg']:
            raise ValueError(f'{profile} has colour; use tc/16/8/16c/8c, not mono')
        return ('none', 'none')
    if depth not in DEPTHS:
        raise ValueError(depth)
    return (depth if info['fg'] else 'none',
            depth if info['bg'] else 'none')


def prepare_candidate(profile: str, theme: str = 'light', depth: str = 'tc',
                      cols: int = COLS, rows: int = ROWS) -> ta.Candidate:
    """Build a profile and pre-snap colours for a palette depth.

    The colour-depth writer can emit 38;5/30-37 itself, but it does not know
    whether a palette entry still has enough contrast against the assumed
    terminal paper/default foreground.  This pass fixes that while keeping
    the RGB values exact palette entries, so the writer maps them back to the
    intended indices.  Palette matching is nearest in CIELAB; 16-bit is a
    direct RGB565 quantisation; nothing is dithered.
    """
    depth = normalize_depth(depth)
    c = build_candidate(profile, theme, cols=cols, rows=rows)
    info = PROFILES[profile]
    if depth in ('tc', 'mono'):
        return c
    if depth == '16':
        fg = [[ta.quantize_rgb565(v) if v is not None else None for v in row]
              for row in c.fg]
        bg = [[ta.quantize_rgb565(v) if v is not None else None for v in row]
              for row in c.bg]
        return ta.Candidate(c.name, profile, c.cols, c.rows, c.dark, c.art, fg, bg,
                            kind=c.kind, colored=c.colored, unicode=c.unicode,
                            meta=dict(c.meta))
    fg_mode, bg_mode = modes_for(profile, depth)
    dark = theme == 'dark' if info['theme'] else False
    fg = [row[:] for row in c.fg]
    bg = [row[:] for row in c.bg]
    if profile.endswith('bgonly'):
        target = DEFAULT_DARK_FG if dark else DEFAULT_LIGHT_FG
        # 8-bit has enough dark/light entries for 4.5:1.  The ANSI 16- and 8-colour
        # palettes have very few usable hues; forcing 4.5:1 there produced a
        # magenta/brown patchwork, so those last-resort depths use 3:1.
        bg_ratio = 4.5 if depth == '8' else 3.0
        bg_new = []
        for y in range(c.rows):
            row = []
            for x in range(c.cols):
                v = bg[y][x]
                if v is None:
                    row.append(None)
                elif c.art[y][x] == ' ':
                    # No default-fg glyph here: keep the bright block.
                    row.append(snap_to_palette(v, depth))
                else:
                    row.append(snap_to_palette(v, depth, target, bg_ratio))
            bg_new.append(row)
        bg = bg_new
    elif profile in ('mosaic-bgonly', 'halfblock-fgbg'):
        # No default-fg text in mosaic; halfblock is an image.  Nearest colour.
        if bg_mode != 'none':
            bg = [[snap_to_palette(v, depth) for v in row] for row in bg]
        if fg_mode != 'none':
            fg = [[snap_to_palette(v, depth) for v in row] for row in fg]
    elif profile.endswith('-fg'):
        if dark:
            fg = [[snap_to_palette(v, depth, DARK_PAPER, 4.5) for v in row]
                  for row in fg]
        else:
            # The project's light palette contains some very pale lines.  At
            # palette depths they can collapse to pure white; 2:1 keeps them
            # visible on a light terminal.  tc keeps the original pastel art.
            fg = [[snap_to_palette(v, depth, LIGHT_PAPER, 2.0) for v in row]
                  for row in fg]
    else:
        # fg+bg: snap all colours to the palette.  For dark variants the
        # glyphs that sit directly on the terminal paper were lifted by
        # make_candidate; keep that contrast after palette reduction too.
        if bg_mode != 'none':
            bg = [[snap_to_palette(v, depth) for v in row] for row in bg]
        if fg_mode != 'none':
            for y in range(c.rows):
                for x in range(c.cols):
                    if fg[y][x] is None:
                        continue
                    if c.art[y][x] == ' ':
                        continue
                    if bg[y][x] is None:
                        target = DARK_PAPER if dark else LIGHT_PAPER
                        ratio = 4.5 if dark else 2.0
                    else:
                        target = bg[y][x]
                        # The bg here is still the RGB value; map it for the
                        # contrast test first.
                        target = snap_to_palette(target, depth)
                        ratio = 4.5 if dark else 2.0
                    fg[y][x] = snap_to_palette(fg[y][x], depth, target, ratio)
    return ta.Candidate(c.name, profile, c.cols, c.rows, c.dark, c.art, fg, bg,
                        kind=c.kind, colored=c.colored, unicode=c.unicode,
                        meta=dict(c.meta))


def render_candidate(profile: str, theme: str = 'light', depth: str = 'tc',
                     cols: int = COLS, rows: int = ROWS):
    """Quantised candidate for previews and metrics."""
    c = prepare_candidate(profile, theme, depth, cols=cols, rows=rows)
    fg_mode, bg_mode = modes_for(profile, depth)
    return ta.quantized_candidate(c, fg_mode, bg_mode)


def paper_for(profile: str, theme: str):
    info = PROFILES[profile]
    if not info['theme']:
        # Mono/mosaic/halfblock are theme independent; the caller chooses a
        # paper for the preview, but there is no theme-specific file.
        return LIGHT_PAPER
    return DARK_PAPER if theme == 'dark' else LIGHT_PAPER


def variant_stem(profile: str, depth: str, theme: Optional[str] = None) -> str:
    info = PROFILES[profile]
    if info['theme']:
        return f'mutsumi-{profile}-{theme}-{depth}'
    return f'mutsumi-{profile}-{depth}'


def variant_specs(depths=DEPTHS):
    """Yield (stem, profile, theme, depth) for the curated compact set."""
    depths = tuple(dict.fromkeys(normalize_depth(d) for d in depths))
    for profile, info in PROFILES.items():
        if not info['fg'] and not info['bg']:
            # mono profiles have no colour depth and no theme
            yield f'mutsumi-{profile}', profile, 'any', 'mono'
            continue
        if not info['theme']:
            for depth in depths:
                yield variant_stem(profile, depth), profile, 'any', depth
            continue
        themes = ('light',) if profile in LIGHT_ONLY_PROFILES else ('light', 'dark')
        for theme in themes:
            for depth in depths:
                yield variant_stem(profile, depth, theme), profile, theme, depth
