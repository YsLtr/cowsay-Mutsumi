"""Generate the extra cowfiles, previews and comparison sheets.

Usage:
    python tools/large/generate.py            # build everything

The generated files live under cowfiles/<size>/<theme>/<mode>/ and
previews/<size>/<theme>/<mode>/.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Optional

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import textart as ta  # noqa: E402

COWFILES = ROOT / 'cowfiles'
PREVIEWS = ROOT / 'previews'
MANIFEST = ROOT / 'data' / 'large' / 'manifest.json'
DARK_PAPER = ta.DARK_PAPER
WHITE = (255, 255, 255)
LABEL_FONT = '/usr/share/fonts/TTF/MesloLGSNerdFontMono-Regular.ttf'


def blank(cols: int, rows: int):
    return [[None] * cols for _ in range(rows)]


def legacy_candidate(dark: bool) -> ta.Candidate:
    """Reconstruct the project's committed art/colours for comparison sheets."""
    classic = ROOT / 'data' / 'classic'
    art = (classic / 'portrait.txt').read_text(encoding='ascii').splitlines()
    art = [line.ljust(30) for line in art]
    colours = json.loads((classic / ('colors-dark.json' if dark else 'colors.json'))
                         .read_text(encoding='ascii'))
    colours = [[tuple(c) for c in row] for row in colours]
    return ta.Candidate('current-30x16' + ('-dark' if dark else ''),
                        'legacy', 30, 16, dark, art, colours, blank(30, 16),
                        kind='text', colored=True, unicode=False)


# (stem, mode, cols, rows, dark, title)
def variant_specs():
    specs = []
    for mode in ('lineart', 'ascii-bg', 'braille-fg', 'braille-bg', 'braille-opt'):
        for cols, rows in ((59, 30), (79, 40)):
            for dark in (False, True):
                suffix = '-dark' if dark else ''
                specs.append((f'mutsumi-{mode}-{cols}x{rows}{suffix}', mode, cols, rows,
                              dark, f'Mutsumi {mode} {cols}x{rows} '
                                    f'{"dark" if dark else "light"} terminal'))
    # Pure monochrome variants (plain text, terminal default foreground).
    specs += [
        ('mutsumi-lineart-mono-79x40', 'lineart-mono', 79, 40, False,
         'Mutsumi pure ASCII line art, monochrome, 79x40'),
        ('mutsumi-braille-mono-79x40', 'braille-mono', 79, 40, False,
         'Mutsumi Braille line art, monochrome, 79x40'),
        ('mutsumi-halfblock-59x30', 'halfblock', 59, 30, False,
         'Mutsumi half-block truecolor, 59x30'),
        ('mutsumi-halfblock-79x40', 'halfblock', 79, 40, False,
         'Mutsumi half-block truecolor, 79x40'),
    ]
    return specs


def make_sheet(entries, path: Path, paper, cols: int = 3, panel_w: int = 460):
    """entries: list of (label, PIL image).  Compose a labelled grid."""
    pad = 18
    label_h = 34
    font = ImageFont.truetype(LABEL_FONT, 20)
    resized = []
    for label, img in entries:
        w, h = img.size
        nh = round(panel_w * h / w)
        resized.append((label, img.resize((panel_w, nh), Image.LANCZOS)))
    panel_h = max(im.size[1] for _, im in resized)
    rows = (len(resized) + cols - 1) // cols
    cell_h = label_h + panel_h + pad
    sheet_w = cols * panel_w + (cols + 1) * pad
    sheet_h = rows * cell_h + (rows + 1) * pad
    sheet = Image.new('RGB', (sheet_w, sheet_h), paper)
    draw = ImageDraw.Draw(sheet)
    text_col = (230, 230, 230) if ta.rel_luminance(paper) < 0.2 else (20, 20, 20)
    for i, (label, im) in enumerate(resized):
        r, c = divmod(i, cols)
        x = pad + c * (panel_w + pad)
        y = pad + r * (cell_h + pad)
        draw.text((x, y), label, fill=text_col, font=font)
        # Center vertically in the panel area; panel heights only differ a little.
        iy = y + label_h + (panel_h - im.size[1]) // 2
        sheet.paste(im, (x, iy))
    sheet.save(path)
    print('wrote', path.relative_to(ROOT), sheet.size)


def main():
    COWFILES.mkdir(parents=True, exist_ok=True)
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    manifest = []
    cache = {}

    def get(mode, cols, rows, dark):
        key = (mode, cols, rows, dark)
        if key not in cache:
            cache[key] = ta.make_candidate(mode, cols, rows, dark=dark)
        return cache[key]

    for stem, mode, cols, rows, dark, title in variant_specs():
        cand = get(mode, cols, rows, dark)
        theme = 'mono' if mode.endswith('-mono') else ('dark' if dark else 'light')
        variant_dir = COWFILES / f'{cols}x{rows}' / theme / mode
        preview_dir = PREVIEWS / f'{cols}x{rows}' / theme / mode
        path = variant_dir / f'{stem}.cow'
        ta.write_cow(cand, path, title)
        paper = DARK_PAPER if dark else WHITE
        preview_dir.mkdir(parents=True, exist_ok=True)
        preview = preview_dir / f'{stem}.png'
        ta.render(cand, paper=paper).save(preview)
        previews = [preview.relative_to(ROOT).as_posix()]
        # Half-block is a full raster image: also show it on the opposite theme.
        if mode == 'halfblock':
            other = DARK_PAPER if paper == WHITE else WHITE
            name = f'{stem}-{"darkpaper" if paper == WHITE else "lightpaper"}.png'
            extra = preview_dir / name
            ta.render(cand, paper=other).save(extra)
            previews.append(extra.relative_to(ROOT).as_posix())
        art = cand.padded_art()
        expected = [line.rstrip() for line in art] if not cand.colored else art
        manifest.append({
            'file': path.relative_to(ROOT).as_posix(),
            'preview': preview.relative_to(ROOT).as_posix(),
            'previews': previews,
            'mode': mode,
            'cols': cols,
            'rows': rows,
            'dark': dark,
            'colored': cand.colored,
            'unicode': cand.unicode,
            'bytes': path.stat().st_size,
            'nonblank_cells': int(sum(ch != ' ' for line in cand.art for ch in line)),
            'expected_art': expected,
        })
        print(f'wrote {path.name}: {path.stat().st_size} bytes, '
              f'{cols}x{rows}, colored={cand.colored}, unicode={cand.unicode}')

    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')

    # ---- comparison sheets -------------------------------------------------
    source = ta.image  # the cropped source
    # Light theme sheet
    light_entries = [
        ('source (crop 955x973)', source),
        ('current: ASCII line art 30x16', ta.render(legacy_candidate(False), WHITE)),
        ('ASCII + bg, 79x40', ta.render(get('ascii-bg', 79, 40, False), WHITE)),
        ('Braille line art + bg, 79x40', ta.render(get('braille-bg', 79, 40, False), WHITE)),
        ('Optimal 2-colour Braille, 79x40', ta.render(get('braille-opt', 79, 40, False), WHITE)),
        ('Half-block, 79x40', ta.render(get('halfblock', 79, 40, False), WHITE)),
    ]
    # Dark theme sheet
    dark_entries = [
        ('current: ASCII line art 30x16', ta.render(legacy_candidate(True), DARK_PAPER)),
        ('ASCII line art, 79x40', ta.render(get('lineart', 79, 40, True), DARK_PAPER)),
        ('ASCII + bg, 79x40', ta.render(get('ascii-bg', 79, 40, True), DARK_PAPER)),
        ('Braille line art + bg, 79x40', ta.render(get('braille-bg', 79, 40, True), DARK_PAPER)),
        ('Optimal 2-colour Braille, 79x40', ta.render(get('braille-opt', 79, 40, True), DARK_PAPER)),
        ('Half-block, 79x40', ta.render(get('halfblock', 79, 40, False), DARK_PAPER)),
    ]
    # Compact dark sheet
    compact_entries = [
        ('current 30x16', ta.render(legacy_candidate(True), DARK_PAPER)),
        ('ASCII + bg 59x30', ta.render(get('ascii-bg', 59, 30, True), DARK_PAPER)),
        ('Braille + bg 59x30', ta.render(get('braille-bg', 59, 30, True), DARK_PAPER)),
        ('Optimal Braille 59x30', ta.render(get('braille-opt', 59, 30, True), DARK_PAPER)),
        ('Half-block 59x30', ta.render(get('halfblock', 59, 30, False), DARK_PAPER)),
        ('lineart 59x30', ta.render(get('lineart', 59, 30, True), DARK_PAPER)),
    ]
    compare_dir = PREVIEWS / 'compare'
    compare_dir.mkdir(parents=True, exist_ok=True)
    make_sheet(light_entries, compare_dir / 'compare-light.png', WHITE)
    make_sheet(dark_entries, compare_dir / 'compare-dark.png', DARK_PAPER)
    make_sheet(compact_entries, compare_dir / 'compare-59x30-dark.png', DARK_PAPER)


if __name__ == '__main__':
    main()
