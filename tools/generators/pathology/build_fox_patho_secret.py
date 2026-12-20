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
    return items, matching_cards, true_list, stats


def render_html(items, matching_cards, true_list, stats):
    data_json = json.dumps({'items': items, 'matching': matching_cards, 'trueList': true_list, 'stats': stats}, ensure_ascii=False)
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
    .topbar-inner {{ max-width: 920px; margin: 0 auto; }}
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

    .filters-strip {{
      display: flex; gap: 6px; overflow-x: auto; padding-top: 8px; scrollbar-width: none; -ms-overflow-style: none;
    }}
    .filters-strip::-webkit-scrollbar {{ display: none; }}
    .chip {{
      flex-shrink: 0; border: 1px solid var(--border); background: var(--surface); color: var(--muted);
      font-family: inherit; font-size: 11.5px; font-weight: 700; padding: 4px 10px; border-radius: 99px; cursor: pointer;
      white-space: nowrap;
    }}
    .chip.is-active {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}

    /* Summary Intro Strip (scrollable, never sticky) */
    .container {{ max-width: 920px; margin: 12px auto 0; padding: 0 12px; }}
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
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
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
      <div class="filters-strip" id="filtersStrip">
        <button class="chip is-active" data-filter="all" type="button">الكل ({stats['total']})</button>
        <button class="chip chip-true" data-filter="true28" type="button">✓ احفظ دول True بس ({stats['trueRule']})</button>
        <button class="chip" data-filter="must" type="button">🔥 الأعلى توقعاً ({stats['must']})</button>
        <button class="chip" data-filter="rotate" type="button">🎯 تناوب متكرر ({stats['rotate']})</button>
        <button class="chip" data-filter="pt11new" type="button">🆕 جديد PT11 ({stats['pt11new']})</button>
        <button class="chip" data-filter="mcq" type="button">MCQ ({stats['mcq']})</button>
        <button class="chip" data-filter="tf" type="button">T / F ({stats['tf']})</button>
        <button class="chip" data-filter="matching" type="button">🔗 توصيل ({stats['matchPairs']})</button>
        <button class="chip" data-filter="unsaved" type="button">لسه ما اتحفظش</button>
      </div>
    </div>
  </header>

  <main class="container">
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
    </section>

    <div class="q-list" id="qList"></div>

    <div class="footer-actions">
      <button class="btn-ghost" id="resetSaved" type="button">تصفير علامات الحفظ</button>
      <button class="btn-ghost" id="scrollTop" type="button">↑ فوق</button>
    </div>
  </main>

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
      document.getElementById('filtersStrip').addEventListener('click', (e) => {{
        const btn = e.target.closest('.chip');
        if (!btn) return;
        document.querySelectorAll('.chip').forEach(c => c.classList.remove('is-active'));
        btn.classList.add('is-active');
        state.filter = btn.dataset.filter;
        render();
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
        }}
      }});
      document.getElementById('resetSaved').addEventListener('click', () => {{
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {{}};
        state.quiz = {{}};
        persist();
        render();
      }});
      document.getElementById('openTrueRule').addEventListener('click', () => {{
        document.querySelectorAll('.chip').forEach(c => c.classList.remove('is-active'));
        const chip = document.querySelector('.chip[data-filter="true28"]');
        if (chip) chip.classList.add('is-active');
        state.filter = 'true28';
        render();
        document.getElementById('qList').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }});
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));

      render();
    }})();
  </script>
</body>
</html>
"""


def main():
    items, matching_cards, true_list, stats = build_items()
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    html_out = render_html(items, matching_cards, true_list, stats)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_out)

    print(f'[OK] Generated {OUT_HTML} ({len(html_out)//1024} KB)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    print('First 5:', [(i['num'], i['uid'], i['prob_label']) for i in items[:5]])
    print('Matching:', [(m['startNum'], m['endNum'], m['uid']) for m in matching_cards])


if __name__ == '__main__':
    main()
