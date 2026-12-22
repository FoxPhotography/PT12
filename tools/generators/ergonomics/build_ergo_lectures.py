# -*- coding: utf-8 -*-
"""
Builds the dedicated PUBLIC Ergonomics Full Curriculum Lectures page:
  Output: public/data/exams/year-3__ergonomics__lectures.json
  Route:  /year-3/ergonomics/lectures

Contains ALL 8 lectures cleanly (NO quiz/midterm clutter):
  - l1: Intro & Backpack Ergonomics
  - l2: Scope of Ergonomic Injuries
  - l3: WRMSDs (+ Yasmeen's extra TOS slides card)
  - l4: Library Ergonomics
  - l5: Lifting Process
  - l6: Human-Machine System (Ergosystem)
  - l7: Ergonomics of Computers & Laptops (from 88-page 7 A-ERGONOMICS COMPUTERS LONG.pdf)
  - l8: Hand-Held Tools, Posture & Workplace Design (from Ergonomics Lec 8.pdf + Be IN Lec 8)

Also refreshes public/data/search-index.json for both /midterm (original 175Q) and /lectures.
"""

import copy
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
MIDTERM_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__ergonomics__midterm.json')
LECTURES_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__ergonomics__lectures.json')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')

sys.path.insert(0, SCRIPT_DIR)
from enrich_midterm import build_l3_extra_card, build_lec7_section, build_lec8_section  # noqa: E402


def reid_section(sec, prefix='lec-'):
    """Give cloned l1-l6 sections distinct question IDs so localStorage progress stays separate from /midterm."""
    s = copy.deepcopy(sec)
    for c in s.get('summaryCards', []):
        if not c['id'].startswith(prefix):
            c['id'] = prefix + c['id']
    for g in s.get('mcqGroups', []):
        for q in g.get('questions', []):
            if not q['id'].startswith(prefix):
                q['id'] = prefix + q['id']
    for fc in s.get('flashcards', []):
        if not fc['id'].startswith(prefix):
            fc['id'] = prefix + fc['id']
    return s


def index_exam(idx, payload, label, title_override=None):
    idx.append({
        'id': f"exam:{payload['dataId']}",
        'route': payload['route'],
        'courseName': 'Ergonomics',
        'examLabel': label,
        'year': 3,
        'kind': 'exam',
        'title': title_override or payload['h1'],
        'snippet': payload['subtitle'],
    })
    for s in payload['sections']:
        for c in s.get('summaryCards', []):
            idx.append({
                'id': f"{payload['dataId']}:sum:{s['id']}:{c['id']}",
                'route': payload['route'],
                'courseName': 'Ergonomics',
                'examLabel': s['shortLabel'],
                'year': 3,
                'sectionId': s['id'],
                'sectionLabel': s['shortLabel'],
                'kind': 'summary',
                'title': c['title'],
                'snippet': s['label'],
            })
        for g in s.get('mcqGroups', []):
            for q in g.get('questions', []):
                ans = q['options'][q['correctIndex']] if q.get('options') else ''
                idx.append({
                    'id': f"{payload['dataId']}:q:{q['id']}",
                    'route': payload['route'],
                    'courseName': 'Ergonomics',
                    'examLabel': s['shortLabel'],
                    'year': 3,
                    'sectionId': s['id'],
                    'sectionLabel': s['shortLabel'],
                    'kind': 'question',
                    'title': q['text'],
                    'snippet': ans,
                })


def main():
    mid = json.load(open(MIDTERM_JSON, encoding='utf-8'))

    # Keep ONLY l1..l6 from restored midterm (no past quiz, no tf drill)
    lec_sections = []
    for s in mid['sections']:
        if s['id'] in ('l1', 'l2', 'l3', 'l4', 'l5', 'l6'):
            cloned = reid_section(s, prefix='ergolec-')
            if cloned['id'] == 'l3':
                if not any('tos-extra' in c['id'] for c in cloned['summaryCards']):
                    cloned['summaryCards'].append(build_l3_extra_card())
            lec_sections.append(cloned)

    lec_sections.append(build_lec7_section())
    lec_sections.append(build_lec8_section())

    total_qs = sum(len(g['questions']) for s in lec_sections for g in s.get('mcqGroups', []))
    total_cards = sum(len(s.get('summaryCards', [])) for s in lec_sections)
    total_fc = sum(len(s.get('flashcards', [])) for s in lec_sections)

    lectures_payload = {
        'route': '/year-3/ergonomics/lectures',
        'dataId': 'year-3__ergonomics__lectures',
        'courseId': 'y3-ergo',
        'courseName': 'Ergonomics',
        'year': 3,
        'term': 1,
        'type': 'rev',
        'title': 'Ergonomics — شرح المنهج كامل (8 محاضرات)',
        'badge': '📚 Ergonomics · شرح الـ 8 محاضرات كاملة',
        'h1': 'Ergonomics — شرح المنهج كامل',
        'subtitle': 'Lec 1 Backpack · Lec 2 Scope · Lec 3 WRMSDs · Lec 4 Library · Lec 5 Lifting · Lec 6 HMS · Lec 7 Computers & Laptops · Lec 8 Tools & Posture',
        'sections': lec_sections,
    }

    with open(LECTURES_JSON, 'w', encoding='utf-8') as f:
        json.dump(lectures_payload, f, ensure_ascii=False, indent=2)

    print(f'[OK] Generated {LECTURES_JSON}')
    for s in lec_sections:
        qcnt = sum(len(g['questions']) for g in s.get('mcqGroups', []))
        print(f"  {s['id']:4s} | {len(s['summaryCards']):2d} cards | {qcnt:2d} Qs | {len(s.get('flashcards', [])):2d} flashcards | {s['label']}")
    print(f'TOTAL LECTURES: {len(lec_sections)} lectures, {total_cards} summary cards, {total_qs} Qs, {total_fc} flashcards')

    # Refresh search-index.json for BOTH /midterm (original) and /lectures (dedicated 8 lectures)
    idx = json.load(open(SEARCH_INDEX, encoding='utf-8'))
    idx = [x for x in idx if x.get('route') not in ('/year-3/ergonomics/midterm', '/year-3/ergonomics/lectures')]
    mid_qs = sum(len(g['questions']) for s in mid['sections'] for g in s.get('mcqGroups', []))
    index_exam(idx, mid, 'كويز وملخصات', f'Ergonomics — كويز PT12 وملخصات الميد ({mid_qs} سؤال)')
    index_exam(idx, lectures_payload, 'شرح المنهج كامل (8 محاضرات)', f'Ergonomics — شرح المنهج كامل (8 محاضرات · {total_qs} سؤال)')
    json.dump(idx, open(SEARCH_INDEX, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    leaked = sum(1 for x in idx if 'fox-' in json.dumps(x))
    print(f'[OK] Refreshed search-index.json, total: {len(idx)}, private leaked: {leaked}')
    assert leaked == 0


if __name__ == '__main__':
    main()
