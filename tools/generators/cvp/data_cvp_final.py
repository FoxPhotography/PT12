# -*- coding: utf-8 -*-
"""
Single source of truth for CVP Physical Therapy (Dr. Mahmoud Labib) Final Exam Guide.
Sources verified directly from:
  - PT11 Final Exam (Jan 17, 2026): 30 MCQs + 5 Written Short Notes (50 Marks)
  - PT10 Final Exam (Jan 5, 2025): 75 MCQs + 2 Written Short Notes (2 hours)
  - PT11 Official Written Question Bank (CVP Written Questions.pdf, 31 solved Qs)
  - PT9 / PT10 Official Dr. Mahmoud Labib 61-Point تحديدات (CVP PT Final PT9.pdf)
  - PT12 Official Book (CVP PT Book.pdf, 95p — incl. Cardiac Rehab, ECG, Exercise Testing, Arterial Disease, Venous Disorders)
  - PT12 Midterm (20 MCQs) & Cases.pdf (4-disease comparison table)
"""


def q(uid, text, options, correct, sources, topic, pt11=False, pt10=False, pt12=False,
      hook='', correction='', weight=0, prob_label='مرشّح بقوة', badge_kind='amber'):
    return {
        'uid': uid,
        'kind': 'mcq',
        'text': text.strip(),
        'options': list(options),
        'correctIndex': int(correct),
        'sources': list(sources),
        'topic': topic,
        'pt11': pt11,
        'pt10': pt10,
        'pt12': pt12,
        'hook': hook.strip(),
        'correction': correction.strip(),
        'weight': weight,
        'prob_label': prob_label,
        'badge_kind': badge_kind,
    }


def _w(wid, rank, tier, title, past_tag, tags, mnemonic, html, tip, in_pt12_book=False, in_past_written=False):
    return {
        'id': wid,
        'rank': rank,
        'tier': tier,  # 'tier1' | 'tier2' | 'tier3'
        'title': title,
        'past_tag': past_tag,
        'tags': list(tags),
        'mnemonic': mnemonic,
        'html': html.strip(),
        'tip': tip.strip(),
        'in_pt12_book': in_pt12_book,
        'in_past_written': in_past_written,
    }


# =============================================================================
# 1. VERIFIED MCQ BANK (PT11 ALL 30 + PT10 UNIQUE VERIFIED + PT12 BOOK/MIDTERM)
# =============================================================================
MCQ_ITEMS = [
    # ---- GROUP A: ALL 30 VERBATIM PT11 FINAL MCQs (Jan 17, 2026) ----
    q('pt11_q1', 'Expectoration of blood from below vocal cord called ..................',
      ['Haemoptysis', 'Heamatemsis', 'Epistaxis', 'None of the above'],
      0, ['PT11 #1', 'PT10 #1'], 'chest', pt11=True, pt10=True,
      hook='Haemoptysis = دم من تحت الـ vocal cords (رئة) · Haematemesis = قيء دم (معدة) · Epistaxis = رعاف (أنف).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q2', 'The 1st step of cough is ..................',
      ['Deep breathing', 'Epiglottis opening', 'Forced expiration', 'huffing'],
      0, ['PT11 #2', 'PT10 #3'], 'chest', pt11=True, pt10=True,
      hook='الخطوات: 1) Deep inspiration (شهيق عميق) ← 2) Glottis closure (انضغاط) ← 3) Forced expiration / Glottis opening (طرد).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q3', '......... Exercise test protocol with Athletes',
      ['Ramp', 'Constant', 'Incremental', 'Cardioplegic solution'],
      0, ['PT11 #3', 'PT10 #8'], 'rehab', pt11=True, pt10=True,
      hook='Athletes = Ramp (زيادة تدريجية ناعمة كل 3 ثواني). لاحظ إن Cardioplegic solution اختيار حشو متكرر من د. لبيب!',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q4', '......... Exercise test protocol used with cardiac patients',
      ['Ramp', 'Constant', 'Incremental', 'Cardioplegic solution'],
      2, ['PT11 #4', 'PT10 #9'], 'rehab', pt11=True, pt10=True,
      hook='Cardiac patients = Incremental (زيادة الحمل كل 3 دقايق على التريدميل أو كل دقيقتين على العجلة).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q5', '......... Incision used in open heart surgery',
      ['Median sternotomy', 'Anterolat thoractomy', 'Posterolat thoractomy', 'Cardioplegic solution'],
      0, ['PT11 #5', 'PT10 #10'], 'surgery', pt11=True, pt10=True,
      hook='الفتح الرئيسي للقلب المفتوح (CABG وتغيير الصمامات) = Median sternotomy.',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q6', '......... incision used in lung surgery',
      ['Median sternotomy', 'Anterolat thoractomy', 'Posterolat thoractomy', 'Cardioplegic solution'],
      2, ['PT11 #6', 'PT10 #11'], 'surgery', pt11=True, pt10=True,
      hook='جراحة الرئة والمريء = Posterolateral thoracotomy.',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q7', 'Angina pain is described as:',
      ['Minutes pain, compressive sensation', 'Second pain, compressive sensation', 'Minutes pain, highly localized pain', 'Second pain, not referred pain'],
      0, ['PT11 #7', 'PT10 #12'], 'cardio', pt11=True, pt10=True,
      hook='الذبحة الصدرية: دقائق (10–15 دقيقة، مش ثواني)، ضغط/ثقل عاصر، وبيرجع يختفي بالراحة أو النيتريت، وبيسمّع (referred).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q8', 'Awareness of the heart beats is ..................',
      ['Palpation', 'Palpitation', 'Dyspnea', 'haemoptysis'],
      1, ['PT11 #8', 'PT10 #15'], 'cardio', pt11=True, pt10=True,
      hook='فخ إملائي كلاسيكي: Palpitation (خفقان) مش Palpation (جس باليد)!',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q9', 'CABG, used ......... incision',
      ['Median sternotomy', 'Anterolat thoractomy', 'Posterolat thoractomy', 'Cardioplegic solution'],
      0, ['PT11 #9', 'PT10 #17'], 'surgery', pt11=True, pt10=True,
      hook='CABG = Coronary Artery Bypass Graft، وبيستخدم Median sternotomy.',
      weight=38, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q10', 'Cardioplegic solution in open heart surgery lead to ..................',
      ['Diaphragmatic paralysis (phrenic nerve)', 'Abdominal paralysis', 'Intercostal paralysis', 'None of them'],
      0, ['PT11 #10', 'PT10 #21'], 'surgery', pt11=True, pt10=True,
      hook='المحلول البارد (Cardioplegic) بيجمد عضلة القلب فممكن يعمل إصابة باردة للـ Phrenic nerve ← شلل الحجاب الحاجز!',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q11', 'Orthopnea ..................',
      ['dyspnea during flat', 'dyspnea during sitting', 'dyspnea during ex', 'dyspnea during standing'],
      0, ['PT11 #11', 'PT10 #34'], 'cardio', pt11=True, pt10=True,
      hook='Orthopnea = ضيق تنفس لما المريض ينام مسطح (flat/supine) وبيرتاح لما يقعد أو يقف.',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q12', 'Post pulmonary pump dysfunction occur in ..................',
      ['Open heart surgery', 'Closed heart surgery', 'Lung surgery', 'Cardioplegic solution'],
      0, ['PT11 #12'], 'surgery', pt11=True, pt10=False,
      hook='جهاز القلب والرئة (Cardiopulmonary bypass pump) بيستخدم في جراحة القلب المفتوح فقط.',
      weight=38, prob_label='PT11 جديد', badge_kind='hot'),

    q('pt11_q13', 'Pulmonary edema (pulmonary congestion) occurs in:',
      ['Rt side heart failure', 'Lt side heart failure', 'Pleural effusion', 'Pneumothorax'],
      1, ['PT11 #13', 'PT10 #39'], 'cardio', pt11=True, pt10=True,
      hook='الشمال (Left HF) بيعمل احتقان رئوي (Pulmonary congestion/edema) · اليمين (Right HF) بيعمل احتقان جهازي (Systemic venous congestion & LL edema).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q14', 'P-wave represent ..................',
      ['Atrial contraction', 'Ventricular contraction', 'Atrial relaxation', 'Ventricular relaxation'],
      0, ['PT11 #14', 'PT10 #41'], 'ecg', pt11=True, pt10=True,
      hook='P = Atrial depolarization/contraction · QRS = Ventricular depolarization/contraction · T = Ventricular repolarization/relaxation.',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q15', 'Q-T interval in ECG means ..................',
      ['Ventricular contraction', 'Ventricular contraction and relaxation', 'Atrial contraction', 'Atrial contraction and relaxation'],
      1, ['PT11 #15', 'PT10 #42'], 'ecg', pt11=True, pt10=True,
      hook='QT interval = إجمالي انقباض وارتخاء البطين (ventricular depolarization + repolarization).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q16', 'QRS represent ..................',
      ['Atrial contraction', 'Ventricular contraction', 'Atrial relaxation', 'Ventricular relaxation'],
      1, ['PT11 #16', 'PT10 #43'], 'ecg', pt11=True, pt10=True,
      hook='المدة الطبيعية لـ QRS في كتاب د. لبيب ص61 = 0.06–0.10 ثانية (أو 0.04–0.12 في الملاحظات).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q17', 'S-t depression indicate ..................',
      ['Myocardial infarction', 'Myocardial ischemia', 'Tachy cardia', 'Brady cardia'],
      1, ['PT11 #17', 'PT10 #47'], 'ecg', pt11=True, pt10=True,
      hook='ST depression (≥1 mm أفقي/هابط) = Myocardial Ischemia (ذبحة/Angina).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q18', 'S-t segment elevation indicate ..................',
      ['Myocardial infarction', 'Myocardial ischemia', 'Tachy cardia', 'Brady cardia'],
      0, ['PT11 #18', 'PT10 #48'], 'ecg', pt11=True, pt10=True,
      hook='ST elevation (≥1 mm) = Myocardial Infarction (جلطة حادة / إصابة).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q19', 'Symptoms of pulmonary congestion ..................',
      ['Ortheopnea', 'paraxmal nocturnal dyspnea', 'haemoptysis', 'all of them'],
      3, ['PT11 #19', 'PT10 #50'], 'cardio', pt11=True, pt10=True,
      hook='التلاتة سوا (Orthopnea + PND + Haemoptysis/frothy sputum) من أعراض احتقان الرئة (Left HF).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q20', 'Normal S.A firing rate ..................',
      ['60 – 100 beat / min', '70 – 150 beat / min', '20 – 25 beat / min', '30 beat / min'],
      0, ['PT11 #20', 'PT10 #52'], 'ecg', pt11=True, pt10=True,
      hook='SA node = 60–100 · AV node = 40–60 · Ventricular (Purkinje) = 20–45 نبضة/دقيقة.',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q21', 'Which factor typically decrease the symptoms of angina pain ..................',
      ['Exercise', 'Heavy meal', 'Stress', 'Sublingual nitrates'],
      3, ['PT11 #21', 'PT10 #56'], 'cardio', pt11=True, pt10=True,
      hook='Exercise · Heavy meal · Stress بيزوّدوا الذبحة · Rest & Sublingual nitrates بيقللوها (إلا لو استمرت >15 دقيقة تبقى MI).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q22', 'Dyspnea, cough, haemoptysis are symptoms of ..................',
      ['Systemic venous congestion', 'Pulmonary congestion', 'Low cardiac out put', 'Palpitation'],
      1, ['PT11 #22', 'PT10 #57'], 'cardio', pt11=True, pt10=True,
      hook='كحة + نهجان + بلغم بدم = احتقان رئوي (Pulmonary congestion).',
      weight=38, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q23', 'Pace makers of the heart is ..................',
      ['S.A node with 40 – 60 beat/min', 'A.V node with 60 – 100 beat/min', 'ventricular cell with 20– 45 beat/min', 'Atrial muscle with 100 beat/min'],
      2, ['PT11 #23', 'PT10 #62'], 'ecg', pt11=True, pt10=True,
      hook='فخ د. لبيب المعتمد سنتين ورا بعض: عكس أرقام SA وAV في A وB عشان يوقعك — الصح الوحيد هو C (Ventricular cell 20–45).',
      correction='فخ متكرر في PT10 وPT11: الاختيار A كاتب SA=40–60 (غلط، ده بتاع AV!) وB كاتب AV=60–100 (غلط، ده بتاع SA!). الإجابة الوحيدة الصح C.',
      weight=42, prob_label='فخ PT10 · PT11', badge_kind='hot'),

    q('pt11_q24', 'Abnormal chest shape in C.O.P.D is ..................',
      ['Burrell', 'Pigon', 'Flat', 'Funnel'],
      0, ['PT11 #24', 'PT10 #69'], 'chest', pt11=True, pt10=True,
      hook='Barrel chest (برميلي — مكتوب حرفياً Burrell في ورقة الامتحان!) = COPD وEmphysema (زيادة AP diameter).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q25', 'Amount of air remained in lung after maximum expiration is ..................',
      ['Tidal volume', 'Residual volume', 'Inspiratory reserve volume', 'Forced expiratory volume'],
      1, ['PT11 #25', 'PT10 #70', 'PT12 Mid #11'], 'chest', pt11=True, pt10=True, pt12=True,
      hook='Residual Volume (RV) = الهوا المتبقي بعد أقصى زفير — وما ينفعش يتقاس بالـ spirometry البسيطة.',
      weight=42, prob_label='PT10 · PT11 · PT12', badge_kind='hot'),

    q('pt11_q26', 'Diaphragm can ↑ .................. in chest',
      ['Vertical diameter', 'Transverse diameter', 'A-P diameter', 'None of the above'],
      0, ['PT11 #26', 'PT10 #71'], 'chest', pt11=True, pt10=True,
      hook='Diaphragm ↑ Vertical (75–80% من الشهيق) · External intercostals ↑ AP & Transverse (bucket-handle).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q27', 'Total lung capacity equal ..................',
      ['tv + IRv +ERV', 'tv + ERV', 'tv + IRV + ERV + R.V', 'None of the above'],
      2, ['PT11 #27', 'PT10 #72'], 'chest', pt11=True, pt10=True,
      hook='TLC = VC + RV = TV + IRV + ERV + RV (خلي بالك VC = TV + IRV + ERV من غير RV).',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q28', 'Right lung contain ..................',
      ['2 lobes', '3 lobes', '4 lobes', '1 lobes'],
      1, ['PT11 #28', 'PT10 #73', 'PT12 Mid #1'], 'chest', pt11=True, pt10=True, pt12=True,
      hook='Right lung = 3 lobes · Left lung = 2 lobes + cardiac notch & lingula.',
      weight=42, prob_label='PT10 · PT11 · PT12', badge_kind='hot'),

    q('pt11_q29', 'Yellow expectoration indicate ..................',
      ['normal', 'infection', 'heart failure', 'respiratory failure'],
      1, ['PT11 #29', 'PT10 #74'], 'chest', pt11=True, pt10=True,
      hook='بلغم أصفر/أخضر = Infection · أبيض/رغوي وردي = Heart failure (pulmonary edema) · Rusty (صدئ) = Pneumonia.',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    q('pt11_q30', 'Rusty sputum indicate ..................',
      ['pneumonia', 'heart failure (lt – side)', 'respiratory failure', 'heavy smoking'],
      0, ['PT11 #30', 'PT10 #75'], 'chest', pt11=True, pt10=True,
      hook='Rusty sputum (لون الصدأ) = علامة كلاسيكية لـ Pneumococcal Pneumonia!',
      weight=40, prob_label='PT10 · PT11', badge_kind='hot'),

    # ---- GROUP B: VERIFIED UNIQUE PT10 FINAL MCQs (WITH ERRATA FIXED!) ----
    q('pt10_q2', 'Acute effect of exercise:',
      ['increase blood pressure', 'decrease blood pleasure', 'No change in blood pressure', 'decrease diastolic blood pressure'],
      0, ['PT10 #2'], 'rehab', pt10=True,
      hook='التمرين الحاد بيزوّد الـ Systolic BP والـ HR والـ COP (المفروض ضغط الدم الانبساطي يثبت أو يتغير بسيط).',
      weight=30, prob_label='PT10', badge_kind='amber'),

    q('pt10_q4', 'Involuntary cough suppression occur in ..................',
      ['Pain', 'Fear', 'Anxiety', 'Quadriplegia'],
      3, ['PT10 #4'], 'icu', pt10=True,
      hook='Voluntary = Pain, Fear, Anxiety (بإرادة المريض) · Involuntary = Quadriplegia / coma / neurological weakness.',
      weight=34, prob_label='PT10 · PT9', badge_kind='hot'),

    q('pt10_q5', '.................. used with mechanical ventilation.',
      ['Endotracheal tube', 'Oropharyngeal tube', 'Nasopharyngeal tube', 'None of the above'],
      0, ['PT10 #5'], 'icu', pt10=True,
      hook='التنفس الصناعي (Mechanical Ventilation) بيحتاج Endotracheal tube (ETT) أو Tracheostomy.',
      weight=32, prob_label='PT10', badge_kind='amber'),

    q('pt10_q6', '......... occur during suction.',
      ['Brady cardia + hypotension', 'Brady cardia + hypertension', 'Tachy cardia + hypotension', 'Tachy cardia + hypertension'],
      0, ['PT10 #6'], 'icu', pt10=True,
      hook='تنبيه الـ Vagus nerve أثناء الـ Suction بيعمل Bradycardia + Hypotension (عشان كده الـ suction آخره 10–15 ثانية).',
      weight=36, prob_label='PT10 · مهم', badge_kind='hot'),

    q('pt10_q7', 'Oropharyngeal tube used in ..................',
      ['Unconscious patient', 'Conscious patient', 'On mechanical ventilation', 'During suction'],
      0, ['PT10 #7'], 'icu', pt10=True,
      hook='الـ Oropharyngeal airway بيُستخدم في المريض الفاقد للوعي بس عشان ميحصلش gag reflex/vomiting.',
      weight=30, prob_label='PT10', badge_kind='amber'),

    q('pt10_q13', 'Aortic valve located at ..................',
      ['lt side heart', 'Rt ventricle', 'Rt side heart', 'lt atrium'],
      0, ['PT10 #13', 'PT9'], 'cardio', pt10=True,
      hook='الشمال (Left) = Mitral + Aortic · اليمين (Right) = Tricuspid + Pulmonary.',
      weight=32, prob_label='PT10 · PT9', badge_kind='amber'),

    q('pt10_q14', 'Applied for about 10 minutes in form of light calisthenics and muscular stretch before ex. In cardiac patient:',
      ['Cooling down', 'warming up', 'Isometric ex.', 'sub maximum exercise'],
      1, ['PT10 #14'], 'rehab', pt10=True,
      hook='Warm-up (5–10 دقايق قبل التمرين لتفادي تغير مفاجئ في احتياج عضلة القلب للأكسجين).',
      weight=30, prob_label='PT10', badge_kind='amber'),

    q('pt10_q16', 'Benefits of exercise for cardiac patients:',
      ['Increase blood pressure', '↓ tissue oxygenation', '↓ low density lipoprotein and cholesterol', 'none of them'],
      2, ['PT10 #16'], 'rehab', pt10=True,
      hook='التمرين المنتظم بيقلل الـ LDL والكوليسترول الضار وبيحسّن الـ HDL والقدرة الوظيفية.',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على D (none of them) بالغلط — الإجابة الصحيحة C (↓ LDL and cholesterol).',
      weight=34, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q18', 'Cardiac edema can be decreased by ..................',
      ['elevation', 'ice', 'compression', 'none of them'],
      0, ['PT10 #18'], 'cardio', pt10=True,
      hook='مذكور بالنص في بنك الريتن #7 (Cardiac Edema Features): "decreases with leg elevation".',
      correction='تصحيح من ورقة طالب PT10: الطالب حاطط دايرة حمرا على D (none of them) بالغلط — الصح A (elevation) لأن الـ cardiac edema dependent وبتقل مع رفع الرجلين.',
      weight=36, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q20', 'Cardiac edema occurs in ..................',
      ['Rt side heart failure', 'Lt side heart failure', 'Pleural effusion', 'Pneumothorax'],
      0, ['PT10 #20'], 'cardio', pt10=True,
      hook='Right HF ← Systemic venous congestion ← Cardiac LL edema.',
      weight=34, prob_label='PT10', badge_kind='amber'),

    q('pt10_q22', 'Cardiopulmonary exercise test done by ..................',
      ['Normal people', 'Cardiac patients', 'Athletes', 'All of them'],
      3, ['PT10 #22', 'PT9'], 'rehab', pt10=True,
      hook='الـ CPET بيتعمل للأصحاء والمرضى والرياضيين على حد سواء.',
      weight=30, prob_label='PT10 · PT9', badge_kind='amber'),

    q('pt10_q23', 'Cardiopulmonary exercise test done to ..................',
      ['Unexplained dyspnea', 'Intensity for cardiac patients', 'Determine fitness level', 'All of them'],
      3, ['PT10 #23', 'PT9'], 'rehab', pt10=True,
      hook='الـ CPET المعيار الذهبي لتحديد VO2peak وتشخيص سبب النهجان ووصف شدة التمرين.',
      weight=30, prob_label='PT10 · PT9', badge_kind='amber'),

    q('pt10_q24', 'Contraindication for entry into inpatient and outpatient exercise program, .........',
      ['un stable angina', 'coronary by pass', 'old myocardial infarction', 'Valve surgery'],
      0, ['PT10 #24'], 'rehab', pt10=True,
      hook='Unstable angina ممنوع يدخل البرنامج! أما CABG وold MI وValve surgery دول أصلاً حالات Cardiac Rehab.',
      weight=36, prob_label='PT10 · مهم', badge_kind='hot'),

    q('pt10_q25', 'Excessive blood pressure rise diastole > ......... consider criteria for termination of exercise',
      ['180 mmg', '160 mmg', '220 mmg', '110 mmg'],
      3, ['PT10 #25'], 'rehab', pt10=True,
      hook='حد إيقاف التمرين للضغط الانبساطي (Diastole) > 110 mmHg (وفي بعض مراجع Stress test: >115).',
      weight=36, prob_label='PT10 · أرقام', badge_kind='hot'),

    q('pt10_q26', 'Excessive blood pressure rise systole > ......... consider criteria for termination of exercise',
      ['180 mmg', '160 mmg', '220 mmg', '110 mmg'],
      2, ['PT10 #26'], 'rehab', pt10=True,
      hook='حد إيقاف التمرين للضغط الانقباضي (Systole) > 220 mmHg (أو هبوط >20 mmHg أو >10 في Stress test مع ischemia).',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على D (110) بالغلط لأنه لخبط مع سؤال 25! للانقباضي (Systole) الصح C (220 mmHg).',
      weight=38, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q27', 'For cardiac patients, try to avoid ..................',
      ['Isometric', 'aerobic', 'Isotonic', 'mild'],
      0, ['PT10 #27'], 'rehab', pt10=True,
      hook='الـ Isometric مع كتم النفس (Valsalva) بيرفع الضغط وعبء القلب فجأة.',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على B (aerobic) بالغلط — الصح A (Isometric) (الـ aerobic هو أساس التأهيل أصلاً!).',
      weight=36, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q28', 'Heart block, in ECG ..................',
      ['Pathological delay in A.V node', 'Physiological delay in A.V node', 'Tachycardia', 'Atrial fibrillation'],
      0, ['PT10 #28'], 'ecg', pt10=True,
      hook='التأخير الفسيولوجي الطبيعي في AV node = PR interval (0.12–0.20s) · التأخير المرضي = Heart block (bradycardia وCI للـ PT).',
      weight=34, prob_label='PT10', badge_kind='amber'),

    q('pt10_q29', 'If resting heart rate was 80 b/min and maximum heart rate reaches 180 b/min, what is the training H.R at 60% of maximum effort (Karvonen)?',
      ['200 b/min', '180 b/min', '111 b/min', 'None of the above'],
      3, ['PT10 #29'], 'rehab', pt10=True,
      hook='معادلة Karvonen: Target HR = RHR + % × (MHR − RHR) = 80 + 0.60 × (180 − 80) = 140 b/min ← مش في الاختيارات، فالصح D (None of the above)!',
      correction='خد بالك! احسبها بالآلة الحاسبة في الامتحان: 80 + 0.6×100 = 140 (مش 180 ولا 111!).',
      weight=38, prob_label='مسألة PT10', badge_kind='hot'),

    q('pt10_q30', 'Inpatient rehabilitation after cardiothoracic surgery, the patient can walk 50 feet/steps with slow pace at ............ day',
      ['1st', '2nd', '3rd', '4th'],
      2, ['PT10 #30', 'PT9'], 'rehab', pt10=True,
      hook='جدول د. لبيب: Day 2 = Sitting · Day 3 = Walking 50 ft · Day 6 = Down stairs.',
      weight=36, prob_label='PT10 · PT9', badge_kind='hot'),

    q('pt10_q31', 'Inpatient rehabilitation after cardiothoracic surgery, the patient can practice walking few stair steps at ............ day',
      ['4th', '5th', '6th', '7th'],
      2, ['PT10 #31'], 'rehab', pt10=True,
      hook='تأكيد د. لبيب نفسه في PT10: Day 2 sitting · Day 3 walking 50 ft · Day 6 down stairs!',
      correction='تصحيح من ورقة طالب PT10: الورقة عليها تظليل على 5th وعلامة على 4th، لكن د. محمود لبيب نفسه نبّه إن المشي على السلالم يبدأ اليوم 6 (C: 6th).',
      weight=38, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q32', 'Mitral valve replacement, used ......... incision',
      ['Median sternotomy', 'Anterolat theracotomy', 'Posterolat theracotomy', 'Cardioplegic solution'],
      0, ['PT10 #32', 'PT9'], 'surgery', pt10=True,
      hook='التغيير الجراحي الكلاسيكي للصمام الميترالي (MVR) والـ CABG بيتعمل بـ Median sternotomy (الـ Anterolateral للـ minimally invasive فقط).',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على B بالغلط (واصفر على A) — الصح A (Median sternotomy).',
      weight=34, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q33', 'Normal impulse conduction in heart:',
      ['S.A node - A.V node - Bundle Branch - purkinje', 'S.A node - purkinje - A.V node - Bundle Branch', 'A.V node and S.A node and Bundle of his purkinje', 'A.V node and Bundle of his - purkinje s.a node'],
      0, ['PT10 #33'], 'ecg', pt10=True,
      hook='المسار الطبيعي: SA → AV → Bundle of His → Bundle Branches → Purkinje fibers.',
      weight=30, prob_label='PT10', badge_kind='amber'),

    q('pt10_q35', 'P-QRS-T represent ............',
      ['One cardiac cycle', 'Ventricular contraction and relaxation', 'Atrial contraction', 'Ventricular relaxation'],
      0, ['PT10 #35'], 'ecg', pt10=True,
      hook='P + QRS + T سوا بيمثلوا دورة قلبية كاملة (One cardiac cycle).',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على B بالغلط (ده تعريف QT interval!) — الصح A (One cardiac cycle).',
      weight=36, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q36', 'Palpitation, may occur due to ..................',
      ['Valve stenosis', 'psychological', 'tachycardia', 'Valve stenosis and psychological and tachycardia'],
      3, ['PT10 #36'], 'cardio', pt10=True,
      hook='أسباب الخفقان بتجمع المشاكل القلبية والنفسية (anxiety/neurosis) واضطرابات النبض.',
      weight=28, prob_label='PT10', badge_kind='amber'),

    q('pt10_q37', 'Phase I cardiac rehabilitation in hospital is usually ......... days in duration',
      ['7–14 day', '3 month', '6–12 month', 'Lifelong'],
      0, ['PT10 #37'], 'rehab', pt10=True,
      hook='Phase I (Inpatient) = 7–14 يوم (أثناء الإقامة في المستشفى).',
      weight=34, prob_label='PT10 · أرقام', badge_kind='hot'),

    q('pt10_q40', 'Pulmonary valve located at ..................',
      ['Rt side heart', 'lt side heart', 'lt atrium', 'lt ventricle'],
      0, ['PT10 #40', 'PT9'], 'cardio', pt10=True,
      hook='اليمين (Right) = Tricuspid + Pulmonary · الشمال (Left) = Mitral + Aortic.',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على B بالغلط (الهايلايت الأصفر صح على A)! الصح A (Rt side heart).',
      weight=34, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q44', 'RR interval in ECG represent:',
      ['Delay in A.V node', 'Time between two successive heart beats', 'Myocardial infarction', 'Myocardial ischemia'],
      1, ['PT10 #44'], 'ecg', pt10=True,
      hook='RR interval = الوقت بين نبضتين متتاليتين (لحساب معدل ضربات القلب). أما تأخير AV node فهو PR interval!',
      correction='تصحيح من ورقة طالب PT10: الطالب علّم على A بالغلط (وكاتب جنبها PR interval!) — الصح B (Time between two successive heart beats).',
      weight=36, prob_label='تعديل PT10', badge_kind='hot'),

    q('pt10_q45', 'Rt side of the heart contains:',
      ['Oxygenated blood', 'De oxygenated blood', 'Mitral and Aortic valve', 'Aortic artery'],
      1, ['PT10 #45'], 'cardio', pt10=True,
      hook='Right side = Deoxygenated blood + Tricuspid & Pulmonary valves.',
      weight=26, prob_label='PT10', badge_kind='muted'),

    q('pt10_q46', 'Left side of the heart contains:',
      ['Oxygenated blood', 'De oxygenated blood', 'Tricuspid and pulmonary valve', 'Pulmonary artery'],
      0, ['PT10 #46'], 'cardio', pt10=True,
      hook='Left side = Oxygenated blood + Mitral & Aortic valves.',
      weight=26, prob_label='PT10', badge_kind='muted'),

    q('pt10_q49', 'Silent myocardial ischemia occur in ..................',
      ['Diabetes', 'old age', 'After CABG', 'All of them'],
      3, ['PT10 #49'], 'cardio', pt10=True,
      hook='السكر (neuropathy) وكبار السن وبعد عملية CABG ممكن يجيهم ischemia من غير ألم صدر!',
      weight=32, prob_label='PT10', badge_kind='amber'),

    q('pt10_q51', 'Systemic venous congestion occur with ..................',
      ['Rt side heart failure', 'Angina', 'early phase of left side heart failure', 'none of them'],
      0, ['PT10 #51'], 'cardio', pt10=True,
      hook='احتقان الأوردة الجهازية (كبد، استسقاء، تورم رجلين، أنوريكسيا) = Right HF.',
      weight=34, prob_label='PT10', badge_kind='amber'),

    q('pt10_q53', 'V1 location as element of chest leads in ECG:',
      ['4th intercostal space right to sternum', '4th intercostal space left to sternum', '5th intercostal space at left mid clavicular line', 'Between V2 and V3'],
      0, ['PT10 #53'], 'ecg', pt10=True,
      hook='V1 = 4th ICS يمين القص · V2 = 4th ICS شمال القص · V4 = 5th ICS left MCL · V3 بين V2 وV4.',
      weight=34, prob_label='PT10 · ECG', badge_kind='amber'),

    q('pt10_q54', 'V4 location as element of chest leads in ECG:',
      ['4th intercostal space right to sternum', '4th intercostal space left to sternum', '5th intercostal space at left mid clavicular line', 'Between V2 and V3'],
      2, ['PT10 #54'], 'ecg', pt10=True,
      hook='V4 = 5th intercostal space عند الـ left mid-clavicular line.',
      weight=34, prob_label='PT10 · ECG', badge_kind='amber'),

    q('pt10_q55', 'What does CABG stand for?',
      ['Coronary artery by pass graft', 'Cardio pulmonary exercise test', 'Chest- angina and breathing guidelines', 'Cardiac artery blood gases'],
      0, ['PT10 #55'], 'surgery', pt10=True,
      hook='اختصار CABG = Coronary Artery Bypass Graft.',
      weight=28, prob_label='PT10', badge_kind='muted'),

    q('pt10_q59', 'Exercise session in phase III include:',
      ['warm up', 'training exercise', 'cool down', 'warm up and training phase and cool down'],
      3, ['PT10 #59'], 'rehab', pt10=True,
      hook='أي جلسة تأهيل قلبي بتتكون من Warm-up + Training + Cool-down.',
      weight=28, prob_label='PT10', badge_kind='muted'),

    q('pt10_q60', 'Precaution for cardiac patient:',
      ["don't use upper body exercise", "don't use large muscle group exercise", 'using isometric and isotonic exercise', 'use vigorous hard exercise'],
      0, ['PT10 #60', 'PT9'], 'rehab', pt10=True,
      hook='قاعدة د. لبيب في PT9 وPT10: "Arm activity needs more energy/O2 than leg activity" — تجنب التحميل الشديد على الأطراف العلوية!',
      weight=36, prob_label='PT10 · PT9', badge_kind='hot'),

    q('pt10_q61', 'When to stop exercise for cardiac patient:',
      ['typical chest pain only', 'dizziness', 'dyspnea', 'typical chest pain and dizziness and dyspnea'],
      3, ['PT10 #61'], 'rehab', pt10=True,
      hook='كل الأعراض دي (ألم صدر + دوخة + نهجان شديد) بتستدعي إيقاف التمرين فوراً.',
      weight=32, prob_label='PT10', badge_kind='amber'),

    q('pt10_q63', 'Calculate HR from ECG paper by:',
      ['300 / number of small box between R-R', '300 / number of large box between R-R', '200 / number of large box between P-R', '200 / number of large box between Q-T'],
      1, ['PT10 #63'], 'ecg', pt10=True,
      hook='للإيقاع المنتظم: HR = 300 ÷ عدد المربعات الكبيرة بين R-R (أو 1500 ÷ عدد المربعات الصغيرة).',
      weight=36, prob_label='PT10 · ECG', badge_kind='hot'),

    q('pt10_q64', 'Patients unable to do cardiac rehabilitation:',
      ['sever valve stenosis', 'after CABG', 'after old myocardial infarction', 'normal and Athletes'],
      0, ['PT10 #64'], 'rehab', pt10=True,
      hook='Severe aortic/valve stenosis من موانع دخول برامج التأهيل واختبار الجهد.',
      weight=32, prob_label='PT10', badge_kind='amber'),

    q('pt10_q65', 'Phase I cardiac rehabilitation:',
      ['in patient phase', 'out patient phase', 'home phase', 'lasts for one year'],
      0, ['PT10 #65'], 'rehab', pt10=True,
      hook='Phase I = Inpatient · Phase II = Outpatient supervised · Phase III = Maintenance/Community.',
      weight=30, prob_label='PT10', badge_kind='amber'),

    q('pt10_q66', 'Patients able to do cardiac rehabilitation:',
      ['sever aortic stenosis', 'unstable angina', 'old myocardial infarction', 'uncontrolled heart failure'],
      2, ['PT10 #66'], 'rehab', pt10=True,
      hook='Old/stable MI بيدخل Cardiac Rehab، إنما severe AS وunstable angina وdecompensated HF موانع مطلقة.',
      weight=30, prob_label='PT10', badge_kind='amber'),

    q('pt10_q68', 'Cardiac rehabilitation focuses on:',
      ['Short term goal only', 'Short and long term goal', 'Long term goal only', 'none of them'],
      1, ['PT10 #68'], 'rehab', pt10=True,
      hook='التأهيل القلبي ليه أهداف قصيرة المدى (تحسين اللياقة وتقليل الأعراض) وطويلة المدى (الوقاية الثانوية وتقليل عوامل الخطورة).',
      weight=28, prob_label='PT10', badge_kind='muted'),

    # ---- GROUP C: PT12 NEW BOOK (ARTERIAL & VENOUS) & HIGH-YIELD PT12 MIDTERM ----
    q('pt12_art_hallmark', 'What is the hallmark symptom of Peripheral Arterial Disease (PAD)?',
      ['Intermittent claudication relieved by rest', 'Pitting edema worsened by standing', 'Rest pain relieved by leg elevation', 'Brownish hemosiderin pigmentation'],
      0, ['PT12 Book p.80'], 'vascular', pt12=True,
      hook='علامة الـ PAD المميزة: Intermittent claudication (ألم عضلي إقفاري مع المشي وبيرتاح بالوقوف).',
      weight=36, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_art_buerger', 'Thromboangiitis obliterans (Buerger’s disease) is strongly linked to:',
      ['Tobacco use in young smokers', 'Deep vein valve incompetence', 'Autoimmune mitral valve stenosis', 'Oral contraceptive therapy in pregnancy'],
      0, ['PT12 Book p.81'], 'vascular', pt12=True,
      hook='Buerger’s disease = التهاب وسد شرياني في المدخنين الصغار (Smoking cessation أهم خطوة).',
      weight=34, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_art_6ps', 'Acute arterial occlusion is a vascular emergency presenting with the classic "6 Ps", which include:',
      ['Pain, Pallor, Pulselessness, Paresthesia, Paralysis, Poikilothermia', 'Pain, Pitting edema, Pruritus, Pigmentation, Palpitation, Pallor', 'Purpura, Pleurisy, Polyuria, Pallor, Paralysis, Pain', 'Paresthesia, Pulse bounding, Pyrexia, Pain, Plethora, Pallor'],
      0, ['PT12 Book p.83'], 'vascular', pt12=True,
      hook='احفظ الـ 6 Ps للانسداد الشرياني الحاد — طوارئ وعائية بتستدعي تحويل فوري!',
      weight=36, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_art_fontaine', 'According to the Fontaine classification of PAD, Stage IIb corresponds to:',
      ['Asymptomatic disease', 'Mild claudication (pain-free walking > 200 m)', 'Moderate–severe claudication (pain-free walking < 200 m)', 'Ulceration or gangrene (critical limb ischemia)'],
      2, ['PT12 Book p.84'], 'vascular', pt12=True,
      hook='Fontaine: I (بدون أعراض) · IIa (>200m) · IIb (<200m) · III (Rest pain) · IV (Ulcer/Gangrene).',
      weight=34, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_art_abi_norm', 'Which Ankle-Brachial Index (ABI) value indicates normal arterial perfusion?',
      ['1.00 – 1.30', '0.91 – 0.99', '0.41 – 0.90', '0.00 – 0.40'],
      0, ['PT12 Book p.87'], 'vascular', pt12=True,
      hook='ABI: >1.30 (calcified/non-compressible) · 1.00–1.30 (Normal) · 0.91–0.99 (Borderline) · 0.41–0.90 (Mild–Mod PAD) · ≤0.40 (Severe/Critical).',
      weight=36, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_art_abi_calc', 'An Ankle-Brachial Index (ABI) greater than 1.30 indicates:',
      ['Normal circulation', 'Non-compressible / calcified vessel (common in diabetes/CKD)', 'Mild-to-moderate PAD', 'Critical limb ischemia'],
      1, ['PT12 Book p.85/87'], 'vascular', pt12=True,
      hook='تصلّب/تكلّس الشرايين في مرضى السكر والكلى بيدي ABI عالي كاذب (>1.30) يخبي الـ ischemia الحقيقية!',
      weight=35, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_art_rx', 'In supervised treadmill walking (gold standard for PAD claudication), what intensity & minimum duration are prescribed?',
      ['Walk to moderate pain (3/4), rest, resume — 3x/wk for ≥12 weeks', 'Walk past severe pain (4/4) continuously — 1x/wk for 2 weeks', 'High-intensity isometric squat training only — 4 weeks', 'Bed rest with legs elevated above heart — 6 weeks'],
      0, ['PT12 Book p.89'], 'vascular', pt12=True,
      hook='البرنامج الذهبي للـ PAD: مشي على التريدميل لحد ألم 3–4/4، راحة ثم تكملة، 30–60 دقيقة، 3 مرات/أسبوع لمدة ≥12 أسبوع.',
      weight=36, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_ven_ulcer', 'Chronic venous insufficiency (CVI) ulcers are most classically located:',
      ['Over the medial malleolus (peri-malleolar)', 'On the tips of the toes', 'Over the greater trochanter', 'On the lateral heel pad only'],
      0, ['PT12 Book p.92–93'], 'vascular', pt12=True,
      hook='قرحة الوريد (Venous) = عند الـ medial malleolus مع لون بني (hemosiderin) · قرحة الشريان = أطراف الأصابع ومؤلمة.',
      weight=34, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_ven_tests', 'Which clinical test evaluates deep venous system patency during ambulation with a tourniquet applied?',
      ['Perthes test', 'Trendelenburg test', 'Buerger’s test', 'Homan’s sign'],
      0, ['PT12 Book p.94'], 'vascular', pt12=True,
      hook='Perthes = Deep venous patency أثناء المشي بتورنيكيه · Trendelenburg = Superficial vs deep valve competence · Homan’s = calf pain (low specificity).',
      weight=35, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_ven_comp', 'What graduated compression stocking pressure range is recommended for venous disorders after ruling out DVT and arterial insufficiency?',
      ['18 – 40 mmHg', '5 – 10 mmHg', '60 – 80 mmHg', '100 – 120 mmHg'],
      0, ['PT12 Book p.95'], 'vascular', pt12=True,
      hook='الشراب الضاغط المتدرج 18–40 mmHg — ولازم الأول تتأكد بالـ ABPI إن مفيش قصور شرياني، وتستبعد Acute DVT!',
      weight=34, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_ven_dvt_ci', 'In a patient with untreated ACUTE Deep Vein Thrombosis (DVT), which physical therapy intervention is CONTRAINDICATED?',
      ['Compression therapy, massage, and vigorous exercise', 'Urgent medical referral and anticoagulation', 'Temporary bed rest pending medical clearance', 'Monitoring calf circumference and fever'],
      0, ['PT12 Book p.93/96'], 'vascular', pt12=True,
      hook='ممنوع نهائياً compression أو massage أو تمرين عنيف في Acute DVT بسبب خطر الـ Pulmonary Embolism!',
      weight=36, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_ven_duplex', 'What is the first-line, non-invasive investigation for assessing venous reflux, obstruction, and thrombus?',
      ['Duplex ultrasonography', 'Contrast venography', 'D-dimer alone', 'CT/MR venography'],
      0, ['PT12 Book p.95'], 'vascular', pt12=True,
      hook='Duplex US = الفحص الأول غير الجراحي (B-mode + Doppler) · D-dimer بيُستخدم لاستبعاد DVT لما الاحتمال ضعيف.',
      weight=32, prob_label='كتاب PT12', badge_kind='new'),

    q('pt12_mid_rmb', 'Why is the right main bronchus the more common site for aspirated foreign bodies?',
      ['It is wider, shorter, and more vertical', 'It is narrower, longer, and more horizontal', 'It has more cartilage rings than the left', 'It lies directly under the heart'],
      0, ['PT12 Mid #3'], 'chest', pt12=True,
      hook='Right main bronchus: wider, shorter, more vertical → معظم الأجسام الغريبة بتنزل فيه.',
      weight=32, prob_label='ميد PT12', badge_kind='new'),

    q('pt12_mid_fev1', 'Which spirometry finding is typical of an obstructive pattern (and confirms COPD post-bronchodilator)?',
      ['Reduced FEV1/FVC ratio (< 0.70)', 'Normal or elevated FEV1/FVC ratio (> 0.80)', 'Increased FVC with normal FEV1', 'Decreased residual volume'],
      0, ['PT12 Mid #13/#18'], 'chest', pt12=True,
      hook='Obstructive = FEV1/FVC < 0.70 (وRV بتزيد بسبب air trapping) · Restrictive = النسبة طبيعية أو عالية وVC/TLC بيقلوا.',
      weight=34, prob_label='ميد PT12', badge_kind='new'),

    q('pt12_mid_rf2', 'Type II (hypercapnic) respiratory failure is defined by:',
      ['PaO2 < 60 mmHg with PaCO2 > 50 mmHg', 'PaO2 < 60 mmHg with normal PaCO2', 'pH > 7.45 with low PaCO2', 'PaO2 > 90 mmHg with high PaCO2'],
      0, ['PT12 Mid #16'], 'chest', pt12=True,
      hook='Type I = Hypoxemic (PaO2 <60) · Type II = Hypercapnic (PaO2 <60 + PaCO2 >50).',
      weight=32, prob_label='ميد PT12', badge_kind='new'),

    q('pt12_mid_gold3', 'According to the GOLD classification, which FEV1 range corresponds to GOLD 3 (severe COPD)?',
      ['FEV1 ≥ 80%', '50% ≤ FEV1 < 80%', '30% ≤ FEV1 < 50%', 'FEV1 < 30%'],
      2, ['PT12 Mid #19'], 'chest', pt12=True,
      hook='GOLD 1: ≥80% · GOLD 2: 50–79% · GOLD 3: 30–49% · GOLD 4: <30%.',
      weight=32, prob_label='ميد PT12', badge_kind='new'),

    q('pt12_mid_plb', 'Which breathing technique reduces air trapping and eases dyspnea in COPD patients?',
      ['Pursed-lip breathing', 'Forced breath holding', 'Rapid shallow breathing', 'Glossopharyngeal hyperventilation'],
      0, ['PT12 Mid #20'], 'chest', pt12=True,
      hook='Pursed-lip breathing بيعمل back-pressure يمنع انهيار الشعب الهوائية ويقلل الـ air trapping.',
      weight=34, prob_label='ميد PT12', badge_kind='new'),

    q('pt12_mid_pneumo', 'Surfactant is produced by which cells, and what is its main function?',
      ['Type II pneumocytes; reduces alveolar surface tension', 'Type I pneumocytes; forms blood-air barrier', 'Alveolar macrophages; clears bacteria', 'Goblet cells; secretes thick mucus'],
      0, ['PT12 Mid #8'], 'chest', pt12=True,
      hook='Type II pneumocytes ← Surfactant (بيقلل الـ surface tension ويمنع انهيار الحويصلات).',
      weight=30, prob_label='ميد PT12', badge_kind='new'),
]


# =============================================================================
# 2. 28 PRIORITY-RANKED WRITTEN / SHORT-NOTE QUESTIONS (WITH EGYPTIAN MNEMONICS)
# =============================================================================
WRITTEN_QUESTIONS = [
    _w('w1', 1, 'tier1',
       'Contraindications for Entry into Inpatient & Outpatient Exercise Programs (+ Stress Test Absolute/Relative CI)',
       'PT10 · PT11 (سنتين ورا بعض)',
       ['PT10 Written #1', 'PT11 Written #5', 'PT12 Book p.71', 'Written Bank #12/#31'],
       '«غير مستقر (Unstable angina) · قلب فاشل (Decompensated CHF) · ضغط فوق 200/100 (أو 110) · أرِذميا/3° AV block · ضيق أورطي شديد · التهاب قلب/غشاء · جلطة رئة/DVT · سكر غير مسيطر عليه»',
       '''
       <p><b>A. Entry into Inpatient &amp; Outpatient Exercise Programs (Bank #31):</b></p>
       <ul>
         <li>Unstable angina · Uncontrolled / decompensated CHF</li>
         <li>Resting BP <b>&gt;200/100 mmHg</b> (Book p.71 Stress Test: <b>&gt;200/110 mmHg</b>) · Orthostatic BP drop <b>&gt;20 mmHg</b></li>
         <li>Moderate-to-severe aortic stenosis · Uncontrolled arrhythmias · Sinus tachycardia <b>&gt;120 bpm</b></li>
         <li><b>3° AV block</b> · Active pericarditis / myocarditis · Resting ST displacement <b>&gt;3 mm</b></li>
         <li>Recent embolism / thrombophlebitis · Uncontrolled diabetes · Orthopedic limitations</li>
       </ul>
       <p><b>B. Exercise Stress Test Absolute vs Relative CI (PT12 Book p.71):</b></p>
       <ul>
         <li><b>Absolute (9):</b> Acute MI (&lt;2 days), unstable angina, uncontrolled symptomatic arrhythmia, symptomatic severe AS, decompensated HF, acute PE/infarction/DVT, acute myocarditis/pericarditis, acute aortic dissection, physical impairment preventing safe test.</li>
         <li><b>Relative (10):</b> Left main stenosis, moderate–severe AS, uncontrolled tachyarrhythmia, high-degree AV block, HCM, recent stroke/TIA, mental impairment, resting HTN &gt;200/110, uncorrected anemia/electrolytes/thyrotoxicosis.</li>
       </ul>
       ''',
       'أعلى سؤال احتمال يتكرر للمرة التالتة على التوالي — جه في PT10 وجه في PT11 وموجود نصاً في كتاب PT12 ص71!',
       in_pt12_book=True, in_past_written=True),

    _w('w2', 2, 'tier1',
       'Criteria for Terminating an Exercise Session (Inpatient & Stress Test Stop Criteria)',
       'بنك الريتن #30 · كتاب PT12 ص75–76',
       ['Written Bank #30', 'PT12 Book p.75–76', 'PT10 MCQ #25/#26/#61'],
       '«تعب/جهاز عطلان · أعراض (دوخة، تشوش، زرقة، نهجان، غثيان، ذبحة) · ECG (ST فوق 3mm، VT، LBBB جديد، 2°/3° block) · ضغط (وقع فوق 20 أو طار فوق 220/110) · نبض هبط فوق 10»',
       '''
       <p><b>Inpatient Exercise Termination (Bank #30):</b></p>
       <ul>
         <li><b>General:</b> Patient fatigue · Equipment failure</li>
         <li><b>Symptoms:</b> Light-headedness, confusion, cyanosis, excessive dyspnea, nausea, onset of angina</li>
         <li><b>ECG:</b> ST displacement <b>&gt;3 mm</b> · Ventricular tachycardia · New LBBB · <b>2° / 3° AV block</b></li>
         <li><b>Blood Pressure:</b> Drop <b>&gt;20 mmHg</b> · Excessive rise <b>&gt;220/110 mmHg</b></li>
         <li><b>Heart Rate:</b> Inappropriate bradycardia (drop <b>&gt;10 bpm</b> with ↑ or steady workload)</li>
       </ul>
       <p><b>Stress Test Absolute Stop (Book p.75):</b> SBP drop &gt;10 mmHg + ischemia · mod-severe angina · CNS symptoms (ataxia, dizziness, near-syncope) · poor perfusion (cyanosis/pallor) · sustained VT · ST elevation ≥1 mm · monitoring failure · patient request.</p>
       ''',
       'اربطه بسؤال PT10 #25 (Diastole >110) و#26 (Systole >220) عشان تضمن الاتنين ريتن وMCQ.',
       in_pt12_book=True, in_past_written=False),

    _w('w3', 3, 'tier1',
       'Clinical Problems & Physical Therapy Management of COPD',
       'PT10 · PT11 (سنتين ورا بعض)',
       ['PT10 Written #2', 'PT11 Written #2', 'تحديدات #7', 'Written Bank #16'],
       '«7 مشاكل: نهجان بيزيد، كحة ببلغم مزمنة، صفير، ضيق صدر، عدوى متكررة، هبوط طاقة/وزن، ورم كاحل (Cor pulmonale) + Barrel chest و↓VC / ↑TLC»',
       '''
       <p><b>Clinical Problems:</b></p>
       <ul>
         <li>Progressive dyspnea (esp. with exertion) · Chronic productive cough · Wheezing · Chest tightness</li>
         <li>Frequent respiratory infections · Lack of energy · Weight loss (late) · Ankle swelling (Cor pulmonale / RVF)</li>
         <li><b>Deformity &amp; Volumes:</b> Barrel chest (↑ AP diameter) · <b>↓ VC, ↓ FEV1 (&lt;0.70 ratio), ↑ RV &amp; ↑ TLC</b> (air trapping)</li>
       </ul>
       <p><b>Causes (PT10 asked):</b> Cigarette smoking (leading), occupational dusts/chemicals, air pollution, α1-antitrypsin deficiency, recurrent childhood infections.</p>
       <p><b>Physical Therapy Treatment (remember: NO drugs/medical tx!):</b></p>
       <ul>
         <li><b>Breathing exercises:</b> Pursed-lip breathing (prevents airway collapse) · Diaphragmatic breathing · Lower costal expansion</li>
         <li><b>Secretion clearance:</b> Postural drainage + Percussion/Vibration/Shaking · Huffing/FET · Controlled cough</li>
         <li><b>Conditioning &amp; Posture:</b> Graded aerobic training (walking/cycling) · Upper/lower limb endurance · Forward-leaning relaxation positions · Energy conservation &amp; pacing</li>
       </ul>
       ''',
       'جه في PT10 (أسباب وعلاج طبيعي) وجه في PT11 (مشاكل إكلينيكية) — لو طلب علاج افتكر إن الأدوية ملغية من د. لبيب!',
       in_pt12_book=False, in_past_written=True),

    _w('w4', 4, 'tier1',
       'Clinical Problems & Physical Therapy Management of Bronchial Asthma',
       'PT11 Written #1',
       ['PT11 Written #1', 'تحديدات #6', 'Written Bank #15'],
       '«أزمة هوائية: نهجان زفيري · ضيق صدر · صفير (Wheezing) · كحة جافة لبلغم لزج آخر الأزمة · أعراض ليلية بتسوء بالفيروسات»',
       '''
       <p><b>Clinical Problems:</b></p>
       <ul>
         <li>Shortness of breath (mainly expiratory dyspnea) · Chest tightness or pain</li>
         <li>Wheezing (expiratory) · Cough (dry initially, viscid/mucoid sputum at end of attack)</li>
         <li>Nighttime / early-morning symptoms worsened by respiratory viruses, allergens, cold air, or exercise</li>
       </ul>
       <p><b>Physical Therapy Management (between attacks / controlled):</b></p>
       <ul>
         <li>Relaxation positions (lean forward) &amp; control of panic during mild breathlessness</li>
         <li>Pursed-lip breathing &amp; diaphragmatic breathing (↓ work of breathing)</li>
         <li>Bronchial hygiene ONLY if secretions exist · Graded aerobic conditioning (with warm-up &amp; avoiding triggers)</li>
       </ul>
       ''',
       'جه في PT11 بالنص كسؤال 1 في الريتن — خليه قصير وواضح ومقسم نقط.',
       in_pt12_book=False, in_past_written=True),

    _w('w5', 5, 'tier1',
       'Clinical Problems of Pleural Effusion (+ Key PT Precaution)',
       'PT11 Written #3',
       ['PT11 Written #3', 'تحديدات الشفوي #9', 'Written Bank #17'],
       '«جنب مية: ألم جنبي (Pleuritic) · نهجان · كحة ناشفة · سخونية · انتفاخ جهة واحدة + ممنوع Postural Drainage!»',
       '''
       <p><b>Clinical Problems (5 points):</b></p>
       <ol>
         <li><b>Pleuritic chest pain</b> (sharp, worsens with cough or deep inspiration)</li>
         <li><b>Dyspnea</b> (proportional to fluid amount)</li>
         <li><b>Dry, usually non-productive cough</b></li>
         <li><b>Fever</b> (especially if exudative/infective)</li>
         <li><b>Unilateral chest bulging</b> (plus ↓ expansion, stony dullness, ↓ breath sounds, ↓ TVF, trachea shifted to OPPOSITE side!)</li>
       </ol>
       <p><b>Key PT Note:</b> Postural Drainage is <b>CONTRAINDICATED</b> in pleural effusion &amp; pneumothorax (fluid is outside the airways — drained via chest tube / aspiration).</p>
       ''',
       'ملاحظة الـ OPPOSITE tracheal shift وكون الـ PD ممنوع فيها بتتكرر كتير في أسئلة د. لبيب.',
       in_pt12_book=False, in_past_written=True),

    _w('w6', 6, 'tier1',
       'Clinical Problems of Pneumonia & Lung Abscess (+ Suppurative Syndrome)',
       'PT11 Written #4',
       ['PT11 Written #4', 'تحديدات الشفوي #10–11', 'Written Bank #18–19'],
       '«صديد وحمى: حرارة ورعشة، عرق ليلي، كحة (Rusty في pneumonia / منتنة كتيرة في abscess)، نهجان، ألم صدر، أنيميا وفقدان وزن»',
       '''
       <p><b>Clinical Problems (Bank #18):</b></p>
       <ul>
         <li><b>Fever &amp; rigors/chills</b> (very high 39–40°C in acute pneumonia) · <b>Night sweats</b></li>
         <li><b>Cough &amp; sputum:</b> <b>Rusty sputum</b> in pneumonia · copious fetid purulent sputum (related to posture) in lung abscess</li>
         <li><b>Dyspnea</b> · <b>Chest pain</b> (pleuritic) · <b>Weight loss, fatigue &amp; anemia</b> (chronic toxemia in abscess)</li>
       </ul>
       <p><b>Suppurative Lung Syndrome (SLS — Bank #19):</b></p>
       <ul>
         <li><b>Definition:</b> Acute or chronic destructive lung/bronchial infections with pus formation.</li>
         <li><b>Examples:</b> Pneumonia (suppurative), <b>Lung abscess</b>, <b>Saccular bronchiectasis</b>, Mucoviscidosis (cystic fibrosis).</li>
       </ul>
       ''',
       'اربط بين Rusty sputum (جه في PT10 وPT11 MCQ) وبين SLS عشان تلم كل أسئلة الـ supuration سوا.',
       in_pt12_book=False, in_past_written=True),

    _w('w7', 7, 'tier1',
       'Stable Angina vs. Myocardial Infarction (+ First Aid & Exercise Precautions)',
       'كتاب PT12 ص51–58 · بنك #29',
       ['Written Bank #29', 'تحديدات الشفوي #20', 'PT12 Book p.55–58'],
       '«أنجينا: انسداد جزئي، 10–15 دقيقة، بترتاح بالنيتريت، ST تحت | جلطة MI: انسداد كامل، >20 دقيقة–6 ساعات، مابتروحش بالنيتريت، ST فوق»',
       '''
       <table>
         <thead><tr><th>Feature</th><th>Stable Angina</th><th>Myocardial Infarction (MI)</th></tr></thead>
         <tbody>
           <tr><td><b>Occlusion</b></td><td>Partial coronary stenosis</td><td>Complete occlusion</td></tr>
           <tr><td><b>Site / Radiation</b></td><td colspan="2">Retrosternal compressive → L shoulder, jaw, medial L arm, L little finger</td></tr>
           <tr><td><b>Duration</b></td><td>10–15 minutes</td><td>&gt;20 min (up to 6 hours)</td></tr>
           <tr><td><b>Relief</b></td><td>Rest &amp; sublingual nitrates</td><td>NOT relieved by rest/nitrates (needs urgent EMS/PCI)</td></tr>
           <tr><td><b>ECG</b></td><td>Transient <b>ST depression</b> / T inversion ("W")</td><td><b>ST elevation</b>, hyperacute T → Q waves ("M")</td></tr>
         </tbody>
       </table>
       <p><b>First Aid Red Flag (Book p.55):</b> Stop activity, sit/lie comfortably, loosen clothes, sublingual nitroglycerin (q5 min, up to 3 doses), chew aspirin 300 mg if available, call EMS if pain <b>&gt;15 min</b>. <b>Exercise Precaution:</b> avoid extreme temperatures, heavy meals, and isometric/Valsalva exercises.</p>
       ''',
       'تحديد أساسي موجود نصاً في كتاب PT12 الجديد + جه منه سؤالين في PT11 MCQ.',
       in_pt12_book=True, in_past_written=False),

    _w('w8', 8, 'tier1',
       'Cardiac Rehabilitation Phases (I–III), Day 2/3/6 Milestones, Intensity & Outcomes',
       'تحديدات 6 نقاط · PT10 · كتاب PT12',
       ['تحديدات Cardiac Rehab (6 pts)', 'PT10 #29/#30/#31/#37/#65', 'PT12 Book p.58–60'],
       '«المراحل: I مستشفى (7–14 يوم) · II بره متابعة (6–12 أسبوع) · III مدى الحياة | الأيام: 2 قعاد · 3 مشي 50 قدم · 6 سلم | كارفونين = RHR + %(MHR−RHR)»',
       '''
       <table>
         <thead><tr><th>Phase</th><th>Setting &amp; Duration</th><th>Main Aims &amp; Key Details</th></tr></thead>
         <tbody>
           <tr><td><b>Phase I</b></td><td>Inpatient (<b>7–14 days</b>)</td><td>Prevent deconditioning, early mobilization, breathing/ROM, education. <b>Day 2:</b> sitting · <b>Day 3:</b> walking 50 ft · <b>Day 6:</b> down stairs.</td></tr>
           <tr><td><b>Phase II</b></td><td>Outpatient supervised (6–12 wks)</td><td>Monitored aerobic exercise (warm-up + training + cool-down), ECG telemetry for high-risk, gradual progressive resistance (no heavy isometric/Valsalva).</td></tr>
           <tr><td><b>Phase III</b></td><td>Maintenance / community (long-term)</td><td>Independent exercise, lifelong risk-factor control, psychosocial support &amp; return to work (<b>75–80%</b> return 8–10 wks; <b>40 days sooner</b> with rehab!).</td></tr>
         </tbody>
       </table>
       <p><b>Intensity Formula (Karvonen):</b> <code>Target HR = RHR + % × (MHR − RHR)</code> (remember PT10 case: 80 + 0.6×100 = <b>140 bpm</b>!). Use <b>Borg RPE (6–20)</b> alongside HR (esp. on beta-blockers). <b>Outcomes:</b> ↑ functional capacity (METs), ↓ LDL/cholesterol, ↓ mortality/readmission, ↑ return to work.</p>
       ''',
       'أهم جزء بييجي عليه مسائل وحفظ أرقام (Day 2/3/6 · 7–14 يوم · 40 يوم بدري · Karvonen).',
       in_pt12_book=True, in_past_written=False),

    _w('w9', 9, 'tier1',
       'Exercise Stress Test — Indications & Protocols (Treadmill, Cycle & 6MWT)',
       'تحديدات · كتاب PT12 ص69–74',
       ['تحديدات Cardio #1–2', 'PT12 Book p.69–74', 'PT11 #3–4', 'Written Bank #10–11'],
       '«بروتوكولات: Incremental مرضى (كل 3 د) · Ramp رياضيين (كل 3 ث) · Constant ثابت | تريدميل: Bruce ثقيل · Mod Bruce & Naughton للمرضى · 6MWT مشي 6 دقايق»',
       '''
       <p><b>Indications (3 groups — Book pp.69–70):</b></p>
       <ul>
         <li><b>Diagnostic:</b> Chest pain of uncertain origin (CAD), exercise-induced arrhythmias/HTN/symptoms.</li>
         <li><b>Prognostic / Risk stratification:</b> Post-MI, PCI, CABG, pre-entry before cardiac rehab, prognosis in stable CAD/HF.</li>
         <li><b>Functional:</b> Peak METs/VO2peak, safe target HR/workload, evaluate treatment/rehab efficacy, return-to-work.</li>
       </ul>
       <p><b>Major Protocols:</b></p>
       <ul>
         <li><b>Incremental:</b> Cardiac patients — workload ↑ every <b>3 min</b> (or 25 W/2 min on cycle).</li>
         <li><b>Ramping:</b> Athletes / CPET — smooth continuous ↑ (every <b>3 sec</b>). · <b>Constant:</b> fixed workload.</li>
         <li><b>Bruce:</b> 3-min stages (2.7 km/h, 10% start, large ~2–3 MET jumps — often too hard early!).</li>
         <li><b>Modified Bruce:</b> adds 2 warm-up stages (1.7 mph @ 0% &amp; 5%) — preferred early post-event.</li>
         <li><b>Naughton:</b> 2-min stages (~1 MET increments) — very gradual (HF, post-MI/CABG).</li>
         <li><b>6MWT (submaximal field test):</b> distance walked in 6 min on flat corridor (repeated q4–6 wks).</li>
       </ul>
       ''',
       'جه منها سؤالين في PT11 وسؤالين في PT10 — ومشروحة بتوسع في كتاب PT12 ص69–74.',
       in_pt12_book=True, in_past_written=False),

    _w('w10', 10, 'tier1',
       'ECG Waves, Intervals, Paper Grid & Clinical Relevance in Cardiac Rehab',
       'تحديدات 8 نقاط · 7 أسئلة PT11',
       ['تحديدات ECG (8 pts)', 'PT12 Book p.61–65', 'PT11 #14–20 & #23'],
       '«P أذين · PR توصيل (0.12–0.20) · QRS بطين (0.06–0.10) · ST هضبة (تحت=ischemia / فوق=MI) · T ارتخاء · QT انقباض+ارتخاء · RR نبضتين (300/المربعات)»',
       '''
       <table>
         <thead><tr><th>Component</th><th>Represents</th><th>Normal / Key Clinical Meaning</th></tr></thead>
         <tbody>
           <tr><td><b>P wave</b></td><td>Atrial depolarization (contraction)</td><td>Small, rounded, upright in Lead II (clearest P wave).</td></tr>
           <tr><td><b>PR interval</b></td><td>Atrial → ventricular (AV) conduction</td><td><b>0.12–0.20 sec</b>. Prolonged = <b>Heart block</b> (pathological AV delay).</td></tr>
           <tr><td><b>QRS complex</b></td><td>Ventricular depolarization (contraction)</td><td><b>0.06–0.10 sec</b> (notes: 0.04–0.12). Wide = BBB / PVC.</td></tr>
           <tr><td><b>ST segment</b></td><td>Early ventricular repolarization (plateau)</td><td>Normally isoelectric. <b>↓ ≥1 mm = Ischemia</b> · <b>↑ ≥1 mm = MI</b>.</td></tr>
           <tr><td><b>T wave</b></td><td>Ventricular repolarization (relaxation)</td><td>Upright; inversion suggests ischemia.</td></tr>
           <tr><td><b>QT interval</b></td><td>Total ventricular depolarization + repolarization</td><td>Varies with HR (QTc); contraction + relaxation.</td></tr>
           <tr><td><b>RR interval</b></td><td>Time between 2 successive heartbeats</td><td>Regular HR = <b>300 ÷ large boxes</b> (or 1500 ÷ small boxes).</td></tr>
           <tr><td><b>P–QRS–T</b></td><td>One complete cardiac cycle</td><td>Paper: small box = <b>0.04 s / 0.1 mV</b> · large box = <b>0.2 s / 0.5 mV</b>.</td></tr>
         </tbody>
       </table>
       <p><b>Pacemakers:</b> SA node <b>60–100</b> · AV node <b>40–60</b> · Ventricular (Purkinje) <b>20–45 bpm</b>. <b>Chest leads:</b> V1 = 4th ICS R sternal · V4 = 5th ICS L MCL.</p>
       ''',
       'محاضرة الـ ECG عليها لوحدها 7 أسئلة MCQ في PT11 و8 نقط كاملة في تحديدات د. لبيب!',
       in_pt12_book=True, in_past_written=False),

    # ---- TIER 2: HIGHLY PROBABLE (#11–#22) ----
    _w('w11', 11, 'tier2',
       'Differential Diagnosis: Cardiac Asthma vs. Bronchial Asthma',
       'تحديدات الشفوي #1 · بنك #1',
       ['Written Bank #1', 'تحديدات الشفوي #1'],
       '«قلبي (كبير، ليلي بعد ساعة، دقائق، شهيقي، رغوي وردي، مورفين ينفع وأدرينالين ممنوع) | شعبي (صغير، الفجر، ساعات، زفيري، بلغم لزج، سالبيوتامول وأدرينالين ينفع ومورفين ممنوع)»',
       '''
       <table>
         <thead><tr><th>Feature</th><th>Cardiac Asthma</th><th>Bronchial Asthma</th></tr></thead>
         <tbody>
           <tr><td><b>Cause</b></td><td>Pulmonary congestion (LVF / mitral stenosis)</td><td>Allergic bronchospasm</td></tr>
           <tr><td><b>Age / Time</b></td><td>Usually old · Nocturnal (~1 hr after sleep)</td><td>Usually young · Anytime (often early morning)</td></tr>
           <tr><td><b>Duration / Dyspnea</b></td><td>Short (minutes) · Mainly <b>inspiratory</b></td><td>Variable (hours) · Mainly <b>expiratory</b></td></tr>
           <tr><td><b>Picture &amp; Sputum</b></td><td>Severe dyspnea, cyanosis, sweating, frothy blood-tinged sputum</td><td>Wheezy chest, dry cough → viscid sputum at end</td></tr>
           <tr><td><b>Cardiac Findings</b></td><td>LVF, gallop rhythm, MI</td><td>Heart normal (may have RVE/COPD)</td></tr>
           <tr><td><b>Drug Response</b></td><td>Salbutamol no relief · <b>Morphine DOC</b> · Adrenaline CI</td><td><b>Salbutamol relieves</b> · Morphine CI · Adrenaline DOC</td></tr>
         </tbody>
       </table>
       ''',
       'جدول مقارنة كلاسيكي رقم 1 في بنك الريتن (ملحوظة: احفظ الجدول عشان تفهم الفرق الإكلينيكي حتى لو الأدوية ملغية).'),

    _w('w12', 12, 'tier2',
       'Pulmonary Congestion vs. Systemic Venous Congestion vs. Low Cardiac Output',
       'تحديدات الكارديو #5–6 والشفوي #2/#5',
       ['Written Bank #2/#3/#6', 'PT11 #11/#13/#19/#22'],
       '«شمال (رئة): Orthopnea + PND + Hemoptysis | يمين (وريدي): كبد RUQ + معدة + مخ + ورم رجلين + استسقاء + بوال ليلي | Low COP: مخ (دوخة) + قلب (ذبحة) + كلى + برد وشحوب»',
       '''
       <ul>
         <li><b>Pulmonary Congestion (Left HF):</b> Dyspnea, <b>Orthopnea</b> (flat → relieved sitting/standing), <b>PND</b> (~2 hrs after sleep + frothy/blood-tinged sputum), cough, hemoptysis, pulmonary edema.</li>
         <li><b>Systemic Venous Congestion (Right HF — 6 organs):</b> (1) Liver: RUQ pain, enlarged tender liver · (2) GIT: anorexia, nausea, vomiting, dyspepsia · (3) Brain: insomnia, irritability · (4) Lower-limb bilateral pitting edema · (5) Ascites (after edema; <i>ascites precox</i> in tricuspid disease) · (6) Renal: daytime oliguria, nighttime polyuria.</li>
         <li><b>Low C.O.P.:</b> Brain (headache, dizziness, blurring vision, syncope) · Heart (angina, claudication) · Kidney (oliguria) · GIT (distention, constipation) · Skin (pallor, coldness, peripheral cyanosis, underbuilt if chronic).</li>
       </ul>
       ''',
       'التلاتة دول هما أساس أسئلة الـ HF والـ Symptoms في PT10 وPT11.'),

    _w('w13', 13, 'tier2',
       'Cardiac Edema — Features, Aetiology & Pathogenesis',
       'تحديدات الشفوي #6 و#12 · PT9',
       ['Written Bank #7/#20', 'PT9 Recall', 'PT10 #18/#20'],
       '«مواصفات: Bilateral · Symmetrical · Pitting · Dependent · بتزيد آخر اليوم · بتقل برفع الرجلين | أسباب: RHF + Pericardial + Low COP + Ostial stenosis»',
       '''
       <p><b>Features (6):</b> Bilateral · Symmetrical · Pitting · Dependent / gravitational · Increases as day progresses (evening) · Decreases with leg elevation (sign of CHF).</p>
       <p><b>Aetiology:</b> (1) Right Heart Failure (most common) · (2) Pericardial diseases (effusion, constrictive pericarditis) · (3) Low Cardiac Output · (4) Coronary ostial stenosis.</p>
       ''',
       'اتكرر سؤال تقليل الـ cardiac edema بالـ elevation في PT10 #18!'),

    _w('w14', 14, 'tier2',
       'Types of Chest Incisions/Scars, Open Heart Mechanism & Complications',
       'تحديدات الشفوي #7/#8/#21 · PT11 #5–6/#9–10/#12',
       ['Written Bank #8/#9', 'PT11 #5/#6/#9/#10/#12', 'PT9 Recall'],
       '«قص في النص (CABG/Valve) · تحت الترقوة (Pacemaker) · إبط (Sympathectomy) · أمامي جانبي (minimally invasive valve) · خلفي جانبي (رئة/مريء)»',
       '''
       <table>
         <thead><tr><th>Scar / Incision</th><th>Procedure</th></tr></thead>
         <tbody>
           <tr><td><b>Midline sternotomy</b></td><td>CABG, valve replacement (open heart surgery)</td></tr>
           <tr><td><b>Posterolateral thoracotomy</b></td><td>Lung surgery, esophageal &amp; posterior mediastinal surgery</td></tr>
           <tr><td><b>Anterolateral (4th/5th ICS)</b></td><td>Minimally invasive cardiac valve surgery</td></tr>
           <tr><td><b>Infraclavicular</b></td><td>Pacemaker / ICD implantation</td></tr>
           <tr><td><b>Axillary</b></td><td>Thoracic sympathectomy, 1st rib resection, pulmonary resections</td></tr>
           <tr><td><b>Left mid-axillary</b></td><td>Subcutaneous ICD (S-ICD)</td></tr>
         </tbody>
       </table>
       <p><b>Key Open Heart Complications:</b> Cardiopulmonary bypass (<b>post-pulmonary pump dysfunction</b>) · <b>Cardioplegic solution</b> → phrenic nerve cold injury → diaphragmatic paralysis · Atelectasis &amp; chest infection · Sternotomy pain/instability · Arrhythmias · Pleural effusion.</p>
       ''',
       'القلب المفتوح والجروح جه منها 5 أسئلة MCQ في PT11!'),

    _w('w15', 15, 'tier2',
       'Lung Volumes, Capacities & Muscles of Respiration',
       'تحديدات الشست #1–2 · PT11 #25–27',
       ['Written Bank #13/#14', 'PT11 #25/#26/#27', 'PT12 Mid #4–5/#11–12'],
       '«4 أحجام: TV, IRV, ERV, RV | 4 سعات: IC=TV+IRV · FRC=ERV+RV · VC=TV+IRV+ERV · TLC=VC+RV | أساسي: Diaphragm + Ext intercostals»',
       '''
       <ul>
         <li><b>Volumes (4):</b> TV (normal breath) · IRV (max inhaled after normal insp.) · ERV (max exhaled after normal exp.) · <b>RV</b> (remains after max exp. — cannot be measured by simple spirometry!).</li>
         <li><b>Capacities (4):</b> <b>IC</b> = TV + IRV · <b>FRC</b> = ERV + RV · <b>VC</b> = TV + IRV + ERV (IC + ERV) · <b>TLC</b> = VC + RV.</li>
         <li><b>Obstructive vs Restrictive:</b> Obstructive (↓ FEV1/FVC &lt;0.70, ↓ VC, ↑ RV, ↑ TLC in COPD) · Restrictive (↓ TLC/TV/VC/IRV; RV/ERV/FEV1 preserved).</li>
         <li><b>Primary inspiratory muscles:</b> <b>Diaphragm</b> (75–80% insp., ↑ vertical; loses 70% ability after 48–72h on MV) &amp; <b>External intercostals</b> (bucket-handle, ↑ AP &amp; transverse). <b>Accessory:</b> SCM, scalenes, upper trap, pec major/minor, serratus anterior, lat dorsi.</li>
       </ul>
       ''',
       'معادلات TLC وRV والـ Diaphragm مضمونة في كل امتحان.'),

    _w('w16', 16, 'tier2',
       'Postural Drainage, Breathing Exercises (Indications/CI) & Cough Stimulation',
       'تحديدات الشست #9–11',
       ['تحديدات Chest #9–11', 'PT10 Notes'],
       '«PD ممنوع في: Pleural effusion · Pneumothorax · نزيف · ارتفاع ضغط مخ | تسريع الكحة: Percussion · Vibration · Shaking · Huffing · Humidification»',
       '''
       <ul>
         <li><b>Postural Drainage Indications:</b> Retained secretions &gt;30 mL/day, bronchiectasis, lung abscess, cystic fibrosis, atelectasis, pneumonia with mucus plugging.</li>
         <li><b>Postural Drainage CI:</b> <b>Pleural effusion &amp; Pneumothorax</b> (classic exam point!), active hemoptysis, unstable cardiovascular status, ↑ ICP / recent head trauma, recent spinal/esophageal surgery, pulmonary edema.</li>
         <li><b>Breathing Exercises:</b> Indications: COPD, asthma, restrictive disease, post-op thoracic/abdominal, weaning from MV. CI: unstable hemodynamic/cardiac status, acute respiratory failure requiring intubation, undrained pneumothorax.</li>
         <li><b>PT Modalities to Increase Cough:</b> Positioning (sitting/leaning forward) · Deep inspiration · Percussion, vibration &amp; shaking · Huffing / FET · Manual assisted cough · Humidification / hydration · Tracheal tickle (ICU).</li>
       </ul>
       ''',
       'د. لبيب مأكد على منع PD في Pleural effusion وPneumothorax في نوتس PT10.'),

    _w('w17', 17, 'tier2',
       'Physiology of Cough & ICU Suction (Steps & Complications)',
       'تحديدات ICU #2/#6 · PT11 #2 · PT10 #6',
       ['Written Bank #23', 'PT11 #2', 'PT10 #4/#6'],
       '«الكحة: شهيق ← قفل ← طرد (Medulla: V, IX, X ← Recurrent laryngeal + Spinal) | الساكشن: 10–15 ثانية + أكسجين قبل وبعد + مضاعفاته Bradycardia + Hypotension»',
       '''
       <ul>
         <li><b>Cough Physiology:</b> (1) Inspiratory phase (deep breath) → (2) Compressive phase (forced exp. against closed glottis) → (3) Expulsive phase (sudden opening expels mucus). <b>Center:</b> Medulla oblongata. <b>Afferents:</b> CN V, IX, X. <b>Efferents:</b> Recurrent laryngeal nerve + spinal nerves (expiratory muscles).</li>
         <li><b>Suction Steps:</b> Pre-oxygenate (100% O2) · Aseptic sterile catheter (no suction while inserting!) · Apply intermittent suction while withdrawing rotating gently (<b>≤10–15 sec</b>) · Re-oxygenate &amp; monitor HR/SpO2.</li>
         <li><b>Suction Complications:</b> <b>Bradycardia + Hypotension</b> (vagal stimulation — PT10 #6!), hypoxia, arrhythmia, mucosal trauma/bleeding, bronchospasm, atelectasis, ↑ ICP, infection.</li>
       </ul>
       ''',
       'الساكشن + الكحة جه فيهم سؤالين مباشرين في PT10 وسؤال في PT11.'),

    _w('w18', 18, 'tier2',
       'Arterial Disease (PAD) — 6 Ps, Fontaine Stages, ABI & Supervised Walking PT Program',
       'كتاب PT12 الجديد ص78–89 + د. دعاء 8 ديسمبر',
       ['PT12 Book pp.78–89', 'Dr. Doaa Dec 8'],
       '«6 Ps: Pain · Pallor · Pulselessness · Paresthesia · Paralysis · Poikilothermia | المشي الذهبي: لألم 3/4 ← راحة ← كمل، 3×/أسبوع، ≥12 أسبوع»',
       '''
       <ul>
         <li><b>Hallmark &amp; Etiology:</b> <b>Intermittent claudication</b> (pain with walking, relieved by rest). Main cause: Atherosclerosis (&gt;90% PAD) · Buerger’s (young smokers) · Raynaud’s (cold/stress vasospasm).</li>
         <li><b>Acute Limb Ischemia ("6 Ps" emergency):</b> Pain, Pallor, Pulselessness, Paresthesia, Paralysis, Poikilothermia → immediate vascular referral!</li>
         <li><b>Fontaine Stages:</b> I Asymptomatic · IIa Mild (&gt;200 m) · IIb Mod–severe (&lt;200 m) · III Rest pain · IV Ulcer/gangrene.</li>
         <li><b>ABI Table:</b> &gt;1.30 Non-compressible/calcified · <b>1.00–1.30 Normal</b> · 0.91–0.99 Borderline · 0.41–0.90 Mild–Mod PAD · 0.00–0.40 Severe/critical.</li>
         <li><b>Supervised Walking PT Program (Gold Standard):</b> Treadmill walking to <b>3–4/4 claudication pain</b>, rest, resume · <b>3×/week (30–60 min)</b> · minimum <b>12 weeks</b> + warm-up/cool-down 5–10 min + smoking cessation &amp; daily foot care.</li>
       </ul>
       ''',
       'شابتر جديد مضاف بالكامل في كتاب PT12 ص78–89 ود. دعاء نزلت السلايد بتاعته كآخر محاضرة!',
       in_pt12_book=True, in_past_written=False),

    _w('w19', 19, 'tier2',
       'Venous Disorders (Varicose Veins, CVI, DVT) — Tests, Compression & PT Management',
       'كتاب PT12 الجديد ص90–95',
       ['PT12 Book pp.90–95'],
       '«قرحة وريدية: عند الـ medial malleolus + لون بني | فحوصات: Homan · Trendelenburg · Perthes · Duplex | علاج: شراب 18–40 + ضخ كاحل + رفع الرجل (ممنوع مع Acute DVT!)»',
       '''
       <ul>
         <li><b>Classic CVI Features:</b> Leg aching/heaviness (worse standing), dilated tortuous veins, evening edema, itching, <b>brownish hemosiderin staining</b>, lipodermatosclerosis, ulcers over <b>medial malleolus</b>.</li>
         <li><b>Clinical Tests &amp; Investigations:</b> Homan’s sign (calf pain, low specificity) · <b>Trendelenburg</b> (superficial vs deep valve competence) · <b>Perthes</b> (deep patency while walking w/ tourniquet) · First-line imaging: <b>Duplex US</b> · ABPI to rule out arterial disease before compression!</li>
         <li><b>PT Management (ONLY after excluding acute DVT!):</b> Graduated compression stockings (<b>18–40 mmHg</b>) / IPC · Active ankle pumping &amp; calf strengthening · Limb elevation above heart · MLD / gentle effleurage (CI in acute DVT/infection!).</li>
       </ul>
       ''',
       'آخر شابتر في كتاب د. محمود لبيب (ص90–95) — لو جاب حاجة جديدة في PT12 هتكون من ده أو Arterial.',
       in_pt12_book=True, in_past_written=False),

    _w('w20', 20, 'tier2',
       'Differential Diagnosis of Retrosternal Pain & Chest Pain Analysis',
       'تحديدات الكارديو #3 والشفوي #15',
       ['Written Bank #24', 'تحديدات الشفوي #15'],
       '«قلب (Angina/MI · Pericarditis) · أوعية (PE · Aortic dissection) · صدر ومريء (Tracheitis · GERD · Bronchogenic CA)»',
       '''
       <ul>
         <li><b>Cardiac:</b> Angina pectoris (10–15 min, relieved rest/nitrates) · Myocardial infarction (&gt;20 min, NOT relieved) · Pericarditis.</li>
         <li><b>Vascular:</b> Pulmonary embolism (PE) · Aortic aneurysm / dissection (tearing pain radiating to back).</li>
         <li><b>Pulmonary / Mediastinal / GI:</b> Tracheitis · Bronchogenic carcinoma (mediastinal invasion) · Esophageal pain (GERD, spasm).</li>
       </ul>
       <p><b>Chest Pain Analysis (Lecture points):</b> Site · Character/shape · Radiation/referred pain · Factors increasing &amp; decreasing · Duration · Associated symptoms · Causes.</p>
       ''',
       'د. لبيب مأكد في تحديدات PT9 إن Chest Pain يتذاكر من المحاضرة.',
       in_pt12_book=False, in_past_written=False),

    _w('w21', 21, 'tier2',
       'Causes of Hemoptysis (False vs True) & Respiratory Causes of Dyspnea',
       'تحديدات الشفوي #13 · بنك #21–22',
       ['Written Bank #21/#22', 'PT11 #1'],
       '«Hemoptysis كاذب: Epistaxis | حقيقي: التهاب (TB/Bronchiectasis/Pneumonia) + أورام (Lung CA) + قلب (MS/LVF/PE) + دم/صدمة»',
       '''
       <ul>
         <li><b>Hemoptysis — False (above vocal cords):</b> Epistaxis. <b>True (below vocal cords):</b> Inflammatory (TB, bronchiectasis, chronic bronchitis, pneumonia) · Neoplastic (lung CA, bronchial adenoma) · Cardiac (mitral stenosis, LVF, PE) · General (trauma, bleeding disorders).</li>
         <li><b>Respiratory Causes of Dyspnea (7):</b> (1) Ventilatory (obstructive/restrictive) · (2) Pleuropulmonary (consolidation, collapse, pneumothorax, infarction) · (3) Chest wall (obesity, kyphoscoliosis, diaphragmatic paralysis) · (4) Diffusion (ILD, fibrosis, sarcoidosis, pneumoconiosis) · (5) Perfusion (PE, V/Q mismatch) · (6) Tumors · (7) CAD.</li>
       </ul>
       ''',
       'اربط تعريف Hemoptysis هنا مع سؤال 1 في PT10 وPT11.'),

    _w('w22', 22, 'tier2',
       'Respiratory Causes of Clubbing & Lower Limb Edema in Chest Patients',
       'تحديدات الشفوي #16–17 · بنك #25–26',
       ['Written Bank #25/#26'],
       '«Clubbing ناحية واحدة (Cervical rib/Pancoast/Axillary LN) · ناحيتين (SLS/Lung CA/Asbestosis/TB/Cor pulmonale/Fibrosis) | Edema: PE (ناحية) · Cor pulmonale/Hypoprotein/Amyloid (ناحيتين)»',
       '''
       <ul>
         <li><b>Clubbing — Unilateral:</b> Cervical rib, Pancoast tumor, axillary lymph node enlargement. <b>Bilateral:</b> Suppurative Lung Syndrome (SLS), lung malignancy w/ osteoarthropathy, asbestosis, fibroid TB, hypoxic cor pulmonale, cryptogenic fibrosing alveolitis.</li>
         <li><b>LL Edema in Chest Patient — Unilateral (+ tender calf + dyspnea):</b> Pulmonary Embolism (DVT origin). <b>Bilateral:</b> (1) Cor pulmonale (RVF) · (2) Hypoproteinemia (chronic pus loss) · (3) Amyloidosis (chronic toxemia in SLS) · (4) Massive pleural aspiration (&gt;2L) · (5) Severe respiratory acidosis (NaHCO3/water retention).</li>
       </ul>
       ''',
       'سؤال مهم في التفريق بين Unilateral وBilateral في الامتحان.'),

    # ---- TIER 3: COMPLETION / SAFETY NET (#23–#28) ----
    _w('w23', 23, 'tier3', 'Palpitation Analysis', 'تحديدات الشفوي #3',
       ['Written Bank #4', 'PT11 #8', 'PT10 #36'], '',
       '<ul><li><b>Definition:</b> Uncomfortable awareness of one’s own heartbeat (NOT palpation!).</li><li><b>Ask about:</b> Rate (rapid/slow) · Rhythm (regular/irregular) · Relation to effort · Onset/offset &amp; duration.</li><li><b>Causes:</b> Tachycardia, bradycardia, arrhythmia, neurosis/anxiety, valve stenosis, forcible contractions (anemia).</li></ul>',
       'اربطه بسؤال PT11 #8 (awareness of heart beats).'),

    _w('w24', 24, 'tier3', 'Symptoms of Congenital Heart Disease', 'تحديدات الشفوي #4',
       ['Written Bank #5'], '',
       '<ul><li>Underbuilt / failure to thrive · Repeated winter bronchitis · Easy fatigability</li><li><b>Squatting position</b> (increases systemic vascular resistance) · Cyanotic spells · Dyspnea</li></ul>',
       'خليه محفوظ كـ 6 كلمات مفتاحية.'),

    _w('w25', 25, 'tier3', 'Causes of Tachypnea & Shallow Breathing', 'تحديدات الشفوي #18–19',
       ['Written Bank #27/#28'], '',
       '<ul><li><b>Tachypnea:</b> Pneumonia, Pulmonary Embolism, Hysteria, Bronchial Asthma.</li><li><b>Shallow Breathing:</b> Painful conditions (pleurisy, rib fracture), Barbiturate poisoning (CNS depression), Pneumonia, Pulmonary Embolism.</li></ul>',
       'لاحظ إن Pneumonia وPE مشتركين في الاتنين.'),

    _w('w26', 26, 'tier3', 'Chest Deformities & Expectoration / Sputum Types', 'تحديدات الشست #4–5 · PT11 #24/#29–30',
       ['تحديدات Chest #4–5', 'PT11 #24/#29/#30'], '',
       '<ul><li><b>Deformities:</b> <b>Barrel</b> (COPD/emphysema, ↑ AP) · <b>Pigeon / Pectus carinatum</b> (protruding sternum) · <b>Funnel / Pectus excavatum</b> (depressed sternum) · Flat chest · Kyphoscoliosis · Rickety rosary.</li><li><b>Sputum:</b> <b>Yellow/green</b> = infection · <b>Rusty</b> = pneumonia · <b>Pink frothy</b> = pulmonary edema (LVF) · <b>Copious layered fetid</b> = bronchiectasis / lung abscess · <b>White viscid</b> = bronchial asthma.</li></ul>',
       '3 أسئلة MCQ في PT11 جم من الجزئية دي وحدها!'),

    _w('w27', 27, 'tier3', 'ICU Physical Therapy Complete (Mucociliary, Bagging/Lavage, Tubes & Cough Suppression)', 'تحديدات ICU #1–8',
       ['تحديدات ICU (8 pts)', 'PT10 #4/#5/#7'], '',
       '<ul><li><b>Mucociliary action:</b> Beating cilia propel mucus toward pharynx (impaired by smoking, high O2, dry air, ETT, infection).</li><li><b>Tubes in ICU:</b> Endotracheal tube (mechanical ventilation) · Tracheostomy · Oropharyngeal airway (unconscious patients ONLY) · Nasopharyngeal · Chest tube / underwater seal.</li><li><b>Bagging &amp; Lavage:</b> Manual hyperinflation (AMBU bag) ± sterile saline instillation to loosen thick secretions prior to suctioning.</li><li><b>Cough Suppression:</b> Voluntary (pain, fear, anxiety) vs Involuntary (<b>quadriplegia</b>, coma, neuromuscular weakness — PT10 #4!).</li><li><b>Modified PD:</b> Omit head-down Trendelenburg when unstable, ↑ ICP, GERD, or hemodynamic compromise.</li></ul>',
       'تغطي كل الـ 8 نقط بتوع تحديدات الـ ICU.'),

    _w('w28', 28, 'tier3', 'Chest Cases Quick Differentiation Table (Cases.pdf)', 'ملف Cases.pdf',
       ['Cases.pdf'], '',
       '''
       <table>
         <thead><tr><th>Finding</th><th>Pleural Effusion</th><th>COPD</th><th>Asthma</th><th>Lung Abscess</th></tr></thead>
         <tbody>
           <tr><td><b>Tracheal shift</b></td><td>Opposite side</td><td>Central</td><td>Central</td><td>Same side (later fibrosis)</td></tr>
           <tr><td><b>Percussion</b></td><td>Stony dull</td><td>Hyperresonant</td><td>Normal / hyperresonant</td><td>Dullness</td></tr>
           <tr><td><b>Breath sound</b></td><td>↓ / Absent</td><td>↓ vesicular, prolonged exp.</td><td>Wheezing (exp.)</td><td>Crepitations / bronchial</td></tr>
           <tr><td><b>TVF</b></td><td>Decreased</td><td>Decreased</td><td>Normal / ↓</td><td><b>Increased</b> (consolidation)</td></tr>
           <tr><td><b>VC / TLC / FEV1</b></td><td>↓ VC · ↓ TLC</td><td>↓ VC · <b>↑ TLC</b> · ↓ FEV1</td><td>Reversible ↓ FEV1</td><td>↓ VC · ↓ TLC</td></tr>
           <tr><td><b>Chest shape</b></td><td>Unilateral bulge</td><td>Barrel chest</td><td>Normal / hyperinflated</td><td>Localized flatness</td></tr>
         </tbody>
       </table>
       ''',
       'ملخص Cases.pdf كامل في جدول واحد — مهم جداً لأي Case أو سؤال مقارنة!'),
]


# =============================================================================
# 3. PREDICTED PT12 FINAL EXAM (50 MARKS: 30 MCQs + 5 WRITTEN SHORT NOTES)
# =============================================================================
PREDICTED_EXAM = {
    'mcq_uids': [
        # 7 ECG & Pacemakers (exact mirror of PT11's 7 ECG Qs!)
        'pt11_q14', 'pt11_q15', 'pt11_q16', 'pt11_q17', 'pt11_q18', 'pt11_q20', 'pt11_q23',
        # 7 Chest (volumes, symptoms, sputum, COPD)
        'pt11_q1', 'pt11_q2', 'pt11_q24', 'pt11_q25', 'pt11_q26', 'pt11_q27', 'pt11_q30',
        # 5 Cardio symptoms / Angina / Edema
        'pt11_q7', 'pt11_q8', 'pt11_q11', 'pt11_q13', 'pt11_q21',
        # 3 Open Heart & Incisions
        'pt11_q5', 'pt11_q6', 'pt11_q10',
        # 4 Rehab / Stress Test / Karvonen / BP Limits
        'pt11_q3', 'pt11_q4', 'pt10_q29', 'pt10_q26',
        # 1 ICU + 3 PT12 New-Book (Arterial & Venous)
        'pt10_q6', 'pt12_art_6ps', 'pt12_art_abi_norm', 'pt12_ven_dvt_ci',
    ],
    'written_ids': ['w1', 'w3', 'w7', 'w8', 'w18'],
}


# =============================================================================
# 4. DR. MAHMOUD LABIB'S OFFICIAL 61-POINT تحديدات CHECKLIST (PT9/PT10/PT11)
# =============================================================================
TUHDIDAT_61 = [
    ('Chest (11 نقطة)', [
        '1. Muscles of respiration',
        '2. Lung volumes & capacity',
        '3. Haemoptysis & haematemesis',
        '4. Expectorations',
        '5. Types of chest deformities (normal & abnormal)',
        '6. Clinical problems of asthma',
        '7. Clinical problems of COPD',
        '8. Restrictive lung diseases (من المحاضرة)',
        '9. Indication & contraindications of postural drainage',
        '10. Indication & contraindications of breathing exercises',
        '11. PT modalities to increase cough stimulation',
    ]),
    ('Cardio (6 نقط)', [
        '1. Exercise stress test indication & contraindications',
        '2. Protocols of stress test',
        '3. Chest pain: site, shape, factors ↑/↓, causes, referred pain',
        '4. Symptoms of myocardial ischemia',
        '5. Symptoms of systemic venous congestion',
        '6. Symptoms of pulmonary congestion',
    ]),
    ('ECG (8 نقط — مهم جداً)', [
        '1. Define P wave',
        '2. QT interval',
        '3. QRS complex',
        '4. P-QRS-T (One cardiac cycle)',
        '5. ST segment',
        '6. RR interval',
        '7. PR interval',
        '8. T wave',
    ]),
    ('ICU (8 نقط)', [
        '1. Mucociliary action',
        '2. Steps & complications of suction',
        '3. Percussion & vibration in ICU',
        '4. Bagging & lavage',
        '5. Types of tubes in ICU',
        '6. Steps & complications of cough',
        '7. Cough suppression (voluntary / involuntary)',
        '8. Modified postural drainage',
    ]),
    ('Cardiac Rehab (6 نقط)', [
        '1. Duration of every phase',
        '2. Aims of every phase',
        '3. Exercise intensity & prescription (Karvonen)',
        '4. Borg scale (مهم جداً)',
        '5. Outcomes of cardiac rehab',
        '6. Cardiac rehab day-by-day tables (Day 2 / 3 / 6)',
    ]),
    ('Oral / Written List (22 نقطة)', [
        '1. D.D. Cardiac asthma & Bronchial asthma',
        '2. Symptoms of low C.O.P.',
        '3. Palpitation',
        '4. Symptoms of congenital heart disease',
        '5. Definition: Orthopnea, PND',
        '6. Cardiac edema features',
        '7. Types of chest incision',
        '8. Mechanism of open heart surgery',
        '9. Clinical problems of pleural effusion',
        '10. Clinical problems of pneumonia & lung abscess',
        '11. Definition suppurative syndrome & examples',
        '12. Aetiology & pathogenesis of cardiac oedema',
        '13. Respiratory causes of dyspnea',
        '14. Physiology of cough',
        '15. DD of retrosternal pain',
        '16. Causes of edema in lower limb in chest case',
        '17. Respiratory causes of clubbing',
        '18. Causes of tachypnea',
        '19. Causes of shallow breathing',
        '20. Stable angina vs myocardial infarction',
        '21. Complications of open heart surgery',
        '22. Number & location of heart valves',
    ]),
]


# =============================================================================
# 5. CASES.PDF 4-DISEASE COMPARISON TABLE
# =============================================================================
CASES_TABLE = {
    'headers': ['Finding', 'Pleural Effusion', 'COPD', 'Asthma', 'Lung Abscess'],
    'rows': [
        ['Tracheal shift', 'Opposite side', 'Central', 'Central', 'Same side (later fibrosis)'],
        ['Percussion', 'Stony dull', 'Hyperresonant', 'Normal / hyperresonant', 'Dullness'],
        ['Breath sound', '↓ / Absent', '↓ vesicular, prolonged exp.', 'Expiratory wheeze', 'Crepitations / bronchial'],
        ['TVF', 'Decreased', 'Decreased', 'Normal / ↓', 'Increased (consolidation)'],
        ['VC / TLC / FEV1', '↓ VC · ↓ TLC', '↓ VC · ↑ TLC · ↓ FEV1', 'Reversible ↓ FEV1', '↓ VC · ↓ TLC'],
        ['Chest shape', 'Unilateral bulge', 'Barrel chest', 'Normal / hyperinflated', 'Localized flatness'],
    ],
}


# =============================================================================
# 6. 36 HIGH-SPEED 3D FLIP FLASHCARDS
# =============================================================================
FLASHCARDS = [
    ('f1', 'ECG & أرقام', 'P wave · QRS · T wave · QT · P–QRS–T؟', ['P = Atrial depol', 'QRS = Ventricular depol (0.06–0.10s)', 'T = Ventricular repol', 'QT = Vent. contraction + relaxation', 'P-QRS-T = One cardiac cycle'], 'PT11 كان فيها 7 أسئلة ECG!'),
    ('f2', 'ECG & أرقام', 'ST depression مقابل ST elevation؟', ['ST ↓ (≥1 mm) = Myocardial Ischemia (Angina)', 'ST ↑ (≥1 mm) = Myocardial Infarction (MI)'], 'اتكرروا الاتنين في PT10 وPT11.'),
    ('f3', 'ECG & أرقام', 'Normal Pacemaker firing rates؟', ['SA node = 60–100 bpm', 'AV node = 40–60 bpm', 'Ventricular (Purkinje) = 20–45 bpm'], 'فخ PT11 #23 بيعكس أرقام SA وAV!'),
    ('f4', 'ECG & أرقام', 'PR interval & RR interval & Heart Rate؟', ['PR = 0.12–0.20s (AV delay)', 'RR = Time between 2 beats', 'HR = 300 ÷ large boxes (or 1500 ÷ small)'], 'PT10 #44 كان فيه خطأ طالب (RR مش AV delay).'),
    ('f5', 'ECG & أرقام', 'مربعات ورقة الـ ECG؟', ['Small box = 0.04 s · 0.1 mV', 'Large box = 0.2 s · 0.5 mV', 'Standardization = 1 mV (10 small / 2 large)'], 'بتتكرر في النوتس والـ MCQ.'),
    ('f6', 'ECG & أرقام', 'مكان V1 وV4 وLead II؟', ['V1 = 4th ICS right of sternum', 'V4 = 5th ICS left MCL', 'Lead II = clearest P wave for rhythm'], 'PT10 #53 و#54.'),
    ('f7', 'Rehab & أرقام', 'Cardiac Rehab Day 2 · 3 · 6؟', ['Day 2 = Sitting', 'Day 3 = Walking 50 ft', 'Day 6 = Down stairs'], 'تأكيد مباشر من د. محمود لبيب في PT10.'),
    ('f8', 'Rehab & أرقام', 'معادلة Karvonen (مثال PT10: RHR 80, MHR 180, 60%)؟', ['Target HR = RHR + % × (MHR − RHR)', '80 + 0.60 × (180 − 80) = 140 bpm'], 'الإجابة في PT10 كانت D: None of the above.'),
    ('f9', 'Rehab & أرقام', 'حدود ضغط الدم لإيقاف التمرين (BP Termination)؟', ['Systole > 220 mmHg', 'Diastole > 110 mmHg', 'BP drop > 20 mmHg (or >10 w/ ischemia)'], 'PT10 #25 و#26!'),
    ('f10', 'Rehab & أرقام', 'مدة Phase I ونسبة العودة للعمل بعد MI؟', ['Phase I = 7–14 days (inpatient)', '75–80% return in 8–10 weeks', 'Rehab returns 40 days sooner'], 'أرقام د. لبيب في نوتس PT10.'),
    ('f11', 'Rehab & أرقام', 'Stress Test: Incremental vs Ramp؟', ['Incremental = Cardiac patients (q3 min)', 'Ramp = Athletes / CPET (q3 sec)', 'Constant = Fixed workload'], 'جم الاتنين ورا بعض في PT10 وPT11.'),
    ('f12', 'Rehab & أرقام', 'Bruce vs Mod Bruce vs Naughton؟', ['Bruce = big jumps (~2–3 METs)', 'Mod Bruce = adds 2 warm-up stages', 'Naughton = gentle (~1 MET/2 min, HF/MI)'], 'كتاب PT12 ص73.'),
    ('f13', 'Rehab & أرقام', 'Precaution: Upper vs Lower body & Isometric؟', ['Arm activity needs MORE O2/energy than leg', 'Avoid heavy isometric / Valsalva'], 'PT9 + PT10 #27 و#60.'),
    ('f14', 'Rehab & أرقام', 'Contraindications للـ Rehab (دخول)؟', ['Unstable angina · Decompensated CHF', 'Resting BP >200/100 (or 110) · Severe AS', '3° AV block · Acute myocarditis/PE/DVT'], 'اتكررت ريتن في PT10 وPT11!'),
    ('f15', 'Chest & أرقام', 'أحجام وسعات الرئة الأساسية؟', ['VC = TV + IRV + ERV', 'TLC = VC + RV', 'FRC = ERV + RV · IC = TV + IRV', 'RV cannot be measured by simple spirometry'], 'PT11 #25 و#27 + PT12 Mid.'),
    ('f16', 'Chest & أرقام', 'Diaphragm vs External intercostals؟', ['Diaphragm ↑ Vertical (75–80% insp.)', 'External intercostals ↑ AP & Transverse', 'MV 48–72h → diaphragm loses 70% ability'], 'PT11 #26 + نوتس PT10.'),
    ('f17', 'Chest & أرقام', 'ألوان البلغم (Sputum)؟', ['Yellow/green = Infection', 'Rusty = Pneumonia', 'Pink frothy = LVF / Pulmonary edema', 'White viscid = Asthma'], 'PT11 #29 و#30.'),
    ('f18', 'Chest & أرقام', 'Chest deformities؟', ['Barrel (COPD, ↑ AP)', 'Pigeon / Pectus carinatum (outward)', 'Funnel / Pectus excavatum (caved-in)'], 'PT11 #24 (مكتوبة Burrell).'),
    ('f19', 'Chest & أرقام', 'موانع الـ Postural Drainage؟', ['Pleural effusion & Pneumothorax', 'Active hemoptysis · ↑ ICP · unstable CV'], 'ملاحظة مهمة من د. لبيب.'),
    ('f20', 'Chest & أرقام', 'GOLD COPD & ABG؟', ['FEV1/FVC < 0.70 confirms COPD', 'GOLD 3 = 30–49% FEV1', 'Type II RF: PaO2 <60 + PaCO2 >50'], 'ميدتيرم PT12!'),
    ('f21', 'Cardio & جراحة', 'Left HF vs Right HF؟', ['Left HF → Pulmonary congestion (Orthopnea, PND, hemoptysis)', 'Right HF → Systemic congestion (RUQ, ascites, LL edema)'], 'PT11 #13 و#19 و#22 + PT10 #51.'),
    ('f22', 'Cardio & جراحة', 'Stable Angina vs MI؟', ['Angina: 10–15 min, relieved by rest/nitrates, ST ↓', 'MI: >20 min–6h, NOT relieved, ST ↑'], 'Red flag: >15 min → EMS.'),
    ('f23', 'Cardio & جراحة', 'مواقع الصمامات (Valves)؟', ['Right side = Tricuspid + Pulmonary (deoxygenated)', 'Left side = Mitral + Aortic (oxygenated)'], 'PT10 #13 و#40 و#45–46.'),
    ('f24', 'Cardio & جراحة', 'Open heart incisions؟', ['Median sternotomy = CABG / valve replacement', 'Posterolateral = Lung / esophagus', 'Anterolateral = minimally invasive valve'], 'PT11 #5 و#6 و#9 + PT10 #32.'),
    ('f25', 'Cardio & جراحة', 'Cardioplegic solution complication؟', ['Cold injury to Phrenic nerve', '→ Diaphragmatic paralysis'], 'PT11 #10 + PT10 #21.'),
    ('f26', 'Cardio & جراحة', 'Post-pulmonary pump dysfunction؟', ['Occurs in Open Heart Surgery (CPB machine)'], 'PT11 #12.'),
    ('f27', 'Cardio & جراحة', 'Cardiac edema features؟', ['Bilateral, symmetrical, pitting, dependent', '↑ evening, ↓ with leg elevation'], 'تعديل PT10 #18!'),
    ('f28', 'ICU & تصحيحات', 'أخطر مضاعفة للـ Suction؟', ['Bradycardia + Hypotension (vagal stimulation)', 'Limit suction ≤10–15 sec + pre-O2'], 'PT10 #6.'),
    ('f29', 'ICU & تصحيحات', 'Oropharyngeal tube vs Endotracheal tube؟', ['Oropharyngeal = Unconscious ONLY', 'Endotracheal = Mechanical ventilation'], 'PT10 #5 و#7.'),
    ('f30', 'ICU & تصحيحات', 'Voluntary vs Involuntary cough suppression؟', ['Voluntary = Pain, fear, anxiety', 'Involuntary = Quadriplegia / coma'], 'PT10 #4.'),
    ('f31', 'Vascular PT12', 'الـ 6 Ps للانسداد الشرياني الحاد؟', ['Pain, Pallor, Pulselessness', 'Paresthesia, Paralysis, Poikilothermia'], 'كتاب PT12 ص83 — طوارئ!'),
    ('f32', 'Vascular PT12', 'Fontaine Stages للـ PAD؟', ['I: Asymptomatic · IIa: >200m · IIb: <200m', 'III: Rest pain · IV: Ulcer/gangrene'], 'كتاب PT12 ص84.'),
    ('f33', 'Vascular PT12', 'قيم الـ ABI الكاملة؟', ['>1.30 Calcified · 1.00–1.30 Normal', '0.91–0.99 Borderline · 0.41–0.90 Mild–Mod', '0.00–0.40 Severe/Critical'], 'كتاب PT12 ص87.'),
    ('f34', 'Vascular PT12', 'البرنامج الذهبي للـ PAD (Treadmill)؟', ['Walk to 3–4/4 pain, rest, resume', '3×/wk (30–60 min) for ≥12 weeks'], 'كتاب PT12 ص89.'),
    ('f35', 'Vascular PT12', 'Perthes vs Trendelenburg vs Homan’s؟', ['Perthes = Deep venous patency (walk w/ tourniquet)', 'Trendelenburg = Superficial vs deep valves', 'Homan’s = calf pain (low specificity)'], 'كتاب PT12 ص94.'),
    ('f36', 'Vascular PT12', 'CVI Compression & Acute DVT rule؟', ['Compression stockings: 18–40 mmHg (check ABPI!)', 'Acute DVT: NO compression/massage/vigorous ex!'], 'كتاب PT12 ص95–96.'),
]
