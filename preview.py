"""Render fitted ASCII back to bitmaps: mono and colour, light or dark terminal."""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
dark = '--dark' in sys.argv
suffix = '-dark' if dark else ''
art = (ROOT / 'portrait.txt').read_text(encoding='ascii').splitlines()
colours = json.loads((ROOT / f'colors{suffix}.json').read_text(encoding='ascii'))
cell_w, cell_h = 24, 48
font = ImageFont.truetype('/usr/share/fonts/Adwaita/AdwaitaMono-Regular.ttf', 40)
size = (max(map(len, art)) * cell_w + 8, len(art) * cell_h + 8)
paper, default_ink = ('#1e1e1e', '#e8e8e8') if dark else ('white', 'black')

for coloured in (False, True):
    name = f'ascii-preview{suffix}{"-color" if coloured else ""}.png'
    canvas = Image.new('RGB', size, paper)
    draw = ImageDraw.Draw(canvas)
    for y, line in enumerate(art):
        for x, char in enumerate(line):
            if char == ' ':
                continue
            fill = tuple(colours[y][x]) if coloured else default_ink
            draw.text((x * cell_w + 2, y * cell_h), char, fill=fill, font=font)
    canvas.save(ROOT / name)
    print('wrote', name, size)
