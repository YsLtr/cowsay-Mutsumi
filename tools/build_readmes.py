#!/usr/bin/env python3
"""Generate the category READMEs under cowfiles/ from the per-size manifests.

The cowfiles are organised as::

    cowfiles/<size>/<theme>/<method>/<cowfile>

This script writes one README for every size, theme and method directory,
plus the cowfiles/ overview.  It reads data/<size>/manifest.json for each
size and the classic files under cowfiles/30x16/*/legacy-lineart/.  Root
README and the support-directory READMEs are hand-written.

Run from the repository root::

    python3 tools/build_readmes.py
"""
from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COWFILES = ROOT / 'cowfiles'
PREVIEWS = ROOT / 'previews'

SIZE_INFO = {
    '30x16': {
        'summary': '完整能力矩阵：30 列 × 16 行，适合 80×24 等小终端（默认尺寸）。',
        'details': [
            '包含 82 个 capability-matrix 变体（ASCII / Braille / 最优双色 Braille / 半块 / 马赛克），'
            '以及 3 个经典线画文件（`legacy-lineart`）。',
            '亮色、暗色终端分别取色和适配；单色文件集中放在 `mono/`，主题无关。',
            '推荐首选：暗色终端 `dark/brailleopt-fgbg` 的 `tc`，亮色终端 `light/brailleopt-fgbg` 的 `tc`。',
        ],
    },
    '59x30': {
        'summary': '完整能力矩阵：59 列 × 30 行，适合较高的终端窗口。',
        'details': [
            '与 30×16 使用同一套能力矩阵：82 个 capability-matrix 变体 + 3 个 `legacy-lineart` 文件。',
            '亮/暗主题、`tc` / `16` / `8` / `16c` / `8c` 深度与 30×16 一一对应。',
            '加气泡后约 35 行，适合 80×40 或更高终端；推荐首选同 30×16。',
        ],
    },
    '79x40': {
        'summary': '完整能力矩阵：79 列 × 40 行，80 列终端内基本占满一行。',
        'details': [
            '与 30×16 使用同一套能力矩阵：82 个 capability-matrix 变体 + 3 个 `legacy-lineart` 文件。',
            '亮/暗主题、`tc` / `16` / `8` / `16c` / `8c` 深度与 30×16 一一对应。',
            '加气泡后约 45 行；79 列字符画本身占满 80 列终端，消息较长时用 `-W` 收窄气泡。',
        ],
    },
}

THEME_INFO = {
    'light': {
        'label': '亮色终端',
        'summary': '按亮色页面取色。彩色变体保留源图的亮色填充，深色墨线压在亮色背景上。',
        'note': '`bgonly` 只提供亮色版本：它不输出前景 SGR，依赖终端默认的深色文字。',
    },
    'dark': {
        'label': '暗色终端',
        'summary': '按暗色页面（默认假设 `#1e1e1e`）重新取色；亮色内部填充保留，透明区域由终端暗色页面承担。',
        'note': '没有 `bgonly` 暗色线稿版：亮色背景块 + 默认浅色文字无法同时保证对比度，改用 `mosaic-bgonly` 作为无前景色兜底。',
    },
    'mono': {
        'label': '单色',
        'summary': '不含任何 ANSI 颜色，同一文件在亮色和暗色终端上通用。',
        'note': '预览同时给出亮色页面和暗色页面两种效果。',
    },
}

METHOD_TITLE = {
    'ascii-mono': 'ASCII 单色线画',
    'braille-mono': 'Braille 单色线画',
    'ascii-fg': 'ASCII 线画 · 仅前景色',
    'braille-fg': 'Braille 线画 · 仅前景色',
    'ascii-bgonly': 'ASCII 线画 · 仅背景色',
    'braille-bgonly': 'Braille 线画 · 仅背景色',
    'ascii-fgbg': 'ASCII 线画 · 前景 + 背景',
    'braille-fgbg': 'Braille 线画 · 前景 + 背景',
    'brailleopt-fgbg': '最优双色 Braille · 前景 + 背景',
    'halfblock-fgbg': '半块像素画 · 前景 + 背景',
    'mosaic-bgonly': '纯背景色马赛克',
    'legacy-lineart': '经典线画',
}

METHOD_SUMMARY = {
    'ascii-mono': '纯 ASCII 线画，无 ANSI 颜色；亮/暗终端共用。',
    'braille-mono': 'Braille 点阵线画，无 ANSI 颜色；需要 Unicode Braille 字体覆盖。',
    'ascii-fg': '纯 ASCII 线画 + 仅前景色，不输出背景 SGR。',
    'braille-fg': 'Braille 点阵线画 + 仅前景色，不输出背景 SGR。',
    'ascii-bgonly': '纯 ASCII 线画 + 仅背景色；不输出前景 SGR，依赖终端默认深色文字，只提供亮色终端版本。',
    'braille-bgonly': 'Braille 线画 + 仅背景色；不输出前景 SGR，依赖终端默认深色文字，只提供亮色终端版本。',
    'ascii-fgbg': '纯 ASCII 线画 + 前景色 + 背景色块。',
    'braille-fgbg': 'Braille 点阵线稿 + 前景色 + 背景色块；比最优双色版更“线稿”。',
    'brailleopt-fgbg': '每格从 Braille 点阵与前景/背景双色组合中优化选择；综合指标最好，首选推荐。',
    'halfblock-fgbg': 'Unicode 上下半块字符拼像素画，色块最完整；适合像素风。',
    'mosaic-bgonly': '仅用背景色块（空格 + 背景 SGR）拼出马赛克，无字符、无前景色；暗色终端无前景色时的兜底。',
    'legacy-lineart': '经典版：骨架/PCA 生成的 ASCII 线画；仅前景真彩色（或黑白），无背景块。',
}

METHOD_NOTES = {
    'ascii-mono': [
        '全部字符为 7-bit ASCII，不依赖 Unicode 字体。',
        '没有 ANSI 转义，亮色和暗色终端共用同一文件。',
        '只保留线稿，不含背景填充。',
    ],
    'braille-mono': [
        '需要 Unicode Braille（U+2800–U+28FF）字体覆盖。',
        '没有 ANSI 转义，主题无关。',
        '点阵线条比 ASCII 线画更细。',
    ],
    'ascii-fg': [
        '不输出任何背景 SGR（48/49）。',
        '`light` 主题取原图墨色；`dark` 主题改用浅色墨线，以适应暗色页面。',
    ],
    'braille-fg': [
        '不输出任何背景 SGR（48/49）。',
        '`dark` 版本使用浅色墨线；透明区域由终端页面透出。',
    ],
    'ascii-bgonly': [
        '不输出前景 SGR（38/39），文字使用终端默认深色前景；因此只提供 `light` 版本。',
        '暗色终端无前景色时的替代是 `mosaic-bgonly` 的 `dark` 版本。',
    ],
    'braille-bgonly': [
        '不输出前景 SGR（38/39），文字使用终端默认深色前景；因此只提供 `light` 版本。',
        '暗色终端无前景色时的替代是 `mosaic-bgonly` 的 `dark` 版本。',
    ],
    'ascii-fgbg': [
        '同时输出前景 SGR 与背景 SGR；背景为源图采样填充色。',
        '背景亮块上的线条使用深色墨线；透明区域由终端页面透出。',
    ],
    'braille-fgbg': [
        '同时输出前景 SGR 与背景 SGR；Braille 点阵勾勒线稿。',
        '比 `brailleopt-fgbg` 更接近传统线稿观感，但整体指标略低。',
    ],
    'brailleopt-fgbg': [
        '每格从 Braille 点阵与前景/背景双色组合中优化选择。',
        '本机 Ghostty 暗色终端首选；亮色终端同样推荐。',
    ],
    'halfblock-fgbg': [
        '只使用 U+2580 / U+2584 半块字符与前景/背景色。',
        '色块完整，线条感弱于 Braille；适合像素画风格。',
    ],
    'mosaic-bgonly': [
        '画面由空格和背景色块组成，没有可见字符。',
        '不依赖终端默认前景色，适合未知主题或无前景色能力的终端。',
    ],
    'legacy-lineart': [
        '经典版只保留 ASCII 线画 + 前景色，无背景块，也不做鲜艳度提升。',
        '`light` / `dark` 彩色版输出真彩色前景；`mono` 版无 ANSI。',
    ],
}

# Recommended reading order in the per-theme tables (same matrix for every size).
METHOD_ORDER = {
    'light': ['brailleopt-fgbg', 'halfblock-fgbg', 'braille-fgbg', 'ascii-fgbg',
              'braille-fg', 'ascii-fg', 'mosaic-bgonly', 'braille-bgonly',
              'ascii-bgonly', 'legacy-lineart'],
    'dark': ['brailleopt-fgbg', 'halfblock-fgbg', 'braille-fgbg', 'ascii-fgbg',
             'braille-fg', 'ascii-fg', 'mosaic-bgonly', 'legacy-lineart'],
    'mono': ['ascii-mono', 'braille-mono', 'legacy-lineart'],
}

DEPTH_LABEL = {
    'tc': 'tc（24-bit）',
    '16': '16-bit（RGB565）',
    '8': '8-bit（256 色）',
    '16c': 'ANSI 16 色（4-bit）',
    '8c': 'ANSI 8 色（3-bit）',
    'mono': 'mono（无颜色）',
}
DEPTH_ORDER = ('tc', '16', '8', '16c', '8c', 'mono')
DARK_PAPER = '#1e1e1e'

# Arguments that make tools/compact/choose.py select each 30x16 profile.
# --theme is added separately for light/dark method directories.
SELECTOR_BASE = {
    'ascii-mono': '--fg none --bg none --ascii',
    'braille-mono': '--fg none --bg none --unicode',
    'ascii-fg': '--ascii --fg tc --bg none',
    'braille-fg': '--unicode --fg tc --bg none',
    'ascii-bgonly': '--ascii --fg none --bg tc',
    'braille-bgonly': '--unicode --fg none --bg tc',
    'ascii-fgbg': '--ascii --fg tc --bg tc',
    'braille-fgbg': '--unicode --fg tc --bg tc --style lineart',
    'brailleopt-fgbg': '--unicode --fg tc --bg tc --style opt',
    'halfblock-fgbg': '--unicode --fg tc --bg tc --style pixel',
}


def size_label(size: str) -> str:
    return size.replace('x', '×')


def rel(from_dir: str, to_file: str) -> str:
    """Relative link from a repo-relative directory to a repo-relative file."""
    return Path(os.path.relpath(ROOT / to_file, ROOT / from_dir)).as_posix()


def fmt_bytes(n: int) -> str:
    return f'{n:,} B'


def read_manifests():
    manifests = {}
    for size in ('30x16', '59x30', '79x40'):
        path = ROOT / 'data' / size / 'manifest.json'
        if path.exists():
            manifests[size] = json.loads(path.read_text(encoding='utf-8'))
    return manifests


def build_cats():
    """Return {(size, theme, method): {'files': [...]}} with classic entries."""
    manifests = read_manifests()
    cats: dict = defaultdict(lambda: {'files': []})

    for size, manifest in manifests.items():
        for item in manifest:
            theme = 'mono' if item['theme'] == 'any' else item['theme']
            method = item['profile']
            cats[(size, theme, method)]['files'].append({
                'depth': item['depth'],
                'file': item['file'],
                'bytes': item['bytes'],
                'previews': item['previews'],
                'unicode': item['unicode'],
                'fg': item['fg_mode'] != 'none',
                'bg': item['bg_mode'] != 'none',
                'ansi': item['ansi'],
                'charset': ('Unicode Braille' if method.startswith('braille')
                            else 'Unicode 半块' if method.startswith('halfblock')
                            else '仅空格' if method.startswith('mosaic')
                            else '7-bit ASCII'),
            })

    # The committed 30x16 classic line art is generated by tools/classic and
    # is not part of data/30x16/manifest.json.
    classic = [
        ('light', 'legacy-lineart', 'tc',
         'cowfiles/30x16/light/legacy-lineart/portrait-color.cow',
         ['previews/30x16/light/legacy-lineart/portrait-color.png']),
        ('dark', 'legacy-lineart', 'tc',
         'cowfiles/30x16/dark/legacy-lineart/portrait-dark-color.cow',
         ['previews/30x16/dark/legacy-lineart/portrait-dark-color.png']),
        ('mono', 'legacy-lineart', 'mono',
         'cowfiles/30x16/mono/legacy-lineart/portrait-mono.cow',
         ['previews/30x16/mono/legacy-lineart/portrait-mono-light.png',
          'previews/30x16/mono/legacy-lineart/portrait-mono-dark.png']),
    ]
    for theme, method, depth, path, previews in classic:
        cats[('30x16', theme, method)]['files'].append({
            'depth': depth,
            'file': path,
            'bytes': (ROOT / path).stat().st_size,
            'previews': previews,
            'unicode': False,
            'fg': depth != 'mono',
            'bg': False,
            'ansi': depth != 'mono',
            'charset': '7-bit ASCII',
        })

    for cat in cats.values():
        cat['files'].sort(key=lambda f: (
            f['depth'] not in DEPTH_ORDER,
            DEPTH_ORDER.index(f['depth']) if f['depth'] in DEPTH_ORDER else 99))
        first = cat['files'][0]
        cat['fg'], cat['bg'], cat['unicode'] = first['fg'], first['bg'], first['unicode']
        cat['charset'] = first['charset']
    return cats


def channels(fg: bool, bg: bool) -> str:
    if fg and bg:
        return '前景色 + 背景色'
    if fg:
        return '仅前景色'
    if bg:
        return '仅背景色'
    return '无颜色（mono）'


def method_order(size: str, theme: str, methods) -> list[str]:
    order = METHOD_ORDER.get(theme, [])
    out = [m for m in order if m in methods]
    out += sorted(m for m in methods if m not in out)
    return out


def sort_themes(themes):
    return [t for t in ('light', 'dark', 'mono') if t in themes]


def method_readme(cat_key, files) -> str:
    size, theme, method = cat_key
    first = files[0]
    theme_label = THEME_INFO[theme]['label']
    depths = [f['depth'] for f in files]
    lines = [
        f'# {METHOD_TITLE.get(method, method)}（{size_label(size)} · {theme_label}）',
        '',
        f'> {METHOD_SUMMARY.get(method, "")}',
        '',
        '## 能力',
        '',
        '| 项目 | 值 |',
        '| --- | --- |',
        f'| 尺寸 | {size.split("x")[0]} 列 × {size.split("x")[1]} 行 |',
        f'| 终端主题 | {theme_label}（`{theme}`） |',
        f'| 转换方法 | `{method}` |',
        f'| 字符集 | {first["charset"]} |',
        f'| 颜色通道 | {channels(first["fg"], first["bg"])} |',
        f'| 颜色深度 | {" / ".join(DEPTH_LABEL.get(d, d) for d in depths)} |',
        f'| 文件数 | {len(files)} |',
        '',
        '## 文件与预览',
        '',
    ]
    if len(files) == 1 and len(files[0]['previews']) > 1:
        # Mono files have one image per terminal paper.
        previews = files[0]['previews']
        names = ['亮色页面', '暗色页面']
        lines += ['| 文件 | 大小 | 亮色页面 | 暗色页面 |',
                  '| --- | ---: | --- | --- |',
                  f'| [`{Path(files[0]["file"]).name}`]({Path(files[0]["file"]).name}) '
                  f'| {fmt_bytes(files[0]["bytes"])} '
                  f'| ![{names[0]}]({rel(f"cowfiles/{size}/{theme}/{method}", previews[0])}) '
                  f'| ![{names[1]}]({rel(f"cowfiles/{size}/{theme}/{method}", previews[1])}) |']
    elif len(files) == 1:
        previews = files[0]['previews']
        lines += [f'![{method} 预览]({rel(f"cowfiles/{size}/{theme}/{method}", previews[0])})',
                  '',
                  '| 文件 | 大小 |',
                  '| --- | ---: |',
                  f'| [`{Path(files[0]["file"]).name}`]({Path(files[0]["file"]).name}) '
                  f'| {fmt_bytes(files[0]["bytes"])} |']
    else:
        lines += ['| 深度 | 文件 | 大小 | 预览 |',
                  '| --- | --- | ---: | --- |']
        for f in files:
            previews = f['previews']
            cells = []
            for i, p in enumerate(previews):
                label = Path(p).stem
                cells.append(f'![{label}]({rel(f"cowfiles/{size}/{theme}/{method}", p)})')
            lines.append(
                f'| {DEPTH_LABEL.get(f["depth"], f["depth"])} '
                f'| [`{Path(f["file"]).name}`]({Path(f["file"]).name}) '
                f'| {fmt_bytes(f["bytes"])} '
                f'| {" ".join(cells)} |')
    lines += ['', '## 用法', '', '```bash']
    pick = next((f for f in files if f['depth'] == 'tc'), files[0])
    lines += [f'cowsay -f "$PWD/{pick["file"]}" "Hello"', '```', '']
    lines += ['## 说明', '']
    for note in METHOD_NOTES.get(method, []):
        lines.append(f'- {note}')
    if method == 'legacy-lineart':
        if size == '30x16':
            lines.append('- 30×16 版本由 `python tools/classic/fit_ascii.py --lineart`'
                         '（暗色加 `--dark`）生成。')
        else:
            lines.append(f'- {size_label(size)} 版本由 '
                         f'`python tools/compact/generate_compact.py --sizes {size}` '
                         '用同一骨架/PCA 算法生成。')
    lines.append('- 详细设计、颜色与指标见 '
                 '[`docs/capability-matrix-report.md`]'
                 '(../../../../docs/capability-matrix-report.md)')
    lines += ['', '## 相关', '']
    lines += [f'- 上级目录：[`{theme}`（{theme_label}）](../README.md) · '
              f'[`{size}` 尺寸](../../README.md) · '
              f'[`cowfiles` 总览](../../../README.md)']
    if method != 'legacy-lineart':
        if method == 'mosaic-bgonly':
            base = ('--fg none --bg tc --no-default-fg' if theme == 'light'
                    else '--fg none --bg tc')
        else:
            base = SELECTOR_BASE[method]
        size_arg = f'--size {size} ' if size != '30x16' else ''
        if theme in ('light', 'dark'):
            cmd = f'python tools/compact/choose.py {size_arg}--theme {theme} {base}'
        else:
            cmd = f'python tools/compact/choose.py {size_arg}{base}'
        lines.append(f'- 选择器：`{cmd}`')
    lines += [f'- 预览目录：[`previews/{size}/{theme}/{method}/`](../../../../previews/{size}/{theme}/{method}/)',
              '']
    return '\n'.join(lines).rstrip() + '\n'


def theme_readme(size: str, theme: str, methods: list[str], cats) -> str:
    theme_label = THEME_INFO[theme]['label']
    total = sum(len(cats[(size, theme, m)]['files']) for m in methods)
    lines = [
        f'# {size_label(size)} · {theme_label}',
        '',
        f'> {THEME_INFO[theme]["summary"]}',
        '',
        f'{THEME_INFO[theme]["note"]}',
        '',
        f'本目录包含 **{len(methods)}** 种转换方法、**{total}** 个 cowfile。',
        '',
        '## 转换方法',
        '',
        '| 转换方法 | 字符集 | 颜色通道 | 深度 | 文件数 | 说明 |',
        '| --- | --- | --- | --- | ---: | --- |',
    ]
    for m in methods:
        files = cats[(size, theme, m)]['files']
        first = files[0]
        depths = ' / '.join(dict.fromkeys(DEPTH_LABEL.get(f['depth'], f['depth']) for f in files))
        lines.append(
            f'| [`{METHOD_TITLE.get(m, m)}`]({m}/README.md) '
            f'| {first["charset"]} | {channels(first["fg"], first["bg"])} '
            f'| {depths} | {len(files)} | {METHOD_SUMMARY.get(m, "")} |')
    if theme in ('light', 'dark'):
        lines += ['', '## 预览', '',
                  f'![{size} {theme} 总览](../../../previews/{size}/overview-{theme}.png)', '']
    lines += ['', '## 相关', '',
              f'- [`{size}` 尺寸总览](../README.md)',
              '- [`cowfiles` 总览](../../README.md)',
              '']
    return '\n'.join(lines).rstrip() + '\n'


def size_readme(size: str, themes, cats) -> str:
    info = SIZE_INFO[size]
    lines = [f'# {size_label(size)}', '', f'> {info["summary"]}', '']
    lines += [f'- {d}' for d in info['details']]
    lines += ['', '## 主题', '',
              '| 主题 | 方法数 | 文件数 | 说明 |',
              '| --- | ---: | ---: | --- |']
    for theme in themes:
        methods = theme_methods(size, theme, cats)
        total = sum(len(cats[(size, theme, m)]['files']) for m in methods)
        lines.append(
            f'| [`{theme}`（{THEME_INFO[theme]["label"]}）]({theme}/README.md) '
            f'| {len(methods)} | {total} | {THEME_INFO[theme]["summary"]} |')
    lines += ['', '## 转换方法一览', '']
    for theme in themes:
        methods = theme_methods(size, theme, cats)
        links = ' · '.join(f'[`{m}`]({theme}/{m}/README.md)' for m in methods)
        lines.append(f'- **{theme}**：{links}')
    lines += ['', '## 预览', '']
    lines += [f'![{size} 亮色总览](../../previews/{size}/overview-light.png)',
              '',
              f'![{size} 暗色总览](../../previews/{size}/overview-dark.png)',
              '',
              '每个方法目录的 README 还包含该方法的全部深度 / 主题预览；'
              f'颜色深度损失和无前景色场景见 [`previews/{size}/`]'
              f'(../../previews/{size}/README.md)。']
    lines += ['', '## 生成与验证', '']
    lines += ['```bash',
              f'python tools/compact/generate_compact.py --sizes {size}   '
              f'# 重新生成全部 {size_label(size)} 变体和预览',
              f'python tools/compact/verify_compact.py --sizes {size}     '
              '# cowsay/cowthink + 能力断言',
              f'python tools/compact/benchmark_compact.py --sizes {size}  '
              '# 指标与颜色深度损失',
              '```']
    if size == '30x16':
        lines += ['',
                  '经典线画由 `tools/classic/` 单独生成：',
                  '',
                  '```bash',
                  'python tools/classic/fit_ascii.py --lineart',
                  'python tools/classic/fit_ascii.py --lineart --dark',
                  'python tools/classic/preview.py',
                  'python tools/classic/preview.py --dark',
                  'python tools/classic/verify.py',
                  'python tools/classic/verify.py --dark',
                  '```']
    else:
        lines += ['',
                  f'{size_label(size)} 的 `legacy-lineart` 也由同一个生成器一并生成，'
                  '无需单独运行 `tools/classic/`。']
    lines += ['', '## 相关', '',
              '- [`cowfiles` 总览](../README.md)',
              '- [`data/`](../../data/README.md) · [`previews/`](../../previews/README.md) · '
              '[`tools/`](../../tools/README.md)',
              '']
    return '\n'.join(lines).rstrip() + '\n'


def theme_methods(size: str, theme: str, cats) -> list[str]:
    methods = {m for (s, t, m) in cats if s == size and t == theme}
    return method_order(size, theme, methods)


def cowfiles_readme(sizes, cats) -> str:
    lines = [
        '# cowfiles',
        '',
        '所有 cowfile 按 **尺寸 → 终端主题 → 转换方法** 分类，目录结构为：',
        '',
        '```text',
        'cowfiles/<size>/<theme>/<method>/<cowfile>',
        '```',
        '',
        '- **size**：`30x16`（小终端默认）、`59x30`（中等窗口）、`79x40`（大窗口）；'
        '三种尺寸共享同一套能力矩阵。',
        '- **theme**：`light`（亮色终端）、`dark`（暗色终端）、`mono`（主题无关的单色文件）。',
        '- **method**：转换方式与颜色通道的组合，如 `brailleopt-fgbg`、`halfblock-fgbg`、`ascii-fg`、`legacy-lineart`。',
        '- **深度**：写在文件名里，位深为 `tc`（24-bit）/ `16`（16-bit）/ `8`（8-bit），'
        'ANSI 调色板档为 `16c`（16 色）/ `8c`（8 色）；单色文件没有深度后缀。',
        '',
        '每个尺寸、主题和方法目录都有一份 README，说明能力、文件、预览和注意事项。'
        '推荐首选是各尺寸的 `dark/brailleopt-fgbg/*-dark-tc.cow`（亮色终端用 `light` 版本）。',
        '',
    ]
    for size in sizes:
        themes = sort_themes({t for (s, t, m) in cats if s == size})
        total = sum(len(c['files']) for (s, t, m), c in cats.items() if s == size)
        lines += [f'## {size_label(size)}', '', f'{SIZE_INFO[size]["summary"]}（共 {total} 个文件）', '',
                  '| 主题 | 方法 | 文件数 |',
                  '| --- | --- | ---: |']
        for theme in themes:
            methods = theme_methods(size, theme, cats)
            links = ' · '.join(f'[`{m}`]({size}/{theme}/{m}/README.md)' for m in methods)
            n = sum(len(cats[(size, theme, m)]['files']) for m in methods)
            lines.append(f'| [`{theme}`]({size}/{theme}/README.md) | {links} | {n} |')
        lines += ['', f'尺寸总览：[`{size}/README.md`]({size}/README.md)', '']
    lines += ['## 命名与深度', '',
              '| 后缀 | 含义 |',
              '| --- | --- |',
              '| `-tc` | 24-bit truecolor（`38;2` / `48;2`） |',
              '| `-16` | 16-bit RGB565（`38;2` / `48;2`，每通道 5/6/5 位） |',
              '| `-8` | 8-bit，256 色调色板（`38;5` / `48;5`，使用固定索引 16–255） |',
              '| `-16c` | ANSI 16 色 / 4-bit（标准 30–97 / 40–107） |',
              '| `-8c` | ANSI 8 色 / 3-bit（仅 30–37 / 40–47） |',
              '| `-mono` | 无 ANSI 颜色，主题无关 |',
              '',
              '`-16` / `-8` 是**位深**档；`-16c` / `-8c` 才是固定 ANSI 调色板档。'
              '旧名称 `-256` 等价于 `-8`（选择器仍接受 `--fg 256` 作为别名）。'
              '所有档位都只取最接近的颜色，不做空间混色或抖动。',
              '',
              '单色文件没有主题后缀；所有尺寸的矩阵都没有暗色 `bgonly` 线稿版'
              '（暗色无前景色场景由 `mosaic-bgonly` 承担）。'
              '`30x16` / `59x30` / `79x40` 各有 82 个 capability 变体和 3 个 '
              '`legacy-lineart` 文件，共 85 个。',
              '',
              '## 相关', '',
              '- [`previews/`](../previews/README.md)：所有 cowfile 的 PNG 预览与总览图',
              '- [`data/`](../data/README.md)：manifest、metrics 和经典版中间产物',
              '- [`tools/`](../tools/README.md)：生成、选择、校验和基准脚本',
              '- [`docs/`](../docs/README.md)：方法报告和指标解读',
              '']
    return '\n'.join(lines).rstrip() + '\n'


def main():
    cats = build_cats()
    sizes = [s for s in ('30x16', '59x30', '79x40') if any(k[0] == s for k in cats)]
    (COWFILES / 'README.md').write_text(cowfiles_readme(sizes, cats), encoding='utf-8')
    count = 1
    for size in sizes:
        themes = sort_themes({t for (s, t, m) in cats if s == size})
        (COWFILES / size).mkdir(parents=True, exist_ok=True)
        (COWFILES / size / 'README.md').write_text(size_readme(size, themes, cats), encoding='utf-8')
        count += 1
        for theme in themes:
            methods = theme_methods(size, theme, cats)
            tdir = COWFILES / size / theme
            tdir.mkdir(parents=True, exist_ok=True)
            (tdir / 'README.md').write_text(theme_readme(size, theme, methods, cats), encoding='utf-8')
            count += 1
            for m in methods:
                mdir = tdir / m
                mdir.mkdir(parents=True, exist_ok=True)
                (mdir / 'README.md').write_text(method_readme((size, theme, m), cats[(size, theme, m)]['files']),
                                                encoding='utf-8')
                count += 1
    print(f'wrote {count} README files under cowfiles/')


if __name__ == '__main__':
    main()
