# -*- coding: utf-8 -*-
"""
Single source of truth for Therapeutic Exercises II (y3-therex2) Final Bank & PT 11 pages.

Sources audited & deduplicated (all verified from Telegram Web PDF.js / local slides / book):
  - PT11 Final Recall (Dec 24-26, 2025 — Ultradata PT11/6778, 54 comments + 18 photos)
  - PT10 Final Exam Questions & Notes (22p PDF, 43 Qs + 3 Match + 2 Written + Notes)
  - PT9 Final Recall (73p INDeed Team PDF)
  - PT8 Final Model B (1/1/2023 — 30 T/F + 38 dual-choice + 4 Match)
  - PT7 Final (2022 — 38 T/F + 38 dual-choice + 12 Match from Previous Finals 1)
  - PT12 Midterm (9/11/2026 — 10 MCQ + 10 T/F, Dr. Yasmeen)
  - 2021 Final (3/1/2021) & 2017 Final (27/12/2017) — selected non-duplicate high-yield items
  - Slide/Book ground truth: 01-06 lecture PDFs, Book Ch 4 (Piriformis), Ch 5 (MET), Ch 7 (Peripheral MWM),
    DOC-20261207-WA0027.pdf (SIJ), sacroiliac and Piriformis Muscle.pdf (72p), Core/McKenzie/Manipulation/Scoliosis summaries.
"""

TF_OPTS = ['True', 'False']


def q(uid, kind, text, options, correct, sources, topic, pt11=False, pt12=False,
      hook='', correction='', weight=0, src_count_override=None, is_new_pt11=False):
    return {
        'uid': uid,
        'kind': kind,            # 'mcq' | 'tf'
        'text': text.strip(),
        'options': list(options),
        'correctIndex': int(correct),
        'sources': list(sources),
        'topic': topic,          # 'posture' | 'maitland' | 'ribs' | 'mulligan' | 'manip' | 'kyphosis' | 'scoliosis' | 'core' | 'mckenzie' | 'sij' | 'piriformis' | 'balance'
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
        # TIER 1 — PT11 & PT10 VERBATIM CORE (DR. YASMEEN'S ACTIVE EXAM BANK)
        # =====================================================================
        q('mc_p11_rib_same', 'mcq',
          'In thoracic scoliosis, rotation of the thoracic vertebrae results in rib prominence (rib hump) on which side of the curve?',
          ['Same side (convex side)', 'Opposite side (concave side)', 'Both sides equally', 'Anterior sternum only'],
          0, ['PT11 (x2 Qs)', 'PT9 p72', 'Scoliosis p32'], 'scoliosis', pt11=True, is_new_pt11=True,
          hook='السؤال ده جه مرتين في PT11! الإجابة المعتمدة: SAME / Convex side. جسم الفقرة بيلف ناحية الـ convexity فبيزق الضلوع لورا ويعمل rib hump في نفس ناحية التحدّب.',
          correction='خطأ مشهور في السلايد (06-kyphosis-scoliosis p31): النص مكتوب فيه "opposite side" بالغلط، بينما رسمة السلايد اللي جنبها مباشرةً (p32) كاتبة بالنص: "rib pushed posteriorly — Convex side"! طلاب PT11 نبهوا إن الصح SAME.',
          weight=40, src_count_override=3),

        q('mc_p11_pigeon_flat', 'mcq',
          'When the chest wall develops, the cartilage that connects the ribs usually grows flat along the chest. This describes:',
          ['Pigeon chest (Pectus carinatum)', 'Barrel chest', 'Funnel chest (Pectus excavatum)'],
          0, ['PT11', 'Posture p51'], 'posture', pt11=True, is_new_pt11=True,
          hook='دي آخر سطرين حرفياً في تعريف Pectus carinatum (Pigeon / Keel chest) في سلايد Posture p51 — جت بالنص في PT11!',
          weight=35),

        q('mc_p10_keel', 'mcq',
          'Keel chest is:',
          ['Pectus excavatum', 'Pectus carinatum', 'Caved-in appearance of the anterior chest', 'Often associated with emphysema'],
          1, ['PT11', 'PT10 #5', 'PT9 p6/p30', 'PT8 #26'], 'posture', pt11=True,
          hook='Keel = Pigeon = Pectus carinatum (القص طالع لبرا). أما Funnel = Sunken = Pectus excavatum (داخل لجوه).',
          weight=30),

        q('mc_p10_sunken', 'mcq',
          'Sunken chest is:',
          ['Pectus carinatum', 'Pectus excavatum', 'Sternum is pushed outward instead of being flush against the chest', 'An increase in the anteroposterior diameter of the chest'],
          1, ['PT11', 'PT10 #7', 'PT9 p6/p30', 'PT8 #31', 'PT7 #12', '2017 #31'], 'posture', pt11=True,
          hook='Sunken = Funnel = Pectus excavatum (concave / caved-in anterior chest).',
          weight=28),

        q('mc_p11_key_posture', 'mcq',
          'The key to good posture is:',
          ['Line of gravity', 'Position of the spine', 'Pelvic floor tone', 'Foot arch height'],
          1, ['PT11', 'Posture p6'], 'posture', pt11=True, is_new_pt11=True,
          hook='أول جملة حرفياً في سلايد Posture Assessment (p6): "The key to good posture is the position of the spine."',
          weight=32),

        q('mc_p11_frs_l5', 'mcq',
          'A patient has FRS Rt lesion at L5. Which of the following is TRUE?',
          ['It is a neutral group lesion treated first by visceral release', 'It is a non-neutral monolytic lesion following Fryette\'s 2nd law (rotation occurs before side bending)', 'Side bending occurs opposite to the direction of rotation', 'Flexion, left rotation, and left side bending occur'],
          1, ['PT11 (x2)', 'PT12 Mid #6', 'Fryette p1'], 'ribs', pt11=True, is_new_pt11=True,
          hook='تحت L2 مفيش neutral lesion أصلاً لأن الـ sympathetic chain بيخلص عند L2! الـ FRS Rt = Flexion + Right Rotation + Right Side Bending → Non-neutral / monolytic → قانون Fryette التاني (rotation ثم side bending في نفس الاتجاه) → أول خط علاج Manipulation.',
          weight=36, src_count_override=3),

        q('mc_p11_ucs_exc', 'mcq',
          'Upper crossed syndrome includes all of the following EXCEPT:',
          ['Forward head posture', 'Rounded shoulders', 'Tightness of rhomboids major and minor', 'Weakness of middle and lower trapezius'],
          2, ['PT11', 'PT9 p22', 'Posture'], 'posture', pt11=True, is_new_pt11=True,
          hook='في Upper Crossed Syndrome الـ rhomboids والـ middle/lower trapezius والـ serratus anterior والـ deep neck flexors كلهم WEAK (overstretched)! اللي tight هما: Upper trap, Levator scapulae, Pectorals, Suboccipitals.',
          weight=34),

        q('mc_p11_desc_chain', 'mcq',
          'In the descending postural chain, femoral anteroversion and flat foot (pronation) are typically associated with:',
          ['Femoral retroversion and bow leg', 'External tibial torsion and knock knee (genu valgum)', 'Internal tibial torsion only', 'Supinated foot and high arch'],
          1, ['PT11', 'PT9 p29/p41', 'PT7 T/F #36'], 'posture', pt11=True, is_new_pt11=True,
          hook='احفظ المعادلة (اتعكست في PT11!): Flat foot (pronation) ↔ Knock knee (genu valgum) ↔ Femoral anteroversion + External tibial torsion. العكس: Pes cavus ↔ Bow leg (genu varum) ↔ Retroversion.',
          weight=30),

        q('mc_p11_outer_core', 'mcq',
          'The outer core muscles function primarily as:',
          ['Local postural stabilizers', 'Global dynamic stabilizers (torque & movement)', 'Segmental shear preventers only', 'Breathing regulators only'],
          1, ['PT11', 'Core p1'], 'core', pt11=True, is_new_pt11=True,
          hook='Inner core = Local postural (TVA, Multifidus, Pelvic floor, Diaphragm). Outer core = Global dynamic (Obliques, Rectus abdominis, Erector spinae, Gluteals, Lat dorsi).',
          weight=28),

        q('mc_p11_transient', 'mcq',
          'Which of the following is classified as a transient complication of spinal manipulation?',
          ['Cauda equina syndrome', 'Fracture', 'Fainting', 'Disc prolapse'],
          2, ['PT11', 'PT7 #13', 'Manipulation p17'], 'manip', pt11=True,
          hook='الـ Transient complications (ترجع بسرعة): Local pain, headache, tiredness, radiating pain, paresthesia, dizziness, nausea, hot skin, FAINTING.',
          weight=32),

        q('mc_p10_substantive', 'mcq',
          'Substantive reversible impairment of manipulation includes:',
          ['Cauda equina syndrome', 'Fainting', 'Paraesthesia', 'Fracture'],
          3, ['PT11', 'PT10 #35', 'PT8 #14', 'Manipulation p17'], 'manip', pt11=True,
          hook='الـ 3 مستويات في Manipulation p17: Serious non-reversible (Death, CVA, cord compression, cauda equina) | Substantive reversible (Disc herniation/prolapse, nerve root compression, FRACTURE) | Transient (Fainting, headache, dizziness, paraesthesia).',
          weight=30),

        q('mc_p10_cerv_fe', 'mcq',
          'Approximately 50% of flexion–extension motion in the cervical spine occurs at:',
          ['C1–C2 (atlas–axis) level', 'C6–C7 level', 'Occiput–C1 (atlas) level', 'C3–C4 level'],
          2, ['PT11', 'PT10 #25', 'PT9 p4', 'Maitland p13'], 'maitland', pt11=True,
          hook='Occiput–C1 (Atlanto-occipital = "Yes" joint) = 50% Flexion/Extension! C1–C2 (Atlanto-axial = "No" joint) = 50% Rotation!',
          weight=32),

        q('mc_p11_cerv_rot', 'mcq',
          'Approximately 50% of rotation motion in the cervical spine occurs at:',
          ['Occiput–C1 (atlas) level', 'C1–C2 (atlas–axis) level', 'C4–C5 level', 'C7–T1 level'],
          1, ['PT11', 'PT10 Notes p20', 'Maitland p13'], 'maitland', pt11=True, is_new_pt11=True,
          hook='افتكرها بحركة الراس: "Yes" (flex/ext) عند C0–C1 | "No" (rotation) عند C1–C2.',
          weight=30),

        q('mc_p10_piri_ir', 'mcq',
          'Passive internal rotation of thigh if painful gives positive sign for:',
          ['Sacroiliitis', 'Piriformis syndrome', 'Hip fusion', 'Lumbar disc bulge'],
          1, ['PT11', 'PT10 #1', 'Book Ch 4 p85'], 'piriformis', pt11=True,
          hook='اختبار Freiberg = Passive forceful internal rotation بيعمل stretch للـ piriformis فيوجع في نص الـ buttock. (والـ resisted ER برضه بيوجع!).',
          weight=28),

        q('mc_p10_pill', 'mcq',
          'The PILL response in Mulligan means:',
          ['Temporal result', 'Long lasting result', 'Functional movement', 'Pain overlapping'],
          1, ['PT11', 'PT10 #3', 'PT8 #23', 'PT12 Mid T/F #2'], 'mulligan', pt11=True,
          hook='PILL = Pain-free, Instant result, Long Lasting! عكس فخ PT12 Midterm T/F #2 (transient response = False).',
          weight=28),

        q('mc_p10_lld', 'mcq',
          'Leg length discrepancy can be the cause of the following EXCEPT:',
          ['Levo-scoliosis', 'Positive Rucklauf test', 'Apparent leg length', 'Pes cavus foot'],
          1, ['PT11', 'PT10 #4'], 'scoliosis', pt11=True,
          hook='الـ LLD بتعمل postural scoliosis و apparent leg length. الـ Rucklauf test بيقيس حركة/تثبيت الـ SIJ (direction & quality of dysfunction).',
          correction='ملاحظة من ملف PT10: الإجابة b محطوط عليها NOT SURE — راجع إن السياق في السؤال بيستبعد Rucklauf لأنه اختبار حركة SIJ وليس نتيجة LLD.',
          weight=22),

        q('mc_p10_fhp', 'mcq',
          'In forward head posture which of the following is true:',
          ['The line of gravity passes posterior to the head', 'The disc of cervical vertebra is bulged anteriorly', 'The head is translated posterior to the line of gravity', 'The cervical vertebrae are compressed anteriorly'],
          1, ['PT11', 'PT10 #6', 'PT9 p22'], 'posture', pt11=True,
          hook='الدكتورة أكدت إن الـ Line of Gravity ثابت (فـ A غلط لأن الـ LOG مش بيتحرك ورا الراس — الراس هي اللي بتعمل anterior translation). لو في الاختيارات "head is translated anterior to LOG" تبقى هي الصح، وهنا الإجابة B لأن الفقرات بتتضغط من ورا فالديسك بينتفخ لقدام.',
          correction='تعديل مهم حسب شرح الدكتورة وكويز المادة: اختيار A (LOG passes posterior) كان غلط في الكويز لأن الـ LOG ثابت والراس هي اللي بتتقدم قدامه. الصح هنا B (disc bulged anteriorly).',
          weight=25),

        q('mc_p10_scheuer', 'mcq',
          "Scheuermann's kyphosis:",
          ['Occurs due to fusion of many vertebrae together', 'Is a result of structural deformity', 'Progressively gets worse with time', 'Is the most common type of kyphosis'],
          1, ['PT11', 'PT10 #8', 'PT8 T/F #24', 'Kyphosis'], 'kyphosis', pt11=True,
          hook='الـ 3 أنواع: Postural = الأكثر شيوعاً (flexible) | Scheuermann\'s = STRUCTURAL (vertebral wedging، في المراهقة، مع scoliosis) | Congenital = fusion of vertebrae (الأقل شيوعاً).',
          weight=28),

        q('mc_p10_curves_exc', 'mcq',
          'According to spine curves, all the following are true EXCEPT:',
          ['Passive bracing without addition of physical therapy has no effect on thoracic spine', 'Postural faults can be used as guidelines for alterations in muscle and ligament length', 'If a patient with scoliosis is approaching skeletal maturity and deformity is less than 30°, exercise alone can be useful', 'The spine has two primary curves: cervical and lumbar, which are convex anteriorly'],
          3, ['PT11', 'PT10 #9', 'PT8 T/F #29', 'PT7 T/F #1/#35', 'PT9 p6'], 'posture', pt11=True,
          hook='الـ Primary curves (convex posteriorly) = Thoracic (dorsal) & Sacral! الـ Secondary curves (convex anteriorly) = Cervical & Lumbar! السؤال ده مجمّع 4 جمل امتحانات قديمة في سؤال واحد!',
          weight=32),

        q('mc_p10_lcs_unit', 'mcq',
          'Lumbar spine, sacrum, and ilium move as a unit all anterior or all posterior in:',
          ['Tight sacrotuberous ligament', 'Sacrum counternutation lesion', 'Lower cross syndrome', 'Tightness in long posterior SIJ ligament'],
          2, ['PT11', 'PT10 #10', 'PT9 p1', 'DOC-1207 p4'], 'sij', pt11=True,
          hook='متأكد 100% من تفريغ آخر محاضرة (DOC-20261207-WA0027 p4): العظام بتتحرك كوحدة واحدة في حالتين فقط: 1) Direct Trauma و 2) Muscle imbalance / Lower Crossed Syndrome (hyperlordosis أو flat back).',
          weight=28),

        q('mc_p10_tva_exc', 'mcq',
          'During training of Transverse Abdominis muscle, try to avoid the following EXCEPT:',
          ['Anterior pelvic tilting', 'Depression of the rib cage', 'Posterior tilting of the pelvis', 'Try to isolate and activate the muscle first'],
          3, ['PT11', 'PT10 #11', 'Core p3'], 'core', pt11=True,
          hook='في تمرين TVA بنمنع: bulging, rib depression, anterior/posterior pelvic tilt, breath holding. والصح إننا نعمل isolate & activate للعضلة الأول!',
          weight=28),

        q('mc_p10_fe_dom', 'mcq',
          'Flexion–extension dominance lesion which needs manipulation is common in:',
          ['Flare lesions in the pelvis', 'Lower thoracic region', 'Occiput', 'Atlas'],
          2, ['PT11', 'PT10 #12', 'PT8 #9', 'Manipulation p10'], 'manip', pt11=True,
          hook='متأكد 100% من سلايد Manipulation p10: Flexion–Extension dominance = Occiput, C7, mid-thoracic, sacrum/pelvis, spinal junctions! (Atlas = Rotation | Pelvic flare = Side bending!).',
          weight=30),

        q('mc_p10_mwm_neuro', 'mcq',
          'The neuro-physiological effects of MWM include:',
          ['Shift IVD fragments', 'Unlocking locked joints', 'Modulation of peripheral nociceptors', 'Increase proprioceptive feedback'],
          2, ['PT11', 'PT10 #13', 'PT8 #22/#37', 'PT9 p67'], 'mulligan', pt11=True,
          hook='فرق بين Mechanical (shift IVD, unlock locked joints, stretch adhesions, increase proprioceptive feedback) وبين Neuro-physiological (modulate peripheral nociceptors, gating mechanisms, stretch contracted muscles → relaxation, correct abnormal reflexes).',
          weight=30),

        q('mc_p10_fail_mull', 'mcq',
          'Failure to improve the comparable sign by Mulligan means:',
          ['The therapist has not found the correct spinal segment', 'The technique is not indicated', 'All choices are true', 'The therapist has not found the correct treatment plane'],
          2, ['PT11', 'PT10 #14', 'PT8 #21'], 'mulligan', pt11=True,
          hook='لو الـ comparable sign متحسنش فوراً مع Mulligan = يا إما مستوى غلط، يا إما treatment plane غلط، يا إما grade/force غلط، يا إما التقنية أصلاً not indicated!',
          weight=28),

        q('mc_p10_core_steps_exc', 'mcq',
          'In rehabilitation steps of the core, which is NOT true:',
          ['The final step is functional progression', 'The second step is strength and endurance of the core', 'The first step is learning how to isolate the core', 'The second step is motor skill learning'],
          3, ['PT11', 'PT10 #15', 'Core p3'], 'core', pt11=True,
          hook='ترتيب الـ 3 خطوات (Core p3): 1) Motor skill learning (isolation & activation) → 2) Strength & endurance → 3) Functional progression / integration.',
          weight=30),

        q('mc_p10_sacrotub', 'mcq',
          'Tightness in sacrotuberous and sacrospinous ligaments will cause:',
          ['Sacral nutation', 'Posterior innominate', 'Sacral counternutation lesion', 'Lower cross syndrome'],
          2, ['PT11', 'PT10 #16', 'PT7 #10/#23', 'PT9 p40/p72', 'DOC-1207 p3'], 'sij', pt11=True,
          hook='متأكد 100% من PT7 Q23 وتفريغ آخر محاضرة: الأربطة الخلفية (Sacrotuberous, Sacrospinous, Long Posterior SI) بتسحب الـ sacrum لورا = COUNTERNUTATION (+ lumbar flattening)! أول خط علاج: release للأربطة دي قبل ما تحرك الـ sacrum.',
          weight=32),

        q('mc_p10_core_top', 'mcq',
          'The top of the cylinder of core muscles is:',
          ['Multifidus', 'Pelvic floor muscles', 'Diaphragm', 'Transversus abdominis'],
          2, ['PT11', 'PT10 #17', 'Core p1'], 'core', pt11=True,
          hook='أسطوانة الـ Inner Core: فوق = Diaphragm | تحت = Pelvic floor | قدام وجنب = TVA | ورا = Multifidus.',
          weight=28),

        q('mc_p10_kyph_mck', 'mcq',
          'A case with thoracic kyphosis, which McKenzie classification is this case:',
          ['Postural', 'Dysfunction', 'Radiculopathy', 'Derangement'],
          0, ['PT11', 'PT10 #18'], 'mckenzie', pt11=True,
          hook='تأكيد د. ياسمين لـ PT12: الـ kyphosis والـ lordosis بيتصنّفوا تحت Postural syndrome في McKenzie.',
          correction='تعديل من د. ياسمين (PT12): ملف PT10 كان مختار d. Derangement بعلامة NOT SURE، والدكتورة أكدت إن الصح A. Postural.',
          weight=22),

        q('mc_p10_manip_mech_exc', 'mcq',
          'Manipulation includes all the following mechanical effects EXCEPT:',
          ['Manipulation of degenerated disc with tight ligaments', 'Gapping and stretching of adhesions', 'Slow gradual correction of posture', 'Small amplitude oscillation sudden thrust that decreases pain'],
          3, ['PT11', 'PT10 #19', 'Manipulation'], 'manip', pt11=True,
          hook='الـ Manipulation عبارة عن HVLA thrust (مش oscillation — الـ oscillation ده Maitland!).',
          weight=26),

        q('mc_p10_lcs_exc', 'mcq',
          'In lower cross syndrome, all the following are present EXCEPT:',
          ['Weak hamstring muscles', 'Flattening of lumbar vertebrae', 'Tight erector spinae muscles', 'Tight posterior longitudinal ligament'],
          1, ['PT11', 'PT10 #20', 'PT9 p39', 'PT8 #1/#6'], 'posture', pt11=True,
          hook='في LCS بيحصل HYPERLORDOSIS (مش flattening!) — و anterior pelvic tilt، tight iliopsoas/rectus femoris/erector spinae، weak abdominals/gluteals (+ stretch weakness في الـ hamstrings!).',
          correction='ملاحظة من نقاش PT12: في الـ classic LCS بيحصل hyperlordosis (فـ b هي الـ EXCEPT زي PT10)، لكن لو السؤال قصد السيناريو التاني اللي فيه lumbar flattening تبقى d (tight PLL) هي المستبعدة لأن الـ PLL مش بيتشد في الـ hyperlordosis.',
          weight=28),

        q('mc_p10_crocks', 'mcq',
          'The CROCKS principles include:',
          ['Overpressure', 'Repetitions', 'Contraindications (NO PILL)', 'All choices are true'],
          3, ['PT11', 'PT10 #21', 'PT8 #32'], 'mulligan', pt11=True,
          hook='CROCKS = Contraindications, Repetitions, Overpressure, Communication, Knowledge, Sustain/Skill/Sense.',
          weight=28),

        q('mc_p10_hip_diff', 'mcq',
          'To differentiate pain due to hip pathology, we should use:',
          ['Straight leg raise (Lasègue sign)', 'FAIR test', 'FABER test', 'Milgram sign'],
          2, ['PT11', 'PT10 #22', 'PT9 p16/p40', 'DOC-1207 p4'], 'sij', pt11=True,
          hook='فرق بين الـ 4: FABER (Patrick) = Hip أو SIJ (لو بدون تثبيت الحوض = Hip؛ مع تثبيت ASIS المعاكسة = SIJ) | SLR = Lumbar disc (<90°/70°) | FAIR = Piriformis | Mennel = SIJ.',
          weight=28),

        q('mc_p10_green_exc', 'mcq',
          'Green flags of Mulligan include the following EXCEPT:',
          ['Post-surgical conditions', 'TMJ pain', 'Pregnancy', 'Acute pain from injury'],
          2, ['PT11', 'PT10 #23', 'PT9 p28', 'Mulligan'], 'mulligan', pt11=True,
          hook='Pregnancy = Yellow Flag (عشان relaxin / ligamentous laxity)! باقي الاختيارات Green flags (تتشتغل بحذر عادي).',
          weight=26),

        q('mc_p10_yellow', 'mcq',
          'Yellow flags of Mulligan include:',
          ['Osteopenia', 'Myelopathy', 'Sacroiliitis', 'Osteoporosis'],
          0, ['PT11', 'PT10 #24', 'PT8 #35/#38', 'PT9 p65'], 'mulligan', pt11=True,
          hook='حسب جدول سلايدات Mulligan: الـ Yellow flags (relative CI) هي Joint hypermobility و Pregnancy و Osteopenia. أما Osteoporosis و Cervical myelopathy فدول Red flags (absolute CI) في Mulligan (بينما Osteoporosis بتبقى Relative في Manipulation).',
          correction='تعديل مهم: ملف PT10 كان مختار d. Osteoporosis خلطاً مع محاضرة Manipulation، لكن جدول سلايدات Mulligan حاطط Osteopenia في الـ Yellow flags (زي PT8 #38) وOsteoporosis في الـ Red flags.',
          weight=28),

        q('mc_p10_core_not', 'mcq',
          'In core muscle stabilization, which is NOT true:',
          ['Proper activation of the diaphragm draws breath deep into the belly', 'TVA is a thin, wide muscle that runs horizontally around the abdominal cavity', 'The first step of core training is functional progression', 'Inner core muscles are often neglected as they are not visible and have no aesthetic appearance'],
          2, ['PT11', 'PT10 #26', 'PT9 p4', 'Core'], 'core', pt11=True,
          hook='Functional progression هي الخطوة الأخيرة (التالتة)، مش الأولى! والجملة التالتة (inner core neglected لأنها غير مرئية) جات T/F في PT9 بالنص!',
          weight=28),

        q('mc_p10_malposture_true', 'mcq',
          'According to effect of mal-posture on muscle function, which is true:',
          ['Posture maintaining muscles contain more red muscle fibers which are fast contracting and not easily fatigued.', 'In pronounced intervertebral disc or sacroiliac lesions, the lean is usually towards the site of irritation.', 'Muscles that are chronically shortened lose sarcomeres over time, their length decreases, and their curve shifts to the right.', 'The closer a person\'s postural alignment lies to the center of all joint axes, the less gravitational stress on the supporting system.'],
          3, ['PT11', 'PT10 #27', 'PT9 p5/p61/p62', 'PT8 #8/#10/#17', 'PT7 #32'], 'posture', pt11=True,
          hook='كل الاختيارات التلاتة الغلط فخاخ قديمة مشهورة: red fibers = SLOW contracting (مش fast) | severe IVD/SIJ lean = AWAY from irritation (مش toward) | shortened muscle curve shifts LEFT (مش right)!',
          weight=34),

        q('mc_p10_mck_postural_tx', 'mcq',
          'In postural syndrome of McKenzie:',
          ['The onset can be sudden, with no known cause, or gradual over time.', 'Treatments involve specific movements that cause the pain to decrease, centralize and/or abolish.', 'The treatment includes patient education and correction of posture by improving posture.', 'Treatment includes repeated movements in the direction of the dysfunction or in the direction that causes pain.'],
          2, ['PT11', 'PT10 #28', 'McKenzie p2'], 'mckenzie', pt11=True,
          hook='Postural syndrome = ألم من وضع ثابت فقط (مافيش ألم بالحركة) → العلاج: education + posture correction + restore lumbar lordosis.',
          weight=28),

        q('mc_p10_mck_dys_pain', 'mcq',
          'In dysfunction syndrome of McKenzie:',
          ['The onset can be sudden, with no known cause, or gradual over time.', 'There is no pain with performing movement or activity.', 'The pain disappears when the patient is moved out of the static position.', 'The pain is always intermittent and arises at the end range of a restricted movement.'],
          3, ['PT11', 'PT10 #29', 'PT7 Match #47', 'McKenzie p2'], 'mckenzie', pt11=True,
          hook='Dysfunction = adaptive shortening/scarring (>8–12 أسبوع) → intermittent pain ONLY at end-range of restricted movement!',
          weight=28),

        q('mc_p10_mck_dys_tx', 'mcq',
          'In dysfunction syndrome of McKenzie (treatment):',
          ['The onset can be sudden, with no known cause, or gradual over time.', 'Treatment includes repeated movements in the direction of the dysfunction or in the direction that causes pain.', 'Treatments involve specific movements that cause the pain to decrease, centralize and/or abolish.', 'The treatment includes patient education and correction of posture by improving posture.'],
          1, ['PT11', 'PT10 #30', 'PT7 #15', 'McKenzie p2'], 'mckenzie', pt11=True,
          hook='في الـ Dysfunction بنحرك المريض في نفس اتجاه الـ dysfunction (toward the restriction/pain) عشان نعمل remodeling للنسيج! (فخ PT7 #15: opposite direction = FALSE).',
          weight=28),

        q('mc_p10_dir_pref', 'mcq',
          'Specific repeated movement or sustained position that causes a relevant improvement in symptoms is:',
          ['Dysfunction syndrome of McKenzie', 'Direction of preference', 'Peripheralization', 'Centralization'],
          1, ['PT11', 'PT10 #31', 'PT8 T/F #26', 'McKenzie p1'], 'mckenzie', pt11=True,
          hook='Direction of preference = الحركة اللي بتحسّن الأعراض (centralize/decrease/abolish). ده hallmark للـ Derangement!',
          weight=28),

        q('mc_p10_midline_gait', 'mcq',
          'When pain is in the midline of the spine, the following is true EXCEPT:',
          ['Gait pattern is fast and symmetrical.', 'The gait pattern is short stride.', 'The gait pattern is guarded.', 'There is restricted trunk rotation.'],
          0, ['PT11', 'PT10 #32', 'PT8 #13', 'PT9 p18', '2021 #13'], 'posture', pt11=True,
          hook='Midline / bilateral spinal pain gait = guarded, symmetrical, SLOW (مش fast!), short stride, restricted trunk rotation & pelvic tilt!',
          correction='ملاحظة من PT11 (`step_163_shot_4`): نفس السؤال جه، وواحدة من زميلاتنا ذكرت إن الدكتورة بدلت الهايلايت بنقطة: "trunk lean toward affected side in sacroiliac lesion" (الصح: severe disc/SIJ lean AWAY from affected side، أما mild/moderate lumbar = toward!).',
          weight=32),

        q('mc_p10_scol_nm_exc', 'mcq',
          'Neuromuscular causes of scoliosis include the following EXCEPT:',
          ['Hemivertebra', 'Apparent leg length discrepancy', 'Osteoma', 'Neurofibromatosis'],
          0, ['PT11', 'PT10 #33', 'PT8 #29', 'Scoliosis p37'], 'scoliosis', pt11=True,
          hook='Hemivertebra و wedge vertebra دول CONGENITAL vertebral defects (مش neuromuscular)! حسب خريطة السلايد p37 الـ neuromuscular تحته: neuropathy, myopathy, tumors (osteoma/neurofibroma), LLD.',
          weight=28),

        q('mc_p10_ribs_not', 'mcq',
          'According to rib movements, which is NOT true:',
          ['The combination of rib movements during forced inspiration increases both anteroposterior and transverse diameters.', 'When the upper ribs are elevated, the anteroposterior dimension of the thorax increases with greater excursion.', 'The vertical dimension (height) of the central part of the thoracic cavity increases during inspiration.', 'In bucket-handle motion, the middle part of the lower ribs moves laterally, increasing the vertical dimension.'],
          3, ['PT11', 'PT10 #34', 'PT8 T/F #4/#21/#27', 'PT12 Mid T/F #3'], 'ribs', pt11=True,
          hook='Pump-handle (upper ribs) → ↑ AP diameter | Bucket-handle (lower ribs) → ↑ TRANSVERSE diameter (مش vertical!) | Diaphragm → ↑ Vertical dimension.',
          weight=30),

        q('mc_p10_struct_scol_exc', 'mcq',
          'Characteristics of structural scoliosis include the following EXCEPT:',
          ['Always accompanied by fixed vertebral rotation', 'The deformity is secondary to some condition outside the spine', 'Its types may include osteopathic, neuropathic, and myopathic', 'Deformity is fixed and does not disappear with change in posture'],
          1, ['PT11', 'PT10 #36', 'Scoliosis p38/p40'], 'scoliosis', pt11=True,
          hook='"Secondary to some condition outside the spine" (و بتختفي لما يقعد) ده تعريف Postural / Functional scoliosis، مش Structural!',
          weight=28),

        q('mc_p10_mck_post_no_move', 'mcq',
          'In postural syndrome of McKenzie there is:',
          ['The symptoms must be present for 8–12 weeks, allowing time for tissues to deform', 'There is no pain with performing movement or activity', 'The pain is always intermittent and arises at the end range of a restricted movement', 'Pain results from mechanical deformation of structurally impaired tissues such as scar tissue'],
          1, ['PT11', 'PT10 #37', 'McKenzie p2'], 'mckenzie', pt11=True,
          hook='مفيش ألم أثناء الحركة (normal soft tissue)، الألم بس من sustained end-range static posture وبيختفي أول ما يتحرك! (8–12 أسبوع = Dysfunction).',
          weight=28),

        q('mc_p10_breathing_exc', 'mcq',
          'All of the following cause difficulty of breathing EXCEPT:',
          ['Barrel chest', 'Kyphosis (Hunch back or slouched posture)', 'Scoliosis', 'Pectus excavatum'],
          0, ['PT11', 'PT10 #38', 'PT9 p13/p38'], 'ribs', pt11=True,
          hook='الـ Kyphosis و Scoliosis و Pectus excavatum تشوهات هيكلية بتضيق القفص الصدري وتعمل difficulty of breathing.',
          correction='تنبيه من PT10 و PT9: ملف PT10 حط Barrel chest كـ EXCEPT (لأنه ناتج عن emphysema مش سبب هيكلي ضاغط)، مع علامة NOT SURE! لكن طبياً الـ barrel chest / emphysema مرتبط بصعوبة التنفس (في PT9 p38 جه سؤال: Difficulty in breathing is a result of: Barrel or hunch back!). ركّز على سياق السؤال لو جه في الامتحان.',
          weight=22),

        q('mc_p10_acute_disc', 'mcq',
          'Best treatment for acute disc bulge:',
          ['McKenzie', 'Mulligan', 'Maitland'],
          0, ['PT11', 'PT10 #39'], 'mckenzie', pt11=True,
          hook='في الـ Acute disc bulge (Derangement syndrome): McKenzie هو الاختيار الأفضل (centralization بـ repeated extension حسب الـ directional preference). الـ Manipulation والـ Maitland القوي contraindicated في الـ acute disc!',
          weight=24),

        q('mc_p10_cent_exc', 'mcq',
          'Centralization in lumbar radiculopathy occurs in all EXCEPT:',
          ['FABER Test Positive', 'Lasègue sign Positive', 'Derangement McKenzie'],
          0, ['PT11', 'PT10 #40'], 'mckenzie', pt11=True,
          hook='FABER test = Hip / SIJ pathology (ملوش علاقة بالـ lumbar radiculopathy)!',
          correction='ملاحظة من تعليق PT11 (`step_163_shot_6`): جنب Lasègue مكتوب في الامتحان "below 90° flexion" عشان كده الطالب لخبط بينها وبين >90° (SIJ)! افتكر: SLR < 70°–90° = Lumbar disc radiculopathy | SLR > 90° = SIJ | FABER = Hip / SIJ.',
          weight=24),

        q('mc_p10_cong_kyph', 'mcq',
          'Kyphosis due to fusion of vertebrae is:',
          ['Postural kyphosis', "Scheuermann's kyphosis", 'Congenital kyphosis', 'Senile kyphosis'],
          2, ['PT11', 'PT10 #41', 'Kyphosis'], 'kyphosis', pt11=True,
          hook='Fusion of vertebrae (malformation من الولادة) = Congenital kyphosis (الأقل شيوعاً!).',
          weight=26),

        q('mc_p10_most_kyph', 'mcq',
          'The most common type of kyphosis is:',
          ['Postural kyphosis', "Scheuermann's kyphosis", 'Congenital kyphosis', 'Traumatic kyphosis'],
          0, ['PT11', 'PT10 #42', 'PT12 Mid #7', 'Kyphosis'], 'kyphosis', pt11=True,
          hook='Postural kyphosis = Most common (adolescence, girls > boys, flexible/reversible)!',
          weight=26),

        q('mc_p10_rib_prom_cause', 'mcq',
          'Rib prominence (rib hump) in scoliosis occurs due to:',
          ['Thoracic vertebral rotation', 'Lumbar flexion only', 'Weak abdominals', 'Tight hamstrings'],
          0, ['PT11', 'PT10 #43', 'Scoliosis p31/p32'], 'scoliosis', pt11=True,
          hook='Thoracic vertebral rotation بتدفع الضلوع الخلفية على نفس ناحية التحدّب (Convex / Same side)!',
          weight=26),

        q('mc_p10_sij_not', 'mcq',
          'According to SIJ assessment which of the following is NOT true:',
          ['Positive SIJ compression test indicates there is sacroiliitis', 'Sacroiliac joint syndrome is a controversial diagnosis, therefore pain and injury to the sacroiliac joint is commonly overlooked', 'If visceral inhibition test is positive, that indicates SIJ is the primary line of treatment', 'Rucklauf test determines the direction of SIJ dysfunction'],
          2, ['PT10 #2', 'PT9 p40/p59', 'SIJ.pdf p1'], 'sij', pt11=False,
          hook='لو الـ visceral inhibition test إيجابي يبقى المشكلة الأساسية في الـ VISCERA (الأحشاء)، مش الـ SIJ! بينما: Compression test = sacroiliitis (a)، Controversial diagnosis = نص السلايد p14 (b)، Rucklauf = direction & quality of dysfunction نص SIJ.pdf p1 (d).',
          weight=28),

        q('mc_p11_heel_ext', 'mcq',
          'Failure of the knee to fully extend during heel strike is a sign of:',
          ['Weak hamstrings', 'Weak quadriceps or knee flexion fusion', 'Heel spur or blister', 'Tight gastrocnemius'],
          1, ['PT11', 'PT10 Notes p12', 'PT8 T/F #14', 'PT7 #3', 'PT9 p4', 'PT12 Mid T/F #10'], 'posture', pt11=True, is_new_pt11=True,
          hook='الـ 3 أسئلة بتوع Heel Strike اللي اتكرروا في كل الدفعات (PT7/8/9/10/11/12): 1) Inability to heel strike = heel spur / bursitis / blister | 2) Failure of full knee ext = weak quads OR knee flexion fusion | 3) Painful heel strike + knee hyperextension = weak hamstrings!',
          weight=34, src_count_override=5),

        q('mc_p11_heel_hyper', 'mcq',
          'A painful heel strike, usually associated with knee hyperextension, is a frequent sign of:',
          ['Weak quadriceps', 'Weak hamstrings', 'Heel spur or blister', 'Plantar fasciitis'],
          1, ['PT11', 'PT10 Notes p12', 'PT7 T/F #3', 'PT9 p4', '2021 #11'], 'posture', pt11=True, is_new_pt11=True,
          hook='افتكرها بالـ mechanics: الـ hamstrings هي اللي بتفرمل الـ knee extension قبل الـ heel strike — لو ضعيفة الركبة تعمل hyperextension (genu recurvatum) وتوجع!',
          weight=30, src_count_override=4),

        q('mc_p11_heel_runner', 'mcq',
          'Runners who run with a heel strike pattern get:',
          ['More strain at the knee and less at the ankle', 'More strain at the ankle and less at the knee', 'Equal strain on hip and ankle', 'Zero shock absorption'],
          0, ['PT11', 'PT10 Notes p12', 'PT8 T/F #5', 'PT9 p4/p35', '2021 #12'], 'posture', pt11=True, is_new_pt11=True,
          hook='Heel strike = ↑ Knee strain, ↓ Ankle strain. Mid-foot / Forefoot strike = ↑ Ankle/calf/arch strain, ↓ Knee strain!',
          weight=30, src_count_override=4),

        # =====================================================================
        # TIER 2 — PT12 MIDTERM (NOV 9, 2026) — DR. YASMEEN'S LATEST EXAM PAPER!
        # =====================================================================
        q('mc_p12_flat_foot', 'mcq',
          'Flat foot deformity includes:',
          ['Adducted calcaneus', 'Tight foot invertor', 'Tight dorsiflexor', 'Exaggerated foot arch'],
          2, ['PT12 Mid #1'], 'posture', pt12=True,
          hook='حسب ورقة إجابة PT12 Midterm: c. Tight dorsiflexor (وفي الـ flat foot برضه بيحصل pronation + everted/abducted calcaneus + dropped arch).',
          weight=20),

        q('mc_p12_pars_tx', 'mcq',
          'First line of treatment of pars interarticularis fracture (after 1 month bracing) is:',
          ['Mulligan SNAGs for L4', 'Maitland PAIVM over L4', 'Core muscle stabilization of lumbar spine', 'Posture correction exercises for lumbar region'],
          2, ['PT12 Mid #2', 'PT7 T/F #38'], 'core', pt12=True,
          hook='Pars interarticularis fracture (spondylolysis / instability) = contraindication للـ manipulation والـ segmental mobilization! العلاج الأساسي: Core stabilization.',
          weight=26),

        q('mc_p12_iliacus_exc', 'mcq',
          'Tightness in both iliacus will cause the following EXCEPT:',
          ['Hyperlordosis in lumbar spine', 'Stretch weakness in hamstring', 'Stretch weakness in abdominal muscles', 'Psoas major muscle tightness'],
          3, ['PT12 Mid #3'], 'posture', pt12=True,
          hook='حسب نموذج حل PT12 Midterm: د. ياسمين اعتمدت إن شد الـ iliacus يسبّب ميكانيكياً hyperlordosis + stretch weakness للـ hamstrings والـ abdominals (مش سبب لـ tightness الـ psoas major وإن كانتا تشدّان معاً).',
          correction='ملاحظة مراجعة: تشريحياً الـ iliacus والـ psoas major بيشتغلوا معاً كـ iliopsoas وبيكونوا tight معاً في Lower Crossed Syndrome، لذا الحل d هنا على أساس أنها ليست نتيجة ميكانيكية لشد الـ iliacus.',
          weight=18),

        q('mc_p12_kyph_exc', 'mcq',
          'In kyphosis there is the following EXCEPT:',
          ['Flexion lesion in thoracic vertebra', 'Stretch weakness in middle trapezius', 'Compression in costochondral joints of sternum', 'Weakness in diaphragm'],
          3, ['PT12 Mid #4'], 'kyphosis', pt12=True,
          hook='في الـ Kyphosis (expiration lesion): الـ diaphragm بيكون ASCENDING و SHORTENED (يحتاج release) — مش weak! الـ weak diaphragm ده في الـ Barrel chest (inhalation lesion)!',
          weight=28),

        q('mc_p12_breath_case', 'mcq',
          'In a kyphosis patient (with no rib fracture or barrel chest), difficulty in breathing is due to:',
          ['Rib fracture', 'Tight interscapular muscles', 'Barrel chest', 'Weakness in thoracic extensor muscles'],
          3, ['PT12 Mid #5'], 'kyphosis', pt12=True,
          hook='الـ Thoracic extensors ضعيفة والـ spine مائل للـ flexion → القفص الصدري بينضغط وما بيتمددش كويس.',
          weight=20),

        q('mc_p12_kyph_xray_exc', 'mcq',
          'In kyphosis, all is true EXCEPT:',
          ['It is diagnosed with AP view X-ray', 'Postural kyphosis is the most common type', 'When the angle exceeds 40° it is supposed that it is a deformity', 'It is more common in women than men and increases with adolescence'],
          0, ['PT12 Mid #7', 'Kyphosis p13'], 'kyphosis', pt12=True,
          hook='Kyphosis & Lordosis بيتشافوا في الـ LATERAL (sagittal) view! أما Scoliosis بيتشاف في الـ PA / AP (coronal) view!',
          weight=28),

        q('mc_p12_trans_exc', 'mcq',
          'Transient reversible effect of manipulation includes the following EXCEPT:',
          ['Death', 'Disc bulge', 'Headache', 'Vomiting'],
          0, ['PT12 Mid #8', 'Manipulation p17'], 'manip', pt12=True,
          hook='Death = Serious NON-reversible impairment! (ولاحظ إن Disc bulge = Substantive reversible — لكن ورقة PT12 اختارت Death لأنه الأوضح والأخطر كـ non-reversible).',
          correction='ملاحظة دقة علمية: في سلايد Manipulation p17، الـ Death تحت Serious non-reversible، والـ Disc bulge تحت Substantive reversible — يعني الاتنين مش transient، لكن في سؤال PT12 Midterm الإجابة المظلّلة هي (a. Death).',
          weight=20),

        q('mc_p12_volleyball_exc', 'mcq',
          'Common injuries that occur during volleyball playing include the following EXCEPT:',
          ['Compressed ankle sprain lesion', 'Rotator cuff inflammation', 'Lumbar spine disc bulge', 'Hip joint labrum tear'],
          3, ['PT12 Mid #9'], 'posture', pt12=True,
          hook='من ورقة PT12 Midterm: إصابات الـ volleyball الأساسية: ankle sprain, rotator cuff inflammation, lumbar disc bulge (و spinal asymmetry).',
          weight=16),

        q('mc_p12_pain_mem', 'mcq',
          'Pain memory is one of the ______ Mulligan theories:',
          ['Neurological', 'Mechanical', 'Habituation', 'Nutritional'],
          2, ['PT12 Mid #10', 'PT11 Match #3'], 'mulligan', pt12=True,
          hook='Theory of Extinction and Habituation: الألم يُعتبر "aversive memory" والتعرض للحركة المؤلمة بدون خطر بيمسح الذاكرة السيئة دي!',
          weight=26),

        # =====================================================================
        # TIER 3 — PT8 (2023), PT7 (2022) & PT9 (2024) HIGH-YIELD MCQs
        # (Exact dual-statement A/B/Both/Neither & standard MCQs!)
        # =====================================================================
        q('mc_p9_pain_active_pass', 'mcq',
          'Pain with active muscle contraction and passive stretch indicates:',
          ['Nerve entrapment', 'CNS interruption', 'Both are true', 'Both are false'],
          3, ['PT9 p12'], 'maitland',
          hook='ألم مع active contraction + passive stretch = Muscle strain / lesion (contractile tissue)! لا nerve entrapment ولا CNS interruption.',
          weight=22),

        q('mc_p9_t8_rule3', 'mcq',
          'According to the thoracic Rule of Threes, the transverse process of T8 lies at the level of:',
          ['Same level as the spinous process of T7 (one level above SP of T8)', 'Half level above the spinous process of T7', 'Same level as the spinous process of T8', 'One level below the spinous process of T9'],
          0, ['PT9 p34', 'Thoracic Rule of Threes'], 'ribs',
          hook='Rule of Threes للـ Thoracic: T1–3 (same SP) | T4–6 (½ level below) | T7–9 (FULL level below — يعني TP بتاع T8 قصاد SP بتاع T7!) | T10 (full level below) | T11 (½) | T12 (same).',
          correction='تصحيح صياغة الاختيار A: حسب Rule of Threes لـ T7–T9 (full level below)، الـ TP بتاع T8 بيكون قصاد SP بتاع T7 (يعني أعلى بفقرة من SP بتاع T8).',
          weight=22),

        q('mc_p9_barrel_cause', 'mcq',
          'Barrel chest may be caused by:',
          ['Emphysema', 'Arthritis stiffening the ribs in expanded position', 'Both a and b', 'Neither a nor b'],
          2, ['PT9 p6/p24/p37/p58', 'Posture p52'], 'ribs',
          hook='مذكورة بالنص في Posture p52: BOTH emphysema AND arthritis (ribs fixed in their most expanded position)!',
          weight=26),

        q('mc_p9_elderly_fall', 'mcq',
          'Common risk factors for falls in the elderly include:',
          ['Cognitive impairment (or arthritis)', 'Heart diseases (or depression)', 'Both are true', 'Both are false'],
          2, ['PT9 p7/p32', 'PT8 #8'], 'balance',
          hook='في PT8 #8 (Arthritis + Depression = BOTH) وفي PT9 p7 (Cognitive impairment + Heart diseases = BOTH)!',
          weight=22),

        q('mc_p9_pelvic_floor_nut', 'mcq',
          'Tightness in the pelvic floor muscles tends to cause:',
          ['Sacral nutation', 'Sacral counternutation', 'Anterior pelvic tilt', 'Out-flare of ilium'],
          1, ['PT9 p4/p17/p40/p72'], 'sij',
          hook='الـ Pelvic floor بيمسك في طرف الـ sacrum/coccyx من تحت ورا — لما يقصر يسحب الـ apex لقدام والـ base لورا = COUNTERNUTATION!',
          correction='ملاحظة مهمة من PT9: صفحة 72 كاتبة "Pelvic floor do nutation" وصفحة 17 و 4 بتسأل عنها. ميكانيكياً (الـ base vs apex): الـ pelvic floor (levator ani/coccygeus) بيسحب الـ apex anteriorly → فيعمل COUNTERNUTATION للـ sacral base (posteriorly/superiorly)!',
          weight=20),

        q('mc_p9_sft_sit', 'mcq',
          'If the flexion test is more positive during sitting (Seated Flexion Test) than standing, this indicates:',
          ['Iliosacral (iliac) dysfunction', 'Sacroiliac (sacral) dysfunction', 'Hamstring tightness only', 'Hip joint osteoarthritis'],
          1, ['PT9 p1/p51', 'PT7 #5', 'DOC-1207 p4'], 'sij',
          hook='Standing Flexion Test أكثر إيجابية = Iliac (Iliosacral) origin. Seated Flexion Test أكثر إيجابية = Sacral (Sacroiliac) origin! ولو +ve واقف و -ve قاعد = Hamstring tightness (false positive).',
          weight=26),

        q('mc_p9_uc_tx', 'mcq',
          'In treatment of Upper Crossed Syndrome, we should:',
          ['Release suboccipital muscles', 'Apply MET to middle and lower trapezius (weak muscles)', 'Both are true', 'Only a is true'],
          3, ['PT9 p6/p48/p63'], 'posture',
          hook='الـ Suboccipitals TIGHT → نعملهم release/stretch! أما الـ Middle & Lower trapezius WEAK → نعملهم strengthening (مش MET lengthening/PIR اللي بيتعمل للـ tight muscles)!',
          weight=24),

        q('mc_p9_kyph_apex', 'mcq',
          'Which statement is correct regarding spinal curve apexes?',
          ['Kyphosis apex is anterior; lordosis apex is posterior', 'Kyphosis apex is posterior; lordosis apex is anterior', 'Both apexes are posterior', 'Both apexes are lateral'],
          1, ['PT9 p31/p61', 'Kyphosis p2'], 'kyphosis',
          hook='Kyphosis = Apex POSTERIOR (convex posteriorly). Lordosis = Apex ANTERIOR (convex anteriorly).',
          weight=24),

        q('mc_p9_kyph_age_peak', 'mcq',
          'The greatest change in the angle of kyphosis occurs among:',
          ['Men aged 30 to 39 years', 'Women aged 50 to 59 years', 'Girls aged 10 to 15 years', 'Men aged 70 to 79 years'],
          1, ['PT9 p71', 'Kyphosis p10'], 'kyphosis',
          hook='فرّق بدقة من سلايد Kyphosis p10: "Level of kyphosis increases with age, often after the age of 40" | "GREATEST change in angle = women age 50 to 59 years" | "Prevalence 20–40% in ≥60 yrs" | "Increases ~9° per decade"!',
          weight=28),

        q('mc_p8_c2_lcs', 'mcq',
          'In Lower Crossed Syndrome: (a) There is compression of the lumbar vertebra posterior. (b) There is inhibited iliacus muscle.',
          ['A (1st choice true only)', 'B (2nd choice true only)', 'C (Both choices true)', 'D (Both choices false)'],
          0, ['PT8 #1', 'PT9 p39'], 'posture',
          hook='(a) صح: في hyperlordosis الفقرات القطنية بتتضغط من ورا (facets!). (b) غلط: الـ iliacus TIGHT (مش inhibited)!',
          weight=22),

        q('mc_p8_c2_slr_disc', 'mcq',
          'Radiation in the right thigh caused by lumbar spine (disc) can be diagnosed with:',
          ['A. FABER test', 'B. Lasègue sign (SLR)', 'C. Both choices true', 'D. Both choices false'],
          1, ['PT8 #2', 'PT7 #19'], 'sij',
          hook='Lasègue (SLR) = Lumbar disc radiculopathy! (FABER = Hip / SIJ).',
          weight=24),

        q('mc_p8_c2_scol_side', 'mcq',
          'In acute L4–L5 disc bulge with limitation of RIGHT lumbar side bending causing scoliosis, the scoliosis is:',
          ['A. Right scoliosis', 'B. Left scoliosis', 'C. Both choices true', 'D. Both choices false'],
          0, ['PT8 #3'], 'scoliosis',
          hook='حسب نموذج إجابة PT8 #3: a. Right scoliosis (ومكتوب ملحوظة إن التحدّب ناحية اليمين والـ left side bending محدودة أو العكس حسب موضع الـ disc).',
          correction='ملاحظة: في صورة PT8 #3 مكتوب تعليق طالب بجانبه عن left side bending vs right scoliosis، بينما الهايلايت الرسمي على (a. Right scoliosis).',
          weight=18),

        q('mc_p8_c2_piri_fair', 'mcq',
          'Radiculopathy in the right thigh due to piriformis syndrome can be diagnosed with:',
          ['A. Mennel test', 'B. FAIR test', 'C. Both choices true', 'D. Both choices false'],
          1, ['PT8 #4'], 'piriformis',
          hook='FAIR test (Flexion, ADduction, Internal Rotation) = Piriformis syndrome! Mennel test = SIJ dysfunction!',
          weight=24),

        q('mc_p8_c2_mck_rad', 'mcq',
          'According to McKenzie approach, radiation in the right thigh can be classified as:',
          ['A. Structural syndrome', 'B. Derangement syndrome', 'C. Both choices true', 'D. Both choices false'],
          1, ['PT8 #5', 'PT9 p10/p16/p25'], 'mckenzie',
          hook='مفيش حاجة اسمها "Structural syndrome" في McKenzie (الـ 3 هما: Postural, Dysfunction, Derangement)! والإشعاع/الـ disc radiculopathy = Derangement syndrome.',
          weight=24),

        q('mc_p8_c2_lcs_si', 'mcq',
          'In Lower Crossed Syndrome: (a) Sacrum will be in nutation lesion. (b) Ilium will be in anterior innominate lesion.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT8 #6'], 'sij',
          hook='في LCS مع anterior pelvic tilt: الـ sacrum بيعمل nutation والـ ilium بيكون في anterior innominate!',
          weight=22),

        q('mc_p8_c2_sacrotub_d', 'mcq',
          'Tightness in sacrotuberous and sacrospinous ligament will cause: (a) Sacrum nutation. (b) Posterior ilium innominate.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT8 #7', 'PT7 #10'], 'sij',
          hook='الاتنين غلط! الأربطة الخلفية دي بتسبب Sacral COUNTERNUTATION (مش nutation) مع lumbar flattening.',
          weight=24),

        q('mc_p8_scol_tx', 'mcq',
          'In right scoliosis, treatment includes: (a) Strength for muscles on the right side. (b) Stretch to muscles of the left side.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT8 #10'], 'scoliosis',
          hook='في Right scoliosis (convex RIGHT, concave LEFT): عضلات الناحية الـ RIGHT (convex) مشدودة بالاستطالة وضعيفة → STRENGTHEN! عضلات الناحية الـ LEFT (concave) قصيرة → STRETCH!',
          weight=24),

        q('mc_p8_comp_sign', 'mcq',
          'The comparable signs as described by Maitland include: (a) Pain associated with movement. (b) Pain associated with specific movement.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT8 #11'], 'maitland',
          hook='الـ comparable sign في Maitland = الحركة المحددة (أو الوضع) اللي بتطلع أعراض المريض وتستخدم للـ reassessment.',
          weight=20),

        q('mc_p8_hip_strat', 'mcq',
          'Hip strategy is: (a) Response to slow midline displacement. (b) Surface is broad and stable enough to allow pressure against it.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT8 #12', 'PT7 T/F #13 & Match #46'], 'balance',
          hook='الاتنين تعريفات Ankle strategy! أما Hip strategy = surface is too NARROW or UNSTABLE / large or fast displacement!',
          weight=26),

        q('mc_p8_gap_know', 'mcq',
          'All thrusting procedures result in gapping of the joint, requiring the operator to know: (a) Anatomic joint contour. (b) Movement possible at that articulation.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT8 #15', 'Manipulation p4'], 'manip',
          hook='مذكورة بالنص تحت Joint Gapping في Principles of Manipulation!',
          weight=20),

        q('mc_p8_dyn_bal', 'mcq',
          'Dynamic balance test includes: (a) Five-time sit-to-stand test. (b) Stork stand test.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT8 #16'], 'balance',
          hook='Five-time sit-to-stand = dynamic balance/functional strength. Stork stand test (single-leg stance) = static balance!',
          weight=20),

        q('mc_p8_power_lord', 'mcq',
          'In power athletes: (a) Lordosis is common. (b) Kyphosis is common.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT8 #18', 'PT9 p11/p42/p50', 'PT10 Notes p13'], 'posture',
          hook='Power athletes = Lordosis (بسبب قوة الـ quads → anterior pelvic tilt)! Cyclists / Swimmers = Thoracic kyphosis! Volleyball = Spinal asymmetry!',
          weight=26),

        q('mc_p8_mull_adv', 'mcq',
          'Advantages of Mulligan approach include: (a) Produce immediate and sustained gain in pain-free function. (b) It is mobilization combined with active or passive physiological movement.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT8 #27'], 'mulligan',
          hook='الاتنين صح! MWM = sustained accessory glide + active/passive physiological movement → immediate & sustained pain-free gain.',
          weight=20),

        q('mc_p8_manip_abs', 'mcq',
          'Absolute contraindications of manipulation include: (a) Vertebrobasilar artery insufficiency. (b) Disc herniation or prolapse.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT8 #28', 'Manipulation p18-19'], 'manip',
          hook='VBI = ABSOLUTE contraindication! Disc herniation/prolapse = RELATIVE contraindication (وموجود أيضاً في substantive reversible complications).',
          weight=24),

        q('mc_p8_scol_unlevel', 'mcq',
          'Scoliosis with unlevel pelvis occurs due to: (a) True leg length discrepancy. (b) Apparent leg length discrepancy.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          1, ['PT8 #34', 'PT9 p49'], 'scoliosis',
          hook='في PT8 #34 و PT9 p49: المعتمد Apparent leg length discrepancy! (بسبب pelvic obliquity / postural tilt).',
          correction='ملاحظة مراجعة: سريرياً كلٌّ من True و Apparent LLD يسببان unlevel pelvis (postural scoliosis) — لكن مفتاح PT8 #34 و PT9 p49 اعتمد b. Apparent leg length discrepancy.',
          weight=20),

        q('mc_p8_cobb_kyph', 'mcq',
          "Cobb's angle above: (a) 10° indicates patient is scoliotic. (b) 40° indicates patient is kyphotic.",
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT8 #36', 'PT9 p7/p19', 'Kyphosis p13', 'Scoliosis p5'], 'scoliosis',
          hook='الاتنين صح! Scoliosis = Cobb > 10° (AP/PA view). Hyperkyphosis = > 40° (Lateral view). (أما PT9 p7 فكان فخ "on scoliometer measurement" = FALSE لأن ده على X-ray!).',
          correction='ملاحظة من ورقة PT8 #36: الهايلايت الأزرق محطوط على (b) فقط بالغلط، بينما (a) صحيحة أيضاً (Cobb > 10° = scoliotic) — فالإجابة الدقيقة C (Both)!',
          weight=28),

        q('mc_p8_manip_rel', 'mcq',
          'Relative contraindications of manipulation include: (a) Osteomalacia. (b) Rheumatoid arthritis.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT8 #33', 'Manipulation p18'], 'manip',
          hook='الاتنين ABSOLUTE contraindications (bone weakening: osteomalacia = metabolic, severe RA = inflammatory)! المكتوب في PT8 خط اليد D.',
          weight=24),

        q('mc_p8_mull_rel', 'mcq',
          'Relative contraindication of Mulligan mobilization includes: (a) Cervical myelopathy. (b) Osteopenia.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          1, ['PT8 #38'], 'mulligan',
          hook='Cervical myelopathy = ABSOLUTE contraindication (Red flag)! Osteopenia = Relative precaution (Yellow flag).',
          weight=22),

        q('mc_p8_dextro', 'mcq',
          'Convexity to the right side indicates:',
          ['A. Dextroscoliosis', 'B. Levoscoliosis', 'C. Kyphoscoliosis', 'D. Postural lordosis'],
          0, ['PT8 #24', 'PT9 p10/p31', 'Scoliosis p29'], 'scoliosis',
          hook='Dextro = RIGHT convexity! Levo = LEFT convexity! (بتتسمى بالـ convexity/apex).',
          weight=24),

        q('mc_p7_capsule', 'mcq',
          'The outer layer of joint capsule is: (a) Dense. (b) Collagenous.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT7 #1'], 'maitland',
          hook='Fibrous (outer) layer of joint capsule = dense collagenous connective tissue.',
          weight=16),

        q('mc_p7_cerv_sup_facet', 'mcq',
          'Superior facets (concave) in cervical spine face:',
          ['A. Upward', 'B. Backward', 'C. Both upward & backward (and laterally)', 'D. Anteriorly & downward'],
          2, ['PT7 #2', '2021 #22', '2017 #14', 'Maitland p12'], 'maitland',
          hook='تأكيد د. ياسمين (PT12): الـ Cervical والـ Thoracic زي بعض — Superior pillar = cranial (upward), posterior (backward), LATERAL | Inferior pillar = caudal, anterior, MEDIAL. أما الـ Lumbar: Superior = medial و Inferior = lateral.',
          correction='ملاحظة من ورقة PT7 #2 وتأكيد د. ياسمين: Superior pillar في الـ Cervical والـ Thoracic بيبص cranial, posterior, lateral (العلامة في PT7 كانت على a بس، لكن الاتنين upward و backward صح).',
          weight=22),

        q('mc_p7_mck_method', 'mcq',
          'McKenzie method includes: (a) Multi-direction of repeated movement. (b) Single direction of sustained movement.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT7 #4'], 'mckenzie',
          hook='الاتنين متبدلين! McKenzie = SINGLE direction of repeated movement، أو sustained positions!',
          weight=22),

        q('mc_p7_sft_d', 'mcq',
          'Standing flexion test: (a) Determines the direction of SIJ lesion. (b) Test is more positive indicates sacrum pathology.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT7 #5'], 'sij',
          hook='Standing flexion test بيحدد الـ SIDE (مش direction — الـ Rucklauf هو الـ direction!)، ولو أكثر إيجابية واقف = ILIUM (مش sacrum — الـ Seated هو الـ sacrum!).',
          weight=26),

        q('mc_p7_abs_ci_c', 'mcq',
          'Absolute contraindication of manipulation includes: (a) Arterial calcification. (b) VBI.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          1, ['PT7 #6', 'Manipulation p18-19'], 'manip',
          hook='VBI = ABSOLUTE contraindication! Arterial calcification = RELATIVE contraindication (p19)!',
          correction='ملاحظة من ورقة PT7 #6: طالب الورقة كتب C فوق السؤال بالغلط مع إن سلايد Manipulation p19 بتحط Arterial calcification تحت Relative و VBI فقط تحت Absolute (p18)! الإجابة الدقيقة علمياً B.',
          weight=24),

        q('mc_p7_met_focus', 'mcq',
          'Successful MET techniques should focus on: (a) Peripheralization. (b) Localization.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          1, ['PT7 #7'], 'maitland',
          hook='Localization (عزل المفصل المطلوب) أساسي؛ أما Peripheralization فدي علامة وحشة في McKenzie!',
          weight=18),

        q('mc_p7_cpr_cerv_d', 'mcq',
          'Clinical prediction rules of cervical manipulation include: (a) Performing sedentary work > 5 h/day. (b) FABQ score less than 19.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT7 #8', 'PT8 T/F #18', 'Manipulation p20-21'], 'manip',
          hook='(a) غلط لأن الصح NOT performing sedentary work > 5 h/day! (b) غلط لأن FABQ < 19 دي بتاعت الـ LUMBAR مش الـ cervical!',
          weight=28),

        q('mc_p7_exp_lesion', 'mcq',
          'In expiration lesion (e.g., kyphosis): (a) Thoracic extension mobilization is the first line of treatment. (b) Phrenic nerve is compressed.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT7 #9', 'PT9 p44'], 'ribs',
          hook='في الـ Kyphosis (expiration + flexion lesion) الفقرات هي السبب الأساسي → Thoracic extension mobilization هو الـ first line! (Phrenic = C3–C5).',
          weight=24),

        q('mc_p7_cobb40_milw', 'mcq',
          "Cobb's angle of 40°: (a) Needs home program exercise with Milwaukee brace. (b) Correlates with 7° with scoliometer.",
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT7 #11', 'Scoliosis p55/p59'], 'scoliosis',
          hook='7° على الـ Scoliometer ≈ 20° Cobb angle (مش 40°!). أما Cobb 40° فعلاً > 30° وممكن يحتاج surgery لو progressive، بس حسب PT7 #11 (a) هي الأقرب/المختارة.',
          correction='ملاحظة مصادر: في سلايد Scoliosis p59 و p72، الـ bracing للـ progressive curves بين 20°–30°، و > 30° مع progression يُنظر في الجراحة — لكن مفتاح PT7 #11 اعتمد (a).',
          weight=22),

        q('mc_p7_facet_orient', 'mcq',
          "The special orientation of facet's articular surface influences: (a) The direction of movement. (b) Limits the range of certain spinal movements.",
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT7 #14'], 'maitland',
          hook='زاوية الـ facet بتتحكم في BOTH: اتجاه الحركة المسموحة وحدود المدى الحركي!',
          weight=20),

        q('mc_p7_cpr_lumb_a', 'mcq',
          'Clinical prediction rules for lumbar manipulation include: (a) Pain lasting less than 16 days. (b) Diagnosis of spondylosis without radiculopathy.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT7 #16', 'PT9 p8', 'Manipulation p21'], 'manip',
          hook='< 16 days = LUMBAR CPR! Spondylosis without radiculopathy = CERVICAL CPR!',
          weight=28),

        q('mc_p7_cerv_inf_facet', 'mcq',
          'Inferior facets orientation in cervical spine face:',
          ['A. Medially', 'B. Downward (and anteriorly/medially)', 'C. Upward', 'D. Backward'],
          1, ['PT7 #17', 'Maitland p12'], 'maitland',
          hook='تأكيد د. ياسمين (PT12): الـ Cervical والـ Thoracic زي بعض — Superior = cranial, posterior, lateral | Inferior = caudal (downward), anterior, MEDIAL. أما الـ Lumbar فالعكس (Superior medial, Inferior lateral).',
          weight=20),

        q('mc_p7_irred_derang', 'mcq',
          'Irreducible derangement: (a) A certain strategy is capable to produce a permanent change in symptoms. (b) Shows an opposite repeated movement characterized by increase distal movement of the symptoms.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT7 #18', 'McKenzie p3'], 'mckenzie',
          hook='Irreducible derangement = NO movement strategy can produce a permanent change in symptoms (neither decreases nor centralizes permanently).',
          weight=22),

        q('mc_p7_lasegue_pair', 'mcq',
          'In Lasègue sign: (a) Increased radiating pain with SLR indicates SIJ dysfunction. (b) Increased radiating pain with SLR with adduction and internal rotation indicates piriformis muscle syndrome.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          1, ['PT7 #19'], 'piriformis',
          hook='SLR العادي (<70–90°) = Lumbar DISC (مش SIJ!) | SLR + ADD + IR = Piriformis syndrome (FAIR position)!',
          weight=26),

        q('mc_p7_reach_strat', 'mcq',
          'An attempt to re-establish a new base of support with the active limb is:',
          ['A. Hip strategy', 'B. Reaching / Stepping strategy', 'C. Ankle strategy', 'D. M-L strategy'],
          1, ['PT7 #20', 'PT7 Match #43'], 'balance',
          hook='Stepping / Reaching strategy = إعادة تأسيس قاعدة ارتكاز جديدة (new BOS) بالطرف النشط!',
          weight=22),

        q('mc_p7_ctsib', 'mcq',
          'Functional test of the effects of various sensory systems on balance is: (a) Foam and dome test. (b) CTSIB.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT7 #21'], 'balance',
          hook='الاتنين نفس الاختبار! CTSIB = Clinical Test of Sensory Interaction and Balance (يُسمى Foam and Dome test)!',
          weight=20),

        q('mc_p7_sciatica_diff', 'mcq',
          'Sciatica due to lumbar spine dysfunction can be differentiated by: (a) FABER test with leg in adduction and internal rotation. (b) Mennel test.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          1, ['PT7 #24'], 'sij',
          hook='FABER = ABduction & External Rotation (مش ADD & IR اللي هي FAIR!). Mennel test بيفرق بين SIJ و lumbar!',
          weight=22),

        q('mc_p7_red_flags_cerv', 'mcq',
          'Red flags for cervical manipulation include: (a) Ankylosing spondylitis. (b) Fracture.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT7 #25', 'Manipulation p18'], 'manip',
          hook='الاتنين Red Flags / Absolute Contraindications!',
          weight=22),

        q('mc_p7_c3_esr', 'mcq',
          'C3 vertebra is in ESR Lt — that means: (a) It is a monolytic lesion with left facet compressed by left side bending. (b) The first line of treatment is diaphragmatic release.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT7 #26'], 'ribs',
          hook='حسب PT7 #26: (a) فخ — مع إنها monolytic غير متعادلة (2nd law: extension + Rt rotation + Rt side bending! السؤال كاتب left facet & left side bending مع Rt rotation)، و(b) العلاج الأول Manipulation (مش diaphragmatic release)!',
          weight=24),

        q('mc_p7_vestib', 'mcq',
          'Vestibular system: (a) Helps determine position of head in relation to vertical. (b) Gravity and motion receptors.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          2, ['PT7 #30', 'PT9 p67'], 'balance',
          hook='الاتنين صح! Vestibular = head position relative to vertical + gravity & motion receptors (semicircular canals & otoliths).',
          weight=20),

        q('mc_p7_c5_neutral', 'mcq',
          'In C5 neutral lesion: (a) Side bending occurs in opposite direction of rotation. (b) It is a group lesion with first line of treatment is pericardium release.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          3, ['PT7 #31'], 'ribs',
          hook='في الـ Neutral lesion (1st Fryette law) الـ side bending و الـ rotation عكس بعض (يبقى a فعلاً صح في الميكانيكا العامة!) — لكن ورقة PT7 #31 اعتبرت D لأن **C5 ما بتتبعش Fryette\'s 1st law** أو بسبب الشق التاني (visceral release مش pericardium تحديداً عند C5)!',
          correction='ملاحظة مصادر: في ورقة PT7 #31 الإجابة المكتوبة D (مصححة على إن a غلط في الـ cervical)، راجع إن الـ neutral group lesion بالـ visceral release في الـ thoracic/upper lumbar (تحت L2 مفيش!).',
          weight=20),

        q('mc_p7_instab_core', 'mcq',
          'Lumbar spine instability is treated with:',
          ['A. Manipulation', 'B. Core muscle stabilization', 'C. Passive stretching only', 'D. Bed rest'],
          1, ['PT7 #38', 'PT12 Mid #2'], 'core',
          hook='Instability / Spondylolysis = CONTRAINDICATION للـ manipulation! العلاج: Core muscle stabilization!',
          weight=26),

        q('mc_p7_piri_false_sci', 'mcq',
          'Piriformis syndrome is: (a) Sometimes called false sciatica. (b) Diagnosed by FABER test.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT7 #37', 'sij_piriformis p48'], 'piriformis',
          hook='(a) صح: Piriformis syndrome = "FALSE SCIATICA" (p48)! (b) غلط: بيتشخّص بـ FAIR (مش FABER)!',
          correction='ملاحظة من ورقة PT7 #37: الطالب كاتب C بالغلط، بينما FABER للـ Hip/SIJ و FAIR للـ Piriformis! الإجابة الدقيقة A.',
          weight=26),

        q('mc_p7_faulty_sit', 'mcq',
          'In faulty sitting: (a) COG moves posterior to ischium. (b) Increased thoracic kyphosis.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT7 #36'], 'posture',
          hook='حسب سلايد الـ Posture: في الـ faulty sitting الـ COG بيتحرك posterior للـ ischium (a صح) وبيحصل زيادة في الـ LUMBAR kyphosis مش الـ thoracic (b غلط).',
          correction='تعديل على سلايد الـ Posture: الجلوس الغلط بيزوّد الـ lumbar kyphosis وضغط الديسك (مش thoracic kyphosis)، فـ (a) بس هي اللي صح.',
          weight=18),

        q('mc_p7_antalgic', 'mcq',
          'Limping antalgic gait is: (a) Sign of disease. (b) Circulatory disorders.',
          ['A (1st true only)', 'B (2nd true only)', 'C (Both true)', 'D (Both false)'],
          0, ['PT7 #27'], 'posture',
          hook='Antalgic gait = علامة مرض/ألم (مش circulatory disorders).',
          weight=16),

        q('mc_2021_okc_ckc', 'mcq',
          'In open kinetic chain (OKC) exercises:',
          ['The distal segment of the extremity is fixed', 'The distal segment of the extremity is mobile', 'Shear forces are always decreased', 'It is more functional than CKC'],
          1, ['2021 #46', '2017 #22'], 'core',
          hook='OKC = Distal segment MOBILE (e.g., seated knee ext). CKC = Distal segment FIXED, ↓ shear forces, ↑ stability, more functional!',
          weight=18),

        q('mc_2021_pa_l3', 'mcq',
          'A central posteroanterior (PA) mobilization performed on L3, L4, and L5 tends to move them into:',
          ['Extension', 'Flexion', 'Side bending', 'Rotation'],
          0, ['2021 #49', '2017 #25'], 'maitland',
          hook='Central PA glide (PACVM) على الفقرة بيزقها لقدام (anterior glide) = EXTENSION mobilization!',
          weight=22),

        q('mc_2021_scol_rot_body', 'mcq',
          'In structural scoliosis:',
          ['Rotation of the vertebral bodies is toward the convexity of the curve', 'Rotation of the vertebral bodies is toward the concavity of the curve', 'No vertebral rotation occurs', 'The curve disappears completely on forward bending'],
          0, ['2021 #15', 'Scoliosis p32'], 'scoliosis',
          hook='مهم جداً ومربوط بغلطه السلايد في PT11: جسم الفقرة (vertebral body) يلف ناحية الـ CONVEXITY (فـ rib hump على الـ SAME/CONVEX side!)، والـ spinous process يميل ناحية الـ CONCAVITY.',
          weight=28),

        q('mc_2021_nerve_stages', 'mcq',
          'The stages of nerve injury from beginning to end are:',
          ['Hypoxia, oedema, and fibrosis', 'Oedema, hypoxia, and fibrosis', 'Fibrosis, oedema, and hypoxia', 'Hyperemia, necrosis, and scarring'],
          0, ['2021 #10/#20'], 'maitland',
          hook='الترتيب: Hypoxia → Oedema → Fibrosis!',
          weight=16),

        q('mc_2021_neural_tension', 'mcq',
          'When tension is applied to a nerve:',
          ['The intraneural pressure increases', 'The cross-sectional area decreases', 'Both are true', 'Both are false'],
          2, ['2021 #9/#19'], 'maitland',
          hook='الشد على العصب (Poisson effect) بيزود الضغط جوه العصب ويقلل مساحته العرضية → يقلل التروية الدموية!',
          weight=16),

        q('mc_2017_claw_hammer', 'mcq',
          'Hyperextension of the MTP joint and flexion of the PIP joint is called:',
          ['Claw toes', 'Hammer toes', 'Pes cavus', 'Hallux valgus'],
          1, ['2017 #30'], 'posture',
          hook='Hammer toe = MTP hyperextension + PIP flexion (DIP neutral/extended). Claw toe = MTP hyperextension + BOTH PIP & DIP flexion!',
          weight=18),

        q('mc_2017_winging', 'mcq',
          'Winging of the scapulae is due to:',
          ['Weakness of the serratus anterior', 'Long thoracic nerve injury', 'Both are true', 'Rhomboids tightness'],
          2, ['2017 #33'], 'posture',
          hook='Serratus anterior يتغذى بـ Long thoracic nerve (C5–C7) — إصابته/ضعفه تعمل medial winging!',
          weight=20),

        q('mc_2017_scolio_10', 'mcq',
          'Scoliometer inclination > 10° suggests:',
          ['Severe scoliosis', 'Mild scoliosis', 'No scoliosis', 'Kyphosis only'],
          0, ['2017 #34'], 'scoliosis',
          hook='7° على الـ Scoliometer ≈ 20° Cobb angle! فـ > 10° على الـ scoliometer = Severe (> ~30° Cobb)!',
          weight=22),

        # =====================================================================
        # TIER 4 — VERBATIM TRUE / FALSE POOL (PT8 + PT7 + PT12 Mid + PT9 + 2017/2021)
        # (Exact True vs False distribution computed dynamically!)
        # =====================================================================
        q('tf_p8_1', 'tf', 'Localization limits the thrusting procedure to the joint needing treatment.', TF_OPTS, 0, ['PT8 T/F #1', 'PT7 T/F #21'], 'manip', weight=22),
        q('tf_p8_2', 'tf', 'Postural kyphosis commonly develops with scoliosis.', TF_OPTS, 1, ['PT8 T/F #2', 'PT12 Mid T/F #4'], 'kyphosis', pt12=True, hook='اللي بييجي مع scoliosis هو Scheuermann\'s kyphosis (structural)، مش Postural!', weight=24),
        q('tf_p8_3', 'tf', 'Weakness of the gluteus maximus occurs in anterior innominate ilium lesion.', TF_OPTS, 0, ['PT8 T/F #3'], 'sij', hook='ضعف الـ glute max يسمح للحوض يدخل anterior innominate.', weight=18),
        q('tf_p8_4', 'tf', 'The middle part of lower rib moves laterally with inhalation increasing the transverse dimension.', TF_OPTS, 0, ['PT8 T/F #4', 'PT12 Mid T/F #3'], 'ribs', pt12=True, hook='Bucket-handle motion → ↑ TRANSVERSE dimension!', correction='تنبيه من كابشن بوست PT12 Midterm: مكتوب "سؤال 3 هيبقى غلط" — بس علمياً (وحسب PT8 #4 و PT10 #34) حركة الـ bucket-handle بتزود فعلاً الـ TRANSVERSE dimension (فالجملة TRUE!). راجع نص السلايد عندك للتأكد لو كانت متبدلة بكلمة vertical في ورقة تانية.', weight=24),
        q('tf_p8_5', 'tf', 'Runners get more strain at the knees and less at the ankles (in general / heel strike).', TF_OPTS, 0, ['PT8 T/F #5', 'PT9 p4'], 'posture', hook='في PT8 #5: TRUE (مقصود heel strike)! أما لو مكتوب mid-foot أو forefoot يبقى العكس (↑ ankle, ↓ knee).', weight=22),
        q('tf_p8_6', 'tf', 'In the treatment by MDT, advent of peripheralization is a good signal and speaks of correct actions being taken.', TF_OPTS, 1, ['PT8 T/F #6'], 'mckenzie', hook='Centralization = good signal! Peripheralization = BAD signal (STOP/change direction)!', weight=24),
        q('tf_p8_7', 'tf', 'In non-neutral mechanics of the spine, side bending to one direction will be followed by rotation in opposite direction.', TF_OPTS, 1, ['PT8 T/F #7'], 'ribs', hook='Non-neutral (2nd Fryette law) = SAME direction! Neutral (1st law) = OPPOSITE direction!', weight=24),
        q('tf_p8_8', 'tf', 'Postural maintaining muscles contain more red muscle fiber which are quickly contracted and not easily fatigued.', TF_OPTS, 1, ['PT8 T/F #8', 'PT9 p5', 'PT10 #27', '2021 #14'], 'posture', hook='فخ متكرر 4 دفعات! Red fibers (Type I) = SLOWLY contracting (مش quickly!).', weight=28),
        q('tf_p8_9', 'tf', 'The thrusting force of manipulation should be applied quickly and for a long distance.', TF_OPTS, 1, ['PT8 T/F #9', 'Manipulation p8'], 'manip', hook='HVLA = High velocity (quickly) + LOW amplitude (SHORT distance ≈ 1/8 inch)!', weight=24),
        q('tf_p8_10', 'tf', 'Muscles that are chronically shortened lose sarcomeres over time, their resting length decreases, and their length-tension curve shifts to the left.', TF_OPTS, 0, ['PT8 T/F #10', 'PT9 p61', '2021 #16', 'PT10 #27'], 'posture', hook='Shortened → loses sarcomeres → curve shifts LEFT! Elongated → gains sarcomeres → curve shifts RIGHT!', weight=28),
        q('tf_p8_11', 'tf', 'For restricted joint play, therapist applies intermittent distraction for 7–10 seconds with few rest intervals.', TF_OPTS, 1, ['PT8 T/F #11'], 'maitland', hook='Distraction لـ pain relief = intermittent 7–10 s. لـ restricted joint play/stretching = sustained hold!', weight=18),
        q('tf_p8_12', 'tf', 'Prediction rules for lumbar manipulation include symptom duration < 38 days.', TF_OPTS, 1, ['PT8 T/F #12', 'Manipulation p20-21'], 'manip', hook='فخ رقمين: LUMBAR < 16 days | CERVICAL < 38 days!', weight=26),
        q('tf_p8_13', 'tf', 'Cone of stability is the distance COG can travel before leaving the BOS.', TF_OPTS, 0, ['PT8 T/F #13'], 'balance', weight=18),
        q('tf_p8_14', 'tf', 'Failure of the knee to fully extend during heel strike is a sign of weak quadriceps or extension fusion of the knee.', TF_OPTS, 1, ['PT8 T/F #14', 'PT12 Mid T/F #10'], 'posture', pt12=True, hook='فخ كلمة واحدة: knee FLEXION fusion (مش extension fusion)!', weight=24),
        q('tf_p8_15', 'tf', 'Orientation component contains sufficient force production to maintain COG inside BOS.', TF_OPTS, 1, ['PT8 T/F #15'], 'balance', hook='ده تعريف STABILITY component! الـ Orientation = alignment of body segments relative to gravity/environment.', weight=20),
        q('tf_p8_16', 'tf', 'The accessory movements are examined passively to assess range and symptom response in the open pack position of a joint.', TF_OPTS, 0, ['PT8 T/F #16', 'Maitland p3'], 'maitland', weight=20),
        q('tf_p8_17', 'tf', "The closer a person's postural alignment lies to the center of all joint axes, the more gravitational stress is placed on the soft tissue components of the supporting system.", TF_OPTS, 1, ['PT8 T/F #17', 'PT9 p62', 'PT10 #27'], 'posture', hook='الأقرب لمركز المفاصل = LESS gravitational stress (مش more)!', weight=26),
        q('tf_p8_18', 'tf', 'Clinical prediction rules for cervical manipulation include FABQ score less than 19.', TF_OPTS, 1, ['PT8 T/F #18', 'PT7 #8'], 'manip', hook='FABQ < 19 = LUMBAR! (Cervical = NDI < 11.50!).', weight=26),
        q('tf_p8_19', 'tf', 'Each joint has a passive range of movement which exceeds its available active range.', TF_OPTS, 0, ['PT8 T/F #19', 'Maitland p5'], 'maitland', weight=18),
        q('tf_p8_20', 'tf', 'Minor alignment faults in posture limit motion and lead to tightness in muscles and other soft tissue.', TF_OPTS, 0, ['PT8 T/F #20', '2017 #3'], 'posture', weight=18),
        q('tf_p8_21', 'tf', 'The combination of rib movement that occurs during forced inspiration increases the AP and transverse dimension of the thoracic cage.', TF_OPTS, 0, ['PT8 T/F #21', 'PT9 p58'], 'ribs', weight=20),
        q('tf_p8_22', 'tf', 'Pathology at the MI (mechanical interface) can give rise to abnormalities in the nerve movement and cause decrease in tension within the nerve.', TF_OPTS, 1, ['PT8 T/F #22'], 'maitland', hook='بتزود التوتر جوه العصب (INCREASE in tension)، مش بتقلله!', weight=18),
        q('tf_p8_23', 'tf', 'Vast majority of balance and posture is regulated reflexively at subcortical levels.', TF_OPTS, 0, ['PT8 T/F #23', 'PT7 T/F #19'], 'balance', hook='SUBcortical (مش cortical)! في PT7 #19 جت "cortical" = FALSE.', weight=22),
        q('tf_p8_24', 'tf', "Scheuermann's kyphosis is first noticed in the adolescent period.", TF_OPTS, 0, ['PT8 T/F #24'], 'kyphosis', weight=20),
        q('tf_p8_25', 'tf', 'Muscles that are elongated often develop their maximal force in the stretched position and are weak in the normal physiological position.', TF_OPTS, 0, ['PT8 T/F #25', 'PT7 T/F #24'], 'posture', hook='Stretch weakness — أقصى قوة في الوضع الممطوط وضعيفة في الوضع الطبيعي!', weight=22),
        q('tf_p8_26', 'tf', 'Directional preference is treatment involving specific movements that cause the pain to decrease, centralize and/or abolish.', TF_OPTS, 0, ['PT8 T/F #26'], 'mckenzie', weight=22),
        q('tf_p8_27', 'tf', 'Pump-handle movement of the rib increases the anteroposterior diameter of the thoracic cavity.', TF_OPTS, 0, ['PT8 T/F #27'], 'ribs', weight=22),
        q('tf_p8_28', 'tf', 'Level of kyphosis increases with age, often after the age of 50.', TF_OPTS, 1, ['PT8 T/F #28', 'PT12 Mid T/F #6', 'Kyphosis p10'], 'kyphosis', pt12=True, hook='فخ رقم واحد! نص سلايد p10: "Often after the age of 40" (PT12 Mid #6 = TRUE!). أما سن 50–59 فهو سن أكبر تغيّر في الزاوية عند النساء!', weight=30),
        q('tf_p8_29', 'tf', 'Passive bracing with the addition of exercise does not have any effect on thoracic spine kyphosis.', TF_OPTS, 1, ['PT8 T/F #29', 'Kyphosis p17'], 'kyphosis', hook='اللي مالوش تأثير هو Passive bracing WITHOUT physical therapy! مع التمارين له تأثير!', weight=24),
        q('tf_p8_30', 'tf', 'Milwaukee brace is most commonly used to treat C scoliosis (and thoracic hyperkyphosis).', TF_OPTS, 1, ['PT8 T/F #30'], 'kyphosis', hook='في PT8 #30: FALSE (الـ Milwaukee في السلايد p17 مكتوبإنه الأشهر للـ THORACIC hyperkyphosis والـ high thoracic/cervicothoracic curves؛ للـ lumbar/low curves = Boston!).', weight=20),

        # Additional PT7 unique T/Fs
        q('tf_p7_1', 'tf', 'The spine has two secondary curves, cervical and dorsal, which are convex anteriorly.', TF_OPTS, 1, ['PT7 T/F #1', 'PT9 p6'], 'posture', hook='Dorsal = Primary (convex posteriorly)! Cervical & Lumbar = Secondary!', weight=22),
        q('tf_p7_2', 'tf', 'In isolytic contraction, patient attempts concentric contraction but an external force is applied by an operator in opposite direction.', TF_OPTS, 0, ['PT7 T/F #2', 'PT7 T/F #31'], 'maitland', hook='Isolytic = eccentric-like against stronger operator force (for marked fibrotic changes)!', weight=18),
        q('tf_p7_4', 'tf', 'After a muscle is contracted it is automatically in a relaxed state for a brief latent period; this is called reciprocal inhibition.', TF_OPTS, 1, ['PT7 T/F #4', 'Book Ch 5 p89-90'], 'maitland', hook='ده تعريف POST-ISOMETRIC RELAXATION (PIR)! الـ Reciprocal Inhibition = لما الـ agonist تنقبض، الـ antagonist تسترخي!', weight=22),
        q('tf_p7_5', 'tf', 'The posterior sacral ramus of the spinal nerve is the main nerve that innervates the sacroiliac joint.', TF_OPTS, 0, ['PT7 T/F #5', 'sij_piriformis p9'], 'sij', weight=20),
        q('tf_p7_6', 'tf', 'Loose-packed position is a position where the articular surfaces of a joint are in minimal congruency status.', TF_OPTS, 0, ['PT7 T/F #6'], 'maitland', weight=18),
        q('tf_p7_7', 'tf', 'In lower cross syndrome, there is anterior innominate in ilium with in-flare and hip flexion above 90°.', TF_OPTS, 1, ['PT7 T/F #7', 'DOC-1207 p1'], 'sij', hook='Anterior pelvic tilt / innominate = OUT-FLARE + internal rotation (مش in-flare)!', weight=22),
        q('tf_p7_8', 'tf', 'In spondylolysis, segmental mobilization is contraindicated.', TF_OPTS, 0, ['PT7 T/F #8', 'PT7 T/F #38'], 'manip', hook='عدم ثبات (pars interarticularis fissure/spondylolysis) = contraindicated!', weight=22),
        q('tf_p7_9', 'tf', 'Clinical prediction rules for lumbar spine manipulation include external rotation of greater than 35° for at least one hip.', TF_OPTS, 1, ['PT7 T/F #9', 'Manipulation p21'], 'manip', hook='فخ كلمة واحدة: INTERNAL rotation > 35° (مش external)!', weight=26),
        q('tf_p7_11', 'tf', 'In barrel chest, there is emphysema and it can be treated with inspiration mobilization.', TF_OPTS, 1, ['PT7 T/F #11'], 'ribs', hook='Barrel chest = inhalation lesion → العلاج EXPIRATION (exhalation) rib mobilization!', weight=24),
        q('tf_p7_12', 'tf', 'Weak breathing force can be treated with diaphragmatic release.', TF_OPTS, 1, ['PT7 T/F #12'], 'ribs', hook='Weak breathing (barrel chest) → diaphragmatic STRENGTHENING (الـ release للـ short/ascending diaphragm في الـ kyphosis)!', weight=22),
        q('tf_p7_14', 'tf', 'MDT is a method that requires active involvement of the patient in the diagnosis and treatment making decisions via different exercises.', TF_OPTS, 0, ['PT7 T/F #14', 'McKenzie p1'], 'mckenzie', weight=20),
        q('tf_p7_15', 'tf', 'In upper cross syndrome, the cervical spine vertebrae are compressed anteriorly with tight posterior longitudinal ligament.', TF_OPTS, 1, ['PT7 T/F #15'], 'posture', hook='في الـ UCS الـ upper cervical في extension → compressed POSTERIORLY (مع tight ligamentum nuchae/extensors)!', weight=20),
        q('tf_p7_16', 'tf', 'Derangement syndrome is adaptive adherence, scarring or shortening of connective tissue components that lead to discomfort.', TF_OPTS, 1, ['PT7 T/F #16'], 'mckenzie', hook='ده تعريف DYSFUNCTION syndrome!', weight=22),
        q('tf_p7_17', 'tf', 'In common sense rules of balance, "stay up" means place center of gravity over the base of support.', TF_OPTS, 1, ['PT7 T/F #17', 'PT8 Match #39-40'], 'balance', hook='Stay up = MAINTAIN COG over BOS! Get up = PLACE COG over BOS!', weight=22),
        q('tf_p7_18', 'tf', 'Flat foot causes strain in lateral collateral ligaments of ankle.', TF_OPTS, 1, ['PT7 T/F #18'], 'posture', hook='Flat foot (pronation/valgus) بتشد الـ MEDIAL collateral (deltoid) ligament!', weight=22),
        q('tf_p7_20', 'tf', 'As a treatment for increased extension, McKenzie prescribed extension exercises to restore or maintain normal lumbar lordosis.', TF_OPTS, 1, ['PT7 T/F #20'], 'mckenzie', hook='لزيادة الـ extension (hyperlordosis) → ندي FLEXION exercises (مش extension)!', weight=20),
        q('tf_p7_22', 'tf', 'Barrel chest is an increase in the mediolateral diameter of the chest wall.', TF_OPTS, 1, ['PT7 T/F #22'], 'ribs', hook='زيادة في الـ ANTEROPOSTERIOR (AP) diameter!', weight=22),
        q('tf_p7_23', 'tf', 'Non-structural scoliosis involves an irreversible lateral curvature of the spine.', TF_OPTS, 1, ['PT7 T/F #23'], 'scoliosis', hook='Non-structural (postural) = REVERSIBLE (تختفي بالجلوس/الانحناء)! Structural = irreversible!', weight=22),
        q('tf_p7_25', 'tf', 'When motion is lost within range, the barrier that prevents movement in direction of motion loss is defined as restrictive barrier.', TF_OPTS, 0, ['PT7 T/F #25', 'Book Ch 5 p88'], 'maitland', weight=18),
        q('tf_p7_26', 'tf', 'Anterior glide and external rotation of tibia during knee extension is considered an osteokinematic motion.', TF_OPTS, 1, ['PT7 T/F #26', 'PT7 T/F #34'], 'maitland', hook='Glide/roll/spin = ARTHROkinematic motion (مش osteokinematic)!', weight=20),
        q('tf_p7_27', 'tf', 'Segmental spinal movements are under voluntary control and can be produced actively.', TF_OPTS, 1, ['PT7 T/F #27'], 'maitland', hook='Accessory / segmental joint play movements = INVOLUNTARY (تُفحص passively)!', weight=18),
        q('tf_p7_28', 'tf', 'Concave–convex rule is opposite in direction if the moving joint surface is convex.', TF_OPTS, 0, ['PT7 T/F #28'], 'maitland', weight=20),
        q('tf_p7_29', 'tf', 'Piriformis muscle syndrome involves compression of the sciatic nerve at the hip by the piriformis muscle.', TF_OPTS, 0, ['PT7 T/F #29', 'Book Ch 4 p84'], 'piriformis', weight=20),
        q('tf_p7_30', 'tf', 'Collagen fibers do not stretch like elastic fibers but do exhibit a degree of plasticity.', TF_OPTS, 0, ['PT7 T/F #30'], 'maitland', weight=16),
        q('tf_p7_33', 'tf', 'Scoliosis deformity is best assessed from lateral X-ray view.', TF_OPTS, 1, ['PT7 T/F #33'], 'scoliosis', hook='Scoliosis = PA / AP view! (Kyphosis & Lordosis = Lateral view!).', weight=24),
        q('tf_p7_35', 'tf', 'Mulligan approach of spine is a static mobilization from restricted range of motion.', TF_OPTS, 1, ['PT7 T/F #35'], 'mulligan', hook='Mulligan = DYNAMIC mobilization (with active movement)! Maitland = STATIC!', weight=22),
        q('tf_p7_36', 'tf', 'In pes cavus there is bow leg with femoral anteversion.', TF_OPTS, 1, ['PT7 T/F #36'], 'posture', hook='Pes cavus (high arch/supination) = bow leg (genu varum) + femoral RETROversion (مش anteversion)!', weight=22),
        q('tf_p7_37', 'tf', 'Vertigo is one of the side effects / relative contraindications of manipulation.', TF_OPTS, 0, ['PT7 T/F #37'], 'manip', weight=18),
        # Additional PT12 Midterm T/Fs not already merged
        q('tf_p12_1', 'tf', 'In Mulligan, PRPs can be given in acute conditions when the initial repair has already taken place.', TF_OPTS, 1, ['PT12 Mid T/F #1'], 'mulligan', pt12=True, hook='ممنوع PRPs في الـ acute inflammatory stage قبل ما يكتمل الـ initial repair!', weight=18),
        q('tf_p12_2', 'tf', 'The PILL principle includes transient response.', TF_OPTS, 1, ['PT12 Mid T/F #2'], 'mulligan', pt12=True, hook='PILL = Pain-free, Instant, LONG LASTING (مش transient)!', weight=22),
        q('tf_p12_7', 'tf', 'In the superior pillar of cervical spine, the vertebra below is looking backward, upward, and lateral.', TF_OPTS, 0, ['PT12 Mid T/F #7'], 'maitland', pt12=True, hook='تأكيد د. ياسمين (PT12) وميدتيرم PT12: الـ Cervical والـ Thoracic زي بعض — Superior pillar بيبص cranial (upward), posterior (backward), LATERAL.', correction='تأكيد د. ياسمين لـ PT12: في الـ Cervical والـ Thoracic الـ Superior = cranial, posterior, lateral والـ Inferior = caudal, anterior, medial؛ والـ Lumbar بس هو اللي Superior medial و Inferior lateral.', weight=18),
        q('tf_p12_8', 'tf', 'In thoracic spine, the facet joint makes 60° with the horizontal plane.', TF_OPTS, 0, ['PT12 Mid T/F #8', 'Maitland p44'], 'ribs', pt12=True, hook='احفظ الزوايا: Cervical = 45° | Thoracic = 60° (و 20° frontal) | Lumbar = 90°!', weight=24),
        q('tf_p12_9', 'tf', 'Dull aching pain with morning stiffness indicates fatigue.', TF_OPTS, 1, ['PT12 Mid T/F #9'], 'maitland', pt12=True, hook='Morning stiffness + dull aching pain = Degenerative / inflammatory / arthritic (osteoarthritis / iliolumbar ligament shortening) — مش fatigue!', weight=20),
        q('tf_p12_10', 'tf', 'Failure of the knee to fully extend during heel strike indicates flexion fusion in knee joint.', TF_OPTS, 0, ['PT12 Mid T/F #10'], 'posture', pt12=True, hook='Flexion fusion = TRUE! (Extension fusion = FALSE — فخ PT8 T/F #14).', weight=22),
    ]

    # Dynamic ranking: PT11/PT10/multi-cohort core first, then PT12 Midterm, then PT8/PT7/PT9 MCQs, then T/F
    def score(it):
        s = it['weight']
        s += it['freq'] * 12
        if it['pt11']:
            s += 45
        if it['is_new_pt11']:
            s += 15
        if it['pt12']:
            s += 18
        if it['kind'] == 'mcq':
            s += 20
        return s

    items.sort(key=lambda x: (-score(x), x['uid']))
    for idx, it in enumerate(items, 1):
        it['num'] = idx
        if it['pt11'] and it['freq'] >= 2:
            it['tier_key'] = 'must'
            it['prob_label'] = f"PT11 · اتكرر {it['freq']}×"
            it['badge_kind'] = 'hot'
        elif it['is_new_pt11']:
            it['tier_key'] = 'must'
            it['prob_label'] = 'جديد PT11'
            it['badge_kind'] = 'new'
        elif it['pt11']:
            it['tier_key'] = 'must'
            it['prob_label'] = 'PT11'
            it['badge_kind'] = 'hot'
        elif it['pt12']:
            it['tier_key'] = 'must'
            it['prob_label'] = 'ميدتيرم PT12'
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
# INTERACTIVE MATCHING TABLES (6 REAL TABLES — #1..#3 CAME IN PT10 & PT11!)
# =====================================================================
MATCHING_TABLES = [
    {
        'id': 'm_pt11_maitland_terms',
        'title': '1. Maitland Key Terms',
        'tag': 'PT11 · PT10',
        'pt11': True,
        'pairs': [
            ('Physiological Movement', 'Performed actively by the person and can be analyzed for quality & symptom response'),
            ('Injuring Movement', "Making the pain / symptoms 'come on' during clinical assessment"),
            ('Overpressure Movement', 'A passive stretch applied at the end of normal passive movement (usually slight discomfort)'),
            ('Accessory Movement', 'Joint play (roll, spin, slide) examined passively in the open-pack position'),
        ],
    },
    {
        'id': 'm_pt11_maitland_princ',
        'title': '2. Maitland Principles of Technique Application',
        'tag': 'PT11 · PT10',
        'pt11': True,
        'pairs': [
            ('The Direction', 'Not all directions will be effective for any dysfunction; must be clinically reasoned'),
            ('The Expected Response', 'Should the patient be pain-free, have increased range, or reduced soreness?'),
            ('The Desired Effect', 'What effect is the therapist wanting: relieve pain or stretch stiffness?'),
            ('The Starting Position', "Thinking about how forces from therapist's hands will be placed for a localized effect"),
        ],
    },
    {
        'id': 'm_pt11_mull_theories',
        'title': '3. Mulligan / Manipulation Effects & Theories',
        'tag': 'PT11 · PT10',
        'pt11': True,
        'pairs': [
            ('Biomechanical Effects', 'Straightens spine, unlocks locked joints, shifts IVD fragments, stretches adhesions, removes vascular/CSF blockages'),
            ('Positional Faults Hypothesis', 'Minor positional faults from injury cause restriction & tracking problems; therapist realigns joints'),
            ('Neuro-physiological Effects', 'Stretches contracted muscles → relaxation, modulates peripheral nociceptors, activates pain gating'),
            ('Theory of Extinction & Habituation', 'Pain is an aversive memory; exposure to painful movement without danger extinguishes the memory'),
        ],
    },
    {
        'id': 'm_pt7_piri_tests',
        'title': '4. Piriformis Special Tests',
        'tag': 'PT7',
        'pt11': False,
        'pairs': [
            ('FAIR test', 'Acronym that stands for Flexion, ADduction, and Internal Rotation'),
            ('Beatty maneuver', 'Lying on side with affected leg on top and knees bent; raise top thigh to reproduce buttock pain'),
            ('Pace maneuver', 'Sitting at 90° hips & knees; push outward into hands on outer lower legs (resisted abduction)'),
            ('Freiberg maneuver', 'Lying supine with legs straight; tester rolls femur inwardly (forceful passive internal rotation)'),
        ],
    },
    {
        'id': 'm_pt7_balance',
        'title': '5. Balance Strategies',
        'tag': 'PT7',
        'pt11': False,
        'pairs': [
            ('Stepping strategy', 'Re-establish a new base of support with the active limb'),
            ('Ankle strategy', 'Response to small, slow midline displacement'),
            ('M-L balance strategy', 'Muscle patterns organized in a proximal-to-distal direction (hip/trunk)'),
            ('Hip strategy', 'Surface is too narrow or unstable to allow counter-pressure'),
        ],
    },
    {
        'id': 'm_pt7_mckenzie',
        'title': '6. McKenzie Syndromes',
        'tag': 'PT7',
        'pt11': False,
        'pairs': [
            ('Dysfunctional syndrome', 'Pain arises at the end range of a restricted movement (shortened/scarred tissue)'),
            ('Postural syndrome', 'Prolonged end-range loading of normal peri-articular structures (no pain on movement)'),
            ('Derangement syndrome', 'Pain caused by disturbance in the normal resting position of affected joint surfaces'),
            ('Reducible derangement', 'Treatment examines symptomatic & mechanical response to repeated movements or sustained positions'),
        ],
    },
]


# =====================================================================
# WRITTEN / ENUMERATE MODEL ANSWERS (DR. YASMEEN PUT 2 IN BOTH PT10 & PT11!)
# =====================================================================
WRITTEN_QUESTIONS = [
    {
        'id': 'w_manip_princ',
        'title': '1. Enumerate Principles of application of manipulation and discuss 3 of them',
        'tag': 'PT11 و PT10',
        'pt11': True,
        'html': '''<table><thead><tr><th>Principle</th><th>Short Description</th></tr></thead><tbody>
<tr><td><b>1. Joint Gapping</b></td><td>Separation of joint surfaces (in plane, right angles, or distraction); must know joint anatomy &amp; possible motion. Pop is NOT the goal.</td></tr>
<tr><td><b>2. Localization</b></td><td>Isolates target vertebra as the <b>apex of two intersecting curves</b>.</td></tr>
<tr><td><b>3. Force Direction</b></td><td>Calculated &amp; specific to joint anatomy and dysfunction.</td></tr>
<tr><td><b>4. Fulcrum</b></td><td>Point of leverage that determines where motion occurs and enhances localization.</td></tr>
<tr><td><b>5. Velocity</b></td><td>High-speed, short-duration manual thrust.</td></tr>
<tr><td><b>6. Amplitude</b></td><td>Small movement (<b>≈ 1/8 inch</b> at the joint).</td></tr>
<tr><td><b>7. Balance &amp; Control</b></td><td>Patient &amp; therapist relaxed and balanced; appropriate table height.</td></tr>
<tr><td><b>8. Maintenance</b></td><td>Address other segments sharing the <b>same direction of dominance</b>.</td></tr>
</tbody></table>'''
    },
    {
        'id': 'w_core_func',
        'title': '2. Enumerate Functions of Core Muscles',
        'tag': 'PT11',
        'pt11': True,
        'html': '''<ol>
<li>Maintains <b>length-tension relationships</b> and force couples.</li>
<li>Optimizes <b>arthrokinematics</b> (joint mechanics).</li>
<li>Provides <b>shock absorption</b>.</li>
<li>Enables efficient <b>force transfer</b> (acceleration / deceleration).</li>
<li>Stabilizes <b>thorax &amp; pelvis</b> during dynamic movement.</li>
<li>Assists in <b>respiration, continence, and childbirth (Valsalva maneuver)</b>.</li>
</ol>'''
    },
    {
        'id': 'w_cpr_lumbar',
        'title': '3. Enumerate Clinical Prediction Rules (CPR) for Lumbar Manipulation (5 Factors)',
        'tag': 'PT10',
        'pt11': False,
        'html': '''<ol>
<li>Pain duration <b>&lt; 16 days</b>.</li>
<li><b>No symptoms distal to the knee</b>.</li>
<li><b>FABQ score &lt; 19</b> (Fear-Avoidance Beliefs Questionnaire).</li>
<li>Hip <b>internal rotation &gt; 35°</b> in at least one hip.</li>
<li><b>Hypomobility</b> in at least one lumbar segment.</li>
</ol>'''
    },
    {
        'id': 'w_cpr_cervical',
        'title': '4. Enumerate Clinical Prediction Rules (CPR) for Cervical Manipulation (7 Factors)',
        'tag': 'متوقع',
        'pt11': False,
        'html': '''<ol>
<li>Initial Neck Disability Index (<b>NDI</b>) <b>&lt; 11.50</b>.</li>
<li><b>Bilateral</b> involvement pattern.</li>
<li>Symptom duration <b>&lt; 38 days</b>.</li>
<li>Side-to-side cervical rotation difference <b>&gt; 10°</b>.</li>
<li><b>NOT</b> performing sedentary work <b>&gt; 5 hours/day</b>.</li>
<li>Feels better moving neck, <b>not worse with extension</b>.</li>
<li>Diagnosis of <b>spondylosis without radiculopathy</b>.</li>
</ol>'''
    },
    {
        'id': 'w_manip_ci',
        'title': '5. Complications & Absolute Contraindications of Spinal Manipulation',
        'tag': 'متوقع',
        'pt11': False,
        'html': '''<table><thead><tr><th>Category</th><th>Key Items</th></tr></thead><tbody>
<tr><td><b>Serious non-reversible</b></td><td>Death · CVA · Spinal cord compression · Cauda equina syndrome.</td></tr>
<tr><td><b>Substantive reversible</b></td><td>Disc herniation · Disc prolapse · Nerve root compression · Fracture.</td></tr>
<tr><td><b>Transient</b></td><td>Local pain/discomfort · Headache · Tiredness · Radiating pain · Paresthesia · Dizziness · Nausea · Hot skin · Fainting.</td></tr>
<tr><td><b>Absolute CI (Bone)</b></td><td>Tumor · Infection (TB) · Metabolic (osteomalacia) · Congenital dysplasia · Long-term steroids · Severe RA · Fracture.</td></tr>
<tr><td><b>Absolute CI (Neuro/Vasc)</b></td><td>Cervical myelopathy · Cord / cauda equina compression · Increasing neuro deficit · VBI · Aortic aneurysm · Bleeding diathesis · No diagnosis / consent.</td></tr>
</tbody></table>'''
    },
    {
        'id': 'w_mait_vs_mull',
        'title': '6. Compare between Maitland and Mulligan Concepts',
        'tag': 'مقارنة كلاسيكية',
        'pt11': False,
        'html': '''<table><thead><tr><th>Feature</th><th>Maitland</th><th>Mulligan</th></tr></thead><tbody>
<tr><td>Purpose</td><td>Assessment + treatment</td><td>Treatment only</td></tr>
<tr><td>Stage</td><td>Chronic mainly</td><td>Acute &amp; chronic</td></tr>
<tr><td>Pain</td><td>Slight discomfort allowed (III–IV)</td><td>Strictly <b>pain-free (PILL)</b></td></tr>
<tr><td>Mode</td><td>Static, passive oscillations</td><td>Dynamic, active participation (MWM/SNAGs)</td></tr>
<tr><td>Position</td><td>Neutral / NWB</td><td>Functional, WB &amp; NWB</td></tr>
<tr><td>Effect</td><td>Gradual effect</td><td><b>Immediate &amp; long-lasting</b></td></tr>
</tbody></table>'''
    },
    {
        'id': 'w_fryette',
        'title': "7. State Fryette's 3 Laws & First Line of Treatment",
        'tag': 'مقارنة كلاسيكية',
        'pt11': False,
        'html': '''<ol>
<li><b>1st Law (Neutral):</b> Side bending → rotation to the <b>OPPOSITE</b> side (<b>Group lesion</b>) → 1st line: <b>Visceral release</b> (sympathetic chain; <i>none below L2!</i>).</li>
<li><b>2nd Law (Non-neutral, flexed/extended):</b> Rotation first → side bending to the <b>SAME</b> side (<b>Monolytic lesion</b>) → 1st line: <b>Manipulation</b>.</li>
<li><b>3rd Law:</b> Increasing motion in one plane decreases motion in the other two planes.</li>
</ol>'''
    },
    {
        'id': 'w_core_steps_sij',
        'title': '8. Steps of Core Stabilization Rehab & Assessment Tests (6 Tests)',
        'tag': 'متوقع',
        'pt11': False,
        'html': '''<p><b>3 Rehab Steps:</b> (1) <b>Motor skill learning</b> (isolate TVA, Multifidus, Pelvic floor) → (2) <b>Strength &amp; endurance</b> → (3) <b>Functional integration</b> ("Brace before you move").</p>
<p><b>6 Assessment Tests:</b> Prone instability test (general stability) · Biering-Sorenson (erector spinae) · Side bridge (QL/obliques) · Leg lowering (lower abs) · Curl-up (rectus abdominis) · Modified Trendelenburg (gluteus medius).</p>'''
    },
]


# =====================================================================
# 3D FLIP FLASHCARDS (32 HIGH-YIELD CARDS: ERRATA, NUMBERS, COMPARISONS, TESTS)
# =====================================================================
FLASHCARDS = [
    ('fc_err1', 'تعديلات الداتا', 'في Thoracic Scoliosis: الـ rib prominence بيكون على نفس ناحية التحدّب ولا عكسه؟',
     ['SAME / Convex side', 'Vertebral body rotates → convexity', 'Spinous process → concavity'], 'نص سلايد p31 مكتوب فيه opposite بالغلط، رسمة p32 وPT11 أكدوا same.'),
    ('fc_err2', 'تعديلات الداتا', 'الفرق بين سن 40 وسن 50–59 في محاضرة Kyphosis؟',
     ['Increases often after age 40', 'Greatest change in angle: women 50–59 yrs', 'Prevalence 20–40% at ≥60 yrs (~9°/decade)'], 'عشان كده PT8 after 50 كانت False وميدتيرم PT12 after 40 كانت True.'),
    ('fc_err3', 'تعديلات الداتا', 'اختبار FAIR للـ Piriformis معناه إيه بالحرف؟',
     ['F = Flexion', 'A = ADDUCTION (مش Abduction)', 'IR = Internal Rotation'], 'تصحيح تفريغ PT12.'),
    ('fc_err4', 'تعديلات الداتا', 'اتجاه الـ Facet Pillars في Cervical و Thoracic و Lumbar (تأكيد د. ياسمين)؟',
     ['Cervical & Thoracic: Superior = cranial, posterior, LATERAL', 'Cervical & Thoracic: Inferior = caudal, anterior, MEDIAL', 'Lumbar: Superior = MEDIAL · Inferior = LATERAL'], 'الدكتورة أكدت إن الـ Thoracic زي الـ Cervical مش زي الـ Lumbar.'),
    ('fc_err5', 'تعديلات الداتا', 'تعديلات د. ياسمين على #53 و #49 و #30 و #130؟',
     ['#53 Kyphosis/Lordosis (McKenzie) = Postural (A)', '#49 FHP = Disc bulged anteriorly (B) — LOG ثابت', '#30 Mulligan Yellow = Osteopenia (A) — Osteoporosis Red', '#130 Faulty sitting = COG post. to ischium (A) — Lumbar kyphosis'], 'اتعدلت بعد تأكيد د. ياسمين وسلايدات المادة.'),
    ('fc_num1', 'أرقام وزوايا', 'زاوية الـ Facet joints في Cervical / Thoracic / Lumbar؟',
     ['Cervical: 45° (frontal)', 'Thoracic: 60° (20° frontal)', 'Lumbar: 90° (sagittal)'], 'PT12 Midterm T/F #8!'),
    ('fc_num2', 'أرقام وزوايا', '50% من Flexion/Extension و 50% من Rotation في الرقبة عند أنهي مستوى؟',
     ['Flex/Ext 50% → Occiput–C1 ("Yes")', 'Rotation 50% → C1–C2 ("No")'], 'جت في PT10 و PT11!'),
    ('fc_num3', 'أرقام وزوايا', 'Normal vs Hyperkyphosis vs Scoliosis vs Scoliometer؟',
     ['Normal kyphosis: 20°–40° (Hyper >40°)', 'Scoliosis: Cobb > 10° (AP/PA view)', 'Scoliometer 7° ≈ 20° Cobb (>10° severe)'], 'جداول PT7 / PT8 / PT9!'),
    ('fc_num4', 'أرقام وزوايا', 'مقدار الـ Amplitude في الـ HVLA Manipulation؟',
     ['≈ 1/8 inch at the joint', 'High velocity + Low amplitude', 'Pop (cavitation) is NOT the goal'], 'PT8 #9 & PT10 Written!'),
    ('fc_num5', 'أرقام وزوايا', 'الـ Hypermobility Test للـ OAA (Atlas/Axis) إيجابي إمتى؟',
     ['Displacement > 3 mm', 'De Kleyn (VBI) ≥ 45 seconds', 'Safety test before cervical handling!'], ''),
    ('fc_num6', 'أرقام وزوايا', 'تطابق CPR Lumbar vs CPR Cervical؟',
     ['Lumbar (5): <16d, no sx below knee, FABQ <19, hip IR >35°, hypomobility', 'Cervical (7): <38d, NDI <11.50, bilateral, rot diff >10°, not sedentary >5h, ext ok, spondylosis w/o radic.'], 'مكرر في PT7 & PT8 & PT10!'),
    ('fc_num7', 'أرقام وزوايا', 'مسافة الشوكة (Rule of Threes) في الـ Thoracic؟',
     ['T1–3: Same SP', 'T4–6 & T11: ½ level below', 'T7–10: Full level below (TP T8 = SP T7)'], 'PT9 p34!'),
    ('fc_num8', 'أرقام وزوايا', 'مدى حركة الـ SIJ ونسبة مشاركته في الـ LBP؟',
     ['ROM: 4°–6° only (3D)', '1–2 mm joint width', '15%–30% of mechanical LBP'], 'تفريغ آخر محاضرة + سلايدات SIJ!'),
    ('fc_cmp1', 'تشوهات القفص', 'الفرق بين الأسماء التلاتة لتشوهات الصدر؟',
     ['Pectus carinatum = Pigeon = Keel ("grows flat along chest")', 'Pectus excavatum = Funnel = Sunken (caved-in)', 'Barrel chest = ↑ AP diameter (Emphysema + Arthritis)'], 'كلهم جم في PT10 & PT11!'),
    ('fc_cmp2', 'مقارنات حاسمة', 'Kyphosis vs Barrel Chest (الـ primary cause و الـ diaphragm)؟',
     ['Kyphosis: Flexion + Expiration | Vertebrae primary | Diaphragm short → RELEASE', 'Barrel chest: Inhalation | Ribs primary | Diaphragm weak → STRENGTHEN'], ''),
    ('fc_cmp3', 'مقارنات حاسمة', 'Neutral vs Non-neutral Fryette Lesion؟',
     ['Neutral (1st): SB & Rot OPPOSITE | Group | Visceral release (above L2 only!)', 'Non-neutral (2nd): Rot first, SB SAME | Monolytic | Manipulation'], 'PT11 L5 FRS Rt!'),
    ('fc_cmp4', 'مقارنات حاسمة', 'Upper vs Lower Crossed Syndrome؟',
     ['UCS Tight: UT, LS, Pecs, Suboccipitals | Weak: DNF, Rhomboids, Mid/Low Trap, Serratus', 'LCS Tight: Iliopsoas, RF, Erector Spinae | Weak: Abs, Glutes'], 'ممنوع تغلط في rhomboids = WEAK!'),
    ('fc_cmp5', 'مقارنات حاسمة', 'Muscle Shortened vs Elongated Length-Tension Curve؟',
     ['Shortened: loses sarcomeres → shifts LEFT', 'Elongated: gains sarcomeres → shifts RIGHT (stretch weakness)'], 'PT8 #10/#25 + PT10 #27!'),
    ('fc_cmp6', 'مقارنات حاسمة', 'Descending Chain: Flat Foot vs Pes Cavus؟',
     ['Flat foot (pronation) ↔ Knock knee (valgum) ↔ Anteroversion + Ext tibial torsion', 'Pes cavus (supination) ↔ Bow leg (varum) ↔ Retroversion'], 'PT11 & PT7 #36!'),
    ('fc_cmp7', 'مقارنات حاسمة', 'Heel Strike (3 أسئلة ثابتة) & Runners؟',
     ['No heel strike → heel spur / blister', 'No knee ext → weak quads / flexion fusion', 'Pain + hyperext → weak hamstrings', 'Heel strike runner → ↑ Knee strain | Mid/forefoot → ↑ Ankle strain'], 'مكرر PT7-8-9-10-11-12!'),
    ('fc_cmp8', 'مقارنات حاسمة', 'Spinal Pain Gait: Midline vs Mild-Mod vs Severe؟',
     ['Midline: guarded, SLOW, symmetrical, short stride', 'Mild–Mod unilateral: lean TOWARD affected side', 'Severe disc / SIJ: lean AWAY from affected side'], 'PT10 #32 & PT11!'),
    ('fc_cmp9', 'مقارنات حاسمة', 'Kyphosis Types (3)؟',
     ['Postural: most common, girls, flexible', "Scheuermann's: structural wedging, adolescence, + scoliosis", 'Congenital: vertebral fusion, least common'], 'PT10 #8/#41/#42!'),
    ('fc_cmp10', 'مقارنات حاسمة', 'Scoliosis Types: Infantile vs Adolescent vs Lumbar؟',
     ['Infantile (<3y): 60% Male, 90% LEFT', 'Adolescent (>10y): 90% Female, 90% RIGHT (50% >70°)', 'Lumbar: Female, 80% LEFT (late dx)'], 'Scoliosis p43-44!'),
    ('fc_cmp11', 'مقارنات حاسمة', 'Scoliosis Conservative Methods (3)؟',
     ['Schroth: 3D de-rotate, elongate, stabilize + breathe into CONCAVE side', 'SEAS (ISICO): Active Self-Correction (ASC) + proprioception', 'Klapp: stretch & strengthen back muscles'], 'Scoliosis p61-63!'),
    ('fc_cmp12', 'مقارنات حاسمة', 'McKenzie 3 Syndromes؟',
     ['Postural: static only, no pain w/ movement → posture correction', 'Dysfunction: >8–12w, end-range restriction → move INTO restriction', 'Derangement: variable, DP hallmark, centralizes → preferred direction'], 'PT10 & PT11!'),
    ('fc_tst1', 'اختبارات SIJ/Piriformis', 'Standing Flexion vs Seated Flexion vs Rucklauf؟',
     ['Standing FT → SIDE (more +ve = Iliac)', 'Seated FT → more +ve = Sacral', 'Rucklauf (Gillet) → DIRECTION & quality (hip flex >90°)'], 'PT7 #5 & PT10 #2 & SIJ.pdf!'),
    ('fc_tst2', 'اختبارات SIJ/Piriformis', 'اختبارات Piriformis الخمسة (5 Tests)؟',
     ['Freiberg: passive IR (extension/supine)', 'FAIR: Flex + ADD + IR (side-lying)', 'Pace: resisted ABD seated 90°', 'Beatty: lift top knee side-lying', 'Mirkin: forward bend + buttock pressure'], 'PT7 Match & Book Ch 4!'),
    ('fc_tst3', 'اختبارات SIJ/Piriformis', 'SLR (Lasègue) vs FABER vs Compression vs Distraction؟',
     ['SLR <70–90° → Lumbar disc | >90° → SIJ', 'FABER (Patrick) → Hip (no stab) / SIJ (with ASIS stab)', 'Compression (ASIS in) → Sacroiliitis / ant capsule', 'Distraction (gapping) → Post capsule/ligs'], 'DOC-1207 p4!'),
    ('fc_tst4', 'اختبارات SIJ/Piriformis', 'SIJ Anterior vs Posterior Innominate؟',
     ['Anterior innominate: stuck ant, DOWN-slip pubic, FALSE LONG leg', 'Posterior innominate: stuck post, UP-slip pubic, FALSE SHORT leg, deep sulcus'], 'DOC-1207 p1!'),
    ('fc_tst5', 'اختبارات SIJ/Piriformis', 'Nutation vs Counternutation & الأربطة؟',
     ['Nutation (base ant/inf): hyperlordosis, ant SI lig', 'Counternutation (base post/sup): flat back, Sacrotuberous + Sacrospinous + Long Post SI lig'], 'PT10 #16 & PT7 #23!'),
    ('fc_flg1', 'Core & Flags', 'Inner Core vs Outer Core؟',
     ['Inner (local/postural): Diaphragm (TOP), Pelvic floor (BOT), TVA, Multifidus', 'Outer (global/dynamic): Obliques, Rectus, Erector spinae, Glutes, Lat dorsi'], 'PT10 #17 & PT11!'),
    ('fc_flg2', 'Core & Flags', 'Mulligan Flags (Green / Yellow / Red) & Acronyms؟',
     ['Green: safe (post-surg, TMJ, acute injury)', 'Yellow (Relative): hypermobility, pregnancy, OSTEOPENIA', 'Red (Absolute): OSTEOPOROSIS, myelopathy, malignancy, infection, VBI', 'PILL + CROCKS'], 'خلي بالك: Osteoporosis بتكون Red flag في Mulligan، لكن Relative CI في Manipulation.'),
    ('fc_flg3', 'Core & Flags', 'Manipulation 3 Complications Tiers؟',
     ['Serious non-rev: Death, CVA, cord/cauda equina', 'Substantive rev: Disc herniation/prolapse, nerve root, FRACTURE', 'Transient: Pain, headache, dizziness, nausea, paresthesia, FAINTING'], 'PT10 #35 & PT11!'),
    ('fc_flg4', 'Core & Flags', 'Malposture of Sports (5 Sports)؟',
     ['Power athletes → Lumbar lordosis', 'Cyclists / Swimmers → Thoracic kyphosis', 'Volleyball → Spinal asymmetry', 'Soccer → Pelvic asymmetry'], 'PT10 Notes p13!'),
]


def get_pt11_summary():
    """Return subset of questions tagged PT11 for the standalone PT 11 page."""
    raw = build_raw_questions()
    out = [it for it in raw if it['pt11']]
    for idx, it in enumerate(out, 1):
        it = dict(it)
        it['pt11_num'] = idx
        out[idx - 1] = it
    return out
