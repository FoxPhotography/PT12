# -*- coding: utf-8 -*-
"""
Builds the dedicated PUBLIC Therapeutic Exercises II Full Curriculum Lectures page:
  Output: public/data/exams/year-3__therapeutic-exercise__lectures.json
  Route:  /year-3/therapeutic-exercise/lectures

Contains ALL 12 curriculum lectures cleanly (NO midterm quiz/predicted clutter):
  - l1..l6: Cloned from midterm.json with fresh 'therexlec-' IDs + PT11/PT12 errata callouts
  - l7: Scoliosis (06-kyphosis-scoliosis-slides.pdf p28-76 + Summary + p31 vs p32 SAME-side erratum)
  - l8: Core Stabilization (Core Summary + SIJ/Piriformis PDF p23-28)
  - l9: McKenzie Method / MDT (McKenzie Summary)
  - l10: Sacroiliac Joint (SIJ) Dysfunction (DOC-20261207-WA0027 + SIJ PDF + 72p deck)
  - l11: Piriformis Muscle Syndrome (Book Ch 4 + 72p deck + FAIR = ADduction erratum)
  - l12: Mulligan for Peripheral Joints (Book Ch 7 + mulligan peripheral.pdf; TMJ excluded)

Also refreshes public/data/search-index.json for /lectures, /final, /final-pt11
while keeping /midterm, /sections, /oral untouched and asserting 0 'fox-' entries.
"""

import copy
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
MIDTERM_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__therapeutic-exercise__midterm.json')
LECTURES_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__therapeutic-exercise__lectures.json')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')


def reid_section(sec, prefix='therexlec-'):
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


def mk_q(qid, num, text, options, correct, exp=''):
    return {
        'id': qid,
        'num': num,
        'text': text,
        'options': options,
        'correctIndex': correct,
        'explanation': exp,
    }


def build_l7_scoliosis():
    return {
        'id': 'l7',
        'label': 'Lec 7 — Scoliosis (التصنيف، التقييم، Cobb & العلاج)',
        'shortLabel': 'Scoliosis',
        'icon': '🦴',
        'source': 'المصدر: 06-kyphosis-scoliosis-slides.pdf (p28–76) + Kyphosis & Scoliosis Summary + تصحيح PT11',
        'summaryCards': [
            {
                'id': 'therexlec-l7-c1',
                'title': '1. Definition & Naming (Dextro vs Levo)',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Scoliosis</b> (Greek = curvature): complex 3D <b>lateral + rotational</b> curvature of the spine in the <b>coronal (frontal) plane</b> (C or S curve on PA/AP view).</li>'
                     '<li>Named by <b>location</b> (thoracic, thoracolumbar, lumbar, double major) + <b>side of convexity</b>:</li>'
                     '<li><b>Dextroscoliosis:</b> convexity to the <b>RIGHT</b>. · <b>Levoscoliosis:</b> convexity to the <b>LEFT</b>.</li>'
                     '</ul>'},
                    {'kind': 'callout', 'html': '<b>ملحوظة PT12:</b> نص سلايد p31 مكتوب فيه إن الـ rib prominence على الـ <i>opposite side</i> وده غلط. رسمة السلايد اللي جنبها (<b>p32</b>) كاتبة <i>"rib pushed posteriorly — <b>Convex side</b>"</i> وPT11 أكدوا إن الصح <b>same / convex side</b>. والـ spinous process بيروح ناحية الـ concave.'},
                ],
            },
            {
                'id': 'therexlec-l7-c2',
                'title': '2. Postural (Functional) vs Structural Scoliosis',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Feature', 'Postural (Non-structural)', 'Structural'], 'rows': [
                        ['Cause', 'Secondary/compensatory outside spine (short leg / LLD, hip contracture → pelvic tilt, muscle spasm @ prolapsed disc)', 'Bony abnormality + fixed vertebral rotation (80% idiopathic, 20% known causes)'],
                        ['Reversibility', '<b>Flexible / reversible</b> — disappears with sitting or change in posture', '<b>Fixed / irreversible</b> — persists when sitting or bending'],
                        ["Adam's Forward Bend", 'Symmetrical (no rib hump)', '<b>Asymmetrical rib hump</b> (on convex / same side)'],
                    ]},
                    {'kind': 'html', 'html': '<p><b>Etiologic tree (p37 &amp; p41):</b></p><ul>'
                     '<li><b>Idiopathic (80%):</b> Infantile (&lt;3 yrs) · Juvenile (4–9 yrs) · Adolescent (&gt;10 yrs, <b>most common</b>).</li>'
                     '<li><b>Known causes (20%):</b> Osteopathic (congenital: <b>hemivertebra, wedge vertebra</b> — NOT neuromuscular!) · Neuropathic (CP, myelomeningocele, SCI, polio) · Myopathic (DMD, nemaline) · Tumors (osteoma, osteoblastoma, neurofibroma) · LLD / Neurofibromatosis.</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l7-c3',
                'title': '3. Patterns of Idiopathic Scoliosis (أرقام الامتحانات)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Pattern', 'Gender', 'Convexity', 'Key Features'], 'rows': [
                        ['Infantile thoracic (<3y)', '60% Male', '90% LEFT', 'Ipsilateral plagiocephaly; may resolve or progress'],
                        ['Adolescent thoracic (>10y)', '90% Female', '90% RIGHT', 'Most common; rib rotation exaggerates deformity; 50% >70°'],
                        ['Thoracolumbar', 'Slightly > Female', 'Slightly > Right', 'Mid-way between thoracic & lumbar'],
                        ['Lumbar', 'More Female', '80% LEFT', 'One hip prominent, NO ribs to accentuate → late dx, backache in adults'],
                        ['Combined (double)', '—', 'One each way', 'Well-balanced; clinically slight even if radiologically severe'],
                    ]},
                ],
            },
            {
                'id': 'therexlec-l7-c4',
                'title': "4. Clinical Features, Examination, Cobb's Angle & Scoliometer",
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Signs:</b> uneven shoulders &amp; hips, prominent scapula, unequal arm–trunk gaps, clothes hang unevenly, rib hump, slow nerve action / pain in adulthood.</li>'
                     '<li><b>Physical exam screening (p46):</b> skin for <b>café-au-lait spots</b> (neurofibromatosis), feet for <b>cavovarus</b>, abdominal reflexes, tone (spasticity), gait, back for <b>spina bifida</b>, + <b>Adam\'s Forward Bend Test</b> (confirms rib hump → order X-ray).</li>'
                     '<li><b>X-ray view:</b> <b>PA / AP view</b> ("scolie") — <i>NOT lateral!</i></li>'
                     '<li><b>Cobb\'s angle:</b> <b>Apical vertebra</b> = most displaced &amp; rotated, least tilted endplate. <b>End/transitional vertebrae</b> = superior &amp; inferior, least rotated, <b>maximally tilted</b> endplate. <b>&gt; 10° = scoliosis</b>.</li>'
                     '<li><b>Scoliometer:</b> <b>7° on scoliometer ≈ 20° Cobb angle</b> · &gt;10° suggests severe scoliosis.</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l7-c5',
                'title': '5. Conservative vs Surgical Treatment (Schroth · SEAS · Klapp · Bracing)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Cobb Angle', 'Management (p58–59, p72)'], 'rows': [
                        ['< 30° (mature) / < 20°', 'Observation + <b>exercises only</b> (re-examined, photographed &amp; X-rayed every 4 months)'],
                        ['20°–30° &amp; progressive', '<b>Bracing</b> (<b>Milwaukee</b> or <b>Boston</b> brace, up to 23 h/day) + exercises (brace alone = ineffective!)'],
                        ['> 30° &amp; progressive', '<b>Surgical treatment:</b> spinal fusion (<b>arthrodesis</b>) with steel rods, screws &amp; bone grafts + post-op rehab'],
                    ]},
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Schroth Method (3D):</b> <b>de-rotate, elongate, stabilize</b> the spine in 3D; restore muscular symmetry; <b>breathe into the CONCAVE side</b>; postural awareness.</li>'
                     '<li><b>SEAS (ISICO):</b> <b>Active Self-Correction (ASC)</b> + stabilization (neuromotor control, proprioception, balance) + cognitive-behavioral parent involvement.</li>'
                     '<li><b>Klapp Exercises:</b> stretch &amp; strengthen back muscles. (Rule: <b>Strengthen CONVEX side</b>, <b>Stretch CONCAVE side</b>!).</li>'
                     '<li><b>Backpack prevention (p39):</b> wide straps on BOTH shoulders, load <b>≤ 15% body weight</b>.</li>'
                     '</ul>'},
                ],
            },
        ],
        'mcqGroups': [{'title': 'Scoliosis — 10 أسئلة', 'questions': [
            mk_q('therexlec-l7-q1', 1, 'In thoracic scoliosis, rib prominence occurs on which side of the curve?', ['Same (convex) side', 'Opposite (concave) side', 'Anterior only', 'Neither side'], 0, 'رسمة السلايد p32 و PT11 أكدوا إن الـ rib hump على الـ convex/same side (تصحيح نص p31!).'),
            mk_q('therexlec-l7-q2', 2, 'Dextroscoliosis refers to a spinal curvature with convexity toward the:', ['Right side', 'Left side', 'Anterior side', 'Posterior side'], 0),
            mk_q('therexlec-l7-q3', 3, 'Which statement describes postural (non-structural) scoliosis?', ['Accompanied by fixed vertebral rotation', 'Disappears with sitting and is secondary to a condition outside the spine', 'Treated primarily by spinal fusion', 'Shows a fixed rib hump on Adam test'], 1),
            mk_q('therexlec-l7-q4', 4, 'Neuromuscular causes of scoliosis include all EXCEPT:', ['Hemivertebra', 'Cerebral palsy', 'Duchenne muscular dystrophy', 'Neurofibromatosis'], 0, 'Hemivertebra = congenital / osteopathic.'),
            mk_q('therexlec-l7-q5', 5, 'Adolescent idiopathic thoracic scoliosis is most commonly:', ['60% male, convex left', '90% female, convex right', '90% male, convex right', '80% female, convex left'], 1),
            mk_q('therexlec-l7-q6', 6, '7 degrees on the Scoliometer correlates approximately with a Cobb angle of:', ['10°', '20°', '35°', '45°'], 1),
            mk_q('therexlec-l7-q7', 7, "In Cobb's angle measurement, the apical vertebra is:", ['Most superior vertebra', 'Most displaced & rotated with least tilted endplate', 'Least rotated with maximally tilted endplate', 'Always L4'], 1),
            mk_q('therexlec-l7-q8', 8, 'The Schroth method emphasizes breathing into which side of the body?', ['Convex side', 'Concave side', 'Anterior chest only', 'Abdominal cavity only'], 1),
            mk_q('therexlec-l7-q9', 9, 'In right scoliosis, muscles should be:', ['Strengthened on right (convex) & stretched on left (concave)', 'Stretched on right & strengthened on left', 'Stretched bilaterally only', 'Immobilized'], 0),
            mk_q('therexlec-l7-q10', 10, 'Café-au-lait skin spots during scoliosis screening suggest:', ['Spina bifida', 'Neurofibromatosis', 'Osteoma', 'Scheuermann disease'], 1),
        ]}],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'therexlec-l7-f1', 'category': 'Scoliosis', 'front': 'Rib hump in thoracic scoliosis: same or opposite?', 'backHtml': '<b>SAME (Convex) side!</b> (Slide p32 &amp; PT11 — corrects p31 typo).'},
            {'id': 'therexlec-l7-f2', 'category': 'Scoliosis', 'front': 'Scoliometer 7° ≈ ?', 'backHtml': '<b>20° Cobb angle</b> (>10° scoliometer = severe).'},
            {'id': 'therexlec-l7-f3', 'category': 'Scoliosis', 'front': 'Infantile vs Adolescent thoracic vs Lumbar?', 'backHtml': 'Infantile: <b>60% M, 90% L</b> · Adolescent: <b>90% F, 90% R</b> · Lumbar: <b>80% L</b>.'},
            {'id': 'therexlec-l7-f4', 'category': 'Scoliosis', 'front': 'Schroth breathing side?', 'backHtml': '<b>Concave side</b> (3D: de-rotate, elongate, stabilize).'},
            {'id': 'therexlec-l7-f5', 'category': 'Scoliosis', 'front': 'SEAS stands for?', 'backHtml': '<b>Scientific Exercises Approach to Scoliosis</b> (ISICO — Active Self-Correction).'},
        ],
        'simulatorEnabled': False,
    }


def build_l8_core():
    return {
        'id': 'l8',
        'label': 'Lec 8 — Core Stabilization (Inner vs Outer · Tests · 3 Steps)',
        'shortLabel': 'Core Stability',
        'icon': '🛡️',
        'source': 'المصدر: Core Stabilization Summary + sacroiliac and Piriformis PDF (p23–28) + PT11 Written · ملاحظة PT12: ملف core muscle stabilization.pptx واحد بس هو اللي معانا في الفاينل',
        'summaryCards': [
            {
                'id': 'therexlec-l8-c1',
                'title': '1. Definition & Inner vs Outer Core Cylinder',
                'nodes': [
                    {'kind': 'html', 'html': '<p><b>Core (Lumbo-pelvic-hip complex):</b> ability to control trunk position &amp; motion over pelvis/legs to optimize force production, transfer, and control — <i>"proximal stability for distal mobility."</i></p>'},
                    {'kind': 'compare', 'title': '', 'headers': ['Division', 'Muscles', 'Primary Role'], 'rows': [
                        ['Inner Core (Local / Postural)', '<b>Diaphragm</b> (TOP) · <b>Pelvic floor</b> (BOTTOM) · <b>TVA</b> (front/sides) · <b>Multifidus</b> (back)', 'Segmental stability, IAP, prevents shear. Often neglected because invisible!'],
                        ['Outer Core (Global / Dynamic)', 'Int./Ext. obliques · Rectus abdominis · Erector spinae · Gluteals · Latissimus dorsi', 'Movement, torque, momentum transfer (<b>PT11 exact answer: Global dynamic!</b>)'],
                    ]},
                ],
            },
            {
                'id': 'therexlec-l8-c2',
                'title': '2. Six Functions of the Core (سؤال ريتن في PT11)',
                'nodes': [
                    {'kind': 'html', 'html': '<ol>'
                     '<li>Maintains <b>length-tension relationships</b> &amp; force couples.</li>'
                     '<li>Optimizes <b>arthrokinematics</b>.</li>'
                     '<li>Provides <b>shock absorption</b>.</li>'
                     '<li>Enables efficient <b>force transfer</b> (acceleration / deceleration).</li>'
                     '<li>Stabilizes <b>thorax &amp; pelvis</b> during dynamic movement.</li>'
                     '<li>Assists in <b>respiration, continence, childbirth (Valsalva)</b>.</li>'
                     '</ol>'},
                ],
            },
            {
                'id': 'therexlec-l8-c3',
                'title': '3. Core Assessment Tests (6 Tests)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Test', 'Muscle / Structure', 'Positive / Procedure'], 'rows': [
                        ['Prone Instability Test', 'General spinal stability', 'Pain reduced when legs supported / trunk lifted'],
                        ['Biering-Sorenson Test', 'Erector spinae endurance', 'Prone, hold trunk extended off table'],
                        ['Side Bridge Endurance', 'QL &amp; obliques', 'Side plank hold time'],
                        ['Leg Lowering Test', 'Lower abdominals', 'Supine, lower straight legs controlling neutral spine'],
                        ['Curl-Up Test', 'Rectus abdominis', 'Curl-up without hip flexor dominance'],
                        ['Modified Trendelenburg', 'Gluteus medius', 'Single-leg squat, observe pelvic drop'],
                    ]},
                ],
            },
            {
                'id': 'therexlec-l8-c4',
                'title': '4. 3 Rehabilitation Steps + TVA / Multifidus / Pelvic Floor Training',
                'nodes': [
                    {'kind': 'html', 'html': '<ol>'
                     '<li><b>Step 1 — Motor Skill Learning:</b> isolate &amp; activate inner core (TVA, Multifidus, Pelvic floor).</li>'
                     '<li><b>Step 2 — Strengthening &amp; Endurance:</b> progressive resistance (TVA Levels 1–5 · Multifidus Levels 1–7).</li>'
                     '<li><b>Step 3 — Functional Integration:</b> ADL &amp; sport-specific (<i>"Brace before you move"</i>).</li>'
                     '</ol><ul>'
                     '<li><b>TVA isolation errors to AVOID:</b> anterior/posterior pelvic tilt, rib cage depression, bulging, breath holding (apnea)!</li>'
                     '<li><b>TVA reps:</b> 10 s hold × 3 sets of 10. · <b>Pelvic floor (Kegel):</b> 3 s hold/relax × 10–15 reps.</li>'
                     '<li><b>Multifidus palpation:</b> beside spinous process ("gutter"); slow firm swelling without moving spine/hip.</li>'
                     '</ul>'},
                ],
            },
        ],
        'mcqGroups': [{'title': 'Core Stabilization — 8 أسئلة', 'questions': [
            mk_q('therexlec-l8-q1', 1, 'The top of the inner core cylinder is formed by the:', ['Multifidus', 'Pelvic floor', 'Diaphragm', 'TVA'], 2),
            mk_q('therexlec-l8-q2', 2, 'The outer core muscles are classified as:', ['Local postural stabilizers', 'Global dynamic stabilizers', 'Deep segmental stabilizers', 'Respiratory only'], 1),
            mk_q('therexlec-l8-q3', 3, 'The FIRST step in core rehabilitation is:', ['Functional progression', 'Strength and endurance', 'Motor skill learning (isolation & activation)', 'Plyometric sports drills'], 2),
            mk_q('therexlec-l8-q4', 4, 'During TVA isolation, avoid all EXCEPT:', ['Anterior pelvic tilt', 'Rib depression', 'Posterior pelvic tilt', 'Isolating and activating the muscle first'], 3),
            mk_q('therexlec-l8-q5', 5, 'Biering-Sorenson test assesses endurance of the:', ['Rectus abdominis', 'Erector spinae', 'Gluteus medius', 'Quadratus lumborum'], 1),
            mk_q('therexlec-l8-q6', 6, 'Side bridge endurance primarily tests:', ['QL and obliques', 'Rectus abdominis', 'Hip flexors', 'Pelvic floor'], 0),
            mk_q('therexlec-l8-q7', 7, 'Which test assesses gluteus medius control?', ['Leg lowering test', 'Modified Trendelenburg', 'Curl-up test', 'Prone instability test'], 1),
            mk_q('therexlec-l8-q8', 8, 'TVA training hold duration and volume are typically:', ['10 s hold, 3 sets of 10', '60 s hold, 1 rep', '1 s hold, 50 reps', '5 min continuous'], 0),
        ]}],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'therexlec-l8-f1', 'category': 'Core', 'front': '4 Inner core muscles (Cylinder)?', 'backHtml': '<b>Diaphragm</b> (top) · <b>Pelvic floor</b> (bottom) · <b>TVA</b> · <b>Multifidus</b>.'},
            {'id': 'therexlec-l8-f2', 'category': 'Core', 'front': '3 Steps of Core Rehab?', 'backHtml': '1. <b>Motor skill learning</b> → 2. <b>Strength &amp; endurance</b> → 3. <b>Functional integration</b>.'},
            {'id': 'therexlec-l8-f3', 'category': 'Core', 'front': '6 Core Functions (PT11)?', 'backHtml': 'Length-tension · Arthrokinematics · Shock absorption · Force transfer · Stabilize thorax/pelvis · Respiration/continence/Valsalva.'},
            {'id': 'therexlec-l8-f4', 'category': 'Core', 'front': 'TVA isolation: what to avoid?', 'backHtml': 'Bulging · Rib depression · Ant./Post. pelvic tilt · Breath holding.'},
            {'id': 'therexlec-l8-f5', 'category': 'Core', 'front': 'Outer core role?', 'backHtml': '<b>Global dynamic</b> stabilizers (movement &amp; torque).'},
        ],
        'simulatorEnabled': False,
    }


def build_l9_mckenzie():
    return {
        'id': 'l9',
        'label': 'Lec 9 — McKenzie Method (MDT: Syndromes & Exercises)',
        'shortLabel': 'McKenzie MDT',
        'icon': '🔄',
        'source': 'المصدر: Mckenzie Method Summary + PT10/PT11 Tables',
        'summaryCards': [
            {
                'id': 'therexlec-l9-c1',
                'title': '1. Key MDT Terms & 4 Steps',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li>Founder: <b>Robin McKenzie</b> (late 1950s; formalized 1981). Active patient involvement &amp; self-treatment.</li>'
                     '<li><b>Centralization:</b> pain moves <b>distal → proximal</b> (GOOD prognosis — continue!).</li>'
                     '<li><b>Peripheralization:</b> pain spreads <b>proximal → distal</b> (BAD — stop / change direction!).</li>'
                     '<li><b>Directional Preference (DP):</b> repeated movement or sustained position that reduces, centralizes, or abolishes symptoms (hallmark of Derangement!).</li>'
                     '<li><b>4 Steps:</b> 1. Assessment → 2. Classification → 3. Treatment (DP) → 4. Prevention.</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l9-c2',
                'title': '2. Postural vs Dysfunction vs Derangement (جدول مهم)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Feature', 'Postural', 'Dysfunction', 'Derangement'], 'rows': [
                        ['Cause', 'Prolonged end-range static loading (normal tissue)', 'Adaptive shortening / scarring (<b>&gt;8–12 wks</b>)', 'Internal displacement of nucleus pulposus (most common)'],
                        ['Pain Pattern', 'Static only; disappears on moving; <b>NO pain w/ movement</b>', 'Intermittent; ONLY at <b>end-range of restricted movement</b>', 'Variable; constant/intermittent; may centralize/peripheralize'],
                        ['Directional Preference', 'Absent', 'Absent', '<b>PRESENT (Hallmark!)</b>'],
                        ['Treatment', 'Posture correction &amp; education, restore lordosis', 'Repeated movements <b>INTO direction of dysfunction</b> (to remodel tissue)', 'Repeated movements in <b>preferred direction</b> (often extension)'],
                    ]},
                    {'kind': 'html', 'html': '<p><b>Derangement subtypes:</b> <b>Reducible</b> (shows DP → centralizes) vs <b>Irreducible</b> (NO permanent change with any strategy). · <b>D1</b> = central L4/L5 no deformity · <b>D2</b> = central L4/L5 ± buttock/thigh + <b>lumbar kyphosis</b>.</p><p><b>تأكيد د. ياسمين (PT12):</b> الـ Thoracic kyphosis والـ Lordosis تحت <b>Postural syndrome</b> (#53 = A).</p>'},
                ],
            },
            {
                'id': 'therexlec-l9-c3',
                'title': '3. Force Progression & 7 Back Exercises',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Force progression:</b> 1. Static (mid→end) → 2. Dynamic (mid→end) → 3. Clinician-generated (overpressure → mobilization → manipulation).</li>'
                     '<li><b>Extension (1–4):</b> Prone lying (5–10 min, 6–8×/d) · Sphinx (elbows) · Extension in lying / press-up (10 reps, 6–8×/d) · Extension in standing (10 reps).</li>'
                     '<li><b>Flexion (5–7):</b> Lying (6–8 reps, 3–4×/d) · Sitting (5–6 reps) · Standing (7 reps).</li>'
                     '<li><b>Rx rule:</b> 10 reps every 2 hours; central pain acceptable, peripheral pain NOT! Reassess in <b>24–48 hrs</b>.</li>'
                     '<li><b>By posture:</b> Kyphotic antalgia → extension | Acute coronal antalgia → lateral shift/side glide then extension | Acute lordotic antalgia → flexion.</li>'
                     '</ul>'},
                ],
            },
        ],
        'mcqGroups': [{'title': 'McKenzie MDT — 8 أسئلة', 'questions': [
            mk_q('therexlec-l9-q1', 1, 'Pain moving from distal limb toward the midline of the spine is:', ['Peripheralization', 'Centralization', 'Dysfunction', 'Irreducible derangement'], 1),
            mk_q('therexlec-l9-q2', 2, 'Which syndrome has NO pain during movement and only hurts in prolonged static postures?', ['Derangement', 'Dysfunction', 'Postural', 'Other'], 2),
            mk_q('therexlec-l9-q3', 3, 'Adaptive shortening/scarring (>8–12 weeks) with end-range pain defines:', ['Postural syndrome', 'Dysfunction syndrome', 'Reducible derangement', 'Radiculopathy'], 1),
            mk_q('therexlec-l9-q4', 4, 'Dysfunction syndrome is treated with repeated movements:', ['Into the direction of dysfunction (restriction)', 'Opposite to the restriction only', 'Immobilization only', 'Surgery'], 0),
            mk_q('therexlec-l9-q5', 5, 'Directional preference is the hallmark of:', ['Postural syndrome', 'Dysfunction syndrome', 'Derangement syndrome', 'Non-mechanical pain'], 2),
            mk_q('therexlec-l9-q6', 6, 'An irreducible derangement means:', ['Pain centralizes quickly', 'No movement strategy produces permanent symptom change', 'Normal soft tissue loading', 'Caused by tight hamstrings'], 1),
            mk_q('therexlec-l9-q7', 7, 'Standard McKenzie prescription is typically:', ['10 reps every 2 hours', '1 rep once a week', '100 reps every morning', 'Only isometric holds'], 0),
            mk_q('therexlec-l9-q8', 8, 'For acute lordotic antalgia (hyperlordosis), McKenzie uses:', ['Flexion principle', 'Extension principle', 'Rotation only', 'Traction only'], 0),
        ]}],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'therexlec-l9-f1', 'category': 'McKenzie', 'front': 'Centralization vs Peripheralization?', 'backHtml': 'Centralization: distal→proximal (<b>GOOD</b>). Peripheralization: proximal→distal (<b>STOP!</b>).'},
            {'id': 'therexlec-l9-f2', 'category': 'McKenzie', 'front': '8–12 weeks end-range pain?', 'backHtml': '<b>Dysfunction syndrome</b> (remodel tissue → move INTO restriction).'},
            {'id': 'therexlec-l9-f3', 'category': 'McKenzie', 'front': 'Static posture pain only, no pain w/ movement?', 'backHtml': '<b>Postural syndrome</b> (education + restore lordosis).'},
            {'id': 'therexlec-l9-f4', 'category': 'McKenzie', 'front': 'Directional preference hallmark of?', 'backHtml': '<b>Derangement syndrome</b> (acute disc bulge = best tx!).'},
            {'id': 'therexlec-l9-f5', 'category': 'McKenzie', 'front': 'Reassess MDT after?', 'backHtml': '<b>24–48 hours</b> (10 reps q2h).'},
        ],
        'simulatorEnabled': False,
    }


def build_l10_sij():
    return {
        'id': 'l10',
        'label': 'Lec 10 — Sacroiliac Joint (SIJ) Dysfunction & Tests',
        'shortLabel': 'SIJ Dysfunction',
        'icon': '🧩',
        'source': 'المصدر: DOC-20261207-WA0027.pdf + sacroiliac & Piriformis PDF (p1–30) + SIJ.pdf (مضاف لـ PT12!)',
        'summaryCards': [
            {
                'id': 'therexlec-l10-c1',
                'title': '1. Biomechanics, ROM, Innervation & Coupled Motions',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li>Width: <b>1–2 mm</b> · ROM: <b>4°–6°</b> (3D motion for stability &amp; load transfer) · Contributes to <b>15%–30%</b> of mechanical LBP.</li>'
                     '<li>Main innervation: <b>posterior sacral ramus</b> of spinal nerve.</li>'
                     '<li><b>Sacroiliac motion:</b> movement of <b>sacrum</b> relative to ilium. · <b>Iliosacral motion:</b> movement of <b>ilium</b> relative to sacrum.</li>'
                     '<li><b>Levers:</b> Lever of <b>sacrum</b> = <b>lumbar spine</b> · Lever of <b>ilium</b> = <b>hip joint</b> (&gt;90° flexion pushes ilium posteriorly!).</li>'
                     '<li><b>Single Unit (all anterior or all posterior):</b> ONLY in (1) <b>Direct Trauma</b> and (2) <b>Lower Crossed Syndrome</b> (hyperlordosis / flat back).</li>'
                     '</ul>'},
                    {'kind': 'compare', 'title': '', 'headers': ['Lesion', 'Coupled Motion', 'Pubic Bone', 'False Leg Length'], 'rows': [
                        ['Anterior Innominate (stuck ant.)', 'Out-flare + Internal rotation', '<b>Down-slip</b> (same side)', '<b>False LONG leg</b>'],
                        ['Posterior Innominate (stuck post.)', 'In-flare + External rotation', '<b>Up-slip</b> (same side)', '<b>False SHORT leg</b> (+ deep sacral sulcus)'],
                    ]},
                ],
            },
            {
                'id': 'therexlec-l10-c2',
                'title': '2. Nutation vs Counternutation & Pelvic Ligaments',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Motion', 'Sacral Base', 'Linked Posture / Ligaments'], 'rows': [
                        ['Nutation', 'Anterior &amp; inferior', 'Hyperlordosis · <b>Anterior SI ligament</b> · LCS'],
                        ['Counternutation', 'Posterior &amp; superior', 'Flat back (lumbar flattening) · <b>Sacrotuberous, Sacrospinous, Long Posterior SI ligaments</b>!'],
                    ]},
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Clinical rule:</b> If counternutation is caused by tight sacrotuberous/sacrospinous ligaments → <b>RELEASE/STRETCH ligaments FIRST</b> before mobilizing the sacrum!</li>'
                     '<li><b>Iliolumbar ligament</b> (L5 TP to iliac crest): overstretched in hyperlordosis; shortened in flat back → <b>morning stiffness</b> rising from sitting.</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l10-c3',
                'title': '3. Special Assessment Tests (10 Tests)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Test', 'Procedure', 'Positive Indication'], 'rows': [
                        ['Tapping / Percussion', 'Tap over SIJ / ASIS / crest', 'Sharp pain → <b>fracture / fissure (STOP!)</b>'],
                        ['Heel Strike Test', 'Supine, strike heel along leg axis', 'Deep SIJ pain → <b>sacral fissure</b>'],
                        ['Compression (Approximation)', 'Inward pressure on ASIS', '<b>Anterior capsule / Sacroiliitis</b>'],
                        ['Distraction (Gapping)', 'Cross-hand outward on ASIS', '<b>Posterior capsule / ligaments</b>'],
                        ['FABER / Patrick', 'Flex, ABD, ER (ankle on knee)', 'No stab = <b>Hip</b> · With opp. ASIS stab = <b>SIJ</b>'],
                        ['SLR (Lasègue)', 'Supine straight leg raise', '<b>&lt;70°–90° = Lumbar disc</b> · <b>&gt;90° = SIJ</b>'],
                        ["Maigne's / Mennel (3-step)", 'Isolate hip → SIJ → lumbar', 'Differentiates hip vs SIJ vs lumbar'],
                        ['Standing Flexion (Vorlauf)', 'Thumbs under PSIS, bend forward', 'Determines <b>SIDE</b> (+ve = <b>Iliac</b> lesion)'],
                        ['Seated Flexion (Piedallu)', 'Same test seated (cancels hamstrings)', '+ve sitting &gt; standing = <b>Sacral</b> origin'],
                        ['Rucklauf / Gillet (Stork)', 'PSIS + sacral ala, flex hip &gt;90°', '<b>DIRECTION &amp; quality</b> (PSIS stuck = ant. ilium)'],
                    ]},
                    {'kind': 'callout', 'html': '<b>فخ PT10 #2:</b> لو <b>Visceral inhibition test</b> إيجابي → يبقى الـ <b>VISCERA</b> هي الـ primary line of treatment (مش الـ SIJ)!'},
                ],
            },
        ],
        'mcqGroups': [{'title': 'SIJ Dysfunction — 8 أسئلة', 'questions': [
            mk_q('therexlec-l10-q1', 1, 'Tightness of sacrotuberous and sacrospinous ligaments causes:', ['Sacral nutation', 'Sacral counternutation', 'Anterior innominate', 'Out-flare'], 1),
            mk_q('therexlec-l10-q2', 2, 'Which test determines the DIRECTION and quality of SIJ dysfunction?', ['Standing flexion test', 'Rucklauf (Gillet) test', 'FABER test', 'Compression test'], 1),
            mk_q('therexlec-l10-q3', 3, 'Flexion test more positive in sitting than standing indicates:', ['Iliac (iliosacral) dysfunction', 'Sacral (sacroiliac) dysfunction', 'Hamstring tightness', 'Hip fusion'], 1),
            mk_q('therexlec-l10-q4', 4, 'Positive SIJ compression test primarily indicates:', ['Sacroiliitis / anterior capsule stress', 'Lumbar disc bulge', 'Piriformis syndrome', 'Sacral fissure'], 0),
            mk_q('therexlec-l10-q5', 5, 'Main nerve innervating the sacroiliac joint is:', ['Posterior sacral ramus', 'Femoral nerve', 'Obturator nerve', 'Pudendal nerve'], 0),
            mk_q('therexlec-l10-q6', 6, 'Anterior innominate lesion is associated with:', ['Up-slip pubic bone & short leg', 'Down-slip pubic bone & false long leg', 'In-flare & external rotation', 'Deep sacral sulcus'], 1),
            mk_q('therexlec-l10-q7', 7, 'Lumbar spine, sacrum, and ilium move as a single unit in:', ['Lower cross syndrome (or direct trauma)', 'Sacrospinous tightness alone', 'Scoliosis only', 'Piriformis spasm'], 0),
            mk_q('therexlec-l10-q8', 8, 'If visceral inhibition test is positive, the primary line of treatment is:', ['SIJ manipulation', 'The viscera', 'Hip stretching', 'Piriformis release'], 1),
        ]}],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'therexlec-l10-f1', 'category': 'SIJ', 'front': 'Standing FT vs Seated FT vs Rucklauf?', 'backHtml': 'SFT = <b>SIDE / Iliac</b> · Seated = <b>Sacral</b> · Rucklauf = <b>DIRECTION</b> (hip flex &gt;90°).'},
            {'id': 'therexlec-l10-f2', 'category': 'SIJ', 'front': 'Sacrotuberous & sacrospinous tightness → ?', 'backHtml': '<b>Counternutation</b> + flat back (release ligs FIRST!).'},
            {'id': 'therexlec-l10-f3', 'category': 'SIJ', 'front': 'Anterior innominate → pubic & leg?', 'backHtml': '<b>Out-flare · Down-slip · False LONG leg</b>.'},
            {'id': 'therexlec-l10-f4', 'category': 'SIJ', 'front': 'SIJ ROM & LBP %?', 'backHtml': '<b>4°–6° ROM</b> · 1–2 mm wide · <b>15%–30%</b> of mechanical LBP.'},
            {'id': 'therexlec-l10-f5', 'category': 'SIJ', 'front': 'Main nerve of SIJ?', 'backHtml': '<b>Posterior sacral ramus</b>.'},
        ],
        'simulatorEnabled': False,
    }


def build_l11_piriformis():
    return {
        'id': 'l11',
        'label': 'Lec 11 — Piriformis Muscle Syndrome (False Sciatica & 5 Tests)',
        'shortLabel': 'Piriformis',
        'icon': '🦵',
        'source': 'المصدر: Therapeutic Exercise Book Ch 4 (p83–85) + sacroiliac & Piriformis PDF (p32–71) + تصحيح FAIR',
        'summaryCards': [
            {
                'id': 'therexlec-l11-c1',
                'title': '1. Anatomy, Sciatic Relationship & False Sciatica',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Origin:</b> anterior 2nd–4th sacral segments, gluteal surface of ilium, sacrotuberous ligament → through greater sciatic notch → <b>upper medial side of greater trochanter</b>.</li>'
                     '<li><b>Sciatic nerve variant:</b> in <b>15%</b> of population, piriformis divides into 2 bellies and the sciatic nerve passes between them!</li>'
                     '<li><b>Dual action:</b> <b>laterally rotates</b> femur in hip <i>extension</i>; <b>abducts</b> femur in hip <i>flexion</i> (prevents falling to unsupported side in gait).</li>'
                     '<li><b>"False Sciatica":</b> myofascial/referred pain or direct compression of sciatic nerve by piriformis (unlike "true" lumbar disc sciatica). Pain starts in <b>mid-buttock</b> (NEVER above iliac crest!).</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l11-c2',
                'title': '2. Causes, Clinical Presentation & Signs',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Causes:</b> prolonged sitting / <b>fat wallet syndrome</b>, running uphill, skaters/golfers, blunt buttock trauma, overuse, anatomical variant.</li>'
                     '<li><b>Signs (Book p85):</b> buttock/posterior thigh tingling, worse with running/jumping/uphill/sitting &gt;15–20 min; <b>lessened by lying flat on back</b> (or ambulation); lumbar spine &amp; SIJ exam unrevealing.</li>'
                     '<li><b>Key exam finding:</b> <b>Resisted lateral (external) rotation</b> = PAINFUL · <b>Passive internal rotation stretch</b> = PAINFUL &amp; limited!</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l11-c3',
                'title': '3. The 5 Special Tests (مهمين في التوصيل والـ MCQ)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Test', 'Position / Maneuver', 'Notes / Erratum'], 'rows': [
                        ['1. Freiberg', 'Supine (hip extended), <b>forceful passive internal rotation</b> of femur', 'Stretches piriformis → buttock pain'],
                        ['2. FAIR', 'Side-lying, <b>Flexion + ADduction + Internal Rotation</b> (60°)', '<b>⚠️ تصحيح PT12: ADduction مش Abduction!</b>'],
                        ['3. Pace', 'Seated 90°/90°, <b>resisted abduction &amp; ER</b>', 'Pain/weakness = positive'],
                        ['4. Beatty', 'Side-lying on unaffected side, <b>lift top bent knee off table</b> (resisted ABD)', 'Deep buttock pain (not lumbar!)'],
                        ['5. Mirkin (Direct Compression)', 'Slow forward bend + firm finger pressure over sciatic/piriformis', 'Radiating pain down leg'],
                    ]},
                    {'kind': 'html', 'html': '<p><b>Neural stretch differentiation (p67):</b> SLR = disc root tension · <b>Bragard</b> = SLR + dorsiflexion · Tibial stretch = relieved by knee flexion · Bowstring = pressure in popliteal fossa.</p>'},
                ],
            },
        ],
        'mcqGroups': [{'title': 'Piriformis Syndrome — 6 أسئلة', 'questions': [
            mk_q('therexlec-l11-q1', 1, 'In what percentage of the population does the sciatic nerve pass between two bellies of the piriformis?', ['5%', '15%', '35%', '50%'], 1),
            mk_q('therexlec-l11-q2', 2, 'Passive internal rotation of the thigh producing buttock pain is the:', ['Pace maneuver', 'Beatty maneuver', 'Freiberg maneuver', 'FABER test'], 2),
            mk_q('therexlec-l11-q3', 3, 'FAIR test stands for:', ['Flexion, Abduction, Internal Rotation', 'Flexion, ADduction, Internal Rotation', 'Flexion, ADduction, External Rotation', 'Extension, Abduction, IR'], 1),
            mk_q('therexlec-l11-q4', 4, 'Raising the top knee off the table while side-lying on the unaffected side is:', ['Beatty maneuver', 'Pace maneuver', 'Freiberg test', 'Mirkin test'], 0),
            mk_q('therexlec-l11-q5', 5, 'Sitting at 90° hips/knees and pushing outward against resistance is:', ['Freiberg', 'Beatty', 'Pace maneuver', 'Bragard'], 2),
            mk_q('therexlec-l11-q6', 6, 'Pain in piriformis syndrome is classically:', ['Relieved by sitting on a wallet', 'Lessened by lying flat on the back', 'Always starts above iliac crest', 'Diagnosed primarily by X-ray'], 1),
        ]}],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'therexlec-l11-f1', 'category': 'Piriformis', 'front': 'FAIR acronym (erratum!)?', 'backHtml': '<b>Flexion + ADduction + Internal Rotation</b> (NOT abduction!).'},
            {'id': 'therexlec-l11-f2', 'category': 'Piriformis', 'front': 'Freiberg vs Pace vs Beatty?', 'backHtml': 'Freiberg = <b>passive IR</b> · Pace = <b>seated resisted ABD</b> · Beatty = <b>side-lying lift knee</b>.'},
            {'id': 'therexlec-l11-f3', 'category': 'Piriformis', 'front': 'Sciatic nerve divides piriformis in?', 'backHtml': '<b>15%</b> of population.'},
            {'id': 'therexlec-l11-f4', 'category': 'Piriformis', 'front': 'Mirkin test?', 'backHtml': 'Forward bend + <b>direct buttock pressure</b> over sciatic/piriformis.'},
        ],
        'simulatorEnabled': False,
    }


def build_l12_peripheral():
    return {
        'id': 'l12',
        'label': 'Lec 12 — Mulligan for Peripheral Joints (MWM · Book Ch 7)',
        'shortLabel': 'Peripheral MWM',
        'icon': '🤲',
        'source': 'المصدر: Therapeutic Exercise Book Ch 7 (p109–134) + mulligan peripheral.pdf (ملغي سكشن TMJ)',
        'summaryCards': [
            {
                'id': 'therexlec-l12-c1',
                'title': '1. General Rules of Peripheral MWM (Book Ch 7)',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Core rule:</b> apply a <b>pain-free sustained accessory glide</b> perpendicular to the treatment plane while the patient performs the <b>offending active movement</b> + passive overpressure at end-range (<b>PILL response</b>!).</li>'
                     '<li><b>Repetitions:</b> typically <b>6–10 reps</b> (only if pain-free and ROM increases!).</li>'
                     '<li><b>Belt rule:</b> keep belt close to joint line, <b>parallel to floor &amp; perpendicular to moving segment</b>; therapist synchronizes body height (quarter-circle arc) to maintain the treatment plane.</li>'
                     '<li><b>Absolute contraindications (Hip/Manual):</b> total joint replacement, reconstructive surgery, osteoporosis, joint instability.</li>'
                     '<li><b>ملاحظة PT12 رسمية:</b> تم إلغاء <b>سكشن TMJ</b> من المنهج.</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'therexlec-l12-c2',
                'title': '2. Key Joint Techniques (من mulligan peripheral.pdf)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Joint / Goal', 'Glide / Setup', 'Key Precaution'], 'rows': [
                        ['Hip Flexion (0°–90°)', 'Supine, belt at hip joint line → <b>lateral glide</b>; stabilize ilium OUTSIDE belt (forearm supinated)', 'Do NOT push on greater trochanter (nullifies glide!)'],
                        ['Hip Flexion (90°–120°)', 'Stabilize ilium INSIDE belt (forearm mid-prone); therapist lowers height (bends knees)', 'Avoid stabilizing beyond knee joint'],
                        ['Hip Extension (NWB)', 'Supine at edge of plinth; patient hugs opposite knee; lateral belt glide while hip extends', 'Lower plinth edge aligned with hip joint'],
                        ['Knee Flexion / Extension', '<b>Medial MWM</b> (or lateral) tibial glide while actively flexing/extending', 'Hold glide until return to start'],
                        ['Ankle Dorsiflexion', 'Supine/WB with belt stabilizing tibia/fibula + posterior talar glide', 'Check hand placement over talus (avoid compressing anterior capsule)'],
                        ['Shoulder / Elbow / Wrist', 'Shoulder flex/IR/ER belt glide · Elbow medial/lateral MWM (tennis elbow!) · Wrist lateral/medial glide', 'Change glide angle slightly if any pain occurs'],
                    ]},
                ],
            },
        ],
        'mcqGroups': [{'title': 'Peripheral MWM — 5 أسئلة', 'questions': [
            mk_q('therexlec-l12-q1', 1, 'During hip flexion MWM (0°–90°), why must the therapist NOT push on the greater trochanter?', ['It causes fracture', 'It nullifies the lateral glide', 'It causes sciatica', 'It increases blood pressure'], 1),
            mk_q('therexlec-l12-q2', 2, 'The Mulligan belt for hip flexion MWM should remain:', ['Parallel to the floor and perpendicular to the femur', 'Vertical to the floor', 'Around the ankle', 'Slack during movement'], 0),
            mk_q('therexlec-l12-q3', 3, 'Standard repetitions for a pain-free peripheral MWM are:', ['6–10 repetitions', '1 repetition only', '50 repetitions', '30 minutes continuous'], 0),
            mk_q('therexlec-l12-q4', 4, 'Which is an absolute contraindication for manual therapy/MWM at the hip?', ['Total hip replacement', 'Mild osteoarthritis', 'Stiffness in flexion', 'Decreased ROM'], 0),
            mk_q('therexlec-l12-q5', 5, 'If a peripheral MWM causes pain or fails to increase ROM, the therapist should first:', ['Apply harder thrust', 'Slightly change belt/glide angle or pressure to make it pain-free', 'Continue anyway for 10 reps', 'Give heat only'], 1),
        ]}],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'therexlec-l12-f1', 'category': 'Peripheral MWM', 'front': 'Hip Flexion MWM 0–90° vs 90–120°?', 'backHtml': '0–90°: hand <b>OUTSIDE belt</b>, rise up. · 90–120°: hand <b>INSIDE belt</b>, bend knees down.'},
            {'id': 'therexlec-l12-f2', 'category': 'Peripheral MWM', 'front': 'Peripheral MWM reps & rule?', 'backHtml': '<b>6–10 reps</b>, strictly pain-free (<b>PILL</b>); hold glide until back to start.'},
            {'id': 'therexlec-l12-f3', 'category': 'Peripheral MWM', 'front': 'Excluded section in PT12?', 'backHtml': '<b>TMJ</b> section was officially cancelled.'},
        ],
        'simulatorEnabled': False,
    }


def index_exam(idx, payload, label, title_override=None):
    idx.append({
        'id': f"exam:{payload['dataId']}",
        'route': payload['route'],
        'courseName': 'Therapeutic Exercises II',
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
                'courseName': 'Therapeutic Exercises II',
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
                    'courseName': 'Therapeutic Exercises II',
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

    lec_sections = []
    for s in mid['sections']:
        if s['id'] in ('l1', 'l2', 'l3', 'l4', 'l5', 'l6'):
            cloned = reid_section(s, prefix='therexlec-')
            # Add targeted PT11/PT12 errata callouts without mutating midterm.json
            if cloned['id'] == 'l1':
                cloned['summaryCards'].append({
                    'id': 'therexlec-l1-pt11-note',
                    'title': 'نقط مهمة من الامتحانات وتأكيدات PT12',
                    'nodes': [{'kind': 'callout', 'html': 'في سلايد Posture p51: <i>"When the chest wall develops, the cartilage that connects the ribs usually grows flat along the chest"</i> → <b>Pigeon chest (Pectus carinatum / Keel chest)</b>. · <b>Key to good posture</b> = position of the spine. · <b>Flat foot (pronation)</b> ↔ knock knee ↔ femoral anteroversion + ext. tibial torsion. · <b>جزء Visceral implications ملغي لـ PT12.</b> · <b>في FHP (#49 = B):</b> الـ LOG ثابت والراس بتعمل anterior translation والديسك بينتفخ لقدام.'}],
                })
            elif cloned['id'] == 'l3':
                cloned['summaryCards'].append({
                    'id': 'therexlec-l3-pt11-note',
                    'title': 'ملحوظة من PT11 وPT9 (L5 FRS Rt & Rule of Threes & Pillars)',
                    'nodes': [{'kind': 'callout', 'html': '<b>L5 FRS Rt (PT11):</b> Non-neutral / monolytic lesion (تحت L2 مفيش neutral) → Fryette 2nd law (rotation قبل side bending في نفس الاتجاه) → أول خط علاج Manipulation. · <b>Rule of Threes (PT9):</b> TP of T8 = level of SP of <b>T7</b>. · <b>تأكيد د. ياسمين للـ Pillars:</b> Cervical &amp; Thoracic زي بعض (Superior: cranial, posterior, lateral · Inferior: caudal, anterior, medial) | Lumbar العكس (Superior: medial · Inferior: lateral).'}],
                })
            elif cloned['id'] == 'l6':
                cloned['summaryCards'].append({
                    'id': 'therexlec-l6-pt12-err',
                    'title': 'فرق رقمي مهم في Kyphosis (40 vs 50–59)',
                    'nodes': [{'kind': 'callout', 'html': 'نص سلايد p10: <b>"Level of kyphosis increases with age. Often after the age of 40."</b> (عشان كده PT8 "after 50" كانت False وميدتيرم PT12 "after 40" كانت True). وسن <b>50–59</b> في الستات هو سن أكبر تغيّر في الزاوية.'}],
                })
            lec_sections.append(cloned)

    lec_sections.extend([
        build_l7_scoliosis(),
        build_l8_core(),
        build_l9_mckenzie(),
        build_l10_sij(),
        build_l11_piriformis(),
        build_l12_peripheral(),
    ])

    total_qs = sum(len(g['questions']) for s in lec_sections for g in s.get('mcqGroups', []))
    total_cards = sum(len(s.get('summaryCards', [])) for s in lec_sections)
    total_fc = sum(len(s.get('flashcards', [])) for s in lec_sections)

    payload = {
        'route': '/year-3/therapeutic-exercise/lectures',
        'dataId': 'year-3__therapeutic-exercise__lectures',
        'courseId': 'y3-therex2',
        'courseName': 'Therapeutic Exercises II',
        'year': 3,
        'term': 1,
        'type': 'rev',
        'title': 'Therapeutic Exercises II — شرح المحاضرات (12 محاضرة)',
        'badge': 'Therapeutic Exercises II · المحاضرات كاملة',
        'h1': 'ثيرا 2 — شرح الـ 12 محاضرة',
        'subtitle': 'Posture · Maitland · Thoracic & Ribs · Mulligan · Manipulation · Kyphosis · Scoliosis · Core · McKenzie · SIJ · Piriformis · Peripheral MWM',
        'sections': lec_sections,
    }

    os.makedirs(os.path.dirname(LECTURES_JSON), exist_ok=True)
    with open(LECTURES_JSON, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"Wrote {LECTURES_JSON} | {len(lec_sections)} lectures | {total_cards} cards | {total_qs} Qs | {total_fc} flashcards")

    # Refresh search-index.json cleanly (preserve everything else, assert 0 fox- hits)
    idx = json.load(open(SEARCH_INDEX, encoding='utf-8'))
    drop_routes = {
        '/year-3/therapeutic-exercise/lectures',
        '/year-3/therapeutic-exercise/final',
        '/year-3/therapeutic-exercise/final-pt11',
    }
    idx = [x for x in idx if x.get('route') not in drop_routes]
    index_exam(idx, payload, 'المحاضرات (12 محاضرة)', 'ثيرا 2 — شرح الـ 12 محاضرة')

    # Also add top-level exam entries for /final and /final-pt11 (standalone HTML pages)
    sys.path.insert(0, SCRIPT_DIR)
    from data_final_core import build_raw_questions, get_pt11_summary
    raw_len = len(build_raw_questions())
    pt11_len = len(get_pt11_summary())
    idx.append({
        'id': 'exam:year-3__therapeutic-exercise__final',
        'route': '/year-3/therapeutic-exercise/final',
        'courseName': 'Therapeutic Exercises II',
        'examLabel': 'أسئلة الفاينل',
        'year': 3,
        'kind': 'exam',
        'title': f'ثيرا 2 — أسئلة الفاينل ({raw_len} سؤال)',
        'snippet': 'امتحانات 2017 لحد PT11 وميدتيرم PT12 + التوصيل + الريتن + كاردات سريعة',
    })
    idx.append({
        'id': 'exam:year-3__therapeutic-exercise__final-pt11',
        'route': '/year-3/therapeutic-exercise/final-pt11',
        'courseName': 'Therapeutic Exercises II',
        'examLabel': 'PT 11',
        'year': 3,
        'kind': 'exam',
        'title': f'ثيرا 2 — فاينل PT 11 ({pt11_len} MCQ)',
        'snippet': 'الأسئلة اللي اتذكرت من PT 11 مع الـ 3 توصيل وسؤالين الريتن',
    })

    fox_hits = [x for x in idx if 'fox-' in x.get('route', '') or 'fox-' in x.get('id', '')]
    assert len(fox_hits) == 0, f"Found private fox- routes in search-index.json: {fox_hits}"

    with open(SEARCH_INDEX, 'w', encoding='utf-8') as f:
        json.dump(idx, f, ensure_ascii=False)
    print(f"Updated {SEARCH_INDEX} -> {len(idx)} entries (0 fox- hits)")


if __name__ == '__main__':
    main()
