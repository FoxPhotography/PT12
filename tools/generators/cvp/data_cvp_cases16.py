# -*- coding: utf-8 -*-
"""
Bilingual Phonetic Memorization Dataset for Dr. Mahmoud Labib's Official Jan 2, 2027
16-Case File (Cardiopulmonary_Case_Studies__Merged___Concise_.pdf, 9 pages).

Every case includes:
  - vignette (EN) + vignette_ar (AR)
  - Strictly priority-ranked: top4 (#1-#4), backup4 (#5-#8), rest8 (#9-#16)
Every question includes:
  - q (EN) + q_ar (AR)
  - story_hook: Everyday Egyptian phonetic story tying ALL sound-alike cues together
  - points: Strictly atomic list [{cue, en, ar, keywords, must?}] (1 concept = 1 cue!)
  - mnemonics: auto-derived from story_hook + points for PDF & compact views
  - ans_html: preserved official concise HTML (+ table_html for FITT/ECG tables)
"""

CARDIAC_PHASES_TABLE = {
    'headers': ['Feature', 'Phase I', 'Phase II', 'Phase III', 'Phase IV'],
    'rows': [
        ['Name', 'Acute, in-hospital', 'Subacute outpatient', 'Intensive outpatient', 'Maintenance'],
        ['Duration', '2–5 days', 'Up to 6 weeks', '6–12 weeks', 'Lifelong (detraining 2 wks)'],
        ['Frequency', '2–4 short/day', '3–5 times/wk', '3–4 times/wk', '3–4 days/wk'],
        ['Intensity', 'Rest HR + 20; RPE < 13; 2–3 METs', 'Rest HR + 20; ≈ 4 METs', '60–70% max HR; RPE 12–13; 40–60% VO2', '60–80% VO2max; 70–85% HRR; RPE 12–15'],
        ['Time', '5–15 min', '5–30 min (to 30)', '20–60 min', '30–60 min'],
        ['Type', 'PROM → sit → stand → walk → stairs', 'Sit/stand, ROM, walk w/ rests', 'Treadmill, bike, circuit, light res.', 'Dancing, hill walk, resistance'],
    ],
}

ECG_SUMMARY_TABLE = {
    'headers': ['ECG Change', 'Clinical Meaning / Action'],
    'rows': [
        ['ST depression < 2 mm', 'Mild–moderate reversible ischemia (keep low workload, monitor, report)'],
        ['ST depression ≥ 2 mm', 'High-risk ischemia → STOP test immediately'],
        ['Peaked T → T inversion', 'Early ischemia / evolving MI'],
        ['ST elevation > 1 mm (≥ 2 leads)', 'Acute MI (transmural injury) · II, III, aVF = Inferior (RCA) · V1–V4 = Anterior (LAD)'],
        ['Pathological Q wave', 'Old healed infarct (dead muscle; ST/T normalized, Q persists)'],
    ],
}


def _pt(cue, en, ar, keywords, must=None):
    d = {
        'cue': cue.strip(),
        'en': en.strip(),
        'ar': ar.strip(),
        'keywords': [k.strip() for k in keywords if k.strip()],
    }
    if must:
        d['must'] = [m.strip() for m in must if m.strip()]
    return d


def _cq(qid, q_text, q_ar, ref, story_hook, points, ans_html, table_html=''):
    pts = list(points)
    mnemonics = [{
        'label': 'الرابط الصوتي',
        'phrase': story_hook.strip(),
        'items': [{'ar': p['cue'], 'en': p['en']} for p in pts],
    }]
    return {
        'id': qid,
        'q': q_text.strip(),
        'q_ar': q_ar.strip(),
        'ref': ref.strip(),
        'story_hook': story_hook.strip(),
        'points': pts,
        'mnemonics': mnemonics,
        'ans_html': ans_html.strip(),
        'table_html': table_html.strip(),
    }


def _case(cid, rank, part, orig_label, tier, tier_label, overlap_note, title, badge, vignette, vignette_ar, questions):
    return {
        'id': cid,
        'rank': rank,
        'part': part,
        'orig_label': orig_label,
        'tier': tier,
        'tier_label': tier_label,
        'overlap_note': overlap_note.strip(),
        'title': title.strip(),
        'badge': badge.strip(),
        'vignette': vignette.strip(),
        'vignette_ar': vignette_ar.strip(),
        'questions': list(questions),
    }


OFFICIAL_CASES_16 = [
    # =========================================================================
    # TIER A: TOP 4 (#1 – #4) — احفظهم صم للتقفيل
    # =========================================================================
    _case(
        'lung_1', 1, 'lung', 'Lung Case 1', 'top4', 'أولوية قصوى #1',
        'أقوى Case في الملف كله: 5/5 أسئلة مطابقة بالحرف لملف 31 ديسمبر (Q25, Q26, Q40, Q47–49) + ريتن PT10 وPT11 + توصية د. لبيب!',
        'Lung Case 1 — Progressive Dyspnea in an Ex-Smoker (Emphysema-Predominant COPD)',
        'Part I · 5 Qs · تطابق 5/5',
        'Mr. H, 66 y, ex-smoker (45 pack-years), 6 y progressive dyspnea (mMRC 3), minimal dry cough, weight loss. Thin, barrel chest, pursed-lip breathing, tripod posture, prolonged expiration, hyperresonance, diminished breath sounds. RR 24/min, SpO2 92%. PFTs: post-BD FEV1 1.1 L (38%), FEV1/FVC 0.41, TLC 135%, RV 180%, DLCO 40%; no reversibility.',
        'أستاذ H، 66 سنة، مدخن سابق (45 pack-year)، بيعاني من كرشة نفس بتزيد من 6 سنين وكحة ناشفة بسيطة وخسسان. رفيع، صدره برميلي (Barrel)، بيتنفس بضم الشفايف، قاعد مايل لقدام، الزفير طويل، القرع Hyperresonant وصوت النفس واطي. الـ SpO2 = 92%، ونسبة FEV1/FVC = 0.41 (مش بتتحسن) وFEV1 = 38% وTLC = 135% وRV = 180% وDLCO = 40%.',
        [
            _cq('l1_q1', 'Q1. Define COPD.', 'عرّف مرض السدة الرئوية المزمنة (COPD).', 'Labib 53-Q #25',
                'الـ COPD: بريفِنت-وتريت ← بَرسيستِنْت ← بروجرِسيف (<0.70) ← نَكَش في الـ إير-واي ← بسبب توباكو ← يجمع برونكايتس و إيمفيزيما!',
                [
                    _pt('بريفِنت وتريت', 'Preventable and treatable disease', 'مرض يمكن الوقاية منه وعلاجه (مش مستحيل)', ['preventable', 'treatable'], ['preventable']),
                    _pt('بَرسيستِنْت أعراض', 'Persistent respiratory symptoms', 'أعراض تنفسية مستمرة ومش بتروح بسهولة', ['persistent', 'symptoms', 'respiratory'], ['persistent']),
                    _pt('بروجرِسيف (<0.70)', 'Progressive, not fully reversible airflow limitation (post-BD FEV1/FVC < 0.70)', 'ضيق مجرى الهوا بيزيد ومش بيتعكس كلياً بعد موسّع الشعب (أقل من 0.70)', ['progressive', 'reversible', 'airflow', 'limitation', '0.70', 'fev1', 'fvc'], ['0.70']),
                    _pt('نَكَش (Noxious)', 'Noxious exposure (airway & alveolar abnormalities)', 'تعرّض لغازات وأدخنة مؤذية بتبوّظ الشعب والحويصلات', ['noxious', 'exposure', 'airway', 'alveolar', 'fumes', 'particles'], ['noxious']),
                    _pt('توباكو (Tobacco)', 'Mainly tobacco smoking', 'السبب الأساسي هو التدخين / التبغ', ['tobacco', 'smoking', 'smoke'], ['tobacco']),
                    _pt('برونكايتس وإيمفيزيما', 'Includes chronic bronchitis and emphysema', 'بيشمل التهاب الشعب المزمن والانتفاخ الرئوي', ['bronchitis', 'emphysema', 'chronic'], ['emphysema']),
                ],
                '<p>Preventable, treatable disease with persistent respiratory symptoms and <b>progressive, not fully reversible airflow limitation</b> (<b>post-BD FEV1/FVC &lt; 0.70</b>) due to airway/alveolar abnormalities from noxious exposure (mainly <b>tobacco</b>). Includes chronic bronchitis and emphysema.</p>'),

            _cq('l1_q2', 'Q2. Define emphysema.', 'عرّف الانتفاخ الرئوي (Emphysema).', 'Labib 53-Q #26',
                'الإيمفيزيما: إينلارج دائم بعد التيرمينال ← تدمير وال (بدون فايبروزيس) ← ضياع ريكويل ← إير-تراب و هايبر-إنفليت!',
                [
                    _pt('إينلارج دائم', 'Permanent enlargement of airspaces distal to terminal bronchioles', 'تمدد دائم للفراغات الهوائية بعد الشعب الهوائية الطرفية', ['permanent', 'enlargement', 'airspaces', 'distal', 'terminal', 'bronchioles'], ['enlargement']),
                    _pt('تدمير وال (No Fibrosis)', 'Alveolar wall destruction (no obvious fibrosis)', 'تدمير جدران الحويصلات من غير تليّف واضح', ['alveolar', 'wall', 'destruction', 'fibrosis'], ['destruction']),
                    _pt('ضياع ريكويل', 'Loss of elastic recoil causes small airway collapse on expiration', 'فقدان مرونة الرئة يخلي الشعب الصغيرة تقفل في الزفير', ['elastic', 'recoil', 'collapse', 'small', 'airway', 'expiration'], ['recoil']),
                    _pt('إير-تراب وهايبر', 'Air trapping and hyperinflation', 'احتباس الهوا وانتفاخ الرئة الزائد', ['air', 'trapping', 'hyperinflation', 'trapped'], ['trapping']),
                ],
                '<p><b>Permanent enlargement of airspaces</b> distal to terminal bronchioles with <b>alveolar wall destruction</b> (no obvious fibrosis). Loss of elastic recoil causes small airway collapse on expiration, <b>air trapping</b>, and <b>hyperinflation</b>.</p>'),

            _cq('l1_q3', 'Q3. Interpret PFTs and grade severity.', 'فسّر وظائف التنفس (PFTs) وحدد درجة الخطورة.', 'Labib 53-Q #47 & #48',
                'أوبستراكت (0.41) ← هايبر-إنفليت (135/180) ← دي-إل-كو نازل (40%) ← جولد 3 شديد (30–49%)!',
                [
                    _pt('أوبستراكت (0.41)', 'Obstructive: FEV1/FVC 0.41 (< 0.70), irreversible', 'انسدادي وغير قابل للعكس لأن النسبة 0.41 أقل من 0.70', ['obstructive', '0.41', '0.70', 'irreversible', 'fev1', 'fvc'], ['0.41']),
                    _pt('هايبر-إنفليت (135/180)', 'Hyperinflation / air trapping: TLC ↑ (135%), RV ↑↑ (180%)', 'حبس هوا وانتفاخ عالي: TLC و RV طالعين لفوق أوي', ['hyperinflation', 'air', 'trapping', 'tlc', '135', 'rv', '180'], ['135']),
                    _pt('دي-إل-كو نازل (40%)', 'Low DLCO (40%): alveolar-capillary destruction (emphysema)', 'نقل الغازات واقع 40% بسبب تدمير جدران الحويصلات والشعيرات', ['dlco', '40', 'alveolar', 'capillary', 'destruction', 'emphysema', 'low'], ['dlco']),
                    _pt('جولد 3 (30–49%)', 'Severity: GOLD grade 3 (severe; FEV1 30–49%)', 'درجة الخطورة: GOLD 3 شديد لأن FEV1 = 38% (بين 30 و49%)', ['gold', 'grade', '3', 'severe', '38', '30', '49'], ['gold']),
                ],
                '<p><b>Obstructive:</b> FEV1/FVC <b>0.41 (&lt; 0.70)</b>, irreversible. <b>Hyperinflation/air trapping:</b> TLC ↑ (<b>135%</b>), RV ↑↑ (<b>180%</b>). <b>Low DLCO (40%):</b> alveolar-capillary destruction (<b>emphysema</b>). <b>Severity:</b> <b>GOLD grade 3 (severe; FEV1 30–49%)</b>.</p>'),

            _cq('l1_q4', 'Q4. Problem list (COPD).', 'اكتب قائمة المشاكل الإكلينيكية لمريض الـ COPD.', 'Labib 53-Q #49 · PT11',
                'ديسنيا وفاتيج ← فلات ديافرام وأكسيسوري ← إير-تراب وزفير بطيء ← هايبوكسيميا (92%) ← ويكنس وويت-لوس وكوالتي واقعة!',
                [
                    _pt('ديسنيا وفاتيج', 'Exertional dyspnea, reduced exercise tolerance (deconditioning), fatigue', 'كرشة نفس مع المجهود وقلة لياقة وإجهاد', ['dyspnea', 'exertional', 'tolerance', 'deconditioning', 'fatigue'], ['dyspnea']),
                    _pt('فلات ديافرام', 'Hyperinflation, flattened diaphragm (mechanical disadvantage)', 'انتفاخ الرئة يخلي الحجاب الحاجز مسطّح وضعيف ميكانيكياً', ['hyperinflation', 'flattened', 'diaphragm', 'mechanical'], ['diaphragm']),
                    _pt('وورك وأكسيسوري', 'High work of breathing & accessory muscle use', 'مجهود تنفس عالي واستخدام عضلات الرقبة المساعدة', ['work', 'breathing', 'wob', 'accessory', 'muscle'], ['accessory']),
                    _pt('إير-تراب وباترن', 'Abnormal breathing pattern, air trapping & expiratory flow limitation', 'نمط تنفس غلط وحبس هوا وبطء خروج الزفير', ['pattern', 'air', 'trapping', 'expiratory', 'flow', 'limitation'], ['trapping']),
                    _pt('هايبوكسيميا (92%)', 'Hypoxemia (SpO2 92%), V/Q mismatch, future hypercapnia risk', 'نقص أكسجين وخلل تهوية/تروية وخطر احتباس CO2', ['hypoxemia', '92', 'spo2', 'mismatch', 'hypercapnia'], ['hypoxemia']),
                    _pt('ويكنس وويت-لوس', 'Respiratory/limb muscle weakness, weight loss & anxiety', 'ضعف عضلات التنفس والأطراف وخسسان وقلق', ['weakness', 'limb', 'weight', 'loss', 'anxiety'], ['weakness']),
                    _pt('كواليتي وإكساسربيشن', 'Poor ADL/QoL and exacerbation risk', 'ضعف جودة الحياة اليومية وخطر نوبات الانتكاس', ['adl', 'qol', 'life', 'exacerbation', 'risk'], ['qol']),
                ],
                '<p>Exertional dyspnea, ↓ exercise tolerance, fatigue · <b>Hyperinflation</b>, flattened diaphragm, ↑ WOB, accessory muscles · Abnormal breathing, <b>air trapping</b>, flow limitation · <b>Hypoxemia (SpO2 92%)</b>, V/Q mismatch, hypercapnia risk · Resp/limb weakness, weight loss, anxiety, poor ADL/QoL.</p>'),

            _cq('l1_q5', 'Q5. Why does pursed-lip breathing relieve dyspnea?', 'ليه التنفس بضم الشفايف (PLB) بيريّح كرشة النفس؟', 'Labib 53-Q #40',
                'ضم الشفايف بيعمل: برولونج إكس ← بيب (PEEP) يسند الإير-واي ← يقلل إير-تراب وهايبر و RR!',
                [
                    _pt('برولونج إكس', 'Prolongs expiration', 'بيطوّل مدة الزفير عشان الهوا المحبوس يطلع', ['prolongs', 'expiration', 'long'], ['expiration']),
                    _pt('بيب (PEEP)', 'Creates positive end-expiratory pressure (PEEP) to splint small airways open', 'بيعمل ضغط إيجابي بيسند الشعب الصغيرة مفتوحة وما تتقفلش', ['peep', 'positive', 'pressure', 'splint', 'airways', 'open'], ['peep']),
                    _pt('ينزّل تراب و RR', 'Reduces air trapping, hyperinflation, and RR', 'بيقلل احتباس الهوا والانتفاخ ومعدل النفس', ['air', 'trapping', 'hyperinflation', 'rr', 'respiratory', 'rate', 'reduces'], ['trapping']),
                ],
                '<p>Prolongs expiration and creates <b>positive end-expiratory pressure (PEEP)</b> to splint small airways open, reducing <b>air trapping, hyperinflation, and RR</b>.</p>'),
        ],
    ),

    _case(
        'lung_6', 2, 'lung', 'Lung Case 6', 'top4', 'أولوية قصوى #2',
        'تطابق 4/4 بنفس ترتيب آخر أسئلة ملف 31 ديسمبر (Q28, Q52/Q29/Q31, Q53, Q50 & Q51) + ريتن PT11 #4! لو قسّم Q4 هيبقى 5 أسئلة بالظبط.',
        'Lung Case 6 — Fever & Foul Sputum After Seizure (Lung Abscess, RUL Posterior)',
        'Part I · 4 Qs (5 بـ Q50+Q51)',
        'Mr. K, 52 y, heavy alcohol use, seizure 2 wks ago. Fever, foul blood-streaked sputum, right pleuritic pain. Poor dentition, dullness & bronchial breathing over right upper back. CXR: cavity with air-fluid level in posterior segment of RUL. On IV antibiotics.',
        'أستاذ K، 52 سنة، بيشرب كحول وجاتله تشنجات من أسبوعين. عنده حرارة عالية وبلغم ريحته وحشة فيه خيوط دم وألم بالجنب اليمين. أسنانه وحشة، وفيه صوت دَل وتنفس برونكيال أعلى الظهر اليمين. الأشعة مبينة تجويف فيه هوا وسايل في الـ Posterior segment للـ RUL وماشي على مضادات حيوية وريد.',
        [
            _cq('l6_q1', 'Q1. Causes of suppurative lung diseases.', 'اكتب أسباب أمراض الرئة الصديدية (ومعها الخراج والـ Empyema).', 'Labib 53-Q #28',
                'بوست-إنفكشس ← جينيتيك (CF) ← إميون/ABPA ← أوبستراكت (تيومر) ← سيستميك (RA) ← إيديو-باثيك ← وأسبيريشن (خراج) ← وإيمبيما بعد نيومونيا!',
                [
                    _pt('بوست-إنفكشس', 'Post-infectious (TB, measles, pertussis, pneumonia)', 'بعد التهاب قديم زي الدرن أو الحصبة أو الالتهاب الرئوي', ['post-infectious', 'infectious', 'tb', 'measles', 'pertussis', 'pneumonia'], ['infectious']),
                    _pt('جينيتيك (CF)', 'Genetic (CF, PCD, AAT deficiency)', 'أسباب وراثية زي التليف الكيسي ونقص AAT', ['genetic', 'cf', 'pcd', 'aat', 'cystic'], ['genetic']),
                    _pt('إميون / ABPA', 'Immunodeficiency / ABPA', 'نقص المناعة أو حساسية الفطريات ABPA', ['immunodeficiency', 'immune', 'abpa'], ['immunodeficiency']),
                    _pt('أوبستراكت (تيومر)', 'Bronchial obstruction (tumor, foreign body)', 'انسداد الشعب بورم أو جسم غريب', ['obstruction', 'tumor', 'foreign', 'body'], ['obstruction']),
                    _pt('سيستميك (RA/IBD)', 'Systemic (RA, IBD)', 'أمراض مناعية عامة زي الروماتويد والتهاب الأمعاء', ['systemic', 'ra', 'ibd'], ['systemic']),
                    _pt('إيديو-باثيك', 'Idiopathic', 'سبب غير معروف', ['idiopathic', 'unknown'], ['idiopathic']),
                    _pt('أسبيريشن (خراج)', 'Abscess: aspiration (alcohol, seizure, dysphagia, poor dentition — anaerobes)', 'الخراج سببه استنشاق أكل/إفرازات ببكتيريا لاهوائية (كحول، تشنجات، بلع، أسنان)', ['aspiration', 'abscess', 'alcohol', 'seizure', 'dysphagia', 'dentition', 'anaerobes'], ['aspiration']),
                    _pt('إيمبيما (نيومونيا)', 'Empyema: pneumonia complication', 'الـ Empyema مضاعفة للالتهاب الرئوي (صديد في البلورة)', ['empyema', 'pneumonia', 'complication'], ['empyema']),
                ],
                '<p>Post-infectious (TB, measles, pertussis, pneumonia) · Genetic (CF, PCD, AAT) · Immunodeficiency/ABPA · Obstruction (tumor, FB) · Systemic (RA, IBD) · Idiopathic. <b>Abscess:</b> <b>aspiration</b> (alcohol, seizure, dysphagia, poor dentition — <b>anaerobes</b>). <b>Empyema:</b> pneumonia complication.</p>'),

            _cq('l6_q2', 'Q2. Chest examination & expected findings here.', 'اشرح طرق فحص الصدر الـ 4 والنتائج المتوقعة في خراج الرئة.', 'Labib 53-Q #52/#29/#31',
                'إنسبِكت (حركة أقل) ← بالبِيت (فريميتاس ↑) ← بركاشن (دَل مكتوم) ← أوسكالتِيت (برونكيال وكراكِلز)!',
                [
                    _pt('إنسبِكت (حركة ↓)', 'Inspection: pattern, rate, shape, clubbing → fever, tachypnea, reduced right movement', 'بالنظر: سرعة نفس وحرارة وحركة الجانب اليمين أقل', ['inspection', 'pattern', 'rate', 'shape', 'clubbing', 'fever', 'tachypnea', 'reduced', 'movement'], ['inspection']),
                    _pt('بالبِيت (فريميتاس ↑)', 'Palpation: expansion, trachea, fremitus → reduced right expansion, ↑ fremitus', 'باللمس: تمدد يمين أقل والاهتزاز الصوتي TVF عالي فوق التجويف', ['palpation', 'expansion', 'trachea', 'fremitus', 'tvf', 'high', 'increase'], ['fremitus']),
                    _pt('بركاشن (دَل مكتوم)', 'Percussion: dull over right upper zone (consolidation/fluid)', 'بالقرع: صوت مكتوم Dull فوق الجزء العلوي اليمين', ['percussion', 'dull', 'dullness', 'upper', 'consolidation', 'fluid'], ['dull']),
                    _pt('أوسكالتِيت (برونكيال)', 'Auscultation: bronchial breathing & coarse crackles (amphoric if large cavity)', 'بالسماعة: تنفس برونكيال وخرفشة خشنة (أو amphoric لو تجويف كبير)', ['auscultation', 'bronchial', 'coarse', 'crackles', 'amphoric', 'cavity'], ['bronchial']),
                ],
                '<p><b>Inspection:</b> fever, tachypnea, ↓ right movement · <b>Palpation:</b> ↓ right expansion, <b>↑ fremitus</b> · <b>Percussion:</b> <b>dull</b> over R upper zone · <b>Auscultation:</b> <b>bronchial breathing</b> &amp; coarse crackles (<b>amphoric</b> if large cavity).</p>'),

            _cq('l6_q3', 'Q3. Postural drainage position and timing.', 'إزاي وإمتى تعمّل Postural Drainage للـ Posterior segment في RUL؟', 'Labib 53-Q #53',
                'سايد-لاينج 45° ناحية برون (يمين فوق) ← فلات (ممنوع هيد-داون) ← بعد أنتي-بيوتك (5–15 د) ← بلاش بركاشن لو هيموبتيسيس!',
                [
                    _pt('سايد-لاينج 45° برون', 'Side-lying turned 45° toward prone, affected (right) side UP', 'ينام على جنبه الشمال ويلف 45° لقدام (المكان المصاب اليمين فوق)', ['side', '45', 'prone', 'right', 'up', 'posterior', 'rul'], ['45']),
                    _pt('فلات (بلاش هيد-داون)', 'Flat bed or head slightly raised (NO head-down tilt)', 'السرير مسطح أو الرأس مرفوعة سنة (ممنوع تنزيل الرأس)', ['flat', 'head', 'raised', 'no', 'tilt', 'down'], ['flat']),
                    _pt('بعد أنتي-بيوتك', 'Start only after antibiotics/stabilization (5–15 min + ACBT/huffing)', 'يبدأ فقط بعد المضادات والاستقرار (5–15 دقيقة مع ACBT وهَفّ)', ['antibiotics', 'stabilization', '5', '15', 'acbt', 'huffing', 'after'], ['antibiotics']),
                    _pt('تجنّب لو هيموبتيسيس', 'Avoid percussion/vibration if active hemoptysis; monitor SpO2/HR', 'ابعد عن الخبط/الاهتزاز لو فيه دم نشط، وراقب الأكسجين والنبض', ['avoid', 'percussion', 'vibration', 'hemoptysis', 'monitor', 'spo2', 'hr'], ['hemoptysis']),
                ],
                '<p><b>Posterior segment RUL:</b> Side-lying turned <b>45° toward prone</b>, affected (right) side <b>up</b>, <b>flat or head slightly raised</b> (NO head-down tilt). Start <b>only after antibiotics/stabilization</b> (5–15 min + ACBT/huffing). Avoid percussion/vibration if active hemoptysis; monitor SpO2/HR.</p>'),

            _cq('l6_q4', 'Q4. Features & medical management of lung abscess.', 'اكتب أعراض خراج الرئة وعلاجه الطبي.', 'Labib 53-Q #50 & #51',
                'فيفر وفاول سبيوتم ← هيموبتيسيس وبلوريتك ← كافيتي بـ إير-فلويد ← وعلاج: أنتي-بيوتك ← درينِج ← وسيرجري!',
                [
                    _pt('فيفر وفاول سبيوتم', 'Fever and foul sputum', 'حرارة عالية وبلغم ريحته كريهة', ['fever', 'foul', 'sputum', 'smell'], ['foul']),
                    _pt('هيموبتيسيس وبلوريتك', 'Hemoptysis and pleuritic chest pain', 'كحة بدم وألم حاد مع النفس في البلورة', ['hemoptysis', 'pleuritic', 'pain', 'blood'], ['pleuritic']),
                    _pt('كافيتي إير-فلويد', 'CXR cavity with air-fluid level (posterior upper / superior lower segments)', 'في الأشعة: تجويف به مستوى هواء وسائل', ['cxr', 'cavity', 'air', 'fluid', 'level'], ['cavity']),
                    _pt('أنتي-بيوتك (لاهوائية)', 'Prolonged anaerobic antibiotics', 'مضادات حيوية ممتدة ضد البكتيريا اللاهوائية', ['prolonged', 'anaerobic', 'antibiotics', 'iv'], ['antibiotics']),
                    _pt('درينِج (تصريف)', 'Drainage (postural or bronchoscopic)', 'تصريف الصديد بالوضعيات أو المنظار', ['drainage', 'postural', 'bronchoscopic'], ['drainage']),
                    _pt('سيرجري (لو معقّد)', 'Surgery if complicated', 'الجراحة فقط في الحالات المعقدة أو لو فشل العلاج', ['surgery', 'complicated', 'refractory'], ['surgery']),
                ],
                '<p><b>Features:</b> Fever, foul sputum, hemoptysis, pleuritic pain; <b>CXR:</b> cavity with <b>air-fluid level</b> (posterior upper / superior lower). <b>Treatment:</b> <b>Prolonged anaerobic antibiotics</b>, <b>drainage</b>, and <b>surgery if complicated</b>.</p>'),
        ],
    ),

    _case(
        'lung_2', 3, 'lung', 'Lung Case 2', 'top4', 'أولوية قصوى #3',
        'تغطي أولوية د. لبيب في الـ COPD كاملة (Physical Therapy + Causes + Target SpO2 88–92% + احتياطات ACTs) + Q25 وQ39.',
        'Lung Case 2 — Chronic Bronchitis with Acute Exacerbation (Blue Bloater)',
        'Part I · 4 Qs · أولوية د. لبيب',
        'Mr. S, 60 y, smoker (35 pack-years), chronic productive cough. Admitted with increased dyspnea, purulent sputum, wheeze, fever. Obese, cyanosed, ankle edema, raised JVP, coarse crackles, expiratory wheeze, SpO2 86%, RR 26/min. Started on controlled O2, bronchodilators, antibiotics.',
        'أستاذ S، 60 سنة، مدخن بقاله 35 pack-year، عنده كحة ببلغم مزمنة. دخل المستشفى بكرشة نفس زايدة وبلغم صديدي وأزيز وحرارة، وزنه زايد، مزرّق، ورم كاحل، SpO2 = 86%، وبدأ أكسجين محسوب وموسّعات شعب ومضادات حيوية.',
        [
            _cq('l2_q1', 'Q1. Causes and risk factors of COPD.', 'اذكر أسباب وعوامل خطر الـ COPD.', 'Labib 53-Q #25 · PT10',
                'سموكينج أساسي ← دست وبايوماس وبولوشن ← ألفا-1 ← تشايلد-هود ← أزما و إيجينج!',
                [
                    _pt('سموكينج (أساسي)', 'Smoking (main) and second-hand smoke', 'التدخين المباشر (الأساسي) والتدخين السلبي', ['smoking', 'smoke', 'tobacco', 'second'], ['smoking']),
                    _pt('دست وبولوشن', 'Occupational dusts/fumes, biomass smoke & air pollution', 'أتربة وأبخرة العمل وحرق المخلفات وتلوث الهوا', ['occupational', 'dusts', 'fumes', 'biomass', 'pollution'], ['pollution']),
                    _pt('ألفا-1 (AAT)', 'Alpha-1 antitrypsin deficiency', 'نقص إنزيم ألفا-1 أنتي-تريبسين (وراثي)', ['alpha', 'antitrypsin', 'aat', 'deficiency'], ['alpha']),
                    _pt('تشايلد-هود', 'Childhood respiratory infections / prematurity', 'التهابات تنفسية في الطفولة أو الولادة المبكرة', ['childhood', 'infections', 'prematurity'], ['childhood']),
                    _pt('أزما وإيجينج', 'Asthma / airway hyperresponsiveness & aging', 'الربو وفرط حساسية الشعب والتقدم في العمر', ['asthma', 'hyperresponsiveness', 'aging'], ['asthma']),
                ],
                '<p><b>Smoking (main)</b> &amp; second-hand smoke · Occupational dusts/fumes, biomass smoke, air pollution · <b>Alpha-1 antitrypsin deficiency</b> · Childhood resp. infections/prematurity · Asthma/airway hyperresponsiveness · Aging.</p>'),

            _cq('l2_q2', 'Q2. Physical therapy management of COPD.', 'اكتب خطة العلاج الطبيعي الكاملة لمريض الـ COPD.', 'أولوية د. لبيب · PT10 · Labib #39',
                'جولز ← كليرَنس (ACBT/هَفّ) ← برِثينج (PLB) ← ريهاب (8–12 ويك) ← وسِفتي (SpO2 ≥ 88%)!',
                [
                    _pt('جولز (الأهداف)', 'Goals: relieve dyspnea, clear secretions, improve tolerance, muscle function & QoL', 'تقليل النهجان وتنظيف البلغم ورفع اللياقة وجودة الحياة', ['goals', 'dyspnea', 'secretions', 'tolerance', 'qol'], ['dyspnea']),
                    _pt('كليرَنس (ACBT/هَفّ)', 'Airway clearance: ACBT, AD, huffing, PEP/O-PEP, modified PD (after BD)', 'تنظيف الشعب بـ ACBT والتصريف الذاتي والهَفّ وPD معدّل بعد موسّع الشعب', ['acbt', 'autogenic', 'huffing', 'pep', 'modified', 'drainage'], ['acbt']),
                    _pt('برِثينج (PLB)', 'Breathing re-education: PLB, diaphragmatic/paced, dyspnea positions & pacing', 'تنظيم النفس بضم الشفايف والحجاب الحاجز ووضعيات الراحة', ['plb', 'pursed', 'diaphragmatic', 'paced', 'positions', 'energy'], ['pursed']),
                    _pt('ريهاب (8–12 ويك)', 'Pulmonary rehab (8–12 wks): aerobic 20–60 min 3–5 d/wk (60–80% / Borg 4–6), strength 1–3×8–12, IMT 30–50% MIP', 'تأهيل رئوي 8–12 أسبوع: هوائي وتقوية وتمرين عضلات شهيق IMT', ['rehab', '8', '12', 'aerobic', 'strength', 'imt', 'borg'], ['rehab']),
                    _pt('سِفتي (SpO2 ≥88%)', 'Safety: keep SpO2 ≥ 88%; monitor HR/BP/Borg; defer heavy training during exacerbation', 'الأمان: الأكسجين فوق 88% وتأجيل التمرين الثقيل وقت الانتكاسة', ['safety', '88', 'spo2', 'exacerbation', 'inhaler', 'monitor'], ['88']),
                ],
                '<p><b>Goals:</b> ↓ dyspnea, clear secretions, ↑ tolerance/QoL. <b>Airway clearance:</b> ACBT, AD, huffing, PEP/O-PEP, modified PD (after BD). <b>Breathing:</b> PLB, diaphragmatic/paced, dyspnea positions. <b>Rehab (8–12 wks):</b> Aerobic (20–60 min, 3–5 d/wk, 60–80% peak / Borg 4–6), strength (1–3×8–12, 2–3 d/wk), IMT (30–50% MIP). <b>Safety:</b> <b>SpO2 ≥ 88%</b>; defer heavy training in exacerbation.</p>'),

            _cq('l2_q3', 'Q3. Oxygen target and why?', 'إيه هدف الأكسجين (SpO2) لمريض الـ COPD في الانتكاسة وليه؟', 'High-Yield MCQ',
                'الهدف: 88–92% بـ فينتوري (24–28%) ← لأنه CO2-ريتينر ← الهاي-فلو يبوظ V/Q ويعمل أسيدوسيس!',
                [
                    _pt('88–92% فينتوري', 'Target SpO2 88–92% via controlled O2 (Venturi 24–28%)', 'نسبة الأكسجين المستهدفة 88–92% بماسك Venturi 24–28%', ['88', '92', 'venturi', '24', '28', 'controlled'], ['88']),
                    _pt('CO2-ريتينر', 'Likely CO2 retainer', 'غالباً بيحبس ثاني أكسيد الكربون في جسمه', ['co2', 'retainer', 'carbon'], ['retainer']),
                    _pt('هاي-فلو ← أسيدوسيس', 'High-flow O2 worsens V/Q mismatch, lowers drive → hypercapnia/acidosis (monitor ABGs / NIV)', 'الأكسجين العالي يهبّط مركز التنفس ويسبب احتباس CO2 وحموضة بالدم', ['high', 'flow', 'mismatch', 'drive', 'hypercapnia', 'acidosis', 'abg', 'niv'], ['hypercapnia']),
                ],
                '<p><b>Target SpO2 88–92%</b> via controlled O2 (<b>Venturi 24–28%</b>). Likely <b>CO2 retainer</b>; high-flow O2 worsens V/Q mismatch, lowers ventilatory drive, and causes <b>hypercapnia/acidosis</b>. Monitor ABGs (NIV if needed).</p>'),

            _cq('l2_q4', 'Q4. Suitable airway clearance techniques and precautions.', 'إيه طرق تنظيف الشعب المناسبة والاحتياطات المهمة؟', 'Labib 53-Q #39',
                'مناسب: ACBT وأوتوجينك و PEP وهيدريشن ← احتياط: بلاش هيد-داون ← وبلاش خبط لو هيموبتيسيس أو كسر أو أوستيو!',
                [
                    _pt('ACBT/AD/PEP', 'Suitable: ACBT/huffing, autogenic drainage, PEP/O-PEP, controlled cough + hydration/nebulizers first', 'المناسب: ACBT والتصريف الذاتي وPEP وكحة متحكم فيها مع ترطيب وبخار', ['acbt', 'huffing', 'autogenic', 'pep', 'cough', 'hydration', 'nebulizers'], ['acbt']),
                    _pt('بلاش هيد-داون', 'Avoid head-down tilt (cor pulmonale, dyspnea, reflux)', 'ممنوع إمالة الرأس لتحت عشان القلب والنهجان والارتجاع', ['head', 'down', 'tilt', 'cor', 'pulmonale', 'reflux'], ['tilt']),
                    _pt('بلاش بركاشن/فايب', 'Avoid percussion/vibration w/ hemoptysis, rib fracture, or osteoporosis; short sessions & monitor SpO2', 'ممنوع الخبط والاهتزاز لو في دم أو كسر ضلع أو هشاشة عظام', ['percussion', 'vibration', 'hemoptysis', 'rib', 'fracture', 'osteoporosis', 'short'], ['hemoptysis']),
                ],
                '<p><b>Suitable:</b> ACBT/huffing, AD, PEP/O-PEP, controlled cough, hydration/nebulizers beforehand. <b>Precautions:</b> Avoid <b>head-down tilt</b> (cor pulmonale, dyspnea, reflux); avoid percussion/vibration w/ hemoptysis, rib fracture, or osteoporosis; short sessions, monitor SpO2.</p>'),
        ],
    ),

    _case(
        'cardiac_1', 4, 'cardiac', 'Cardiac Case 1', 'top4', 'أولوية قصوى #4',
        'أقوى Case في Part II Cardiac (5 أسئلة فعلية!) — تغطي Stop Criteria (Q11) + 5 موانع Rehab (Q44 & PT10/11) + Inferior MI ECG + جدول Phase I.',
        'Cardiac Case 1 — Acute Inferior MI (Phase I)',
        'Part II · 5 Qs · أقوى Cardiac',
        'Mr. A, 58 y, admitted 2 d ago with chest pain. ECG: ST elevation in II, III, aVF. Stable today: resting HR 74 bpm, BP 125/80 mmHg, SpO2 96%. Referred to PT.',
        'أستاذ A، 58 سنة، اتحجز في المستشفى من يومين بألم في الصدر. رسم القلب بيقول ST elevation في II, III, aVF. حالته مستقرة النهاردة: النبض 74، الضغط 125/80، الأكسجين 96%. اتحول علاج طبيعي.',
        [
            _cq('c1_p1', 'Q1 & Q2. Phase, clues & duration.', 'إيه المرحلة المناسبة والأدلة ومدتها؟', 'Cardiac Table p.9',
                'فيز 1 (أكيوت جوه المستشفى) ← يوم 2 ومستقر ← مدتها 2–5 أيام!',
                [
                    _pt('فيز 1 (أكيوت)', 'Phase I (acute, in-hospital)', 'المرحلة الأولى (الحادة داخل المستشفى)', ['phase', 'i', '1', 'acute', 'hospital'], ['hospital']),
                    _pt('يوم 2 ومستقر', 'Clues: day 2 in hospital, clinically stable, referred for early mobility', 'الأدلة: يومه التاني ومستقر ومتحول لحركة مبكرة', ['day', '2', 'stable', 'early', 'mobility'], ['stable']),
                    _pt('2–5 أيام', 'Duration: 2–5 days', 'المدة من يومين لـ 5 أيام', ['2', '5', 'days'], ['days']),
                ],
                '<p><b>Phase I (acute, in-hospital).</b> Clues: day 2 in hospital, clinically stable, referred for early mobility. <b>Duration: 2–5 days.</b></p>'),

            _cq('c1_p2', 'Q3. FITT prescription & upper HR limit.', 'اكتب وصفة التمرين (FITT) وأقصى نبض مسموح للمريض ده.', 'Cardiac Table p.9',
                'فيز 1: 2–4 سيشن قصيرة ← ريست+20 (94!) ← 5–15 د ← بروم → سيت → ستاند → ووك → ستيرز!',
                [
                    _pt('2–4 سيشن/يوم', 'Frequency: 2–4 short sessions/day', 'التكرار: 2 إلى 4 جلسات قصيرة يومياً', ['2', '4', 'sessions', 'day', 'short'], ['2']),
                    _pt('ريست+20 (94 bpm)', 'Intensity: HR rest + 20 bpm (upper limit = 74 + 20 = 94 bpm); RPE < 13; 2–3 METs', 'الشدة: النبض 74 + 20 = 94 حد أقصى، RPE أقل من 13، و2–3 METs', ['94', '20', '74', 'rpe', '13', 'mets'], ['94']),
                    _pt('5–15 دقيقة', 'Time: 5–15 min/session', 'مدة الجلسة من 5 لـ 15 دقيقة', ['5', '15', 'min'], ['15']),
                    _pt('بروم ← ستيرز', 'Type: PROM → active ankle → sitting → standing → ward walking → stairs', 'النوع: حركة سلبية ← كاحل ← قعاد ← وقوف ← مشي ← سلم', ['prom', 'ankle', 'sitting', 'standing', 'walking', 'stairs'], ['prom']),
                ],
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>2–4 short sessions/day</td><td>HR rest + 20 bpm; RPE &lt; 13; 2–3 METs</td><td>5–15 min/session</td><td>PROM → active ankle → sitting → standing → ward walking → stairs</td></tr></tbody></table></div><p><b>Upper HR limit = 74 + 20 = 94 bpm.</b></p>',
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>2–4 short sessions/day</td><td>HR rest + 20 bpm; RPE &lt; 13; 2–3 METs</td><td>5–15 min/session</td><td>PROM → active ankle → sitting → standing → ward walking → stairs</td></tr></tbody></table></div>'),

            _cq('c1_p3', 'Q4. ECG & coronary artery.', 'إيه معنى رسم القلب وأنهي شريان تاجي مسدود؟', 'ECG Table p.8',
                'إس-تي فوق >1 مم = أكيوت MI ← ليدز 2 و 3 و aVF = إنفيريور ← شريان RCA!',
                [
                    _pt('ST فوق >1 مم', 'ST elevation (> 1 mm in ≥ 2 leads) = acute MI (transmural injury)', 'ارتفاع ST أكتر من 1 مم في اتجاهين أو أكتر = جلطة حادة كاملة السمك', ['st', 'elevation', '1', 'acute', 'mi', 'transmural'], ['elevation']),
                    _pt('II, III, aVF = RCA', 'Leads II, III, aVF = inferior wall → RCA (Right Coronary Artery)', 'الليدات II, III, aVF معناها الجدار السفلي ← الشريان التاجي اليمين RCA', ['ii', 'iii', 'avf', 'inferior', 'rca', 'right', 'coronary'], ['rca']),
                ],
                '<p><b>ST elevation (&gt; 1 mm in ≥ 2 leads)</b> = acute MI (transmural injury). Leads <b>II, III, aVF = inferior wall → RCA</b>.</p>'),

            _cq('c1_p4', 'Q5. Action on chest pain/dizziness & stop criteria.', 'تعمل إيه لو حس بألم صدر أو دوخة؟ واذكر معايير إيقاف التمرين.', 'Labib 53-Q #11',
                'إيقاف فوراً (قعده ونادي دكتور) ← تشِست-بين ← ديسنيا ← ديزي/بالور ← أريزميا ← SBP يقع >10 ← SpO2 <90%!',
                [
                    _pt('ستوب + نرس/دكتور', 'Stop immediately, sit patient down, alert nurse/doctor', 'وقف فوراً وقعد المريض وبلّغ التمريض أو الدكتور', ['stop', 'sit', 'alert', 'nurse', 'doctor', 'immediately'], ['stop']),
                    _pt('تشِست-بين', 'Chest pain', 'ظهور ألم في الصدر', ['chest', 'pain', 'angina'], ['chest']),
                    _pt('ديسنيا جامدة', 'Marked dyspnea', 'كرشة نفس شديدة', ['dyspnea', 'marked', 'shortness'], ['dyspnea']),
                    _pt('ديزي أو بالور', 'Dizziness or pallor', 'دوخة أو شحوب الوجه', ['dizziness', 'pallor', 'pale'], ['dizziness']),
                    _pt('أريزميا جديدة', 'New arrhythmia', 'ظهور اضطراب جديد في ضربات القلب', ['arrhythmia', 'new'], ['arrhythmia']),
                    _pt('SBP يقع >10', 'SBP drop > 10 mmHg with rising workload', 'هبوط الضغط الانقباضي أكتر من 10 مع زيادة المجهود', ['sbp', 'systolic', 'drop', '10', 'mmhg'], ['10']),
                    _pt('SpO2 < 90%', 'SpO2 < 90%', 'الأكسجين يقل عن 90%', ['spo2', '90', 'oxygen'], ['90']),
                ],
                '<p><b>Stop immediately, sit patient down, alert nurse/doctor.</b> Stop criteria: Chest pain, marked dyspnea, dizziness/pallor, new arrhythmia, <b>SBP drop &gt; 10 mmHg</b> w/ rising workload, <b>SpO2 &lt; 90%</b>.</p>'),

            _cq('c1_p5', 'Q6. 5 contraindications to cardiac rehab.', 'اكتب 5 موانع لدخول برنامج تأهيل القلب (Cardiac Rehab).', 'Labib 53-Q #44 · PT10/11',
                'أنجاينا أنستيبل ← أريزميا أنكونترول ← BP >200/100 ← أورتيك ستينوسيس ← فيفر / أكيوت إيلنس!',
                [
                    _pt('أنجاينا أنستيبل', 'Unstable angina', 'الذبحة الصدرية غير المستقرة', ['unstable', 'angina'], ['unstable']),
                    _pt('أريزميا / بلوك', 'Uncontrolled arrhythmias / AV block', 'اضطرابات نبض غير متحكم فيها أو قفل AV', ['arrhythmias', 'uncontrolled', 'av', 'block'], ['arrhythmias']),
                    _pt('BP > 200/100', 'Resting SBP > 200 or DBP > 100 mmHg', 'الضغط وقت الراحة أعلى من 200/100', ['200', '100', 'bp', 'sbp', 'dbp', 'resting'], ['200']),
                    _pt('أورتيك ستينوسيس', 'Moderate–severe aortic stenosis', 'ضيق متوسط أو شديد في الصمام الأورطي', ['aortic', 'stenosis', 'severe', 'moderate'], ['stenosis']),
                    _pt('فيفر / أكيوت إيلنس', 'Acute systemic illness / fever', 'مرض حاد عام بالجسم أو حرارة عالية', ['acute', 'systemic', 'illness', 'fever'], ['fever']),
                ],
                '<p>(1) <b>Unstable angina</b> · (2) <b>Uncontrolled arrhythmias / AV block</b> · (3) <b>Resting SBP &gt; 200 or DBP &gt; 100 mmHg</b> · (4) <b>Moderate–severe aortic stenosis</b> · (5) <b>Acute systemic illness / fever</b>.</p>'),
        ],
    ),

    # =========================================================================
    # TIER B: BACKUP 4 (#5 – #8) — خطة تانية مرشحة بقوة
    # =========================================================================
    _case(
        'cardiac_4', 5, 'cardiac', 'Cardiac Case 4', 'backup4', 'خطة تانية #5',
        'تغطي Karvonen + رفض التمرين (BP 205/105 + fever) + Q waves V1–V3 (LAD) + جدول ECG الـ 5 حالات بالكامل!',
        'Cardiac Case 4 — Long-Term Maintenance Post-Anterior MI (Phase IV)',
        'Part II · 6 Qs · Karvonen + ECG',
        'Mr. D, 60 y, anterior MI 6 mo ago. Completed Phases I–III, trains independently. ECG: pathological Q waves V1–V3, normal ST. Resting HR 65 bpm. Today: BP 205/105 mmHg, fever 38.5°C.',
        'أستاذ D، 60 سنة، جلطة أمامية من 6 شهور، خلّص مراحل 1–3 وبيتمرن لوحده. رسم القلب فيه Pathological Q في V1–V3 والـ ST طبيعي. النبض 65، والنهاردة ضغطه 205/105 وحرارته 38.5.',
        [
            _cq('c4_p1', 'Q1. Phase, clues & duration.', 'حدد المرحلة والأدلة والمدة.', 'Cardiac Table p.9',
                'فيز 4 (مينتينَنس) ← خلّص 1–3 وإنديبِندِنت ← لايف-لونج (ديتراينينج بعد 2 ويك)!',
                [
                    _pt('فيز 4 مينتينَنس', 'Phase IV (maintenance)', 'المرحلة الرابعة (الحفاظ المستمر)', ['phase', 'iv', '4', 'maintenance'], ['maintenance']),
                    _pt('إنديبِندِنت', 'Clues: completed Phases I–III, trains independently', 'الأدلة: أنهى المراحل 1–3 وبيتمرن باستقلالية', ['completed', 'independent', 'independently'], ['independent']),
                    _pt('لايف-لونج (2 ويك)', 'Duration: Lifelong (detraining starts in 2 wks; 50% lost in 4–12 wks)', 'مدى الحياة — وفقدان اللياقة بيبدأ خلال أسبوعين', ['lifelong', 'detraining', '2', 'weeks', '50', '4', '12'], ['lifelong']),
                ],
                '<p><b>Phase IV (maintenance).</b> Clues: completed I–III, independent. <b>Duration: Lifelong</b> (detraining starts in <b>2 wks</b>; 50% lost in <b>4–12 wks</b>).</p>'),

            _cq('c4_p2', 'Q2. FITT prescription & Karvonen HR range.', 'اكتب FITT وحساب كارفونن للمريض.', 'PT10 · Table p.9',
                'كارفونن: MHR=160 ← HRR=95 ← 70–85% = 132–146 ← 30–60 د دانسينج/هيل-ووك!',
                [
                    _pt('3–4 أيام/ويك', 'Frequency: 1/day, 3–4 days/wk', 'مرة يومياً، 3–4 أيام بالأسبوع', ['3', '4', 'days', 'week'], ['3']),
                    _pt('70–85% HRR (132–146)', 'Intensity: 60–80% VO2max; 70–85% HRR; RPE 12–15 → Max HR 160, HRR 95 → Target 132–146 bpm', 'الشدة بكارفونن: 132–146 نبضة/دقيقة', ['132', '146', '160', '95', 'hrr', '70', '85', 'vo2max'], ['132']),
                    _pt('30–60 د كونتينيوس', 'Time: 30–60 min continuous', 'الوقت: 30–60 دقيقة متواصلة', ['30', '60', 'min', 'continuous'], ['30']),
                    _pt('دانسينج وهيل-ووك', 'Type: dancing, hill walking, resistance (independent)', 'رقص، مشي في مرتفعات، ومقاومة باستقلالية', ['dancing', 'hill', 'walking', 'resistance'], ['hill']),
                ],
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>1/day, 3–4 d/wk</td><td>60–80% VO2max; 70–85% HRR; RPE 12–15</td><td>30–60 min continuous</td><td>Dancing, hill walking, resistance (independent)</td></tr></tbody></table></div><p>Max HR = 220 − 60 = <b>160</b>; HRR = 160 − 65 = <b>95</b> → Target (70–85%) = <b>132–146 bpm</b>.</p>',
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>1/day, 3–4 d/wk</td><td>60–80% VO2max; 70–85% HRR; RPE 12–15</td><td>30–60 min continuous</td><td>Dancing, hill walking, resistance (independent)</td></tr></tbody></table></div>'),

            _cq('c4_p3', 'Q3. Exercise today?', 'هيمرن النهاردة ولا لأ؟ وليه؟', 'Labib 53-Q #44',
                'لأ! بوست-بون وريفير ← ضغط 205/105 (>200/100) + فيفر 38.5!',
                [
                    _pt('لأ — بوست-بون', 'NO — postpone & refer to doctor', 'ممنوع النهاردة — أجّل وحوّل للدكتور', ['no', 'postpone', 'refer', 'doctor'], ['no']),
                    _pt('205/105 (>200/100)', 'BP 205/105 mmHg exceeds 200/100 contraindication', 'ضغط الدم 205/105 أعلى من الحد الآمن 200/100', ['205', '105', '200', '100', 'bp'], ['205']),
                    _pt('فيفر 38.5 (إيلنس)', 'Fever 38.5°C (acute systemic illness)', 'حرارة مرتفعة 38.5 = مرض حاد مانع للتمرين', ['fever', '38.5', 'illness', 'acute'], ['fever']),
                ],
                '<p><b>No — postpone &amp; refer to doctor.</b> Both <b>BP 205/105 (&gt;200/100)</b> and <b>fever (acute illness)</b> are contraindications.</p>'),

            _cq('c4_p4', 'Q4. ECG meaning.', 'إيه تفسير الـ Q waves في V1–V3 مع ST طبيعي؟', 'ECG Table p.8',
                'أولد أنتيـريور MI (LAD, V1–V4) ← ST راجعة والـ Q بيرسيست!',
                [
                    _pt('أولد أنتيـريور (LAD)', 'Old / healed anterior MI (LAD territory, V1–V4)', 'جلطة قديمة ملتئمة في الجدار الأمامي (شريان LAD)', ['old', 'healed', 'anterior', 'mi', 'lad', 'v1', 'v4'], ['anterior']),
                    _pt('Q بيرسيست دائم', 'ST/T normalized; pathological Q waves persist permanently', 'موجة ST/T رجعت طبيعية لكن موجة Q بتفضل ثابتة مدى الحياة', ['q', 'persist', 'permanently', 'normalized'], ['persist']),
                ],
                '<p><b>Old / healed anterior MI (LAD territory, V1–V4).</b> ST/T normalized; Q waves persist permanently.</p>'),

            _cq('c4_p5', 'Q5. ECG changes summary.', 'لخّص تغيرات رسم القلب الـ 5 الأساسية.', 'ECG Table p.8',
                'داون <2 (مايلد) ← داون ≥2 (ستوب!) ← بيكد T (إيرلي) ← أب >1 (أكيوت MI) ← كيو (أولد)!',
                [
                    _pt('ST↓ <2 = مايلد', 'ST depression < 2 mm = mild–moderate reversible ischemia', 'انخفاض ST أقل من 2 مم = نقص تروية خفيف-متوسط (راقب)', ['st', 'depression', '2', 'mild', 'reversible', 'ischemia'], ['mild']),
                    _pt('ST↓ ≥2 = ستوب', 'ST depression ≥ 2 mm = high-risk ischemia → STOP test', 'انخفاض ST 2 مم أو أكتر = خطير وأوقف الاختبار فوراً', ['st', 'depression', '2', 'high', 'risk', 'stop'], ['stop']),
                    _pt('بيكد T = إيرلي', 'Peaked T → T inversion = early ischemia / evolving MI', 'موجة T مدببة ثم مقلوبة = نقص تروية مبكر أو جلطة تتطور', ['peaked', 't', 'inversion', 'early', 'evolving'], ['inversion']),
                    _pt('ST↑ >1 = أكيوت MI', 'ST elevation > 1 mm (≥ 2 leads) = acute MI (transmural)', 'ارتفاع ST أكتر من 1 مم = جلطة حادة كاملة السمك', ['st', 'elevation', '1', 'acute', 'mi', 'transmural'], ['elevation']),
                    _pt('Q = أولد هيلد', 'Pathological Q wave = old healed infarct (dead muscle)', 'موجة Q مرضية = جلطة قديمة ميتة ومندملة', ['q', 'old', 'healed', 'infarct', 'dead'], ['old']),
                ],
                '<div class="tbl-wrap"><table><thead><tr><th>ECG Change</th><th>Meaning</th></tr></thead><tbody><tr><td><b>ST ↓ &lt; 2 mm</b></td><td>Mild–mod reversible ischemia</td></tr><tr><td><b>ST ↓ ≥ 2 mm</b></td><td>High-risk ischemia → STOP test</td></tr><tr><td><b>Peaked T → T inv.</b></td><td>Early ischemia / evolving MI</td></tr><tr><td><b>ST ↑ &gt; 1 mm (≥2 leads)</b></td><td>Acute MI (transmural injury)</td></tr><tr><td><b>Pathological Q</b></td><td>Old healed infarct (dead muscle)</td></tr></tbody></table></div>',
                '<div class="tbl-wrap"><table><thead><tr><th>ECG Change</th><th>Meaning</th></tr></thead><tbody><tr><td><b>ST ↓ &lt; 2 mm</b></td><td>Mild–mod reversible ischemia</td></tr><tr><td><b>ST ↓ ≥ 2 mm</b></td><td>High-risk ischemia → STOP test</td></tr><tr><td><b>Peaked T → T inv.</b></td><td>Early ischemia / evolving MI</td></tr><tr><td><b>ST ↑ &gt; 1 mm (≥2 leads)</b></td><td>Acute MI (transmural injury)</td></tr><tr><td><b>Pathological Q</b></td><td>Old healed infarct (dead muscle)</td></tr></tbody></table></div>'),

            _cq('c4_p6', 'Q6. Intensity difference vs. Phase III.', 'إيه فرق الشدة بين Phase III و Phase IV؟', 'Cardiac Table p.9',
                'فيز 3: 60–70% MHR و RPE 12–13 ← فيز 4: 70–85% HRR و RPE 12–15!',
                [
                    _pt('فيز 3 (60–70% MHR)', 'Phase III: 60–70% max HR, RPE 12–13, 40–60% VO2max (supervised)', 'المرحلة 3: 60–70% من أقصى نبض وRPE 12–13 بإشراف', ['60', '70', 'max', '12', '13', 'supervised'], ['supervised']),
                    _pt('فيز 4 (70–85% HRR)', 'Phase IV: 70–85% HRR, RPE 12–15, 60–80% VO2max (independent)', 'المرحلة 4: 70–85% من احتياطي النبض وRPE 12–15 باستقلالية', ['70', '85', 'hrr', '12', '15', '80', 'independent'], ['hrr']),
                ],
                '<p><b>Phase III:</b> 60–70% max HR, RPE 12–13, 40–60% VO2max (supervised). <b>Phase IV:</b> 70–85% HRR, RPE 12–15, 60–80% VO2max (independent).</p>'),
        ],
    ),

    _case(
        'lung_3', 6, 'lung', 'Lung Case 3', 'backup4', 'خطة تانية #6',
        'تغطي أولوية د. لبيب #1 (Muscles of inspiration & expiration) + Q21 وQ22 + Hoover\'s sign!',
        "Lung Case 3 — Severe Hyperinflation & Muscles of Breathing (Hoover's Sign)",
        'Part I · 4 Qs · عضلات التنفس',
        "Mrs. N, 68 y, severe COPD (GOLD 3). Elevated shoulders, neck muscle use, lower ribs move inward on inspiration (Hoover's sign). Relieved leaning forward. Flattened diaphragm on CXR.",
        'السيدة N، 68 سنة، COPD شديد GOLD 3. أكتافها مرفوعة وبتستخدم عضلات الرقبة، والضلوع السفلية بتدخل لجوه مع الشهيق (Hoover’s sign)، وبترتاح لما تميل لقدام.',
        [
            _cq('l3_q1', 'Q1. Muscles of inspiration.', 'اذكر عضلات الشهيق الأساسية والمساعدة.', 'Labib 53-Q #21',
                'كوايَت: ديافرام (70% فيرتيكال) + إكسترنال ← أكسيسوري: SCM وسكالين ← أبر-تراب وبيكس ← سيراتوس وليفيتور وإريكتور!',
                [
                    _pt('ديافرام (70% ↑V)', 'Quiet: Diaphragm (~70%, increases vertical diameter)', 'الأساسية: الحجاب الحاجز 70% (بيزود القطر الرأسي)', ['diaphragm', '70', 'vertical'], ['diaphragm']),
                    _pt('إكسترنال إنتركوستال', 'Quiet: External intercostals (+ parasternal internal intercostals)', 'العضلات بين الضلوع الخارجية (وجزء parasternal)', ['external', 'intercostals', 'parasternal'], ['external']),
                    _pt('SCM وسكالين', 'Accessory: SCM & scalenes', 'عضلات الرقبة المساعدة: SCM وScalenes', ['scm', 'sternocleidomastoid', 'scalenes'], ['scalenes']),
                    _pt('أبر-تراب وبيكس', 'Accessory: Upper trapezius & pectoralis major/minor', 'الترابيس العلوية وعضلات الصدر الكبرى والصغرى', ['trapezius', 'pectoralis', 'pecs', 'major', 'minor'], ['trapezius']),
                    _pt('سيراتوس وليفيتور', 'Accessory: Serratus anterior/post. sup., levator scapulae & erector spinae', 'المنشارية ورافعة اللوح وناصبة العمود الفقري', ['serratus', 'levator', 'erector', 'spinae'], ['serratus']),
                ],
                '<p><b>Quiet:</b> Diaphragm (~70%, <b>↑ vertical</b>) &amp; external intercostals (+ parasternal internal intercostals). <b>Accessory:</b> SCM, scalenes, upper trap, pecs major/minor, serratus ant., levator scapulae, serratus post. sup., erector spinae.</p>'),

            _cq('l3_q2', 'Q2. Muscles of expiration.', 'اذكر عضلات الزفير الهادئ والمساعد والقسري.', 'Labib 53-Q #22',
                'كوايَت: باسيف (ريكويل) ← أسيستِد: إنترنال وإنرموست وسابكوستال ← فورسد: أبدومينالز!',
                [
                    _pt('كوايَت = باسيف', 'Quiet: Passive (elastic recoil)', 'الزفير الهادئ سلبي بالارتداد المرن للرئة', ['quiet', 'passive', 'elastic', 'recoil'], ['passive']),
                    _pt('إنترنال / سابكوستال', 'Assisted: Internal/innermost intercostals, subcostales, transversus thoracis, serratus post. inf.', 'المساعدة: بين الضلوع الداخلية وتحت الضلوع والمستعرضة الصدرية', ['internal', 'innermost', 'subcostales', 'transversus', 'serratus'], ['internal']),
                    _pt('فورسد = أبدومينالز', 'Forced: Abdominals', 'الزفير القسري الأساسي هو عضلات البطن', ['forced', 'abdominals', 'abdominal'], ['abdominals']),
                ],
                '<p><b>Quiet:</b> Passive (elastic recoil). <b>Assisted:</b> Internal intercostals (interosseous), innermost intercostals, subcostales, transversus thoracis, serratus post. inf. <b>Forced:</b> Abdominals.</p>'),

            _cq('l3_q3', "Q3. Hoover's sign and why hyperinflation recruits accessory muscles.", "اشرح علامة Hoover وليه الانتفاخ بيشغّل عضلات الرقبة؟", 'New Case Fact',
                'هوفر = ضلوع سفلية تدخل إينوارد مع الشهيق ← ديافرام فلات يخسر زون أوف أبوزيشن ← يشغل نِك-أكسيسوري!',
                [
                    _pt('إينوارد مع الشهيق', "Hoover's sign: paradoxical inward movement of lower costal margin on inspiration", 'حركة عكسية للضلوع السفلية لجوه وقت الشهيق', ['inward', 'paradoxical', 'lower', 'costal', 'inspiration', 'hoover'], ['inward']),
                    _pt('زون أوف أبوزيشن', 'Flattened diaphragm loses its zone of apposition & pulls lower ribs inward', 'الحجاب الحاجز المسطّح بيفقد منطقة الالتصاق فيسحب الضلوع لجوه', ['flattened', 'zone', 'apposition', 'pulls'], ['apposition']),
                    _pt('أكسيسوري ↑ WOB', 'Mechanical disadvantage forces neck/shoulder accessory recruitment → ↑ WOB', 'ضعفه الميكانيكي يجبر عضلات الرقبة والكتف تشتغل فيزيد مجهود النفس', ['neck', 'shoulder', 'accessory', 'wob', 'disadvantage'], ['accessory']),
                ],
                "<p><b>Hoover's sign:</b> Paradoxical <b>inward movement of lower costal margin</b> during inspiration. Flattened horizontal diaphragm loses its <b>zone of apposition</b> and pulls lower ribs inward → forces neck/shoulder accessory muscle use &amp; ↑ WOB.</p>"),

            _cq('l3_q4', 'Q4. Dyspnea-relieving positions and strategies.', 'اذكر الوضعيات والاستراتيجيات اللي بتقلل النهجان.', 'PT10 · COPD',
                'فوروَرد-لين ← ستاندينج سبورت ← هاي سايد-لاينج ← يثبت الشولدر ويرفع ديافرام + PLB ومروحة!',
                [
                    _pt('فوروَرد-لين سيتينج', 'Forward-lean sitting (arms on table/pillows)', 'الجلوس مايل لقدام والذراعين مسنودين على ترابيزة أو مخدات', ['forward', 'lean', 'sitting', 'table', 'pillows'], ['forward']),
                    _pt('ستاند وسايد-لاينج', 'Supported standing (wall/walker) & high side-lying', 'الوقوف مسنود على حائط أو مشاية والنوم الجانبي العالي', ['standing', 'wall', 'walker', 'high', 'side'], ['side']),
                    _pt('يثبت شولدر وديافرام', 'Fixes shoulder girdle & pushes diaphragm up (better length-tension)', 'بيثبت الكتف لعضلات الرقبة وبيدفع الحجاب الحاجز لفوق لطول أفضل', ['shoulder', 'girdle', 'diaphragm', 'length', 'tension'], ['length']),
                    _pt('PLB + بيسد + فان', 'Combine w/ PLB, paced breathing, energy conservation, fan & relaxation', 'يُجمع مع ضم الشفايف وتنظيم النفس وتوفير الطاقة ومروحة واسترخاء', ['plb', 'pursed', 'paced', 'energy', 'fan', 'relaxation'], ['fan']),
                ],
                '<p><b>Forward-lean sitting</b> (arms on table/pillows), supported standing (wall/walker), high side-lying. Fixes shoulder girdle &amp; pushes diaphragm up (better length-tension). Combine w/ <b>PLB, paced breathing, energy conservation, fan, relaxation</b>.</p>'),
        ],
    ),

    _case(
        'lung_8', 7, 'lung', 'Lung Case 8', 'backup4', 'خطة تانية #7',
        'تغطي أولوية د. لبيب #2 كاملة (أحجام وسعات الرئة بأرقام البالغين!) + Q23, Q24, Q27 + Chest expansion ≥ 2.5 cm.',
        'Lung Case 8 — Severe Kyphoscoliosis (Extrinsic Restriction)',
        'Part I · 4 Qs · أحجام الرئة',
        'Ms. S, 35 y, thoracic kyphoscoliosis (Cobb 85°). Dyspnea, rapid shallow breathing, low expansion, clear chest, SpO2 95% rest. PFTs: FVC 48%, FEV1 50%, ratio 0.86, TLC 52%, RV 70%, DLCO/VA normal.',
        'آنسة S، 35 سنة، انحناء وتحدّب شديد بالعمود الفقري (Cobb 85°). نفس سريع وسطحي، تمدد صدر ضعيف، صدر صافي، نسبة FEV1/FVC = 0.86، TLC = 52% وDLCO/VA طبيعي.',
        [
            _cq('l8_q1', 'Q1. Causes of restrictive lung disease.', 'اذكر أسباب الأمراض الرئوية التقييدية (داخلية وخارجية).', 'Labib 53-Q #27',
                'إنترينسك (IPF/ساركويد) ← تشِست-وول (كايفوسكوليوسيس) ← بلورا (إفيوجن) ← نيورومَسكولار (GBS/MG)!',
                [
                    _pt('إنترينسك (IPF)', 'Intrinsic: IPF, sarcoidosis, pneumoconiosis, HP, drug/radiation, CTD, ARDS, edema, resection', 'داخل نسيج الرئة: تليّف رئوي IPF وساركويد وARDS وتسمم أدوية', ['intrinsic', 'ipf', 'sarcoidosis', 'pneumoconiosis', 'ards', 'edema'], ['intrinsic']),
                    _pt('تشِست-وول (كايفو)', 'Extrinsic — Chest wall: kyphoscoliosis, obesity, AS, flail chest', 'جدار الصدر: تحدّب وانحناء العمود الفقري وسمنة والتهاب فقاري', ['chest', 'wall', 'kyphoscoliosis', 'obesity', 'ankylosing', 'flail'], ['kyphoscoliosis']),
                    _pt('بلورا (إفيوجن)', 'Extrinsic — Pleura: effusion, pneumothorax, thickening/fibrosis', 'الغشاء البلوري: ارتشاح أو استرواح صدري أو تسمّك', ['pleura', 'effusion', 'pneumothorax', 'thickening'], ['effusion']),
                    _pt('نيورو (GBS/ALS)', 'Extrinsic — Neuromuscular: GBS, MG, MD, ALS, SCI, diaphragm paralysis', 'عصبي عضلي: جيلان باري ووهن عضلي وشلل الحجاب الحاجز', ['neuromuscular', 'gbs', 'mg', 'als', 'sci', 'paralysis'], ['neuromuscular']),
                ],
                '<p><b>Intrinsic:</b> IPF, sarcoidosis, pneumoconiosis, HP, drug/radiation, CTD, ARDS, edema, resection. <b>Extrinsic — Chest wall:</b> kyphoscoliosis, obesity, AS, flail chest. <b>Pleura:</b> effusion, pneumothorax, thickening. <b>Neuromuscular:</b> GBS, MG, MD, ALS, SCI, diaphragm paralysis.</p>'),

            _cq('l8_q2', 'Q2. Lung volumes & capacities (adult values).', 'اكتب أحجام وسعات الرئة الطبيعية للبالغين بالأرقام.', 'Labib 53-Q #23/#24',
                'فوليومز: TV 500 · IRV 3000 · ERV 1100 · RV 1200 ← كاباسيتيز: IC 3500 · FRC 2300 · VC 4600 · TLC 5800!',
                [
                    _pt('TV=500 · IRV=3000', 'TV ~500 mL & IRV ~3000 mL', 'حجم التنفس العادي 500 مل والشهيق الاحتياطي 3000 مل', ['tv', '500', 'irv', '3000'], ['500']),
                    _pt('ERV=1100 · RV=1200', 'ERV ~1100 mL & RV ~1200 mL', 'الزفير الاحتياطي 1100 مل والمتبقي 1200 مل (لا يقاس بالسبايرومتري العادي)', ['erv', '1100', 'rv', '1200'], ['1200']),
                    _pt('IC=3500 · FRC=2300', 'IC (TV+IRV) ~3500 mL & FRC (ERV+RV) ~2300 mL', 'سعة الشهيق 3500 مل والسعة المتبقية الوظيفية 2300 مل', ['ic', '3500', 'frc', '2300'], ['2300']),
                    _pt('VC=4600 · TLC=5800', 'VC (IRV+TV+ERV) ~4600 mL & TLC (VC+RV) ~5800 mL', 'السعة الحيوية 4600 مل والسعة الكلية للرئة 5800 مل', ['vc', '4600', 'tlc', '5800'], ['5800']),
                    _pt('بليثيزمو/باترن', 'RV/FRC/TLC need plethysmography/gas dilution; Restriction: all ↓ | Obstruction: RV/FRC/TLC ↑', 'في التقييدي كله يقل، في الانسدادي RV/FRC/TLC تزيد', ['plethysmography', 'dilution', 'restriction', 'obstruction'], ['plethysmography']),
                ],
                '<p><b>Volumes:</b> TV ~500 · IRV ~3000 · ERV ~1100 · RV ~1200 mL. <b>Capacities:</b> IC (TV+IRV) ~3500 · <b>VC (IRV+TV+ERV) ~4600</b> · FRC (ERV+RV) ~2300 · <b>TLC (VC+RV) ~5800 mL</b>. (RV/FRC/TLC need plethysmography/gas dilution.) Restriction: all ↓. Obstruction: RV/FRC/TLC ↑.</p>'),

            _cq('l8_q3', 'Q3. Why is DLCO normal despite low TLC?', 'ليه الـ DLCO طبيعي رغم إن الـ TLC نازلة؟', 'High-Yield MCQ',
                'البارينكيما إينتاكت ← ده إكسترينسك (تشِست-وول) ← فـ DLCO/VA بريزيرفد!',
                [
                    _pt('بارينكيما إينتاكت', 'Lung parenchyma & alveolar-capillary membrane are intact', 'نسيج الرئة وغشاء تبادل الغازات سليمين تماماً', ['parenchyma', 'membrane', 'intact'], ['intact']),
                    _pt('إكسترينسك (تشِست-وول)', 'Restriction is extrinsic (deformed chest wall) → DLCO/VA preserved', 'التقييد خارجي من جدار الصدر فقط فكفاءة التبادل لكل وحدة محفوظة', ['extrinsic', 'chest', 'wall', 'preserved', 'dlco'], ['extrinsic']),
                ],
                '<p>Lung parenchyma &amp; alveolar-capillary membrane are <b>intact</b>; restriction is <b>extrinsic</b> (deformed chest wall). Gas transfer per ventilated unit (<b>DLCO/VA</b>) is preserved.</p>'),

            _cq('l8_q4', 'Q4. Measuring chest expansion & normal values.', 'إزاي تقيس تمدد الصدر وإيه القيمة الطبيعية؟', 'Oral/Practical',
                'شريط قياس: أكزيلا ← نيبل (4th ICS) ← زيفويد ← النورمال ≥ 2.5 سم (3–5 سم تحت)!',
                [
                    _pt('أكزيلا / نيبل / زيفويد', 'Tape measure at axillary, nipple (4th ICS) & xiphoid levels (max insp. − full exp.)', 'القياس بالشريط عند الإبط والحلمة (الرابع) وعظم الخنجر (شهيق كامل − زفير كامل)', ['tape', 'axillary', 'nipple', '4th', 'xiphoid'], ['xiphoid']),
                    _pt('نورمال ≥ 2.5 سم', 'Normal: ≥ 2.5 cm (often 3–5 cm lower zone); hands palpate symmetry', 'الطبيعي 2.5 سم فأكثر (وعادة 3–5 سم في الجزء السفلي)', ['2.5', '3', '5', 'cm', 'symmetry'], ['2.5']),
                ],
                '<p>Tape measure at <b>axillary, nipple (4th ICS), and xiphoid</b> levels: max inspiration minus full expiration. <b>Normal: ≥ 2.5 cm</b> (often 3–5 cm lower zone). Hands palpate symmetry.</p>'),
        ],
    ),

    _case(
        'lung_9', 8, 'lung', 'Lung Case 9', 'backup4', 'خطة تانية #8',
        'تغطي أسئلة الكحة (Q35, Q36) وعلاج الـ Restrictive (Q41) + أرقام فشل التنفس الوشيك في Guillain-Barré.',
        'Lung Case 9 — Ascending Weakness & Weak Cough (Guillain-Barré / Neuromuscular)',
        'Part I · 4 Qs · Cough + Restrictive PT',
        'Mr. O, 29 y, 75 kg, Guillain-Barré syndrome. Rapid shallow breathing, abdominal paradox supine, weak cough, wet chest, SpO2 92%. VC 1.1 L, MIP −25 cmH2O.',
        'أستاذ O، 29 سنة، 75 كجم، جيلان باري (ضعف صاعد). نفس سريع وسطحي، تنفس بطني عكسي، كحة ضعيفة وصدر مبلل، VC = 1.1 لتر وMIP = −25 cmH2O.',
        [
            _cq('l9_q1', 'Q1. Cough steps & factors reducing effectiveness.', 'اذكر خطوات الكحة والعوامل اللي بتضعفها.', 'Labib 53-Q #35 & #36',
                'إيريتيشن ← إنسبيريشن (85–90%) ← كومبريشن (0.2 ث) ← إكسبَلشن ← وتضعف بويكنس وبين وسيديشن وأوبِستي!',
                [
                    _pt('إيريتيشن (فيجال)', '(1) Irritation (vagal afferent)', 'الخطوة 1: تهيّج المستقبلات العصبية (العصب الحائر)', ['irritation', 'vagal', 'afferent'], ['irritation']),
                    _pt('إنسبيريشن (85–90%)', '(2) Deep inspiration (85–90% TLC)', 'الخطوة 2: شهيق عميق لـ 85–90% من سعة الرئة', ['inspiration', 'deep', '85', '90', 'tlc'], ['inspiration']),
                    _pt('كومبريشن (0.2 ث)', '(3) Compression (glottis closed ~0.2 s, ↑ intrathoracic pressure)', 'الخطوة 3: انغلاق لسان المزمار وارتفاع الضغط', ['compression', 'glottis', 'closed', '0.2', 'pressure'], ['compression']),
                    _pt('إكسبَلشن (إكسبلوسيف)', '(4) Explosive expulsion', 'الخطوة 4: فتح مفاجئ وطرد انفجاري للهوا والبلغم', ['expulsion', 'explosive'], ['expulsion']),
                    _pt('ضعف/بين/سيديشن', 'Decreased by: weak muscles, glottic incompetence, pain, collapse, thick secretions, low volumes, sedation, obesity', 'تضعف بالضعف العضلي والألم وانسداد الشعب والمهدئات والسمنة', ['weak', 'pain', 'glottic', 'secretions', 'sedation', 'obesity', 'low'], ['sedation']),
                ],
                '<p><b>Steps:</b> (1) Irritation (vagal) → (2) Deep insp. (85–90% TLC) → (3) Compression (glottis closed ~0.2 s) → (4) Explosive expulsion. <b>Decreased by:</b> weak insp/exp muscles, glottic incompetence, pain, airway collapse, thick secretions, low volumes, sedation, poor cooperation, obesity.</p>'),

            _cq('l9_q2', 'Q2. PT management of restrictive lung disease.', 'اكتب خطة العلاج الطبيعي للأمراض التقييدية.', 'Labib 53-Q #41',
                'أسِس (6MWT/MIP) ← ديب برِثينج + هولد ← إنسِنتف + IMT ← إير-ستاكنج و NIV ← وستوب لو SpO2 <88%!',
                [
                    _pt('أسِس (6MWT/MIP)', 'Assessment: dyspnea, expansion, 6MWT + SpO2, MIP/MEP, VC, cough strength, posture', 'تقييم: النهجان، التمدد، مشي 6 دقائق، MIP/MEP، VC، قوة الكحة', ['assessment', '6mwt', 'mip', 'mep', 'vc', 'cough', 'posture'], ['6mwt']),
                    _pt('ديب برِثينج + IS/IMT', 'Treatment: deep breathing + insp. hold, thoracic expansion, IS, IMT, chest mobility, rehab (8–12 wks)', 'علاج: تنفس عميق مع حبس وتوسيع صدر وحافز تنفس وIMT وتأهيل 8–12 أسبوع', ['deep', 'hold', 'expansion', 'incentive', 'spirometry', 'imt', 'mobility', 'rehab'], ['incentive']),
                    _pt('إير-ستاكنج و NIV', 'Neuromuscular: air stacking, assisted cough, early NIV, prevent atelectasis', 'العصبي العضلي: حشر هوا وكحة مساعدة وNIV مبكر ومنع انكماش الرئة', ['air', 'stacking', 'assisted', 'cough', 'niv', 'atelectasis'], ['stacking']),
                    _pt('ستوب لو SpO2 <88%', 'Stop if SpO2 < 88%, chest pain, severe dyspnea, or dizziness', 'وقف لو الأكسجين أقل من 88% أو ألم صدر أو دوخة أو نهجان شديد', ['stop', '88', 'chest', 'pain', 'dizziness'], ['88']),
                ],
                '<p><b>Assessment:</b> dyspnea, expansion, 6MWT+SpO2, MIP/MEP, VC, cough strength, posture. <b>Treatment:</b> deep breathing + hold, thoracic expansion, IS, IMT, chest wall mobility, rehab (8–12 wks, interval + O2). <b>Neuromuscular:</b> air stacking, assisted cough, early NIV. <b>Stop if SpO2 &lt;88%</b>, chest pain, severe dyspnea, dizziness.</p>'),

            _cq('l9_q3', 'Q3. Signs of impending ventilatory failure.', 'إيه علامات فشل التنفس الوشيك في جيلان باري؟', 'Critical Cutoffs',
                'VC <20 مل/كجم ← MIP أضعف من −30 ← PaCO2 ↑ و SpO2 ↓ ← بارادوكس وأكسيسوري ← مش قادر يعد لـ 20!',
                [
                    _pt('VC < 20 mL/kg', 'VC < 20 mL/kg (here 1.1 L ≈ 15 mL/kg)', 'السعة الحيوية أقل من 20 مل لكل كجم (هنا 15 مل/كجم = خطر!)', ['vc', '20', 'ml', 'kg', '15'], ['20']),
                    _pt('MIP < −30 cmH2O', 'MIP weaker than −30 cmH2O', 'قوة الشهيق أضعف من −30 cmH2O', ['mip', '30', '-30', 'cmh2o'], ['30']),
                    _pt('CO2 ↑ و SpO2 ↓', 'Rising PaCO2 and falling SpO2', 'ارتفاع CO2 وهبوط الأكسجين', ['paco2', 'co2', 'spo2', 'rising', 'falling'], ['paco2']),
                    _pt('رابد وبارادوكس', 'Rapid shallow breathing, abdominal paradox & accessory use', 'نفس سريع سطحي وحركة عكسية للبطن واستخدام عضلات الرقبة', ['rapid', 'shallow', 'paradox', 'accessory'], ['paradox']),
                    _pt('كاونت < 20', 'Unable to count to 20 in one breath → urgent ICU/NIV alert', 'مش قادر يعد لـ 20 في نفس واحد ← إنذار عاجل للعناية المركزة', ['count', '20', 'breath', 'icu', 'niv'], ['count']),
                ],
                '<p><b>VC &lt; 20 mL/kg</b> (here 1.1 L ≈ 15 mL/kg) · <b>MIP weaker than −30 cmH2O</b> · rising PaCO2 · falling SpO2 · rapid shallow breathing · abdominal paradox · accessory use · <b>unable to count to 20</b> in one breath. → Urgent ICU/NIV alert.</p>'),

            _cq('l9_q4', 'Q4. Assisted cough techniques.', 'اذكر طرق مساعدة الكحة لمرضى الضعف العصبي العضلي.', 'ICU / Neuro',
                'إير-ستاكنج ← مانيوال-ثراست ← كَفّ-أسِيست ← ساكشن ← بوزيشن و NIV!',
                [
                    _pt('إير-ستاكنج', 'Air stacking (bag / glossopharyngeal breathing)', 'تجميع الهوا بالكيس أو التنفس البلعومي', ['air', 'stacking', 'bag', 'glossopharyngeal'], ['stacking']),
                    _pt('مانيوال ثراست', 'Manual assisted cough (abdominal thrust timed w/ expiration)', 'ضغطة بطن يدوية متزامنة مع الزفير', ['manual', 'abdominal', 'thrust', 'expiration'], ['thrust']),
                    _pt('كَفّ-أسِيست (MI-E)', 'Mechanical insufflation-exsufflation (cough assist)', 'جهاز الكحة الميكانيكي (دفع وسحب)', ['mechanical', 'insufflation', 'exsufflation', 'cough', 'assist'], ['mechanical']),
                    _pt('ساكشن + بوزيشن + NIV', 'Suction, positioning/humidification & NIV', 'الشفط والوضعيات والترطيب والتهوية غير التداخلية', ['suction', 'positioning', 'humidification', 'niv'], ['suction']),
                ],
                '<p><b>Air stacking</b> (bag/glossopharyngeal) · <b>Manual assisted cough</b> (abdominal thrust timed w/ exp.) · Mechanical insufflation-exsufflation (cough assist) · Suction · Positioning/humidification · NIV.</p>'),
        ],
    ),

    # =========================================================================
    # TIER C: REST 8 (#9 – #16) — باقي الملف للاطلاع السريع والـ MCQ
    # =========================================================================
    _case(
        'lung_4', 9, 'lung', 'Lung Case 4', 'rest8', 'باقي الملف #9',
        'تغطي تعريف Bronchiectasis وSuppurative (Q26, Q28) + Cole\'s vicious cycle + 3 أنواع و3 طبقات بلغم.',
        'Lung Case 4 — Chronic Productive Cough Since Childhood (Bronchiectasis)',
        'Part I · 5 Qs · Suppurative',
        'Mrs. L, 45 y, childhood measles/pneumonia. Daily ~60 mL thick mucopurulent 3-layer sputum, blood-streaked, 3 infections/yr. Clubbing, coarse bibasal crackles changing with cough. HRCT: signet-ring sign & tram-tracks. FEV1/FVC 0.62.',
        'السيدة L، 45 سنة، حصبة/التهاب رئوي في الطفولة، بلغم يومي 60 مل 3 طبقات ودم خفيف، تطبّل أصابع، HRCT فيه signet-ring وtram-tracks.',
        [
            _cq('l4_q1', 'Q1. Define bronchiectasis.', 'عرّف توسع الشعب الهوائية (Bronchiectasis).', 'Labib 53-Q #26',
                'دايلات دائم ← تدمير وول ← إنفكشن كرونيك ← وميوكوسيلياري واقع ← HRCT!',
                [
                    _pt('دايلات دائم للشعب', 'Permanent abnormal bronchial dilatation', 'توسع دائم وغير طبيعي في الشعب الهوائية', ['permanent', 'abnormal', 'bronchial', 'dilatation', 'dilation'], ['dilatation']),
                    _pt('تدمير جدران', 'Elastic/muscular wall destruction', 'تدمير الأنسجة المرنة والعضلية بجدار الشعب', ['elastic', 'muscular', 'wall', 'destruction'], ['destruction']),
                    _pt('إنفكشن + كليرَنس ↓', 'Chronic infection & impaired mucociliary clearance', 'التهاب مزمن وضعف حركة الأهداب', ['chronic', 'infection', 'mucociliary', 'clearance'], ['mucociliary']),
                    _pt('HRCT (ساينت-رينج)', 'Diagnosed by HRCT (signet-ring sign & tram-tracks)', 'تشخيصها بالأشعة المقطعية عالية الدقة HRCT', ['hrct', 'signet', 'ring', 'tram'], ['hrct']),
                ],
                '<p>Permanent abnormal bronchial dilatation with elastic/muscular wall destruction, chronic infection, and impaired mucociliary clearance. Diagnosed by <b>HRCT</b> (signet-ring &amp; tram-tracks).</p>'),

            _cq('l4_q2', 'Q2. Define suppurative lung disease.', 'عرّف أمراض الرئة الصديدية.', 'Labib 53-Q #28',
                'كرونيك باكتيريا ← بلغم بَص (صديد) ← كليرَنس ↓ ودامدج ← أوبستراكت غالباً!',
                [
                    _pt('إنفكشن + بَص', 'Chronic/recurrent bacterial infection with excessive purulent sputum (pus)', 'عدوى بكتيرية مزمنة مع بلغم صديدي غزير', ['chronic', 'bacterial', 'infection', 'purulent', 'pus', 'sputum'], ['purulent']),
                    _pt('دامدج + أمثلة', 'Impaired clearance & structural damage (bronchiectasis, CF, PCD, abscess, empyema); mostly obstructive', 'ضعف تصريف وتدمير نسيجي وغالباً نمط انسدادي', ['clearance', 'damage', 'bronchiectasis', 'cf', 'abscess', 'empyema', 'obstructive'], ['obstructive']),
                ],
                '<p>Chronic/recurrent airway, parenchymal, or pleural conditions w/ bacterial infection, excessive purulent sputum (pus), impaired clearance, and structural damage (bronchiectasis, CF, PCD, abscess, empyema). Mostly obstructive.</p>'),

            _cq('l4_q3', "Q3. Explain Cole's vicious cycle.", 'اشرح حلقة كول المفرغة (Cole’s Vicious Cycle).', 'MCQ / Short Note',
                'إنسَلت ← ستيسِس ← كولونيزيشن ← إنفلاميشن (نيوتروفيل) ← دامدج ← ستيسِس أوحش!',
                [
                    _pt('إنسَلت → ستيسِس', 'Initial insult → impaired clearance & mucus stasis', 'إصابة مبدئية تؤدي لضعف تصريف وركود المخاط', ['insult', 'stasis', 'mucus', 'clearance'], ['stasis']),
                    _pt('كولون → إنفلاميشن', 'Bacterial colonization/infection → neutrophilic inflammation', 'استعمار بكتيري ثم التهاب بالنيوتروفيلز', ['bacterial', 'colonization', 'infection', 'neutrophilic', 'inflammation'], ['neutrophilic']),
                    _pt('دامدج + كسر الحلقة', 'Airway wall damage → worse stasis; break cycle w/ clearance, antibiotics & anti-inflammatories', 'تدمير الجدار يزود الركود — ونكسرها بالتصريف والمضادات', ['damage', 'break', 'clearance', 'antibiotics', 'anti'], ['damage']),
                ],
                '<p>Initial insult → impaired clearance &amp; mucus stasis → bacterial colonization/infection → neutrophilic inflammation → airway wall damage → worse stasis. Break cycle w/ clearance, antibiotics, anti-inflammatories.</p>'),

            _cq('l4_q4', 'Q4. Problem list (suppurative lung disease).', 'اذكر مشاكل أمراض الرئة الصديدية.', 'Oral Review',
                'سيكريشن وكحة ضعيفة ← هيموبتيسيس وإنفكشن ← أوبستراكت وهايبوكسيميا ← فاتيج وبوستشر و QoL!',
                [
                    _pt('سيكريشن + هيموبتيسيس', 'Retained secretions/ineffective cough; recurrent infections & hemoptysis', 'إفرازات محبوسة وعدوى متكررة وكحة بدم', ['secretions', 'cough', 'infections', 'hemoptysis'], ['secretions']),
                    _pt('أوبستراكت + فاتيج', 'Obstruction, dyspnea, hypoxemia, ↑ WOB, fatigue & ↓ tolerance', 'ضيق مجرى ونهجان ونقص أكسجين وإجهاد', ['obstruction', 'dyspnea', 'hypoxemia', 'wob', 'fatigue'], ['dyspnea']),
                    _pt('بوستشر + QoL', 'Poor posture/thoracic mobility, low QoL & daily self-care education need', 'ضعف القوام ومرونة الصدر وجودة الحياة', ['posture', 'mobility', 'qol', 'self', 'care'], ['qol']),
                ],
                '<p>Retained secretions/ineffective cough · recurrent infections &amp; hemoptysis · obstruction, dyspnea, hypoxemia · ↑ WOB, fatigue, ↓ tolerance · poor posture/thoracic mobility · low QoL &amp; need for daily self-care.</p>'),

            _cq('l4_q5', 'Q5. Morphological types & sputum findings.', 'اذكر الأنواع الشكلية الـ 3 وصفات البلغم.', 'High-Yield MCQ',
                'سيليندريكال (أخف) ← فاريكوس (بيدد) ← سيستيك/ساكيولار (أخطر) ← وبلغم 3 لايرز!',
                [
                    _pt('سيليندريكال (أخف)', 'Cylindrical (mildest)', 'الأسطواني — أخف نوع', ['cylindrical', 'mildest'], ['cylindrical']),
                    _pt('فاريكوس (بيدد)', 'Varicose (beaded)', 'الدوالي — متعرّج زي الخرز', ['varicose', 'beaded'], ['varicose']),
                    _pt('سيستيك (أشد)', 'Cystic / saccular (most severe)', 'الكيسي/المتكوّر — أخطر نوع', ['cystic', 'saccular', 'severe'], ['cystic']),
                    _pt('3 لايرز (رغوة/موكس/صديد)', 'Copious green/yellow sputum in 3 layers (froth, mucus, pus), may be foul/bloody', 'بلغم غزير أخضر/أصفر 3 طبقات: رغوة ومخاط وصديد', ['3', 'three', 'layers', 'froth', 'mucus', 'pus', 'copious'], ['froth']),
                ],
                '<p><b>Types:</b> <b>Cylindrical</b> (mildest) · <b>Varicose</b> (beaded) · <b>Cystic/saccular</b> (most severe). <b>Sputum:</b> copious green/yellow, <b>3 layers (froth, mucus, pus)</b>, blood-streaked/foul (anaerobes).</p>'),
        ],
    ),

    _case(
        'lung_5', 10, 'lung', 'Lung Case 5', 'rest8', 'باقي الملف #10',
        'تغطي Q38 (Huffing/ACBT) + Q39 (ACT list) + Cystic Fibrosis (Sweat Cl− > 60).',
        'Lung Case 5 — Cystic Fibrosis Exacerbation',
        'Part I · 4 Qs · ACBT + CF',
        'Ali, 8 y, CF (F508del homozygous), Pseudomonas colonized. Thick sticky sputum, wet cough, increased purulence/dyspnea × 4 d, clubbing, poor growth, fatty stools, SpO2 93%. No hemoptysis or reflux.',
        'علي، 8 سنين، تليف كيسي (F508del)، مصاب بـ Pseudomonas، بلغم سميك لزج، تطبّل أصابع، ضعف نمو وبراز دهني.',
        [
            _cq('l5_q1', 'Q1. PT management of suppurative lung disease.', 'لخّص العلاج الطبيعي للأمراض الصديدية.', 'Oral Review',
                'أسِس (PCF/MIP) ← أكتس + سالين + فيست ← إكسرسايز وبوستشر ← وبريكوشنز!',
                [
                    _pt('أسِس (PCF/6MWT)', 'Assessment: sputum, dyspnea, SpO2, auscultation, spirometry, MIP/MEP, PCF, 6MWT, posture', 'تقييم البلغم والنهجان والأكسجين وكفاءة الكحة PCF و6MWT', ['assessment', 'sputum', 'pcf', 'mip', '6mwt', 'posture'], ['pcf']),
                    _pt('أكتس + سالين قبلها', 'Treatment: ACTs (ACBT, PD, AD, PEP, perc/vib, HFCWO vest), nebulized saline first, exercise & infection control', 'تنظيف الشعب مع بخار ملحي قبل الجلسة وتمرين وتحكم في العدوى', ['act', 'acbt', 'pd', 'pep', 'vest', 'hfcwo', 'saline', 'infection'], ['saline']),
                    _pt('بريكوشنز (هيموب/رفلكس)', 'Precautions: hemoptysis, reflux/aspiration, rib fracture, osteoporosis, bleeding disorders', 'احتياطات: دم أو ارتجاع أو كسر ضلع أو هشاشة أو نزيف', ['hemoptysis', 'reflux', 'fracture', 'osteoporosis', 'bleeding'], ['reflux']),
                ],
                '<p><b>Assessment:</b> sputum, dyspnea, SpO2, auscultation, spirometry, MIP/MEP, PCF, 6MWT, posture. <b>Tx:</b> ACTs (ACBT, PD, AD, PEP/O-PEP, perc/vib, HFCWO vest), nebulized saline/humidification first, exercise/rehab, thoracic mobility, daily self-care &amp; infection control. <b>Precautions:</b> hemoptysis, reflux, rib fracture, osteoporosis, bleeding.</p>'),

            _cq('l5_q2', 'Q2. List airway clearance techniques.', 'اذكر أمثلة تقنيات تنظيف مجرى الهوا (ACTs).', 'Labib 53-Q #39',
                'ACBT · PD · بركاشن/فايب · أوتوجينك · PEP/فلاتر · فيست · كَف-أسِست · هَفّ وهيدريشن!',
                [
                    _pt('ACBT · PD · بركاشن', 'ACBT, postural drainage, percussion & vibration/shaking', 'دورة التنفس النشطة والتصريف الوضعي والخبط والاهتزاز', ['acbt', 'postural', 'drainage', 'percussion', 'vibration'], ['acbt']),
                    _pt('أوتوجينك · PEP/فلاتر', 'Autogenic drainage & PEP/oscillating PEP (Flutter, Acapella, bubble PEP)', 'التصريف الذاتي وأجهزة الضغط الإيجابي (Flutter/Acapella)', ['autogenic', 'pep', 'flutter', 'acapella', 'bubble'], ['flutter']),
                    _pt('فيست · MI-E · هَفّ', 'HFCWO vest, mechanical insufflation-exsufflation, controlled cough/huffing, hydration & pre-BD', 'الفيست الاهتزازي وجهاز الكحة والهَفّ والترطيب وموسّع الشعب', ['hfcwo', 'vest', 'mechanical', 'huffing', 'hydration', 'bronchodilator'], ['vest']),
                ],
                '<p>ACBT, PD, percussion &amp; vibration/shaking, AD, PEP/O-PEP (Flutter, Acapella, bubble PEP), HFCWO vest, MI-E, controlled cough/huffing, hydration, pre-therapy BD.</p>'),

            _cq('l5_q3', 'Q3. Describe ACBT.', 'اشرح خطوات دورة التنفس النشطة (ACBT).', 'Labib 53-Q #38',
                'بريث-كنترول (6–10) ← ثوراسيك إكسبانشن (3–4 + هولد 3 ث) ← بريث-كنترول ← هَفّ/FET (نهايتها 2 دراي هَفّ)!',
                [
                    _pt('بريث-كنترول (6–10)', '(1) Breathing control (6–10 relaxed breaths)', 'تحكم هادئ في النفس (6–10 أنفاس مرتاحة)', ['breathing', 'control', '6', '10', 'relaxed'], ['control']),
                    _pt('ثوراسيك + هولد 3 ث', '(2) Thoracic expansion (3–4 deep breaths w/ 3-s hold)', 'تمديد الصدر (3–4 أنفاس عميقة مع حبس 3 ثوانٍ)', ['thoracic', 'expansion', '3', '4', 'hold'], ['expansion']),
                    _pt('بريث-كنترول تاني', '(3) Breathing control again', 'تحكم هادئ في النفس مرة تانية', ['breathing', 'control'], ['control']),
                    _pt('FET/هَفّ (2 دراي)', '(4) FET / huff (1–2 open-glottis huffs mid-to-low) + cough; 10–30 min, end at 2 dry huffs', 'هَفّ بلسان مزمار مفتوح (ننهي الدائرة بـ 2 هَفّ ناشفين)', ['fet', 'huff', 'open', 'glottis', 'dry', '10', '30'], ['huff']),
                ],
                '<p>Cyclic (10–30 min, 1–3×/day; end at <b>2 dry huffs</b>): (1) <b>Breathing control</b> (6–10 relaxed) → (2) <b>Thoracic expansion</b> (3–4 deep w/ 3-s hold) → (3) <b>Breathing control</b> → (4) <b>FET/huff</b> (1–2 open-glottis mid-to-low) + cough when central.</p>'),

            _cq('l5_q4', 'Q4. Pathophysiology & diagnosis of CF.', 'اشرح باثولوجي وتشخيص التليف الكيسي (CF).', 'High-Yield MCQ',
                'CFTR (F508del) ← كلوريد بايظ وموكس ناشف ← سودوموناس وبانكرياس ← والتشخيص سويت-كلوريد >60!',
                [
                    _pt('F508del / CFTR', 'Autosomal recessive CFTR mutation (F508del) → defective Cl− → thick dehydrated mucus', 'طفرة متنحية تبوظ نقل الكلوريد وتخلّي المخاط سميك وناشف', ['cftr', 'f508del', 'recessive', 'cl', 'thick', 'mucus'], ['f508del']),
                    _pt('سودوموناس + بانكرياس', 'Chronic infection (S. aureus, H. influenzae, Pseudomonas) + pancreatic insufficiency, salty sweat, CF DM, infertility', 'عدوى مزمنة وقصور بنكرياس وعرق مالح وسكر وعقم رجال', ['pseudomonas', 'aureus', 'pancreatic', 'salty', 'infertility'], ['pseudomonas']),
                    _pt('سويت Cl− > 60', 'Diagnosis: newborn screening, sweat Cl− > 60 mmol/L & genotyping', 'التشخيص: تحليل العرق كلوريد أكتر من 60 mmol/L والفحص الجيني', ['sweat', '60', 'mmol', 'newborn', 'genotyping'], ['60']),
                ],
                '<p>Autosomal recessive <b>CFTR mutation (F508del)</b> → defective Cl− → thick dehydrated mucus → chronic infection (<i>S. aureus, H. influenzae, Pseudomonas</i>) → bronchiectasis (+ pancreatic insufficiency, salty sweat, CF diabetes, male infertility). <b>Dx:</b> newborn screen, <b>sweat Cl− &gt; 60 mmol/L</b>, genotyping.</p>'),
        ],
    ),

    _case(
        'lung_7', 11, 'lung', 'Lung Case 7', 'rest8', 'باقي الملف #11',
        'تغطي Q27 (تعريف Restrictive + Intrinsic vs Extrinsic) وسبب هبوط SpO2 مع المجهود.',
        'Lung Case 7 — Progressive Dry Cough & Breathlessness (Intrinsic Restriction / IPF)',
        'Part I · 4 Qs · IPF / DLCO',
        'Mr. Y, 63 y, 8 mo progressive dyspnea (mMRC 3) & dry cough. RR 24/min, rapid shallow breathing, reduced expansion, fine bibasilar Velcro crackles, clubbing. SpO2 94% rest → 85% after 2-min walk. HRCT: basal honeycombing. PFTs: FEV1 58%, FVC 55%, FEV1/FVC 0.87, TLC 60%, RV 64%, DLCO 38%.',
        'أستاذ Y، 63 سنة، نهجان وكحة ناشفة، كراكلز Velcro، الأكسجين بيقع من 94% لـ 85% مع المشي، HRCT فيها honeycombing، TLC = 60% وDLCO = 38%.',
        [
            _cq('l7_q1', 'Q1. Define restrictive lung disease.', 'عرّف المرض الرئوي التقييدي.', 'Labib 53-Q #27',
                'ريستريكتيف: TLC <80% ← FEV1/FVC نورمال أو فوق ← إنترينسك أو إكسترينسك!',
                [
                    _pt('TLC < 80%', 'Reduced lung expansion & volumes (TLC < 80% predicted)', 'نقص تمدد وحجم الرئة (TLC أقل من 80%)', ['expansion', 'volumes', 'tlc', '80'], ['80']),
                    _pt('ريشيو نورمال / ↑', 'FEV1 & FVC drop proportionally → FEV1/FVC normal or increased', 'الاثنين بينزلوا بالتساوي فالنسبة طبيعية أو عالية', ['fev1', 'fvc', 'normal', 'increased', 'proportionally'], ['normal']),
                    _pt('إنترينسك / إكسترينسك', 'Intrinsic (parenchymal) or extrinsic (chest wall, pleura, neuromuscular)', 'إما داخلي بالنسيج أو خارجي (صدر/بلورا/عضلات)', ['intrinsic', 'extrinsic', 'parenchymal'], ['intrinsic']),
                ],
                '<p>Disorders w/ reduced lung expansion &amp; volumes (<b>TLC &lt; 80% predicted</b>). FEV1 &amp; FVC drop proportionally → <b>FEV1/FVC normal or ↑</b>. Intrinsic (parenchymal) or extrinsic (chest wall, pleura, neuromuscular).</p>'),

            _cq('l7_q2', 'Q2. Problem list (restrictive lung disease).', 'اكتب قائمة مشاكل المريض التقييدي.', 'Oral Review',
                'ديسنيا وكحة ناشفة ← رابد شالو ← ستِف لانج (كومبلاينس ↓) ← إكزيرشنال هايبوكسيميا!',
                [
                    _pt('ديسنيا + رابد شالو', 'Exertional dyspnea, dry cough, rapid shallow breathing & low volumes/expansion', 'نهجان مع المجهود وكحة ناشفة ونفس سريع سطحي', ['dyspnea', 'dry', 'cough', 'rapid', 'shallow'], ['shallow']),
                    _pt('ستِف لانج (كومبلاينس ↓)', 'Stiff lungs (↓ compliance) & high work of breathing', 'رئة متيبّسة ومجهود تنفس عالي', ['stiff', 'compliance', 'wob', 'work'], ['compliance']),
                    _pt('هايبوكسيميا + ديكونديشن', 'Exertional hypoxemia (cor pulmonale risk), deconditioning, fatigue & poor QoL', 'نقص أكسجين مع المجهود وخطر قلب رئوي وإجهاد', ['hypoxemia', 'cor', 'pulmonale', 'deconditioning', 'fatigue', 'qol'], ['hypoxemia']),
                ],
                '<p>Exertional dyspnea &amp; dry cough · rapid shallow breathing, low volumes/expansion · stiff lungs (↓ compliance), ↑ WOB · exertional hypoxemia (cor pulmonale risk) · deconditioning, fatigue, poor ADL/QoL.</p>'),

            _cq('l7_q3', 'Q3. Interpret PFTs (intrinsic vs. extrinsic).', 'فسّر نتائج الـ PFTs هنا (داخلي ولا خارجي؟).', 'Labib 53-Q #27',
                'TLC 60% وريشيو 0.87 (ريستريكتيف) ← DLCO 38% نازل = إنترينسك (IPF/UIP)!',
                [
                    _pt('ريستريكتيف (0.87)', 'Restrictive: TLC ↓ (60%), FVC/FEV1 ↓, ratio 0.87, RV ↓', 'نمط تقييدي بنسبة طبيعية/عالية 0.87', ['restrictive', '60', '0.87', 'tlc', 'rv'], ['0.87']),
                    _pt('DLCO 38% = إنترينسك', 'Low DLCO (38%) → intrinsic parenchymal disease (UIP/IPF on HRCT)', 'DLCO منخفض 38% يثبت إنه تليّف داخلي بالنسيج IPF', ['dlco', '38', 'intrinsic', 'ipf', 'uip', 'parenchymal'], ['38']),
                ],
                '<p><b>Restrictive:</b> TLC ↓ (60%), FVC/FEV1 ↓, ratio <b>0.87</b>, RV ↓. <b>Low DLCO (38%)</b> = <b>intrinsic parenchymal disease (UIP/IPF on HRCT)</b>.</p>'),

            _cq('l7_q4', 'Q4. Why does SpO2 drop on exertion?', 'ليه الأكسجين بيقع مع المجهود في الـ IPF؟', 'Physiology MCQ',
                'ممبرين تخين ← ترانزيت-تايم يقصُر مع CO عالي ← ديفيوجن-ليميتد هايبوكسيميا!',
                [
                    _pt('ممبرين تخين', 'Thickened fibrotic membrane & reduced capillary bed (low DLCO)', 'سماكة غشاء التليّف وقلة الشعيرات الدموية', ['thickened', 'fibrotic', 'membrane', 'capillary', 'dlco'], ['thickened']),
                    _pt('ترانزيت-تايم قصير', 'Higher cardiac output shortens RBC capillary transit time → diffusion-limited hypoxemia (+ V/Q mismatch)', 'زيادة ضخ الدم تقلل وقت مرور كرات الدم فيحصل نقص أكسجين بالانتشار', ['transit', 'time', 'rbc', 'diffusion', 'hypoxemia', 'mismatch'], ['transit']),
                ],
                '<p>Thickened fibrotic membrane + ↓ capillary bed (low DLCO). On exertion, higher CO shortens <b>RBC capillary transit time</b> and lowers mixed venous O2 → <b>diffusion-limited hypoxemia</b> (+ V/Q mismatch).</p>'),
        ],
    ),

    _case(
        'lung_10', 12, 'lung', 'Lung Case 10', 'rest8', 'باقي الملف #12',
        'تغطي Pump handle (ribs 1–6) vs Bucket handle (ribs 7–10) + Forced Expiration (Q22) + Empyema post-chest drain.',
        'Lung Case 10 — Pneumonia Complicated by Empyema',
        'Part I · 4 Qs · Ribs + Drain',
        'Mr. T, 40 y, RLL pneumonia 2 wks ago; now fever, right pleuritic pain, dyspnea. Reduced right expansion, stony dullness, reduced breath sounds right base. Pus on aspiration (low pH/glucose). Chest drain + IV antibiotics started; splints right side.',
        'أستاذ T، 40 سنة، بعد التهاب رئوي ظهر صديد في البلورة (Empyema) مع ألم وحرارة وStony dullness، وتركبله أنبوبة صدر ومضاد حيوي.',
        [
            _cq('l10_q1', 'Q1. Pump handle & bucket handle movements.', 'فرّق بين حركة Pump handle و Bucket handle.', 'High-Yield MCQ',
                'بامب (1–6) = قدام/AP ← باكِت (7–10) = برا/ترانسفيرس!',
                [
                    _pt('بامب (1–6) = AP', 'Pump handle (ribs 1–6): up/forward → ↑ AP diameter', 'مقبض المضخة (ضلوع 1–6): لفوق وقدام يزوّد القطر الأمامي-الخلفي AP', ['pump', '1', '6', 'ap', 'anterior', 'forward'], ['pump']),
                    _pt('باكِت (7–10) = ترانسفيرس', 'Bucket handle (ribs 7–10): up/out → ↑ transverse diameter', 'يد الجردل (ضلوع 7–10): لفوق وبرا يزوّد القطر العرضي', ['bucket', '7', '10', 'transverse', 'out'], ['bucket']),
                ],
                '<p><b>Pump handle (ribs 1–6):</b> up/forward → <b>↑ AP diameter</b>. <b>Bucket handle (ribs 7–10):</b> up/out → <b>↑ transverse diameter</b>. Both limited here by pain and fluid.</p>'),

            _cq('l10_q2', 'Q2. Muscles of forced expiration.', 'اذكر عضلات الزفير القسري.', 'Labib 53-Q #22',
                'أبدومينالز (RA/EO/IO/TrA) ← ثوراسيك (إنترنال/سابكوستال/TT) ← أكسيسوري (لات/QL/إيليوكوستاليس)!',
                [
                    _pt('أبدومينالز (أساسي)', 'Abdominals (main): rectus abdominis, ext./int. oblique, transversus abdominis', 'عضلات البطن الـ 4 الأساسية', ['abdominals', 'rectus', 'oblique', 'transversus'], ['abdominals']),
                    _pt('ثوراسيك (إنترنال/TT)', 'Thoracic: internal intercostals, subcostales, transversus thoracis, serratus post. inf.', 'بين الضلوع الداخلية وتحت الضلوع والمستعرضة الصدرية', ['internal', 'intercostals', 'subcostales', 'transversus', 'serratus'], ['internal']),
                    _pt('لات / QL / إيليو', 'Accessory: latissimus dorsi, quadratus lumborum, iliocostalis lumborum', 'عضلة الظهر العريضة والمربعة القطنية وناصبة الفقرات', ['latissimus', 'dorsi', 'quadratus', 'lumborum', 'iliocostalis'], ['latissimus']),
                ],
                '<p><b>Abdominals (main):</b> rectus abdominis, ext./int. oblique, transversus abdominis. <b>Thoracic:</b> internal intercostals (interosseous), subcostales, transversus thoracis, serratus post. inf. <b>Accessory:</b> lat. dorsi, QL, iliocostalis lumborum.</p>'),

            _cq('l10_q3', 'Q3. Empyema definition, features & management.', 'عرّف الـ Empyema واكتب أعراضه وعلاجه.', 'Oral Review',
                'بَص في البلورا ← لو pH وجلوكوز ← درين وأنتي-بيوتك و VATS ← وسيكويل ثيكينينج!',
                [
                    _pt('بَص في البلورا', 'Pus in the pleural space (post-pneumonia); fever, pleuritic pain, dullness, low pH/glucose pus', 'صديد في الغشاء البلوري مع حموضة وجلوكوز منخفضين', ['pus', 'pleural', 'space', 'ph', 'glucose', 'dullness'], ['pleural']),
                    _pt('درين + VATS + ثيكينينج', 'Tx: antibiotics, chest drain, VATS/decortication; sequel: pleural thickening (restrictive)', 'مضادات وأنبوبة صدر وممكن تقشير — والمضاعفة تسمّك بلوري تقييدي', ['antibiotics', 'drain', 'vats', 'decortication', 'thickening', 'restrictive'], ['thickening']),
                ],
                '<p><b>Pus in pleural space</b> (post-pneumonia). Features: fever, pleuritic pain, dullness, low pH/glucose pus. <b>Tx:</b> antibiotics, chest drain, VATS/decortication if needed. Sequel: <b>pleural thickening</b> (restrictive defect).</p>'),

            _cq('l10_q4', 'Q4. PT plan post-chest drain.', 'اكتب خطة العلاج الطبيعي بعد تركيب أنبوبة الصدر.', 'Practical / ICU',
                'ديب برِثينج و IS ← سبِلِنتد كَفّ ← يمين فوق ← ممنوع بركاشن فوق الدرين وخلّيه تحت الصدر!',
                [
                    _pt('توسيع + IS + سبِلِنت', 'Deep breathing w/ hold, R thoracic expansion, IS, splinted cough/ACBT, upright/affected-side-up & mobility', 'تنفس عميق وتوسيع يمين وكحة مسنودة وحركة مبكرة', ['deep', 'expansion', 'incentive', 'splinted', 'cough', 'upright', 'mobility'], ['splinted']),
                    _pt('بلاش فوق الدرين', 'Avoid percussion over drain; keep drain BELOW chest level; monitor SpO2/pain/output', 'ممنوع الخبط فوق الأنبوبة وخلّي البرطمان تحت مستوى الصدر', ['avoid', 'percussion', 'drain', 'below', 'chest', 'output'], ['below']),
                ],
                '<p>Restore expansion, prevent thickening/atelectasis, clear secretions. Deep breathing w/ hold, R thoracic expansion, IS, splinted cough/ACBT, upright/affected-side-up, shoulder/posture ex., early mobility. <b>Avoid percussion over drain; keep drain below chest level</b>; monitor SpO2, pain, output.</p>'),
        ],
    ),

    _case(
        'cardiac_2', 13, 'cardiac', 'Cardiac Case 2', 'rest8', 'باقي الملف #13',
        'Phase II (≤6 wks, RHR+20, ≈4 METs) + Stress Test Contraindications (BP >200/110) + ST↓ 1 mm.',
        'Cardiac Case 2 — Post-CABG (Phase II)',
        'Part II · 5 Qs · Phase II',
        'Mrs. B, 62 y, CABG 12 d ago, discharged 1 wk ago, now outpatient. No chest pain; resting HR 80 bpm, BP stable.',
        'السيدة B، 62 سنة، قلب مفتوح CABG من 12 يوم وخرجت من أسبوع (خارجي)، نبض الراحة 80 والضغط مستقر.',
        [
            _cq('c2_p1', 'Q1. Phase, clues & duration.', 'إيه المرحلة والأدلة والمدة؟', 'Cardiac Table p.9',
                'فيز 2 (ساب-أكيوت آوت-بيشنت) ← خرجت بعد جراحة ← أب تو 6 ويكس!',
                [
                    _pt('فيز 2 آوت-بيشنت', 'Phase II (subacute outpatient); clues: discharged, early post-op, monitored', 'المرحلة الثانية (تحت الحادة — عيادة خارجية)', ['phase', 'ii', '2', 'subacute', 'outpatient', 'discharged'], ['outpatient']),
                    _pt('أب تو 6 ويكس', 'Duration: Up to 6 weeks', 'المدة: حتى 6 أسابيع', ['6', 'weeks'], ['6']),
                ],
                '<p><b>Phase II (subacute outpatient).</b> Clues: discharged, early post-op, outpatient, monitored progression. <b>Duration: Up to 6 weeks.</b></p>'),

            _cq('c2_p2', 'Q2. FITT prescription & upper HR limit.', 'اكتب FITT وحد النبض الأقصى للمريضة.', 'Cardiac Table p.9',
                '3–5 د/ويك ← 80+20 = 100 (4 METs) ← 5–30 د ← سيت/ستاند/ROM/ووك بريست!',
                [
                    _pt('3–5 د/ويك', 'Frequency: 3–5 times/week', '3 إلى 5 مرات أسبوعياً', ['3', '5', 'week'], ['3']),
                    _pt('80+20 = 100 bpm', 'Intensity: Rest HR + 20 bpm (upper limit = 100 bpm); ≈ 4 METs', 'أقصى نبض 80 + 20 = 100 نبضة وحوالي 4 METs', ['100', '80', '20', '4', 'mets'], ['100']),
                    _pt('5–30 د + روم/ووك', 'Time: 5–30 min w/ rests; Type: sit/stand, ROM, walking w/ rests & RPE ed.', 'من 5 لـ 30 دقيقة براحات (قعاد/وقوف/ROM/مشي)', ['5', '30', 'rom', 'walking', 'rests'], ['30']),
                ],
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>3–5 times/week</td><td>Rest HR + 20 bpm; ≈ 4 METs</td><td>5–30 min w/ rests (progress to 30 min)</td><td>Sit/stand, ROM, walking w/ rests; pulse &amp; RPE ed.</td></tr></tbody></table></div><p><b>Upper HR limit = 80 + 20 = 100 bpm.</b></p>',
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>3–5 times/week</td><td>Rest HR + 20 bpm; ≈ 4 METs</td><td>5–30 min w/ rests (progress to 30 min)</td><td>Sit/stand, ROM, walking w/ rests; pulse &amp; RPE ed.</td></tr></tbody></table></div>'),

            _cq('c2_p3', 'Q3. Suitable exercise test & device.', 'إيه اختبار المجهود والجهاز المناسب هنا؟', 'Stress Testing',
                'ساب-ماكسيمال (≥5 د) ← نوتون تريدميل أو سايكل إرجوميتر (كلينر ECG)!',
                [
                    _pt('نوتون / سايكل', 'Low-level (submaximal) test (≥5 d post-event): Naughton treadmill or low-workload cycle ergometer', 'اختبار تحت الأقصى بعد 5 أيام: Naughton أو عجلة منخفضة الحمل', ['submaximal', 'naughton', 'treadmill', 'cycle', 'ergometer', '5'], ['naughton']),
                    _pt('مونيتور 12-ليد', 'Monitor 12-lead ECG, HR, BP, SpO2, RPE & symptoms', 'مراقبة رسم قلب 12 ليد والنبض والضغط والأكسجين وRPE', ['12', 'ecg', 'hr', 'bp', 'spo2', 'rpe'], ['ecg']),
                ],
                '<p><b>Low-level (submaximal) test</b> (safe ≥ 5 d post-event): <b>Naughton treadmill</b> (3 min/stage) or low-workload <b>cycle ergometer</b> (safer, cleaner ECG/BP). Monitor 12-lead ECG, HR, BP, SpO2, RPE, symptoms.</p>'),

            _cq('c2_p4', 'Q4. Asymptomatic 1 mm ST depression in V5–V6.', 'إزاي تتصرف مع ST↓ بمقدار 1 مم من غير أعراض؟', 'ECG Table p.8',
                'أقل من 2 مم = مايلد-مود ← مش ستوب لوحده ← كمل حمل واطي وراقب وبلّغ!',
                [
                    _pt('مايلد-مود (<2 مم)', 'Mild–moderate reversible ischemia (< 2 mm); NOT a stop criterion alone → keep low workload, monitor & report (≥2 mm = STOP)', 'نقص تروية خفيف-متوسط وليس مانعاً وحده — خفّض الحمل وراقب وبلّغ', ['mild', 'moderate', 'reversible', '2', 'monitor', 'report', 'not'], ['reversible']),
                ],
                '<p><b>Mild–moderate reversible ischemia (&lt; 2 mm)</b>; NOT a stop criterion alone — keep low workload, monitor closely, report to physician. (<b>≥ 2 mm</b> = high-risk → stop.)</p>'),

            _cq('c2_p5', 'Q5. Contraindications to exercise stress testing.', 'اذكر موانع إجراء اختبار المجهود (Stress Test).', 'Labib 53-Q #44',
                'أكيوت MI / أنجاينا ← بلوك / أريزميا / HF ← AS / PH / PE / دايسكشن ← BP >200/110 ← سكر وفيفر!',
                [
                    _pt('MI / أنجاينا / HF', 'Acute MI (2–3 d), unstable angina, uncontrolled arrhythmia/HF, high-grade AV block', 'جلطة حديثة وذبحة غير مستقرة وهبوط قلب وقفل AV', ['mi', 'unstable', 'angina', 'arrhythmia', 'hf', 'block'], ['angina']),
                    _pt('AS / PE / دايسكشن', 'Severe AS or pulm. HTN, acute PE/myocarditis/pericarditis/endocarditis/dissection', 'ضيق أورطي وجلطة رئوية والتهابات قلب وتسلّخ أورطي', ['aortic', 'stenosis', 'pe', 'myocarditis', 'pericarditis', 'dissection'], ['dissection']),
                    _pt('BP >200/110 + سكر', 'Resting BP > 200/110 mmHg, uncontrolled DM & acute illness/fever', 'ضغط راحة فوق 200/110 وسكر غير منتظم وحمى', ['200', '110', 'diabetes', 'dm', 'fever'], ['110']),
                ],
                '<p>Acute MI (2–3 d), unstable angina, uncontrolled arrhythmia/HF, high-grade AV block, severe AS / pulm HTN, acute PE/myocarditis/pericarditis/endocarditis/dissection, <b>resting BP &gt; 200/110</b>, uncontrolled DM, acute illness/fever.</p>'),
        ],
    ),

    _case(
        'cardiac_3', 14, 'cardiac', 'Cardiac Case 3', 'rest8', 'باقي الملف #14',
        'Phase III (6–12 wks, 60–70% MHR) + Bruce maximal test + 2.5 mm ST↓ STOP + Termination cutoffs.',
        'Cardiac Case 3 — 8 Weeks Post-PCI (Phase III)',
        'Part II · 5 Qs · Phase III',
        'Mr. C, 52 y, PCI 8 wks ago. Completed Phase II; vitals stable with rising activity; asymptomatic. Resting HR 70 bpm.',
        'أستاذ C، 52 سنة، قسطرة ودعامة PCI من 8 أسابيع، خلّص Phase II، علاماته الحيوية مستقرة ونبض الراحة 70.',
        [
            _cq('c3_p1', 'Q1. Phase, clues & duration.', 'إيه المرحلة والأدلة والمدة؟', 'Cardiac Table p.9',
                'فيز 3 (إنتنسيف آوت-بيشنت) ← 6–12 ويكس!',
                [
                    _pt('فيز 3 إنتنسيف', 'Phase III (intensive outpatient); supervised gym training w/ stable vitals', 'المرحلة الثالثة (المكثفة بإشراف)', ['phase', 'iii', '3', 'intensive', 'outpatient', 'supervised'], ['intensive']),
                    _pt('6–12 ويكس', 'Duration: 6–12 weeks', 'المدة: 6 إلى 12 أسبوعاً', ['6', '12', 'weeks'], ['12']),
                ],
                '<p><b>Phase III (intensive outpatient).</b> Clues: stable vitals as activity rises, supervised gym training. <b>Duration: 6–12 weeks.</b></p>'),

            _cq('c3_p2', 'Q2. FITT prescription & target HR.', 'اكتب FITT ونطاق النبض المستهدف.', 'Cardiac Table p.9',
                '3–4/ويك ← MHR=168 ← 60–70% = 101–118 ← 20–60 د ← تريدميل/بايك/سيركت!',
                [
                    _pt('3–4/ويك · 20–60 د', 'Frequency: 3–4 times/wk; Time: 20–60 min (+ warm-up/cool-down)', '3–4 مرات أسبوعياً، 20–60 دقيقة', ['3', '4', '20', '60', 'min'], ['20']),
                    _pt('60–70% = 101–118', 'Intensity: 60–70% max HR (MHR 168 → 101–118 bpm); RPE 12–13; 40–60% VO2max', 'الشدة: 101–118 نبضة/دقيقة وRPE 12–13', ['168', '101', '118', '60', '70', '12', '13'], ['101']),
                    _pt('تريدميل/سيركت', 'Type: treadmill, bike, circuit, light resistance + education', 'تريدميل وعجلة وتمرين دائري ومقاومة خفيفة', ['treadmill', 'bike', 'circuit', 'resistance'], ['circuit']),
                ],
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>3–4 times/week</td><td>60–70% max HR; RPE 12–13; 40–60% VO2max</td><td>20–60 min (+ warm-up/cool-down)</td><td>Treadmill, bike, circuit, light res. + ed.</td></tr></tbody></table></div><p>Max HR = 220 − 52 = <b>168 bpm</b> → 60–70% = <b>101–118 bpm</b>.</p>',
                '<div class="tbl-wrap"><table><thead><tr><th>Frequency</th><th>Intensity</th><th>Time</th><th>Type</th></tr></thead><tbody><tr><td>3–4 times/week</td><td>60–70% max HR; RPE 12–13; 40–60% VO2max</td><td>20–60 min (+ warm-up/cool-down)</td><td>Treadmill, bike, circuit, light res. + ed.</td></tr></tbody></table></div>'),

            _cq('c3_p3', 'Q3. Suitable exercise test protocol.', 'إيه البروتوكول المناسب لاختبار المجهود هنا؟', 'Stress Testing',
                'ماكسيمال سيمبتوم-ليميتد ← بروس تريدميل (3 د/ستيج) أو سايكل رامب!',
                [
                    _pt('بروس (ماكسيمال)', 'Maximal symptom-limited test: Bruce treadmill (3 min/stage) or cycle ramp', 'اختبار أقصى محكوم بالأعراض: Bruce أو Cycle ramp', ['maximal', 'bruce', 'treadmill', '3', 'ramp', 'cycle'], ['bruce']),
                ],
                '<p><b>Maximal symptom-limited test</b> (<b>Bruce treadmill</b> 3 min/stage or cycle ramp) to detect ischemia, measure METs, risk-stratify, and set intensity.</p>'),

            _cq('c3_p4', 'Q4. 2.5 mm ST depression at 8 METs (no pain).', 'تتصرف إزاي لو ST↓ = 2.5 مم بدون ألم؟', 'ECG Table p.8',
                'تيرمينيت فوراً! ≥2 مم = هاي-ريسك إسكيميا (حتى بدون ألم)!',
                [
                    _pt('ستوب (≥2 مم)', 'Terminate test (≥ 2 mm ST depression = high-risk ischemia; physician review)', 'وقف الاختبار فوراً — 2.5 مم نقص تروية خطير حتى لو مفيش ألم', ['terminate', 'stop', '2', 'high', 'risk', 'ischemia'], ['terminate']),
                ],
                '<p><b>TERMINATE TEST (≥ 2 mm ST depression).</b> Indicates <b>high-risk ischemia</b>; needs closer supervision and physician review.</p>'),

            _cq('c3_p5', 'Q5. Exercise test termination criteria.', 'اذكر معايير إيقاف اختبار المجهود (Stress Test).', 'Labib 53-Q #11',
                'تشِست-بين ← ST↓ ≥2 ← إكتوبي/بلوك ← SBP يقع >20 ← BP >250/120 ← SpO2 ≤80% ← بالور/ریکويست!',
                [
                    _pt('تشِست-بين + ST↓ ≥2', 'Ischemic chest pain & ST depression ≥ 2 mm', 'ألم صدر ونزول ST بمقدار 2 مم فأكثر', ['chest', 'pain', 'st', '2', 'ischemic'], ['2']),
                    _pt('إكتوبي / بلوك', 'Complex ectopy / 2nd–3rd degree AV block', 'ضربات شاذة معقدة أو قفل AV من الدرجة التانية/التالتة', ['ectopy', 'av', 'block', '2nd', '3rd'], ['block']),
                    _pt('BP >250/120 / drop>20', 'SBP drop > 20 mmHg or BP > 250/120 mmHg', 'هبوط الضغط >20 أو ارتفاعه فوق 250/120', ['250', '120', 'drop', '20', 'bp'], ['250']),
                    _pt('SpO2 ≤80% / بالور / فشل', 'SpO2 ≤ 80% w/ symptoms, pallor/dizziness/confusion, equipment failure or request', 'أكسجين 80% فأقل أو دوخة/شحوب أو عطل جهاز أو طلب المريض', ['80', 'spo2', 'pallor', 'dizziness', 'equipment', 'request'], ['80']),
                ],
                '<p>Ischemic chest pain · <b>ST depression ≥ 2 mm</b> · complex ectopy / 2°–3° AV block · <b>SBP drop &gt; 20 mmHg</b> · <b>BP &gt; 250/120 mmHg</b> · <b>SpO2 ≤ 80%</b> w/ symptoms · pallor/dizziness/confusion · equipment failure or patient request.</p>'),
        ],
    ),

    _case(
        'cardiac_5', 15, 'cardiac', 'Cardiac Case 5', 'rest8', 'باقي الملف #15',
        'ملخص Stress Test: Significance + ST↓ + Modified Bruce + Absolute vs Relative Termination + Lifestyle.',
        'Cardiac Case 5 — 55-Year-Old Hypertensive Smoker with Chest Discomfort',
        'Part II · 5 Pts · Stress Test',
        '55-year-old hypertensive smoker presenting with chest discomfort referred for diagnostic/prognostic exercise stress testing.',
        'رجل 55 سنة مدخن ومريض ضغط عنده عدم ارتياح في الصدر ومطلوبله اختبار مجهود.',
        [
            _cq('c5_p1', 'Q1. Significance of exercise stress testing.', 'إيه أهمية اختبار المجهود؟', 'Stress Testing',
                'داياجنوستيك ← بروجـنوستيك ← فانكشنال (بوزيتيف → كارديولوجي)!',
                [
                    _pt('داياج · بروجن · فانكشن', 'Diagnostic (ischemia/CAD), prognostic (METs/ST/HR/BP) & functional (safe intensity); positive → cardiology', 'تشخيصي وتنبؤي ووظيفي لتحديد الشدة الآمنة', ['diagnostic', 'prognostic', 'functional', 'cardiology', 'cad'], ['diagnostic']),
                ],
                '<p><b>Diagnostic</b> (ischemia/CAD), <b>prognostic</b> (risk via METs/ST/HR/BP), <b>functional</b> (safe intensity). Positive submaximal test → refer to cardiology.</p>'),

            _cq('c5_p2', 'Q2. Meaning of ST depression.', 'إيه معنى الـ ST depression؟', 'ECG Table p.8',
                'هوريزونتال/داون-سلوب ≥1 مم = ساب-إندوكارديال إسكيميا!',
                [
                    _pt('≥1 مم = ساب-إندوكارديال', 'Horizontal/downsloping ≥ 1 mm = subendocardial ischemia (supply–demand mismatch)', 'انخفاض أفقي أو مائل لتحت ≥1 مم = نقص تروية تحت الشغاف', ['horizontal', 'downsloping', '1', 'subendocardial', 'ischemia'], ['subendocardial']),
                ],
                '<p>Horizontal / downsloping <b>≥ 1 mm</b> = <b>subendocardial ischemia</b> (supply–demand mismatch).</p>'),

            _cq('c5_p3', 'Q3. Best testing device.', 'إيه أفضل جهاز لاختبار المجهود؟', 'Stress Testing',
                'تريدميل (موديفايد بروس — سنسيتيف) ← سايكل لو فيه جوينت أو أوبِستي!',
                [
                    _pt('تريدميل (مود بروس)', 'Treadmill (modified Bruce — higher peak VO2, more sensitive); cycle if joint/balance/obesity limits walking', 'المشاية (Modified Bruce) أدق، والعجلة لو في مشاكل مفاصل أو اتزان أو سمنة', ['treadmill', 'modified', 'bruce', 'sensitive', 'cycle', 'obesity', 'joint'], ['bruce']),
                ],
                '<p><b>Treadmill (modified Bruce</b> — higher peak VO2, more sensitive). <b>Cycle ergometer</b> if joint/balance/obesity limits walking.</p>'),

            _cq('c5_p4', 'Q4. Absolute vs. Relative termination criteria.', 'فرّق بين المعايير المطلقة والنسبية لإيقاف الاختبار.', 'Labib 53-Q #11',
                'أبسولوت: SBP<10+إسكيميا · أنجاينا · CNS · VT · ST↑>1 ← ريلاتيف: ST↓>2 · BP>250/115 · PVCs/BBB!',
                [
                    _pt('أبسولوت: دروب + إسكيميا', 'Absolute: SBP drop >10 w/ ischemia, mod–severe angina, CNS symptoms, pallor/cyanosis, sustained VT, ST↑ >1 mm, monitor fail, request', 'مطلق: هبوط ضغط مع إسكيميا، ذبحة شديدة، أعراض عصبية، VT، ارتفاع ST، عطل جهاز', ['absolute', '10', 'angina', 'cns', 'vt', 'elevation', '1', 'monitor', 'request'], ['vt']),
                    _pt('ريلاتيف: ST↓>2 · 250/115', 'Relative: ST↓ >2 mm, SBP drop w/o ischemia, fatigue/dyspnea, PVCs/SVT/block, BP >250/115, BBB mimicking VT', 'نسبي: نزول ST >2، هبوط ضغط بدون إسكيميا، إجهاد، ضغط >250/115، BBB', ['relative', '2', '250', '115', 'pvcs', 'svt', 'bbb'], ['250']),
                ],
                '<p><b>Absolute:</b> SBP drop &gt;10 w/ ischemia, mod–severe angina, CNS, pallor/cyanosis, sustained VT, ST ↑ &gt;1 mm, monitor failure, patient request. <b>Relative:</b> ST ↓ &gt;2 mm, SBP drop w/o ischemia, fatigue/dyspnea, PVCs/SVT/block, BP &gt;250/115, BBB mimicking VT.</p>'),

            _cq('c5_p5', 'Q5. Lifestyle modification targets.', 'اذكر أهداف تعديل نمط الحياة.', 'Prevention',
                'ستوب سموك ← 150 د/ويك ← BMI <25 ← داش/ميديتيرانيان ← كنترول ضغط/ليبيدز/سكر/ستريس!',
                [
                    _pt('سموك + 150 د + BMI<25', 'Stop smoking, 150 min/wk exercise, BMI < 25, DASH/Mediterranean diet, control BP/lipids/glucose & stress', 'وقف التدخين و150 دقيقة رياضة وBMI أقل من 25 ودايت DASH وضبط الضغط والسكر', ['smoking', '150', 'bmi', '25', 'dash', 'mediterranean', 'lipids', 'glucose', 'stress'], ['150']),
                ],
                '<p>Stop smoking, <b>150 min/wk exercise</b>, <b>BMI &lt; 25</b>, DASH/Mediterranean diet, control BP/lipids/glucose, manage stress.</p>'),
        ],
    ),

    _case(
        'cardiac_6', 16, 'cardiac', 'Cardiac Case 6', 'rest8', 'باقي الملف #16',
        'اختبار المجهود لمريض COPD (Cycle ramp 5–10 W/min, Borg 3–5, stop SpO2 <85–88%, 5-group monitoring).',
        'Cardiac Case 6 — 65-Year-Old Man with Severe Chronic Airflow Limitation',
        'Part II · 2 Pts · CPET in COPD',
        '65-year-old man with severe chronic airflow limitation referred for symptom-limited exercise testing and pulmonary rehab prescription.',
        'رجل 65 سنة عنده ضيق مزمن شديد بمجرى الهوا ومطلوبله اختبار مجهود وتأهيل رئوي.',
        [
            _cq('c6_p1', 'Q1. Suitable exercise test, prep, intensity & stop rules.', 'إيه الاختبار والتجهيز والشدة وقواعد الإيقاف؟', 'Pulmonary Rehab',
                'سايكل رامب (5–10 W) أو نوتون ← برِب (BD + O2) ← بورج 3–5 ← وستوب لو SpO2 <85–88%!',
                [
                    _pt('سايكل رامب 5–10 W', 'Symptom-limited ECG-monitored: cycle ramp (5–10 W/min), slow modified Naughton, or 6MWT/shuttle', 'اختبار محكوم بالأعراض: عجلة رامب 5–10 وات/د أو نوتون بطيء أو 6MWT', ['cycle', 'ramp', '5', '10', 'naughton', '6mwt', 'shuttle'], ['ramp']),
                    _pt('برِب + بورج 3–5 + ستوب 85–88%', 'Prep: spirometry, ECG, SpO2, BD, O2 ready · Intensity: Borg 3–5 · Stop: SpO2 <85–88%, severe dyspnea/pain/arrhythmia/BP drop', 'التجهيز بموسّع شعب وأكسجين، الشدة بورج 3–5، والإيقاف لو SpO2 أقل من 85–88%', ['spirometry', 'bd', 'borg', '3', '5', '85', '88'], ['borg']),
                ],
                '<p><b>Test:</b> Symptom-limited, ECG-monitored, low start/small increments: <b>cycle ramp (5–10 W/min)</b> or slow <b>modified Naughton</b> (or 6MWT/shuttle). <b>Prep:</b> spirometry, ECG, SpO2, BD, O2 ready. <b>Intensity:</b> <b>Borg dyspnea 3–5</b> &amp; % peak work rate. <b>Stop:</b> SpO2 &lt;85–88%, severe dyspnea, chest pain, arrhythmia, BP drop, dizziness.</p>'),

            _cq('c6_p2', 'Q2. Five parameter groups to record.', 'اذكر الـ 5 مجموعات قياسات المطلوب تسجيلها.', 'CPET / Rehab',
                'CV ← ريسبـيراتوري ← سيمبتومز ← بيرفورمانس ← وريكافري (5–6 د)!',
                [
                    _pt('CV + ريسب + سيمبتومز', 'CV (HR, ECG, BP) · Respiratory (SpO2, RR, VE, FEV1/MVV, VO2) · Symptoms (Borg, RPE, pain)', 'القلب والتنفس والأعراض (Borg/RPE/ألم)', ['hr', 'ecg', 'bp', 'spo2', 'rr', 'vo2', 'borg', 'rpe'], ['vo2']),
                    _pt('بيرفورم + ريكافري 5–6 د', 'Performance (duration, METs/6MWT, stop reason) · Recovery (HR, BP, SpO2 for 5–6 min)', 'الأداء (المدة/METs/سبب الإيقاف) والتعافي لمدة 5–6 دقايق', ['performance', 'duration', 'mets', '6mwt', 'recovery', '5', '6'], ['recovery']),
                ],
                '<p><b>CV:</b> HR, ECG, BP · <b>Respiratory:</b> SpO2, RR, VE, FEV1/MVV, VO2 · <b>Symptoms:</b> Borg, RPE, pain · <b>Performance:</b> duration, METs/6MWT, stop reason · <b>Recovery:</b> HR, BP, SpO2 for <b>5–6 min</b>.</p>'),
        ],
    ),
]


def build_predicted_cases_from_official():
    """Builds the 2 predicted exam cases (5 Qs each = 20 marks) straight from Lung Case 1 & Lung Case 6."""
    l1 = OFFICIAL_CASES_16[0]
    l6 = OFFICIAL_CASES_16[1]

    c1_qs = []
    for idx, q in enumerate(l1['questions'], 1):
        nq = dict(q)
        nq['id'] = f'c1_q{idx}'
        nq['marks'] = 2
        c1_qs.append(nq)

    c2_qs = []
    for idx in range(3):
        nq = dict(l6['questions'][idx])
        nq['id'] = f'c2_q{idx + 1}'
        nq['marks'] = 2
        c2_qs.append(nq)

    # Split Lung Case 6 Q4 into Q4 (Features — Q50) and Q5 (Medical Management — Q51)
    c2_qs.append(dict(
        _cq('c2_q4', 'Q4. Clinical and radiological features of lung abscess.', 'اكتب الأعراض الإكلينيكية وشكل الأشعة لخراج الرئة.', 'Official Case 6 Q4a · Labib #50',
            'فيفر وفاول سبيوتم ← هيموبتيسيس ← بلوريتك بين ← وكافيتي بـ إير-فلويد!',
            [
                _pt('فيفر وفاول سبيوتم', 'Fever and foul sputum', 'حرارة عالية وبلغم ريحته كريهة', ['fever', 'foul', 'sputum'], ['foul']),
                _pt('هيموبتيسيس وبلوريتك', 'Hemoptysis and pleuritic pain', 'كحة بدم وألم حاد بالجنب', ['hemoptysis', 'pleuritic', 'pain'], ['pleuritic']),
                _pt('كافيتي إير-فلويد', 'CXR cavity with air-fluid level (posterior upper / superior lower)', 'تجويف بالأشعة به مستوى هواء وسائل', ['cavity', 'air', 'fluid', 'level', 'cxr'], ['cavity']),
            ],
            '<p><b>Fever, foul sputum, hemoptysis, pleuritic pain</b>; <b>CXR:</b> cavity with <b>air-fluid level</b> (posterior upper / superior lower segments).</p>'),
        marks=2,
    ))
    c2_qs.append(dict(
        _cq('c2_q5', 'Q5. Medical management of lung abscess.', 'اكتب العلاج الطبي لخراج الرئة.', 'Official Case 6 Q4b · Labib #51',
            'أنتي-بيوتك (لاهوائية) ← درينِج ← وسيرجري لو معقّد!',
            [
                _pt('أنتي-بيوتك (لاهوائية)', 'Prolonged anaerobic antibiotics', 'مضادات حيوية ممتدة ضد البكتيريا اللاهوائية', ['prolonged', 'anaerobic', 'antibiotics'], ['antibiotics']),
                _pt('درينِج (تصريف)', 'Drainage (postural / bronchoscopic)', 'تصريف بالوضعيات أو المنظار', ['drainage', 'postural', 'bronchoscopic'], ['drainage']),
                _pt('سيرجري (لو معقّد)', 'Surgery if complicated', 'جراحة فقط لو الحالة معقدة', ['surgery', 'complicated'], ['surgery']),
            ],
            '<p><b>Prolonged anaerobic antibiotics</b>, <b>drainage</b> (postural / bronchoscopic), and <b>surgery if complicated</b>.</p>'),
        marks=2,
    ))

    return [
        {
            'id': 'case1',
            'title': 'Lung Case 1 — Emphysema-Predominant COPD (تطابق 5/5 مع ملف 31 ديسمبر)',
            'badge': '10 Marks · 5 Questions · أولوية قصوى #1',
            'vignette': l1['vignette'],
            'vignette_ar': l1['vignette_ar'],
            'questions': c1_qs,
        },
        {
            'id': 'case2',
            'title': 'Lung Case 6 — Lung Abscess, RUL Posterior Segment (تطابق 4/4 مع Section 10)',
            'badge': '10 Marks · 5 Questions · أولوية قصوى #2',
            'vignette': l6['vignette'],
            'vignette_ar': l6['vignette_ar'],
            'questions': c2_qs,
        },
    ]
