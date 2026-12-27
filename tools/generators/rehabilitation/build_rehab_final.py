# -*- coding: utf-8 -*-
"""
Builds the PUBLIC Principles of Rehabilitation Final Question Bank for PT12:
  Output: public/year-3/rehabilitation/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/rehabilitation/final

Reuses the proven, zero-overflow pivot standalone exam engine from build_thera_final.py,
customized strictly for Rehabilitation (Weeks 1–8 ONLY, Dr. Mohamed Fathy / Dr. Torad slides).
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'rehabilitation', 'final.html')

sys.path.insert(0, SCRIPT_DIR)
from data_final_core import (  # noqa: E402
    build_raw_questions,
    MATCHING_TABLES,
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
        'postMid': sum(1 for x in items if x['post_mid']),
        'recent': sum(1 for x in items if x['pt12'] or x['pt11']),
        'repeat': sum(1 for x in items if x['freq'] >= 2),
        'corrections': sum(1 for x in items if x['correction']),
        'matching': len(MATCHING_TABLES),
        'cards': len(FLASHCARDS),
        'trueRule': len(true_list),
    }


def extract_css_from_thera():
    """Reuse exact battle-tested CSS from build_thera_final.py (zero duplication drift)."""
    thera_path = os.path.join(REPO_ROOT, 'tools', 'generators', 'thera', 'build_thera_final.py')
    src = open(thera_path, encoding='utf-8').read()
    s = src.index('  <style>')
    e = src.index('  </style>') + len('  </style>')
    # Unescape double-braces from f-string template inside build_thera_final.py
    return src[s:e].replace('{{', '{').replace('}}', '}')


def render_html(items, true_list, stats):
    css_block = extract_css_from_thera()
    payload = {
        'items': items,
        'trueList': true_list,
        'matching': MATCHING_TABLES,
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
  <title>Principles of Rehabilitation — أسئلة الفاينل ({stats['total']} سؤال) | pivot</title>
  <meta name="description" content="أسئلة مبادئ التأهيل (أسابيع 1–8 فقط) من امتحانات وبنوك PT12 وPT11 وPT8 وPT7 وPT6 و2017 بدون تكرار، مع التوصيل وكاردات الأرقام." />
  <meta property="og:title" content="Principles of Rehabilitation — أسئلة الفاينل | pivot" />
  <meta property="og:description" content="{stats['total']} سؤال بدون تكرار لحد Wheelchair وAccessibility + 6 توصيل + 34 كارت أرقام." />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
{css_block}
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>مبادئ التأهيل — أسئلة الفاينل ({stats['total']})</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/rehabilitation/lectures">المحاضرات (8)</a>
          <a class="back-pill" href="/year-3/rehabilitation/mid-compilation">الميد</a>
          <a class="back-pill" href="/">الرئيسية</a>
          <span class="counter-pill" id="savedCounter">حفظت 0 / {stats['total']}</span>
        </div>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
      <div class="controls-row">
        <div class="mode-switch" role="tablist" aria-label="وضع المذاكرة">
          <button class="mode-btn is-active" id="modeCram" type="button">حفظ سريع</button>
          <button class="mode-btn" id="modeQuiz" type="button">اختبر نفسك</button>
        </div>
        <div class="search-box">
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم (Wheelchair, 1:12, FIM, Berg, IQ...)" />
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
        <div class="sb-kicker">الأسئلة ({stats['total']})</div>
        <button class="sb-item is-active" data-filter="all" type="button"><span>الكل</span><span class="sb-count">{stats['total']}</span></button>
        <button class="sb-item" data-filter="must" type="button"><span>أهم أسئلة</span><span class="sb-count">{stats['must']}</span></button>
        <button class="sb-item sb-item-blue" data-filter="postmid" type="button"><span>بعد الميد</span><span class="sb-count">{stats['postMid']}</span></button>
        <button class="sb-item" data-filter="recent" type="button"><span>PT12 و PT11</span><span class="sb-count">{stats['recent']}</span></button>
        <button class="sb-item" data-filter="repeat" type="button"><span>اتكررت قبل كده</span><span class="sb-count">{stats['repeat']}</span></button>
        <button class="sb-item" data-filter="mcq" type="button"><span>MCQ</span><span class="sb-count">{stats['mcq']}</span></button>
        <button class="sb-item" data-filter="tf" type="button"><span>True / False</span><span class="sb-count">{stats['tf']}</span></button>
        <button class="sb-item" data-filter="fixes" type="button"><span>فيها تعديل</span><span class="sb-count">{stats['corrections']}</span></button>
        <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">باقي المراجعة</div>
        <button class="sb-item sb-item-blue" data-filter="matching" type="button"><span>التوصيل</span><span class="sb-count">{stats['matching']}</span></button>
        <button class="sb-item sb-item-blue" data-filter="blueprint" type="button"><span>شكل الامتحان</span><span class="sb-count">ملخص</span></button>
        <button class="sb-item sb-item-mc" data-filter="cards" type="button"><span>كاردات الأرقام</span><span class="sb-count">{stats['cards']}</span></button>
        <button class="sb-item sb-item-true" data-filter="trueonly" type="button"><span>جمل True بس</span><span class="sb-count">{stats['trueRule']}</span></button>
      </div>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">أسئلة فاينل مبادئ التأهيل (أسابيع 1–8 فقط)</div>
        <p class="intro-sub">
          مجمّع هنا أسئلة <b>PT12 Quiz 1</b> والميد وتقاطعات <b>PT11</b> مع فاينل <b>PT8</b> وكويزات القسم الـ 4 وبنك <b>Therapistata</b> وحالات <b>FIM</b> وامتحانات <b>PT7 · PT6 · 2017</b> بدون تكرار — ومتشال منها المحاضرتين الملغيين (<b>Week 9 &amp; 10</b>) ومواضيع <b>PT11</b> الزيادة.
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">{stats['total']}</div><div class="stat-lbl">سؤال</div></div>
          <div class="stat-box"><div class="stat-num">{stats['mcq']}</div><div class="stat-lbl">MCQ</div></div>
          <div class="stat-box"><div class="stat-num">{stats['tf']}</div><div class="stat-lbl">True / False</div></div>
          <div class="stat-box"><div class="stat-num">{stats['matching']} + {stats['cards']}</div><div class="stat-lbl">توصيل + كارت</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);line-height:1.75;">
          <b>خلي بالك قبل الامتحان (الأربعاء 30/12 · 12:30–1:30 إلكتروني):</b><br/>
          • المنهج <b>8 أسابيع بس</b> لحد <span dir="ltr">Wheelchair · Accessibility</span> — <span dir="ltr">Week 9</span> (Inpatient/Transfers) و <span dir="ltr">Week 10</span> (Classification/Prosthesis) <b>ملغيين</b>، و <span dir="ltr">Vascular · Proprioception · Communication</span> مش معانا.<br/>
          • أهم غلطات اتصلّحت من الفايلات القديمة: <code>Mrs. M Bathing = 2</code> (مش 3) · <code>Sink rim = 34"</code> (مش 35") · <code>Berg &lt;45</code> (greater risk) · <code>Toilet: 36" rear / 42" side</code>.
        </div>
        <div class="teaser-row">
          <button class="teaser-btn t-blue" id="openBlueprint" type="button">
            <span>شكل الامتحان وتحليل الدكتور</span><span>افتحه ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openMatching" type="button">
            <span>أسئلة التوصيل ({stats['matching']} جداول)</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openCards" type="button">
            <span>كاردات الأرقام السريعة ({stats['cards']})</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-green" id="openTrueRule" type="button">
            <span>جمل True بس في الصح والغلط</span><span>{stats['trueRule']} جملة ←</span>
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
      const STORE_KEY = 'pt12_rehab_final_bank_v1';
      let state = {{ saved: {{}}, quiz: {{}}, wrongFirst: {{}}, mode: 'cram', filter: 'all', q: '' }};
      let expandedOpts = {{}};
      let cardView = 'deck';
      let cardCat = 'all';
      let cardIdx = 0;
      let cardOrder = DATA.flashcards.map((_, i) => i);
      let flippedCard = {{}};
      let matchState = {{}};
      const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F', 'G'];

      try {{
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') {{
            state.saved = parsed.saved || {{}};
            state.quiz = parsed.quiz || {{}};
          }}
        }}
      }} catch (_) {{}}

      function persist() {{
        try {{
          localStorage.setItem(STORE_KEY, JSON.stringify({{ saved: state.saved, quiz: state.quiz }}));
        }} catch (_) {{}}
      }}
      function esc(s) {{
        return String(s ?? '')
          .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      }}
      function shuffleArr(arr) {{
        const a = arr.slice();
        for (let i = a.length - 1; i > 0; i--) {{
          const j = Math.floor(Math.random() * (i + 1));
          const t = a[i]; a[i] = a[j]; a[j] = t;
        }}
        return a;
      }}
      function initMatchTable(t) {{
        if (!matchState[t.id]) {{
          matchState[t.id] = {{
            defs: shuffleArr(t.pairs.map((p, i) => ({{ origIdx: i, text: p[1] }}))),
            selectedLeft: null,
            matched: {{}},
            wrongFlash: null,
            reveal: false,
          }};
        }}
        return matchState[t.id];
      }}
      function updateProgress() {{
        const total = DATA.items.length;
        const done = DATA.items.filter(x => state.saved[x.uid]).length;
        document.getElementById('savedCounter').textContent = `حفظت ${{done}} / ${{total}}`;
        document.getElementById('progFill').style.width = (total ? (done / total) * 100 : 0) + '%';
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
        if (f === 'postmid' && !it.post_mid) return false;
        if (f === 'recent' && !(it.pt12 || it.pt11)) return false;
        if (f === 'repeat' && it.freq < 2) return false;
        if (f === 'mcq' && it.kind !== 'mcq') return false;
        if (f === 'tf' && it.kind !== 'tf') return false;
        if (f === 'fixes' && !it.correction) return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        const hay = (`#${{it.num}} ${{it.num}} ${{it.topic}} ${{it.text}} ${{it.options.join(' ')}} ${{it.hook}} ${{it.correction}} ${{it.sources.join(' ')}}`).toLowerCase();
        return hay.includes(q);
      }}

      function renderBlueprint() {{
        return `
          <div class="panel-box" style="border-color:rgba(234,184,108,0.48);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
            <h2 class="panel-title" style="color:var(--amber);">شكل الامتحان وتحليل أسلوب د. محمد فتحي</h2>
            <ul class="bp-list">
              <li><b>الامتحان إلكتروني (الأربعاء 30/12 · 12:30–1:30، ساعة واحدة):</b> يعني أسئلة موضوعية بالكامل (<b>MCQ · True/False · Dual A/B/C/D</b> اللي بتتكرر في بنك القسم) — مفيش مقالي طويل.</li>
              <li><b>الدكتور والمنهج بالظبط:</b> د. محمد فتحي شرح من نفس سلايدات <b>د. أحمد طراد</b> للأسابيع <b>1–8 فقط</b>، ولغى آخر محاضرتين (<span dir="ltr">Week 9: Inpatient/Positioning/Draping/Transfers</span> · <span dir="ltr">Week 10: Classification/Prosthesis/Calipers</span>). ومواضيع <b>PT11</b> الزيادة (<span dir="ltr">Proprioception · Vascular · Communication</span>) <b>مش في منهج PT12</b>.</li>
              <li><b>أكبر ثِقل في الفاينل:</b> الميدتيرم وقف عند <b>Week 6</b> (سلايد 35 في Gait Devices)، يعني <b><span dir="ltr">Wheelchair (Week 7)</span> · <span dir="ltr">Accessibility &amp; Universal Design (Week 8)</span></b> متامتحنّاش عليهم لسه — دول أول أولوية وأعلى نسبة أسئلة أرقام وتبديل.</li>
              <li><b>دماغ د. محمد فتحي (من PT12 Quiz 1 وميد PT12 وميد PT11):</b> بيحب الحالات الرقمية القصيرة زي <span dir="ltr"><code>IQ 60</code> · <code>IQ 45</code> · <code>Berg 41/56</code> · <code>Delirium vs Dementia</code> · <code>Mrs. M FIM</code> · <code>Nagi secondary impairment</code> · <code>ICF Capacity vs Performance</code></span>، ومعاها فخاخ التبديل من كويزات القسم (زي <code>rear/side grab bars</code> · <code>seat length/height</code>).</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">ورقة الأرقام المجمّعة (للحفظ السريع)</h2>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead>
                  <tr><th>الجزء</th><th>الأرقام الأساسية</th></tr>
                </thead>
                <tbody>
                  <tr><td><b>ADA Ramps (W8)</b></td><td dir="ltr" style="text-align:right;">Max slope <b>1:12</b> · Width <b>≥36"</b> · Landing <b>≥60" (5 ft sq)</b> · Handrails both sides if rise <b>&gt;6"</b> or len <b>&gt;72"</b> · Cross slope <b>&lt;1:50</b> · Threshold <b>3/4"</b> sliding / <b>1/2"</b> other</td></tr>
                  <tr><td><b>Doorways (W8)</b></td><td dir="ltr" style="text-align:right;">Clear width <b>≥32"</b> (open 90°) · Clear height <b>≥80"</b> (NOT 50") · Lever/loop handles</td></tr>
                  <tr><td><b>Stairs (W8)</b></td><td dir="ltr" style="text-align:right;">Tread <b>≥11"</b> · Max nosing <b>1½"</b> (NOT 2.5") · Underside slope <b>≥60°</b> (NOT 30°) · Handrail ext. <b>12"</b> · Riser diff trips at <b>1/8"</b></td></tr>
                  <tr><td><b>Elevators (W8)</b></td><td dir="ltr" style="text-align:right;">Call <b>42"</b> · Lantern <b>≥72"</b> · Reopen <b>5" &amp; 29"</b> · Floor buttons <b>54"</b> side / <b>48"</b> front max · Emerg <b>≥35"</b> · Comm <b>≤48"</b> · Car <b>54"×80"</b> (68" alt) · Light <b>≥5 fc</b></td></tr>
                  <tr><td><b>Toilet &amp; Sink (W8)</b></td><td dir="ltr" style="text-align:right;">Toilet <b>17"–19"</b> · Grab bars: <b>36" REAR / 42" SIDE</b> · Flush <b>≤44"</b> | Sink rim <b>≤34"</b> · Knee <b>≥29"</b> · Bowl bottom <b>≥27"</b> · Under <b>30"×19"</b> · Depth <b>≤6½"</b> · Floor <b>30"×48" FWD</b></td></tr>
                  <tr><td><b>Wheelchair Fit (W7)</b></td><td dir="ltr" style="text-align:right;">Width: trochanter <b>+2"</b> (hand/side) · Length: buttock→pop <b>−2"</b> (2–3 fingers) · Height: heel→pop <b>+2"</b> (90°/90°) · Armrest: olecranon <b>+1"+cushion</b> · Back: axilla <b>−4"</b> (4 fingers)</td></tr>
                  <tr><td><b>W/C Types (W7)</b></td><td dir="ltr" style="text-align:right;">Heavy-duty <b>&gt;200–250 lbs</b> (up to <b>600 lbs</b>) · Amputee: axle <b>2" behind COG</b> · Indoor: front drive · Sports: no armrests, low back</td></tr>
                  <tr><td><b>Gait Devices (W6)</b></td><td dir="ltr" style="text-align:right;">P-bars: <b>4" wider · 15–20°</b> · Walker/Cane: <b>15–25°</b> · Axillary: <b>2–3 fingers · 6" at 45° · 20–30°</b> · Forearm cuff: <b>1–1.5"</b> · TTWB <b>15–20%</b> · PWB <b>35–40%</b></td></tr>
                  <tr><td><b>FIM &amp; Berg (W5)</b></td><td dir="ltr" style="text-align:right;">FIM: <b>18 items</b> (13M+5C), 7-level ordinal, <b>18–126</b>, <b>72h</b> adm/DC | Berg: <b>14 items</b> (0–4, max <b>56</b>), <b>&lt;45</b> fall risk, <b>8 pts</b> change, <b>360°</b>, NO gait</td></tr>
                  <tr><td><b>IQ (PT12, W3)</b></td><td dir="ltr" style="text-align:right;"><b>≥125</b> Superior · <b>90–110</b> Avg · <b>70–89</b> Borderline · <b>52–69</b> Mild · <b>36–51</b> Moderate · <b>20–35</b> Severe · <b>&lt;20</b> Profound</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">أهم 8 أخطاء في الفايلات القديمة (ماتقعش فيها)</h2>
            <ul class="bp-list">
              <li><b>Mrs. M Bathing FIM:</b> <code>Rehab_Questions p8/p32</code> مظللة <code>3 (Mod)</code> بالغلط — الصح <b><code>2 (Max Assist)</code></b> (4/10 أجزاء = 40%).</li>
              <li><b>Sink max rim height:</b> ملف <code>Important_numbers_lec_8 p4</code> كاتب <code>35"</code> بالغلط — السلايد الأصلية كاتبة <b><code>34"</code></b>.</li>
              <li><b>Berg Balance cutoff:</b> <code>Rehab_Hints p20</code> كاتب <code>&gt;45</code> بالغلط — الصح <b><code>&lt;45</code> = greater risk of falling</b> (مش moderate).</li>
              <li><b>IQ 20–25:</b> مفتاح <code>Therapistata p42</code> كاتب <code>C</code> بالغلط — الصح <b><code>D</code> (Severe MR = 20–35)</b>.</li>
              <li><b>فرق IQ بين PT12 وPT11:</b> سلايد PT12 كاتبة <b>Borderline <code>70–89</code> وMild <code>52–69</code></b> (سلايد PT11 كانت <code>69–89</code> و<code>52–67</code>).</li>
              <li><b>ICF Body Functions:</b> <code>Therapistata L2 #9</code> كاتب <code>C</code> بالغلط — <code>structure of shoulder</code> تحت <b>Body Structure</b> فالإجابة <b><code>A</code></b>.</li>
              <li><b>Type of edema:</b> <code>Rehab_Questions p23 #39</code> كاتب <code>C</code> بالغلط — نوع الإيديما بـ <b>Palpation</b> فالإجابة <b><code>B</code></b>.</li>
              <li><b>Coordination Grade 1:</b> سلايد <code>REHABILITATION_5_.pdf</code> عدّلت خطأ د. طراد المطبعي؛ <code>Grade 1 = Do movement</code> (مش with difficulty).</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">المصادر اللي اتبنى منها البنك</h2>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead>
                  <tr><th>المصدر</th><th>التغطية</th><th>ملحوظة</th></tr>
                </thead>
                <tbody>
                  <tr style="background:rgba(142,197,252,0.12);"><td><b>PT12 Quiz 1 + Mid</b></td><td dir="ltr" style="text-align:right;">10 MCQ + 4 recall</td><td>أقرب صورة لأسلوب د. محمد فتحي</td></tr>
                  <tr style="background:rgba(194,208,159,0.14);"><td><b>PT11 Mid &amp; Final</b></td><td dir="ltr" style="text-align:right;">15 MCQ + overlap</td><td>اتصفّى لـ Weeks 1–3 بس (بدون Vascular/Proprio/Comm)</td></tr>
                  <tr><td><b>PT8 Final</b></td><td dir="ltr" style="text-align:right;">Weeks 1–8 items</td><td>Dual A/B/C/D + T/F — نفس أسلوب فخاخ القسم</td></tr>
                  <tr><td><b>Quizzes 1–4 + Therapistata</b></td><td dir="ltr" style="text-align:right;">W1–W8 full</td><td>فيهم كل أسئلة Wheelchair (23) وAccessibility (20)</td></tr>
                  <tr><td><b>Rehab_Lec_5_Q (FIM)</b></td><td dir="ltr" style="text-align:right;">17 Mrs. M cases</td><td>المصدر المباشر لحالات FIM في كويز 3</td></tr>
                  <tr><td><b>PT6 / PT7 / 2017</b></td><td dir="ltr" style="text-align:right;">Weeks 1–4</td><td>متشال منهم أسئلة W9/W10</td></tr>
                </tbody>
              </table>
            </div>
          </div>
        `;
      }}

      function renderMatching() {{
        const out = [
          `<div class="panel-box" style="border-color:rgba(142,197,252,0.38);background:var(--blue-bg);">
            <div class="panel-title" style="color:var(--blue);">أسئلة التوصيل (${{DATA.matching.length}} جداول)</div>
            <p class="panel-sub" style="margin:0;">أهم مقارنات <b>Universal Design</b> و<b>Wheelchair</b> و<b>Gait</b> و<b>IQ</b> و<b>Team</b>. في وضع <b>اختبر نفسك</b> دوس على المصطلح شمال وبعدين تعريفه يمين.</p>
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
                  <button type="button" class="m-act-btn" data-mreveal="${{t.id}}">إظهار الحل</button>
                </div>
              </div>
            `);
          }}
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
        if (state.filter === 'cards') {{
          const q = state.q.trim().toLowerCase();
          const cats = ['all', 'أخطاء الفايلات', 'أرقام Accessibility', 'مقاسات Wheelchair', 'Gait و FIM و Berg', 'Team و Disability'];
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
                <span class="mc-title">كاردات الأرقام السريعة (${{pool.length}})</span>
                <div class="mc-view-btns">
                  <button type="button" class="mc-sub${{cardView === 'deck' ? ' is-active' : ''}}" data-cview="deck">كارت واحد</button>
                  <button type="button" class="mc-sub${{cardView === 'grid' ? ' is-active' : ''}}" data-cview="grid">عرض الكل</button>
                  <button type="button" class="mc-sub" data-cshuffle="1">خلط</button>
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
                    <div class="mc-face-top"><span class="num-pill">${{iLabel}}</span><span class="true-pill">الإجابة</span></div>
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
              <div style="font-size:14px;font-weight:800;color:var(--green);margin-bottom:4px;">جمل True بس في الصح والغلط</div>
              <p style="font-size:12.2px;color:#e2d9cb;margin:0;line-height:1.6;">
                من <b>${{DATA.stats.tf}}</b> سؤال صح وغلط في البنك، <b>${{DATA.stats.tfFalse}}</b> منهم False (${{DATA.stats.tfFalsePct}}%) و<b>${{DATA.stats.tfTrue}}</b> True (${{DATA.stats.tfTruePct}}%).
                دي جمل الـ True اللي تحفظها — وأي جملة غيرها فيها تغيير رقم (زي <i>1:20 vs 1:12</i> أو <i>2.5 vs 1.5</i> أو <i>33 vs 17–19</i> أو <i>7 vs 4 fingers</i>) بتكون غالباً False.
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
              <span class="quiz-score">نتيجتك: ${{qRight}} صح من ${{qAnswered}} (إجمالي ${{DATA.items.length}})</span>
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
            if (it.hook) bodyHtml += `<div class="hook"><b>ملحوظة:</b> ${{esc(it.hook)}}</div>`;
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
            if (answered && it.hook) bodyHtml += `<div class="hook"><b>ملحوظة:</b> ${{esc(it.hook)}}</div>`;
            if (answered && it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
          }}

          out.push(`
            <article class="q-card${{isSaved ? ' is-saved' : ''}}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill">#${{it.num}}</span>
                  <span class="pill ${{badgeClass(it.badge_kind)}}">${{esc(it.prob_label)}}</span>
                  <span class="pill pill-muted">${{kindLabel}}</span>
                  ${{it.correction ? '<span class="pill pill-fix">تعديل</span>' : ''}}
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
      document.getElementById('openCards').addEventListener('click', () => selectFilter('cards'));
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
    print(f'Wrote {OUT_HTML} ({len(out_html.encode("utf-8"))} bytes)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))


if __name__ == '__main__':
    main()
