"""Pick a 30x16 cowfile for a terminal capability profile.

Examples:
    # dark Ghostty: truecolor fg+bg and Unicode
    python research/compact/choose.py --unicode --theme dark --fg tc --bg tc
    # no background blocks, Unicode, foreground only
    python research/compact/choose.py --unicode --fg 256 --bg none
    # only background colours, no foreground colours, no default-fg reliance
    python research/compact/choose.py --fg none --bg 256 --no-default-fg
    # maximum compatibility: no colour, no ANSI, no Unicode
    python research/compact/choose.py --fg none --bg none --ascii

The printed path is relative to this directory's ``variants/`` folder.
Use ``--no-default-fg`` when the terminal's default text colour cannot be
relied on to contrast with background blocks (e.g. unknown/custom theme);
the selector then returns the background-only colour mosaic.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import compactlib as cl

HERE = Path(__file__).resolve().parent


def choose(fg: str, bg: str, unicode_ok: bool, theme: str,
           style: str = 'auto', default_fg_ok: bool = True) -> str:
    fg = fg if fg != 'none' else 'none'
    bg = bg if bg != 'none' else 'none'
    if fg == 'none' and bg == 'none':
        return ('mutsumi-braille-mono.cow' if unicode_ok
                else 'mutsumi-ascii-mono.cow')
    if fg != 'none' and bg == 'none':
        base = 'braille-fg' if unicode_ok else 'ascii-fg'
        return f'mutsumi-{base}-{theme}-{fg}.cow'
    if fg == 'none' and bg != 'none':
        if not default_fg_ok or theme == 'dark':
            # Bright blocks + no fg colour cannot keep the terminal's light
            # default text readable on a dark terminal; use the background-only
            # bright mosaic instead.
            return f'mutsumi-mosaic-bgonly-{theme}-{bg}.cow'
        base = 'braille-bgonly' if unicode_ok else 'ascii-bgonly'
        return f'mutsumi-{base}-light-{bg}.cow'
    if fg != bg:
        raise SystemExit('fg and bg colour depths must be equal in this matrix')
    depth = fg
    if not unicode_ok:
        if style not in ('auto', 'lineart'):
            raise SystemExit(f'style {style!r} needs Unicode; use --ascii or style=lineart')
        return f'mutsumi-ascii-fgbg-{theme}-{depth}.cow'
    if style == 'pixel':
        return f'mutsumi-halfblock-fgbg-{theme}-{depth}.cow'
    if style == 'lineart':
        return f'mutsumi-braille-fgbg-{theme}-{depth}.cow'
    if style in ('auto', 'opt'):
        return f'mutsumi-brailleopt-fgbg-{theme}-{depth}.cow'
    raise SystemExit(f'unknown style: {style}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fg', default='tc', choices=('none', 'tc', '256', '16', '8'),
                    help='foreground-colour capability (default tc)')
    ap.add_argument('--bg', default='tc', choices=('none', 'tc', '256', '16', '8'),
                    help='background-colour capability (default tc)')
    ap.add_argument('--unicode', action='store_true',
                    help='terminal/font can display Braille and block characters')
    ap.add_argument('--ascii', action='store_true', help='ASCII-only terminal')
    ap.add_argument('--theme', default='dark', choices=('light', 'dark'),
                    help='terminal background (default dark)')
    ap.add_argument('--style', default='auto',
                    choices=('auto', 'lineart', 'opt', 'pixel'),
                    help='Unicode art preference for fg+bg (default auto=optimal Braille)')
    ap.add_argument('--no-default-fg', action='store_true',
                    help='with fg=none, use the background-only mosaic instead of '
                         'assuming the terminal default text colour is readable')
    args = ap.parse_args()
    if args.unicode and args.ascii:
        raise SystemExit('use either --unicode or --ascii')
    unicode_ok = bool(args.unicode) and not args.ascii
    name = choose(args.fg, args.bg, unicode_ok, args.theme, args.style,
                  not args.no_default_fg)
    path = HERE / 'variants' / name
    if not path.exists():
        raise SystemExit(f'missing variant: {path}\n'
                         f'Regenerate with: python {HERE / "generate_compact.py"}')
    print(path)


if __name__ == '__main__':
    main()
