# -*- coding: utf-8 -*-
"""
Single source of truth for Principles of Rehabilitation (PT12 — Year 3 Term 1) Final Bank.
Professor: Dr. Mohamed Fathy (teaching Dr. Ahmed Torad's exact 8-week syllabus).
Exam: Wednesday Dec 30, 2026 | 12:30–1:30 PM | Electronic (1 hour).

STRICT SYLLABUS FILTER:
  INCLUDED (Weeks 1–8 ONLY):
    w1_intro, w2_disab1, w3_disab2, w4_assess1, w5_scales, w6_gait, w7_wheelchair, w8_access
  EXCLUDED:
    Week 9 (Inpatient/Positioning/Draping/Transfers/Gentile's)
    Week 10 (Classification of Rehab / Prosthesis / Calipers / Group Therapy)
    PT11-only extra topics (Proprioception, Vascular Disease, Communication)

Sources deduplicated verbatim:
  - PT12 Platform Quiz 1 (10 Qs) & PT12 Midterm Recall (4 items)
  - PT11 Midterm (15 W1-3 MCQs) & PT11 Final Recall (W1-3 overlap)
  - PT8 Final Exam (Jan 15, 2023 — W1-8 items)
  - Official KFS Quizzes 1–4 (Rehabilitation_Quizzes_Answers_.pdf)
  - Therapistata Q-Bank (Lec 1–8, incl. all 23 W7 Wheelchair & 20 W8 Accessibility Qs)
  - Rehab_Lec_5_Questions.pdf (Mrs. M FIM Clinical Vignettes)
  - PT6 Final (Mar 2021), PT7 Midterm (Nov 2021 W1-4), 2017 Final
  - PT12 Platform Slides (REHABILITATION_1_2_1..7, Rehabilitation_Lec_6 p36-66, Rehabilitation_Lec_7 p1-38)
"""

DUAL_OPTS = ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)']
TF_OPTS = ['True', 'False']


def q(uid, kind, text, options, correct_index, sources, topic,
      pt12=False, pt11=False, post_mid=False, hook='', correction='',
      weight=0, src_count_override=None):
    return {
        'uid': uid,
        'kind': kind,            # 'mcq' | 'tf'
        'text': text.strip(),
        'options': options,
        'correctIndex': correct_index,
        'sources': sources,
        'freq': src_count_override if src_count_override is not None else len(sources),
        'topic': topic,          # w1_intro..w8_access
        'pt12': pt12,
        'pt11': pt11,
        'post_mid': post_mid,
        'hook': hook.strip(),
        'correction': correction.strip(),
        'weight': weight,
    }


def build_raw_questions():
    items = [
        # =================================================================
        # 1. PT12 PLATFORM QUIZ 1 (10 Qs) & PT12 MIDTERM RECALL (4 items)
        # =================================================================
        q('p12_q1_iq60', 'mcq',
          "A person has an IQ of 60. According to the lecture's grading, this corresponds to:",
          ['Moderate mental retardation', 'Borderline intelligence', 'Severe mental retardation', 'Mild mental retardation'],
          3, ['PT12 Quiz 1 #1', 'PT12 Mid'], 'w3_disab2', pt12=True,
          hook='حسب سلايد PT12: Mild MR = 52–69 (فـ IQ 60 = Mild). احفظ: Borderline 70–89 · Mild 52–69 · Moderate 36–51 · Severe 20–35 · Profound <20.',
          correction='فرق أرقام مهم: سلايد PT12 كاتبة Mild = 52–69 و Borderline = 70–89، لكن سلايد PT11 كانت كاتبة 52–67 و 69–89.',
          weight=42),

        q('p12_q1_fx_g1', 'mcq',
          "In the functional neuromuscular examination, a patient who performs an activity 'with great assistance' is given which grade?",
          ['Grade 1', 'Grade 2', 'Grade 3', 'Grade 0'],
          0, ['PT12 Quiz 1 #2', 'Quiz 3 L4 #2', 'PT8 #12'], 'w4_assess1', pt12=True,
          hook='تقييم Functional Exam من 0 لـ 3: 0 = can’t do · 1 = great assistance · 2 = minimal assistance · 3 = without assistance.',
          weight=40),

        q('p12_q1_delirium', 'mcq',
          'An older adult was not confused yesterday but is confused today. Based on the cognitive screening lecture, which condition is MOST likely and requires prompt evaluation?',
          ['Depression (onset weeks to months)', 'Delirium (onset hours to days)', 'Normal aging', 'Dementia (onset months to years)'],
          1, ['PT12 Quiz 1 #3', 'Quiz 3 L5 #7'], 'w5_scales', pt12=True,
          hook='احفظ بداية الأعراض (onset): Delirium = ساعات لأيام (طارئة) · Depression = أسابيع لشهور · Dementia = شهور لسنين.',
          weight=40),

        q('p12_q1_berg41', 'mcq',
          'A patient scores 41/56 on the Berg Balance Scale. Which interpretation is correct?',
          ['The scale is invalid because it must include gait assessment', 'Functional balance; no fall risk', 'Greater risk of falling, since the score is below 45', 'The patient needs to be reassessed within 72 hours for discharge'],
          2, ['PT12 Quiz 1 #4', 'Quiz 3 L5 #6'], 'w5_scales', pt12=True,
          hook='Berg: أعلى درجة 56 (functional balance)، وتحت 45 (< 45) معناها GREATER risk of falling (مش moderate).',
          correction='تصحيح خطأ في Rehab_Hints p20: مكتوب >45 بالغلط، الصح < 45 = greater risk of falling.',
          weight=42),

        q('p12_q1_core_team', 'mcq',
          "In the guidelines for building a rehabilitation team, which group are the 'core members' who work together on the same unit every day and create the operational guidelines?",
          ['Physicians, nurses, social workers, and physical and occupational therapists', 'Vendors and assistive technology professionals', 'Consultants and resource persons', 'Dietitians, pharmacists, psychologists, and dentists'],
          0, ['PT12 Quiz 1 #5', 'PT11 Mid #15', 'PT11 Final', 'PT8 #2'], 'w1_intro', pt12=True, pt11=True,
          hook='First Level (Core): بيشتغلوا كل يوم في نفس الوحدة (Physicians, nurses, social workers, PT, OT). الـ Dietitians و Pharmacists و Psychologists = Second level (Extended).',
          weight=44),

        q('p12_q1_handicap', 'mcq',
          'In the comparison of impairment, disability, and handicap, which statement about HANDICAP is correct?',
          ['It is an individual-level limitation, e.g., inability to walk unassisted', 'It is the physical deviation from normal structure or function', 'It is objective and measurable at the body-organ (micro) level', 'It is a macro/societal-level experience related to the responses of others'],
          3, ['PT12 Quiz 1 #6', 'PT11 Final'], 'w3_disab2', pt12=True, pt11=True,
          hook='Impairment = organ/micro (measurable) · Disability = individual (measurable) · Handicap = macro/societal (NOT measurable/objective).',
          weight=40),

        q('p12_q1_sec_prev', 'mcq',
          'Which of the following is an example of SECONDARY prevention of disability?',
          ['Using iodised salt to prevent goiter', 'Iron and folic acid tablets for pregnant mothers', 'Early detection and treatment of trachoma and night blindness', 'Schools for blind and deaf children'],
          2, ['PT12 Quiz 1 #7', 'PT12 Mid'], 'w3_disab2', pt12=True,
          hook='أي early detection / screening = Secondary prevention. أما اليود والحديد = Primary، والمدارس الخاصة = Tertiary.',
          weight=40),

        q('p12_q1_nagi_sec', 'mcq',
          "In Nagi's model, a stroke patient develops a decubitus ulcer and pneumonia. These are best classified as:",
          ['Direct impairments', 'Functional limitations', 'Secondary (indirect) impairments', 'Pathology'],
          2, ['PT12 Quiz 1 #8'], 'w2_disab1', pt12=True,
          hook='قرح الفراش (decubitus ulcer) والالتهاب الرئوي بعد الجلطة مضاعفات غير مباشرة = Secondary (indirect) impairments.',
          weight=38),

        q('p12_q1_icf_cap', 'mcq',
          'According to the ICF, what a person can do in a standard environment and what they actually do in their usual environment are called, respectively:',
          ['Impairment and participation', 'Capacity and performance', 'Performance and capacity', 'Activity and body function'],
          1, ['PT12 Quiz 1 #9'], 'w2_disab1', pt12=True,
          hook='احفظ الترتيب: CAN do (standard) = Capacity | ACTUALLY do (usual) = Performance.',
          weight=40),

        q('p12_q1_fim_desc', 'mcq',
          'Which statement about the Functional Independence Measure (FIM) is correct?',
          ['The admission assessment is done within 72 hours before discharge', 'It is specific to stroke patients only', 'It has 14 items scored on a 5-point scale and excludes gait', 'It has 18 items on a 7-level scale, split into motor and cognition subscales'],
          3, ['PT12 Quiz 1 #10', 'Quiz 3 L5 #1'], 'w5_scales', pt12=True,
          hook='FIM = 18 item (13 motor + 5 cognition)، مقياس من 7 درجات (ordinal)، المجموع 18–126، بيتجمع خلال 72 ساعة من الدخول وقبل الخروج.',
          weight=42),

        q('p12_mid_iq45', 'mcq',
          'A child with an IQ of 45 is classified as:',
          ['Mild mental retardation (52–69)', 'Moderate mental retardation (36–51)', 'Severe mental retardation (20–35)', 'Borderline intelligence (70–89)'],
          1, ['PT12 Mid', 'PT11 Mid #4', 'PT11 Final'], 'w3_disab2', pt12=True, pt11=True,
          hook='IQ 45 جوه مدى 36–51 = Moderate mental retardation (السؤال اتكرر في PT11 و PT12!).',
          weight=42),

        q('p12_mid_sec_tf', 'tf',
          'The primary objective of secondary prevention is early detection and prompt intervention to prevent escalation.',
          TF_OPTS, 0, ['PT12 Mid'], 'w3_disab2', pt12=True,
          hook='True — هدف الـ secondary prevention الأساسي هو الكشف المبكر (early detection).',
          weight=34),

        q('p12_mid_hiv_tf', 'tf',
          'HIV, herpes, and AIDS are classified as non-communicable diseases causing disability.',
          TF_OPTS, 1, ['PT12 Mid', 'PT8 #7', 'Quiz 2 L3 #2'], 'w3_disab2', pt12=True,
          hook='False — دي أمراض معدية (Communicable diseases). الـ non-communicable زي السكر والسرطان والروماتويد.',
          weight=36),

        # =================================================================
        # 2. WEEK 7: WHEELCHAIR (POST-MIDTERM — HIGHEST FINAL WEIGHT!)
        # =================================================================
        q('w7_who_def_tf', 'tf',
          "The WHO defines a wheelchair as 'a device providing wheeled mobility and seating support for a person with difficulty in walking or moving about'.",
          TF_OPTS, 0, ['Therapistata L7 #1', 'Lec 6 Slide 38'], 'w7_wheelchair', post_mid=True,
          hook='تعريف WHO بالنص في سلايد Wheelchair p38.', weight=30),

        q('w7_front_caster_tf', 'tf',
          'The front caster is the ring that the patient rolls to propel the wheelchair.',
          TF_OPTS, 1, ['Therapistata L7 #2', 'Lec 6 Slide 41'], 'w7_wheelchair', post_mid=True,
          hook='False — الحلقة اللي المريض بيدفع بيها اسمها handrim / pushrim. الـ caster دي العجلات الصغيرة القدام.', weight=30),

        q('w7_design_dep_tf', 'tf',
          'The design of a wheelchair does NOT depend on the materials and technology available where the wheelchair is made and used.',
          TF_OPTS, 1, ['Therapistata L7 #9', 'Lec 6 Slide 40'], 'w7_wheelchair', post_mid=True,
          hook='False — حسب WHO تصميم الكرسي بيعتمد على 3 حاجات: (1) احتياجات المستخدم الجسدية، (2) البيئة، (3) الخامات والتكنولوجيا المتاحة.', weight=26),

        q('w7_cushion_tf', 'tf',
          'A wheelchair cushion helps relieve pressure at the ischial tuberosities to prevent pressure sores.',
          TF_OPTS, 0, ['Therapistata L7 #10'], 'w7_wheelchair', post_mid=True,
          hook='True — الـ cushion بتوزّع الضغط وتمنع قرح الفراش عند ischial tuberosities.',
          correction='ملاحظة صياغة في Therapistata L7 #10: كان كاتب "make friction" كخطأ مطبعي، والمقصود reduce/minimize friction لمنع القرح.',
          weight=26),

        q('w7_size_measure', 'mcq',
          'What do you measure to determine a wheelchair size for a patient?',
          ['Waist circumference', 'Hip width and weight', 'Both a and b', 'Neither a nor b'],
          1, ['Quiz 4 #6', 'Therapistata Q4 #9'], 'w7_wheelchair', post_mid=True,
          hook='لتحديد مقاس الكرسي (وخصوصاً standard vs heavy duty): Hip width و Weight.', weight=34),

        q('w7_std_vs_hd', 'mcq',
          'Which wheelchair is basic, durable, non-adjustable, and commonly used in hospitals and airports for short-term use?',
          ['Standard wheelchair', 'Heavy duty wheelchair', 'Sports wheelchair', 'Reclining wheelchair'],
          0, ['Therapistata L7 #11', 'Lec 6 Slide 44'], 'w7_wheelchair', post_mid=True,
          hook='Standard W/C = مستشفيات ومطارات، استخدام مؤقت، chrome، non-adjustable.', weight=32),

        q('w7_heavy_duty', 'mcq',
          'Heavy duty wheelchair is typically covered by insurance if the patient weighs more than:',
          ['120–150 lbs (up to 300 lbs)', '200–250 lbs (up to 600 lbs)', '350–400 lbs (up to 800 lbs)', '100 lbs only'],
          1, ['Lec 6 Slide 45', 'Quiz 4 #26'], 'w7_wheelchair', post_mid=True,
          hook='Heavy duty W/C: وزن > 200–250 lbs (يشيل لحد 600 lbs) + reinforced back and seat.', weight=34),

        q('w7_std_vs_sports_q26', 'mcq',
          'According to types of wheelchair: (a) Features of standard wheelchair include reinforced back and seat. (b) Features of sports wheelchair include no arm rests.',
          DUAL_OPTS, 1, ['Quiz 4 #26', 'PT8 #19', 'Lec 6 Slide 45/48'], 'w7_wheelchair', post_mid=True,
          hook='Reinforced back & seat = Heavy Duty (مش Standard!). أما Sports W/C ففعلاً: no arm rests، low-profile back، light weight، angled wheels.', weight=36),

        q('w7_sports_q18', 'mcq',
          'Features of sports wheelchair: (a) Low profile back. (b) Reinforced back and seat.',
          DUAL_OPTS, 0, ['Quiz 4 #18', 'Therapistata L7 #14'], 'w7_wheelchair', post_mid=True,
          hook='Sports W/C: low profile back + lightweight frame + no armrests + foot bar + narrow angled wheels (انتبه لاحتكاك العجل المائل).', weight=34),

        q('w7_sports_arm_dual', 'mcq',
          'Sports wheelchair features: (a) Arm rests included. (b) Lightweight frame.',
          DUAL_OPTS, 1, ['Therapistata L7 #14'], 'w7_wheelchair', post_mid=True,
          hook='Sports W/C ملوش مساند ذراع (NO armrests)، ووزنه خفيف (lightweight frame).', weight=30),

        q('w7_peds_dual', 'mcq',
          'Pediatric wheelchair considerations: (a) Allows a variety of positions. (b) Considers caregiver height.',
          DUAL_OPTS, 2, ['Therapistata L7 #12', 'Lec 6 Slide 46'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح! كرسي الأطفال بيسمح بأوضاع متنوعة وبيراعي طول الـ caregiver.', weight=28),

        q('w7_amp_vs_indoor', 'mcq',
          'Specialized wheelchairs: (a) Indoor wheelchair has axle 2 inches behind the COG and anti-tippers. (b) Amputee wheelchair has drive wheels in the front.',
          DUAL_OPTS, 3, ['Therapistata L7 #13', 'Lec 6 Slide 42/47'], 'w7_wheelchair', post_mid=True,
          hook='متبدّلين! Amputee W/C = axle 2" behind COG + wheels further back + anti-tippers. Indoor W/C = drive wheels in the FRONT.', weight=36),

        q('w7_power_vs_recl', 'mcq',
          'Patients who have upper extremity (UE) impairments typically use:',
          ['Power wheelchair', 'Reclining wheelchair', 'Both a and b', 'Neither a nor b'],
          0, ['Quiz 4 #5', 'Therapistata L7 #15', 'Lec 6 Slide 49'], 'w7_wheelchair', post_mid=True,
          hook='UE impairments = Power wheelchair (شرط: strength, coordination, ability to safely operate).', weight=36),

        q('w7_recl_dual', 'mcq',
          'Reclining wheelchairs are indicated for: (a) Blood pressure (BP) control when unable to stay upright. (b) Gravity assist for trunk balance.',
          DUAL_OPTS, 2, ['Therapistata L7 #16', 'PT8 #22', 'Quiz 4 #28'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح! Reclining W/C: gravity assist للـ trunk + BP control + pressure relief (ulcers) + rear wheels further back + anti-tippers.', weight=36),

        q('w7_recl_vs_stair', 'mcq',
          'According to reclining wheelchairs: (a) Rear wheels are further back. (b) Ability to go up and down steps and obstacles without assistance.',
          DUAL_OPTS, 0, ['Quiz 4 #20', 'Therapistata L7 #17/#19'], 'w7_wheelchair', post_mid=True,
          hook='(a) صح لـ Reclining. أما طلوع ونزول السلالم بدون مساعدة ده Stair-climbing W/C (FDA approved، ومعظم التأمينات مش بتغطّيه).', weight=34),

        q('w7_antitip_dual', 'mcq',
          'Anti-tippers frequently installed on reclining wheelchairs: (a) Reclining wheelchairs use them. (b) Power wheelchairs are the main ones described with them.',
          DUAL_OPTS, 0, ['Therapistata L7 #18', 'Lec 6 Slide 50'], 'w7_wheelchair', post_mid=True,
          hook='حسب سلايد 50: Reclining W/C = anti-tippers frequently installed (can be difficult, but SAFER).', weight=28),

        q('w7_stair_dual', 'mcq',
          'Stair climbing wheelchairs: (a) Not covered by most insurances. (b) Enable going up and down steps and obstacles without assist.',
          DUAL_OPTS, 2, ['Therapistata L7 #19', 'Lec 6 Slide 51'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح — وكمان FDA approved.', weight=30),

        q('w7_fold_q32', 'mcq',
          'Which type of wheelchair can be folded?',
          ['Sports wheelchair', 'Manual wheelchair', 'Both a and b', 'Neither a nor b'],
          1, ['Quiz 4 #32'], 'w7_wheelchair', post_mid=True,
          hook='حسب مفتاح Quiz 4: Manual wheelchair (Standard) هو اللي بيتطبّق.', weight=30),

        q('w7_fit_width_q33', 'mcq',
          'Evaluating wheelchair fit: (a) To measure seat width, measure the widest part at level of greater trochanter. (b) To measure seat length, subtract 5 inches.',
          DUAL_OPTS, 0, ['Quiz 4 #33', 'Lec 6 Slide 52/54'], 'w7_wheelchair', post_mid=True,
          hook='Seat Width: أعرض جزء عند greater trochanter + 2 inches (إنش لكل جنب). Seat Length: subtract 2 inches (1–2") مش 5 inches!', weight=36),

        q('w7_fit_width_wide_tf', 'tf',
          'If seat width is too wide, it causes poor propulsion, difficulty fitting through doors, and postural deviation.',
          TF_OPTS, 0, ['Therapistata L7 #3', 'Lec 6 Slide 53'], 'w7_wheelchair', post_mid=True,
          hook='True — Too wide = poor propulsion + door fit + postural deviation. أما Too narrow = skin irritation + inhibits transfer ease.', weight=32),

        q('w7_fit_swap_q19', 'mcq',
          'Evaluating wheelchair fit: (a) Measure lateral leg from posterior buttock to popliteal fold to evaluate seat height. (b) Measure from heel to popliteal fold to evaluate seat length.',
          DUAL_OPTS, 3, ['Quiz 4 #19', 'PT8 #21', 'Lec 6 Slide 54/56'], 'w7_wheelchair', post_mid=True,
          hook='متبدّلين! Posterior buttock → popliteal fold = Seat LENGTH (−2"، يسع 2–3 صوابع). Heel → popliteal fold = Seat HEIGHT (+2" للـ footrest).', weight=38),

        q('w7_fit_len_tf', 'tf',
          'Measure lateral leg from posterior buttock to popliteal fold and subtract 2 inches to calculate seat height.',
          TF_OPTS, 1, ['Therapistata L7 #4', 'Lec 6 Slide 54'], 'w7_wheelchair', post_mid=True,
          hook='False — ده حساب Seat LENGTH (Depth)، مش seat height!', weight=32),

        q('w7_fit_short_tf', 'tf',
          'If seat length is too short, it can cause skin irritation on the back of the thigh and increased weight on the ischial tuberosities.',
          TF_OPTS, 0, ['Therapistata L7 #5', 'Lec 6 Slide 55'], 'w7_wheelchair', post_mid=True,
          hook='True — Too short length = skin irritation back of thigh + ↓ back stability + ↑ weight on ischial tuberosities.', weight=32),

        q('w7_fit_popl_q1', 'mcq',
          'Evaluating wheelchair fit: (a) Skin breakdown at popliteal fossa is the result of too wide wheelchair. (b) Increased weight to ischial tuberosities is the result of too short wheelchair.',
          DUAL_OPTS, 1, ['Quiz 4 #1', 'PT8 #19', 'Lec 6 Slide 55'], 'w7_wheelchair', post_mid=True,
          hook='(a) غلط لأن قرحة popliteal fossa بسبب seat length TOO LONG! (b) صح: ↑ weight on ischial tuberosities مع too short (length أو height).', weight=38),

        q('w7_fit_height_q11', 'mcq',
          'To measure seat height: (a) Measure from heel to popliteal fold. (b) Add 2 inches (for footrest height).',
          DUAL_OPTS, 2, ['Quiz 4 #11', 'PT8 #21', 'Lec 6 Slide 56'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح! والقدم لازم تكون مرتفعة 2 inches عن الأرض وزاوية Hip/Knee = 90°/90°.', weight=36),

        q('w7_fit_poor_ue', 'mcq',
          'Poor UE function and poor transfers are the result of:',
          ['Too long wheelchair', 'Too short wheelchair', 'Both a and b', 'Neither a nor b'],
          3, ['Quiz 4 #3', 'PT8 #20', 'Lec 6 Slide 61'], 'w7_wheelchair', post_mid=True,
          hook='Neither! Poor UE function / poor transfers بتحصل لما الـ Armrest height يكون TOO HIGH (وكمان too low بيضعف الـ transfers).', weight=36),

        q('w7_fit_hip_angle', 'mcq',
          'Evaluating wheelchair fit: (a) Increased hip angle is the result of too short wheelchair height. (b) Increased weight to ischial tuberosities is the result of too wide wheelchair.',
          DUAL_OPTS, 0, ['Quiz 4 #34', 'Lec 6 Slide 59'], 'w7_wheelchair', post_mid=True,
          hook='Seat height too SHORT = lowered footrests + ↑ hip angle + ↑ weight on ischial tuberosities (مش too wide!).', weight=34),

        q('w7_fit_arm_tf', 'tf',
          'To calculate armrest height, measure from buttock to olecranon process with elbow at 90°, then add 1 inch plus seat cushion height if used.',
          TF_OPTS, 0, ['Therapistata L7 #7', 'Lec 6 Slide 60'], 'w7_wheelchair', post_mid=True,
          hook='True — ومن ورا لازم يبان مثلث (backrest + humerus + armrest) مع أكتاف مرتاحة.', weight=32),

        q('w7_fit_trap_tf', 'tf',
          'Fatigue of the lengthened trapezius occurs if the armrest height is too high.',
          TF_OPTS, 1, ['Therapistata L7 #8', 'Lec 6 Slide 61'], 'w7_wheelchair', post_mid=True,
          hook='False — Fatigue of lengthened trap + slump posture بتحصل لو الـ armrest TOO LOW. أما too high فبترفع الكتف وتعمل postural deviations.', weight=34),

        q('w7_fit_back_q16', 'mcq',
          'To measure back height: (a) Measure from buttock on seat to bottom line of axillary fold. (b) Should be able to fit 4 fingers between top of seat back and axilla.',
          DUAL_OPTS, 2, ['Quiz 4 #16', 'Lec 6 Slide 63'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح! وكمان بنطرح 4 inches (subtract 4"). لو كاتب 7 fingers تبقى False.', weight=36),

        q('w7_fit_back_7f_tf', 'tf',
          'For proper wheelchair back height, you should be able to fit 7 fingers between the top of the seat back and the axilla.',
          TF_OPTS, 1, ['Therapistata L7 #6', 'Lec 6 Slide 63'], 'w7_wheelchair', post_mid=True,
          hook='False — الصح 4 fingers (subtract 4 inches).', weight=30),

        q('w7_fit_post_dev', 'mcq',
          'Postural deviations occur if: (a) Armrest height is too high. (b) Seat width is too wide.',
          DUAL_OPTS, 2, ['Therapistata L7 #23', 'Lec 6 Slide 53/61'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح! الاتنين بيعملوا postural deviations.', weight=32),

        q('w7_bony_q17', 'mcq',
          'Bony weight-bearing areas include: (a) Head plate (ears). (b) Greater trochanters.',
          DUAL_OPTS, 2, ['Quiz 4 #17', 'Therapistata L7 #20', 'Lec 7 Notes p14'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين صح! مناطق العظم: ischial tuberosities, coccyx, greater trochanters, spinous processes, head plate/ears, back of head, elbows, knees, ankles & heels.', weight=34),

        q('w7_bony_nose_tf', 'tf',
          'Bony weight-bearing areas in a wheelchair include the tip of the nose.',
          TF_OPTS, 1, ['PT8 #20/#49'], 'w7_wheelchair', post_mid=True,
          hook='False — اتكرر مرتين في فاينل PT8! طرف الأنف مش منطقة تحميل وزن في الكرسي.', weight=34),

        q('w7_risk_press_dual', 'mcq',
          'Risk factors for pressure areas in wheelchair users include: (a) Good nutrition. (b) Minimum perspiration.',
          DUAL_OPTS, 3, ['Therapistata L7 #21', 'Lec 6 Slide 65–66'], 'w7_wheelchair', post_mid=True,
          hook='الاتنين عكس الصح! الـ Risk factors: poor nutrition، excessive perspiration، incontinence (uric acid)، poor sensation، limited UE، postural deformities، hours in chair.', weight=30),

        # =================================================================
        # 3. WEEK 8: ACCESSIBILITY & UNIVERSAL DESIGN (POST-MIDTERM!)
        # =================================================================
        q('w8_access_indep_tf', 'tf',
          'Accessibility should provide the greatest degree of independence and safety.',
          TF_OPTS, 0, ['Therapistata L8 #1', 'Lec 7 Slide 6'], 'w8_access', post_mid=True,
          hook='True — أول سلايد في Accessibility: greatest degree of independence & safety (جوه البيت وبره عند العربية).', weight=30),

        q('w8_ud_def_tf', 'tf',
          'Universal design is the design of products and environments to be usable by all people, to the greatest extent possible, WITH adaptation or specialized design.',
          TF_OPTS, 1, ['Therapistata L8 #2', 'Lec 7 Slide 7'], 'w8_access', post_mid=True,
          hook='False — فخ كلمة واحدة! التعريف الصح WITHOUT adaptation or specialized design.', weight=38),

        q('w8_ud_p1_equit', 'tf',
          'Universal design principle — Equitable Use: example includes power doors with sensors at entrances convenient for all users.',
          TF_OPTS, 0, ['Therapistata L8 #3', 'Lec 7 Slide 8'], 'w8_access', post_mid=True,
          hook='True — Principle 1 (Equitable Use): power doors with sensors + adaptable seating in theaters/arenas.', weight=34),

        q('w8_ud_p2_flex', 'tf',
          'Flexibility in Use means the design accommodates a wide range of individual preferences and abilities (e.g., scissors for right/left-handed users).',
          TF_OPTS, 0, ['Therapistata L8 #4', 'Lec 7 Slide 9'], 'w8_access', post_mid=True,
          hook='True — Principle 2 (Flexibility in Use): مقص لليمين والشمال + ATM بـ visual/tactile/audible feedback.', weight=34),

        q('w8_ud_p3_swap', 'mcq',
          'Universal design principles: (a) Principle (3) includes Flexibility in use. (b) Principle (7) provides adequate space for the use of assistive devices or personal assistance.',
          DUAL_OPTS, 1, ['PT8 #23', 'PT8 T/F #30', 'Lec 7 Slide 10/14'], 'w8_access', post_mid=True,
          hook='Principle 3 = Simple & Intuitive Use (مش Flexibility اللي هي رقم 2!). Principle 7 = Size & Space for Approach and Use.', weight=38),

        q('w8_ud_p3_ex', 'mcq',
          'Which of the following is an example of Principle 3 (Simple and Intuitive Use)?',
          ['Power doors with sensors', 'A moving sidewalk/escalator and an instruction manual with drawings and no text', 'A double-cut car key', 'Touch lamps without a switch'],
          1, ['Lec 7 Slide 10'], 'w8_access', post_mid=True,
          hook='Simple & Intuitive = سهل الفهم بدون لغة أو خبرة: escalator/moving sidewalk + manual بالرسومات بدون نص.', weight=34),

        q('w8_ud_p4_perc', 'mcq',
          'Tactile, visual, and audible instructions on a thermostat, and redundant voice signage in airports, are examples of:',
          ['Equitable Use (P1)', 'Simple and Intuitive Use (P3)', 'Perceptible Information (P4)', 'Tolerance for Error (P5)'],
          2, ['Lec 7 Slide 11'], 'w8_access', post_mid=True,
          hook='Perceptible Information (P4): توصيل المعلومات بطرق متعددة (لمس/صوت/رؤية) زي thermostat ولافتات المطار.', weight=34),

        q('w8_ud_p5_tf', 'tf',
          'Simple and Intuitive Use minimizes hazards and adverse consequences of accidental or unintended actions.',
          TF_OPTS, 1, ['Therapistata L8 #5', 'Lec 7 Slide 12'], 'w8_access', post_mid=True,
          hook='False — ده تعريف Principle 5: Tolerance for Error (زي مفتاح العربية المزدوج وزرار Undo).', weight=34),

        q('w8_ud_p5_ex', 'mcq',
          'A double-cut car key and an "undo" feature in computer software illustrate:',
          ['Tolerance for Error (P5)', 'Low Physical Effort (P6)', 'Flexibility in Use (P2)', 'Size and Space for Approach (P7)'],
          0, ['Lec 7 Slide 12'], 'w8_access', post_mid=True,
          hook='Tolerance for Error (P5) = يقلل خطر الغلط: double-cut key + undo.', weight=34),

        q('w8_ud_p6_tf', 'tf',
          'Low Physical Effort (P6) examples include lever/loop handles on doors and touch lamps operated without a switch.',
          TF_OPTS, 0, ['Therapistata L8 #6', 'Lec 7 Slide 13'], 'w8_access', post_mid=True,
          hook='True — Principle 6 (Low Physical Effort): أكر lever/loop + touch lamps.', weight=32),

        q('w8_ud_p7_dual', 'mcq',
          'Examples of Size and Space for Approach and Use (P7): (a) Controls on the front and clear floor space around appliances/mailboxes. (b) Wide gates at subway stations.',
          DUAL_OPTS, 2, ['Therapistata L8 #20', 'Lec 7 Slide 14'], 'w8_access', post_mid=True,
          hook='الاتنين صح — P7: مساحة مناسبة للوصول والاستخدام.', weight=32),

        q('w8_ramp_slope_tf', 'tf',
          'According to ADA specifications, ramps may have a maximum slope of 1:20.',
          TF_OPTS, 1, ['Therapistata L8 #7', 'Lec 7 Slide 15'], 'w8_access', post_mid=True,
          hook='False — أقصى ميل للرامب = 1:12 (يعني كل 1 بوصة ارتفاع تحتاج 12 بوصة طول). أما Cross slope فهو < 1:50.', weight=38),

        q('w8_ramp_edges_tf', 'tf',
          'All edges of an ADA ramp must be protected to keep anyone from slipping off.',
          TF_OPTS, 0, ['Therapistata L8 #8', 'Lec 7 Slide 15'], 'w8_access', post_mid=True,
          hook='True — لازم حماية كل حواف الرامب.', weight=28),

        q('w8_ramp_width_land', 'mcq',
          'ADA ramp specifications include: (a) Minimum width of 36 inches. (b) Top and bottom landings at least 60 inches long.',
          DUAL_OPTS, 2, ['Lec 7 Slide 15'], 'w8_access', post_mid=True,
          hook='الاتنين صح! عرض الرامب ≥ 36 بوصة، وطول الـ landing فوق وتحت ≥ 60 بوصة (وبعرض الرامب).', weight=36),

        q('w8_ramp_handrail', 'mcq',
          'ADA ramp specifications: (a) Landing size must be at least 5 feet square. (b) Handrails on both sides if rise > 6 inches or length > 72 inches.',
          DUAL_OPTS, 2, ['Therapistata L8 #11', 'Lec 7 Slide 18'], 'w8_access', post_mid=True,
          hook='الاتنين صح! Landing = 5 ft × 5 ft (60")، ودرابزين على الجنبين لو rise > 6" أو length > 72".', weight=36),

        q('w8_ramp_cross_thresh', 'mcq',
          'ADA ramp & entry specs: (a) Cross slope must be less than 1:50 with slip-resistant surface. (b) Max threshold height is 3/4" (19 mm) for exterior sliding doors and 1/2" (13 mm) for other doors.',
          DUAL_OPTS, 2, ['Therapistata L8 #10', 'Lec 7 Slide 18'], 'w8_access', post_mid=True,
          hook='الاتنين صح! احفظ: Cross slope < 1:50 · Threshold: 3/4" (sliding) و 1/2" (other doors).', weight=36),

        q('w8_ramp_pros_cons', 'mcq',
          'According to ADA ramps: (a) A level landing is required at the bottom and top of the ramp. (b) A disadvantage of ramps is providing gentle incline when accessing and exiting the home.',
          DUAL_OPTS, 0, ['PT8 #24', 'Therapistata L8 #12', 'Lec 7 Slide 20'], 'w8_access', post_mid=True,
          hook='(a) صح. (b) غلط لأن gentle incline دي ميزة (PRO) مش عيب! العيوب: كبير وشكلو بارز، طويل، وبيحتاج صيانة.', weight=36),

        q('w8_ramp_cons_dual', 'mcq',
          'Cons of ramps include: (a) Provide gentle incline when accessing home. (b) Provide independence and safe access for wheelchair users.',
          DUAL_OPTS, 3, ['Therapistata L8 #12', 'Lec 7 Slide 20'], 'w8_access', post_mid=True,
          hook='الاتنين PROS (مميزات) مش عيوب!', weight=30),

        q('w8_lift_cons_dual', 'mcq',
          'Cons of lifts include: (a) Depend on electrical power. (b) Require less space.',
          DUAL_OPTS, 0, ['Therapistata L8 #13', 'Lec 7 Slide 23'], 'w8_access', post_mid=True,
          hook='(a) عيب (وكمان يحتاج battery backup بتكلفة). (b) ميزة (less space, less maintenance, less travel distance).', weight=34),

        q('w8_lift_door_pt8', 'mcq',
          'Accessibility specs: (a) Disadvantage of lift is depending on electrical power. (b) Clear height of a door opening is 50 inches.',
          DUAL_OPTS, 0, ['PT8 #25', 'Lec 7 Slide 23/26'], 'w8_access', post_mid=True,
          hook='ارتفاع فتحة الباب الصافي (clear height) ≥ 80 inches مش 50! والعرض ≥ 32 inches.', weight=36),

        q('w8_door_width_tf', 'tf',
          'The clear width of a door opening must be a minimum of 32 inches (measured at 90° open).',
          TF_OPTS, 0, ['Therapistata L8 #9', 'Lec 7 Slide 24–25'], 'w8_access', post_mid=True,
          hook='True — Door clear width ≥ 32" (الباب مفتوح 90°) · Clear height ≥ 80".', weight=36),

        q('w8_door_handles', 'mcq',
          'Accessible door handles are those that can be operated:',
          ['By tightly grasping to pull open', 'By pinching down on a thumb latch', 'Without tightly grasping, pinching, or twisting (e.g., lever or loop handles)', 'Only with two hands'],
          2, ['Lec 7 Slide 27–28'], 'w8_access', post_mid=True,
          hook='Accessible handles = lever أو loop handles (بدون grasping/pinching/twisting).', weight=32),

        q('w8_stairs_nosing_tf', 'tf',
          'The maximum nosing projection of stairs is 2.5 inches.',
          TF_OPTS, 1, ['PT8 T/F #26', 'Lec 7 Slide 29'], 'w8_access', post_mid=True,
          hook='False — أقصى بروز (nosing projection) = 1.5 inches (1½") فقط! وبميل سفلي ≥ 60°.', weight=36),

        q('w8_stairs_dual', 'mcq',
          'Stairs specifications: (a) 1½" maximum nosing projection with undersides sloped at minimum 30° from horizontal. (b) 11" minimum wide treads, uniform riser heights and tread widths.',
          DUAL_OPTS, 1, ['Therapistata L8 #14', 'Lec 7 Slide 29'], 'w8_access', post_mid=True,
          hook='(a) غلط لأن زاوية الميل السفلية ≥ 60° مش 30°! (b) صح: tread ≥ 11" و uniform.', weight=36),

        q('w8_stairs_extra', 'mcq',
          'ADA stairs specs: (a) Handrail has 12" horizontal projection at top (plus 12" extension at bottom). (b) A riser height difference of only 1/8" is enough to cause someone to trip.',
          DUAL_OPTS, 2, ['Lec 7 Slide 29'], 'w8_access', post_mid=True,
          hook='الاتنين صح! احفظ: 12" extension للدرابزين · فرق 1/8" في الـ riser كافي يوقع حد.', weight=32),

        q('w8_elev_call_lant', 'mcq',
          'Elevator specifications: (a) Hall call buttons — 42" to centerline. (b) Hall lantern fixtures — 72" minimum to centerline.',
          DUAL_OPTS, 2, ['Therapistata L8 #15', 'Lec 7 Slide 31'], 'w8_access', post_mid=True,
          hook='الاتنين صح! Call buttons = 42" · Lantern = 72" min · Door reopening = 5" & 29".', weight=36),

        q('w8_elev_car_light', 'mcq',
          'Elevator specifications: (a) Car size — 54" deep by 80" wide minimum (68" wide alternate). (b) Illumination levels — not less than 5 foot-candles.',
          DUAL_OPTS, 2, ['Therapistata L8 #16', 'Lec 7 Slide 31'], 'w8_access', post_mid=True,
          hook='الاتنين صح! 54"×80" (68" alt) · ≥ 5 foot-candles.', weight=34),

        q('w8_elev_controls', 'mcq',
          'Elevator car control buttons height (maximum) is:',
          ['42" side / 35" front', '54" side approach / 48" front approach', '60" side / 54" front', '72" side / 48" front'],
          1, ['Lec 7 Slide 31'], 'w8_access', post_mid=True,
          hook='Car floor buttons: 54" max (side) · 48" max (front) · Emergency controls: 35" min · Emergency comm: 48" max.', weight=34),

        q('w8_toilet_height_tf', 'tf',
          'According to ADA specifications, the height of the toilet seat is 33 inches.',
          TF_OPTS, 1, ['PT8 T/F #27', 'Lec 7 Slide 33'], 'w8_access', post_mid=True,
          hook='False — ارتفاع مقعد التواليت = 17"–19" فقط (مش 33"!).', weight=36),

        q('w8_toilet_grab_dual', 'mcq',
          'Toilet specifications: (a) Grab bars required — 42" rear grab bar, 36" side grab bar. (b) Flush controls maximum 44", mounted on the wide side of toilet areas.',
          DUAL_OPTS, 1, ['Therapistata L8 #17', 'Lec 7 Slide 33'], 'w8_access', post_mid=True,
          hook='(a) متبدّلين! الصح: 36" REAR grab bar · 42" SIDE grab bar! (b) صح: Flush ≤ 44" على الجنب الواسع.', weight=38),

        q('w8_sink_rim_knee', 'mcq',
          'Sink specifications: (a) 34" maximum to rim or counter surface. (b) 29" minimum clear knee space to bottom of apron.',
          DUAL_OPTS, 2, ['Therapistata L8 #18', 'Lec 7 Slide 36'], 'w8_access', post_mid=True,
          hook='الاتنين صح! Rim ≤ 34" · Knee space ≥ 29" · Bottom of sink bowl ≥ 27".',
          correction='تصحيح خطأ في Important_numbers_in_lec_8_rehab_A7.pdf p4: كاتب 35" بالغلط، السلايد الأصلية (p36) كاتبة 34" max to rim.',
          weight=38),

        q('w8_sink_approach', 'mcq',
          'Sink specifications: (a) Faucets operable with closed fist. (b) 30" wide by 48" deep clear floor space for BACKWARD approach.',
          DUAL_OPTS, 0, ['Therapistata L8 #19', 'Lec 7 Slide 36'], 'w8_access', post_mid=True,
          hook='(a) صح: closed fist. (b) غلط: المساحة 30"×48" للـ FORWARD approach (مش backward!).', weight=36),

        q('w8_sink_depth', 'mcq',
          'ADA sink specifications: (a) Maximum sink bowl depth is 6½ inches. (b) Clear space underneath sink is 30" wide by 19" deep (27" min to bottom of bowl).',
          DUAL_OPTS, 2, ['Lec 7 Slide 36'], 'w8_access', post_mid=True,
          hook='الاتنين صح! عمق الحوض ≤ 6½" · تحت الحوض 30"×19" · قاع الحوض ≥ 27".', weight=32),

        # =================================================================
        # 4. WEEK 6: ASSISTIVE GAIT DEVICES
        # =================================================================
        q('w6_reasons_pt8', 'mcq',
          'Assistive gait devices: (a) Reasons for using one include amputation of an upper extremity. (b) Care must be taken so the patient does not become dependent on the parallel bars.',
          DUAL_OPTS, 1, ['PT8 #16', 'Quiz 4 #29'], 'w6_gait',
          hook='(a) غلط — بتر طرف سفلي (LE) مش علوي (UE)! (b) صح: عدم الاعتماد على الـ parallel bars.', weight=30),

        q('w6_reasons_both', 'mcq',
          'Reasons for using an assistive gait device include: (a) Poor balance. (b) Amputation of a lower extremity.',
          DUAL_OPTS, 2, ['Quiz 4 #29'], 'w6_gait',
          hook='الاتنين صح! وكمان: muscle weakness، impaired coordination، pain، joint instability.', weight=24),

        q('w6_early_amb', 'mcq',
          'Advantages to early ambulation following an injury include: (a) Aiding circulation. (b) Preventing calcium loss in bones.',
          DUAL_OPTS, 2, ['Quiz 4 #7'], 'w6_gait',
          hook='الاتنين صح! المشي المبكر بيساعد الدورة الدموية ويمنع فقدان الكالسيوم وهشاشة العظام.', weight=26),

        q('w6_muscles_ue_le', 'mcq',
          'Primary muscles needed for assistive gait devices: (a) Shoulder flexors & finger extensors. (b) Hip adductors & ankle plantarflexors to clear the floor.',
          DUAL_OPTS, 3, ['Therapistata L6 #5/#6', 'Quiz 4 #15'], 'w6_gait',
          hook='كلهم غلط! الصح: Shoulder EXTENSORS + Elbow extensors + Finger FLEXORS + Scapular stabilizers/depressors | Hip EXTENSORS & ABDUCTORS + Knee ext/flex + Ankle DORSIFLEXORS (لرفع القدم).', weight=34),

        q('w6_princ_q15', 'mcq',
          'Assistive gait device principles: (a) Finger extensors hold the hand-piece. (b) Therapist must be aware of total medical condition and weight-bearing status.',
          DUAL_OPTS, 1, ['Quiz 4 #15'], 'w6_gait',
          hook='Finger FLEXORS هي اللي بتمسك اليد (مش extensors).', weight=28),

        q('w6_pbar_fit_q13', 'mcq',
          "Parallel bars fitting: (a) Bars need to be ~7 inches wider than patient's hips. (b) Height adjusted for 10°–30° elbow flexion when standing erect.",
          DUAL_OPTS, 3, ['Quiz 4 #13', 'Therapistata L6 #10'], 'w6_gait',
          hook='الاتنين غلط! العرض: 4 inches wider (مش 7") · زاوية الكوع: 15°–20° (مش 10°–30°)، وإيدك ~6" قدام الـ hips.', weight=32),

        q('w6_pbar_limit', 'mcq',
          'According to parallel bars: (a) They limit mobility. (b) They should be ~7 inches wider than the patient’s hips.',
          DUAL_OPTS, 0, ['Quiz 4 #27'], 'w6_gait',
          hook='Parallel bars بتدي أعلى ثبات بس بتحد من الحركة (limit mobility).', weight=26),

        q('w6_walker_vs_crutch', 'mcq',
          'Gait devices: (a) Walkers provide maximum stability and support while allowing mobility. (b) Axillary crutches are used for patients who do not require as much mobility as provided by a walker.',
          DUAL_OPTS, 0, ['Quiz 4 #23', 'Quiz 4 #12'], 'w6_gait',
          hook='(a) صح. (b) غلط لأن المشاية بتدي STABILITY أكتر (مش mobility أكتر!).', weight=30),

        q('w6_walker_gait', 'mcq',
          'How do you properly demonstrate walking with a walker?',
          ['Move walker forward, then weak side, then strong side', 'Move walker forward, then strong side, then weak side', 'Move weak side, then walker, then strong side', 'Move strong side and weak side together before walker'],
          0, ['Quiz 4 #21'], 'w6_gait',
          hook='الترتيب الثابت: Walker ← Weak (injured) leg ← Strong (good) leg.', weight=30),

        q('w6_axillary_fit', 'mcq',
          'Fitting axillary crutches: (a) Space between top pad and axilla is 4–5 fingers. (b) Tips placed ~6 inches from toes at a 45° angle, with 20°–30° elbow flexion.',
          DUAL_OPTS, 1, ['PT8 #17', 'Quiz 4 #2', 'Therapistata L6 #17'], 'w6_gait',
          hook='المسافة تحت الإبط = 2–3 fingers فقط (مش 4–5!) لتجنّب ضغط الـ brachial plexus، والطرف 6" بزاوية 45°.', weight=34),

        q('w6_crutch_q2', 'mcq',
          'Which findings show crutches are adjusted correctly? (a) Elbow bends about 30° when gripping hand grips. (b) Hand grips are even with the mid-forearm.',
          DUAL_OPTS, 0, ['Quiz 4 #2'], 'w6_gait',
          hook='الكوع ~20°–30° flexion. ومقبض اليد عند مستوى hip / wrist crease مش mid-forearm.', weight=28),

        q('w6_forearm_adv', 'mcq',
          'Advantages of forearm (Loftstrand) crutches: (a) Geriatric patients always feel very secure with them. (b) No risk of neurovascular injury in the axillary region.',
          DUAL_OPTS, 1, ['Quiz 4 #30'], 'w6_gait',
          hook='(a) غلط — كبار السن ساعات بيحسوا بعدم أمان. (b) صح: مفيش ضغط على الـ axilla. والـ cuff = 1–1.5" تحت الكوع.', weight=28),

        q('w6_cane_fit', 'mcq',
          'To fit a patient with a cane: (a) Place cane parallel to the lateral aspect of tibia and femur. (b) Adjust handpiece level with the ulnar styloid process (or greater trochanter / wrist crease).',
          DUAL_OPTS, 2, ['Quiz 4 #14', 'Quiz 4 #31'], 'w6_gait',
          hook='الاتنين صح! وكوع المريض مثني 15°–25°.', weight=32),

        q('w6_cane_walker_dis', 'mcq',
          'Disadvantages of gait devices: (a) Cane provides limited support due to small base of support. (b) Walker reduces speed of ambulation.',
          DUAL_OPTS, 2, ['Quiz 4 #24', 'PT8 #18', 'Quiz 4 #8'], 'w6_gait',
          hook='الاتنين صح! العكاز J-cane أضعف ثبات لكنه أسرع، والمشاية أعلى ثبات لكنها أبطأ.', weight=30),

        q('w6_stairs_down', 'mcq',
          'While going DOWN the stairs with crutches, the patient moves the crutches down onto the step followed by:',
          ['Moving both legs down onto the step', 'Moving the non-injured leg down onto the step', 'Both a and b', 'Neither — moves the injured (affected) leg down first'],
          3, ['Quiz 4 #4'], 'w6_gait',
          hook='القاعدة الذهبية للسلالم: "Up with the good, Down with the bad" — نازل: Crutches + Injured leg ثم السليمة.', weight=34),

        q('w6_swing_through', 'mcq',
          'While using crutches, the patient moves both crutches forward and then moves both legs forward PAST the placement of the crutches. This is:',
          ['Swing-to gait', 'Two-point gait', 'Three-point gait', 'Swing-through gait'],
          3, ['Quiz 4 #25', 'PT8 #17', 'PT8 T/F #43'], 'w6_gait',
          hook='Past the crutches = Swing-THROUGH. لحد نفس مستوى العكازين (not past) = Swing-TO.', weight=34),

        q('w6_gait_patterns_q9', 'mcq',
          'According to gait patterns: (a) Walker/crutches forward, then involved LE is two-point gait. (b) Three-point gait requires two crutches or a walker and cannot be done with two canes.',
          DUAL_OPTS, 1, ['Quiz 4 #9', 'Quiz 4 #10'], 'w6_gait',
          hook='(a) ده Three-point gait (أو Modified 3-point). فعلاً 3-point محتاج عكازين أو مشاية ومينفعش بعصايتين.', weight=30),

        q('w6_gait_bilat_q22', 'mcq',
          'Gait patterns: (a) Two-point gait requires only ONE assistive gait device. (b) Four-point gait requires bilateral assistive gait devices (canes or crutches).',
          DUAL_OPTS, 1, ['Quiz 4 #22', 'PT8 #18'], 'w6_gait',
          hook='2-point و 4-point الاتنين محتاجين bilateral devices! الفرق: 2-point أسرع وأقرب للمشي الطبيعي.', weight=28),

        q('w6_wb_pct', 'mcq',
          'According to the lecture slides, Toe-Touch Weight Bearing (TTWB) and Partial Weight Bearing (PWB) correspond approximately to:',
          ['5–10% and 70–80%', '15–20% and 35–40%', '50% and 90%', '0% and 100%'],
          1, ['Therapistata L6 #34', 'Lec 6 Slides'], 'w6_gait',
          hook='أرقام السلايدات: TTWB/TDWB = 15–20% · PWB = 35–40% · FWB = 100%.', weight=30),

        q('w6_case_left_weak', 'mcq',
          'Clinical Case: A patient has a weak/affected LEFT leg and uses one crutch/cane. On which side should he hold it?',
          ['Left side (ipsilateral)', 'Right side (contralateral / unaffected)', 'Alternating sides', 'Not indicated'],
          1, ['Therapistata L6 Case #41'], 'w6_gait',
          hook='العكاز أو العصاية في الإيد العكسية للرجل المصابة (Right side للرجل Left المصابة).', weight=32),

        q('w6_case_ttwb', 'mcq',
          'Clinical Case: A patient is restricted to toe-touch weight bearing (TTWB). Which gait pattern is indicated?',
          ['Four-point gait', 'Two-point gait', 'Modified three-point gait', 'Standard three-point NWB gait'],
          2, ['Therapistata L6 Case #42', 'Lec 6 Slide 35'], 'w6_gait',
          hook='TTWB = Modified three-point gait (مذكورة بالنص في سلايد 35!).', weight=32),

        q('w6_case_elderly', 'mcq',
          'Clinical Case: A 60-year-old patient with fair/good balance needs an assistive device. Between a walker and axillary crutches, which is generally preferred?',
          ['Walker', 'Axillary crutches', 'Forearm crutches only', 'No device'],
          0, ['Therapistata L6 Case #43'], 'w6_gait',
          hook='كبار السن بيفضّلوا Walker لأنها أأمن ومش محتاجة قوة ذراعين عالية زي العكازات.', weight=28),

        q('w6_4pt_energy_tf', 'tf',
          'Four-point gait requires approximately twice the oxygen cost of normal walking.',
          TF_OPTS, 1, ['Therapistata L6 T/F #9'], 'w6_gait',
          hook='False — الـ 3-point (axillary crutch gait) هي اللي بتستهلك ضعف الأكسجين (≈2×). الـ 4-point بطيئة وأعلى ثبات.', weight=26),

        # =================================================================
        # 5. PT11 OVERLAP (WEEKS 1–3, SAME PROFESSOR DR. MOHAMED FATHY!)
        # =================================================================
        q('p11_mid_lvl2', 'mcq',
          'Which group is included in the Second level of a rehabilitation team?',
          ['Core members who work in one unit daily', 'Extended members who work in multiple sites', 'Administrative supervisors', 'Only physical therapists'],
          1, ['PT11 Mid #1', 'PT8 #3/#44', 'Quiz 1 #2/#7'], 'w1_intro', pt11=True,
          hook='Level 1 = Core (same unit daily) · Level 2 = Extended (multiple units/sites: dietitians, pharmacists, psychologist, speech, dentist) · Level 3 = Consultants/experts.', weight=34),

        q('p11_mid_sev_iq', 'mcq',
          'Severe mental retardation corresponds to an IQ range of:',
          ['20–35', 'Below 20', '52–69', '70–89'],
          0, ['PT11 Mid #2', 'PT11 Final', 'PT8 #11'], 'w3_disab2', pt11=True,
          hook='Severe = 20–35 · Profound = <20 · Moderate = 36–51 · Mild = 52–69 · Borderline = 70–89 · Average = 90–110.', weight=36),

        q('p11_mid_home', 'mcq',
          'Home health rehabilitation services mainly focus on:',
          ['Emergency hospital treatment', "Restorative services provided in the patient's home", 'Long-term inpatient rehabilitation', 'Surgical follow-up only'],
          1, ['PT11 Mid #3', '2017 Final A-11'], 'w1_intro', pt11=True,
          hook='Home health = restorative services في بيت المريض (للمريض الـ homebound).', weight=30),

        q('p11_mid_homebound', 'mcq',
          'A patient is considered homebound when they have:',
          ['Lack of interest in leaving home', 'A normal inability to leave home', 'Strong family restrictions', 'Transportation issues'],
          1, ['PT11 Mid #14'], 'w1_intro', pt11=True,
          hook='Homebound = a normal inability to leave home (عجز طبيعي عن الخروج من البيت).', weight=30),

        q('p11_mid_phys_imp', 'mcq',
          'Which of the following is a physical impairment?',
          ['Hearing loss', 'Depression', 'Paralysis or weakness in movement', 'Learning difficulties'],
          2, ['PT11 Mid #5'], 'w2_disab1', pt11=True,
          hook='Paralysis/weakness = Physical · Hearing loss = Sensory · Depression = Psychological · Learning = Mental.', weight=28),

        q('p11_mid_disab_def', 'mcq',
          'Disability is defined as:',
          ['A social disadvantage experienced by a person', 'A restriction or lack of ability to perform an activity in a normal manner', "A personal opinion about someone's ability", 'A temporary emotional problem'],
          1, ['PT11 Mid #6', 'PT11 Final', 'Quiz 2 L3 #5', '2017 Final A-18'], 'w2_disab1', pt11=True,
          hook='احفظ التلاتة: Impairment = loss of structure/function · Disability = lack of ability to perform activity · Handicap = social disadvantage.', weight=34),

        q('p11_mid_sensory', 'mcq',
          'Sensory handicapped persons include:',
          ['Deaf and blind individuals', 'Individuals with limb deformities', 'People with psychiatric disorders', 'People with language delays only'],
          0, ['PT11 Mid #8'], 'w3_disab2', pt11=True,
          hook='Sensory handicapped = blind / deaf (حواس).', weight=26),

        q('p11_mid_empathy', 'mcq',
          'Empathy within a rehabilitation team improves outcomes because it:',
          ['Strengthens understanding between team members and supports patient-centered decisions', 'Reduces the importance of clinical judgment', 'Allows emotional decisions to replace professional reasoning', 'Minimizes communication about patient needs'],
          0, ['PT11 Mid #12', 'PT11 Final'], 'w1_intro', pt11=True,
          hook='Specific skills جدول مهم جداً في PT11: Cooperation & Empathy, Flexibility, Self-confidence, Commitment, Problem-solving, Boundaries, Roles.', weight=30),

        q('p11_mid_commit', 'mcq',
          'Commitment, as a team skill, is important because it:',
          ['Ensures the team member is dedicated to collective goals and consistent participation', 'Reduces the need to collaborate', 'Focuses solely on administrative responsibilities', 'Limits involvement in patient-centered care'],
          0, ['PT11 Mid #13', 'PT11 Final'], 'w1_intro', pt11=True,
          hook='Commitment = الالتزام بالأهداف المشتركة والمشاركة المستمرة.', weight=30),

        q('p11_fin_transd', 'mcq',
          'Approach where one team member is chosen as leader depending on the client’s specific needs, maximizing strengths and reducing duplication of services:',
          ['Multidisciplinary approach', 'Transdisciplinary approach', 'Solo medical approach', 'Consultant-only model'],
          1, ['PT11 Final', 'Old Undated I-1'], 'w1_intro', pt11=True,
          hook='Transdisciplinary = primary therapist leader + maximizes strengths + reduces duplication of services.', weight=36),

        q('p11_fin_lvl3', 'mcq',
          'Third level of a rehabilitation team (Consultants & Resource persons) includes:',
          ['Core members who work daily on the same unit', 'Experts invited by core members to provide advice, evaluation, or recommendations', 'Family members only', 'Dietitians and pharmacists working full-time'],
          1, ['PT11 Final', 'PT8 #3/#44', 'Quiz 1 #11'], 'w1_intro', pt11=True,
          hook='3rd Level = Consultants/experts بيدّوا رأي وتوصيات لما الـ core team يطلبهم.', weight=36),

        q('p11_fin_regr', 'mcq',
          'Limb function restored gradually after stroke through physiotherapy is an example of:',
          ['Progressive disability', 'Regressive disability', 'Permanent handicap', 'Congenital impairment'],
          1, ['PT11 Final', 'PT8 #5/#45', 'Quiz 2 L2 #1'], 'w2_disab1', pt11=True,
          hook='Regressive = بيتحسن مع الوقت! Progressive = بيسوء مع الوقت (زي muscular dystrophy).', weight=36),

        q('p11_fin_schizo', 'mcq',
          'Loss of contact with reality with delusions (false beliefs like being watched or harmed) and hallucinations describes:',
          ['Schizophrenia', 'Manic-depressive psychosis', 'Simple phobia', 'Epilepsy'],
          0, ['PT11 Final', 'PT7 Mid I-14'], 'w3_disab2', pt11=True,
          hook='Schizophrenia = loss of contact with reality + delusions + hallucinations. (تفصيل PT11 الإضافي لمحاضرة Psychoses).', weight=34),

        q('p11_fin_manic', 'mcq',
          'In the manic phase of manic-depressive psychosis, the person becomes:',
          ['Slow and inactive', 'Unhappy and withdrawn', 'Highly impulsive, talkative, and overactive', 'Confused and unconscious'],
          2, ['PT11 Mid #9', 'PT11 Final'], 'w3_disab2', pt11=True,
          hook='Manic phase = impulsive, talkative, overactive · Depressive phase = sad, underactive, hopeless.', weight=32),

        q('p11_fin_paresis', 'mcq',
          'Paresis (paretic psychosis) is caused by:',
          ['Heart disease', 'Alcohol abuse', 'Syphilis infection damaging the brain', 'Sudden emotional trauma'],
          2, ['PT11 Mid #10'], 'w3_disab2', pt11=True,
          hook='Paresis (paretic psychosis) = Syphilis (الزهري) بيصيب المخ.', weight=28),

        q('p11_mid_epilepsy', 'mcq',
          'One form of epilepsy seizure that involves sudden loss of consciousness and convulsions (major fit) is:',
          ['Minor fit (petit mal)', 'Major fit (grand mal)', 'Hallucination episode', 'Panic attack'],
          1, ['PT11 Mid #11', 'Quiz 2 L3 #9'], 'w3_disab2', pt11=True,
          hook='Grand mal = major fit (with convulsions). Petit mal = minor fit.', weight=30),

        q('p11_fin_ot_mr', 'mcq',
          'The main applicable activity to keep severe and profound mentally retarded persons busy and active is:',
          ['Occupational therapy', 'Intensive psychotherapy', 'Vocational engineering', 'Complex group therapy'],
          0, ['PT11 Final'], 'w3_disab2', pt11=True,
          hook='جه بالنص في فاينل PT11: Occupational therapy للـ severe & profound MR.', weight=32),

        q('p11_fin_ment_ill', 'mcq',
          'Mentally ill persons can be differentiated from mentally retarded persons because mentally ill persons have:',
          ['Emotional disturbances, abnormal behavior, and impaired capacity for normal life', 'Permanent intellectual deficit present from birth only', 'Sensory loss only', 'Pure motor paralysis'],
          0, ['PT11 Final', 'PT7 Mid II-6'], 'w3_disab2', pt11=True,
          hook='Mentally ill (psychosis) = emotional disturbance + abnormal behavior (غالباً مكتسب لاحقاً). Mentally retarded = intellectual deficit (من الطفولة/دائم).', weight=34),

        # =================================================================
        # 6. WEEKS 1–5 HIGH-YIELD CORE (PT8, QUIZZES 1–3, FIM CASES, PT6/PT7/2017)
        # =================================================================
        # --- W1: Intro, Principles, Team ---
        q('w1_pt8_mem_ben', 'mcq',
          'Rehabilitation team: (a) Members include the patient, nurse, and physician. (b) Benefits for patients include decreased knowledge of illness, progress, and discharge options.',
          DUAL_OPTS, 0, ['PT8 #1/#48'], 'w1_intro',
          hook='فخ! المريض نفسه من ضمن الـ rehab team. وفوائد الفريق بتزوّد (increased) معرفة المريض مش بتقللها.', weight=28),

        q('w1_pt8_lvl_guid', 'mcq',
          'Guidelines for creating a new team: (a) Second level is responsible for developing the team process. (b) First level is responsible for developing the team process.',
          DUAL_OPTS, 1, ['PT8 #2/#46'], 'w1_intro',
          hook='First level (Core members) هم اللي بيطوروا الـ team process ويحطوا الـ guidelines.', weight=30),

        q('w1_timing_pt8', 'mcq',
          'Rehabilitation principles: (a) Starting as soon as safe is Timing. (b) According to Timing, "the sooner you get started, the sooner you get better."',
          DUAL_OPTS, 2, ['PT8 #4'], 'w1_intro',
          hook='الاتنين صح! وحسب Appell 1990: المريض بيفقد 3–4% من قوته كل يوم في السرير.', weight=30),

        q('w1_int_vs_comp', 'mcq',
          'Rehabilitation principles: (a) Knowledge of progression and amount of stress is "Intensity". (b) Focusing on the program being carried out consistently is "Timing".',
          DUAL_OPTS, 0, ['Quiz 1 #1'], 'w1_intro',
          hook='(a) صح: Intensity. (b) غلط: الثبات والاستمرارية ده Compliance (مش Timing)!', weight=28),

        q('w1_int_wrong', 'mcq',
          'According to the rehabilitation principle "Intensity": (a) Know how the body works. (b) There is lots more to the patient than the injured area.',
          DUAL_OPTS, 3, ['Quiz 1 #8'], 'w1_intro',
          hook='(b) دي Total Patient principle! أما (a) Avoid aggravation / Timing.', weight=24),

        q('w1_ben_split', 'mcq',
          'Rehabilitation team benefits: (a) Benefit to patient is increased knowledge of the rehabilitation process. (b) Benefit to health care provider is patient treated holistically.',
          DUAL_OPTS, 0, ['Quiz 1 #6', 'PT6 Fin #10', 'Old Undated I-4/5'], 'w1_intro',
          hook='مهم جداً (اتكرر 4 مرات!): Holistic care / Coordination / Trust / Education / Independence = فوائد PATIENT. فوائد HCP = ↑ communication + knowledge/respect بين التخصصات فقط!', weight=34),

        q('w1_ben_swapped', 'mcq',
          'Rehabilitation team benefits: (a) To patient: increased communication between HCPs. (b) To HCP: coordination of care.',
          DUAL_OPTS, 3, ['Quiz 1 #12', 'Old Undated I-5'], 'w1_intro',
          hook='متبدّلين بالكامل!', weight=28),

        q('w1_main_obj_q9', 'mcq',
          'The main objective of rehabilitation is: (a) Monitor changes. (b) Evaluate the need for community resources and equipment.',
          DUAL_OPTS, 3, ['Quiz 1 #9'], 'w1_intro',
          hook='Neither — دول Goals of Function Assessment (Lec 4). هدف الـ Rehab: self-dependence / adjustment / productive member.', weight=26),

        q('w1_main_obj_q15', 'mcq',
          'The main objective of rehabilitation is: (a) Develop self-dependence as much as possible. (b) Evaluate the need for community resources and equipment.',
          DUAL_OPTS, 0, ['Quiz 1 #15', 'PT6 Fin III-17'], 'w1_intro',
          hook='(a) صح — أقصى اعتماد على النفس (independent of others).', weight=28),

        q('w1_skills_q3', 'mcq',
          'Specific skills for a team member include: (a) Being tough. (b) Sensitivity to others.',
          DUAL_OPTS, 1, ['Quiz 1 #3', 'PT6 Fin #11/#19'], 'w1_intro',
          hook='المهارات: flexibility, self-confidence, sensitivity, empathy, cooperation, commitment, boundaries, understanding roles.', weight=24),

        q('w1_skills_q10', 'mcq',
          'Specific skills for a team member include: (a) Flexibility. (b) Self-confidence.',
          DUAL_OPTS, 2, ['Quiz 1 #10', 'PT6 Fin #19', 'Old Undated I-8'], 'w1_intro',
          hook='الاتنين صح — اتكرروا في 3 امتحانات!', weight=26),

        q('w1_team_coop', 'mcq',
          'Cooperative teamwork: (a) Cooperation of the patient and family is not needed. (b) Uses traditional (old) modalities only.',
          DUAL_OPTS, 3, ['PT6 Fin #21', '2017 Fin A-3/A-6'], 'w1_intro',
          hook='العكس: العيلة أساسية، وRehab بيستخدم modern/new modalities.', weight=24),

        q('w1_inpatient_tf', 'tf',
          'Inpatient rehabilitation takes the form of an acute rehabilitation unit within a community hospital.',
          TF_OPTS, 0, ['PT6 Fin #1/III-18', '2017 Fin A-10'], 'w1_intro',
          hook='True — وفيها المريض بياخد علاج مكثف (عادة ≥3 ساعات/يوم) تحت إشراف physiatrist.', weight=22),

        q('w1_team_diet_sw', 'mcq',
          'Rehabilitation team members include: (a) Dietitian (or Occupational therapist). (b) Social worker.',
          DUAL_OPTS, 2, ['Quiz 1 #4/#14'], 'w1_intro',
          hook='الاتنين من أعضاء فريق التأهيل (Social worker في Core، و Dietitian في Extended).', weight=22),

        # --- W2: Disability Part 1 & Models ---
        q('w2_perm_temp', 'mcq',
          'Disability duration: (a) Not expected to change or lasts until death is permanent. (b) Not expected to change or lasts until death is temporary.',
          DUAL_OPTS, 0, ['PT8 #5/#8/#45'], 'w2_disab1',
          hook='الدائمة (permanent) = لا يُتوقع تغيرها لحد الوفاة (زي amputation). المؤقتة (temporary) = ممكن تتحسن.', weight=30),

        q('w2_acq_dev', 'mcq',
          'Disability timing: (a) Appears later in life due to disease or injury is acquired. (b) Gained after birth is a developmental disability.',
          DUAL_OPTS, 0, ['PT8 #6', 'Old Undated II-5'], 'w2_disab1',
          hook='بعد الولادة بمرض أو حادث = Acquired. أما Developmental فبتظهر أثناء النمو (قبل/أثناء/بداية الطفولة).', weight=28),

        q('w2_prog_reg_swap', 'mcq',
          'Classification of disability: (a) Improving and leading to recovery is Progressive. (b) Deteriorating to a more severe status is Regressive.',
          DUAL_OPTS, 3, ['Quiz 2 L2 #1', 'Old Undated II-2'], 'w2_disab1',
          hook='متبدّلين! Improving = Regressive · Deteriorating = Progressive.', weight=32),

        q('w2_nagi_vs_icf', 'mcq',
          'The model using pathophysiology, impairment, functional limitation, and disability to describe health status is:',
          ['ICF model', 'Nagi model', 'Both a and b', 'Neither a nor b'],
          1, ['Quiz 2 L2 #3'], 'w2_disab1',
          hook='Nagi = Pathophysiology → Impairment (organ) → Functional limitation (whole person) → Disability (society).', weight=32),

        q('w2_icf_body_fn', 'mcq',
          'According to ICF, Body Functions include: (a) Physiological and psychological functions of body systems. (b) Structure of the shoulder region.',
          DUAL_OPTS, 0, ['Therapistata L2 #9'], 'w2_disab1',
          hook='Structure of shoulder region = Body STRUCTURE مش Body Function!',
          correction='تصحيح خطأ في مفتاح Therapistata p43 و Rehab_Questions p14: كتبوا C بالغلط، الإجابة الصحيحة A فقط.',
          weight=34),

        q('w2_icf_act_part', 'mcq',
          'According to ICF: (a) Execution of a task or action by an individual is Activity. (b) Problems in involvement in life situations is Participation restriction.',
          DUAL_OPTS, 2, ['Quiz 2 L2 #5'], 'w2_disab1',
          hook='الاتنين صح! Activity = تنفيذ مهمة (individual) · Participation = اندماج في الحياة (society).', weight=32),

        q('w2_icf_env_pain', 'mcq',
          'According to ICF: (a) Health professionals are an example of Environmental factors. (b) Pain in head and neck is under Activities and participation.',
          DUAL_OPTS, 0, ['Quiz 2 L2 #7'], 'w2_disab1',
          hook='(a) صح: البيئة (عوائق أو ميسّرات) هي اللي بتميّز ICF عن Nagi. (b) الألم = Body Functions.', weight=32),

        q('w2_icf_personal', 'mcq',
          'According to ICF contextual factors: Personal factors are:',
          ['Classified in detail inside ICF codes', 'Considered but NOT classified within the ICF framework', 'Ignored completely', 'The same as Environmental factors'],
          1, ['Therapistata L2 #10', 'Rehab_Hints p7'], 'w2_disab1',
          hook='فخ مشهور: Personal factors يُنظر إليها لكنها NOT classified في نظام ICF!', weight=30),

        q('w2_invis_perin', 'mcq',
          'Types of disability: (a) Acquired before birth is prenatal disability. (b) Acquired during birth due to lack of oxygen is invisible disability.',
          DUAL_OPTS, 0, ['Quiz 2 L2 #2/#4'], 'w2_disab1',
          hook='نقص الأكسجين وقت الولادة = Perinatal. أما Invisible disability = زي السرطان والإيدز.', weight=28),

        q('w2_cancer_invis', 'mcq',
          'Cancer and AIDS are considered as: (a) Developmental disability. (b) Invisible disability.',
          DUAL_OPTS, 1, ['Quiz 2 L2 #4', 'PT8 #7'], 'w2_disab1',
          hook='Cancer و AIDS = Invisible disabilities (مش sensory ومش developmental).', weight=28),

        q('w2_ageusia_tf', 'tf',
          'Dysgeusia is the complete loss of taste, while ageusia is a persistent abnormal taste.',
          TF_OPTS, 1, ['Therapistata L2 #20', 'Rehab_Hints p5'], 'w2_disab1',
          hook='False — متبدّلين! Ageusia = complete loss (a = بدون) · Dysgeusia = abnormal taste (dys = خلل).', weight=26),

        # --- W3: Causes, Prevention, Handicap ---
        q('w3_causes_ra', 'mcq',
          'Causes of disability: (a) Cancer and AIDS are sensory disabilities. (b) Rheumatoid arthritis is a communicable disease causing disability.',
          DUAL_OPTS, 3, ['PT8 #7', 'Quiz 2 L3 #1'], 'w3_disab2',
          hook='الاتنين غلط! Cancer/AIDS = invisible · Rheumatoid arthritis = NON-communicable disease.', weight=32),

        q('w3_causes_dm_tf', 'mcq',
          'Causes of disability: (a) Diabetes and cancer are traumatic causes of disability. (b) A disability not expected to change until death is permanent.',
          DUAL_OPTS, 1, ['PT8 #8/#10'], 'w3_disab2',
          hook='السكر والسرطان = Non-communicable (مش traumatic).', weight=30),

        q('w3_causes_anaem', 'mcq',
          'Causes of disability: (a) Anemia is a malnutrition cause. (b) Herpes is a communicable disease.',
          DUAL_OPTS, 2, ['Quiz 2 L3 #2'], 'w3_disab2',
          hook='الاتنين صح!', weight=26),

        q('w3_prev_pt8', 'mcq',
          'Prevention of disability: (a) Primary prevention for community includes antenatal, natal, and postnatal care. (b) Tertiary prevention includes grants-in-aid to voluntary organizations for handicap welfare.',
          DUAL_OPTS, 2, ['PT8 #9/#42'], 'w3_disab2',
          hook='الاتنين صح! احفظ: Grants-in-aid + schools for blind/deaf + PT/OT institutions = Tertiary.', weight=34),

        q('w3_prev_prim_ind', 'mcq',
          'Primary prevention of disability for the COMMUNITY includes: (a) Delivery by trained dai. (b) Vitamin A drops to children (1–6 yrs, 6 doses every 6 months).',
          DUAL_OPTS, 0, ['Quiz 2 L3 #4'], 'w3_disab2',
          hook='Trained dai = Community · Vit-A drops / immunization / iron&folic = Primary for INDIVIDUAL.', weight=30),

        q('w3_prev_sec_trap', 'mcq',
          'Secondary prevention of disability includes: (a) Iodized salt for goiter prevention. (b) PT and OT training institutions.',
          DUAL_OPTS, 3, ['Quiz 2 L3 #7'], 'w3_disab2',
          hook='(a) Primary (community) · (b) Tertiary! Secondary = early detection & screening.', weight=28),

        q('w3_iq_20_25', 'mcq',
          'Persons with an IQ of 20–25 are considered: (a) Average intelligence. (b) Mild mental retardation.',
          DUAL_OPTS, 3, ['Quiz 2 L3 #6'], 'w3_disab2',
          hook='Neither! 20–35 = SEVERE mental retardation (Average 90–110 · Mild 52–69).',
          correction='تصحيح خطأ في مفتاح Therapistata p42: كان كاتب 5.C بالغلط، الصح D.',
          weight=34),

        q('w3_iq_90_110', 'mcq',
          'IQ traps: (a) Persons with 90–110 IQ are Mild mental retardation. (b) Goals of function assessment include evaluating the need for community resources.',
          DUAL_OPTS, 1, ['PT8 #11'], 'w3_disab2',
          hook='90–110 = AVERAGE intelligence (مش Mild!).', weight=30),

        q('w3_imp_class', 'mcq',
          'Impairments are classified into: (a) Physical (sensory, mental). (b) Permanent.',
          DUAL_OPTS, 0, ['Quiz 2 L3 #8', '2017 Fin B-2'], 'w3_disab2',
          hook='حسب مفتاح القسم: أنواع الـ impairment = Physical, Sensory, Mental (أما permanent/temporary فدي duration للـ disability).', weight=26),

        q('w3_handicap_epil', 'mcq',
          'Handicapped categories (per Cairo/KFS slides): (a) Blind persons are mentally handicapped. (b) Persons suffering from epilepsy are classified under mentally handicapped.',
          DUAL_OPTS, 1, ['Quiz 2 L3 #3/#9'], 'w3_disab2',
          hook='الأعمى = Sensory. والـ Epilepsy في سلايداتنا مصنّفة تحت Mentally handicapped.', weight=28),

        q('w3_part_sight', 'mcq',
          'Partially sighted persons are defined numerically as having residual vision:',
          ['Worse than 3/60 (no light perception)', 'Better than 3/60 but not better than 1/4', 'Normal 6/6 vision', 'Total blindness'],
          1, ['Lec 3 Slide 27', 'Quiz 2 L3 #10'], 'w3_disab2',
          hook='Blindness < 3/60 · Partially sighted: better than 3/60 up to 1/4 (كتير منهم بيلبسوا نظارات تصحيحية).', weight=30),

        q('w3_hearing_pt8', 'mcq',
          'Hearing handicapped: (a) May have no ability to hear, but they could speak. (b) Diabetes and cancer are traumatic causes.',
          DUAL_OPTS, 0, ['PT8 #10'], 'w3_disab2',
          hook='(a) صح — ممكن يفقد السمع ولسه يقدر يتكلم (خصوصاً لو بعد تعلم اللغة).', weight=26),

        q('w3_multi_hand', 'mcq',
          'Features of multi-handicapped persons include: (a) Convulsions and involuntary functions. (b) Their work capacity is very limited.',
          DUAL_OPTS, 1, ['Quiz 2 L3 #12'], 'w3_disab2',
          hook='(a) دي Epilepsy! الـ multi-handicapped قدرتهم على العمل محدودة جداً.', weight=26),

        q('w3_hcp_dis_tf', 'tf',
          'There is NO distinction — handicap and disability can be used interchangeably.',
          TF_OPTS, 1, ['PT6 Fin III-7', 'Old Undated II-9'], 'w3_disab2',
          hook='False — فرق واضح! Disability (فقدان قدرة فردية) ≠ Handicap (عائق اجتماعي).', weight=26),

        # --- W4: Function Assessment Part 1 ---
        q('w4_diag_chart_pt8', 'mcq',
          'Assessment: (a) Diagnostic interviewing helps the PT distinguish problems. (b) According to evaluation chart, "1" in functional exam refers to doing it with great assistance.',
          DUAL_OPTS, 2, ['PT8 #12', 'PT6 Fin III-2'], 'w4_assess1',
          hook='الاتنين صح! (وخلي بالك: ده نفس سؤال PT12 Quiz 1 #2!).', weight=34),

        q('w4_med_assume_pt8', 'mcq',
          'Examination: (a) Medical examination includes etiology, site, and extent of lesion. (b) When doing an assessment, it is important to assume.',
          DUAL_OPTS, 0, ['PT8 #13', 'Quiz 3 L4 #5'], 'w4_assess1',
          hook='(b) غلط: Important to ASSESS, NOT assume!', weight=32),

        q('w4_eval_before', 'mcq',
          'Before evaluation: (a) Assessment must NOT be as early as possible. (b) Assessment must be done in ONE session only.',
          DUAL_OPTS, 3, ['Quiz 3 L4 #1', 'PT6 Fin #2/#3'], 'w4_assess1',
          hook='الاتنين غلط! التقييم يكون as early as possible وعلى أكتر من جلسة (two or more sessions).', weight=28),

        q('w4_func_grades', 'mcq',
          'Evaluation chart (functional exam 0–3): (a) "3" means can’t do it. (b) "2" means do it with minimal assistance.',
          DUAL_OPTS, 1, ['Quiz 3 L4 #2'], 'w4_assess1',
          hook='Functional 0–3: 0 = can’t do · 1 = great assist · 2 = minimal assist · 3 = without assist.', weight=32),

        q('w4_coord_grades', 'mcq',
          'Coordination test grades (1–3): (a) "2" means do movement without difficulty. (b) "3" means unable to do movement.',
          DUAL_OPTS, 1, ['Quiz 3 L4 #8', 'PT7 Mid I-5'], 'w4_assess1',
          hook='فخ مزدوج! Coordination 1–3: 1 = Do movement · 2 = with some difficulty · 3 = UNABLE (عكس الـ Functional!).',
          correction='تصحيح REHABILITATION_5_.pdf: عدّل خطأ د. طراد المطبعي في Grade 1 إلى "Do movement".',
          weight=36),

        q('w4_insp_palp_edema', 'mcq',
          'Physical examination: (a) By inspection, PT detects skin color. (b) By inspection, PT detects TYPE of edema.',
          DUAL_OPTS, 0, ['Quiz 3 L4 #9', 'PT6 Fin #14', 'Therapistata L4 #39'], 'w4_assess1',
          hook='Presence of edema = Inspection · TYPE of edema (pitting vs non-pitting) = PALPATION! (Scars = الاتنين!).',
          correction='تصحيح خطأ في Rehab_Questions p23 Q39: الطالب ظلّل C بالغلط، الصح B (type of edema بالـ palpation).',
          weight=36),

        q('w4_med_vs_phys', 'mcq',
          'Physical examination includes: (a) Psychological state. (b) Bowel and bladder control.',
          DUAL_OPTS, 3, ['PT6 Fin #13', '2017 Fin C-5'], 'w4_assess1',
          hook='الاتنين تحت MEDICAL examination (مش Physical!).', weight=28),

        q('w4_motor_gross_fine', 'mcq',
          'Motor activity testing: (a) Gross motor uses large muscles under extrapyramidal & cerebellar control (body posture, running). (b) Fine motor uses small muscles under sub-cortical control.',
          DUAL_OPTS, 0, ['Quiz 3 L4 #4', 'Old Undated II-10', 'PT6 Fin III-11'], 'w4_assess1',
          hook='Gross = large muscles (extrapyramidal/cerebellum) · Fine = small muscles (CORTICAL control مش sub-cortical!).', weight=30),

        q('w4_coord_types', 'mcq',
          'Coordination tests: (a) Throwing a ball is an example of movement composition. (b) Finger-to-finger is non-equilibrium coordination.',
          DUAL_OPTS, 2, ['Quiz 3 L4 #3/#10', 'PT6 Fin #17'], 'w4_assess1',
          hook='الاتنين صح! Drawing circle = movement accuracy · Finger-to-finger = non-equilibrium · Posture = equilibrium.', weight=28),

        q('w4_adl_iadl', 'mcq',
          'According to activities: (a) ADL includes cooking. (b) IADL includes eating.',
          DUAL_OPTS, 3, ['Quiz 3 L4 #12'], 'w4_assess1',
          hook='متبدّلين! Eating/dressing/bathing = ADL (basic) · Cooking/shopping/cleaning = IADL.', weight=30),

        q('w4_decision_steps', 'mcq',
          'Decision-making steps: (a) Goal of special tests is identifying function & dysfunction. (b) Goal of continuous reassessment is determining applied treatment outcome.',
          DUAL_OPTS, 1, ['Quiz 3 L4 #11', 'PT6 Fin III-3/4'], 'w4_assess1',
          hook='Comprehensive testing = identify function/dysfunction · Special tests = confirm deficits / supply missing data · Screening = quick scan & justify referrals.', weight=30),

        q('w4_night_pain', 'mcq',
          'In patient history taking, severe night pain is primarily a red flag for, and aggravating/alleviating factors belong to:',
          ['Muscle fatigue / Past history', 'Cancer (malignancy) / Present history', 'Sprain / Personal history', 'Osteoarthritis / Social history'],
          1, ['Rehab_Hints p15'], 'w4_assess1',
          hook='Night pain = Cancer red flag · Aggravating & alleviating factors + onset/course/duration = PRESENT history (مش Past/Personal!).', weight=28),

        q('w4_sensory_tests', 'mcq',
          'Sensory tests include: (a) Stereognosis (3D shape by touch). (b) Kinesthesia and two-point discrimination.',
          DUAL_OPTS, 2, ['PT7 Mid I-4/II-2/3', 'Old Undated I-6'], 'w4_assess1',
          hook='الاتنين صح! (أما R–L disorientation فهي ليست two-point discrimination).', weight=26),

        q('w4_dyn_bal_tf', 'tf',
          'Dynamic balance test observes posture while the patient is both static and in motion.',
          TF_OPTS, 1, ['Old Undated II-1'], 'w4_assess1',
          hook='False — Dynamic = motion only · Static = sitting/standing without motion.', weight=22),

        # --- W5: Screening, FIM & Berg ---
        q('w5_hear_pt8', 'mcq',
          'Screening: (a) Standing behind the person and rubbing two fingers by each ear is the Finger rub test. (b) During oral screening, check the condition of the teeth.',
          DUAL_OPTS, 2, ['PT8 #14', 'Rehab_Hints p18'], 'w5_scales',
          hook='الاتنين صح! فرق بين Finger rub (فرك صباعين) و Whisper test (همس بكلمة).', weight=32),

        q('w5_cerumen', 'mcq',
          'Hearing screening: (a) Hearing aids can cause increased cerumen impaction. (b) Cerumen buildup interferes with sound conduction.',
          DUAL_OPTS, 2, ['Quiz 3 L5 #2', 'Lec 5 Slide 10'], 'w5_scales',
          hook='الاتنين صح! (وكمان بطارية السماعة بتعيش < أسبوع لـ < شهر).', weight=30),

        q('w5_vision_freq', 'mcq',
          'Routine vision check should be performed every ____ in normal adults, and every ____ in diabetic/glaucoma patients:',
          ['1 year / 3 months', '2 years / 6–12 months', '5 years / 2 years', '6 months / 1 year'],
          1, ['Therapistata L5 #2', 'Rehab_Hints p18'], 'w5_scales',
          hook='عادي = كل سنتين (2 yrs) · سكر/جلوكوما = كل 6–12 شهر.', weight=28),

        q('w5_fim_trap_pt8', 'mcq',
          'FIM: (a) Motor subscale includes problem-solving. (b) Someone with modified independence is considered "Helper — modified dependent".',
          DUAL_OPTS, 3, ['PT8 #15', 'Quiz 3 L5 #4'], 'w5_scales',
          hook='الاتنين غلط! Problem-solving تحت COGNITION (5 items). Modified independence (6) = NO Helper!', weight=34),

        q('w5_fim_helpers', 'mcq',
          'FIM dependence levels: (a) Maximum assistance (2) is Helper — complete dependence. (b) Supervision (5) is Helper — modified dependence.',
          DUAL_OPTS, 2, ['Quiz 3 L5 #3'], 'w5_scales',
          hook='الاتنين صح! 6–7 = No helper · 3–5 = Modified dependence · 1–2 = Complete dependence.', weight=32),

        q('w5_fim_bathing_case', 'mcq',
          'FIM Case (Bathing): Mrs. M washes/dries her chest, abdomen, and both arms. A helper washes/dries both legs/feet, perineal area, and buttocks. What is her FIM score?',
          ['1 (Total Assist)', '3 (Mod Assist)', 'Both a and b', 'Neither — 2 (Max Assist)'],
          3, ['Quiz 3 L5 #5', 'Rehab_Lec_5_Q #12', 'Therapistata Key 7D'], 'w5_scales',
          hook='4 من 10 أجزاء من الجسم = 40% مجهود المريضة (25–49%) = FIM 2 (Max Assist)!',
          correction='تصحيح خطأ خطير في Rehab_Questions p8/p32: كان مظلل B (3 Mod Assist) بالغلط! الإجابة الصحيحة D (2 Max Assist) ومؤكدة في مفتاح Therapistata وملف حالات FIM الرسمي.',
          weight=38),

        q('w5_fim_soup_case', 'mcq',
          'FIM Case (Problem Solving — Chicken Soup): Unfamiliar broth concentrate; needed prompting to read package instructions, then finished cooking independently. FIM score?',
          ['5 (Supervision — direction <10% of the time)', '4 (Minimal Assist — solves routine problems 75–90%)', '6 (Mod I)', '3 (Mod Assist)'],
          0, ['Quiz 3 L5 #8', 'Rehab_Lec_5_Q #17', 'Therapistata Key 17A'], 'w5_scales',
          hook='محتاجة تنبيه/توجيه بسيط (<10% من الوقت) بس = 5 (Supervision)!', weight=34),

        q('w5_fim_2helpers', 'mcq',
          'FIM Case: Patient requires 2 helpers to undress lower body (even if mod assist for part). The FIM score is:',
          ['1 (Total Assist)', '2 (Max Assist)', '3 (Mod Assist)', '4 (Min Assist)'],
          0, ['Rehab_Lec_5_Q #9'], 'w5_scales',
          hook='قاعدة ثابتة في FIM: لو المريض يحتاج مساعدَين (2 helpers) = دائماً Score 1 (Total Assist)!', weight=34),

        q('w5_fim_effort_pct', 'mcq',
          'In FIM scoring, if the helper provides 50%–75% of the effort and the patient performs 25%–49%, the score is:',
          ['1 (Total Assist)', '2 (Max Assist)', '3 (Mod Assist)', '4 (Min Assist)'],
          1, ['Rehab_Lec_5_Q #4'], 'w5_scales',
          hook='75%+ مريض = 4 (Min) · 50–74% = 3 (Mod) · 25–49% = 2 (Max) · <25% = 1 (Total).', weight=32),

        q('w5_fim_mem_dent', 'mcq',
          'FIM Cases: (a) Using a self-made daily planner for memory = 6 (Mod I). (b) Using dentures independently to chew a regular diet = 6 (Mod I).',
          DUAL_OPTS, 2, ['Rehab_Lec_5_Q #1/#14'], 'w5_scales',
          hook='الاتنين صح — استخدام أداة تعويضية (planner أو dentures) = Modified Independence (6).', weight=30),

        q('w5_fim_setup_bal', 'mcq',
          'FIM Cases: (a) Helper only places clothes on nightstand, patient dresses alone = 5 (Set-up). (b) Helper physically steadies patient for balance during toileting = 4 (Min Assist).',
          DUAL_OPTS, 2, ['Rehab_Lec_5_Q #6/#13'], 'w5_scales',
          hook='الاتنين صح! Set-up = 5 · Contact guard / physical steadying (≥75% مريض) = 4.', weight=28),

        q('w5_fim_bedpan_rule', 'mcq',
          'If a patient uses a bedpan for toileting (unable to use toilet or commode), what should you score for Toilet TRANSFERS on FIM?',
          ['7 (Independent)', '4 (Min Assist)', 'Do not assess toilet transfer', '6 (Mod I)'],
          2, ['Rehab_Lec_5_Q #5/#8'], 'w5_scales',
          hook='قاعدة FIM: لو المريض بيستخدم bedpan فقط، متقيّمش Toilet Transfer! (أما الـ Toileting task نفسها فلو بمساعدة كاملة = 1).', weight=26),

        q('w5_fim_accident_tf', 'tf',
          'In FIM, if an incontinent patient wears a brief and does NOT soil linens or clothing, it is NOT counted as an accident.',
          TF_OPTS, 0, ['Rehab_Lec_5_Q #15'], 'w5_scales',
          hook='True — تعريف الـ accident في FIM = wetting linens and/or clothing only.', weight=24),

        q('w5_berg_facts', 'mcq',
          'Berg Balance Scale: (a) Consists of 14 objective items scored 0–4 (max 56), NOT including gait. (b) A change of 8 points (not 3) indicates 95% confidence of real change in the elderly.',
          DUAL_OPTS, 2, ['Rehab_Hints p19–20', 'Lec 5 Slide 35/38'], 'w5_scales',
          hook='الاتنين صح! وكمان: Turn 360° (Item 11) · Ruler 2, 5, 10" · دايماً سجّل أدنى درجة (lowest) لو شاكك!', weight=34),

        q('w5_berg_trap_tf', 'tf',
          'Berg Balance Scale score less than 45 indicates MODERATE risk of falling.',
          TF_OPTS, 1, ['Quiz 3 L5 #6', 'PT12 Quiz 1 #4'], 'w5_scales',
          hook='False — الصياغة الرسمية: < 45 = GREATER risk of falling (مش moderate)!', weight=34),

        q('w5_cog_dementia_tf', 'tf',
          'The typical onset of dementia is weeks to months.',
          TF_OPTS, 1, ['Quiz 3 L5 #7', 'PT12 Quiz 1 #3'], 'w5_scales',
          hook='False — Weeks to months = DEPRESSION. Dementia = months to years · Delirium = hours to days.', weight=32),

        # --- Extra classic PT6 / 2017 / PT7 T/F & MCQ gems ---
        q('w1_t_early_rehab', 'tf',
          'Rehabilitation is a multifactorial process requiring careful assessment and participation of multiple disciplines.',
          TF_OPTS, 0, ['PT6 Fin #7/#22', '2017 Fin A-9'], 'w1_intro',
          hook='True.', weight=18),

        q('w1_t_new_skills', 'mcq',
          'Developing new skills in rehabilitation: (a) According to residual disability. (b) May help the patient get a new job.',
          DUAL_OPTS, 2, ['PT6 Fin #6'], 'w1_intro',
          hook='الاتنين صح — واحدة من الـ 6 وسائل في سلايد 7.', weight=20),

        q('w2_t_perm_amp', 'mcq',
          'Classification of disability: (a) Amputation of limbs is permanent disability. (b) Paralytic stroke is temporary disability.',
          DUAL_OPTS, 2, ['Quiz 2 L2 #6'], 'w2_disab1',
          hook='الاتنين صح حسب مفتاح كويز 2.', weight=22),

        q('w2_t_rev_order_tf', 'tf',
          'Handicaps lead to disability, which leads to impairment (either temporary or permanent).',
          TF_OPTS, 1, ['PT7 Mid II-5'], 'w2_disab1',
          hook='False — الترتيب معكوس! الصح: Disease → Impairment → Disability → Handicap.', weight=24),

        q('w2_t_imp_types_tf', 'tf',
          'Impairments may be sensory, physical, or psychological (mental).',
          TF_OPTS, 0, ['PT6 Fin III-10', '2017 Fin B-2'], 'w2_disab1',
          hook='True.', weight=20),

        q('w3_t_at_examples', 'mcq',
          'Examples of assistive devices and technology include: (a) Specialized computer software. (b) Prosthesis.',
          DUAL_OPTS, 2, ['Quiz 2 L3 #11'], 'w3_disab2',
          hook='الاتنين صح.', weight=20),

        q('w3_t_hand_sev_tf', 'tf',
          'Handicaps cover only a limited range of severity.',
          TF_OPTS, 1, ['2017 Fin A-20/B-5'], 'w3_disab2',
          hook='False — تتراوح من very mild إلى very severe.', weight=20),

        q('w4_t_comp_vs_screen', 'tf',
          'Comprehensive testing scans data quickly to justify referrals, while screening examination provides a broad database for treatment planning.',
          TF_OPTS, 1, ['PT6 Fin III-3/4', 'PT7 Mid II-1', 'Old Undated I-2'], 'w4_assess1',
          hook='False — متبدّلين! Screening = quick scan & justify referrals · Comprehensive = broad database.', weight=26),

        q('w4_t_ltg_stg_tf', 'tf',
          'Long-term goals describe the specific procedures needed to attain short-term goals.',
          TF_OPTS, 1, ['PT6 Fin III-5'], 'w4_assess1',
          hook='False — العكس! Short-term goals هي الإجراءات الموصلة للـ long-term goals.', weight=24),

        q('w4_t_env_assess_tf', 'tf',
          'Environmental assessment inside and outside the home identifies obstructions and how to facilitate access.',
          TF_OPTS, 0, ['PT6 Fin III-12'], 'w4_assess1',
          hook='True.', weight=20),

        q('w4_t_scars_both', 'mcq',
          'Scars can be detected during physical examination by: (a) Inspection. (b) Palpation.',
          DUAL_OPTS, 2, ['Therapistata L4 #38', 'Rehab_Hints p16'], 'w4_assess1',
          hook='الاتنين صح — الـ Scars تظهر في Inspection و Palpation.', weight=24),

        q('w4_t_subj_obj_tf', 'tf',
          'Subjective and objective data concern the present level of function and dysfunction.',
          TF_OPTS, 0, ['PT6 Fin III-14'], 'w4_assess1',
          hook='True — سلايد Goals of Evaluation.', weight=18),

        q('w4_t_diag_obj_tf', 'tf',
          'The diagnostic interview establishes a solid basis for the PT subjective evaluation (chief complaint & rapport).',
          TF_OPTS, 0, ['2017 Fin A-16', 'PT6 Fin III-15'], 'w4_assess1',
          hook='True — ملحوظة: سؤال PT12/2017 بيعتبر الـ interview أساس الـ subjective evaluation وبناء rapport.', weight=22),

        q('w4_t_fine_dex_tf', 'tf',
          'Gross hand activities include manual dexterity, reach out and grasp, and index-to-thumb pinch.',
          TF_OPTS, 1, ['PT6 Fin III-11'], 'w4_assess1',
          hook='False — دي FINE hand activities!', weight=22),

        q('w4_t_work_assess', 'mcq',
          'In functional evaluation, "Work assessment" evaluates:',
          ['Cooking and cleaning', 'Skills required to perform a specific job', 'Manual dexterity only', 'Sitting posture only'],
          1, ['PT6 Fin II-24'], 'w4_assess1',
          hook='Cooking/cleaning = Household operation · Specific job skills = Work assessment.', weight=20),

        q('w4_t_coord_g3_tf', 'tf',
          'In coordination testing, grade 3 means "unable to do the movement".',
          TF_OPTS, 0, ['PT7 Mid I-5', 'Quiz 3 L4 #8'], 'w4_assess1',
          hook='True — 1 = do · 2 = with some difficulty · 3 = unable.', weight=24),

        q('w4_t_rldis_tf', 'tf',
          'Two-point discrimination defect is the inability to identify the right and left sides of one’s own body.',
          TF_OPTS, 1, ['PT7 Mid II-4'], 'w4_assess1',
          hook='False — ده Right–Left disorientation.', weight=22),

        q('w4_t_muscle_goal', 'mcq',
          'In physical examination, the goal of muscle testing includes: (a) Selective fine movements of hands. (b) Testing main voluntary movements.',
          DUAL_OPTS, 2, ['Quiz 3 L4 #7', 'REHAB_5 p34'], 'w4_assess1',
          hook='الاتنين صح — LMN = individual muscle test · UMN = functional/motor patterns.', weight=22),

        q('w5_t_fim_blank_tf', 'tf',
          'If a FIM item cannot be tested due to safety risk, leave it blank on the scoring sheet.',
          TF_OPTS, 1, ['Rehab_Hints p19'], 'w5_scales',
          hook='False — ممنوع تسيب خانة فاضية في FIM؛ سجّل 1 (Total Assist).', weight=26),

        q('w5_t_berg_low_tf', 'tf',
          'When scoring the Berg Balance Scale, if you are unsure between two grades, always record the LOWEST grade.',
          TF_OPTS, 0, ['Rehab_Hints p20'], 'w5_scales',
          hook='True — قاعدة مهمة في Berg.', weight=24),

        q('w5_t_berg_360_tf', 'tf',
          'In the Berg Balance Scale, item 11 assesses turning 180 degrees.',
          TF_OPTS, 1, ['Rehab_Hints p20', 'Lec 5 Slide 35'], 'w5_scales',
          hook='False — Turn 360° (مش 180°!).', weight=24),

        q('w5_t_fim_ratio_tf', 'tf',
          'The Functional Independence Measure (FIM) uses a 7-level ratio scale.',
          TF_OPTS, 1, ['Rehab_Hints p19'], 'w5_scales',
          hook='False — 7-level ORDINAL scale (مش ratio!).', weight=24),

        q('w5_t_fim_dc_tf', 'tf',
          'Admission FIM is collected within 72 hours of admission, and discharge FIM is collected within 72 hours before discharge.',
          TF_OPTS, 0, ['Rehab_Hints p19', 'PT12 Quiz 1 #10'], 'w5_scales',
          hook='True.', weight=24),
    ]

    # Dynamic ranking: PT12 first, then post-midterm (Wheelchair + Accessibility), then PT11, then high-freq repeats
    def score(it):
        s = it['weight']
        s += it['freq'] * 10
        if it['pt12']:
            s += 40
        if it['post_mid']:
            s += 32
        if it['pt11']:
            s += 22
        if it['kind'] == 'mcq':
            s += 14
        return s

    items.sort(key=lambda x: (-score(x), x['uid']))
    for idx, it in enumerate(items, 1):
        it['num'] = idx
        if it['pt12']:
            it['tier_key'] = 'must'
            it['prob_label'] = 'PT12'
            it['badge_kind'] = 'hot'
        elif it['post_mid'] and it['freq'] >= 2:
            it['tier_key'] = 'must'
            it['prob_label'] = f"بعد الميد · {it['freq']}×"
            it['badge_kind'] = 'new'
        elif it['post_mid']:
            it['tier_key'] = 'must'
            it['prob_label'] = 'بعد الميد'
            it['badge_kind'] = 'new'
        elif it['pt11'] and it['freq'] >= 2:
            it['tier_key'] = 'must'
            it['prob_label'] = f"PT11 · {it['freq']}×"
            it['badge_kind'] = 'hot'
        elif it['pt11']:
            it['tier_key'] = 'must'
            it['prob_label'] = 'PT11'
            it['badge_kind'] = 'amber'
        elif it['freq'] >= 3:
            it['tier_key'] = 'must'
            it['prob_label'] = f"اتكرر {it['freq']}×"
            it['badge_kind'] = 'hot'
        elif it['freq'] == 2:
            it['tier_key'] = 'high'
            it['prob_label'] = 'اتكرر مرتين'
            it['badge_kind'] = 'amber'
        else:
            it['tier_key'] = 'norm'
            it['prob_label'] = 'سنة سابقة'
            it['badge_kind'] = 'muted'

    return items


# =====================================================================
# 6 INTERACTIVE CLICK-TO-MATCH TABLES
# =====================================================================
MATCHING_TABLES = [
    {
        'id': 'm_ud_principles',
        'title': '1. Universal Design — 7 Principles & Slide Examples',
        'tag': 'Week 8 · بعد الميد',
        'pt11': True,
        'pairs': [
            ['1. Equitable Use', 'Power doors with sensors; adaptable theater seating'],
            ['2. Flexibility in Use', 'Scissors for right/left-handed users; multi-feedback ATM'],
            ['3. Simple & Intuitive Use', 'Moving sidewalk/escalator; manual with drawings & no text'],
            ['4. Perceptible Information', 'Tactile/visual/audible thermostat; airport voice signage'],
            ['5. Tolerance for Error', 'Double-cut car key; software "undo" feature'],
            ['6. Low Physical Effort', 'Lever/loop door handles; touch lamps without switch'],
            ['7. Size & Space for Approach', 'Wide subway gates; front-mounted appliance controls'],
        ],
    },
    {
        'id': 'm_wc_fit',
        'title': '2. Wheelchair Fit Errors & Resulting Complication',
        'tag': 'Week 7 · بعد الميد',
        'pt11': True,
        'pairs': [
            ['Seat width TOO WIDE', 'Poor propulsion, door fit issues, postural deviation'],
            ['Seat width TOO NARROW', 'Skin irritation & inhibits transfer ease'],
            ['Seat length TOO LONG', 'Skin breakdown at popliteal fossa; blocks 90° knee flexion'],
            ['Seat length TOO SHORT', 'Irritation back of thigh; ↑ weight on ischial tuberosities'],
            ['Seat height TOO SHORT', 'Lowered footrests; ↑ hip angle; ↑ ischial pressure'],
            ['Armrest height TOO LOW', 'Fatigue of lengthened trapezius; slump posture; poor transfers'],
        ],
    },
    {
        'id': 'm_wc_types',
        'title': '3. Wheelchair Types & Signature Feature',
        'tag': 'Week 7 · بعد الميد',
        'pt11': True,
        'pairs': [
            ['Standard W/C', 'Chrome, non-adjustable; hospitals/airports, short-term use'],
            ['Heavy-Duty W/C', 'Patient >200–250 lbs (up to 600 lbs); reinforced back & seat'],
            ['Amputee W/C', 'Axle 2" behind COG; wheels further back; anti-tippers'],
            ['Indoor W/C', 'Drive wheels are in the FRONT'],
            ['Sports W/C', 'Low-profile back, lightweight, NO armrests, angled wheels'],
            ['Reclining W/C', 'Gravity assist for trunk, BP control, ulcers, rear wheels back'],
        ],
    },
    {
        'id': 'm_gait_patterns',
        'title': '4. Gait Patterns & Weight Bearing / Sequence',
        'tag': 'Week 6 · Gait',
        'pt11': False,
        'pairs': [
            ['Four-point gait', 'Bilateral devices; slow & most stable; 3 points always on ground'],
            ['Two-point gait', 'Bilateral devices; faster; closely mimics normal gait'],
            ['Three-point gait', 'NWB; 2 crutches/walker (NOT 2 canes); ~2× O₂ cost'],
            ['Modified 3-point gait', 'Used for Toe-Touch WB (TTWB, ~15–20%)'],
            ['Swing-through gait', 'Both crutches forward, then both legs swing PAST crutches'],
        ],
    },
    {
        'id': 'm_iq_handicap',
        'title': '5. IQ Ranges & Classification (PT12 Slide Cutoffs)',
        'tag': 'Week 3 · PT12 & PT11',
        'pt11': True,
        'pairs': [
            ['≥ 125', 'Superior intelligence'],
            ['90 – 110', 'Average intelligence'],
            ['70 – 89 (PT11: 69–89)', 'Borderline intelligence'],
            ['52 – 69 (PT11: 52–67)', 'Mild mental retardation (e.g., IQ 60)'],
            ['36 – 51', 'Moderate mental retardation (e.g., IQ 45)'],
            ['20 – 35 / < 20', 'Severe (20–35) / Profound (< 20)'],
        ],
    },
    {
        'id': 'm_team_levels',
        'title': '6. Rehab Team Levels & Key Roles',
        'tag': 'Week 1 · PT12 & PT11',
        'pt11': True,
        'pairs': [
            ['1st Level (Core)', 'Same unit daily (MD, RN, PT, OT, SW); develop process & guidelines'],
            ['2nd Level (Extended)', 'Multiple sites/units (dietitian, pharmacist, psych, SLP, dentist)'],
            ['3rd Level (Consultants)', 'Experts invited by core to give advice / recommendations'],
            ['Transdisciplinary', 'Primary therapist leader; maximizes strengths; cuts duplication'],
            ['Physiatrist', 'Primary care physician & gatekeeper for all rehab services'],
        ],
    },
]


# =====================================================================
# 34 3D FLIP FLASHCARDS (ERRATA, ACCESSIBILITY, WHEELCHAIR, GAIT/SCALES, TEAM/DISAB)
# =====================================================================
FLASHCARDS = [
    # --- أخطاء الفايلات (6) ---
    ('f_err1', 'أخطاء الفايلات', 'حالة Mrs. M الاستحمام (Bathing FIM) = 3 ولا 2؟',
     ['2 (Max Assist) — 4/10 body areas = 40% effort', 'NOT 3 (Mod Assist)'], 'Rehab_Questions p8/p32 كان مظلل B بالغلط. الصح D (2 Max Assist).'),
    ('f_err2', 'أخطاء الفايلات', 'أقصى ارتفاع لحافة الحوض (Sink rim) = 34" ولا 35"؟',
     ['34" maximum to rim / counter surface', 'NOT 35"'], 'خطأ مطبعي في ملف Important_numbers_lec_8 p4؛ السلايد الأصلية p36 كاتبة 34".'),
    ('f_err3', 'أخطاء الفايلات', 'نقطة خطر السقوط في Berg Balance Scale؟',
     ['< 45 = GREATER risk of falling', 'NOT >45 and NOT moderate'], 'Rehab_Hints p20 كان كاتب >45 بالغلط، وPT12 Quiz 1 #4 أكد <45 = greater risk.'),
    ('f_err4', 'أخطاء الفايلات', 'IQ 20–25 وفرق أرقام PT12 vs PT11 في الـ IQ؟',
     ['IQ 20–25 = Severe MR (20–35)', 'PT12: Borderline 70–89 · Mild 52–69', 'PT11: Borderline 69–89 · Mild 52–67'], 'مفتاح Therapistata p42 كان كاتب 5.C بالغلط، الصح D.'),
    ('f_err5', 'أخطاء الفايلات', 'Structure of shoulder region تحت ICF Body Function ولا Body Structure؟',
     ['Body STRUCTURE (NOT Body Function)', 'Pain = Body Function'], 'مفتاح Therapistata L2 #9 كان كاتب C بالغلط، الصح A.'),
    ('f_err6', 'أخطاء الفايلات', 'نوع الـ Edema و Grade 1 في الـ Coordination؟',
     ['Type of edema = PALPATION (presence = Inspection)', 'Coordination Grade 1 = Do movement', '2 = some difficulty · 3 = unable'], 'Rehab_Questions L4 #39 كان غلط، وREHAB_5 عدّلت خطأ Grade 1.'),

    # --- أرقام Accessibility (9) ---
    ('f_acc1', 'أرقام Accessibility', 'ADA Ramp: الميل، العرض، الـ Landings، الدرابزين؟',
     ['Max slope: 1:12 | Cross slope: < 1:50', 'Min width: 36" | Landings: ≥ 60" long & 5 ft sq', 'Handrails both sides: rise > 6" or length > 72"'], 'كل حواف الرامب لازم تكون محمية.'),
    ('f_acc2', 'أرقام Accessibility', 'أقصى ارتفاع للـ Threshold (عتبة الباب)؟',
     ['Exterior sliding doors: 3/4" (19 mm)', 'Other doors: 1/2" (13 mm)'], 'Week 8 — slide 18.'),
    ('f_acc3', 'أرقام Accessibility', 'أبعاد الباب الصافية (Doorways)؟',
     ['Clear width: ≥ 32" (door open 90°)', 'Clear height: ≥ 80" (NOT 50"!)', 'Accessible handles: lever / loop (no pinch/twist)'], 'سؤال PT8 #25 لعب على رقم 50"!'),
    ('f_acc4', 'أرقام Accessibility', 'أرقام السلالم (Stairs Specifications)؟',
     ['Tread: ≥ 11" | Max nosing: 1½" (NOT 2.5"!)', 'Underside slope: ≥ 60° (NOT 30°!)', 'Handrail extension: 12" | Riser diff trips at: 1/8"'], 'سؤال PT8 T/F #26 لعب على 2.5"!'),
    ('f_acc5', 'أرقام Accessibility', 'أرقام المصاعد (Elevator Specifications)؟',
     ['Call buttons: 42" | Lantern: ≥ 72"', 'Door reopening: 5" & 29"', 'Floor buttons: 54" side / 48" front max', 'Emergency: ≥ 35" | Comm: ≤ 48" | Light: ≥ 5 foot-candles'], 'Car size: 54" deep × 80" wide min (68" alt).'),
    ('f_acc6', 'أرقام Accessibility', 'أرقام التواليت (Toilet Specifications)؟',
     ['Seat height: 17"–19" (NOT 33"!)', 'REAR grab bar: 36" | SIDE grab bar: 42"', 'Flush controls: ≤ 44" (on wide side)'], 'أشهر فخ تبديل: 36" rear و 42" side!'),
    ('f_acc7', 'أرقام Accessibility', 'أرقام الحوض (Sink Specifications)؟',
     ['Rim max: 34" | Knee space: ≥ 29" | Bowl bottom: ≥ 27"', 'Underneath clear: 30" × 19" | Bowl depth max: 6½"', 'Clear floor: 30" × 48" FORWARD approach (NOT backward!)'], 'الحنفيات: closed fist operable.'),
    ('f_acc8', 'أرقام Accessibility', 'الـ 7 مبادئ للـ Universal Design بالترتيب؟',
     ['1. Equitable (power doors)', '2. Flexibility (L/R scissors, ATM)', '3. Simple & Intuitive (escalator, drawing manual)', '4. Perceptible Info (thermostat, airport voice)', '5. Tolerance for Error (double-cut key, undo)', '6. Low Physical Effort (lever, touch lamp)', '7. Size & Space (wide gates, front controls)'], 'WITHOUT adaptation or specialized design!'),
    ('f_acc9', 'أرقام Accessibility', 'Ramps vs Lifts (العيوب والمميزات)؟',
     ['Ramp PRO: gentle incline, independence', 'Ramp CON: large/obtrusive, long, maintenance', 'Lift PRO: less space, less maintenance, shorter travel', 'Lift CON: depends on electricity, battery cost'], 'Week 8 — slides 20 & 23.'),

    # --- مقاسات Wheelchair (7) ---
    ('f_wc1', 'مقاسات Wheelchair', 'معادلات الـ 5 مقاسات لـ Wheelchair Fit؟',
     ['Width: widest trochanter + 2" (hand each side)', 'Length: buttock→popliteal − 2" (2–3 fingers)', 'Height: heel→popliteal + 2" (90°/90°)', 'Armrest: buttock→olecranon + 1" + cushion', 'Back: buttock→axillary fold − 4" (4 fingers)'], 'الأصابع: Width (يد) · Length (2–3) · Back (4)!'),
    ('f_wc2', 'مقاسات Wheelchair', 'Seat Width: Too Wide vs Too Narrow؟',
     ['Too WIDE: poor propulsion, door fit, postural deviation', 'Too NARROW: skin irritation, inhibits transfer ease'], ''),
    ('f_wc3', 'مقاسات Wheelchair', 'Seat Length: Too Long vs Too Short؟',
     ['Too LONG: popliteal fossa breakdown, blocks 90° knee flex', 'Too SHORT: thigh irritation, ↓ back stability, ↑ ischial weight'], ''),
    ('f_wc4', 'مقاسات Wheelchair', 'Seat Height: Too High vs Too Short؟',
     ['Too HIGH: poor propulsion, poor desk fit, tipping fwd, feet off floor', 'Too SHORT: lowered footrests, ↑ hip angle, ↑ ischial weight'], ''),
    ('f_wc5', 'مقاسات Wheelchair', 'Armrest & Back Height: Too High vs Too Low؟',
     ['Armrest HIGH: poor propulsion/UE/transfers, postural dev.', 'Armrest LOW: trap fatigue (lengthened), slump, poor transfers', 'Back HIGH: restricts scapula | Back LOW: poor trunk support'], ''),
    ('f_wc6', 'مقاسات Wheelchair', 'الفرق بين الـ 8 أنواع للـ Wheelchair؟',
     ['Standard: hospital/airport | Heavy: >200–250 up to 600 lbs', 'Amputee: axle 2" behind COG | Indoor: front drive wheels', 'Sports: low back, NO armrests, angled wheels', 'Power: UE impairments | Reclining: gravity/BP/ulcers', 'Stair-climbing: FDA approved, not covered by most insurance'], ''),
    ('f_wc7', 'مقاسات Wheelchair', 'مناطق تحميل العظم (Bony Areas) وعوامل الخطر؟',
     ['Ischial tub., coccyx, greater trochanter, spinous proc.', 'Head plate/ears, back of head, elbows, knees, ankles/heels', 'NOT tip of the nose!'], 'الخطر: poor nutrition, incontinence, excessive sweat, poor sensation.'),

    # --- Gait و FIM و Berg (6) ---
    ('f_g1', 'Gait و FIM و Berg', 'أرقام تركيب أجهزة المشي (Fitting Numbers)؟',
     ['Parallel bars: 4" wider · 15–20° elbow · 6" ant.', 'Walker: 15–25° elbow | Cane: ulnar styloid / 15–25°', 'Axillary crutch: 2–3 fingers · 6" at 45° · 20–30°', 'Forearm crutch: 1–1.5" cuff · neutral wrist'], ''),
    ('f_g2', 'Gait و FIM و Berg', 'العضلات الأساسية للـ Assistive Gait Devices؟',
     ['UE: scapular stabilizers/depressors, shoulder EXTENSORS, elbow extensors, finger FLEXORS', 'LE: hip EXTENSORS & ABDUCTORS, knee ext/flex, ankle DORSIFLEXORS'], 'أشهر فخ: extensors بدل flexors في الأصابع!'),
    ('f_g3', 'Gait و FIM و Berg', 'نسب الـ WB وقاعدة السلالم؟',
     ['TTWB = 15–20% (Modified 3-pt) | PWB = 35–40% | FWB = 100%', 'Stairs: "Up with the GOOD, Down with the BAD"', 'Crutch/cane goes in CONTRALATERAL hand'], ''),
    ('f_g4', 'Gait و FIM و Berg', 'ملخص FIM في سطرين؟',
     ['18 items (13 motor + 5 cog) · 7-level ORDINAL · max 126', 'Within 72h adm & 72h pre-DC | No blanks (1 if untestable)', '2 helpers = ALWAYS 1 | Bathing 4/10 = 2 | Soup = 5'], ''),
    ('f_g5', 'Gait و FIM و Berg', 'ملخص Berg Balance Scale في سطرين؟',
     ['14 objective items (0–4, max 56) · ~20 min · NO gait', '< 45 = greater fall risk | 8 pts = real change in elderly', 'Item 11 = turn 360° | Unsure → LOWEST score'], ''),
    ('f_g6', 'Gait و FIM و Berg', 'Screening: Vision · Hearing · Cognitive Onsets؟',
     ['Vision: normal q2y | diabetic/glaucoma q6–12m', 'Whisper (word) vs Finger rub (2 fingers) | cerumen', 'Delirium: hrs–days | Depression: wks–mos | Dementia: mos–yrs'], ''),

    # --- Team و Disability (6) ---
    ('f_td1', 'Team و Disability', 'Team Benefits: Patient vs HCP؟',
     ['PATIENT: holistic, coordination, trust, ↑ education, independence', 'HCP ONLY: ↑ communication between HCPs + respect/learn other roles'], 'اتكررت 4 مرات في الامتحانات!'),
    ('f_td2', 'Team و Disability', 'Team Levels (1st / 2nd / 3rd) + Transdisciplinary؟',
     ['1st (Core): same unit daily (MD/RN/PT/OT/SW) → process/guidelines', '2nd (Extended): multiple units (diet/pharm/psych/SLP/dentist)', '3rd (Consultants): invited experts → advice/recommendations', 'Transdisciplinary: primary leader, cuts duplication'], ''),
    ('f_td3', 'Team و Disability', 'Nagi vs ICF + Capacity vs Performance؟',
     ['Nagi: Pathophysiology → Impairment (organ) → Func. limit (person) → Disability (society)', 'ICF adds ENVIRONMENTAL factors (Personal NOT classified)', 'Capacity = CAN do (standard) | Performance = ACTUALLY do (usual)'], ''),
    ('f_td4', 'Team و Disability', 'مراحل الوقاية الـ 3 (Prevention Stages)؟',
     ['Primary (Ind): immunization, Vit-A, iron/folic', 'Primary (Comm): trained dai, iodized salt', 'Secondary: early detection, screening, growth monitoring', 'Tertiary: schools for blind/deaf, grants-in-aid, PT/OT inst.'], ''),
    ('f_td5', 'Team و Disability', 'Impairment vs Disability vs Handicap + Timing؟',
     ['Impairment (micro/measurable) · Disability (individual/measurable)', 'Handicap (macro/societal — NOT measurable!)', 'Progressive = worsens | Regressive = improves (stroke+PT)'], ''),
    ('f_td6', 'Team و Disability', 'Functional (0–3) vs Coordination (1–3) + Exam Traps؟',
     ['Functional: 0 can’t · 1 great assist · 2 min · 3 independent', 'Coordination: 1 do · 2 w/ difficulty · 3 unable', 'Medical exam: etiology/bowel&bladder/psych | Scars = BOTH'], 'Gross = extrapyramidal/cerebellum · Fine = cortical.'),
]
