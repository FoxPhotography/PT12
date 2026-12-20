# -*- coding: utf-8 -*-
"""
Generates Ibrahim's PRIVATE, unindexed Pathology II final cram/prediction sheet:
  Output: public/p/fox-patho-7m3r9q.html
  URL:    https://pt12-kfs.vercel.app/p/fox-patho-7m3r9q

Strict guarantees:
  1. NOT added to src/data/catalog.ts or public/data/search-index.json (hidden).
  2. `<meta name="robots" content="noindex,nofollow,noarchive">`.
  3. Zero duplicate questions, NO chapter grouping, continuous numbering 1..N (N < 200).
  4. Ordered strictly from HIGHEST exam probability -> lower probability:
       Tier 1 (مضمون — PT11 + تكرر عالي 3–6x أو مصايد 2022/2023)
       Tier 2 (تناوب ذهبي — أسئلة تكررت 4–6x في 2018–2023 لم ترد بنص PT11)
       Tier 3 (قوي جداً — باقي أسئلة PT11 المؤكدة + أسئلة 3x المتكررة)
       Tier 4 (جديد PT11 — الـ 19 نقطة الجديدة من هايلايت السنة اللي فاتت)
       Tier 5 (احتياطي مهم — أهم فخاخ 2x / PT10 / المصادر غير المكررة + جدولين Matching)
"""

import html
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'p', 'fox-patho-7m3r9q.html')

sys.path.insert(0, SCRIPT_DIR)
from build_pt11_final import PT11_QUESTIONS  # noqa: E402
from patho_questions import QUESTIONS, MATCHING_BLOCKS  # noqa: E402


def strip_tags(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()


def norm_text(s):
    return re.sub(r'[^a-z0-9]+', ' ', strip_tags(s).lower()).strip()


def concise_hook(expl, max_len=175):
    t = strip_tags(expl)
    t = t.replace('صحيح ✓:', '').replace('خطأ ✗:', '').replace('خطأ كامل ✗:', '').replace('خطأ مزدوج ✗:', '').strip()
    t = re.sub(r'\(صورة\s*#?\d+.*?\)', '', t)
    t = re.sub(r'\(كراسة.*?\)', '', t)
    t = re.sub(r'\(إضافة من امتحان PT11\)', '', t)
    t = re.sub(r'—\s*إضافة من امتحان PT11\.?', '', t)
    t = re.sub(r'نص الكتاب(\s*المظلل)?\s*[:\-–]?', '', t)
    t = re.sub(r'^(وتنبيه|تنبيه)\s*(كابتشن|كومنت|صورة)\s*#?\d+\s*[:\-–]?\s*', '', t)
    t = re.sub(r'^(إعادة بناء\s*)?(نقل حرفي من\s*)?(سكرينشوت|كومنت|كابتشن|صورة|وكومنت|وكابتشن)\s*[^:]*[:\-–]\s*', '', t)
    t = re.sub(r'\b(وكومنت|وكابتشن|وصورة|وتنبيه كابتشن|كابتشن|كومنت|كراسة|صورة|سكرينشوت)\s*(الامتحان\s*)?(#?\d+|Enas|PT11)\s*', '', t)
    t = re.sub(r'\s+', ' ', t).strip(' .—-:,؛')
    if len(t) > max_len:
        t = t[:max_len].rsplit(' ', 1)[0] + '…'
    return t


def build_items():
    q_by_id = {q['id']: q for q in QUESTIONS}
    mb_by_id = {m['id']: m for m in MATCHING_BLOCKS}

    # Pre-check semantic duplicates we intentionally exclude from rotation so every slot earns its place
    SKIP_ROTATION = {
        'nut-07',  # already PT11 #03 (Vit K obstructive jaundice)
        'gr-12',   # already PT11 #45 (Cold abscess)
        'gr-15',   # already PT11 #46 (Severest leprosy)
        'gr-41',   # already PT11 #40 (Intestinal TB ileocaecal)
        'neo-14',  # already PT11 #73 (Sarcoma CT)
        'msk-06',  # already PT11 #101 (Osteoclastoma locally malignant)
        'msk-22',  # already PT11 #106 & #108 (Dermatomyositis & Myasthenia gravis)
    }

    items = []
    seen_texts = set()
    used_bank_ids = set()

    def add_item(entry):
        nt = norm_text(entry['text'])
        if nt in seen_texts:
            return False
        seen_texts.add(nt)
        items.append(entry)
        return True

    # Partition PT11 (108 unique questions) cleanly by exam likelihood
    pt11_tier1 = []  # PT11 + expected (freq>=3 or priority==10)
    pt11_tier3 = []  # PT11 + remaining expected / final_only
    pt11_tier4 = []  # PT11 19 new points

    for pq in PT11_QUESTIONS:
        mid = pq.get('match_id')
        ov = pq['overlap']
        freq = q_by_id[mid]['freq'] if mid in q_by_id else (2 if ov == 'expected' else (1 if ov == 'final_only' else 0))
        prio = q_by_id[mid]['expected_priority'] if mid in q_by_id else 8
        if mid:
            used_bank_ids.add(mid)

        entry = {
            'uid': pq['id'],
            'kind': 'mcq',
            'tier_key': '',
            'badge_kind': '',
            'prob_label': '',
            'source_tag': '',
            'ch_tag': pq['ch_tag'],
            'text': pq['text'],
            'options': list(pq['options']),
            'correctIndex': pq['correctIndex'],
            'hook': concise_hook(pq['explanation']),
            'score': 0,
        }

        if ov == 'expected' and (freq >= 3 or prio >= 9 or pq['section'] == 'musculoskeletal'):
            entry['tier_key'] = 'must'
            entry['badge_kind'] = 'hot'
            f_txt = f'تكرر {freq}x' if freq >= 2 else '2022/2023'
            entry['prob_label'] = f'🔥 مضمون · PT11 + {f_txt}'
            entry['source_tag'] = f'PT11 · {pq["ch_tag"]}'
            entry['score'] = 1000 + freq * 25 + prio * 3
            pt11_tier1.append(entry)
        elif ov == 'new':
            entry['tier_key'] = 'pt11new'
            entry['badge_kind'] = 'new'
            entry['prob_label'] = '🆕 جديد PT11'
            entry['source_tag'] = f'PT11 · {pq["ch_tag"]}'
            entry['score'] = 760
            pt11_tier4.append(entry)
        else:
            entry['tier_key'] = 'strong'
            entry['badge_kind'] = 'amber'
            entry['prob_label'] = f'⚡ قوي · PT11 + سابق' if ov == 'final_only' else f'⚡ قوي · PT11 + {freq}x'
            entry['source_tag'] = f'PT11 · {pq["ch_tag"]}'
            entry['score'] = 820 + freq * 20 + prio * 2
            pt11_tier3.append(entry)

    # Sort Tier 1 highest frequency first
    pt11_tier1.sort(key=lambda x: -x['score'])
    pt11_tier3.sort(key=lambda x: -x['score'])

    # Gather expected rotation items NOT in PT11
    exp = json.load(open(os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__pathology__expected.json'), encoding='utf-8'))
    exp_q_ids = [q['id'] for s in exp['sections'] for g in s['mcqGroups'] for q in g['questions']]
    exp_map_src = {}
    for s in exp['sections']:
        for g in s['mcqGroups']:
            for q in g['questions']:
                exp_map_src[q['id']] = q.get('sourceLabel', '')

    rot_high = []  # freq >= 4 (classic rotation champions!)
    rot_med = []   # freq == 3 or top freq == 2
    for qid in exp_q_ids:
        if qid in used_bank_ids or qid in SKIP_ROTATION:
            continue
        q = q_by_id[qid]
        ch = exp_map_src.get(qid, '').split(' · ')[:2]
        ch_short = ' · '.join(ch) if ch else q['section']
        qkind = 'tf' if q['qtype'] == 'tf' else 'mcq'
        entry = {
            'uid': q['id'],
            'kind': qkind,
            'tier_key': 'rotate',
            'badge_kind': 'hot' if q['freq'] >= 4 else 'amber',
            'prob_label': f'🎯 تناوب · تكرر {q["freq"]}x' if q['freq'] >= 3 else '🎯 متوقع · تكرر 2x',
            'source_tag': f'{" · ".join(q.get("sources", [])[:2])} · {ch_short}',
            'ch_tag': ch_short,
            'text': q['text'],
            'options': list(q['options']),
            'correctIndex': q['correctIndex'],
            'hook': concise_hook(q['explanation']),
            'score': q['freq'] * 25 + q['expected_priority'] * 3 + (10 if q['qtype'] == 'mcq' else 0),
        }
        if q['freq'] >= 4:
            rot_high.append(entry)
        else:
            rot_med.append(entry)

    rot_high.sort(key=lambda x: -x['score'])
    rot_med.sort(key=lambda x: -x['score'])

    # Hand-picked high-value non-redundant traps from final bank (PT10 / 2019–2023 / Source p23-24)
    EXTRA_IDS = [
        'nut-18',  # Vit C gums bleeding (PT10)
        'ag-05',   # Barrett's oesophagus -> Columnar metaplasia
        'ag-06',   # Chronic smoker bronchus -> Squamous metaplasia
        'ag-09',   # Rh incompatibility -> Type II hypersensitivity
        'ag-15',   # Dysplasia decreased mitosis trap
        'ag-16',   # Dysplasia smaller nucleus trap
        'ag-19',   # Poliomyelitis neuropathic atrophy
        'inf-01',  # Systemic candidiasis iatrogenic
        'inf-11',  # Most dangerous malaria -> P. falciparum
        'inf-15',  # Sulphur granules -> Actinomycosis
        'inf-23',  # HPV RNA trap (it's DNA)
        'inf-25',  # AIDS breast milk
        'inf-32',  # Amoebic liver abscess pus trap
        'inf-33',  # Amoeboma mimics carcinoma
        'gr-39',   # DM predisposes to TB
        'gr-55',   # Chancre heals without scar even untreated
        'gr-58',   # Gumma localized vs diffuse trap
        'gr-64',   # Saddle-shaped nose -> late congenital
        'gr-73',   # No definite relation intestinal bilharzia & colon CA
        'gr-74',   # CRF urinary bilharzia
        'msk-19',  # Osteolytic bone thickening trap
        'neo-26',  # Krukenberg transcoelomic trap
        'gr-33',   # Epithelioid = modified macrophage (not lymphocyte!)
        'inf-28',  # Rabies brain (not respiratory!)
        'msk-24',  # Osteopetrosis marble bone
    ]
    extras = []
    for qid in EXTRA_IDS:
        if qid in used_bank_ids or qid not in q_by_id:
            continue
        q = q_by_id[qid]
        qkind = 'tf' if q['qtype'] == 'tf' else 'mcq'
        extras.append({
            'uid': q['id'],
            'kind': qkind,
            'tier_key': 'reserve',
            'badge_kind': 'muted',
            'prob_label': f'📌 فخ مهم · {q["freq"]}x' if q['freq'] >= 2 else '📌 فخ امتحان',
            'source_tag': ' · '.join(q.get('sources', [])[:2]),
            'ch_tag': q['section'],
            'text': q['text'],
            'options': list(q['options']),
            'correctIndex': q['correctIndex'],
            'hook': concise_hook(q['explanation']),
            'score': q['freq'] * 15 + q['expected_priority'],
        })
    extras.sort(key=lambda x: -x['score'])

    # Assemble flat probability-ranked list, leaving room for 2 Matching blocks (8 items) strictly < 200
    MAX_ITEMS = 198
    MATCH_IDS = ['mb-syph-3', 'mb-msk-2023']  # 2 top matching blocks (4+4 = 8 pairs)
    match_count = sum(len(mb_by_id[mid]['pairs']) for mid in MATCH_IDS)
    budget_q = MAX_ITEMS - match_count

    for bucket in (pt11_tier1, rot_high, pt11_tier3, pt11_tier4, rot_med, extras):
        for entry in bucket:
            if len(items) >= budget_q:
                break
            add_item(entry)

    # Number 1..len(items) sequentially
    seq = 1
    for it in items:
        it['num'] = seq
        seq += 1

    # Add 2 Matching blocks (each pair gets its own unique sequential number up to <= 198!)
    matching_cards = []
    for m_idx, mid in enumerate(MATCH_IDS, 1):
        mb = mb_by_id[mid]
        start_num = seq
        pairs = []
        for p in mb['pairs']:
            pairs.append({
                'num': seq,
                'prompt': strip_tags(p['prompt']),
                'answer': strip_tags(mb['options'][p['correctOptionIndex']]),
                'hook': concise_hook(p.get('explanation', '')),
            })
            seq += 1
        matching_cards.append({
            'uid': mid,
            'kind': 'matching',
            'tier_key': 'matching',
            'badge_kind': 'match',
            'prob_label': f'🔗 سؤال توصيل #{m_idx} (الأعلى تكراراً)',
            'source_tag': mb.get('sourceLabel', ''),
            'title': mb.get('title', ''),
            'startNum': start_num,
            'endNum': seq - 1,
            'options': [strip_tags(o) for o in mb['options']],
            'pairs': pairs,
        })

    total = seq - 1
    assert total < 200, f'Must be strictly < 200, got {total}'
    assert len(items) + match_count == total

    # Final hard uniqueness check
    all_nums = [it['num'] for it in items] + [p['num'] for mc in matching_cards for p in mc['pairs']]
    assert all_nums == list(range(1, total + 1)), 'Non-sequential numbering!'
    assert len(seen_texts) == len(items), 'Duplicate question text!'

    stats = {
        'total': total,
        'mcq': sum(1 for i in items if i['kind'] == 'mcq'),
        'tf': sum(1 for i in items if i['kind'] == 'tf'),
        'matchPairs': match_count,
        'matchBlocks': len(matching_cards),
        'must': sum(1 for i in items if i['tier_key'] == 'must'),
        'strong': sum(1 for i in items if i['tier_key'] == 'strong'),
        'pt11new': sum(1 for i in items if i['tier_key'] == 'pt11new'),
        'rotate': sum(1 for i in items if i['tier_key'] == 'rotate'),
        'reserve': sum(1 for i in items if i['tier_key'] == 'reserve'),
    }

    # Shortest high-yield TRUE-only T/F memorization list (all 22 freq>=3 + 6 classic freq==2 = 28 exact)
    TRUE_FLIP_WARNS = {
        'ag-26': 'لو قال 23 أو 24 زوج autosomes أو sex chromosome واحد ← False فوراً.',
        'gr-48': 'لو قال Pott\'s بيحفظ الـ disc أو لا يسبب paraplegia ← False (ده Metastases!).',
        'neo-20': 'لو قال hormones = initiators أو initiation reversible ← False.',
        'ag-27': 'لو قال 46 أو 48 كروموسوم أو Trisomy 20 ← False.',
        'ag-29': 'كلهم أسباب مثبتة للتشوهات الكروموسومية وأشهرهم maternal age > 35.',
        'msk-11': 'لو قال Osteoma أو Osteochondroma بيتحولوا عادةً بنفس الدرجة انتبه؛ الصيغة دي لـ Paget\'s & Fibrous dysplasia.',
        'neo-19': 'لو قال Higher grade/stage = better prognosis ← False (العكس!).',
        'gr-76': 'لو قال Piles تسبب Melena أو Portal HTN يسبب Haemoptysis ← False فوراً!',
        'inf-20': 'لو قال cell death فقط أو proliferation فقط بالنفي ← False.',
        'gr-47': 'لو قال cervical أو lower lumbar/sacral أو إن Leprosy بتصيبهم ← False.',
        'gr-63': 'الثالوث ده تحديداً لـ Late congenital syphilis (لو قال early أو شال واحدة ← False).',
        'neo-18': 'لو بدّل تعريف Grading بـ Staging (extent of spread) ← False!',
        'ag-21': 'لو قال temporary أو reversible alteration ← False.',
        'ag-25': 'Deletion = فقدان مادة وراثية ← قاتل (Fatal).',
        'inf-18': 'لو قال الفيروس بيتكاثر خارج الخلايا (extracellularly) ← False.',
        'msk-15': 'لو قال benign أو malignant أو حول الكاحل ← False (حول الركبة + locally malignant).',
        'msk-22': 'Myasthenia = anti-ACh receptors · Dermatomyositis = muscle weakness + skin rash.',
        'neo-23': 'الوراثة لها دور في سرطان القولون والمبيض (Colon & Ovary).',
        'neo-25': 'Carcinoma ← lymphatics مبكراً · Portal ← liver (لو قال Sarcoma lymphatics مبكراً ← False).',
        'gr-72': 'البلهارسيا المعوية تسبب dysentery والبوليبات الكثيرة تعمل انسداد/ضيق.',
        'msk-18': 'لو قال إن Osteoporosis لا تحدث بالشلل ← False.',
        'nut-07': 'لو قال Obstructive jaundice يمنع امتصاص Vit C أو Vit D ← False (الصح Vit K!).',
        'gr-73': 'لو قال البلهارسيا المعوية تسبب سرطان القولون بوضوح ← False حسب نص المنهج.',
        'inf-29': 'لو قال Candidiasis = protozoal أو مش موجودة طبيعياً ← False.',
        'gr-42': 'Secondary intestinal TB = ulcers وقد تُثقب وتعمل septic peritonitis.',
        'gr-53': 'Lepra foamy cells خاصة بـ Lepromatous (لو قال Tuberculoid ← False!).',
        'gr-64': 'Saddle nose = Late congenital (لو قال early ← False!).',
        'neo-27': 'الطحال والقلب والعضلات نادر جداً يجيلهم انبثاثات (لو قال common ← False).',
    }
    true_extra_ids = ['gr-73', 'inf-29', 'gr-42', 'gr-53', 'gr-64', 'neo-27']
    true_pool = [
        q for q in QUESTIONS
        if q['qtype'] == 'tf' and q['correctIndex'] == 0 and (q['freq'] >= 3 or q['id'] in true_extra_ids)
    ]
    true_pool.sort(key=lambda q: (-q['freq'], -q['expected_priority'], q['id']))
    true_list = []
    for t_idx, q in enumerate(true_pool, 1):
        true_list.append({
            'num': t_idx,
            'uid': 't_' + q['id'],
            'text': q['text'],
            'freq': q['freq'],
            'sources': ' · '.join(q.get('sources', [])[:2]),
            'flip_warn': TRUE_FLIP_WARNS.get(q['id'], concise_hook(q['explanation'])),
        })
    assert len(true_list) == 28, f'Expected 28 true rules, got {len(true_list)}'
    stats['trueRule'] = len(true_list)

    # Exact 47 "Most Common" flashcards transcribed verbatim from ALL "Most Common" Questions (3 pages)
    most_common_cards = [
        # A) Most Common "Site" (18)
        ('site', 'A) Site', 'Most common site of amoebic liver abscess', ['Upper right lobe'], ''),
        ('site', 'A) Site', 'Most common site of lymph node enlargement in toxoplasmosis', ['Cervical group'], ''),
        ('site', 'A) Site', 'Most common site of T.B.', ['Lung'], ''),
        ('site', 'A) Site', 'Most common site of Secondary T.B.', ['"Apex" of lung'], ''),
        ('site', 'A) Site', 'Most common site of intestinal / Enteritis T.B.', ['Ileocecal region'], ''),
        ('site', 'A) Site', 'Most common site of Bone / osteomyelitis T.B.', ['End of long bones & Vertebrae'], ''),
        ('site', 'A) Site', "Most common site of Pott's disease / Vertebral T.B.", ['Lower thoracic & upper lumbar [T6 : L3]'], ''),
        ('site', 'A) Site', 'Most common site of Bilharzial cystitis', ['Anatomically: Trigone', 'Histologically: Lamina propria'], ''),
        ('site', 'A) Site', 'Most common site of Large intestine / colon bilharziasis', ['Anatomically: Rectosigmoid', 'Histologically: Submucosa'], ''),
        ('site', 'A) Site', 'Most common site of Sandy Patches', ['Bladder'], ''),
        ('site', 'A) Site', 'Most common site of bilharzial polyps', ['Intestine'], ''),
        ('site', 'A) Site', 'Most common site of Schistosoma haematobium & Schistosoma mansoni', ['S. haematobium: Genitourinary system & Lung', 'S. mansoni: GIT'], ''),
        ('site', 'A) Site', 'Most common site of compact [ivory] osteoma', ['Skull'], ''),
        ('site', 'A) Site', 'Most common site of: Osteosarcoma · Osteoclastoma (GCT) · Osteochondromas', ['[Distal] lower Femur & [Proximal] upper tibia (around Knee)'], ''),
        ('site', 'A) Site', 'Most common site of osteoarthritis [OA] / [DJD]', ['Knee'], ''),
        ('site', 'A) Site', 'Most common site of Rheumatoid arthritis [Rh]', ['Hand & Fingers'], ''),
        ('site', 'A) Site', 'Most common site of Metastasis in bone', ['Axial bones (Skull, ribs, vertebrae) + Humerus + Femur + Pelvis'], 'ملحوظة: مكتوبة في أصل الملف سهواً Axillary والمقصود Axial.'),
        ('site', 'A) Site', 'Most common site of metastasis drained by:', ['Systemic circulation: Lung', 'Portal circulation: Liver'], ''),
        # B) Most Common "Form / Type" (23)
        ('form', 'B) Form / Type', 'Most common type of characteristic cell of viral infection [Inflammation]', ['Macrophages & lymphocytes'], ''),
        ('form', 'B) Form / Type', 'Most common type of Pneumonia [with adults]', ['Bacterial Pneumonia'], ''),
        ('form', 'B) Form / Type', 'Most common type of cells that is affected by AIDS', ['CD4+ T-cells'], ''),
        ('form', 'B) Form / Type', 'Most common type of Fungal infection', ['Candidal (Candida albicans, occasionally Candida tropicalis)'], ''),
        ('form', 'B) Form / Type', 'Most common form of Mucocutaneous candidiasis', ['Oral thrush'], ''),
        ('form', 'B) Form / Type', 'Most common type of Amoebic infection', ['Amoebic colitis'], ''),
        ('form', 'B) Form / Type', "Most common characteristic cell of T.B.", ["Langhans' giant cells"], ''),
        ('form', 'B) Form / Type', 'Most common type of T.B. in adults, middle age & old age', ['Secondary T.B.'], ''),
        ('form', 'B) Form / Type', 'Most common type of T.B. in childhood', ['Primary T.B.'], ''),
        ('form', 'B) Form / Type', 'Most common severe type of leprosy', ['Lepromatous leprosy'], ''),
        ('form', 'B) Form / Type', 'Most common mild type of leprosy', ['Tuberculoid leprosy'], ''),
        ('form', 'B) Form / Type', 'Most common type of osteoarthritis [OA] / [DJD]', ['Old age: Primary OA', 'Younger age: Secondary OA'], ''),
        ('form', 'B) Form / Type', 'Most common form of metastasis', ['Osteolytic'], ''),
        ('form', 'B) Form / Type', 'Most common dangerous form of Plasmodia of malaria', ['Plasmodium falciparum'], ''),
        ('form', 'B) Form / Type', 'Most common chronic disorders of synovial joints', ['Osteoarthritis [OA]'], ''),
        ('form', 'B) Form / Type', 'Most common benign cartilage-forming lesions', ['Osteochondromas'], ''),
        ('form', 'B) Form / Type', 'Most common Malignant bone tumour', ['Metastasis'], ''),
        ('form', 'B) Form / Type', 'Most common Primary malignant bone tumour', ['Osteosarcoma'], ''),
        ('form', 'B) Form / Type', 'Most common Gender with:', ['Cancer (in general): Males', 'Thyroid cancer: Females', 'Myasthenia gravis: Females'], ''),
        ('form', 'B) Form / Type', 'Most common intestinal infection of Man', ['Amoebiasis'], ''),
        ('form', 'B) Form / Type', 'Most common seasonal infection', ['Influenza'], ''),
        ('form', 'B) Form / Type', 'Most common chromosomal aberration', ['Down syndrome'], ''),
        ('form', 'B) Form / Type', 'Most common deformity in:', ['Osteomalacia: Lumbar lordosis', 'Rickets: Dorsal kyphosis'], ''),
        # C) Most Common "Route / Spread" (4)
        ('route', 'C) Route / Spread', 'Most common route of spread of AIDS', ['Sexual'], ''),
        ('route', 'C) Route / Spread', 'Most common route of spread of T.B.', ['Lymphatic'], ''),
        ('route', 'C) Route / Spread', 'Most common route of spread of Bilharziasis', ['Swimmers [in stagnant water] (مياه راكدة)'], ''),
        ('route', 'C) Route / Spread', 'Most common route of spread of Syphilis', ['Sexual'], ''),
        # D) Most Common "Cause" (2)
        ('cause', 'D) Cause', 'Most common cause of leukemia', ['Translocation of chromosome'], ''),
        ('cause', 'D) Cause', 'Most common cause of Mental retardation', ['Down syndrome'], ''),
    ]
    mc_list = []
    for i, (cat, cat_lbl, q_txt, ans_list, note) in enumerate(most_common_cards, 1):
        mc_list.append({
            'num': i,
            'uid': f'mc_{i}',
            'cat': cat,
            'catLabel': cat_lbl,
            'q': q_txt,
            'ans': ans_list,
            'note': note,
        })
    assert len(mc_list) == 47
    stats['mostCommon'] = len(mc_list)
    return items, matching_cards, true_list, mc_list, stats


def render_html(items, matching_cards, true_list, mc_list, stats):
    data_json = json.dumps({'items': items, 'matching': matching_cards, 'trueList': true_list, 'mcList': mc_list, 'stats': stats}, ensure_ascii=False)
    # Escape closing script tag safely
    data_json = data_json.replace('</script>', '<\\/script>')

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="robots" content="noindex,nofollow,noarchive" />
  <title>الخلاصة — Pathology II ({stats['total']} سؤال)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;800&family=Inter:wght@500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #171613;
      --surface: #22201c;
      --surface-2: #2a2722;
      --border: #3b372f;
      --border-soft: rgba(232, 210, 181, 0.12);
      --text: #f3e9db;
      --muted: #b1a695;
      --cream: #efe1cd;
      --burgundy: #8a2a1f;
      --burgundy-soft: rgba(138, 42, 31, 0.24);
      --green: #c2d09f;
      --green-bg: rgba(194, 208, 159, 0.14);
      --green-border: rgba(194, 208, 159, 0.42);
      --amber: #eab86c;
      --amber-bg: rgba(234, 184, 108, 0.14);
      --red-bg: rgba(217, 83, 79, 0.16);
      --red: #f28b82;
      --blue: #8ec5fc;
      --blue-bg: rgba(142, 197, 252, 0.14);
      --radius: 14px;
    }}
    * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
    html, body {{ margin: 0; padding: 0; background: var(--bg); color: var(--text); font-family: 'Cairo', system-ui, sans-serif; line-height: 1.5; }}
    body {{ padding-bottom: 56px; overflow-x: hidden; }}

    /* Compact Sticky Header */
    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: rgba(23, 22, 19, 0.94);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 8px 12px 10px;
    }}
    .topbar-inner {{ max-width: 1180px; margin: 0 auto; }}
    .title-row {{
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: nowrap;
    }}
    .brand {{
      display: flex; align-items: center; gap: 8px; min-width: 0;
    }}
    .brand-dot {{
      width: 10px; height: 10px; border-radius: 99px; background: var(--burgundy); flex-shrink: 0;
      box-shadow: 0 0 0 3px var(--burgundy-soft);
    }}
    .brand h1 {{
      margin: 0; font-size: 14.5px; font-weight: 800; color: var(--cream); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }}
    .counter-pill {{
      font-size: 11.5px; font-weight: 700; padding: 3px 9px; border-radius: 99px;
      background: var(--green-bg); border: 1px solid var(--green-border); color: var(--green); flex-shrink: 0; white-space: nowrap;
    }}
    .prog-track {{
      height: 4px; background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden; margin: 7px 0 8px;
    }}
    .prog-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--burgundy), var(--green)); transition: width .25s ease; }}

    .controls-row {{
      display: flex; gap: 6px; align-items: center; flex-wrap: wrap;
    }}
    .mode-switch {{
      display: grid; grid-template-columns: 1fr 1fr; background: var(--surface); border: 1px solid var(--border);
      border-radius: 10px; padding: 2px; gap: 2px; flex: 1 1 215px;
    }}
    .mode-btn {{
      border: 0; background: transparent; color: var(--muted); font-family: inherit; font-weight: 700; font-size: 12px;
      padding: 6px 8px; border-radius: 8px; cursor: pointer; white-space: nowrap;
    }}
    .mode-btn.is-active {{ background: var(--cream); color: #191815; }}

    .search-box {{
      flex: 1 1 150px; min-width: 130px; position: relative;
    }}
    .search-box input {{
      width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
      color: var(--text); font-family: inherit; font-size: 12.5px; padding: 6px 10px; outline: none;
    }}
    .search-box input:focus {{ border-color: var(--cream); }}

    .menu-btn {{
      border: 1px solid var(--border); background: var(--surface); color: var(--cream);
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 10px;
      cursor: pointer; display: inline-flex; align-items: center; gap: 5px; flex-shrink: 0; white-space: nowrap;
    }}
    @media (min-width: 960px) {{ .menu-btn {{ display: none; }} }}

    /* Responsive App Shell: Right Sidebar on Desktop + Slide Drawer on Mobile */
    .shell {{
      max-width: 1180px; margin: 14px auto 0; padding: 0 12px;
      display: grid; grid-template-columns: minmax(0, 1fr); gap: 14px; align-items: start;
    }}
    @media (min-width: 960px) {{
      .shell {{ grid-template-columns: 268px minmax(0, 1fr); gap: 18px; padding: 0 16px; }}
    }}

    .drawer-scrim {{
      display: none; position: fixed; inset: 0; z-index: 60;
      background: rgba(10, 9, 8, 0.72); backdrop-filter: blur(4px);
    }}
    .drawer-scrim.is-open {{ display: block; }}

    .sidebar {{
      position: fixed; top: 0; right: 0; bottom: 0; z-index: 70; width: min(300px, 86vw);
      background: #1d1b18; border-left: 1px solid var(--border); padding: 14px 12px 24px;
      overflow-y: auto; transform: translateX(100%); transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1);
      display: flex; flex-direction: column; gap: 12px;
    }}
    .sidebar.is-open {{ transform: translateX(0); }}
    .sb-close-row {{
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      padding-bottom: 10px; border-bottom: 1px solid var(--border-soft);
    }}
    .sb-title {{ font-size: 13.5px; font-weight: 800; color: var(--cream); }}
    .sb-close-btn {{
      border: 1px solid var(--border); background: var(--surface); color: var(--muted);
      width: 30px; height: 30px; border-radius: 8px; cursor: pointer; font-size: 15px; display: grid; place-items: center;
    }}
    @media (min-width: 960px) {{
      .sidebar {{
        position: sticky; top: 104px; bottom: auto; right: auto; width: auto; z-index: 10;
        transform: none !important; border: 1px solid var(--border); border-radius: var(--radius);
        background: var(--surface); max-height: calc(100vh - 120px); padding: 12px;
      }}
      .sb-close-row {{ padding-bottom: 8px; }}
      .sb-close-btn {{ display: none; }}
      .drawer-scrim {{ display: none !important; }}
    }}

    .sb-group {{ display: flex; flex-direction: column; gap: 6px; }}
    .sb-kicker {{
      font-size: 11px; font-weight: 800; color: var(--muted); padding: 0 4px; letter-spacing: 0.2px;
    }}
    .sb-divider {{ height: 1px; background: var(--border-soft); margin: 2px 0; }}
    .sb-item {{
      width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 8px;
      border: 1px solid var(--border-soft); background: rgba(255,255,255,0.025); color: var(--text);
      font-family: inherit; font-size: 12.5px; font-weight: 700; padding: 8px 10px;
      border-radius: 10px; cursor: pointer; text-align: right; transition: background .15s ease, border-color .15s ease;
    }}
    .sb-item:hover {{ background: rgba(232,210,181,0.07); border-color: var(--border); }}
    .sb-item.is-active {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .sb-item.is-active .sb-count {{ background: rgba(0,0,0,0.28); color: #fff; border-color: transparent; }}
    .sb-item-true {{ border-color: var(--green-border); background: var(--green-bg); color: var(--green); }}
    .sb-item-true.is-active {{ background: #4a5d32; border-color: var(--green); color: #fff; }}
    .sb-item-mc {{ border-color: rgba(234,184,108,0.45); background: var(--amber-bg); color: var(--amber); }}
    .sb-item-mc.is-active {{ background: #8a5a19; border-color: var(--amber); color: #fff; }}
    .sb-count {{
      font-family: 'Inter', system-ui, sans-serif; font-size: 11px; font-weight: 700;
      padding: 2px 7px; border-radius: 99px; background: rgba(255,255,255,0.07);
      border: 1px solid var(--border-soft); color: var(--muted); flex-shrink: 0;
    }}
    .main-col {{ min-width: 0; }}
    .container {{ margin: 0; padding: 0; max-width: none; }}
    .intro-card {{
      background: linear-gradient(135deg, rgba(138,42,31,0.22), rgba(34,32,28,0.96));
      border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 14px; margin-bottom: 12px;
    }}
    .intro-title {{ font-size: 14px; font-weight: 800; color: var(--cream); margin-bottom: 4px; }}
    .intro-sub {{ font-size: 12px; color: var(--muted); margin: 0 0 8px; }}
    .stat-grid {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(110px, 1fr)); gap: 6px;
    }}
    .stat-box {{
      background: rgba(23,22,19,0.55); border: 1px solid var(--border-soft); border-radius: 10px; padding: 6px 8px; text-align: center;
    }}
    .stat-num {{ font-size: 16px; font-weight: 800; color: var(--cream); line-height: 1.2; }}
    .stat-lbl {{ font-size: 10.5px; color: var(--muted); }}

    /* Question Card */
    .q-list {{ display: flex; flex-direction: column; gap: 10px; }}
    .q-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px;
      transition: border-color .15s ease, opacity .15s ease;
    }}
    .q-card.is-saved {{ border-color: var(--green-border); background: linear-gradient(180deg, rgba(194,208,159,0.06), var(--surface)); }}
    .q-head {{
      display: flex; align-items: center; justify-content: space-between; gap: 6px; flex-wrap: wrap; margin-bottom: 8px;
    }}
    .badges {{ display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
    .num-pill {{
      font-family: 'Inter', system-ui, sans-serif; font-weight: 700; font-size: 11.5px;
      background: var(--cream); color: #191815; padding: 2px 8px; border-radius: 99px;
    }}
    .pill {{
      font-size: 10.5px; font-weight: 700; padding: 2px 8px; border-radius: 99px; border: 1px solid transparent;
    }}
    .pill-hot {{ background: var(--burgundy-soft); border-color: rgba(217,83,79,0.45); color: #ffcac2; }}
    .pill-amber {{ background: var(--amber-bg); border-color: rgba(234,184,108,0.4); color: var(--amber); }}
    .pill-new {{ background: var(--blue-bg); border-color: rgba(142,197,252,0.4); color: var(--blue); }}
    .pill-muted {{ background: rgba(255,255,255,0.06); border-color: var(--border-soft); color: var(--muted); }}
    .pill-match {{ background: rgba(234,184,108,0.18); border-color: rgba(234,184,108,0.5); color: var(--amber); }}

    .save-btn {{
      border: 1px solid var(--border); background: rgba(255,255,255,0.04); color: var(--muted);
      font-family: inherit; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 99px; cursor: pointer;
    }}
    .save-btn.is-saved {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); }}

    .q-text {{
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      font-size: 14px; font-weight: 600; color: var(--cream); line-height: 1.45; margin-bottom: 8px;
    }}

    /* Cram (instant answer) mode */
    .cram-ans {{
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      display: flex; align-items: center; gap: 8px;
      background: var(--green-bg); border: 1px solid var(--green-border); color: var(--green);
      border-radius: 10px; padding: 8px 11px; font-size: 13.5px; font-weight: 700;
    }}
    .cram-ans .tick {{ font-size: 15px; flex-shrink: 0; }}
    .show-opts-btn {{
      margin-top: 6px; border: 0; background: none; color: var(--muted); font-family: inherit; font-size: 11px;
      cursor: pointer; padding: 2px 0; text-decoration: underline;
    }}
    .mini-opts {{
      margin-top: 5px; display: flex; flex-wrap: wrap; gap: 5px; direction: ltr;
    }}
    .mini-opt {{
      font-family: 'Inter', system-ui, sans-serif; font-size: 11.5px; padding: 3px 8px; border-radius: 8px;
      border: 1px solid var(--border-soft); color: var(--muted); background: rgba(255,255,255,0.03);
    }}
    .mini-opt.is-right {{ color: var(--green); border-color: var(--green-border); background: var(--green-bg); font-weight: 600; }}

    /* Quiz mode options */
    .quiz-opts {{ display: grid; grid-template-columns: 1fr; gap: 6px; direction: ltr; }}
    @media (min-width: 640px) {{ .quiz-opts {{ grid-template-columns: 1fr 1fr; }} }}
    .quiz-opt {{
      display: flex; align-items: center; gap: 8px; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      background: var(--surface-2); border: 1px solid var(--border); color: var(--text);
      padding: 8px 10px; border-radius: 10px; font-size: 13px; cursor: pointer;
    }}
    .quiz-opt .ltr {{
      width: 22px; height: 22px; border-radius: 6px; display: grid; place-items: center;
      font-weight: 700; font-size: 11px; background: rgba(255,255,255,0.08); flex-shrink: 0;
    }}
    .quiz-opt.is-correct {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); font-weight: 700; }}
    .quiz-opt.is-wrong {{ background: var(--red-bg); border-color: rgba(242,139,130,0.55); color: var(--red); }}

    .hook {{
      margin-top: 7px; font-size: 12px; color: #ddd2c0; background: rgba(255,255,255,0.04);
      border-right: 3px solid var(--burgundy); border-radius: 6px; padding: 5px 9px;
    }}
    .hook b {{ color: var(--cream); }}

    /* Matching card */
    .match-pairs {{ display: flex; flex-direction: column; gap: 6px; margin-top: 6px; }}
    .match-row {{
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
      background: var(--surface-2); border: 1px solid var(--border-soft); border-radius: 10px; padding: 7px 10px; direction: ltr;
    }}
    .match-left {{ display: flex; align-items: center; gap: 8px; font-family: 'Inter', system-ui, sans-serif; font-size: 13px; font-weight: 600; color: var(--cream); }}
    .match-right {{
      font-family: 'Inter', system-ui, sans-serif; font-size: 12.5px; font-weight: 700;
      color: var(--green); background: var(--green-bg); border: 1px solid var(--green-border);
      padding: 3px 9px; border-radius: 8px;
    }}
    .match-right.is-hidden {{ color: var(--muted); background: rgba(255,255,255,0.05); border-color: var(--border); cursor: pointer; }}
    .footer-actions {{
      margin-top: 16px; display: flex; justify-content: center; gap: 10px; flex-wrap: wrap;
    }}
    .btn-ghost {{
      border: 1px solid var(--border); background: var(--surface); color: var(--muted); font-family: inherit;
      font-size: 12px; font-weight: 700; padding: 7px 14px; border-radius: 10px; cursor: pointer;
    }}
    .empty {{ text-align: center; color: var(--muted); padding: 36px 12px; font-size: 13.5px; }}
    .true-teaser {{
      display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
      margin-top: 10px; width: 100%; border: 1px solid var(--green-border); background: var(--green-bg);
      color: var(--green); border-radius: 10px; padding: 8px 11px; font-family: inherit;
      font-size: 12px; font-weight: 700; cursor: pointer; text-align: right;
    }}
    .true-rule-box {{
      background: linear-gradient(135deg, rgba(194,208,159,0.16), rgba(34,32,28,0.96));
      border: 1px solid var(--green-border); border-radius: var(--radius); padding: 12px 14px; margin-bottom: 10px;
    }}
    .true-rule-title {{ font-size: 14px; font-weight: 800; color: var(--green); margin-bottom: 4px; }}
    .true-rule-sub {{ font-size: 12px; color: #e2d9cb; margin: 0; line-height: 1.55; }}
    .true-pill {{
      font-family: 'Inter', system-ui, sans-serif; font-weight: 800; font-size: 11px;
      background: var(--green); color: #191815; padding: 2px 9px; border-radius: 99px;
    }}
    .chip-true {{ border-color: var(--green-border); color: var(--green); background: var(--green-bg); }}
    .chip-true.is-active {{ background: #4a5d32; border-color: var(--green); color: #fff; }}
    .chip-mc {{ border-color: rgba(234,184,108,0.48); color: var(--amber); background: var(--amber-bg); }}
    .chip-mc.is-active {{ background: #8a5a19; border-color: var(--amber); color: #fff; }}
    .quiz-bar {{
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
      background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
      padding: 8px 12px; margin-bottom: 10px;
    }}
    .quiz-score {{ font-size: 12.5px; font-weight: 700; color: var(--cream); }}
    .quiz-reset-btn {{
      border: 1px solid rgba(217,83,79,0.5); background: var(--burgundy-soft); color: #ffd4cc;
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 99px; cursor: pointer;
    }}
    .mc-teaser {{
      display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
      margin-top: 7px; width: 100%; border: 1px solid rgba(234,184,108,0.45); background: var(--amber-bg);
      color: var(--amber); border-radius: 10px; padding: 8px 11px; font-family: inherit;
      font-size: 12px; font-weight: 700; cursor: pointer; text-align: right;
    }}
    /* 3D Flip Flashcards (Most Common) */
    .mc-toolbar {{
      display: flex; flex-direction: column; gap: 8px;
      background: linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));
      border: 1px solid rgba(234,184,108,0.38); border-radius: var(--radius); padding: 12px; margin-bottom: 10px;
    }}
    .mc-head-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .mc-title {{ font-size: 14px; font-weight: 800; color: var(--amber); }}
    .mc-subpills {{ display: flex; gap: 6px; overflow-x: auto; scrollbar-width: none; padding-bottom: 2px; }}
    .mc-subpills::-webkit-scrollbar {{ display: none; }}
    .mc-sub {{
      flex-shrink: 0; border: 1px solid var(--border); background: rgba(23,22,19,0.55); color: var(--muted);
      font-family: inherit; font-size: 11px; font-weight: 700; padding: 4px 9px; border-radius: 99px; cursor: pointer;
    }}
    .mc-sub.is-active {{ background: var(--amber); border-color: var(--amber); color: #191815; }}
    .mc-view-btns {{ display: flex; gap: 6px; flex-wrap: wrap; }}
    .mc-deck-wrap {{ display: flex; flex-direction: column; align-items: center; gap: 10px; }}
    .mc-scene {{
      width: 100%; max-width: 640px; min-height: 225px; perspective: 1100px; cursor: pointer;
    }}
    .mc-card-3d {{
      position: relative; width: 100%; min-height: 225px; transform-style: preserve-3d;
      transition: transform 0.52s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .mc-card-3d.is-flipped {{ transform: rotateY(180deg); }}
    .mc-face {{
      position: absolute; inset: 0; width: 100%; min-height: 225px;
      backface-visibility: hidden; -webkit-backface-visibility: hidden;
      border-radius: 18px; padding: 16px 18px;
      display: flex; flex-direction: column; justify-content: space-between;
      border: 1px solid var(--border);
    }}
    .mc-front {{
      background: linear-gradient(160deg, #2a2620, #1f1d19);
      box-shadow: 0 12px 30px rgba(0,0,0,0.35);
    }}
    .mc-back {{
      background: linear-gradient(160deg, #25301f, #1d2419);
      border-color: var(--green-border);
      transform: rotateY(180deg);
      box-shadow: 0 12px 30px rgba(0,0,0,0.35);
    }}
    .mc-face-top {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .mc-face-q {{
      direction: ltr; text-align: center; font-family: 'Inter', system-ui, sans-serif;
      font-size: 18px; font-weight: 700; color: var(--cream); line-height: 1.4;
      margin: 14px 0; flex: 1; display: flex; align-items: center; justify-content: center;
    }}
    .mc-face-a {{
      direction: ltr; text-align: center; font-family: 'Inter', system-ui, sans-serif;
      font-size: 17.5px; font-weight: 700; color: var(--green); line-height: 1.45;
      margin: 10px 0; flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px;
    }}
    .mc-ans-bullet {{
      background: rgba(194,208,159,0.12); border: 1px solid var(--green-border); border-radius: 10px;
      padding: 6px 12px; width: fit-content; max-width: 100%;
    }}
    .mc-note {{
      font-size: 11.5px; color: var(--amber); text-align: center; margin-top: 2px; direction: rtl;
    }}
    .mc-hint {{
      text-align: center; font-size: 11.5px; color: var(--muted); font-weight: 700;
    }}
    .mc-nav-row {{
      display: flex; align-items: center; justify-content: center; gap: 8px; flex-wrap: wrap; width: 100%; max-width: 640px;
    }}
    .mc-btn {{
      border: 1px solid var(--border); background: var(--surface); color: var(--cream);
      font-family: inherit; font-size: 12.5px; font-weight: 700; padding: 8px 14px; border-radius: 10px; cursor: pointer;
    }}
    .mc-btn-primary {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .mc-btn-green {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); }}
    .mc-grid {{
      display: grid; grid-template-columns: 1fr; gap: 10px;
    }}
    @media (min-width: 680px) {{ .mc-grid {{ grid-template-columns: 1fr 1fr; }} }}
    .mc-grid .mc-scene, .mc-grid .mc-card-3d, .mc-grid .mc-face {{ min-height: 158px; }}
    .mc-grid .mc-face {{ padding: 12px 13px; border-radius: 14px; }}
    .mc-grid .mc-face-q {{ font-size: 14px; margin: 8px 0; }}
    .mc-grid .mc-face-a {{ font-size: 13.5px; margin: 6px 0; }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>خلاصة الباثو — {stats['total']} سؤال بالأهمية</h1>
        </div>
        <span class="counter-pill" id="savedCounter">حفظت 0 / {stats['total']}</span>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
      <div class="controls-row">
        <div class="mode-switch" role="tablist">
          <button class="mode-btn is-active" id="modeCram" type="button">👀 وضع البصمجة</button>
          <button class="mode-btn" id="modeQuiz" type="button">🧪 اختبر نفسك</button>
        </div>
        <div class="search-box">
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم سؤال..." autocomplete="off" />
        </div>
      </div>
    </div>
  </header>

  <div class="drawer-scrim" id="drawerScrim"></div>

  <div class="shell">
    <aside class="sidebar" id="filtersStrip" aria-label="الأقسام والفلاتر">
      <div class="sb-close-row">
        <span class="sb-title">الأقسام والفلاتر</span>
        <button class="sb-close-btn" id="closeDrawer" type="button" aria-label="إغلاق القائمة">✕</button>
      </div>

      <div class="sb-group">
        <div class="sb-kicker">فلاتر الأسئلة ({stats['total']})</div>
        <button class="sb-item is-active" data-filter="all" type="button"><span>الكل</span><span class="sb-count">{stats['total']}</span></button>
        <button class="sb-item" data-filter="must" type="button"><span>🔥 الأعلى توقعاً</span><span class="sb-count">{stats['must']}</span></button>
        <button class="sb-item" data-filter="rotate" type="button"><span>🎯 تناوب متكرر</span><span class="sb-count">{stats['rotate']}</span></button>
        <button class="sb-item" data-filter="pt11new" type="button"><span>🆕 جديد PT11</span><span class="sb-count">{stats['pt11new']}</span></button>
        <button class="sb-item" data-filter="mcq" type="button"><span>MCQ</span><span class="sb-count">{stats['mcq']}</span></button>
        <button class="sb-item" data-filter="tf" type="button"><span>True / False</span><span class="sb-count">{stats['tf']}</span></button>
        <button class="sb-item" data-filter="matching" type="button"><span>🔗 توصيل</span><span class="sb-count">{stats['matchPairs']}</span></button>
        <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">كبسولات الحفظ السريع</div>
        <button class="sb-item sb-item-true" data-filter="true28" type="button"><span>✓ احفظ دول True بس</span><span class="sb-count">{stats['trueRule']}</span></button>
        <button class="sb-item sb-item-mc" data-filter="mostcommon" type="button"><span>🃏 كاردات Most Common</span><span class="sb-count">{stats['mostCommon']}</span></button>
      </div>
    </aside>

    <main class="main-col">
    <section class="intro-card">
      <div class="intro-title">الورقة الواحدة: PT11 + أعلى أسئلة التكرار والتناوب (من غير شباتر ولا تكرار)</div>
      <p class="intro-sub">مترتّبة من الأعلى توقعاً للامتحان للأقل، كل سؤال برقم مستقل من 1 لـ {stats['total']} — افتح وضع البصمجة واحفظ السؤال بالاجابة والزتونة، وبعدها قلّب على «اختبر نفسك».</p>
      <div class="stat-grid">
        <div class="stat-box"><div class="stat-num">{stats['total']}</div><div class="stat-lbl">إجمالي (أقل من 200)</div></div>
        <div class="stat-box"><div class="stat-num">{stats['mcq']}</div><div class="stat-lbl">MCQ</div></div>
        <div class="stat-box"><div class="stat-num">{stats['tf']}</div><div class="stat-lbl">True / False</div></div>
        <div class="stat-box"><div class="stat-num">{stats['matchBlocks']} ({stats['matchPairs']})</div><div class="stat-lbl">سؤالين توصيل</div></div>
      </div>
      <button class="true-teaser" id="openTrueRule" type="button">
        <span>✓ قاعدة الصح والغلط: احفظ {stats['trueRule']} جملة TRUE بس وأي حاجة غيرهم اختارها FALSE</span>
        <span>افتحهم ←</span>
      </button>
      <button class="mc-teaser" id="openMostCommon" type="button">
        <span>🃏 كاردات Most Common ({stats['mostCommon']} كارت): اضغط على الكارت يلف ويجيبلك الإجابة</span>
        <span>افتح الكاردات ←</span>
      </button>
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
      const STORE_KEY = 'fox_patho_secret_v1';
      let state = {{ saved: {{}}, quiz: {{}}, mode: 'cram', filter: 'all', q: '' }};
      try {{
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {{}};
        }}
      }} catch (e) {{}}

      const expandedOpts = {{}};
      const revealedMatch = {{}};
      const flippedMc = {{}};
      let mcCat = 'all';
      let mcView = 'deck';
      let mcIdx = 0;
      let mcOrder = DATA.mcList.map((_, i) => i);
      const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

      function persist() {{
        try {{ localStorage.setItem(STORE_KEY, JSON.stringify({{ saved: state.saved }})); }} catch (e) {{}}
      }}

      function esc(s) {{
        return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
      }}

      function updateProgress() {{
        let done = 0;
        for (const it of DATA.items) if (state.saved[it.uid]) done++;
        for (const mb of DATA.matching) for (const p of mb.pairs) if (state.saved['m_' + p.num]) done++;
        const total = DATA.stats.total;
        document.getElementById('savedCounter').textContent = `حفظت ${{done}} / ${{total}}`;
        document.getElementById('progFill').style.width = `${{Math.round((done / total) * 100)}}%`;
      }}

      function badgeClass(k) {{
        if (k === 'hot') return 'pill-hot';
        if (k === 'amber') return 'pill-amber';
        if (k === 'new') return 'pill-new';
        return 'pill-muted';
      }}

      function matchesFilter(it, isMatchBlock) {{
        const f = state.filter;
        const q = state.q.trim().toLowerCase();
        if (isMatchBlock) {{
          if (f !== 'all' && f !== 'matching' && f !== 'unsaved') return false;
          if (f === 'unsaved' && it.pairs.every(p => state.saved['m_' + p.num])) return false;
          if (!q) return true;
          const hay = (it.title + ' ' + it.pairs.map(p => p.num + ' ' + p.prompt + ' ' + p.answer + ' ' + p.hook).join(' ')).toLowerCase();
          return hay.includes(q);
        }}
        if (f === 'must' && it.tier_key !== 'must') return false;
        if (f === 'rotate' && it.tier_key !== 'rotate') return false;
        if (f === 'pt11new' && it.tier_key !== 'pt11new') return false;
        if (f === 'mcq' && it.kind !== 'mcq') return false;
        if (f === 'tf' && it.kind !== 'tf') return false;
        if (f === 'matching') return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        const hay = (`#${{it.num}} ${{it.num}} ${{it.text}} ${{it.options.join(' ')}} ${{it.hook}} ${{it.source_tag}}`).toLowerCase();
        return hay.includes(q);
      }}

      function render() {{
        const list = document.getElementById('qList');
        const out = [];

        if (state.filter === 'mostcommon') {{
          const q = state.q.trim().toLowerCase();
          const ordered = mcOrder.map(i => DATA.mcList[i]);
          const pool = ordered.filter(c => {{
            if (mcCat === 'unsaved' && state.saved[c.uid]) return false;
            else if (mcCat !== 'all' && mcCat !== 'unsaved' && c.cat !== mcCat) return false;
            if (q && !(`mc${{c.num}} ${{c.num}} ${{c.catLabel}} ${{c.q}} ${{c.ans.join(' ')}} ${{c.note}}`).toLowerCase().includes(q)) return false;
            return true;
          }});
          const mcSaved = DATA.mcList.filter(c => state.saved[c.uid]).length;
          if (mcIdx >= pool.length) mcIdx = 0;
          if (mcIdx < 0) mcIdx = Math.max(0, pool.length - 1);

          const headerHtml = `
            <div class="mc-toolbar">
              <div class="mc-head-row">
                <span class="mc-title">🃏 كاردات ALL "Most Common" (${{mcSaved}} / ${{DATA.mcList.length}} محفوظ)</span>
                <div class="mc-view-btns">
                  <button type="button" class="mc-sub${{mcView === 'deck' ? ' is-active' : ''}}" data-mcview="deck">🃏 كارت واحد</button>
                  <button type="button" class="mc-sub${{mcView === 'grid' ? ' is-active' : ''}}" data-mcview="grid">🗂️ عرض الكل</button>
                  <button type="button" class="mc-sub" data-mcshuffle="1">🔀 خلط</button>
                </div>
              </div>
              <div class="mc-subpills">
                <button type="button" class="mc-sub${{mcCat === 'all' ? ' is-active' : ''}}" data-mccat="all">الكل (47)</button>
                <button type="button" class="mc-sub${{mcCat === 'site' ? ' is-active' : ''}}" data-mccat="site">A) Site (18)</button>
                <button type="button" class="mc-sub${{mcCat === 'form' ? ' is-active' : ''}}" data-mccat="form">B) Form / Type (23)</button>
                <button type="button" class="mc-sub${{mcCat === 'route' ? ' is-active' : ''}}" data-mccat="route">C) Route (4)</button>
                <button type="button" class="mc-sub${{mcCat === 'cause' ? ' is-active' : ''}}" data-mccat="cause">D) Cause (2)</button>
                <button type="button" class="mc-sub${{mcCat === 'unsaved' ? ' is-active' : ''}}" data-mccat="unsaved">لسه ما اتحفظش</button>
              </div>
            </div>
          `;

          function renderFlipCard(c) {{
            const isFlip = !!flippedMc[c.uid];
            const isSaved = !!state.saved[c.uid];
            const ansHtml = c.ans.map(a => `<div class="mc-ans-bullet">${{esc(a)}}</div>`).join('');
            const noteHtml = c.note ? `<div class="mc-note">${{esc(c.note)}}</div>` : '';
            return `
              <div class="mc-scene" data-mcflip="${{c.uid}}" role="button" tabindex="0" aria-label="اقلب الكارت">
                <div class="mc-card-3d${{isFlip ? ' is-flipped' : ''}}">
                  <div class="mc-face mc-front">
                    <div class="mc-face-top">
                      <span class="num-pill">MC #${{c.num}}</span>
                      <span class="pill pill-match">${{esc(c.catLabel)}}</span>
                      <span class="pill ${{isSaved ? 'pill-new' : 'pill-muted'}}">${{isSaved ? '✓ محفوظ' : 'سؤال'}}</span>
                    </div>
                    <div class="mc-face-q">${{esc(c.q)}}</div>
                    <div class="mc-hint">اضغط على الكارت عشان يلف ويجيب الإجابة ↻</div>
                  </div>
                  <div class="mc-face mc-back">
                    <div class="mc-face-top">
                      <span class="num-pill">MC #${{c.num}}</span>
                      <span class="true-pill">الإجابة ✓</span>
                      <button type="button" class="save-btn${{isSaved ? ' is-saved' : ''}}" data-save="${{c.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
                    </div>
                    <div class="mc-face-a">${{ansHtml}}${{noteHtml}}</div>
                    <div class="mc-hint">اضغط تاني عشان ترجع للسؤال ↺</div>
                  </div>
                </div>
              </div>
            `;
          }}

          if (!pool.length) {{
            list.innerHTML = headerHtml + '<div class="empty">مفيش كاردات مطابقة.</div>';
            updateProgress();
            return;
          }}

          if (mcView === 'deck') {{
            const cur = pool[mcIdx];
            const isSaved = !!state.saved[cur.uid];
            list.innerHTML = headerHtml + `
              <div class="mc-deck-wrap">
                <div style="font-size:12px;color:var(--muted);font-weight:700;">كارت ${{mcIdx + 1}} من ${{pool.length}}</div>
                ${{renderFlipCard(cur)}}
                <div class="mc-nav-row">
                  <button type="button" class="mc-btn" data-mcnav="-1">→ السابق</button>
                  <button type="button" class="mc-btn mc-btn-primary" data-mcflip="${{cur.uid}}">↻ اقلب الكارت</button>
                  <button type="button" class="mc-btn mc-btn-green" data-save="${{cur.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
                  <button type="button" class="mc-btn" data-mcnav="1">التالي ←</button>
                </div>
              </div>
            `;
          }} else {{
            list.innerHTML = headerHtml + `<div class="mc-grid">${{pool.map(renderFlipCard).join('')}}</div>`;
          }}
          updateProgress();
          return;
        }}

        if (state.filter === 'true28') {{
          const q = state.q.trim().toLowerCase();
          out.push(`
            <div class="true-rule-box">
              <div class="true-rule-title">✓ قاعدة الصح والغلط: احفظ الـ ${{DATA.trueList.length}} جملة دول TRUE فقط</div>
              <p class="true-rule-sub">
                دول أعلى <b>${{DATA.trueList.length}}</b> جملة <b>TRUE</b> متكررة في امتحانات القسم. احفظهم، ولو قابلت في الامتحان جملة T/F غيرهم (خاصة لو فيها عكس كلمة أو تعميم زي <i>always / only / never / does not affect</i>) اختار <b>FALSE</b>!
                <br/><span style="color:#eab86c;">⚠️ تنبيه سريع:</span> لو جات جملة جديدة تماماً بتقول تعريف كتابي بديهي ومباشر (خصوصاً في <b>Ch 2 الوراثة والتكيف</b> أو <b>Ch 5 Neoplasia</b>) اقرأ معناها قبل ما تختار False.
              </p>
            </div>
          `);
          let shown = 0;
          for (const t of DATA.trueList) {{
            if (q && !(`t${{t.num}} ${{t.num}} ${{t.text}} ${{t.flip_warn}} ${{t.sources}}`).toLowerCase().includes(q)) continue;
            shown++;
            const isSaved = !!state.saved[t.uid];
            out.push(`
              <article class="q-card${{isSaved ? ' is-saved' : ''}}">
                <div class="q-head">
                  <div class="badges">
                    <span class="num-pill">T${{t.num}}</span>
                    <span class="true-pill">TRUE ✓</span>
                    <span class="pill pill-muted">تكرر ${{t.freq}}x</span>
                    <span class="pill pill-muted">${{esc(t.sources)}}</span>
                  </div>
                  <button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{t.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
                </div>
                <div class="q-text">${{esc(t.text)}}</div>
                <div class="hook" style="border-right-color:var(--green);"><b>⚠️ لو اتقلبت تبقى False:</b> ${{esc(t.flip_warn)}}</div>
              </article>
            `);
          }}
          if (!shown) out.push('<div class="empty">مفيش جمل مطابقة للبحث.</div>');
          list.innerHTML = out.join('');
          updateProgress();
          return;
        }}

        if (state.mode === 'quiz') {{
          let qAnswered = 0;
          let qRight = 0;
          for (const it of DATA.items) {{
            const pk = state.quiz[it.uid];
            if (pk !== undefined) {{
              qAnswered++;
              if (pk === it.correctIndex) qRight++;
            }}
          }}
          out.push(`
            <div class="quiz-bar">
              <span class="quiz-score">🧪 نتيجتك الحالية: ${{qRight}} صح من ${{qAnswered}} مجاوب (إجمالي ${{DATA.items.length}})</span>
              <button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button>
            </div>
          `);
        }}

        for (const it of DATA.items) {{
          if (!matchesFilter(it, false)) continue;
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
            bodyHtml = `<div class="cram-ans"><span class="tick">✓</span><span>${{esc(rightText)}}</span></div>${{toggleBtn}}${{optsHtml}}`;
            if (it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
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
            if (answered && it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
          }}

          out.push(`
            <article class="q-card${{isSaved ? ' is-saved' : ''}}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill">#${{it.num}}</span>
                  <span class="pill ${{badgeClass(it.badge_kind)}}">${{esc(it.prob_label)}}</span>
                  <span class="pill pill-muted">${{kindLabel}}</span>
                </div>
                <button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{it.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
              </div>
              <div class="q-text">${{esc(it.text)}}</div>
              ${{bodyHtml}}
            </article>
          `);
        }}

        for (const mb of DATA.matching) {{
          if (!matchesFilter(mb, true)) continue;
          const allSaved = mb.pairs.every(p => state.saved['m_' + p.num]);
          const rowsHtml = mb.pairs.map(p => {{
            const rev = state.mode === 'cram' || !!revealedMatch[p.num];
            const psaved = !!state.saved['m_' + p.num];
            return `
              <div class="match-row">
                <div class="match-left">
                  <span class="num-pill">#${{p.num}}</span>
                  <span>${{esc(p.prompt)}}</span>
                </div>
                <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                  ${{rev
                    ? `<span class="match-right">→ ${{esc(p.answer)}}</span>`
                    : `<button type="button" class="match-right is-hidden" data-mrev="${{p.num}}">إظهار الإجابة</button>`}}
                  <button type="button" class="save-btn${{psaved ? ' is-saved' : ''}}" data-save="m_${{p.num}}">${{psaved ? '✓' : 'حفظ'}}</button>
                </div>
              </div>
            `;
          }}).join('');
          out.push(`
            <article class="q-card${{allSaved ? ' is-saved' : ''}}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill">#${{mb.startNum}}–#${{mb.endNum}}</span>
                  <span class="pill pill-match">${{esc(mb.prob_label)}}</span>
                  <span class="pill pill-muted">${{esc(mb.source_tag)}}</span>
                </div>
              </div>
              <div class="q-text" style="direction:rtl;text-align:right;font-family:'Cairo',sans-serif;">${{esc(mb.title)}}</div>
              <div class="match-pairs">${{rowsHtml}}</div>
            </article>
          `);
        }}

        list.innerHTML = out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
        updateProgress();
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
      document.getElementById('searchInput').addEventListener('input', (e) => {{
        state.q = e.target.value;
        render();
      }});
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
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {{
        const btn = e.target.closest('.sb-item');
        if (!btn) return;
        selectFilter(btn.dataset.filter);
      }});
      document.getElementById('qList').addEventListener('click', (e) => {{
        const save = e.target.closest('[data-save]');
        if (save) {{
          const id = save.dataset.save;
          if (state.saved[id]) delete state.saved[id];
          else state.saved[id] = 1;
          persist();
          render();
          return;
        }}
        const exp = e.target.closest('[data-exp]');
        if (exp) {{
          const id = exp.dataset.exp;
          expandedOpts[id] = !expandedOpts[id];
          render();
          return;
        }}
        const pick = e.target.closest('[data-pick]');
        if (pick) {{
          const parts = pick.dataset.pick.split(':');
          state.quiz[parts[0]] = Number(parts[1]);
          render();
          return;
        }}
        const mrev = e.target.closest('[data-mrev]');
        if (mrev) {{
          revealedMatch[mrev.dataset.mrev] = true;
          render();
          return;
        }}
        const qreset = e.target.closest('[data-quizreset]');
        if (qreset) {{
          state.quiz = {{}};
          Object.keys(revealedMatch).forEach(k => delete revealedMatch[k]);
          render();
          window.scrollTo({{ top: 0, behavior: 'smooth' }});
          return;
        }}
        const mcview = e.target.closest('[data-mcview]');
        if (mcview) {{
          mcView = mcview.dataset.mcview;
          render();
          return;
        }}
        const mccat = e.target.closest('[data-mccat]');
        if (mccat) {{
          mcCat = mccat.dataset.mccat;
          mcIdx = 0;
          render();
          return;
        }}
        const mcshuf = e.target.closest('[data-mcshuffle]');
        if (mcshuf) {{
          for (let i = mcOrder.length - 1; i > 0; i--) {{
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = mcOrder[i]; mcOrder[i] = mcOrder[j]; mcOrder[j] = tmp;
          }}
          mcIdx = 0;
          render();
          return;
        }}
        const mcnav = e.target.closest('[data-mcnav]');
        if (mcnav) {{
          const delta = Number(mcnav.dataset.mcnav);
          const q = state.q.trim().toLowerCase();
          const poolLen = DATA.mcList.filter(c => {{
            if (mcCat === 'unsaved' && state.saved[c.uid]) return false;
            else if (mcCat !== 'all' && mcCat !== 'unsaved' && c.cat !== mcCat) return false;
            if (q && !(`mc${{c.num}} ${{c.num}} ${{c.catLabel}} ${{c.q}} ${{c.ans.join(' ')}} ${{c.note}}`).toLowerCase().includes(q)) return false;
            return true;
          }}).length || 1;
          mcIdx = (mcIdx + delta + poolLen) % poolLen;
          render();
          return;
        }}
        const mcflip = e.target.closest('[data-mcflip]');
        if (mcflip) {{
          const id = mcflip.dataset.mcflip;
          flippedMc[id] = !flippedMc[id];
          const cardEl = document.querySelector(`.mc-scene[data-mcflip="${{id}}"] .mc-card-3d`);
          if (cardEl) cardEl.classList.toggle('is-flipped', !!flippedMc[id]);
          else render();
          return;
        }}
      }});
      document.getElementById('resetSaved').addEventListener('click', () => {{
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {{}};
        state.quiz = {{}};
        persist();
        render();
      }});
      document.getElementById('openTrueRule').addEventListener('click', () => selectFilter('true28'));
      document.getElementById('openMostCommon').addEventListener('click', () => selectFilter('mostcommon'));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));

      render();
    }})();
  </script>
</body>
</html>
"""


def main():
    items, matching_cards, true_list, mc_list, stats = build_items()
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    html_out = render_html(items, matching_cards, true_list, mc_list, stats)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_out)

    print(f'[OK] Generated {OUT_HTML} ({len(html_out)//1024} KB)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    print('First 5:', [(i['num'], i['uid'], i['prob_label']) for i in items[:5]])
    print('Matching:', [(m['startNum'], m['endNum'], m['uid']) for m in matching_cards])


if __name__ == '__main__':
    main()
