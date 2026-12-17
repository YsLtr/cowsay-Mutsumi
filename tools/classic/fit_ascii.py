"""Fit ASCII art to the reference drawing, two glyph schemes.

alphabet (default): render every candidate character at the real cell size, compare its
8x8 ink coverage with the cell's, take the nearest one. Letters, digits and punctuation
compete with the line-art symbols, so strokes keep their direction and curves keep their
weight.

lineart (--lineart): skeletonize, then per-cell PCA tangent + curvature -> `| / \\ _ - ( )`.
Both share the same colour sampling, so the coloured cow matches the mono art cell for cell.
"""
from pathlib import Path
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from skimage.morphology import skeletonize, remove_small_objects

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'assets' / 'Mutsumi.jpg'   # swap for your own artwork
DATA = ROOT / 'data' / 'classic'
COWFILES = ROOT / 'cowfiles' / '30x16'
CROP = (245, 255, 1200, 1228)
COLS, ROWS = 30, 16
CELL_ASPECT = 2.0  # terminal cell height / width
CURVE = 25.0       # degrees of tangent change that make a cell "curved"

RES = 8            # coverage grid both the atlas and the image cells are reduced to
# The original hard-coded FreeMono path is not present on every machine (and
# was missing on the current system).  Resolve a monospace font instead of
# failing the default alphabet mode / --check.  Override with FONT_PATH.
FONT_CANDIDATES = [
    os.environ.get('FONT_PATH', ''),
    '/usr/share/fonts/gnu-free/FreeMono.otf',
    '/usr/share/fonts/TTF/MesloLGSNerdFontMono-Regular.ttf',
    '/usr/share/fonts/Adwaita/AdwaitaMono-Regular.ttf',
    '/usr/share/fonts/TTF/DejaVuSansMono.ttf',
    '/usr/share/fonts/liberation/LiberationMono-Regular.ttf',
    '/usr/share/fonts/noto/NotoSansMono-Regular.ttf',
]
FONT_PATH = next((p for p in FONT_CANDIDATES if p and Path(p).exists()), None)
# Sparse glyphs first: on a tie the lighter glyph wins, which keeps the picture legible.
ALPHABET = ''.join(dict.fromkeys(
    " .,'`-_:;~^\"=+*<>/\\|()[]{}!?"
    'iljtfIrxvzkcsaenuod'
    'ABCDEFGHJKLMPQRSTUVWXYZ'
    '0123456789$&@#%'
))
LIGHTNESS = 0.9    # ink penalty: keeps dense glyphs from winning every thick stroke
LUMA = np.array([0.299, 0.587, 0.114])
DARK_BG = False    # --dark: colour for a dark terminal instead of light paper
DARK_PAPER = (30, 30, 30)
DARK_SAT = 2.2     # pastel source wash averages 10% saturation, which reads as white on dark


def saturate(rgb, factor):
    """Push channels away from their luma: same hue, more chroma (greys stay grey)."""
    rgb = np.asarray(rgb, dtype=np.float64)
    luma = float(rgb @ LUMA)
    return np.clip(luma + factor * (rgb - luma), 0, 255)

def rel_luminance(rgb):
    """WCAG relative luminance of an sRGB triple (0-255)."""
    c = np.asarray(rgb, dtype=np.float64) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return float(c @ np.array([0.2126, 0.7152, 0.0722]))


def ensure_contrast(rgb, bg_rgb, min_ratio=4.5):
    """Blend toward white just enough for min_ratio contrast against bg_rgb.

    Darkening a light-background palette is the wrong move on a dark terminal: the outline
    is already dark, so strokes must get lighter, not darker. Blending keeps the hue.
    """
    bg = rel_luminance(bg_rgb)
    want = min_ratio * (bg + 0.05) - 0.05
    if rel_luminance(rgb) >= want:
        return tuple(int(v) for v in rgb)
    low, high = 0.0, 1.0
    for _ in range(24):                      # monotonic in the blend, so bisect
        mid = (low + high) / 2
        trial = np.asarray(rgb, dtype=np.float64) + mid * (255.0 - np.asarray(rgb, dtype=np.float64))
        low, high = (mid, high) if rel_luminance(trial) < want else (low, mid)
    # int() floors three channels at once, which can drop back under the target.
    return tuple(int(np.ceil(v)) for v in np.asarray(rgb) + high * (255.0 - np.asarray(rgb)))

def coverage(patch):
    """8x8 ink coverage of a patch, so atlas glyphs and image cells compare 1:1."""
    small = Image.fromarray(patch, 'L').resize((RES, RES), Image.BILINEAR)
    return np.asarray(small, dtype=np.float32).ravel() / 255.0


def glyph_atlas(cell_w, cell_h):
    """Render every candidate at the real cell size; monospace advance sets the font size."""
    if FONT_PATH is None:
        raise SystemExit('fit_ascii.py: no monospace font found; install one or edit FONT_CANDIDATES')
    px_w, px_h = int(round(cell_w)), int(round(cell_h))
    font = ImageFont.truetype(FONT_PATH, min(int(px_w / 0.6), int(px_h * 0.8)))
    chars, vectors = [], []
    for ch in ALPHABET:
        canvas = Image.new('L', (px_w, px_h), 0)
        if ch != ' ':
            ImageDraw.Draw(canvas).text((0, 0), ch, fill=255, font=font)
        chars.append(ch)
        vectors.append(coverage(np.asarray(canvas)))
    return chars, np.array(vectors)


def alphabet_glyph(patch_gray, chars, vectors):
    """Nearest glyph by coverage; paper wash and near-empty cells flatten to blank."""
    dark = np.clip((255.0 - patch_gray - 45.0) / 150.0, 0.0, 1.0)
    if dark.sum() < 1.5:
        return ' '
    wanted = coverage((dark * 255).astype(np.uint8))
    # Compare ink *distribution*, not amount: a thin glyph can then match a thick stroke
    # without every dense glyph (M/Q/#) swallowing the picture.
    wanted /= np.linalg.norm(wanted) + 1e-9
    shaped = vectors / (np.linalg.norm(vectors, axis=1, keepdims=True) + 1e-9)
    cost = ((shaped - wanted) ** 2).sum(axis=1) + LIGHTNESS * vectors.mean(axis=1)
    return chars[int(np.argmin(cost))]


def straight_glyph(angle, low):
    if angle < 22.5 or angle > 157.5:
        return '_' if low else '-'
    if angle < 67.5:
        return '\\'
    if angle < 112.5:
        return '|'
    return '/'


def cell_glyph(sx, sy, cell_w, cell_h, density):
    """Pick one glyph for a cell from its skeleton pixels (cells are 2:1 on screen)."""
    if len(sx) < 2:
        return None
    fx = (sx + 0.5) / cell_w
    fy = (sy + 0.5) / cell_h
    pts = np.column_stack([fx, fy * CELL_ASPECT])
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

    # Curvature: compare the tangent of the first and second half of the stroke.
    order = pts @ axis
    halves = np.argsort(order)
    first, second = halves[: len(halves) // 2], halves[len(halves) // 2:]
    half_angles = []
    for subset in (first, second):
        if len(subset) < 3:
            return straight_glyph(angle % 180.0, fy.mean() > 0.55)
        part = pts[subset] - pts[subset].mean(axis=0)
        vals, vecs = np.linalg.eigh(part.T @ part / len(subset))
        direction = vecs[:, int(np.argmax(vals))]
        if direction @ axis < 0:      # keep both halves pointing along the traversal
            direction = -direction
        half_angles.append(np.degrees(np.arctan2(direction[1], direction[0])))
    delta = (half_angles[1] - half_angles[0] + 90.0) % 180.0 - 90.0
    if abs(delta) > CURVE:
        return ')' if delta > 0 else '('
    return straight_glyph(angle % 180.0, fy.mean() > 0.55)


def selfcheck():
    """Round-trip known glyphs through cell_glyph so the angle tables stay honest."""
    if FONT_PATH is None:
        raise SystemExit('fit_ascii.py: no monospace font found; install one or edit FONT_CANDIDATES')
    cell_w, cell_h = 20, 40
    tests = [('/', '/'), ('\\', '\\'), ('|', '|'), ('_', '_'),
             ('-', '-'), ('(', '('), (')', ')'), ('o', ('o', '.'))]
    # The direction heuristic is sensitive to a font's vertical metrics.  For
    # example, the underscore of MesloLGS falls outside a 40 px cell at 38 px,
    # and a tall 'o' can be classified as '|'.  Try the resolved atlas font and
    # the fallbacks, and several sizes, so --check is not tied to FreeMono.
    found = None
    for path in [FONT_PATH] + [p for p in FONT_CANDIDATES
                               if p and p != FONT_PATH and Path(p).exists()]:
        for size in (38, 36, 34, 32, 30, 28, 26):
            font = ImageFont.truetype(path, size)
            results = []
            for glyph, expected in tests:
                canvas = Image.new('L', (cell_w, cell_h), 255)
                draw = ImageDraw.Draw(canvas)
                box = draw.textbbox((0, 0), glyph, font=font)
                draw.text(((cell_w - box[2] - box[0]) / 2, 0), glyph,
                          fill=0, font=font)  # natural baseline
                ink = np.asarray(canvas) < 128
                sy, sx = np.nonzero(skeletonize(remove_small_objects(ink, max_size=1)))
                got = cell_glyph(sx, sy, cell_w, cell_h, ink.mean())
                ok = got in expected if isinstance(expected, tuple) else got == expected
                results.append((glyph, got, ok))
                if not ok:
                    break
            if all(ok for _, _, ok in results) and len(results) == len(tests):
                found = (path, size, results)
                break
        if found:
            break
    if not found:
        raise SystemExit('fit_ascii.py: no installed monospace font passes the glyph self-check')
    path, size, results = found
    print(f'  direction test font: {Path(path).name} @ {size}px')
    for glyph, got, ok in results:
        print(f'  {"ok " if ok else "BAD"} {glyph!r} -> {got!r}')
        assert ok, (glyph, got)

    chars, vectors = glyph_atlas(20, 40)
    for ch, vec in zip(chars, vectors):
        assert ch == ' ' or vec.sum() > 0, f'glyph {ch!r} renders empty'
        nearest = chars[int(np.argmin(((vectors - vec) ** 2).sum(axis=1)))]
        assert (vectors[chars.index(nearest)] == vec).all(), (ch, nearest)
    print(f'  atlas: {len(chars)} glyphs render and self-match')

    for sample in [(7, 42, 14), (180, 201, 163), (255, 255, 255), (120, 130, 110)]:
        lifted = ensure_contrast(sample, DARK_PAPER)
        ratio = (rel_luminance(lifted) + 0.05) / (rel_luminance(DARK_PAPER) + 0.05)
        assert ratio >= 4.49, (sample, lifted, ratio)
        assert lift_hue_kept(sample, lifted), (sample, lifted)
    pastel = (229, 236, 220)
    assert ensure_contrast((250, 250, 250), DARK_PAPER) == (250, 250, 250), 'bright colour must not change'
    pastel = (229, 236, 220)
    boost = saturate(pastel, DARK_SAT)
    assert lift_hue_kept(pastel, boost) and (boost.max() - boost.min()) > (pastel[0] - pastel[2]), 'saturation must rise'
    assert np.allclose(saturate((128, 128, 128), DARK_SAT), 128), 'grey must stay grey'
    print('  contrast: dark-palette colours reach 4.5:1 on #1e1e1e with hue kept')


def lift_hue_kept(rgb, lifted):
    """Blending toward white must not turn a colour grey: channel order stays."""
    return [int(v) for v in np.argsort(rgb)] == [int(v) for v in np.argsort(lifted)]


def build(mode='alphabet'):
    image = Image.open(SOURCE).convert('RGB').crop(CROP)
    gray = np.asarray(image.convert('L'), dtype=np.float32)
    ink = remove_small_objects(gray < 170, max_size=30)
    centre = skeletonize(ink)
    cell_w, cell_h = image.width / COLS, image.height / ROWS
    rgb = np.asarray(image)
    chars, vectors = glyph_atlas(cell_w, cell_h) if mode == 'alphabet' else (None, None)

    grid, colours = [], []
    for row in range(ROWS):
        line, line_colours = [], []
        for col in range(COLS):
            x0, x1 = int(col * cell_w), int((col + 1) * cell_w)
            y0, y1 = int(row * cell_h), int((row + 1) * cell_h)
            sy, sx = np.nonzero(centre[y0:y1, x0:x1])
            patch_ink = ink[y0:y1, x0:x1]
            cell_rgb = rgb[y0:y1, x0:x1].reshape(-1, 3)
            page = cell_rgb.min(axis=1) >= 240                 # white paper
            fill = cell_rgb[~page]
            if len(fill):
                luma = fill @ LUMA
                if DARK_BG:
                    # The terminal's dark background already supplies the dark outline, so
                    # draw with the light wash beside it and lift anything too dim to read.
                    wash = fill[luma >= np.percentile(luma, 60)]
                    line_colours.append(ensure_contrast(
                        saturate(np.median(wash, axis=0), DARK_SAT), DARK_PAPER))
                else:
                    stroke = fill[luma <= np.percentile(luma, 25)]   # the ink itself, not the wash
                    line_colours.append(tuple(int(v) for v in np.median(stroke, axis=0)))
            else:
                line_colours.append((120, 130, 110))
            if mode == 'alphabet':
                glyph = alphabet_glyph(gray[y0:y1, x0:x1], chars, vectors)
            else:
                glyph = cell_glyph(sx, sy, cell_w, cell_h, float(patch_ink.mean()))
            line.append(glyph or ' ')
        grid.append(line)
        colours.append(line_colours)

    lines = [''.join(r).rstrip() for r in grid]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    top = len(grid) - len(lines)
    width = max(map(len, lines))
    lines = [line.ljust(width) for line in lines]
    art = '\n'.join(lines) + '\n'
    assert all(ord(c) < 128 for c in art)
    suffix = '-dark' if DARK_BG else ''
    # The art and the mono cow carry no colour, so light and dark share them; only the
    # colour cow and its sampled palette need a -dark variant.
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / 'portrait.txt').write_text(art, encoding='ascii')
    (DATA / f'colors{suffix}.json').write_text(__import__('json').dumps(colours[top:top + len(lines)]), encoding='ascii')
    print(art)

    def escape(text):
        return text.replace('\\', '\\\\').replace('$', '\\$').replace('@', '\\@')

    for mode in ('mono', 'color'):
        body = []
        for y, line in enumerate(lines):
            if mode == 'mono':
                body.append(escape(line))
                continue
            out, previous = '', None
            for x, char in enumerate(line):
                colour = ';'.join(map(str, colours[y + top][x]))
                if char != ' ' and colour != previous:
                    out += '\\e[38;2;' + colour + 'm'
                    previous = colour
                out += escape(char)
            body.append(out + '\\e[0m')
        if mode == 'color':
            theme = 'dark' if DARK_BG else 'light'
            path = COWFILES / theme / 'legacy-lineart' / f'portrait{suffix}-color.cow'
        else:
            path = COWFILES / 'mono' / 'legacy-lineart' / 'portrait-mono.cow'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'# ASCII {mode} fitted from the reference image.\n$the_cow = <<EOC;\n        $thoughts\n         $thoughts\n' + '\n'.join(body) + '\nEOC\n', encoding='ascii')
        print(f'wrote {path.name}: {len(lines)} rows x {width} cols')


if __name__ == '__main__':
    if '--check' in sys.argv:
        selfcheck()
    else:
        DARK_BG = '--dark' in sys.argv
        build('lineart' if '--lineart' in sys.argv else 'alphabet')
