# -*- coding: utf-8 -*-
"""
Builds the PUBLIC standalone PT 11 Ergonomics page:
  Output: public/year-3/ergonomics/final-pt11.html
  URL:    https://pt12-kfs.vercel.app/year-3/ergonomics/final-pt11

Single source of truth: pulls every PT11-tagged MCQ directly from build_ergo_bank.py,
excluding only the 3 old T/F duplicates that are already present in MCQ form
(tf_ctds_mech -> mc_ctd_def, tf_weak_pulse_cts -> mc_pt11_rad_pulse, tf_refresher -> mc_pt11_retrain).
Adds PT 11's "Both are true" trap notes and auto-saves "حفظته" on first-try correct answer
(still manually uncheckable).
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'ergonomics', 'final-pt11.html')

sys.path.insert(0, SCRIPT_DIR)
from build_ergo_bank import build_raw_questions  # noqa: E402

SKIP_TF_DUPES = {'tf_ctds_mech', 'tf_weak_pulse_cts', 'tf_refresher'}


def build_pt11_items():
    raw = build_raw_questions()
    pt11 = []
    for it in raw:
        if not it.get('pt11'):
            continue
        if it['uid'] in SKIP_TF_DUPES:
            continue
        entry = {
            'uid': it['uid'],
            'kind': it['kind'],
            'text': it['text'],
            'options': list(it['options']),
            'correctIndex': it['correctIndex'],
            'sources': list(it['sources']),
            'freq': it['freq'],
            'is_new': bool(it.get('is_new_pt11')),
            'has_fix': bool(it.get('correction')),
            'hook': it.get('hook', ''),
            'correction': it.get('correction', ''),
            'badge_label': '🆕 جديد PT 11' if it.get('is_new_pt11') else f"🔥 متكرر {it['freq']}x" if it['freq'] >= 2 else 'PT 11',
            'badge_kind': 'new' if it.get('is_new_pt11') else ('hot' if it['freq'] >= 2 else 'amber'),
        }
        pt11.append(entry)

    # Order: new/reconstructed PT 11 recalls right at top? No — keep bank order (most repeated first) and offer filter!
    for idx, it in enumerate(pt11, 1):
        it['num'] = idx
    return pt11


def render_html(items):
    stats = {
        'total': len(items),
        'newCount': sum(1 for x in items if x['is_new']),
        'repeatCount': sum(1 for x in items if x['freq'] >= 2),
        'fixCount': sum(1 for x in items if x['has_fix']),
    }
    data_json = json.dumps({'items': items, 'stats': stats}, ensure_ascii=False).replace('</', '<\\/')

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PT 11 — Ergonomics ({stats['total']} سؤال MCQ) | pivot · PT12</title>
  <meta name="description" content="تجميعة امتحان PT 11 لمادة Ergonomics ({stats['total']} سؤال MCQ بدون تكرار وبدون مقالي) — المصدر: كومنتات Ultradata PT11." />
  <meta property="og:title" content="PT 11 — Ergonomics ({stats['total']} سؤال) | pivot" />
  <meta property="og:description" content="كل أسئلة PT 11 المجمّعة في Ergonomics بصيغة MCQ مع وضع البصمجة واختبر نفسك وتصحيح الفخاخ." />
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
    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: rgba(25, 24, 21, 0.94); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border); padding: 10px 14px;
    }}
    .topbar-inner {{ max-width: 1180px; margin: 0 auto; display: flex; flex-direction: column; gap: 8px; }}
    .title-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .brand {{ display: flex; align-items: center; gap: 8px; min-width: 0; flex-wrap: wrap; }}
    .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: var(--blue); box-shadow: 0 0 0 3px var(--blue-bg); flex-shrink: 0; }}
    .brand h1 {{ margin: 0; font-size: 15.5px; font-weight: 800; color: var(--cream); }}
    .nav-links {{ display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
    .back-pill, .counter-pill {{
      text-decoration: none; font-size: 11.5px; font-weight: 700; color: var(--cream);
      background: var(--surface-2); border: 1px solid var(--border);
      padding: 3px 10px; border-radius: 99px; white-space: nowrap;
    }}
    .prog-track {{ height: 4px; background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden; }}
    .prog-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--blue), var(--amber), var(--green)); transition: width .25s ease; }}
    .controls-row {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
    .mode-switch {{ display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 3px; flex-shrink: 0; }}
    .mode-btn {{ border: 0; background: transparent; color: var(--muted); font-family: inherit; font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 8px; cursor: pointer; white-space: nowrap; }}
    .mode-btn.is-active {{ background: var(--cream); color: #191815; }}
    .search-box {{ flex: 1; min-width: 170px; }}
    .search-box input {{ width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; color: var(--cream); font-family: inherit; font-size: 13px; padding: 7px 11px; outline: none; }}
    .menu-btn {{
      display: inline-flex; align-items: center; gap: 6px; border: 1px solid var(--border);
      background: var(--surface-2); color: var(--cream); font-family: inherit; font-size: 12px; font-weight: 700;
      padding: 4px 10px; border-radius: 99px; cursor: pointer; white-space: nowrap;
    }}
    .drawer-scrim {{ display: none; position: fixed; inset: 0; z-index: 60; background: rgba(10,9,8,0.65); backdrop-filter: blur(3px); }}
    .drawer-scrim.is-open {{ display: block; }}
    .shell {{ max-width: 1180px; margin: 0 auto; padding: 14px 14px 56px; display: grid; grid-template-columns: 1fr; gap: 16px; align-items: start; }}
    .main-col {{ min-width: 0; }}
    .sidebar {{
      position: fixed; top: 0; right: 0; bottom: 0; width: 266px; max-width: 86vw; z-index: 70;
      background: #1e1c18; border-left: 1px solid var(--border); padding: 14px 12px 28px; overflow-y: auto;
      display: flex; flex-direction: column; gap: 10px;
      transform: translateX(105%); transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
      box-shadow: -12px 0 36px rgba(0,0,0,0.45);
    }}
    .sidebar.is-open {{ transform: translateX(0); }}
    .sb-close-row {{ display: flex; align-items: center; justify-content: space-between; padding-bottom: 8px; border-bottom: 1px solid var(--border-soft); }}
    .sb-title {{ font-size: 13px; font-weight: 800; color: var(--cream); }}
    .sb-close-btn {{ border: 1px solid var(--border); background: var(--surface-2); color: var(--cream); border-radius: 8px; width: 28px; height: 28px; cursor: pointer; }}
    .sb-kicker {{ font-size: 10.5px; font-weight: 800; color: var(--muted); padding: 0 8px 2px; }}
    .sb-item {{
      width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 8px;
      border: 1px solid transparent; background: transparent; color: var(--muted);
      font-family: inherit; font-size: 12.5px; font-weight: 700; text-align: right;
      padding: 8px 10px; border-radius: 10px; cursor: pointer;
    }}
    .sb-item:hover {{ background: rgba(255,255,255,0.05); color: var(--cream); }}
    .sb-item.is-active {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .sb-count {{ font-family: 'Inter', sans-serif; font-size: 11px; font-weight: 700; padding: 1px 7px; border-radius: 99px; background: rgba(255,255,255,0.08); color: var(--cream); }}
    .sb-item.is-active .sb-count {{ background: rgba(0,0,0,0.28); color: #fff; }}
    @media (min-width: 960px) {{
      .menu-btn, .sb-close-row, .drawer-scrim {{ display: none !important; }}
      .shell {{ grid-template-columns: 256px minmax(0, 1fr); gap: 18px; }}
      .sidebar {{
        position: sticky; top: 108px; right: auto; bottom: auto; width: auto; max-width: none; transform: none !important;
        z-index: 10; background: var(--surface); border: 1px solid var(--border); border-radius: 16px; box-shadow: none;
      }}
    }}
    .intro-card {{
      background: linear-gradient(135deg, rgba(142, 197, 252, 0.14), rgba(34, 32, 28, 0.96));
      border: 1px solid rgba(142, 197, 252, 0.28); border-radius: var(--radius); padding: 13px 15px; margin-bottom: 12px;
    }}
    .intro-title {{ font-size: 14.5px; font-weight: 800; color: var(--cream); margin-bottom: 4px; }}
    .intro-sub {{ font-size: 12.2px; color: #ddd2c0; margin: 0 0 10px; line-height: 1.55; }}
    .stat-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    @media (max-width: 540px) {{
      .stat-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .topbar {{ padding: 8px 10px; }}
      .brand h1 {{ font-size: 13.5px; }}
      .back-pill, .counter-pill {{ font-size: 10.5px; padding: 2px 8px; }}
    }}
    .stat-box {{ background: rgba(23,22,19,0.55); border: 1px solid var(--border-soft); border-radius: 10px; padding: 7px 9px; text-align: center; }}
    .stat-num {{ font-size: 16px; font-weight: 800; color: var(--cream); }}
    .stat-lbl {{ font-size: 10.5px; color: var(--muted); }}
    .q-list {{ display: flex; flex-direction: column; gap: 10px; }}
    .q-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px; }}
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
          <h1>PT 11 — Ergonomics ({stats['total']} سؤال)</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/ergonomics/final">البنك الشامل</a>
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
    <aside class="sidebar" id="filtersStrip" aria-label="الأقسام والفلاتر">
      <div class="sb-close-row">
        <span class="sb-title">الأقسام والفلاتر</span>
        <button class="sb-close-btn" id="closeDrawer" type="button" aria-label="إغلاق القائمة">✕</button>
      </div>
      <div class="sb-kicker">امتحان PT 11 ({stats['total']})</div>
      <button class="sb-item is-active" data-filter="all" type="button"><span>الكل</span><span class="sb-count">{stats['total']}</span></button>
      <button class="sb-item" data-filter="repeat" type="button"><span>🔥 متكرر مع السنين السابقة</span><span class="sb-count">{stats['repeatCount']}</span></button>
      <button class="sb-item" data-filter="new" type="button"><span>🆕 صياغة PT 11 الجديدة</span><span class="sb-count">{stats['newCount']}</span></button>
      <button class="sb-item" data-filter="fixes" type="button"><span>⚠️ فخاخ وتصحيحات</span><span class="sb-count">{stats['fixCount']}</span></button>
      <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">امتحان PT 11 — Ergonomics (بصيغة MCQ فقط)</div>
        <p class="intro-sub">
          المصدر: <b>كومنتات Ultradata PT11</b> مدموجة بدون تكرار مع نفس أسئلتها في <b>Ergonomics Bank</b> —
          وكل سؤال تحلّه صح من أول مرة في «اختبر نفسك» بيتعلّم <b>✓ حفظته</b> تلقائياً (وتقدر تشيله بإيدك عادي).
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">{stats['total']}</div><div class="stat-lbl">سؤال فريد (MCQ)</div></div>
          <div class="stat-box"><div class="stat-num">{stats['repeatCount']}</div><div class="stat-lbl">متكرر من السابق</div></div>
          <div class="stat-box"><div class="stat-num">{stats['newCount']}</div><div class="stat-lbl">صياغة جديدة</div></div>
          <div class="stat-box"><div class="stat-num">{stats['fixCount']}</div><div class="stat-lbl">فخاخ وتصحيحات</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);">
          <b>⚠️ فخ PT 11 الشهير («Both are true»):</b> الدكتور بيكرر نفس التعريف مرتين — مرة باختيارين ومرة يحط <code>Both are true</code>.
          خلي بالك: <code>Contact stress</code> لوحدها · <code>Ganglion cyst</code> لوحدها · <code>load capacity Decrease</code> لوحدها (الـ reaction time بيزيد/يبطئ مش بيقل!).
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
      const STORE_KEY = 'pt12_ergo_pt11_v1';
      let state = {{ saved: {{}}, quiz: {{}}, wrongFirst: {{}}, mode: 'cram', filter: 'all', q: '' }};
      try {{
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {{}};
        }}
      }} catch (e) {{}}
      const expandedOpts = {{}};
      const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

      function persist() {{ try {{ localStorage.setItem(STORE_KEY, JSON.stringify({{ saved: state.saved }})); }} catch (e) {{}} }}
      function esc(s) {{ return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }}
      function updateProgress() {{
        let done = 0;
        for (const it of DATA.items) if (state.saved[it.uid]) done++;
        document.getElementById('savedCounter').textContent = `حفظت ${{done}} / ${{DATA.stats.total}}`;
        document.getElementById('progFill').style.width = `${{Math.round((done / DATA.stats.total) * 100)}}%`;
      }}
      function matchesFilter(it) {{
        const f = state.filter, q = state.q.trim().toLowerCase();
        if (f === 'repeat' && it.freq < 2) return false;
        if (f === 'new' && !it.is_new) return false;
        if (f === 'fixes' && !it.has_fix) return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        return (`#${{it.num}} ${{it.text}} ${{it.options.join(' ')}} ${{it.hook}} ${{it.correction}} ${{it.sources.join(' ')}}`).toLowerCase().includes(q);
      }}
      function render() {{
        const list = document.getElementById('qList');
        const out = [];
        if (state.mode === 'quiz') {{
          let qAnswered = 0, qRight = 0;
          for (const it of DATA.items) {{
            const pk = state.quiz[it.uid];
            if (pk !== undefined) {{ qAnswered++; if (pk === it.correctIndex) qRight++; }}
          }}
          out.push(`<div class="quiz-bar"><span class="quiz-score">🧪 نتيجتك الحالية: ${{qRight}} صح من ${{qAnswered}} مجاوب (إجمالي ${{DATA.items.length}})</span><button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button></div>`);
        }}
        for (const it of DATA.items) {{
          if (!matchesFilter(it)) continue;
          const isSaved = !!state.saved[it.uid];
          const rightText = it.options[it.correctIndex];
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
          const bCls = it.badge_kind === 'new' ? 'pill-new' : (it.badge_kind === 'hot' ? 'pill-hot' : 'pill-amber');
          out.push(`<article class="q-card${{isSaved ? ' is-saved' : ''}}"><div class="q-head"><div class="badges"><span class="num-pill">#${{it.num}}</span><span class="pill ${{bCls}}">${{esc(it.badge_label)}}</span>${{it.has_fix ? '<span class="pill pill-fix">فخ/تصحيح</span>' : ''}}</div><button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{it.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button></div><div class="src-line">${{esc(it.sources.join(' · '))}}</div><div class="q-text">${{esc(it.text)}}</div>${{bodyHtml}}</article>`);
        }}
        list.innerHTML = out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة.</div>';
        updateProgress();
      }}
      function setDrawer(open) {{
        document.getElementById('filtersStrip').classList.toggle('is-open', open);
        document.getElementById('drawerScrim').classList.toggle('is-open', open);
      }}
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('modeCram').addEventListener('click', () => {{ state.mode = 'cram'; document.getElementById('modeCram').classList.add('is-active'); document.getElementById('modeQuiz').classList.remove('is-active'); render(); }});
      document.getElementById('modeQuiz').addEventListener('click', () => {{ state.mode = 'quiz'; document.getElementById('modeQuiz').classList.add('is-active'); document.getElementById('modeCram').classList.remove('is-active'); render(); }});
      document.getElementById('searchInput').addEventListener('input', (e) => {{ state.q = e.target.value; render(); }});
      document.getElementById('filtersStrip').addEventListener('click', (e) => {{
        const btn = e.target.closest('.sb-item');
        if (!btn) return;
        document.querySelectorAll('.sb-item').forEach(c => c.classList.toggle('is-active', c === btn));
        state.filter = btn.dataset.filter; setDrawer(false); render(); window.scrollTo({{ top: 0, behavior: 'smooth' }});
      }});
      document.getElementById('qList').addEventListener('click', (e) => {{
        const save = e.target.closest('[data-save]');
        if (save) {{ const id = save.dataset.save; if (state.saved[id]) delete state.saved[id]; else state.saved[id] = 1; persist(); render(); return; }}
        const exp = e.target.closest('[data-exp]');
        if (exp) {{ expandedOpts[exp.dataset.exp] = !expandedOpts[exp.dataset.exp]; render(); return; }}
        const pick = e.target.closest('[data-pick]');
        if (pick) {{
          const parts = pick.dataset.pick.split(':');
          const id = parts[0], idx = Number(parts[1]);
          const item = DATA.items.find(x => x.uid === id);
          const isFirst = state.quiz[id] === undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {{
            if (idx === item.correctIndex && isFirst) {{ state.saved[id] = 1; persist(); }}
            else if (idx !== item.correctIndex && isFirst) {{ state.wrongFirst[id] = 1; }}
          }}
          render(); return;
        }}
        const qreset = e.target.closest('[data-quizreset]');
        if (qreset) {{ state.quiz = {{}}; state.wrongFirst = {{}}; render(); window.scrollTo({{ top: 0, behavior: 'smooth' }}); return; }}
      }});
      document.getElementById('resetSaved').addEventListener('click', () => {{
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {{}}; state.quiz = {{}}; state.wrongFirst = {{}}; persist(); render();
      }});
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));
      render();
    }})();
  </script>
</body>
</html>
"""


def main():
    items = build_pt11_items()
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    html_out = render_html(items)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_out)
    print(f'[OK] Generated {OUT_HTML} ({len(html_out)//1024} KB), PT11 total={len(items)}, new={sum(1 for x in items if x["is_new"])}, repeat={sum(1 for x in items if x["freq"]>=2)}')


if __name__ == '__main__':
    main()
