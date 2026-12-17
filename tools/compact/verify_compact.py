"""Validate the capability matrix of every size with real cowsay/cowthink.

Besides geometry, this verifies the capability promises in manifest.json:
  * mono files contain no ESC bytes at all;
  * fg-only files contain no background SGR, and bg-only files no foreground SGR;
  * tc and 16-bit files use 38;2/48;2; 8-bit files use 38;5/48;5 with
    deterministic xterm indices 16-255; ANSI 16-colour files use 30-97; ANSI
    8-colour files use only 30-37/40-47;
  * ASCII-only profiles contain no non-ASCII art characters.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SIZES = {'30x16': (30, 16), '59x30': (59, 30), '79x40': (79, 40)}
# The committed 30x16 classic line art is verified by tools/classic/verify.py
# and is the only set of files deliberately absent from a manifest.
CLASSIC_FILES = {
    '30x16': {
        'cowfiles/30x16/light/legacy-lineart/portrait-color.cow',
        'cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow',
        'cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow',
    },
}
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


def load_manifest(size: str):
    manifest_path = ROOT / 'data' / size / 'manifest.json'
    return json.loads(manifest_path.read_text(encoding='utf-8'))


def check_completeness(size: str, manifest) -> list[str]:
    """Every cowfile on disk is either in the manifest or a 30x16 classic."""
    errors = []
    on_disk = {p.relative_to(ROOT).as_posix()
               for p in (ROOT / 'cowfiles' / size).rglob('*.cow')}
    listed = {item['file'] for item in manifest}
    classic = CLASSIC_FILES.get(size, set())
    for path in sorted(on_disk - listed - classic):
        errors.append(f'{size}: cowfile on disk but not in manifest: {path}')
    for path in sorted(listed - on_disk):
        errors.append(f'{size}: manifest file missing on disk: {path}')
    return errors


def check_parity(manifests) -> list[str]:
    """All sizes must carry exactly the same capability matrix."""
    errors = []
    sets = {
        size: {(item['profile'], item['theme'], item['depth'])
               for item in manifest if item['profile'] != 'legacy-lineart'}
        for size, manifest in manifests.items()
    }
    if not sets:
        return errors
    base_size = next(iter(sets))
    base = sets[base_size]
    for size, variants in sets.items():
        if variants != base:
            only_base = sorted(base - variants)
            only_size = sorted(variants - base)
            errors.append(
                f'{size} capability matrix differs from {base_size}: '
                f'missing={only_base[:5]} extra={only_size[:5]}')
    return errors


def verify_size(size: str, cols: int, rows: int, manifest):
    failures = []
    for item in manifest:
        path = ROOT / item['file']
        expected = '\n'.join(item['expected_art']) + '\n'
        if item['cols'] != cols or item['rows'] != rows:
            failures.append((item['file'], f'not {size}'))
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
    print(f'All {len(manifest)} {size} cowfiles pass cowsay + cowthink '
          f'and the capability assertions.')
    return len(manifest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sizes', '--size', dest='sizes',
                    default=','.join(SIZES),
                    help='comma separated sizes (default: all)')
    args = ap.parse_args()
    sizes = tuple(dict.fromkeys(
        s.strip().replace('\u00d7', 'x') for s in args.sizes.split(',')
        if s.strip()))
    for size in sizes:
        if size not in SIZES:
            raise SystemExit(f'unknown size: {size}')
    manifests = {}
    completeness_failures = []
    for size in sizes:
        manifest = load_manifest(size)
        manifests[size] = manifest
        completeness_failures += check_completeness(size, manifest)
    completeness_failures += check_parity(manifests)
    if completeness_failures:
        print('COMPLETENESS FAILURES:')
        for failure in completeness_failures:
            print(' ', failure)
        raise SystemExit(1)
    print()
    total = 0
    for size in sizes:
        print(f'== {size} ==')
        total += verify_size(size, *SIZES[size], manifests[size])
    print(f'\nAll {total} cowfiles pass cowsay + cowthink and the capability '
          f'assertions.')


if __name__ == '__main__':
    main()
