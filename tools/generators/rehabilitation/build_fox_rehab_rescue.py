# -*- coding: utf-8 -*-
"""
Builds the PRIVATE, non-indexed 4-hour Rescue Sheet for Fox's
Principles of Rehabilitation final exam (Dec 30, 2026 — MCQ + Short note, Weeks 1-8 ONLY).

Output: public/p/fox-rehab-6n2v8k.html
URL:    https://pt12-kfs.vercel.app/p/fox-rehab-6n2v8k

Strict privacy: NEVER wired into src/data/catalog.ts or public/data/search-index.json.
"""

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
THERA_BUILDER = os.path.join(REPO_ROOT, 'tools', 'generators', 'thera', 'build_thera_final.py')
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'p', 'fox-rehab-6n2v8k.html')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')
CATALOG_TS = os.path.join(REPO_ROOT, 'src', 'data', 'catalog.ts')

sys.path.insert(0, SCRIPT_DIR)
from data_final_core import build_raw_questions, FLASHCARDS  # noqa: E402

W8_CONCEPT_UIDS = {
    'w8_ud_p3_swap', 'w8_ramp_pros_cons', 'w8_lift_door_pt8',
    'w8_lift_cons_dual', 'w8_ud_p7_dual', 'w8_ramp_cons_dual',
    'w8_ud_p3_ex', 'w8_ud_p4_perc', 'w8_ud_p5_ex', 'w8_door_handles',
}

EXTRA_HIGH_UIDS = {
    'w1_main_obj_q15',
    'w2_icf_personal', 'w2_acq_dev', 'w2_prog_reg_swap',
    'w3_part_sight',
    'w4_diag_chart_pt8', 'w4_decision_steps', 'w4_med_vs_phys', 'w4_coord_types', 'w4_sensory_tests', 'w4_med_assume_pt8',
    'w5_berg_facts', 'w5_fim_trap_pt8', 'w5_hear_pt8', 'w5_cerumen', 'w5_vision_freq',
    'w6_wb_pct', 'w6_cane_fit', 'w6_pbar_fit_q13', 'w6_walker_vs_crutch', 'w6_gait_patterns_q9', 'w6_gait_bilat_q22', 'w6_case_ttwb', 'w6_muscles_ue_le',
}

TOPIC_LABEL = {
    'w1_intro': 'W1 · Intro & Team',
    'w2_disab1': 'W2 · Nagi & ICF',
    'w3_disab2': 'W3 · Prevention & IQ',
    'w4_assess1': 'W4 · Assessment',
    'w5_scales': 'W5 · FIM & Berg',
    'w6_gait': 'W6 · Gait Devices',
    'w7_wheelchair': 'W7 · Wheelchair',
    'w8_access': 'W8 · Accessibility',
}

SHORT_NOTES = [
    {
        'id': 'sn1',
        'title': 'Wheelchair Fitting — 5 Measurements & Problems of Bad Fit',
        'week': 'W7',
        'priority': 'أولوية قصوى',
        'mnemonic': '«وسّع +2، قَصّر −2، علّي +2، ساند +1، ضهر −4» (مقاس الكرسي عموماً: Hip width + Weight)',
        'points': [
            'Seat Width: widest part at greater trochanter + 2" (1"/side; fit a hand/side). Too wide → poor propulsion, door fit, postural dev. Too narrow → skin irritation, inhibits transfers.',
            'Seat Length (Depth): posterior buttock → popliteal fold − 2" (fit 2–3 fingers). Too long → skin breakdown at popliteal fossa, blocks 90° knee flex. Too short → thigh irritation, ↓ back stability, ↑ ischial weight.',
            'Seat Height: heel → popliteal fold + 2" (feet 2" clear floor; hip/knee 90°/90°). Too high → poor propulsion/desk fit, tipping fwd. Too short → lowered footrests, ↑ hip angle, ↑ ischial weight.',
            'Armrest Height: buttock → olecranon (elbow 90°) + 1" + cushion. Too high → poor propulsion, poor UE/transfers, postural dev. Too low → lengthened trapezius fatigue, slump, poor transfers.',
            'Back Height: buttock → axillary fold − 4" (fit 4 fingers, NOT 7!). Too high → restricts scapula for UE fxn & skin irritation. Too low → inadequate trunk support.',
        ],
        'tip': 'اتكرر منها 7 أسئلة في البنوك ومتامتحنّاش عليها في الميد — احفظ الـ 5 أرقام ومشكلة كل واحد لو زاد أو قل.',
    },
    {
        'id': 'sn2',
        'title': 'Types of Wheelchairs (Feature & Key Indication)',
        'week': 'W7',
        'priority': 'أولوية قصوى',
        'mnemonic': '«عادي مستشفى، تقيل 250، بيبِي بوزيشن، أمبيوتي لورا 2"، إندور قدام، سبورتس بلا مسند، باور UE، ريكلاينينج BP، سلالم FDA»',
        'points': [
            'Standard W/C: basic, chrome, durable, non-adjustable, short-term use (hospitals & airports). Manual W/C is foldable.',
            'Heavy-Duty W/C: insurance covers if weight >200–250 lbs (up to 600 lbs); reinforced back & seat.',
            'Pediatric W/C: allows variety of positions + considers caregiver height.',
            'Amputee W/C: rear axle shifted 2" behind COG + wheels further back + anti-tippers.',
            'Indoor W/C: drive wheels located in the FRONT.',
            'Sports W/C: low-profile back, lightweight frame, NO armrests, foot bar, narrow angled wheels.',
            'Power W/C: patients with UE impairments (must have strength, coordination & safe operation).',
            'Reclining W/C: gravity assist for trunk balance, BP control, pressure relief; rear wheels further back + anti-tippers. Stair-climbing W/C: FDA approved, NOT covered by most insurances.',
        ],
        'tip': 'سؤال الجروب امبارح: الـ Power wheelchair لحالات الـ UE impairments عشان معندهمش قوة يزقوا الكرسي.',
    },
    {
        'id': 'sn3',
        'title': 'Pressure Areas in Wheelchair Users (Bony Areas, Risk Factors & Cushion)',
        'week': 'W7',
        'priority': 'أولوية قصوى',
        'mnemonic': '«قعدة (Ischium + Coccyx + Trochanter + Spine) · راس (Ears + Back of head) · مفاصل (Elbows + Knees + Ankles/Heels) — ومفيش مناخير!»',
        'points': [
            'Bony weight-bearing areas: Ischial tuberosities, coccyx, greater trochanters, spinous processes (back of seat).',
            'Additional bony areas: head plate/ears, back of head, elbows, knees, ankles & heels (TRAP: tip of the nose is FALSE).',
            'Intrinsic risk factors: poor sensation / limited movement / pain meds, limited UE fxn, postural deformities, body build (bony or overweight).',
            'Systemic/skin risk factors: poor nutrition, incontinence (uric acid), excessive perspiration, hot & sweaty climate.',
            'Mechanical/time risk factors: long hours in chair, rough terrain (bumping, slides, rubbing).',
            'Cushion purpose: distributes pressure over ischial tuberosities and reduces/minimizes friction to prevent pressure sores.',
        ],
        'tip': 'اتكرر فخ Tip of the nose في PT8 مرتين + سؤال Poor nutrition / Good nutrition معكوس.',
    },
    {
        'id': 'sn4',
        'title': 'The 7 Principles of Universal Design (with 1 Example Each)',
        'week': 'W8',
        'priority': 'أولوية قصوى',
        'mnemonic': '«إف سبيـلت — E·F·S·P·E·L·T»: Equitable · Flexibility · Simple · Perceptible · Error · Low effort · Size/space',
        'points': [
            'Universal Design definition: usable by all people to the greatest extent possible WITHOUT adaptation or specialized design (trap: NOT "with").',
            '1. Equitable Use: useful to diverse abilities (e.g., power doors with sensors, adaptable theater seating).',
            '2. Flexibility in Use: accommodates wide preferences (e.g., right/left-handed scissors, ATM visual/tactile/audible + palm rest).',
            '3. Simple & Intuitive Use: easy regardless of language/experience (e.g., moving sidewalk/escalator, picture-only manual with NO text).',
            '4. Perceptible Information: communicates despite sensory ability (e.g., tactile/visual/audible thermostat, airport voice & signage).',
            '5. Tolerance for Error: minimizes accidental hazards (e.g., double-cut car key, software "undo").',
            '6. Low Physical Effort: minimal fatigue (e.g., lever/loop door & faucet handles, touch lamps).',
            '7. Size & Space for Approach: adequate reach/space for any mobility (e.g., front-mounted controls, clear floor space, wide subway gates).',
        ],
        'tip': 'الدكتور قال أرقام Accessibility مش جاية — يعني تركيز W8 كله هيكون في الـ 7 مبادئ دول + Ramps vs Lifts!',
    },
    {
        'id': 'sn5',
        'title': 'Ramps vs. Lifts — Advantages & Disadvantages (Concepts Only)',
        'week': 'W8',
        'priority': 'أولوية قصوى',
        'mnemonic': '«الرامب آمن ومستقل بس طويل وبياخد مكان — الليفت سريع وصغير بس محتاج كهربا!»',
        'points': [
            'Accessibility purpose: safe access in/out of vehicle & home with greatest degree of independence and safety.',
            'Ramp Pros: gentle incline in/out of home · independence & safe wheelchair access · no electrical dependency.',
            'Ramp Cons: large & aesthetically obtrusive · long · requires maintenance.',
            'Lift Pros: less space · less maintenance · less travel distance · quicker than wooden ramp.',
            'Lift Cons: depends on electrical power · manual override needs assistance · battery backup adds cost.',
            'Accessible door handles (concept): operable without tightly grasping, pinching, or twisting (lever/loop handles).',
        ],
        'tip': 'لاحظ إن ده كله مفاهيم بدون أي أرقام — مرشّح جداً ييجي Short note مقارنة.',
    },
    {
        'id': 'sn6',
        'title': 'Levels of Prevention of Disability (Primary, Secondary & Tertiary)',
        'week': 'W3',
        'priority': 'مهم جداً',
        'mnemonic': '«تجنّب (Primary) · اكتشف بدري (Secondary) · قلّل الضرر (Tertiary)» + تصحيح الدكتور: Avoid CONSANGUINOUS',
        'points': [
            'Primary (Disease stage: None yet | Objective: Disease avoidance | Target: Universal/all people).',
            'Primary — Individual: immunization (pregnant & children), Vit A (1–6 yrs, 6 doses q6mo), iron + folic acid (pregnant), iron-folic syrup (children).',
            'Primary — Community: high-risk pregnancy education, antenatal/natal/postnatal care, avoid early/late pregnancy, AVOID CONSANGUINOUS MARRIAGES (thalassemia & Rh incompatibility), trained birth attendant, iodized salt (goiter).',
            'Secondary (Imminent | Objective: Early detection | Target: needy families): growth monitoring, early detection of trachoma & night blindness, school screening, mobile health vans.',
            'Tertiary (Established | Objective: Minimize damage | Target: people with disability): IEC stigma campaigns, community efforts, schools for blind/deaf/intellectually disabled, PT/OT institutes, NGO support.',
        ],
        'tip': 'تعديل الدكتور (29 ديسمبر): السلايد فيها unconsanguinous بالغلط — الصح في الامتحان: Avoid consanguinous marriages!',
    },
    {
        'id': 'sn7',
        'title': 'Nagi Model vs. ICF Framework (+ Capacity vs. Performance)',
        'week': 'W2',
        'priority': 'مهم جداً',
        'mnemonic': '«ناجي خط مستقيم: P→I→FL→D | الـ ICF شبكة: وظيفة/تركيب ↔ نشاط ↔ مشاركة + بيئة + شخصي مش متصنف»',
        'points': [
            'Nagi Model chain: Pathology (disease) → Impairment (direct vs. secondary/indirect e.g., bed sores, DVT, UTI, pneumonia, depression) → Functional Limitation (whole-person BADL/IADL) → Disability (societal role).',
            'ICF (WHO) Domains: Body functions (physiological/psych) & Body structures (anatomical parts) ↔ Activities (task execution) ↔ Participation (life situation).',
            'Environmental factors (physical, social, attitudinal): act as barriers OR facilitators — key feature distinguishing ICF from Nagi.',
            'Personal factors: considered in ICF, but NOT classified inside ICF.',
            'Capacity vs. Performance: Capacity = what a person CAN do in a standard environment · Performance = what they ACTUALLY do in their usual environment.',
        ],
        'tip': 'جابت منها د. محمد فتحي سؤالين مباشرين في PT12 Quiz 1 (Capacity/Performance + Secondary impairments).',
    },
    {
        'id': 'sn8',
        'title': 'Rehabilitation Objectives, Settings & Team Roles',
        'week': 'W1',
        'priority': 'مهم جداً',
        'mnemonic': '«3 أهداف: اندماج + اعتماد ع النفس + يحل مشاكله | الفريق: مريض/أسرة في النص + Transdisciplinary واحد ليدر»',
        'points': [
            'Definition: process of making a person with disability maximally able again and enhancing functional capacities.',
            '3 Main Objectives: (1) adjust/re-engage in society without physical/psych/social problems · (2) self-dependence & productive member · (3) manage problems by himself, NOT depend on others.',
            'Settings: Inpatient (community unit, freestanding hospital, academic center; acute rehab = ≥3 hrs/day therapy, medical director/physiatrist) · Outpatient · Home health (homebound = normal inability to leave home).',
            'Team benefits split: Holistic care, coordination, trust, education, independence = PATIENT · Communication & respect for other disciplines = HCP only.',
            'Transdisciplinary approach: uses team strengths, reduces duplication of services, selects 1 primary therapist/leader. Appell 1990: bed rest loses 3–4% strength/day.',
        ],
        'tip': 'سؤال التيم Core members (physicians, nurses, social workers, therapists) جه في PT12 Quiz 1.',
    },
    {
        'id': 'sn9',
        'title': 'FIM vs. Berg Balance Scale',
        'week': 'W5',
        'priority': 'مهم جداً',
        'mnemonic': '«FIM = 18 بند (13M + 5C) × 7 مستويات = 18–126 (72 ساعة) | Berg = 14 بند (0–4) = 56 (<45 خطر وقوع، بلا مشي)»',
        'points': [
            'FIM (measures disability, diagnosis-agnostic): 18 items (13 Motor: 13–91 | 5 Cognition: 5–35), 7-level ordinal scale, total 18–126.',
            'FIM levels: 7 complete indep · 6 modified (device) · 5 supervision (100%) · 4 min (≥75%) · 3 mod (≥50%) · 2 max (≥25%) · 1 total (<25% / not testable; NEVER leave blank).',
            'FIM timing: admission within 72h of rehab start, discharge within 72h before end. (Mrs. M Bathing trap: 4/10 body areas = 40% → level 2 Max Assist!).',
            'Berg Balance Scale (objective static/dynamic tasks): 14 items scored 0–4 (max 56), takes ~20 min, DOES NOT assess gait. Includes turning 360°.',
            'Berg cutoff: 56 = functional balance · <45 = greater risk of falling (NOT ">45"!). True change: 4 pts (45–56), 5 (35–44), 7 (25–34), 5 (0–24).',
        ],
        'tip': 'جه منهم 3 أسئلة في PT12 Quiz 1 (Berg 41/56 + FIM structure + Delirium onset hours-to-days).',
    },
    {
        'id': 'sn10',
        'title': 'Assistive Gait Devices — Stability Order, Fitting, WB% & Gait Patterns',
        'week': 'W6',
        'priority': 'مهم جداً',
        'mnemonic': '«ثبات: بار ← ووكر ← إبط ← ساعد ← عكازين ← عكاز | زوايا: 15–20 بار · 15–25 ووكر/عكاز · 20–30 إبط | سلالم: طالع بالسليم، نازل بالمصاب»',
        'points': [
            'Stability order (highest → lowest): Parallel bars → Walker → Axillary crutches → Forearm crutches → Two canes → One cane.',
            'Fitting rules: P-bars 4" wider & 15–20° elbow (6" ant.) · Walker/Cane 15–25° elbow (at ulnar styloid/greater trochanter) · Axillary 2–3 fingers below axilla, 6" at 45°, 20–30° elbow · Forearm cuff 1–1.5" below elbow.',
            'Weight-bearing %: TTWB 15–20% (Modified 3-pt) · PWB 35–40% · FWB 100%. Selection factors: balance, strength, coordination, functional needs, WB status.',
            'Gait patterns: 4-pt (2 devices, slow & stable: R device → L foot → L device → R foot) · 3-pt (crutches/walker, NO canes, FWB on 1 leg, 44.4–49% wt on UE, 2× energy) · 2-pt (2 devices, faster, near normal) · Mod 3-pt (TDWB/PWB) · Mod 4/2-pt (1 device on contralateral side).',
            'Primary muscles: UE = scapular stabilizers/depressors, shoulder extensors, elbow extensors, finger flexors · LE = hip extensors/abductors, knee ext/flex, ankle dorsiflexors. Stairs: "Up with the GOOD, Down with the BAD."',
        ],
        'tip': 'لاحظ إن الميد وقف عند سلايد 35 في Gait Devices — فأي سؤال من آخر W6 (patterns & muscles) ممكن جداً ييجي.',
    },
]

LECTURE_CHEATS = [
    ('W1', 'Intro, Settings & Team', [
        'Definition: maximally able again & enhance functional capacities.',
        '3 Objectives: re-engage in society · self-dependence · manage problems alone.',
        'Acute inpatient rehab: ≥3 hrs/day therapy · Homebound = normal inability to leave home.',
        'Appell 1990: bed rest loses 3–4% muscle strength per day.',
        'Team benefits: Holistic/Coordination/Trust/Education = Patient | Communication & respect = HCP only.',
        'Transdisciplinary: 1 primary therapist/leader, reduces duplication of services.',
    ]),
    ('W2', 'Disability 1, Nagi & ICF', [
        'Nagi: Pathology → Impairment (Direct vs Secondary: bed sores, DVT, UTI, pneumonia, depression) → Functional Limitation (BADL/IADL) → Disability (societal).',
        'ICF: Body functions & structures ↔ Activities ↔ Participation (+ Env. barriers/facilitators + Personal NOT classified).',
        'Capacity = CAN do (standard env.) · Performance = ACTUALLY do (usual env.).',
        'Timing: Prenatal (maternal illness, genetic) · Perinatal (hypoxia, forceps, premature) · Postnatal (trauma, infection).',
        'Invisible disabilities: Cancer, AIDS, diabetes, epilepsy, mental illness.',
    ]),
    ('W3', 'Prevention, Handicap & IQ', [
        'Primary (avoid disease): Vit A (1–6 yrs, 6 doses q6mo) · Iron+Folic · Iodized salt · AVOID CONSANGUINOUS MARRIAGES (doctor fix Dec 29!).',
        'Secondary (early detection): growth monitoring, trachoma & night blindness, school screening, mobile vans.',
        'Tertiary (minimize damage): IEC campaigns, schools for blind/deaf/MR, PT/OT institutes, NGOs.',
        'Handicap = macro/societal-level disadvantage resulting from impairment/disability.',
        'Visual (NEW platform slide Dec 28!): Blindness <3/60 · Partially sighted >3/60 to ≤1/4 (1m vs 4m; slide literally writes 0.25% of normal vision).',
        'IQ (PT12): ≥125 Superior · 90–110 Avg · 70–89 Borderline · 52–69 Mild · 36–51 Moderate · 20–35 Severe · <20 Profound.',
    ]),
    ('W4', 'Function Assessment 1', [
        'Medical exam (etiology, site, extent, bowel/bladder, psych) vs Physical exam (ROM, strength, coordination, sensation, scars by inspection+palpation, edema TYPE by palpation).',
        '6 Decision-making steps; early assessment as soon as possible.',
        'Coordination Grade 1 (slide typo fixed): Grade 1 = Do movement (NOT with difficulty!).',
        'Sensory tests: Stereognosis (3D shape by touch) · Kinesthesia (movement sense).',
        'Diagnostic interviewing helps distinguish problems and plan suitable devices/goals.',
    ]),
    ('W5', 'Screening, FIM & Berg', [
        'Vision check: normal adults q2 yrs · diabetic/glaucoma q6–12 mo.',
        'Hearing: Whisper vs Finger rub · hearing aids ↑ cerumen impaction.',
        'Cognitive onset: Delirium = hours to days (acute/reversible) vs Dementia = gradual/months-years.',
        'FIM: 18 items (13M: 13–91 | 5C: 5–35), 7 levels, 18–126, 72h adm/DC, never blank. Mrs. M Bathing = 2 (Max, 40%).',
        'Berg: 14 items (0–4, max 56), ~20 min, NO gait, includes 360° turn. <45 = fall risk (NOT >45!).',
    ]),
    ('W6', 'Assistive Gait Devices', [
        'Stability: P-bars > Walker > Axillary > Forearm > 2 Canes > 1 Cane.',
        'Fit: P-bars 4" wider · 15–20° · Walker/Cane 15–25° · Axillary 2–3 fingers, 6" @ 45°, 20–30° · Forearm 1–1.5".',
        'WB%: TTWB 15–20% (Mod 3-pt) · PWB 35–40% · FWB 100%.',
        '3-pt gait: crutches/walker ONLY (no canes), 44.4–49% wt on UE, ~2× energy.',
        'Device in contralateral hand · Stairs: Up with GOOD, Down with BAD.',
    ]),
    ('W7', 'Wheelchair (غير ممتحن — ثقل عالي جداً)', [
        'Sizing overall: Hip width & Weight (NOT waist!). Manual W/C is foldable.',
        '5 Fit rules: Width +2" · Length −2" (2–3 fingers) · Height +2" (90°/90°) · Armrest +1"+cushion · Back −4" (4 fingers).',
        'Types: Standard (hosp.) · Heavy-duty (>200–250 to 600 lbs) · Amputee (axle 2" behind COG) · Indoor (front drive) · Sports (no armrests, low back) · Power (UE impairments) · Reclining (BP, ulcers, anti-tippers) · Stair (FDA, not covered).',
        'Pressure areas: ischial, coccyx, trochanter, spine, ears, back of head, elbows, knees, ankles/heels (NO tip of nose!).',
    ]),
    ('W8', 'Accessibility & UD (مفاهيم فقط — أرقام ملغية)', [
        'Universal Design = usable WITHOUT adaptation/specialized design.',
        '7 Principles: 1 Equitable · 2 Flexibility · 3 Simple/Intuitive · 4 Perceptible Info · 5 Tolerance for Error · 6 Low Physical Effort · 7 Size & Space.',
        'Ramps: gentle, independent, NO power needed — BUT large, long, needs maintenance.',
        'Lifts: less space, less maintenance, quicker — BUT depends on electrical power, manual override needs help.',
        'Door handles: no tight grasping, pinching, or twisting (lever/loop).',
    ]),
]

EXTRA_FLASHCARDS = [
    ('f_consang_fix', 'أخطاء الفايلات', 'تعديل الدكتور (29 ديسمبر): لمنع الثلاسيميا وتعارض Rh — Avoid ___ marriages؟',
     ['Avoid CONSANGUINOUS marriages (تجنّب زواج الأقارب)', 'NOT unconsanguinous!'],
     'السلايد الأصلية Lec 3 (B. FOR COMMUNITY iv) مكتوب فيها unconsanguinous بالغلط — الدكتور عدلها في المحاضرة.'),
    ('f_part_sight_new', 'Team و Disability', 'السلايد الجديدة على المنصة: Partially sighted residual vision = كام؟',
     ['Better than 3/60, NOT better than 1/4', '1m vs 4m · Slide literally writes 0.25%'],
     'أُضيفت في داتا المنصة الجديدة (28 ديسمبر) وكتير منهم بيلبسوا نظارات تصحيحية.'),
]


def extract_css():
    with open(THERA_BUILDER, 'r', encoding='utf-8') as f:
        src = f.read()
    m = re.search(r'<style>(.*?)</style>', src, re.S)
    if not m:
        raise RuntimeError('Could not extract <style> block from build_thera_final.py')
    return m.group(1).replace('{{', '{').replace('}}', '}')


def build_datasets():
    all_q = build_raw_questions()
    core_items = []
    w8_num_items = []

    for orig_idx, x in enumerate(all_q):
        if x['kind'] != 'mcq':
            continue
        if x['topic'] == 'w8_access' and x['uid'] not in W8_CONCEPT_UIDS:
            it = dict(x)
            it['orig_idx'] = orig_idx
            w8_num_items.append(it)
            continue
        keep = (
            x['uid'] in W8_CONCEPT_UIDS
            or (
                x['topic'] != 'w8_access'
                and (
                    x['topic'] == 'w7_wheelchair'
                    or x['tier_key'] == 'must'
                    or x['pt12']
                    or bool(x['correction'])
                    or x['uid'] in EXTRA_HIGH_UIDS
                )
            )
        )
        if keep:
            it = dict(x)
            it['orig_idx'] = orig_idx
            if it['uid'] == 'w3_part_sight':
                it['hook'] = (
                    'سلايد المنصة الجديدة (28 ديسمبر): Blindness < 3/60 · '
                    'Partially sighted: أحسن من 3/60 ومش أحسن من 1/4 (يشوف على 1م اللي الطبيعي يشوفه على 4م)، '
                    'ومكتوب حرفياً في السلايد "cannot be better than 0.25% of the normal vision"، وكتير منهم بيلبسوا نظارات.'
                )
                it['sources'] = list(it['sources']) + ['New Platform Slide Dec 28']
            core_items.append(it)

    # Append 1 brand-new MCQ for Dec 29 verbal doctor correction
    consang_q = {
        'uid': 'w3_consang_fix',
        'kind': 'mcq',
        'text': 'For community-level primary prevention of disability (preventing thalassemia and Rh incompatibility), which measure is recommended?',
        'options': [
            'Avoid consanguinous marriages',
            'Avoid unconsanguinous marriages',
            'Delay immunization until school age',
            'Restrict prenatal genetic counseling',
        ],
        'correctIndex': 0,
        'sources': ['Lec 3 (B. FOR COMMUNITY iv)', 'Doctor Correction Dec 29'],
        'freq': 1,
        'topic': 'w3_disab2',
        'pt12': True,
        'pt11': False,
        'post_mid': False,
        'hook': 'الدكتور عدّل الغلطة المطبعية في السلايد وهو بيشرح: الصح Avoid consanguinous marriages (تجنّب زواج الأقارب) عشان نمنع الثلاسيميا وتعارض الـ Rh.',
        'correction': 'تصحيح الدكتور في المحاضرة (29 ديسمبر): السلايد كاتبة "Avoid unconsanguinous marriages" بالغلط — الصح Avoid consanguinous marriages.',
        'weight': 50,
        'tier_key': 'must',
        'prob_label': 'تعديل الدكتور',
        'badge_kind': 'hot',
        'orig_idx': -1,
    }
    core_items.append(consang_q)

    # Priority sort:
    # 0 = PT12 actual Qs & Dec 29 doctor correction
    # 1 = W7 Wheelchair (untested post-midterm heavy hitter)
    # 2 = W8 conceptual Accessibility / Universal Design / Ramps vs Lifts
    # 3 = Weeks 1-6 remaining core MCQs
    def sort_key(it):
        if it['pt12'] or it['uid'] == 'w3_consang_fix':
            grp = 0
        elif it['topic'] == 'w7_wheelchair':
            grp = 1
        elif it['topic'] == 'w8_access':
            grp = 2
        else:
            grp = 3
        return (grp, it['orig_idx'])

    core_items.sort(key=sort_key)
    for idx, it in enumerate(core_items, 1):
        it['num'] = idx
        it['topic_label'] = TOPIC_LABEL.get(it['topic'], it['topic'])
        it.pop('orig_idx', None)

    w8_num_items.sort(key=lambda x: x['orig_idx'])
    for idx, it in enumerate(w8_num_items, 1):
        it['num'] = f'A{idx}'
        it['topic_label'] = 'W8 · أرقام ADA (احتياطي)'
        it.pop('orig_idx', None)

    flashcards = [
        {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
        for f in FLASHCARDS
    ] + [
        {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
        for f in EXTRA_FLASHCARDS
    ]

    return core_items, w8_num_items, flashcards


def render_html(core_items, w8_num_items, flashcards, css):
    stats = {
        'total': len(core_items),
        'postMid': sum(1 for x in core_items if x['post_mid']),
        'pt12': sum(1 for x in core_items if x['pt12']),
        'fixes': sum(1 for x in core_items if x['correction']),
        'shortNotes': len(SHORT_NOTES),
        'cards': len(flashcards),
        'w8Nums': len(w8_num_items),
    }

    payload = {
        'items': core_items,
        'w8Nums': w8_num_items,
        'shortNotes': SHORT_NOTES,
        'lectures': [{'wk': w, 'title': t, 'bullets': b} for w, t, b in LECTURE_CHEATS],
        'flashcards': flashcards,
        'stats': stats,
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    extra_css = """
    @media (min-width: 680px) { .teaser-row-3 { grid-template-columns: repeat(3, 1fr); } }
    .sn-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 13px 14px; display: flex; flex-direction: column; gap: 8px;
    }
    .sn-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
    .sn-title { direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 13.8px; font-weight: 700; color: var(--cream); margin: 0; flex: 1; min-width: 180px; }
    .sn-mnem {
      background: rgba(138, 42, 31, 0.22); border: 1px solid rgba(217, 83, 79, 0.42);
      color: #ffd7d0; border-radius: 10px; padding: 7px 10px; font-size: 12.2px; font-weight: 700; line-height: 1.55;
    }
    .sn-points { direction: ltr; text-align: left; margin: 0; padding-left: 18px; font-family: 'Inter', system-ui, sans-serif; font-size: 12.6px; color: var(--text); line-height: 1.55; }
    .sn-points li { margin-bottom: 5px; }
    .sn-tip { font-size: 11.8px; color: var(--muted); border-right: 3px solid var(--amber); background: rgba(234, 184, 108, 0.08); border-radius: 6px; padding: 5px 9px; }
    .sn-hide-btn {
      border: 1px dashed rgba(251, 230, 206, 0.32); background: rgba(255, 255, 255, 0.03); color: var(--cream);
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 9px 12px; border-radius: 10px; cursor: pointer; text-align: center;
    }
    .sn-hide-btn:hover { background: rgba(255, 255, 255, 0.07); }
    .plan-grid { display: grid; grid-template-columns: 1fr; gap: 8px; }
    @media (min-width: 680px) { .plan-grid { grid-template-columns: repeat(2, 1fr); } }
    .plan-step { background: rgba(23,22,19,0.55); border: 1px solid var(--border-soft); border-radius: 11px; padding: 9px 11px; }
    .plan-time { font-size: 11px; font-weight: 800; color: var(--amber); margin-bottom: 2px; }
    .plan-desc { font-size: 12.3px; color: #e2d9cb; line-height: 1.5; }
    .lec-grid { display: grid; grid-template-columns: 1fr; gap: 10px; }
    @media (min-width: 720px) { .lec-grid { grid-template-columns: repeat(2, 1fr); } }
    .lec-card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px; }
    .lec-card h3 { margin: 0 0 6px; font-size: 13.5px; font-weight: 800; color: var(--cream); display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
    .lec-bullets { direction: ltr; text-align: left; margin: 0; padding-left: 16px; font-family: 'Inter', system-ui, sans-serif; font-size: 12px; color: #ddd2c0; line-height: 1.5; }
    .lec-bullets li { margin-bottom: 4px; }
    details.w8-fold { background: var(--surface); border: 1px dashed var(--border); border-radius: var(--radius); padding: 10px 13px; }
    details.w8-fold summary { cursor: pointer; font-weight: 800; font-size: 13px; color: var(--muted); list-style: none; }
    details.w8-fold[open] summary { margin-bottom: 8px; color: var(--cream); }
    .private-pill { font-size: 10.5px; font-weight: 800; color: var(--amber); background: var(--amber-bg); border: 1px solid rgba(234,184,108,0.42); padding: 2px 8px; border-radius: 99px; white-space: nowrap; }
    """

    template = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="robots" content="noindex, nofollow, noarchive" />
  <title>ورقة إنقاذ التأهيل — خاص (4 ساعات) | pivot</title>
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>__CSS____EXTRA_CSS__</style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>ورقة إنقاذ التأهيل — خاص</h1>
          <span class="private-pill">لينك سري</span>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/rehabilitation/final">البنك الكامل</a>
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
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم أو أسبوع (W7, FIM, Berg, consanguinous...)" autocomplete="off" />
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

      <div class="sb-group">
        <div class="sb-kicker">المذاكرة الأساسية</div>
        <button class="sb-item is-active" data-filter="all" type="button"><span>أهم __TOTAL__ MCQ</span><span class="sb-count">__TOTAL__</span></button>
        <button class="sb-item sb-item-blue" data-filter="postmid" type="button"><span>بعد الميد (W7 · W8 مفاهيم)</span><span class="sb-count">__POSTMID__</span></button>
        <button class="sb-item" data-filter="pt12" type="button"><span>أسئلة د. محمد فتحي (PT12)</span><span class="sb-count">__PT12__</span></button>
        <button class="sb-item" data-filter="fixes" type="button"><span>تعديلات وأفخاخ</span><span class="sb-count">__FIXES__</span></button>
        <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">الريتن والزبدة والأرقام</div>
        <button class="sb-item sb-item-mc" data-filter="shortnote" type="button"><span>الـ Short Note بالتحشيشة</span><span class="sb-count">__SHORTNOTES__</span></button>
        <button class="sb-item sb-item-blue" data-filter="summary" type="button"><span>خطة الـ 4 ساعات + زبدة 8 محاضرات</span><span class="sb-count">8</span></button>
        <button class="sb-item sb-item-true" data-filter="numbers" type="button"><span>ورقة الأرقام (W1–W7) + الأفخاخ</span><span class="sb-count">W1–W7</span></button>
        <button class="sb-item sb-item-mc" data-filter="cards" type="button"><span>كاردات سريعة</span><span class="sb-count">__CARDS__</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">احتياطي (لو فاض وقت)</div>
        <button class="sb-item" data-filter="w8nums" type="button"><span>أرقام W8 Accessibility</span><span class="sb-count">__W8NUMS__</span></button>
      </div>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">ورقة إنقاذ مبادئ التأهيل — 4 ساعات وتدخل الامتحان</div>
        <p class="intro-sub">
          مصفّاة على مقاس الامتحان النهارده (الأربعاء 30/12 · 12:30–1:30 · أسابيع <span dir="ltr">W1–W8</span> بس، ومفيش صح وغلط ولا كلام PT11 الملغي):
          <b>__TOTAL__ سؤال MCQ</b> مترتبين بالأخطر الأول + <b>__SHORTNOTES__ أسئلة Short Note</b> بالتحشيشة + زبدة الـ 8 محاضرات + ورقة أرقام <span dir="ltr">W1–W7</span>.
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">__TOTAL__</div><div class="stat-lbl">MCQ أساسي</div></div>
          <div class="stat-box"><div class="stat-num">__SHORTNOTES__</div><div class="stat-lbl">Short Note</div></div>
          <div class="stat-box"><div class="stat-num">8</div><div class="stat-lbl">محاضرات زبدة</div></div>
          <div class="stat-box"><div class="stat-num">__CARDS__</div><div class="stat-lbl">كارت سريع</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);line-height:1.75;">
          <b>آخر تحديثات التليجرام (27–29 ديسمبر) قبل ما تذاكر:</b><br/>
          • <b>شكل الامتحان الرسمي:</b> <span dir="ltr">MCQ + Short note</span> · <b>أرقام W8 Accessibility:</b> الدكتور قال <b>مش جاية</b> (احفظ المفاهيم بس وباقي الأرقام علينا).<br/>
          • <b>تصحيح الدكتور:</b> سلايد W3 مكتوب فيها <code>unconsanguinous</code> بالغلط — الصح <b><code>Avoid consanguinous marriages</code></b>.<br/>
          • <b>سلايد جديدة على المنصة:</b> <span dir="ltr">Partially sighted = &gt;3/60 to ≤1/4</span> (ومكتوب <code>0.25%</code>) · <b>Power W/C:</b> لحالات <span dir="ltr">UE impairments</span>.
        </div>
        <div class="teaser-row teaser-row-3">
          <button class="teaser-btn t-amber" id="openShortNote" type="button">
            <span>الـ __SHORTNOTES__ أسئلة Short Note بالتحشيشة</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-blue" id="openSummary" type="button">
            <span>خطة الـ 4 ساعات وزبدة المحاضرات</span><span>افتحها ←</span>
          </button>
          <button class="teaser-btn t-green" id="openNumbers" type="button">
            <span>ورقة الأرقام (W1–W7) والأفخاخ</span><span>افتحها ←</span>
          </button>
        </div>
      </section>

      <div class="q-list" id="qList"></div>

      <div class="footer-actions">
        <button class="btn-ghost" id="resetSaved" type="button">تصفير علامات الحفظ</button>
        <button class="btn-ghost" id="scrollTop" type="button">↑ فوق</button>
      </div>
    </main>
  </div>

  <script id="payload" type="application/json">__DATA_JSON__</script>
  <script>
    (function () {
      const DATA = JSON.parse(document.getElementById('payload').textContent);
      const STORE_KEY = 'pt12_fox_rehab_rescue_v1';
      let state = { saved: {}, quiz: {}, wrongFirst: {}, mode: 'cram', filter: 'all', q: '' };
      try {
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {};
        }
      } catch (e) {}

      const expandedOpts = {};
      const flippedCard = {};
      const snRevealed = {};
      let snRecallMode = false;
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
        const total = DATA.stats.total;
        document.getElementById('savedCounter').textContent = `حفظت ${done} / ${total}`;
        document.getElementById('progFill').style.width = `${Math.round((done / total) * 100)}%`;
      }
      function badgeClass(k) {
        if (k === 'hot') return 'pill-hot';
        if (k === 'amber') return 'pill-amber';
        if (k === 'new') return 'pill-new';
        return 'pill-muted';
      }
      function matchesFilter(it) {
        const f = state.filter;
        const q = state.q.trim().toLowerCase();
        if (f === 'postmid' && !it.post_mid) return false;
        if (f === 'pt12' && !it.pt12) return false;
        if (f === 'fixes' && !it.correction) return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        const hay = (`#${it.num} ${it.num} ${it.topic} ${it.topic_label} ${it.text} ${it.options.join(' ')} ${it.hook} ${it.correction} ${it.sources.join(' ')}`).toLowerCase();
        return hay.includes(q);
      }

      function renderShortNotes() {
        const q = state.q.trim().toLowerCase();
        const out = [
          `<div class="panel-box" style="border-color:rgba(234,184,108,0.46);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
            <div class="q-head" style="margin-bottom:4px;">
              <div class="panel-title" style="color:var(--amber);margin:0;">الـ ${DATA.shortNotes.length} أسئلة Short Note بالتحشيشة بالمصري</div>
              <button type="button" class="m-act-btn" id="toggleSnRecall" style="border-color:rgba(234,184,108,0.5);">${snRecallMode ? 'إظهار كل الإجابات' : 'اختبر نفسك (اخفِ الإجابات)'}</button>
            </div>
            <p class="panel-sub" style="margin:0;">أول 5 أسئلة من <span dir="ltr">W7 · W8</span> (متامتحنّاش عليهم لسه). في وضع الإخفاء بتشوف العنوان بس وتضغط عشان تكشف الإجابة والتحشيشة.</p>
          </div>`
        ];
        for (const sn of DATA.shortNotes) {
          if (q && !(`${sn.title} ${sn.week} ${sn.mnemonic} ${sn.points.join(' ')} ${sn.tip}`).toLowerCase().includes(q)) continue;
          const hidden = snRecallMode && !snRevealed[sn.id];
          out.push(`
            <article class="sn-card">
              <div class="sn-head">
                <h3 class="sn-title">${esc(sn.title)}</h3>
                <div class="badges">
                  <span class="pill ${sn.week === 'W7' || sn.week === 'W8' ? 'pill-hot' : 'pill-amber'}">${esc(sn.week)} · ${esc(sn.priority)}</span>
                </div>
              </div>
              ${hidden
                ? `<button type="button" class="sn-hide-btn" data-snrev="${sn.id}">اكشف التحشيشة والنقط ↓</button>`
                : `<div class="sn-mnem">التحشيشة: ${esc(sn.mnemonic)}</div>
                   <ul class="sn-points">${sn.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul>
                   <div class="sn-tip">${esc(sn.tip)}</div>`
              }
            </article>
          `);
        }
        return out.join('');
      }

      function renderSummary() {
        const plan = `
          <div class="panel-box" style="border-color:rgba(142,197,252,0.42);background:linear-gradient(135deg, rgba(142,197,252,0.12), rgba(34,32,28,0.96));">
            <h2 class="panel-title" style="color:var(--blue);">خطة الـ 4 ساعات (ادخل اقفلها بدون تشتيت)</h2>
            <div class="plan-grid">
              <div class="plan-step"><div class="plan-time">الساعة 1 (0:00 – 1:00)</div><div class="plan-desc">اضرب تاب <b>بعد الميد (34 سؤال)</b> في وضع حفظ سريع + أول <b>5 أسئلة Short Note</b> (<span dir="ltr">W7 · W8</span>) بالتحشيشة.</div></div>
              <div class="plan-step"><div class="plan-time">الساعة 2 (1:00 – 2:00)</div><div class="plan-desc">خلّص باقي الـ <b>100 MCQ</b> (بالذات أول 12 سؤال بتوع PT12 وتعديل <code>consanguinous</code>).</div></div>
              <div class="plan-step"><div class="plan-time">الساعة 3 (2:00 – 3:00)</div><div class="plan-desc">بصمج باقي <b>الـ 10 Short Note</b> مع إخفاء الإجابات + اقرأ <b>ورقة الأرقام (W1–W7) والأفخاخ</b>.</div></div>
              <div class="plan-step"><div class="plan-time">آخر ساعة (3:00 – 4:00)</div><div class="plan-desc">حوّل على <b>اختبر نفسك</b> لأي سؤال لسه ما اتحفظش + لِف <b>الـ 36 كارت</b>. لو فاض وقت: بصّة سريعة على <span dir="ltr">أرقام W8 احتياطي</span>.</div></div>
            </div>
          </div>
        `;
        const q = state.q.trim().toLowerCase();
        const cards = DATA.lectures.filter(l => {
          if (!q) return true;
          return (`${l.wk} ${l.title} ${l.bullets.join(' ')}`).toLowerCase().includes(q);
        }).map(l => `
          <div class="lec-card">
            <h3><span class="pill ${(l.wk === 'W7' || l.wk === 'W8') ? 'pill-hot' : 'pill-new'}">${esc(l.wk)}</span><span>${esc(l.title)}</span></h3>
            <ul class="lec-bullets">${l.bullets.map(b => `<li>${esc(b)}</li>`).join('')}</ul>
          </div>
        `).join('');
        return plan + `<div class="lec-grid">${cards || '<div class="empty">مفيش محاضرات مطابقة للبحث.</div>'}</div>`;
      }

      function renderNumbers() {
        return `
          <div class="panel-box" style="border-color:rgba(194,208,159,0.42);background:var(--green-bg);">
            <h2 class="panel-title" style="color:var(--green);">ورقة الأرقام المطلوبة (W1 – W7 فقط)</h2>
            <p class="panel-sub" style="margin:0;">أرقام <b>W8 Accessibility</b> الدكتور قال مش جاية في الامتحان — خليتها لك مقفولة تحت كاحتياطي بس. دول الأرقام اللي علينا 100%:</p>
          </div>
          <div class="panel-box">
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead><tr><th>المحاضرة</th><th>الأرقام الأساسية</th></tr></thead>
                <tbody>
                  <tr><td><b>W1 · Appell 1990</b></td><td dir="ltr" style="text-align:right;">Bed rest loss: <b>3–4%/day</b> · Acute inpatient rehab: <b>≥3 hrs/day</b></td></tr>
                  <tr><td><b>W3 · Prevention</b></td><td dir="ltr" style="text-align:right;">Vit A (1–6 yrs): <b>6 doses q6mo</b></td></tr>
                  <tr><td><b>W3 · Visual (جديد)</b></td><td dir="ltr" style="text-align:right;">Blindness <b>&lt;3/60</b> · Partially sighted <b>&gt;3/60 to ≤1/4</b> (1m vs 4m · <b>0.25%</b> literal slide)</td></tr>
                  <tr><td><b>W3 · IQ (PT12)</b></td><td dir="ltr" style="text-align:right;"><b>≥125</b> Superior · <b>90–110</b> Avg · <b>70–89</b> Borderline · <b>52–69</b> Mild · <b>36–51</b> Moderate · <b>20–35</b> Severe · <b>&lt;20</b> Profound</td></tr>
                  <tr><td><b>W5 · Vision check</b></td><td dir="ltr" style="text-align:right;">Normal adults: <b>q2 yrs</b> · Diabetic/Glaucoma: <b>q6–12 mo</b></td></tr>
                  <tr><td><b>W5 · FIM</b></td><td dir="ltr" style="text-align:right;"><b>18 items</b> (13M: 13–91 + 5C: 5–35) · 7 levels · <b>18–126</b> · <b>72h</b> adm/DC · Bathing Mrs. M = <b>2 (40%)</b></td></tr>
                  <tr><td><b>W5 · Berg Balance</b></td><td dir="ltr" style="text-align:right;"><b>14 items</b> (0–4, max <b>56</b>) · ~20 min · <b>&lt;45</b> fall risk · True change: 4 (45–56), 5 (35–44), 7 (25–34), 5 (0–24)</td></tr>
                  <tr><td><b>W6 · Gait Fit</b></td><td dir="ltr" style="text-align:right;">P-bars: <b>4" wider · 15–20°</b> (6" ant.) · Walker/Cane: <b>15–25°</b> · Axillary: <b>2–3 fingers · 6" @ 45° · 20–30°</b> · Forearm cuff: <b>1–1.5"</b></td></tr>
                  <tr><td><b>W6 · WB% &amp; 3-pt</b></td><td dir="ltr" style="text-align:right;">TTWB <b>15–20%</b> · PWB <b>35–40%</b> · FWB <b>100%</b> · 3-pt UE load: <b>44.4–49%</b> (~2× energy)</td></tr>
                  <tr style="background:rgba(138,42,31,0.18);"><td><b>W7 · W/C Fit</b></td><td dir="ltr" style="text-align:right;">Width: trochanter <b>+2"</b> · Length: buttock→pop <b>−2"</b> (2–3 fingers) · Height: heel→pop <b>+2"</b> (90°/90°) · Armrest: olecranon <b>+1"+cushion</b> · Back: axilla <b>−4"</b> (4 fingers)</td></tr>
                  <tr style="background:rgba(138,42,31,0.18);"><td><b>W7 · W/C Types</b></td><td dir="ltr" style="text-align:right;">Heavy-duty <b>&gt;200–250 lbs</b> (up to <b>600</b>) · Amputee axle: <b>2" behind COG</b></td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">أهم 9 أفخاخ وتصحيحات (ماتقعش فيها)</h2>
            <ul class="bp-list">
              <li><b>تعديل الدكتور (29 ديسمبر · W3):</b> سلايد <code>B. FOR COMMUNITY iv</code> كاتبة <code>unconsanguinous</code> بالغلط — الصح <b><code>Avoid consanguinous marriages</code></b>.</li>
              <li><b>Mrs. M Bathing FIM (W5):</b> الملف القديم مظلّل <code>3 (Mod)</code> — الصح <b><code>2 (Max Assist)</code></b> (4/10 أجزاء = 40%).</li>
              <li><b>Berg Balance cutoff (W5):</b> ملف <code>Rehab_Hints</code> كاتب <code>&gt;45</code> بالغلط — الصح <b><code>&lt;45</code> = greater risk of falling</b>.</li>
              <li><b>IQ 20–25 &amp; PT12 Borderline/Mild (W3):</b> <code>20–25 = D (Severe 20–35)</code> · PT12 Borderline <code>70–89</code> وMild <code>52–69</code>.</li>
              <li><b>ICF Body Structure (W2):</b> <code>structure of shoulder</code> تحت <b>Body Structure</b> مش Function (الإجابة <code>A</code>).</li>
              <li><b>Type of edema (W4):</b> نوع الإيديما بيتعرف بـ <b>Palpation</b> (الإجابة <code>B</code>).</li>
              <li><b>Coordination Grade 1 (W4):</b> السلايد المحدّثة عدلت الغلطة: <code>Grade 1 = Do movement</code> (مش with difficulty).</li>
              <li><b>Wheelchair Cushion (W7):</b> الغرض <code>reduce/minimize friction</code> (مش make friction).</li>
              <li><b>Sink rim (احتياطي W8):</b> ملف الأرقام كاتب <code>35"</code> بالغلط — السلايد الأصلية <b><code>34"</code></b>.</li>
            </ul>
          </div>

          <details class="w8-fold">
            <summary>احتياطي (مقفول افتراضياً): أرقام W8 Accessibility لو حبيت تبص عليها + اضغط لفتحها</summary>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <tbody>
                  <tr><td><b>Ramps</b></td><td dir="ltr" style="text-align:right;">Slope <b>1:12</b> · Width <b>≥36"</b> · Landing <b>≥60" (5×5 ft)</b> · Handrails if rise <b>&gt;6"</b> or len <b>&gt;72"</b> · Cross <b>&lt;1:50</b> · Threshold <b>3/4"</b> sliding / <b>1/2"</b> other</td></tr>
                  <tr><td><b>Doors &amp; Stairs</b></td><td dir="ltr" style="text-align:right;">Door <b>≥32" W × ≥80" H</b> | Tread <b>≥11"</b> · Nosing <b>≤1½"</b> · Underside <b>≥60°</b> · Handrail ext. <b>12"</b> · Riser diff <b>1/8"</b></td></tr>
                  <tr><td><b>Elevator / Toilet / Sink</b></td><td dir="ltr" style="text-align:right;">Call <b>42"</b> · Lantern <b>≥72"</b> · Reopen <b>5" &amp; 29"</b> · Controls <b>54" side / 48" front</b> · Car <b>54"×80"</b> | Toilet <b>17–19"</b> · Grab bars <b>36" REAR / 42" SIDE</b> | Sink rim <b>≤34"</b> · Knee <b>≥29"</b> · Bowl <b>≥27"</b> · Depth <b>≤6½"</b></td></tr>
                </tbody>
              </table>
            </div>
          </details>
        `;
      }

      function renderCards() {
        const q = state.q.trim().toLowerCase();
        const cats = ['all', 'أخطاء الفايلات', 'مقاسات Wheelchair', 'Gait و FIM و Berg', 'Team و Disability', 'أرقام Accessibility'];
        const ordered = cardOrder.map(i => DATA.flashcards[i]);
        const pool = ordered.filter(c => {
          if (cardCat !== 'all' && c.cat !== cardCat) return false;
          if (q && !(`${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`).toLowerCase().includes(q)) return false;
          return true;
        });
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
            <div class="mc-subpills">
              ${cats.map(cat => `<button type="button" class="mc-sub${cardCat === cat ? ' is-active' : ''}" data-ccat="${esc(cat)}">${cat === 'all' ? 'الكل' : esc(cat)}</button>`).join('')}
            </div>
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

      function renderQuestionCards(pool, isBackup) {
        const out = [];
        if (isBackup) {
          out.push(`
            <div class="panel-box" style="border-color:rgba(251,230,206,0.2);background:rgba(255,255,255,0.03);">
              <div class="panel-title">أرقام W8 Accessibility (احتياطي — ${pool.length} سؤال)</div>
              <p class="panel-sub" style="margin:0;">أكتر من طالب أكد إن الدكتور قال أرقام آخر محاضرة مش جاية في الامتحان. لو فاض معاك 10 دقايق في الآخر بص عليهم بسرعة.</p>
            </div>
          `);
        }
        if (state.mode === 'quiz') {
          let qAnswered = 0, qRight = 0;
          for (const it of pool) {
            const pk = state.quiz[it.uid];
            if (pk !== undefined) { qAnswered++; if (pk === it.correctIndex) qRight++; }
          }
          out.push(`
            <div class="quiz-bar">
              <span class="quiz-score">نتيجتك: ${qRight} صح من ${qAnswered} (إجمالي ${pool.length})</span>
              <button type="button" class="quiz-reset-btn" data-quizreset="1">↻ إعادة الاختبار</button>
            </div>
          `);
        }
        const q = state.q.trim().toLowerCase();
        for (const it of pool) {
          if (!isBackup && !matchesFilter(it)) continue;
          if (isBackup && q && !(`${it.num} ${it.text} ${it.options.join(' ')} ${it.hook} ${it.sources.join(' ')}`).toLowerCase().includes(q)) continue;
          const isSaved = !!state.saved[it.uid];
          const rightText = it.options[it.correctIndex];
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
          out.push(`
            <article class="q-card${isSaved ? ' is-saved' : ''}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill" dir="ltr">#${it.num}</span>
                  <span class="pill ${badgeClass(it.badge_kind)}">${esc(it.prob_label)}</span>
                  <span class="pill pill-muted">${esc(it.topic_label)}</span>
                  ${it.correction ? '<span class="pill pill-fix">تعديل</span>' : ''}
                </div>
                <button class="save-btn${isSaved ? ' is-saved' : ''}" type="button" data-save="${it.uid}">${isSaved ? '✓ حفظته' : 'احفظه'}</button>
              </div>
              <div class="src-line">${esc(it.sources.join(' · '))}</div>
              <div class="q-text">${esc(it.text)}</div>
              ${bodyHtml}
            </article>
          `);
        }
        return out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
      }

      function render() {
        const list = document.getElementById('qList');
        if (state.filter === 'shortnote') { list.innerHTML = renderShortNotes(); updateProgress(); return; }
        if (state.filter === 'summary') { list.innerHTML = renderSummary(); updateProgress(); return; }
        if (state.filter === 'numbers') { list.innerHTML = renderNumbers(); updateProgress(); return; }
        if (state.filter === 'cards') { list.innerHTML = renderCards(); updateProgress(); return; }
        if (state.filter === 'w8nums') { list.innerHTML = renderQuestionCards(DATA.w8Nums, true); updateProgress(); return; }
        list.innerHTML = renderQuestionCards(DATA.items, false);
        updateProgress();
      }

      function setDrawer(open) {
        document.getElementById('filtersStrip').classList.toggle('is-open', open);
        document.getElementById('drawerScrim').classList.toggle('is-open', open);
      }
      function selectFilter(f) {
        document.querySelectorAll('.sb-item').forEach(c => c.classList.toggle('is-active', c.dataset.filter === f));
        state.filter = f;
        setDrawer(false);
        render();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      document.getElementById('modeCram').addEventListener('click', () => {
        state.mode = 'cram';
        document.getElementById('modeCram').classList.add('is-active');
        document.getElementById('modeQuiz').classList.remove('is-active');
        render();
      });
      document.getElementById('modeQuiz').addEventListener('click', () => {
        state.mode = 'quiz';
        document.getElementById('modeQuiz').classList.add('is-active');
        document.getElementById('modeCram').classList.remove('is-active');
        render();
      });
      document.getElementById('searchInput').addEventListener('input', (e) => { state.q = e.target.value; render(); });
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {
        const btn = e.target.closest('.sb-item');
        if (btn) selectFilter(btn.dataset.filter);
      });
      document.getElementById('openShortNote').addEventListener('click', () => selectFilter('shortnote'));
      document.getElementById('openSummary').addEventListener('click', () => selectFilter('summary'));
      document.getElementById('openNumbers').addEventListener('click', () => selectFilter('numbers'));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
      document.getElementById('resetSaved').addEventListener('click', () => {
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {}; state.quiz = {}; state.wrongFirst = {}; persist(); render();
      });

      document.getElementById('qList').addEventListener('click', (e) => {
        const snTog = e.target.closest('#toggleSnRecall');
        if (snTog) { snRecallMode = !snRecallMode; Object.keys(snRevealed).forEach(k => delete snRevealed[k]); render(); return; }
        const snRev = e.target.closest('[data-snrev]');
        if (snRev) { snRevealed[snRev.dataset.snrev] = true; render(); return; }

        const save = e.target.closest('[data-save]');
        if (save) {
          const id = save.dataset.save;
          if (state.saved[id]) delete state.saved[id]; else state.saved[id] = 1;
          persist(); render(); return;
        }
        const exp = e.target.closest('[data-exp]');
        if (exp) { expandedOpts[exp.dataset.exp] = !expandedOpts[exp.dataset.exp]; render(); return; }
        const pick = e.target.closest('[data-pick]');
        if (pick) {
          const parts = pick.dataset.pick.split(':');
          const id = parts[0]; const idx = Number(parts[1]);
          const item = DATA.items.find(x => x.uid === id) || DATA.w8Nums.find(x => x.uid === id);
          const isFirst = state.quiz[id] === undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {
            if (idx === item.correctIndex && isFirst) {
              state.saved[id] = 1; persist();
            } else if (idx !== item.correctIndex && isFirst) {
              state.wrongFirst[id] = 1;
            }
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
          for (let i = cardOrder.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = cardOrder[i]; cardOrder[i] = cardOrder[j]; cardOrder[j] = tmp;
          }
          cardIdx = 0; render(); return;
        }
        const cnav = e.target.closest('[data-cnav]');
        if (cnav) {
          const q = state.q.trim().toLowerCase();
          const poolLen = DATA.flashcards.filter(c => {
            if (cardCat !== 'all' && c.cat !== cardCat) return false;
            if (q && !(`${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`).toLowerCase().includes(q)) return false;
            return true;
          }).length || 1;
          cardIdx = (cardIdx + Number(cnav.dataset.cnav) + poolLen) % poolLen;
          render(); return;
        }
        const cflip = e.target.closest('[data-cflip]');
        if (cflip) {
          const id = cflip.dataset.cflip;
          flippedCard[id] = !flippedCard[id];
          render();
        }
      });

      render();
    })();
  </script>
</body>
</html>
"""

    replacements = {
        '__CSS__': css,
        '__EXTRA_CSS__': extra_css,
        '__DATA_JSON__': data_json,
        '__TOTAL__': str(stats['total']),
        '__POSTMID__': str(stats['postMid']),
        '__PT12__': str(stats['pt12']),
        '__FIXES__': str(stats['fixes']),
        '__SHORTNOTES__': str(stats['shortNotes']),
        '__CARDS__': str(stats['cards']),
        '__W8NUMS__': str(stats['w8Nums']),
    }
    html = template
    for k, v in replacements.items():
        html = html.replace(k, v)
    return html


def assert_privacy():
    with open(SEARCH_INDEX, 'r', encoding='utf-8') as f:
        sidx_txt = f.read()
    with open(CATALOG_TS, 'r', encoding='utf-8') as f:
        cat_txt = f.read()
    assert 'fox-' not in sidx_txt, 'PRIVACY FAIL: fox- found in search-index.json!'
    assert 'fox-' not in cat_txt, 'PRIVACY FAIL: fox- found in catalog.ts!'


def main():
    core_items, w8_num_items, flashcards = build_datasets()
    assert len(core_items) == 100, f'Expected 100 core MCQs, got {len(core_items)}'
    assert all(x['kind'] == 'mcq' for x in core_items), 'Non-MCQ found in core_items!'
    assert len(w8_num_items) == 12, f'Expected 12 W8-num backup MCQs, got {len(w8_num_items)}'
    assert len(SHORT_NOTES) == 10, f'Expected 10 Short Notes, got {len(SHORT_NOTES)}'
    assert len(flashcards) == 36, f'Expected 36 flashcards, got {len(flashcards)}'

    css = extract_css()
    html = render_html(core_items, w8_num_items, flashcards, css)
    assert 'noindex, nofollow, noarchive' in html, 'Missing noindex meta tag!'

    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)

    assert_privacy()
    print(f'Wrote {OUT_HTML} ({len(html)} bytes)')
    print(json.dumps({
        'core_mcq': len(core_items),
        'post_mid': sum(1 for x in core_items if x['post_mid']),
        'pt12': sum(1 for x in core_items if x['pt12']),
        'fixes': sum(1 for x in core_items if x['correction']),
        'w8_nums_backup': len(w8_num_items),
        'short_notes': len(SHORT_NOTES),
        'flashcards': len(flashcards),
        'privacy_check': '0 fox- hits in search-index.json & catalog.ts',
    }, ensure_ascii=False))


if __name__ == '__main__':
    main()
