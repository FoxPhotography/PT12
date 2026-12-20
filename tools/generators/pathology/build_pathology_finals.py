# -*- coding: utf-8 -*-
"""
Builds BOTH updated Pathology II Final exam JSON files:
  1. public/data/exams/year-3__pathology__final.json
     - Complete 6-section organized summary (`patho_summaries.get_full_summaries()`)
     - All 300 solved questions (MCQ, T/F, interactive MatchingBlocks, solved Enumerate)
     - Continuous sequential numbering 1 -> N across all sections
  2. public/data/exams/year-3__pathology__expected.json
     - Ranked from Highest Recurrence (6x -> 5x -> 4x -> 3x -> 2x -> 2023/PT9 Traps)
     - High-Yield Expected Exam Capsule summary + strategy card
     - Strictly <= 150 total questions, continuously numbered 1 -> M
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_DIR = os.path.join(REPO_ROOT, 'public', 'data', 'exams')

sys.path.insert(0, SCRIPT_DIR)
from patho_summaries import get_full_summaries, get_expected_summaries  # noqa: E402
from patho_questions import QUESTIONS, MATCHING_BLOCKS, WRITTEN_QUESTIONS  # noqa: E402


SECTION_ORDER = [
    {
        'id': 'nutrition',
        'label': 'Ch 1 · التغذية والفيتامينات والعظام (Nutrition & Rickets)',
        'shortLabel': 'Ch 1 · التغذية والعظام',
        'icon': '🦴',
        'source': 'Ch 1 Nutritional Disorders + 2018–2023 Finals, PT9 & PT10',
    },
    {
        'id': 'adaptations-genetics',
        'label': 'Ch 2 · التكيف الخلوي والمناعة والوراثة (Adaptations & Genetics)',
        'shortLabel': 'Ch 2 · التكيف والوراثة',
        'icon': '🧬',
        'source': 'Ch 2 Cell Adaptation, Hypersensitivity & Genetics + Finals',
    },
    {
        'id': 'infectious-general',
        'label': 'Ch 3 · العدوى العامة والفيروسات والفطريات والطفيليات',
        'shortLabel': 'Ch 3 · العدوى والطفيليات',
        'icon': '🦠',
        'source': 'Ch 3 General, Viral, Fungal & Protozoal Infections + Finals',
    },
    {
        'id': 'granulomas',
        'label': 'Ch 4 · الأورام الحبيبية (TB, Leprosy, Syphilis, Bilharziasis)',
        'shortLabel': 'Ch 4 · الأورام الحبيبية',
        'icon': '🫁',
        'source': 'Ch 4 Specific Infective Granulomas + 2018–2023 Finals',
    },
    {
        'id': 'neoplasia',
        'label': 'Ch 5 · الأورام والسرطنة (Neoplasia & Carcinogenesis)',
        'shortLabel': 'Ch 5 · الأورام Neoplasia',
        'icon': '🎯',
        'source': 'Ch 5 Neoplasia & Tumour Behaviour + 2018–2023 Finals',
    },
    {
        'id': 'musculoskeletal',
        'label': 'Ch 6 · أمراض وأورام العظام والمفاصل والعضلات (MSK)',
        'shortLabel': 'Ch 6 · العظام والمفاصل',
        'icon': '🩺',
        'source': 'Ch 6 Musculoskeletal Pathology + 2018–2023 Finals',
    },
]


def infer_chapter_tag(item):
    """Map every question / matching block / written item to its exact Ch X · Subtopic tag."""
    sec = item.get('section', '')
    txt = ' '.join([
        item.get('text', ''),
        item.get('question', ''),
        item.get('title', ''),
        ' '.join(item.get('options', [])),
        ' '.join(p.get('prompt', '') for p in item.get('pairs', [])),
    ]).lower()

    if sec == 'nutrition':
        if any(k in txt for k in ['rickets', 'osteomalacia', 'craniotabes', 'fontanelle', 'harrison', 'pigeon', 'trefoil', 'lordosis', 'pot-belly', 'overweight', 'lymphoid']):
            return 'Ch 1 · Vit D (Rickets / Osteomalacia)'
        if any(k in txt for k in ['vitamin k', 'prothrombin', 'obstructive jaundice']):
            return 'Ch 1 · Vitamin K Deficiency'
        if any(k in txt for k in ['vitamin c', 'vit. c', 'scurvy', 'gums bleeding', 'petechial']):
            return 'Ch 1 · Vitamin C (Scurvy)'
        if any(k in txt for k in ['osteodystroph', 'hyperparathyroidism']):
            return 'Ch 1 / Ch 6 · Osteodystrophies'
        return 'Ch 1 · Nutritional Disorders'

    if sec == 'adaptations-genetics':
        if 'metaplasia' in txt or 'barrett' in txt:
            return 'Ch 2 · Adaptation (Metaplasia)'
        if any(k in txt for k in ['dysplasia', 'hyperplasia', 'hypertrophy', 'atrophy', 'poliomyelitis', 'pancreatic duct']):
            return 'Ch 2 · Cell Adaptation'
        if any(k in txt for k in ['hypersensitivity', 'ige', 'erythroblastosis', 'rh incompatibility']):
            return 'Ch 2 · Hypersensitivity'
        if any(k in txt for k in ['down', 'chromosome', 'chromosomal', 'karyotype', 'translocation', 'non-disjunction', 'deletion', 'mutation', 'trisomy', 'palmar']):
            return 'Ch 2 · Genetics & Chromosomes'
        return 'Ch 2 · Adaptation & Genetics'

    if sec == 'infectious-general':
        if any(k in txt for k in ['hiv', 'aids', 'cns pathology', 'cd4', 'kaposi']):
            return 'Ch 3 · Viral (HIV / AIDS)'
        if any(k in txt for k in ['candid', 'moniliasis', 'thrush', 'actino', 'sulphur']):
            return 'Ch 3 · Fungal (Candida / Actinomycosis)'
        if any(k in txt for k in ['amoeb', 'malaria', 'plasmodi', 'toxoplasm']):
            return 'Ch 3 · Protozoa (Amoeba / Malaria / Toxo)'
        if any(k in txt for k in ['rabies', 'hepatitis', 'herpes', 'varicella', 'hpv', 'virus', 'viral']):
            return 'Ch 3 · Viral Infections'
        return 'Ch 3 · General Infections'

    if sec == 'granulomas':
        if 'rhinoscleroma' in txt:
            return 'Ch 4 · Rhinoscleroma'
        if any(k in txt for k in ['tubercul', 'primary complex', 'ghon', 'pott', 'miliary', 'ileocaecal', 'caseation', 'cold abscess']) and 'leprosy' not in txt and 'syphilis' not in txt:
            return 'Ch 4 · Tuberculosis (TB)'
        if any(k in txt for k in ['leprosy', 'lepra', 'tuberculoid', 'lepromatous']) and 'syphilis' not in txt:
            return 'Ch 4 · Leprosy'
        if any(k in txt for k in ['syphil', 'chancre', 'gumma', 'clutton', 'hutchinson', 'sabre', 'pneumonia alba', 'rhagades', 'condyloma', 'saddle', 'alopecia']) and 'bilharz' not in txt:
            return 'Ch 4 · Syphilis'
        if any(k in txt for k in ['bilharz', 'schistosom', 'cercaria', 'sandy', 'verminous', 'swimmer', 'portal', 'caput', 'hematuria', 'rectosigmoid']) and 'tuberculosis' not in txt:
            return 'Ch 4 · Bilharziasis'
        return 'Ch 4 · Granulomas Comparison'

    if sec == 'neoplasia':
        if any(k in txt for k in ['metastas', 'spread', 'krukenberg', 'portal circulation', 'lymphatic', 'spleen']):
            return 'Ch 5 · Tumour Spread & Metastasis'
        if any(k in txt for k in ['grading', 'grade', 'differentiated', 'staging', 'initiation', 'promotion', 'progression', 'carcinogen', 'aflatoxin', 'uv ', 'hereditary', 'male', 'smoked fish', 'diet']):
            return 'Ch 5 · Grading, Staging & Carcinogenesis'
        return 'Ch 5 · Neoplasia & Nomenclature'

    if sec == 'musculoskeletal':
        if any(k in txt for k in ['osteoarthritis', 'rheumatoid', 'osteophyte', 'pannus', 'morning stiffness', 'swan-neck']):
            return 'Ch 6 · Joints (OA vs RA)'
        if any(k in txt for k in ['myasthenia', 'dermatomyositis', 'duchenne', 'becker', 'dystroph']):
            return 'Ch 6 · Neuromuscular'
        if 'osteomyelit' in txt:
            return 'Ch 6 · Osteomyelitis'
        if any(k in txt for k in ['osteosarcoma', 'osteoclastoma', 'osteochondroma', 'osteoid', 'fibrous dysplasia', 'albright', 'codman', 'sun-ray', 'lipoma', 'metastases', 'prostatic']):
            return 'Ch 6 · Bone Tumours'
        return 'Ch 6 · Bone Disorders'

    return sec


def format_freq_label(freq_num):
    if freq_num >= 3:
        return f'تكرر {freq_num} مرات'
    if freq_num == 2:
        return 'تكرر مرتين'
    return None


def make_mcq_item(q, num):
    freq_num = q.get('freq', 1)
    qtype = q['qtype']
    if freq_num >= 3:
        badge = 'high-yield'
        badge_label = f'🔥 تكرر {freq_num} مرات'
    elif freq_num == 2:
        badge = 'dr'
        badge_label = '📌 تكرر مرتين'
    elif qtype == 'tf':
        badge = 'tf'
        badge_label = 'T / F'
    else:
        badge = 'imp'
        badge_label = 'مهم'

    ch_tag = infer_chapter_tag(q)
    src_str = ' · '.join(q.get('sources', []))
    full_source = f'{ch_tag} · {src_str}' if src_str else ch_tag

    item = {
        'id': q['id'],
        'num': num,
        'text': q['text'],
        'options': list(q['options']),
        'correctIndex': q['correctIndex'],
        'badge': badge,
        'badgeLabel': badge_label,
        'sourceLabel': full_source,
        'explanation': q['explanation'],
    }
    return item


def make_matching_item(mb, start_num):
    freq_num = mb.get('freq_num', 1)
    pairs = []
    cur = start_num
    for p in mb['pairs']:
        pairs.append({
            'id': p['id'],
            'num': cur,
            'prompt': p['prompt'],
            'correctOptionIndex': p['correctOptionIndex'],
            'explanation': p.get('explanation', ''),
        })
        cur += 1
    end_num = cur - 1

    if freq_num >= 3:
        badge = 'high-yield'
        badge_label = f'🔥 تكرر {freq_num} مرات'
    elif freq_num == 2:
        badge = 'dr'
        badge_label = '📌 تكرر مرتين'
    else:
        badge = mb.get('badge', 'imp')
        badge_label = '🔗 سؤال توصيل'

    ch_tag = infer_chapter_tag(mb)
    src_str = mb.get('sourceLabel', '')
    full_source = f'{ch_tag} · {src_str}' if src_str else ch_tag

    block = {
        'id': mb['id'],
        'title': mb['title'],
        'startNum': start_num,
        'endNum': end_num,
        'badge': badge,
        'badgeLabel': badge_label,
        'sourceLabel': full_source,
        'options': list(mb['options']),
        'pairs': pairs,
    }
    return block, cur


def make_written_item(wq, num):
    freq_num = wq.get('freq_num', 1)
    freq_lbl = format_freq_label(freq_num)
    ch_tag = infer_chapter_tag(wq)
    src_str = wq.get('sourceLabel', '')
    full_source = f'{ch_tag} · {src_str}' if src_str else ch_tag
    item = {
        'id': wq['id'],
        'num': num,
        'question': wq['question'],
        'badge': '🔥 مقالي متكرر' if freq_num >= 2 else '✍️ Enumerate محلول',
        'sourceLabel': full_source,
        'isHot': bool(wq.get('isHot', False) or freq_num >= 2),
        'points': list(wq['points']),
    }
    if freq_lbl:
        item['freq'] = freq_lbl
    if wq.get('hook'):
        item['hook'] = wq['hook']
    return item


def build_final_payload():
    full_summaries = get_full_summaries()
    sections = []
    counter = 1

    for sec_meta in SECTION_ORDER:
        sid = sec_meta['id']
        sec_qs = [q for q in QUESTIONS if q['section'] == sid]
        mcqs = [q for q in sec_qs if q['qtype'] == 'mcq']
        tfs = [q for q in sec_qs if q['qtype'] == 'tf']
        mbs = [mb for mb in MATCHING_BLOCKS if mb['section'] == sid]
        wrs = [w for w in WRITTEN_QUESTIONS if w['section'] == sid]

        mcq_groups = []
        if mcqs:
            mcq_items = []
            for q in mcqs:
                mcq_items.append(make_mcq_item(q, counter))
                counter += 1
            mcq_groups.append({
                'title': f'أسئلة الاختيار من متعدد — MCQ ({len(mcq_items)} سؤال)',
                'questions': mcq_items,
            })

        if tfs:
            tf_items = []
            for q in tfs:
                tf_items.append(make_mcq_item(q, counter))
                counter += 1
            mcq_groups.append({
                'title': f'أسئلة الصواب والخطأ — True / False ({len(tf_items)} سؤال)',
                'questions': tf_items,
            })

        matching_out = []
        for mb in mbs:
            blk, counter = make_matching_item(mb, counter)
            matching_out.append(blk)

        written_out = []
        for w in wrs:
            written_out.append(make_written_item(w, counter))
            counter += 1

        sections.append({
            'id': sid,
            'label': sec_meta['label'],
            'shortLabel': sec_meta['shortLabel'],
            'icon': sec_meta['icon'],
            'source': sec_meta['source'],
            'summaryCards': full_summaries[sid],
            'mcqGroups': mcq_groups,
            'matchingBlocks': matching_out,
            'writtenQuestions': written_out,
            'oralGroups': [],
            'flashcards': [],
        })

    total_count = counter - 1
    assert total_count == len(QUESTIONS) + sum(len(b['pairs']) for b in MATCHING_BLOCKS) + len(WRITTEN_QUESTIONS)

    payload = {
        'route': '/year-3/pathology/final',
        'dataId': 'year-3__pathology__final',
        'courseId': 'y3-patho2',
        'courseName': 'Pathology II',
        'year': 3,
        'term': 1,
        'type': 'fin',
        'title': f'Pathology II — الشرح الكامل وبنك الفاينال ({total_count} سؤال)',
        'badge': f'ملخص شامل + {total_count} سؤال محلول + Matching حقيقي',
        'h1': 'Pathology II — المراجعة الشاملة وبنك الفاينال',
        'subtitle': (
            f'ملخص المنهج بالكامل في 6 أبواب مع جداول المقارنة وفخاخ الامتحانات، '
            f'متبوعًا ببنك {total_count} سؤال مرقّم تسلسليًا من 1 إلى {total_count} '
            '(MCQ، True/False، Matching تفاعلي عمود أ ↔ عمود ب، و Enumerate محلول بالكامل).'
        ),
        'sourcePdf': {
            'href': '/data/sources/patho-prev-finals.pdf',
            'label': 'ملف الفاينالات الأصلي (67 صفحة)',
        },
        'sections': sections,
    }
    return payload, total_count


def is_2023_item(q):
    return any('2023' in s for s in q.get('sources', []))


def build_expected_payload():
    """
    Create ranked High-Yield & Expected Exam Bank <= 150 items total:
      Tier 1 (`exp-tier1`): ALL freq >= 3 Qs (75) + Top 4 Matching Blocks (16) + Top 4 Enumerate (4) = 95
      Tier 2 (`exp-tier2`): Next Top 34 MCQs/TFs (freq==2 prio 10, 2023 models, top prio 9)
                            + Next 4 Critical Matching Blocks (16) + Next 5 Enumerate (5) = 55
    Grand total = 150 questions (strictly <= 150), continuously numbered 1 -> 150.
    """
    exp_summaries = get_expected_summaries()

    # Deterministic ranking key: higher freq first, then expected_priority, then 2023 bonus, then original order
    indexed_qs = list(enumerate(QUESTIONS))

    tier1_qs = [
        q for _, q in sorted(
            [(idx, q) for idx, q in indexed_qs if q['freq'] >= 3],
            key=lambda x: (-x[1]['freq'], -x[1]['expected_priority'], -int(is_2023_item(x[1])), x[0]),
        )
    ]

    tier1_mb_ids = ['mb-vir-trans-1', 'mb-gran-1', 'mb-syph-2', 'mb-gran-2']
    tier2_mb_ids = ['mb-msk-2023', 'mb-msk-2022', 'mb-inf-patho-1', 'mb-neo-1']
    mb_by_id = {b['id']: b for b in MATCHING_BLOCKS}

    tier1_wr_ids = ['wr-bilh-portal', 'wr-tb-primary', 'wr-chrom-types', 'wr-chrom-causes']
    tier2_wr_ids = ['wr-neo-factors', 'wr-neo-spread', 'wr-aids', 'wr-candida', 'wr-tb-potts']
    wr_by_id = {w['id']: w for w in WRITTEN_QUESTIONS}

    # Tier 2 Q budget: keep total <= 150
    max_total = 150
    tier1_count = len(tier1_qs) + sum(len(mb_by_id[i]['pairs']) for i in tier1_mb_ids) + len(tier1_wr_ids)
    tier2_fixed = sum(len(mb_by_id[i]['pairs']) for i in tier2_mb_ids) + len(tier2_wr_ids)
    tier2_q_budget = max_total - tier1_count - tier2_fixed
    assert tier2_q_budget > 0

    tier2_pool = [
        (idx, q) for idx, q in indexed_qs if q['freq'] < 3
    ]
    tier2_pool_sorted = sorted(
        tier2_pool,
        key=lambda x: (
            -x[1]['freq'],
            -x[1]['expected_priority'],
            -int(is_2023_item(x[1])),
            x[0],
        ),
    )
    tier2_qs = [q for _, q in tier2_pool_sorted[:tier2_q_budget]]

    counter = 1

    # --- Build Tier 1 section ---
    t1_mcqs = [q for q in tier1_qs if q['qtype'] == 'mcq']
    t1_tfs = [q for q in tier1_qs if q['qtype'] == 'tf']
    t1_groups = []
    if t1_mcqs:
        items = []
        for q in t1_mcqs:
            items.append(make_mcq_item(q, counter))
            counter += 1
        t1_groups.append({
            'title': f'اختيار من متعدد الذهبي — تكرر 3 إلى 6 مرات ({len(items)} سؤال)',
            'questions': items,
        })
    if t1_tfs:
        items = []
        for q in t1_tfs:
            items.append(make_mcq_item(q, counter))
            counter += 1
        t1_groups.append({
            'title': f'صواب وخطأ الذهبي — الأعلى تكراراً بالفاينال ({len(items)} سؤال)',
            'questions': items,
        })

    t1_mbs = []
    for mid in tier1_mb_ids:
        blk, counter = make_matching_item(mb_by_id[mid], counter)
        t1_mbs.append(blk)

    t1_wrs = []
    for wid in tier1_wr_ids:
        t1_wrs.append(make_written_item(wr_by_id[wid], counter))
        counter += 1

    tier1_sec = {
        'id': 'exp-tier1',
        'label': '1. الأسئلة الذهبية (تكررت 3–6 مرات + الكبسولة الشاملة)',
        'shortLabel': 'الأسئلة الذهبية (3–6x)',
        'icon': '🔥',
        'source': 'أعلى الأسئلة تكراراً بالفاينالات (2018–2023 و PT9 Recall)',
        'summaryCards': exp_summaries['exp-capsule'],
        'mcqGroups': t1_groups,
        'matchingBlocks': t1_mbs,
        'writtenQuestions': t1_wrs,
        'oralGroups': [],
        'flashcards': [],
    }

    # --- Build Tier 2 section ---
    t2_mcqs = [q for q in tier2_qs if q['qtype'] == 'mcq']
    t2_tfs = [q for q in tier2_qs if q['qtype'] == 'tf']
    t2_groups = []
    if t2_mcqs:
        items = []
        for q in t2_mcqs:
            items.append(make_mcq_item(q, counter))
            counter += 1
        t2_groups.append({
            'title': f'اختيار من متعدد — تكرار مرتين و 2023 Model B ({len(items)} سؤال)',
            'questions': items,
        })
    if t2_tfs:
        items = []
        for q in t2_tfs:
            items.append(make_mcq_item(q, counter))
            counter += 1
        t2_groups.append({
            'title': f'صواب وخطأ — مصايد القسم وتكرار مرتين ({len(items)} سؤال)',
            'questions': items,
        })

    t2_mbs = []
    for mid in tier2_mb_ids:
        blk, counter = make_matching_item(mb_by_id[mid], counter)
        t2_mbs.append(blk)

    t2_wrs = []
    for wid in tier2_wr_ids:
        t2_wrs.append(make_written_item(wr_by_id[wid], counter))
        counter += 1

    total_expected = counter - 1
    assert total_expected <= 150

    tier2_summary = [
        {
            'id': 'exp-tier2-strategy',
            'title': 'خطة المراجعة السريعة وتوزيع الـ 150 سؤالاً المتوقعة',
            'badge': 'إدارة وقت الليلة',
            'tone': 'amber',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        f'<p>هذا الجزء يضم <b>{total_expected - tier1_count}</b> سؤالاً مرتبة تنازلياً من تكرار مرتين وأفكار <b>2023 Model B / Additional</b> '
                        'وإصلاحات مصايد الأسئلة (مثل <i>Albright syndrome</i>، وحصريّات العظام، وفخ <i>Pott vs Metastasis</i>):</p>'
                        '<ul>'
                        f'<li><b>القسم الأول (Q1 – Q{tier1_count}):</b> جميع أسئلة التكرار العالي (3 إلى 6 مرات) + أقوى 4 جداول Matching + 4 مقالي مضمونين.</li>'
                        f'<li><b>القسم الثاني (Q{tier1_count + 1} – Q{total_expected}):</b> أهم مصايد الـ MCQ/TF المتكررة + جدول أشعة العظام و 2023 + 5 Enumerate متوقعين.</li>'
                        '</ul>'
                    ),
                }
            ],
        }
    ]

    tier2_sec = {
        'id': 'exp-tier2',
        'label': '2. تكررت مرتين + مصايد 2023 و أورام العظام',
        'shortLabel': 'تكرار مرتين + 2023',
        'icon': '⚡',
        'source': 'تكرار مرتين + نماذج 2023 B/Additional + أخطاء مصححة',
        'summaryCards': tier2_summary,
        'mcqGroups': t2_groups,
        'matchingBlocks': t2_mbs,
        'writtenQuestions': t2_wrs,
        'oralGroups': [],
        'flashcards': [],
    }

    payload = {
        'route': '/year-3/pathology/expected',
        'dataId': 'year-3__pathology__expected',
        'courseId': 'y3-patho2',
        'courseName': 'Pathology II',
        'year': 3,
        'term': 1,
        'type': 'fin',
        'title': f'Pathology II — التوقعات والأكثر تكراراً ({total_expected} سؤال)',
        'badge': f'توقعات الفاينال · مرتبة بالتكرار ({total_expected} سؤال)',
        'h1': 'Pathology II — التوقعات الذهبية والأكثر تكراراً',
        'subtitle': (
            f'بنك مكثف لا يتجاوز 150 سؤالاً ({total_expected} سؤال مرقّمين من 1 إلى {total_expected})، '
            'مرتّب تنازلياً من الأسئلة التي تكررت 6 مرات ← 5 ← 4 ← 3 ← 2 ← توقعات 2023 و PT9 مع كبسولة الفخاخ الذهبية.'
        ),
        'sourcePdf': {
            'href': '/data/sources/patho-prev-finals.pdf',
            'label': 'ملف الفاينالات الأصلي (67 صفحة)',
        },
        'sections': [tier1_sec, tier2_sec],
    }
    return payload, total_expected


def validate_payload(payload, expected_max=None):
    nums = []
    seen_ids = set()
    for sec in payload['sections']:
        assert sec['summaryCards'], f'Missing summaryCards in {sec["id"]}'
        for g in sec['mcqGroups']:
            for q in g['questions']:
                assert q['id'] not in seen_ids, f'Duplicate id {q["id"]}'
                seen_ids.add(q['id'])
                cidx = q.get('correctIndex')
                assert isinstance(cidx, int) and 0 <= cidx < len(q['options']), f'Unsolved or invalid correctIndex in {q["id"]}'
                assert q.get('explanation'), f'Missing explanation in {q["id"]}'
                nums.append(q['num'])
        for mb in sec.get('matchingBlocks', []):
            assert mb['id'] not in seen_ids, f'Duplicate block id {mb["id"]}'
            seen_ids.add(mb['id'])
            assert len(mb['pairs']) == 4
            assert mb['startNum'] == mb['pairs'][0]['num']
            assert mb['endNum'] == mb['pairs'][-1]['num']
            # Check bijective or valid mapping within 0..len(options)-1
            for p in mb['pairs']:
                assert p['id'] not in seen_ids, f'Duplicate pair id {p["id"]}'
                seen_ids.add(p['id'])
                assert 0 <= p['correctOptionIndex'] < len(mb['options']), f'Invalid match index in {p["id"]}'
                nums.append(p['num'])
        for w in sec['writtenQuestions']:
            assert w['id'] not in seen_ids, f'Duplicate written id {w["id"]}'
            seen_ids.add(w['id'])
            assert len(w['points']) > 0, f'Empty points in {w["id"]}'
            nums.append(w['num'])

    n = len(nums)
    assert nums == list(range(1, n + 1)), f'Non-sequential numbering! Expected 1..{n}, got {nums[:10]}...{nums[-10:]}'
    if expected_max is not None:
        assert n <= expected_max, f'Exceeded max {expected_max}: got {n}'
    return n


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    final_payload, final_count = build_final_payload()
    v_final = validate_payload(final_payload)
    final_path = os.path.join(OUT_DIR, 'year-3__pathology__final.json')
    with open(final_path, 'w', encoding='utf-8') as f:
        json.dump(final_payload, f, ensure_ascii=False, indent=2)

    exp_payload, exp_count = build_expected_payload()
    v_exp = validate_payload(exp_payload, expected_max=150)
    exp_path = os.path.join(OUT_DIR, 'year-3__pathology__expected.json')
    with open(exp_path, 'w', encoding='utf-8') as f:
        json.dump(exp_payload, f, ensure_ascii=False, indent=2)

    print(f'[OK] Generated {final_path}: {v_final} sequential items across {len(final_payload["sections"])} sections.')
    for s in final_payload['sections']:
        q_cnt = sum(len(g['questions']) for g in s['mcqGroups'])
        m_cnt = sum(len(b['pairs']) for b in s['matchingBlocks'])
        w_cnt = len(s['writtenQuestions'])
        print(f'     - {s["id"]}: summaries={len(s["summaryCards"])}, mcq/tf={q_cnt}, matching={len(s["matchingBlocks"])} ({m_cnt} pairs), written={w_cnt}')

    print(f'[OK] Generated {exp_path}: {v_exp} sequential items (<= 150) across {len(exp_payload["sections"])} sections.')
    for s in exp_payload['sections']:
        q_cnt = sum(len(g['questions']) for g in s['mcqGroups'])
        m_cnt = sum(len(b['pairs']) for b in s['matchingBlocks'])
        w_cnt = len(s['writtenQuestions'])
        print(f'     - {s["id"]}: summaries={len(s["summaryCards"])}, mcq/tf={q_cnt}, matching={len(s["matchingBlocks"])} ({m_cnt} pairs), written={w_cnt}')


if __name__ == '__main__':
    main()
