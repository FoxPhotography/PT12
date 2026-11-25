# -*- coding: utf-8 -*-
"""
Generic Oral & Practical Exam Page Builder for PT Hub (PT12)
Usage: python build_oral.py <data_module.py> <out.html>

Data module expects:
  META: dict with title, badge, h1, subtitle, raw_mentions, midterm_href, midterm_label
  BLUEPRINT_HTML: str (HTML with .card sections for Exam Blueprint & Frequency Ranking)
  STATIONS: list of tuples:
      (sid, title, short, icon, source, quick_proto_html, questions)
    where each question is a dict:
      {
        "q": str,              # Question text (exam phrasing)
        "ar_hint": str,        # Optional Arabic clarification of how doctor asks it (or "")
        "kind": str,           # "prac" | "case" | "oral"
        "freq": int,           # How many PT11 students were asked (1+)
        "ans": str,            # Structured HTML model answer (spoken bullets/tables)
        "steps": str,          # Optional HTML practical setup/parameters steps
        "trap": str,           # Optional HTML doctor follow-up / exam trap
      }
  COMMITTEES: list of dicts:
      {
        "name": str,           # e.g. "لجنة 1 — نمط الالتراساوند والموجات القصيرة"
        "note": str,
        "qs": list[str]        # Exact question prompts paired in that committee
      }
  SIM_CONFIG: dict with instructions & draw rules
"""

import html
import importlib.util
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = sys.argv[1]
OUT_PATH = sys.argv[2]

spec = importlib.util.spec_from_file_location('oral_data_mod', DATA_PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

META = mod.META
BLUEPRINT_HTML = mod.BLUEPRINT_HTML
STATIONS = mod.STATIONS
COMMITTEES = getattr(mod, 'COMMITTEES', [])
SIM_CONFIG = getattr(mod, 'SIM_CONFIG', {})

esc = lambda s: html.escape(str(s), quote=False)

BASE_CSS = re.search(
    r'<style>(.*?)</style>',
    open(os.path.join(HERE, '..', 'biochemistry', 'base_template.html'), encoding='utf8').read(),
    re.S,
).group(1)

NUM_RE = re.compile(
    r'[≤≥<>~±]?\s?(?:\d+(?:\.\d+)?)(?:\s?[–:\-/x×]\s?(?:\d+(?:\.\d+)?))?(?:\s?(?:%|°[CF]?|cm²?|mm²?|mmHg|mm|m/s|MHz|kHz|Hz|nm|ml/min|ml|min|sec|s|W/cm²?|mW/cm²?|mJ/mm²?|bar|L/min|ft|inches|inch))?'
)

def ltr_nums(h):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    for part in parts:
        if part.startswith('<'):
            out.append(part)
        else:
            out.append(
                NUM_RE.sub(
                    lambda m: f'<span dir="ltr">{m.group(0)}</span>'
                    if any(ch.isdigit() for ch in m.group(0))
                    else m.group(0),
                    part,
                )
            )
    return ''.join(out)

ALL_QUESTIONS_JSON = []
TOTAL_Q = 0
HIGH_FREQ_Q = 0
PRAC_Q = 0
q_prefix = META.get('q_prefix', 'Q')

KIND_META = {
    'prac': ('🛠️ تطبيق عملي', 'badge-prac'),
    'case': ('🩺 حالة سريرية', 'badge-case'),
    'oral': ('🎙️ شفوي', 'badge-oral'),
}

sections_html = []
nav_buttons = []

# 1. Blueprint Tab (classified as 'expl' by theme.js because it uses .lec-banner + .summary)
nav_buttons.append(('blueprint', '🧭 نظام الامتحان'))
sections_html.append(
    f'''<div class="section active" id="blueprint">
  <div class="lec-banner">
    <div class="lec-icon">🧭</div>
    <div>
      <div class="lec-title">{esc(META.get("blueprint_title", "نظام لجنة العملي والشفوي وأكثر الأسئلة تكراراً"))}</div>
      <div class="lec-sub">تحليل استطلاع دفعة PT11 ({META.get("raw_mentions", "50+")} تعليق) بعد دمج وحذف كل الأسئلة المكررة</div>
    </div>
  </div>
  <div class="summary">{ltr_nums(BLUEPRINT_HTML)}</div>
</div>'''
)

# 2. Station Tabs (classified as 'ques' by theme.js so they sit cleanly under "الأسئلة")
for sid, title, short, icon, source, quick_proto_html, questions in STATIONS:
    nav_buttons.append((sid, f'{icon} {short} ({len(questions)})'))
    station_freq_cnt = sum(1 for item in questions if item.get('freq', 1) >= 4)
    station_prac_cnt = sum(1 for item in questions if item.get('kind') in ('prac', 'case'))

    proto_block = ''
    if quick_proto_html and quick_proto_html.strip():
        proto_block = f'''
        <details class="proto-box">
          <summary>📖 ملخص الجهاز السريع والأرقام قبل اللجنة (اضغط للفتح/الإغلاق)</summary>
          <div class="proto-body" dir="rtl">{ltr_nums(quick_proto_html)}</div>
        </details>'''

    cards_html = []
    for item in questions:
        TOTAL_Q += 1
        qid = f'{q_prefix}{TOTAL_Q}'
        q_kind = item.get('kind', 'oral')
        freq = item.get('freq', 1)
        if freq >= 4:
            HIGH_FREQ_Q += 1
        if q_kind in ('prac', 'case'):
            PRAC_Q += 1

        k_label, k_cls = KIND_META.get(q_kind, ('🎙️ شفوي', 'badge-oral'))
        freq_badge = (
            f'<span class="o-badge badge-hot">🔥 متكرر ×{freq}</span>'
            if freq >= 4
            else (f'<span class="o-badge badge-rpt">★ ورد ×{freq}</span>' if freq >= 2 else '<span class="o-badge badge-pt11">★ لجنة PT11</span>')
        )
        ar_hint_html = f'<div class="o-hint">{esc(item["ar_hint"])}</div>' if item.get('ar_hint') else ''

        ans_html = ltr_nums(item['ans'])
        steps_html = ''
        if item.get('steps'):
            steps_html = f'''
            <div class="o-block steps-block">
              <div class="o-block-title">🛠️ خطوات التطبيق العملي والبارامترات (Practical Setup)</div>
              <div class="o-block-body">{ltr_nums(item["steps"])}</div>
            </div>'''

        trap_html = ''
        if item.get('trap'):
            trap_html = f'''
            <div class="o-block trap-block">
              <div class="o-block-title">⚠️ لو الدكتور سألك تريكة أو "ليه؟"</div>
              <div class="o-block-body">{ltr_nums(item["trap"])}</div>
            </div>'''

        ALL_QUESTIONS_JSON.append({
            'id': qid,
            'station': short,
            'stationId': sid,
            'q': item['q'],
            'ar_hint': item.get('ar_hint', ''),
            'kind': q_kind,
            'freq': freq,
            'ans': ans_html,
            'steps': ltr_nums(item.get('steps', '')),
            'trap': ltr_nums(item.get('trap', '')),
        })

        cards_html.append(f'''
        <div class="q-card oral-card{' is-hot' if freq >= 4 else ''}" data-qid="{qid}" data-kind="{q_kind}" data-hot="{1 if freq >= 4 else 0}" onclick="toggleOral(this)">
          <div class="q-header">
            <div class="q-num">{qid}</div>
            <div class="q-main-head">
              <div class="o-badges">
                {freq_badge}
                <span class="o-badge {k_cls}">{k_label}</span>
                <span class="o-badge badge-status" id="st-{qid}"></span>
              </div>
              <div class="q-text">{esc(item["q"])}</div>
              {ar_hint_html}
            </div>
            <div class="q-toggle">▼</div>
          </div>
          <div class="q-body" onclick="event.stopPropagation()">
            <div class="o-block ans-block">
              <div class="o-block-title">🎙️ الإجابة النموذجية في اللجنة</div>
              <div class="o-block-body">{ans_html}</div>
            </div>
            {steps_html}
            {trap_html}
            <div class="self-eval">
              <span class="eval-lbl">تقييمك لنفسك بعد ما سمّعتها:</span>
              <div class="eval-btns">
                <button type="button" class="eval-btn ok-btn" onclick="markOral(this, true)">✓ عرفت أجاوب صح</button>
                <button type="button" class="eval-btn rev-btn" onclick="markOral(this, false)">↻ محتاج أراجعها</button>
              </div>
            </div>
          </div>
        </div>''')

    sections_html.append(f'''
<div class="section" id="{sid}">
  <div class="station-banner">
    <div class="station-icon">{icon}</div>
    <div class="station-info">
      <div class="station-title">{esc(title)}</div>
      <div class="station-sub">المصدر: {esc(source)} · {len(questions)} سؤال مصفى بدون تكرار</div>
    </div>
  </div>
  {proto_block}
  <div class="controls-bar">
    <div class="search-wrap" style="margin-bottom:12px;">
      <span class="search-icon">🔍</span>
      <input class="search-input" placeholder="ابحث في أسئلة وإجابات {esc(short)}..." oninput="filterStation('{sid}')">
    </div>
    <div class="filter-pills" data-sec="{sid}">
      <button type="button" class="fpill active" onclick="setFilter('{sid}','all',this)">الكل ({len(questions)})</button>
      <button type="button" class="fpill" onclick="setFilter('{sid}','hot',this)">🔥 الأكثر تكراراً ({station_freq_cnt})</button>
      <button type="button" class="fpill" onclick="setFilter('{sid}','prac',this)">🛠️ عملي وحالات ({station_prac_cnt})</button>
      <button type="button" class="fpill" onclick="setFilter('{sid}','oral',this)">🎙️ شفوي ونظري ({len(questions) - station_prac_cnt})</button>
      <button type="button" class="fpill" onclick="setFilter('{sid}','todo',this)">⏳ لسه ماتحفظش</button>
    </div>
  </div>
  <div class="empty-msg" id="empty-{sid}" style="display:none;">مفيش أسئلة مطابقة للبحث أو الفلتر ده.</div>
  <div class="cards-list">
    {''.join(cards_html)}
  </div>
</div>''')

# 3. Committee Simulator Tab
nav_buttons.append(('sim', '🎲 محاكاة اللجنة'))
comm_cards = []
for idx, c in enumerate(COMMITTEES, 1):
    q_items = ''.join(f'<li>{esc(qq)}</li>' for qq in c['qs'])
    comm_cards.append(f'''
    <div class="comm-card">
      <div class="comm-head">
        <span class="comm-num">لجنة #{idx}</span>
        <span class="comm-name">{esc(c["name"])}</span>
      </div>
      <ol class="comm-qs">{q_items}</ol>
      <div class="comm-note">💡 {esc(c["note"])}</div>
    </div>''')

sections_html.append(f'''
<div class="section" id="sim">
  <div class="station-banner">
    <div class="station-icon">🎲</div>
    <div class="station-info">
      <div class="station-title">محاكاة لجنة الامتحان الفعلية (Oral &amp; Practical Simulator)</div>
      <div class="station-sub">{esc(SIM_CONFIG.get("subtitle", "اسحب ورقة امتحان عشوائية وجرب تجاوب بصوت عالي قبل ما تكشف الإجابة"))}</div>
    </div>
  </div>

  <div class="sim-controls-card">
    <div class="sim-top">
      <div>
        <h4>⏱️ جهز نفسك لدخول اللجنة</h4>
        <p>{esc(SIM_CONFIG.get("desc", "الورقة المسحوبة بتجمعلك سؤال عملي/حالة + أسئلة شفوي متنوعة من أجهزة مختلفة زي نظام الدكاترة بالظبط."))}</p>
      </div>
      <div class="sim-timer-box">
        <div class="sim-clock" id="simClock">04:00</div>
        <div class="sim-timer-btns">
          <button type="button" class="sim-btn-sm" onclick="toggleSimTimer()" id="simTimerBtn">▶ ابدأ تايمر 4 د</button>
          <button type="button" class="sim-btn-sm sec" onclick="resetSimTimer()">↺</button>
        </div>
      </div>
    </div>
    <div class="sim-actions">
      <button type="button" class="draw-btn" onclick="drawExamPaper()">🎲 اسحب ورقة امتحان عشوائية</button>
      <button type="button" class="reveal-sim-btn" onclick="revealSimAnswers()">👁️ اكشف إجابات الورقة</button>
    </div>
  </div>

  <div id="simPaperArea" class="sim-paper-area"></div>

  <h3 class="quiz-title" style="margin-top:34px;">📋 نماذج لجان حقيقية من استطلاع دفعة PT11</h3>
  <p class="hint">دي أمثلة لأوراق/مجموعات الأسئلة اللي الدكاترة سألوها للطلبة في نفس القعدة عشان تفهم نظام التوزيع:</p>
  <div class="comm-grid">
    {''.join(comm_cards)}
  </div>
</div>''')

# Build nav HTML
mid_link = ''
if META.get('midterm_href'):
    mid_link = f'<a href="{esc(META["midterm_href"])}" class="nav-btn">{esc(META.get("midterm_label", "📘 الميدتيرم"))}</a>'

nav_html = (
    '<a href="../../index.html" class="nav-btn">🔙 الرئيسية</a>'
    + ''.join(
        f'<button class="nav-btn{" active" if i == 0 else ""}" onclick="showSection(\'{sid}\')" id="btn-{sid}">{esc(lbl)}</button>'
        for i, (sid, lbl) in enumerate(nav_buttons)
    )
    + mid_link
    + '<button class="nav-btn" onclick="showAllAnswers()">👁️ إظهار كل الإجابات</button>'
    + '<button class="nav-btn" onclick="retest()">🔄 تصفير التقدم</button>'
)

EXTRA_CSS = """
  /* Station banner & proto (matching PT Hub aesthetic without colliding with theme.js kindOf .lec-banner check) */
  .station-banner { display:flex; align-items:center; gap:14px; padding:18px 20px; background:linear-gradient(135deg,#8a2a1f 0%,#590907 55%,#3a0504 100%); box-shadow:0 8px 24px rgba(89,9,7,.18); color:var(--beige); border-radius:12px; margin-bottom:20px; direction:rtl; }
  .station-icon { width:46px; height:46px; border-radius:10px; background:rgba(232,210,181,0.14); display:flex; align-items:center; justify-content:center; font-size:24px; flex-shrink:0; }
  .station-title { font-size:18px; font-weight:800; color:var(--beige); }
  .station-sub { font-size:12px; color:var(--sage); margin-top:2px; }

  .proto-box { margin-bottom:22px; direction:rtl; }
  .proto-box > summary { cursor:pointer; list-style:none; font-weight:800; font-size:14.5px; padding:12px 18px; border-radius:12px; background:linear-gradient(135deg,#43443b,#2b2c26); border:1px solid var(--border2); color:var(--beige); display:flex; align-items:center; justify-content:space-between; }
  .proto-box > summary::-webkit-details-marker { display:none; }
  .proto-box > summary::after { content:'▼'; font-size:11px; color:var(--muted); transition:transform .2s; }
  .proto-box[open] > summary { border-radius:12px 12px 0 0; }
  .proto-box[open] > summary::after { transform:rotate(180deg); }
  .proto-body { border:1px solid var(--border2); border-top:none; border-radius:0 0 12px 12px; padding:16px; background:rgba(43,44,38,.58); font-size:13.8px; line-height:1.9; }
  .proto-body .card { background:linear-gradient(150deg,#33342d,#26271f); border:1px solid var(--border); border-radius:12px; padding:15px 17px; margin-bottom:12px; overflow-x:auto; }
  .proto-body h4 { font-size:15.5px; color:var(--beige); margin-bottom:8px; font-weight:800; }
  .proto-body ul, .proto-body ol { padding-right:20px; } .proto-body li { margin-bottom:4px; }
  .proto-body b { color:var(--accent); }
  .proto-body table { width:100%; border-collapse:collapse; margin:8px 0; font-size:12.8px; }
  .proto-body th { background:linear-gradient(135deg,#7a1e18,#590907); color:var(--beige); padding:8px 10px; text-align:right; }
  .proto-body td { padding:8px 10px; border-bottom:1px solid var(--border); vertical-align:top; }
  .proto-body .key { margin-top:8px; padding:10px 14px; border-radius:8px; background:linear-gradient(135deg,rgba(140,26,18,.32),rgba(89,9,7,.16)); border:1px solid rgba(240,147,127,.35); }

  /* Blueprint Summary classes */
  .summary { direction:rtl; }
  .summary .card { background:linear-gradient(150deg,#33342d,#26271f); border:1px solid var(--border); border-radius:12px; padding:18px 20px; margin-bottom:16px; font-size:14px; line-height:1.95; overflow-x:auto; }
  .summary h4 { font-size:16.5px; color:var(--beige); margin-bottom:10px; font-weight:800; display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
  .summary ul, .summary ol { padding-right:22px; } .summary li { margin-bottom:6px; }
  .summary b { color:var(--accent); }
  .summary .key { margin-top:10px; padding:11px 15px; border-radius:8px; background:linear-gradient(135deg,rgba(140,26,18,.35),rgba(89,9,7,.18)); border:1px solid rgba(240,147,127,.35); }
  .summary table { width:100%; border-collapse:collapse; margin:10px 0; font-size:13px; }
  .summary th { background:linear-gradient(135deg,#7a1e18,#590907); color:var(--beige); padding:9px 11px; text-align:right; font-weight:700; }
  .summary td { padding:9px 11px; border-bottom:1px solid var(--border); vertical-align:top; }
  .summary td:first-child { color:var(--accent); font-weight:700; }

  /* Search & Filter */
  .controls-bar { margin-bottom:20px; direction:rtl; }
  .search-wrap { margin-bottom:12px; position:relative; }
  .search-input { width:100%; background:var(--card); border:1px solid var(--border2); border-radius:10px; color:var(--text); font-family:'Cairo',sans-serif; font-size:14px; padding:12px 18px 12px 44px; outline:none; transition:border-color .2s; direction:rtl; }
  .search-input:focus { border-color:rgba(232,210,181,.55); }
  .search-icon { position:absolute; left:15px; top:50%; transform:translateY(-50%); color:var(--dim); font-size:15px; pointer-events:none; }
  .filter-pills { display:flex; flex-wrap:wrap; gap:8px; }
  .fpill { border:1px solid var(--border2); background:var(--card); color:var(--muted); font-family:'Cairo',sans-serif; font-size:12px; font-weight:700; padding:6px 13px; border-radius:100px; cursor:pointer; transition:all .2s; }
  .fpill:hover { color:var(--beige); border-color:rgba(232,210,181,.45); }
  .fpill.active { background:linear-gradient(135deg,#8a2a1f,#590907); color:var(--beige); border-color:transparent; }

  /* Oral Cards */
  .q-card.oral-card { background:linear-gradient(150deg,#33342d 0%,#25261f 100%); border:1px solid var(--border); border-radius:12px; margin-bottom:12px; overflow:hidden; transition:border-color .2s, box-shadow .2s; }
  .q-card.oral-card.is-hot { border-left:4px solid #c9473a; }
  .q-card.oral-card.mastered { border-color:rgba(194,208,159,.45); }
  .q-card.oral-card.needs-review { border-color:rgba(230,171,124,.5); }
  .q-header { display:flex; align-items:flex-start; gap:12px; padding:16px 18px; cursor:pointer; }
  .q-main-head { flex:1; min-width:0; }
  .o-badges { display:flex; flex-wrap:wrap; gap:6px; margin-bottom:6px; direction:rtl; }
  .o-badge { font-size:11px; font-weight:700; padding:2px 9px; border-radius:100px; display:inline-flex; align-items:center; gap:4px; }
  .badge-hot { background:linear-gradient(135deg,#8a2a1f,#590907); color:var(--beige); }
  .badge-rpt { background:rgba(236,189,166,.15); color:var(--accent); border:1px solid rgba(236,189,166,.3); }
  .badge-pt11 { background:rgba(165,167,155,.12); color:var(--sage); border:1px solid var(--border); }
  .badge-prac { background:rgba(194,208,159,.14); color:#c2d09f; border:1px solid rgba(194,208,159,.35); }
  .badge-case { background:rgba(230,171,124,.15); color:#e6ab7c; border:1px solid rgba(230,171,124,.35); }
  .badge-oral { background:rgba(232,210,181,.08); color:var(--muted); border:1px solid var(--border); }
  .badge-status { display:none; }
  .q-card.mastered .badge-status { display:inline-flex; background:rgba(194,208,159,.2); color:#c2d09f; border:1px solid rgba(194,208,159,.5); }
  .q-card.needs-review .badge-status { display:inline-flex; background:rgba(230,171,124,.2); color:#e6ab7c; border:1px solid rgba(230,171,124,.5); }

  .o-hint { font-size:13px; color:#e6c88f; margin-top:6px; direction:rtl; line-height:1.6; }
  .q-body { display:none; padding:14px 18px 18px; border-top:1px solid var(--border); direction:rtl; }
  .q-card.open .q-body, .show-all-mode .q-card .q-body { display:block; }

  .o-block { border-radius:10px; padding:12px 15px; margin-bottom:10px; font-size:13.8px; line-height:1.85; }
  .o-block-title { font-weight:800; font-size:13.5px; margin-bottom:6px; color:var(--beige); }
  .ans-block { background:rgba(232,210,181,.045); border:1px solid var(--border2); }
  .steps-block { background:rgba(194,208,159,.07); border:1px solid rgba(194,208,159,.28); border-right:4px solid #8a9b68; }
  .trap-block { background:linear-gradient(135deg,rgba(140,26,18,.28),rgba(89,9,7,.14)); border:1px solid rgba(240,147,127,.35); border-right:4px solid #c9473a; }
  .o-block-body ul, .o-block-body ol { padding-right:20px; margin:4px 0; }
  .o-block-body li { margin-bottom:4px; }
  .o-block-body b, .o-block-body strong { color:var(--accent); }
  .o-block-body table { width:100%; border-collapse:collapse; margin:8px 0; font-size:12.8px; direction:ltr; }
  .o-block-body th { background:linear-gradient(135deg,#7a1e18,#590907); color:var(--beige); padding:7px 9px; text-align:left; }
  .o-block-body td { padding:7px 9px; border-bottom:1px solid var(--border); vertical-align:top; }
  .o-block-body td:first-child { color:var(--accent); font-weight:700; }
  .ltr { direction:ltr; text-align:left; }

  .self-eval { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; padding-top:10px; margin-top:6px; border-top:1px dashed var(--border); }
  .eval-lbl { font-size:12.5px; color:var(--muted); font-weight:600; }
  .eval-btns { display:flex; gap:8px; flex-wrap:wrap; }
  .eval-btn { border:1px solid var(--border2); background:var(--card2); color:var(--text); font-family:'Cairo',sans-serif; font-size:12px; font-weight:700; padding:6px 14px; border-radius:8px; cursor:pointer; transition:all .2s; }
  .ok-btn:hover, .q-card.mastered .ok-btn { background:rgba(194,208,159,.22); border-color:#c2d09f; color:#c2d09f; }
  .rev-btn:hover, .q-card.needs-review .rev-btn { background:rgba(230,171,124,.22); border-color:#e6ab7c; color:#e6ab7c; }
  .empty-msg { text-align:center; padding:30px; color:var(--muted); font-size:14px; background:var(--card); border-radius:12px; border:1px dashed var(--border2); }

  /* Simulator */
  .sim-controls-card { background:linear-gradient(150deg,#33342d,#25261f); border:1px solid var(--border2); border-radius:14px; padding:20px; direction:rtl; margin-bottom:22px; }
  .sim-top { display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; margin-bottom:16px; }
  .sim-top h4 { font-size:17px; color:var(--beige); font-weight:800; margin-bottom:4px; }
  .sim-top p { font-size:13.5px; color:var(--muted); max-width:650px; }
  .sim-timer-box { background:var(--bg2); border:1px solid var(--border2); border-radius:12px; padding:10px 16px; text-align:center; min-width:150px; }
  .sim-clock { font-family:'JetBrains Mono',monospace; font-size:22px; font-weight:800; color:var(--beige); }
  .sim-timer-btns { display:flex; gap:6px; justify-content:center; margin-top:6px; }
  .sim-btn-sm { background:linear-gradient(135deg,#8a2a1f,#590907); color:var(--beige); border:none; border-radius:6px; font-family:'Cairo',sans-serif; font-size:11.5px; font-weight:700; padding:4px 10px; cursor:pointer; }
  .sim-btn-sm.sec { background:var(--card); border:1px solid var(--border2); }
  .sim-actions { display:flex; gap:10px; flex-wrap:wrap; }
  .draw-btn { background:linear-gradient(135deg,#8a2a1f,#590907); color:var(--beige); border:none; border-radius:10px; padding:11px 22px; font-family:'Cairo',sans-serif; font-size:14px; font-weight:800; cursor:pointer; box-shadow:0 6px 18px rgba(89,9,7,.3); }
  .draw-btn:hover { filter:brightness(1.1); transform:translateY(-1px); }
  .reveal-sim-btn { background:var(--card2); color:var(--beige); border:1px solid var(--border2); border-radius:10px; padding:11px 18px; font-family:'Cairo',sans-serif; font-size:13.5px; font-weight:700; cursor:pointer; }
  .sim-paper-area { margin-bottom:24px; }
  .sim-paper-banner { background:rgba(232,210,181,.06); border:1px dashed var(--border2); border-radius:10px; padding:10px 16px; margin-bottom:14px; direction:rtl; font-size:13.5px; color:var(--beige); font-weight:700; }

  .comm-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(290px,1fr)); gap:14px; direction:rtl; }
  .comm-card { background:linear-gradient(150deg,#33342d,#26271f); border:1px solid var(--border); border-radius:12px; padding:16px; }
  .comm-head { display:flex; align-items:center; gap:8px; margin-bottom:10px; padding-bottom:8px; border-bottom:1px solid var(--border); }
  .comm-num { font-family:'JetBrains Mono',monospace; font-size:11px; font-weight:700; background:linear-gradient(135deg,#8a2a1f,#590907); color:var(--beige); padding:3px 9px; border-radius:100px; }
  .comm-name { font-weight:800; font-size:14px; color:var(--beige); }
  .comm-qs { padding-right:20px; font-size:13.2px; line-height:1.75; color:var(--text); margin-bottom:10px; }
  .comm-note { font-size:12.5px; color:var(--muted); padding:7px 10px; border-radius:8px; background:rgba(232,210,181,.05); border:1px solid var(--border); }
  .quiz-title { font-size:19px; font-weight:900; margin:6px 0 12px; direction:rtl; color:var(--beige); }
  .hint { direction:rtl; color:var(--muted); font-size:13.5px; margin-bottom:14px; }
  @media(max-width:640px) { .q-header{padding:14px;gap:10px;} .q-body{padding:12px 14px;} .sim-top{flex-direction:column;align-items:stretch;} }
"""

TPL = f'''<!DOCTYPE html>
<html lang="ar" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(META["title"])}</title>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>{BASE_CSS}{EXTRA_CSS}</style>
<meta name="theme-color" content="#5c5e54">
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../../assets/theme.css?v=3">
<script src="../../assets/theme.js?v=3" defer></script>
</head>
<body>
<div class="fx-band" aria-hidden="true"></div>
<a class="fx-home" href="../../index.html" aria-label="PT Hub"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/></svg>PT Hub</a>
<header>
  <div class="header-badge">{esc(META["badge"])}</div>
  <h1>{esc(META["h1"])}</h1>
  <p class="subtitle">{esc(META["subtitle"])}</p>
  <div class="stats-bar">
    <div class="stat"><div class="stat-num">{len(STATIONS)}</div><div class="stat-label">لجان / وحدات</div></div>
    <div class="stat"><div class="stat-num">{TOTAL_Q}</div><div class="stat-label">سؤال مصفى</div></div>
    <div class="stat"><div class="stat-num">{HIGH_FREQ_Q}</div><div class="stat-label">متكرر جداً 🔥</div></div>
    <div class="stat"><div class="stat-num">{PRAC_Q}</div><div class="stat-label">عملي &amp; Cases</div></div>
    <div class="stat"><div class="stat-num" id="score-display">0/{TOTAL_Q}</div><div class="stat-label">اتقنتها ✓</div></div>
  </div>
</header>
<nav class="nav">{nav_html}</nav>
<main>
{''.join(sections_html)}
</main>
<script>
  const TOTAL = {TOTAL_Q};
  const ALL_QS = {json.dumps(ALL_QUESTIONS_JSON, ensure_ascii=False)};
  const STORAGE_KEY = 'pt_oral_state:' + location.pathname;
  let showAllMode = false;
  let filterState = {{}};
  let simSec = 240, simInterval = null, simRunning = false;

  function loadOralState() {{
    try {{ return JSON.parse(localStorage.getItem(STORAGE_KEY)) || {{}}; }} catch (e) {{ return {{}}; }}
  }}
  function saveOralState(st) {{
    try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(st)); }} catch (e) {{}}
  }}

  function showSection(id) {{
    document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    const sec = document.getElementById(id);
    if (sec) sec.classList.add('active');
    document.getElementById('btn-' + id)?.classList.add('active');
    const navEl = document.querySelector('.nav');
    if (navEl) window.scrollTo({{ top: navEl.offsetTop, behavior: 'smooth' }});
  }}

  function toggleOral(card) {{
    card.classList.toggle('open');
  }}

  function markOral(btn, ok) {{
    const card = btn.closest('.q-card');
    const qid = card.dataset.qid;
    card.classList.add('answered', 'open');
    card.classList.toggle('mastered', ok);
    card.classList.toggle('needs-review', !ok);
    const ws = card.querySelector('.wrong-selected');
    if (ws) ws.style.display = ok ? 'none' : 'none';
    const badge = document.getElementById('st-' + qid);
    if (badge) badge.textContent = ok ? '✓ متقن' : '↻ مراجعة';

    // Persist in localStorage
    const st = loadOralState();
    st[qid] = ok ? 'ok' : 'rev';
    saveOralState(st);

    // Sync compatibility with theme.js sidebar counter (if ok, leave no .wrong-selected inside; if rev, add .wrong-selected class to marker)
    const dummy = card.querySelector('.eval-lbl');
    if (dummy) dummy.classList.toggle('wrong-selected', !ok);

    updateScoreDisplay();
  }}

  function updateScoreDisplay() {{
    const mastered = document.querySelectorAll('.section:not(#sim) .q-card.mastered').length;
    const el = document.getElementById('score-display');
    if (el) el.textContent = mastered + '/' + TOTAL;
  }}

  function showAllAnswers() {{
    showAllMode = !showAllMode;
    document.body.classList.toggle('show-all-mode', showAllMode);
    document.querySelectorAll('.q-card').forEach(c => c.classList.toggle('open', showAllMode));
  }}

  function retest() {{
    showAllMode = false;
    document.body.classList.remove('show-all-mode');
    localStorage.removeItem(STORAGE_KEY);
    document.querySelectorAll('.q-card').forEach(c => {{
      c.classList.remove('answered', 'open', 'mastered', 'needs-review');
      const badge = document.getElementById('st-' + c.dataset.qid);
      if (badge) badge.textContent = '';
      c.querySelector('.eval-lbl')?.classList.remove('wrong-selected');
    }});
    updateScoreDisplay();
  }}

  function setFilter(sid, kind, btn) {{
    filterState[sid] = kind;
    const grp = btn.closest('.filter-pills');
    if (grp) grp.querySelectorAll('.fpill').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    filterStation(sid);
  }}

  function filterStation(sid) {{
    const sec = document.getElementById(sid);
    if (!sec) return;
    const qInput = sec.querySelector('.search-input');
    const term = (qInput ? qInput.value : '').trim().toLowerCase();
    const mode = filterState[sid] || 'all';
    let visible = 0;

    sec.querySelectorAll('.oral-card').forEach(card => {{
      const kind = card.dataset.kind;
      const hot = card.dataset.hot === '1';
      const isMastered = card.classList.contains('mastered');
      let matchMode = true;
      if (mode === 'hot') matchMode = hot;
      else if (mode === 'prac') matchMode = (kind === 'prac' || kind === 'case');
      else if (mode === 'oral') matchMode = (kind === 'oral');
      else if (mode === 'todo') matchMode = !isMastered;

      const matchText = !term || card.textContent.toLowerCase().includes(term);
      const show = matchMode && matchText;
      card.style.display = show ? '' : 'none';
      if (show) visible++;
    }});
    const empty = document.getElementById('empty-' + sid);
    if (empty) empty.style.display = visible === 0 ? 'block' : 'none';
  }}

  function drawExamPaper() {{
    const pracs = ALL_QS.filter(q => q.kind === 'prac' || q.kind === 'case');
    const orals = ALL_QS.filter(q => q.kind === 'oral');
    const pick = arr => arr[Math.floor(Math.random() * arr.length)];
    const picked = [];
    const usedIds = new Set();
    const usedStations = new Set();

    // 1. Pick 1 Practical / Case question
    if (pracs.length) {{
      const p = pick(pracs);
      picked.push(p);
      usedIds.add(p.id);
      usedStations.add(p.stationId);
    }}
    // 2. Pick 2 Oral questions from diverse stations if available
    const pool1 = orals.filter(q => !usedIds.has(q.id) && !usedStations.has(q.stationId));
    const q2 = pick(pool1.length ? pool1 : orals.filter(q => !usedIds.has(q.id)));
    if (q2) {{ picked.push(q2); usedIds.add(q2.id); usedStations.add(q2.stationId); }}

    const pool2 = orals.filter(q => !usedIds.has(q.id) && !usedStations.has(q.stationId));
    const q3 = pick(pool2.length ? pool2 : ALL_QS.filter(q => !usedIds.has(q.id)));
    if (q3) {{ picked.push(q3); usedIds.add(q3.id); }}

    // Extra hot question
    const hots = ALL_QS.filter(q => q.freq >= 4 && !usedIds.has(q.id));
    if (hots.length && picked.length < 4) {{
      picked.push(pick(hots));
    }}

    const area = document.getElementById('simPaperArea');
    area.innerHTML = '<div class="sim-paper-banner">📄 ورقتك المسحوبة — جاوب بصوت عالي الأول أو طبّق عملي قبل ما تفتح أي سؤال (' + picked.length + ' أسئلة من محطات متنوعة):</div>' +
      picked.map((item, idx) => {{
        const kLbl = item.kind === 'case' ? '🩺 حالة سريرية' : (item.kind === 'prac' ? '🛠️ عملي' : '🎙️ شفوي');
        return `<div class="q-card oral-card sim-card" onclick="toggleOral(this)">
          <div class="q-header">
            <div class="q-num">سؤال ${{idx + 1}}</div>
            <div class="q-main-head">
              <div class="o-badges">
                <span class="o-badge badge-hot">${{item.station}}</span>
                <span class="o-badge badge-prac">${{kLbl}}</span>
              </div>
              <div class="q-text">${{item.q}}</div>
              ${{item.ar_hint ? `<div class="o-hint">${{item.ar_hint}}</div>` : ''}}
            </div>
            <div class="q-toggle">▼</div>
          </div>
          <div class="q-body" onclick="event.stopPropagation()">
            <div class="o-block ans-block"><div class="o-block-title">🎙️ الإجابة النموذجية</div><div class="o-block-body">${{item.ans}}</div></div>
            ${{item.steps ? `<div class="o-block steps-block"><div class="o-block-title">🛠️ خطوات العملي والبارامترات</div><div class="o-block-body">${{item.steps}}</div></div>` : ''}}
            ${{item.trap ? `<div class="o-block trap-block"><div class="o-block-title">⚠️ متابعة وتريكة الدكتور</div><div class="o-block-body">${{item.trap}}</div></div>` : ''}}
          </div>
        </div>`;
      }}).join('');
  }}

  function revealSimAnswers() {{
    document.querySelectorAll('#simPaperArea .sim-card').forEach(c => c.classList.add('open'));
  }}

  function renderSimClock() {{
    const m = String(Math.floor(simSec / 60)).padStart(2, '0');
    const s = String(simSec % 60).padStart(2, '0');
    document.getElementById('simClock').textContent = m + ':' + s;
  }}

  function toggleSimTimer() {{
    const btn = document.getElementById('simTimerBtn');
    if (simRunning) {{
      clearInterval(simInterval);
      simRunning = false;
      btn.textContent = '▶ استكمل';
    }} else {{
      simRunning = true;
      btn.textContent = '⏸ إيقاف';
      simInterval = setInterval(() => {{
        if (simSec > 0) {{ simSec--; renderSimClock(); }}
        else {{
          clearInterval(simInterval); simRunning = false;
          btn.textContent = '⏰ انتهى الوقت';
        }}
      }}, 1000);
    }}
  }}

  function resetSimTimer() {{
    clearInterval(simInterval);
    simRunning = false;
    simSec = 240;
    renderSimClock();
    document.getElementById('simTimerBtn').textContent = '▶ ابدأ تايمر 4 د';
  }}

  document.addEventListener('DOMContentLoaded', () => {{
    // Restore saved state
    const st = loadOralState();
    Object.entries(st).forEach(([qid, val]) => {{
      const card = document.querySelector(`.q-card[data-qid="${{qid}}"]`);
      if (!card) return;
      const ok = val === 'ok';
      card.classList.add('answered', ok ? 'mastered' : 'needs-review');
      const badge = document.getElementById('st-' + qid);
      if (badge) badge.textContent = ok ? '✓ متقن' : '↻ مراجعة';
      card.querySelector('.eval-lbl')?.classList.toggle('wrong-selected', !ok);
    }});
    updateScoreDisplay();
    drawExamPaper();
  }});
</script>
</body>
</html>
'''

os.makedirs(os.path.dirname(os.path.abspath(OUT_PATH)), exist_ok=True)
with open(OUT_PATH, 'w', encoding='utf-8') as f:
    f.write(TPL)

print(f'Built {OUT_PATH} -> {len(STATIONS)} stations, {TOTAL_Q} unique questions ({HIGH_FREQ_Q} hot, {PRAC_Q} practical/case)')
