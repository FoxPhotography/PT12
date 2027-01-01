# -*- coding: utf-8 -*-
"""
Exports structured JSON data for the React Bits CVP Physical Therapy (Dr. Mahmoud Labib)
Final Exam Rescue Page (/year-3/cvp/final -> src/pages/CvpFinalRescuePage.tsx):
  Output: public/data/cvp-final-rescue.json

Also upserts 1 top-level exam entry in public/data/search-index.json
and asserts zero fox- hits in search-index.json and catalog.ts.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'cvp-final-rescue.json')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')
CATALOG_TS = os.path.join(REPO_ROOT, 'src', 'data', 'catalog.ts')

sys.path.insert(0, SCRIPT_DIR)
from data_cvp_final import (  # noqa: E402
    MCQ_ITEMS,
    WRITTEN_QUESTIONS,
    PREDICTED_EXAM,
    LABIB_53,
    TUHDIDAT_61,
    CASES_TABLE,
    FLASHCARDS,
)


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
        'title': f"باطنة علاج طبيعي — خطة الساعتين: {stats['labib53']} سؤال د. لبيب + نظام 80 MCQ و2 Cases",
        'snippet': 'خطة الساعتين: 53 سؤال د. لبيب بالزتونة + نظام 80 MCQ (30 درجة) و2 Cases (20 درجة) + 28 ريتن بمفاتيح الحفظ',
    }
    assert 'تحليل دماغ' not in json.dumps(new_entry, ensure_ascii=False), 'Forbidden phrase found in search entry!'

    entries = [e for e in entries if e.get('id') != target_id]
    insert_at = len(entries)
    for idx, e in enumerate(entries):
        if str(e.get('route', '')).startswith('/year-3/cvp/'):
            insert_at = idx
            break
    entries.insert(insert_at, new_entry)

    fox_hits = [e for e in entries if 'fox-' in json.dumps(e, ensure_ascii=False)]
    assert len(fox_hits) == 0, 'PRIVACY FAIL: fox- found in search-index.json!'
    with open(CATALOG_TS, 'r', encoding='utf-8') as f:
        assert 'fox-' not in f.read(), 'PRIVACY FAIL: fox- found in catalog.ts!'

    with open(SEARCH_INDEX, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False)
    print(f'Updated {SEARCH_INDEX} (total={len(entries)}, fox_hits=0)')


def main():
    # Validate MCQs
    uids = [m['uid'] for m in MCQ_ITEMS]
    assert len(uids) == len(set(uids)), 'Duplicate MCQ uid!'
    assert all(m['kind'] == 'mcq' for m in MCQ_ITEMS), 'Non-MCQ found!'
    assert len(MCQ_ITEMS) == 105, f'Expected 105 MCQs, got {len(MCQ_ITEMS)}'

    # Validate Labib 53-Q PDF
    assert len(LABIB_53) == 53, f'Expected 53 Labib questions, got {len(LABIB_53)}'
    l53_nums = [x['num'] for x in LABIB_53]
    assert l53_nums == list(range(1, 54)), 'LABIB_53 must be numbered 1..53 sequentially!'

    # Validate Predicted Exam (Official Dec 31 PT12 Format: 80 MCQs + 2 Cases x 5 Qs = 50 Marks)
    assert len(PREDICTED_EXAM['mcq_uids']) == 80, f"Expected 80 predicted MCQs, got {len(PREDICTED_EXAM['mcq_uids'])}"
    assert len(set(PREDICTED_EXAM['mcq_uids'])) == 80, 'Duplicate predicted MCQ uid!'
    for u in PREDICTED_EXAM['mcq_uids']:
        assert u in uids, f'Missing predicted MCQ uid: {u}'

    cases = PREDICTED_EXAM.get('cases') or []
    assert len(cases) == 2, f'Expected 2 practice case studies, got {len(cases)}'
    for c in cases:
        assert len(c.get('questions') or []) == 5, f"Case {c['id']} must have exactly 5 questions!"

    # Validate Written & Tuhdidat
    wids = [w['id'] for w in WRITTEN_QUESTIONS]
    for w in PREDICTED_EXAM['written_ids']:
        assert w in wids, f'Missing predicted written id: {w}'
    for w in WRITTEN_QUESTIONS:
        ms = w.get('mnemonics') or []
        assert len(ms) >= 1, f"Missing mnemonics on {w['id']}"
        for m in ms:
            assert m.get('phrase', '').strip(), f"Empty mnemonic phrase on {w['id']}"
            assert len(m.get('items') or []) >= 3, f"Mnemonic needs >=3 mapped items on {w['id']}"

    total_pts = sum(len(pts) for _, pts in TUHDIDAT_61)
    assert total_pts == 61, f'Expected 61 تحديدات points, got {total_pts}'

    # Number MCQs sequentially
    mcqs = []
    for idx, m in enumerate(MCQ_ITEMS, 1):
        cm = dict(m)
        cm['num'] = idx
        mcqs.append(cm)

    stats = {
        'labib53': len(LABIB_53),
        'labib53New': sum(1 for x in LABIB_53 if x['is_new']),
        'labib53Seif': sum(1 for x in LABIB_53 if x['is_seif_top5']),
        'mcqs': len(mcqs),
        'pt11': sum(1 for m in mcqs if m['pt11']),
        'pt10': sum(1 for m in mcqs if m['pt10']),
        'pt12': sum(1 for m in mcqs if m['pt12']),
        'fixes': sum(1 for m in mcqs if m['correction']),
        'written': len(WRITTEN_QUESTIONS),
        'wt1': sum(1 for w in WRITTEN_QUESTIONS if w['tier'] == 'tier1'),
        'wpast': sum(1 for w in WRITTEN_QUESTIONS if w['in_past_written']),
        'wpt12': sum(1 for w in WRITTEN_QUESTIONS if w['in_pt12_book']),
        'predMcq': len(PREDICTED_EXAM['mcq_uids']),
        'predCases': len(cases),
        'predCaseQs': sum(len(c['questions']) for c in cases),
        'cards': len(FLASHCARDS),
        'tuhdidat': total_pts,
    }
    assert stats['pt11'] == 30, f"Expected 30 PT11 MCQs, got {stats['pt11']}"

    payload = {
        'meta': {
            'updatedAt': '2026-12-31T22:45:00+02:00',
            'examDate': 'الأحد 3 يناير 2027 · 10:00 ص – 12:00 ظ',
            'format': 'ورقي + بابل شيت · 80 MCQ (30 درجة) + 2 Case Studies × 5 أسئلة ريتن (20 درجة) = 50 درجة',
            'casesDropNote': 'د. محمود لبيب لسه هيبعت ملف الـ Cases الرسمي — الـ 2 Cases دول متحدثين لتغطية كل المتوقع فعلاً (100% من ريتن PT10 وPT11 + أولويات د. لبيب الـ 5 + Angina/MI + كبسولة PAD) عشان محدش يخاطر.',
        },
        'stats': stats,
        'labib53': LABIB_53,
        'mcqs': mcqs,
        'written': WRITTEN_QUESTIONS,
        'predicted': PREDICTED_EXAM,
        'tuhdidat': [{'group': g, 'items': pts} for g, pts in TUHDIDAT_61],
        'casesTable': CASES_TABLE,
        'flashcards': [
            {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
            for f in FLASHCARDS
        ],
    }

    raw_json = json.dumps(payload, ensure_ascii=False)
    assert 'تحليل دماغ' not in raw_json, 'Forbidden phrase found in JSON payload!'
    assert 'fox-' not in raw_json, 'PRIVACY FAIL: fox- found in CVP public JSON!'

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        f.write(raw_json)

    print(f'Wrote {OUT_JSON} ({len(raw_json)} bytes)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    update_search_index(stats)


if __name__ == '__main__':
    main()
