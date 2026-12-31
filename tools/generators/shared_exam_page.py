# -*- coding: utf-8 -*-
"""
Shared standalone exam page engine for Pivot PT12 Year-3 Term-1 finals.
Reuses exact dark warm pivot CSS from tools/generators/thera/build_thera_final.py
and guarantees consistent UX, BiDi/RTL hygiene, Cram/Quiz parity, Written recall mode,
True-only capsule, 3D Flip Flashcards, and strict fox- privacy assertions.
"""

import json
import os
import re

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
THERA_BUILDER = os.path.join(REPO_ROOT, 'tools', 'generators', 'thera', 'build_thera_final.py')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')
CATALOG_TS = os.path.join(REPO_ROOT, 'src', 'data', 'catalog.ts')


def extract_pivot_css():
    with open(THERA_BUILDER, 'r', encoding='utf-8') as f:
        src = f.read()
    m = re.search(r'<style>(.*?)</style>', src, re.S)
    if not m:
        raise RuntimeError('Could not extract <style> block from build_thera_final.py')
    return m.group(1).replace('{{', '{').replace('}}', '}')


EXTRA_CSS = """
    @media (min-width: 680px) { .teaser-row-3 { grid-template-columns: repeat(3, 1fr); } }
    .sum-grid { display: grid; grid-template-columns: 1fr; gap: 10px; }
    @media (min-width: 720px) { .sum-grid { grid-template-columns: repeat(2, 1fr); } }
    .sum-card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px; }
    .sum-card h3 { margin: 0 0 6px; font-size: 13.5px; font-weight: 800; color: var(--cream); display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
    .sum-bullets { direction: ltr; text-align: left; margin: 0; padding-left: 17px; font-family: 'Inter', system-ui, sans-serif; font-size: 12.2px; color: #ddd2c0; line-height: 1.52; }
    .sum-bullets li { margin-bottom: 4px; }
    .wr-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 13px 14px; display: flex; flex-direction: column; gap: 8px;
    }
    .wr-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
    .wr-title { direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 13.8px; font-weight: 700; color: var(--cream); margin: 0; flex: 1; min-width: 190px; }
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
    .wr-body { direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 12.8px; color: var(--text); line-height: 1.58; overflow-wrap: anywhere; }
    .wr-body b { color: var(--cream); }
    .wr-body ul, .wr-body ol { margin: 4px 0; padding-left: 19px; }
    .wr-body li { margin-bottom: 3px; }
    .wr-body p { margin: 4px 0; }
    .tbl-wrap { width: 100%; overflow-x: auto; border: 1px solid var(--border-soft); border-radius: 10px; margin: 5px 0; -webkit-overflow-scrolling: touch; }
    .wr-body table { width: 100%; display: table; border-collapse: collapse; margin: 0; font-size: 12.2px; min-width: 400px; }
    .wr-body th, .wr-body td { border: 1px solid var(--border-soft); padding: 6px 8px; text-align: left; vertical-align: top; }
    .wr-body th { background: rgba(255,255,255,0.06); color: var(--cream); font-weight: 700; }
    .wr-tip { font-size: 11.8px; color: var(--muted); border-right: 3px solid var(--amber); background: rgba(234,184,108,0.08); border-radius: 6px; padding: 5px 9px; }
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
    .sec-banner h2 { margin: 0; font-size: 14px; font-weight: 800; color: var(--cream); }
"""


def upsert_search_index(entry, match_prefix):
    with open(SEARCH_INDEX, 'r', encoding='utf-8') as f:
        entries = json.load(f)
    target_id = entry['id']
    entries = [e for e in entries if e.get('id') != target_id]
    insert_at = len(entries)
    for idx, e in enumerate(entries):
        if str(e.get('route', '')).startswith(match_prefix):
            insert_at = idx
            break
    entries.insert(insert_at, entry)
    assert 'fox-' not in json.dumps(entries, ensure_ascii=False), 'PRIVACY FAIL: fox- found in search-index.json!'
    with open(CATALOG_TS, 'r', encoding='utf-8') as f:
        assert 'fox-' not in f.read(), 'PRIVACY FAIL: fox- found in catalog.ts!'
    with open(SEARCH_INDEX, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False)
    print(f'Updated {SEARCH_INDEX} (+ {target_id}, total={len(entries)}, fox_hits=0)')


def render_exam_page(cfg):
    """
    cfg keys:
      out_path, store_key, title, meta_desc, h1, search_placeholder,
      nav_links: [(href, label), ...],
      intro_title, intro_sub_html, stats_boxes: [(num, lbl), ...], callout_html,
      teasers: [(filter_id, cls, label, arrow_txt), ...],
      sidebar_groups: [(kicker, [(filter_id, label, count_str, extra_cls), ...]), ...],
      default_filter,
      items: list of {uid, num, kind, text, options, correctIndex, sources, tag, tag_cls, cat, hook, correction, filters:[...]},
      written: optional list of {id, rank, tier, title, past_tag, mnemonic, html, tip, filters:[...]},
      predicted: optional {title, sub_html, mcq_uids:[...], tf_uids:[...], written_ids:[...]},
      summaries: list of {tag, tag_cls, title, bullets:[...]},
      blueprint_html: str (HTML for blueprint tab),
      flashcards: list of {uid, cat, q, ans:[...], note},
      card_cats: list of str (excluding 'all'),
    """
    items = cfg['items']
    tfs = [x for x in items if x.get('kind') == 'tf']
    tf_true = [x for x in tfs if x.get('correctIndex') == 0]
    true_list = [
        {
            'num': idx,
            'uid': x['uid'],
            'text': x['text'],
            'sources': ' · '.join(x.get('sources', [])),
            'hook': x.get('hook', ''),
        }
        for idx, x in enumerate(tf_true, 1)
    ]
    tf_stats = {
        'total': len(tfs),
        'true': len(tf_true),
        'false': len(tfs) - len(tf_true),
        'truePct': round(len(tf_true) * 100.0 / len(tfs), 1) if tfs else 0,
        'falsePct': round((len(tfs) - len(tf_true)) * 100.0 / len(tfs), 1) if tfs else 0,
    }

    payload = {
        'storeKey': cfg['store_key'],
        'defaultFilter': cfg.get('default_filter', 'all'),
        'items': items,
        'written': cfg.get('written', []),
        'predicted': cfg.get('predicted', None),
        'trueList': true_list,
        'tfStats': tf_stats,
        'summaries': cfg.get('summaries', []),
        'blueprintHtml': cfg.get('blueprint_html', ''),
        'flashcards': cfg.get('flashcards', []),
        'cardCats': ['all'] + list(cfg.get('card_cats', [])),
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    def esc_html(s):
        return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

    nav_html = '\n'.join(
        f'          <a class="back-pill" href="{esc_html(href)}">{esc_html(lbl)}</a>'
        for href, lbl in cfg.get('nav_links', [('/', 'الرئيسية')])
    )
    stat_html = '\n'.join(
        f'          <div class="stat-box"><div class="stat-num" dir="ltr">{esc_html(num)}</div><div class="stat-lbl">{esc_html(lbl)}</div></div>'
        for num, lbl in cfg.get('stats_boxes', [])
    )
    teaser_html = '\n'.join(
        f'          <button class="teaser-btn {esc_html(cls)}" data-jump="{esc_html(fid)}" type="button"><span>{lbl}</span><span>{esc_html(arr)}</span></button>'
        for fid, cls, lbl, arr in cfg.get('teasers', [])
    )
    sb_parts = []
    default_f = cfg.get('default_filter', 'all')
    for gi, (kicker, rows) in enumerate(cfg.get('sidebar_groups', [])):
        if gi > 0:
            sb_parts.append('      <div class="sb-divider"></div>')
        items_html = []
        for fid, lbl, cnt, xcls in rows:
            act = ' is-active' if fid == default_f else ''
            extra = f' {xcls}' if xcls else ''
            items_html.append(
                f'        <button class="sb-item{extra}{act}" data-filter="{esc_html(fid)}" type="button"><span>{esc_html(lbl)}</span><span class="sb-count" dir="ltr">{esc_html(cnt)}</span></button>'
            )
        sb_parts.append(
            f'      <div class="sb-group">\n        <div class="sb-kicker">{esc_html(kicker)}</div>\n'
            + '\n'.join(items_html)
            + '\n      </div>'
        )
    sidebar_html = '\n'.join(sb_parts)
    callout_block = (
        f'        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);line-height:1.7;">{cfg["callout_html"]}</div>'
        if cfg.get('callout_html')
        else ''
    )
    teaser_block = (
        f'        <div class="teaser-row teaser-row-3">\n{teaser_html}\n        </div>'
        if teaser_html
        else ''
    )

    css = extract_pivot_css() + EXTRA_CSS
    total_cnt = len(items)

    html = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>__TITLE__ | pivot</title>
  <meta name="description" content="__META__" />
  <meta property="og:title" content="__TITLE__ | pivot" />
  <meta property="og:description" content="__META__" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>__CSS__</style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>__H1__</h1>
        </div>
        <div class="nav-links">
__NAV__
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
          <input id="searchInput" type="search" placeholder="__SEARCH__" autocomplete="off" />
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
__SIDEBAR__
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">__INTRO_TITLE__</div>
        <p class="intro-sub">__INTRO_SUB__</p>
        <div class="stat-grid">
__STATS__
        </div>
__CALLOUT__
__TEASERS__
      </section>

      <div class="q-list" id="qList"></div>

      <div class="footer-actions">
        <button class="btn-ghost" id="resetSaved" type="button">تصفير علامات الحفظ</button>
        <button class="btn-ghost" id="scrollTop" type="button">↑ فوق</button>
      </div>
    </main>
  </div>

  <script id="payload" type="application/json">__PAYLOAD__</script>
  <script>
    (function () {
      const DATA = JSON.parse(document.getElementById('payload').textContent);
      const STORE_KEY = DATA.storeKey;
      let state = { saved: {}, quiz: {}, wrongFirst: {}, mode: 'cram', filter: DATA.defaultFilter || 'all', q: '' };
      try {
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {};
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
        try { localStorage.setItem(STORE_KEY, JSON.stringify({ saved: state.saved })); } catch (e) {}
      }
      function esc(s) {
        return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      }
      function updateProgress() {
        let done = 0;
        for (const it of DATA.items) if (state.saved[it.uid]) done++;
        const total = DATA.items.length;
        document.getElementById('savedCounter').textContent = `حفظت ${done} / ${total}`;
        document.getElementById('progFill').style.width = `${total ? Math.round((done / total) * 100) : 0}%`;
      }
      function renderItemCard(it, displayNum) {
        const isSaved = !!state.saved[it.uid];
        const rightText = it.options[it.correctIndex];
        const kindLabel = it.kind === 'tf' ? 'T / F' : 'MCQ';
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
        return `
          <article class="q-card${isSaved ? ' is-saved' : ''}">
            <div class="q-head">
              <div class="badges">
                <span class="num-pill" dir="ltr">#${displayNum}</span>
                ${it.tag ? `<span class="pill ${esc(it.tag_cls || 'pill-amber')}">${esc(it.tag)}</span>` : ''}
                <span class="pill pill-muted">${kindLabel}</span>
                ${it.correction ? '<span class="pill pill-fix">تعديل / تنبيه</span>' : ''}
              </div>
              <button class="save-btn${isSaved ? ' is-saved' : ''}" type="button" data-save="${it.uid}">${isSaved ? '✓ حفظته' : 'احفظه'}</button>
            </div>
            <div class="src-line">${esc((it.sources || []).join(' · '))}</div>
            <div class="q-text">${esc(it.text)}</div>
            ${bodyHtml}
          </article>
        `;
      }
      function renderMnemonics(w) {
        const mnems = w.mnemonics || [];
        if (mnems.length) {
          return `<div class="wr-mnems-wrap">${mnems.map(m => `
            <div class="wr-mnem">
              <div class="mnem-top">
                <span class="mnem-tag">مفتاح الحفظ${m.label ? ` · ${esc(m.label)}` : ''}</span>
              </div>
              <div class="mnem-phrase">«${esc(m.phrase)}»</div>
              <div class="mnem-map">
                ${(m.items || []).map(p => `<div class="mnem-chip"><span class="mnem-ar">${esc(p.ar)}</span><bdi class="mnem-en" dir="ltr">${esc(p.en)}</bdi></div>`).join('')}
              </div>
            </div>
          `).join('')}</div>`;
        }
        return w.mnemonic ? `<div class="wr-mnem"><div class="mnem-phrase">مفتاح الحفظ: ${esc(w.mnemonic)}</div></div>` : '';
      }
      function mnemSearchText(w) {
        return `${w.mnemonic || ''} ${(w.mnemonics || []).map(m => `${m.phrase || ''} ${(m.items || []).map(p => `${p.ar} ${p.en}`).join(' ')}`).join(' ')}`;
      }
      function renderWrittenCard(w, displayLabel) {
        const hidden = wrRecallMode && !wrRevealed[w.id];
        const tierLabel = (w.tier === 'tier1' || w.tier === 't1') ? 'أولوية قصوى' : ((w.tier === 'tier2' || w.tier === 't2') ? 'مرشّح بقوة' : 'تكملة');
        const tierCls = (w.tier === 'tier1' || w.tier === 't1') ? 'pill-hot' : ((w.tier === 'tier2' || w.tier === 't2') ? 'pill-amber' : 'pill-muted');
        return `
          <article class="wr-card">
            <div class="wr-head">
              <h3 class="wr-title">${displayLabel ? `<span class="num-pill" style="margin-right:6px;">${displayLabel}</span>` : ''}${esc(w.title)}</h3>
              <div class="badges">
                <span class="pill ${tierCls}">${tierLabel}</span>
                ${w.past_tag ? `<span class="pill pill-new">${esc(w.past_tag)}</span>` : ''}
              </div>
            </div>
            ${hidden
              ? `<button type="button" class="wr-hide-btn" data-wrrev="${w.id}">اكشف مفتاح الحفظ والإجابة ↓</button>`
              : `${renderMnemonics(w)}
                 <div class="wr-body">${w.html}</div>
                 ${w.tip ? `<div class="wr-tip">${esc(w.tip)}</div>` : ''}`
            }
          </article>
        `;
      }
      function renderPredicted() {
        const p = DATA.predicted;
        if (!p) return '<div class="empty">لا يوجد نموذج متوقع.</div>';
        const q = state.q.trim().toLowerCase();
        const mPool = (p.mcq_uids || []).map(id => DATA.items.find(x => x.uid === id)).filter(Boolean);
        const tPool = (p.tf_uids || []).map(id => DATA.items.find(x => x.uid === id)).filter(Boolean);
        const wPool = (p.written_ids || []).map(id => DATA.written.find(x => x.id === id)).filter(Boolean);
        const allObj = mPool.concat(tPool);
        const out = [
          `<div class="panel-box" style="border-color:rgba(142,197,252,0.44);background:linear-gradient(135deg, rgba(142,197,252,0.12), rgba(34,32,28,0.96));">
            <div class="panel-title" style="color:var(--blue);">${esc(p.title)}</div>
            <p class="panel-sub" style="margin:0;">${p.sub_html}</p>
          </div>`
        ];
        if (state.mode === 'quiz' && allObj.length) {
          let ans = 0, right = 0;
          for (const it of allObj) { const pk = state.quiz[it.uid]; if (pk !== undefined) { ans++; if (pk === it.correctIndex) right++; } }
          out.push(`<div class="quiz-bar"><span class="quiz-score">نتيجة النموذج المتوقع: ${right} صح من ${ans} (إجمالي ${allObj.length})</span><button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button></div>`);
        }
        if (mPool.length) {
          out.push(`<div class="sec-banner"><h2>Part I — Multiple Choice Questions (MCQ)</h2><span class="pill pill-new" dir="ltr">${mPool.length} MCQ</span></div>`);
          mPool.forEach((it, idx) => {
            if (q && !(`${it.text} ${it.options.join(' ')} ${it.hook} ${it.correction}`).toLowerCase().includes(q)) return;
            out.push(renderItemCard(it, idx + 1));
          });
        }
        if (tPool.length) {
          out.push(`<div class="sec-banner"><h2>Part II — True or False</h2><span class="pill pill-new" dir="ltr">${tPool.length} T/F</span></div>`);
          tPool.forEach((it, idx) => {
            if (q && !(`${it.text} ${it.hook} ${it.correction}`).toLowerCase().includes(q)) return;
            out.push(renderItemCard(it, mPool.length + idx + 1));
          });
        }
        if (wPool.length) {
          out.push(`<div class="sec-banner"><h2>Part III — Short Note / Written Questions</h2><button type="button" class="m-act-btn" id="toggleWrRecall">${wrRecallMode ? 'إظهار كل الإجابات' : 'اختبر نفسك (اخفِ الإجابات)'}</button></div>`);
          wPool.forEach((w, idx) => {
            if (q && !(`${w.title} ${mnemSearchText(w)} ${w.html} ${w.tip}`).toLowerCase().includes(q)) return;
            out.push(renderWrittenCard(w, `Q${idx + 1}`));
          });
        }
        return out.join('');
      }
      function renderWritten(f) {
        const q = state.q.trim().toLowerCase();
        const pool = DATA.written.filter(w => f === 'written_all' || (w.filters || []).includes(f));
        const out = [
          `<div class="panel-box" style="border-color:rgba(234,184,108,0.44);background:var(--amber-bg);">
            <div class="q-head" style="margin-bottom:4px;">
              <div class="panel-title" style="color:var(--amber);margin:0;">أسئلة الريتن والمقالي القصير (${pool.length} سؤال)</div>
              <button type="button" class="m-act-btn" id="toggleWrRecall">${wrRecallMode ? 'إظهار كل الإجابات' : 'اختبر نفسك (اخفِ الإجابات)'}</button>
            </div>
            <p class="panel-sub" style="margin:0;">مرتبة من الأهم للأقل بمفاتيح حفظ سريعة وزرار لإخفاء الإجابات للمراجعة.</p>
          </div>`
        ];
        for (const w of pool) {
          if (q && !(`${w.title} ${w.past_tag} ${mnemSearchText(w)} ${w.html} ${w.tip}`).toLowerCase().includes(q)) continue;
          out.push(renderWrittenCard(w, `#${w.rank}`));
        }
        return out.length > 1 ? out.join('') : out[0] + '<div class="empty">مفيش أسئلة مطابقة.</div>';
      }
      function renderTrueOnly() {
        const q = state.q.trim().toLowerCase();
        const s = DATA.tfStats;
        const out = [
          `<div class="true-rule-box">
            <div style="font-size:14px;font-weight:800;color:var(--green);margin-bottom:4px;">جمل True بس في الصح والغلط (${DATA.trueList.length} جملة)</div>
            <p style="font-size:12.2px;color:#e2d9cb;margin:0;line-height:1.6;">
              من <b>${s.total}</b> سؤال صح وغلط: <b>${s.true}</b> إجابتهم <b>True</b> (${s.truePct}%) و<b>${s.false}</b> إجابتهم <b>False</b> (${s.falsePct}%). احفظ جمل الـ True دي كويس وأي تغيير رقم أو كلمة معاكسة بيبقى False.
            </p>
          </div>`
        ];
        for (const t of DATA.trueList) {
          if (q && !(`t${t.num} ${t.text} ${t.hook} ${t.sources}`).toLowerCase().includes(q)) continue;
          const isSaved = !!state.saved[t.uid];
          out.push(`
            <article class="q-card${isSaved ? ' is-saved' : ''}">
              <div class="q-head">
                <div class="badges"><span class="num-pill" dir="ltr">T${t.num}</span><span class="true-pill">TRUE ✓</span></div>
                <button class="save-btn${isSaved ? ' is-saved' : ''}" type="button" data-save="${t.uid}">${isSaved ? '✓ حفظته' : 'احفظه'}</button>
              </div>
              <div class="src-line">${esc(t.sources)}</div>
              <div class="q-text">${esc(t.text)}</div>
              ${t.hook ? `<div class="hook">${esc(t.hook)}</div>` : ''}
            </article>
          `);
        }
        return out.join('');
      }
      function renderSummary() {
        const q = state.q.trim().toLowerCase();
        const cards = DATA.summaries.filter(s => !q || (`${s.tag} ${s.title} ${s.bullets.join(' ')}`).toLowerCase().includes(q)).map(s => `
          <div class="sum-card">
            <h3><span class="pill ${esc(s.tag_cls || 'pill-new')}">${esc(s.tag)}</span><span>${esc(s.title)}</span></h3>
            <ul class="sum-bullets">${s.bullets.map(b => `<li>${esc(b)}</li>`).join('')}</ul>
          </div>
        `).join('');
        return `<div class="sum-grid">${cards || '<div class="empty">مفيش ملخص مطابق.</div>'}</div>`;
      }
      function renderCards() {
        const q = state.q.trim().toLowerCase();
        const ordered = cardOrder.map(i => DATA.flashcards[i]);
        const pool = ordered.filter(c => (cardCat === 'all' || c.cat === cardCat) && (!q || (`${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`).toLowerCase().includes(q)));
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
            <div class="mc-subpills">${DATA.cardCats.map(cat => `<button type="button" class="mc-sub${cardCat === cat ? ' is-active' : ''}" data-ccat="${esc(cat)}">${cat === 'all' ? 'الكل' : esc(cat)}</button>`).join('')}</div>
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
      function renderList(f) {
        const q = state.q.trim().toLowerCase();
        const pool = DATA.items.filter(it => {
          if (f === 'unsaved') { if (state.saved[it.uid]) return false; }
          else if (f === 'mcq') { if (it.kind !== 'mcq') return false; }
          else if (f === 'tf') { if (it.kind !== 'tf') return false; }
          else if (f === 'fixes') { if (!it.correction) return false; }
          else if (f !== 'all' && f !== 'mcq_all' && !(it.filters || []).includes(f)) return false;
          if (!q) return true;
          return (`#${it.num} ${it.cat || ''} ${it.text} ${it.options.join(' ')} ${it.hook || ''} ${it.correction || ''} ${(it.sources || []).join(' ')}`).toLowerCase().includes(q);
        });
        const out = [];
        if (state.mode === 'quiz') {
          let ans = 0, right = 0;
          for (const it of pool) { const pk = state.quiz[it.uid]; if (pk !== undefined) { ans++; if (pk === it.correctIndex) right++; } }
          out.push(`<div class="quiz-bar"><span class="quiz-score">نتيجتك: ${right} صح من ${ans} (إجمالي ${pool.length})</span><button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button></div>`);
        }
        for (const it of pool) out.push(renderItemCard(it, it.num));
        return out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
      }

      function render() {
        const list = document.getElementById('qList');
        const f = state.filter;
        if (f === 'predicted') list.innerHTML = renderPredicted();
        else if (f.startsWith('written_')) list.innerHTML = renderWritten(f);
        else if (f === 'trueonly') list.innerHTML = renderTrueOnly();
        else if (f === 'summary') list.innerHTML = renderSummary();
        else if (f === 'blueprint') list.innerHTML = DATA.blueprintHtml || '<div class="empty">لا يوجد.</div>';
        else if (f === 'cards') list.innerHTML = renderCards();
        else list.innerHTML = renderList(f);
        updateProgress();
      }
      function setDrawer(open) {
        document.getElementById('filtersStrip').classList.toggle('is-open', open);
        document.getElementById('drawerScrim').classList.toggle('is-open', open);
      }
      function selectFilter(f) {
        document.querySelectorAll('.sb-item').forEach(c => c.classList.toggle('is-active', c.dataset.filter === f));
        state.filter = f; setDrawer(false); render(); window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      document.getElementById('modeCram').addEventListener('click', () => {
        state.mode = 'cram'; document.getElementById('modeCram').classList.add('is-active'); document.getElementById('modeQuiz').classList.remove('is-active'); render();
      });
      document.getElementById('modeQuiz').addEventListener('click', () => {
        state.mode = 'quiz'; document.getElementById('modeQuiz').classList.add('is-active'); document.getElementById('modeCram').classList.remove('is-active'); render();
      });
      document.getElementById('searchInput').addEventListener('input', (e) => { state.q = e.target.value; render(); });
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {
        const btn = e.target.closest('.sb-item'); if (btn) selectFilter(btn.dataset.filter);
      });
      document.querySelectorAll('[data-jump]').forEach(btn => btn.addEventListener('click', () => selectFilter(btn.dataset.jump)));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
      document.getElementById('resetSaved').addEventListener('click', () => {
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {}; state.quiz = {}; state.wrongFirst = {}; persist(); render();
      });

      document.getElementById('qList').addEventListener('click', (e) => {
        const wrTog = e.target.closest('#toggleWrRecall');
        if (wrTog) { wrRecallMode = !wrRecallMode; Object.keys(wrRevealed).forEach(k => delete wrRevealed[k]); render(); return; }
        const wrRev = e.target.closest('[data-wrrev]');
        if (wrRev) { wrRevealed[wrRev.dataset.wrrev] = true; render(); return; }

        const save = e.target.closest('[data-save]');
        if (save) { const id = save.dataset.save; if (state.saved[id]) delete state.saved[id]; else state.saved[id] = 1; persist(); render(); return; }
        const exp = e.target.closest('[data-exp]');
        if (exp) { expandedOpts[exp.dataset.exp] = !expandedOpts[exp.dataset.exp]; render(); return; }
        const pick = e.target.closest('[data-pick]');
        if (pick) {
          const [id, idxStr] = pick.dataset.pick.split(':');
          const idx = Number(idxStr);
          const item = DATA.items.find(x => x.uid === id);
          const isFirst = state.quiz[id] === undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {
            if (idx === item.correctIndex && isFirst) { state.saved[id] = 1; persist(); }
            else if (idx !== item.correctIndex && isFirst) { state.wrongFirst[id] = 1; }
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
          for (let i = cardOrder.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const t = cardOrder[i]; cardOrder[i] = cardOrder[j]; cardOrder[j] = t; }
          cardIdx = 0; render(); return;
        }
        const cnav = e.target.closest('[data-cnav]');
        if (cnav) {
          const q = state.q.trim().toLowerCase();
          const poolLen = DATA.flashcards.filter(c => (cardCat === 'all' || c.cat === cardCat) && (!q || (`${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`).toLowerCase().includes(q))).length || 1;
          cardIdx = (cardIdx + Number(cnav.dataset.cnav) + poolLen) % poolLen; render(); return;
        }
        const cflip = e.target.closest('[data-cflip]');
        if (cflip) { flippedCard[cflip.dataset.cflip] = !flippedCard[cflip.dataset.cflip]; render(); }
      });

      render();
    })();
  </script>
</body>
</html>
"""

    reps = {
        '__TITLE__': esc_html(cfg['title']),
        '__META__': esc_html(cfg['meta_desc']),
        '__CSS__': css,
        '__H1__': esc_html(cfg['h1']),
        '__NAV__': nav_html,
        '__TOTAL__': str(total_cnt),
        '__SEARCH__': esc_html(cfg['search_placeholder']),
        '__SIDEBAR__': sidebar_html,
        '__INTRO_TITLE__': cfg['intro_title'],
        '__INTRO_SUB__': cfg['intro_sub_html'],
        '__STATS__': stat_html,
        '__CALLOUT__': callout_block,
        '__TEASERS__': teaser_block,
        '__PAYLOAD__': data_json,
    }
    for k, v in reps.items():
        html = html.replace(k, v)

    os.makedirs(os.path.dirname(cfg['out_path']), exist_ok=True)
    with open(cfg['out_path'], 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Wrote {cfg['out_path']} ({len(html)} bytes, items={total_cnt}, tf={len(tfs)}, written={len(cfg.get('written', []))}, cards={len(cfg.get('flashcards', []))})")
    return html
