# -*- coding: utf-8 -*-
"""
Builds the PUBLIC, unified, verbatim Ergonomics Exam Bank for PT12:
  Output: public/year-3/ergonomics/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/ergonomics/final

Sources combined & deduplicated (verbatim text preserved):
  - Dr Amr Abu El-elaa — Bank Part 1 (24 Qs)
  - May 2018 Final Exam (10 T/F + 10 MCQ + 2 Discuss)
  - Dr Amr Abu El-elaa — Ergonomics Final / Part 2 (25 Qs)
  - PT7 2022 Final (T/F Q25–Q50 + MCQ Q1–Q30; Q1–Q24 missing from scans)
  - PT8 2023 Final Model A — Prof. Dr. Aness S. Ghait (50 T/F + 30 MCQ)
  - PT9 Confirmed Clarifications (6 T/F items from Telegram)
  - PT11 2025 Final — Ultradata PT11 Telegram Thread (50 Comments + 3 Essays)
  - PT12 Quiz 1 (10 MCQ + 10 T/F)

Guarantees:
  - Public page (NO noindex!) for the entire PT12 batch.
  - Zero duplicate questions across all sources.
  - Continuous sequential numbering #1..#N (NO chapter grouping).
  - Strictly ranked by exam frequency & PT11/professor likelihood.
  - Source errors/typos corrected against lecture PDFs & explicitly flagged.
  - Exact True vs False statistics computed dynamically.
"""

import html
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'ergonomics', 'final.html')

TF_OPTS = ['True', 'False']


def q(uid, kind, text, options, correct, sources, pt11=False, pt12=False,
      hook='', correction='', weight=0, src_count_override=None, is_new_pt11=False):
    """Build a single canonical verbatim exam item."""
    return {
        'uid': uid,
        'kind': kind,           # 'mcq' | 'tf'
        'text': text.strip(),
        'options': list(options),
        'correctIndex': int(correct),
        'sources': list(sources),
        'freq': src_count_override if src_count_override is not None else len(sources),
        'pt11': pt11,
        'pt12': pt12,
        'is_new_pt11': is_new_pt11,
        'hook': hook.strip(),
        'correction': correction.strip(),
        'weight': weight,
    }


def build_raw_questions():
    items = [
        # =====================================================================
        # TIER A — VERBATIM MCQ CORE (PT8 2023 + PT11 2025 + Dr Amr + 2018 + PT7)
        # =====================================================================
        q('mc_tos_neck', 'mcq',
          'Compression of blood vessels between neck and shoulder caused by reaching above shoulder level diagnosed as :',
          ['CTS', 'Thoracic Outlet Syndrome', "Raynaud's Syndrome"], 1,
          ['PT8 #21', 'PT11', 'Dr Amr 1 #19', 'Dr Amr 2 #10'], pt11=True,
          hook='الـ brachial plexus بيتضغط بين الـ clavicle و first rib → weakened pulse و numbness في الصوابع.',
          weight=20),

        q('mc_tos_causes', 'mcq',
          'Frequent reaching above shoulder level, carrying heavy objects, or poor posture as forward head tilt leads to :',
          ['Tendinitis', 'Tenosynovitis', 'Thoracic Outlet Syndrome'], 2,
          ['PT8 #28', 'PT11', 'May 2018 #7', 'Dr Amr 2 #9'], pt11=True,
          hook='في May 2018 #7 جه: Compression of blood vessels between neck and shoulder caused by: Both a and b (reaching above shoulder + carrying heavy objects).'),

        q('mc_cubital', 'mcq',
          'Pressure ulnar nerve when elbows exposed to hard surfaces diagnosed as :',
          ['Cubital Tunnel Syndrome', 'CTS', "Raynaud's Syndrome"], 0,
          ['PT8 #24', 'PT11', 'Dr Amr 1 #20'], pt11=True,
          hook='الـ ulnar nerve بيغذي الـ ring والـ little fingers.',
          correction='تحذير مهم: في ملف Dr Amr 1 سؤال #20 الاختيارات كانت (a) CTS / b) Raynaud\'s / c) TOS) ومتظلل a) CTS بالغلط! الصح Cubital Tunnel Syndrome زي PT8 #24.',
          weight=25),

        q('mc_deq_combo', 'mcq',
          'Combination of tendinitis and tenosynovitis as :',
          ['Rotator Cuff Syndrome', "DeQuervain's Disease", 'Both a and b'], 1,
          ['PT8 #25', 'PT11', 'Dr Amr 1 #18'], pt11=True,
          hook='اتكررت مرتين في PT11: Tendonitis + Tenosynovitis = DeQuervain\'s (ألم عند base of the thumb من twisting و forceful gripping). وفي Dr Amr 1 #18 كانت: Tendosynovitis.',
          weight=25),

        q('mc_ganglion', 'mcq',
          'Accumulation of fluid within the tendon sheaths called:',
          ['Tendinitis', 'Tenosynovitis', 'Ganglion Cyst'], 2,
          ['PT8 #26', 'PT11'], pt11=True,
          hook='Bump تحت الجلد شائع في الـ hand والـ wrist.',
          correction='فخ PT11: جت باختيارات (Ganglion cyst / Edema / Both are true). كلمة edema مش مذكورة في تعريف الكتاب (lec3-notes p4) — الإجابة الدقيقة Ganglion Cyst.',
          weight=22),

        q('mc_raynaud_blanch', 'mcq',
          'Use of vibrating tools as hair clippers and jack hammers leads to :',
          ['Tendinitis', 'Tenosynovitis', 'Blanching of hand finger'], 2,
          ['PT8 #27', 'PT11', 'Dr Amr 2 #11'], pt11=True,
          hook='في Dr Amr 2 #11 جه نفس السبب والإجابة: Raynaud\'s (Vibration White Finger = blanching = ابيضاض طرف الصباع).',
          weight=15),

        q('mc_tennis', 'mcq',
          'Common CTD for elbow occurs when continually stress tendon cables, causing them to become irritable as Lateral Epicondylitis which called :',
          ["Golfer's elbow", 'Tennis elbow'], 1,
          ['PT8 #29', 'PT11'], pt11=True,
          hook='PT11 أكدوا إن Lateral = Tennis و Medial = Golfer اتكرروا بتاع 5–6 مرات في الامتحان! افتكرها: L في Lateral مع التنس (تتحرك لبره).',
          weight=30),

        q('mc_golfer', 'mcq',
          'Common CTD for elbow occurs when continually stress tendon cables, causing them to become irritable as Medial Epicondylitis which called :',
          ["Golfer's elbow", 'Tennis elbow'], 0,
          ['PT8 #30', 'PT11'], pt11=True,
          hook='Medial = Golfer\'s elbow (اتكررت كتير جداً في PT11).',
          weight=30),

        q('mc_scope', 'mcq',
          'Scope of Ergonomic Injuries :',
          ['(CTDs)', '(MSDs)', 'Both a and b'], 2,
          ['PT8 #2', 'PT11'], pt11=True,
          hook='متكررة كذا مرة في PT11 بفخ Both are true — الإجابة Both a and b (CTDs + MSDs).',
          weight=20),

        q('mc_ctd_def', 'mcq',
          'Health disorders arise from repeated biomechanical stress to: hands, wrist, elbows, shoulders, neck, back called :',
          ['(CTDs)', '(MSDs)', 'Both a and b'], 0,
          ['PT8 #3', 'PT11', 'PT12 Quiz 1 #8'], pt11=True, pt12=True,
          hook='Repeated biomechanical stress = CTDs. خلي بالك من فخ PT11 لما يجيب نفس التعريف مرتين مرة بـ Both ومرة بدون.',
          weight=22),

        q('mc_msd_def', 'mcq',
          'Health disorders affect soft tissue of body including nerves, tendons, cartilage, ligaments, and muscles called :',
          ['(CTDs)', '(MSDs)', 'Both a and b'], 1,
          ['PT8 #4', 'PT11'], pt11=True,
          hook='Soft tissue (nerves, tendons, cartilage, ligaments, muscles) = MSDs.',
          weight=20),

        q('mc_back_24', 'mcq',
          'Workplace back injuries constitute Approximately :',
          ['42%', '24%', '14%'], 1,
          ['PT8 #6', 'PT11'], pt11=True,
          hook='24% مش 42%! (دايماً بيعكس الرقمين).',
          weight=20),

        q('mc_us_36b', 'mcq',
          'Back injuries cost US Business per year :',
          ['$15 Billion', '$63 Billion', '$36 Billion'], 2,
          ['PT8 #7', 'PT11'], pt11=True,
          hook='US Business + $36 Billion per year (مش UK ومش $63B).',
          weight=20),

        q('mc_common_ctd', 'mcq',
          'Most Common Cumulative Trauma Disorders CTD :',
          ['CTS', 'Low Back Pain', 'Both'], 2,
          ['PT8 #8', 'PT11'], pt11=True,
          hook='الاتنين: Carpal Tunnel Syndrome + Low Back Pain.',
          weight=20),

        q('mc_goals_ergo', 'mcq',
          'Goals of Ergonomics in the Work place :',
          ['Increase safety', 'Increase errors', 'Both'], 0,
          ['PT8 #5', 'PT11'], pt11=True,
          hook='أهداف الـ Ergonomics الـ 5 (lec2-notes p1): Reduce risk of CTD · Increase safety · Increase productivity · Improve quality of work · Decrease fatigue and errors. في PT11 جاب reduce risk of CTD و increase productivity.',
          weight=16),

        q('mc_def_ergo_app', 'mcq',
          'Ergonomics is applied science of equipment design intend to :',
          ['Reduce operator discomfort', 'Minimize productivity', 'Both'], 0,
          ['PT8 #1', 'PT12 Quiz 1 #6'], pt12=True,
          hook='Maximize productivity (مش minimize!) + Reduce fatigue and discomfort.',
          weight=10),

        q('mc_force', 'mcq',
          'Amount of effort required to control tools, or to perform a task such as heavy lifting, pushing, pulling called:',
          ['Ergonomic', 'Force', 'Load'], 1,
          ['PT8 #9', 'PT11'], pt11=True,
          hook='PT11 جابوا كل Risk factors التعريفات الخمسة حرفياً (Force, Repetition, Awkward, Static, Contact stress).',
          weight=18),

        q('mc_repetition', 'mcq',
          'Performing series of motions continually or frequently for an extended period of time called:',
          ['Movement', 'ROM', 'Repetition'], 2,
          ['PT8 #10', 'PT11', 'PT12 Quiz 1 #5', 'PT12 Quiz 1 #2'], pt11=True, pt12=True,
          hook='Prolonged typing / repetitive hand tool usage = Repetition.',
          weight=22),

        q('mc_awkward', 'mcq',
          'Positions of body significantly deviate from neutral position while performing job tasks called:',
          ['Dynamic postures', 'Static postures', 'Awkward postures'], 2,
          ['PT8 #11', 'PT11', 'PT12 Quiz 1 #9'], pt11=True, pt12=True,
          hook='Deviate from neutral (working overhead, twisting, squatting, kneeling) = Awkward postures.',
          weight=22),

        q('mc_static', 'mcq',
          "Holding fixed posture such as gripping tools that can't be set down, standing in one place for prolonged periods called :",
          ['Dynamic postures', 'Static postures', 'Awkward postures'], 1,
          ['PT8 #12', 'PT11', 'PT12 Quiz 1 #4'], pt11=True, pt12=True,
          hook='Fixed position = Static postures. فخ PT11: جاب التعريف مرتين بين awkward و static مع Both are true — اقرأ الكلمة المفتاحية (deviate = awkward / fixed = static).',
          weight=22),

        q('mc_contact', 'mcq',
          'Resting wrist on edge of desk, or tool handles pressing into the palms cause ergonomic injury due to :',
          ['Force', 'Contact stress', 'Awkward postures'], 1,
          ['PT8 #13', 'PT11', 'PT12 Quiz 1 #1'], pt11=True, pt12=True,
          hook='تلامس الأنسجة الحساسة مع حرف حاد أو صلب = Contact stress.',
          correction='فخ PT11: جت باختيارات (Contact stress / Contact strain / Both) — الصح Contact stress فقط (مفيش حاجة اسمها Contact strain في المحاضرة).',
          weight=25),

        q('mc_age_load', 'mcq',
          'Effect of aging on human performance from ergonomic point of view :',
          ['Reaction time decreases', 'load capacity Decrease', 'Both'], 1,
          ['PT8 #14', 'PT11'], pt11=True,
          hook='مع السن: Reaction time LENGTHENS (بيطوّل/بيبطئ مش decreases!) و Workload capacity decreases.',
          correction='احذر من فخ PT11: أحد الطلاب كتب بالغلط "reaction time decreases" — الصح من lec2-notes p3: Reaction time lengthens (يزيد)، فالإجابة load capacity Decrease فقط.',
          weight=20),

        q('mc_age_vis', 'mcq',
          'Effect of aging on human performance from ergonomic point of view :',
          ['Visual abilities decrease', 'Auditory abilities Increase', 'Both'], 0,
          ['PT8 #15', 'PT11'], pt11=True,
          hook='Visual capabilities decrease · Temperature-related discomfort increases · Workload capacity decreases · Reaction time lengthens.',
          weight=15),

        q('mc_mil_half', 'mcq',
          'In USA army force MSDs represent ……………… all military disabilities :',
          ['Two third', 'half', 'one third'], 1,
          ['PT8 #16', 'PT11'], pt11=True,
          hook='Military disabilities = HALF (1/2). Civilian injuries within Marine Corps = ONE THIRD (1/3).',
          weight=20),

        q('mc_eng_pref', 'mcq',
          'The preferred mechanism to control ergonomic hazards called :',
          ['Administrative controls', 'Engineering controls'], 1,
          ['PT8 #17', 'PT11'], pt11=True,
          hook='PT11 جابوا 4–5 أسئلة على الـ engineering والـ administrative controls!',
          weight=20),

        q('mc_eng_redes', 'mcq',
          'Redesigning work station, work methods, and tools to reduce demands of job called :',
          ['Administrative controls', 'Engineering controls'], 1,
          ['PT8 #18', 'PT11', 'PT12 Quiz 1 #3'], pt11=True, pt12=True,
          hook='تغيير/تصميم الـ workstation أو الأدوات = Engineering controls.',
          weight=22),

        q('mc_adm_rot', 'mcq',
          'Rotating personnel to jobs with dissimilar physical requirements called :',
          ['Administrative controls', 'Engineering controls'], 0,
          ['PT8 #19', 'PT11', 'PT12 Quiz 1 #7'], pt11=True, pt12=True,
          hook='تنظيم شغل الناس (rotating personnel / work-rest schedules / training) = Administrative controls.',
          weight=22),

        q('mc_adm_rest', 'mcq',
          'Establishing work/rest schedules called :',
          ['Administrative controls', 'Engineering controls'], 0,
          ['PT8 #20', 'PT11'], pt11=True,
          hook='Work/rest schedules = Administrative controls.',
          weight=18),

        q('mc_vwf_both', 'mcq',
          'Hand blood vessels are damage from repeated exposure to vibration for long periods of time diagnosed as :',
          ['Vibration White Finger', "Raynaud's Syndrome", 'Both a and b'], 2,
          ['PT8 #22'],
          hook='الاتنين نفس المرض: Raynaud\'s Syndrome = Vibration White Finger.',
          weight=10),

        q('mc_cts_med', 'mcq',
          'Impingement of median nerve caused by irritation and swelling of tendons in the carpal tunnel diagnosed as :',
          ['Cubital Tunnel Syndrome', 'CTS', "Raynaud's Syndrome"], 1,
          ['PT8 #23'],
          hook='Median nerve في carpal tunnel → CTS (thumb + index + middle + lateral half of ring).',
          weight=10),

        # =====================================================================
        # PT11 NEW / RECONSTRUCTED MCQs (from Telegram comments + lecture PDFs)
        # =====================================================================
        q('mc_pt11_rad_pulse', 'mcq',
          'Weakened radial pulse occurs with',
          ['Thoracic outlet syndrome', 'CTS', 'Cubital'], 0,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='نفس فكرة سؤال T/F القديم (Weakened radial pulse occurs with carpel tunnel syndrome → False)، اتقلب في PT11 إلى MCQ!',
          weight=18),

        q('mc_pt11_retrain', 'mcq',
          'Retraining should be for',
          ['New job with different riskis', 'new risks', 'both of them'], 2,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='lec2-notes p4: Training annually, and retraining when assigned to a new job with different risks OR new risks are discovered → both of them.',
          weight=18),

        q('mc_pt11_superv', 'mcq',
          'Supervisors responsiblities are',
          ['Receiving ergonomic training', 'Ensure personnel training', 'Request help to manage risks', 'All of the above'], 3,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='الـ 3 مسؤوليات نصاً في جدول lec2-notes p6 → All of the above.',
          weight=18),

        q('mc_pt11_tighten', 'mcq',
          'To support your spine while lifting:',
          ['tighten your abdomen', 'relax your abdomen', 'both of them'], 0,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='lec2-notes p5: "Tighten abdominal muscles to support spine" (علشان تزوّد الـ IAP وتقلل الضغط على الـ discs).',
          weight=18),

        q('mc_pt11_iap_speed', 'mcq',
          'The intra-abdominal pressure increases by increasing the weight lifted and when the speed of the weight lifted is :',
          ['slower', 'Faster'], 1,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='lec5-notes p2 نصاً: "when the speed of the weight lifted is faster". (صياغة مقاربة من تعليق PT11 mid 5509/5519/5539).',
          weight=18),

        q('mc_pt11_tenosyn', 'mcq',
          'Swelling of the sheath that covers the tendon from constant rubbing (friction) against the tendon called :',
          ['Tendinitis', 'Tenosynovitis', 'Ganglion cyst'], 1,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='PT11 (mid 5531/5553): اتكررت مرتين — Friction between tendon and sheath = Tenosynovitis. (صياغة الجملة مطابقة لـ lec3-notes p4).',
          weight=16),

        q('mc_pt11_deq_site', 'mcq',
          "DeQuervain's disease commonly causes swelling and pain at :",
          ['Base of the thumb', 'Ring and little fingers', 'Medial elbow'], 0,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='PT11 (mid 5553): جت مرتين إن الـ DeQuervain\'s بتحصل في الـ thumb أو الـ thumb base (lec3-notes p5).',
          weight=16),

        # =====================================================================
        # CLASSIC HIGH-FREQUENCY MCQs (May 2018 + PT7 2022 + Dr Amr 1 & 2)
        # =====================================================================
        q('mc_pinch_pct', 'mcq',
          'Pinch grip strength is approximately represent % of strength of using the whole hand which equal:',
          ['25%', '50%', '75%'], 0,
          ['PT7 #18', 'PT11', 'Dr Amr 1 #24', 'Dr Amr 2 #22'], pt11=True,
          hook='اتكررت في 4 امتحانات بما فيها PT11!',
          weight=20),

        q('mc_waist_top', 'mcq',
          'Recommended Maximum Weights for Shelving Tasks:( Lifting from waist level to top shelf ) :',
          ['17.5 pounds', '17 pounds', '11 pounds'], 0,
          ['PT7 #20', 'Dr Amr 1 #9', 'Dr Amr 2 #24'],
          hook='Waist to top = 17.5 lb · Stand from squat = 17 lb · Floor to top = 11 lb.',
          weight=12),

        q('mc_strat_1', 'mcq',
          'The first strategy of ergo system :',
          ['reducing stress', 'designing machines', 'matching job demands with people abilities', "improving people's knowledge about environment"], 0,
          ['PT7 #7', 'May 2018 #3', 'Dr Amr 1 #14', 'Dr Amr 2 #17'],
          hook='الترتيب: 1 reducing stress → 2 designing machines → 3 matching demands → 4 improving knowledge.',
          weight=14),

        q('mc_strat_2', 'mcq',
          'The second strategy of ergo system :',
          ['reducing stress', 'designing machines', 'matching job demands with people abilities', "improving people's knowledge about environment"], 1,
          ['PT7 #8', 'May 2018 #4', 'Dr Amr 2 #18'],
          hook='الاستراتيجية التانية = designing machines.',
          weight=10),

        q('mc_strat_3', 'mcq',
          'The third strategy of ergo system :',
          ['reducing stress', 'designing machines', 'matching job demands with people abilities', "improving people's knowledge about environment"], 2,
          ['PT7 #9', 'May 2018 #5', 'Dr Amr 2 #19'],
          hook='الاستراتيجية التالتة = matching job demands with people abilities.',
          weight=10),

        q('mc_strat_4', 'mcq',
          'The forth strategy of ergo system :',
          ['reducing stress', 'designing machines', 'matching job demands with people abilities', "improving people's knowledge about environment"], 3,
          ['PT7 #10', 'May 2018 #6'],
          hook='الاستراتيجية الرابعة = improving people\'s knowledge about environment.',
          weight=6),

        q('mc_weak_abd_load', 'mcq',
          'Person with weak abdominal muscles can not create enough intra-abdominal pressure so load on discs during lifting will :',
          ['decrease', 'increase'], 1,
          ['PT7 #1', 'May 2018 #10'],
          hook='بطن ضعيفة → مفيش IAP كفاية → الضغط على الـ discs يزيد.',
          weight=8),

        q('mc_weak_abd_hernia', 'mcq',
          'If the person tries to create high intra-abdominal pressure with weak abdominal muscles , this may lead to:',
          ['hernia', 'sciatica', 'disc prolapsed'], 0,
          ['PT7 #2', 'May 2018 #9'],
          hook='حاول يرفع IAP ببطن ضعيفة → hernia (فتق).',
          weight=8),

        q('mc_weak_abd_adv', 'mcq',
          'Patient with weakness of abdominal muscles is advice to:',
          ['strengthen abdominal muscle', 'wear abdominal corset', 'both a and b'], 0,
          ['PT7 #3', 'Dr Amr 1 #16'],
          hook='تقوية العضلات هي الصح — الكورسيه بيضعّفها أكتر! (ملحوظة: في Dr Amr 1 #16 كان الاختيار b مكتوب بغلط مطبعي: Wear cervical muscles).',
          weight=8),

        q('mc_human_comp', 'mcq',
          'Human component in ergo system includes all human elements characteristics like :',
          ['anatomical', 'physiological', 'psychological', 'all of the above'], 3,
          ['PT7 #4', 'May 2018 #8'],
          hook='كل التلاتة: anatomical + physiological + psychological.',
          weight=8),

        q('mc_disk_erosion', 'mcq',
          'Prolonged pressure on spinal disks causes them to become permanently compressed leads to ........................ .',
          ['Strains and sprains', 'Facet joint pain', 'Disk erosion'], 2,
          ['Dr Amr 1 #21', 'Dr Amr 2 #15', 'PT11'], pt11=True,
          hook='ضغط مطوّل = Disk erosion (الـ PT11 أشاروا إن أسئلة Common occupational injuries of the back ص 57 جت بـ 4–5 أسئلة تقريباً!).',
          weight=16),

        q('mc_sciatica', 'mcq',
          'Swelling in certain muscles in the buttocks put pressure on sciatic nerve, causing pain down the leg this case called :',
          ['Strains and sprains', 'Facet joint pain', 'Sciatica'], 2,
          ['May 2018 #1', 'Dr Amr 2 #16', 'PT11'], pt11=True,
          hook='بتيجي من القعدة الطويلة (common occupational back injuries).',
          weight=16),

        q('mc_facet_pain', 'mcq',
          'Irritation of area where ribs meet spinal column leads to :',
          ['Strains and sprains', 'Facet joint pain', 'Disk erosion'], 1,
          ['May 2018 #2', 'PT11'], pt11=True,
          hook='ممكن تصعّب التنفس العميق (difficult to breath deeply).',
          weight=15),

        q('mc_strains', 'mcq',
          'Damage to tendons and ligaments caused by one time exertions such as lifting or carrying heavy objects leads to ........................ .',
          ['Strains and sprains', 'Facet joint pain', 'Disk erosion'], 0,
          ['Dr Amr 2 #14', 'PT11'], pt11=True,
          hook='One time exertion = Strains and sprains (الألم بيهدى في كام يوم).',
          weight=15),

        q('mc_rotator_cuff', 'mcq',
          'Pain when bend arm and rotate it outwards against resistance occur with..',
          ['CTS', "Raynaud's", 'Rotator cuff syndrome'], 2,
          ['Dr Amr 1 #23', 'Dr Amr 2 #13'],
          hook='أشهر عرض للـ rotator cuff syndrome (+ أسوأ بالليل + stiffness).',
          weight=10),

        q('mc_avoid_pinch', 'mcq',
          'When shelving ,avoid use which type of grip ?',
          ['One-handed grip', 'Two-handed grip', 'Pinch grip'], 2,
          ['PT7 #19', 'Dr Amr 1 #2'],
          hook='تجنب Pinch grip (قوته 25% فقط).',
          weight=10),

        q('mc_bound_vol', 'mcq',
          'When deal with bound volumes of serials in the library, use:',
          ['Two hands to lift books', 'One hand to lift books', 'Trunk'], 0,
          ['PT7 #16', 'Dr Amr 2 #20'],
          hook='المجلدات التقيلة تترفع بإيدين الاتنين.',
          weight=8),

        q('mc_power_grip', 'mcq',
          'To disperse load while shelving ,use :',
          ['One-handed power grip', 'Two-handed power grip', 'spine'], 1,
          ['PT7 #17', 'Dr Amr 2 #21'],
          hook='توزيع الحمل + وضع neutral للرسغ = Two-handed power grip.',
          weight=8),

        q('mc_complex_sys', 'mcq',
          'One human interact with different machines or several humans use one machine called :',
          ['Simple ergo system', 'Complex ergo system'], 1,
          ['PT7 #5'],
          hook='أكتر من ماكينة أو أكتر من إنسان = Complex.',
          weight=4),

        q('mc_simple_sys', 'mcq',
          'one human and one machine in the work environment called :',
          ['Simple ergo system', 'Complex ergo system'], 0,
          ['PT7 #6'],
          hook='1 إنسان + 1 ماكينة = Simple.',
          weight=4),

        q('mc_lib_tasks', 'mcq',
          'People working in libraries perform numerous manual handling tasks as :',
          ['shelving books', 'maneuvering book carts', 'both a and b'], 2,
          ['PT7 #11'],
          hook='رص الكتب + تحريك العربيات.',
          weight=2),

        q('mc_lib_rsi', 'mcq',
          'Libraries tasks put stress on people working in libraries so increase risk of repetitive stress injuries in :',
          ['back and shoulders', 'arms, hands and wrists', 'both a and b'], 2,
          ['PT7 #12'],
          hook='الضهر والكتف + الدراعات والإيد والرسغ.',
          weight=2),

        q('mc_shelv_risk', 'mcq',
          'Risk Factors for Shelving Tasks:',
          ['Weight of books', 'carts', 'both a and b'], 0,
          ['PT7 #13'],
          hook='Shelving risk factors = Weight of books + reaching/bending + high repetition (الـ carts قسم تاني!).',
          weight=3),

        q('mc_reach_oh', 'mcq',
          'Reaching overhead puts stress on :',
          ['shoulders', 'lower back', 'lower limb joints'], 0,
          ['PT7 #14'],
          hook='Reaching overhead → shoulders (والحل foot stool).',
          weight=2),

        q('mc_bend_waist', 'mcq',
          'Bending at the waist puts stress on your back:',
          ['shoulders', 'back', 'lower limb joints'], 1,
          ['PT7 #15'],
          hook='Bending at waist → back (والحل squat بضهر مفرود).',
          weight=2),

        q('mc_floor_top', 'mcq',
          'Recommended Maximum Weights for Shelving Tasks:( Lifting from floor to top shelf) :',
          ['17.5 pounds', '17 pounds', '11 pounds'], 2,
          ['PT7 #21'],
          hook='من الأرض للرف العالي (أصعب مسافة) = أقل وزن: 11 pounds.',
          weight=4),

        q('mc_squat_arm', 'mcq',
          'Recommended Maximum Weights for Shelving Tasks:( Stand from squat with arm load of books) :',
          ['17.5 pounds', '17 pounds', '11 pounds'], 1,
          ['PT7 #22'],
          hook='من القرفصاء بالكتب = 17 pounds.',
          weight=4),

        q('mc_cart_risk1', 'mcq',
          'Risk Factors for Book Carts:',
          ['Awkward postures', 'Strain on back muscles', 'both a and b'], 2,
          ['PT7 #23'],
          hook='الاتنين من أخطار الـ book carts.',
          weight=2),

        q('mc_cart_risk2', 'mcq',
          'Risk Factors for Book Carts:',
          ['Collisions', 'Strain on abdominal muscles', 'both a and b'], 0,
          ['PT7 #24'],
          hook='Collisions (الاصطدامات)، مش strain على البطن!',
          weight=3),

        q('mc_cart_check', 'mcq',
          'Prior to using book cart, check for the following :',
          ['Worn out wheels', 'Instability', 'both a and b'], 0,
          ['PT7 #25'],
          hook='lec4-notes p2 يذكر Stability مش Instability!',
          correction='تصحيح رسمي (Therapistata + Ultradata): في نسخة PDF القديمة كان متظلل both a and b — واتحط X أحمر عليها! الصح Worn out wheels فقط.',
          weight=10),

        q('mc_lift_knees', 'mcq',
          'During Lifting and Carrying:',
          ['Bend at knees', 'keep back flexed', 'both a and b'], 0,
          ['PT7 #26', 'PT12 Quiz 1 #10'], pt12=True,
          hook='Bend at knees + keep back straight + load close to body.',
          weight=6),

        q('mc_lift_pull', 'mcq',
          'During Lifting and Carrying:',
          ['Push load', 'Pull load', 'both a and b'], 1,
          ['PT7 #27'],
          hook='lec4-notes p3 تحت Lifting and Carrying نصاً: "Pull the load close to you and lift with your legs".',
          correction='تصحيح رسمي (Therapistata + Ultradata): الـ Push rather than pull بتاعة الـ Book Carts مش الـ Lifting! الصح Pull load فقط.',
          weight=10),

        q('mc_heavy_waist', 'mcq',
          'Place heavy loads at level of:',
          ['shoulders', 'waist', 'trunk'], 1,
          ['PT7 #28'],
          hook='دايماً الأوزان التقيلة في مستوى الوسط (waist level).',
          weight=3),

        q('mc_work_org1', 'mcq',
          'Work Organization Including:',
          ['Stretch breaks', 'Vary tasks', 'both a and b'], 2,
          ['PT7 #29'],
          hook='Stretch breaks + Vary tasks + Switch hands and arms.',
          weight=2),

        q('mc_work_org2', 'mcq',
          'Work Organization Including:',
          ['Switch hands and arms', 'Uncomfortable place', 'both a and b'], 0,
          ['PT7 #30'],
          hook='بدّل بين الإيدين والدراعات لتقليل الإجهاد.',
          weight=2),

        # =====================================================================
        # TRUE / FALSE BANK (ALL UNIQUE T/F FROM PT8 + PT7 + PT9 + 2018 + Amr + PT12)
        # =====================================================================
        q('tf_ergo_theo', 'tf',
          'Ergonomics is theoretical science of equipment design aiming to maximize productivity by reducing operator fatigue .',
          TF_OPTS, 1,
          ['PT8 #1', 'Dr Amr 2 #1', 'PT12 Quiz 1 #1'], pt12=True,
          hook='Applied science مش theoretical.',
          weight=8),

        q('tf_ctds_mech', 'tf',
          '(CTDs) Are arising from repeated mechanical stress to hands, wrist, elbows, shoulders, neck, back',
          TF_OPTS, 0,
          ['PT8 #2', 'PT11 (MCQ)', 'Dr Amr 1 #5', 'Dr Amr 2 #8', 'PT12 Quiz 1 #2'], pt11=True, pt12=True,
          hook='تحوّلت في PT11 لـ MCQ: احفظ التعريف نفسه!',
          weight=14),

        q('tf_msds_hard', 'tf',
          '(MSDs) Affect hard tissue of body in areas like neck, back, shoulder, elbow, hand , wrist, and fingers',
          TF_OPTS, 1,
          ['PT8 #3', 'Dr Amr 2 #12', 'PT12 Quiz 1 #3'], pt12=True,
          hook='Soft tissue (nerves, tendons, cartilage, ligaments, muscles) مش hard tissue.',
          weight=8),

        q('tf_42pct', 'tf',
          'Approximate 42% of workplace injuries are back injuries',
          TF_OPTS, 1,
          ['PT8 #4', 'May 2018 #1', 'Dr Amr 1 #17', 'PT12 Quiz 1 #4'], pt12=True,
          hook='24% مش 42%.',
          weight=10),

        q('tf_uk_36b', 'tf',
          'Back injuries cost UK Business $36 Billion per year.',
          TF_OPTS, 1,
          ['PT8 #5', 'May 2018 #2', 'Dr Amr 2 #23', 'PT12 Quiz 1 #5'], pt12=True,
          hook='US Business مش UK Business.',
          correction='تصحيح مهم: ورق May 2018 كتب (T) بالغلط! الصح False (US مش UK) — مؤكد في lec2-notes p1 و PT8 #5 و Dr Amr 2 #23 و PT12 Quiz 1.',
          weight=12),

        q('tf_mil_third', 'tf',
          'MSDs represent over third of military disabilities',
          TF_OPTS, 1,
          ['PT8 #6', 'Dr Amr 2 #25', 'PT12 Quiz 1 #6'], pt12=True,
          hook='Military disabilities = HALF (1/2) مش one third!',
          weight=8),

        q('tf_marine_third', 'tf',
          'MSDs represent over one third of civilian injuries and illnesses within Marine',
          TF_OPTS, 0,
          ['PT8 #7', 'Dr Amr 1 #13', 'PT12 Quiz 1 #7'], pt12=True,
          hook='Civilian injuries within Marine Corps = one third (مُعلّم True في كل النماذج رغم إن السلايد بتقول one third من غير over).',
          weight=8),

        q('tf_refresher', 'tf',
          'Refresher training should be provided annually and also when personnel are assigned to new job with different risks',
          TF_OPTS, 0,
          ['PT8 #8', 'PT11 (MCQ)', 'Dr Amr 1 #22', 'PT12 Quiz 1 #8'], pt11=True, pt12=True,
          hook='جت في PT11 كـ MCQ بإجابة both of them (new job with different risks + new risks).',
          weight=12),

        q('tf_two_feet', 'tf',
          'Prop two feet up on stool to reduce stress in lower back .',
          TF_OPTS, 1,
          ['PT8 #9', 'May 2018 #3', 'Dr Amr 1 #3', 'PT12 Quiz 1 #9'], pt12=True,
          hook='رجل واحدة (One foot) على stool مش الاتنين!',
          weight=10),

        q('tf_sup_not_nec', 'tf',
          'Supervisors not necessary receive sufficient training on ergo issues to effectively carry out their responsibilities',
          TF_OPTS, 1,
          ['PT8 #10', 'Dr Amr 2 #2', 'PT12 Quiz 1 #10'], pt12=True,
          hook='لازم ياخدوا training كفاية (وجت في PT11 كـ MCQ).',
          weight=8),

        q('tf_cubital_soft', 'tf',
          'Cubital Tunnel Syndrome is pressure on ulnar nerve when elbows exposed to soft surfaces.',
          TF_OPTS, 1,
          ['PT8 #11', 'Dr Amr 1 #11', 'Dr Amr 2 #3'],
          hook='Hard surfaces مش soft surfaces.',
          weight=7),

        q('tf_deq_simple', 'tf',
          "DeQuervain's Disease is combination of tendinitis and tenosynovitis .",
          TF_OPTS, 0,
          ['PT8 #12', 'Dr Amr 2 #4'],
          hook='مؤكد: tendinitis + tenosynovitis (واتكررت في PT11!).',
          weight=8),

        q('tf_jack_dec', 'tf',
          'Intensity of pain & frequency of attacks decrease in time during working with jack hammers .',
          TF_OPTS, 1,
          ['PT8 #13', 'Dr Amr 2 #5'],
          hook='INCREASE in time مش decrease (Raynaud\'s Syndrome).',
          weight=6),

        q('tf_tos_neuro_only', 'tf',
          'Thoracic Outlet Syndrome caused by frequent reaching above shoulder level leads to neurogenic signs only.',
          TF_OPTS, 1,
          ['PT8 #14', 'Dr Amr 1 #1'],
          hook='مش neurogenic فقط! ده neurovascular (weakened pulse + numbness).',
          weight=6),

        q('tf_weak_pulse_cts', 'tf',
          'Weakened radial pulse occur with carpel tunnel syndrome.',
          TF_OPTS, 1,
          ['PT8 #15', 'PT11 (MCQ)', 'May 2018 #4', 'Dr Amr 1 #6', 'Dr Amr 2 #6'], pt11=True,
          hook='Thoracic Outlet Syndrome مش Carpal Tunnel Syndrome! (أكتر جملة T/F اتكررت — 5 امتحانات!).',
          weight=15),

        q('tf_frozen_stiff', 'tf',
          'Frozen shoulder and Rotator cuff syndrome leads to Stiffness in the shoulder joint.',
          TF_OPTS, 0,
          ['PT8 #16', 'Dr Amr 1 #4', 'Dr Amr 2 #7'],
          hook='الاتنين بيعملوا stiffness في مفصل الكتف.',
          weight=6),

        q('tf_deq_twist', 'tf',
          "De Quervain's Disease is combination of Tendonitis and Tenosynovitis caused by twisting and forceful gripping. .",
          TF_OPTS, 0,
          ['PT8 #17', 'Dr Amr 1 #8'],
          hook='أشهر سبب للـ De Quervain\'s: twisting and forceful gripping.',
          weight=6),

        q('tf_obj_close', 'tf',
          'The object must close to the body as much as possible.',
          TF_OPTS, 0,
          ['PT8 #18', 'May 2018 #5', 'Dr Amr 1 #7'],
          hook='قاعدة ذهبية لتقليل الـ bending moment.',
          weight=7),

        q('tf_close_inc_bm', 'tf',
          'If the object is close to spine ,this will increase bending moment and load on back muscles .',
          TF_OPTS, 1,
          ['PT8 #19', 'Dr Amr 1 #10'],
          hook='DECREASE مش increase (لو بعيد/away يزيد).',
          weight=6),

        q('tf_ext_gt_flex', 'tf',
          'Spine is more flexible in extension than flexion.',
          TF_OPTS, 1,
          ['PT8 #20', 'May 2018 #6', 'Dr Amr 1 #15'],
          hook='أكتر مرونة في الـ FLEXION مش الـ extension.',
          weight=7),

        q('tf_bm_created', 'tf',
          'Bending moment created by weight of object and weight of the upper body',
          TF_OPTS, 0,
          ['PT8 #21'],
          hook='lec5-notes p1: weight of object + weight of upper body.',
          weight=3),

        q('tf_flex_60_lig', 'tf',
          'When spine flexed to 60 degrees This will increase demand on back ligaments .',
          TF_OPTS, 1,
          ['PT8 #22'],
          hook='عند 60° الحمل على back MUSCLES (لما يزيد عن 60° بيتحول للـ ligaments).',
          correction='تصحيح رسمي (INDeed + Ultradata): الصح False لأن عند 60° الإجابة back muscles مش back ligaments.',
          weight=9),

        q('tf_lig_longer', 'tf',
          'Because ligaments have longer lever arm than muscles, so the load on ligaments extremely high.',
          TF_OPTS, 1,
          ['PT8 #23'],
          hook='الـ ligaments ليها SHORTER lever arm مش longer (فالحمل عليها عالي جداً).',
          weight=4),

        q('tf_firm_steady', 'tf',
          'The subject lift heavy load in firm steady manner that leads to lumbar disc prolapsed',
          TF_OPTS, 1,
          ['PT8 #24'],
          hook='Sudden or jerky manner مش firm steady manner!',
          correction='تصحيح رسمي (INDeed PDF 3 + lec5-notes p1): في Bank PDF كان متظلل أخضر بالغلط! الصح False (sudden or jerky).',
          weight=9),

        q('tf_hernia', 'tf',
          'If person tries to create high intra-abdominal pressure with weak abdominal muscles, this lead to hernia.',
          TF_OPTS, 0,
          ['PT8 #25', 'PT9 #25'],
          hook='مؤكد من PT8 و PT9 (Q25).',
          weight=6),

        q('tf_corset', 'tf',
          'Patient with weak abdominal muscles advice to wear abdominal corset',
          TF_OPTS, 1,
          ['PT8 #26', 'PT9 #26'],
          hook='ينصح بتقوية العضلات (strengthen)، مش الكورسيه لأن الكورسيه بيضعّفها أكتر.',
          weight=6),

        q('tf_feet_closed', 'tf',
          'Feet closed together, this gives limited base of support and more stability',
          TF_OPTS, 1,
          ['PT8 #27', 'PT9 #27'],
          hook='LESS stability مش more stability.',
          weight=6),

        q('tf_correct_hand', 'tf',
          'The correct handing handling will achieve the task with minimum stresses.',
          TF_OPTS, 0,
          ['PT8 #28', 'PT9 #28'],
          hook='مؤكد من PT8 و PT9 (Q28).',
          weight=5),

        q('tf_sel_tool', 'tf',
          'Selection the model of tool should be suitable to the task .',
          TF_OPTS, 0,
          ['PT8 #29', 'PT7 #30+', 'May 2018 #7'],
          hook='مؤكد في 2018 و PT8 (وفي PT7 كان ضمن الجزء المفقود ق1-24 إن وجد).',
          weight=5),

        q('tf_grip_dim', 'tf',
          'The shape of hand gripes must have diameter of approximately 13 cm and a length 10 cm .',
          TF_OPTS, 1,
          ['PT8 #30'],
          hook='الأرقام معكوسة! القطر الصحيح حوالي 3–4 سم والطول 10–13 سم.',
          weight=3),

        q('tf_convex', 'tf',
          'The hand must be somewhat convex to increase contact surface with hand.',
          TF_OPTS, 0,
          ['PT8 #31', 'PT7 #31'],
          hook='ملحوظة: المقصود "The handle" (خطأ مطبعي في الامتحانين) — ومحلولة True في PT7 و PT8.',
          weight=5),

        q('tf_bend_wrist', 'tf',
          'Bending the wrist should be allowed by correct locating handgrips on a tool .',
          TF_OPTS, 1,
          ['PT8 #32', 'PT7 #32'],
          hook='المفروض AVOIDED مش allowed (الحفاظ على neutral wrist).',
          weight=4),

        q('tf_tools_heavy', 'tf',
          'Hand held tools must be heavy .',
          TF_OPTS, 1,
          ['PT8 #33', 'PT7 #33'],
          hook='لازم تكون light weight مش heavy.',
          weight=4),

        q('tf_2kg', 'tf',
          'if the tool used with one hand , its weight should not exceed 2 kg.',
          TF_OPTS, 0,
          ['PT8 #34', 'PT7 #34'],
          hook='الحد الأقصى لليد الواحدة = 2 kg.',
          weight=5),

        q('tf_motorized', 'tf',
          'Motorized hand held tools can not reduce body stresses.',
          TF_OPTS, 1,
          ['PT8 #35', 'PT7 #35'],
          hook='CAN reduce مش can not.',
          weight=4),

        q('tf_elbow_below', 'tf',
          'The hands and elbow should be below shoulder level during carrying out the task .',
          TF_OPTS, 0,
          ['PT8 #36', 'PT7 #36'],
          hook='أقل من مستوى الكتف لتجنب إجهاد الكتف والـ TOS.',
          weight=5),

        q('tf_breaks_not', 'tf',
          'When subject needs to work above shoulder level , regular breaks must not be taken .',
          TF_OPTS, 1,
          ['PT8 #37', 'PT7 #37'],
          hook='MUST be taken (لازم راحات منتظمة).',
          weight=4),

        q('tf_stand_manip', 'tf',
          'Standing is better for any subject to perform manipulative task.',
          TF_OPTS, 1,
          ['PT8 #38', 'PT7 #38', 'May 2018 #8'],
          hook='Sitting أحسن للمهام الدقيقة (manipulative tasks).',
          weight=6),

        q('tf_sit_circ', 'tf',
          'Sitting is better than standing in circulation.',
          TF_OPTS, 0,
          ['PT8 #39', 'PT7 #39'],
          hook='محلولة True في PT7 و PT8 (احفظها زي ما الدفعة والدكتور اعتمدوها).',
          weight=5),

        q('tf_wp_design', 'tf',
          'Work place design includes the machine, tools and environment.',
          TF_OPTS, 0,
          ['PT8 #40', 'PT7 #40'],
          hook='التلاتة مع بعض: machine + tools + environment.',
          weight=4),

        q('tf_90_kyph', 'tf',
          'if subject sits on chair with 90 degrees backrest inclination, leads to decrease the thoracic kyphosis .',
          TF_OPTS, 1,
          ['PT8 #41', 'PT7 #41'],
          hook='بيعمل INCREASE في thoracic kyphosis مش decrease!',
          correction='تصحيح رسمي (INDeed PDF 3 + PT7 PDF 2 + Ultradata): في Bank PDF كان متظلل أخضر بالغلط! الصح False (Increase in thoracic kyphosis).',
          weight=10),

        q('tf_90_flat', 'tf',
          'if subject sits on chair with 90 degrees backrest inclination, cause flattening of lumbar curve .',
          TF_OPTS, 0,
          ['PT8 #42', 'PT7 #42'],
          hook='قعاد بزاوية 90° بيعمل flattening للـ lumbar lordosis ويزوّد الـ thoracic kyphosis.',
          weight=5),

        q('tf_14_200', 'tf',
          'The load on disc increases to 14% -200% , if subject sits on chair with 90 degrees backrest inclination .',
          TF_OPTS, 1,
          ['PT8 #43', 'PT7 #43', 'May 2018 #10'],
          hook='الرقم الصحيح 140%–200% مش 14%–200%! (نقص صفر!).',
          weight=7),

        q('tf_social_noise', 'tf',
          'The social aspects includes noise, vibration, light and chemical substance .',
          TF_OPTS, 1,
          ['PT8 #44', 'PT7 #44'],
          hook='دول PHYSICAL aspects مش social!',
          weight=4),

        q('tf_phys_family', 'tf',
          'The physical aspects includes family and surrounding people as colleges .',
          TF_OPTS, 1,
          ['PT8 #45', 'PT7 #45'],
          hook='دول SOCIAL aspects مش physical! (colleges = colleagues خطأ مطبعي في المصدر).',
          weight=4),

        q('tf_ws_3d', 'tf',
          'Work space is three dimension space in which the work is carried out',
          TF_OPTS, 0,
          ['PT8 #46', 'PT7 #46'],
          hook='3D space.',
          weight=4),

        q('tf_ws_anthro', 'tf',
          'Work space required study of dimension of machine and human (anthropometry).',
          TF_OPTS, 0,
          ['PT8 #47', 'PT7 #47', 'May 2018 #9'],
          hook='Anthropometry = دراسة أبعاد جسم الإنسان.',
          weight=6),

        q('tf_simple_two', 'tf',
          'Simple ergosystem means one human and two machine .',
          TF_OPTS, 1,
          ['PT8 #48', 'PT7 #48'],
          hook='One human and ONE machine فقط.',
          weight=4),

        q('tf_complex_sev', 'tf',
          'Complex ergosystem means several humans use one machine .',
          TF_OPTS, 0,
          ['PT8 #49', 'PT7 #49', 'PT9 #49'],
          hook='مؤكد من PT7 و PT8 و PT9 (Q49 — كان فيه typo: orgosystem).',
          weight=6),

        q('tf_ergo_meaning', 'tf',
          '"Ergo" means Work and "nomics" means Study of .',
          TF_OPTS, 0,
          ['PT8 #50', 'PT7 #50', 'PT9 #50'],
          hook='أشهر سؤال ختامي في امتحانات د. أنيس!',
          weight=6),

        # PT7 2022 BACKPACK T/F (Q25–Q30)
        q('tf_bp_10_15', 'tf',
          'It is recommended that backpacks weigh no more than 10-15 percent of body weight.',
          TF_OPTS, 0,
          ['PT7 #25'],
          hook='10–15% من وزن الجسم (وبحد أقصى 25 lb).',
          weight=3),

        q('tf_bp_gt_25', 'tf',
          'It is recommended that backpacks weigh more than 25 pounds .',
          TF_OPTS, 1,
          ['PT7 #26'],
          hook='NEVER MORE than 25 pounds.',
          weight=3),

        q('tf_bp_nonpad', 'tf',
          'Back pack with non-padded straps dig into shoulders causing lower back and shoulder pain.',
          TF_OPTS, 1,
          ['PT7 #27', 'PT10 Poll'],
          hook='UPPER back and shoulder pain (lec1-slides p44) مش lower back!',
          weight=5),

        q('tf_bp_tingle', 'tf',
          'Arms and hands will tingle and become weak due to nerve compression during dealing with back pack with non-padded straps.',
          TF_OPTS, 0,
          ['PT7 #28'],
          hook='بسبب ضغط الأعصاب وضعف الدورة الدموية.',
          weight=3),

        q('tf_bp_circ', 'tf',
          'During dealing with back pack with non-padded straps, a compromised circulatory system may not occur.',
          TF_OPTS, 1,
          ['PT7 #29'],
          hook='MAY occur مش may not.',
          weight=3),

        q('tf_bp_onestrap', 'tf',
          'During dealing with back pack having only one strap can cause kyphosis alignment problems in the spine.',
          TF_OPTS, 1,
          ['PT7 #30'],
          hook='SCOLIOSIS deformity مش kyphosis! (lec1-slides p45).',
          weight=4),

        # EXTRA VERIFIED QUESTIONS (PT10 Poll / Yara Helal Dec 21)
        q('mc_bp_proximal', 'mcq',
          'If you have to wear a backpack you should put the weight',
          ['Proximal to shoulders', 'Distal from the shoulders'], 0,
          ['PT10 Poll'],
          hook='الوزن التقيل يكون قريب من الضهر/فوق قريب من الكتف (Proximal) لتقليل الـ lever arm والـ posterior COG shift (lec1-slides p36: close to child\'s back).',
          weight=5),

        q('tf_spondylo_5', 'tf',
          'Spondylolisthesis has 5 grades of severity.',
          TF_OPTS, 0,
          ['Extra Q (Meyerding)'],
          hook='تصنيف Meyerding الرسمي 5 درجات: I (0–25%) · II (26–50%) · III (51–75%) · IV (76–100%) · V (>100% spondyloptosis). ملحوظة: خارج الداتا والتفريغات بس جت ضمن سؤال.',
          weight=3),

        q('mc_comp_eye_dist', 'mcq',
          'Recommended distance between eye and computer screen is :',
          ['18–28 inches (45–70 cm)', '5–10 inches (12–25 cm)', '50–60 inches (125–150 cm)'], 0,
          ['Lec 7 p73 (Computers)'],
          hook='من الرسمة في ص 73 من داتا 7 A-ERGONOMICS COMPUTERS LONG (وكمان ≈ one arm\'s length) — رقم متداري في الداتا!',
          weight=24),

        # HIGH-YIELD LEC 7 (7 A-ERGONOMICS COMPUTERS LONG.pdf — 88 pages, Dr. Anees recommendation!)
        q('mc_comp_sight_20', 'mcq',
          'Eyesight naturally falls about …… degrees down from horizontal to the middle of the screen :',
          ['20 degrees', '10 degrees', '45 degrees'], 0,
          ['Lec 7 p75 (Computers)'],
          hook='خط النظر بينزل حوالي 20° تحت الأفقي لمنتصف الشاشة (top of screen at/slightly below eye level).',
          weight=20),

        q('mc_comp_micro_dur', 'mcq',
          'Many short breaks called "Micro-Breaks" last from :',
          ['2 to 95 seconds', '5 to 10 minutes', '15 to 20 minutes'], 0,
          ['Lec 7 p36 (Computers)'],
          hook='مكتوبة بالحرف في ص 36: "last from 2 to 95 seconds and should be taken throughout the day".',
          weight=20),

        q('mc_comp_active_micro', 'mcq',
          'An example of "active micro break" is taking …… to rest eyes and upper body :',
          ['5–15 seconds every 5 minutes', '5 minutes every hour', '10 seconds every hour'], 0,
          ['Lec 7 p38 (Computers)'],
          hook='Active micro break = 5–15 ثانية كل 5 دقايق لراحة العين والجزء العلوي.',
          weight=18),

        q('mc_comp_elbow_ang', 'mcq',
          'In the "preferred" sitting posture for computer work, elbows should be bent between :',
          ['90 and 100 degrees', '45 and 60 degrees', '120 and 140 degrees'], 0,
          ['Lec 7 p32 (Computers)'],
          hook='Elbows: 90–100° · Hips: 90° · Knees: 90° · Wrists: straight!',
          weight=19),

        q('mc_comp_knee_fist', 'mcq',
          'In preferred sitting posture, knees are bent 90 degrees with enough space between back of knees and chair to place your :',
          ['fist', 'forearm', 'foot'], 0,
          ['Lec 7 p35 (Computers)'],
          hook='مسافة قبضة الإيد (fist) بين خلف الركبة وحافة الكرسي.',
          weight=16),

        q('mc_comp_chair_imp', 'mcq',
          'The most important (and one of the most expensive) part of office workstation is the :',
          ['chair', 'mouse pad', 'document holder'], 0,
          ['Lec 7 p40 (Computers)'],
          hook='الكرسي أهم جزء في مكتب الكمبيوتر — ويكون ergonomic فقط لو تقدر تظبطه وانت قاعد عليه.',
          weight=15),

        q('mc_comp_head_wt', 'mcq',
          'When the head is bent forward, the weight of the head is approximately …… of the body\'s weight :',
          ['9%', '20%', '2%'], 0,
          ['Lec 7 p85 (Computers)'],
          hook='وزن الرأس ≈ 9% من وزن الجسم، ونقطة الدوران = الفقرة العنقية الأولى C1.',
          weight=18),

        q('mc_comp_head_rot', 'mcq',
          'During forward-head posture, the rotation point of the head is the :',
          ['first cervical vertebra (C1)', 'seventh cervical vertebra (C7)', 'fourth thoracic vertebra (T4)'], 0,
          ['Lec 7 p85 (Computers)'],
          hook='نقطة دوران الرأس = C1.',
          weight=16),

        q('mc_comp_supra', 'mcq',
          'Forward-head posture leads to rounded shoulders, which predisposes to impingement of which tendon?',
          ['supraspinatus tendon', 'biceps tendon', 'Achilles tendon'], 0,
          ['Lec 7 p87 (Computers)'],
          hook='Supraspinatus impingement (rotator cuff impingement) عند مدّ اليد للأشياء.',
          weight=18),

        q('mc_comp_mouse_pos', 'mcq',
          'To maintain approximately 90-degree elbow angle, the mouse should be positioned :',
          ['Right beside keyboard at the same height', 'Far away from the body', 'Above keyboard level'], 0,
          ['Lec 7 p53,59,66 (Computers)'],
          hook='الماوس جنب الكيبورد مباشرة وعلى نفس الارتفاع عشان الكوع يفضل ≈ 90°.',
          weight=16),

        q('mc_comp_glare', 'mcq',
          'Angling the monitor up too high can increase :',
          ['glare', 'lumbar lordosis', 'elbow flexion'], 0,
          ['Lec 7 p72,83 (Computers)'],
          hook='الميل لفوق زيادة بيزوّد الانعكاس (glare) — ونفس المشكلة بتحصل في اللابتوب.',
          weight=16),

        q('mc_comp_top_eye', 'mcq',
          'The top of the computer monitor and document holder should be placed :',
          ['At or just slightly below eye level', 'Far above eye level', 'At waist level'], 0,
          ['Lec 7 p70,75,77 (Computers)'],
          hook='أعلى الشاشة وحامل الورق عند مستوى العين أو تحته بشوية بسيطة.',
          weight=16),

        q('mc_comp_ctd_list', 'mcq',
          'In computer ergonomics lecture, the most common CTDs include Carpal Tunnel Syndrome, Low Back Pain, and :',
          ['Cervical Pain', 'Knee osteoarthritis', 'Ankle sprain'], 0,
          ['Lec 7 p16 (Computers)'],
          hook='في محاضرة الكمبيوتر ص 16 ضاف Cervical Pain للـ CTS والـ LBP.',
          weight=14),

        q('tf_comp_many_short', 'tf',
          'Many short breaks are better for the body than fewer, long breaks.',
          TF_OPTS, 0,
          ['Lec 7 p36 (Computers)'],
          hook='مؤكد في ص 36 (Micro-Breaks: 2–95 seconds).',
          weight=12),

        q('tf_comp_arching', 'tf',
          'Arching-wrist position is the correct angle when typing on a keyboard.',
          TF_OPTS, 1,
          ['Lec 7 p57,64–65 (Computers)'],
          hook='الصح neutral/straight line و"floating" wrists فوق الكيبورد!',
          weight=14),

        q('tf_comp_seat_high', 'tf',
          'When seat is too high, the front edge of the seat cuts into the back of lower leg.',
          TF_OPTS, 0,
          ['Lec 7 p45 (Computers)'],
          hook='الـ seat pan لازم يكون rounded front edge وعلى ارتفاع مظبوط.',
          weight=12),

        q('tf_comp_armrest_high', 'tf',
          'If arm rests too high, they lift the individual out of the chair, or cause pressure at shoulder joints.',
          TF_OPTS, 0,
          ['Lec 7 p49 (Computers)'],
          hook='مؤكد في ص 49 حرفياً.',
          weight=12),

        q('tf_comp_whole_arm', 'tf',
          'When using a mouse, you should use your whole arm to move the mouse with forearm supported.',
          TF_OPTS, 0,
          ['Lec 7 p62 (Computers)'],
          hook='مؤكد في ص 62 + straight wrist + mouse pad.',
          weight=12),

        q('tf_comp_ergo_chair', 'tf',
          'A chair is only "ergonomic" if you can adjust it to fit you while sitting in it.',
          TF_OPTS, 0,
          ['Lec 7 p42 (Computers)'],
          hook='الكرسي الـ ergonomic لازم يتعدّل بسهولة وانت قاعد عليه.',
          weight=12),

        q('mc_herniated_disc', 'mcq',
          'When the inner portion of the spinal disc protrudes, putting pressure on the nerve roots leading from the spine, this leads to :',
          ['Herniated (Bulging) discs', 'Strains and sprains', 'Facet joint pain'], 0,
          ['PT11', 'Lec 3 p6'], pt11=True, is_new_pt11=True,
          hook='النوع الـ 5 من Common Occupational Injuries of the Back (ألم وتنميل في الرجلين من ضغط الـ nucleus pulposus على الـ nerve roots).',
          weight=15),

        q('mc_pt11_goals_ctd', 'mcq',
          'Goals of ergonomics in workplace include :',
          ['Reduce the risk of CTD', 'Increase productivity', 'Both a and b'], 2,
          ['PT11'], pt11=True, is_new_pt11=True,
          hook='نص تعليق Khaled Waleed (PT11): reduce the risk of CTD and increase productivity (من الأهداف الـ 5 في lec2-notes p1).',
          weight=16),

        q('mc_bp_waist_strap', 'mcq',
          'When choosing a backpack, which feature helps distribute load across the spine and pelvis?',
          ['Waist/hip strap', 'Single shoulder strap', 'Non-padded straps'], 0,
          ['Yara · Backpack Q&A'],
          hook='من تجميعة الـ Backpack (mid 17089 / lec1-slides): Waist strap يوزع الحمل على الـ spine والـ pelvis.',
          weight=6),
    ]

    # Fix clean label on tf_sel_tool source list
    for it in items:
        it['sources'] = [s.replace('PT7 #30+', 'May 2018 #7') if s == 'PT7 #30+' else s for s in it['sources']]
        if it['uid'] == 'tf_sel_tool':
            it['sources'] = ['PT8 #29', 'May 2018 #7']
            it['freq'] = 2

    # Score & rank strictly from highest exam probability -> lowest
    def score_item(x):
        s = 0
        if x['pt11']:
            s += 100
        if x['freq'] >= 2:
            s += x['freq'] * 22
        if x['pt12']:
            s += 12
        if x['correction']:
            s += 18
        if x['kind'] == 'mcq':
            s += 8  # PT11 proved professor shifted toward MCQ format
        s += x['weight']
        return s

    for it in items:
        it['is_comp'] = any('Lec 7' in s for s in it['sources'])
        it['score'] = score_item(it)
        if it['pt11'] and (it['freq'] >= 2 or it['weight'] >= 20):
            it['tier_key'] = 'must'
            it['badge_kind'] = 'hot'
            it['prob_label'] = f"🔥 مضمون · PT11 + {it['freq']}x" if it['freq'] >= 2 else "🔥 مضمون · PT11"
        elif it['is_new_pt11']:
            it['tier_key'] = 'pt11new'
            it['badge_kind'] = 'new'
            it['prob_label'] = "🆕 جديد PT11"
        elif it['is_comp']:
            it['score'] += 80  # Boost Dr. Anees's explicit PT12 recommendation right behind top repeats!
            it['tier_key'] = 'comp'
            it['badge_kind'] = 'new'
            it['prob_label'] = "💻 متوقع · Lec 7"
        elif it['freq'] >= 2:
            it['tier_key'] = 'repeat'
            it['badge_kind'] = 'amber'
            it['prob_label'] = f"🎯 متكرر {it['freq']}x"
        else:
            it['tier_key'] = 'bank'
            it['badge_kind'] = 'muted'
            src0 = it['sources'][0]
            lbl = 'PT8' if 'PT8' in src0 else ('PT7' if 'PT7' in src0 else ('PT10' if 'PT10' in src0 else 'إضافي'))
            it['prob_label'] = f"📌 {lbl}"

    items.sort(key=lambda x: (-x['score'], x['kind'] != 'mcq', x['uid']))

    # Strict duplicate guard (same stem + same options) + continuous sequential numbering 1..N
    seen = set()
    for idx, it in enumerate(items, 1):
        norm_s = re.sub(r'[^a-z0-9]+', ' ', it['text'].lower()).strip()
        norm_o = '|'.join(sorted(re.sub(r'[^a-z0-9]+', ' ', o.lower()).strip() for o in it['options']))
        sig = (it['kind'], norm_s, norm_o)
        assert sig not in seen, f"Duplicate Q+options detected: {it['uid']} -> {it['text']}"
        seen.add(sig)
        assert 0 <= it['correctIndex'] < len(it['options']), f"Bad correctIndex: {it['uid']}"
        it['num'] = idx

    return items


FLASHCARDS = [
    ('f1', 'أرقام مهمة', 'نسبة إصابات الضهر من إصابات الشغل؟', ['24%'], 'الفخ: 42% غلط!'),
    ('f2', 'أرقام مهمة', 'تكلفة إصابات الضهر سنوياً؟', ['$36 Billion / year (US Business)'], 'الفخ: UK غلط!'),
    ('f3', 'أرقام مهمة', 'نسبة الـ MSDs في الإعاقات العسكرية (Military) vs المدنيين (Marine Corps)؟', ['Military = Half (1/2)', 'Civilian Marine = One third (1/3)'], 'اتنين بييجوا عكس بعض!'),
    ('f4', 'أرقام مهمة', 'قوة الـ Pinch grip مقارنة بكامل اليد؟', ['25%'], 'عشان كده نتجنبها في shelving'),
    ('f5', 'أرقام مهمة', 'أقصى أوزان الـ Shelving Tasks (lb)؟', ['Waist → Top shelf: 17.5 lb', 'Stand from squat: 17 lb', 'Floor → Top shelf: 11 lb'], 'أطول مسافة = أقل وزن'),
    ('f6', 'أرقام مهمة', 'أقصى وزن لشنطة الضهر (Backpack)؟', ['10–15% of body weight (Jacobs: 10–20%)', 'Never > 25 pounds'], 'شيال واحد = scoliosis'),
    ('f7', 'أرقام مهمة', 'أقصى وزن لأداة تُمسك بيد واحدة؟', ['2 kg'], 'موجودة في PT7 & PT8 #34'),
    ('f8', 'أرقام مهمة', 'مقاسات الـ Handgrip الصحيحة؟', ['Diameter ~3–4 cm · Length 10–13 cm'], 'PT8 #30 عكسهم (13/10)!'),
    ('f9', 'أرقام مهمة', 'تأثير الـ Spine Flexion عند 60° وأكتر من 60°؟', ['≤ 60°: Back muscles', '> 60°: Back ligaments'], '> 60° + jerky lift = disc prolapse'),
    ('f10', 'أرقام مهمة', 'تأثير الـ IAP القوي في الرياضيين؟', ['↓ lumbar load by 40%'], 'بيزيد مع ↑ الوزن و ↑ السرعة (faster)'),
    ('f11', 'أرقام مهمة', 'الجلوس بزاوية Backrest 90°؟', ['↑ Thoracic kyphosis', 'Flattening of lumbar curve', 'Disc load ↑ 140%–200%'], 'الفخ: 14%–200% غلط!'),
    ('f12', 'أرقام مهمة', 'تغيرات السن (Age-related changes)؟', ['Reaction time: LENGTHENS (يبطئ)', 'Workload capacity: ↓', 'Visual capabilities: ↓', 'Temp discomfort: ↑'], 'مش reaction time decreases!'),
    ('f13', 'مقارنة الأمراض', 'Carpal Tunnel Syndrome (CTS)', ['Median nerve', 'Thumb + first 3 fingers'], 'مفيش weakened pulse!'),
    ('f14', 'مقارنة الأمراض', 'Cubital Tunnel Syndrome', ['Ulnar nerve (hard surfaces)', 'Ring + little fingers'], 'الفخ في Dr Amr 1 #20!'),
    ('f15', 'مقارنة الأمراض', 'Thoracic Outlet Syndrome (TOS)', ['Brachial plexus / blood vessels (clavicle & 1st rib)', 'Weakened radial pulse + numbness'], 'Reaching above shoulder / heavy load / forward head'),
    ('f16', 'مقارنة الأمراض', "Raynaud's Syndrome (VWF)", ['Vibration (jack hammers / hair clippers)', 'Blanching of fingertips', 'Pain ↑ in time'], 'مش decrease in time!'),
    ('f17', 'مقارنة الأمراض', 'Lateral vs Medial Epicondylitis', ["Lateral = Tennis elbow", "Medial = Golfer's elbow"], 'اتكررت 5–6 مرات في PT11!'),
    ('f18', 'مقارنة الأمراض', "DeQuervain's Disease", ['Tendinitis + Tenosynovitis', 'Base of the thumb', 'Twisting & forceful gripping'], 'اتكررت مرتين في PT11'),
    ('f19', 'مقارنة الأمراض', 'Tenosynovitis vs Ganglion Cyst', ['Tenosynovitis = friction/swelling of sheath', 'Ganglion cyst = fluid accumulation in sheath'], 'مش Edema!'),
    ('f20', 'مقارنة التحكم', 'Engineering vs Administrative Controls', ['Engineering (Preferred): Redesign workstation/tools/methods', 'Admin: Rotate jobs · Work/rest schedules · Training'], '4–5 أسئلة في PT11!'),
    ('f21', 'مقارنة الأنظمة', '4 Strategies of Ergosystem بالترتيب', ['1. Reducing stress', '2. Designing machines', '3. Matching job demands ↔ abilities', '4. Improving knowledge / education'], 'مضمونة الترتيب!'),
    ('f22', 'مقارنة الأنظمة', 'Simple vs Complex Ergosystem', ['Simple: 1 human + 1 machine', 'Complex: 1 human + diff machines OR several humans + 1 machine'], ''),
    ('f23', 'مقارنة الأنظمة', 'Physical vs Social Environment', ['Physical: noise, vibration, light, climate, chemicals', 'Social: family, colleagues'], 'PT7/PT8 #44 & #45 بيعكسوهم'),
    ('f24', 'إصابات الضهر', '5 Common Occupational Back Injuries', ['Strains/sprains: 1-time lift', 'Facet joint: ribs meet spine (hard to breathe)', 'Disk erosion: prolonged pressure', 'Sciatica: buttock swelling → leg', 'Herniated disc: nucleus protrudes'], '4–5 أسئلة في PT11!'),
    ('f25', 'أرقام مهمة', 'المسافة المناسبة بين العين وشاشة الكمبيوتر (Lec 7)؟', ['18–28 inches (45–70 cm)'], '≈ one arm\'s length — ص 73!'),
    ('f26', 'أرقام مهمة', 'عدد درجات شدة الـ Spondylolisthesis (Meyerding)؟', ['5 grades (I: 0–25% … V: >100% spondyloptosis)'], 'خارج الداتا — سؤال إضافي مؤكد!'),
    ('f27', 'الكمبيوتر (Lec 7)', 'زوايا القعدة المثالية على الكمبيوتر؟', ['Elbows: 90–100° · Hips: 90° · Knees: 90°', 'Fist-width space behind knees', 'Wrists: straight / floating'], 'الكرسي = أهم جزء في المكتب!'),
    ('f28', 'الكمبيوتر (Lec 7)', 'مدة الـ Micro-Breaks vs Active Micro Break؟', ['Micro-Break: 2 to 95 seconds', 'Active micro break: 5–15 sec / 5 min'], 'ص 36 و 38 حرفياً!'),
    ('f29', 'الكمبيوتر (Lec 7)', 'زاوية النظر الطبيعية للشاشة وخطر الميل لفوق؟', ['20° down from horizontal', 'Top of screen at/slightly below eye level', 'Too high → glare'], 'ص 72–77!'),
    ('f30', 'الكمبيوتر (Lec 7)', 'أرقام الـ Forward-Head Posture (اللابتوب)؟', ['Head weight ≈ 9% of body weight', 'Rotation point = C1', 'Tendon impingement = supraspinatus'], 'ص 85 و 87!'),
]


def build_true_list(items):
    """Exact True statements among all deduplicated T/F items, ordered by freq."""
    trues = [it for it in items if it['kind'] == 'tf' and it['correctIndex'] == 0]
    trues.sort(key=lambda x: (-x['freq'], -x['score'], x['uid']))
    out = []
    for idx, t in enumerate(trues, 1):
        out.append({
            'num': idx,
            'uid': 'tr_' + t['uid'],
            'text': t['text'],
            'freq': t['freq'],
            'sources': ' · '.join(t['sources']),
            'hook': t['hook'],
        })
    return out


def compute_stats(items, true_list):
    tf_all = [x for x in items if x['kind'] == 'tf']
    tf_true = sum(1 for x in tf_all if x['correctIndex'] == 0)
    tf_false = len(tf_all) - tf_true
    return {
        'total': len(items),
        'mcq': sum(1 for x in items if x['kind'] == 'mcq'),
        'tf': len(tf_all),
        'tfTrue': tf_true,
        'tfFalse': tf_false,
        'tfTruePct': round(tf_true * 100 / len(tf_all), 1) if tf_all else 0,
        'tfFalsePct': round(tf_false * 100 / len(tf_all), 1) if tf_all else 0,
        'must': sum(1 for x in items if x['tier_key'] == 'must'),
        'comp': sum(1 for x in items if x['is_comp']),
        'repeat': sum(1 for x in items if x['freq'] >= 2),
        'pt11new': sum(1 for x in items if x['is_new_pt11']),
        'pt12': sum(1 for x in items if x['pt12']),
        'corrections': sum(1 for x in items if x['correction']),
        'cards': len(FLASHCARDS),
        'trueRule': len(true_list),
    }


def render_html(items, true_list, stats):
    payload = {
        'items': items,
        'trueList': true_list,
        'flashcards': [
            {'uid': f[0], 'cat': f[1], 'q': f[2], 'ans': f[3], 'note': f[4]}
            for f in FLASHCARDS
        ],
        'stats': stats,
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Ergonomics — بنك الامتحانات الشامل ({stats['total']} سؤال) | pivot · PT12</title>
  <meta name="description" content="بنك امتحانات Ergonomics الموحّد لـ PT12 — {stats['total']} سؤال حرفي من كل السنين السابقة بدون تكرار، مرتّب بالأهمية والتوقع (امتحان الفاينل: 80 سؤال MCQ & True/False بدون ريتين)." />
  <meta property="og:title" content="Ergonomics — بنك الامتحانات الشامل ({stats['total']} سؤال) | pivot" />
  <meta property="og:description" content="كل امتحانات Ergonomics السابقة مفرغة بالحرف وبدون تكرار ومرتّبة بالأهمية والتوقع + تحديث د. أنيس الرسمي (80 سؤال بدون ريتين + Ergonomics of Computer)." />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #191815;
      --surface: #22201c;
      --surface-2: #2c2924;
      --border: rgba(251, 230, 206, 0.14);
      --border-soft: rgba(251, 230, 206, 0.08);
      --cream: #fbe6ce;
      --text: #f3eadc;
      --muted: #b6b1a3;
      --burgundy: #8a2a1f;
      --burgundy-soft: rgba(138, 42, 31, 0.24);
      --green: #c2d09f;
      --green-bg: rgba(194, 208, 159, 0.14);
      --green-border: rgba(194, 208, 159, 0.42);
      --amber: #eab86c;
      --amber-bg: rgba(234, 184, 108, 0.14);
      --red: #f28b82;
      --red-bg: rgba(242, 139, 130, 0.15);
      --blue: #8ec5fc;
      --blue-bg: rgba(142, 197, 252, 0.13);
      --radius: 14px;
    }}
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0; padding: 0;
      background:
        radial-gradient(900px 420px at 85% -10%, rgba(138, 42, 31, 0.22), transparent 60%),
        radial-gradient(700px 360px at 10% 0%, rgba(194, 208, 159, 0.10), transparent 55%),
        var(--bg);
      color: var(--text);
      font-family: 'Cairo', system-ui, sans-serif;
      line-height: 1.55;
      overflow-x: hidden;
      min-height: 100vh;
    }}
    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: rgba(25, 24, 21, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 10px 14px;
    }}
    .topbar-inner {{ max-width: 1220px; margin: 0 auto; display: flex; flex-direction: column; gap: 8px; }}
    .title-row {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .brand {{ display: flex; align-items: center; gap: 8px; min-width: 0; flex-wrap: wrap; }}
    .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: var(--burgundy); box-shadow: 0 0 0 3px var(--burgundy-soft); flex-shrink: 0; }}
    .brand h1 {{ margin: 0; font-size: 15.5px; font-weight: 800; color: var(--cream); }}
    .nav-links {{ display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
    .back-pill {{
      text-decoration: none; font-size: 11.5px; font-weight: 700; color: var(--cream);
      background: var(--surface-2); border: 1px solid var(--border);
      padding: 3px 10px; border-radius: 99px; white-space: nowrap;
    }}
    .back-pill:hover {{ border-color: rgba(251,230,206,0.4); }}
    .counter-pill {{
      font-size: 11.5px; font-weight: 700; color: var(--cream);
      background: var(--surface-2); border: 1px solid var(--border);
      padding: 3px 10px; border-radius: 99px; white-space: nowrap;
    }}
    .prog-track {{ height: 4px; background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden; }}
    .prog-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--burgundy), var(--amber), var(--green)); transition: width .25s ease; }}
    .controls-row {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
    .mode-switch {{
      display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 3px; flex-shrink: 0;
    }}
    .mode-btn {{
      border: 0; background: transparent; color: var(--muted); font-family: inherit;
      font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 8px; cursor: pointer; white-space: nowrap;
    }}
    .mode-btn.is-active {{ background: var(--cream); color: #191815; }}
    .search-box {{ flex: 1; min-width: 170px; }}
    .search-box input {{
      width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
      color: var(--cream); font-family: inherit; font-size: 13px; padding: 7px 11px; outline: none;
    }}
    .search-box input:focus {{ border-color: rgba(251,230,206,0.42); }}

    .menu-btn {{
      display: inline-flex; align-items: center; gap: 6px;
      border: 1px solid var(--border); background: var(--surface-2); color: var(--cream);
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 99px;
      cursor: pointer; white-space: nowrap; flex-shrink: 0;
    }}
    .drawer-scrim {{
      display: none; position: fixed; inset: 0; z-index: 60;
      background: rgba(10, 9, 8, 0.65); backdrop-filter: blur(3px);
    }}
    .drawer-scrim.is-open {{ display: block; }}

    .shell {{
      max-width: 1220px; margin: 0 auto; padding: 14px 14px 56px;
      display: grid; grid-template-columns: 1fr; gap: 16px; align-items: start;
    }}
    .main-col {{ min-width: 0; }}
    .sidebar {{
      position: fixed; top: 0; right: 0; bottom: 0; width: 276px; max-width: 86vw; z-index: 70;
      background: #1e1c18; border-left: 1px solid var(--border);
      padding: 14px 12px 28px; overflow-y: auto;
      display: flex; flex-direction: column; gap: 12px;
      transform: translateX(105%); transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
      box-shadow: -12px 0 36px rgba(0,0,0,0.45);
    }}
    .sidebar.is-open {{ transform: translateX(0); }}
    .sb-close-row {{
      display: flex; align-items: center; justify-content: space-between;
      padding-bottom: 8px; border-bottom: 1px solid var(--border-soft);
    }}
    .sb-title {{ font-size: 13px; font-weight: 800; color: var(--cream); }}
    .sb-close-btn {{
      border: 1px solid var(--border); background: var(--surface-2); color: var(--cream);
      border-radius: 8px; width: 28px; height: 28px; cursor: pointer; font-size: 14px; line-height: 1;
    }}
    .sb-group {{ display: flex; flex-direction: column; gap: 5px; }}
    .sb-kicker {{ font-size: 10.5px; font-weight: 800; color: var(--muted); padding: 0 8px 2px; letter-spacing: 0.2px; }}
    .sb-divider {{ height: 1px; background: var(--border-soft); margin: 2px 6px; }}
    .sb-item {{
      width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 8px;
      border: 1px solid transparent; background: transparent; color: var(--muted);
      font-family: inherit; font-size: 12.5px; font-weight: 700; text-align: right;
      padding: 8px 10px; border-radius: 10px; cursor: pointer; transition: background .14s ease, color .14s ease;
    }}
    .sb-item:hover {{ background: rgba(255,255,255,0.05); color: var(--cream); }}
    .sb-item.is-active {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .sb-count {{
      font-family: 'Inter', system-ui, sans-serif; font-size: 11px; font-weight: 700;
      padding: 1px 7px; border-radius: 99px; background: rgba(255,255,255,0.08); color: var(--cream);
      flex-shrink: 0;
    }}
    .sb-item.is-active .sb-count {{ background: rgba(0,0,0,0.28); color: #fff; }}
    .sb-item-true {{ color: var(--green); border-color: rgba(194,208,159,0.22); background: rgba(194,208,159,0.06); }}
    .sb-item-true.is-active {{ background: #4a5d32; border-color: var(--green); color: #fff; }}
    .sb-item-mc {{ color: var(--amber); border-color: rgba(234,184,108,0.22); background: rgba(234,184,108,0.06); }}
    .sb-item-mc.is-active {{ background: #8a5a19; border-color: var(--amber); color: #fff; }}
    .sb-item-blue {{ color: var(--blue); border-color: rgba(142,197,252,0.24); background: rgba(142,197,252,0.06); }}
    .sb-item-blue.is-active {{ background: #26598a; border-color: var(--blue); color: #fff; }}

    @media (min-width: 960px) {{
      .menu-btn, .sb-close-row, .drawer-scrim {{ display: none !important; }}
      .shell {{ grid-template-columns: 266px minmax(0, 1fr); gap: 18px; }}
      .sidebar {{
        position: sticky; top: 108px; right: auto; bottom: auto; width: auto; max-width: none;
        transform: none !important; z-index: 10;
        background: var(--surface); border: 1px solid var(--border); border-left: 1px solid var(--border);
        border-radius: 16px; box-shadow: none; max-height: calc(100vh - 124px);
      }}
    }}

    .intro-card {{
      background: linear-gradient(135deg, rgba(138, 42, 31, 0.24), rgba(34, 32, 28, 0.96));
      border: 1px solid rgba(251, 230, 206, 0.2); border-radius: var(--radius);
      padding: 13px 15px; margin-bottom: 12px;
    }}
    .intro-title {{ font-size: 14.5px; font-weight: 800; color: var(--cream); margin-bottom: 4px; }}
    .intro-sub {{ font-size: 12.2px; color: #ddd2c0; margin: 0 0 10px; line-height: 1.55; }}
    .stat-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    @media (max-width: 540px) {{ .stat-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
    .stat-box {{ background: rgba(23,22,19,0.55); border: 1px solid var(--border-soft); border-radius: 10px; padding: 7px 9px; text-align: center; }}
    .stat-num {{ font-size: 16px; font-weight: 800; color: var(--cream); line-height: 1.2; }}
    .stat-lbl {{ font-size: 10.5px; color: var(--muted); }}
    .teaser-row {{ display: grid; grid-template-columns: 1fr; gap: 7px; margin-top: 10px; }}
    @media (min-width: 680px) {{ .teaser-row {{ grid-template-columns: 1fr 1fr; }} }}
    .teaser-btn {{
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      width: 100%; border-radius: 10px; padding: 8px 11px; font-family: inherit;
      font-size: 11.8px; font-weight: 700; cursor: pointer; text-align: right;
    }}
    .teaser-btn > span:last-child {{ white-space: nowrap; flex-shrink: 0; }}
    @media (max-width: 540px) {{
      .topbar {{ padding: 8px 10px; }}
      .topbar-inner {{ gap: 6px; }}
      .brand h1 {{ font-size: 13.5px; line-height: 1.3; }}
      .back-pill, .counter-pill {{ font-size: 10.5px; padding: 2px 8px; }}
      .mode-btn {{ font-size: 11.5px; padding: 4px 10px; }}
      .search-box input {{ padding: 6px 10px; font-size: 12.5px; }}
    }}
    .t-green {{ border: 1px solid var(--green-border); background: var(--green-bg); color: var(--green); }}
    .t-amber {{ border: 1px solid rgba(234,184,108,0.45); background: var(--amber-bg); color: var(--amber); }}
    .t-blue {{ border: 1px solid rgba(142,197,252,0.42); background: var(--blue-bg); color: var(--blue); }}
    .t-red {{ border: 1px solid rgba(242,139,130,0.45); background: var(--red-bg); color: #ffd4cc; }}

    .q-list {{ display: flex; flex-direction: column; gap: 10px; }}
    .q-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 13px;
      transition: border-color .15s ease;
    }}
    .q-card.is-saved {{ border-color: var(--green-border); background: linear-gradient(180deg, rgba(194,208,159,0.06), var(--surface)); }}
    .q-head {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }}
    .badges {{ display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
    .num-pill {{
      font-family: 'Inter', system-ui, sans-serif; font-weight: 700; font-size: 11.5px;
      background: var(--cream); color: #191815; padding: 2px 8px; border-radius: 99px;
    }}
    .pill {{ font-size: 10.5px; font-weight: 700; padding: 2px 8px; border-radius: 99px; border: 1px solid transparent; }}
    .pill-hot {{ background: var(--burgundy-soft); border-color: rgba(217,83,79,0.45); color: #ffcac2; }}
    .pill-amber {{ background: var(--amber-bg); border-color: rgba(234,184,108,0.4); color: var(--amber); }}
    .pill-new {{ background: var(--blue-bg); border-color: rgba(142,197,252,0.4); color: var(--blue); }}
    .pill-muted {{ background: rgba(255,255,255,0.06); border-color: var(--border-soft); color: var(--muted); }}
    .pill-fix {{ background: var(--red-bg); border-color: rgba(242,139,130,0.48); color: #ffd4cc; }}
    .src-line {{ font-size: 10.8px; color: var(--muted); margin-bottom: 6px; direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; }}

    .save-btn {{
      border: 1px solid var(--border); background: rgba(255,255,255,0.04); color: var(--muted);
      font-family: inherit; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 99px; cursor: pointer;
    }}
    .save-btn.is-saved {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); }}
    .q-text {{
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      font-size: 14px; font-weight: 600; color: var(--cream); line-height: 1.48; margin-bottom: 8px;
    }}
    .cram-ans {{
      direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif;
      display: flex; align-items: center; gap: 8px;
      background: var(--green-bg); border: 1px solid var(--green-border); color: var(--green);
      border-radius: 10px; padding: 8px 11px; font-size: 13.5px; font-weight: 700;
    }}
    .show-opts-btn {{
      margin-top: 6px; border: 0; background: none; color: var(--muted); font-family: inherit; font-size: 11px;
      cursor: pointer; padding: 2px 0; text-decoration: underline;
    }}
    .mini-opts {{ margin-top: 5px; display: flex; flex-wrap: wrap; gap: 5px; direction: ltr; }}
    .mini-opt {{
      font-family: 'Inter', system-ui, sans-serif; font-size: 11.5px; padding: 3px 8px; border-radius: 8px;
      border: 1px solid var(--border-soft); color: var(--muted); background: rgba(255,255,255,0.03);
    }}
    .mini-opt.is-right {{ color: var(--green); border-color: var(--green-border); background: var(--green-bg); font-weight: 600; }}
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
      border-right: 3px solid var(--green); border-radius: 6px; padding: 5px 9px;
    }}
    .fix-note {{
      margin-top: 6px; font-size: 12px; color: #ffd4cc; background: var(--red-bg);
      border-right: 3px solid var(--red); border-radius: 6px; padding: 6px 9px;
    }}
    .quiz-bar {{
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
      background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
      padding: 8px 12px;
    }}
    .quiz-score {{ font-size: 12.5px; font-weight: 700; color: var(--cream); }}
    .quiz-reset-btn {{
      border: 1px solid rgba(217,83,79,0.5); background: var(--burgundy-soft); color: #ffd4cc;
      font-family: inherit; font-size: 12px; font-weight: 700; padding: 5px 12px; border-radius: 99px; cursor: pointer;
    }}

    /* Essay & Blueprint panels */
    .panel-box {{
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 14px 15px;
    }}
    .panel-title {{ font-size: 15px; font-weight: 800; color: var(--cream); margin: 0 0 6px; }}
    .panel-sub {{ font-size: 12.5px; color: #ddd2c0; margin: 0 0 10px; line-height: 1.6; }}
    .essay-pts {{ margin: 6px 0 0; padding-left: 18px; direction: ltr; text-align: left; font-family: 'Inter', system-ui, sans-serif; font-size: 13px; color: var(--text); }}
    .essay-pts li {{ margin-bottom: 6px; line-height: 1.5; }}
    .bp-table-wrap {{ overflow-x: auto; border: 1px solid var(--border-soft); border-radius: 10px; margin-top: 8px; }}
    .bp-table {{ width: 100%; border-collapse: collapse; min-width: 560px; font-size: 12.2px; }}
    .bp-table th, .bp-table td {{ padding: 8px 10px; border-bottom: 1px solid var(--border-soft); text-align: right; vertical-align: top; }}
    .bp-table th {{ background: rgba(255,255,255,0.05); color: var(--cream); font-weight: 800; }}
    .bp-list {{ margin: 6px 0 0; padding-right: 18px; font-size: 12.5px; color: #e2d9cb; line-height: 1.65; }}
    .bp-list li {{ margin-bottom: 4px; }}
    .true-rule-box {{
      background: linear-gradient(135deg, rgba(194,208,159,0.16), rgba(34,32,28,0.96));
      border: 1px solid var(--green-border); border-radius: var(--radius); padding: 12px 14px;
    }}
    .true-pill {{
      font-family: 'Inter', system-ui, sans-serif; font-weight: 800; font-size: 11px;
      background: var(--green); color: #191815; padding: 2px 9px; border-radius: 99px;
    }}

    /* 3D Flip Flashcards */
    .mc-toolbar {{
      display: flex; flex-direction: column; gap: 8px;
      background: linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));
      border: 1px solid rgba(234,184,108,0.38); border-radius: var(--radius); padding: 12px;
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
    .mc-scene {{ width: 100%; max-width: 640px; min-height: 215px; perspective: 1100px; cursor: pointer; }}
    .mc-card-3d {{
      position: relative; width: 100%; min-height: 215px; transform-style: preserve-3d;
      transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .mc-card-3d.is-flipped {{ transform: rotateY(180deg); }}
    .mc-face {{
      position: absolute; inset: 0; width: 100%; min-height: 215px;
      backface-visibility: hidden; -webkit-backface-visibility: hidden;
      border-radius: 18px; padding: 16px 18px; display: flex; flex-direction: column; justify-content: space-between;
      border: 1px solid var(--border);
    }}
    .mc-front {{ background: linear-gradient(160deg, #2a2620, #1f1d19); box-shadow: 0 12px 30px rgba(0,0,0,0.35); }}
    .mc-back {{ background: linear-gradient(160deg, #25301f, #1d2419); border-color: var(--green-border); transform: rotateY(180deg); }}
    .mc-face-top {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .mc-face-q {{ text-align: center; font-size: 16.5px; font-weight: 800; color: var(--cream); line-height: 1.45; margin: 12px 0; flex: 1; display: flex; align-items: center; justify-content: center; }}
    .mc-face-a {{
      direction: ltr; text-align: center; font-family: 'Inter', system-ui, sans-serif;
      font-size: 15.5px; font-weight: 700; color: var(--green); line-height: 1.45;
      margin: 8px 0; flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px;
    }}
    .mc-ans-bullet {{ background: rgba(194,208,159,0.12); border: 1px solid var(--green-border); border-radius: 10px; padding: 5px 12px; width: fit-content; max-width: 100%; }}
    .mc-note {{ font-size: 11.5px; color: var(--amber); text-align: center; direction: rtl; }}
    .mc-hint {{ text-align: center; font-size: 11.5px; color: var(--muted); font-weight: 700; }}
    .mc-nav-row {{ display: flex; align-items: center; justify-content: center; gap: 8px; flex-wrap: wrap; }}
    .mc-btn {{
      border: 1px solid var(--border); background: var(--surface); color: var(--cream);
      font-family: inherit; font-size: 12.5px; font-weight: 700; padding: 8px 14px; border-radius: 10px; cursor: pointer;
    }}
    .mc-btn-primary {{ background: var(--burgundy); border-color: #a93b2d; color: #fff; }}
    .mc-btn-green {{ background: var(--green-bg); border-color: var(--green-border); color: var(--green); }}
    .mc-grid {{ display: grid; grid-template-columns: 1fr; gap: 10px; }}
    @media (min-width: 680px) {{ .mc-grid {{ grid-template-columns: 1fr 1fr; }} }}
    .mc-grid .mc-scene, .mc-grid .mc-card-3d, .mc-grid .mc-face {{ min-height: 168px; }}
    .mc-grid .mc-face {{ padding: 12px 13px; border-radius: 14px; }}
    .mc-grid .mc-face-q {{ font-size: 13.5px; margin: 6px 0; }}
    .mc-grid .mc-face-a {{ font-size: 12.5px; margin: 6px 0; }}

    .footer-actions {{ margin-top: 16px; display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }}
    .btn-ghost {{
      border: 1px solid var(--border); background: var(--surface); color: var(--muted); font-family: inherit;
      font-size: 12px; font-weight: 700; padding: 7px 14px; border-radius: 10px; cursor: pointer;
    }}
    .empty {{ text-align: center; color: var(--muted); padding: 36px 12px; font-size: 13.5px; }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="title-row">
        <div class="brand">
          <button class="menu-btn" id="openDrawer" type="button" aria-label="فتح القائمة">☰ الأقسام</button>
          <span class="brand-dot"></span>
          <h1>Ergonomics — بنك الامتحانات الشامل ({stats['total']} سؤال)</h1>
        </div>
        <div class="nav-links">
          <a class="back-pill" href="/year-3/ergonomics/final-pt11">PT 11</a>
          <a class="back-pill" href="/year-3/ergonomics/lectures">شرح الـ 8 محاضرات</a>
          <a class="back-pill" href="/">← الرئيسية</a>
          <span class="counter-pill" id="savedCounter">حفظت 0 / {stats['total']}</span>
        </div>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
      <div class="controls-row">
        <div class="mode-switch" role="tablist">
          <button class="mode-btn is-active" id="modeCram" type="button">👀 وضع البصمجة</button>
          <button class="mode-btn" id="modeQuiz" type="button">🧪 اختبر نفسك</button>
        </div>
        <div class="search-box">
          <input id="searchInput" type="search" placeholder="ابحث بكلمة أو رقم سؤال أو مصدر (PT11, PT8...)" autocomplete="off" />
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
        <div class="sb-kicker">بنك الأسئلة ({stats['total']})</div>
        <button class="sb-item is-active" data-filter="all" type="button"><span>الكل (مرتّب بالتوقع)</span><span class="sb-count">{stats['total']}</span></button>
        <button class="sb-item" data-filter="must" type="button"><span>🔥 الأعلى توقعاً</span><span class="sb-count">{stats['must']}</span></button>
        <button class="sb-item sb-item-blue" data-filter="comp" type="button"><span>💻 متوقع · Computers</span><span class="sb-count">{stats['comp']}</span></button>
        <button class="sb-item" data-filter="repeat" type="button"><span>🎯 متكرر (2x+)</span><span class="sb-count">{stats['repeat']}</span></button>
        <button class="sb-item" data-filter="pt11new" type="button"><span>🆕 جديد PT11</span><span class="sb-count">{stats['pt11new']}</span></button>
        <button class="sb-item" data-filter="mcq" type="button"><span>MCQ</span><span class="sb-count">{stats['mcq']}</span></button>
        <button class="sb-item" data-filter="tf" type="button"><span>True / False</span><span class="sb-count">{stats['tf']}</span></button>
        <button class="sb-item" data-filter="pt12" type="button"><span>كويز PT12</span><span class="sb-count">{stats['pt12']}</span></button>
        <button class="sb-item" data-filter="fixes" type="button"><span>⚠️ تصحيحات المصادر</span><span class="sb-count">{stats['corrections']}</span></button>
        <button class="sb-item" data-filter="unsaved" type="button"><span>لسه ما اتحفظش</span><span class="sb-count">•••</span></button>
      </div>

      <div class="sb-divider"></div>

      <div class="sb-group">
        <div class="sb-kicker">الخلاصة والتوقع</div>
        <button class="sb-item sb-item-blue" data-filter="blueprint" type="button"><span>🧭 شكل امتحان PT12 (80 سؤال)</span><span class="sb-count">مؤكد</span></button>
        <button class="sb-item sb-item-mc" data-filter="cards" type="button"><span>🃏 كاردات الحفظ السريع</span><span class="sb-count">{stats['cards']}</span></button>
        <button class="sb-item sb-item-true" data-filter="trueonly" type="button"><span>✓ جمل TRUE بس</span><span class="sb-count">{stats['trueRule']}</span></button>
      </div>
    </aside>

    <main class="main-col">
      <section class="intro-card">
        <div class="intro-title">المرجع الموحّد للدفعة: كل امتحانات Ergonomics بالحرف وبدون تكرار</div>
        <p class="intro-sub">
          مجمّع من: <b>PT11 (2025) · PT9 (6 نقط) · PT8 (2023) · PT7 (2022) · May 2018 · Dr Amr (1 &amp; 2) · كويز PT12</b>.
          كل سؤال برقم مستقل من 1 لـ {stats['total']} ومكتوب بنصه الأصلي من ورق الامتحانات، ومعاه تنبيه لو في إجابة كانت متظللة غلط أو متعارضة في الملفات المتداولة.
        </p>
        <div class="stat-grid">
          <div class="stat-box"><div class="stat-num">{stats['total']}</div><div class="stat-lbl">سؤال بدون تكرار</div></div>
          <div class="stat-box"><div class="stat-num">{stats['mcq']}</div><div class="stat-lbl">MCQ</div></div>
          <div class="stat-box"><div class="stat-num">{stats['tf']}</div><div class="stat-lbl">True / False</div></div>
          <div class="stat-box"><div class="stat-num">80</div><div class="stat-lbl">امتحان الفاينل (بدون ريتين)</div></div>
        </div>
        <div class="fix-note" style="margin-top:10px;border-right-color:var(--amber);background:var(--amber-bg);color:var(--cream);">
          <b>⚠️ تنبيه مهم:</b> ذاكروا محاضرة <b>Ergonomics of Computer</b> كويس من <b>الكتاب</b> (تتذاكر من الداتا عادي بس الكتاب أجمع)، لأن هيجي عليها <b>أسئلة كتير وسهلة ومضمونة</b>! (ملحوظة مستخبية في الداتا: المسافة بين العين والشاشة = <b>18–28 inches / 45–70 cm</b> · وخارج المنهج: <i>posture, dental, industry</i>).
        </div>
        <div class="teaser-row">
          <button class="teaser-btn t-blue" id="openBlueprint" type="button">
            <span>🧭 شكل امتحان PT12 الرسمي وفخ «Both are true»</span><span>افتحه ←</span>
          </button>
          <button class="teaser-btn t-amber" id="openCards" type="button">
            <span>🃏 كاردات الحفظ السريع ({stats['cards']} كارت) للمقارنات والأرقام</span><span>افتحهم ←</span>
          </button>
          <button class="teaser-btn t-green" id="openTrueRule" type="button">
            <span>✓ قاعدة الصح والغلط: {stats['tfFalse']} False ({stats['tfFalsePct']}%) مقابل {stats['tfTrue']} True ({stats['tfTruePct']}%)</span><span>{stats['trueRule']} جملة ←</span>
          </button>
          <button class="teaser-btn t-red" id="openFixes" type="button">
            <span>⚠️ {stats['corrections']} تصحيحات لأخطاء في PDFs الدفعات القديمة</span><span>شوفهم ←</span>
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

  <script id="payload" type="application/json">{data_json}</script>
  <script>
    (function () {{
      const DATA = JSON.parse(document.getElementById('payload').textContent);
      const STORE_KEY = 'pt12_ergo_final_bank_v1';
      let state = {{ saved: {{}}, quiz: {{}}, wrongFirst: {{}}, mode: 'cram', filter: 'all', q: '' }};
      try {{
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {{
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') state.saved = parsed.saved || {{}};
        }}
      }} catch (e) {{}}

      const expandedOpts = {{}};
      const flippedCard = {{}};
      let cardCat = 'all';
      let cardView = 'deck';
      let cardIdx = 0;
      let cardOrder = DATA.flashcards.map((_, i) => i);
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
      function matchesFilter(it) {{
        const f = state.filter;
        const q = state.q.trim().toLowerCase();
        if (f === 'must' && it.tier_key !== 'must') return false;
        if (f === 'comp' && !it.is_comp) return false;
        if (f === 'repeat' && it.freq < 2) return false;
        if (f === 'pt11new' && !it.is_new_pt11) return false;
        if (f === 'mcq' && it.kind !== 'mcq') return false;
        if (f === 'tf' && it.kind !== 'tf') return false;
        if (f === 'pt12' && !it.pt12) return false;
        if (f === 'fixes' && !it.correction) return false;
        if (f === 'unsaved' && state.saved[it.uid]) return false;
        if (!q) return true;
        const hay = (`#${{it.num}} ${{it.num}} ${{it.text}} ${{it.options.join(' ')}} ${{it.hook}} ${{it.correction}} ${{it.sources.join(' ')}}`).toLowerCase();
        return hay.includes(q);
      }}

      function renderBlueprint() {{
        return `
          <div class="panel-box" style="border-color:rgba(234,184,108,0.48);background:linear-gradient(135deg, rgba(234,184,108,0.14), rgba(34,32,28,0.96));">
            <h2 class="panel-title" style="color:var(--amber);">📢 القرار الرسمي لامتحان فاينل PT12 (د. أنيس عبر محمد هاني)</h2>
            <ul class="bp-list">
              <li><b>مفيش ريتين / مقالي خالص في الفاينل.</b></li>
              <li><b>شكل الامتحان المؤكد:</b> <b>80 سؤال موضوعي (MCQ + True or False)</b> — سهل جداً ومباشر ومن المحاضرات، والأسئلة القديمة بتتكرر.</li>
              <li><b>تنبيه ذهبي:</b> ذاكروا محاضرة <b>Ergonomics of Computer</b> كويس من <b>الكتاب</b> (تتذاكر من الداتا عادي بس الكتاب أجمع) — د. أنيس أكد إن هيجي عليها <b>أسئلة كتير وسهلة</b> نضمن بيها الجزء ده مع الباقي!</li>
              <li><b>الـ 4 تعديلات المعتمدة في البنك (PT7 &amp; PT8):</b> <code>PT7 #25</code> Worn out wheels فقط · <code>PT7 #27</code> Pull load مش push load · <code>PT8 #22</code> back muscles مش ligaments · <code>PT8 #41</code> Increase in thoracic kyphosis مش decrease (وكلهم مصحّحين جوه البنك بشارة <b>تصحيح</b>).</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">🧭 مقارنة الامتحانات السابقة مع شكل PT12 المؤكد</h2>
            <div class="bp-table-wrap">
              <table class="bp-table">
                <thead>
                  <tr><th>الامتحان</th><th>MCQ</th><th>True / False</th><th>ملاحظة</th></tr>
                </thead>
                <tbody>
                  <tr><td><b>May 2018</b></td><td>10 (10 د)</td><td>10 (10 د)</td><td>ساعة واحدة — أول نسخة قديمة</td></tr>
                  <tr><td><b>PT7 (2022)</b></td><td>30 (30 د)</td><td>50 (مسحوب 25–50)</td><td>القسم B كان Library + HMS + IAP (Q1–24 T/F مفقودين من السكان)</td></tr>
                  <tr><td><b>PT8 (2023) = PT9</b></td><td>30 (30 د)</td><td>50 (50 د)</td><td>Model A — نفس امتحان PT9 (تأكيد ON TIME TEAM)</td></tr>
                  <tr><td><b>PT11 (2025)</b></td><td>الأغلبية الساحقة (3 اختيارات أو 2 + Both)</td><td>تحوّل معظمه لـ MCQ</td><td>فخ Both are true + تكرار مباشر من البنك</td></tr>
                  <tr style="background:rgba(194,208,159,0.16);"><td><b>PT12 (مؤكد ✅)</b></td><td colspan="2"><b>80 سؤال (MCQ + True or False) — بدون ريتين</b></td><td>مباشر وسهل + أسئلة قديمة متكررة + ركّز على <b>Ergonomics of Computer</b> من الكتاب</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">⚠️ أشهر فخّين اتكرروا في PT11 (خلّي بالك!)</h2>
            <ul class="bp-list">
              <li><b>فخ «Both are true»:</b> الدكتور بيجيب نفس التعريف مرتين — مرة باختيارين عاديين، ومرة يحط معاهم اختيار تالت <code>Both are true</code>! مش كل ما تشوف Both تختارها:
                <br/>• <b>Scope of ergonomic injuries</b> → <code>Both a and b</code> (CTDs + MSDs) ✅
                <br/>• <b>Most common CTD</b> → <code>Both</code> (CTS + LBP) ✅
                <br/>• <b>Retraining should be for</b> → <code>Both of them</code> (new job + new risks) ✅
                <br/>• <b>Contact stress definition</b> (Contact stress / Contact strain / Both) → <code>Contact stress</code> فقط! ❌ مش Both
                <br/>• <b>Accumulation of fluid in tendon sheath</b> (Ganglion cyst / Edema / Both) → <code>Ganglion cyst</code> فقط! ❌ مش Both
                <br/>• <b>CTDs vs MSDs / Awkward vs Static</b> → اقرا الكلمة المفتاحية (repeated = CTD / soft tissue = MSD / deviate = awkward / fixed = static)!
              </li>
              <li><b>تحويل T/F القديمة لـ MCQ:</b> أسئلة زي <code>Weakened radial pulse</code> و <code>Refresher training</code> و <code>CTDs definition</code> جت في PT11 كـ MCQ بنفس المعنى بالظبط.</li>
            </ul>
          </div>

          <div class="panel-box">
            <h2 class="panel-title">🎯 أكتر مواضيع مضمونة بالترتيب</h2>
            <ul class="bp-list">
              <li><b>1. Ergonomics of Computer (توصية د. أنيس الخاصة لـ PT12):</b> ذاكرها كويس من <b>الكتاب</b> (والداتا عادي) — جاي عليها أسئلة كتير وسهلة!</li>
              <li><b>2. Upper Extremity Disorders (Lec 3):</b> Lateral = Tennis / Medial = Golfer (اتكررت 5–6 مرات!) · DeQuervain's (thumb base + tendinitis &amp; tenosynovitis) · Tenosynovitis · Ganglion cyst · TOS (weakened radial pulse) · Cubital (ulnar + hard surfaces) · Raynaud's (blanching).</li>
              <li><b>3. Intro &amp; Risk Factors (Lec 2):</b> تعريفات CTDs و MSDs · الـ 5 Risk factors حرفياً · 24% و $36B (US) و Half (military) و 1/3 (civilian Marine) · Age-related changes (reaction time <b>lengthens</b>!).</li>
              <li><b>4. Controls &amp; Training (Lec 2):</b> Engineering vs Administrative controls · Retraining · Supervisors' responsibilities.</li>
              <li><b>5. Back Injuries (Lec 3) + Lifting (Lec 5) + Backpack (Lec 1) + Library (Lec 4) + HMS (Lec 6):</b> الـ 5 back injuries · أثر الـ IAP (tighten abdomen · faster speed · strong vs weak) · Pinch grip 25% · 17.5/17/11 lb · 4 Strategies · Simple/Complex · 90° backrest.</li>
            </ul>
          </div>
        `;
      }}

      function render() {{
        const list = document.getElementById('qList');
        const out = [];

        if (state.filter === 'blueprint') {{
          list.innerHTML = renderBlueprint();
          updateProgress();
          return;
        }}

        if (state.filter === 'cards') {{
          const q = state.q.trim().toLowerCase();
          const cats = ['all', 'أرقام مهمة', 'الكمبيوتر (Lec 7)', 'مقارنة الأمراض', 'مقارنة التحكم', 'مقارنة الأنظمة', 'إصابات الضهر'];
          const ordered = cardOrder.map(i => DATA.flashcards[i]);
          const pool = ordered.filter(c => {{
            if (cardCat !== 'all' && c.cat !== cardCat) return false;
            if (q && !(`${{c.cat}} ${{c.q}} ${{c.ans.join(' ')}} ${{c.note}}`).toLowerCase().includes(q)) return false;
            return true;
          }});
          if (cardIdx >= pool.length) cardIdx = 0;
          const headHtml = `
            <div class="mc-toolbar">
              <div class="mc-head-row">
                <span class="mc-title">🃏 كاردات الحفظ السريع (${{pool.length}} كارت)</span>
                <div class="mc-view-btns">
                  <button type="button" class="mc-sub${{cardView === 'deck' ? ' is-active' : ''}}" data-cview="deck">🃏 كارت واحد</button>
                  <button type="button" class="mc-sub${{cardView === 'grid' ? ' is-active' : ''}}" data-cview="grid">🗂️ عرض الكل</button>
                  <button type="button" class="mc-sub" data-cshuffle="1">🔀 خلط</button>
                </div>
              </div>
              <div class="mc-subpills">
                ${{cats.map(cat => `<button type="button" class="mc-sub${{cardCat === cat ? ' is-active' : ''}}" data-ccat="${{cat}}">${{cat === 'all' ? 'الكل' : cat}}</button>`).join('')}}
              </div>
            </div>
          `;
          function cardHtml(c, iLabel) {{
            const isFlip = !!flippedCard[c.uid];
            return `
              <div class="mc-scene" data-cflip="${{c.uid}}" role="button" tabindex="0">
                <div class="mc-card-3d${{isFlip ? ' is-flipped' : ''}}">
                  <div class="mc-face mc-front">
                    <div class="mc-face-top">
                      <span class="num-pill">${{iLabel}}</span>
                      <span class="pill pill-amber">${{esc(c.cat)}}</span>
                    </div>
                    <div class="mc-face-q">${{esc(c.q)}}</div>
                    <div class="mc-hint">اضغط عشان الكارت يلف ↻</div>
                  </div>
                  <div class="mc-face mc-back">
                    <div class="mc-face-top">
                      <span class="num-pill">${{iLabel}}</span>
                      <span class="true-pill">الزتونة ✓</span>
                    </div>
                    <div class="mc-face-a">${{c.ans.map(a => `<div class="mc-ans-bullet">${{esc(a)}}</div>`).join('')}}${{c.note ? `<div class="mc-note">${{esc(c.note)}}</div>` : ''}}</div>
                    <div class="mc-hint">اضغط تاني عشان ترجع ↺</div>
                  </div>
                </div>
              </div>
            `;
          }}
          if (!pool.length) {{
            list.innerHTML = headHtml + '<div class="empty">مفيش كاردات مطابقة.</div>';
          }} else if (cardView === 'deck') {{
            const cur = pool[cardIdx];
            list.innerHTML = headHtml + `
              <div class="mc-deck-wrap">
                <div style="font-size:12px;color:var(--muted);font-weight:700;">كارت ${{cardIdx + 1}} من ${{pool.length}}</div>
                ${{cardHtml(cur, `C${{cardIdx + 1}}`)}}
                <div class="mc-nav-row">
                  <button type="button" class="mc-btn" data-cnav="-1">→ السابق</button>
                  <button type="button" class="mc-btn mc-btn-primary" data-cflip="${{cur.uid}}">↻ اقلب الكارت</button>
                  <button type="button" class="mc-btn" data-cnav="1">التالي ←</button>
                </div>
              </div>
            `;
          }} else {{
            list.innerHTML = headHtml + `<div class="mc-grid">${{pool.map((c, idx) => cardHtml(c, `C${{idx + 1}}`)).join('')}}</div>`;
          }}
          updateProgress();
          return;
        }}

        if (state.filter === 'trueonly') {{
          const q = state.q.trim().toLowerCase();
          out.push(`
            <div class="true-rule-box">
              <div style="font-size:14px;font-weight:800;color:var(--green);margin-bottom:4px;">✓ إحصائية True vs False الفعلية في بنك Ergonomics</div>
              <p style="font-size:12.2px;color:#e2d9cb;margin:0;line-height:1.6;">
                من إجمالي <b>${{DATA.stats.tf}}</b> سؤال صح وغلط فريد: <b>False = ${{DATA.stats.tfFalse}} (${{DATA.stats.tfFalsePct}}%)</b> مقابل <b>True = ${{DATA.stats.tfTrue}} (${{DATA.stats.tfTruePct}}%)</b>.
                احفظ الـ <b>${{DATA.trueList.length}}</b> جملة TRUE اللي تحت بس — ولو جالك سؤال T/F غيرهم (خصوصاً لو فيه عكس كلمة زي <i>not / only / hard / decrease / UK / 42%</i>) كفة <b>False</b> هي الأرجح.
              </p>
            </div>
          `);
          for (const t of DATA.trueList) {{
            if (q && !(`t${{t.num}} ${{t.text}} ${{t.hook}} ${{t.sources}}`).toLowerCase().includes(q)) continue;
            const isSaved = !!state.saved[t.uid];
            out.push(`
              <article class="q-card${{isSaved ? ' is-saved' : ''}}">
                <div class="q-head">
                  <div class="badges">
                    <span class="num-pill">T${{t.num}}</span>
                    <span class="true-pill">TRUE ✓</span>
                    <span class="pill pill-muted">تكرر ${{t.freq}}x</span>
                  </div>
                  <button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{t.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
                </div>
                <div class="src-line">${{esc(t.sources)}}</div>
                <div class="q-text">${{esc(t.text)}}</div>
                ${{t.hook ? `<div class="hook">${{esc(t.hook)}}</div>` : ''}}
              </article>
            `);
          }}
          list.innerHTML = out.join('');
          updateProgress();
          return;
        }}

        if (state.mode === 'quiz') {{
          let qAnswered = 0, qRight = 0;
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
          if (!matchesFilter(it)) continue;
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
            bodyHtml = `<div class="cram-ans"><span>✓</span><span>${{esc(rightText)}}</span></div>${{toggleBtn}}${{optsHtml}}`;
            if (it.hook) bodyHtml += `<div class="hook"><b>💡 الزتونة:</b> ${{esc(it.hook)}}</div>`;
            if (it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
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
            if (answered && it.correction) bodyHtml += `<div class="fix-note">${{esc(it.correction)}}</div>`;
          }}

          out.push(`
            <article class="q-card${{isSaved ? ' is-saved' : ''}}">
              <div class="q-head">
                <div class="badges">
                  <span class="num-pill">#${{it.num}}</span>
                  <span class="pill ${{badgeClass(it.badge_kind)}}">${{esc(it.prob_label)}}</span>
                  <span class="pill pill-muted">${{kindLabel}}</span>
                  ${{it.correction ? '<span class="pill pill-fix">تصحيح</span>' : ''}}
                </div>
                <button class="save-btn${{isSaved ? ' is-saved' : ''}}" type="button" data-save="${{it.uid}}">${{isSaved ? '✓ حفظته' : 'احفظه'}}</button>
              </div>
              <div class="src-line">${{esc(it.sources.join(' · '))}}</div>
              <div class="q-text">${{esc(it.text)}}</div>
              ${{bodyHtml}}
            </article>
          `);
        }}

        list.innerHTML = out.length ? out.join('') : '<div class="empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>';
        updateProgress();
      }}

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
      document.getElementById('searchInput').addEventListener('input', (e) => {{ state.q = e.target.value; render(); }});
      document.getElementById('openDrawer').addEventListener('click', () => setDrawer(true));
      document.getElementById('closeDrawer').addEventListener('click', () => setDrawer(false));
      document.getElementById('drawerScrim').addEventListener('click', () => setDrawer(false));
      document.getElementById('filtersStrip').addEventListener('click', (e) => {{
        const btn = e.target.closest('.sb-item');
        if (btn) selectFilter(btn.dataset.filter);
      }});
      document.getElementById('openBlueprint').addEventListener('click', () => selectFilter('blueprint'));
      document.getElementById('openCards').addEventListener('click', () => selectFilter('cards'));
      document.getElementById('openTrueRule').addEventListener('click', () => selectFilter('trueonly'));
      document.getElementById('openFixes').addEventListener('click', () => selectFilter('fixes'));
      document.getElementById('scrollTop').addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));
      document.getElementById('resetSaved').addEventListener('click', () => {{
        if (!confirm('متأكد تمسح كل علامات الحفظ؟')) return;
        state.saved = {{}};
        state.quiz = {{}};
        persist();
        render();
      }});

      document.getElementById('qList').addEventListener('click', (e) => {{
        const save = e.target.closest('[data-save]');
        if (save) {{
          const id = save.dataset.save;
          if (state.saved[id]) delete state.saved[id]; else state.saved[id] = 1;
          persist(); render(); return;
        }}
        const exp = e.target.closest('[data-exp]');
        if (exp) {{ expandedOpts[exp.dataset.exp] = !expandedOpts[exp.dataset.exp]; render(); return; }}
        const pick = e.target.closest('[data-pick]');
        if (pick) {{
          const parts = pick.dataset.pick.split(':');
          const id = parts[0];
          const idx = Number(parts[1]);
          const item = DATA.items.find(x => x.uid === id);
          const isFirst = state.quiz[id] === undefined && !state.wrongFirst[id];
          state.quiz[id] = idx;
          if (item) {{
            if (idx === item.correctIndex && isFirst) {{
              state.saved[id] = 1;
              persist();
            }} else if (idx !== item.correctIndex && isFirst) {{
              state.wrongFirst[id] = 1;
            }}
          }}
          render(); return;
        }}
        const qreset = e.target.closest('[data-quizreset]');
        if (qreset) {{ state.quiz = {{}}; state.wrongFirst = {{}}; render(); window.scrollTo({{ top: 0, behavior: 'smooth' }}); return; }}
        const cview = e.target.closest('[data-cview]');
        if (cview) {{ cardView = cview.dataset.cview; render(); return; }}
        const ccat = e.target.closest('[data-ccat]');
        if (ccat) {{ cardCat = ccat.dataset.ccat; cardIdx = 0; render(); return; }}
        const cshuf = e.target.closest('[data-cshuffle]');
        if (cshuf) {{
          for (let i = cardOrder.length - 1; i > 0; i--) {{
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = cardOrder[i]; cardOrder[i] = cardOrder[j]; cardOrder[j] = tmp;
          }}
          cardIdx = 0; render(); return;
        }}
        const cnav = e.target.closest('[data-cnav]');
        if (cnav) {{
          const delta = Number(cnav.dataset.cnav);
          const q = state.q.trim().toLowerCase();
          const poolLen = DATA.flashcards.filter(c => {{
            if (cardCat !== 'all' && c.cat !== cardCat) return false;
            if (q && !(`${{c.cat}} ${{c.q}} ${{c.ans.join(' ')}} ${{c.note}}`).toLowerCase().includes(q)) return false;
            return true;
          }}).length || 1;
          cardIdx = (cardIdx + delta + poolLen) % poolLen;
          render(); return;
        }}
        const cflip = e.target.closest('[data-cflip]');
        if (cflip) {{
          const id = cflip.dataset.cflip;
          flippedCard[id] = !flippedCard[id];
          const cardEl = document.querySelector(`.mc-scene[data-cflip="${{id}}"] .mc-card-3d`);
          if (cardEl) cardEl.classList.toggle('is-flipped', !!flippedCard[id]);
          else render();
          return;
        }}
      }});

      render();
    }})();
  </script>
</body>
</html>
"""


def main():
    items = build_raw_questions()
    true_list = build_true_list(items)
    stats = compute_stats(items, true_list)
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    html_out = render_html(items, true_list, stats)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_out)

    print(f'[OK] Generated {OUT_HTML} ({len(html_out)//1024} KB)')
    print('Stats:', json.dumps(stats, ensure_ascii=False))
    print('Top 10:', [(i['num'], i['uid'], i['kind'], i['freq'], i['prob_label']) for i in items[:10]])
    print('Corrections:', [(i['num'], i['uid']) for i in items if i['correction']])


if __name__ == '__main__':
    main()
