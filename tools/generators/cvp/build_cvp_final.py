# -*- coding: utf-8 -*-
"""
Builds the PUBLIC CVP Physical Therapy (Dr. Mahmoud Labib) Final Exam Guide:
  Output: public/year-3/cvp/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/cvp/final

Also upserts 1 top-level exam entry in public/data/search-index.json
and asserts zero fox- hits in search-index.json and catalog.ts.
"""

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
THERA_BUILDER = os.path.join(REPO_ROOT, 'tools', 'generators', 'thera', 'build_thera_final.py')
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'cvp', 'final.html')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')
CATALOG_TS = os.path.join(REPO_ROOT, 'src', 'data', 'catalog.ts')

sys.path.insert(0, SCRIPT_DIR)
from data_cvp_final import (  # noqa: E402
    MCQ_ITEMS,
    WRITTEN_QUESTIONS,
    PREDICTED_EXAM,
    TUHDIDAT_61,
    CASES_TABLE,
    FLASHCARDS,
)


def extract_css():
    with open(THERA_BUILDER, 'r', encoding='utf-8') as f:
        src = f.read()
    m = re.search(r'<style>(.*?)</style>', src, re.S)
    if not m:
        raise RuntimeError('Could not extract <style> block from build_thera_final.py')
    return m.group(1).replace('{{', '{').replace('}}', '}')


def render_html(mcqs, written, stats, css):
    payload = {
        'mcqs': mcqs,
        'written': written,
        'predicted': PREDICTED_EXAM,
        'tuhdidat': [{'group': g, 'items': pts} for g, pts in TUHDIDAT_61],
        'casesTable': CASES_TABLE,
        'flashcards': [
            {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
            for f in FLASHCARDS
        ],
        'stats': stats,
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    extra_css = """
    @media (min-width: 680px) { .teaser-row-3 { grid-template-columns: repeat(3, 1fr); } }
    /* BiDi & Inline Code Polish */
    .en-run {
      unicode-bidi: isolate; direction: ltr; display: inline;
      font-family: 'Inter', system-ui, sans-serif; font-size: 0.94em; font-weight: 600;
      font-variant-numeric: tabular-nums; letter-spacing: 0.01em;
    }
    .ar-run {
      unicode-bidi: isolate; direction: rtl; display: inline;
      font-family: 'Cairo', system-ui, sans-serif; font-weight: 700; color: var(--amber);
    }
    code {
      direction: ltr; unicode-bidi: isolate; display: inline-block;
      font-family: 'Inter', ui-monospace, SFMono-Regular, monospace;
      font-size: 0.88em; font-weight: 600;
      background: rgba(251, 230, 206, 0.09); border: 1px solid rgba(251, 230, 206, 0.18);
      color: var(--cream); padding: 1px 6px; border-radius: 6px; line-height: 1.45;
    }
    .num-pill, .sb-count, .stat-num, .counter-pill {
      font-variant-numeric: tabular-nums; unicode-bidi: isolate;
    }
    .hook, .fix-note {
      font-size: 12.6px; line-height: 1.72; padding: 8px 11px; overflow-wrap: anywhere;
    }
    .q-text, .cram-ans, .quiz-opt { overflow-wrap: anywhere; line-height: 1.55; }
    .bp-list li { line-height: 1.78; margin-bottom: 6px; }
    .intro-sub { line-height: 1.72; }
    .panel-sub { line-height: 1.72; }

    /* Written Cards & Structured Mnemonics */
    .wr-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 14px 15px; display: flex; flex-direction: column; gap: 10px;
    }
    .wr-head { display: flex; flex-direction: column; gap: 7px; }
    .wr-title {
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      font-size: 14.5px; font-weight: 700; color: var(--cream); margin: 0; line-height: 1.45;
      min-width: 0; overflow-wrap: anywhere;
    }
    .wr-mnems-wrap { display: flex; flex-direction: column; gap: 8px; }
    .wr-mnem {
      background: linear-gradient(135deg, rgba(138, 42, 31, 0.24), rgba(44, 41, 36, 0.92));
      border: 1px solid rgba(234, 184, 108, 0.36);
      border-right: 3px solid var(--amber);
      border-radius: 12px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .mnem-top { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
    .mnem-tag {
      font-size: 10.8px; font-weight: 800; color: var(--amber);
      background: rgba(234, 184, 108, 0.14); border: 1px solid rgba(234, 184, 108, 0.32);
      padding: 2px 8px; border-radius: 99px;
    }
    .mnem-phrase {
      font-size: 14.5px; font-weight: 800; color: #fff2de; line-height: 1.65;
    }
    .mnem-map { display: flex; flex-wrap: wrap; gap: 6px; direction: rtl; }
    .mnem-chip {
      display: inline-flex; align-items: center; gap: 6px; direction: rtl;
      background: rgba(25, 24, 21, 0.72); border: 1px solid rgba(251, 230, 206, 0.16);
      border-radius: 9px; padding: 4px 8px; max-width: 100%;
    }
    .mnem-ar {
      min-width: 22px; height: 22px; padding: 0 5px; border-radius: 6px;
      display: inline-grid; place-items: center; flex-shrink: 0;
      background: rgba(234, 184, 108, 0.22); border: 1px solid rgba(234, 184, 108, 0.45);
      color: #ffe3ab; font-size: 12px; font-weight: 800; line-height: 1;
    }
    .mnem-en {
      direction: ltr; unicode-bidi: isolate; text-align: left;
      font-family: 'Inter', system-ui, sans-serif; font-size: 12px; font-weight: 600;
      color: #f4ece0; line-height: 1.38; overflow-wrap: anywhere;
    }
    .wr-body {
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      font-size: 13.4px; color: var(--text); line-height: 1.65; overflow-wrap: anywhere;
    }
    .wr-body b { color: var(--cream); }
    .wr-body ul, .wr-body ol { margin: 5px 0; padding-left: 19px; }
    .wr-body li { margin-bottom: 4px; }
    .wr-body p { margin: 5px 0; }
    .tbl-wrap {
      width: 100%; overflow-x: auto; border: 1px solid var(--border-soft);
      border-radius: 10px; margin: 6px 0; -webkit-overflow-scrolling: touch;
    }
    .wr-body table {
      width: 100%; display: table; border-collapse: collapse; margin: 0;
      font-size: 12.4px; min-width: 420px;
    }
    .wr-body th, .wr-body td {
      border: 1px solid var(--border-soft); padding: 6px 8px; text-align: left; vertical-align: top;
    }
    .wr-body th { background: rgba(255,255,255,0.06); color: var(--cream); font-weight: 700; }
    .wr-tip {
      font-size: 12.3px; color: #ece3d4; line-height: 1.7;
      border-right: 3px solid var(--amber); background: rgba(234,184,108,0.08);
      border-radius: 6px; padding: 7px 10px; overflow-wrap: anywhere;
    }
    .wr-hide-btn {
      border: 1px dashed rgba(251, 230, 206, 0.34); background: rgba(255,255,255,0.03); color: var(--cream);
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 9px 12px; border-radius: 10px; cursor: pointer; text-align: center;
    }
    .wr-hide-btn:hover { background: rgba(255,255,255,0.07); }
    .sec-banner {
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
      background: linear-gradient(135deg, rgba(138,42,31,0.28), rgba(34,32,28,0.96));
      border: 1px solid rgba(251,230,206,0.22); border-radius: 12px; padding: 10px 13px; margin-top: 6px;
    }
    .sec-banner h2 {
      margin: 0; direction: ltr; text-align: left;
      font-family: 'Inter', system-ui, sans-serif; font-size: 13.8px; font-weight: 800; color: var(--cream);
    }
    .chk-grid { display: grid; grid-template-columns: 1fr; gap: 10px; }
    @media (min-width: 720px) { .chk-grid { grid-template-columns: repeat(2, 1fr); } }
    .chk-card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px; }
    .chk-card h3 { margin: 0 0 8px; font-size: 13.5px; font-weight: 800; color: var(--amber); }
    .chk-item {
      display: flex; align-items: flex-start; gap: 8px; width: 100%; text-align: left; direction: ltr;
      background: transparent; border: 1px solid transparent; border-radius: 8px; padding: 4px 6px;
      color: var(--text); font-family: 'Inter', system-ui, sans-serif; font-size: 12.2px; cursor: pointer; line-height: 1.5;
    }
    .chk-item:hover { background: rgba(255,255,255,0.04); }
    .chk-box { width: 16px; height: 16px; border-radius: 4px; border: 1px solid rgba(251,230,206,0.35); display: grid; place-items: center; font-size: 11px; flex-shrink: 0; margin-top: 2px; }
    .chk-item.is-done { color: var(--green); text-decoration: line-through; opacity: 0.85; }
    .chk-item.is-done .chk-box { background: var(--green); border-color: var(--green); color: #191815; font-weight: 900; }
    .karv-box {
      background: rgba(142,197,252,0.1); border: 1px solid rgba(142,197,252,0.35);
      border-radius: 11px; padding: 10px 13px; font-size: 12.6px; color: var(--cream); line-height: 1.78;
    }
    /* Fix 3D Flashcard Overlap (CSS Grid Stacking) */
    .mc-scene { min-height: 0; }
    .mc-card-3d { display: grid; grid-template-columns: 1fr; min-height: 225px; }
    .mc-face { grid-area: 1 / 1; position: relative; inset: auto; min-height: 225px; height: auto; }
    .mc-grid .mc-scene { min-height: 0; }
    .mc-grid .mc-card-3d, .mc-grid .mc-face { min-height: 195px; height: auto; }
    .mc-face-q { line-height: 1.65; }
    .mc-q-inner { display: block; width: 100%; text-align: center; }
    .mc-note { font-size: 12px; line-height: 1.65; }
    """

    template = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>باطنة علاج طبيعي — الفاينل المتوقع وبنك د. لبيب | pivot</title>
  <meta name="description" content="تحليل امتحانات د. محمود لبيب (PT9 · PT10 · PT11 · PT12)، نموذج امتحان متوقع 50 درجة (30 MCQ + 5 ريتن)، __WRITTEN__ سؤال ريتن بتحشيشات مصرية، بنك __MCQS__ سؤال MCQ، وتحديدات الـ 61 نقطة." />
  <meta property="og:title" content="باطنة علاج طبيعي — الفاينل المتوقع وبنك د. لبيب | pivot" />
  <meta property="og:description" content="نموذج متوقع 50 درجة + __WRITTEN__ سؤال ريتن بالتحشيشة + __MCQS__ MCQ من PT10 وPT11 وكتاب PT12." />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>__CSS____EXTRA_CSS__</style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>باطنة علاج طبيعي — الفاينل (د. لبيب)</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/cvp/oral">العملي والشفوي</a>
          <a class="back-pill" href="/year-3/cvp/midterm">الميد</a>
          <a class="back-pill" href="/">الرئيسية</a>
          <span class="counter-pill" id="savedCounter">حفظت <bdi dir="ltr" class="en-run">0 / __MCQS__</bdi></span>
        </div>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
      <div class="controls-row">
        <div class="mode-switch" role="tablist">
          <button class="mode-btn is-active" id="modeCram" type="button">حفظ سريع</button>
          <button class="mode-btn" id="modeQuiz" type="button">اختبر نفسك</button>
        </div>
        <div class="search-box">
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو سؤال (COPD, ECG, Karvonen, PAD, ABI...)" autocomplete="off" />
        </div>
      </div>
    </div>
  </header>

  <div class="drawer-scrim" id="drawerScrim"></div>

  <div class="shell">
    <aside class="sidebar" id="filtersStrip" aria-label="الأقسام والفلاتر">
      <div class="sb-close-row">
        <span class="sb-title">الأقسام</span>
        <button class="sb-close-btn" id="closeDrawer" type="button" aria-label="إغلاق القائمة">✕</button>
      </div>

      <div class="sb-group">
        <div class="sb-kicker">الامتحان وتحليل الامتحانات</div>
        <button class="sb-item is-active" data-filter="predicted" type="button"><span>النموذج المتوقع (50 درجة)</span><span class="sb-count" dir="ltr">30+5</span></button>
        <button class="sb-item sb-item-blue" data-filter="blueprint" type="button"><span>تحليل امتحانات د. لبيب</span><span class="sb-count">تحليل</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">الريتن المرتب بالأهمية (__WRITTEN__)</div>
        <button class="sb-item sb-item-mc" data-filter="written_all" type="button"><span>كل أسئلة الريتن</span><span class="sb-count">__WRITTEN__</span></button>
        <button class="sb-item" data-filter="written_t1" type="button"><span>الأولوية القصوى</span><span class="sb-count">__WT1__</span></button>
        <button class="sb-item" data-filter="written_past" type="button"><span>الريتن الفعلي (PT10 · PT11)</span><span class="sb-count">__WPAST__</span></button>
        <button class="sb-item" data-filter="written_pt12" type="button"><span>كتاب PT12 (Arterial · Venous)</span><span class="sb-count">__WPT12__</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">بنك الـ MCQ الكامل (__MCQS__)</div>
        <button class="sb-item" data-filter="mcq_all" type="button"><span>كل أسئلة الـ MCQ</span><span class="sb-count">__MCQS__</span></button>
        <button class="sb-item sb-item-blue" data-filter="mcq_pt11" type="button"><span>امتحان PT11 الفعلي</span><span class="sb-count">__MPT11__</span></button>
        <button class="sb-item" data-filter="mcq_pt10" type="button"><span>امتحان PT10 الفعلي</span><span class="sb-count">__MPT10__</span></button>
        <button class="sb-item" data-filter="mcq_pt12" type="button"><span>إضافات كتاب PT12</span><span class="sb-count">__MPT12__</span></button>
        <button class="sb-item" data-filter="mcq_fixes" type="button"><span>فيها تعديل</span><span class="sb-count">__MFIX__</span></button>
        <button class="sb-item" data-filter="mcq_unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">المراجعة السريعة</div>
        <button class="sb-item sb-item-true" data-filter="tuhdidat" type="button"><span>تحديدات د. لبيب + جدول الحالات</span><span class="sb-count">61</span></button>
        <button class="sb-item sb-item-mc" data-filter="cards" type="button"><span>كاردات سريعة</span><span class="sb-count">__CARDS__</span></button>
      </div>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">باطنة علاج طبيعي (د. محمود لبيب) — النموذج المتوقع والريتن المرتب</div>
        <p class="intro-sub">
          مقارنة فعلية بين <bdi dir="ltr" class="en-run">PT9 · PT10 · PT11</bdi> وكتاب <bdi dir="ltr" class="en-run">PT12</bdi>: في فاينل <bdi dir="ltr" class="en-run">PT11</bdi> كل الـ <bdi dir="ltr" class="en-run">30 MCQ</bdi> تقريباً اتكرروا بالنص من <bdi dir="ltr" class="en-run">PT10</bdi>، والـ <b>5 أسئلة ريتن</b> جم كلهم من بنك الـ <bdi dir="ltr" class="en-run">31</bdi> سؤال.
          هنا النموذج المتوقع (<b>50 درجة</b>) + <b>__WRITTEN__ سؤال ريتن</b> مرتبين من الأقوى للأقل بتحشيشات مصرية + <bdi dir="ltr" class="en-run">__MCQS__ MCQ</bdi> متراجعين ومتصححين.
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num" dir="ltr">30 + 5</div><div class="stat-lbl">النموذج المتوقع</div></div>
          <div class="stat-box"><div class="stat-num">__WRITTEN__</div><div class="stat-lbl">سؤال ريتن</div></div>
          <div class="stat-box"><div class="stat-num">__MCQS__</div><div class="stat-lbl">سؤال MCQ</div></div>
          <div class="stat-box"><div class="stat-num">61</div><div class="stat-lbl">تحديدات رسمية</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);line-height:1.78;">
          <b>تنبيه مهم لـ <bdi dir="ltr" class="en-run">PT12</bdi>:</b> <bdi dir="ltr" class="en-run">Medical treatment · Chest X-ray</bdi> (الأدوية والأشعة) <b>ملغيين</b>، وتحديدات دفعتنا الرسمية لسه مانزلتش على الجروب (لحد 30 ديسمبر <bdi dir="ltr" class="en-run">5</bdi> م) — أول ما تنزل هنعدّل الترتيب عليها فوراً. وخد آلة حاسبة معاك عشان مسألة <bdi dir="ltr" class="en-run">Karvonen</bdi> (<code>RHR + % × (MHR − RHR)</code>).
        </div>
        <div class="teaser-row teaser-row-3">
          <button class="teaser-btn t-blue" id="openBlueprint" type="button">
            <span>تحليل امتحانات د. لبيب (<bdi dir="ltr" class="en-run">PT9–PT12</bdi>)</span><span>افتحه ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openWrittenT1" type="button">
            <span>أهم __WT1__ أسئلة ريتن بالتحشيشة</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-green" id="openTuhdidat" type="button">
            <span>تحديدات الـ 61 نقطة + جدول الحالات</span><span>افتحها ←</span>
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

  <script id="payload" type="application/json">__DATA_JSON__</script>
  <script>
    (function () {
      const DATA = JSON.parse(document.getElementById('payload').textContent);
      const STORE_KEY = 'pt12_cvp_pt_final_v1';
      let state = { saved: {}, quiz: {}, wrongFirst: {}, chk: {}, mode: 'cram', filter: 'predicted', q: '' };
      try {
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') {
            state.saved = parsed.saved || {};
            state.chk = parsed.chk || {};
          }
        }
      } catch (e) {}

      const expandedOpts = {};
      const flippedCard = {};
      const wrRevealed = {};
      let wrRecallMode = false;
      let cardCat = 'all';
      let cardView = 'deck';
      let cardIdx = 0;
      let cardOrder = DATA.flashcards.map((_, i) => i);
      const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

      function persist() {
        try { localStorage.setItem(STORE_KEY, JSON.stringify({ saved: state.saved, chk: state.chk })); } catch (e) {}
      }
      function esc(s) {
        return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      }
      function bidiEsc(s) {
        const str = String(s || '');
        const re = /[A-Za-z0-9<>≤≥±↑↓#%+αβ][A-Za-z0-9\\s.,/:;+\\-–—−×÷=%°'’"()<>≤≥±↑↓→#&αβ]*/g;
        let out = '';
        let last = 0;
        let m;
        while ((m = re.exec(str)) !== null) {
          let seg = m[0];
          let start = m.index;
          let prev = null;
          while (seg !== prev) {
            prev = seg;
            seg = seg.replace(/[\\s.,;:!؟،/÷×=→+\\-–—−]+$/, '');
            while (seg.endsWith(')')) {
              const opens = (seg.match(/\\(/g) || []).length;
              const closes = (seg.match(/\\)/g) || []).length;
              if (closes > opens) seg = seg.slice(0, -1);
              else break;
            }
            while (seg.endsWith('(')) {
              const opens = (seg.match(/\\(/g) || []).length;
              const closes = (seg.match(/\\)/g) || []).length;
              if (opens > closes) seg = seg.slice(0, -1);
              else break;
            }
            while (seg.startsWith('(')) {
              const opens = (seg.match(/\\(/g) || []).length;
              const closes = (seg.match(/\\)/g) || []).length;
              if (opens > closes) { seg = seg.slice(1); start++; }
              else break;
            }
            while (seg.startsWith(')')) {
              const opens = (seg.match(/\\(/g) || []).length;
              const closes = (seg.match(/\\)/g) || []).length;
              if (closes > opens) { seg = seg.slice(1); start++; }
              else break;
            }
          }
          if (!seg || !/[A-Za-z0-9]/.test(seg)) continue;
          out += esc(str.slice(last, start));
          out += `<bdi dir="ltr" class="en-run">${esc(seg)}</bdi>`;
          last = start + seg.length;
        }
        out += esc(str.slice(last));
        return out;
      }
      function wrapArabicInLtr(s) {
        const str = String(s || '');
        const re = /[\\u0600-\\u06FF][\\u0600-\\u06FF\\s0-9،؛؟!.\\-–—]*/g;
        let out = '';
        let last = 0;
        let m;
        while ((m = re.exec(str)) !== null) {
          const seg = m[0].replace(/\\s+$/, '');
          out += esc(str.slice(last, m.index));
          out += `<bdi dir="rtl" class="ar-run">${esc(seg)}</bdi>`;
          last = m.index + seg.length;
        }
        out += esc(str.slice(last));
        return out;
      }
      function updateProgress() {
        let done = 0;
        for (const it of DATA.mcqs) if (state.saved[it.uid]) done++;
        const total = DATA.mcqs.length;
        document.getElementById('savedCounter').innerHTML = `حفظت <bdi dir="ltr" class="en-run">${done} / ${total}</bdi>`;
        document.getElementById('progFill').style.width = `${Math.round((done / total) * 100)}%`;
      }
      function badgeClass(k) {
        if (k === 'hot') return 'pill-hot';
        if (k === 'amber') return 'pill-amber';
        if (k === 'new') return 'pill-new';
        return 'pill-muted';
      }

      function renderBlueprint() {
        return `
          <div class="panel-box" style="border-color:rgba(234,184,108,0.48);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
            <h2 class="panel-title" style="color:var(--amber);">تحليل نمط امتحانات د. محمود لبيب (<bdi dir="ltr" class="en-run">PT9–PT12</bdi>)</h2>
            <ul class="bp-list">
              <li><b>تكرار كبير للـ <bdi dir="ltr" class="en-run">MCQ</bdi> بين الدفعات (<bdi dir="ltr" class="en-run">PT10</bdi> و<bdi dir="ltr" class="en-run">PT11</bdi>):</b> تقريباً كل أسئلة <bdi dir="ltr" class="en-run">PT11 (30 MCQ)</bdi> اتكررت بالنص من <bdi dir="ltr" class="en-run">PT10</bdi> — حتى بنفس الأخطاء المطبعية (<code>Burrell</code> · <code>Pigon</code> · <code>theractomy</code> · ونفس الاختيار المتكرر <code>Cardioplegic solution</code>).</li>
              <li><b>توزيع الـ <bdi dir="ltr" class="en-run">30 MCQ</bdi> في <bdi dir="ltr" class="en-run">PT11</bdi>:</b> <b>7</b> <bdi dir="ltr" class="en-run">ECG &amp; Pacemakers</bdi> · <b>7</b> <bdi dir="ltr" class="en-run">Chest</bdi> (أحجام/أعراض/بلغم/<bdi dir="ltr" class="en-run">COPD</bdi>) · <b>5</b> <bdi dir="ltr" class="en-run">Cardio symptoms / Angina / Edema</bdi> · <b>4</b> <bdi dir="ltr" class="en-run">Open heart &amp; incisions</bdi> · <b>4</b> <bdi dir="ltr" class="en-run">Rehab / Stress test</bdi> · <b>1</b> <bdi dir="ltr" class="en-run">Haemoptysis</bdi> + <b>1</b> <bdi dir="ltr" class="en-run">Cough</bdi> + <b>1</b> <bdi dir="ltr" class="en-run">Pulmonary pump</bdi>.</li>
              <li><b>الريتن جاي مباشرة من بنك الـ <bdi dir="ltr" class="en-run">31</bdi> سؤال:</b> في <bdi dir="ltr" class="en-run">PT11</bdi> جاب <b>5 أسئلة بـ 20 درجة</b> (4 درجات للسؤال) — الـ 5 كلهم جُم بالنص من <code>CVP Written Questions.pdf</code> (<bdi dir="ltr" class="en-run">Asthma · COPD · Pleural effusion · Pneumonia &amp; Abscess · Exercise CI</bdi>)، واتنين منهم (<bdi dir="ltr" class="en-run">COPD · Exercise CI</bdi>) هما نفس السؤالين اللي جم في <bdi dir="ltr" class="en-run">PT10</bdi>.</li>
              <li><b>نقاط وفخاخ متكررة في الامتحانات:</b> بيعكس أرقام <bdi dir="ltr" class="en-run">SA</bdi> و<bdi dir="ltr" class="en-run">AV</bdi> في سؤال <code>Pacemakers of the heart</code> (الصح <code>C: Ventricular 20–45</code>)، ويحط أسئلة حسابية/أرقام من المحاضرات زي <code>Karvonen</code> و<code>Day 2/3/6</code> و<code>BP &gt;220/110</code>.</li>
              <li><b>أبرز فرق في <bdi dir="ltr" class="en-run">PT12</bdi>:</b> كتاب <bdi dir="ltr" class="en-run">PT12</bdi> الجديد فيه شابترين كاملين جداد (<bdi dir="ltr" class="en-run">Arterial Disease</bdi> ص78–89 + <bdi dir="ltr" class="en-run">Venous Disorders</bdi> ص90–95) ود. دعاء نزلت سلايد <bdi dir="ltr" class="en-run">Arterial</bdi> كآخر محاضرة — فلازم تتوقع منهم سؤال <bdi dir="ltr" class="en-run">MCQ</bdi> أو ريتن.</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">مقارنة الامتحانات السابقة (<bdi dir="ltr" class="en-run">PT7 → PT12</bdi>)</h2>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead><tr><th>الدفعة</th><th>الشكل والدرجات</th><th>أهم الملاحظات</th></tr></thead>
                <tbody>
                  <tr><td><b><bdi dir="ltr" class="en-run">PT7 / PT8</bdi></b></td><td><bdi dir="ltr" class="en-run">100 Objective (MCQ + T/F)</bdi></td><td>موقعة <code>Best wishes Dr. Mahmoud Labib</code></td></tr>
                  <tr><td><b><bdi dir="ltr" class="en-run">PT9</bdi></b></td><td><bdi dir="ltr" class="en-run">MCQ + T/F</bdi> (من التحديدات)</td><td>نزل <b>61 نقطة تحديدات</b> — الطلاب أكدوا الامتحان مخرجش منها</td></tr>
                  <tr><td><b><bdi dir="ltr" class="en-run">PT10 (5/1/2025)</bdi></b></td><td><bdi dir="ltr" class="en-run">75 MCQ + 2 Written</bdi></td><td>الريتن: <bdi dir="ltr" class="en-run">Exercise CI · COPD (causes + PT)</bdi> + مسألة <bdi dir="ltr" class="en-run">Karvonen</bdi></td></tr>
                  <tr style="background:rgba(194,208,159,0.14);"><td><b><bdi dir="ltr" class="en-run">PT11 (17/1/2026)</bdi></b></td><td><bdi dir="ltr" class="en-run">30 MCQ (30) + 5 Written (20)</bdi></td><td><b>50 درجة:</b> نفس <bdi dir="ltr" class="en-run">PT10</bdi> بالنص + 5 ريتن من بنك الـ 31 سؤال</td></tr>
                  <tr style="background:rgba(142,197,252,0.12);"><td><b><bdi dir="ltr" class="en-run">PT12</bdi> (متوقع)</b></td><td><bdi dir="ltr" class="en-run">30 MCQ + 5 Short Notes</bdi></td><td>الـ <bdi dir="ltr" class="en-run">Medical tx</bdi> و<bdi dir="ltr" class="en-run">X-ray</bdi> ملغيين · مضاف <bdi dir="ltr" class="en-run">Arterial · Venous</bdi> في الكتاب</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">أخطاء كانت في ورق طلاب <bdi dir="ltr" class="en-run">PT10</bdi> (اتصلّحت هنا)</h2>
            <ul class="bp-list">
              <li><code>P-QRS-T</code> = <bdi dir="ltr" class="en-run">One cardiac cycle</bdi> (مش <bdi dir="ltr" class="en-run">QT interval</bdi>).</li>
              <li><code>RR interval</code> = <bdi dir="ltr" class="en-run">Time between two successive heart beats</bdi> (مش <bdi dir="ltr" class="en-run">AV delay</bdi> — ده <bdi dir="ltr" class="en-run">PR interval</bdi>).</li>
              <li><code>Benefits of exercise</code> = <bdi dir="ltr" class="en-run">↓ LDL and cholesterol</bdi> (مش <bdi dir="ltr" class="en-run">None of them</bdi>).</li>
              <li><code>Cardiac edema decreased by</code> = <bdi dir="ltr" class="en-run">Elevation</bdi> (مش <bdi dir="ltr" class="en-run">None of them</bdi>).</li>
              <li><code>Excessive BP rise</code>: <bdi dir="ltr" class="en-run">Diastole &gt;110 (#25=D)</bdi> · <bdi dir="ltr" class="en-run">Systole &gt;220 (#26=C)</bdi>.</li>
              <li><code>Avoid for cardiac patient</code> = <bdi dir="ltr" class="en-run">Isometric</bdi> (مش <bdi dir="ltr" class="en-run">Aerobic</bdi>).</li>
              <li><code>Walk stairs day</code> = <bdi dir="ltr" class="en-run">6th day</bdi> (<bdi dir="ltr" class="en-run">Day 2 sitting · Day 3 walking 50 ft · Day 6 stairs</bdi>).</li>
              <li><code>Mitral valve replacement</code> = <bdi dir="ltr" class="en-run">Median sternotomy</bdi> · <code>Pulmonary valve</code> = <bdi dir="ltr" class="en-run">Rt side heart</bdi>.</li>
            </ul>
          </div>

          <div class="karv-box">
            <b>ملخص حساب <bdi dir="ltr" class="en-run">Karvonen</bdi> السريع (جه في <bdi dir="ltr" class="en-run">PT10</bdi> كمسألة):</b><br/>
            <code>Target HR = RHR + (% Intensity) × (MHR − RHR)</code><br/>
            مثال <bdi dir="ltr" class="en-run">PT10</bdi>: <bdi dir="ltr" class="en-run">RHR = 80 · MHR = 180 · 60% → 80 + 0.60 × 100 = <b>140 bpm</b></bdi> (لو الرقم مش في الاختيارات اختار <bdi dir="ltr" class="en-run"><b>None of the above</b></bdi>).
          </div>
        `;
      }

      function renderMcqCard(it, displayNum) {
        const isSaved = !!state.saved[it.uid];
        const rightText = it.options[it.correctIndex];
        let bodyHtml = '';
        if (state.mode === 'cram') {
          const showOpts = !!expandedOpts[it.uid];
          const optsHtml = showOpts
            ? `<div class="mini-opts">${it.options.map((o, i) => `<span class="mini-opt${i === it.correctIndex ? ' is-right' : ''}">${LETTERS[i]}. ${esc(o)}</span>`).join('')}</div>`
            : '';
          bodyHtml = `<div class="cram-ans"><span>✓</span><span>${esc(rightText)}</span></div><button class="show-opts-btn" type="button" data-exp="${it.uid}">${showOpts ? 'إخفاء الاختيارات' : 'عرض باقي الاختيارات'}</button>${optsHtml}`;
          if (it.hook) bodyHtml += `<div class="hook"><b>ملحوظة:</b> ${bidiEsc(it.hook)}</div>`;
          if (it.correction) bodyHtml += `<div class="fix-note">${bidiEsc(it.correction)}</div>`;
        } else {
          const picked = state.quiz[it.uid];
          const answered = picked !== undefined;
          bodyHtml = `<div class="quiz-opts">${it.options.map((o, i) => {
            const cls = ['quiz-opt'];
            if (answered) {
              if (i === it.correctIndex) cls.push('is-correct');
              else if (i === picked) cls.push('is-wrong');
            }
            return `<button type="button" class="${cls.join(' ')}" data-pick="${it.uid}:${i}"><span class="ltr">${LETTERS[i]}</span><span>${esc(o)}</span></button>`;
          }).join('')}</div>`;
          if (answered && it.hook) bodyHtml += `<div class="hook"><b>ملحوظة:</b> ${bidiEsc(it.hook)}</div>`;
          if (answered && it.correction) bodyHtml += `<div class="fix-note">${bidiEsc(it.correction)}</div>`;
        }
        return `
          <article class="q-card${isSaved ? ' is-saved' : ''}">
            <div class="q-head">
              <div class="badges">
                <span class="num-pill" dir="ltr">#${displayNum}</span>
                <span class="pill ${badgeClass(it.badge_kind)}">${bidiEsc(it.prob_label)}</span>
                ${it.correction ? '<span class="pill pill-fix">تعديل</span>' : ''}
              </div>
              <button class="save-btn${isSaved ? ' is-saved' : ''}" type="button" data-save="${it.uid}">${isSaved ? '✓ حفظته' : 'احفظه'}</button>
            </div>
            <div class="src-line">${esc(it.sources.join(' · '))}</div>
            <div class="q-text">${esc(it.text)}</div>
            ${bodyHtml}
          </article>
        `;
      }

      function renderMnemonics(mnems) {
        if (!mnems || !mnems.length) return '';
        return `<div class="wr-mnems-wrap">${mnems.map(m => `
          <div class="wr-mnem">
            <div class="mnem-top">
              <span class="mnem-tag">التحشيشة${m.label ? ` · ${bidiEsc(m.label)}` : ''}</span>
            </div>
            <div class="mnem-phrase">«${esc(m.phrase)}»</div>
            <div class="mnem-map">
              ${(m.items || []).map(p => `<div class="mnem-chip"><span class="mnem-ar">${esc(p.ar)}</span><bdi class="mnem-en" dir="ltr">${esc(p.en)}</bdi></div>`).join('')}
            </div>
          </div>
        `).join('')}</div>`;
      }

      function renderWrittenCard(w, displayLabel) {
        const hidden = wrRecallMode && !wrRevealed[w.id];
        const tierLabel = w.tier === 'tier1' ? 'أولوية قصوى' : (w.tier === 'tier2' ? 'مرشّح بقوة' : 'تكملة');
        const tierCls = w.tier === 'tier1' ? 'pill-hot' : (w.tier === 'tier2' ? 'pill-amber' : 'pill-muted');
        return `
          <article class="wr-card">
            <div class="wr-head">
              <div class="badges">
                ${displayLabel ? `<span class="num-pill" dir="ltr">${esc(displayLabel)}</span>` : ''}
                <span class="pill ${tierCls}">${tierLabel}</span>
                <span class="pill pill-new">${bidiEsc(w.past_tag)}</span>
              </div>
              <h3 class="wr-title">${esc(w.title)}</h3>
            </div>
            ${hidden
              ? `<button type="button" class="wr-hide-btn" data-wrrev="${w.id}">اكشف التحشيشة والإجابة ↓</button>`
              : `${renderMnemonics(w.mnemonics)}
                 <div class="wr-body">${w.html}</div>
                 ${w.tip ? `<div class="wr-tip">${bidiEsc(w.tip)}</div>` : ''}`
            }
          </article>
        `;
      }

      function renderPredicted() {
        const q = state.q.trim().toLowerCase();
        const predMcqs = DATA.predicted.mcq_uids.map(id => DATA.mcqs.find(m => m.uid === id)).filter(Boolean);
        const predWr = DATA.predicted.written_ids.map(id => DATA.written.find(w => w.id === id)).filter(Boolean);
        const out = [
          `<div class="panel-box" style="border-color:rgba(142,197,252,0.44);background:linear-gradient(135deg, rgba(142,197,252,0.12), rgba(34,32,28,0.96));">
            <div class="panel-title" style="color:var(--blue);">نموذج امتحان فاينل PT12 المتوقع (50 درجة · ساعتين)</div>
            <p class="panel-sub" style="margin:0;">متفصل على نفس تقسيمة د. محمود لبيب في PT11: <b>30 MCQ (30 درجة)</b> + <b>5 Short Notes (20 درجة · 4 للواحد)</b>. بدّل لوضع <b>اختبر نفسك</b> فوق عشان تحل وتصحح لنفسك!</p>
          </div>`
        ];
        if (state.mode === 'quiz') {
          let ans = 0, right = 0;
          for (const it of predMcqs) {
            const pk = state.quiz[it.uid];
            if (pk !== undefined) { ans++; if (pk === it.correctIndex) right++; }
          }
          out.push(`<div class="quiz-bar"><span class="quiz-score">نتيجة النموذج المتوقع (<bdi dir="ltr" class="en-run">Part I</bdi>): <bdi dir="ltr" class="en-run">${right} / 30</bdi> (مجاب <bdi dir="ltr" class="en-run">${ans}</bdi>)</span><button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button></div>`);
        }
        out.push(`<div class="sec-banner"><h2>Part I — Choose the Correct Answer (30 Marks)</h2><span class="pill pill-new" dir="ltr">30 MCQs</span></div>`);
        predMcqs.forEach((it, idx) => {
          if (q && !(`${it.text} ${it.options.join(' ')} ${it.hook} ${it.correction} ${it.sources.join(' ')}`).toLowerCase().includes(q)) return;
          out.push(renderMcqCard(it, idx + 1));
        });
        out.push(`
          <div class="sec-banner">
            <h2>Part II — Write Short Notes About (20 Marks · 4 Marks Each)</h2>
            <button type="button" class="m-act-btn" id="toggleWrRecall">${wrRecallMode ? 'إظهار كل الإجابات' : 'اختبر نفسك (اخفِ الإجابات)'}</button>
          </div>
        `);
        predWr.forEach((w, idx) => {
          const mText = (w.mnemonics || []).map(m => `${m.phrase} ${(m.items || []).map(p => p.en).join(' ')}`).join(' ');
          if (q && !(`${w.title} ${mText} ${w.html} ${w.tip}`).toLowerCase().includes(q)) return;
          out.push(renderWrittenCard(w, `Q${idx + 1}`));
        });
        return out.join('');
      }

      function renderWrittenTab(mode) {
        const q = state.q.trim().toLowerCase();
        let pool = DATA.written;
        let heading = `كل أسئلة الريتن المرتبة بالأهمية (<bdi dir="ltr" class="en-run">${DATA.written.length}</bdi> سؤال)`;
        if (mode === 'written_t1') { pool = pool.filter(w => w.tier === 'tier1'); heading = `الأولوية القصوى — شبه مؤكد ييجي منهم (<bdi dir="ltr" class="en-run">${pool.length}</bdi> أسئلة)`; }
        if (mode === 'written_past') { pool = pool.filter(w => w.in_past_written); heading = `الأسئلة اللي جت فعلاً ريتن في <bdi dir="ltr" class="en-run">PT10 · PT11</bdi> (<bdi dir="ltr" class="en-run">${pool.length}</bdi> أسئلة)`; }
        if (mode === 'written_pt12') { pool = pool.filter(w => w.in_pt12_book); heading = `الريتن المغطى في كتاب <bdi dir="ltr" class="en-run">PT12</bdi> الجديد (<bdi dir="ltr" class="en-run">${pool.length}</bdi> أسئلة)`; }
        const out = [
          `<div class="panel-box" style="border-color:rgba(234,184,108,0.44);background:var(--amber-bg);">
            <div class="q-head" style="margin-bottom:4px;">
              <div class="panel-title" style="color:var(--amber);margin:0;">${heading}</div>
              <button type="button" class="m-act-btn" id="toggleWrRecall">${wrRecallMode ? 'إظهار كل الإجابات' : 'اختبر نفسك (اخفِ الإجابات)'}</button>
            </div>
            <p class="panel-sub" style="margin:0;">مرتبين من <bdi dir="ltr" class="en-run">#1</bdi> للأقل احتمالاً بتحشيشة مصرية وتوزيع كل حرف قصاد المصطلح الإنجليزي وزتونة جاهزة للحفظ السريع (الأدوية · <bdi dir="ltr" class="en-run">X-ray</bdi> متشالين حسب كلام د. لبيب).</p>
          </div>`
        ];
        for (const w of pool) {
          const mText = (w.mnemonics || []).map(m => `${m.phrase} ${(m.items || []).map(p => p.en).join(' ')}`).join(' ');
          if (q && !(`${w.title} ${w.past_tag} ${mText} ${w.html} ${w.tip}`).toLowerCase().includes(q)) continue;
          out.push(renderWrittenCard(w, `#${w.rank}`));
        }
        return out.length > 1 ? out.join('') : out[0] + '<div class="empty">مفيش أسئلة مطابقة للبحث.</div>';
      }

      function renderMcqTab(mode) {
        const q = state.q.trim().toLowerCase();
        let pool = DATA.mcqs;
        if (mode === 'mcq_pt11') pool = pool.filter(m => m.pt11);
        if (mode === 'mcq_pt10') pool = pool.filter(m => m.pt10);
        if (mode === 'mcq_pt12') pool = pool.filter(m => m.pt12);
        if (mode === 'mcq_fixes') pool = pool.filter(m => m.correction);
        if (mode === 'mcq_unsaved') pool = pool.filter(m => !state.saved[m.uid]);

        const out = [];
        if (state.mode === 'quiz') {
          let ans = 0, right = 0;
          for (const it of pool) {
            const pk = state.quiz[it.uid];
            if (pk !== undefined) { ans++; if (pk === it.correctIndex) right++; }
          }
          out.push(`<div class="quiz-bar"><span class="quiz-score">نتيجتك: <bdi dir="ltr" class="en-run">${right}</bdi> صح من <bdi dir="ltr" class="en-run">${ans}</bdi> (إجمالي <bdi dir="ltr" class="en-run">${pool.length}</bdi>)</span><button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button></div>`);
        }
        pool.forEach((it, idx) => {
          if (q && !(`${it.num} ${it.topic} ${it.text} ${it.options.join(' ')} ${it.hook} ${it.correction} ${it.sources.join(' ')}`).toLowerCase().includes(q)) return;
          out.push(renderMcqCard(it, it.num));
        });
        return out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
      }

      function renderTuhdidat() {
        let done = 0, total = 0;
        const groupsHtml = DATA.tuhdidat.map((g, gi) => {
          const itemsHtml = g.items.map((txt, ii) => {
            total++;
            const key = `${gi}_${ii}`;
            const isDone = !!state.chk[key];
            if (isDone) done++;
            return `<button type="button" class="chk-item${isDone ? ' is-done' : ''}" data-chk="${key}"><span class="chk-box">${isDone ? '✓' : ''}</span><span>${wrapArabicInLtr(txt)}</span></button>`;
          }).join('');
          return `<div class="chk-card"><h3>${bidiEsc(g.group)}</h3>${itemsHtml}</div>`;
        }).join('');

        const tbl = DATA.casesTable;
        const casesHtml = `
          <div class="panel-box">
            <h2 class="panel-title">جدول مقارنة الحالات الأربعة (من ملف Cases.pdf)</h2>
            <div class="bp-table-wrap">
              <table class="bp-table" dir="ltr" style="text-align:left;font-family:'Inter',sans-serif;">
                <thead><tr>${tbl.headers.map(h => `<th style="text-align:left;">${esc(h)}</th>`).join('')}</tr></thead>
                <tbody>${tbl.rows.map(r => `<tr>${r.map((c, ci) => `<td style="text-align:left;${ci === 0 ? 'font-weight:700;color:var(--cream);' : ''}">${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody>
              </table>
            </div>
          </div>
        `;
        return `
          <div class="panel-box" style="border-color:rgba(194,208,159,0.42);background:var(--green-bg);">
            <div class="q-head" style="margin-bottom:4px;">
              <h2 class="panel-title" style="color:var(--green);margin:0;">تحديدات د. محمود لبيب الرسمية (61 نقطة — علّم اللي خلصته)</h2>
              <span class="pill pill-new" dir="ltr">${done} / ${total}</span>
            </div>
            <p class="panel-sub" style="margin:0;">دي الـ 61 نقطة بتوع <code>CVP PT Final PT9.pdf</code> اللي امتحان PT9 وPT10 وPT11 مخرجوش منهم (اضغط على أي نقطة تعلمها صح وتتحفظ في جهازك).</p>
          </div>
          <div class="chk-grid">${groupsHtml}</div>
          ${casesHtml}
        `;
      }

      function renderCards() {
        const q = state.q.trim().toLowerCase();
        const cats = ['all', 'ECG & أرقام', 'Rehab & أرقام', 'Chest & أرقام', 'Cardio & جراحة', 'ICU & تصحيحات', 'Vascular PT12'];
        const ordered = cardOrder.map(i => DATA.flashcards[i]);
        const pool = ordered.filter(c => {
          if (cardCat !== 'all' && c.cat !== cardCat) return false;
          if (q && !(`${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`).toLowerCase().includes(q)) return false;
          return true;
        });
        if (cardIdx >= pool.length) cardIdx = 0;
        const headHtml = `
          <div class="mc-toolbar">
            <div class="mc-head-row">
              <span class="mc-title">كاردات سريعة (${pool.length})</span>
              <div class="mc-view-btns">
                <button type="button" class="mc-sub${cardView === 'deck' ? ' is-active' : ''}" data-cview="deck">كارت واحد</button>
                <button type="button" class="mc-sub${cardView === 'grid' ? ' is-active' : ''}" data-cview="grid">عرض الكل</button>
                <button type="button" class="mc-sub" data-cshuffle="1">خلط</button>
              </div>
            </div>
            <div class="mc-subpills">${cats.map(cat => `<button type="button" class="mc-sub${cardCat === cat ? ' is-active' : ''}" data-ccat="${esc(cat)}">${cat === 'all' ? 'الكل' : esc(cat)}</button>`).join('')}</div>
          </div>
        `;
        function cardHtml(c, iLabel) {
          const isFlip = !!flippedCard[c.uid];
          return `
            <div class="mc-scene" data-cflip="${c.uid}" role="button" tabindex="0">
              <div class="mc-card-3d${isFlip ? ' is-flipped' : ''}">
                <div class="mc-face mc-front">
                  <div class="mc-face-top"><span class="num-pill" dir="ltr">${iLabel}</span><span class="pill pill-amber">${bidiEsc(c.cat)}</span></div>
                  <div class="mc-face-q"><span class="mc-q-inner">${bidiEsc(c.q)}</span></div>
                  <div class="mc-hint">اضغط عشان الكارت يلف ↻</div>
                </div>
                <div class="mc-face mc-back">
                  <div class="mc-face-top"><span class="num-pill" dir="ltr">${iLabel}</span><span class="pill pill-new">الإجابة</span></div>
                  <div class="mc-face-a">${c.ans.map(a => `<div class="mc-ans-bullet">${esc(a)}</div>`).join('')}${c.note ? `<div class="mc-note">${bidiEsc(c.note)}</div>` : ''}</div>
                  <div class="mc-hint">اضغط تاني عشان ترجع ↺</div>
                </div>
              </div>
            </div>
          `;
        }
        if (!pool.length) return headHtml + '<div class="empty">مفيش كاردات مطابقة.</div>';
        if (cardView === 'deck') {
          const cur = pool[cardIdx];
          return headHtml + `
            <div class="mc-deck-wrap">
              <div style="font-size:12px;color:var(--muted);font-weight:700;">كارت ${cardIdx + 1} من ${pool.length}</div>
              ${cardHtml(cur, `C${cardIdx + 1}`)}
              <div class="mc-nav-row">
                <button type="button" class="mc-btn" data-cnav="-1">→ السابق</button>
                <button type="button" class="mc-btn mc-btn-primary" data-cflip="${cur.uid}">↻ اقلب الكارت</button>
                <button type="button" class="mc-btn" data-cnav="1">التالي ←</button>
              </div>
            </div>
          `;
        }
        return headHtml + `<div class="mc-grid">${pool.map((c, idx) => cardHtml(c, `C${idx + 1}`)).join('')}</div>`;
      }

      function render() {
        const list = document.getElementById('qList');
        const f = state.filter;
        if (f === 'predicted') list.innerHTML = renderPredicted();
        else if (f === 'blueprint') list.innerHTML = renderBlueprint();
        else if (f.startsWith('written_')) list.innerHTML = renderWrittenTab(f);
        else if (f === 'tuhdidat') list.innerHTML = renderTuhdidat();
        else if (f === 'cards') list.innerHTML = renderCards();
        else list.innerHTML = renderMcqTab(f);
        updateProgress();
      }

      function setDrawer(open) {
        document.getElementById('filtersStrip').classList.toggle('is-open', open);
        document.getElementById('drawerScrim').classList.toggle('is-open', open);
      }
      function selectFilter(f) {
        document.querySelectorAll('.sb-item').forEach(c => c.classList.toggle('is-active', c.dataset.filter === f));
        state.filter = f;
        setDrawer(false);
        render();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      document.getElementById('modeCram').addEventListener('click', () => {
        state.mode = 'cram';
        document.getElementById('modeCram').classList.add('is-active');
        document.getElementById('modeQuiz').classList.remove('is-active');
        render();
      });
      document.getElementById('modeQuiz').addEventListener('click', () => {
        state.mode = 'quiz';
        document.getElementById('modeQuiz').classList.add('is-active');
        document.getElementById('modeCram').classList.remove('is-active');
        render();
      });
      document.getElementById('searchInput').addEventListener('input', (e) => { state.q = e.target.value; render(); });
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {
        const btn = e.target.closest('.sb-item');
        if (btn) selectFilter(btn.dataset.filter);
      });
      document.getElementById('openBlueprint').addEventListener('click', () => selectFilter('blueprint'));
      document.getElementById('openWrittenT1').addEventListener('click', () => selectFilter('written_t1'));
      document.getElementById('openTuhdidat').addEventListener('click', () => selectFilter('tuhdidat'));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
      document.getElementById('resetSaved').addEventListener('click', () => {
        if (!confirm('متأكد تمسح كل علامات الحفظ والتحديدات؟')) return;
        state.saved = {}; state.quiz = {}; state.wrongFirst = {}; state.chk = {}; persist(); render();
      });

      document.getElementById('qList').addEventListener('click', (e) => {
        const wrTog = e.target.closest('#toggleWrRecall');
        if (wrTog) { wrRecallMode = !wrRecallMode; Object.keys(wrRevealed).forEach(k => delete wrRevealed[k]); render(); return; }
        const wrRev = e.target.closest('[data-wrrev]');
        if (wrRev) { wrRevealed[wrRev.dataset.wrrev] = true; render(); return; }

        const chk = e.target.closest('[data-chk]');
        if (chk) {
          const k = chk.dataset.chk;
          if (state.chk[k]) delete state.chk[k]; else state.chk[k] = 1;
          persist(); render(); return;
        }
        const save = e.target.closest('[data-save]');
        if (save) {
          const id = save.dataset.save;
          if (state.saved[id]) delete state.saved[id]; else state.saved[id] = 1;
          persist(); render(); return;
        }
        const exp = e.target.closest('[data-exp]');
        if (exp) { expandedOpts[exp.dataset.exp] = !expandedOpts[exp.dataset.exp]; render(); return; }
        const pick = e.target.closest('[data-pick]');
        if (pick) {
          const parts = pick.dataset.pick.split(':');
          const id = parts[0]; const idx = Number(parts[1]);
          const item = DATA.mcqs.find(x => x.uid === id);
          const isFirst = state.quiz[id] === undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {
            if (idx === item.correctIndex && isFirst) {
              state.saved[id] = 1; persist();
            } else if (idx !== item.correctIndex && isFirst) {
              state.wrongFirst[id] = 1;
            }
          }
          render(); return;
        }
        const qreset = e.target.closest('[data-quizreset]');
        if (qreset) { state.quiz = {}; state.wrongFirst = {}; render(); window.scrollTo({ top: 0, behavior: 'smooth' }); return; }

        const cview = e.target.closest('[data-cview]');
        if (cview) { cardView = cview.dataset.cview; render(); return; }
        const ccat = e.target.closest('[data-ccat]');
        if (ccat) { cardCat = ccat.dataset.ccat; cardIdx = 0; render(); return; }
        const cshuf = e.target.closest('[data-cshuffle]');
        if (cshuf) {
          for (let i = cardOrder.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = cardOrder[i]; cardOrder[i] = cardOrder[j]; cardOrder[j] = tmp;
          }
          cardIdx = 0; render(); return;
        }
        const cnav = e.target.closest('[data-cnav]');
        if (cnav) {
          const q = state.q.trim().toLowerCase();
          const poolLen = DATA.flashcards.filter(c => {
            if (cardCat !== 'all' && c.cat !== cardCat) return false;
            if (q && !(`${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`).toLowerCase().includes(q)) return false;
            return true;
          }).length || 1;
          cardIdx = (cardIdx + Number(cnav.dataset.cnav) + poolLen) % poolLen;
          render(); return;
        }
        const cflip = e.target.closest('[data-cflip]');
        if (cflip) {
          const id = cflip.dataset.cflip;
          flippedCard[id] = !flippedCard[id];
          render();
        }
      });

      render();
    })();
  </script>
</body>
</html>
"""

    replacements = {
        '__CSS__': css,
        '__EXTRA_CSS__': extra_css,
        '__DATA_JSON__': data_json,
        '__MCQS__': str(stats['mcqs']),
        '__MPT11__': str(stats['pt11']),
        '__MPT10__': str(stats['pt10']),
        '__MPT12__': str(stats['pt12']),
        '__MFIX__': str(stats['fixes']),
        '__WRITTEN__': str(stats['written']),
        '__WT1__': str(stats['wt1']),
        '__WPAST__': str(stats['wpast']),
        '__WPT12__': str(stats['wpt12']),
        '__CARDS__': str(stats['cards']),
    }
    html = template
    for k, v in replacements.items():
        html = html.replace(k, v)
    return html


def update_search_index(stats):
    with open(SEARCH_INDEX, 'r', encoding='utf-8') as f:
        entries = json.load(f)

    target_id = 'exam:year-3__cvp__final'
    new_entry = {
        'id': target_id,
        'route': '/year-3/cvp/final',
        'courseName': 'Cardiovascular Pulmonary PT',
        'examLabel': 'الفاينل المتوقع وبنك د. لبيب',
        'year': 3,
        'kind': 'exam',
        'title': f"باطنة علاج طبيعي — الفاينل المتوقع وبنك د. لبيب ({stats['mcqs']} MCQ + {stats['written']} ريتن)",
        'snippet': 'تحليل امتحانات د. محمود لبيب + نموذج متوقع 50 درجة (30 MCQ + 5 ريتن) + 28 سؤال ريتن بتحشيشات مصرية + تحديدات 61 نقطة',
    }
    assert 'تحليل دماغ' not in json.dumps(new_entry, ensure_ascii=False), 'Forbidden phrase found in search entry!'

    entries = [e for e in entries if e.get('id') != target_id]
    insert_at = len(entries)
    for idx, e in enumerate(entries):
        if e.get('route', '').startswith('/year-3/cvp/'):
            insert_at = idx
            break
    entries.insert(insert_at, new_entry)

    fox_hits = [e for e in entries if 'fox-' in json.dumps(e, ensure_ascii=False)]
    assert len(fox_hits) == 0, f'PRIVACY FAIL: fox- found in search-index.json!'
    with open(CATALOG_TS, 'r', encoding='utf-8') as f:
        assert 'fox-' not in f.read(), 'PRIVACY FAIL: fox- found in catalog.ts!'

    with open(SEARCH_INDEX, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False)
    print(f'Updated {SEARCH_INDEX} (total={len(entries)}, fox_hits=0)')


def main():
    # Validate uniqueness & counts
    uids = [m['uid'] for m in MCQ_ITEMS]
    assert len(uids) == len(set(uids)), 'Duplicate MCQ uid!'
    assert all(m['kind'] == 'mcq' for m in MCQ_ITEMS), 'Non-MCQ found!'
    assert len(PREDICTED_EXAM['mcq_uids']) == 30, 'Predicted MCQs must be 30!'
    assert len(set(PREDICTED_EXAM['mcq_uids'])) == 30, 'Duplicate predicted MCQ!'
    assert len(PREDICTED_EXAM['written_ids']) == 5, 'Predicted Written must be 5!'
    for u in PREDICTED_EXAM['mcq_uids']:
        assert u in uids, f'Missing predicted MCQ uid: {u}'
    wids = [w['id'] for w in WRITTEN_QUESTIONS]
    for w in PREDICTED_EXAM['written_ids']:
        assert w in wids, f'Missing predicted written id: {w}'
    total_pts = sum(len(pts) for _, pts in TUHDIDAT_61)
    assert total_pts == 61, f'Expected 61 تحديدات points, got {total_pts}'

    # Number MCQs sequentially
    mcqs = []
    for idx, m in enumerate(MCQ_ITEMS, 1):
        cm = dict(m)
        cm['num'] = idx
        mcqs.append(cm)

    stats = {
        'mcqs': len(mcqs),
        'pt11': sum(1 for m in mcqs if m['pt11']),
        'pt10': sum(1 for m in mcqs if m['pt10']),
        'pt12': sum(1 for m in mcqs if m['pt12']),
        'fixes': sum(1 for m in mcqs if m['correction']),
        'written': len(WRITTEN_QUESTIONS),
        'wt1': sum(1 for w in WRITTEN_QUESTIONS if w['tier'] == 'tier1'),
        'wpast': sum(1 for w in WRITTEN_QUESTIONS if w['in_past_written']),
        'wpt12': sum(1 for w in WRITTEN_QUESTIONS if w['in_pt12_book']),
        'cards': len(FLASHCARDS),
        'tuhdidat': total_pts,
    }
    assert stats['pt11'] == 30, f"Expected 30 PT11 MCQs, got {stats['pt11']}"

    # Validate structured mnemonics for every written question
    for w in WRITTEN_QUESTIONS:
        ms = w.get('mnemonics') or []
        assert len(ms) >= 1, f"Missing mnemonics on {w['id']}"
        for m in ms:
            assert m.get('phrase', '').strip(), f"Empty mnemonic phrase on {w['id']}"
            assert len(m.get('items') or []) >= 3, f"Mnemonic needs >=3 mapped items on {w['id']}"

    css = extract_css()
    html = render_html(mcqs, WRITTEN_QUESTIONS, stats, css)
    assert 'تحليل دماغ' not in html, 'Forbidden phrase found in generated HTML!'
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f'Wrote {OUT_HTML} ({len(html)} bytes)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    update_search_index(stats)


if __name__ == '__main__':
    main()
