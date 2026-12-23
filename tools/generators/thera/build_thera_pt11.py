# -*- coding: utf-8 -*-
"""
Builds the PUBLIC standalone PT 11 Therapeutic Exercises II page:
  Output: public/year-3/therapeutic-exercise/final-pt11.html
  URL:    https://pt12-kfs.vercel.app/year-3/therapeutic-exercise/final-pt11

Single source of truth: pulls every PT11-tagged MCQ, PT11's 3 interactive Matching tables,
and PT11's 2 Written questions directly from data_final_core.py.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'therapeutic-exercise', 'final-pt11.html')

sys.path.insert(0, SCRIPT_DIR)
from data_final_core import (  # noqa: E402
    get_pt11_summary,
    MATCHING_TABLES,
    WRITTEN_QUESTIONS,
)


def render_html(items, matching, written):
    stats = {
        'total': len(items),
        'newCount': sum(1 for x in items if x.get('is_new_pt11')),
        'repeatCount': sum(1 for x in items if x['freq'] >= 2),
        'fixCount': sum(1 for x in items if x.get('correction')),
        'matching': len(matching),
        'written': len(written),
    }
    payload = {'items': items, 'matching': matching, 'written': written, 'stats': stats}
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PT 11 — Therapeutic Exercises II ({stats['total']} MCQ + 3 توصيل + 2 ريتن) | pivot · PT12</title>
  <meta name="description" content="تجميعة امتحان PT 11 لمادة Therapeutic Exercises II ({stats['total']} سؤال MCQ + 3 جداول توصيل تفاعلية + سؤالين ريتن نموذجيين) — المصدر: كومنتات Ultradata PT11." />
  <meta property="og:title" content="PT 11 — Therapeutic Exercises II | pivot" />
  <meta property="og:description" content="كل أسئلة PT 11 المجمّعة في ثيرا 2 (MCQ + Matching + Written) مع تصحيح أخطاء السلايدات." />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #191815; --surface: #22201c; --surface-2: #2c2924;
      --border: rgba(251, 230, 206, 0.14); --border-soft: rgba(251, 230, 206, 0.08);
      --cream: #fbe6ce; --text: #f3eadc; --muted: #b6b1a3;
      --burgundy: #8a2a1f; --burgundy-soft: rgba(138, 42, 31, 0.24);
      --green: #c2d09f; --green-bg: rgba(194, 208, 159, 0.14); --green-border: rgba(194, 208, 159, 0.42);
      --amber: #eab86c; --amber-bg: rgba(234, 184, 108, 0.14);
      --red: #f28b82; --red-bg: rgba(242, 139, 130, 0.15);
      --blue: #8ec5fc; --blue-bg: rgba(142, 197, 252, 0.13);
      --radius: 14px;
    }}
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0; padding: 0;
      background:
        radial-gradient(900px 420px at 85% -10%, rgba(138, 42, 31, 0.22), transparent 60%),
        radial-gradient(700px 360px at 10% 0%, rgba(142, 197, 252, 0.10), transparent 55%),
        var(--bg);
      color: var(--text); font-family: 'Cairo', system-ui, sans-serif;
      line-height: 1.55; overflow-x: hidden; min-height: 100vh;
    }}
    .topbar {{ position: sticky; top: 0; z-index: 40; background: rgba(25, 24, 21, 0.94); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-bottom: 1px solid var(--border); padding: 10px 14px; }}
    .topbar-inner {{ max-width: 1180px; margin: 0 auto; display: flex; flex-direction: column; gap: 8px; }}
    .title-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .brand {{ display: flex; align-items: center; gap: 8px; min-width: 0; flex-wrap: wrap; }}
    .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: var(--blue); box-shadow: 0 0 0 3px var(--blue-bg); flex-shrink: 0; }}
    .brand h1 {{ margin: 0; font-size: 15.5px; font-weight: 800; color: var(--cream); }}
    .nav-links {{ display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
    .back-pill, .counter-pill {{ text-decoration: none; font-size: 11.5px; font-weight: 700; color: var(--cream); background: var(--surface-2); border: 1px solid var(--border); padding: 3px 10px; border-radius: 99px; white-space: nowrap; }}
    .prog-track {{ height: 4px; background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden; }}
    .prog-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--blue), var(--amber), var(--green)); transition: width .25s ease; }}
    .controls-row {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
    .mode-switch {{ display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 3px; flex-shrink: 0; }}
    .mode-btn {{ border: 0; background: transparent; color: var(--muted); font-family: inherit; font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 8px; cursor: pointer; white-space: nowrap; }}
    .mode-btn.is-active {{ background: var(--cream); color: #191815; }}
    .search-box {{ flex: 1; min-width: 170px; }}
    .search-box input {{ width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; color: var(--cream); font-family: inherit; font-size: 13px; padding: 7px 11px; outline: none; }}
    .menu-btn {{ display: inline-flex; align-items: center; gap: 6px; border: 1px solid var(--border); background: var(--surface-2); color: var(--cream); font-family: inherit; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 99px; cursor: pointer; white-space: nowrap; }}
    .drawer-scrim {{ display: none; position: fixed; inset: 0; z-index: 60; background: rgba(10,9,8,0.65); backdrop-filter: blur(3px); }}
    .drawer-scrim.is-open {{ display: block; }}
    .shell {{ max-width: 1180px; margin: 0 auto; padding: 14px 14px 56px; display: grid; grid-template-columns: 1fr; gap: 16px; align-items: start; }}
    .main-col {{ min-width: 0; }}
    .sidebar {{ position: fixed; top: 0; right: 0; bottom: 0; width: 266px; max-width: 86vw; z-index: 70; background: #1e1c18; border-left: 1px solid var(--border); padding: 14px 12px 28px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; transform: translateX(105%); transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1); box-shadow: -12px 0 36px rgba(0,0,0,0.45); }}
    .sidebar.is-open {{ transform: translateX(0); }}
    .sb-close-row {{ display: flex; align-items: center; justify-content: space-between; padding-bottom: 8px; border-bottom: 1px solid var(--border-soft); }}
    .sb-title {{ font-size: 13px; font-weight: 800; color: var(--cream); }}
    .sb-close-btn {{ border: 1px solid var(--border); background: var(--surface-2); color: var(--cream); border-radius: 8px; width: 28px; height: 28px; cursor: pointer; }}
    .sb-kicker {{ font-size: 10.5px; font-weight: 800; color: var(--muted); padding: 0 8px 2px; }}
    .sb-item {{ width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 8px; border: 1px solid transparent; background: transparent; color: var(--muted); font-family: inherit; font-size: 12.5px; font-weight: 700; text-align: right; padding: 8px 10px; border-radius: 10px; cursor: pointer; }}
    .sb-item:hover {{ background: rgba(255,255,255,0.05); color: var(--cream); }}
    .sb-item.is-active {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .sb-count {{ font-family: 'Inter', sans-serif; font-size: 11px; font-weight: 700; padding: 1px 7px; border-radius: 99px; background: rgba(255,255,255,0.08); color: var(--cream); }}
    .sb-item.is-active .sb-count {{ background: rgba(0,0,0,0.28); color: #fff; }}
    @media (min-width: 960px) {{
      .menu-btn, .sb-close-row, .drawer-scrim {{ display: none !important; }}
      .shell {{ grid-template-columns: 256px minmax(0, 1fr); gap: 18px; }}
      .sidebar {{ position: sticky; top: 108px; right: auto; bottom: auto; width: auto; max-width: none; transform: none !important; z-index: 10; background: var(--surface); border: 1px solid var(--border); border-radius: 16px; box-shadow: none; }}
    }}
    .intro-card {{ background: linear-gradient(135deg, rgba(142, 197, 252, 0.14), rgba(34, 32, 28, 0.96)); border: 1px solid rgba(142, 197, 252, 0.28); border-radius: var(--radius); padding: 13px 15px; margin-bottom: 12px; }}
    .intro-title {{ font-size: 14.5px; font-weight: 800; color: var(--cream); margin-bottom: 4px; }}
    .intro-sub {{ font-size: 12.2px; color: #ddd2c0; margin: 0 0 10px; line-height: 1.55; }}
    .stat-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    @media (max-width: 540px) {{ .stat-grid {{ grid-template-columns: repeat(2, 1fr); }} .topbar {{ padding: 8px 10px; }} .brand h1 {{ font-size: 13.5px; }} .back-pill, .counter-pill {{ font-size: 10.5px; padding: 2px 8px; }} }}
    .stat-box {{ background: rgba(23,22,19,0.55); border: 1px solid var(--border-soft); border-radius: 10px; padding: 7px 9px; text-align: center; }}
    .stat-num {{ font-size: 16px; font-weight: 800; color: var(--cream); }}
    .stat-lbl {{ font-size: 10.5px; color: var(--muted); }}
    .q-list {{ display: flex; flex-direction: column; gap: 10px; }}
    .q-card, .panel-box, .match-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px; }}
    .q-card.is-saved {{ border-color: var(--green-border); background: linear-gradient(180deg, rgba(194,208,159,0.06), var(--surface)); }}
    .q-head {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }}
    .badges {{ display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
    .num-pill {{ font-family: 'Inter', sans-serif; font-weight: 700; font-size: 11.5px; background: var(--cream); color: #191815; padding: 2px 8px; border-radius: 99px; }}
    .pill {{ font-size: 10.5px; font-weight: 700; padding: 2px 8px; border-radius: 99px; border: 1px solid transparent; }}
    .pill-hot {{ background: var(--burgundy-soft); border-color: rgba(217,83,79,0.45); color: #ffcac2; }}
    .pill-amber {{ background: var(--amber-bg); border-color: rgba(234,184,108,0.4); color: var(--amber); }}
    .pill-new {{ background: var(--blue-bg); border-color: rgba(142,197,252,0.4); color: var(--blue); }}
    .pill-fix {{ background: var(--red-bg); border-color: rgba(242,139,130,0.48); color: #ffd4cc; }}
    .src-line {{ font-size: 10.8px; color: var(--muted); margin-bottom: 6px; direction: ltr; text-align: left; font-family: 'Inter', sans-serif; }}
    .save-btn {{ border: 1px solid var(--border); background: rgba(255,255,255,0.04); color: var(--muted); font-family: inherit; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 99px; cursor: pointer; }}
    .save-btn.is-saved {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); }}
    .q-text {{ direction: ltr; text-align: left; font-family: 'Inter', sans-serif; font-size: 14px; font-weight: 600; color: var(--cream); line-height: 1.48; margin-bottom: 8px; }}
    .cram-ans {{ direction: ltr; text-align: left; font-family: 'Inter', sans-serif; display: flex; align-items: center; gap: 8px; background: var(--green-bg); border: 1px solid var(--green-border); color: var(--green); border-radius: 10px; padding: 8px 11px; font-size: 13.5px; font-weight: 700; }}
    .show-opts-btn {{ margin-top: 6px; border: 0; background: none; color: var(--muted); font-family: inherit; font-size: 11px; cursor: pointer; text-decoration: underline; padding: 2px 0; }}
    .mini-opts {{ margin-top: 5px; display: flex; flex-wrap: wrap; gap: 5px; direction: ltr; }}
    .mini-opt {{ font-family: 'Inter', sans-serif; font-size: 11.5px; padding: 3px 8px; border-radius: 8px; border: 1px solid var(--border-soft); color: var(--muted); background: rgba(255,255,255,0.03); }}
    .mini-opt.is-right {{ color: var(--green); border-color: var(--green-border); background: var(--green-bg); font-weight: 600; }}
    .quiz-opts {{ display: grid; grid-template-columns: 1fr; gap: 6px; direction: ltr; }}
    @media (min-width: 640px) {{ .quiz-opts {{ grid-template-columns: 1fr 1fr; }} }}
    .quiz-opt {{ display: flex; align-items: center; gap: 8px; text-align: left; font-family: 'Inter', sans-serif; background: var(--surface-2); border: 1px solid var(--border); color: var(--text); padding: 8px 10px; border-radius: 10px; font-size: 13px; cursor: pointer; }}
    .quiz-opt .ltr {{ width: 22px; height: 22px; border-radius: 6px; display: grid; place-items: center; font-weight: 700; font-size: 11px; background: rgba(255,255,255,0.08); flex-shrink: 0; }}
    .quiz-opt.is-correct {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); font-weight: 700; }}
    .quiz-opt.is-wrong {{ background: var(--red-bg); border-color: rgba(242,139,130,0.55); color: var(--red); }}
    .hook {{ margin-top: 7px; font-size: 12px; color: #ddd2c0; background: rgba(255,255,255,0.04); border-right: 3px solid var(--green); border-radius: 6px; padding: 5px 9px; }}
    .fix-note {{ margin-top: 6px; font-size: 12px; color: #ffd4cc; background: var(--red-bg); border-right: 3px solid var(--red); border-radius: 6px; padding: 6px 9px; }}
    .quiz-bar {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 8px 12px; }}
    .quiz-score {{ font-size: 12.5px; font-weight: 700; color: var(--cream); }}
    .quiz-reset-btn {{ border: 1px solid rgba(217,83,79,0.5); background: var(--burgundy-soft); color: #ffd4cc; font-family: inherit; font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 99px; cursor: pointer; }}
    .match-cram-table {{ width: 100%; border-collapse: collapse; direction: ltr; font-family: 'Inter', sans-serif; font-size: 12.6px; margin-top: 6px; }}
    .match-cram-table td {{ border: 1px solid var(--border-soft); padding: 8px 10px; vertical-align: top; }}
    .match-cram-table td:first-child {{ width: 34%; font-weight: 700; color: var(--cream); background: rgba(255,255,255,0.03); }}
    .match-cram-table td:last-child {{ color: var(--green); }}
    .match-grid {{ display: grid; grid-template-columns: 1fr; gap: 10px; direction: ltr; margin-top: 8px; }}
    @media (min-width: 720px) {{ .match-grid {{ grid-template-columns: 1fr 1.4fr; }} }}
    .match-col {{ display: flex; flex-direction: column; gap: 7px; }}
    .match-btn {{ text-align: left; font-family: 'Inter', sans-serif; font-size: 12.6px; line-height: 1.42; background: var(--surface-2); border: 1px solid var(--border); color: var(--text); padding: 8px 10px; border-radius: 10px; cursor: pointer; display: flex; gap: 8px; align-items: flex-start; }}
    .match-btn .m-badge {{ width: 22px; height: 22px; border-radius: 6px; flex-shrink: 0; display: grid; place-items: center; font-size: 11px; font-weight: 800; background: rgba(255,255,255,0.08); color: var(--cream); }}
    .match-btn.is-selected {{ border-color: var(--amber); background: var(--amber-bg); color: var(--cream); }}
    .match-btn.is-matched {{ border-color: var(--green-border); background: var(--green-bg); color: var(--green); font-weight: 600; }}
    .match-btn.is-matched .m-badge {{ background: var(--green); color: #191815; }}
    .match-btn.is-wrong {{ border-color: var(--red); background: var(--red-bg); color: var(--red); }}
    .written-body {{ direction: ltr; text-align: left; font-family: 'Inter', sans-serif; font-size: 13px; color: var(--text); line-height: 1.55; margin-top: 8px; }}
    .written-body table {{ width: 100%; border-collapse: collapse; margin-top: 6px; font-size: 12.5px; }}
    .written-body th, .written-body td {{ border: 1px solid var(--border-soft); padding: 7px 9px; text-align: left; vertical-align: top; }}
    .written-body th {{ background: rgba(255,255,255,0.06); color: var(--cream); }}
    .written-body ol {{ margin: 6px 0; padding-left: 20px; }}
    .m-act-btn {{ border: 1px solid var(--border); background: var(--surface-2); color: var(--cream); font-family: inherit; font-size: 11.5px; font-weight: 700; padding: 4px 10px; border-radius: 99px; cursor: pointer; margin-top: 8px; margin-left: 6px; }}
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
          <h1>PT 11 — Therapeutic Exercises II</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/therapeutic-exercise/final">البنك الشامل</a>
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
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم سؤال..." autocomplete="off" />
        </div>
      </div>
    </div>
  </header>

  <div class="drawer-scrim" id="drawerScrim"></div>

  <div class="shell">
    <aside class="sidebar" id="filtersStrip" aria-label="الأقسام">
      <div class="sb-close-row">
        <span class="sb-title">الأقسام</span>
        <button class="sb-close-btn" id="closeDrawer" type="button">✕</button>
      </div>
      <div class="sb-kicker">امتحان PT 11</div>
      <button class="sb-item is-active" data-filter="all" type="button"><span>كل MCQs PT 11</span><span class="sb-count">{stats['total']}</span></button>
      <button class="sb-item" data-filter="new" type="button"><span>🆕 جديد / نوتس PT 11</span><span class="sb-count">{stats['newCount']}</span></button>
      <button class="sb-item" data-filter="fixes" type="button"><span>⚠️ تصحيحات</span><span class="sb-count">{stats['fixCount']}</span></button>
      <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      <div class="sb-kicker" style="margin-top:6px;">التوصيل والريتن</div>
      <button class="sb-item" data-filter="matching" type="button"><span>🔗 3 جداول توصيل</span><span class="sb-count">{stats['matching']}</span></button>
      <button class="sb-item" data-filter="written" type="button"><span>✍️ سؤالين ريتن</span><span class="sb-count">{stats['written']}</span></button>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">امتحان فاينل PT 11 — Therapeutic Exercises II (ديسمبر 2025)</div>
        <p class="intro-sub">المصدر: <b>Ultradata PT11</b> (كومنتات وصور الامتحان). يشمل كل أسئلة الـ MCQ اللي اتذكرت + الـ <b>3 جداول توصيل</b> اللي جت بالنص + الـ <b>سؤالين الريتن</b> النموذجيين + تنبيه خطأ السلايد <code>same</code> في الـ Thoracic Scoliosis.</p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">{stats['total']}</div><div class="stat-lbl">MCQ مجمّع</div></div>
          <div class="stat-box"><div class="stat-num">{stats['matching']}</div><div class="stat-lbl">Matching tables</div></div>
          <div class="stat-box"><div class="stat-num">{stats['written']}</div><div class="stat-lbl">Written Qs</div></div>
          <div class="stat-box"><div class="stat-num">{stats['fixCount']}</div><div class="stat-lbl">تصحيحات</div></div>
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
      const STORE_KEY = 'pt12_thera2_pt11_v1';
      let state = {{ saved: {{}}, quiz: {{}}, wrongFirst: {{}}, mode: 'cram', filter: 'all', q: '' }};
      try {{
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {{}};
        }}
      }} catch (e) {{}}
      const expandedOpts = {{}};
      const matchState = {{}};
      const LETTERS = ['A','B','C','D','E','F'];
      function initMatchTable(t) {{
        if (matchState[t.id]) return matchState[t.id];
        const defs = t.pairs.map((p, i) => ({{ origIdx: i, text: p[1] }}));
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
      function persist() {{ try {{ localStorage.setItem(STORE_KEY, JSON.stringify({{ saved: state.saved }})); }} catch (e) {{}} }}
      function esc(s) {{ return String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }}
      function updateProgress() {{
        let done = 0;
        for (const it of DATA.items) if (state.saved[it.uid]) done++;
        document.getElementById('savedCounter').textContent = `حفظت ${{done}} / ${{DATA.stats.total}}`;
        document.getElementById('progFill').style.width = `${{Math.round((done / DATA.stats.total) * 100)}}%`;
      }}
      function render() {{
        const list = document.getElementById('qList');
        const out = [];
        if (state.filter === 'matching') {{
          for (const t of DATA.matching) {{
            const st = initMatchTable(t);
            if (state.mode === 'cram' || st.reveal) {{
              out.push(`<div class="match-card"><div class="q-head"><b style="direction:ltr;font-family:'Inter',sans-serif;font-size:13.5px;color:var(--cream);">${{esc(t.title)}}</b><span class="pill pill-hot">${{esc(t.tag)}}</span></div><table class="match-cram-table">${{t.pairs.map(p => `<tr><td>${{esc(p[0])}}</td><td>✓ ${{esc(p[1])}}</td></tr>`).join('')}}</table>${{state.mode === 'quiz' ? `<button type="button" class="m-act-btn" data-mreset="${{t.id}}">↻ إعادة الجدول</button>` : ''}}</div>`);
            }} else {{
              const mc = Object.keys(st.matched).length;
              const lHtml = t.pairs.map((p,i) => {{ const dn = st.matched[i]!==undefined; return `<button type="button" class="match-btn${{dn?' is-matched':(st.selectedLeft===i?' is-selected':'')}}" data-mleft="${{t.id}}:${{i}}" ${{dn?'disabled':''}}><span class="m-badge">${{dn?'✓':(i+1)}}</span><span>${{esc(p[0])}}</span></button>`; }}).join('');
              const rHtml = st.defs.map((d,di) => {{ const dn = Object.values(st.matched).includes(d.origIdx); return `<button type="button" class="match-btn${{dn?' is-matched':(st.wrongFlash===d.origIdx?' is-wrong':'')}}" data-mright="${{t.id}}:${{d.origIdx}}" ${{dn?'disabled':''}}><span class="m-badge">${{dn?'✓':LETTERS[di]}}</span><span>${{esc(d.text)}}</span></button>`; }}).join('');
              out.push(`<div class="match-card"><div class="q-head"><b style="direction:ltr;font-family:'Inter',sans-serif;font-size:13.5px;color:var(--cream);">${{esc(t.title)}}</b><span class="pill pill-amber">${{mc}} / ${{t.pairs.length}}</span></div><div class="match-grid"><div class="match-col">${{lHtml}}</div><div class="match-col">${{rHtml}}</div></div><button type="button" class="m-act-btn" data-mreset="${{t.id}}">↻ إعادة</button><button type="button" class="m-act-btn" data-mreveal="${{t.id}}">👀 الحل</button></div>`);
            }}
          }}
          list.innerHTML = out.join(''); updateProgress(); return;
        }}
        if (state.filter === 'written') {{
          for (const w of DATA.written) {{
            out.push(`<div class="panel-box"><div class="q-head"><b style="direction:ltr;font-family:'Inter',sans-serif;font-size:14px;color:var(--cream);">${{esc(w.title)}}</b><span class="pill pill-hot">${{esc(w.tag)}}</span></div><div class="written-body">${{w.html}}</div></div>`);
          }}
          list.innerHTML = out.join(''); updateProgress(); return;
        }}
        if (state.mode === 'quiz') {{
          let qa = 0, qr = 0;
          for (const it of DATA.items) {{ const pk = state.quiz[it.uid]; if (pk !== undefined) {{ qa++; if (pk === it.correctIndex) qr++; }} }}
          out.push(`<div class="quiz-bar"><span class="quiz-score">🧪 نتيجتك: ${{qr}} صح من ${{qa}} مجاوب (${{DATA.items.length}})</span><button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button></div>`);
        }}
        const q = state.q.trim().toLowerCase();
        for (const it of DATA.items) {{
          if (state.filter === 'new' && !it.is_new_pt11) continue;
          if (state.filter === 'fixes' && !it.correction) continue;
          if (state.filter === 'unsaved' && state.saved[it.uid]) continue;
          if (q && !(`#${{it.pt11_num}} ${{it.text}} ${{it.options.join(' ')}} ${{it.hook}} ${{it.correction}}`).toLowerCase().includes(q)) continue;
          const isSaved = !!state.saved[it.uid];
          const rightText = it.options[it.correctIndex];
          let bodyHtml = '';
          if (state.mode === 'cram') {{
            const showOpts = !!expandedOpts[it.uid];
            const optsHtml = showOpts ? `<div class="mini-opts">${{it.options.map((o,i) => `<span class="mini-opt${{i===it.correctIndex?' is-right':''}}">${{LETTERS[i]}}. ${{esc(o)}}</span>`).join('')}}</div>` : '';
            bodyHtml = `<div class="cram-ans"><span>✓</span><span>${{esc(rightText)}}</span></div><button class="show-opts-btn" type="button" data-exp="${{it.uid}}">${{showOpts?'إخفاء الاختيارات':'عرض باقي الاختيارات'}}</button>${{optsHtml}}`;
            if (it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
            if (it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
          }} else {{
            const picked = state.quiz[it.uid]; const answered = picked !== undefined;
            bodyHtml = `<div class="quiz-opts">${{it.options.map((o,i) => {{ const cls=['quiz-opt']; if(answered){{ if(i===it.correctIndex) cls.push('is-correct'); else if(i===picked) cls.push('is-wrong'); }} return `<button type="button" class="${{cls.join(' ')}}" data-pick="${{it.uid}}:${{i}}"><span class="ltr">${{LETTERS[i]}}</span><span>${{esc(o)}}</span></button>`; }}).join('')}}</div>`;
            if (answered && it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
            if (answered && it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
          }}
          out.push(`<article class="q-card${{isSaved?' is-saved':''}}"><div class="q-head"><div class="badges"><span class="num-pill">#${{it.pt11_num}}</span><span class="pill ${{it.is_new_pt11?'pill-new':'pill-hot'}}">${{it.is_new_pt11?'🆕 جديد PT 11':`🔥 متكرر ${{it.freq}}x`}}</span>${{it.correction?'<span class="pill pill-fix">تصحيح</span>':''}}</div><button class="save-btn${{isSaved?' is-saved':''}}" type="button" data-save="${{it.uid}}">${{isSaved?'✓ حفظته':'احفظه'}}</button></div><div class="src-line">${{esc(it.sources.join(' · '))}}</div><div class="q-text">${{esc(it.text)}}</div>${{bodyHtml}}</article>`);
        }}
        list.innerHTML = out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة.</div>';
        updateProgress();
      }}
      function setDrawer(open) {{ document.getElementById('filtersStrip').classList.toggle('is-open', open); document.getElementById('drawerScrim').classList.toggle('is-open', open); }}
      document.getElementById('modeCram').addEventListener('click', () => {{ state.mode='cram'; document.getElementById('modeCram').classList.add('is-active'); document.getElementById('modeQuiz').classList.remove('is-active'); render(); }});
      document.getElementById('modeQuiz').addEventListener('click', () => {{ state.mode='quiz'; document.getElementById('modeQuiz').classList.add('is-active'); document.getElementById('modeCram').classList.remove('is-active'); render(); }});
      document.getElementById('searchInput').addEventListener('input', (e) => {{ state.q=e.target.value; render(); }});
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {{
        const btn = e.target.closest('.sb-item');
        if (btn) {{ document.querySelectorAll('.sb-item').forEach(c => c.classList.toggle('is-active', c===btn)); state.filter=btn.dataset.filter; setDrawer(false); render(); window.scrollTo({{top:0,behavior:'smooth'}}); }}
      }});
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({{top:0,behavior:'smooth'}}));
      document.getElementById('resetSaved').addEventListener('click', () => {{ if(!confirm('متأكد تمسح علامات الحفظ؟')) return; state.saved={{}}; state.quiz={{}}; state.wrongFirst={{}}; persist(); render(); }});
      document.getElementById('qList').addEventListener('click', (e) => {{
        const save = e.target.closest('[data-save]');
        if (save) {{ const id=save.dataset.save; if(state.saved[id]) delete state.saved[id]; else state.saved[id]=1; persist(); render(); return; }}
        const exp = e.target.closest('[data-exp]');
        if (exp) {{ expandedOpts[exp.dataset.exp]=!expandedOpts[exp.dataset.exp]; render(); return; }}
        const pick = e.target.closest('[data-pick]');
        if (pick) {{
          const [id, iStr] = pick.dataset.pick.split(':'); const idx=Number(iStr);
          const item = DATA.items.find(x => x.uid===id);
          const isFirst = state.quiz[id]===undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {{ if(idx===item.correctIndex && isFirst){{ state.saved[id]=1; persist(); }} else if(idx!==item.correctIndex && isFirst){{ state.wrongFirst[id]=1; }} }}
          render(); return;
        }}
        const qreset = e.target.closest('[data-quizreset]');
        if (qreset) {{ state.quiz={{}}; state.wrongFirst={{}}; render(); window.scrollTo({{top:0,behavior:'smooth'}}); return; }}
        const ml = e.target.closest('[data-mleft]');
        if (ml) {{ const [tid,iStr]=ml.dataset.mleft.split(':'); const st=matchState[tid]; if(st){{ st.selectedLeft=Number(iStr); st.wrongFlash=null; render(); }} return; }}
        const mr = e.target.closest('[data-mright]');
        if (mr) {{ const [tid,oStr]=mr.dataset.mright.split(':'); const st=matchState[tid]; const o=Number(oStr); if(st && st.selectedLeft!==null){{ if(st.selectedLeft===o){{ st.matched[st.selectedLeft]=o; st.selectedLeft=null; st.wrongFlash=null; }} else {{ st.wrongFlash=o; setTimeout(()=>{{ if(matchState[tid]){{ matchState[tid].wrongFlash=null; render(); }} }}, 600); }} render(); }} return; }}
        const mreset = e.target.closest('[data-mreset]');
        if (mreset) {{ delete matchState[mreset.dataset.mreset]; render(); return; }}
        const mrev = e.target.closest('[data-mreveal]');
        if (mrev) {{ const st=matchState[mrev.dataset.mreveal]; if(st){{ st.reveal=true; render(); }} }}
      }});
      render();
    }})();
  </script>
</body>
</html>
"""


def main():
    items = get_pt11_summary()
    matching = [m for m in MATCHING_TABLES if m.get('pt11')]
    written = [w for w in WRITTEN_QUESTIONS if w.get('pt11')]
    html_out = render_html(items, matching, written)
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_out)
    print(f"Wrote {OUT_HTML} ({len(html_out)} bytes) | {len(items)} MCQs | {len(matching)} Matching | {len(written)} Written")


if __name__ == '__main__':
    main()
