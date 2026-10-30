"""Verify the cowfiles with real cowsay/cowthink: ASCII-only, exact geometry.

--dark checks the -dark colour variant against a dark terminal.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
suffix = '-dark' if '--dark' in sys.argv else ''
art = (ROOT / 'portrait.txt').read_text(encoding='ascii').splitlines()

for mode in ('mono', 'color'):
    path = ROOT / (f'portrait{suffix}-color.cow' if mode == 'color' else 'portrait-mono.cow')
    assert path.read_text(encoding='ascii')
    for program in ('cowsay', 'cowthink'):
        result = subprocess.run([program, '-f', str(path), 'Hello!'], capture_output=True, check=True).stdout
        output = result.decode('ascii')
        plain = re.sub(r'\x1b\[[0-9;]*m', '', output)
        assert plain.endswith('\n'.join(art) + '\n'), (mode, program)
        assert ('\x1b[' in output) == (mode == 'color')
        print(f'PASS {program} {mode}{suffix}: {len(art)} rows x {len(art[0])} cols, geometry intact')
