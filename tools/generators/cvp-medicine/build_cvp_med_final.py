# -*- coding: utf-8 -*-
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'tools', 'generators'))
sys.path.insert(0, SCRIPT_DIR)

from shared_exam_page import render_exam_page, upsert_search_index  # noqa: E402
from data_cvp_med_chest import CHEST_BANK_MCQS, SUMMARY_CARDS, FLASHCARDS  # noqa: E402

FINAL_CARDIO_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__cvp-medicine__final-bank.json')
MID_CARDIO_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__cvp-medicine__mid-bank.json')
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'cvp-medicine', 'final.html')


def load_cardio():
    def read_one(path, tag, prefix, is_final):
        d = json.load(open(path, encoding='utf-8'))
        out = []
        for s in d.get('sections', []):
            for g in s.get('mcqGroups', []):
                for idx, q in enumerate(g.get('questions', []), 1):
                    out.append({
                        'uid': f'{prefix}_{idx}',
                        'kind': 'mcq',
                        'text': q['text'].strip(),
                        'options': list(q['options']),
                        'correctIndex': int(q['correctIndex']),
                        'sources': [f'{tag} #{q.get("num", idx)}'],
                        'tag': 'Cardio Final' if is_final else 'Cardio Mid',
                        'tag_cls': 'pill-new' if is_final else 'pill-muted',
                        'cat': 'cardio',
                        'hook': '',
                        'correction': '',
                        'filters': ['cardio_final', 'cardio_all'] if is_final else ['cardio_all'],
                    })
        return out

    seen = set()
    merged = []
    for it in read_one(FINAL_CARDIO_JSON, 'Cardio Final Bank', 'cf', True) + read_one(MID_CARDIO_JSON, 'Cardio Mid Bank', 'cm', False):
        k = it['text'].lower().strip()
        if k in seen:
            continue
        seen.add(k)
        merged.append(it)
    return merged


def main():
    chest = []
    for c in CHEST_BANK_MCQS:
        flts = ['chest']
        if c['topic'] in ('asthma', 'copd'):
            flts.append('asthma_copd')
        elif c['topic'] in ('tb', 'cancer', 'suppurative'):
            flts.append('tb_cancer')
        chest.append({
            'uid': c['uid'],
            'kind': 'mcq',
            'text': c['text'],
            'options': c['options'],
            'correctIndex': c['correctIndex'],
            'sources': c['sources'],
            'tag': 'Chest',
            'tag_cls': 'pill-hot',
            'cat': c['topic'],
            'hook': c['hook'],
            'correction': c['correction'],
            'filters': flts,
        })

    items = chest + load_cardio()
    for idx, it in enumerate(items, 1):
        it['num'] = idx

    uids = [x['uid'] for x in items]
    assert len(uids) == len(set(uids)), 'Duplicate UID!'
    c_chest = len(chest)
    c_cardio = len(items) - c_chest
    c_cfinal = sum(1 for x in items if 'cardio_final' in x['filters'])
    c_ac = sum(1 for x in items if 'asthma_copd' in x['filters'])
    c_tc = sum(1 for x in items if 'tb_cancer' in x['filters'])
    c_notes = sum(1 for x in items if x['correction'])
    assert c_chest == 94 and c_cardio == 120 and len(items) == 214, f'Unexpected counts: {c_chest}, {c_cardio}'

    render_exam_page({
        'out_path': OUT_HTML,
        'store_key': 'pt12_cvp_med_final_v1',
        'title': f'CVP Medicine — الفاينل الشامل ({len(items)} MCQ)',
        'meta_desc': f'{c_chest} سؤال Chest (Asthma · COPD · TB · Lung Cancer · Abscess) + {c_cardio} سؤال Cardio د. أحمد المرسي + ملخصات وكاردات.',
        'h1': f'CVP Medicine — الفاينل ({len(items)} MCQ)',
        'search_placeholder': 'ابحث بكلمة (Asthma, COPD, TB, Cancer, Abscess, Valve...)',
        'nav_links': [('/year-3/cvp-medicine/midterm', 'محاضرات الكارديو'), ('/', 'الرئيسية')],
        'intro_title': 'باطنة ميديسن — الامتحان الإلكتروني (الثلاثاء 5 يناير · 1–3 م)',
        'intro_sub_html': f'مجمّع النصين في مكان واحد بدون تكرار: <b>{c_chest} سؤال Chest</b> (بنك 2024 + فرق PT9) + <b>{c_cardio} سؤال Cardio</b> (بنك د. أحمد المرسي: 100 فاينل + 20 ميد).',
        'stats_boxes': [(len(items), 'إجمالي MCQ'), (c_chest, 'Chest (جديد)'), (c_cfinal, 'Cardio فاينل'), (len(FLASHCARDS), 'كارت سريع')],
        'callout_html': '<b>تحديث الجروبات (22 · 31 ديسمبر):</b> جزء الكارديو من بنك د. أحمد المرسي (كامل هنا)، وجزء الشيست تراجع فيه <b>فويس الشيست الـ 10 دقايق</b> وبوربوينت <span dir="ltr"><code>Asthma-COPD-TB-LungCancer.pptx</code></span> مع الـ 94 سؤال هنا!',
        'teasers': [
            ('chest', 't-blue', f'بنك الـ Chest كامل ({c_chest} سؤال)', 'افتحه ←'),
            ('summary', 't-green', 'زبدة الـ Chest · الكارديو', 'افتحها ←'),
            ('cards', 't-amber', f'كاردات سريعة ({len(FLASHCARDS)} كارت)', 'افتحها ←'),
        ],
        'sidebar_groups': [
            (f'بنك الـ MCQ ({len(items)})', [
                ('all', 'الكل (Chest + Cardio)', len(items), ''),
                ('chest', 'بنك الـ Chest كامل (جديد)', c_chest, 'sb-item-blue'),
                ('cardio_final', 'بنك الكارديو للفاينل', c_cfinal, ''),
                ('cardio_all', 'كل الكارديو (فاينل + ميد)', c_cardio, ''),
                ('asthma_copd', 'Asthma · COPD', c_ac, ''),
                ('tb_cancer', 'TB · Cancer · Abscess', c_tc, ''),
                ('fixes', 'ملاحظات مفتاح البنك', c_notes, ''),
                ('unsaved', 'لسه ما اتحفظش', '•••', ''),
            ]),
            ('ملخص وكاردات', [
                ('summary', 'زبدة الـ Chest · الكارديو', len(SUMMARY_CARDS), 'sb-item-true'),
                ('cards', 'كاردات سريعة', len(FLASHCARDS), 'sb-item-mc'),
            ]),
        ],
        'default_filter': 'all',
        'items': items,
        'summaries': [{'tag': t, 'tag_cls': tc, 'title': h, 'bullets': b} for t, tc, h, b in SUMMARY_CARDS],
        'flashcards': FLASHCARDS,
        'card_cats': ['Asthma & COPD', 'TB', 'Cancer & Abscess', 'Cardio', 'General'],
    })

    upsert_search_index({
        'id': 'exam:year-3__cvp-medicine__final',
        'route': '/year-3/cvp-medicine/final',
        'courseName': 'Cardiovascular Pulmonary Medicine',
        'examLabel': 'الفاينل الشامل (Cardio + Chest)',
        'year': 3,
        'kind': 'exam',
        'title': f'CVP Medicine — الفاينل الشامل ({len(items)} MCQ · Cardio + Chest)',
        'snippet': f'{c_chest} سؤال Chest (Asthma · COPD · TB · Cancer · Abscess) + {c_cardio} سؤال Cardio + ملخصات وكاردات',
    }, '/year-3/cvp-medicine/')


if __name__ == '__main__':
    main()
