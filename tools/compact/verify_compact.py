"""Validate the 30x16 capability matrix with real cowsay/cowthink.

Besides geometry, this verifies the capability promises in manifest.json:
  * mono files contain no ESC bytes at all;
  * fg-only files contain no background SGR, and bg-only files no foreground SGR;
  * tc and 16-bit files use 38;2/48;2; 8-bit files use 38;5/48;5 with
    deterministic xterm indices 16-255; ANSI 16-colour files use 30-97; ANSI
    8-colour files use only 30-37/40-47;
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

# RGB565 channel values emitted in 16-bit SGR codes.
RGB565_5BIT = frozenset(int(round(i * 255 / 31)) for i in range(32))
RGB565_6BIT = frozenset(int(round(i * 255 / 63)) for i in range(64))


def any_match(patterns, text):
    return any(p.search(text) for p in patterns)


def check_channel(text, mode, channel):
    """Check the SGR promises for one colour channel."""
    errors = []
    if channel == 'fg':
        prefix = '38'
        basic = FG_PATTERNS[2]
        basic_or_bright = [FG_PATTERNS[2], FG_PATTERNS[3]]
        bright = FG_PATTERNS[3]
        all_patterns = FG_PATTERNS
    else:
        prefix = '48'
        basic = BG_PATTERNS[2]
        basic_or_bright = [BG_PATTERNS[2], BG_PATTERNS[3]]
        bright = BG_PATTERNS[3]
        all_patterns = BG_PATTERNS
    if mode == 'none':
        if any_match(all_patterns, text):
            errors.append(f'{channel}_mode=none but {channel} SGR present')
        return errors
    if mode in ('tc', '16'):
        if f'{prefix};2;' not in text:
            errors.append(f'{channel} {mode} missing {prefix};2')
        if f'{prefix};5;' in text:
            errors.append(f'{channel} {mode} contains 256-colour SGR')
        if mode == '16':
            pat = re.compile(rf'\x1b\[{prefix};2;(\d+);(\d+);(\d+)m')
            for r, g, b in pat.findall(text):
                if (int(r) not in RGB565_5BIT or int(g) not in RGB565_6BIT
                        or int(b) not in RGB565_5BIT):
                    errors.append(f'{channel} 16-bit code not RGB565: '
                                  f'{r};{g};{b}')
                    break
    elif mode == '8':
        if f'{prefix};5;' not in text:
            errors.append(f'{channel} 8 missing {prefix};5')
        if f'{prefix};2;' in text:
            errors.append(f'{channel} 8 contains truecolor')
        if any_match(basic_or_bright, text):
            errors.append(f'{channel} 8 contains theme-dependent ANSI code')
        pat = re.compile(rf'\x1b\[{prefix};5;(\d+)m')
        for value in pat.findall(text):
            if not 16 <= int(value) <= 255:
                errors.append(f'{channel} 8 index outside 16..255: {value}')
                break
    elif mode == '16c':
        if f'{prefix};5;' in text or f'{prefix};2;' in text:
            errors.append(f'{channel} 16c contains 256/truecolor code')
        if not any_match(basic_or_bright, text):
            errors.append(f'{channel} 16c missing basic/bright SGR')
    elif mode == '8c':
        if f'{prefix};' in text or any_match([bright], text):
            errors.append(f'{channel} 8c contains non-basic SGR')
        if not any_match([basic], text):
            errors.append(f'{channel} 8c missing basic SGR')
    else:
        errors.append(f'unknown {channel}_mode: {mode}')
    return errors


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
    errors += check_channel(text, fg_mode, 'fg')
    errors += check_channel(text, bg_mode, 'bg')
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
