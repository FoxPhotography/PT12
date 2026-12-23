# -*- coding: utf-8 -*-
"""
Builds the PUBLIC, unified Therapeutic Exercises II Final Question Bank for PT12:
  Output: public/year-3/therapeutic-exercise/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/therapeutic-exercise/final

Includes:
  - Deduplicated verbatim MCQs & True/False from PT11, PT10, PT9, PT8, PT7, PT12 Midterm, 2021, 2017
  - 6 REAL interactive Matching tables (click-to-match on mobile & desktop, Cram + Quiz)
  - 8 Written / Enumerate model answers (PT10 & PT11 confirmed 2 written Qs per exam!)
  - Dr. Yasmeen Rushdy Blueprint & 3 verified slide errata
  - 32 3D Flip Flashcards
  - Dynamic True-only capsule with exact True vs False %
  - Auto-save "✓ حفظته" on first-try correct ONLY + manual uncheck + "↻ إعادة الاختبار"
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'therapeutic-exercise', 'final.html')

sys.path.insert(0, SCRIPT_DIR)
from data_final_core import (  # noqa: E402
    build_raw_questions,
    MATCHING_TABLES,
    WRITTEN_QUESTIONS,
    FLASHCARDS,
)


def build_true_list(items):
    tfs = [x for x in items if x['kind'] == 'tf']
    trues = [x for x in tfs if x['correctIndex'] == 0]
    out = []
    for idx, x in enumerate(trues, 1):
        out.append({
            'num': idx,
            'uid': x['uid'],
            'text': x['text'],
            'sources': ' · '.join(x['sources']),
            'freq': x['freq'],
            'hook': x['hook'],
        })
    return out, len(tfs), len(trues)


def compute_stats(items, tf_total, tf_true, true_list):
    tf_false = tf_total - tf_true
    return {
        'total': len(items),
        'mcq': sum(1 for x in items if x['kind'] == 'mcq'),
        'tf': tf_total,
        'tfTrue': tf_true,
        'tfFalse': tf_false,
        'tfTruePct': round((tf_true / tf_total) * 100, 1) if tf_total else 0,
        'tfFalsePct': round((tf_false / tf_total) * 100, 1) if tf_total else 0,
        'must': sum(1 for x in items if x['tier_key'] == 'must'),
        'repeat': sum(1 for x in items if x['freq'] >= 2),
        'pt11': sum(1 for x in items if x['pt11']),
        'pt11new': sum(1 for x in items if x['is_new_pt11']),
        'pt12': sum(1 for x in items if x['pt12']),
        'postMid': sum(1 for x in items if x['topic'] in ('scoliosis', 'core', 'mckenzie', 'sij', 'piriformis')),
        'corrections': sum(1 for x in items if x['correction']),
        'matching': len(MATCHING_TABLES),
        'written': len(WRITTEN_QUESTIONS),
        'cards': len(FLASHCARDS),
        'trueRule': len(true_list),
    }


def render_html(items, true_list, stats):
    payload = {
        'items': items,
        'trueList': true_list,
        'matching': MATCHING_TABLES,
        'written': WRITTEN_QUESTIONS,
        'flashcards': [
            {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
            for f in FLASHCARDS
        ],
        'stats': stats,
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Therapeutic Exercises II — بنك الامتحانات الشامل ({stats['total']} سؤال) | pivot · PT12</title>
  <meta name="description" content="بنك امتحانات Therapeutic Exercises II الموحّد لـ PT12 — {stats['total']} سؤال حرفي بدون تكرار (PT11 · PT10 · PT9 · PT8 · PT7 · PT12 Mid · 2021 · 2017) + {stats['matching']} جداول توصيل تفاعلية + {stats['written']} أسئلة ريتن نموذجية + {stats['cards']} كارت." />
  <meta property="og:title" content="Therapeutic Exercises II — بنك الفاينل الشامل ({stats['total']} سؤال) | pivot" />
  <meta property="og:description" content="تحليل دماغ د. ياسمين رشدي + تصحيحات أخطاء السلايدات + {stats['total']} سؤال MCQ و True/False + توصيل تفاعلي + ريتن." />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #191815;
      --surface: #22201c;
      --surface-2: #2c2924;
      --border: rgba(251, 230, 206, 0.14);
      --border-soft: rgba(251, 230, 206, 0.08);
      --cream: #fbe6ce;
      --text: #f3eadc;
      --muted: #b6b1a3;
      --burgundy: #8a2a1f;
      --burgundy-soft: rgba(138, 42, 31, 0.24);
      --green: #c2d09f;
      --green-bg: rgba(194, 208, 159, 0.14);
      --green-border: rgba(194, 208, 159, 0.42);
      --amber: #eab86c;
      --amber-bg: rgba(234, 184, 108, 0.14);
      --red: #f28b82;
      --red-bg: rgba(242, 139, 130, 0.15);
      --blue: #8ec5fc;
      --blue-bg: rgba(142, 197, 252, 0.13);
      --radius: 14px;
    }}
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0; padding: 0;
      background:
        radial-gradient(900px 420px at 85% -10%, rgba(138, 42, 31, 0.22), transparent 60%),
        radial-gradient(700px 360px at 10% 0%, rgba(194, 208, 159, 0.10), transparent 55%),
        var(--bg);
      color: var(--text);
      font-family: 'Cairo', system-ui, sans-serif;
      line-height: 1.55;
      overflow-x: hidden;
      min-height: 100vh;
    }}
    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: rgba(25, 24, 21, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 10px 14px;
    }}
    .topbar-inner {{ max-width: 1240px; margin: 0 auto; display: flex; flex-direction: column; gap: 8px; }}
    .title-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .brand {{ display: flex; align-items: center; gap: 8px; min-width: 0; flex-wrap: wrap; }}
    .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: var(--burgundy); box-shadow: 0 0 0 3px var(--burgundy-soft); flex-shrink: 0; }}
    .brand h1 {{ margin: 0; font-size: 15.5px; font-weight: 800; color: var(--cream); }}
    .nav-links {{ display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
    .back-pill, .counter-pill {{
      text-decoration: none; font-size: 11.5px; font-weight: 700; color: var(--cream);
      background: var(--surface-2); border: 1px solid var(--border);
      padding: 3px 10px; border-radius: 99px; white-space: nowrap;
    }}
    .back-pill:hover {{ border-color: rgba(251,230,206,0.42); }}
    .prog-track {{ height: 4px; background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden; }}
    .prog-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--burgundy), var(--amber), var(--green)); transition: width .25s ease; }}
    .controls-row {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
    .mode-switch {{
      display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 3px; flex-shrink: 0;
    }}
    .mode-btn {{
      border: 0; background: transparent; color: var(--muted); font-family: inherit;
      font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 8px; cursor: pointer; white-space: nowrap;
    }}
    .mode-btn.is-active {{ background: var(--cream); color: #191815; }}
    .search-box {{ flex: 1; min-width: 170px; }}
    .search-box input {{
      width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
      color: var(--cream); font-family: inherit; font-size: 13px; padding: 7px 11px; outline: none;
    }}
    .search-box input:focus {{ border-color: rgba(251,230,206,0.42); }}

    .menu-btn {{
      display: inline-flex; align-items: center; gap: 6px;
      border: 1px solid var(--border); background: var(--surface-2); color: var(--cream);
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 99px;
      cursor: pointer; white-space: nowrap; flex-shrink: 0;
    }}
    .drawer-scrim {{ display: none; position: fixed; inset: 0; z-index: 60; background: rgba(10, 9, 8, 0.65); backdrop-filter: blur(3px); }}
    .drawer-scrim.is-open {{ display: block; }}

    .shell {{
      max-width: 1240px; margin: 0 auto; padding: 14px 14px 56px;
      display: grid; grid-template-columns: 1fr; gap: 16px; align-items: start;
    }}
    .main-col {{ min-width: 0; }}
    .sidebar {{
      position: fixed; top: 0; right: 0; bottom: 0; width: 276px; max-width: 86vw; z-index: 70;
      background: #1e1c18; border-left: 1px solid var(--border);
      padding: 14px 12px 28px; overflow-y: auto;
      display: flex; flex-direction: column; gap: 12px;
      transform: translateX(105%); transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
      box-shadow: -12px 0 36px rgba(0,0,0,0.45);
    }}
    .sidebar.is-open {{ transform: translateX(0); }}
    .sb-close-row {{ display: flex; align-items: center; justify-content: space-between; padding-bottom: 8px; border-bottom: 1px solid var(--border-soft); }}
    .sb-title {{ font-size: 13px; font-weight: 800; color: var(--cream); }}
    .sb-close-btn {{ border: 1px solid var(--border); background: var(--surface-2); color: var(--cream); border-radius: 8px; width: 28px; height: 28px; cursor: pointer; font-size: 14px; line-height: 1; }}
    .sb-group {{ display: flex; flex-direction: column; gap: 5px; }}
    .sb-kicker {{ font-size: 10.5px; font-weight: 800; color: var(--muted); padding: 0 8px 2px; letter-spacing: 0.2px; }}
    .sb-divider {{ height: 1px; background: var(--border-soft); margin: 2px 6px; }}
    .sb-item {{
      width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 8px;
      border: 1px solid transparent; background: transparent; color: var(--muted);
      font-family: inherit; font-size: 12.5px; font-weight: 700; text-align: right;
      padding: 7px 10px; border-radius: 10px; cursor: pointer; transition: background .14s ease, color .14s ease;
    }}
    .sb-item:hover {{ background: rgba(255,255,255,0.05); color: var(--cream); }}
    .sb-item.is-active {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .sb-count {{
      font-family: 'Inter', system-ui, sans-serif; font-size: 11px; font-weight: 700;
      padding: 1px 7px; border-radius: 99px; background: rgba(255,255,255,0.08); color: var(--cream); flex-shrink: 0;
    }}
    .sb-item.is-active .sb-count {{ background: rgba(0,0,0,0.28); color: #fff; }}
    .sb-item-true {{ color: var(--green); border-color: rgba(194,208,159,0.22); background: rgba(194,208,159,0.06); }}
    .sb-item-true.is-active {{ background: #4a5d32; border-color: var(--green); color: #fff; }}
    .sb-item-mc {{ color: var(--amber); border-color: rgba(234,184,108,0.22); background: rgba(234,184,108,0.06); }}
    .sb-item-mc.is-active {{ background: #8a5a19; border-color: var(--amber); color: #fff; }}
    .sb-item-blue {{ color: var(--blue); border-color: rgba(142,197,252,0.24); background: rgba(142,197,252,0.06); }}
    .sb-item-blue.is-active {{ background: #26598a; border-color: var(--blue); color: #fff; }}

    @media (min-width: 960px) {{
      .menu-btn, .sb-close-row, .drawer-scrim {{ display: none !important; }}
      .shell {{ grid-template-columns: 270px minmax(0, 1fr); gap: 18px; }}
      .sidebar {{
        position: sticky; top: 108px; right: auto; bottom: auto; width: auto; max-width: none;
        transform: none !important; z-index: 10;
        background: var(--surface); border: 1px solid var(--border); border-left: 1px solid var(--border);
        border-radius: 16px; box-shadow: none; max-height: calc(100vh - 124px);
      }}
    }}

    .intro-card {{
      background: linear-gradient(135deg, rgba(138, 42, 31, 0.24), rgba(34, 32, 28, 0.96));
      border: 1px solid rgba(251, 230, 206, 0.2); border-radius: var(--radius);
      padding: 13px 15px; margin-bottom: 12px;
    }}
    .intro-title {{ font-size: 14.5px; font-weight: 800; color: var(--cream); margin-bottom: 4px; }}
    .intro-sub {{ font-size: 12.2px; color: #ddd2c0; margin: 0 0 10px; line-height: 1.55; }}
    .stat-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    @media (max-width: 540px) {{ .stat-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
    .stat-box {{ background: rgba(23,22,19,0.55); border: 1px solid var(--border-soft); border-radius: 10px; padding: 7px 9px; text-align: center; }}
    .stat-num {{ font-size: 16px; font-weight: 800; color: var(--cream); line-height: 1.2; }}
    .stat-lbl {{ font-size: 10.5px; color: var(--muted); }}
    .teaser-row {{ display: grid; grid-template-columns: 1fr; gap: 7px; margin-top: 10px; }}
    @media (min-width: 680px) {{ .teaser-row {{ grid-template-columns: 1fr 1fr; }} }}
    .teaser-btn {{
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      width: 100%; border-radius: 10px; padding: 8px 11px; font-family: inherit;
      font-size: 11.8px; font-weight: 700; cursor: pointer; text-align: right;
    }}
    .teaser-btn > span:last-child {{ white-space: nowrap; flex-shrink: 0; }}
    .t-green {{ border: 1px solid var(--green-border); background: var(--green-bg); color: var(--green); }}
    .t-amber {{ border: 1px solid rgba(234,184,108,0.45); background: var(--amber-bg); color: var(--amber); }}
    .t-blue {{ border: 1px solid rgba(142,197,252,0.42); background: var(--blue-bg); color: var(--blue); }}
    .t-red {{ border: 1px solid rgba(242,139,130,0.45); background: var(--red-bg); color: #ffd4cc; }}

    @media (max-width: 540px) {{
      .topbar {{ padding: 8px 10px; }}
      .topbar-inner {{ gap: 6px; }}
      .brand h1 {{ font-size: 13.5px; line-height: 1.3; }}
      .back-pill, .counter-pill {{ font-size: 10.5px; padding: 2px 8px; }}
      .mode-btn {{ font-size: 11.5px; padding: 4px 10px; }}
      .search-box input {{ padding: 6px 10px; font-size: 12.5px; }}
    }}

    .q-list {{ display: flex; flex-direction: column; gap: 10px; }}
    .q-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px;
      transition: border-color .15s ease;
    }}
    .q-card.is-saved {{ border-color: var(--green-border); background: linear-gradient(180deg, rgba(194,208,159,0.06), var(--surface)); }}
    .q-head {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }}
    .badges {{ display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
    .num-pill {{ font-family: 'Inter', system-ui, sans-serif; font-weight: 700; font-size: 11.5px; background: var(--cream); color: #191815; padding: 2px 8px; border-radius: 99px; }}
    .pill {{ font-size: 10.5px; font-weight: 700; padding: 2px 8px; border-radius: 99px; border: 1px solid transparent; }}
    .pill-hot {{ background: var(--burgundy-soft); border-color: rgba(217,83,79,0.45); color: #ffcac2; }}
    .pill-amber {{ background: var(--amber-bg); border-color: rgba(234,184,108,0.4); color: var(--amber); }}
    .pill-new {{ background: var(--blue-bg); border-color: rgba(142,197,252,0.4); color: var(--blue); }}
    .pill-muted {{ background: rgba(255,255,255,0.06); border-color: var(--border-soft); color: var(--muted); }}
    .pill-fix {{ background: var(--red-bg); border-color: rgba(242,139,130,0.48); color: #ffd4cc; }}
    .src-line {{ font-size: 10.8px; color: var(--muted); margin-bottom: 6px; direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; }}
    .save-btn {{ border: 1px solid var(--border); background: rgba(255,255,255,0.04); color: var(--muted); font-family: inherit; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 99px; cursor: pointer; }}
    .save-btn.is-saved {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); }}
    .q-text {{ direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 14px; font-weight: 600; color: var(--cream); line-height: 1.48; margin-bottom: 8px; }}
    .cram-ans {{
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      display: flex; align-items: center; gap: 8px;
      background: var(--green-bg); border: 1px solid var(--green-border); color: var(--green);
      border-radius: 10px; padding: 8px 11px; font-size: 13.5px; font-weight: 700;
    }}
    .show-opts-btn {{ margin-top: 6px; border: 0; background: none; color: var(--muted); font-family: inherit; font-size: 11px; cursor: pointer; padding: 2px 0; text-decoration: underline; }}
    .mini-opts {{ margin-top: 5px; display: flex; flex-wrap: wrap; gap: 5px; direction: ltr; }}
    .mini-opt {{ font-family: 'Inter', system-ui, sans-serif; font-size: 11.5px; padding: 3px 8px; border-radius: 8px; border: 1px solid var(--border-soft); color: var(--muted); background: rgba(255,255,255,0.03); }}
    .mini-opt.is-right {{ color: var(--green); border-color: var(--green-border); background: var(--green-bg); font-weight: 600; }}
    .quiz-opts {{ display: grid; grid-template-columns: 1fr; gap: 6px; direction: ltr; }}
    @media (min-width: 640px) {{ .quiz-opts {{ grid-template-columns: 1fr 1fr; }} }}
    .quiz-opt {{
      display: flex; align-items: center; gap: 8px; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      background: var(--surface-2); border: 1px solid var(--border); color: var(--text);
      padding: 8px 10px; border-radius: 10px; font-size: 13px; cursor: pointer;
    }}
    .quiz-opt .ltr {{ width: 22px; height: 22px; border-radius: 6px; display: grid; place-items: center; font-weight: 700; font-size: 11px; background: rgba(255,255,255,0.08); flex-shrink: 0; }}
    .quiz-opt.is-correct {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); font-weight: 700; }}
    .quiz-opt.is-wrong {{ background: var(--red-bg); border-color: rgba(242,139,130,0.55); color: var(--red); }}
    .hook {{ margin-top: 7px; font-size: 12px; color: #ddd2c0; background: rgba(255,255,255,0.04); border-right: 3px solid var(--green); border-radius: 6px; padding: 5px 9px; }}
    .fix-note {{ margin-top: 6px; font-size: 12px; color: #ffd4cc; background: var(--red-bg); border-right: 3px solid var(--red); border-radius: 6px; padding: 6px 9px; }}
    .quiz-bar {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 8px 12px; }}
    .quiz-score {{ font-size: 12.5px; font-weight: 700; color: var(--cream); }}
    .quiz-reset-btn {{ border: 1px solid rgba(217,83,79,0.5); background: var(--burgundy-soft); color: #ffd4cc; font-family: inherit; font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 99px; cursor: pointer; }}

    /* Panels, Blueprint, Written */
    .panel-box {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 14px 15px; }}
    .panel-title {{ font-size: 15px; font-weight: 800; color: var(--cream); margin: 0 0 6px; }}
    .panel-sub {{ font-size: 12.5px; color: #ddd2c0; margin: 0 0 10px; line-height: 1.6; }}
    .bp-table-wrap {{ overflow-x: auto; border: 1px solid var(--border-soft); border-radius: 10px; margin-top: 8px; }}
    .bp-table {{ width: 100%; border-collapse: collapse; min-width: 520px; font-size: 12.2px; }}
    .bp-table th, .bp-table td {{ padding: 8px 10px; border-bottom: 1px solid var(--border-soft); text-align: right; vertical-align: top; }}
    .bp-table th {{ background: rgba(255,255,255,0.05); color: var(--cream); font-weight: 800; }}
    .bp-list {{ margin: 6px 0 0; padding-right: 18px; font-size: 12.5px; color: #e2d9cb; line-height: 1.65; }}
    .bp-list li {{ margin-bottom: 5px; }}
    .written-body {{ direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 13px; color: var(--text); line-height: 1.55; margin-top: 8px; }}
    .written-body table {{ width: 100%; border-collapse: collapse; margin-top: 6px; font-size: 12.5px; }}
    .written-body th, .written-body td {{ border: 1px solid var(--border-soft); padding: 7px 9px; text-align: left; vertical-align: top; }}
    .written-body th {{ background: rgba(255,255,255,0.06); color: var(--cream); }}
    .written-body ol {{ margin: 6px 0; padding-left: 20px; }}
    .written-body li {{ margin-bottom: 5px; }}
    .true-rule-box {{ background: linear-gradient(135deg, rgba(194,208,159,0.16), rgba(34,32,28,0.96)); border: 1px solid var(--green-border); border-radius: var(--radius); padding: 12px 14px; }}
    .true-pill {{ font-family: 'Inter', system-ui, sans-serif; font-weight: 800; font-size: 11px; background: var(--green); color: #191815; padding: 2px 9px; border-radius: 99px; }}

    /* Real Interactive Matching Tables (Click-to-Match, NO ugly native select) */
    .match-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 13px 14px; }}
    .match-head {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; margin-bottom: 8px; }}
    .match-title {{ direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 13.5px; font-weight: 700; color: var(--cream); }}
    .match-grid {{ display: grid; grid-template-columns: 1fr; gap: 10px; direction: ltr; margin-top: 8px; }}
    @media (min-width: 720px) {{ .match-grid {{ grid-template-columns: 1fr 1.4fr; }} }}
    .match-col {{ display: flex; flex-direction: column; gap: 7px; }}
    .match-btn {{
      text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 12.6px; line-height: 1.42;
      background: var(--surface-2); border: 1px solid var(--border); color: var(--text);
      padding: 8px 10px; border-radius: 10px; cursor: pointer; display: flex; gap: 8px; align-items: flex-start;
    }}
    .match-btn .m-badge {{
      width: 22px; height: 22px; border-radius: 6px; flex-shrink: 0;
      display: grid; place-items: center; font-size: 11px; font-weight: 800;
      background: rgba(255,255,255,0.08); color: var(--cream);
    }}
    .match-btn.is-selected {{ border-color: var(--amber); background: var(--amber-bg); color: var(--cream); }}
    .match-btn.is-matched {{ border-color: var(--green-border); background: var(--green-bg); color: var(--green); font-weight: 600; }}
    .match-btn.is-matched .m-badge {{ background: var(--green); color: #191815; }}
    .match-btn.is-wrong {{ border-color: var(--red); background: var(--red-bg); color: var(--red); }}
    .match-cram-table {{ width: 100%; border-collapse: collapse; direction: ltr; font-family: 'Inter', system-ui, sans-serif; font-size: 12.6px; margin-top: 6px; }}
    .match-cram-table td {{ border: 1px solid var(--border-soft); padding: 8px 10px; vertical-align: top; }}
    .match-cram-table td:first-child {{ width: 34%; font-weight: 700; color: var(--cream); background: rgba(255,255,255,0.03); }}
    .match-cram-table td:last-child {{ color: var(--green); }}
    .match-actions {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-top: 8px; }}
    .m-act-btn {{ border: 1px solid var(--border); background: var(--surface-2); color: var(--cream); font-family: inherit; font-size: 11.5px; font-weight: 700; padding: 4px 10px; border-radius: 99px; cursor: pointer; }}

    /* 3D Flip Flashcards */
    .mc-toolbar {{ display: flex; flex-direction: column; gap: 8px; background: linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96)); border: 1px solid rgba(234,184,108,0.38); border-radius: var(--radius); padding: 12px; }}
    .mc-head-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .mc-title {{ font-size: 14px; font-weight: 800; color: var(--amber); }}
    .mc-subpills {{ display: flex; gap: 6px; overflow-x: auto; scrollbar-width: none; padding-bottom: 2px; }}
    .mc-subpills::-webkit-scrollbar {{ display: none; }}
    .mc-sub {{ flex-shrink: 0; border: 1px solid var(--border); background: rgba(23,22,19,0.55); color: var(--muted); font-family: inherit; font-size: 11px; font-weight: 700; padding: 4px 9px; border-radius: 99px; cursor: pointer; }}
    .mc-sub.is-active {{ background: var(--amber); border-color: var(--amber); color: #191815; }}
    .mc-view-btns {{ display: flex; gap: 6px; flex-wrap: wrap; }}
    .mc-deck-wrap {{ display: flex; flex-direction: column; align-items: center; gap: 10px; }}
    .mc-scene {{ width: 100%; max-width: 640px; min-height: 225px; perspective: 1100px; cursor: pointer; }}
    .mc-card-3d {{ position: relative; width: 100%; min-height: 225px; transform-style: preserve-3d; transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1); }}
    .mc-card-3d.is-flipped {{ transform: rotateY(180deg); }}
    .mc-face {{ position: absolute; inset: 0; width: 100%; min-height: 225px; backface-visibility: hidden; -webkit-backface-visibility: hidden; border-radius: 18px; padding: 16px 18px; display: flex; flex-direction: column; justify-content: space-between; border: 1px solid var(--border); }}
    .mc-front {{ background: linear-gradient(160deg, #2a2620, #1f1d19); box-shadow: 0 12px 30px rgba(0,0,0,0.35); }}
    .mc-back {{ background: linear-gradient(160deg, #25301f, #1d2419); border-color: var(--green-border); transform: rotateY(180deg); }}
    .mc-face-top {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .mc-face-q {{ text-align: center; font-size: 16px; font-weight: 800; color: var(--cream); line-height: 1.45; margin: 12px 0; flex: 1; display: flex; align-items: center; justify-content: center; }}
    .mc-face-a {{ direction: ltr; text-align: center; font-family: 'Inter', system-ui, sans-serif; font-size: 14px; font-weight: 700; color: var(--green); line-height: 1.45; margin: 8px 0; flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; }}
    .mc-ans-bullet {{ background: rgba(194,208,159,0.12); border: 1px solid var(--green-border); border-radius: 10px; padding: 5px 11px; width: fit-content; max-width: 100%; }}
    .mc-note {{ font-size: 11.5px; color: var(--amber); text-align: center; direction: rtl; }}
    .mc-hint {{ text-align: center; font-size: 11.5px; color: var(--muted); font-weight: 700; }}
    .mc-nav-row {{ display: flex; align-items: center; justify-content: center; gap: 8px; flex-wrap: wrap; }}
    .mc-btn {{ border: 1px solid var(--border); background: var(--surface); color: var(--cream); font-family: inherit; font-size: 12.5px; font-weight: 700; padding: 8px 14px; border-radius: 10px; cursor: pointer; }}
    .mc-btn-primary {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .mc-grid {{ display: grid; grid-template-columns: 1fr; gap: 10px; }}
    @media (min-width: 680px) {{ .mc-grid {{ grid-template-columns: 1fr 1fr; }} }}
    .mc-grid .mc-scene, .mc-grid .mc-card-3d, .mc-grid .mc-face {{ min-height: 185px; }}
    .mc-grid .mc-face {{ padding: 12px 13px; border-radius: 14px; }}
    .mc-grid .mc-face-q {{ font-size: 13.5px; margin: 6px 0; }}
    .mc-grid .mc-face-a {{ font-size: 12.2px; margin: 6px 0; }}

    .footer-actions {{ margin-top: 16px; display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }}
    .btn-ghost {{ border: 1px solid var(--border); background: var(--surface); color: var(--muted); font-family: inherit; font-size: 12px; font-weight: 700; padding: 7px 14px; border-radius: 10px; cursor: pointer; }}
    .empty {{ text-align: center; color: var(--muted); padding: 36px 12px; font-size: 13.5px; }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>Therapeutic Exercises II — بنك الفاينل الشامل ({stats['total']} سؤال)</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/therapeutic-exercise/final-pt11">PT 11</a>
          <a class="back-pill" href="/year-3/therapeutic-exercise/lectures">شرح الـ 12 محاضرة</a>
          <a class="back-pill" href="/">← الرئيسية</a>
          <span class="counter-pill" id="savedCounter">حفظت 0 / {stats['total']}</span>
        </div>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
      <div class="controls-row">
        <div class="mode-switch" role="tablist">
          <button class="mode-btn is-active" id="modeCram" type="button">👀 وضع البصمجة</button>
          <button class="mode-btn" id="modeQuiz" type="button">🧪 اختبر نفسك</button>
        </div>
        <div class="search-box">
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم سؤال أو مصدر (PT11, PT10, PT8, SIJ...)" autocomplete="off" />
        </div>
      </div>
    </div>
  </header>

  <div class="drawer-scrim" id="drawerScrim"></div>

  <div class="shell">
    <aside class="sidebar" id="filtersStrip" aria-label="الأقسام والفلاتر">
      <div class="sb-close-row">
        <span class="sb-title">الأقسام والفلاتر</span>
        <button class="sb-close-btn" id="closeDrawer" type="button" aria-label="إغلاق القائمة">✕</button>
      </div>

      <div class="sb-group">
        <div class="sb-kicker">بنك الأسئلة ({stats['total']})</div>
        <button class="sb-item is-active" data-filter="all" type="button"><span>الكل (مرتّب بالتوقع)</span><span class="sb-count">{stats['total']}</span></button>
        <button class="sb-item" data-filter="must" type="button"><span>🔥 الأعلى توقعاً</span><span class="sb-count">{stats['must']}</span></button>
        <button class="sb-item sb-item-blue" data-filter="pt11" type="button"><span>⭐ أسئلة PT11</span><span class="sb-count">{stats['pt11']}</span></button>
        <button class="sb-item" data-filter="postmid" type="button"><span>ما بعد الميد (Scol/Core/McK/SIJ/Piri)</span><span class="sb-count">{stats['postMid']}</span></button>
        <button class="sb-item" data-filter="repeat" type="button"><span>🎯 متكرر (2x+)</span><span class="sb-count">{stats['repeat']}</span></button>
        <button class="sb-item" data-filter="mcq" type="button"><span>MCQ</span><span class="sb-count">{stats['mcq']}</span></button>
        <button class="sb-item" data-filter="tf" type="button"><span>True / False</span><span class="sb-count">{stats['tf']}</span></button>
        <button class="sb-item" data-filter="pt12" type="button"><span>ميدتيرم PT12</span><span class="sb-count">{stats['pt12']}</span></button>
        <button class="sb-item" data-filter="fixes" type="button"><span>⚠️ تصحيحات وأخطاء السلايدات</span><span class="sb-count">{stats['corrections']}</span></button>
        <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">التوصيل والريتن والخلاصة</div>
        <button class="sb-item sb-item-blue" data-filter="matching" type="button"><span>🔗 جداول التوصيل (تفاعلي)</span><span class="sb-count">{stats['matching']}</span></button>
        <button class="sb-item sb-item-mc" data-filter="written" type="button"><span>✍️ أسئلة الريتن (Model Answer)</span><span class="sb-count">{stats['written']}</span></button>
        <button class="sb-item sb-item-blue" data-filter="blueprint" type="button"><span>🧭 دماغ د. ياسمين وشكل الفاينل</span><span class="sb-count">مهم</span></button>
        <button class="sb-item sb-item-mc" data-filter="cards" type="button"><span>🃏 كاردات الحفظ السريع</span><span class="sb-count">{stats['cards']}</span></button>
        <button class="sb-item sb-item-true" data-filter="trueonly" type="button"><span>✓ جمل TRUE بس</span><span class="sb-count">{stats['trueRule']}</span></button>
      </div>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">المرجع الموحّد لـ PT12: كل امتحانات Therapeutic Exercises II (8 دفعات) بدون تكرار</div>
        <p class="intro-sub">
          مجمّع بالحرف من: <b>PT11 (2025 · 54 كومنت وصور) · PT10 (22 صفحة) · PT9 (73 صفحة) · PT8 (2023) · PT7 (2022) · PT12 Midterm (9/11/2026) · 2021 · 2017</b>.
          مع فحص كل إجابة متعارضة على سلايدات د. ياسمين والكتاب (وتنبيهات أخطاء السلايدات الـ 3!).
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">{stats['total']}</div><div class="stat-lbl">سؤال بدون تكرار</div></div>
          <div class="stat-box"><div class="stat-num">{stats['mcq']}</div><div class="stat-lbl">MCQ</div></div>
          <div class="stat-box"><div class="stat-num">{stats['tf']}</div><div class="stat-lbl">True / False</div></div>
          <div class="stat-box"><div class="stat-num">{stats['matching']} + {stats['written']}</div><div class="stat-lbl">توصيل + ريتن</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);">
          <b>⚠️ أهم 3 تصحيحات في السلايدات (اتأكدنا منها من الورق):</b>
          (1) <b>Thoracic Scoliosis rib hump</b> = <b>SAME / Convex side</b> (غلط نص سلايد p31؛ رسمة p32 و PT11 أكدوا SAME).
          (2) <b>Kyphosis age</b> = بتزيد غالباً بعد سن <b>40</b> (PT12 Mid)، وأكبر تغيّر في الزاوية عند النساء <b>50–59</b>.
          (3) <b>FAIR test</b> = Flexion, <b>ADduction</b>, Internal Rotation (مش Abduction!).
        </div>
        <div class="teaser-row">
          <button class="teaser-btn t-blue" id="openBlueprint" type="button">
            <span>🧭 تحليل دماغ د. ياسمين وشكل الفاينل المتوقع</span><span>افتحه ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openMatching" type="button">
            <span>🔗 الـ {stats['matching']} جداول توصيل تفاعلية (3 منهم جم في PT10 &amp; PT11!)</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openWritten" type="button">
            <span>✍️ الـ {stats['written']} أسئلة ريتن نموذجية (بتحط 2 في الفاينل!)</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-green" id="openTrueRule" type="button">
            <span>✓ الصح والغلط: {stats['tfFalse']} False ({stats['tfFalsePct']}%) vs {stats['tfTrue']} True ({stats['tfTruePct']}%)</span><span>{stats['trueRule']} جملة ←</span>
          </button>
        </div>
      </section>

      <div class="q-list" id="qList"></div>

      <div class="footer-actions">
        <button class="btn-ghost" id="resetSaved" type="button">تصفير علامات الحفظ</button>
        <button class="btn-ghost" id="scrollTop" type="button">↑ فوق</button>
      </div>
    </main>
  </div>

  <script id="payload" type="application/json">{data_json}</script>
  <script>
    (function () {{
      const DATA = JSON.parse(document.getElementById('payload').textContent);
      const STORE_KEY = 'pt12_thera2_final_bank_v1';
      let state = {{ saved: {{}}, quiz: {{}}, wrongFirst: {{}}, mode: 'cram', filter: 'all', q: '' }};
      try {{
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {{}};
        }}
      }} catch (e) {{}}

      const expandedOpts = {{}};
      const flippedCard = {{}};
      let cardCat = 'all';
      let cardView = 'deck';
      let cardIdx = 0;
      let cardOrder = DATA.flashcards.map((_, i) => i);
      const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

      // Matching interactive state per table
      const matchState = {{}};
      function initMatchTable(t) {{
        if (matchState[t.id]) return matchState[t.id];
        const defs = t.pairs.map((p, i) => ({{ origIdx: i, text: p[1] }}));
        // Deterministic shuffle per table id
        let seed = 0;
        for (let i = 0; i < t.id.length; i++) seed = (seed * 31 + t.id.charCodeAt(i)) | 0;
        for (let i = defs.length - 1; i > 0; i--) {{
          seed = (seed * 1664525 + 1013904223) | 0;
          const j = Math.abs(seed) % (i + 1);
          const tmp = defs[i]; defs[i] = defs[j]; defs[j] = tmp;
        }}
        matchState[t.id] = {{ defs, selectedLeft: null, matched: {{}}, wrongFlash: null, reveal: false }};
        return matchState[t.id];
      }}

      function persist() {{
        try {{ localStorage.setItem(STORE_KEY, JSON.stringify({{ saved: state.saved }})); }} catch (e) {{}}
      }}
      function esc(s) {{
        return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      }}
      function updateProgress() {{
        let done = 0;
        for (const it of DATA.items) if (state.saved[it.uid]) done++;
        const total = DATA.stats.total;
        document.getElementById('savedCounter').textContent = `حفظت ${{done}} / ${{total}}`;
        document.getElementById('progFill').style.width = `${{Math.round((done / total) * 100)}}%`;
      }}
      function badgeClass(k) {{
        if (k === 'hot') return 'pill-hot';
        if (k === 'amber') return 'pill-amber';
        if (k === 'new') return 'pill-new';
        return 'pill-muted';
      }}
      function matchesFilter(it) {{
        const f = state.filter;
        const q = state.q.trim().toLowerCase();
        if (f === 'must' && it.tier_key !== 'must') return false;
        if (f === 'pt11' && !it.pt11) return false;
        if (f === 'postmid' && !['scoliosis','core','mckenzie','sij','piriformis'].includes(it.topic)) return false;
        if (f === 'repeat' && it.freq < 2) return false;
        if (f === 'mcq' && it.kind !== 'mcq') return false;
        if (f === 'tf' && it.kind !== 'tf') return false;
        if (f === 'pt12' && !it.pt12) return false;
        if (f === 'fixes' && !it.correction) return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        const hay = (`#${{it.num}} ${{it.num}} ${{it.topic}} ${{it.text}} ${{it.options.join(' ')}} ${{it.hook}} ${{it.correction}} ${{it.sources.join(' ')}}`).toLowerCase();
        return hay.includes(q);
      }}

      function renderBlueprint() {{
        return `
          <div class="panel-box" style="border-color:rgba(234,184,108,0.48);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
            <h2 class="panel-title" style="color:var(--amber);">🧠 دماغ د. ياسمين رشدي في فاينل Therapeutic Exercises II</h2>
            <ul class="bp-list">
              <li><b>ملاحظة رسمية من جروب الدفعة (Therapeutic2 PT12):</b> لسه ما نزلش إعلان رسمي لشكل الفاينل لـ PT12 (الميدتيرم كان case + 20 MCQ + 10 T/F يوم 9/11/2026). لكن بعد تحليل <b>PT11 + PT10 + PT9 + PT8 + PT7</b>، نظام الدكتورة ثابت جداً!</li>
              <li><b>شكل الامتحان المتوقع بناءً على PT10 &amp; PT11:</b>
                <b>(1) MCQs</b> (الغالبية الساحقة — معظمها بصيغة <code>Which is TRUE</code> / <code>All of the following EXCEPT</code> / <code>A or B or Both or Neither</code>)،
                <b>(2) 3 جداول توصيل (Matching)</b> من الجداول المباشرة في السلايدات،
                <b>(3) سؤالين ريتن / Enumerate قصيرين</b> (زي PT10 و PT11 بالظبط!).</li>
              <li><b>مصدر الأسئلة الحرفي:</b> PT11 أكدت إن <b>معظم فاينل PT11 جه بالحرف من ملف PT10 + تجميعات وهينتات السلايدات</b>!</li>
              <li><b>الجديد/الزيادة في PT12 عن PT11:</b> إحنا أخدنا <b>SIJ + Piriformis + Mulligan for Peripheral joints</b> (عكس PT11 اللي مخدوش محاضرة SIJ كاملة). والملغي رسمياً من العملي: <b>سكشن TMJ</b>.</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">🧭 تطور شكل الامتحان عبر الدفعات (2017 ← PT12)</h2>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead>
                  <tr><th>الدفعة</th><th>النظام</th><th>أهم ملامحه</th></tr>
                </thead>
                <tbody>
                  <tr><td><b>2017 / 2021</b></td><td>50 د (T/F + Dual MCQ + Match)</td><td>أسئلة Posture &amp; Maitland &amp; OKC/CKC &amp; Nerves</td></tr>
                  <tr><td><b>PT7 (2022)</b></td><td>38 T/F + 38 Dual + 12 Match</td><td>Piriformis tests · Balance strategies · McKenzie</td></tr>
                  <tr><td><b>PT8 (2023)</b></td><td>30 T/F + 38 Dual + 4 Match</td><td>نفس روح PT7 مع زيادة Mulligan/Manipulation/Kyphosis</td></tr>
                  <tr><td><b>PT9 (2024)</b></td><td>MCQ + T/F (ركزت ع السلايدات)</td><td>SIJ controversial · Rule of Threes · 50–59 vs 40</td></tr>
                  <tr><td><b>PT10 (2025)</b></td><td>43+ MCQ + 3 Match + 2 Written</td><td>الريتن: Principles of manip + CPR Lumbar</td></tr>
                  <tr style="background:rgba(194,208,159,0.14);"><td><b>PT11 (Dec 2025)</b></td><td>MCQ (verbatim PT10!) + 3 Match + 2 Written</td><td>الريتن: Core functions + Principles of manip · نفس الـ 3 Matching</td></tr>
                  <tr style="background:rgba(142,197,252,0.12);"><td><b>PT12 Midterm</b></td><td>10 MCQ (case) + 10 T/F</td><td>Kyphosis AP trap · FSR Rt · Death · PILL transient · Facet 60°</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">⚠️ الـ 3 أخطاء القاتلة في السلايدات / الأوراق (احفظ الصح!)</h2>
            <ul class="bp-list">
              <li><b>1. Thoracic Scoliosis rib prominence (Scoliosis p31 vs p32):</b> نص p31 كاتب <code>opposite side</code> بالغلط — لكن رسمة p32 و<b>سؤالين في PT11</b> أكدوا إن الصح <b><code>SAME / Convex side</code></b>!</li>
              <li><b>2. Kyphosis age (Kyphosis p10):</b> بتزيد غالباً بعد سن <b><code>40</code></b> (عشان كده PT8 "after 50" كانت False و PT12 Midterm "after 40" كانت True!). بينما أكبر تغيّر في الزاوية عند النساء في عمر <b><code>50–59</code></b>.</li>
              <li><b>3. FAIR test (تفريغ د. ياسمين PT12):</b> <b>F</b>lexion, <b>ADduction</b> (مش Abduction!), <b>I</b>nternal <b>R</b>otation.</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">🎯 أكتر 7 مواضيع بتتكرر (رتّب مذاكرتك كده)</h2>
            <ul class="bp-list">
              <li><b>1. Manipulation &amp; CPR:</b> الـ 8 Principles (سؤال ريتن متكرر سنتين!) + Lumbar CPR (&lt;16d, FABQ &lt;19, IR &gt;35°) vs Cervical CPR (&lt;38d, NDI &lt;11.50, not sedentary &gt;5h) + Complications 3 مستويات + Absolute/Relative CI.</li>
              <li><b>2. Chest Deformities &amp; Ribs:</b> Pigeon/Keel (grows flat along chest) · Funnel/Sunken · Barrel (emphysema + arthritis) · Pump (AP) vs Bucket (Transverse) · Kyphosis vs Barrel chest.</li>
              <li><b>3. Posture &amp; Gait:</b> Heel strike الـ 3 أسئلة · Runners (heel=knee / forefoot=ankle) · Midline gait (slow/guarded) vs Mild (toward) vs Severe disc/SIJ (away) · UCS (rhomboids WEAK!) &amp; LCS (hyperlordosis) · Shortened = LEFT · Descending chain.</li>
              <li><b>4. Core Stabilization:</b> 6 Functions (سؤال ريتن PT11!) · Inner (Diaphragm TOP) vs Outer (Global dynamic) · 3 Rehab steps بالترتيب · TVA isolation errors.</li>
              <li><b>5. McKenzie (MDT):</b> مقارنة Postural vs Dysfunction (&gt;8–12w, same dir) vs Derangement (DP, centralize, acute disc) + Irreducible.</li>
              <li><b>6. Scoliosis &amp; Kyphosis:</b> Cobb &gt;10° / &gt;40° · Scoliometer 7°≈20° · Postural vs Structural · Scheuermann's · Congenital (fusion) · Schroth/SEAS/Klapp · Rib hump = SAME side!</li>
              <li><b>7. SIJ &amp; Piriformis (مضافين لـ PT12!):</b> Sacrotuberous/sacrospinous = counternutation · Standing (side/ilium) vs Seated (sacrum) vs Rucklauf (direction) · LCS = single unit · Visceral inhibition · Freiberg / FAIR / Pace / Beatty / Mirkin!</li>
            </ul>
          </div>
        `;
      }}

      function renderMatching() {{
        const out = [
          `<div class="panel-box" style="border-color:rgba(142,197,252,0.38);background:var(--blue-bg);">
            <div class="panel-title" style="color:var(--blue);">🔗 جداول التوصيل التفاعلية (${{DATA.matching.length}} جداول)</div>
            <p class="panel-sub" style="margin:0;">أول <b>3 جداول</b> جم <b>بالنص</b> في فاينل PT10 و PT11! في وضع <b>اختبر نفسك</b> اضغط المصطلح على الشمال وبعدين اضغط تعريفه الصحيح على اليمين (بدون قوائم منسدلة مزعجة!).</p>
          </div>`
        ];
        for (const t of DATA.matching) {{
          const st = initMatchTable(t);
          if (state.mode === 'cram' || st.reveal) {{
            out.push(`
              <div class="match-card">
                <div class="match-head">
                  <div class="match-title">${{esc(t.title)}}</div>
                  <span class="pill ${{t.pt11 ? 'pill-hot' : 'pill-muted'}}">${{esc(t.tag)}}</span>
                </div>
                <table class="match-cram-table">
                  ${{t.pairs.map(p => `<tr><td>${{esc(p[0])}}</td><td>✓ ${{esc(p[1])}}</td></tr>`).join('')}}
                </table>
                ${{state.mode === 'quiz' ? `<div class="match-actions"><button type="button" class="m-act-btn" data-mreset="${{t.id}}">↻ إعادة الجدول</button></div>` : ''}}
              </div>
            `);
          }} else {{
            const matchedCount = Object.keys(st.matched).length;
            const leftHtml = t.pairs.map((p, i) => {{
              const isDone = st.matched[i] !== undefined;
              const isSel = st.selectedLeft === i;
              const cls = ['match-btn'];
              if (isDone) cls.push('is-matched');
              else if (isSel) cls.push('is-selected');
              return `<button type="button" class="${{cls.join(' ')}}" data-mleft="${{t.id}}:${{i}}" ${{isDone ? 'disabled' : ''}}><span class="m-badge">${{isDone ? '✓' : (i + 1)}}</span><span>${{esc(p[0])}}</span></button>`;
            }}).join('');
            const rightHtml = st.defs.map((d, di) => {{
              const isDone = Object.values(st.matched).includes(d.origIdx);
              const isWrong = st.wrongFlash === d.origIdx;
              const cls = ['match-btn'];
              if (isDone) cls.push('is-matched');
              else if (isWrong) cls.push('is-wrong');
              return `<button type="button" class="${{cls.join(' ')}}" data-mright="${{t.id}}:${{d.origIdx}}" ${{isDone ? 'disabled' : ''}}><span class="m-badge">${{isDone ? '✓' : LETTERS[di]}}</span><span>${{esc(d.text)}}</span></button>`;
            }}).join('');
            out.push(`
              <div class="match-card">
                <div class="match-head">
                  <div class="match-title">${{esc(t.title)}}</div>
                  <div class="badges">
                    <span class="pill ${{matchedCount === t.pairs.length ? 'pill-new' : 'pill-amber'}}">${{matchedCount}} / ${{t.pairs.length}}</span>
                    <span class="pill ${{t.pt11 ? 'pill-hot' : 'pill-muted'}}">${{esc(t.tag)}}</span>
                  </div>
                </div>
                <div class="match-grid">
                  <div class="match-col">${{leftHtml}}</div>
                  <div class="match-col">${{rightHtml}}</div>
                </div>
                <div class="match-actions">
                  <button type="button" class="m-act-btn" data-mreset="${{t.id}}">↻ إعادة الجدول</button>
                  <button type="button" class="m-act-btn" data-mreveal="${{t.id}}">👀 إظهار الحل</button>
                </div>
              </div>
            `);
          }}
        }}
        return out.join('');
      }}

      function renderWritten() {{
        const out = [
          `<div class="panel-box" style="border-color:rgba(234,184,108,0.42);background:var(--amber-bg);">
            <div class="panel-title" style="color:var(--amber);">✍️ أسئلة الريتن النموذجية (${{DATA.written.length}} أسئلة)</div>
            <p class="panel-sub" style="margin:0;">بعكس Ergonomics، د. ياسمين حطّت <b>سؤالين ريتن / Enumerate في فاينل PT10 وفي فاينل PT11!</b> دول أهم 8 أسئلة مع إجاباتهم المختصرة الجاهزة للكتابة بالنص.</p>
          </div>`
        ];
        for (const w of DATA.written) {{
          out.push(`
            <div class="panel-box">
              <div class="q-head">
                <h3 class="panel-title" style="margin:0;direction:ltr;text-align:left;font-family:'Inter',sans-serif;font-size:14px;">${{esc(w.title)}}</h3>
                <span class="pill ${{w.pt11 ? 'pill-hot' : 'pill-amber'}}">${{esc(w.tag)}}</span>
              </div>
              <div class="written-body">${{w.html}}</div>
            </div>
          `);
        }}
        return out.join('');
      }}

      function render() {{
        const list = document.getElementById('qList');
        const out = [];

        if (state.filter === 'blueprint') {{
          list.innerHTML = renderBlueprint(); updateProgress(); return;
        }}
        if (state.filter === 'matching') {{
          list.innerHTML = renderMatching(); updateProgress(); return;
        }}
        if (state.filter === 'written') {{
          list.innerHTML = renderWritten(); updateProgress(); return;
        }}
        if (state.filter === 'cards') {{
          const q = state.q.trim().toLowerCase();
          const cats = ['all', '⚠️ أخطاء السلايدات', 'أرقام وزوايا', 'تشوهات القفص', 'مقارنات حاسمة', 'اختبارات SIJ/Piriformis', 'Core & Flags'];
          const ordered = cardOrder.map(i => DATA.flashcards[i]);
          const pool = ordered.filter(c => {{
            if (cardCat !== 'all' && c.cat !== cardCat) return false;
            if (q && !(`${{c.cat}} ${{c.q}} ${{c.ans.join(' ')}} ${{c.note}}`).toLowerCase().includes(q)) return false;
            return true;
          }});
          if (cardIdx >= pool.length) cardIdx = 0;
          const headHtml = `
            <div class="mc-toolbar">
              <div class="mc-head-row">
                <span class="mc-title">🃏 كاردات الحفظ السريع (${{pool.length}} كارت)</span>
                <div class="mc-view-btns">
                  <button type="button" class="mc-sub${{cardView === 'deck' ? ' is-active' : ''}}" data-cview="deck">🃏 كارت واحد</button>
                  <button type="button" class="mc-sub${{cardView === 'grid' ? ' is-active' : ''}}" data-cview="grid">🗂️ عرض الكل</button>
                  <button type="button" class="mc-sub" data-cshuffle="1">🔀 خلط</button>
                </div>
              </div>
              <div class="mc-subpills">
                ${{cats.map(cat => `<button type="button" class="mc-sub${{cardCat === cat ? ' is-active' : ''}}" data-ccat="${{esc(cat)}}">${{cat === 'all' ? 'الكل' : esc(cat)}}</button>`).join('')}}
              </div>
            </div>
          `;
          function cardHtml(c, iLabel) {{
            const isFlip = !!flippedCard[c.uid];
            return `
              <div class="mc-scene" data-cflip="${{c.uid}}" role="button" tabindex="0">
                <div class="mc-card-3d${{isFlip ? ' is-flipped' : ''}}">
                  <div class="mc-face mc-front">
                    <div class="mc-face-top"><span class="num-pill">${{iLabel}}</span><span class="pill pill-amber">${{esc(c.cat)}}</span></div>
                    <div class="mc-face-q">${{esc(c.q)}}</div>
                    <div class="mc-hint">اضغط عشان الكارت يلف ↻</div>
                  </div>
                  <div class="mc-face mc-back">
                    <div class="mc-face-top"><span class="num-pill">${{iLabel}}</span><span class="true-pill">الزتونة ✓</span></div>
                    <div class="mc-face-a">${{c.ans.map(a => `<div class="mc-ans-bullet">${{esc(a)}}</div>`).join('')}}${{c.note ? `<div class="mc-note">${{esc(c.note)}}</div>` : ''}}</div>
                    <div class="mc-hint">اضغط تاني عشان ترجع ↺</div>
                  </div>
                </div>
              </div>
            `;
          }}
          if (!pool.length) {{
            list.innerHTML = headHtml + '<div class="empty">مفيش كاردات مطابقة.</div>';
          }} else if (cardView === 'deck') {{
            const cur = pool[cardIdx];
            list.innerHTML = headHtml + `
              <div class="mc-deck-wrap">
                <div style="font-size:12px;color:var(--muted);font-weight:700;">كارت ${{cardIdx + 1}} من ${{pool.length}}</div>
                ${{cardHtml(cur, `C${{cardIdx + 1}}`)}}
                <div class="mc-nav-row">
                  <button type="button" class="mc-btn" data-cnav="-1">→ السابق</button>
                  <button type="button" class="mc-btn mc-btn-primary" data-cflip="${{cur.uid}}">↻ اقلب الكارت</button>
                  <button type="button" class="mc-btn" data-cnav="1">التالي ←</button>
                </div>
              </div>
            `;
          }} else {{
            list.innerHTML = headHtml + `<div class="mc-grid">${{pool.map((c, idx) => cardHtml(c, `C${{idx + 1}}`)).join('')}}</div>`;
          }}
          updateProgress(); return;
        }}
        if (state.filter === 'trueonly') {{
          const q = state.q.trim().toLowerCase();
          out.push(`
            <div class="true-rule-box">
              <div style="font-size:14px;font-weight:800;color:var(--green);margin-bottom:4px;">✓ إحصائية الصح والغلط الفعلية في بنك Therapeutic Exercises II</div>
              <p style="font-size:12.2px;color:#e2d9cb;margin:0;line-height:1.6;">
                من إجمالي <b>${{DATA.stats.tf}}</b> سؤال صح وغلط فريد (PT7 + PT8 + PT12 Midterm):
                <b>False = ${{DATA.stats.tfFalse}} (${{DATA.stats.tfFalsePct}}%)</b> مقابل <b>True = ${{DATA.stats.tfTrue}} (${{DATA.stats.tfTruePct}}%)</b>.
                احفظ الـ <b>${{DATA.trueList.length}}</b> جملة TRUE اللي تحت بس — وأي جملة T/F غيرهم (خصوصاً لو مبدلة رقم زي <i>38 vs 16 · 50 vs 40 · FABQ vs NDI · external vs internal · opposite vs same</i>) كفة <b>False</b> هي الأرجح!
              </p>
            </div>
          `);
          for (const t of DATA.trueList) {{
            if (q && !(`t${{t.num}} ${{t.text}} ${{t.hook}} ${{t.sources}}`).toLowerCase().includes(q)) continue;
            const isSaved = !!state.saved[t.uid];
            out.push(`
              <article class="q-card${{isSaved ? ' is-saved' : ''}}">
                <div class="q-head">
                  <div class="badges"><span class="num-pill">T${{t.num}}</span><span class="true-pill">TRUE ✓</span><span class="pill pill-muted">تكرر ${{t.freq}}x</span></div>
                  <button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{t.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
                </div>
                <div class="src-line">${{esc(t.sources)}}</div>
                <div class="q-text">${{esc(t.text)}}</div>
                ${{t.hook ? `<div class="hook">${{esc(t.hook)}}</div>` : ''}}
              </article>
            `);
          }}
          list.innerHTML = out.join(''); updateProgress(); return;
        }}

        if (state.mode === 'quiz') {{
          let qAnswered = 0, qRight = 0;
          for (const it of DATA.items) {{
            const pk = state.quiz[it.uid];
            if (pk !== undefined) {{ qAnswered++; if (pk === it.correctIndex) qRight++; }}
          }}
          out.push(`
            <div class="quiz-bar">
              <span class="quiz-score">🧪 نتيجتك الحالية: ${{qRight}} صح من ${{qAnswered}} مجاوب (إجمالي ${{DATA.items.length}})</span>
              <button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button>
            </div>
          `);
        }}

        for (const it of DATA.items) {{
          if (!matchesFilter(it)) continue;
          const isSaved = !!state.saved[it.uid];
          const rightText = it.options[it.correctIndex];
          const kindLabel = it.kind === 'tf' ? 'T / F' : 'MCQ';

          let bodyHtml = '';
          if (state.mode === 'cram') {{
            const showOpts = !!expandedOpts[it.uid];
            const optsHtml = showOpts && it.options.length > 2
              ? `<div class="mini-opts">${{it.options.map((o, i) => `<span class="mini-opt${{i === it.correctIndex ? ' is-right' : ''}}">${{LETTERS[i]}}. ${{esc(o)}}</span>`).join('')}}</div>`
              : '';
            const toggleBtn = it.options.length > 2
              ? `<button class="show-opts-btn" type="button" data-exp="${{it.uid}}">${{showOpts ? 'إخفاء الاختيارات' : 'عرض باقي الاختيارات'}}</button>`
              : '';
            bodyHtml = `<div class="cram-ans"><span>✓</span><span>${{esc(rightText)}}</span></div>${{toggleBtn}}${{optsHtml}}`;
            if (it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
            if (it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
          }} else {{
            const picked = state.quiz[it.uid];
            const answered = picked !== undefined;
            bodyHtml = `<div class="quiz-opts">${{it.options.map((o, i) => {{
              const cls = ['quiz-opt'];
              if (answered) {{
                if (i === it.correctIndex) cls.push('is-correct');
                else if (i === picked) cls.push('is-wrong');
              }}
              return `<button type="button" class="${{cls.join(' ')}}" data-pick="${{it.uid}}:${{i}}"><span class="ltr">${{LETTERS[i]}}</span><span>${{esc(o)}}</span></button>`;
            }}).join('')}}</div>`;
            if (answered && it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
            if (answered && it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
          }}

          out.push(`
            <article class="q-card${{isSaved ? ' is-saved' : ''}}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill">#${{it.num}}</span>
                  <span class="pill ${{badgeClass(it.badge_kind)}}">${{esc(it.prob_label)}}</span>
                  <span class="pill pill-muted">${{kindLabel}}</span>
                  ${{it.correction ? '<span class="pill pill-fix">تصحيح</span>' : ''}}
                </div>
                <button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{it.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
              </div>
              <div class="src-line">${{esc(it.sources.join(' · '))}}</div>
              <div class="q-text">${{esc(it.text)}}</div>
              ${{bodyHtml}}
            </article>
          `);
        }}

        list.innerHTML = out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
        updateProgress();
      }}

      function setDrawer(open) {{
        document.getElementById('filtersStrip').classList.toggle('is-open', open);
        document.getElementById('drawerScrim').classList.toggle('is-open', open);
      }}
      function selectFilter(f) {{
        document.querySelectorAll('.sb-item').forEach(c => c.classList.toggle('is-active', c.dataset.filter === f));
        state.filter = f;
        setDrawer(false);
        render();
        window.scrollTo({{ top: 0, behavior: 'smooth' }});
      }}

      document.getElementById('modeCram').addEventListener('click', () => {{
        state.mode = 'cram';
        document.getElementById('modeCram').classList.add('is-active');
        document.getElementById('modeQuiz').classList.remove('is-active');
        render();
      }});
      document.getElementById('modeQuiz').addEventListener('click', () => {{
        state.mode = 'quiz';
        document.getElementById('modeQuiz').classList.add('is-active');
        document.getElementById('modeCram').classList.remove('is-active');
        render();
      }});
      document.getElementById('searchInput').addEventListener('input', (e) => {{ state.q = e.target.value; render(); }});
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {{
        const btn = e.target.closest('.sb-item');
        if (btn) selectFilter(btn.dataset.filter);
      }});
      document.getElementById('openBlueprint').addEventListener('click', () => selectFilter('blueprint'));
      document.getElementById('openMatching').addEventListener('click', () => selectFilter('matching'));
      document.getElementById('openWritten').addEventListener('click', () => selectFilter('written'));
      document.getElementById('openTrueRule').addEventListener('click', () => selectFilter('trueonly'));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));
      document.getElementById('resetSaved').addEventListener('click', () => {{
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {{}}; state.quiz = {{}}; state.wrongFirst = {{}}; persist(); render();
      }});

      document.getElementById('qList').addEventListener('click', (e) => {{
        const save = e.target.closest('[data-save]');
        if (save) {{
          const id = save.dataset.save;
          if (state.saved[id]) delete state.saved[id]; else state.saved[id] = 1;
          persist(); render(); return;
        }}
        const exp = e.target.closest('[data-exp]');
        if (exp) {{ expandedOpts[exp.dataset.exp] = !expandedOpts[exp.dataset.exp]; render(); return; }}
        const pick = e.target.closest('[data-pick]');
        if (pick) {{
          const parts = pick.dataset.pick.split(':');
          const id = parts[0]; const idx = Number(parts[1]);
          const item = DATA.items.find(x => x.uid === id);
          const isFirst = state.quiz[id] === undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {{
            if (idx === item.correctIndex && isFirst) {{
              state.saved[id] = 1; persist();
            }} else if (idx !== item.correctIndex && isFirst) {{
              state.wrongFirst[id] = 1;
            }}
          }}
          render(); return;
        }}
        const qreset = e.target.closest('[data-quizreset]');
        if (qreset) {{ state.quiz = {{}}; state.wrongFirst = {{}}; render(); window.scrollTo({{ top: 0, behavior: 'smooth' }}); return; }}

        // Interactive matching handlers
        const ml = e.target.closest('[data-mleft]');
        if (ml) {{
          const [tid, iStr] = ml.dataset.mleft.split(':');
          const st = matchState[tid];
          if (st) {{ st.selectedLeft = Number(iStr); st.wrongFlash = null; render(); }}
          return;
        }}
        const mr = e.target.closest('[data-mright]');
        if (mr) {{
          const [tid, oStr] = mr.dataset.mright.split(':');
          const st = matchState[tid];
          const origIdx = Number(oStr);
          if (st && st.selectedLeft !== null) {{
            if (st.selectedLeft === origIdx) {{
              st.matched[st.selectedLeft] = origIdx;
              st.selectedLeft = null;
              st.wrongFlash = null;
            }} else {{
              st.wrongFlash = origIdx;
              setTimeout(() => {{ if (matchState[tid]) {{ matchState[tid].wrongFlash = null; render(); }} }}, 600);
            }}
            render();
          }}
          return;
        }}
        const mreset = e.target.closest('[data-mreset]');
        if (mreset) {{
          delete matchState[mreset.dataset.mreset]; render(); return;
        }}
        const mrev = e.target.closest('[data-mreveal]');
        if (mrev) {{
          const st = matchState[mrev.dataset.mreveal];
          if (st) {{ st.reveal = true; render(); }}
          return;
        }}

        // Flashcard handlers
        const cview = e.target.closest('[data-cview]');
        if (cview) {{ cardView = cview.dataset.cview; render(); return; }}
        const ccat = e.target.closest('[data-ccat]');
        if (ccat) {{ cardCat = ccat.dataset.ccat; cardIdx = 0; render(); return; }}
        const cshuf = e.target.closest('[data-cshuffle]');
        if (cshuf) {{
          for (let i = cardOrder.length - 1; i > 0; i--) {{
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = cardOrder[i]; cardOrder[i] = cardOrder[j]; cardOrder[j] = tmp;
          }}
          cardIdx = 0; render(); return;
        }}
        const cnav = e.target.closest('[data-cnav]');
        if (cnav) {{
          const q = state.q.trim().toLowerCase();
          const poolLen = DATA.flashcards.filter(c => {{
            if (cardCat !== 'all' && c.cat !== cardCat) return false;
            if (q && !(`${{c.cat}} ${{c.q}} ${{c.ans.join(' ')}} ${{c.note}}`).toLowerCase().includes(q)) return false;
            return true;
          }}).length || 1;
          cardIdx = (cardIdx + Number(cnav.dataset.cnav) + poolLen) % poolLen;
          render(); return;
        }}
        const cflip = e.target.closest('[data-cflip]');
        if (cflip) {{
          const id = cflip.dataset.cflip;
          flippedCard[id] = !flippedCard[id];
          render();
        }}
      }});

      render();
    }})();
  </script>
</body>
</html>
"""


def main():
    items = build_raw_questions()
    true_list, tf_total, tf_true = build_true_list(items)
    stats = compute_stats(items, tf_total, tf_true, true_list)
    out_html = render_html(items, true_list, stats)
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(out_html)
    print(f"Wrote {OUT_HTML} ({len(out_html)} bytes)")
    print("Stats:", json.dumps(stats, ensure_ascii=False))


if __name__ == '__main__':
    main()
