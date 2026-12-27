# -*- coding: utf-8 -*-
"""
Builds the focused Therapeutic Exercises II Final MCQ Bank (PT9-PT12 only):
  Output: public/year-3/therapeutic-exercise/final-mcq.html
  URL:    https://pt12-kfs.vercel.app/year-3/therapeutic-exercise/final-mcq

Keeps ONLY MCQs from Dr. Yasmeen's cohorts (PT9, PT10, PT11, PT12), including any
PT7/PT8/2017/2021 MCQ that repeated in PT9-PT12, and excludes:
  - All True/False questions (kind == 'tf')
  - All MCQs that appeared ONLY in PT7, PT8, 2017, or 2021
  - The 3 PT7-only matching tables (keeps the 3 PT10/PT11 matching tables)

Also upserts the single top-level exam entry in public/data/search-index.json.
"""

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
FINAL_BUILDER = os.path.join(SCRIPT_DIR, 'build_thera_final.py')
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'therapeutic-exercise', 'final-mcq.html')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')

sys.path.insert(0, SCRIPT_DIR)
from data_final_core import (  # noqa: E402
    build_raw_questions,
    MATCHING_TABLES,
    WRITTEN_QUESTIONS,
    FLASHCARDS,
)

COHORTS = ('PT12', 'PT11', 'PT10', 'PT9', 'PT8', 'PT7', '2021', '2017')
YASMEEN_TAGS = ('PT12', 'PT11', 'PT10', 'PT9')
PT10_12_TAGS = ('PT12', 'PT11', 'PT10')
POST_MID_TOPICS = ('scoliosis', 'core', 'mckenzie', 'sij', 'piriformis')


def exam_cohorts(srcs):
    return [c for c in COHORTS if any(c in s for s in srcs)]


def extract_css():
    with open(FINAL_BUILDER, 'r', encoding='utf-8') as f:
        src = f.read()
    m = re.search(r'<style>(.*?)</style>', src, re.S)
    if not m:
        raise RuntimeError('Could not extract <style> block from build_thera_final.py')
    css = m.group(1)
    return css.replace('{{', '{').replace('}}', '}')


def build_filtered_items():
    all_q = build_raw_questions()
    filtered = []
    for orig_idx, x in enumerate(all_q):
        if x['kind'] != 'mcq':
            continue
        ch = exam_cohorts(x['sources'])
        if not any(c in YASMEEN_TAGS for c in ch):
            continue
        it = dict(x)
        it['cohorts'] = ch
        it['in_10_12'] = any(c in PT10_12_TAGS for c in ch)
        it['pt9_only'] = not it['in_10_12']
        it['in_pt11'] = 'PT11' in ch
        it['in_pt10'] = 'PT10' in ch
        it['in_pt12'] = 'PT12' in ch
        it['multi_cohort'] = len(ch) >= 2
        it['orig_idx'] = orig_idx
        filtered.append(it)

    # Stable sort: PT10-PT12 first (#1..#66), then PT9 extras (#67..#83)
    filtered.sort(key=lambda x: (0 if x['in_10_12'] else 1, x['orig_idx']))
    for idx, it in enumerate(filtered, 1):
        it['num'] = idx
        it.pop('orig_idx', None)
    return filtered


def compute_stats(items, matching_tables):
    return {
        'total': len(items),
        'pt10_12': sum(1 for x in items if x['in_10_12']),
        'pt9_only': sum(1 for x in items if x['pt9_only']),
        'multi': sum(1 for x in items if x['multi_cohort']),
        'pt11': sum(1 for x in items if x['in_pt11']),
        'pt10': sum(1 for x in items if x['in_pt10']),
        'pt12': sum(1 for x in items if x['in_pt12']),
        'postMid': sum(1 for x in items if x['topic'] in POST_MID_TOPICS),
        'corrections': sum(1 for x in items if x['correction']),
        'matching': len(matching_tables),
        'written': len(WRITTEN_QUESTIONS),
        'cards': len(FLASHCARDS),
    }


def render_html(items, matching_tables, stats, css):
    payload = {
        'items': items,
        'matching': matching_tables,
        'written': WRITTEN_QUESTIONS,
        'flashcards': [
            {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
            for f in FLASHCARDS
        ],
        'stats': stats,
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    template = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ثيرا 2 — خلاصة الفاينل MCQ (__TOTAL__ سؤال · PT9–PT12) | pivot</title>
  <meta name="description" content="__TOTAL__ سؤال MCQ من دفعات د. ياسمين (PT9 · PT10 · PT11 · PT12) بدون صح وغلط وبدون أسئلة PT7 · PT8 المنفردة، ومعاهم __MATCHING__ جداول توصيل و__WRITTEN__ ريتن." />
  <meta property="og:title" content="ثيرا 2 — خلاصة الفاينل MCQ (PT9–PT12) | pivot" />
  <meta property="og:description" content="__TOTAL__ سؤال MCQ مترتبين بالأقرب للامتحان + __MATCHING__ توصيل + __WRITTEN__ ريتن + كاردات سريعة." />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>__CSS__
    @media (min-width: 680px) { .teaser-row-3 { grid-template-columns: repeat(3, 1fr); } }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>ثيرا 2 — خلاصة MCQ (__TOTAL__)</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/therapeutic-exercise/final">البنك الكامل</a>
          <a class="back-pill" href="/year-3/therapeutic-exercise/final-pt11">PT 11</a>
          <a class="back-pill" href="/year-3/therapeutic-exercise/lectures">المحاضرات</a>
          <a class="back-pill" href="/">الرئيسية</a>
          <span class="counter-pill" id="savedCounter">حفظت 0 / __TOTAL__</span>
        </div>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
      <div class="controls-row">
        <div class="mode-switch" role="tablist">
          <button class="mode-btn is-active" id="modeCram" type="button">حفظ سريع</button>
          <button class="mode-btn" id="modeQuiz" type="button">اختبر نفسك</button>
        </div>
        <div class="search-box">
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم سؤال أو دفعة (PT11, PT10, PT9, SIJ...)" autocomplete="off" />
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
        <div class="sb-kicker">الأسئلة (__TOTAL__)</div>
        <button class="sb-item is-active" data-filter="all" type="button"><span>الكل</span><span class="sb-count">__TOTAL__</span></button>
        <button class="sb-item sb-item-blue" data-filter="pt10_12" type="button"><span>PT10–PT12 بس</span><span class="sb-count">__PT10_12__</span></button>
        <button class="sb-item" data-filter="multi" type="button"><span>اتكررت في أكتر من دفعة</span><span class="sb-count">__MULTI__</span></button>
        <button class="sb-item" data-filter="pt11" type="button"><span>PT11</span><span class="sb-count">__PT11__</span></button>
        <button class="sb-item" data-filter="pt10" type="button"><span>PT10</span><span class="sb-count">__PT10__</span></button>
        <button class="sb-item" data-filter="postmid" type="button"><span>بعد الميد</span><span class="sb-count">__POSTMID__</span></button>
        <button class="sb-item" data-filter="pt12" type="button"><span>ميدتيرم PT12</span><span class="sb-count">__PT12__</span></button>
        <button class="sb-item" data-filter="pt9_only" type="button"><span>PT9 إضافي</span><span class="sb-count">__PT9_ONLY__</span></button>
        <button class="sb-item" data-filter="fixes" type="button"><span>فيها تعديل</span><span class="sb-count">__CORRECTIONS__</span></button>
        <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">باقي المراجعة</div>
        <button class="sb-item sb-item-blue" data-filter="matching" type="button"><span>التوصيل</span><span class="sb-count">__MATCHING__</span></button>
        <button class="sb-item sb-item-mc" data-filter="written" type="button"><span>الريتن</span><span class="sb-count">__WRITTEN__</span></button>
        <button class="sb-item sb-item-blue" data-filter="blueprint" type="button"><span>شكل الامتحان</span><span class="sb-count">ملخص</span></button>
        <button class="sb-item sb-item-mc" data-filter="cards" type="button"><span>كاردات سريعة</span><span class="sb-count">__CARDS__</span></button>
      </div>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">خلاصة أسئلة MCQ — دفعات د. ياسمين بس (<span dir="ltr">PT9 · PT10 · PT11 · PT12</span>)</div>
        <p class="intro-sub">
          دي النسخة المصفّاة من بنك الثيرا: فيها <b>__TOTAL__</b> سؤال <b>MCQ فقط</b> بدون صح وغلط وبدون الأسئلة اللي جت في <span dir="ltr">PT7 · PT8</span> بس (لو سؤال من <span dir="ltr">PT7 · PT8</span> اتكرر في <span dir="ltr">PT9–PT12</span> موجود عادي).
          الترتيب بيبدأ بـ <b>#1 لـ #__PT10_12__</b> (<span dir="ltr">PT10 · PT11 · PT12</span>) وبعدها <b>#__PT9_START__ لـ #__TOTAL__</b> (إضافات <span dir="ltr">PT9</span>).
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">__TOTAL__</div><div class="stat-lbl">MCQ</div></div>
          <div class="stat-box"><div class="stat-num">__PT10_12__</div><div class="stat-lbl">PT10–PT12</div></div>
          <div class="stat-box"><div class="stat-num">__MATCHING__</div><div class="stat-lbl">توصيل</div></div>
          <div class="stat-box"><div class="stat-num">__WRITTEN__</div><div class="stat-lbl">ريتن</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);line-height:1.75;">
          <b>تأكيدات د. ياسمين اللي لازم تفضل في بالك:</b><br/>
          • <b>#53:</b> <span dir="ltr">Kyphosis &amp; Lordosis</span> في McKenzie = <code>Postural</code> (<b>A</b>) · <b>#49 (FHP):</b> الـ LOG ثابت والديسك بينتفخ لقدام (<b>B</b>) · <b>#30 (Mulligan Yellow):</b> <code>Osteopenia</code> (<b>A</b>) · <b>#9 (Rib hump):</b> <code>Same / Convex side</code> (<b>A</b>).<br/>
          • <b>Pillars:</b> <span dir="ltr">Cervical &amp; Thoracic</span> ← Superior: <code>cranial, post, lat</code> · Inferior: <code>caudal, ant, med</code> (<span dir="ltr">Lumbar</span> العكس) · <b>Kyphosis age:</b> بعد سن <b>40</b> · <b>FAIR:</b> <code>ADduction</code>.
        </div>
        <div class="teaser-row teaser-row-3">
          <button class="teaser-btn t-blue" id="openBlueprint" type="button">
            <span>شكل الامتحان وتأكيدات الدكتورة</span><span>افتحه ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openMatching" type="button">
            <span>أسئلة التوصيل (__MATCHING__ جداول <span dir="ltr">PT10 · PT11</span>)</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openWritten" type="button">
            <span>أسئلة الريتن (__WRITTEN__ أسئلة)</span><span>افتحهم ←</span>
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
      const STORE_KEY = 'pt12_thera2_final_mcq_v1';
      let state = { saved: {}, quiz: {}, wrongFirst: {}, mode: 'cram', filter: 'all', q: '' };
      try {
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {};
        }
      } catch (e) {}

      const expandedOpts = {};
      const flippedCard = {};
      let cardCat = 'all';
      let cardView = 'deck';
      let cardIdx = 0;
      let cardOrder = DATA.flashcards.map((_, i) => i);
      const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

      const matchState = {};
      function initMatchTable(t) {
        if (matchState[t.id]) return matchState[t.id];
        const defs = t.pairs.map((p, i) => ({ origIdx: i, text: p[1] }));
        let seed = 0;
        for (let i = 0; i < t.id.length; i++) seed = (seed * 31 + t.id.charCodeAt(i)) | 0;
        for (let i = defs.length - 1; i > 0; i--) {
          seed = (seed * 1664525 + 1013904223) | 0;
          const j = Math.abs(seed) % (i + 1);
          const tmp = defs[i]; defs[i] = defs[j]; defs[j] = tmp;
        }
        matchState[t.id] = { defs, selectedLeft: null, matched: {}, wrongFlash: null, reveal: false };
        return matchState[t.id];
      }

      function persist() {
        try { localStorage.setItem(STORE_KEY, JSON.stringify({ saved: state.saved })); } catch (e) {}
      }
      function esc(s) {
        return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      }
      function updateProgress() {
        let done = 0;
        for (const it of DATA.items) if (state.saved[it.uid]) done++;
        const total = DATA.stats.total;
        document.getElementById('savedCounter').textContent = `حفظت ${done} / ${total}`;
        document.getElementById('progFill').style.width = `${Math.round((done / total) * 100)}%`;
      }
      function badgeClass(k) {
        if (k === 'hot') return 'pill-hot';
        if (k === 'amber') return 'pill-amber';
        if (k === 'new') return 'pill-new';
        return 'pill-muted';
      }
      function matchesFilter(it) {
        const f = state.filter;
        const q = state.q.trim().toLowerCase();
        if (f === 'pt10_12' && !it.in_10_12) return false;
        if (f === 'pt9_only' && !it.pt9_only) return false;
        if (f === 'multi' && !it.multi_cohort) return false;
        if (f === 'pt11' && !it.in_pt11) return false;
        if (f === 'pt10' && !it.in_pt10) return false;
        if (f === 'pt12' && !it.in_pt12) return false;
        if (f === 'postmid' && !['scoliosis','core','mckenzie','sij','piriformis'].includes(it.topic)) return false;
        if (f === 'fixes' && !it.correction) return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        const hay = (`#${it.num} ${it.num} ${it.topic} ${it.text} ${it.options.join(' ')} ${it.hook} ${it.correction} ${it.sources.join(' ')} ${it.cohorts.join(' ')}`).toLowerCase();
        return hay.includes(q);
      }

      function renderBlueprint() {
        return `
          <div class="panel-box" style="border-color:rgba(234,184,108,0.48);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
            <h2 class="panel-title" style="color:var(--amber);">ليه الصفحة دي هي الأقرب للامتحان؟</h2>
            <ul class="bp-list">
              <li><b>إعلان د. ياسمين لفاينل PT12:</b> الامتحان <b>MCQ + Matching + سؤالين أو تلاتة Short Essay</b>.</li>
              <li><b>مفيش صح وغلط هنا:</b> في <span dir="ltr">PT10 · PT11</span> الفاينل مكانش فيه صح وغلط أصلاً، عشان كده شيلنا الـ 64 سؤال T/F بالكامل.</li>
              <li><b>شيلنا أسئلة <span dir="ltr">PT7 · PT8</span> المنفردة:</b> لأن الدكتور كان مختلف، فسيبنا بس أسئلة <span dir="ltr">PT9 · PT10 · PT11 · PT12</span> (ولو سؤال قديم اتكرر معاهم موجود هنا عادي).</li>
              <li><b>حدود المنهج لـ PT12:</b> جزء <code>Visceral implications</code> في محاضرة Posture ملغي · في Core ملف <code>core muscle stabilization.pptx</code> واحد بس معانا · في SIJ نذاكر اللي اتشرح بس (من غير Neural mobilization)، وسكشن <b>TMJ</b> اتلغى.</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">توزيع الـ ${DATA.stats.total} سؤال في الصفحة دي</h2>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead>
                  <tr><th>النطاق</th><th>العدد</th><th>المحتوى</th></tr>
                </thead>
                <tbody>
                  <tr style="background:rgba(194,208,159,0.14);"><td><b>#1 – #${DATA.stats.pt10_12}</b></td><td dir="ltr" style="text-align:right;">${DATA.stats.pt10_12} MCQ</td><td>كل أسئلة <span dir="ltr">PT10 · PT11 · PT12</span> (لو مستعجل استخدم فلتر <b>PT10–PT12 بس</b>)</td></tr>
                  <tr><td><b>#${DATA.stats.pt10_12 + 1} – #${DATA.stats.total}</b></td><td dir="ltr" style="text-align:right;">${DATA.stats.pt9_only} MCQ</td><td>إضافات <span dir="ltr">PT9</span> (منهم 10 اتكرروا مع <span dir="ltr">PT7 · PT8</span> و7 من سلايدات <span dir="ltr">PT9</span>)</td></tr>
                  <tr><td><b>التوصيل</b></td><td dir="ltr" style="text-align:right;">${DATA.stats.matching} جداول</td><td>نفس الـ 3 جداول اللي جم في <span dir="ltr">PT10 · PT11</span> (شيلنا 3 بتوع <span dir="ltr">PT7</span>)</td></tr>
                  <tr><td><b>الريتن</b></td><td dir="ltr" style="text-align:right;">${DATA.stats.written} أسئلة</td><td>أهم أسئلة الـ Enumerate (أبرزهم اللي جم فعلاً في <span dir="ltr">PT10 · PT11</span>)</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">تعديلات وتأكيدات الدكتورة (مهم قبل الامتحان)</h2>
            <ul class="bp-list">
              <li><b>McKenzie Kyphosis / Lordosis (#53 = A):</b> الدكتورة أكدت إنها <code>Postural</code>.</li>
              <li><b>Thoracic &amp; Cervical Pillars:</b> Superior = <code>cranial, posterior, lateral</code> · Inferior = <code>caudal, anterior, medial</code> | أما <b>Lumbar:</b> Superior = <code>medial</code> · Inferior = <code>lateral</code>.</li>
              <li><b>Forward Head Posture (#49 = B):</b> الـ LOG ثابت والراس هي اللي بتعمل anterior translation، والديسك بينتفخ لقدام (<code>bulged anteriorly</code>).</li>
              <li><b>Mulligan Yellow vs Red (#30 = A):</b> في سلايد Mulligan الـ <code>Osteopenia</code> Yellow flag والـ <code>Osteoporosis</code> Red flag (أما في Manipulation فالـ Osteoporosis Relative CI).</li>
              <li><b>Thoracic Scoliosis rib hump (#9 = A):</b> في نص سلايد p31 مكتوب <code>opposite side</code> بالغلط، لكن رسمة p32 وPT11 أكدوا إن الصح <b><code>same / convex side</code></b>.</li>
              <li><b>سن الـ Kyphosis (سلايد p10):</b> بتزيد غالباً بعد سن <b>40</b>. أما سن <b>50–59</b> في الستات فهو أكبر تغيّر في الزاوية.</li>
              <li><b>FAIR test:</b> الاختصار <b>F</b>lexion, <b>ADduction</b> (مش Abduction), <b>I</b>nternal <b>R</b>otation.</li>
            </ul>
          </div>
        `;
      }

      function renderMatching() {
        const out = [
          `<div class="panel-box" style="border-color:rgba(142,197,252,0.38);background:var(--blue-bg);">
            <div class="panel-title" style="color:var(--blue);">أسئلة التوصيل (${DATA.matching.length} جداول <span dir="ltr">PT10 · PT11</span>)</div>
            <p class="panel-sub" style="margin:0;">دول الـ 3 جداول اللي جم فعلاً في <span dir="ltr">PT10 · PT11</span> (شيلنا الـ 3 بتوع <span dir="ltr">PT7</span>). في وضع <b>اختبر نفسك</b> دوس على المصطلح شمال وبعدين تعريفه يمين.</p>
          </div>`
        ];
        for (const t of DATA.matching) {
          const st = initMatchTable(t);
          if (state.mode === 'cram' || st.reveal) {
            out.push(`
              <div class="match-card">
                <div class="match-head">
                  <div class="match-title">${esc(t.title)}</div>
                  <span class="pill ${t.pt11 ? 'pill-hot' : 'pill-muted'}">${esc(t.tag)}</span>
                </div>
                <table class="match-cram-table">
                  ${t.pairs.map(p => `<tr><td>${esc(p[0])}</td><td>✓ ${esc(p[1])}</td></tr>`).join('')}
                </table>
                ${state.mode === 'quiz' ? `<div class="match-actions"><button type="button" class="m-act-btn" data-mreset="${t.id}">↻ إعادة الجدول</button></div>` : ''}
              </div>
            `);
          } else {
            const matchedCount = Object.keys(st.matched).length;
            const leftHtml = t.pairs.map((p, i) => {
              const isDone = st.matched[i] !== undefined;
              const isSel = st.selectedLeft === i;
              const cls = ['match-btn'];
              if (isDone) cls.push('is-matched');
              else if (isSel) cls.push('is-selected');
              return `<button type="button" class="${cls.join(' ')}" data-mleft="${t.id}:${i}" ${isDone ? 'disabled' : ''}><span class="m-badge">${isDone ? '✓' : (i + 1)}</span><span>${esc(p[0])}</span></button>`;
            }).join('');
            const rightHtml = st.defs.map((d, di) => {
              const isDone = Object.values(st.matched).includes(d.origIdx);
              const isWrong = st.wrongFlash === d.origIdx;
              const cls = ['match-btn'];
              if (isDone) cls.push('is-matched');
              else if (isWrong) cls.push('is-wrong');
              return `<button type="button" class="${cls.join(' ')}" data-mright="${t.id}:${d.origIdx}" ${isDone ? 'disabled' : ''}><span class="m-badge">${isDone ? '✓' : LETTERS[di]}</span><span>${esc(d.text)}</span></button>`;
            }).join('');
            out.push(`
              <div class="match-card">
                <div class="match-head">
                  <div class="match-title">${esc(t.title)}</div>
                  <div class="badges">
                    <span class="pill ${matchedCount === t.pairs.length ? 'pill-new' : 'pill-amber'}" dir="ltr">${matchedCount} / ${t.pairs.length}</span>
                    <span class="pill ${t.pt11 ? 'pill-hot' : 'pill-muted'}">${esc(t.tag)}</span>
                  </div>
                </div>
                <div class="match-grid">
                  <div class="match-col">${leftHtml}</div>
                  <div class="match-col">${rightHtml}</div>
                </div>
                <div class="match-actions">
                  <button type="button" class="m-act-btn" data-mreset="${t.id}">↻ إعادة الجدول</button>
                  <button type="button" class="m-act-btn" data-mreveal="${t.id}">إظهار الحل</button>
                </div>
              </div>
            `);
          }
        }
        return out.join('');
      }

      function renderWritten() {
        const out = [
          `<div class="panel-box" style="border-color:rgba(234,184,108,0.42);background:var(--amber-bg);">
            <div class="panel-title" style="color:var(--amber);">أسئلة الريتن المتوقعة (${DATA.written.length} أسئلة)</div>
            <p class="panel-sub" style="margin:0;">في <span dir="ltr">PT10 · PT11</span> جه سؤالين ريتن في كل امتحان. دول أهم ${DATA.written.length} أسئلة بإجابات مختصرة جاهزة للكتابة.</p>
          </div>`
        ];
        for (const w of DATA.written) {
          out.push(`
            <div class="panel-box">
              <div class="q-head">
                <h3 class="panel-title" style="margin:0;direction:ltr;text-align:left;font-family:'Inter',sans-serif;font-size:14px;">${esc(w.title)}</h3>
                <span class="pill ${w.pt11 ? 'pill-hot' : 'pill-amber'}">${esc(w.tag)}</span>
              </div>
              <div class="written-body">${w.html}</div>
            </div>
          `);
        }
        return out.join('');
      }

      function render() {
        const list = document.getElementById('qList');
        const out = [];

        if (state.filter === 'blueprint') {
          list.innerHTML = renderBlueprint(); updateProgress(); return;
        }
        if (state.filter === 'matching') {
          list.innerHTML = renderMatching(); updateProgress(); return;
        }
        if (state.filter === 'written') {
          list.innerHTML = renderWritten(); updateProgress(); return;
        }
        if (state.filter === 'cards') {
          const q = state.q.trim().toLowerCase();
          const cats = ['all', 'تعديلات الداتا', 'أرقام وزوايا', 'تشوهات القفص', 'مقارنات حاسمة', 'اختبارات SIJ/Piriformis', 'Core & Flags'];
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
              <div class="mc-subpills">
                ${cats.map(cat => `<button type="button" class="mc-sub${cardCat === cat ? ' is-active' : ''}" data-ccat="${esc(cat)}">${cat === 'all' ? 'الكل' : esc(cat)}</button>`).join('')}
              </div>
            </div>
          `;
          function cardHtml(c, iLabel) {
            const isFlip = !!flippedCard[c.uid];
            return `
              <div class="mc-scene" data-cflip="${c.uid}" role="button" tabindex="0">
                <div class="mc-card-3d${isFlip ? ' is-flipped' : ''}">
                  <div class="mc-face mc-front">
                    <div class="mc-face-top"><span class="num-pill">${iLabel}</span><span class="pill pill-amber">${esc(c.cat)}</span></div>
                    <div class="mc-face-q">${esc(c.q)}</div>
                    <div class="mc-hint">اضغط عشان الكارت يلف ↻</div>
                  </div>
                  <div class="mc-face mc-back">
                    <div class="mc-face-top"><span class="num-pill">${iLabel}</span><span class="pill pill-new">الإجابة</span></div>
                    <div class="mc-face-a">${c.ans.map(a => `<div class="mc-ans-bullet">${esc(a)}</div>`).join('')}${c.note ? `<div class="mc-note">${esc(c.note)}</div>` : ''}</div>
                    <div class="mc-hint">اضغط تاني عشان ترجع ↺</div>
                  </div>
                </div>
              </div>
            `;
          }
          if (!pool.length) {
            list.innerHTML = headHtml + '<div class="empty">مفيش كاردات مطابقة.</div>';
          } else if (cardView === 'deck') {
            const cur = pool[cardIdx];
            list.innerHTML = headHtml + `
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
          } else {
            list.innerHTML = headHtml + `<div class="mc-grid">${pool.map((c, idx) => cardHtml(c, `C${idx + 1}`)).join('')}</div>`;
          }
          updateProgress(); return;
        }

        if (state.mode === 'quiz') {
          let qAnswered = 0, qRight = 0;
          for (const it of DATA.items) {
            const pk = state.quiz[it.uid];
            if (pk !== undefined) { qAnswered++; if (pk === it.correctIndex) qRight++; }
          }
          out.push(`
            <div class="quiz-bar">
              <span class="quiz-score">نتيجتك: ${qRight} صح من ${qAnswered} (إجمالي ${DATA.items.length})</span>
              <button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button>
            </div>
          `);
        }

        for (const it of DATA.items) {
          if (!matchesFilter(it)) continue;
          const isSaved = !!state.saved[it.uid];
          const rightText = it.options[it.correctIndex];

          let bodyHtml = '';
          if (state.mode === 'cram') {
            const showOpts = !!expandedOpts[it.uid];
            const optsHtml = showOpts && it.options.length > 2
              ? `<div class="mini-opts">${it.options.map((o, i) => `<span class="mini-opt${i === it.correctIndex ? ' is-right' : ''}">${LETTERS[i]}. ${esc(o)}</span>`).join('')}</div>`
              : '';
            const toggleBtn = it.options.length > 2
              ? `<button class="show-opts-btn" type="button" data-exp="${it.uid}">${showOpts ? 'إخفاء الاختيارات' : 'عرض باقي الاختيارات'}</button>`
              : '';
            bodyHtml = `<div class="cram-ans"><span>✓</span><span>${esc(rightText)}</span></div>${toggleBtn}${optsHtml}`;
            if (it.hook) bodyHtml += `<div class="hook"><b>ملحوظة:</b> ${esc(it.hook)}</div>`;
            if (it.correction) bodyHtml += `<div class="fix-note">${esc(it.correction)}</div>`;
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
            if (answered && it.hook) bodyHtml += `<div class="hook"><b>ملحوظة:</b> ${esc(it.hook)}</div>`;
            if (answered && it.correction) bodyHtml += `<div class="fix-note">${esc(it.correction)}</div>`;
          }

          out.push(`
            <article class="q-card${isSaved ? ' is-saved' : ''}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill">#${it.num}</span>
                  <span class="pill ${badgeClass(it.badge_kind)}">${esc(it.prob_label)}</span>
                  <span class="pill pill-muted">MCQ</span>
                  ${it.pt9_only ? '<span class="pill pill-new">PT9 إضافي</span>' : ''}
                  ${it.correction ? '<span class="pill pill-fix">تعديل</span>' : ''}
                </div>
                <button class="save-btn${isSaved ? ' is-saved' : ''}" type="button" data-save="${it.uid}">${isSaved ? '✓ حفظته' : 'احفظه'}</button>
              </div>
              <div class="src-line">${esc(it.sources.join(' · '))}</div>
              <div class="q-text">${esc(it.text)}</div>
              ${bodyHtml}
            </article>
          `);
        }

        list.innerHTML = out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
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
      document.getElementById('openMatching').addEventListener('click', () => selectFilter('matching'));
      document.getElementById('openWritten').addEventListener('click', () => selectFilter('written'));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
      document.getElementById('resetSaved').addEventListener('click', () => {
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {}; state.quiz = {}; state.wrongFirst = {}; persist(); render();
      });

      document.getElementById('qList').addEventListener('click', (e) => {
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
          const item = DATA.items.find(x => x.uid === id);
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

        const ml = e.target.closest('[data-mleft]');
        if (ml) {
          const [tid, iStr] = ml.dataset.mleft.split(':');
          const st = matchState[tid];
          if (st) { st.selectedLeft = Number(iStr); st.wrongFlash = null; render(); }
          return;
        }
        const mr = e.target.closest('[data-mright]');
        if (mr) {
          const [tid, oStr] = mr.dataset.mright.split(':');
          const st = matchState[tid];
          const origIdx = Number(oStr);
          if (st && st.selectedLeft !== null) {
            if (st.selectedLeft === origIdx) {
              st.matched[st.selectedLeft] = origIdx;
              st.selectedLeft = null;
              st.wrongFlash = null;
            } else {
              st.wrongFlash = origIdx;
              setTimeout(() => { if (matchState[tid]) { matchState[tid].wrongFlash = null; render(); } }, 600);
            }
            render();
          }
          return;
        }
        const mreset = e.target.closest('[data-mreset]');
        if (mreset) { delete matchState[mreset.dataset.mreset]; render(); return; }
        const mrev = e.target.closest('[data-mreveal]');
        if (mrev) {
          const st = matchState[mrev.dataset.mreveal];
          if (st) { st.reveal = true; render(); }
          return;
        }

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
        '__DATA_JSON__': data_json,
        '__TOTAL__': str(stats['total']),
        '__PT10_12__': str(stats['pt10_12']),
        '__PT9_ONLY__': str(stats['pt9_only']),
        '__PT9_START__': str(stats['pt10_12'] + 1),
        '__MULTI__': str(stats['multi']),
        '__PT11__': str(stats['pt11']),
        '__PT10__': str(stats['pt10']),
        '__PT12__': str(stats['pt12']),
        '__POSTMID__': str(stats['postMid']),
        '__CORRECTIONS__': str(stats['corrections']),
        '__MATCHING__': str(stats['matching']),
        '__WRITTEN__': str(stats['written']),
        '__CARDS__': str(stats['cards']),
    }
    html = template
    for key, val in replacements.items():
        html = html.replace(key, val)
    return html


def update_search_index(stats):
    with open(SEARCH_INDEX, 'r', encoding='utf-8') as f:
        entries = json.load(f)

    target_id = 'exam:year-3__therapeutic-exercise__final-mcq'
    new_entry = {
        'id': target_id,
        'route': '/year-3/therapeutic-exercise/final-mcq',
        'courseName': 'Therapeutic Exercises II',
        'examLabel': 'خلاصة الفاينل MCQ (PT9–PT12)',
        'year': 3,
        'kind': 'exam',
        'title': f"ثيرا 2 — خلاصة الفاينل MCQ ({stats['total']} سؤال · PT9–PT12)",
        'snippet': f"{stats['total']} سؤال MCQ من PT9 لحد PT12 بدون صح وغلط وبدون أسئلة PT7/PT8 المنفردة + {stats['matching']} توصيل + {stats['written']} ريتن",
    }

    entries = [e for e in entries if e.get('id') != target_id]
    # Insert right next to the existing therex2 final entries if found
    insert_at = len(entries)
    for idx, e in enumerate(entries):
        if e.get('id') == 'exam:year-3__therapeutic-exercise__final':
            insert_at = idx
            break
    entries.insert(insert_at, new_entry)

    fox_hits = [e for e in entries if 'fox-' in json.dumps(e, ensure_ascii=False)]
    assert len(fox_hits) == 0, f'Found unexpected fox- entries in search-index.json: {fox_hits}'

    with open(SEARCH_INDEX, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False)
    print(f'Updated {SEARCH_INDEX} (total={len(entries)}, fox_hits=0)')


def main():
    items = build_filtered_items()
    matching_tables = [m for m in MATCHING_TABLES if m.get('pt11')]
    stats = compute_stats(items, matching_tables)

    assert len(items) == 83, f'Expected 83 MCQs, got {len(items)}'
    assert all(x['kind'] == 'mcq' for x in items), 'Found non-MCQ item!'
    assert all(any(c in YASMEEN_TAGS for c in x['cohorts']) for x in items), 'Found non-Yasmeen item!'
    assert stats['pt10_12'] == 66, f'Expected 66 PT10-PT12 MCQs, got {stats["pt10_12"]}'
    assert stats['pt9_only'] == 17, f'Expected 17 PT9-only MCQs, got {stats["pt9_only"]}'
    assert stats['matching'] == 3, f'Expected 3 PT10/PT11 matching tables, got {stats["matching"]}'

    css = extract_css()
    html = render_html(items, matching_tables, stats, css)
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f'Wrote {OUT_HTML} ({len(html)} bytes)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    update_search_index(stats)


if __name__ == '__main__':
    main()
