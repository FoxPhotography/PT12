# -*- coding: utf-8 -*-
"""
Builds the PUBLIC Radiology & Imaging Final Exam Page (Wed Jan 13, 2027 — Electronic):
  Output: public/year-3/radiology/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/radiology/final

Parses verified answer-key banks directly from Telegram sandbox extracts:
  - NEUROIMAGING MCQS.pdf (Stroke, Intracranial Hemorrhage, Spine/Disc/Stenosis)
  - MUSCULOSKELETAL IMAGING MCQS.pdf (Fractures, Bone tumors, Arthritis)
  - CARDIAC IMAGING MCQs.pdf
  - PT12 Midterm (15 Qs from public/data/exams/year-3__radiology__midterm.json)
  - Key PT11 Recall items (Scoliosis, Spondylolisthesis, Lateral trachea anterior, Cavitation)
Plus NEUROIMAGING/CARDIAC/MSK revision summaries, PT10/PT11 errata, and 24 flashcards.
"""

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'tools', 'generators'))

from shared_exam_page import render_exam_page, upsert_search_index  # noqa: E402

SANDBOX_OUT = r'C:\Users\hemam\.gemini\antigravity\brain\cb75a0a8-94ef-4496-8c0e-1254cb3e927b\browser_sandbox\outputs'
MID_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__radiology__midterm.json')
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'radiology', 'final.html')


def collect_text(fns):
    chunks = []
    for fn in fns:
        d = json.load(open(os.path.join(SANDBOX_OUT, fn), encoding='utf-8'))['value']
        for pg in d.get('pages', []):
            chunks.append(pg.get('text', ''))
    return '\n'.join(chunks)


def parse_ans_bank(txt, prefix, source_lbl, tag_lbl, tag_cls, flt_key):
    q_blocks = re.split(r'(?=^\s*\d+[\.\)]\s+)', txt, flags=re.M)
    out = []
    seen = set()
    for blk in q_blocks:
        m_ans = re.search(r'Answer:\s*([^\n]+)', blk, flags=re.I)
        if not m_ans:
            continue
        ans_raw = m_ans.group(1).strip()
        before = blk[:m_ans.start()].strip()
        lines = [l.strip() for l in before.splitlines() if l.strip()]
        if not lines:
            continue
        q_head = re.sub(r'^\d+[\.\)]\s*', '', lines[0])
        if 'true or false' in q_head.lower():
            ans_l = ans_raw.lower()
            ci = 0 if ans_l.startswith('true') else (1 if ans_l.startswith('false') else -1)
            if ci == -1:
                continue
            qtxt = re.sub(r'^true or false:\s*', '', q_head, flags=re.I)
            for l in lines[1:]:
                if not re.match(r'^[a-d][\)\.]\s+', l, re.I):
                    qtxt += ' ' + l
            qtxt = re.sub(r'\s+', ' ', qtxt).strip()
            k = qtxt.lower()
            if k in seen or len(qtxt) < 12:
                continue
            seen.add(k)
            hook = ''
            if '.' in ans_raw:
                after = ans_raw.split('.', 1)[1].strip()
                if after:
                    hook = after
            out.append({
                'uid': f'{prefix}_tf_{len(out)+1}',
                'kind': 'tf',
                'text': qtxt,
                'options': ['True', 'False'],
                'correctIndex': ci,
                'sources': [source_lbl],
                'tag': tag_lbl,
                'tag_cls': tag_cls,
                'cat': flt_key,
                'hook': hook,
                'correction': '',
                'filters': [flt_key],
            })
        else:
            body = '\n'.join(lines)
            opt_matches = list(re.finditer(r'(?:^|\n)\s*([a-d])[\)\.]\s+([^\n]+)', body, flags=re.I))
            if len(opt_matches) < 2:
                continue
            qtxt = re.sub(r'^\d+[\.\)]\s*', '', body[:opt_matches[0].start()].strip())
            qtxt = re.sub(r'\s+', ' ', qtxt)
            opts = [re.sub(r'\s+', ' ', m.group(2).strip()) for m in opt_matches[:4]]
            ltrs = [m.group(1).lower() for m in opt_matches[:4]]
            m_ltr = re.match(r'^([a-d])[\)\.\s]', ans_raw, flags=re.I)
            if not m_ltr or m_ltr.group(1).lower() not in ltrs:
                continue
            ci = ltrs.index(m_ltr.group(1).lower())
            k = qtxt.lower()
            if k in seen or len(qtxt) < 10:
                continue
            seen.add(k)
            out.append({
                'uid': f'{prefix}_m_{len(out)+1}',
                'kind': 'mcq',
                'text': qtxt,
                'options': opts,
                'correctIndex': ci,
                'sources': [source_lbl],
                'tag': tag_lbl,
                'tag_cls': tag_cls,
                'cat': flt_key,
                'hook': '',
                'correction': '',
                'filters': [flt_key],
            })
    return out


def load_pt12_mid():
    d = json.load(open(MID_JSON, encoding='utf-8'))
    out = []
    for s in d.get('sections', []):
        if s.get('id') == 'past':
            for g in s.get('mcqGroups', []):
                for idx, q in enumerate(g.get('questions', []), 1):
                    out.append({
                        'uid': f'pt12_mid_{idx}',
                        'kind': 'mcq',
                        'text': q['text'].strip(),
                        'options': list(q['options']),
                        'correctIndex': int(q['correctIndex']),
                        'sources': [f'PT12 Midterm #{idx}'],
                        'tag': 'PT12 Mid',
                        'tag_cls': 'pill-new',
                        'cat': 'pt11_mid',
                        'hook': '',
                        'correction': '',
                        'filters': ['pt11_mid'],
                    })
    return out


PT11_RECALL_ITEMS = [
    {
        'uid': 'rad_p11_trachea', 'kind': 'tf',
        'text': 'On a lateral chest X-ray view, the trachea is located posteriorly.',
        'options': ['True', 'False'], 'correctIndex': 1,
        'sources': ['PT11 Final Recall'], 'tag': 'PT11 Recall', 'tag_cls': 'pill-hot', 'cat': 'pt11_mid',
        'hook': 'في الـ lateral view للصدر، الـ trachea قدام (anterior) مش ورا (posterior)!',
        'correction': 'تأكيد PT11: الإجابة False (الصح anterior).',
        'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p11_scol_25', 'kind': 'mcq',
        'text': 'A scoliosis patient with a Cobb angle around 25° is typically managed with:',
        'options': ['Conservative treatment / observation & PT', 'Immediate spinal fusion surgery', 'No follow-up needed', 'Emergency laminectomy'],
        'correctIndex': 0,
        'sources': ['PT11 Final Recall'], 'tag': 'PT11 Recall', 'tag_cls': 'pill-hot', 'cat': 'pt11_mid',
        'hook': '25° = Conservative (or bracing 20–40° in growing child) · >40–45° = Surgical consideration.',
        'correction': '', 'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p11_scol_45', 'kind': 'mcq',
        'text': 'According to scoliosis severity grading, a Cobb angle of 45°–59° is classified as:',
        'options': ['Mild', 'Moderate', 'Severe', 'Very mild postural'],
        'correctIndex': 2,
        'sources': ['PT11 Final Recall'], 'tag': 'PT11 Recall', 'tag_cls': 'pill-hot', 'cat': 'pt11_mid',
        'hook': '45–59° = Severe scoliosis (تستدعي تقييم جراحي غالباً).',
        'correction': '', 'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p11_spondy_g5', 'kind': 'mcq',
        'text': 'Spondylolisthesis with greater than 100% forward slippage (spondyloptosis) corresponds to:',
        'options': ['Grade 1', 'Grade 2', 'Grade 3', 'Grade 5 (Spondyloptosis)'],
        'correctIndex': 3,
        'sources': ['PT11 Final Recall'], 'tag': 'PT11 Recall', 'tag_cls': 'pill-hot', 'cat': 'pt11_mid',
        'hook': 'Meyerding grades: G1 (0–25%) · G2 (25–50%) · G3 (50–75%) · G4 (75–100%) · G5 (>100% spondyloptosis).',
        'correction': '', 'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p10_epi', 'kind': 'mcq',
        'text': 'On non-contrast brain CT, an ACUTE epidural hematoma characteristically appears:',
        'options': ['Hyperdense (bright), biconvex lens-shaped', 'Hypodense, crescent-shaped', 'Completely invisible on CT', 'Hyperdense, crescent-shaped crossing sutures'],
        'correctIndex': 0,
        'sources': ['PT10 Errata / Recall'], 'tag': 'تعديل PT10', 'tag_cls': 'pill-hot', 'cat': 'pt11_mid',
        'hook': 'Epidural = Hyperdense BICONVEX (lentiform, doesn’t cross sutures, middle meningeal artery) · Subdural = CRESCENT (crosses sutures, bridging veins).',
        'correction': 'تنبيه PT10: النزيف الحاد (Acute epidural) بيبان Hyperdense (أبيض) مش hypodense!',
        'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p10_march', 'kind': 'mcq',
        'text': 'A "March fracture" (stress fracture) most commonly involves which bone?',
        'options': ['1st metatarsal', '2nd metatarsal neck/shaft', 'Calcaneus', 'Navicular'],
        'correctIndex': 1,
        'sources': ['PT10 Errata / Recall'], 'tag': 'تعديل PT10', 'tag_cls': 'pill-hot', 'cat': 'pt11_mid',
        'hook': 'March fracture = Stress fracture في الـ 2nd metatarsal (وأحياناً 3rd).',
        'correction': 'تأكيد PT10: الإجابة 2nd metatarsal.',
        'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p10_nodule', 'kind': 'mcq',
        'text': 'On chest imaging, a rounded pulmonary opacity smaller than 3 cm is called a ______, whereas larger than 3 cm is called a ______:',
        'options': ['Nodule / Mass', 'Mass / Nodule', 'Consolidation / Cavity', 'Effusion / Atelectasis'],
        'correctIndex': 0,
        'sources': ['PT10 Hints'], 'tag': 'PT10 Hint', 'tag_cls': 'pill-amber', 'cat': 'pt11_mid',
        'hook': 'Nodule < 3 cm · Mass > 3 cm (مهمة جداً للتفريق!).',
        'correction': '', 'filters': ['pt11_mid'],
    },
    {
        'uid': 'rad_p10_iv_con', 'kind': 'tf',
        'text': 'IV contrast is primarily indicated for evaluating acute traumatic fractures rather than inflammation or tumors.',
        'options': ['True', 'False'], 'correctIndex': 1,
        'sources': ['PT10 Hints'], 'tag': 'PT10 Hint', 'tag_cls': 'pill-amber', 'cat': 'pt11_mid',
        'hook': 'الـ IV contrast بيتستخدم للـ inflammation والـ tumors والـ vascular lesions — مش للكسور الحادة!',
        'correction': 'تأكيد PT10: الإجابة False.',
        'filters': ['pt11_mid'],
    },
]

SUMMARIES = [
    {'tag': 'Neuro 1', 'tag_cls': 'pill-hot', 'title': 'Stroke & Intracranial Hemorrhage (CT / MRI)', 'bullets': [
        'First-line imaging in acute stroke: Non-contrast CT (to exclude hemorrhage quickly!).',
        'Acute ischemic stroke: Hyperdense MCA sign · MRI Diffusion-Weighted Imaging (DWI) most sensitive early.',
        'Epidural Hematoma (EDH): Arterial (middle meningeal), biconvex/lentiform, does NOT cross sutures.',
        'Subdural Hematoma (SDH): Venous (bridging veins), crescent-shaped, crosses sutures.',
        'Subarachnoid Hemorrhage (SAH): Star-shaped hyperdensity in basal cisterns/sulci (ruptured berry aneurysm).',
    ]},
    {'tag': 'Neuro 2', 'tag_cls': 'pill-hot', 'title': 'Spine, Disc, Modic & Spondylolisthesis', 'bullets': [
        'Disc terminology: Bulge (diffuse >25%–50%) · Protrusion (base > dome) · Extrusion (dome > base) · Sequestration (free fragment).',
        'Modic endplate changes (MRI): Type I (edema: ↓T1, ↑T2) · Type II (fatty: ↑T1, ↑T2) · Type III (sclerosis: ↓T1, ↓T2).',
        'Meyerding grading (Spondylolisthesis): G1 (0–25%) · G2 (25–50%) · G3 (50–75%) · G4 (75–100%) · G5 (>100% spondyloptosis).',
        'Scoliosis: Cobb angle >10° diagnosis · ~25° conservative · 45–59° severe (often surgical).',
    ]},
    {'tag': 'MSK', 'tag_cls': 'pill-amber', 'title': 'Fractures, Healing & Bone Tumors', 'bullets': [
        'March fracture = stress fracture of 2nd metatarsal. Greenstick = partial cortex break; Bowing = plastic deformity without break.',
        'Delayed union vs Non-union: delayed = slower than expected; non-union = failure to heal (e.g., >6–9 months, sclerotic margins).',
        'Acute fracture: X-ray (2 orthogonal views); IV contrast is for tumors/inflammation, NOT routine trauma.',
        'Subarticular zone (axial) = Lateral recess.',
    ]},
    {'tag': 'Cardiac', 'tag_cls': 'pill-new', 'title': 'Cardiac Borders & Vascular Imaging', 'bullets': [
        'PA CXR Right border: SVC + Right Atrium · Left border: Aortic knob + Pulmonary artery + LA appendage + Left Ventricle.',
        'Cardiomegaly: Cardiothoracic Ratio (CTR) > 0.5 on PA upright view (NOT AP supine!).',
        'PE: Plain CXR neither sensitive nor specific — gold standard = CT Pulmonary Angiography (CTPA).',
    ]},
    {'tag': 'Chest', 'tag_cls': 'pill-muted', 'title': 'Chest Quick Rules (Midterm + PT10/PT11)', 'bullets': [
        'Opacity < 3 cm = Nodule · > 3 cm = Mass. Lateral CXR trachea = Anterior.',
        'Hydro-pneumothorax = flat horizontal air-fluid level on erect CXR. Tension pneumothorax = contralateral mediastinal shift.',
        'Ionizing radiation: X-ray & CT (YES) · Ultrasound, Doppler & MRI (NO).',
    ]},
]

BLUEPRINT_HTML = """
<div class="panel-box" style="border-color:rgba(234,184,108,0.46);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
  <h2 class="panel-title" style="color:var(--amber);">ملخص تعديلات وأفخاخ PT10 · PT11 (الأربعاء 13 يناير)</h2>
  <ul class="bp-list">
    <li><b>منهج ما بعد الميد (الأعلى تركيزاً):</b> <code>Musculoskeletal</code> (Fractures, Tumors, Arthritis) + <code>Neuroimaging</code> (Stroke, Hemorrhage, Spine, Disc, Modic, Scoliosis, Spondylolisthesis).</li>
    <li><b>Lateral view trachea (PT11 T/F):</b> الـ trachea <b>Anterior</b> مش posterior.</li>
    <li><b>Scoliosis (PT11):</b> <code>25°</code> = Conservative · <code>45–59°</code> = Severe.</li>
    <li><b>Spondylolisthesis (PT11):</b> <code>&gt;100%</code> = Grade 5 (Spondyloptosis).</li>
    <li><b>Acute Epidural Hematoma (PT10 erratum):</b> <b>Hyperdense</b> biconvex (أبيض، مش hypodense).</li>
    <li><b>March fracture (PT10):</b> <b>2nd metatarsal</b>.</li>
    <li><b>IV Contrast (PT10):</b> للـ inflammation وtumors (<b>مش</b> trauma).</li>
    <li><b>Nodule vs Mass (PT10):</b> أقل من <b>3 cm</b> = Nodule · أكبر من <b>3 cm</b> = Mass.</li>
    <li><b>Ionizing radiation:</b> X-ray &amp; CT فقط (US وDoppler وMRI لأ).</li>
  </ul>
</div>
"""

FLASHCARDS = [
    {'uid': 'r1', 'cat': 'Neuro & Spine', 'q': 'Epidural vs Subdural Hematoma on CT؟', 'ans': ['EDH = Biconvex, middle meningeal A., stops at sutures', 'SDH = Crescent, bridging veins, crosses sutures'], 'note': 'Both acute = HYPERDENSE (bright)!'},
    {'uid': 'r2', 'cat': 'Neuro & Spine', 'q': 'أول فحص في الاشتباه في Stroke حاد؟', 'ans': ['Non-contrast CT (to exclude hemorrhage)'], 'note': 'MRI DWI = most sensitive for early ischemia.'},
    {'uid': 'r3', 'cat': 'Neuro & Spine', 'q': 'Hyperdense MCA sign تشير لإيه؟', 'ans': ['Acute ischemic (thrombotic) stroke', 'NOT hemorrhagic!'], 'note': 'Neuro MCQs #68.'},
    {'uid': 'r4', 'cat': 'Neuro & Spine', 'q': 'Modic Type I · II · III on MRI؟', 'ans': ['Type I: edema (↓T1, ↑T2)', 'Type II: fatty (↑T1, ↑T2)', 'Type III: sclerosis (↓T1, ↓T2)'], 'note': 'Spine degenerative changes.'},
    {'uid': 'r5', 'cat': 'Neuro & Spine', 'q': 'Spondylolisthesis Grades (Meyerding)؟', 'ans': ['G1: 0–25% · G2: 25–50% · G3: 50–75%', 'G4: 75–100% · G5: >100% (spondyloptosis)'], 'note': 'PT11 Recall.'},
    {'uid': 'r6', 'cat': 'Neuro & Spine', 'q': 'Scoliosis: 25° vs 45–59°؟', 'ans': ['25° = Conservative treatment', '45–59° = Severe scoliosis'], 'note': 'PT11 Recall.'},
    {'uid': 'r7', 'cat': 'Neuro & Spine', 'q': 'Protrusion vs Extrusion vs Sequestration؟', 'ans': ['Protrusion: base > dome', 'Extrusion: dome > base', 'Sequestration: free fragment'], 'note': 'Axial Subarticular Zone = Lateral recess.'},
    {'uid': 'r8', 'cat': 'MSK', 'q': 'March fracture تصيب أنهي عظمة؟', 'ans': ['2nd metatarsal (stress fracture)'], 'note': 'PT10 confirmed.'},
    {'uid': 'r9', 'cat': 'MSK', 'q': 'Greenstick vs Bowing fracture؟', 'ans': ['Greenstick = broken cortex on one side', 'Bowing = no discrete cortical break'], 'note': 'Pediatric fractures.'},
    {'uid': 'r10', 'cat': 'MSK', 'q': 'هل IV contrast يُستخدم في Trauma fractures؟', 'ans': ['NO — used for inflammation, tumors, vessels'], 'note': 'PT10 confirmed.'},
    {'uid': 'r11', 'cat': 'Cardiac & Chest', 'q': 'Cardiomegaly CTR على PA view؟', 'ans': ['CTR > 0.5 on PA upright CXR'], 'note': 'NOT reliable on AP supine.'},
    {'uid': 'r12', 'cat': 'Cardiac & Chest', 'q': 'الحد الأيمن والأيسر للقلب في PA CXR؟', 'ans': ['Right: SVC + Right Atrium', 'Left: Aortic knob + Pulmonary A. + LAA + LV'], 'note': 'Cardiac revision.'},
    {'uid': 'r13', 'cat': 'Cardiac & Chest', 'q': 'أفضل فحص لتشخيص Pulmonary Embolism (PE)؟', 'ans': ['CT Pulmonary Angiography (CTPA)'], 'note': 'Plain CXR neither sensitive nor specific.'},
    {'uid': 'r14', 'cat': 'Cardiac & Chest', 'q': 'Nodule vs Mass size cutoff؟', 'ans': ['Nodule < 3 cm · Mass > 3 cm'], 'note': 'PT10 hint.'},
    {'uid': 'r15', 'cat': 'Cardiac & Chest', 'q': 'Lateral CXR trachea location؟', 'ans': ['Anterior (NOT posterior!)'], 'note': 'PT11 T/F recall.'},
    {'uid': 'r16', 'cat': 'Cardiac & Chest', 'q': 'أي فحوصات فيها Ionizing radiation؟', 'ans': ['X-ray & CT (YES)', 'US, Doppler & MRI (NO)'], 'note': 'Basics.'},
]


def main():
    neuro = parse_ans_bank(
        collect_text(['step_391.json', 'step_393.json', 'step_395.json', 'step_397.json', 'step_399.json', 'step_401.json']),
        'rn', 'Neuroimaging MCQs Bank', 'Neuro / Spine', 'pill-hot', 'neuro'
    )
    msk = parse_ans_bank(
        collect_text(['step_407.json', 'step_409.json', 'step_411.json']),
        'rm', 'MSK Imaging MCQs Bank', 'MSK', 'pill-amber', 'msk'
    )
    cardiac = parse_ans_bank(
        collect_text(['step_403.json', 'step_405.json']),
        'rc', 'Cardiac Imaging MCQs Bank', 'Cardiac', 'pill-new', 'cardiac'
    )
    mid = load_pt12_mid()

    # Global dedup by normalized text
    seen = set()
    items = []
    for it in PT11_RECALL_ITEMS + neuro + msk + cardiac + mid:
        k = re.sub(r'\s+', ' ', it['text'].lower()).strip()
        if k in seen:
            continue
        seen.add(k)
        items.append(it)

    for idx, it in enumerate(items, 1):
        it['num'] = idx

    c_neuro = sum(1 for x in items if 'neuro' in x['filters'])
    c_msk = sum(1 for x in items if 'msk' in x['filters'])
    c_card = sum(1 for x in items if 'cardiac' in x['filters'])
    c_pm = sum(1 for x in items if 'pt11_mid' in x['filters'])
    c_tf = sum(1 for x in items if x['kind'] == 'tf')
    c_mcq = len(items) - c_tf
    c_fix = sum(1 for x in items if x['correction'])
    c_true = sum(1 for x in items if x['kind'] == 'tf' and x['correctIndex'] == 0)

    assert len(items) >= 200 and c_neuro >= 100 and c_msk >= 40, f'Unexpected counts: {len(items)}, {c_neuro}, {c_msk}'

    render_exam_page({
        'out_path': OUT_HTML,
        'store_key': 'pt12_radio_final_v1',
        'title': f'Radiology & Imaging — الفاينل الشامل ({len(items)} سؤال)',
        'meta_desc': f'{len(items)} سؤال Radiology محلول ومصفى (Neuro · MSK · Cardiac · PT11 · PT12 Mid) + ملخصات وتعديلات PT10/PT11.',
        'h1': f'الأشعة — الفاينل ({len(items)} سؤال)',
        'search_placeholder': 'ابحث (Stroke, SDH, EDH, Modic, Scoliosis, March, PE...)',
        'nav_links': [('/year-3/radiology/midterm', 'الميد'), ('/', 'الرئيسية')],
        'intro_title': 'علم الأشعة والتصوير — الامتحان الإلكتروني (الأربعاء 13 يناير · 12:30–2:30)',
        'intro_sub_html': f'بنك الفاينل الكامل بدون تكرار مع تركيز على ما بعد الميد: <b>{c_neuro} Neuro · Spine</b> + <b>{c_msk} MSK</b> + <b>{c_card} Cardiac</b> + <b>{c_pm} من PT11 · ميد PT12 وتعديلات PT10</b>.',
        'stats_boxes': [(len(items), 'إجمالي الأسئلة'), (c_neuro, 'Neuro · Spine'), (c_msk, 'MSK'), (c_tf, 'True / False')],
        'callout_html': '<b>أهم تصحيحات PT10 · PT11:</b> Acute epidural hematoma = <b>Hyperdense</b> biconvex · March fracture = <b>2nd metatarsal</b> · Lateral CXR trachea = <b>Anterior</b> · Scoliosis <code>25°</code> conservative / <code>45–59°</code> severe · Spondylolisthesis <code>&gt;100%</code> = Grade 5.',
        'teasers': [
            ('neuro', 't-blue', f'بنك Neuro · Spine ({c_neuro})', 'افتحه ←'),
            ('summary', 't-green', 'زبدة Neuro · MSK · Cardiac', 'افتحها ←'),
            ('blueprint', 't-amber', 'أفخاخ وتعديلات PT10 · PT11', 'افتحها ←'),
        ],
        'sidebar_groups': [
            (f'الأسئلة ({len(items)})', [
                ('all', 'الكل', len(items), ''),
                ('neuro', 'بعد الميد: Neuro · Spine', c_neuro, 'sb-item-blue'),
                ('msk', 'بعد الميد: MSK', c_msk, ''),
                ('cardiac', 'Cardiac Imaging', c_card, ''),
                ('pt11_mid', 'PT11 · PT12 Mid · تعديلات', c_pm, ''),
                ('mcq', 'MCQ فقط', c_mcq, ''),
                ('tf', 'True / False', c_tf, ''),
                ('fixes', 'فيها تعديل / تنبيه', c_fix, ''),
                ('unsaved', 'لسه ما اتحفظش', '•••', ''),
            ]),
            ('المراجعة السريعة', [
                ('summary', 'زبدة Neuro · MSK · Cardiac', len(SUMMARIES), 'sb-item-true'),
                ('blueprint', 'تعديلات وأفخاخ PT10 · PT11', 'ملخص', 'sb-item-blue'),
                ('cards', 'كاردات سريعة', len(FLASHCARDS), 'sb-item-mc'),
                ('trueonly', 'جمل True بس', c_true, 'sb-item-true'),
            ]),
        ],
        'default_filter': 'all',
        'items': items,
        'summaries': SUMMARIES,
        'blueprint_html': BLUEPRINT_HTML,
        'flashcards': FLASHCARDS,
        'card_cats': ['Neuro & Spine', 'MSK', 'Cardiac & Chest'],
    })

    upsert_search_index({
        'id': 'exam:year-3__radiology__final',
        'route': '/year-3/radiology/final',
        'courseName': 'Radiology and Imaging',
        'examLabel': 'الفاينل الشامل (Neuro · MSK · Cardiac)',
        'year': 3,
        'kind': 'exam',
        'title': f'الأشعة — الفاينل الشامل ({len(items)} سؤال · Neuro · MSK · Cardiac)',
        'snippet': f'{c_neuro} Neuro · {c_msk} MSK · {c_card} Cardiac · PT11 · PT12 Mid + ملخصات وتعديلات PT10',
    }, '/year-3/radiology/')


if __name__ == '__main__':
    main()
