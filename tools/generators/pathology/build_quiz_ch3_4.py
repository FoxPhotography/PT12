# -*- coding: utf-8 -*-
"""
Builder for Pathology II — Chapter 3 & 4 Written Enumerate Quiz Page
1. Exports canonical questions and metadata from data_quiz_ch3_4.py
2. Runs strict TypeScript compiler check (`tsc --noEmit`) — fails immediately on any type error
3. Bundles React + Framer Motion + React-Bits + DesignBookmark Motion components via esbuild
4. Outputs self-contained HTML artifact to year-3/pathology/quiz-ch3-4.html

Usage:
    python tools/generators/pathology/build_quiz_ch3_4.py year-3/pathology/quiz-ch3-4.html
"""

import html
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.join(HERE, 'quiz_app')
DIST_DIR = os.path.join(APP_DIR, 'dist')
OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'year-3', 'pathology', 'quiz-ch3-4.html')

sys.path.insert(0, HERE)
from data_quiz_ch3_4 import META, QUESTION_TABS


def export_questions_json():
    """Export canonical questions and metadata from data_quiz_ch3_4.py into quiz_app/src/data/questions.json."""
    out = {'meta': META, 'tabs': [], 'questions': []}
    for tid, title, short, icon, desc, q_list in QUESTION_TABS:
        out['tabs'].append({
            'id': tid,
            'title': title,
            'short': short,
            'icon': icon,
            'desc': desc,
            'count': len(q_list),
        })
        for idx, (q, badge, pts, hook) in enumerate(q_list, 1):
            out['questions'].append({
                'id': f'{tid}-{idx}',
                'num': idx,
                'tabId': tid,
                'tabLabel': short,
                'question': q,
                'badge': badge,
                'isHot': ('🔥' in badge) or (tid == 'q-top'),
                'points': pts,
                'hook': hook,
            })

    json_path = os.path.join(APP_DIR, 'src', 'data', 'questions.json')
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    return len(out['questions'])


def run_typecheck():
    """Run strict TypeScript check (`tsc --noEmit`) before bundling."""
    tsc_bin = os.path.join(APP_DIR, 'node_modules', '.bin', 'tsc.cmd' if os.name == 'nt' else 'tsc')
    res = subprocess.run([tsc_bin, '--noEmit'], cwd=APP_DIR, capture_output=True, text=True, encoding='utf-8')
    if res.returncode != 0:
        raise RuntimeError(f"TypeScript typecheck failed:\n{res.stdout}\n{res.stderr}")
    print("TypeScript strict check (`tsc --noEmit`) passed with 0 errors.")


def run_esbuild():
    """Bundle React + Motion + React-Bits TSX/CSS into dist/bundle.js and dist/bundle.css."""
    os.makedirs(DIST_DIR, exist_ok=True)
    esbuild_bin = os.path.join(APP_DIR, 'node_modules', '.bin', 'esbuild.cmd' if os.name == 'nt' else 'esbuild')
    entry = os.path.join(APP_DIR, 'src', 'main.tsx')
    cmd = [
        esbuild_bin,
        entry,
        '--bundle',
        '--minify',
        '--format=esm',
        '--jsx=automatic',
        '--loader:.tsx=tsx',
        f'--outdir={DIST_DIR}',
        '--entry-names=bundle',
    ]
    res = subprocess.run(cmd, cwd=APP_DIR, capture_output=True, text=True, encoding='utf-8')
    if res.returncode != 0:
        raise RuntimeError(f"esbuild failed:\n{res.stderr}\n{res.stdout}")


def build_html(total_qs):
    """Assemble standalone single-file HTML output for PT Hub static deployment."""
    with open(os.path.join(DIST_DIR, 'bundle.css'), encoding='utf-8') as f:
        css = f.read()
    with open(os.path.join(DIST_DIR, 'bundle.js'), encoding='utf-8') as f:
        js = f.read().replace('</script>', '<\\/script>')

    template = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#52544a">
<title>{html.escape(META['title'])}</title>
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Cairo:wght@400;600;700;800&family=Lalezar&display=swap" rel="stylesheet">
<style>__INLINE_CSS__</style>
</head>
<body>
<div id="root"></div>
<script type="module">__INLINE_JS__</script>
</body>
</html>
"""
    final_html = template.replace('__INLINE_CSS__', css).replace('__INLINE_JS__', js)
    os.makedirs(os.path.dirname(os.path.abspath(OUT_PATH)), exist_ok=True)
    with open(OUT_PATH, 'w', encoding='utf-8') as f:
        f.write(final_html)
    print(f"Generated {total_qs} Enumerate questions (TS strict + React-Bits + Motion + PT Hub theme) -> {OUT_PATH}")


if __name__ == '__main__':
    total = export_questions_json()
    run_typecheck()
    run_esbuild()
    build_html(total)
