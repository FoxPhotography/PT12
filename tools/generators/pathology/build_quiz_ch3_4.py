# -*- coding: utf-8 -*-
"""
Builder for Pathology II — Chapter 3 & 4 Written Enumerate Quiz Survival Kit
Usage:
    python tools/generators/pathology/build_quiz_ch3_4.py year-3/pathology/quiz-ch3-4.html
"""

import html
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_quiz_ch3_4 import META, SUMMARY_TABS, QUESTION_TABS

esc = lambda s: html.escape(str(s), quote=False)

BASE_CSS = re.search(
    r'<style>(.*?)</style>',
    open(os.path.join(HERE, 'base_template.html'), encoding='utf8').read(),
    re.S,
).group(1)

EXTRA_CSS = """
  header { direction:rtl; padding:42px 18px 36px; }
  .header-badge { direction:rtl; letter-spacing:0; text-transform:none; margin-bottom:16px; }
  header h1 { direction:rtl; font-size:clamp(24px,4.3vw,40px); line-height:1.42 !important; letter-spacing:0 !important; padding:4px 0 10px; }
  .subtitle { direction:rtl; font-family:'Cairo',sans-serif !important; letter-spacing:0 !important; font-size:14.5px; line-height:1.85; color:#dcd1be; margin:6px auto 0; max-width:760px; }
  .stats-bar { direction:rtl; margin-top:22px; gap:36px; }
  .stat-label { letter-spacing:0; text-transform:none; font-size:12px; color:var(--muted); }

  .info-banner { background:linear-gradient(135deg,rgba(89,9,7,.55),rgba(43,44,38,.92)); border:1px solid var(--border2); border-right:4px solid #8c1a12; border-radius:12px; padding:14px 18px; font-size:14px; line-height:1.9; margin-bottom:22px; direction:rtl; }
  .info-banner b { color:var(--beige); }
  .info-banner code { font-family:'JetBrains Mono',monospace; font-size:12px; background:rgba(0,0,0,.3); padding:1px 6px; border-radius:4px; color:var(--accent); }
  .summary-box { margin-bottom:26px; }
  .summary-box > summary { cursor:pointer; list-style:none; font-weight:800; font-size:16px; padding:12px 18px; border-radius:12px; background:linear-gradient(135deg,#43443b,#2b2c26); border:1px solid var(--border2); }
  .summary-box > summary::-webkit-details-marker { display:none; }
  .summary-box[open] > summary { border-radius:12px 12px 0 0; }
  .summary { direction:rtl; }
  .summary-box .summary { border:1px solid var(--border2); border-top:none; border-radius:0 0 12px 12px; padding:16px; background:rgba(43,44,38,.55); }
  .summary .card { background:linear-gradient(150deg,#33342d,#26271f); border:1px solid var(--border); border-radius:12px; padding:16px 18px; margin-bottom:14px; font-size:14px; line-height:1.95; overflow-x:auto; }
  .summary h4 { font-size:16px; color:var(--beige); margin-bottom:8px; font-weight:800; }
  .summary ul, .summary ol { padding-right:20px; } .summary li { margin-bottom:4px; }
  .summary .ltr, .ltr { direction:ltr; text-align:left; }
  .summary ol.ltr, .summary ul.ltr { padding-left:22px; padding-right:0; }
  .summary b { color:var(--accent); }
  .summary .key { margin-top:10px; padding:10px 14px; border-radius:8px; background:linear-gradient(135deg,rgba(140,26,18,.35),rgba(89,9,7,.18)); border:1px solid rgba(240,147,127,.35); }
  .summary table { width:100%; border-collapse:collapse; margin:8px 0; font-size:13px; direction:ltr; text-align:left; min-width:520px; }
  .summary th { background:linear-gradient(135deg,#7a1e18,#590907); color:var(--beige); padding:8px 10px; text-align:left; font-weight:700; }
  .summary td { padding:8px 10px; border-bottom:1px solid var(--border); vertical-align:top; }
  .summary td:first-child { color:var(--accent); font-weight:700; }
  .summary table.rtl { direction:rtl; text-align:right; }
  .summary table.rtl th { text-align:right; }

  .w-card { background:linear-gradient(150deg,#33342d 0%,#25261f 100%); border:1px solid var(--border2); border-radius:14px; margin-bottom:12px; overflow:hidden; transition:border-color .2s, box-shadow .2s; }
  .w-card:hover { border-color:rgba(232,210,181,.36); }
  .w-card.is-hot { border-left:4px solid #c9473a; }
  .w-card.is-done { border-color:var(--ok-bd); }
  .w-card > summary { cursor:pointer; list-style:none; display:flex; gap:12px; align-items:flex-start; padding:16px 18px; direction:ltr; }
  .w-card > summary::-webkit-details-marker { display:none; }
  .w-card .q-num { flex-shrink:0; margin-top:2px; }
  .w-q { flex:1; font-weight:700; font-size:14.5px; line-height:1.55; color:var(--text); }
  .w-meta { display:flex; align-items:center; gap:8px; flex-shrink:0; flex-wrap:wrap; justify-content:flex-end; }
  .w-src { font-size:11px; font-weight:700; padding:3px 10px; border-radius:100px; background:linear-gradient(135deg,#8a2a1f,#590907); color:var(--beige); direction:rtl; white-space:nowrap; }
  .recall-btn { font-family:'Cairo',sans-serif; font-size:11px; font-weight:700; padding:3px 10px; border-radius:100px; border:1px solid var(--border2); background:var(--bg2); color:var(--muted); cursor:pointer; transition:all .2s; white-space:nowrap; }
  .recall-btn:hover { border-color:var(--ok-bd); color:var(--ok); }
  .w-card.is-done .recall-btn { background:var(--ok-bg); border-color:var(--ok-bd); color:var(--ok); }

  .w-ans { border-top:1px dashed var(--border2); padding:14px 18px 18px; direction:ltr; text-align:left; font-size:14px; line-height:1.85; }
  .w-lbl { font-weight:800; color:var(--beige); margin-bottom:8px; direction:rtl; text-align:right; font-size:13.5px; }
  .enum-list { padding-left:22px; margin:0; }
  .enum-list li { margin-bottom:5px; color:var(--text); }
  .enum-list b { color:var(--accent); }
  .mem-hook { margin-top:10px; padding:9px 13px; border-radius:8px; background:rgba(232,210,181,.06); border:1px solid var(--border); direction:rtl; text-align:right; font-size:13px; color:var(--ok); line-height:1.75; }
  .quiz-title { font-size:19px; font-weight:900; margin:6px 0 14px; direction:rtl; }
  @media(max-width:640px) {
    .w-card > summary { flex-wrap:wrap; padding:14px; }
    .w-meta { width:100%; justify-content:flex-start; }
  }
"""


def search_box(sec_id):
    return (
        f'<div class="search-wrap"><span class="search-icon">🔍</span>'
        f'<input class="search-input" placeholder="ابحث في الأسئلة أو النقط..." oninput="searchW(this.value,\'{sec_id}\')"></div>'
    )


def render_written_card(sec_id, idx, q_tuple):
    q_text, badge, points, hook = q_tuple
    uid = f"{sec_id}-{idx}"
    is_hot = "🔥" in badge
    pts_html = "".join(f"<li>{p}</li>" for p in points)
    hook_html = f'<div class="mem-hook">💡 <b>بصمجة سريعة:</b> {esc(hook)}</div>' if hook else ""
    return (
        f'<details class="w-card{" is-hot" if is_hot else ""}" data-qid="{uid}">'
        f'<summary><span class="q-num">W{idx}</span><span class="w-q">{esc(q_text)}</span>'
        f'<span class="w-meta"><span class="w-src">{esc(badge)}</span>'
        f'<button type="button" class="recall-btn" onclick="toggleDone(event,\'{uid}\')">○ حفظته</button></span></summary>'
        f'<div class="w-ans"><div class="w-lbl">✍️ النقط المطلوبة في الورقة (Enumerate):</div>'
        f'<ol class="enum-list">{pts_html}</ol>{hook_html}</div></details>'
    )


sections = []
nav_items = []

for idx, (tid, title, short, icon, source, summary_html) in enumerate(SUMMARY_TABS):
    active_cls = " active" if idx == 0 else ""
    sec = (
        f'<div class="section{active_cls}" id="{tid}">'
        f'<div class="lec-banner"><div class="lec-icon">{icon}</div>'
        f'<div><div class="lec-title">{esc(title)}</div>'
        f'<div class="lec-sub">{esc(source)}</div></div></div>'
        f'<details class="summary-box" open><summary>📖 الملخص السريع</summary>'
        f'<div class="summary">{summary_html}</div></details></div>'
    )
    sections.append(sec)
    nav_items.append((tid, f"{icon} {short}", idx == 0))

total_qs = 0
for tid, title, short, icon, desc, q_list in QUESTION_TABS:
    total_qs += len(q_list)
    cards_html = "".join(render_written_card(tid, i, q) for i, q in enumerate(q_list, 1))
    sec = (
        f'<div class="section" id="{tid}">'
        f'<div class="info-banner"><b>{esc(title)}</b><br>{esc(desc)}<br>'
        f'<span style="color:var(--sage);font-size:12.5px">دوس على أي سؤال عشان تشوف نقط الإجابة، وعلّم على <b>حفظته</b> عشان تتابع اللي خلصته.</span></div>'
        f'{search_box(tid)}'
        f'<div class="topic-group"><div class="topic-header"><div class="topic-icon">{len(q_list):02d}</div>'
        f'<div class="topic-title">{esc(short)}</div><div class="topic-count">{len(q_list)} سؤال Enumerate</div></div>'
        f'{cards_html}</div></div>'
    )
    sections.append(sec)
    nav_items.append((tid, f"{icon} {short}", False))

nav_html = (
    '<a href="../../index.html" class="nav-btn">🔙 الرئيسية</a>'
    + "".join(
        f'<button class="nav-btn{" active" if is_act else ""}" onclick="showSection(\'{sid}\')" id="btn-{sid}">{esc(lbl)}</button>'
        for sid, lbl, is_act in nav_items
    )
    + '<button class="nav-btn" onclick="showAllAnswers()">👁️ فتح كل الإجابات</button>'
    + '<button class="nav-btn" onclick="retest()">🙈 إخفاء الإجابات</button>'
)

HTML = f"""<!DOCTYPE html>
<html lang="ar" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(META['title'])}</title>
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
  <div class="header-badge">{esc(META['badge'])}</div>
  <h1>{esc(META['h1'])}</h1>
  <p class="subtitle">{esc(META['subtitle'])}</p>
  <div class="stats-bar">
    <div class="stat"><div class="stat-num">2</div><div class="stat-label">شابتر (3 &amp; 4)</div></div>
    <div class="stat"><div class="stat-num">{total_qs}</div><div class="stat-label">سؤال Enumerate</div></div>
    <div class="stat"><div class="stat-num" id="done-display">0/{total_qs}</div><div class="stat-label">تم حفظه</div></div>
  </div>
</header>
<nav class="nav">{nav_html}</nav>
<main>
{''.join(sections)}
</main>
<script>
  const STORE_KEY = 'pthub:patho:ch3_4:done';
  const TOTAL_W = {total_qs};
  let doneMap = {{}};
  try {{ doneMap = JSON.parse(localStorage.getItem(STORE_KEY)) || {{}}; }} catch (e) {{}}

  function syncDoneUI() {{
    let count = 0;
    document.querySelectorAll('.w-card').forEach(card => {{
      const qid = card.dataset.qid;
      const btn = card.querySelector('.recall-btn');
      const ok = !!doneMap[qid];
      card.classList.toggle('is-done', ok);
      if (btn) btn.textContent = ok ? '✓ حفظته' : '○ حفظته';
      if (ok) count++;
    }});
    const el = document.getElementById('done-display');
    if (el) el.textContent = count + '/' + TOTAL_W;
  }}

  function toggleDone(e, qid) {{
    e.stopPropagation();
    e.preventDefault();
    doneMap[qid] = !doneMap[qid];
    if (!doneMap[qid]) delete doneMap[qid];
    try {{ localStorage.setItem(STORE_KEY, JSON.stringify(doneMap)); }} catch (err) {{}}
    syncDoneUI();
  }}

  function showSection(id) {{
    document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.getElementById(id)?.classList.add('active');
    document.getElementById('btn-' + id)?.classList.add('active');
    const navEl = document.querySelector('.nav');
    if (navEl) window.scrollTo({{top: navEl.offsetTop, behavior: 'smooth'}});
  }}

  function showAllAnswers() {{
    document.querySelectorAll('.w-card').forEach(c => c.setAttribute('open', ''));
  }}

  function retest() {{
    document.querySelectorAll('.w-card').forEach(c => c.removeAttribute('open'));
  }}

  function searchW(val, sec) {{
    const v = val.trim().toLowerCase();
    document.querySelectorAll('#' + sec + ' .w-card').forEach(card => {{
      card.style.display = (!v || card.textContent.toLowerCase().includes(v)) ? '' : 'none';
    }});
  }}

  syncDoneUI();
</script>
</body>
</html>
"""

out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'year-3', 'pathology', 'quiz-ch3-4.html')
out_path = os.path.abspath(out_path)
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, 'w', encoding='utf8') as f:
    f.write(HTML)
print(f"Generated {total_qs} Enumerate questions -> {out_path}")
