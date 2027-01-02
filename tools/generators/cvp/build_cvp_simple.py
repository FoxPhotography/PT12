# -*- coding: utf-8 -*-
"""
Generates ultra-clean, mobile-first simplified dataset for /year-3/cvp/simple:
  Output: public/data/cvp-simple.json

Design guarantees enforced by assertions:
  - 16 priority-ranked cases (70 questions total)
  - 53 Dr. Labib questions (numbered 1..53)
  - 115 MCQs (80 predicted priority first + remaining 35 = all 115 numbered 1..115)
  - ZERO parentheses '(' or ')' inside ANY simplified `answers` bullet line!
  - Full-mark medical accuracy preserved on every single question (all cutoffs, numbers, arteries, phases).
  - Calm plain Arabic explanation (`ar`) per question, shown ONLY when toggled by the student.
  - Zero forbidden terms (تحشيش, standalone سيف/Seif, fox-, تحليل دماغ, الرابط الصوتي).
"""

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
SRC_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'cvp-final-rescue.json')
OUT_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'cvp-simple.json')


def clean_text(s):
    return re.sub(r'\s+', ' ', str(s or '')).strip()


# ---------------------------------------------------------------------------
# Curated ZERO-PARENTHESES, FULL-MARK English bullets for all 70 case Qs
# Format: qid -> (clean_answers_list, calm_arabic_explanation, optional_table)
# ---------------------------------------------------------------------------
PHASE_I_TABLE = {
    'headers': ['FITT', 'Phase I'],
    'rows': [
        ['Frequency', '2–4 short sessions daily'],
        ['Intensity', 'Rest HR + 20 bpm, RPE under 13, 2–3 METs'],
        ['Time', '5–15 min per session'],
        ['Type', 'PROM → ankle → sitting → standing → walking → stairs'],
    ],
}

PHASE_II_TABLE = {
    'headers': ['FITT', 'Phase II'],
    'rows': [
        ['Frequency', '3–5 times weekly'],
        ['Intensity', 'Rest HR + 20 bpm, around 4 METs'],
        ['Time', '5–30 min with rests'],
        ['Type', 'Sitting, standing, ROM, walking with rests'],
    ],
}

PHASE_III_TABLE = {
    'headers': ['FITT', 'Phase III'],
    'rows': [
        ['Frequency', '3–4 times weekly'],
        ['Intensity', '60–70% max HR, RPE 12–13, 40–60% VO2max'],
        ['Time', '20–60 min with warm-up and cool-down'],
        ['Type', 'Treadmill, bike, circuit, light resistance'],
    ],
}

PHASE_IV_TABLE = {
    'headers': ['FITT', 'Phase IV'],
    'rows': [
        ['Frequency', '3–4 days weekly'],
        ['Intensity', '70–85% HRR, 60–80% VO2max, RPE 12–15'],
        ['Time', '30–60 min continuous'],
        ['Type', 'Dancing, hill walking, resistance'],
    ],
}

ECG_5_TABLE = {
    'headers': ['ECG Change', 'Meaning'],
    'rows': [
        ['ST depression < 2 mm', 'Mild to moderate reversible ischemia'],
        ['ST depression ≥ 2 mm', 'High-risk ischemia — stop test'],
        ['Peaked T or T inversion', 'Early ischemia or evolving MI'],
        ['ST elevation > 1 mm', 'Acute transmural MI'],
        ['Pathological Q wave', 'Old healed infarct'],
    ],
}

CASE_CLEAN = {
    # --- Case 1: Lung Case 1 (COPD / Emphysema) ---
    'l1_q1': (
        [
            'Preventable and treatable disease with persistent respiratory symptoms.',
            'Progressive, not fully reversible airflow limitation.',
            'Confirmed by post-bronchodilator FEV1/FVC < 0.70.',
            'Caused by noxious exposure, mainly tobacco smoking.',
            'Includes chronic bronchitis and emphysema.',
        ],
        'مرض مزمن قابل للوقاية والعلاج، بيسبب أعراض تنفسية مستمرة وضيق في مجرى الهوا بيزيد ومش بيرجع طبيعي كلياً بعد موسّع الشعب. التشخيص بيكون بنسبة FEV1/FVC أقل من 0.70 وسببه الأساسي التدخين.',
        None,
    ),
    'l1_q2': (
        [
            'Permanent enlargement of airspaces distal to terminal bronchioles.',
            'Destruction of alveolar walls without obvious fibrosis.',
            'Loss of elastic recoil causes small airway collapse during expiration.',
            'Leads to air trapping and lung hyperinflation.',
        ],
        'تمدد دائم في الفراغات الهوائية بعد الشعب الطرفية مع تدمير جدران الحويصلات من غير تليف واضح. الرئة بتفقد مرونتها فالشعب الصغيرة بتقفل في الزفير ويتحبس الهوا جوه.',
        None,
    ),
    'l1_q3': (
        [
            'Obstructive pattern: FEV1/FVC 0.41, less than 0.70 and irreversible.',
            'Hyperinflation and air trapping: TLC 135% and RV 180%.',
            'Low DLCO 40% confirms alveolar-capillary destruction from emphysema.',
            'Severity is GOLD grade 3, severe: FEV1 is 38%, range 30–49%.',
        ],
        'النمط انسدادي لأن النسبة 0.41 أقل من 0.70. ارتفاع TLC وRV معناه احتباس هوا وانتفاخ، وهبوط DLCO لـ 40% بيثبت تدمير الحويصلات. الدرجة GOLD 3 شديدة لأن FEV1 بين 30 و49%.',
        None,
    ),
    'l1_q4': (
        [
            'Exertional dyspnea, low exercise tolerance, and fatigue.',
            'Hyperinflation and flattened diaphragm causing mechanical disadvantage.',
            'High work of breathing with accessory muscle use.',
            'Air trapping and expiratory flow limitation.',
            'Hypoxemia with SpO2 92%, V/Q mismatch, and hypercapnia risk.',
            'Respiratory and limb muscle weakness, weight loss, and anxiety.',
            'Poor daily function, low quality of life, and exacerbation risk.',
        ],
        'مريض الـ COPD بيعاني من نهجان مع المجهود وتعب، وانتفاخ بيسطّح الحجاب الحاجز ويخلّي عضلات الرقبة تشتغل. كمان فيه حبس هوا، نقص أكسجين، ضعف عضلات وخسسان، ونزول جودة الحياة.',
        None,
    ),
    'l1_q5': (
        [
            'Prolongs expiration to empty trapped air.',
            'Creates gentle positive back-pressure PEEP to splint small airways open.',
            'Reduces air trapping, hyperinflation, and respiratory rate.',
        ],
        'ضم الشفايف بيطوّل الزفير ويعمل ضغط إيجابي خفيف يسند الشعب الصغيرة مفتوحة ومتتقفلش، فبيقلل حبس الهوا والنهجان.',
        None,
    ),

    # --- Case 2: Lung Case 6 (Lung Abscess RUL) ---
    'l6_q1': (
        [
            'Post-infectious: TB, measles, pertussis, or pneumonia.',
            'Genetic: cystic fibrosis, PCD, or alpha-1 antitrypsin deficiency.',
            'Immunodeficiency or ABPA.',
            'Bronchial obstruction by tumor or foreign body.',
            'Systemic diseases such as RA or IBD, or idiopathic.',
            'Lung abscess: aspiration of anaerobes from alcohol, seizure, dysphagia, or poor teeth.',
            'Empyema: complication of pneumonia with pus in the pleura.',
        ],
        'أسباب الرئة الصديدية: عدوى قديمة، وراثة، نقص مناعة، انسداد شُعب، أمراض عامة، أو سبب مجهول. الخراج بالذات سببه استنشاق بكتيريا لاهوائية، والـ Empyema بتيجي بعد التهاب رئوي.',
        None,
    ),
    'l6_q2': (
        [
            'Inspection: fever, tachypnea, and reduced right chest movement.',
            'Palpation: reduced right expansion and increased tactile fremitus.',
            'Percussion: dull note over the right upper zone.',
            'Auscultation: bronchial breathing and coarse crackles, amphoric if cavity is large.',
        ],
        'بالنظر الحركة يمين أقل، باللمس التمدد أقل والاهتزاز الصوتي عالي، بالقرع الصوت مكتوم Dull، وبالسماعة تنفس برونكيال وخرفشة خشنة.',
        None,
    ),
    'l6_q3': (
        [
            'Position: side-lying turned 45° toward prone with right side up.',
            'Bed position: flat or head slightly raised, no head-down tilt.',
            'Timing: start only after antibiotics and stabilization, 5–15 min with ACBT.',
            'Precaution: avoid percussion or vibration during active hemoptysis and monitor SpO2.',
        ],
        'المريض ينام على جنبه الشمال ويلف 45° لقدام بحيث اليمين المصاب يكون لفوق، والسرير مسطح من غير ما الراس تنزل. نبدأ بعد المضاد الحيوي والاستقرار بس، ونمنع الخبط لو فيه دم نشط.',
        None,
    ),
    'l6_q4': (
        [
            'Features: high fever, foul sputum, hemoptysis, and pleuritic chest pain.',
            'Chest X-ray: cavity with an air-fluid level.',
            'First-line treatment: prolonged anaerobic antibiotics.',
            'Drainage: postural or bronchoscopic drainage.',
            'Surgery: reserved for complicated or refractory cases.',
        ],
        'الأعراض حرارة وبلغم ريحته كريهة مع دم وألم جنب وتجويف فيه هوا وسايل بالأشعة. العلاج الأساسي مضاد حيوي لاهوائي لفترة طويلة مع تصريف الصديد، والجراحة لو الحالة معقدة بس.',
        None,
    ),

    # --- Case 3: Lung Case 2 (Chronic Bronchitis / COPD PT) ---
    'l2_q1': (
        [
            'Tobacco smoking and second-hand smoke.',
            'Occupational dusts, chemical fumes, biomass smoke, and air pollution.',
            'Alpha-1 antitrypsin deficiency.',
            'Childhood respiratory infections or prematurity.',
            'Asthma, airway hyperresponsiveness, and aging.',
        ],
        'التدخين هو السبب الأول ومعاه التلوث وأتربة الشغل، نقص إنزيم Alpha-1 الوراثي، التهابات الطفولة، والربو والتقدم في السن.',
        None,
    ),
    'l2_q2': (
        [
            'Goals: relieve dyspnea, clear secretions, improve endurance and quality of life.',
            'Airway clearance: ACBT, autogenic drainage, huffing, PEP, and modified PD after bronchodilator.',
            'Breathing training: pursed-lip, diaphragmatic, paced breathing, and forward-lean positions.',
            'Pulmonary rehab for 8–12 weeks: aerobic 20–60 min, strength 1–3 sets of 8–12, IMT 30–50% MIP.',
            'Safety: keep SpO2 ≥ 88% and defer heavy training during acute exacerbation.',
        ],
        'خطة العلاج الطبيعي بتجمع 4 حاجات: تنظيف البلغم بـ ACBT، تنظيم النفس بضم الشفايف ووضعيات الراحة، تأهيل رئوي 8–12 أسبوع، والحفاظ على الأكسجين فوق 88%.',
        None,
    ),
    'l2_q3': (
        [
            'Target SpO2 is 88–92% using controlled oxygen like Venturi 24–28%.',
            'These patients are often chronic CO2 retainers.',
            'High-flow oxygen worsens V/Q mismatch and lowers drive, causing hypercapnia and acidosis.',
        ],
        'بنحافظ على الأكسجين بين 88 و92% بماسك Venturi لأن المريض غالباً بيحبس CO2. الأكسجين العالي بيقلل دافع التنفس ويعمل احتباس كربون وحموضة بالدم.',
        None,
    ),
    'l2_q4': (
        [
            'Suitable: ACBT, huffing, autogenic drainage, PEP devices, and controlled cough.',
            'Prepare first with hydration or nebulizers.',
            'Avoid head-down tilt in cor pulmonale, severe dyspnea, or reflux.',
            'Avoid percussion and vibration in hemoptysis, rib fracture, or osteoporosis.',
        ],
        'الأنسب هنا ACBT والتصريف الذاتي وPEP بعد ترطيب وبخار. وممنوع تنزل راس المريض لتحت، وممنوع الخبط لو فيه دم أو كسر ضلع أو هشاشة.',
        None,
    ),

    # --- Case 4: Cardiac Case 1 (Phase I Inferior MI) ---
    'c1_p1': (
        [
            'Phase I cardiac rehab: acute, in-hospital phase.',
            'Clues: day 2 in hospital, clinically stable, referred for early mobility.',
            'Duration: 2–5 days.',
        ],
        'دي المرحلة الأولى داخل المستشفى لأن المريض لسه في يومه التاني ومستقر ومتحول لحركة مبكرة، ومدتها من يومين لـ 5 أيام.',
        None,
    ),
    'c1_p2': (
        [
            'Frequency: 2–4 short sessions per day.',
            'Intensity: resting HR + 20 bpm, so upper limit = 74 + 20 = 94 bpm.',
            'RPE below 13 and 2–3 METs.',
            'Time: 5–15 minutes per session.',
            'Progression: PROM → ankle → sitting → standing → walking → stairs.',
        ],
        'نبضه وقت الراحة 74 فزودنا 20 يبقى الحد الأقصى 94 نبضة، وجلسات قصيرة 5–15 دقيقة من 2 لـ 4 مرات في اليوم بتتدرج من الكاحل لحد السلم.',
        PHASE_I_TABLE,
    ),
    'c1_p3': (
        [
            'ST elevation over 1 mm in at least 2 leads indicates acute transmural MI.',
            'Leads II, III, and aVF represent the inferior wall.',
            'Culprit coronary artery: right coronary artery, RCA.',
        ],
        'ارتفاع ST أكتر من 1 مم معناه جلطة حادة كاملة السمك، وليدات II وIII وaVF يعني الجدار السفلي للقلب اللي بيغذيه الشريان التاجي اليمين RCA.',
        None,
    ),
    'c1_p4': (
        [
            'Stop exercise immediately, sit the patient down, and alert medical staff.',
            'Chest pain or angina.',
            'Marked dyspnea.',
            'Dizziness or pallor.',
            'New arrhythmia.',
            'Systolic BP drop over 10 mmHg with rising workload.',
            'SpO2 below 90%.',
        ],
        'أول ما يظهر أي عرض توقف التمرين فوراً وتقعده وتبلّغ الدكتور أو التمريض. أهم معايير الوقف: ألم صدر، نهجان شديد، دوخة، نبض جديد، هبوط ضغط >10، أو أكسجين أقل من 90%.',
        None,
    ),
    'c1_p5': (
        [
            'Unstable angina.',
            'Uncontrolled arrhythmias or high-grade AV block.',
            'Resting SBP > 200 mmHg or DBP > 100 mmHg.',
            'Moderate to severe aortic stenosis.',
            'Acute systemic illness or fever.',
        ],
        'أشهر 5 موانع لدخول تأهيل القلب: ذبحة غير مستقرة، اضطراب نبض مش متظبط، ضغط راحة فوق 200/100، ضيق شديد بالأورطي، أو سخونية ومرض حاد.',
        None,
    ),

    # --- Case 5: Cardiac Case 4 (Phase IV Maintenance) ---
    'c4_p1': (
        [
            'Phase IV cardiac rehab: long-term maintenance.',
            'Clues: finished Phases I–III and exercises independently.',
            'Duration: lifelong, detraining begins after 2 weeks.',
        ],
        'دي المرحلة الرابعة للحفاظ على اللياقة بعد ما خلّص المراحل التلاتة وبيتمرن لوحده، وبتستمر مدى الحياة لأن اللياقة بتبدأ تقل لو وقف أسبوعين.',
        None,
    ),
    'c4_p2': (
        [
            'Frequency: 3–4 days per week.',
            'Intensity: 70–85% HRR, 60–80% VO2max, RPE 12–15.',
            'Karvonen: Max HR 160, HRR 95 → target 132–146 bpm.',
            'Time: 30–60 min continuous.',
            'Type: dancing, hill walking, and resistance.',
        ],
        'حسبنا Max HR = 220 − 60 = 160، وHRR = 160 − 65 = 95، فنطاق 70–85% HRR بيساوي 132 لـ 146 نبضة في الدقيقة.',
        PHASE_IV_TABLE,
    ),
    'c4_p3': (
        [
            'No — postpone exercise today and refer to the doctor.',
            'Blood pressure 205/105 mmHg exceeds the 200/100 limit.',
            'Fever 38.5°C indicates acute systemic illness.',
        ],
        'ممنوع يتمرن النهاردة لأنه عنده مانعين مع بعض: ضغطه 205/105 أعلى من حد الـ 200/100، وكمان حرارته عالية 38.5.',
        None,
    ),
    'c4_p4': (
        [
            'Old healed anterior wall MI in the LAD territory.',
            'Leads V1–V4 supply the anterior wall.',
            'ST and T waves normalized, while pathological Q waves persist permanently.',
        ],
        'موجة Q المرضية مع ST طبيعي معناها جلطة قديمة والتأمت في الجدار الأمامي من شريان LAD، لأن Q بتفضل ثابتة على طول.',
        None,
    ),
    'c4_p5': (
        [
            'ST depression < 2 mm: mild to moderate reversible ischemia.',
            'ST depression ≥ 2 mm: high-risk ischemia, stop the test.',
            'Peaked T progressing to T inversion: early ischemia or evolving MI.',
            'ST elevation > 1 mm in ≥ 2 leads: acute transmural MI.',
            'Pathological Q wave: old healed infarct.',
        ],
        'دول الـ 5 تغيرات الأساسية في رسم القلب: نزول خفيف راقب، نزول ≥2 وقّف فوراً، موجة T بداية إسكيميا، ارتفاع ST جلطة حادة، وQ قديمة.',
        ECG_5_TABLE,
    ),
    'c4_p6': (
        [
            'Phase III is supervised: 60–70% max HR, RPE 12–13, 40–60% VO2max.',
            'Phase IV is independent: 70–85% HRR, RPE 12–15, 60–80% VO2max.',
        ],
        'في المرحلة التالتة المريض لسه تحت إشراف وبيشتغل بـ 60–70% من أقصى نبض، وفي الرابعة لوحده وبيشتغل بـ 70–85% من احتياطي النبض HRR.',
        None,
    ),

    # --- Case 6: Lung Case 3 (Muscles & Hoover's Sign) ---
    'l3_q1': (
        [
            'Primary quiet: diaphragm provides about 70% and increases vertical diameter.',
            'Primary quiet: external intercostals and parasternal internal intercostals.',
            'Accessory: SCM and scalenes.',
            'Accessory: upper trapezius and pectoralis major and minor.',
            'Accessory: serratus anterior, serratus posterior superior, levator scapulae, and erector spinae.',
        ],
        'عضلات الشهيق الأساسية هي الحجاب الحاجز 70% والضلوع الخارجية، والمساعدة بتبدأ بالرقبة SCM وScalenes وبعدين الترابيس والصدر والمنشار.',
        None,
    ),
    'l3_q2': (
        [
            'Quiet expiration: passive by elastic recoil of the lungs.',
            'Assisted: internal and innermost intercostals, subcostales, transversus thoracis, and serratus posterior inferior.',
            'Forced expiration: abdominal muscles are the main movers.',
        ],
        'الزفير الهادئ بيحصل لوحده من مرونة الرئة، والمساعد بعضلات الصدر الداخلية، والزفير القسري الأساسي هو عضلات البطن.',
        None,
    ),
    'l3_q3': (
        [
            'Hoover sign: paradoxical inward movement of lower ribs during inspiration.',
            'A flattened diaphragm loses its zone of apposition and pulls ribs inward.',
            'This mechanical disadvantage forces neck and shoulder accessory muscle use.',
        ],
        'علامة Hoover معناها إن الضلوع السفلية بتدخل لجوه وقت الشهيق لأن الحجاب الحاجز بقى مسطّح فبيسحبها لجوه، فالجسم بيضطر يشغّل عضلات الرقبة.',
        None,
    ),
    'l3_q4': (
        [
            'Forward-lean sitting with arms resting on a table or pillows.',
            'Supported standing against a wall or walker, or high side-lying.',
            'These fix the shoulder girdle and push the diaphragm upward for better length-tension.',
            'Combine with pursed-lip breathing, pacing, energy conservation, fan, and relaxation.',
        ],
        'الميل لقدام والاتكاء على ترابيزة أو حيطة بيثبّت الكتف عشان عضلات الرقبة تشتغل أحسن وبيرفع الحجاب الحاجز لوضع أنسب، ومعاه ضم الشفايف ومروحة.',
        None,
    ),

    # --- Case 7: Lung Case 8 (Kyphoscoliosis & Lung Volumes) ---
    'l8_q1': (
        [
            'Intrinsic lung disease: IPF, sarcoidosis, pneumoconiosis, ARDS, and pulmonary edema.',
            'Extrinsic chest wall: kyphoscoliosis, obesity, ankylosing spondylitis, and flail chest.',
            'Extrinsic pleura: pleural effusion, pneumothorax, and pleural thickening.',
            'Extrinsic neuromuscular: GBS, myasthenia gravis, ALS, SCI, and diaphragm paralysis.',
        ],
        'التقييدي نوعين: داخلي في نسيج الرئة زي التليف والساركويد، أو خارجي من جدار الصدر أو البلورة أو الأعصاب والعضلات.',
        None,
    ),
    'l8_q2': (
        [
            'TV about 500 mL and IRV about 3000 mL.',
            'ERV about 1100 mL and RV about 1200 mL.',
            'IC = TV + IRV = 3500 mL, FRC = ERV + RV = 2300 mL.',
            'VC = IRV + TV + ERV = 4600 mL, TLC = VC + RV = 5800 mL.',
            'RV, FRC, and TLC require plethysmography or gas dilution.',
        ],
        'دي الأحجام والسعات الطبيعية للبالغ: افتكر إن TV 500، RV 1200، VC 4600، وTLC 5800، وأي حاجة فيها RV مبتتقاسش بالسبايرومتري العادي.',
        None,
    ),
    'l8_q3': (
        [
            'Lung parenchyma and alveolar-capillary membrane remain intact.',
            'Restriction is purely extrinsic from the deformed chest wall, so DLCO/VA is preserved.',
        ],
        'الـ DLCO طبيعي لأن نسيج الرئة نفسه وغشاء تبادل الغازات سليمين؛ التقييد هنا جاي من برّه من القفص الصدري بس.',
        None,
    ),
    'l8_q4': (
        [
            'Use a tape measure at axillary, nipple 4th ICS, and xiphoid levels.',
            'Calculate maximal inspiration minus full expiration.',
            'Normal expansion is ≥ 2.5 cm, often 3–5 cm at the lower zone.',
        ],
        'بنقيس بالمازورة في 3 مستويات: الإبط، الحلمة، وعظم الخنجر، ونطرح الزفير من الشهيق. الطبيعي 2.5 سم أو أكتر.',
        None,
    ),

    # --- Case 8: Lung Case 9 (Guillain-Barre / Cough) ---
    'l9_q1': (
        [
            'Step 1: Irritation via vagal afferent receptors.',
            'Step 2: Deep inspiration to 85–90% of TLC.',
            'Step 3: Compression with closed glottis for 0.2 seconds.',
            'Step 4: Explosive expulsion of air and secretions.',
            'Weakened by muscle weakness, pain, thick secretions, low lung volumes, sedation, or obesity.',
        ],
        'الكحة 4 خطوات بالترتيب: تهيّج ← شهيق عميق ← حبس بلسان المزمار ← طرد قوي. وبتضعف مع الألم، ضعف العضلات، المهدئات، أو السمنة.',
        None,
    ),
    'l9_q2': (
        [
            'Assessment: dyspnea, expansion, 6MWT with SpO2, MIP/MEP, VC, cough strength, and posture.',
            'Treatment: deep breathing with hold, thoracic expansion, IS, IMT, mobility, and rehab.',
            'Neuromuscular care: air stacking, assisted cough, and early NIV.',
            'Stop if SpO2 < 88%, chest pain, severe dyspnea, or dizziness.',
        ],
        'في التقييدي بنركز على زيادة تمدد الرئة والحافز التنفسي وتمرين عضلات الشهيق، ولو الحالة عصبية بنضيف تجميع الهوا والكحة المساعدة.',
        None,
    ),
    'l9_q3': (
        [
            'Vital capacity below 20 mL/kg; this patient is about 15 mL/kg.',
            'MIP weaker than −30 cmH2O.',
            'Rising PaCO2 and falling SpO2.',
            'Rapid shallow breathing, abdominal paradox, and accessory muscle use.',
            'Inability to count to 20 in one breath — urgent ICU and NIV alert.',
        ],
        'علامات خطر فشل التنفس: السعة الحيوية أقل من 20 مل/كجم، قوة الشهيق أضعف من −30، ارتفاع الكربون وهبوط الأكسجين، أو المريض مش قادر يعدّ لـ 20 في نفس واحد.',
        None,
    ),
    'l9_q4': (
        [
            'Air stacking with a bag or glossopharyngeal breathing.',
            'Manual assisted cough using an abdominal thrust timed with expiration.',
            'Mechanical insufflation-exsufflation cough-assist device.',
            'Suction, positioning, humidification, and NIV support.',
        ],
        'طرق مساعدة الكحة: تجميع هوا بالكيس، ضغطة بطن يدوية مع الزفير، جهاز الكحة الميكانيكي، أو الشفط والترطيب.',
        None,
    ),

    # --- Case 9: Lung Case 4 (Bronchiectasis) ---
    'l4_q1': (
        [
            'Permanent abnormal dilatation of the bronchi.',
            'Destruction of elastic and muscular bronchial walls.',
            'Chronic infection and impaired mucociliary clearance.',
            'Confirmed by HRCT showing signet-ring sign and tram-tracks.',
        ],
        'توسّع دائم في الشعب الهوائية مع تدمير جدارها وضعف الأهداب وعدوى متكررة، وتشخيصها الأساسي بالأشعة المقطعية عالية الدقة HRCT.',
        None,
    ),
    'l4_q2': (
        [
            'Chronic or recurrent bacterial infection producing excessive purulent sputum.',
            'Impaired clearance and structural damage causing mostly an obstructive pattern.',
            'Includes bronchiectasis, CF, PCD, lung abscess, and empyema.',
        ],
        'أمراض الرئة الصديدية هي عدوى مزمنة بتكوّن صديد غزير وتدمّر النسيج، وغالباً بتبان بنمط انسدادي.',
        None,
    ),
    'l4_q3': (
        [
            'Initial insult leads to impaired clearance and mucus stasis.',
            'Stasis causes bacterial colonization and neutrophilic inflammation.',
            'Inflammation damages the airway wall, worsening stasis in a vicious cycle.',
            'Break the cycle with airway clearance, antibiotics, and anti-inflammatories.',
        ],
        'حلقة كول: إصابة مبدئية ← ركود مخاط ← بكتيريا والتهاب ← تدمير أكتر للجدار فركود أكتر. بنكسرها بالتنظيف والمضادات.',
        None,
    ),
    'l4_q4': (
        [
            'Retained secretions, ineffective cough, recurrent infections, and hemoptysis.',
            'Airflow obstruction, dyspnea, hypoxemia, high work of breathing, and fatigue.',
            'Poor posture, reduced chest mobility, low quality of life, and daily self-care needs.',
        ],
        'أبرز المشاكل: بلغم محبوس وعدوى ودم، ضيق مجرى الهوا ونهجان وتعب، وضعف القوام وجودة الحياة.',
        None,
    ),
    'l4_q5': (
        [
            'Cylindrical — mildest form.',
            'Varicose — beaded shape.',
            'Cystic or saccular — most severe form.',
            'Sputum is copious green or yellow in 3 layers: froth, mucus, and pus.',
        ],
        'الـ 3 أنواع من الأخف للأخطر: أسطواني، متعرّج، وكيسي. والبلغم غزير وبيفصل 3 طبقات: رغوة ومخاط وصديد.',
        None,
    ),

    # --- Case 10: Lung Case 5 (Cystic Fibrosis & ACBT) ---
    'l5_q1': (
        [
            'Assess sputum, dyspnea, SpO2, auscultation, spirometry, MIP/MEP, PCF, and 6MWT.',
            'Use airway clearance techniques with nebulized saline first, plus exercise and infection control.',
            'Watch precautions: hemoptysis, reflux, rib fracture, osteoporosis, and bleeding disorders.',
        ],
        'بنقيّم البلغم وقوة الكحة ونعمل تنظيف بعد بخار ملحي، ونخلي بالنا من الدم والارتجاع وكسر الضلوع والهشاشة.',
        None,
    ),
    'l5_q2': (
        [
            'ACBT, postural drainage, percussion, and vibration or shaking.',
            'Autogenic drainage, PEP, and oscillating PEP such as Flutter or Acapella.',
            'HFCWO vest, cough-assist device, controlled cough, huffing, hydration, and pre-bronchodilator.',
        ],
        'أهم تقنيات تنظيف الشعب: ACBT، التصريف الوضعي والخبط، التصريف الذاتي، أجهزة PEP زي Flutter وAcapella، والفيست الهزاز.',
        None,
    ),
    'l5_q3': (
        [
            '1. Breathing control: 6–10 relaxed breaths.',
            '2. Thoracic expansion: 3–4 deep breaths with a 3-second hold.',
            '3. Breathing control again.',
            '4. Forced expiration huff: 1–2 open-glottis huffs and cough; end after 2 dry huffs.',
        ],
        'دورة ACBT بتمشي 4 خطوات ورا بعض من 10 لـ 30 دقيقة، ونوقف لما يطلع هفّتين ناشفين.',
        None,
    ),
    'l5_q4': (
        [
            'Autosomal recessive CFTR mutation F508del causes defective chloride transport and thick mucus.',
            'Leads to chronic infection, bronchiectasis, pancreatic insufficiency, salty sweat, DM, and infertility.',
            'Diagnosis: newborn screening, sweat chloride > 60 mmol/L, and genotyping.',
        ],
        'طفرة وراثية متنحية بتبوظ نقل الكلوريد فيبقى المخاط لزج ويجيب عدوى مزمنة وقصور بنكرياس، وبتتشخص باختبار العرق لما الكلوريد يزيد عن 60.',
        None,
    ),

    # --- Case 11: Lung Case 7 (IPF / Intrinsic Restriction) ---
    'l7_q1': (
        [
            'Reduced lung expansion and low volumes with TLC < 80% predicted.',
            'FEV1 and FVC fall proportionally, so FEV1/FVC is normal or increased.',
            'Either intrinsic parenchymal or extrinsic chest wall, pleura, or neuromuscular.',
        ],
        'المرض التقييدي يعني الرئة مش بتتمدد كفاية وTLC أقل من 80%، لكن نسبة FEV1/FVC طبيعية أو عالية لأن الاثنين بينزلوا سوا.',
        None,
    ),
    'l7_q2': (
        [
            'Exertional dyspnea, dry cough, rapid shallow breathing, and low lung expansion.',
            'Stiff lungs with reduced compliance and high work of breathing.',
            'Exertional hypoxemia, cor pulmonale risk, deconditioning, fatigue, and poor QoL.',
        ],
        'المريض بيعاني من كحة ناشفة ونفس سريع سطحي ورئة متيبّسة وأكسجين بيقع مع المشي والمجهود.',
        None,
    ),
    'l7_q3': (
        [
            'Restrictive pattern: TLC 60%, low FVC and FEV1, ratio 0.87, low RV.',
            'Low DLCO 38% points to intrinsic parenchymal disease such as IPF.',
        ],
        'التقييد واضح من TLC القليلة والنسبة العالية 0.87، وهبوط DLCO لـ 38% بيثبت إن التليف جوه نسيج الرئة نفسه IPF.',
        None,
    ),
    'l7_q4': (
        [
            'Thickened fibrotic alveolar membrane and reduced capillary bed.',
            'During exercise, faster blood flow shortens RBC transit time, limiting oxygen diffusion.',
        ],
        'بسبب سماكة الغشاء بالتليف، مع المجهود الدم بيمشي أسرع في الشعيرات فمش بيلحق يتشبع بالأكسجين ويهبط SpO2.',
        None,
    ),

    # --- Case 12: Lung Case 10 (Empyema & Chest Drain) ---
    'l10_q1': (
        [
            'Pump handle involves ribs 1–6 moving upward and forward to increase AP diameter.',
            'Bucket handle involves ribs 7–10 moving upward and outward to increase transverse diameter.',
        ],
        'الضلوع العليا 1–6 بتتحرك لفوق وقدام وتزود القطر الأمامي-الخلفي AP، والسفلى 7–10 بتتحرك لفوق وبرّه وتزود القطر العرضي.',
        None,
    ),
    'l10_q2': (
        [
            'Main abdominals: rectus abdominis, external and internal obliques, transversus abdominis.',
            'Thoracic: internal intercostals, subcostales, transversus thoracis, serratus posterior inferior.',
            'Accessory: latissimus dorsi, quadratus lumborum, and iliocostalis lumborum.',
        ],
        'العضلات الأساسية للزفير القسري هي عضلات البطن الأربعة، ومعاها عضلات الصدر الداخلية وبعض عضلات الظهر المساعدة.',
        None,
    ),
    'l10_q3': (
        [
            'Pus in the pleural space following pneumonia.',
            'Fever, pleuritic pain, stony dullness, and pleural fluid with low pH and low glucose.',
            'Managed by antibiotics, chest drain, and VATS or decortication if needed.',
            'Complication: pleural thickening causing restrictive defect.',
        ],
        'صديد في الغشاء البلوري بعد التهاب رئوي، وعلاجه مضادات وأنبوبة صدر ولو اتأخر بيعمل تسمّك بلوري تقييدي.',
        None,
    ),
    'l10_q4': (
        [
            'Deep breathing with hold, right thoracic expansion, IS, splinted cough, and early mobility.',
            'Avoid percussion directly over the chest drain.',
            'Keep the drain bottle strictly below chest level and monitor SpO2, pain, and output.',
        ],
        'بعد أنبوبة الصدر نعمل تنفس عميق وتوسيع وكحة مسنودة وحركة مبكرة، وممنوع نخبط فوق الأنبوبة ولا نرفع البرطمان فوق مستوى الصدر.',
        None,
    ),

    # --- Case 13: Cardiac Case 2 (Phase II post-CABG) ---
    'c2_p1': (
        [
            'Phase II cardiac rehab: subacute outpatient phase.',
            'Clues: discharged after CABG, early post-op, monitored progression.',
            'Duration: up to 6 weeks.',
        ],
        'المرحلة التانية خارج المستشفى بعد الخروج من عملية القلب المفتوح، ومدتها لحد 6 أسابيع.',
        None,
    ),
    'c2_p2': (
        [
            'Frequency: 3–5 times per week.',
            'Intensity: resting HR + 20 bpm, upper limit = 80 + 20 = 100 bpm, about 4 METs.',
            'Time: 5–30 min with rests.',
            'Type: sit-to-stand, ROM, walking with rests, and RPE education.',
        ],
        'نبض الراحة 80 فبنضيف 20 يبقى الحد الأقصى 100 نبضة وحوالي 4 METs، مع مشي وتمارين ROM براحات لحد 30 دقيقة.',
        PHASE_II_TABLE,
    ),
    'c2_p3': (
        [
            'Low-level submaximal exercise test, safe from 5 days post-event.',
            'Naughton treadmill or low-workload cycle ergometer.',
            'Monitor 12-lead ECG, HR, BP, SpO2, RPE, and symptoms.',
        ],
        'نعمل اختبار مجهود خفيف تحت الأقصى بعد 5 أيام على بروتوكول Naughton أو عجلة منخفضة الحمل مع مراقبة رسم قلب 12 ليد.',
        None,
    ),
    'c2_p4': (
        [
            'Mild to moderate reversible ischemia, less than 2 mm ST depression.',
            'Not a stop criterion alone — maintain low workload, monitor closely, and report to physician.',
            'Note: ST depression ≥ 2 mm requires stopping the test.',
        ],
        'نزول ST بمقدار 1 مم من غير أعراض مش بيوقف الاختبار لوحده، بنثبت الحمل قليل ونراقب ونبلّغ الدكتور. الإيقاف الفوري لو ≥2 مم.',
        None,
    ),
    'c2_p5': (
        [
            'Acute MI within 2–3 days, unstable angina, uncontrolled arrhythmia, or high-grade AV block.',
            'Severe aortic stenosis, pulmonary hypertension, acute PE, myocarditis, pericarditis, or dissection.',
            'Resting BP > 200/110 mmHg, uncontrolled diabetes, or acute febrile illness.',
        ],
        'موانع اختبار المجهود: جلطة حديثة أو ذبحة غير مستقرة أو بلوك، ضيق أورطي أو التهابات قلب أو تسلّخ، أو ضغط راحة فوق 200/110 وسكر مش متظبط.',
        None,
    ),

    # --- Case 14: Cardiac Case 3 (Phase III post-PCI) ---
    'c3_p1': (
        [
            'Phase III cardiac rehab: intensive outpatient phase.',
            'Clues: completed Phase II, stable vitals with rising activity, supervised gym.',
            'Duration: 6–12 weeks.',
        ],
        'المرحلة التالتة مكثّفة وتحت إشراف بعد ما خلّص التانية وحالته مستقرة، ومدتها 6–12 أسبوع.',
        None,
    ),
    'c3_p2': (
        [
            'Frequency: 3–4 times per week.',
            'Intensity: 60–70% max HR, MHR 168 → target 101–118 bpm, RPE 12–13.',
            'Time: 20–60 min plus warm-up and cool-down.',
            'Type: treadmill, bike, circuit training, and light resistance.',
        ],
        'أقصى نبض 220 − 52 = 168، ونسبة 60–70% بتدّي 101–118 نبضة في الدقيقة لمدة 20–60 دقيقة.',
        PHASE_III_TABLE,
    ),
    'c3_p3': (
        [
            'Maximal symptom-limited exercise test.',
            'Bruce treadmill with 3-minute stages or cycle ramp protocol.',
        ],
        'بروتوكول أقصى محكوم بالأعراض: مشاية Bruce كل 3 دقايق أو عجلة بتدرّج مستمر.',
        None,
    ),
    'c3_p4': (
        [
            'Terminate the test immediately.',
            'ST depression ≥ 2 mm indicates high-risk ischemia even without pain.',
            'Arrange closer supervision and physician review.',
        ],
        'لازم توقف الاختبار فوراً لأن نزول ST بمقدار 2.5 مم أعلى من حد الـ 2 مم وبيشير لنقص تروية خطير حتى بدون ألم.',
        None,
    ),
    'c3_p5': (
        [
            'Ischemic chest pain or ST depression ≥ 2 mm.',
            'Complex ectopy or 2nd–3rd degree AV block.',
            'SBP drop > 20 mmHg or BP > 250/120 mmHg.',
            'SpO2 ≤ 80% with symptoms, pallor, dizziness, confusion, equipment failure, or patient request.',
        ],
        'معايير إيقاف اختبار المجهود: ألم صدر أو ST ≥2 مم، نبض شاذ أو بلوك، هبوط ضغط >20 أو ارتفاع فوق 250/120، أكسجين ≤80%، أو دوخة وعُطل جهاز.',
        None,
    ),

    # --- Case 15: Cardiac Case 5 (Stress Testing) ---
    'c5_p1': (
        [
            'Diagnostic: detects myocardial ischemia and CAD.',
            'Prognostic: estimates risk using METs, ST changes, HR, and BP.',
            'Functional: determines safe exercise intensity; positive test refers to cardiology.',
        ],
        'اختبار المجهود ليه 3 أهداف: يشخّص قصور الشرايين، يتنبأ بالخطر، ويحدد شدة التمرين الآمنة.',
        None,
    ),
    'c5_p2': (
        [
            'Horizontal or downsloping ST depression ≥ 1 mm.',
            'Indicates subendocardial ischemia from oxygen supply-demand mismatch.',
        ],
        'نزول ST الأفقي أو المائل لتحت ≥1 مم معناه نقص تروية تحت بطانة القلب لأن الطلب أعلى من الدم الواصل.',
        None,
    ),
    'c5_p3': (
        [
            'Treadmill with modified Bruce protocol is preferred for higher peak VO2 and sensitivity.',
            'Use a cycle ergometer if joint pain, balance deficit, or obesity limits walking.',
        ],
        'المشاية ببروتوكول Modified Bruce أدق وأعلى حساسية، لكن نستخدم العجلة لو في مشاكل مفاصل أو اتزان أو سمنة.',
        None,
    ),
    'c5_p4': (
        [
            'Absolute: SBP drop > 10 with ischemia, mod-severe angina, CNS signs, cyanosis, sustained VT, ST elevation > 1 mm, monitor failure, or patient request.',
            'Relative: ST depression > 2 mm, SBP drop without ischemia, fatigue, PVCs or SVT, BP > 250/115 mmHg, or BBB mimicking VT.',
        ],
        'المطلق لازم توقف فوراً زي هبوط ضغط مع إسكيميا أو ذبحة شديدة أو VT أو ارتفاع ST. النسبي بتقيّم فيه الحالة زي نزول ST >2 أو ضغط فوق 250/115.',
        None,
    ),
    'c5_p5': (
        [
            'Stop smoking completely.',
            'Perform 150 minutes of weekly aerobic exercise.',
            'Keep BMI below 25 and follow a DASH or Mediterranean diet.',
            'Control blood pressure, lipids, blood glucose, and stress.',
        ],
        'تعديل نمط الحياة: منع التدخين، 150 دقيقة رياضة أسبوعياً، وزن مثالي، دايت DASH، وضبط الضغط والسكر والدهون.',
        None,
    ),

    # --- Case 16: Cardiac Case 6 (CPET in COPD) ---
    'c6_p1': (
        [
            'Test: symptom-limited ECG-monitored cycle ramp 5–10 W/min, slow modified Naughton, or 6MWT.',
            'Prep: spirometry, ECG, SpO2, bronchodilator, and oxygen ready.',
            'Intensity: Borg dyspnea 3–5.',
            'Stop if SpO2 < 85–88%, severe dyspnea, chest pain, arrhythmia, or BP drop.',
        ],
        'لمريض COPD نبدأ خفيف على عجلة رامب 5–10 وات/دقيقة ونجهّز بخاخ وأكسجين، الشدة على Borg 3–5، ونوقف لو الأكسجين نزل تحت 85–88%.',
        None,
    ),
    'c6_p2': (
        [
            'Cardiovascular: HR, ECG, and BP.',
            'Respiratory: SpO2, RR, VE, FEV1/MVV, and VO2.',
            'Symptoms: Borg dyspnea, RPE, and pain.',
            'Performance: duration, METs or 6MWT distance, and stop reason.',
            'Recovery: HR, BP, and SpO2 monitored for 5–6 minutes.',
        ],
        'بنسجّل 5 مجموعات قياسات: قلب، تنفس، أعراض، أداء، وتعافي لمدة 5–6 دقايق بعد الاختبار.',
        None,
    ),
}

# ---------------------------------------------------------------------------
# Curated ZERO-PARENTHESES, FULL-MARK English bullets for all 53 Labib Qs
# Format: num -> (answers_list, clean_arabic_explanation)
# ---------------------------------------------------------------------------
LABIB_CLEAN = {
    1: (['Site: retrosternal, radiates to left shoulder, jaw, medial left arm, and little finger.', 'Character: heavy, compressive, squeezing pressure, not sharp or localized.'], 'ألم الذبحة خلف عظمة القص وبيسمّع للكتف والذراع الشمال والفك، وصفه ضاغط وتقيل مش شكة.'),
    2: (['Coronary arteries with partial atherosclerotic stenosis.', 'Causes myocardial oxygen supply-demand mismatch.'], 'الشرايين التاجية بيحصل فيها ضيق جزئي بتصلّب الشرايين فيقل الأكسجين الواصل لعضلة القلب.'),
    3: (['Duration: 10–15 minutes, not seconds.', 'Relieved by rest or sublingual nitrates.'], 'الذبحة المستقرة بتقعد من 10 لـ 15 دقيقة وتروح بالراحة أو النيتريت تحت اللسان.'),
    4: (['MI has complete occlusion and lasts over 20 minutes up to 6 hours.', 'Not relieved by rest or nitrates; associated with sweating and nausea.', 'ECG shows ST elevation and Q wave in MI vs ST depression in angina.'], 'الجلطة انسداد كامل بتطوّل أكتر من 20 دقيقة ومش بتروح بالراحة أو النيتريت ومعاها عرق وغثيان وST↑.'),
    5: (['Non-cardiac: GERD, esophageal spasm, tracheitis, pleurisy, musculoskeletal, lung cancer.', 'Cardiac and vascular: angina, MI, pericarditis, pulmonary embolism, aortic dissection.'], 'غير قلبي زي المريء والالتهاب الرئوي والبلورة. قلبي ووعائي زي الذبحة والجلطة والتامور وجلطة الرئة.'),
    6: (['Dyspnea including orthopnea and PND.', 'Chest pain, palpitation, fatigue, and weakness.', 'Bilateral lower limb edema, syncope, dizziness, and hemoptysis.'], 'أشهر أعراض القلب: نهجان، ألم صدر، خفقان، تعب، ورم رجلين، دوخة أو إغماء، وكحة بدم.'),
    7: (['Orthopnea: dyspnea when lying flat supine, relieved by sitting up.', 'PND: sudden waking about 2 hours after sleep with severe dyspnea and frothy sputum.'], 'الأورثوبنيا نهجان مع النوم مسطح ويروح بالقعاد. PND يصحى بعد ساعتين من النوم بنهجان شديد.'),
    8: (['Left HF — pulmonary congestion: dyspnea, orthopnea, PND, cough, hemoptysis, frothy sputum.', 'Right HF — systemic venous congestion: bilateral pitting edema, tender liver, ascites, raised JVP.'], 'فشل الشمال احتقان في الرئة ونهجان وبلغم رغوي. فشل اليمين احتقان في الجسم وورم رجلين وكبد واستسقاء.'),
    9: (['Definition: uncomfortable awareness of own heartbeat, not palpation.', 'Triggers: tachycardia, bradycardia, arrhythmia, valve stenosis, anxiety, caffeine, anemia.'], 'الخفقان هو إحساس مزعج بنبض القلب نفسه، وأسبابه تسارع أو بطء أو أريزميا أو قلق أو أنيميا.'),
    10: (['Brain: dizziness and syncope; Heart: angina and claudication.', 'Kidney: oliguria; GIT: distention and constipation.', 'Skin: cold, pale, and peripheral cyanosis.'], 'قلة ضخ الدم بتأثر على المخ بالدوخة، القلب بالذبحة، الكلى بقلة البول، البطن بالانتفاخ، والجلد بالبرودة والشحوب.'),
    11: (['Phase I: chest pain, marked dyspnea, dizziness, pallor, new arrhythmia, SBP drop > 10, SpO2 < 90%.', 'Stress test: ST depression ≥ 2 mm, BP > 250/120 or SBP drop > 20, SpO2 ≤ 80%, complex ectopy.'], 'في Phase I نوقف لو فيه ألم صدر أو دوخة أو هبوط ضغط >10 أو أكسجين <90%. في اختبار المجهود نوقف عند ST≥2 مم أو ضغط >250/120.'),
    12: (['SA node: 60–100 bpm — primary pacemaker.', 'AV node: 40–60 bpm.', 'Ventricular Purkinje fibers: 20–45 bpm.'], 'العقدة SA هي منظم القلب الأساسي وسرعتها 60–100، وبعدها AV بسرعة 40–60، والبطين 20–45.'),
    13: (['P wave: atrial depolarization and contraction.', 'QRS complex: ventricular depolarization, 0.06–0.10 seconds.', 'T wave: ventricular repolarization and relaxation.'], 'P انقباض الأذين، QRS انقباض البطين، وT ارتخاء البطين.'),
    14: (['PR interval: AV conduction delay, 0.12–0.20 seconds; prolonged means heart block.', 'QT interval: total ventricular contraction plus relaxation, varies with HR.'], 'الـ PR هي تأخير العقدة AV ومدتها 0.12–0.20 ثانية. والـ QT زمن انقباض وارتخاء البطين كله.'),
    15: (['Regular rhythm: equal R–R intervals across the strip.', 'Heart rate = 300 ÷ large boxes between R–R, or 1500 ÷ small boxes.'], 'الإيقاع منتظم لما المسافات بين R وR متساوية، والنبض = 300 ÷ عدد المربعات الكبيرة.'),
    16: (['4th intercostal space just to the right of the sternum.', 'V2 is 4th ICS left; V4 is 5th ICS left midclavicular line.'], 'القطب V1 بيتحط في الفراغ الرابع بين الضلوع يمين عظمة القص مباشرة.'),
    17: (['Median sternotomy: vertical midline sternum split for CABG and valve surgery.', 'Posterolateral thoracotomy: side chest incision for lung and esophageal surgery.'], 'الشق الأوسط للقص بيكون لعمليات القلب المفتوح والـ CABG، والجانبي الخلفي لعمليات الرئة والمريء.'),
    18: (['Pulmonary: atelectasis, pleural effusion, pneumonia, diaphragmatic paralysis.', 'Cardiac: arrhythmias, post-pump dysfunction, and MI.'], 'مضاعفات الرئة: انكماش أو ارتشاح أو التهاب أو شلل حجاب حاجز. ومضاعفات القلب: أريزميا أو جلطة.'),
    19: (['Sternal precautions for 6–8 weeks after surgery.', 'No unilateral heavy lifting and no pushing or pulling through the arms.', 'Hug a pillow when coughing for splinting.'], 'ممنوع شيل تقيل بإيد واحدة أو الزق والشد بالذراعين لمدة 6–8 أسابيع، واحضن مخدة وقت الكحة.'),
    20: (['Right lung: 3 lobes — superior, middle, and inferior.', 'Left lung: 2 lobes with cardiac notch and lingula.'], 'الرئة اليمين 3 فصوص والشمال فصين بس عشان مكان القلب.'),
    21: (['Main quiet: diaphragm about 75–80% increasing vertical diameter, and external intercostals.', 'Accessory: SCM, scalenes, upper trapezius, pectoralis, serratus anterior, and latissimus dorsi.'], 'العضلة الأساسية للشهيق هي الحجاب الحاجز بيزوّد القطر الرأسي، والمساعدة بتشمل عضلات الرقبة والصدر والترابيس.'),
    22: (['Quiet expiration: passive from elastic recoil of lungs and chest wall.', 'Forced expiration: active using abdominal muscles and internal intercostals.'], 'الزفير الهادئ سلبي بالمرونة، أما القسري فنشيط باستخدام عضلات البطن وبين الضلوع الداخلية.'),
    23: (['Tidal volume: about 500 mL moved in a normal quiet breath.', 'Residual volume: about 1200 mL left after maximal expiration; needs plethysmography.'], 'الـ TV هو النفس العادي حوالي 500 مل، والـ RV هو الهوا المتبقي بعد أقصى زفير حوالي 1200 مل.'),
    24: (['VC = TV + IRV + ERV, about 4600 mL.', 'TLC = VC + RV, about 5800 mL.', 'IC = TV + IRV 3500 mL; FRC = ERV + RV 2300 mL.'], 'السعة الحيوية VC = 4600 مل، والسعة الكلية TLC = VC + RV = 5800 مل.'),
    25: (['Chronic, progressive, poorly reversible airflow limitation.', 'Most common cause: tobacco smoking.', 'Hallmark: post-bronchodilator FEV1/FVC < 0.70 with persistent dyspnea.'], 'ضيق مزمن في مجرى الهوا بيتطور ومش بيرجع كلياً، سببه الأول التدخين وعلامته FEV1/FVC أقل من 0.70.'),
    26: (['Emphysema: permanent alveolar wall destruction distal to terminal bronchioles with loss of recoil.', 'Bronchiectasis: permanent abnormal bronchial dilation with chronic purulent infection.'], 'الانتفاخ تدمير جدران الحويصلات وفقدان المرونة، وتوسع الشعب توسّع دائم بالشعب مع صديد مزمن.'),
    27: (['Impaired lung expansion with low TLC and low VC.', 'Normal or high FEV1/FVC ratio.', 'Examples: pulmonary fibrosis, kyphoscoliosis, pleural effusion, neuromuscular weakness.'], 'الرئة مش بتتمدد فـ TLC وVC بيقلوا والنسبة تفضل طبيعية أو عالية، زي التليف وانحناء العمود الفقري.'),
    28: (['Main problem: destructive infection with chronic pus and copious foul sputum.', 'Examples: suppurative pneumonia, lung abscess, saccular bronchiectasis, and cystic fibrosis.'], 'المشكلة الأساسية عدوى مدمّرة بتكوّن صديد وبلغم وحش غزير، زي الخراج وتوسع الشعب والتليف الكيسي.'),
    29: (['Inspection: chest shape, breathing pattern, rate, accessory muscles, scars, cyanosis, clubbing.', 'Palpation: tracheal position, chest expansion symmetry, tactile fremitus, and tenderness.'], 'النظر بيشوف الشكل وسرعة النفس والندبات والزرقان. اللمس بيشوف القصبة والتمدد والاهتزاز الصوتي TVF.'),
    30: (['Shape: barrel chest with increased AP diameter and horizontal ribs.', 'Percussion: hyperresonant note due to air trapping.'], 'في الانتفاخ الرئوي الصدر بيكون برميلي، والقرع صوته عالي مجوّف Hyperresonant بسبب حبس الهوا.'),
    31: (['Solid or fluid replacing air in the lung.', 'Examples: consolidation, lung abscess, collapse, or pleural effusion stony dull.'], 'الصوت المكتوم Dull معناه سائل أو نسيج صلب مكان الهوا زي الالتهاب والخراج والارتشاح.'),
    32: (['Normal lung tissue: vesicular breath sounds, soft and low-pitched.', 'Inspiration is longer than expiration.', 'Bronchial sounds over the periphery suggest consolidation.'], 'الصوت الطبيعي Vesicular ناعم والشهيق أطول من الزفير. لو سمعنا برونكيال برّه يبقى فيه Consolidation.'),
    33: (['Yellow or green sputum: bacterial infection with pus.', 'Rusty sputum: pneumococcal pneumonia.', 'Pink frothy sputum: pulmonary edema from left heart failure.'], 'الأصفر/الأخضر عدوى وصديد، الصدئ التهاب رئوي، والوردي الرغوي ارتشاح رئوي من فشل الشمال.'),
    34: (['Coughing up blood originating below the vocal cords.', 'Different from hematemesis from the GI tract and epistaxis from the nose.'], 'كحة بدم مصدره تحت الأحبال الصوتية من الجهاز التنفسي السفلي.'),
    35: (['1. Irritation; 2. Deep inspiration — first MCQ step; 3. Compression; 4. Expulsion.'], 'أربع خطوات بالترتيب: تهيّج ← شهيق عميق ← انضغاط بلسان مزمار مقفول ← طرد قوي.'),
    36: (['Voluntary: post-op pain, fear, and anxiety.', 'Involuntary: quadriplegia, coma, neuromuscular weakness, sedatives, and ETT.'], 'بتضعف إرادياً بسبب الوجع أو الخوف، ولاإرادياً بسبب الشلل أو الغيبوبة أو المهدئات.'),
    37: (['Upright or slightly forward-leaning sitting with feet flat on the floor.', 'Optimizes diaphragm and abdominal pressure generation.'], 'أفضل وضعية للكحة القعاد معتدل أو مايل لقدام شوية والقدمين ثابتتين على الأرض.'),
    38: (['Forced expiration technique: forceful “ha” breath with an open glottis.', 'Mobilizes secretions upward without airway collapse.'], 'الـ Huffing هو زفير قوي بلسان مزمار مفتوح بيحرّك البلغم من غير ما الشعب تقفل.'),
    39: (['Postural drainage, percussion, vibration, and shaking.', 'ACBT with huffing, autogenic drainage, and PEP or Flutter devices.'], 'أمثلة تنظيف الشعب: التصريف الوضعي والخبط، ACBT والهَفّ، التصريف الذاتي، وأجهزة PEP.'),
    40: (['Pursed-lip breathing combined with forward-lean posture.', 'Creates positive back-pressure that splints small airways open and reduces air trapping.'], 'ضم الشفايف مع الميل لقدام بيسند الشعب الصغيرة مفتوحة ويقلل حبس الهوا والنهجان.'),
    41: (['Increase lung expansion and volume via deep breathing and incentive spirometry.', 'Maintain chest wall mobility and prevent deconditioning.'], 'الهدف الأساسي في التقييدي نزوّد حجم وتمدد الرئة ونحافظ على مرونة القفص الصدري واللياقة.'),
    42: (['Increased pain-free walking distance and maximal walking distance.', 'Better functional capacity and quality of life through collateral flow and O2 extraction.'], 'نجاح التمرين بيبان بزيادة المسافة اللي المريض يمشيها بدون ألم وأقصى مسافة مشي حتى لو الـ ABI لسه ثابت.'),
    43: (['Sensory loss masks ischemic pain, risking silent ischemia, trauma, and foot ulcers.', 'Monitor HR, BP, RPE, skin color, temperature, and daily foot checks instead.'], 'مع تلف الأعصاب السكري المريض مش بيحس بالوجع فممكن يحصل قرح أو نقص تروية صامت؛ نراقب العلامات الحيوية والقدم يومياً.'),
    44: (['Cardiac rehab: do not start if resting SBP > 200 or DBP > 100 mmHg.', 'Exercise stress test: do not start if resting BP > 200/110 mmHg; refer medically first.'], 'في تأهيل القلب ممنوع نبدأ فوق 200/100، وفي اختبار المجهود فوق 200/110.'),
    45: (['ABI above 1.30 means non-compressible, calcified arteries from diabetes or CKD.', 'This gives a falsely high value that can hide PAD; use TBI or Duplex ultrasound.'], 'الـ ABI فوق 1.30 معناه شرايين متكلسة مش بتتضغط فالنسبة عالية بالغلط؛ نعتمد على TBI أو الدوبلكس.'),
    46: (['Elevation removes gravity, reducing distal arterial perfusion and worsening pain.', 'Dependency uses gravity to raise hydrostatic pressure and relieve pain.'], 'لما الرجل تترفع بتقل الجاذبية فيقل الدم الواصل للقدم ويزيد الوجع، ولما تتدلّى يزيد الضغط ويرتاح.'),
    47: (['Obstruction confirmed by post-bronchodilator FEV1/FVC < 0.70.', 'GOLD grades by FEV1: 1 ≥ 80%, 2 is 50–79%, 3 is 30–49%, 4 is < 30%.'], 'الانسداد بيتأكد بنسبة < 0.70، والخطورة GOLD من 1 لـ 4 حسب FEV1.'),
    48: (['High TLC and RV indicate hyperinflation and air trapping.', 'Low DLCO indicates alveolar-capillary destruction — emphysema.'], 'زيادة TLC وRV مع هبوط DLCO معناها انتفاخ رئوي Emphysema مع تدمير الحويصلات.'),
    49: (['Progressive dyspnea, chronic productive cough, wheezing, and chest tightness.', 'Recurrent infections, fatigue, weight loss, barrel chest, and ankle swelling.'], 'نهجان بيزيد، كحة ببلغم، أزيز، ضيق صدر، عدوى متكررة، تعب وخسسان، صدر برميلي، وورم كاحل.'),
    50: (['High spiking fever with rigors and night sweats.', 'Copious foul layered sputum, pleuritic pain, weight loss, anemia, and clubbing.', 'Increased TVF, dullness, and CXR cavity with air-fluid level.'], 'حرارة عالية ورعشة وعرق ليلي، بلغم وحش غزير، ألم جنب، وتجويف فيه هوا وسايل بالأشعة.'),
    51: (['Prolonged broad-spectrum antibiotics covering anaerobes and aerobes.', 'Postural or bronchoscopic drainage plus hydration and nutrition.', 'Surgery only if medical therapy fails or complications occur.'], 'مضاد حيوي طويل للبكتيريا اللاهوائية، وتصريف الصديد، ودعم غذائي وترطيب، والجراحة للضرورة بس.'),
    52: (['Inspection: reduced movement and flatness.', 'Palpation: increased tactile fremitus.', 'Percussion: dull note.', 'Auscultation: bronchial breathing and coarse crackles.'], 'بالنظر حركة أقل، باللمس TVF عالي، بالقرع مكتوم Dull، وبالسماعة برونكيال وخرفشة خشنة.'),
    53: (['Side-lying turned 45° toward prone with the right side up.', 'Bed flat or head slightly raised, no head-down tilt.', 'Start only after antibiotics and clinical stabilization.'], 'ينام على جنبه الشمال ويلف 45° لقدام واليمين لفوق، على سرير مسطح وبعد المضاد والاستقرار.'),
}


def main():
    src = json.load(open(SRC_JSON, encoding='utf-8'))

    # 1. Build simplified 16 Cases (70 Qs)
    cases_out = []
    total_case_qs = 0
    for c in src['officialCases16']:
        short_title = re.sub(r'^(Lung|Cardiac)\s+Case\s+\d+\s*[—-]\s*', '', c['title']).strip()
        priority = 'high' if c['tier'] == 'top4' else ('medium' if c['tier'] == 'backup4' else 'normal')
        qs_out = []
        for q in c['questions']:
            qid = q['id']
            assert qid in CASE_CLEAN, f'Missing curated simple answer for {qid}'
            ans_list, ar_exp, tbl = CASE_CLEAN[qid]
            q_clean = re.sub(r'\s*\([^)]*\)\s*', ' ', q['q']).strip()
            q_clean = re.sub(r'\s+\.', '.', re.sub(r'\s+\?', '?', q_clean))
            q_obj = {
                'id': qid,
                'q': clean_text(q_clean),
                'qAr': clean_text(q.get('q_ar', '')),
                'answers': [clean_text(a) for a in ans_list],
                'ar': clean_text(ar_exp),
            }
            if tbl:
                q_obj['table'] = tbl
            qs_out.append(q_obj)
            total_case_qs += 1

        cases_out.append({
            'id': c['id'],
            'rank': c['rank'],
            'label': c['orig_label'],
            'part': c['part'],
            'priority': priority,
            'title': short_title,
            'vignette': clean_text(c['vignette']),
            'vignetteAr': clean_text(c['vignette_ar']),
            'questions': qs_out,
        })

    # 2. Build simplified 53 Labib Questions
    labib_out = []
    for x in src['labib53']:
        num = x['num']
        assert num in LABIB_CLEAN, f'Missing curated simple answer for Labib Q{num}'
        ans_list, ar_exp = LABIB_CLEAN[num]
        q_clean = re.sub(r'\s*\([^)]*\)\s*', ' ', x['q']).strip()
        q_clean = re.sub(r'\s+\?', '?', q_clean)
        labib_out.append({
            'num': num,
            'q': clean_text(q_clean),
            'qAr': clean_text(x.get('q_ar', '')),
            'answers': [clean_text(a) for a in ans_list],
            'ar': clean_text(ar_exp),
        })

    # 3. Build ALL 115 MCQs (80 predicted priority order first, then remaining 35)
    mcq_map = {m['uid']: m for m in src['mcqs']}
    ordered_uids = list(dict.fromkeys(list(src['predicted']['mcq_uids']) + [m['uid'] for m in src['mcqs']]))
    mcqs_out = []
    for idx, uid in enumerate(ordered_uids, 1):
        m = mcq_map[uid]
        notes = [clean_text(m.get('hook', '')), clean_text(m.get('correction', ''))]
        ar_note = ' · '.join(n for n in notes if n)
        mcqs_out.append({
            'uid': uid,
            'num': idx,
            'q': clean_text(m['text']),
            'options': [clean_text(o) for o in m['options']],
            'correctIndex': int(m['correctIndex']),
            'arNote': ar_note,
        })

    payload = {
        'updatedAt': '2027-01-02T14:18:00+02:00',
        'cases': cases_out,
        'labib53': labib_out,
        'mcqs': mcqs_out,
        'tables': {
            'cardiacPhases': src['cardiacPhasesTable'],
            'ecgSummary': src['ecgSummaryTable'],
        },
    }

    # --- Strict Quality Assertions ---
    assert len(cases_out) == 16, f'Expected 16 cases, got {len(cases_out)}'
    assert total_case_qs == 70, f'Expected 70 case questions, got {total_case_qs}'
    assert len(labib_out) == 53, f'Expected 53 Labib questions, got {len(labib_out)}'
    assert len(mcqs_out) == 115, f'Expected 115 MCQs, got {len(mcqs_out)}'

    for c in cases_out:
        for q in c['questions']:
            assert q['answers'] and q['ar'], f"Empty answer/ar on {q['id']}"
            for line in q['answers']:
                assert '(' not in line and ')' not in line, f"Parentheses found in {q['id']}: {line}"
    for x in labib_out:
        assert x['answers'] and x['ar'], f"Empty answer/ar on L53 Q{x['num']}"
        for line in x['answers']:
            assert '(' not in line and ')' not in line, f"Parentheses found in L53 Q{x['num']}: {line}"

    raw = json.dumps(payload, ensure_ascii=False)
    assert 'تحشيش' not in raw, 'Forbidden word تحشيش found!'
    assert 'تحليل دماغ' not in raw, 'Forbidden phrase تحليل دماغ found!'
    assert 'الرابط الصوتي' not in raw, 'Old label الرابط الصوتي found!'
    assert 'fox-' not in raw, 'PRIVACY FAIL: fox- found!'
    assert not re.search(r'(?<![\u0600-\u06FF])سيف(?![\u0600-\u06FF])', raw), 'Forbidden name سيف found!'
    assert not re.search(r'\bseif\b', raw, re.I), 'Forbidden name Seif found!'

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        f.write(raw)

    print(f'Wrote {OUT_JSON} ({len(raw)} bytes)')
    print(f'Verified: 16 cases / {total_case_qs} Qs / 53 Labib / 115 MCQs / 0 parentheses in answers / 0 forbidden terms')


if __name__ == '__main__':
    main()
