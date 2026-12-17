"""Validate every generated cowfile with the real cowsay/cowthink binaries.

Checks ANSI-stripped geometry (including trailing background cells), UTF-8
handling, and that colourless files contain no SGR escapes.  The expected art
comes from data/large/manifest.json written by generate.py.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MANIFEST = ROOT / 'data' / 'large' / 'manifest.json'
ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')


def main():
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
    failures = []
    for item in manifest:
        path = ROOT / item['file']
        expected = '\n'.join(item['expected_art']) + '\n'
        for program in ('cowsay', 'cowthink'):
            try:
                result = subprocess.run(
                    [program, '-f', str(path), 'Hello!'],
                    capture_output=True, check=True)
                text = result.stdout.decode('utf-8')
            except Exception as exc:  # noqa: BLE001
                failures.append((item['file'], program, repr(exc)))
                continue
            plain = ANSI_RE.sub('', text) if item['colored'] else text
            if not plain.endswith(expected):
                failures.append((item['file'], program,
                                 'geometry mismatch: tail=' + repr(plain[-120:])))
            if ('\x1b[' in text) != item['colored']:
                failures.append((item['file'], program, 'ANSI presence mismatch'))
        if not path.exists():
            failures.append((item['file'], '-', 'missing file'))
    for item in manifest:
        status = 'PASS' if not any(f[0] == item['file'] for f in failures) else 'FAIL'
        print(f"{status} {item['file']}: {item['cols']}x{item['rows']} "
              f"cells={item['nonblank_cells']} bytes={item['bytes']} "
              f"{'colour' if item['colored'] else 'plain'} "
              f"{'unicode' if item['unicode'] else 'ascii'}")
    if failures:
        print('\nFAILURES:')
        for f in failures:
            print(' ', f)
        raise SystemExit(1)
    print(f'\nAll {len(manifest)} cowfiles pass cowsay and cowthink.')


if __name__ == '__main__':
    main()
