"""Validate the 30x16 capability matrix with real cowsay/cowthink.

Besides geometry, this verifies the capability promises in manifest.json:
  * mono files contain no ESC bytes at all;
  * fg-only files contain no background SGR, and bg-only files no foreground SGR;
  * tc files use 38;2/48;2, 256 files use 38;5/48;5, 16 files use 30-97,
    8 files use only 30-37/40-47;
  * ASCII-only profiles contain no non-ASCII art characters.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MANIFEST = ROOT / 'data' / '30x16' / 'manifest.json'
ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')
FG_PATTERNS = [
    re.compile(r'\x1b\[38[;2;5]'),      # 38;2 / 38;5
    re.compile(r'\x1b\[39m'),           # default fg
    re.compile(r'\x1b\[3[0-7]m'),       # basic fg
    re.compile(r'\x1b\[9[0-7]m'),       # bright fg
]
BG_PATTERNS = [
    re.compile(r'\x1b\[48[;2;5]'),
    re.compile(r'\x1b\[49m'),
    re.compile(r'\x1b\[4[0-7]m'),
    re.compile(r'\x1b\[10[0-7]m'),
]


def any_match(patterns, text):
    return any(p.search(text) for p in patterns)


def check_capability(item, text):
    errors = []
    fg_mode, bg_mode = item['fg_mode'], item['bg_mode']
    unicode = item['unicode']
    depth = item['depth']
    if not unicode and any(ord(ch) > 127 for line in item['expected_art'] for ch in line):
        errors.append('non-ASCII art in an ASCII-only profile')
    if not item['ansi']:
        if '\x1b' in text:
            errors.append('no-ANSI profile emitted ESC')
        return errors
    if fg_mode == 'none' and any_match(FG_PATTERNS, text):
        errors.append('fg_mode=none but foreground SGR present')
    if bg_mode == 'none' and any_match(BG_PATTERNS, text):
        errors.append('bg_mode=none but background SGR present')
    # Colour-depth promises for each enabled channel.
    if fg_mode != 'none':
        if fg_mode == 'tc' and '38;2;' not in text:
            errors.append('fg tc missing 38;2')
        if fg_mode == '256':
            if '38;5;' not in text:
                errors.append('fg 256 missing 38;5')
            if '38;2;' in text:
                errors.append('fg 256 contains truecolor')
        if fg_mode == '16':
            if '38;5;' in text or '38;2;' in text:
                errors.append('fg 16 contains 256/truecolor code')
            if not any_match([FG_PATTERNS[2], FG_PATTERNS[3]], text):
                errors.append('fg 16 missing basic/bright SGR')
        if fg_mode == '8':
            if '38;' in text or any_match([FG_PATTERNS[3]], text):
                errors.append('fg 8 contains non-basic SGR')
            if not any_match([FG_PATTERNS[2]], text):
                errors.append('fg 8 missing basic SGR')
    if bg_mode != 'none':
        if bg_mode == 'tc' and '48;2;' not in text:
            errors.append('bg tc missing 48;2')
        if bg_mode == '256':
            if '48;5;' not in text:
                errors.append('bg 256 missing 48;5')
            if '48;2;' in text:
                errors.append('bg 256 contains truecolor')
        if bg_mode == '16':
            if '48;5;' in text or '48;2;' in text:
                errors.append('bg 16 contains 256/truecolor code')
            if not any_match([BG_PATTERNS[2], BG_PATTERNS[3]], text):
                errors.append('bg 16 missing basic/bright SGR')
        if bg_mode == '8':
            if '48;' in text or any_match([BG_PATTERNS[3]], text):
                errors.append('bg 8 contains non-basic SGR')
            if not any_match([BG_PATTERNS[2]], text):
                errors.append('bg 8 missing basic SGR')
    return errors


def main():
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
    failures = []
    for item in manifest:
        path = ROOT / item['file']
        expected = '\n'.join(item['expected_art']) + '\n'
        if item['cols'] != 30 or item['rows'] != 16:
            failures.append((item['file'], 'not 30x16'))
        for program in ('cowsay', 'cowthink'):
            try:
                result = subprocess.run([program, '-f', str(path), 'Hello!'],
                                        capture_output=True, check=True)
                text = result.stdout.decode('utf-8')
            except Exception as exc:  # noqa: BLE001
                failures.append((item['file'], program, repr(exc)))
                continue
            plain = ANSI_RE.sub('', text)
            if not plain.endswith(expected):
                failures.append((item['file'], program,
                                 'geometry mismatch: tail=' + repr(plain[-120:])))
            if ('\x1b[' in text) != item['ansi']:
                failures.append((item['file'], program, 'ANSI presence mismatch'))
            for err in check_capability(item, text):
                failures.append((item['file'], program, err))
    for item in manifest:
        ok = not any(f[0] == item['file'] for f in failures)
        print(f"{'PASS' if ok else 'FAIL'} {item['file']}: "
              f"{item['profile']} {item['theme']}/{item['depth']} "
              f"fg={item['fg_mode']} bg={item['bg_mode']} "
              f"{'ansi' if item['ansi'] else 'no-ansi'} "
              f"{'unicode' if item['unicode'] else 'ascii'} "
              f"{item['bytes']}B")
    if failures:
        print('\nFAILURES:')
        for f in failures:
            print(' ', f)
        raise SystemExit(1)
    print(f'\nAll {len(manifest)} compact cowfiles pass cowsay + cowthink '
          f'and the capability assertions.')


if __name__ == '__main__':
    main()
