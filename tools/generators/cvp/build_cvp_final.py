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
import re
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
    CARDIAC_PHASES_TABLE,
    ECG_SUMMARY_TABLE,
    OFFICIAL_CASES_16,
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
        'examLabel': 'استوديو الحفظ التفاعلي وبنك د. لبيب',
        'year': 3,
        'kind': 'exam',
        'title': f"باطنة علاج طبيعي — استوديو الحفظ ({stats['officialCases']} Case) + {stats['labib53']} سؤال + 80 MCQ",
        'snippet': 'استوديو حفظ تفاعلي بالعربي والإنجليزي ومفاتيح حفظ مصرية سهلة + تسميع بالكتابة + 16 Case رسمية + 53 سؤال + 115 MCQ + PDF للطباعة',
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
    assert len(MCQ_ITEMS) == 115, f'Expected 115 MCQs, got {len(MCQ_ITEMS)}'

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
    assert len(cases) == 2, f'Expected 2 predicted case studies, got {len(cases)}'
    for c in cases:
        assert len(c.get('questions') or []) == 5, f"Case {c['id']} must have exactly 5 questions!"

    # Validate Official Jan 2 16-Case File (bilingual + phonetic atomic schema)
    assert len(OFFICIAL_CASES_16) == 16, f'Expected 16 official cases, got {len(OFFICIAL_CASES_16)}'
    assert sum(1 for c in OFFICIAL_CASES_16 if c['tier'] == 'top4') == 4, 'Expected exactly 4 top4 cases!'
    assert sum(1 for c in OFFICIAL_CASES_16 if c['tier'] == 'backup4') == 4, 'Expected exactly 4 backup4 cases!'
    assert sum(1 for c in OFFICIAL_CASES_16 if c['tier'] == 'rest8') == 8, 'Expected exactly 8 rest8 cases!'
    oc_ids = [c['id'] for c in OFFICIAL_CASES_16]
    assert len(oc_ids) == len(set(oc_ids)), 'Duplicate official case id!'
    oc_qids = [cq['id'] for c in OFFICIAL_CASES_16 for cq in c['questions']]
    assert len(oc_qids) == len(set(oc_qids)), 'Duplicate official case question id!'
    total_points = 0
    for c in OFFICIAL_CASES_16:
        assert c.get('vignette_ar', '').strip(), f"Missing vignette_ar on {c['id']}"
        for cq in c['questions']:
            assert cq.get('q_ar', '').strip(), f"Missing q_ar on {cq['id']}"
            assert cq.get('story_hook', '').strip(), f"Missing story_hook on {cq['id']}"
            pts = cq.get('points') or []
            assert len(pts) >= 1, f"Missing atomic points on {cq['id']}"
            total_points += len(pts)
            for p in pts:
                assert p.get('cue', '').strip(), f"Missing cue on {cq['id']}"
                assert p.get('en', '').strip(), f"Missing en on {cq['id']}"
                assert p.get('ar', '').strip(), f"Missing ar on {cq['id']}"
                assert len(p.get('keywords') or []) >= 1, f"Missing keywords on {cq['id']}"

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
        'labib53Priority': sum(1 for x in LABIB_53 if x['is_priority_top5']),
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
        'officialCases': len(OFFICIAL_CASES_16),
        'officialCaseQs': len(oc_qids),
        'officialPoints': total_points,
        'top4Cases': sum(1 for c in OFFICIAL_CASES_16 if c['tier'] == 'top4'),
        'cards': len(FLASHCARDS),
        'tuhdidat': total_pts,
    }
    assert stats['pt11'] == 30, f"Expected 30 PT11 MCQs, got {stats['pt11']}"

    payload = {
        'meta': {
            'updatedAt': '2027-01-02T10:30:00+02:00',
            'examDate': 'الأحد 3 يناير 2027 · 10:00 ص – 12:00 ظ',
            'format': 'ورقي + بابل شيت · 80 MCQ (30 درجة) + 2 Case Studies × 5 أسئلة ريتن (20 درجة) = 50 درجة',
            'casesDropNote': 'نزل رسمياً ملف د. محمود لبيب (16 Case: 10 Lung + 6 Cardiac) الساعة 12:08 ص — والـ 2 Cases دول هما أعلى حالتين تطابقاً بالحرف مع Section 10 من ملف 31 ديسمبر (Lung Case 1 = 5/5 وLung Case 6 = 4/4)، ولو د. لبيب قسّمها Lung + Cardiac فـ Cardiac Case 1 (Phase I) جاهزة كأولوية قصوى في تاب ملف الـ 16 Cases.',
        },
        'stats': stats,
        'officialCases16': OFFICIAL_CASES_16,
        'cardiacPhasesTable': CARDIAC_PHASES_TABLE,
        'ecgSummaryTable': ECG_SUMMARY_TABLE,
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
    assert 'تحشيش' not in raw_json, 'FORBIDDEN SLANG FOUND IN JSON payload!'
    assert 'تحليل دماغ' not in raw_json, 'Forbidden phrase found in JSON payload!'
    assert 'fox-' not in raw_json, 'PRIVACY FAIL: fox- found in CVP public JSON!'
    assert not re.search(r'(?<![\u0600-\u06FF])سيف(?![\u0600-\u06FF])', raw_json), 'FORBIDDEN NAME سيف IN JSON!'
    assert not re.search(r'\bseif\b', raw_json, re.I), 'FORBIDDEN NAME Seif IN JSON!'
    for bad in [
        'داس ناي', 'أبو سطوح', 'برج راسه', 'البرنس والفيزا', 'نصب عينه',
        'الأنتيم', 'قرطاس ضيق', 'أنجي الهوجة', 'جرد وكركت', 'رزمة فالتة',
        'دفة القطر', 'بمت الميه', 'فول وفواحة', 'الرابط الصوتي',
    ]:
        assert bad not in raw_json, f'BANNED FORCED MNEMONIC PHRASE IN JSON: {bad}'

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        f.write(raw_json)

    print(f'Wrote {OUT_JSON} ({len(raw_json)} bytes)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    update_search_index(stats)


if __name__ == '__main__':
    main()
