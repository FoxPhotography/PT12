# -*- coding: utf-8 -*-
"""
Builds the dedicated PUBLIC Principles of Rehabilitation 8-Week Lectures page:
  Output: public/data/exams/year-3__rehabilitation__lectures.json
  Route:  /year-3/rehabilitation/lectures

EXACT PT12 SYLLABUS (Weeks 1–8 ONLY; Week 9 & 10 cancelled, PT11 extras excluded):
  - w1: Intro, Objectives, 6 Means, Settings & Team (+ exact missing Slides 1–9 & 14 roles!)
  - w2: Disability Part 1 & Models (Nagi & ICF + Capacity/Performance)
  - w3: Causes, Prevention Tools & Handicap (+ Partially sighted >3/60–1/4 & PT12 IQ cutoffs)
  - w4: Function Assessment Part 1 (+ Functional 0–3 vs Coordination 1–3 fix)
  - w5: Screening, FIM & Berg Balance Scale (+ Mrs. M rules & errata fixes)
  - w6: Assistive Gait Devices (ONLY gait cards/MCQs split cleanly from midterm l6)
  - w7: Wheelchair (WHO def, 8 types, 5 fit formulas + error table, bony WB areas)
  - w8: Accessibility & Universal Design (7 principles, ADA ramps, lifts, doors, stairs, elevators, toilet, sink)

Also refreshes public/data/search-index.json for /lectures and /final
while keeping /midterm, /mid-compilation, and all other courses untouched and asserting 0 'fox-' hits.
"""

import copy
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
MIDTERM_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__rehabilitation__midterm.json')
LECTURES_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__rehabilitation__lectures.json')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')

sys.path.insert(0, SCRIPT_DIR)
from data_final_core import build_raw_questions  # noqa: E402


def reid_section(sec, new_id, short_label, label, prefix='rehablec-'):
    s = copy.deepcopy(sec)
    s['id'] = new_id
    s['shortLabel'] = short_label
    s['label'] = label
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


def core_qs_to_group(topic_key, title, prefix):
    raw = [x for x in build_raw_questions() if x['topic'] == topic_key]
    qs = []
    for idx, x in enumerate(raw, 1):
        exp_parts = []
        if x.get('hook'):
            exp_parts.append(x['hook'])
        if x.get('correction'):
            exp_parts.append(x['correction'])
        qs.append({
            'id': f'{prefix}-{x["uid"]}',
            'num': idx,
            'text': x['text'],
            'options': x['options'],
            'correctIndex': x['correctIndex'],
            'explanation': ' · '.join(exp_parts),
        })
    return {'title': f'{title} — {len(qs)} سؤال', 'questions': qs}


def build_w7_wheelchair(mid_l6):
    # Reuse Wheelchair MCQ group from midterm.json l6 if present, plus core W7 bank Qs
    wc_mid_qs = []
    for g in mid_l6.get('mcqGroups', []):
        if 'wheelchair' in g.get('title', '').lower():
            for q in g.get('questions', []):
                q2 = copy.deepcopy(q)
                q2['id'] = 'rehablec-w7-' + q2['id']
                wc_mid_qs.append(q2)

    groups = [core_qs_to_group('w7_wheelchair', 'أسئلة Wheelchair من البنوك والامتحانات', 'rehablec-w7')]
    if wc_mid_qs:
        for i, q in enumerate(wc_mid_qs, 1):
            q['num'] = i
        groups.append({'title': f'تدريب إضافي على Wheelchair — {len(wc_mid_qs)} سؤال', 'questions': wc_mid_qs})

    return {
        'id': 'w7',
        'label': 'Week 7 — Wheelchair (الأنواع، المقاسات، قرح الفراش)',
        'shortLabel': 'Wheelchair',
        'icon': '♿',
        'source': 'المصدر: Rehabilitation_Lec_6.pdf (Slides 36–66) + ملاحظات Lec_7_Rehab.pdf (p14) + Therapistata L7 & Quiz 4',
        'summaryCards': [
            {
                'id': 'rehablec-w7-c1',
                'title': '1. WHO Definition, Design Factors & Components',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>WHO Definition:</b> <i>"a device providing wheeled mobility and seating support for a person with difficulty in walking or moving about."</i></li>'
                     '<li><b>Purpose:</b> improve personal mobility &amp; provide appropriate seating/postural support without compromising strength, durability, and safety.</li>'
                     '<li><b>3 WHO Design Factors:</b> (1) Physical needs of users · (2) Environment of use · (3) Materials &amp; technology available.</li>'
                     '<li><b>Components trap:</b> <b>Handrim / Pushrim</b> = الحلقة اللي المريض بيلفها بإيده · <b>Front casters</b> = العجلات الصغيرة القدام · Also: backrest, armrest, cushion, seat, frame, calf strap, footrest, brakes, push handles, rear wheels.</li>'
                     '</ul>'},
                ],
            },
            {
                'id': 'rehablec-w7-c2',
                'title': '2. All 8 Wheelchair Types (مقارنة سريعة)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Type', 'Signature Features / Indications'], 'rows': [
                        ['Standard W/C', 'Basic, chrome, durable, non-adjustable, short-term use; <b>hospitals &amp; airports</b>.'],
                        ['Heavy-Duty W/C', 'Insurance covers if weight <b>&gt; 200–250 lbs</b> (up to <b>600 lbs</b>); <b>reinforced back &amp; seat</b>.'],
                        ['Pediatric W/C', 'Allows a variety of positions + considers <b>caregiver height</b>.'],
                        ['Amputee W/C', 'Axle is <b>2 inches behind COG</b>, wheels further back, <b>anti-tippers</b>.'],
                        ['Indoor W/C', '<b>Drive wheels are in the FRONT</b>.'],
                        ['Sports W/C', '<b>Low-profile back</b>, lightweight frame, <b>NO armrests</b>, foot bar, narrow angled wheels.'],
                        ['Power W/C', 'Patients with <b>UE impairments</b> (must have strength, coordination &amp; safe operation).'],
                        ['Reclining W/C', '<b>Gravity assist</b> for trunk balance, <b>BP control</b>, pressure relief (ulcers), rear wheels further back, anti-tippers (difficult but <b>safer</b>).'],
                        ['Stair-Climbing W/C', '<b>FDA approved</b>, <b>NOT covered by most insurances</b>, climbs steps/obstacles without assist.'],
                    ]},
                ],
            },
            {
                'id': 'rehablec-w7-c3',
                'title': '3. Evaluating Wheelchair Fit (المعادلات + أخطاء المقاس)',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Dimension', 'How to Measure (Rule)', 'If TOO Big / High / Long', 'If TOO Small / Low / Short'], 'rows': [
                        ['Seat Width', 'Widest part @ greater trochanter <b>+ 2"</b> (1"/side; fit a <b>hand</b> on each side)', '<b>Too wide:</b> poor propulsion, door fit, postural deviation', '<b>Too narrow:</b> skin irritation, inhibits transfer ease'],
                        ['Seat Length (Depth)', 'Posterior buttock → popliteal fold <b>− 2"</b> (1–2"; fit <b>2–3 fingers</b>)', '<b>Too long:</b> skin breakdown @ popliteal fossa, blocks 90° knee flex', '<b>Too short:</b> thigh irritation, ↓ back stability, ↑ ischial weight'],
                        ['Seat Height', 'Heel → popliteal fold <b>+ 2"</b> (feet 2" clear floor; Hip/Knee 90°/90°)', '<b>Too high:</b> poor propulsion/desk fit, tipping fwd, feet off floor', '<b>Too short:</b> lowered footrests, ↑ hip angle, ↑ ischial weight'],
                        ['Armrest Height', 'Buttock → olecranon (elbow 90°) <b>+ 1" + cushion</b> (posterior triangle)', '<b>Too high:</b> poor propulsion, <b>poor UE/transfers</b>, postural dev.', '<b>Too low:</b> fatigue of lengthened <b>trapezius</b>, slump, poor transfers'],
                        ['Back Height', 'Buttock → axillary fold <b>− 4"</b> (fit <b>4 fingers</b> — NOT 7!)', '<b>Too high:</b> restricts scapula for UE fxn, skin irritation', '<b>Too low:</b> inadequate trunk support'],
                    ]},
                    {'kind': 'callout', 'html': '<b>لتحديد مقاس الكرسي عموماً (Quiz 4 #6):</b> نقيس <b>Hip width &amp; Weight</b> (مش waist circumference). · <b>Manual W/C</b> = قابل للطي (foldable).'},
                ],
            },
            {
                'id': 'rehablec-w7-c4',
                'title': '4. Pressure Area Risk Factors & Bony Weight-Bearing Areas',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Bony Weight-Bearing Areas (Lec_7_Rehab p14 + Quiz 4):</b> <b>Ischial tuberosities</b> · <b>Coccyx</b> · <b>Greater trochanters</b> · <b>Spinous processes</b> (back of seat) · <b>Head plate / ears</b> · <b>Back of head</b> · <b>Elbows</b> · <b>Knees</b> · <b>Ankles &amp; heels</b>. (<b>فخ PT8 مرتين:</b> <i>tip of the nose</i> غلط!).</li>'
                     '<li><b>Risk Factors for Pressure Areas:</b> poor sensation / limited movement / pain meds · limited UE fxn · postural deformities · hours in chair · terrain (bumping/slides/rubbing) · hot &amp; sweaty climate · <b>incontinence (uric acid)</b> · body build (bony / overweight) · <b>poor nutrition</b> · <b>excessive perspiration</b>.</li>'
                     '<li><b>Cushion:</b> distributes pressure over ischial tuberosities &amp; reduces friction to prevent pressure sores.</li>'
                     '</ul>'},
                ],
            },
        ],
        'mcqGroups': groups,
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'rehablec-w7-f1', 'category': 'Wheelchair', 'front': 'Seat Width vs Length vs Height formulas?', 'backHtml': 'Width: trochanter <b>+2"</b> · Length: buttock→pop <b>−2"</b> (2–3 fingers) · Height: heel→pop <b>+2"</b> (90°/90°).'},
            {'id': 'rehablec-w7-f2', 'category': 'Wheelchair', 'front': 'Armrest & Back Height formulas?', 'backHtml': 'Armrest: buttock→olecranon <b>+1" + cushion</b> · Back: buttock→axilla <b>−4"</b> (4 fingers).'},
            {'id': 'rehablec-w7-f3', 'category': 'Wheelchair', 'front': 'Popliteal fossa breakdown vs Trap fatigue?', 'backHtml': 'Popliteal breakdown = Seat length <b>TOO LONG</b> · Lengthened trap fatigue = Armrest <b>TOO LOW</b>.'},
            {'id': 'rehablec-w7-f4', 'category': 'Wheelchair', 'front': 'Amputee vs Indoor W/C?', 'backHtml': 'Amputee: axle <b>2" behind COG</b> + anti-tippers · Indoor: drive wheels in <b>FRONT</b>.'},
            {'id': 'rehablec-w7-f5', 'category': 'Wheelchair', 'front': 'Heavy-duty & Stair-climbing W/C?', 'backHtml': 'Heavy-duty: <b>&gt;200–250 lbs</b> (up to 600 lbs) · Stair-climbing: FDA approved, <b>not covered by most insurance</b>.'},
            {'id': 'rehablec-w7-f6', 'category': 'Wheelchair', 'front': 'Bony weight-bearing areas (and PT8 trap)?', 'backHtml': 'Ischial tub., coccyx, greater trochanter, spinous proc., head plate/ears, back of head, elbows, knees, ankles/heels. (<b>NOT tip of nose!</b>)'},
        ],
        'simulatorEnabled': False,
    }


def build_w8_accessibility():
    return {
        'id': 'w8',
        'label': 'Week 8 — Accessibility & Universal Design (كل أرقام ADA)',
        'shortLabel': 'Accessibility',
        'icon': '🏗️',
        'source': 'المصدر: Rehabilitation_Lec_7.pdf (38 slides — Dr. Ahmed Torad) + Therapistata L8 (20 Qs) + PT8 Final',
        'summaryCards': [
            {
                'id': 'rehablec-w8-c1',
                'title': '1. Accessibility & Universal Design (7 Principles)',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Accessibility Purpose:</b> safe access in/out of vehicle &amp; home, within home environment, providing the <b>greatest degree of independence and safety</b>.</li>'
                     '<li><b>Universal Design Definition:</b> design of products &amp; environments usable by all people, to the greatest extent possible, <b>WITHOUT adaptation or specialized design</b>. (فخ: لو مكتوب WITH تبقى False!).</li>'
                     '</ul>'},
                    {'kind': 'compare', 'title': '', 'headers': ['# & Principle', 'Meaning', 'Exact Slide Examples'], 'rows': [
                        ['1. Equitable Use', 'Useful &amp; marketable to diverse abilities', 'Power doors with sensors · Adaptable theater/arena seating'],
                        ['2. Flexibility in Use', 'Accommodates wide range of preferences/abilities', 'Scissors for right/left-handed users · ATM (visual/tactile/audible + palm rest)'],
                        ['3. Simple &amp; Intuitive Use', 'Easy to understand regardless of experience/language', 'Moving sidewalk / escalator · Instruction manual with drawings &amp; NO text'],
                        ['4. Perceptible Information', 'Communicates effectively regardless of sensory ability', 'Tactile/visual/audible thermostat · Airport/subway voice &amp; signage'],
                        ['5. Tolerance for Error', 'Minimizes hazards of accidental/unintended actions', 'Double-cut car key · Software "undo" feature'],
                        ['6. Low Physical Effort', 'Used efficiently with minimum fatigue', 'Lever or loop door/faucet handles · Touch lamps without switch'],
                        ['7. Size &amp; Space for Approach', 'Adequate size/space regardless of body/mobility', 'Front-mounted controls &amp; clear floor space · Wide subway gates'],
                    ]},
                ],
            },
            {
                'id': 'rehablec-w8-c2',
                'title': '2. ADA Ramp Specifications & Ramps vs Lifts',
                'nodes': [
                    {'kind': 'html', 'html': '<ul>'
                     '<li><b>Maximum slope:</b> <b>1:12</b> (NOT 1:20!) — rise max 75 cm (30") per 9 m run on diagram.</li>'
                     '<li><b>Minimum width:</b> <b>36 inches</b> (some areas wider).</li>'
                     '<li><b>Edges:</b> ALL edges must be protected to prevent slipping off.</li>'
                     '<li><b>Landings:</b> Top &amp; bottom level landings, as wide as ramp &amp; <b>≥ 60 inches long</b>; size <b>≥ 5 feet square</b> (5×5 ft).</li>'
                     '<li><b>Handrails:</b> Required on <b>both sides</b> if rise <b>&gt; 6 inches</b> OR length <b>&gt; 72 inches</b>.</li>'
                     '<li><b>Cross slope:</b> <b>&lt; 1:50</b> with slip-resistant, stable surface.</li>'
                     '<li><b>Max threshold height:</b> <b>3/4 inch (19 mm)</b> for exterior sliding doors · <b>1/2 inch (13 mm)</b> for other doors.</li>'
                     '</ul>'},
                    {'kind': 'compare', 'title': 'Pros & Cons: Ramps vs Lifts', 'headers': ['Option', 'Pros', 'Cons'], 'rows': [
                        ['Ramps', 'Gentle incline in/out of home · Independence &amp; safe wheelchair access', 'Large &amp; aesthetically obtrusive · Long · Requires maintenance'],
                        ['Lifts', 'Less space · Less maintenance · Less travel distance · Quicker than wooden ramp', '<b>Depends on electrical power</b> · Manual override needs assist · Battery backup adds cost'],
                    ]},
                ],
            },
            {
                'id': 'rehablec-w8-c3',
                'title': '3. Doorways & Stairs Specifications',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Element', 'Exact Numbers / Rule'], 'rows': [
                        ['Door Clear Width', '<b>Minimum 32 inches</b> (between door face &amp; frame stop with door open <b>90°</b>)'],
                        ['Door Clear Height', '<b>Minimum 80 inches</b> (<b>فخ PT8 #25:</b> كاتب 50" = False!)'],
                        ['Door Handles', '<b>Accessible:</b> Lever / loop (NO tight grasping, pinching, or twisting) · <b>NOT accessible:</b> tight grasp pull, thumb-latch pinch'],
                        ['Stair Tread Width', '<b>Minimum 11 inches</b>; uniform riser heights &amp; tread widths'],
                        ['Stair Nosing Projection', '<b>Maximum 1½ inches (1.5")</b> (<b>فخ PT8 #26:</b> كاتب 2.5" = False!)'],
                        ['Stair Underside Slope', 'Minimum angle of <b>60°</b> from horizontal (<b>فخ:</b> مش 30°!)'],
                        ['Stair Handrails', 'Complying handrails both sides · <b>12" horizontal projection</b> at top + 12" bottom extension'],
                        ['Riser Trip Threshold', 'A riser height difference of only <b>1/8 inch</b> is enough to trip someone'],
                    ]},
                ],
            },
            {
                'id': 'rehablec-w8-c4',
                'title': '4. Elevators, Toilets & Sinks Specifications',
                'nodes': [
                    {'kind': 'compare', 'title': '', 'headers': ['Area', 'Exact ADA Numbers (أهم الأرقام للامتحان)'], 'rows': [
                        ['Elevator — Outside', 'Hall call buttons: <b>42"</b> to centerline · Hall lantern fixtures: <b>≥ 72"</b> to centerline · Door reopening: <b>5" and 29"</b>'],
                        ['Elevator — Controls', 'Floor buttons: <b>54" max</b> (side approach) / <b>48" max</b> (front) · Raised letters &amp; Braille · Emergency controls: <b>≥ 35"</b> · Emergency comm: <b>≤ 48"</b>'],
                        ['Elevator — Car', 'Size: <b>54" deep × 80" wide min</b> (68" wide alt) · Illumination: <b>≥ 5 foot-candles</b>'],
                        ['Toilet', 'Seat height: <b>17"–19"</b> (<b>فخ PT8 #27:</b> كاتب 33"!) · Grab bars: <b>36" REAR</b> / <b>42" SIDE</b> (احفظ: <b>R-36 / S-42</b>!) · Flush controls: <b>≤ 44"</b> on wide side'],
                        ['Sink', 'Rim/counter max: <b>34"</b> (تصحيح: NOT 35"!) · Knee space: <b>≥ 29"</b> to bottom of apron · Bowl bottom: <b>≥ 27"</b> · Clear under: <b>30" × 19"</b> · Bowl depth max: <b>6½"</b> · Floor space: <b>30" × 48" FORWARD approach</b> (NOT backward!) · Faucets: <b>closed fist</b>'],
                    ]},
                    {'kind': 'callout', 'html': '<b>أهم تصحيح في Week 8:</b> ملف الأرقام القديم (<code>Important_numbers_in_lec_8 p4</code>) كاتب ارتفاع حافة الحوض <code>35"</code> بالغلط — السلايد الأصلية (<code>Rehabilitation_Lec_7.pdf p36</code>) كاتبة <b><code>34"</code> maximum to rim or counter surface</b>.'},
                ],
            },
        ],
        'mcqGroups': [core_qs_to_group('w8_access', 'أسئلة Accessibility & Universal Design', 'rehablec-w8')],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'rehablec-w8-f1', 'category': 'Accessibility', 'front': 'Universal Design key phrase?', 'backHtml': 'Usable by all people <b>WITHOUT</b> adaptation or specialized design.'},
            {'id': 'rehablec-w8-f2', 'category': 'Accessibility', 'front': 'ADA Ramp key numbers?', 'backHtml': 'Slope <b>1:12</b> · Width <b>≥36"</b> · Landing <b>≥60" (5 ft sq)</b> · Handrails <b>&gt;6" rise / &gt;72" len</b> · Cross slope <b>&lt;1:50</b>.'},
            {'id': 'rehablec-w8-f3', 'category': 'Accessibility', 'front': 'Doorways & Thresholds?', 'backHtml': 'Width <b>≥32"</b> (90° open) · Height <b>≥80"</b> · Threshold <b>3/4"</b> sliding / <b>1/2"</b> other.'},
            {'id': 'rehablec-w8-f4', 'category': 'Accessibility', 'front': 'Stairs key numbers?', 'backHtml': 'Tread <b>≥11"</b> · Nosing <b>≤1½"</b> · Underside <b>≥60°</b> · Handrail ext. <b>12"</b> · Riser trip <b>1/8"</b>.'},
            {'id': 'rehablec-w8-f5', 'category': 'Accessibility', 'front': 'Elevator key numbers?', 'backHtml': 'Call <b>42"</b> · Lantern <b>≥72"</b> · Reopen <b>5"&amp;29"</b> · Floor <b>54" side / 48" front</b> · Emerg <b>≥35"</b> · Comm <b>≤48"</b> · <b>54"×80"</b> · <b>≥5 fc</b>.'},
            {'id': 'rehablec-w8-f6', 'category': 'Accessibility', 'front': 'Toilet seat & grab bars?', 'backHtml': 'Seat <b>17"–19"</b> · <b>36" REAR</b> / <b>42" SIDE</b> · Flush <b>≤44"</b> wide side.'},
            {'id': 'rehablec-w8-f7', 'category': 'Accessibility', 'front': 'Sink key numbers & traps?', 'backHtml': 'Rim <b>≤34"</b> (NOT 35") · Knee <b>≥29"</b> · Bowl bottom <b>≥27"</b> · Under <b>30"×19"</b> · Depth <b>≤6½"</b> · Floor <b>30"×48" FORWARD</b>.'},
            {'id': 'rehablec-w8-f8', 'category': 'Accessibility', 'front': 'Universal Design P3 vs P4 vs P5?', 'backHtml': 'P3 Simple (escalator/drawing manual) · P4 Perceptible (thermostat/voice) · P5 Error (double key/undo).'},
        ],
        'simulatorEnabled': False,
    }


def index_exam(idx, payload, label):
    idx.append({
        'id': f"exam:{payload['dataId']}",
        'route': payload['route'],
        'courseName': 'Principles of Rehabilitation',
        'examLabel': label,
        'year': 3,
        'kind': 'exam',
        'title': payload['h1'],
        'snippet': payload['subtitle'],
    })
    for s in payload['sections']:
        for c in s.get('summaryCards', []):
            idx.append({
                'id': f"{payload['dataId']}:sum:{s['id']}:{c['id']}",
                'route': payload['route'],
                'courseName': 'Principles of Rehabilitation',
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
                    'courseName': 'Principles of Rehabilitation',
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
    by_id = {s['id']: s for s in mid['sections']}

    # --- W1: Upgrade Intro card with missing REHABILITATION_1_2_1_.pdf Slides 1-9 & 14 ---
    w1 = reid_section(by_id['r1'], 'w1', 'Intro & Team', 'Week 1 — Intro, Objectives, Settings & Team')
    w1['source'] = 'المصدر: REHABILITATION_1_2_1_.pdf (26 slides — كامل) + أسئلة PT12 وPT11'
    w1_intro_upgrade = {
        'id': 'rehablec-w1-exact-slides',
        'title': '0. Exact Slides 1–9: Definition, 3 Objectives & 6 Means',
        'nodes': [
            {'kind': 'html', 'html': '<ul>'
             '<li><b>Exact Definition (Slide 2):</b> <i>"It is the process of making the person with a disability maximally able again and enhances his functional capacities through the application of rehabilitation principles and technique."</i></li>'
             '<li><b>3 Main Objectives (Slide 3):</b> (1) Adjustment to live/re-engage in society without physical/psychological/social problems · (2) Develop self-dependence &amp; be a productive member · (3) Assist patient to manage problems by himself, NOT depend on others.</li>'
             '<li><b>6 Means (Slides 4–7):</b> (1) Early cooperative teamwork · (2) Family involvement · (3) Community support (health agencies, social welfare, Ministry of Education) · (4) Modern methods (PT/OT/psych/vocational/AT) · (5) Maximum physical &amp; medical restoration to return to job · (6) Developing new skills for a new job according to residual disability.</li>'
             '</ul>'},
            {'kind': 'compare', 'title': 'Multidisciplinary Team Roles (Slide 14)', 'headers': ['Member', 'Core Role'], 'rows': [
                ['Physiatrist', 'Primary care physician &amp; gatekeeper for all services'],
                ['Nursing', 'Primary liaison between patient &amp; physician'],
                ['PT / OT', 'PT: gross motor strength &amp; mobility · OT: ADL &amp; safety barriers'],
                ['SLP', 'Speaking, hearing, reading, writing, understanding, communicating'],
                ['Orthotist / Prosthetist', 'Orthotist: bracing weak joints · Prosthetist: artificial body part'],
                ['Neuropsych / Social Work', 'Neuropsych: organic+psych · Social work: mental/social/economic/emotional'],
                ['Vocational / TR / ATP / Eng', 'Vocational: jobs · TR: leisure · ATP: daily aids · Engineer: design/fab · Vendor: supplies'],
            ]},
        ],
    }
    if w1['summaryCards']:
        w1['summaryCards'][0] = w1_intro_upgrade
    w1['summaryCards'].append({
        'id': 'rehablec-w1-pt11-note',
        'title': 'نقط مهمة من PT12 وPT11',
        'nodes': [{'kind': 'callout', 'html': '<b>Team Benefits:</b> Holistic/Coordination/Trust/Education/Independence = <b>Patient</b> · Communication between HCPs + respect for other disciplines = <b>HCP only</b>. · <b>Appell 1990 (Timing):</b> يفقد <b>3–4%</b> من القوة يومياً في السرير. · <b>Homebound:</b> normal inability to leave home. · <b>Transdisciplinary:</b> primary therapist leader يقلّل duplication of services.'}],
    })

    # --- W2: Disability Part 1 & Models ---
    w2 = reid_section(by_id['l2'], 'w2', 'Disability 1', 'Week 2 — Disability Part 1, Nagi & ICF')
    w2['summaryCards'].append({
        'id': 'rehablec-w2-extra',
        'title': 'إضافات المنصة وفخاخ الامتحانات',
        'nodes': [{'kind': 'callout', 'html': '<b>ICF (PT12 Quiz 1):</b> <code>Capacity</code> = CAN do (standard env.) · <code>Performance</code> = ACTUALLY do (usual env.). · <b>Environmental factors</b> هي اللي بتميّز ICF عن Nagi، و<b>Personal factors</b> NOT classified. · <b>Nagi:</b> decubitus ulcer &amp; pneumonia = <b>Secondary (indirect) impairments</b>. · <b>Body Function vs Structure:</b> shoulder structure = Structure (مش Function!). · <b>Ageusia</b> = loss of taste · <b>Dysgeusia</b> = abnormal taste.'}],
    })

    # --- W3: Causes, Prevention & Handicap ---
    w3 = reid_section(by_id['l3'], 'w3', 'Prevention & Handicap', 'Week 3 — Causes, Prevention & Handicap')
    w3['summaryCards'].append({
        'id': 'rehablec-w3-extra',
        'title': 'إضافات المنصة (Partially Sighted + Prevention Tools + IQ)',
        'nodes': [
            {'kind': 'html', 'html': '<ul>'
             '<li><b>Partially sighted (REHAB_4 p27):</b> residual vision <b>better than 3/60 but not better than 1/4</b> (blindness &lt; 3/60).</li>'
             '<li><b>IQ cutoffs (PT12 slide):</b> <b>≥125</b> Superior · <b>111–124</b> Above avg · <b>90–110</b> Average · <b>70–89</b> Borderline (PT11: 69–89) · <b>52–69</b> Mild (PT11: 52–67) · <b>36–51</b> Moderate · <b>20–35</b> Severe · <b>&lt;20</b> Profound.</li>'
             '<li><b>PT11 overlaps (Psychosis/MR):</b> Schizophrenia = loss of contact w/ reality + delusions · Manic phase = impulsive/talkative/overactive · Paresis = syphilis · Grand mal = major fit · Severe/Profound MR main activity = <b>Occupational therapy</b>.</li>'
             '</ul>'},
            {'kind': 'compare', 'title': 'Prevention Intervention Tools (REHAB_4 p16)', 'headers': ['Stage', 'Tools / Examples'], 'rows': [
                ['Primary', 'HRA, wellness portal, self-care book/classes, lifestyle coaching, exercise programming, health education (+ Ind: Vit-A, iron/folic, vaccines | Comm: trained dai, iodized salt)'],
                ['Secondary', '<b>Early detection</b>, biometric &amp; CVD screening, consumerism classes, compliance program, nurse help line'],
                ['Tertiary', 'On-site medical care, predictive/large case/maternity/utilization mgmt (+ schools for blind/deaf, grants-in-aid, PT/OT institutions)'],
            ]},
        ],
    })

    # --- W4: Function Assessment Part 1 ---
    w4 = reid_section(by_id['l4'], 'w4', 'Assessment 1', 'Week 4 — Function Assessment Part 1')
    w4['summaryCards'].append({
        'id': 'rehablec-w4-extra',
        'title': 'فروق الدرجات وفخاخ التقييم (مهم جداً)',
        'nodes': [{'kind': 'callout', 'html': '<b>Functional Exam (0–3):</b> 0 can’t do · <b>1 great assist</b> (PT12 Quiz 1 #2) · 2 minimal · 3 independent. · <b>Coordination (1–3 — REHAB_5 fix):</b> 1 = <b>Do movement</b> · 2 = with some difficulty · 3 = unable! · <b>Inspection vs Palpation:</b> presence of edema = Inspection · <b>TYPE of edema = Palpation</b> · <b>Scars = BOTH</b>. · <b>Gross</b> = extrapyramidal/cerebellum · <b>Fine</b> = cortical. · <b>Night pain</b> = cancer red flag · <b>Aggravating/alleviating</b> = Present history.'}],
    })

    # --- W5: Screening, FIM & Berg ---
    w5 = reid_section(by_id['l5'], 'w5', 'FIM & Berg', 'Week 5 — Screening, FIM & Berg Balance')
    w5['summaryCards'].append({
        'id': 'rehablec-w5-extra',
        'title': 'قواعد Mrs. M (FIM) وتصحيحات Berg وScreening',
        'nodes': [{'kind': 'callout', 'html': '<b>Vision:</b> normal every <b>2 yrs</b> · diabetic/glaucoma <b>6–12 mo</b>. · <b>Hearing:</b> Whisper vs Finger rub · hearing aids ↑ <b>cerumen</b>. · <b>Cognitive Onsets:</b> Delirium <b>hrs–days</b> · Depression <b>wks–mos</b> · Dementia <b>mos–yrs</b>. · <b>FIM:</b> 18 items (13M+5C), 7-level <b>ordinal</b> (NOT ratio), <b>72h</b> adm/DC, NO blanks (1 if untestable), <b>2 helpers = ALWAYS 1</b>, <b>Bathing 4/10 = 2 Max Assist</b> (NOT 3!), Soup = 5. · <b>Berg:</b> 14 objective items (max 56), NO gait, <b>&lt;45 = greater fall risk</b>, <b>8 pts</b> change, Item 11 = <b>360°</b>, unsure → <b>LOWEST</b> grade.'}],
    })

    # --- W6: Assistive Gait Devices ONLY (split cleanly from midterm l6!) ---
    l6_mid = by_id['l6']
    w6_cards = [copy.deepcopy(c) for c in l6_mid['summaryCards'] if any(tag in c['id'] for tag in ('-c1', '-c2', '-c3', '-c4'))]
    for c in w6_cards:
        c['id'] = 'rehablec-w6-' + c['id']
    w6_cards.append({
        'id': 'rehablec-w6-extra',
        'title': 'أرقام التركيب، العضلات وقاعدة السلالم',
        'nodes': [
            {'kind': 'html', 'html': '<ul>'
             '<li><b>Fitting:</b> P-bars <b>4" wider · 15–20°</b> elbow (6" ant.) · Walker/Cane <b>15–25°</b> · Axillary <b>2–3 fingers · 6" at 45° · 20–30°</b> · Forearm cuff <b>1–1.5"</b>, neutral wrist · Cane @ ulnar styloid / greater trochanter.</li>'
             '<li><b>Primary Muscles:</b> UE = scapular stabilizers/depressors, shoulder <b>EXTENSORS</b>, elbow extensors, finger <b>FLEXORS</b> | LE = hip extensors &amp; <b>ABDUCTORS</b>, knee ext/flex, ankle <b>DORSIFLEXORS</b>.</li>'
             '<li><b>5 Selection Factors:</b> Balance · Strength · Coordination · Functional needs · Weight-bearing status.</li>'
             '<li><b>Stairs &amp; Side:</b> Crutch/cane on <b>contralateral (unaffected)</b> side. Stairs: <b>"Up with the GOOD, Down with the BAD."</b></li>'
             '<li><b>WB %:</b> TTWB <b>15–20%</b> (Modified 3-pt) · PWB <b>35–40%</b> · FWB <b>100%</b>.</li>'
             '</ul>'},
        ],
    })
    w6_groups = []
    for g in l6_mid.get('mcqGroups', []):
        if 'wheelchair' not in g.get('title', '').lower():
            g2 = copy.deepcopy(g)
            for q in g2.get('questions', []):
                q['id'] = 'rehablec-w6-' + q['id']
            w6_groups.append(g2)
    w6_groups.append(core_qs_to_group('w6_gait', 'إضافات PT8 & Quiz 4 & Cases', 'rehablec-w6c'))
    w6 = {
        'id': 'w6',
        'label': 'Week 6 — Assistive Gait Devices (أنواع، تركيب، أنماط المشي)',
        'shortLabel': 'Gait Devices',
        'icon': '🩼',
        'source': 'المصدر: REHABILITATION_7.pdf / Rehabilitation_Lec_6.pdf (Slides 1–35) + Quiz 4 + Therapistata L6 Cases',
        'summaryCards': w6_cards,
        'mcqGroups': w6_groups,
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': [
            {'id': 'rehablec-w6-f1', 'category': 'Gait', 'front': 'Axillary crutch & Parallel bar fitting?', 'backHtml': 'Axillary: <b>2–3 fingers</b> · 6" at <b>45°</b> · 20–30°. P-bars: <b>4" wider</b> · 15–20°.'},
            {'id': 'rehablec-w6-f2', 'category': 'Gait', 'front': 'Stairs rule & Cane side?', 'backHtml': 'Cane/crutch in <b>contralateral</b> hand. Stairs: <b>Up w/ good, Down w/ bad</b>.'},
            {'id': 'rehablec-w6-f3', 'category': 'Gait', 'front': 'TTWB vs PWB % and Gait Pattern?', 'backHtml': 'TTWB <b>15–20%</b> (Modified 3-pt) · PWB <b>35–40%</b> · Swing-through = legs go PAST crutches.'},
        ],
        'simulatorEnabled': False,
    }

    w7 = build_w7_wheelchair(l6_mid)
    w8 = build_w8_accessibility()

    lec_sections = [w1, w2, w3, w4, w5, w6, w7, w8]

    total_qs = sum(len(g['questions']) for s in lec_sections for g in s.get('mcqGroups', []))
    total_cards = sum(len(s.get('summaryCards', [])) for s in lec_sections)
    total_fc = sum(len(s.get('flashcards', [])) for s in lec_sections)

    payload = {
        'route': '/year-3/rehabilitation/lectures',
        'dataId': 'year-3__rehabilitation__lectures',
        'courseId': 'y3-rehab',
        'courseName': 'Principles of Rehabilitation',
        'year': 3,
        'term': 1,
        'type': 'rev',
        'title': 'Principles of Rehabilitation — شرح المحاضرات (8 أسابيع)',
        'badge': 'Principles of Rehabilitation · المنهج كامل',
        'h1': 'مبادئ التأهيل — شرح الـ 8 أسابيع',
        'subtitle': 'Intro & Team · Disability · Prevention & Handicap · Assessment · FIM & Berg · Gait Devices · Wheelchair · Accessibility',
        'sections': lec_sections,
    }

    os.makedirs(os.path.dirname(LECTURES_JSON), exist_ok=True)
    with open(LECTURES_JSON, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f'Wrote {LECTURES_JSON} | {len(lec_sections)} weeks | {total_cards} cards | {total_qs} Qs | {total_fc} flashcards')

    # Refresh search-index.json cleanly (assert 0 fox- hits)
    idx = json.load(open(SEARCH_INDEX, encoding='utf-8'))
    drop_routes = {
        '/year-3/rehabilitation/lectures',
        '/year-3/rehabilitation/final',
    }
    idx = [x for x in idx if x.get('route') not in drop_routes]
    index_exam(idx, payload, 'شرح المحاضرات (8 أسابيع)')

    raw_len = len(build_raw_questions())
    idx.append({
        'id': 'exam:year-3__rehabilitation__final',
        'route': '/year-3/rehabilitation/final',
        'courseName': 'Principles of Rehabilitation',
        'examLabel': 'أسئلة الفاينل',
        'year': 3,
        'kind': 'exam',
        'title': f'مبادئ التأهيل — أسئلة الفاينل ({raw_len} سؤال)',
        'snippet': 'أسابيع 1–8 فقط (لحد Wheelchair وAccessibility) + 6 توصيل + 34 كارت أرقام + ورقة الأرقام',
    })

    fox_hits = [x for x in idx if 'fox-' in x.get('route', '') or 'fox-' in x.get('id', '')]
    assert len(fox_hits) == 0, f'Found private fox- routes in search-index.json: {fox_hits}'

    with open(SEARCH_INDEX, 'w', encoding='utf-8') as f:
        json.dump(idx, f, ensure_ascii=False)
    print(f'Updated {SEARCH_INDEX} -> {len(idx)} entries (0 fox- hits)')


if __name__ == '__main__':
    main()
