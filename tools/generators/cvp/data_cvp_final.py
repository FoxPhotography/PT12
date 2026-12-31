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


def _m(phrase, items, label=''):
    return {
        'label': label.strip(),
        'phrase': phrase.strip(),
        'items': [{'ar': ar.strip(), 'en': en.strip()} for ar, en in items],
    }


def _w(wid, rank, tier, title, past_tag, tags, mnemonics, html, tip, in_pt12_book=False, in_past_written=False):
    m_list = list(mnemonics) if isinstance(mnemonics, (list, tuple)) else []
    return {
        'id': wid,
        'rank': rank,
        'tier': tier,  # 'tier1' | 'tier2' | 'tier3'
        'title': title,
        'past_tag': past_tag,
        'tags': list(tags),
        'mnemonics': m_list,
        'mnemonic': ' | '.join(m['phrase'] for m in m_list),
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
       [
           _m('بلاش تنزل سباق، ماجد ده أصلاً اتعور', [
               ('ب', 'BP >200/100 (or 110) / drop >20'),
               ('ت', 'Thrombophlebitis / recent Embolism (DVT/PE)'),
               ('س', 'Sinus tachycardia >120 & ST shift >3 mm'),
               ('م', 'Myocarditis / Pericarditis & Acute MI (<2d)'),
               ('د', 'Decompensated CHF & uncontrolled Diabetes'),
               ('أ', 'Unstable angina, Aortic stenosis, Arrhythmia & 3° AV block'),
               ('ا', 'Orthopedic / physical limitations'),
           ]),
       ],
       '''
       <p><b>Entry CI (Bank #31):</b> Unstable angina · Decompensated CHF · Resting BP <b>&gt;200/100</b> (Stress: <b>&gt;200/110</b>) · Orthostatic drop <b>&gt;20 mmHg</b> · Mod–severe AS · Arrhythmias · Sinus tachy <b>&gt;120 bpm</b> · <b>3° AV block</b> · Active myocarditis/pericarditis · ST shift <b>&gt;3 mm</b> · Recent PE/DVT · Uncontrolled DM · Orthopedic limits.</p>
       <p><b>Stress Test Absolute (Book p.71):</b> Acute MI (&lt;2d), unstable angina, uncontrolled arrhythmia, symptomatic severe AS, decompensated HF, acute PE/DVT, myocarditis/pericarditis, aortic dissection.</p>
       <p><b>Stress Test Relative:</b> Left main stenosis, mod–severe AS, high-degree AV block, HCM, recent stroke/TIA, resting HTN &gt;200/110, uncorrected anemia/electrolytes/thyrotoxicosis.</p>
       ''',
       'أعلى سؤال احتمال يتكرر للمرة التالتة على التوالي — جه في PT10 وجه في PT11 وموجود نصاً في كتاب PT12 ص71!',
       in_pt12_book=True, in_past_written=True),

    _w('w2', 2, 'tier1',
       'Criteria for Terminating an Exercise Session (Inpatient & Stress Test Stop Criteria)',
       'بنك الريتن #30 · كتاب PT12 ص75–76',
       ['Written Bank #30', 'PT12 Book p.75–76', 'PT10 MCQ #25/#26/#61'],
       [
           _m('فادي بطّل سباق، أصله داخ إمبارح', [
               ('ف', 'Fatigue (patient fatigue / request)'),
               ('ب', 'BP (>220/110 or drop >20) & Bradycardia (HR drop >10)'),
               ('س', 'ST shift (>3 mm / ↑ ≥1 mm) & Sustained VT / LBBB'),
               ('أ', 'Angina onset & 2°/3° AV block'),
               ('د', 'Dizziness, Dyspnea, Confusion, Cyanosis, Nausea'),
               ('إ', 'Equipment / monitoring failure'),
           ]),
       ],
       '''
       <p><b>Inpatient Stop (Bank #30):</b> Fatigue · Equipment failure · Symptoms (dizziness, confusion, cyanosis, dyspnea, nausea, angina) · ECG (ST <b>&gt;3 mm</b>, VT, new LBBB, <b>2°/3° AV block</b>) · BP drop <b>&gt;20</b> or rise <b>&gt;220/110 mmHg</b> · HR drop <b>&gt;10 bpm</b>.</p>
       <p><b>Stress Test Absolute Stop (p.75):</b> SBP drop <b>&gt;10 mmHg</b> + ischemia · mod–severe angina · CNS symptoms (ataxia/near-syncope) · cyanosis/pallor · sustained VT · ST ↑ <b>≥1 mm</b> · monitoring failure · patient request.</p>
       ''',
       'اربطه بسؤال PT10 #25 (Diastole >110) و#26 (Systole >220) عشان تضمن الاتنين ريتن وMCQ.',
       in_pt12_book=True, in_past_written=False),

    _w('w3', 3, 'tier1',
       'Clinical Problems & Physical Therapy Management of COPD',
       'PT10 · PT11 (سنتين ورا بعض)',
       ['PT10 Written #2', 'PT11 Written #2', 'تحديدات #7', 'Written Bank #16'],
       [
           _m('كريم دايماً واقف في أول بلكونة', [
               ('ك', 'Cough (chronic productive) & Chest tightness'),
               ('د', 'Dyspnea (progressive)'),
               ('و', 'Wheezing & Weight loss'),
               ('ف', 'Frequent infections & Fatigue'),
               ('أ', 'Ankle swelling (Cor pulmonale)'),
               ('ب', 'Barrel chest (↓ VC/FEV1, ↑ RV/TLC)'),
           ], label='المشاكل الإكلينيكية'),
           _m('أحمد دايماً بيصحى هادي رايق', [
               ('أ', 'Aerobic graded training (walking/cycling)'),
               ('د', 'Diaphragmatic & lower costal breathing'),
               ('ب', 'Pursed-lip breathing & Postural drainage / Percussion'),
               ('هـ', 'Huffing (FET) & controlled cough'),
               ('ر', 'Relaxation positions (forward lean) & energy conservation'),
           ], label='العلاج الطبيعي'),
       ],
       '''
       <p><b>Problems:</b> Progressive dyspnea · Chronic productive cough · Wheezing · Chest tightness · Recurrent infections · Fatigue &amp; weight loss · Ankle swelling (Cor pulmonale) · <b>Barrel chest</b> (↓ VC, <b>FEV1/FVC &lt;0.70</b>, ↑ RV &amp; TLC).</p>
       <p><b>Causes (PT10):</b> Smoking (main), occupational dust/pollution, α1-antitrypsin deficiency, recurrent childhood infections.</p>
       <p><b>PT (NO drugs):</b> Pursed-lip &amp; diaphragmatic breathing · Postural drainage + percussion/vibration + huffing/FET · Graded aerobic training · Forward-lean relaxation &amp; pacing.</p>
       ''',
       'جه في PT10 (أسباب وعلاج طبيعي) وجه في PT11 (مشاكل إكلينيكية) — لو طلب علاج افتكر إن الأدوية ملغية من د. لبيب!',
       in_pt12_book=False, in_past_written=True),

    _w('w4', 4, 'tier1',
       'Clinical Problems & Physical Therapy Management of Bronchial Asthma',
       'PT11 Written #1',
       ['PT11 Written #1', 'تحديدات #6', 'Written Bank #15'],
       [
           _m('سامي كح شوية وقت نومه', [
               ('س', 'Shortness of breath (expiratory dyspnea)'),
               ('ك', 'Cough (dry → viscid sputum at end)'),
               ('ش', 'Chest tightness or pain'),
               ('و', 'Wheezing (expiratory)'),
               ('ن', 'Nighttime / early-morning symptoms (viruses, allergens, cold, ex.)'),
           ]),
       ],
       '''
       <p><b>Problems (PT11 #1):</b> Expiratory dyspnea · Chest tightness/pain · Expiratory wheezing · Dry cough → viscid/mucoid sputum at end · Nocturnal/early-morning worsening (viruses, allergens, cold, exercise).</p>
       <p><b>PT (between attacks):</b> Forward-lean relaxation &amp; panic control · Pursed-lip &amp; diaphragmatic breathing · Secretion clearance ONLY if present · Graded aerobic conditioning (with warm-up &amp; avoiding triggers).</p>
       ''',
       'جه في PT11 بالنص كسؤال 1 في الريتن — خليه قصير وواضح ومقسم نقط.',
       in_pt12_book=False, in_past_written=True),

    _w('w5', 5, 'tier1',
       'Clinical Problems of Pleural Effusion (+ Key PT Precaution)',
       'PT11 Written #3',
       ['PT11 Written #3', 'تحديدات الشفوي #9', 'Written Bank #17'],
       [
           _m('دكتور باسم كشف في أوضته', [
               ('د', 'Dyspnea (proportional to fluid)'),
               ('ب', 'Pleuritic chest pain (sharp, worse w/ cough/insp.)'),
               ('ك', 'Cough (dry, non-productive)'),
               ('ف', 'Fever (exudative/infective)'),
               ('أ', 'Unilateral chest bulging & Opposite tracheal shift'),
           ]),
       ],
       '''
       <p><b>Problems (PT11 #3):</b> (1) Pleuritic chest pain · (2) Dyspnea · (3) Dry non-productive cough · (4) Fever · (5) Unilateral chest bulging (stony dullness, ↓ breath sounds, ↓ TVF, <b>trachea shifted to OPPOSITE side</b>).</p>
       <p><b>PT Precaution:</b> Postural Drainage is <b>CONTRAINDICATED</b> (fluid is outside airways — drained via chest tube/aspiration).</p>
       ''',
       'ملاحظة الـ OPPOSITE tracheal shift وكون الـ PD ممنوع فيها بتتكرر كتير في أسئلة د. لبيب.',
       in_pt12_book=False, in_past_written=True),

    _w('w6', 6, 'tier1',
       'Clinical Problems of Pneumonia & Lung Abscess (+ Suppurative Syndrome)',
       'PT11 Written #4',
       ['PT11 Written #4', 'تحديدات الشفوي #10–11', 'Written Bank #18–19'],
       [
           _m('كريم دايماً بينام في أوضة نضيفة', [
               ('ك', 'Cough & sputum (Rusty in pneumonia / copious fetid in abscess)'),
               ('د', 'Dyspnea'),
               ('ب', 'Pleuritic chest pain'),
               ('ف', 'Fever & rigors (39–40°C) & Fatigue'),
               ('أ', 'Anemia & weight loss (chronic toxemia)'),
               ('ن', 'Night sweats'),
           ], label='المشاكل الإكلينيكية'),
           _m('باسم لبس بدلة ميري', [
               ('ب', 'Pneumonia (suppurative)'),
               ('ل', 'Lung abscess'),
               ('ب', 'Bronchiectasis (saccular)'),
               ('م', 'Mucoviscidosis (cystic fibrosis)'),
           ], label='أمثلة الـ SLS'),
       ],
       '''
       <p><b>Problems (PT11 #4):</b> High fever &amp; rigors (39–40°C) · Night sweats · Cough (<b>rusty sputum</b> in pneumonia; copious fetid postural sputum in abscess) · Dyspnea · Pleuritic chest pain · Weight loss, fatigue &amp; anemia.</p>
       <p><b>Suppurative Lung Syndrome (SLS):</b> Destructive lung/bronchial infection with pus formation — <b>Examples:</b> Suppurative pneumonia, lung abscess, saccular bronchiectasis, mucoviscidosis (CF).</p>
       ''',
       'اربط بين Rusty sputum (جه في PT10 وPT11 MCQ) وبين SLS عشان تلم كل أسئلة الـ supuration سوا.',
       in_pt12_book=False, in_past_written=True),

    _w('w7', 7, 'tier1',
       'Stable Angina vs. Myocardial Infarction (+ First Aid & Exercise Precautions)',
       'كتاب PT12 ص51–58 · بنك #29',
       ['Written Bank #29', 'تحديدات الشفوي #20', 'PT12 Book p.55–58'],
       [
           _m('أحمد سافر دبي رايح إيطاليا', [
               ('أ', 'Occlusion (Partial vs Complete)'),
               ('س', 'Site & radiation (Retrosternal → L shoulder/jaw/medial arm)'),
               ('د', 'Duration (10–15 min vs >20 min–6 hrs)'),
               ('ر', 'Relief (Rest & nitrates vs NOT relieved)'),
               ('إ', 'ECG (ST ↓ vs ST ↑ + Q wave)'),
           ], label='المقارنة'),
           _m('كريم نام لحد ساعة أربعة', [
               ('ك', 'Call EMS if pain >15 min'),
               ('ن', 'Nitroglycerin sublingual (q5 min × 3)'),
               ('ل', 'Loosen tight clothes'),
               ('س', 'Stop activity & sit/lie comfortably'),
               ('أ', 'Aspirin chew 300 mg'),
           ], label='الإسعاف الأولي'),
       ],
       '''
       <div class="tbl-wrap"><table>
         <thead><tr><th>Feature</th><th>Stable Angina</th><th>Myocardial Infarction (MI)</th></tr></thead>
         <tbody>
           <tr><td><b>Occlusion</b></td><td>Partial stenosis</td><td>Complete occlusion</td></tr>
           <tr><td><b>Site / Radiation</b></td><td colspan="2">Retrosternal compressive → L shoulder, jaw, medial L arm, little finger</td></tr>
           <tr><td><b>Duration</b></td><td>10–15 min</td><td>&gt;20 min (up to 6 hrs)</td></tr>
           <tr><td><b>Relief</b></td><td>Rest &amp; nitrates</td><td>NOT relieved (urgent EMS/PCI)</td></tr>
           <tr><td><b>ECG</b></td><td><b>ST ↓</b> / T inv. ("W")</td><td><b>ST ↑</b> → Q waves ("M")</td></tr>
         </tbody>
       </table></div>
       <p><b>First Aid:</b> Stop &amp; sit · Loosen clothes · SL nitro (q5 min ×3) · Chew aspirin 300 mg · EMS if <b>&gt;15 min</b>.</p>
       <p><b>Ex. Precaution:</b> Avoid extreme temps, heavy meals, isometric/Valsalva.</p>
       ''',
       'تحديد أساسي موجود نصاً في كتاب PT12 الجديد + جه منه سؤالين في PT11 MCQ.',
       in_pt12_book=True, in_past_written=False),

    _w('w8', 8, 'tier1',
       'Cardiac Rehabilitation Phases (I–III), Day 2/3/6 Milestones, Intensity & Outcomes',
       'تحديدات 6 نقاط · PT10 · كتاب PT12',
       ['تحديدات Cardiac Rehab (6 pts)', 'PT10 #29/#30/#31/#37/#65', 'PT12 Book p.58–60'],
       [
           _m('كريم سافر مصر بدري في إجازته', [
               ('ك', 'Karvonen: RHR + % × (MHR − RHR)'),
               ('س', 'Supervised Outpatient Phase II (6–12 wks, ECG telemetry)'),
               ('م', 'Maintenance Phase III (lifelong · 75–80% RTW, 40d sooner)'),
               ('ب', 'Borg RPE scale (6–20)'),
               ('ف', 'Functional capacity ↑ (METs) & ↓ LDL / mortality'),
               ('إ', 'Inpatient Phase I (7–14d · Day 2 Sit · 3 Walk 50ft · 6 Stairs)'),
           ]),
       ],
       '''
       <div class="tbl-wrap"><table>
         <thead><tr><th>Phase</th><th>Setting / Duration</th><th>Key Aims &amp; Milestones</th></tr></thead>
         <tbody>
           <tr><td><b>Phase I</b></td><td>Inpatient (<b>7–14d</b>)</td><td>Early mobilization, breathing/ROM · <b>Day 2</b> sit · <b>Day 3</b> walk 50 ft · <b>Day 6</b> stairs</td></tr>
           <tr><td><b>Phase II</b></td><td>Outpatient (6–12 wks)</td><td>Monitored aerobic (warm-up/training/cool-down), ECG telemetry, light resistance (no Valsalva)</td></tr>
           <tr><td><b>Phase III</b></td><td>Maintenance (lifelong)</td><td>Independent exercise, risk control · <b>75–80%</b> RTW 8–10 wks (<b>40d sooner</b>)</td></tr>
         </tbody>
       </table></div>
       <p><b>Karvonen:</b> <code>RHR + % × (MHR − RHR)</code> (PT10: 80 + 0.6×100 = <b>140 bpm</b>) · <b>Borg RPE:</b> 6–20 (esp. beta-blockers).</p>
       <p><b>Outcomes:</b> ↑ METs · ↓ LDL/cholesterol · ↓ mortality/readmission · faster return to work.</p>
       ''',
       'أهم جزء بييجي عليه مسائل وحفظ أرقام (Day 2/3/6 · 7–14 يوم · 40 يوم بدري · Karvonen).',
       in_pt12_book=True, in_past_written=False),

    _w('w9', 9, 'tier1',
       'Exercise Stress Test — Indications & Protocols (Treadmill, Cycle & 6MWT)',
       'تحديدات · كتاب PT12 ص69–74',
       ['تحديدات Cardio #1–2', 'PT12 Book p.69–74', 'PT11 #3–4', 'Written Bank #10–11'],
       [
           _m('دكتور باسم فاهم', [
               ('د', 'Diagnostic (uncertain chest pain / CAD / arrhythmias)'),
               ('ب', 'Prognostic / Risk stratification (post-MI/CABG, pre-rehab)'),
               ('ف', 'Functional (peak METs/VO2, target HR, RTW)'),
           ], label='الدواعي (Indications)'),
           _m('كريم سافر بدري، نزل مطار إسكندرية رايق', [
               ('ك', 'Constant (fixed workload)'),
               ('س', 'Six-Minute Walk Test (6MWT — submaximal)'),
               ('ب', 'Bruce (3-min, heavy 2–3 MET jumps)'),
               ('ن', 'Naughton (2-min, gentle ~1 MET — HF/MI)'),
               ('م', 'Modified Bruce (+2 warm-up stages 0% & 5%)'),
               ('إ', 'Incremental (cardiac patients, q3 min)'),
               ('ر', 'Ramping (athletes / CPET, q3 sec)'),
           ], label='البروتوكولات'),
       ],
       '''
       <p><b>Indications (Book pp.69–70):</b> <b>Diagnostic</b> (CAD, exercise arrhythmias/HTN) · <b>Prognostic</b> (post-MI/PCI/CABG, pre-rehab) · <b>Functional</b> (VO2peak/METs, target HR, RTW).</p>
       <p><b>Protocols:</b> <b>Incremental</b> (cardiac, ↑ q3 min) · <b>Ramp</b> (athletes, ↑ q3 sec) · <b>Constant</b> (fixed) · <b>Bruce</b> (3-min, 2–3 METs, hard) · <b>Mod Bruce</b> (+2 warm-up stages) · <b>Naughton</b> (2-min, 1 MET, HF/MI) · <b>6MWT</b> (6-min flat corridor).</p>
       ''',
       'جه منها سؤالين في PT11 وسؤالين في PT10 — ومشروحة بتوسع في كتاب PT12 ص69–74.',
       in_pt12_book=True, in_past_written=False),

    _w('w10', 10, 'tier1',
       'ECG Waves, Intervals, Paper Grid & Clinical Relevance in Cardiac Rehab',
       'تحديدات 8 نقاط · 7 أسئلة PT11',
       ['تحديدات ECG (8 pts)', 'PT12 Book p.61–65', 'PT11 #14–20 & #23'],
       [
           _m('باسم بعت كلام، سافر تايلاند قبل رمضان', [
               ('ب', 'P wave (Atrial depol/contraction)'),
               ('ب', 'PR interval (AV delay, 0.12–0.20s)'),
               ('ك', 'QRS complex (Ventricular depol, 0.06–0.10s)'),
               ('س', 'ST segment (↓ ≥1mm Ischemia · ↑ ≥1mm MI)'),
               ('ت', 'T wave (Ventricular repol/relaxation)'),
               ('ق', 'QT interval (Total ventricular contraction + relaxation)'),
               ('ر', 'RR interval (2 beats · HR = 300 ÷ large boxes)'),
           ]),
       ],
       '''
       <div class="tbl-wrap"><table>
         <thead><tr><th>Component</th><th>Meaning</th><th>Key Value / Trap</th></tr></thead>
         <tbody>
           <tr><td><b>P wave</b></td><td>Atrial depol (contraction)</td><td>Clearest in Lead II</td></tr>
           <tr><td><b>PR interval</b></td><td>AV conduction delay</td><td><b>0.12–0.20s</b> · prolonged = Heart block</td></tr>
           <tr><td><b>QRS</b></td><td>Ventricular depol (contraction)</td><td><b>0.06–0.10s</b> · wide = BBB / PVC</td></tr>
           <tr><td><b>ST segment</b></td><td>Plateau (early repol)</td><td><b>↓ ≥1 mm</b> Ischemia · <b>↑ ≥1 mm</b> MI</td></tr>
           <tr><td><b>T wave</b></td><td>Ventricular repol (relaxation)</td><td>Inverted = ischemia</td></tr>
           <tr><td><b>QT interval</b></td><td>Vent. contraction + relaxation</td><td>Varies w/ HR (QTc)</td></tr>
           <tr><td><b>RR interval</b></td><td>Time between 2 beats</td><td>HR = <b>300 ÷ large boxes</b> (1500 ÷ small)</td></tr>
           <tr><td><b>P–QRS–T</b></td><td>One cardiac cycle</td><td>NOT QT interval!</td></tr>
         </tbody>
       </table></div>
       <p><b>Pacemakers:</b> SA <b>60–100</b> · AV <b>40–60</b> · Ventricular <b>20–45 bpm</b> | <b>Paper/Leads:</b> Small 0.04s/0.1mV · Large 0.2s/0.5mV · V1 4th ICS R · V4 5th ICS L MCL.</p>
       ''',
       'محاضرة الـ ECG عليها لوحدها 7 أسئلة MCQ في PT11 و8 نقط كاملة في تحديدات د. لبيب!',
       in_pt12_book=True, in_past_written=False),

    # ---- TIER 2: HIGHLY PROBABLE (#11–#22) ----
    _w('w11', 11, 'tier2',
       'Differential Diagnosis: Cardiac Asthma vs. Bronchial Asthma',
       'تحديدات الشفوي #1 · بنك #1',
       ['Written Bank #1', 'تحديدات الشفوي #1'],
       [
           _m('كريم أخد دواء سحري هدى معدته', [
               ('ك', 'Cause (LVF congestion vs Allergic bronchospasm)'),
               ('أ', 'Age & Time (Old, nocturnal ~1h vs Young, early morning)'),
               ('د', 'Duration & Dyspnea (Minutes/Inspiratory vs Hours/Expiratory)'),
               ('س', 'Sputum & Picture (Frothy pink vs Wheeze + dry→viscid)'),
               ('هـ', 'Heart findings (LVF, gallop, MI vs Normal)'),
               ('م', 'Medication (Morphine DOC vs Salbutamol/Adrenaline DOC)'),
           ]),
       ],
       '''
       <div class="tbl-wrap"><table>
         <thead><tr><th>Feature</th><th>Cardiac Asthma</th><th>Bronchial Asthma</th></tr></thead>
         <tbody>
           <tr><td><b>Cause</b></td><td>Pulm. congestion (LVF / MS)</td><td>Allergic bronchospasm</td></tr>
           <tr><td><b>Age / Time</b></td><td>Old · Nocturnal (~1h sleep)</td><td>Young · Early morning</td></tr>
           <tr><td><b>Duration / Type</b></td><td>Minutes · <b>Inspiratory</b></td><td>Hours · <b>Expiratory</b></td></tr>
           <tr><td><b>Sputum</b></td><td>Frothy blood-tinged, cyanosis</td><td>Wheeze · dry → viscid</td></tr>
           <tr><td><b>Heart</b></td><td>LVF, gallop, MI</td><td>Normal (may have RVE/COPD)</td></tr>
           <tr><td><b>Drugs</b></td><td><b>Morphine DOC</b> · Adrenaline CI</td><td><b>Salbutamol/Adren. DOC</b> · Morphine CI</td></tr>
         </tbody>
       </table></div>
       ''',
       'جدول مقارنة كلاسيكي رقم 1 في بنك الريتن (ملحوظة: احفظ الجدول عشان تفهم الفرق الإكلينيكي حتى لو الأدوية ملغية).'),

    _w('w12', 12, 'tier2',
       'Pulmonary Congestion vs. Systemic Venous Congestion vs. Low Cardiac Output',
       'تحديدات الكارديو #5–6 والشفوي #2/#5',
       ['Written Bank #2/#3/#6', 'PT11 #11/#13/#19/#22'],
       [
           _m('كريم دخل أوضة بابا هادي', [
               ('ك', 'Cough'),
               ('د', 'Dyspnea'),
               ('أ', 'Orthopnea (worse flat)'),
               ('ب', 'PND (~2h after sleep + frothy sputum)'),
               ('هـ', 'Hemoptysis (& pulmonary edema)'),
           ], label='احتقان الرئة — Left HF'),
           _m('رامي جاب لبس أبيض إمبارح بالليل', [
               ('ر', 'Renal (day oliguria, night polyuria)'),
               ('ج', 'GIT (anorexia, N/V, dyspepsia)'),
               ('ل', 'Liver (RUQ pain, enlarged tender)'),
               ('أ', 'Ascites (after edema; precox in tricuspid)'),
               ('إ', 'Edema (bilateral pitting LL)'),
               ('ب', 'Brain (insomnia, irritability)'),
           ], label='احتقان الأوردة — Right HF'),
           _m('كريم جاب ساندوتش برجر هايل', [
               ('ك', 'Kidney (oliguria)'),
               ('ج', 'GIT (distention, constipation)'),
               ('س', 'Skin (pallor, cold, peripheral cyanosis)'),
               ('ب', 'Brain (headache, dizziness, syncope)'),
               ('هـ', 'Heart (angina, claudication)'),
           ], label='Low C.O.P.'),
       ],
       '''
       <ul>
         <li><b>Pulmonary Congestion (Left HF):</b> Dyspnea · <b>Orthopnea</b> (flat) · <b>PND</b> (~2h sleep + frothy sputum) · cough · hemoptysis · edema.</li>
         <li><b>Systemic Congestion (Right HF):</b> Liver (RUQ tender) · GIT (anorexia/N/V) · Brain (insomnia) · Bilateral pitting LL edema · Ascites (<i>precox</i> in tricuspid) · Renal (day oliguria / night polyuria).</li>
         <li><b>Low C.O.P.:</b> Brain (dizziness/syncope) · Heart (angina/claudication) · Kidney (oliguria) · GIT (constipation) · Skin (cold, pallor, cyanosis).</li>
       </ul>
       ''',
       'التلاتة دول هما أساس أسئلة الـ HF والـ Symptoms في PT10 وPT11.'),

    _w('w13', 13, 'tier2',
       'Cardiac Edema — Features, Aetiology & Pathogenesis',
       'تحديدات الشفوي #6 و#12 · PT9',
       ['Written Bank #7/#20', 'PT9 Recall', 'PT10 #18/#20'],
       [
           _m('سالم لبس بدلة بيضا دافية إمبارح', [
               ('س', 'Symmetrical'),
               ('ل', 'Leg elevation decreases it'),
               ('ب', 'Bilateral'),
               ('ب', 'Pitting'),
               ('د', 'Dependent / gravitational'),
               ('إ', 'Evening (increases late in day)'),
           ], label='المواصفات'),
           _m('رامي لبس كوتشي بني', [
               ('ر', 'Right Heart Failure (most common)'),
               ('ل', 'Low Cardiac Output'),
               ('ك', 'Coronary ostial stenosis'),
               ('ب', 'Pericardial disease (effusion / constrictive)'),
           ], label='الأسباب'),
       ],
       '''
       <p><b>Features (6):</b> Bilateral · Symmetrical · Pitting · Dependent · ↑ evening · <b>↓ with leg elevation</b> (CHF sign).</p>
       <p><b>Aetiology (4):</b> Right HF (main) · Pericardial disease (effusion/constrictive) · Low COP · Coronary ostial stenosis.</p>
       ''',
       'اتكرر سؤال تقليل الـ cardiac edema بالـ elevation في PT10 #18!'),

    _w('w14', 14, 'tier2',
       'Types of Chest Incisions/Scars, Open Heart Mechanism & Complications',
       'تحديدات الشفوي #7/#8/#21 · PT11 #5–6/#9–10/#12',
       ['Written Bank #8/#9', 'PT11 #5/#6/#9/#10/#12', 'PT9 Recall'],
       [
           _m('إبراهيم لقى محفظة أحمد بين أوراقه', [
               ('إ', 'Infraclavicular (Pacemaker / ICD)'),
               ('ل', 'Left mid-axillary (S-ICD)'),
               ('م', 'Midline sternotomy (CABG / Valves)'),
               ('أ', 'Anterolateral 4th/5th ICS (minimally invasive valve)'),
               ('ب', 'Posterolateral thoracotomy (Lung / esophagus)'),
               ('أ', 'Axillary (Sympathectomy / 1st rib)'),
           ], label='الجروح والفتحات'),
           _m('كريم دايماً بيصحى ساعة أربعة', [
               ('ك', 'Chest infection'),
               ('د', 'Diaphragmatic paralysis (Cardioplegic → phrenic)'),
               ('ب', 'Post-pulmonary pump dysfunction & Pleural effusion'),
               ('س', 'Sternotomy pain / instability'),
               ('أ', 'Atelectasis & Arrhythmias'),
           ], label='مضاعفات القلب المفتوح'),
       ],
       '''
       <div class="tbl-wrap"><table>
         <thead><tr><th>Incision / Scar</th><th>Procedure</th></tr></thead>
         <tbody>
           <tr><td><b>Midline sternotomy</b></td><td>CABG, valve replacement (open heart)</td></tr>
           <tr><td><b>Posterolateral</b></td><td>Lung, esophagus, post. mediastinum</td></tr>
           <tr><td><b>Anterolateral (4th/5th ICS)</b></td><td>Minimally invasive valve</td></tr>
           <tr><td><b>Infraclavicular</b></td><td>Pacemaker / ICD</td></tr>
           <tr><td><b>Axillary</b></td><td>Sympathectomy, 1st rib resection</td></tr>
           <tr><td><b>Left mid-axillary</b></td><td>Subcutaneous ICD (S-ICD)</td></tr>
         </tbody>
       </table></div>
       <p><b>Complications:</b> <b>Post-pulmonary pump dysfunction</b> (CPB) · <b>Cardioplegic</b> → phrenic → diaphragmatic paralysis · Atelectasis · Chest infection · Sternotomy pain · Arrhythmias · Pleural effusion.</p>
       ''',
       'القلب المفتوح والجروح جه منها 5 أسئلة MCQ في PT11!'),

    _w('w15', 15, 'tier2',
       'Lung Volumes, Capacities & Muscles of Respiration',
       'تحديدات الشست #1–2 · PT11 #25–27',
       ['Written Bank #13/#14', 'PT11 #25/#26/#27', 'PT12 Mid #4–5/#11–12'],
       [
           _m('رامي أكل تفاح إمبارح', [
               ('ر', 'RV (remains after max exp.; NOT by simple spirometry)'),
               ('أ', 'ERV (max exp. after normal exp.)'),
               ('ت', 'TV (normal breath)'),
               ('إ', 'IRV (max insp. after normal insp.)'),
           ], label='الأحجام (4 Volumes)'),
           _m('فادي فتح توكيل إلكترونيات', [
               ('ف', 'FRC = ERV + RV'),
               ('ف', 'VC = TV + IRV + ERV'),
               ('ت', 'TLC = VC + RV'),
               ('إ', 'IC = TV + IRV'),
           ], label='السعات (4 Capacities)'),
           _m('سالم لبس بدلة دكتور إسلام أخيراً', [
               ('س', 'SCM, Scalenes & Serratus anterior'),
               ('ل', 'Latissimus dorsi'),
               ('ب', 'Pectoralis major & minor'),
               ('د', 'Diaphragm (primary, 75–80%, ↑ vertical)'),
               ('إ', 'External intercostals (primary, ↑ AP & transverse)'),
               ('أ', 'Upper trapezius'),
           ], label='عضلات التنفس'),
       ],
       '''
       <p><b>Volumes / Capacities:</b> TV, IRV, ERV, <b>RV</b> (unmeasurable by simple spirometry) · IC=TV+IRV · FRC=ERV+RV · VC=TV+IRV+ERV · <b>TLC=VC+RV</b>.</p>
       <p><b>Patterns:</b> Obstructive (<b>FEV1/FVC &lt;0.70</b>, ↓ VC, ↑ RV/TLC) · Restrictive (↓ TLC/VC/TV/IRV; RV/FEV1 ratio preserved).</p>
       <p><b>Muscles:</b> Primary = <b>Diaphragm</b> (75–80%, ↑ vertical; loses 70% after 48–72h MV) &amp; <b>Ext. intercostals</b> (↑ AP/transverse). Accessory = SCM, scalenes, upper trap, pecs, serratus ant., lat dorsi.</p>
       ''',
       'معادلات TLC وRV والـ Diaphragm مضمونة في كل امتحان.'),

    _w('w16', 16, 'tier2',
       'Postural Drainage, Breathing Exercises (Indications/CI) & Cough Stimulation',
       'تحديدات الشست #9–11',
       ['تحديدات Chest #9–11', 'PT10 Notes'],
       [
           _m('سالم هيروح إسكندرية بعد أسبوع', [
               ('س', 'Spinal / esophageal recent surgery'),
               ('هـ', 'Hemoptysis (active)'),
               ('إ', 'ICP ↑ / recent head trauma'),
               ('ب', 'Pleural effusion, Pneumothorax & Pulmonary edema'),
               ('أ', 'Unstable cardiovascular status'),
           ], label='موانع الـ Postural Drainage'),
           _m('تامر دايماً بيشرب شاي في مطعم هادي', [
               ('ت', 'Tracheal tickle (ICU)'),
               ('د', 'Deep inspiration'),
               ('ب', 'Positioning (forward lean) & Percussion'),
               ('ش', 'Shaking'),
               ('ف', 'Vibration'),
               ('م', 'Manual assisted cough'),
               ('هـ', 'Huffing (FET) & Humidification'),
           ], label='تحفيز الكحة'),
       ],
       '''
       <p><b>PD:</b> <i>Indications:</i> secretions &gt;30 mL/d, bronchiectasis, abscess, CF, atelectasis. <i>CI:</i> <b>Pleural effusion &amp; pneumothorax</b>, active hemoptysis, unstable CV, ↑ ICP, recent spinal/esophageal surgery, pulmonary edema.</p>
       <p><b>Breathing Ex.:</b> <i>Indications:</i> COPD, asthma, restrictive, post-op, MV weaning. <i>CI:</i> unstable CV, acute RF needing intubation, undrained pneumothorax.</p>
       <p><b>Cough Stimulation:</b> Forward-lean positioning · Deep insp. · Percussion/Vibration/Shaking · Huffing/FET · Manual assisted cough · Humidification · Tracheal tickle.</p>
       ''',
       'د. لبيب مأكد على منع PD في Pleural effusion وPneumothorax في نوتس PT10.'),

    _w('w17', 17, 'tier2',
       'Physiology of Cough & ICU Suction (Steps & Complications)',
       'تحديدات ICU #2/#6 · PT11 #2 · PT10 #6',
       ['Written Bank #23', 'PT11 #2', 'PT10 #4/#6'],
       [
           _m('رامي أكل بيتزا إمبارح', [
               ('ر', 'Re-oxygenate & monitor HR/SpO2'),
               ('أ', 'Aseptic sterile catheter (NO suction while inserting)'),
               ('ب', 'Pre-oxygenate (100% O2)'),
               ('إ', 'Intermittent suction rotating out (≤10–15 sec)'),
           ], label='خطوات الساكشن'),
           _m('باسم هيسافر ألمانيا مع إسلام', [
               ('ب', 'Bradycardia (vagal!) & Bronchospasm'),
               ('هـ', 'Hypotension (vagal!) & Hypoxia'),
               ('أ', 'Arrhythmia & Atelectasis'),
               ('م', 'Mucosal trauma / bleeding'),
               ('إ', 'ICP ↑ & Infection'),
           ], label='مضاعفات الساكشن'),
       ],
       '''
       <p><b>Cough (ICE):</b> (1) <b>I</b>nspiratory (deep breath) → (2) <b>C</b>ompressive (closed glottis) → (3) <b>E</b>xpulsive (glottis opens). Center: <b>Medulla</b> · Afferent: CN V, IX, X · Efferent: Recurrent laryngeal + spinal nerves.</p>
       <p><b>Suction:</b> Pre-O2 (100%) → sterile insert (no suction) → intermittent rotating suction <b>≤10–15 sec</b> → re-O2 &amp; monitor. <b>Key Complication:</b> <b>Bradycardia + Hypotension</b> (vagal), hypoxia, arrhythmia, trauma, bronchospasm, atelectasis, ↑ ICP, infection.</p>
       ''',
       'الساكشن + الكحة جه فيهم سؤالين مباشرين في PT10 وسؤال في PT11.'),

    _w('w18', 18, 'tier2',
       'Arterial Disease (PAD) — 6 Ps, Fontaine Stages, ABI & Supervised Walking PT Program',
       'كتاب PT12 الجديد ص78–89 + د. دعاء 8 ديسمبر',
       ['PT12 Book pp.78–89', 'Dr. Doaa Dec 8'],
       [
           _m('تامر ساب بيته في إسكندرية أصلاً', [
               ('ت', 'Treadmill walking (3–4/4 pain, rest, resume · 3×/wk ≥12w)'),
               ('س', 'Smoking cessation & daily foot care'),
               ('ب', '6 Ps emergency & Buerger’s disease (young smokers)'),
               ('ف', 'Fontaine stages (I, IIa >200m, IIb <200m, III rest, IV ulcer)'),
               ('إ', 'Intermittent claudication (hallmark)'),
               ('أ', 'ABI (1.00–1.30 normal; >1.30 calcified; ≤0.40 severe) & Atherosclerosis'),
           ]),
       ],
       '''
       <p><b>Hallmark &amp; Causes:</b> <b>Intermittent claudication</b> (walk→pain, rest→relief). Causes: Atherosclerosis (&gt;90%), Buerger’s (young smokers), Raynaud’s (cold vasospasm).</p>
       <p><b>Acute Emergency (6 Ps):</b> <b>Pain · Pallor · Pulselessness · Paresthesia · Paralysis · Poikilothermia</b> → urgent vascular referral.</p>
       <p><b>Fontaine &amp; ABI:</b> I Asymp · IIa &gt;200m · IIb &lt;200m · III Rest pain · IV Ulcer/gangrene | <b>ABI:</b> &gt;1.30 calcified · <b>1.00–1.30 normal</b> · 0.91–0.99 borderline · 0.41–0.90 PAD · ≤0.40 severe.</p>
       <p><b>Gold-Standard PT:</b> Supervised treadmill to <b>3–4/4 pain</b>, rest, resume · <b>3×/wk (30–60 min) ≥12 weeks</b> + warm-up/cool-down + smoking cessation &amp; foot care.</p>
       ''',
       'شابتر جديد مضاف بالكامل في كتاب PT12 ص78–89 ود. دعاء نزلت السلايد بتاعته كآخر محاضرة!',
       in_pt12_book=True, in_past_written=False),

    _w('w19', 19, 'tier2',
       'Venous Disorders (Varicose Veins, CVI, DVT) — Tests, Compression & PT Management',
       'كتاب PT12 الجديد ص90–95',
       ['PT12 Book pp.90–95'],
       [
           _m('تامر دخل بيت هشام أخيراً', [
               ('ت', 'Trendelenburg test (superficial vs deep valves)'),
               ('د', 'Duplex US (first-line imaging)'),
               ('ب', 'Perthes test (deep patency w/ tourniquet)'),
               ('هـ', 'Homan’s sign (calf pain, low specificity)'),
               ('أ', 'ABPI (rule out arterial disease before compression)'),
           ], label='الفحوصات'),
           _m('كريم أكل مانجا إمبارح', [
               ('ك', 'Compression stockings 18–40 mmHg / IPC (CI in Acute DVT!)'),
               ('أ', 'Ankle pumping & calf strengthening'),
               ('م', 'MLD / gentle effleurage (CI in Acute DVT!)'),
               ('إ', 'Elevation of limb above heart'),
           ], label='العلاج الطبيعي'),
       ],
       '''
       <p><b>CVI Picture:</b> Aching/heaviness (worse standing), varicose veins, evening edema, <b>brown hemosiderin staining</b>, lipodermatosclerosis, ulcers over <b>medial malleolus</b>.</p>
       <p><b>Tests:</b> <b>Perthes</b> (deep patency) · <b>Trendelenburg</b> (valve competence) · Homan’s (low specificity) · First-line: <b>Duplex US</b> · Check <b>ABPI</b> before compression.</p>
       <p><b>PT (ONLY after excluding Acute DVT!):</b> Compression <b>18–40 mmHg</b> / IPC · Ankle pumping &amp; calf exercise · Limb elevation · MLD (<b>Acute DVT: NO compression/massage/vigorous ex!</b>).</p>
       ''',
       'آخر شابتر في كتاب د. محمود لبيب (ص90–95) — لو جاب حاجة جديدة في PT12 هتكون من ده أو Arterial.',
       in_pt12_book=True, in_past_written=False),

    _w('w20', 20, 'tier2',
       'Differential Diagnosis of Retrosternal Pain & Chest Pain Analysis',
       'تحديدات الكارديو #3 والشفوي #15',
       ['Written Bank #24', 'تحديدات الشفوي #15'],
       [
           _m('كريم أكل تونة من بيت إسلام', [
               ('ك', 'Carcinoma (Bronchogenic CA invading mediastinum)'),
               ('أ', 'Angina pectoris & Aortic aneurysm/dissection'),
               ('ت', 'Tracheitis'),
               ('م', 'Myocardial infarction (MI)'),
               ('ب', 'Pericarditis & Pulmonary embolism (PE)'),
               ('إ', 'Esophageal pain (GERD, spasm)'),
           ], label='أسباب الألم'),
           _m('سامي كسب فلوس، راح دبي أخيراً', [
               ('س', 'Site'),
               ('ك', 'Character / shape & Causes'),
               ('ف', 'Factors ↑ and ↓'),
               ('ر', 'Radiation / referred pain'),
               ('د', 'Duration'),
               ('أ', 'Associated symptoms'),
           ], label='تحليل ألم الصدر'),
       ],
       '''
       <p><b>DD Retrosternal Pain:</b> <i>Cardiac:</i> Angina, MI, Pericarditis · <i>Vascular:</i> PE, Aortic dissection (tearing→back) · <i>Pulmonary/GI:</i> Tracheitis, Bronchogenic CA, Esophageal (GERD/spasm).</p>
       <p><b>Analysis (7 points):</b> Site · Character/shape · Radiation · Factors ↑/↓ · Duration · Associated symptoms · Causes.</p>
       ''',
       'د. لبيب مأكد في تحديدات PT9 إن Chest Pain يتذاكر من المحاضرة.',
       in_pt12_book=False, in_past_written=False),

    _w('w21', 21, 'tier2',
       'Causes of Hemoptysis (False vs True) & Respiratory Causes of Dyspnea',
       'تحديدات الشفوي #13 · بنك #21–22',
       ['Written Bank #21/#22', 'PT11 #1'],
       [
           _m('نادر جاب كتاب إنجليزي تاني', [
               ('ن', 'Neoplastic (Lung CA, bronchial adenoma)'),
               ('ج', 'General (trauma, bleeding disorders)'),
               ('ك', 'Cardiac (Mitral stenosis, LVF, PE)'),
               ('إ', 'Epistaxis (False — above vocal cords)'),
               ('ت', 'TB & Inflammatory (bronchiectasis, bronchitis, pneumonia)'),
           ], label='أسباب Hemoptysis'),
           _m('تامر شاف كلب بيجري في بيت دينا', [
               ('ت', 'Tumors'),
               ('ش', 'Chest wall (obesity, kyphoscoliosis, diaphragm paralysis)'),
               ('ك', 'CAD'),
               ('ب', 'Pleuropulmonary (consolidation, collapse, pneumothorax)'),
               ('ف', 'Ventilatory (obstructive / restrictive)'),
               ('ب', 'Perfusion (PE, V/Q mismatch)'),
               ('د', 'Diffusion (ILD, fibrosis, sarcoidosis)'),
           ], label='أسباب Dyspnea'),
       ],
       '''
       <p><b>Hemoptysis:</b> <i>False (above vocal cords):</i> Epistaxis. <i>True (below):</i> Inflammatory (TB, bronchiectasis, pneumonia) · Neoplastic (Lung CA) · Cardiac (MS, LVF, PE) · General (trauma, bleeding disorders).</p>
       <p><b>Respiratory Dyspnea (7):</b> Ventilatory · Pleuropulmonary · Chest wall · Diffusion (ILD/fibrosis) · Perfusion (PE) · Tumors · CAD.</p>
       ''',
       'اربط تعريف Hemoptysis هنا مع سؤال 1 في PT10 وPT11.'),

    _w('w22', 22, 'tier2',
       'Respiratory Causes of Clubbing & Lower Limb Edema in Chest Patients',
       'تحديدات الشفوي #16–17 · بنك #25–26',
       ['Written Bank #25/#26'],
       [
           _m('كريم سافر لندن، أكل فطار هايل', [
               ('ك', 'Cryptogenic fibrosing alveolitis'),
               ('س', 'SLS (Suppurative Lung Syndrome)'),
               ('ل', 'Lung malignancy w/ osteoarthropathy'),
               ('أ', 'Asbestosis'),
               ('ف', 'Fibroid TB'),
               ('هـ', 'Hypoxic cor pulmonale'),
           ], label='Clubbing (ناحيتين)'),
           _m('أحمد باع كوتشي', [
               ('أ', 'Axillary LN enlargement'),
               ('ب', 'Pancoast tumor'),
               ('ك', 'Cervical rib'),
           ], label='Clubbing (ناحية واحدة)'),
           _m('مروان راح بيت كريم، أكل هريسة', [
               ('م', 'Massive pleural aspiration (>2L)'),
               ('ر', 'Respiratory acidosis (severe → water retention)'),
               ('ب', 'Pulmonary Embolism (Unilateral + tender calf)'),
               ('ك', 'Cor pulmonale (RVF)'),
               ('أ', 'Amyloidosis (chronic toxemia in SLS)'),
               ('هـ', 'Hypoproteinemia (chronic pus loss)'),
           ], label='ورم الرجلين (LL Edema)'),
       ],
       '''
       <p><b>Clubbing:</b> <i>Unilateral:</i> Cervical rib, Pancoast tumor, axillary LN. <i>Bilateral:</i> SLS, lung malignancy, asbestosis, fibroid TB, hypoxic cor pulmonale, cryptogenic fibrosing alveolitis.</p>
       <p><b>LL Edema (Chest):</b> <i>Unilateral (+ tender calf + dyspnea):</i> <b>PE (DVT)</b>. <i>Bilateral:</i> Cor pulmonale · Hypoproteinemia · Amyloidosis (SLS) · Massive pleural aspiration (&gt;2L) · Severe respiratory acidosis.</p>
       ''',
       'سؤال مهم في التفريق بين Unilateral وBilateral في الامتحان.'),

    # ---- TIER 3: COMPLETION / SAFETY NET (#23–#28) ----
    _w('w23', 23, 'tier3', 'Palpitation Analysis', 'تحديدات الشفوي #3',
       ['Written Bank #4', 'PT11 #8', 'PT10 #36'],
       [
           _m('نادر باع فيلا تامر في أكتوبر', [
               ('ن', 'Neurosis / psychological anxiety'),
               ('ب', 'Bradycardia'),
               ('ف', 'Valve stenosis'),
               ('ت', 'Tachycardia'),
               ('ف', 'Forcible contractions (anemia)'),
               ('أ', 'Arrhythmia'),
           ], label='الأسباب'),
       ],
       '''
       <p><b>Definition:</b> Uncomfortable awareness of own heartbeat (NOT palpation!). <b>Ask:</b> Rate · Rhythm · Effort relation · Onset/offset &amp; duration.</p>
       <p><b>Causes:</b> Tachycardia, bradycardia, arrhythmia, neurosis/anxiety, valve stenosis, forcible contractions (anemia).</p>
       ''',
       'اربطه بسؤال PT11 #8 (awareness of heart beats).'),

    _w('w24', 24, 'tier3', 'Symptoms of Congenital Heart Disease', 'تحديدات الشفوي #4',
       ['Written Bank #5'],
       [
           _m('كريم سافر دبي، رجع فرحان أوي', [
               ('ك', 'Cyanotic spells'),
               ('س', 'Squatting position (↑ SVR)'),
               ('د', 'Dyspnea'),
               ('ر', 'Repeated winter bronchitis'),
               ('ف', 'Fatigability (easy)'),
               ('أ', 'Underbuilt / failure to thrive'),
           ]),
       ],
       '''
       <p><b>6 Key Symptoms:</b> Underbuilt / failure to thrive · Repeated winter bronchitis · Easy fatigability · <b>Squatting position</b> (↑ SVR) · Cyanotic spells · Dyspnea.</p>
       ''',
       'خليه محفوظ كـ 6 كلمات مفتاحية.'),

    _w('w25', 25, 'tier3', 'Causes of Tachypnea & Shallow Breathing', 'تحديدات الشفوي #18–19',
       ['Written Bank #27/#28'],
       [
           _m('أحمد باع هدية إسلام', [
               ('أ', 'Asthma (Bronchial)'),
               ('ب', 'Pneumonia'),
               ('هـ', 'Hysteria'),
               ('إ', 'Embolism (Pulmonary Embolism — PE)'),
           ], label='Tachypnea'),
           _m('رامي باع بيته إمبارح', [
               ('ر', 'Rib fracture / pleurisy (Painful conditions)'),
               ('ب', 'Barbiturate poisoning (CNS depression)'),
               ('ب', 'Pneumonia'),
               ('إ', 'Embolism (Pulmonary Embolism — PE)'),
           ], label='Shallow Breathing'),
       ],
       '''
       <p><b>Tachypnea (4):</b> Pneumonia · PE · Hysteria · Bronchial asthma.</p>
       <p><b>Shallow Breathing (4):</b> Painful conditions (pleurisy, rib fracture) · Barbiturate poisoning · Pneumonia · PE.</p>
       ''',
       'لاحظ إن Pneumonia وPE مشتركين في الاتنين.'),

    _w('w26', 26, 'tier3', 'Chest Deformities & Expectoration / Sputum Types', 'تحديدات الشست #4–5 · PT11 #24/#29–30',
       ['تحديدات Chest #4–5', 'PT11 #24/#29/#30'],
       [
           _m('كريم راكب فراري بيضا في بلده', [
               ('ك', 'Kyphoscoliosis'),
               ('ر', 'Rickety rosary'),
               ('ف', 'Funnel chest (Pectus excavatum — depressed)'),
               ('ب', 'Barrel chest (COPD — ↑ AP)'),
               ('ف', 'Flat chest'),
               ('ب', 'Pigeon chest (Pectus carinatum — protruding)'),
           ], label='تشوهات الصدر'),
           _m('يوسف راح بيت وليد فجأة', [
               ('ي', 'Yellow / green = Infection'),
               ('ر', 'Rusty = Pneumonia'),
               ('ب', 'Pink frothy = Pulmonary edema (LVF)'),
               ('و', 'White viscid = Bronchial asthma'),
               ('ف', 'Fetid copious layered = Bronchiectasis / Abscess'),
           ], label='ألوان البلغم'),
       ],
       '''
       <p><b>Deformities:</b> <b>Barrel</b> (COPD, ↑ AP) · <b>Pigeon</b>/carinatum (out) · <b>Funnel</b>/excavatum (in) · Flat · Kyphoscoliosis · Rickety rosary.</p>
       <p><b>Sputum:</b> <b>Yellow/green</b> = infection · <b>Rusty</b> = pneumonia · <b>Pink frothy</b> = LVF edema · <b>Copious fetid</b> = bronchiectasis/abscess · <b>White viscid</b> = asthma.</p>
       ''',
       '3 أسئلة MCQ في PT11 جم من الجزئية دي وحدها!'),

    _w('w27', 27, 'tier3', 'ICU Physical Therapy Complete (Mucociliary, Bagging/Lavage, Tubes & Cough Suppression)', 'تحديدات ICU #1–8',
       ['تحديدات ICU (8 pts)', 'PT10 #4/#5/#7'],
       [
           _m('تامر لبس بدلة بني مع ساعته', [
               ('ت', 'Tubes (ETT, Tracheostomy, Oropharyngeal, Nasopharyngeal, Chest)'),
               ('ل', 'Lavage (sterile saline to loosen secretions)'),
               ('ب', 'Bagging (AMBU manual hyperinflation)'),
               ('ب', 'PD modified (omit head-down if unstable / ↑ ICP / GERD)'),
               ('م', 'Mucociliary action (impaired by smoking, ↑ O2, dry air, ETT)'),
               ('س', 'Suppression of cough (Voluntary vs Involuntary)'),
           ]),
       ],
       '''
       <p><b>Mucociliary:</b> Cilia propel mucus to pharynx (impaired by smoking, ↑ O2, dry air, ETT, infection). <b>Bagging &amp; Lavage:</b> AMBU hyperinflation ± saline before suction.</p>
       <p><b>Tubes:</b> ETT (MV) · Tracheostomy · <b>Oropharyngeal (unconscious ONLY)</b> · Nasopharyngeal · Chest tube.</p>
       <p><b>Cough Suppression &amp; Mod PD:</b> Voluntary (pain, fear, anxiety) vs Involuntary (<b>quadriplegia</b>, coma) · Modified PD omits Trendelenburg if unstable / ↑ ICP / GERD.</p>
       ''',
       'تغطي كل الـ 8 نقط بتوع تحديدات الـ ICU.'),

    _w('w28', 28, 'tier3', 'Chest Cases Quick Differentiation Table (Cases.pdf)', 'ملف Cases.pdf',
       ['Cases.pdf'],
       [
           _m('شريف لبس بدلة بيضا في تخرجه', [
               ('ش', 'Shape of chest (Bulge · Barrel · Normal · Flat)'),
               ('ل', 'Lung volumes (↑ TLC in COPD · Reversible ↓ FEV1 in Asthma)'),
               ('ب', 'Breath sounds (↓/absent · ↓ vesicular · Wheeze · Bronchial/creps)'),
               ('ب', 'Percussion (Stony dull · Hyperresonant · Normal · Dull)'),
               ('ف', 'Fremitus — TVF (↑ ONLY in Abscess/consolidation)'),
               ('ت', 'Tracheal shift (Opposite effusion · Same abscess · Central COPD/Asthma)'),
           ]),
       ],
       '''
       <div class="tbl-wrap"><table>
         <thead><tr><th>Finding</th><th>Pleural Effusion</th><th>COPD</th><th>Asthma</th><th>Lung Abscess</th></tr></thead>
         <tbody>
           <tr><td><b>Tracheal shift</b></td><td>Opposite side</td><td>Central</td><td>Central</td><td>Same side (fibrosis)</td></tr>
           <tr><td><b>Percussion</b></td><td>Stony dull</td><td>Hyperresonant</td><td>Normal / hyper.</td><td>Dullness</td></tr>
           <tr><td><b>Breath sound</b></td><td>↓ / Absent</td><td>↓ vesicular, prol. exp.</td><td>Exp. wheeze</td><td>Creps / bronchial</td></tr>
           <tr><td><b>TVF</b></td><td>↓</td><td>↓</td><td>Normal / ↓</td><td><b>↑</b> (consolidation)</td></tr>
           <tr><td><b>Volumes</b></td><td>↓ VC · ↓ TLC</td><td>↓ VC · <b>↑ TLC</b> · ↓ FEV1</td><td>Rev. ↓ FEV1</td><td>↓ VC · ↓ TLC</td></tr>
           <tr><td><b>Shape</b></td><td>Unilat. bulge</td><td>Barrel chest</td><td>Normal / hyper.</td><td>Local flatness</td></tr>
         </tbody>
       </table></div>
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
