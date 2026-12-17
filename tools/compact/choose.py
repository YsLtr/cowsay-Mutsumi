"""Pick a cowfile for a terminal capability profile and output size.

Examples:
    # dark Ghostty: truecolor fg+bg and Unicode
    python tools/compact/choose.py --unicode --theme dark --fg tc --bg tc
    # same profile at the larger 59x30 / 79x40 resolutions
    python tools/compact/choose.py --size 79x40 --unicode --theme dark --fg tc --bg tc
    # no background blocks, Unicode, foreground only
    python tools/compact/choose.py --unicode --fg 8 --bg none
    # only background colours, no foreground colours, no default-fg reliance
    python tools/compact/choose.py --fg none --bg 8 --no-default-fg
    # maximum compatibility: no colour, no ANSI, no Unicode
    python tools/compact/choose.py --fg none --bg none --ascii

Depth suffixes mean bit depths: ``tc`` (24-bit), ``16`` (16-bit RGB565),
``8`` (8-bit, 256-colour palette), plus the ANSI palette fallbacks ``16c``
(16 colours) and ``8c`` (8 colours).  The legacy alias ``256`` maps to ``8``.

``choose()`` returns a repository-relative path under
``cowfiles/<size>/<theme>/<profile>/``; the CLI prints it as an absolute path.
The default size is 30x16; 59x30 and 79x40 have the same capability matrix.
Use ``--no-default-fg`` when the terminal's default text colour cannot be
relied on to contrast with background blocks (e.g. unknown/custom theme);
the selector then returns the background-only colour mosaic.
"""
from __future__ import annotations

import argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def choose(fg: str, bg: str, unicode_ok: bool, theme: str,
           style: str = 'auto', default_fg_ok: bool = True,
           size: str = '30x16') -> str:
    """Return the repository-relative path of the matching cowfile."""
    aliases = {'256': '8'}
    fg = aliases.get(fg, fg)
    bg = aliases.get(bg, bg)

    def path(profile: str, theme_dir: str, name: str) -> str:
        return f'cowfiles/{size}/{theme_dir}/{profile}/{name}'

    fg = fg if fg != 'none' else 'none'
    bg = bg if bg != 'none' else 'none'
    if fg == 'none' and bg == 'none':
        profile = 'braille-mono' if unicode_ok else 'ascii-mono'
        return path(profile, 'mono', f'mutsumi-{profile}.cow')
    if fg != 'none' and bg == 'none':
        profile = 'braille-fg' if unicode_ok else 'ascii-fg'
        return path(profile, theme,
                    f'mutsumi-{profile}-{theme}-{fg}.cow')
    if fg == 'none' and bg != 'none':
        if not default_fg_ok or theme == 'dark':
            # Bright blocks + no fg colour cannot keep the terminal's light
            # default text readable on a dark terminal; use the background-only
            # bright mosaic instead.
            profile = 'mosaic-bgonly'
            return path(profile, theme,
                        f'mutsumi-{profile}-{theme}-{bg}.cow')
        profile = 'braille-bgonly' if unicode_ok else 'ascii-bgonly'
        return path(profile, 'light',
                    f'mutsumi-{profile}-light-{bg}.cow')
    if fg != bg:
        raise SystemExit('fg and bg colour depths must be equal in this matrix')
    depth = fg
    if not unicode_ok:
        if style not in ('auto', 'lineart'):
            raise SystemExit(f'style {style!r} needs Unicode; use --ascii or style=lineart')
        profile = 'ascii-fgbg'
        return path(profile, theme, f'mutsumi-{profile}-{theme}-{depth}.cow')
    if style == 'pixel':
        profile = 'halfblock-fgbg'
        return path(profile, theme, f'mutsumi-{profile}-{theme}-{depth}.cow')
    if style == 'lineart':
        profile = 'braille-fgbg'
        return path(profile, theme, f'mutsumi-{profile}-{theme}-{depth}.cow')
    if style in ('auto', 'opt'):
        profile = 'brailleopt-fgbg'
        return path(profile, theme, f'mutsumi-{profile}-{theme}-{depth}.cow')
    raise SystemExit(f'unknown style: {style}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fg', default='tc',
                    choices=('none', 'tc', '16', '8', '16c', '8c', '256'),
                    help='foreground colour depth: tc/16/8/16c/8c or none '
                         '(256 is an alias for 8)')
    ap.add_argument('--bg', default='tc',
                    choices=('none', 'tc', '16', '8', '16c', '8c', '256'),
                    help='background colour depth: tc/16/8/16c/8c or none '
                         '(256 is an alias for 8)')
    ap.add_argument('--unicode', action='store_true',
                    help='terminal/font can display Braille and block characters')
    ap.add_argument('--ascii', action='store_true', help='ASCII-only terminal')
    ap.add_argument('--theme', default='dark', choices=('light', 'dark'),
                    help='terminal background (default dark)')
    ap.add_argument('--size', default='30x16',
                    choices=('30x16', '59x30', '79x40'),
                    help='art resolution (default 30x16); all sizes share the '
                         'same capability matrix')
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
    relpath = choose(args.fg, args.bg, unicode_ok, args.theme, args.style,
                     not args.no_default_fg, args.size)
    path = ROOT / relpath
    if not path.exists():
        raise SystemExit(f'missing variant: {path}\n'
                         f'Regenerate with: python {HERE / "generate_compact.py"} '
                         f'--sizes {args.size}')
    print(path)


if __name__ == '__main__':
    main()
