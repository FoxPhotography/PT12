# -*- coding: utf-8 -*-
"""
Zero-loss Migrator for PT Hub (PT12):
Converts all 41+ legacy static HTML exam/summary/oral/dashboard pages into
typed ExamPagePayload JSON files inside public/data/exams/ plus a global
search-index.json for the DesignBookmark Command Palette.
"""

import json
import os
import re
import subprocess
import sys
from bs4 import BeautifulSoup, Tag

sys.stdout.reconfigure(encoding='utf-8')

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CATALOG_TS = os.path.join(ROOT, 'src', 'data', 'catalog.ts')
OUT_DIR = os.path.join(ROOT, 'public', 'data', 'exams')
INDEX_PATH = os.path.join(ROOT, 'public', 'data', 'search-index.json')

os.makedirs(OUT_DIR, exist_ok=True)


def clean_ws(s: str) -> str:
    return re.sub(r'\s+', ' ', s or '').strip()


def inner_html(el: Tag) -> str:
    return ''.join(str(c) for c in el.contents).strip()


def eval_js_var(script_text: str, var_name: str):
    """Safely evaluate a plain JS array/object variable from a <script> block using Node vm."""
    m = re.search(rf'(?:const|let|var)\s+{re.escape(var_name)}\s*=\s*', script_text)
    if not m:
        return None
    start = m.end()
    # Find balanced bracket/brace slice starting at first [ or {
    while start < len(script_text) and script_text[start] not in '[{':
        start += 1
    if start >= len(script_text):
        return None
    open_ch = script_text[start]
    close_ch = ']' if open_ch == '[' else '}'
    depth = 0
    in_str = None
    esc = False
    i = start
    while i < len(script_text):
        ch = script_text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == in_str:
                in_str = None
        else:
            if ch in ('"', "'", '`'):
                in_str = ch
            elif ch == '/' and i + 1 < len(script_text) and script_text[i + 1] == '/':
                nl = script_text.find('\n', i)
                if nl == -1:
                    break
                i = nl
            elif ch == '/' and i + 1 < len(script_text) and script_text[i + 1] == '*':
                endc = script_text.find('*/', i + 2)
                if endc == -1:
                    break
                i = endc + 1
            elif ch == open_ch:
                depth += 1
            elif ch == close_ch:
                depth -= 1
                if depth == 0:
                    expr = script_text[start:i + 1]
                    node_code = f"const vm=require('vm');const res=vm.runInNewContext('('+{json.dumps(expr)}+')');console.log(JSON.stringify(res));"
                    out = subprocess.run(['node', '-'], input=node_code, stdout=subprocess.PIPE, check=True, text=True, encoding='utf-8').stdout
                    return json.loads(out)
        i += 1
    return None


def parse_table_node(tbl: Tag, title: str = ''):
    rows_tags = tbl.select('tr')
    if not rows_tags:
        return None
    first_cells = [clean_ws(c.get_text(' ', strip=True)) for c in rows_tags[0].select('th, td')]
    has_th = bool(rows_tags[0].select('th'))
    if has_th and len(rows_tags) > 1:
        headers = first_cells
        data_trs = rows_tags[1:]
    else:
        headers = first_cells if len(rows_tags) == 1 else [f'عمود {i+1}' for i in range(len(first_cells))]
        data_trs = rows_tags[1:] if len(rows_tags) > 1 else []
    rows = []
    for tr in data_trs:
        cells = [inner_html(td) for td in tr.select('th, td')]
        if cells:
            while len(cells) < len(headers):
                cells.append('')
            rows.append(cells[:len(headers)])
    if not headers or not rows:
        return None
    return {'kind': 'compare', 'title': title, 'headers': headers, 'rows': rows}


def extract_summary_cards_from_container(container: Tag, id_prefix: str):
    """Extract clean structured SummaryCardData list converting all <table> into responsive compare nodes."""
    cards = []
    # Check structured .card blocks inside .summary first
    card_els = container.select('.card')
    if not card_els:
        card_els = [c for c in container.select('.summary, .summary-item, .content-card') if not c.find_parent(class_='card')]
    if not card_els and container.name in ('div', 'section'):
        # Check direct tables or prose inside summary-box
        sum_div = container.select_one('.summary')
        if sum_div:
            card_els = [sum_div]

    for idx, cel in enumerate(card_els, 1):
        title_txt = ''
        ht = cel.select_one(':scope > h4, :scope > h3, :scope > .subsection-title, :scope > .card-title')
        if ht:
            title_txt = clean_ws(ht.get_text(' ', strip=True))
            ht.decompose()
        else:
            title_txt = f'ملخص {idx}'

        nodes = []
        # Walk children preserving tables and callouts in order
        buf = []
        for child in cel.children:
            if isinstance(child, Tag):
                if child.name == 'table':
                    if buf:
                        h_str = ''.join(buf).strip()
                        if clean_ws(BeautifulSoup(h_str, 'html.parser').get_text()):
                            nodes.append({'kind': 'html', 'html': h_str})
                        buf = []
                    t_node = parse_table_node(child)
                    if t_node:
                        nodes.append(t_node)
                elif child.select_one('table'):
                    # wrapper containing a table (e.g. compare-table wrapper)
                    if buf:
                        h_str = ''.join(buf).strip()
                        if clean_ws(BeautifulSoup(h_str, 'html.parser').get_text()):
                            nodes.append({'kind': 'html', 'html': h_str})
                        buf = []
                    for sub_tbl in child.select('table'):
                        t_node = parse_table_node(sub_tbl)
                        if t_node:
                            nodes.append(t_node)
                elif child.name == 'p' and child.get('class') and 'key' in child.get('class'):
                    if buf:
                        h_str = ''.join(buf).strip()
                        if clean_ws(BeautifulSoup(h_str, 'html.parser').get_text()):
                            nodes.append({'kind': 'html', 'html': h_str})
                        buf = []
                    nodes.append({'kind': 'callout', 'html': inner_html(child)})
                else:
                    buf.append(str(child))
            else:
                if str(child).strip():
                    buf.append(str(child))
        if buf:
            h_str = ''.join(buf).strip()
            if clean_ws(BeautifulSoup(h_str, 'html.parser').get_text()):
                nodes.append({'kind': 'html', 'html': h_str})

        if nodes:
            cards.append({
                'id': f'{id_prefix}-c{idx}',
                'title': title_txt,
                'nodes': nodes,
            })
    return cards


def parse_mcq_card(qcard: Tag, q_id: str, num: int):
    q_text_el = qcard.select_one('.q-text')
    if not q_text_el:
        return None
    badge = None
    badge_label = None
    for b in q_text_el.select('.q-badge'):
        cls = b.get('class', [])
        btxt = clean_ws(b.get_text(' ', strip=True))
        if 'dr' in cls:
            badge = 'dr'
            badge_label = btxt or '★ أسئلة الدفعة'
        elif 'T / F' in btxt or 'TF' in btxt:
            badge = 'tf'
            badge_label = 'T / F'
        elif 'imp' in cls:
            badge = 'imp'
            badge_label = btxt or 'مهم'
        b.decompose()
    text = inner_html(q_text_el)

    opts = []
    correct_idx = 0
    for oi, opt_el in enumerate(qcard.select('.option')):
        if 'correct' in (opt_el.get('class') or []):
            correct_idx = oi
        for let in opt_el.select('.opt-letter'):
            let.decompose()
        opts.append(inner_html(opt_el))

    expl_el = qcard.select_one('.q-explain')
    expl = ''
    if expl_el:
        expl = inner_html(expl_el)
        expl = re.sub(r'^💡\s*', '', expl).strip()

    if not opts:
        return None
    res = {
        'id': q_id,
        'num': num,
        'text': text,
        'options': opts,
        'correctIndex': correct_idx,
    }
    if badge:
        res['badge'] = badge
        res['badgeLabel'] = badge_label
    if expl:
        res['explanation'] = expl
    return res


def parse_standard_qcard_page(soup: BeautifulSoup, meta_entry: dict):
    """Handles all 30 standard PT Hub .q-card / .w-card / .oral-card + .summary-box pages."""
    title = clean_ws((soup.title.string if soup.title else '') or meta_entry['courseName'])
    h_badge = clean_ws((soup.select_one('.header-badge') or Tag(name='div')).get_text(' ', strip=True)) or meta_entry['examLabel']
    h1_txt = clean_ws((soup.select_one('h1') or Tag(name='h1')).get_text(' ', strip=True)) or f"{meta_entry['courseName']} — {meta_entry['examLabel']}"
    sub_txt = clean_ws((soup.select_one('.subtitle') or Tag(name='p')).get_text(' ', strip=True)) or meta_entry['note']

    nav_map = {}
    for btn in soup.select('.nav button'):
        onc = btn.get('onclick', '')
        m = re.search(r"show(?:Section)?\(['\"]([^'\"]+)['\"]", onc)
        if m:
            nav_map[m.group(1)] = clean_ws(btn.get_text(' ', strip=True))

    sec_tags = soup.select('main > .section, body > main > .section')
    if not sec_tags:
        sec_tags = soup.select('.section')

    sections = []
    total_q = 0

    for si, sec in enumerate(sec_tags):
        sid = sec.get('id') or f'sec-{si+1}'
        if sid == 'sim':
            # handled via simulatorEnabled flag on sections
            continue

        banner_t = clean_ws((sec.select_one('.lec-title') or Tag(name='div')).get_text(' ', strip=True))
        banner_sub = clean_ws((sec.select_one('.lec-sub') or Tag(name='div')).get_text(' ', strip=True))
        banner_icon = clean_ws((sec.select_one('.lec-icon') or Tag(name='div')).get_text(' ', strip=True))
        info_banner = sec.select_one('.info-banner')

        nav_lbl = nav_map.get(sid, '')
        icon = banner_icon or (nav_lbl.split(' ')[0] if nav_lbl and not nav_lbl[0].isalnum() else '📄')
        short_lbl = re.sub(r'^[^\w\u0600-\u06FF]+\s*', '', nav_lbl).strip() if nav_lbl else (banner_t or sid)
        short_lbl = re.sub(r'[\s(\-·–:,]+$', '', short_lbl[:28].rstrip()) or short_lbl[:28]
        full_lbl = banner_t or short_lbl

        summary_cards = []
        if info_banner:
            summary_cards.append({
                'id': f'{sid}-info',
                'title': 'نظرة عامة',
                'nodes': [{'kind': 'html', 'html': inner_html(info_banner)}],
            })
        for sb_idx, sb in enumerate(sec.select('.summary-box'), 1):
            extracted = extract_summary_cards_from_container(sb, f'{sid}-sb{sb_idx}')
            if extracted:
                summary_cards.extend(extracted)
            else:
                sum_inner = sb.select_one('.summary') or sb
                summary_cards.extend(extract_summary_cards_from_container(sum_inner, f'{sid}-sb{sb_idx}'))

        # Direct standalone tables in section not inside summary-box
        for ti, tbl in enumerate(sec.select('table')):
            if not tbl.find_parent(class_='summary-box'):
                tnode = parse_table_node(tbl)
                if tnode:
                    summary_cards.append({
                        'id': f'{sid}-tbl{ti+1}',
                        'title': 'جدول مراجعة',
                        'nodes': [tnode],
                    })

        mcq_groups = []
        written_qs = []
        oral_groups = []

        # 1) Standard MCQ / Oral / Written .topic-group or ungrouped .q-card
        def append_qcard(qc: Tag, sid_prefix: str, q_idx: int, mcqs_out: list, orals_out: list, written_out: list):
            nonlocal total_q
            if 'oral-card' in (qc.get('class') or []):
                qtxt = clean_ws((qc.select_one('.q-text') or Tag(name='div')).get_text(' ', strip=True))
                qnum = clean_ws((qc.select_one('.q-num') or Tag(name='div')).get_text(' ', strip=True)) or f'O{q_idx}'
                badges = [clean_ws(b.get_text(' ', strip=True)) for b in qc.select('.o-badge') if clean_ws(b.get_text(' ', strip=True))]
                is_hot = 'is-hot' in (qc.get('class') or []) or qc.get('data-hot') == '1'
                body_el = qc.select_one('.q-body') or qc.select_one('.q-explain')
                hint_el = qc.select_one('.o-hint')
                ans_html = ''
                if body_el:
                    clone = BeautifulSoup(str(body_el), 'html.parser')
                    for se in clone.select('.self-eval'):
                        se.decompose()
                    ans_html = inner_html(clone.select_one('.q-body, .q-explain') or clone)
                if hint_el and clean_ws(hint_el.get_text(' ', strip=True)):
                    hint_txt = clean_ws(hint_el.get_text(' ', strip=True))
                    ans_html = f'<p class="muted-hint">{hint_txt}</p>{ans_html}'
                orals_out.append({
                    'id': f'{sid}-{qnum}-{q_idx}',
                    'num': qnum,
                    'question': qtxt,
                    'answerHtml': ans_html,
                    'isHot': is_hot,
                    'badges': badges,
                })
                total_q += 1
                return

            parsed = parse_mcq_card(qc, f'{sid_prefix}-q{q_idx}', q_idx)
            if parsed:
                mcqs_out.append(parsed)
                total_q += 1
                return

            expl = qc.select_one('.written-answer, .q-explain, .q-body')
            if expl:
                qtxt = clean_ws((qc.select_one('.q-text') or Tag(name='div')).get_text(' ', strip=True))
                qnum_txt = clean_ws((qc.select_one('.q-num') or Tag(name='div')).get_text(' ', strip=True))
                written_out.append({
                    'id': f'{sid}-w-{len(written_out)+1}',
                    'num': len(written_out) + 1,
                    'question': f'{qnum_txt}: {qtxt}' if qnum_txt else qtxt,
                    'points': [inner_html(expl)],
                })
                total_q += 1

        tgroups = sec.select('.topic-group')
        if tgroups:
            for gi, tg in enumerate(tgroups):
                gtitle = clean_ws((tg.select_one('.topic-title') or Tag(name='div')).get_text(' ', strip=True)) or f'المجموعة {gi+1}'
                g_mcqs = []
                g_orals = []
                for qi, qc in enumerate(tg.select('.q-card'), 1):
                    append_qcard(qc, f'{sid}-g{gi+1}', qi, g_mcqs, g_orals, written_qs)
                if g_mcqs:
                    mcq_groups.append({'title': gtitle, 'questions': g_mcqs})
                if g_orals:
                    oral_groups.append({'title': gtitle, 'questions': g_orals})
        else:
            ungrouped_mcqs = []
            ungrouped_orals = []
            for qi, qc in enumerate(sec.select('.q-card'), 1):
                append_qcard(qc, sid, qi, ungrouped_mcqs, ungrouped_orals, written_qs)
            if ungrouped_mcqs:
                mcq_groups.append({'title': short_lbl, 'questions': ungrouped_mcqs})
            if ungrouped_orals:
                oral_groups.append({'title': full_lbl, 'questions': ungrouped_orals})

        # 2) Direct .w-card written questions
        for wi, wc in enumerate(sec.select('.w-card'), 1):
            qt = clean_ws((wc.select_one('.w-q') or Tag(name='div')).get_text(' ', strip=True))
            wsrc = clean_ws((wc.select_one('.w-src') or Tag(name='div')).get_text(' ', strip=True))
            pts = [inner_html(li) for li in wc.select('.enum-list li')]
            if not pts:
                ans_div = wc.select_one('.w-ans')
                if ans_div:
                    pts = [inner_html(ans_div)]
            hook_el = wc.select_one('.mem-hook')
            hook = clean_ws(hook_el.get_text(' ', strip=True)).replace('💡 بصمجة سريعة:', '').strip() if hook_el else ''
            written_qs.append({
                'id': f'{sid}-wc{wi}',
                'num': wi,
                'question': qt,
                'badge': wsrc,
                'isHot': '🔥' in wsrc or 'متوقع' in wsrc,
                'points': pts,
                'hook': hook,
            })
            total_q += 1

        sections.append({
            'id': sid,
            'label': full_lbl,
            'shortLabel': short_lbl,
            'icon': icon,
            'source': banner_sub,
            'summaryCards': summary_cards,
            'mcqGroups': mcq_groups,
            'writtenQuestions': written_qs,
            'oralGroups': oral_groups,
            'flashcards': [],
            'simulatorEnabled': bool(oral_groups) and bool(soup.select('#sim')),
        })

    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': title,
        'badge': h_badge,
        'h1': h1_txt,
        'subtitle': sub_txt,
        'sections': sections,
    }, total_q


def build_pathology_quiz_from_canonical(meta_entry: dict):
    """Build Pathology Quiz Ch 3 & 4 from canonical data_quiz_ch3_4.py + our verified summaryData.ts!"""
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'generators', 'pathology'))
    from data_quiz_ch3_4 import META as QMETA, QUESTION_TABS

    # Re-use clean summaryData.js/ts content compiled directly into structured JSON summaryCards!
    # Also parse data from tools/generators/pathology/quiz_app/src/data/summaryData.ts via Node/esbuild
    sd_ts = os.path.join(ROOT, 'tools', 'generators', 'pathology', 'pathology_quiz_summary_data.ts')
    node_script = """
    const fs = require('fs');
    const esbuild = require('esbuild');
    const code = fs.readFileSync(process.argv[1], 'utf8');
    const out = esbuild.transformSync(code, { loader: 'ts', format: 'cjs' }).code;
    const mod = { exports: {} };
    new Function('module', 'exports', out)(mod, mod.exports);
    console.log(JSON.stringify(mod.exports));
    """
    sd = json.loads(subprocess.check_output(['node', '-e', node_script, sd_ts], cwd=ROOT, text=True, encoding='utf-8'))

    def lesson_to_card(ls):
        nodes = []
        for blk in ls['blocks']:
            nodes.append({'kind': 'html', 'html': f"<h4>{blk['label']}</h4><ul>" + ''.join(f"<li>{it}</li>" for it in blk['items']) + "</ul>"})
        return {'id': ls['id'], 'title': ls['title'], 'badge': ls.get('tag', ''), 'tone': 'hot', 'nodes': nodes}

    sections = []
    # Section 1: Blueprint & Capsule
    bp_cards = [
        {
            'id': 'bp-rules',
            'title': 'نظام الورقة في القاعة',
            'badge': 'زي ما الدكتورة قالت',
            'tone': 'hot',
            'nodes': [{'kind': 'callout', 'label': r['title'], 'html': r['body']} for r in sd['EXAM_RULES']],
        },
        {
            'id': 'bp-syl',
            'title': 'تقسيمة المنهج (نذاكر إيه بكره؟)',
            'nodes': [{
                'kind': 'compare',
                'headers': ['الموضوع / المحاضرة', 'الحالة', 'أهم العناوين'],
                'rows': [[s['title'], f"<b>{s['status']}</b>", s['summary']] for s in sd['SYLLABUS_MAP']],
            }],
        },
        *[
            {
                'id': c['id'],
                'title': f"{c['title']} ({c['chapter']})",
                'badge': c['prompt'],
                'nodes': [
                    {'kind': 'html', 'html': '<div class="kw-wrap">' + ''.join(f'<span class="kw-chip">{k}</span>' for k in c['keywords']) + '</div>'},
                    {'kind': 'callout', 'label': '💡 ملاحظة سريعة', 'html': c['note']},
                ],
            }
            for c in sd['CAPSULE_ITEMS']
        ],
    ]
    sections.append({
        'id': 'blueprint',
        'label': 'خطة المذاكرة + كبسولة الـ 10 دقايق',
        'shortLabel': 'خطة المذاكرة',
        'icon': '🎯',
        'summaryCards': bp_cards,
        'mcqGroups': [],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [],
    })

    # Section 2: Ch 3 Summary
    sections.append({
        'id': 'sum-ch3',
        'label': 'Ch 3: Infectious Diseases',
        'shortLabel': 'Ch 3 العدوى',
        'icon': '🦠',
        'summaryCards': [lesson_to_card(ls) for ls in sd['CH3_LESSONS']],
        'mcqGroups': [], 'writtenQuestions': [], 'oralGroups': [], 'flashcards': [],
    })

    # Section 3: TB & Leprosy
    lep = sd['LEPROSY_COMPARE']
    tb_cards = [lesson_to_card(ls) for ls in sd['TB_LESSONS']]
    tb_cards.append({
        'id': 'tb-leprosy-cmp',
        'title': 'مقارنة Leprosy + المضاعفات',
        'nodes': [
            {'kind': 'compare', 'headers': ['المعيار', 'Tuberculoid (TT)', 'Lepromatous (LL)'], 'rows': [[r['aspect'], r['tt'], r['ll']] for r in lep['rows']]},
            {'kind': 'html', 'html': '<h4>Complications of Leprosy (5)</h4><ul>' + ''.join(f'<li>{c}</li>' for c in lep['complications']) + '</ul>'},
        ],
    })
    sections.append({
        'id': 'sum-tb',
        'label': 'Granuloma, TB & Leprosy',
        'shortLabel': 'TB & Leprosy',
        'icon': '🫁',
        'summaryCards': tb_cards,
        'mcqGroups': [], 'writtenQuestions': [], 'oralGroups': [], 'flashcards': [],
    })

    # Section 4: Schistosomiasis
    sc = sd['SCHISTO_COMPARE']
    sch_cards = [
        {
            'id': 'sch-rxn',
            'title': 'تفاعل الجسم مع البلهارسيا (Worm vs Ovum)',
            'badge': 'سؤال أكدت عليه الدكتورة',
            'tone': 'hot',
            'nodes': [{'kind': 'callout', 'label': r['stage'], 'html': r['desc']} for r in sd['SCHISTO_REACTION']],
        },
        {
            'id': 'sch-cmp',
            'title': 'Urinary vs Intestinal Bilharziasis',
            'nodes': [{
                'kind': 'compare',
                'headers': ['المقارنة', 'Urinary (S. haematobium)', 'Intestinal (S. mansoni)'],
                'rows': [[r['aspect'], r['urinary'], r['intestinal']] for r in sc['rows']],
            }],
        },
        {
            'id': 'sch-liver',
            'title': 'Bilharzial Hepatic Fibrosis, Portal HTN & Diagnosis',
            'nodes': [
                {'kind': 'html', 'html': '<h4>Portal Hypertension (4)</h4><ul>' + ''.join(f'<li>{h}</li>' for h in sc['hepaticAndDx']['portalHtn']) + '</ul>'},
                {'kind': 'html', 'html': '<h4>Diagnosis (3)</h4><div class="kw-wrap">' + ''.join(f'<span class="kw-chip">{d}</span>' for d in sc['hepaticAndDx']['diagnosis']) + '</div>'},
            ],
        },
    ]
    sections.append({
        'id': 'sum-schisto',
        'label': 'Schistosomiasis (البلهارسيا)',
        'shortLabel': 'البلهارسيا',
        'icon': '🪱',
        'summaryCards': sch_cards,
        'mcqGroups': [], 'writtenQuestions': [], 'oralGroups': [], 'flashcards': [],
    })

    # Section 5: Syphilis
    sy = sd['SYPHILIS_DATA']
    sy_cards = [
        {'id': 'syph-intro', 'title': 'الميكروب وطرق العدوى', 'nodes': [{'kind': 'html', 'html': '<ul>' + ''.join(f'<li>{i}</li>' for i in sy['intro']) + '</ul>'}]},
        {
            'id': 'syph-stages',
            'title': 'مراحل Syphilis و Congenital',
            'nodes': [{
                'kind': 'compare',
                'headers': ['المحور', *[st['label'] for st in sy['stages']]],
                'rows': [['التفاصيل والآفات', *['<ul>' + ''.join(f'<li>{i}</li>' for i in st['items']) + '</ul>' for st in sy['stages']]]],
            }],
        },
    ]
    sections.append({
        'id': 'sum-syph',
        'label': 'Syphilis (الزهري)',
        'shortLabel': 'الزهري',
        'icon': '🧬',
        'summaryCards': sy_cards,
        'mcqGroups': [], 'writtenQuestions': [], 'oralGroups': [], 'flashcards': [],
    })

    # Sections 6..8: Written Questions Tabs
    total_q = 0
    for tid, title, short, icon, desc, q_list in QUESTION_TABS:
        wqs = []
        for idx, (q, badge, pts, hook) in enumerate(q_list, 1):
            wqs.append({
                'id': f'{tid}-{idx}',
                'num': idx,
                'question': q,
                'badge': badge,
                'isHot': ('🔥' in badge) or (tid == 'q-top'),
                'points': pts,
                'hook': hook,
            })
            total_q += 1
        sections.append({
            'id': tid,
            'label': title,
            'shortLabel': short,
            'icon': icon,
            'source': desc,
            'summaryCards': [],
            'mcqGroups': [],
            'writtenQuestions': wqs,
            'oralGroups': [],
            'flashcards': [],
        })

    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': QMETA['title'],
        'badge': QMETA['badge'],
        'h1': QMETA['h1'],
        'subtitle': QMETA['subtitle'],
        'sections': sections,
    }, total_q


def parse_xq_bank_page(soup: BeautifulSoup, meta_entry: dict):
    """Handles mid-bank.html and final-bank.html (.xq question format)."""
    title = clean_ws((soup.title.string if soup.title else '') or meta_entry['courseName'])
    h1_txt = clean_ws((soup.select_one('h1') or Tag(name='h1')).get_text(' ', strip=True)) or f"{meta_entry['courseName']} — {meta_entry['examLabel']}"
    sub_txt = clean_ws((soup.select_one('.subtitle, header p') or Tag(name='p')).get_text(' ', strip=True)) or meta_entry['note']

    sections = []
    total_q = 0
    sec_tags = soup.select('.section') or [soup.body]
    for si, sec in enumerate(sec_tags):
        sid = sec.get('id') or f'sec-{si+1}'
        mcqs = []
        for qi, xq in enumerate(sec.select('.xq'), 1):
            qt_el = xq.select_one('.xq-t')
            if not qt_el:
                continue
            for n in qt_el.select('.xq-n'):
                n.decompose()
            opts = []
            ci = 0
            for oi, li in enumerate(xq.select('.xq-o li')):
                if 'ans' in (li.get('class') or []):
                    ci = oi
                for xl in li.select('.xl'):
                    xl.decompose()
                opts.append(inner_html(li))
            if opts:
                mcqs.append({'id': f'{sid}-xq{qi}', 'num': qi, 'text': inner_html(qt_el), 'options': opts, 'correctIndex': ci})
                total_q += 1
        if mcqs:
            sections.append({
                'id': sid,
                'label': meta_entry['examLabel'] if si == 0 else f'قسم {si+1}',
                'shortLabel': meta_entry['examLabel'] if si == 0 else f'قسم {si+1}',
                'icon': '📝',
                'summaryCards': [],
                'mcqGroups': [{'title': meta_entry['examLabel'], 'questions': mcqs}],
                'writtenQuestions': [],
                'oralGroups': [],
                'flashcards': [],
            })
    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': title,
        'badge': meta_entry['examLabel'],
        'h1': h1_txt,
        'subtitle': sub_txt,
        'sections': sections,
    }, total_q


def parse_oral_qa_page(soup: BeautifulSoup, meta_entry: dict):
    """Handles biomechanics/oral, therapeutic-exercise/oral, exercise-physiology/oral, manual-therapy/oral."""
    title = clean_ws((soup.title.string if soup.title else '') or meta_entry['courseName'])
    h1_txt = clean_ws((soup.select_one('h1') or Tag(name='h1')).get_text(' ', strip=True)) or meta_entry['courseName']
    sub_txt = clean_ws((soup.select_one('.subtitle, header p') or Tag(name='p')).get_text(' ', strip=True)) or meta_entry['note']

    sections = []
    total_q = 0
    sec_tags = soup.select('.section')
    if not sec_tags:
        sec_tags = [soup.body]

    for si, sec in enumerate(sec_tags):
        sid = sec.get('id') or f'oral-{si+1}'
        stitle = clean_ws((sec.select_one('.section-title, h2, h3') or Tag(name='h2')).get_text(' ', strip=True)) or f'القسم {si+1}'
        summary_cards = []
        for ti, tbl in enumerate(sec.select('table')):
            if not tbl.find_parent(class_='question'):
                tnode = parse_table_node(tbl)
                if tnode:
                    summary_cards.append({'id': f'{sid}-t{ti+1}', 'title': stitle, 'nodes': [tnode]})
        for si_i, sitem in enumerate(sec.select('.summary-item, .summary-box, .tip-box, .card')):
            if not sitem.find_parent(class_='question'):
                summary_cards.append({'id': f'{sid}-sum{si_i+1}', 'title': f'ملخص {si_i+1}', 'nodes': [{'kind': 'html', 'html': inner_html(sitem)}]})

        orals = []
        for qi, qel in enumerate(sec.select('.question'), 1):
            qtxt_el = qel.select_one('.question-text')
            ans_el = qel.select_one('.answer')
            if not qtxt_el:
                continue
            qt = clean_ws(qtxt_el.get_text(' ', strip=True))
            is_hot = '⭐' in qt or '🔥' in qt or 'hot' in ' '.join(qel.get('class') or [])
            ans_html = inner_html(ans_el) if ans_el else ''
            orals.append({
                'id': f'{sid}-oq{qi}',
                'num': qi,
                'question': qt,
                'answerHtml': ans_html,
                'isHot': is_hot,
            })
            total_q += 1

        if summary_cards or orals:
            sections.append({
                'id': sid,
                'label': stitle,
                'shortLabel': re.sub(r'[\s(\-·–:,]+$', '', re.sub(r'^[^\w\u0600-\u06FF]+\s*', '', stitle)[:28].rstrip()) or f'قسم {si+1}',
                'icon': '🎙️',
                'summaryCards': summary_cards,
                'mcqGroups': [],
                'writtenQuestions': [],
                'oralGroups': [{'title': stitle, 'questions': orals}] if orals else [],
                'flashcards': [],
                'simulatorEnabled': len(orals) >= 3,
            })

    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': title,
        'badge': meta_entry['examLabel'],
        'h1': h1_txt,
        'subtitle': sub_txt,
        'sections': sections,
    }, total_q


def parse_anatomy_page(raw_html: str, soup: BeautifulSoup, meta_entry: dict):
    """Handles lower-limb.html and anatomy/revision.html (essays, content cards, tables, JS flashcards)."""
    title = clean_ws((soup.title.string if soup.title else '') or meta_entry['courseName'])
    h1_txt = clean_ws((soup.select_one('h1') or Tag(name='h1')).get_text(' ', strip=True)) or meta_entry['courseName']
    sub_txt = clean_ws((soup.select_one('.subtitle, header p') or Tag(name='p')).get_text(' ', strip=True)) or meta_entry['note']

    nav_labels = {
        m.group(1): clean_ws(btn.get_text(' ', strip=True))
        for btn in soup.select('.nav-btn, nav button')
        for m in [re.search(r"showSection\(['\"]([^'\"]+)['\"]", btn.get('onclick', ''))]
        if m
    }

    flashcards = []
    fc_js = eval_js_var(raw_html, 'flashcards')
    if isinstance(fc_js, list):
        for i, fc in enumerate(fc_js, 1):
            flashcards.append({
                'id': f'fc-{i}',
                'category': fc.get('s', ''),
                'front': fc.get('q', ''),
                'backHtml': fc.get('a', ''),
            })

    sections = []
    total_q = 0
    for si, sec in enumerate(soup.select('.section')):
        sid = sec.get('id') or f'sec-{si+1}'
        if sid == 'fcSection':
            continue
        lbl = nav_labels.get(sid) or clean_ws((sec.select_one('h2, .section-title') or Tag(name='h2')).get_text(' ', strip=True)) or sid
        short_lbl = re.sub(r'^[^\w\u0600-\u06FF]+\s*', '', lbl)[:26] or sid

        summary_cards = []
        # tables
        for ti, tbl in enumerate(sec.select('table')):
            if not tbl.find_parent(class_='essay-card'):
                tnode = parse_table_node(tbl)
                if tnode:
                    summary_cards.append({'id': f'{sid}-t{ti+1}', 'title': f'جدول مقارنة ({ti+1})', 'nodes': [tnode]})
        # content-cards
        for ci, cc in enumerate(sec.select('.content-card')):
            st = cc.select_one('.subsection-title')
            ctitle = clean_ws(st.get_text(' ', strip=True)) if st else f'ملخص {ci+1}'
            if st:
                st.decompose()
            summary_cards.append({'id': f'{sid}-cc{ci+1}', 'title': ctitle, 'nodes': [{'kind': 'html', 'html': inner_html(cc)}]})

        written = []
        for wi, ec in enumerate(sec.select('.essay-card'), 1):
            qt = clean_ws((ec.select_one('.essay-title') or Tag(name='div')).get_text(' ', strip=True))
            qtag = clean_ws((ec.select_one('.essay-q-tag') or Tag(name='span')).get_text(' ', strip=True)) or f'Q{wi}'
            body_el = ec.select_one('.essay-body, .essay-content')
            pts = []
            if body_el:
                pts = [inner_html(li) for li in body_el.select('li')] or [inner_html(body_el)]
            written.append({
                'id': f'{sid}-ec{wi}',
                'num': wi,
                'question': qt,
                'badge': qtag,
                'isHot': True,
                'points': pts,
            })
            total_q += 1

        sec_fcs = [f for f in flashcards if (f.get('category') or '').lower() in sid.lower() or si == 0 and not f.get('category')]
        sections.append({
            'id': sid,
            'label': lbl,
            'shortLabel': short_lbl,
            'icon': '🦴',
            'summaryCards': summary_cards,
            'mcqGroups': [],
            'writtenQuestions': written,
            'oralGroups': [],
            'flashcards': flashcards if si == 0 else [],
        })

    if not any(s['flashcards'] for s in sections) and flashcards:
        sections[0]['flashcards'] = flashcards

    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': title,
        'badge': meta_entry['examLabel'],
        'h1': h1_txt,
        'subtitle': sub_txt,
        'sections': sections,
    }, total_q


def parse_exphys_revision(raw_html: str, soup: BeautifulSoup, meta_entry: dict):
    """Handles year-2/exercise-physiology/revision.html widgets + quizQuestions."""
    cat_map = [
        ('cat-principles', 'Principles & Control', '⚙️'),
        ('cat-energy', 'Energy Systems', '⚡'),
        ('cat-muscles', 'Muscles & Bones', '🦾'),
        ('cat-cardio', 'Cardio & Blood', '🫀'),
        ('cat-doctors', "Doctor's Focus", '🎯'),
    ]
    sections = []
    widgets = soup.select('.widget')
    quiz_js = eval_js_var(raw_html, 'quizQuestions') or []
    steps_js = eval_js_var(raw_html, 'muscleSteps') or []

    for cid, label, icon in cat_map:
        cards = []
        for idx, w in enumerate(widgets, 1):
            if cid not in (w.get('class') or []):
                continue
            wtitle = clean_ws((w.select_one('.widget-title') or Tag(name='div')).get_text(' ', strip=True)) or f'موضوع {idx}'
            wbody = w.select_one('.widget-body')
            if wbody:
                cards.append({'id': f'{cid}-w{idx}', 'title': wtitle, 'nodes': [{'kind': 'html', 'html': inner_html(wbody)}]})
        if cid == 'cat-muscles' and steps_js:
            cards.append({
                'id': 'cat-muscles-steps',
                'title': 'Muscle Contraction Sequence',
                'nodes': [{'kind': 'callout', 'label': f"{s['badge']} — {s['title']}", 'html': s['desc']} for s in steps_js],
            })
        if cards:
            sections.append({
                'id': cid,
                'label': label,
                'shortLabel': label[:24],
                'icon': icon,
                'summaryCards': cards,
                'mcqGroups': [],
                'writtenQuestions': [],
                'oralGroups': [],
                'flashcards': [
                    {'id': f'qfc-{i+1}', 'front': q['q'], 'backHtml': q['a']}
                    for i, q in enumerate(quiz_js)
                ] if not sections else [],
            })

    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': 'Exercise Physiology — Revision',
        'badge': meta_entry['examLabel'],
        'h1': 'مراجعة Exercise Physiology الشاملة',
        'subtitle': meta_entry['note'],
        'sections': sections,
    }, len(quiz_js)


def parse_muscle_test_dashboard(raw_html: str, meta_entry: dict):
    """Handles year-2/muscle-test/dashboard.html rich clinical JS datasets + QUESTIONS + FLASHCARDS."""
    questions = eval_js_var(raw_html, 'QUESTIONS') or []
    flashcards = eval_js_var(raw_html, 'FLASHCARDS') or []
    special = eval_js_var(raw_html, 'SPECIAL_TESTS') or []
    goniometry = eval_js_var(raw_html, 'GONIOMETRY_DATA') or []
    mmt = eval_js_var(raw_html, 'MMT_MUSCLES') or []
    nerves = eval_js_var(raw_html, 'NERVES_DATA') or []
    pearls = eval_js_var(raw_html, 'HIGH_YIELD_PEARLS') or []

    mcqs = []
    for idx, q in enumerate(questions, 1):
        opts = q.get('options') or q.get('opts') or []
        ans = q.get('answer') if 'answer' in q else q.get('ans', 0)
        if not isinstance(ans, int) or ans < 0 or (opts and ans >= len(opts)):
            ans = 0
        q_text = q.get('q', '')
        q_ar = q.get('qAr', '')
        if q_ar:
            q_text = f"{q_text}<br><span style='color:var(--muted);font-size:.86em'>{q_ar}</span>"
        exp = q.get('explanation') or q.get('exp') or ''
        hint = q.get('arabicHint', '')
        if hint and hint not in exp:
            exp = f"{exp}<br><small style='color:var(--sage)'>💡 {hint}</small>" if exp else f"💡 {hint}"
        mcqs.append({
            'id': f'mt-q{idx}',
            'num': idx,
            'text': q_text,
            'options': opts,
            'correctIndex': ans,
            'badge': 'dr' if q.get('category') == 'midterm' else 'imp',
            'badgeLabel': q.get('category', ''),
            'explanation': exp,
        })

    clinical_tables = []
    if special:
        clinical_tables.append({
            'id': 'ct-special',
            'label': 'Special Tests (Lower Limb & Hip)',
            'headers': ['Test Name', 'Position', 'Procedure & Positive Sign', 'Indication'],
            'rows': [
                [
                    t.get('name', ''),
                    t.get('position', ''),
                    f"{t.get('procedure', '')}<br><b>Positive:</b> {t.get('positive', '')}".strip('<br>'),
                    t.get('indication', ''),
                ]
                for t in special
            ],
        })
    if goniometry:
        clinical_tables.append({
            'id': 'ct-gon',
            'label': 'Goniometry Reference (ROM & Alignment)',
            'headers': ['Joint Motion', 'Normal ROM', 'Position & Axis', 'Stationary / Movable Arm'],
            'rows': [
                [
                    g.get('joint', ''),
                    g.get('rom', ''),
                    f"{g.get('position', '')}<br><b>Axis:</b> {g.get('axis', '')}".strip('<br>'),
                    f"SA: {g.get('sa', '')}<br>MA: {g.get('ma', '')}",
                ]
                for g in goniometry
            ],
        })
    if mmt:
        clinical_tables.append({
            'id': 'ct-mmt',
            'label': 'Manual Muscle Testing (MMT)',
            'headers': ['Muscle', 'Nerve & Action', 'Testing Procedure (G3/G2) & Substitution'],
            'rows': [
                [
                    m.get('name', ''),
                    f"<b>{m.get('nerve', '')}</b><br>{m.get('action', '')}",
                    f"{m.get('test_p', '')}<br><b>Substitution:</b> {m.get('substitution', '')}<br><i>{m.get('notes', '')}</i>",
                ]
                for m in mmt
            ],
        })
    if nerves:
        clinical_tables.append({
            'id': 'ct-nerves',
            'label': 'Peripheral Nerves & Roots',
            'headers': ['Nerve & Roots', 'Key Muscles', 'Deformity, Sensory & Clinical'],
            'rows': [
                [
                    f"<b>{n.get('name', '')}</b><br>({n.get('roots', '')})",
                    n.get('muscles', ''),
                    f"<b>Deformity:</b> {n.get('deformity', '')}<br><b>Sensory:</b> {n.get('sensory', '')}<br>{n.get('clinical', '')}",
                ]
                for n in nerves
            ],
        })

    pearl_cards = [{
        'id': 'mt-pearls',
        'title': 'High-Yield Exam Pearls',
        'badge': 'توقعات الامتحان',
        'tone': 'hot',
        'nodes': [{'kind': 'callout', 'label': p.get('title', ''), 'html': p.get('text', '')} for p in pearls],
    }] if pearls else []

    fc_list = [
        {'id': f'mt-fc{i}', 'category': f.get('category', ''), 'front': f.get('front', ''), 'backHtml': f.get('back', '')}
        for i, f in enumerate(flashcards, 1)
    ]

    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': 'Tests & Measurements II (Muscle Test Dashboard)',
        'badge': 'MMT · ROM · Special Tests · Nerves',
        'h1': 'لوحة مذاكرة Muscle Test & Goniometry',
        'subtitle': meta_entry['note'],
        'clinicalTables': clinical_tables,
        'sections': [{
            'id': 'main',
            'label': 'المراجعة والأسئلة',
            'shortLabel': 'كل المحاور',
            'icon': '🦴',
            'summaryCards': pearl_cards,
            'mcqGroups': [{'title': 'Clinical MCQ Bank', 'questions': mcqs}] if mcqs else [],
            'writtenQuestions': [],
            'oralGroups': [],
            'flashcards': fc_list,
        }],
    }, len(mcqs)


def parse_electro_exams_hub(meta_entry: dict):
    return {
        'route': meta_entry['route'],
        'dataId': meta_entry['dataId'],
        'courseId': meta_entry['courseId'],
        'courseName': meta_entry['courseName'],
        'year': meta_entry['year'],
        'term': meta_entry['term'],
        'type': meta_entry['type'],
        'title': 'Electrotherapy — اختيار الامتحان',
        'badge': 'Electrotherapy II',
        'h1': 'اختر امتحان Electrotherapy II',
        'subtitle': 'كل امتحانات الفاينال والميدتيرم مجمعة هنا',
        'chooserLinks': [
            {'title': 'فاينال PT11', 'subtitle': 'أسئلة وأفكار فاينال PT11 مع الشرح', 'route': '/year-2/electrotherapy/final', 'badge': 'فاينال'},
            {'title': 'فاينال PT10', 'subtitle': 'امتحان PT10 السابق المحلول بالكامل', 'route': '/year-2/electrotherapy/final-pt10', 'badge': 'فاينال'},
            {'title': 'ميدتيرم Electrotherapy I', 'subtitle': '156 MCQ + 30 Short notes', 'route': '/year-2/electrotherapy/midterm', 'badge': 'ميدتيرم'},
            {'title': 'عملي وشفوي Electrotherapy', 'subtitle': 'نظام اللجنة + 6 محطات + 49 سؤال + محاكاة', 'route': '/year-2/electrotherapy/oral', 'badge': 'عملي'},
        ],
        'sections': [],
    }, 0


def load_catalog_entries():
    txt = open(CATALOG_TS, encoding='utf-8').read()
    # Parse COURSE_CATALOG entries via Node + esbuild
    node_code = """
    const fs = require('fs');
    const esbuild = require('esbuild');
    const code = fs.readFileSync(process.argv[1], 'utf8');
    const out = esbuild.transformSync(code, { loader: 'ts', format: 'cjs' }).code;
    const mod = { exports: {} };
    new Function('module', 'exports', out)(mod, mod.exports);
    console.log(JSON.stringify(mod.exports.COURSE_CATALOG));
    """
    catalog = json.loads(subprocess.check_output(['node', '-e', node_code, CATALOG_TS], cwd=ROOT, text=True, encoding='utf-8'))
    entries = []
    for c in catalog:
        for ex in c['exams']:
            entries.append({
                'courseId': c['id'],
                'courseName': c['name'],
                'year': c['year'],
                'term': c['term'],
                'route': ex['route'],
                'dataId': ex['dataId'],
                'type': ex['type'],
                'examLabel': ex['label'],
                'note': ex['note'],
                'legacyHtmlPath': ex.get('legacyHtmlPath'),
            })
    return entries


def main():
    entries = load_catalog_entries()
    print(f'Catalog exam entries to migrate: {len(entries)}')

    search_index = []
    report = []

    for meta in entries:
        rel = meta['legacyHtmlPath']
        out_file = os.path.join(OUT_DIR, f"{meta['dataId']}.json")
        if rel and ('--from-html' in sys.argv or not os.path.isfile(out_file)):
            full_path = os.path.join(ROOT, rel)
            raw = open(full_path, encoding='utf-8', errors='ignore').read()
            soup = BeautifulSoup(raw, 'html.parser')

            if rel == 'year-3/pathology/quiz-ch3-4.html':
                payload, count = build_pathology_quiz_from_canonical(meta)
            elif rel == 'year-2/electrotherapy/exams.html':
                payload, count = parse_electro_exams_hub(meta)
            elif rel == 'year-2/muscle-test/dashboard.html':
                payload, count = parse_muscle_test_dashboard(raw, meta)
            elif rel == 'year-2/exercise-physiology/revision.html':
                payload, count = parse_exphys_revision(raw, soup, meta)
            elif rel in ('year-1/anatomy/lower-limb.html', 'year-2/anatomy/revision.html'):
                payload, count = parse_anatomy_page(raw, soup, meta)
            elif soup.select_one('.xq'):
                payload, count = parse_xq_bank_page(soup, meta)
            elif soup.select_one('.question') and not soup.select_one('.q-card'):
                payload, count = parse_oral_qa_page(soup, meta)
            else:
                payload, count = parse_standard_qcard_page(soup, meta)

            # Verify source HTML counts weren't accidentally dropped on standard MCQ/Oral pages
            src_q_count = len(soup.select('.q-card')) + len(soup.select('.w-card')) + len(soup.select('.xq')) + len(soup.select('.essay-card'))
            if soup.select('.question') and not soup.select('.q-card'):
                src_q_count = len(soup.select('.question'))
            if src_q_count > 0 and count < src_q_count:
                print(f'WARN: {rel} extracted {count} vs HTML tags {src_q_count}')

            with open(out_file, 'w', encoding='utf-8') as f:
                json.dump(payload, f, ensure_ascii=False)
        else:
            if not os.path.isfile(out_file):
                raise FileNotFoundError(f'No legacy HTML or existing exam JSON for {meta["dataId"]}')
            with open(out_file, encoding='utf-8') as f:
                payload = json.load(f)
            count = sum(
                len(group['questions'])
                for section in payload['sections']
                for group in section['mcqGroups']
            ) + sum(
                sum(len(mb.get('pairs', [])) for mb in section.get('matchingBlocks', [])) +
                len(section['writtenQuestions']) +
                sum(len(group['questions']) for group in section['oralGroups'])
                for section in payload['sections']
            )

        # Build Search Index entries (exam + top questions + summaries)
        search_index.append({
            'id': meta['route'],
            'route': meta['route'],
            'courseName': meta['courseName'],
            'examLabel': meta['examLabel'],
            'year': meta['year'],
            'kind': 'exam',
            'title': f"{meta['courseName']} — {meta['examLabel']}",
            'snippet': meta['note'],
        })
        for sec in payload['sections']:
            for sc in sec['summaryCards']:
                search_index.append({
                    'id': f"{meta['route']}#{sc['id']}",
                    'route': meta['route'],
                    'courseName': meta['courseName'],
                    'examLabel': meta['examLabel'],
                    'year': meta['year'],
                    'sectionId': sec['id'],
                    'sectionLabel': sec['shortLabel'],
                    'kind': 'summary',
                    'title': sc['title'],
                    'snippet': sec['shortLabel'],
                })
            for g in sec['mcqGroups']:
                for q in g['questions']:
                    qplain = clean_ws(BeautifulSoup(q['text'], 'html.parser').get_text())
                    opts_list = q.get('options') or []
                    cidx = q.get('correctIndex')
                    ans_txt = opts_list[cidx] if isinstance(cidx, int) and 0 <= cidx < len(opts_list) else ''
                    search_index.append({
                        'id': f"{meta['route']}#{q['id']}",
                        'route': meta['route'],
                        'courseName': meta['courseName'],
                        'examLabel': meta['examLabel'],
                        'year': meta['year'],
                        'sectionId': sec['id'],
                        'sectionLabel': sec['shortLabel'],
                        'kind': 'question',
                        'title': qplain[:140],
                        'snippet': clean_ws(BeautifulSoup(ans_txt, 'html.parser').get_text())[:80],
                    })
            for mb in sec.get('matchingBlocks', []):
                mb_title = mb.get('title') or f"Matching Q{mb.get('startNum')}-{mb.get('endNum')}"
                pairs_txt = ' | '.join(
                    f"{p['prompt']} → {mb['options'][p['correctOptionIndex']]}"
                    for p in mb.get('pairs', [])
                    if 0 <= p.get('correctOptionIndex', -1) < len(mb.get('options', []))
                )
                search_index.append({
                    'id': f"{meta['route']}#{mb['id']}",
                    'route': meta['route'],
                    'courseName': meta['courseName'],
                    'examLabel': meta['examLabel'],
                    'year': meta['year'],
                    'sectionId': sec['id'],
                    'sectionLabel': sec['shortLabel'],
                    'kind': 'matching',
                    'title': mb_title[:140],
                    'snippet': clean_ws(BeautifulSoup(pairs_txt, 'html.parser').get_text())[:140],
                })
            for w in sec['writtenQuestions']:
                search_index.append({
                    'id': f"{meta['route']}#{w['id']}",
                    'route': meta['route'],
                    'courseName': meta['courseName'],
                    'examLabel': meta['examLabel'],
                    'year': meta['year'],
                    'sectionId': sec['id'],
                    'sectionLabel': sec['shortLabel'],
                    'kind': 'written',
                    'title': w['question'][:140],
                    'snippet': w.get('hook', '')[:80],
                })
            for og in sec['oralGroups']:
                for oq in og['questions']:
                    search_index.append({
                        'id': f"{meta['route']}#{oq['id']}",
                        'route': meta['route'],
                        'courseName': meta['courseName'],
                        'examLabel': meta['examLabel'],
                        'year': meta['year'],
                        'sectionId': sec['id'],
                        'sectionLabel': sec['shortLabel'],
                        'kind': 'oral',
                        'title': oq['question'][:140],
                        'snippet': sec['shortLabel'],
                    })

        report.append((rel or out_file, len(payload['sections']), count, os.path.getsize(out_file) // 1024))

    with open(INDEX_PATH, 'w', encoding='utf-8') as f:
        json.dump(search_index, f, ensure_ascii=False)

    print(f'\nMigrated {len(report)} exams | Global search index items: {len(search_index)} ({os.path.getsize(INDEX_PATH)//1024} KB)')
    for r in report:
        print(f'  {r[0]:42s} | secs:{r[1]:2d} | qs:{r[2]:3d} | json:{r[3]:3d}KB')


if __name__ == '__main__':
    main()
