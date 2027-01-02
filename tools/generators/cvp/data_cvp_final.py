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

    # ---- GROUP D: 15 NEW MCQs FROM DR. LABIB'S DEC 31 OFFICIAL 53-Q PDF ----
    q('lab53_q19', 'What is a key precaution after median sternotomy (open heart surgery) for the first 6–8 weeks?',
      ['Avoid unilateral heavy lifting, pushing/pulling through arms, and excessive arm elevation', 'Perform vigorous unilateral shoulder stretching immediately on Day 1', 'Keep the patient strictly flat in bed for 6 weeks', 'Apply heavy chest wall percussion directly over the sternum'],
      0, ['Labib 53-Q #19'], 'surgery', pt12=True,
      hook='Sternal precautions: ممنوع شيل تقيل أو زق/سحب بإيد واحدة لمدة 6–8 أسابيع لحماية التئام عظمة القص (sternum).',
      weight=38, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q22', 'How does quiet expiration differ from forced expiration?',
      ['Quiet is passive (elastic recoil); forced is active (abdominals & internal intercostals)', 'Quiet is active (diaphragm); forced is passive (elastic recoil)', 'Both quiet and forced expiration are purely passive', 'Quiet uses internal intercostals; forced uses diaphragm only'],
      0, ['Labib 53-Q #22'], 'chest', pt12=True,
      hook='الزفير الهادئ passive (elastic recoil) · الزفير القسري active (abdominals + internal intercostals).',
      weight=38, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q26', 'Which pair correctly defines emphysema and bronchiectasis?',
      ['Emphysema = alveolar wall destruction; Bronchiectasis = permanent abnormal bronchial dilation w/ pus', 'Emphysema = reversible bronchospasm; Bronchiectasis = fluid in pleural space', 'Emphysema = pleural fibrosis; Bronchiectasis = collapsed alveoli only', 'Both are purely restrictive lung diseases'],
      0, ['Labib 53-Q #26'], 'chest', pt12=True,
      hook='Emphysema = تدمير جدران الحويصلات + air trapping · Bronchiectasis = توسع دائم بالشعب مع بلغم صديدي غزير.',
      weight=37, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q27', 'What spirometry profile characterizes restrictive lung disease (e.g., pulmonary fibrosis)?',
      ['↓ TLC & ↓ VC with normal or ↑ FEV1/FVC ratio', '↑ TLC & ↑ RV with FEV1/FVC < 0.70', 'Normal TLC with reversible bronchospasm only', '↑ VC with markedly ↓ FEV1/FVC ratio'],
      0, ['Labib 53-Q #27'], 'chest', pt12=True,
      hook='Restrictive = الرئة مبتتمددش (↓ TLC · ↓ VC)، لكن نسبة FEV1/FVC طبيعية أو عالية (≥0.70–0.80).',
      weight=38, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q31', 'A dull (or stony dull) percussion note over the chest suggests:',
      ['Consolidation, pleural effusion, collapse, or lung abscess', 'Severe emphysema or pneumothorax', 'Normal air-filled lung tissue', 'Isolated hyperinflation in asthma'],
      0, ['Labib 53-Q #31'], 'chest', pt12=True,
      hook='Dull = حاجة صلبة/سائل مكان الهوا (consolidation, abscess, collapse, effusion) · Hyperresonant = هوا زيادة (emphysema, pneumothorax).',
      weight=37, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q32', 'Which breath sound is normally heard over healthy peripheral lung tissue?',
      ['Vesicular breath sounds', 'Bronchial breath sounds', 'Coarse crackles', 'Expiratory stridor'],
      0, ['Labib 53-Q #32'], 'chest', pt12=True,
      hook='Normal lung = Vesicular (الشهيق أطول وأوضح من الزفير) · Bronchial فوق الرئة = consolidation!',
      weight=36, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q37', 'Which position best supports an effective cough?',
      ['Upright or slightly forward-leaning sitting with feet supported', 'Flat supine position with legs extended', 'Trendelenburg head-down position only', 'Prone lying with head turned'],
      0, ['Labib 53-Q #37'], 'chest', pt12=True,
      hook='القعاد المستقيم أو المايل لقدام شوية والقدم ثابتة بيريّح الحجاب الحاجز ويقوّي عضلات البطن للكحة.',
      weight=36, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q38', 'Huffing (Forced Expiration Technique — FET) is defined as:',
      ['Forced expiration through an OPEN glottis to mobilize secretions without airway collapse', 'Forced expiration against a CLOSED glottis (Valsalva)', 'Slow deep inspiration followed by 10-second breath hold', 'Rapid shallow nasal breathing'],
      0, ['Labib 53-Q #38'], 'chest', pt12=True,
      hook='فرق الكحة عن الـ Huffing: الكحة glottis مقفول · الـ Huffing glottis مفتوح (أأمن لـ COPD).',
      weight=38, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q41', 'What is the main physical therapy aim in restrictive lung disease?',
      ['Increase lung expansion/volume, maintain chest wall mobility & prevent deconditioning', 'Perform aggressive postural drainage for copious purulent sputum', 'Eliminate all breathing exercises permanently', 'Focus solely on heavy isometric arm strengthening'],
      0, ['Labib 53-Q #41'], 'chest', pt12=True,
      hook='الهدف الأساسي في Restrictive: توسيع الرئة (deep breathing/expansion)، مرونة القفص الصدري، والحفاظ على اللياقة.',
      weight=37, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q42', 'In intermittent claudication (PAD), what proves supervised exercise succeeded even if resting ABI is unchanged?',
      ['Increased pain-free and maximal walking distance (PFWD/MWD) & functional capacity', 'Complete calcification of distal tibial arteries', 'Immediate rise of resting ABI above 1.50', 'Increased nocturnal forefoot rest pain'],
      0, ['Labib 53-Q #42'], 'vascular', pt12=True,
      hook='ممكن الـ ABI يفضل ثابت، والنجاح بيتقاس بزيادة المسافة اللي المريض يمشيها من غير ألم (PFWD/MWD) بفضل collaterals وكفاءة العضلة!',
      weight=39, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q43', 'Why is pain alone an unsafe guide to exercise intensity in PAD with diabetic neuropathy?',
      ['Sensory loss masks ischemic pain, risking silent ischemia, trauma, and foot ulcers', 'Diabetic neuropathy exaggerates mild discomfort into severe angina', 'It makes heart rate impossible to measure manually', 'It always normalizes the ankle-brachial index'],
      0, ['Labib 53-Q #43'], 'vascular', pt12=True,
      hook='مريض السكر عنده neuropathy فممكن ما يحسش بالألم → نراقب HR · BP · RPE · لون الجلد ونفحص القدم يومياً!',
      weight=39, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q46', 'Why does PAD forefoot pain worsen at night on elevation and ease when dangling legs (dependency)?',
      ['Elevation removes gravity (↓ perfusion); dependency uses gravity (↑ hydrostatic arterial pressure)', 'Elevation traps venous blood in the calves', 'Dependency completely blocks arterial inflow to the toes', 'Nighttime elevation compresses the phrenic nerve'],
      0, ['Labib 53-Q #46'], 'vascular', pt12=True,
      hook='الرفع بالليل بيشيل الجاذبية فيقل ضغط الدم الواصل للأصابع → تنزيل الرجل يستخدم الجاذبية يزوّد التروية فيرتاح!',
      weight=39, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q48', 'In obstructive lung disease, high TLC and RV combined with LOW DLCO indicates:',
      ['Emphysema (hyperinflation + alveolar-capillary destruction)', 'Pure bronchial asthma with intact alveoli', 'Acute pleural effusion', 'Healthy athletic lung mechanics'],
      0, ['Labib 53-Q #48'], 'chest', pt12=True,
      hook='↑ TLC & ↑ RV = air trapping · ↓ DLCO = تدمير الحويصلات والشعيرات = Emphysema (الربو DLCO طبيعي).',
      weight=40, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q51', 'How is a lung abscess managed medically (first-line)?',
      ['Prolonged broad-spectrum IV antibiotics (covering anaerobes) + postural/bronchoscopic drainage + supportive care', 'Immediate lung resection before trying antibiotics', 'Anticoagulation and bed rest only', 'Bronchodilators alone without antibiotics'],
      0, ['Labib 53-Q #51'], 'chest', pt12=True,
      hook='استثناء مهم جداً في ملف 53 سؤال (Q51): الدكتور سأل هنا صراحة على العلاج الطبي لـ Lung Abscess — مضادات حيوية واسعة المدى للـ anaerobes + تصريف!',
      weight=39, prob_label='ملف د. لبيب 53', badge_kind='new'),

    q('lab53_q53', 'Which postural drainage position drains the posterior segment of the RIGHT upper lobe (RUL)?',
      ['Left 3/4 prone (on left side rotated 45° forward, pillow under R chest, flat bed)', 'Flat supine with 20° head-down Trendelenburg', 'Right side-lying with foot of bed elevated 45 cm', 'Upright sitting leaning straight backward'],
      0, ['Labib 53-Q #53'], 'chest', pt12=True,
      hook='Posterior segment RUL: نام على جنبه الشمال ولف 45° لقدام (Left 3/4 prone)، مخدة تحت صدره اليمين، السرير مسطح — قبل الأكل أو الصبح بدري!',
      weight=40, prob_label='ملف د. لبيب 53', badge_kind='new'),

    # ---- GROUP E: 10 NEW MCQs FROM DR. LABIB'S JAN 2 OFFICIAL 16-CASE FILE ----
    q('case16_q1', "Paradoxical inward movement of the lower costal margin during inspiration in severe COPD (due to a flattened diaphragm) is called:",
      ["Hoover's sign", "Homan's sign", 'Perthes sign', 'Trendelenburg sign'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 3'], 'chest', pt12=True,
      hook="Hoover's sign = دخول الضلوع السفلية لجوه مع الشهيق بسبب تفلطح الحجاب الحاجز في COPD.",
      weight=39, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q2', 'In acute exacerbation of COPD (likely CO2 retainer), what is the target SpO2 and preferred oxygen delivery device?',
      ['SpO2 88–92% via controlled O2 (Venturi 24–28%)', 'SpO2 98–100% via high-flow non-rebreather mask', 'SpO2 75–80% on room air only', 'SpO2 ≥ 96% with continuous 15 L/min O2'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 2'], 'chest', pt12=True,
      hook='مريض الـ CO2 retainer لو خد O2 عالي بيزيد الـ V/Q mismatch ويهبّط التنفس ويعمل hypercapnia/acidosis → الهدف 88–92%!',
      weight=40, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q3', 'Which HRCT signs and sputum pattern are classic for bronchiectasis?',
      ['Signet-ring sign & tram-tracks; copious 3-layer sputum (froth, mucus, pus)', 'Basal honeycombing; dry non-productive cough', 'Cavity with air-fluid level only; clear watery sputum', 'Normal HRCT; white scanty sputum only'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 4'], 'chest', pt12=True,
      hook="Bronchiectasis = signet-ring & tram-tracks على الـ HRCT + بلغم 3 طبقات + Cole's vicious cycle.",
      weight=37, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q4', 'Which sweat chloride cutoff confirms the diagnosis of cystic fibrosis (CFTR F508del mutation)?',
      ['Sweat Cl− > 60 mmol/L', 'Sweat Cl− < 20 mmol/L', 'Sweat Cl− = 30–39 mmol/L', 'Sweat Cl− > 10 mmol/L'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 5'], 'chest', pt12=True,
      hook='CF = autosomal recessive F508del → sweat Cl− > 60 mmol/L + chronic Pseudomonas/S. aureus + pancreatic insufficiency.',
      weight=36, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q5', 'Which adult values match normal TLC, VC, RV, and normal tape-measure chest expansion?',
      ['TLC ~5800 mL, VC ~4600 mL, RV ~1200 mL; expansion ≥ 2.5 cm', 'TLC ~3000 mL, VC ~2000 mL, RV ~500 mL; expansion < 1 cm', 'TLC ~8500 mL, VC ~7000 mL, RV ~3000 mL; expansion ≥ 10 cm', 'TLC ~4000 mL, VC ~3800 mL, RV ~200 mL; expansion 0.5 cm'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 8'], 'chest', pt12=True,
      hook='احفظ أرقام الشخص البالغ: TV 500 · IRV 3000 · ERV 1100 · RV 1200 · IC 3500 · VC 4600 · FRC 2300 · TLC 5800 mL · Expansion ≥ 2.5 cm (3–5 cm lower).',
      weight=39, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q6', 'Pump handle movement (ribs 1–6) and bucket handle movement (ribs 7–10) respectively increase which chest diameters?',
      ['Pump handle: AP diameter · Bucket handle: Transverse diameter', 'Pump handle: Transverse diameter · Bucket handle: AP diameter', 'Both increase vertical diameter only', 'Both decrease AP and transverse diameters'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 10'], 'chest', pt12=True,
      hook='Ribs 1–6 = Pump handle (↑ AP) · Ribs 7–10 = Bucket handle (↑ Transverse) · Diaphragm = ↑ Vertical.',
      weight=38, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q7', 'In Guillain-Barré syndrome (neuromuscular restriction), which cutoffs signal impending ventilatory failure needing urgent ICU/NIV alert?',
      ['VC < 20 mL/kg and MIP weaker than −30 cmH2O', 'VC > 50 mL/kg and MIP stronger than −80 cmH2O', 'TV ~500 mL and SpO2 98%', 'FEV1/FVC 0.85 and normal cough'],
      0, ['ملف الـ 16 Cases (2 يناير) · Lung Case 9'], 'chest', pt12=True,
      hook='مؤشرات فشل التنفس الوشيك: VC < 20 mL/kg · MIP أضعف من −30 cmH2O · ↑ PaCO2 · ↓ SpO2 · abdominal paradox · مش قادر يعد لـ 20 في نفس واحد.',
      weight=37, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q8', 'ST elevation (> 1 mm) in ECG leads II, III, and aVF indicates which acute MI location and coronary artery?',
      ['Inferior wall MI — Right Coronary Artery (RCA)', 'Anterior wall MI — Left Anterior Descending (LAD)', 'Lateral wall MI — Circumflex artery only', 'Old healed posterior MI with normal perfusion'],
      0, ['ملف الـ 16 Cases (2 يناير) · Cardiac Case 1 & 4'], 'ecg', pt12=True,
      hook='II, III, aVF = Inferior → RCA · V1–V4 = Anterior → LAD (ووجود Pathological Q مع ST طبيعي = old healed MI!).',
      weight=40, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q9', 'During an exercise stress test, what ST depression finding requires TERMINATING the test (high-risk ischemia)?',
      ['ST depression ≥ 2 mm (even without chest pain)', 'Asymptomatic ST depression < 1 mm only', 'Flat normal ST segment with normal HR rise', 'Isolated peaked T wave returning to baseline'],
      0, ['ملف الـ 16 Cases (2 يناير) · Cardiac Case 2 & 3'], 'ecg', pt12=True,
      hook='ST ↓ < 2 mm بدون أعراض = mild-mod ischemia (حافظ على حمل قليل وراقب) · ST ↓ ≥ 2 mm = high-risk ischemia → أوقف الاختبار فوراً!',
      weight=40, prob_label='ملف Cases (2 يناير)', badge_kind='new'),

    q('case16_q10', 'In the 4 phases of cardiac rehab, which intensity formulas correctly match Phase I/II, Phase III, and Phase IV?',
      ['Phase I/II: Rest HR + 20 bpm · Phase III: 60–70% max HR · Phase IV: 70–85% HRR (Karvonen)', 'Phase I: 85% HRR · Phase IV: Rest HR + 10 bpm only', 'All 4 phases use 90–100% max HR', 'Phase II uses 40 min continuous dancing; Phase IV is bed rest'],
      0, ['ملف الـ 16 Cases (2 يناير) · Cardiac Cases 1–4'], 'rehab', pt12=True,
      hook='جدول د. لبيب ص9: Phase I (2–5d, RHR+20) · Phase II (≤6w, RHR+20, ≈4 METs) · Phase III (6–12w, 60–70% MHR) · Phase IV (lifelong, 70–85% HRR).',
      weight=40, prob_label='ملف Cases (2 يناير)', badge_kind='new'),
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


from data_cvp_cases16 import (
    CARDIAC_PHASES_TABLE,
    ECG_SUMMARY_TABLE,
    OFFICIAL_CASES_16,
    build_predicted_cases_from_official,
)


# =============================================================================
# 3. PREDICTED PT12 FINAL EXAM (OFFICIAL DEC 31: 80 MCQs [30] + 2 CASES×5 [20] = 50)
# =============================================================================
PREDICTED_EXAM = {
    'mcq_uids': [
        # All 30 PT11 MCQs
        'pt11_q1', 'pt11_q2', 'pt11_q3', 'pt11_q4', 'pt11_q5',
        'pt11_q6', 'pt11_q7', 'pt11_q8', 'pt11_q9', 'pt11_q10',
        'pt11_q11', 'pt11_q12', 'pt11_q13', 'pt11_q14', 'pt11_q15',
        'pt11_q16', 'pt11_q17', 'pt11_q18', 'pt11_q19', 'pt11_q20',
        'pt11_q21', 'pt11_q22', 'pt11_q23', 'pt11_q24', 'pt11_q25',
        'pt11_q26', 'pt11_q27', 'pt11_q28', 'pt11_q29', 'pt11_q30',
        # 30 Core PT10 MCQs (exact mirror of repeated & high-yield bank)
        'pt10_q2', 'pt10_q4', 'pt10_q5', 'pt10_q6', 'pt10_q7',
        'pt10_q13', 'pt10_q16', 'pt10_q18', 'pt10_q20', 'pt10_q22',
        'pt10_q23', 'pt10_q24', 'pt10_q25', 'pt10_q26', 'pt10_q27',
        'pt10_q29', 'pt10_q30', 'pt10_q32',
        'pt10_q33', 'pt10_q37', 'pt10_q40', 'pt10_q44',
        'pt10_q51', 'pt10_q53', 'pt10_q54', 'pt10_q60',
        'pt10_q63', 'pt10_q64', 'pt10_q65', 'pt10_q66',
        # 15 New MCQs from Dr. Labib's Official Dec 31 53-Question PDF
        'lab53_q19', 'lab53_q22', 'lab53_q26', 'lab53_q27', 'lab53_q31',
        'lab53_q32', 'lab53_q37', 'lab53_q38', 'lab53_q41', 'lab53_q42',
        'lab53_q43', 'lab53_q46', 'lab53_q48', 'lab53_q51', 'lab53_q53',
        # 5 Top New MCQs from Dr. Labib's Official Jan 2 16-Case File
        'case16_q1', 'case16_q2', 'case16_q8', 'case16_q9', 'case16_q10',
    ],
    'written_ids': ['w1', 'w3', 'w7', 'w8', 'w18'],
    'cases': build_predicted_cases_from_official(),
}


# =============================================================================
# 3B. DR. MAHMOUD LABIB'S OFFICIAL DEC 31 53-QUESTION PDF (VERBATIM + ZATONAH)
# =============================================================================
def _l53(num, sec, sec_title, q_text, ans_html, mnemonics=None, tip='', is_new=False, is_priority_top5=False, q_ar='', ans_ar=''):
    return {
        'num': num,
        'sec': sec,
        'sec_title': sec_title,
        'q': q_text.strip(),
        'is_new': is_new,
        'is_priority_top5': is_priority_top5,
        'q_ar': q_ar.strip(),
        'ans_ar': ans_ar.strip(),
        'mnemonics': list(mnemonics) if mnemonics else [],
        'ans_html': ans_html.strip(),
        'tip': tip.strip(),
    }


S1 = '1. Angina and Chest Pain'
S2 = '2. Cardiac Symptoms and Heart Failure'
S3 = '3. ECG and Conduction'
S4 = '4. Cardiac Surgery'
S5 = '5. Anatomy, Muscles and Lung Volumes'
S6 = '6. Lung Diseases'
S7 = '7. Chest Assessment'
S8 = '8. Cough and Physical Therapy Management'
S9 = '9. Peripheral Arterial Disease (PAD)'
S10 = '10. Clinical Application'

LABIB_53 = [
    # ---- Section 1: Angina and Chest Pain (Q1–5) ----
    _l53(1, 1, S1, 'Describe anginal pain: common site and character.',
         '<p><b>Site:</b> Retrosternal / substernal, radiates to L shoulder, jaw, medial L arm &amp; little finger. <b>Character:</b> Heavy, compressive / squeezing pressure (NOT sharp/localized).</p>'),
    _l53(2, 1, S1, 'Which vessels are primarily at fault in angina pectoris?',
         '<p><b>Coronary arteries</b> (partial atherosclerotic stenosis causing O2 supply–demand mismatch).</p>'),
    _l53(3, 1, S1, 'How long does stable angina usually last, and what relieves it?',
         '<p>Lasts <b>10–15 minutes</b> (minutes, NOT seconds). Relieved by <b>rest</b> or <b>sublingual nitrates</b>.</p>',
         tip='جه في PT10 وPT11 MCQ.'),
    _l53(4, 1, S1, 'How does myocardial infarction pain differ from stable angina?',
         '<p><b>MI:</b> Complete occlusion, lasts <b>&gt;20 min (up to 6 hrs)</b>, NOT relieved by rest/nitrates, associated w/ sweating/nausea, ECG <b>ST ↑ + Q wave</b> (vs Angina ST ↓).</p>'),
    _l53(5, 1, S1, 'Give an example of a non-cardiac cause of chest pain, and name some cardiac causes.',
         '<p><b>Non-cardiac:</b> GERD/esophageal spasm, tracheitis, pleurisy, musculoskeletal, lung CA. <b>Cardiac:</b> Angina, MI, pericarditis (+ vascular: PE, aortic dissection).</p>',
         mnemonics=[_m('كريم أكل تونة من بيت إسلام', [
             ('ك', 'Carcinoma (lung CA)'),
             ('أ', 'Angina & Aortic dissection'),
             ('ت', 'Tracheitis'),
             ('م', 'Myocardial infarction (MI)'),
             ('ب', 'Pericarditis & PE'),
             ('إ', 'Esophageal pain (GERD)'),
         ])]),

    # ---- Section 2: Cardiac Symptoms and Heart Failure (Q6–11) ----
    _l53(6, 2, S2, 'List common symptoms of cardiac patients.',
         '<p>Dyspnea (exertional/orthopnea/PND) · Chest pain (angina) · Palpitation · Fatigue/weakness · Bilateral LL edema · Syncope/dizziness · Hemoptysis.</p>',
         mnemonics=[_m('دكتور باسم هياكل سمك فاضي', [
             ('د', 'Dyspnea (orthopnea / PND)'),
             ('ب', 'Pain (chest/angina) & Palpitation'),
             ('هـ', 'Hemoptysis & Edema (LL)'),
             ('س', 'Syncope / dizziness'),
             ('ف', 'Fatigue (easy)'),
         ])],
         is_priority_top5=True),
    _l53(7, 2, S2, 'Define orthopnea and paroxysmal nocturnal dyspnea (PND).',
         '<p><b>Orthopnea:</b> Dyspnea lying flat (supine), relieved by sitting up. <b>PND:</b> Sudden waking ~<b>2 hrs</b> after sleep w/ severe dyspnea &amp; frothy sputum (relieved by standing/sitting).</p>',
         is_priority_top5=True),
    _l53(8, 2, S2, 'Compare left-sided and right-sided heart failure.',
         '<p><b>Left HF (Pulmonary congestion):</b> Dyspnea, orthopnea, PND, cough, hemoptysis, frothy edema. <b>Right HF (Systemic venous congestion):</b> Bilateral pitting LL edema, tender liver (RUQ), ascites, anorexia/N&amp;V, day oliguria/night polyuria.</p>',
         mnemonics=[_m('كريم دخل أوضة بابا هادي', [
             ('ك', 'Cough'), ('د', 'Dyspnea'), ('أ', 'Orthopnea'), ('ب', 'PND'), ('هـ', 'Hemoptysis'),
         ], label='Left HF'), _m('رامي جاب لبس أبيض إمبارح بالليل', [
             ('ر', 'Renal (day oliguria)'), ('ج', 'GIT (anorexia/N&V)'), ('ل', 'Liver (RUQ tender)'),
             ('أ', 'Ascites'), ('إ', 'Edema (LL pitting)'), ('ب', 'Brain (insomnia)'),
         ], label='Right HF')],
         is_priority_top5=True),
    _l53(9, 2, S2, 'Define palpitation and list common triggers.',
         '<p><b>Definition:</b> Uncomfortable awareness of own heartbeat (NOT palpation!). <b>Triggers:</b> Tachy/bradycardia, arrhythmia, valve stenosis, anxiety/stress, caffeine, anemia.</p>'),
    _l53(10, 2, S2, 'What are the signs of low cardiac output?',
         '<p><b>Brain:</b> dizziness/syncope · <b>Heart:</b> angina/claudication · <b>Kidney:</b> oliguria · <b>GIT:</b> distention/constipation · <b>Skin:</b> cold, pallor, peripheral cyanosis.</p>',
         mnemonics=[_m('كريم جاب ساندوتش برجر هايل', [
             ('ك', 'Kidney (oliguria)'), ('ج', 'GIT (constipation)'), ('س', 'Skin (cold/pallor/cyanosis)'),
             ('ب', 'Brain (dizziness/syncope)'), ('هـ', 'Heart (angina/claudication)'),
         ])]),
    _l53(11, 2, S2, 'When should exercise be terminated in a cardiac patient?',
         '<p><b>Phase I (Case 1):</b> Chest pain, marked dyspnea, dizziness/pallor, new arrhythmia, <b>SBP drop &gt;10 mmHg</b> w/ rising workload, <b>SpO2 &lt;90%</b>. <b>Stress Test (Case 3):</b> <b>ST ↓ ≥2 mm</b>, <b>BP &gt;250/120</b> (drop &gt;20), <b>SpO2 ≤80%</b> w/ symptoms, 2°/3° AV block, VT, patient request.</p>',
         mnemonics=[_m('فادي بطّل سباق، أصله داخ إمبارح', [
             ('ف', 'Fatigue / request'), ('ب', 'BP >220–250/110–120 or drop >10–20'),
             ('س', 'ST ↓ ≥2 mm / VT / LBBB'), ('أ', 'Angina & AV block'),
             ('د', 'Dizziness, Dyspnea, Cyanosis'), ('إ', 'Equipment failure'),
         ])]),

    # ---- Section 3: ECG and Conduction (Q12–16) ----
    _l53(12, 3, S3, 'State the firing rates of the SA and AV nodes. Which is the primary pacemaker?',
         '<p><b>SA node = 60–100 bpm (Primary pacemaker)</b> · AV node = 40–60 bpm · Ventricular (Purkinje) = 20–45 bpm.</p>',
         tip='فخ PT10 وPT11 بيعكس أرقام SA وAV!'),
    _l53(13, 3, S3, 'What do the P wave, QRS complex and T wave represent?',
         '<p><b>P:</b> Atrial depolarization (contraction) · <b>QRS:</b> Ventricular depol (0.06–0.10s) · <b>T:</b> Ventricular repolarization (relaxation).</p>',
         mnemonics=[_m('باسم قفل تليفونه', [
             ('ب', 'P = Atrial contraction'), ('ق', 'QRS = Ventricular contraction'), ('ت', 'T = Ventricular relaxation'),
         ])]),
    _l53(14, 3, S3, 'Define the PR and QT intervals.',
         '<p><b>PR interval:</b> AV conduction delay (<b>0.12–0.20s</b>; prolonged = heart block). <b>QT interval:</b> Total ventricular contraction + relaxation (varies w/ HR).</p>'),
    _l53(15, 3, S3, 'How do you recognize a regular rhythm and calculate its heart rate?',
         '<p><b>Regular:</b> Equal R–R intervals across strip. <b>HR = 300 ÷ large boxes</b> between R–R (or <b>1500 ÷ small boxes</b>).</p>'),
    _l53(16, 3, S3, 'Where is chest electrode V1 placed?',
         '<p><b>4th intercostal space (ICS)</b>, just <b>right</b> of the sternum (V2 = 4th ICS left; V4 = 5th ICS left MCL).</p>'),

    # ---- Section 4: Cardiac Surgery (Q17–19) ----
    _l53(17, 4, S4, 'Compare median sternotomy and thoracotomy.',
         '<p><b>Median sternotomy:</b> Vertical midline split of sternum (CABG, valve replacement, open heart). <b>Posterolateral thoracotomy:</b> Side incision (lung, esophagus).</p>'),
    _l53(18, 4, S4, 'Name a common pulmonary and a possible cardiac complication after open heart surgery.',
         '<p><b>Pulmonary:</b> Atelectasis, pleural effusion, pneumonia, diaphragmatic paralysis (phrenic/cardioplegic). <b>Cardiac:</b> Arrhythmias, post-pulmonary pump dysfunction, MI.</p>'),
    _l53(19, 4, S4, 'What is a key precaution after median sternotomy?',
         '<p><b>Sternal precautions (6–8 wks):</b> No unilateral heavy lifting, no pushing/pulling through arms, hug a pillow when coughing (splinting).</p>',
         is_new=True),

    # ---- Section 5: Anatomy, Muscles and Lung Volumes (Q20–24) ----
    _l53(20, 5, S5, 'How many lobes are in the right lung?',
         '<p><b>3 lobes</b> (superior, middle, inferior). Left lung = 2 lobes (cardiac notch + lingula).</p>'),
    _l53(21, 5, S5, 'Name the main and accessory muscles of inspiration. Which diameter does the diaphragm increase?',
         '<p><b>Main:</b> <b>Diaphragm</b> (↑ <b>Vertical</b> diameter, 75–80%) &amp; Ext. intercostals (↑ AP/transverse). <b>Accessory:</b> SCM, scalenes, upper trap, pecs, serratus ant., lat dorsi.</p>',
         mnemonics=[_m('سالم لبس بدلة دكتور إسلام أخيراً', [
             ('س', 'SCM, Scalenes & Serratus ant.'), ('ل', 'Latissimus dorsi'),
             ('ب', 'Pecs major & minor'), ('د', 'Diaphragm (↑ vertical)'),
             ('إ', 'External intercostals'), ('أ', 'Upper trapezius'),
         ])],
         is_priority_top5=True),
    _l53(22, 5, S5, 'How does quiet expiration differ from forced expiration?',
         '<p><b>Quiet:</b> Passive (elastic recoil of lungs/chest wall). <b>Forced:</b> Active (<b>abdominal muscles</b> + <b>internal intercostals</b>).</p>',
         is_new=True, is_priority_top5=True),
    _l53(23, 5, S5, 'Define tidal volume and residual volume.',
         '<p><b>TV (~500 mL):</b> Air inspired/expired in a normal quiet breath. <b>RV (~1200 mL):</b> Air remaining after maximal expiration (unmeasurable by simple spirometry; needs plethysmography/gas dilution). (<i>IRV ~3000 · ERV ~1100 mL</i>)</p>',
         is_priority_top5=True),
    _l53(24, 5, S5, 'Write the equations for vital capacity and total lung capacity.',
         '<p><b>VC = TV + IRV + ERV (~4600 mL)</b> &nbsp;|&nbsp; <b>TLC = VC + RV (~5800 mL)</b>. (<i>IC = TV + IRV ~3500 · FRC = ERV + RV ~2300 mL</i>)</p>',
         is_priority_top5=True),

    # ---- Section 6: Lung Diseases (Q25–28) ----
    _l53(25, 6, S6, 'Define COPD and state its most common cause and hallmark feature.',
         '<p>Chronic, progressive, poorly reversible airflow limitation. <b>Main cause:</b> Smoking. <b>Hallmark:</b> Post-BD <b>FEV1/FVC &lt;0.70</b> + persistent dyspnea/air trapping.</p>',
         is_priority_top5=True),
    _l53(26, 6, S6, 'Define emphysema and bronchiectasis.',
         '<p><b>Emphysema:</b> Permanent destruction of alveolar walls distal to terminal bronchioles (loss of recoil, ↑ RV). <b>Bronchiectasis:</b> Permanent abnormal dilation of bronchi w/ chronic purulent sputum.</p>',
         is_new=True),
    _l53(27, 6, S6, 'What characterizes restrictive lung disease? Give an example.',
         '<p>Impaired lung expansion → <b>↓ TLC &amp; ↓ VC</b> with <b>normal/↑ FEV1/FVC</b>. <b>Examples:</b> Pulmonary fibrosis, kyphoscoliosis, pleural effusion, neuromuscular weakness.</p>',
         is_new=True),
    _l53(28, 6, S6, 'What is the main problem in suppurative lung disease? List its causes.',
         '<p><b>Main problem:</b> Destructive lung/bronchial infection with <b>chronic pus formation</b> &amp; copious fetid sputum. <b>Causes/examples:</b> Suppurative pneumonia, lung abscess, saccular bronchiectasis, cystic fibrosis.</p>',
         mnemonics=[_m('باسم لبس بدلة ميري', [
             ('ب', 'Pneumonia (suppurative)'), ('ل', 'Lung abscess'),
             ('ب', 'Bronchiectasis (saccular)'), ('م', 'Mucoviscidosis (CF)'),
         ])]),

    # ---- Section 7: Chest Assessment (Q29–34) ----
    _l53(29, 7, S7, 'What is assessed by inspection and by palpation of the chest?',
         '<p><b>Inspection:</b> Chest shape/deformities, breathing pattern/rate, accessory muscles, scars, cyanosis/clubbing. <b>Palpation:</b> Tracheal position, chest expansion symmetry, <b>TVF</b>, tenderness.</p>',
         mnemonics=[_m('شريف بات سليم، طلع تريند', [
             ('ش', 'Shape & Scars'), ('ب', 'Breathing pattern'),
             ('ت', 'Tracheal position & Tenderness'), ('ت', 'TVF & Thoracic expansion'),
         ])],
         is_new=True),
    _l53(30, 7, S7, 'Describe the chest shape and percussion note in emphysema.',
         '<p><b>Shape:</b> <b>Barrel chest</b> (↑ AP diameter, horizontal ribs). <b>Percussion:</b> <b>Hyperresonant</b> (air trapping).</p>'),
    _l53(31, 7, S7, 'What does a dull percussion note suggest?',
         '<p>Solid or fluid replacing air: <b>consolidation</b>, <b>pleural effusion</b> (stony dull), <b>lung abscess</b>, or <b>collapse/atelectasis</b>.</p>',
         is_new=True),
    _l53(32, 7, S7, 'Which breath sounds are heard over normal lung tissue?',
         '<p><b>Vesicular breath sounds</b> (soft, low-pitched; inspiration longer than expiration). Bronchial over periphery = consolidation.</p>',
         is_new=True),
    _l53(33, 7, S7, 'What do yellow and rusty sputum suggest?',
         '<p><b>Yellow/green:</b> Infection (pus/neutrophils). <b>Rusty:</b> Pneumococcal <b>Pneumonia</b> (pink frothy = LVF edema).</p>'),
    _l53(34, 7, S7, 'Define haemoptysis.',
         '<p>Expectoration/coughing up of blood originating from <b>below the vocal cords</b> (lower respiratory tract) — vs hematemesis (GI) &amp; epistaxis (nose).</p>'),

    # ---- Section 8: Cough and Physical Therapy Management (Q35–41) ----
    _l53(35, 8, S8, 'List the four phases of cough in order. What is the first step?',
         '<p>(1) <b>Irritation</b> → (2) <b>Inspiration</b> (deep breath — <b>1st MCQ step!</b>) → (3) <b>Compression</b> (closed glottis) → (4) <b>Expulsion</b> (glottis opens).</p>',
         mnemonics=[_m('إسلام شرب كركديه إمبارح', [
             ('إ', 'Irritation (vagal/receptor trigger)'),
             ('ش', 'Inspiration (deep breath — MCQ 1st step!)'),
             ('ك', 'Compression (glottis closes, ↑ pressure)'),
             ('إ', 'Expulsion (glottis opens, forced airflow)'),
         ])],
         is_new=True),
    _l53(36, 8, S8, 'What can suppress or weaken a cough?',
         '<p><b>Voluntary:</b> Pain (post-op), fear, anxiety. <b>Involuntary:</b> <b>Quadriplegia</b>, coma, neuromuscular weakness, sedatives, ETT.</p>'),
    _l53(37, 8, S8, 'Which position supports an effective cough?',
         '<p><b>Upright / slightly forward-leaning sitting</b> with feet flat on floor (optimizes diaphragm &amp; abdominal pressure).</p>',
         is_new=True),
    _l53(38, 8, S8, 'What is huffing?',
         '<p>Forced Expiration Technique (<b>FET</b>): forceful "ha" expiration with an <b>OPEN glottis</b> to mobilize secretions without airway collapse.</p>',
         is_new=True),
    _l53(39, 8, S8, 'Give an example of an airway clearance technique.',
         '<p><b>Postural drainage</b>, percussion/vibration/shaking, <b>ACBT</b> (huffing/FET), autogenic drainage, PEP/Flutter.</p>'),
    _l53(40, 8, S8, 'Which breathing technique helps COPD patients, and why?',
         '<p><b>Pursed-lip breathing</b> (+ forward lean) — creates gentle positive back-pressure keeping small airways open, <b>↓ air trapping</b> &amp; dyspnea.</p>',
         is_priority_top5=True),
    _l53(41, 8, S8, 'What is the main physical therapy aim in restrictive lung disease?',
         '<p><b>Increase lung expansion/volume</b> (deep/segmental breathing, IS), maintain <b>chest wall mobility</b>, and prevent deconditioning.</p>',
         is_new=True),

    # ---- Section 9: Peripheral Arterial Disease — PAD (Q42–46) ----
    _l53(42, 9, S9, 'What shows that supervised exercise succeeded in intermittent claudication if resting ABI is unchanged?',
         '<p><b>↑ Pain-free walking distance (PFWD) &amp; maximal walking distance (MWD)</b>, ↑ functional capacity &amp; QoL (via collaterals &amp; muscle O2 extraction).</p>',
         is_new=True),
    _l53(43, 9, S9, 'Why is pain alone an unsafe guide to exercise in PAD with diabetic neuropathy?',
         '<p><b>Sensory loss masks ischemic pain</b> → risk of silent ischemia, foot trauma &amp; ulcers. Monitor <b>HR, BP, RPE, skin color/temp</b> &amp; daily foot checks.</p>',
         is_new=True),
    _l53(44, 9, S9, 'What resting blood pressure should stop you from starting exercise?',
         '<p><b>Cardiac Rehab (Cases 1 &amp; 4):</b> resting <b>SBP &gt;200 or DBP &gt;100 mmHg</b>. <b>Exercise Stress Test (Case 2):</b> resting <b>BP &gt;200/110 mmHg</b> — do NOT start; refer medically first.</p>',
         is_new=True),
    _l53(45, 9, S9, 'How do you explain an ABI of 1.50 in long-standing diabetes?',
         '<p><b>ABI &gt;1.30 = non-compressible, calcified arteries</b> (medial sclerosis in DM/CKD) → falsely high ABI hiding PAD. Use <b>TBI</b> or Duplex US.</p>',
         is_new=True),
    _l53(46, 9, S9, 'Why does PAD forefoot pain worsen at night on elevation and ease on dependency?',
         '<p><b>Elevation/supine</b> removes gravity → ↓ distal arterial perfusion → pain. <b>Dependency</b> (dangling feet) uses gravity → ↑ hydrostatic pressure → relief.</p>',
         is_new=True),

    # ---- Section 10: Clinical Application (Q47–53) ----
    _l53(47, 10, S10, 'How is airflow obstruction confirmed and its severity graded (GOLD)?',
         '<p>Post-BD <b>FEV1/FVC &lt;0.70</b> confirms obstruction. <b>GOLD:</b> 1 (≥80%) · 2 (50–79%) · 3 (30–49%) · 4 (&lt;30%).</p>',
         is_new=True, is_priority_top5=True),
    _l53(48, 10, S10, 'What do high TLC and RV with low DLCO indicate in obstructive disease?',
         '<p><b>Emphysema</b> — hyperinflation/air trapping (<b>↑ TLC, ↑ RV</b>) + alveolar-capillary destruction (<b>↓ DLCO</b>).</p>',
         is_new=True),
    _l53(49, 10, S10, 'Write a problem list for a patient with COPD.',
         '<p>Progressive dyspnea · Chronic productive cough · Wheezing · Chest tightness · Recurrent infections · Fatigue/weight loss · <b>Barrel chest</b> · Ankle swelling (cor pulmonale).</p>',
         mnemonics=[_m('كريم دايماً واقف في أول بلكونة', [
             ('ك', 'Cough & Chest tightness'), ('د', 'Dyspnea'), ('و', 'Wheezing & Weight loss'),
             ('ف', 'Frequent infections & Fatigue'), ('أ', 'Ankle swelling'), ('ب', 'Barrel chest'),
         ])],
         is_new=True, is_priority_top5=True),
    _l53(50, 10, S10, 'What are the features of lung abscess?',
         '<p>High spiking <b>fever/rigors</b>, night sweats, <b>copious fetid postural sputum</b> (layered), pleuritic pain, weight loss/anemia, clubbing, <b>↑ TVF</b> &amp; dullness.</p>',
         mnemonics=[_m('كريم دايماً بينام في أوضة نضيفة', [
             ('ك', 'Copious fetid cough/sputum'), ('د', 'Dyspnea'), ('ب', 'Pleuritic pain'),
             ('ف', 'Fever & rigors / Fatigue'), ('أ', 'Anemia & weight loss'), ('ن', 'Night sweats'),
         ])],
         is_new=True),
    _l53(51, 10, S10, 'How is lung abscess managed medically?',
         '<p><b>Antibiotics</b> (prolonged broad-spectrum IV covering anaerobes + aerobes → oral), <b>drainage</b> (postural/bronchoscopic), <b>supportive care</b> (hydration/nutrition); surgery only if failed.</p>',
         mnemonics=[_m('أحمد دخل سيرك', [
             ('أ', 'Antibiotics (broad-spectrum IV → oral)'),
             ('د', 'Drainage (postural / bronchoscopic)'),
             ('س', 'Supportive care (± surgery if refractory)'),
         ])],
         tip='استثناء مهم: سؤال Q51 في ملف د. لبيب بيسأل صراحة عن العلاج الطبي!',
         is_new=True),
    _l53(52, 10, S10, 'Describe the four chest examination methods and the expected findings over a lung abscess or consolidated area.',
         '<p><b>Inspection:</b> ↓ movement/flatness · <b>Palpation:</b> <b>↑ TVF</b> (trachea central or same-side if fibrosis) · <b>Percussion:</b> <b>Dull</b> · <b>Auscultation:</b> <b>Bronchial breathing</b> + coarse crackles.</p>',
         mnemonics=[_m('إبراهيم باع برتقال أصفر', [
             ('إ', 'Inspection (↓ movement)'), ('ب', 'Palpation (↑ TVF)'),
             ('ب', 'Percussion (Dull)'), ('أ', 'Auscultation (Bronchial + creps)'),
         ])],
         is_new=True),
    _l53(53, 10, S10, 'How and when would you drain the posterior segment of the right upper lobe?',
         '<p><b>How:</b> Side-lying turned <b>45° toward prone</b> (affected right side UP), <b>flat bed or head slightly raised</b> (NO head-down tilt) + percuss/vibrate R scapula. <b>When:</b> Only <b>after antibiotics/stabilization</b> (5–15 min + ACBT/huffing); before meals; avoid percussion if active hemoptysis; monitor SpO2/HR.</p>',
         mnemonics=[_m('سالم رفع فوطة بعد أكل بسيط', [
             ('س', 'Side-lying turned 45° toward prone, affected (right) side UP'),
             ('ف', 'Flat bed or head slightly raised (NO head-down tilt)'),
             ('ب', 'Start AFTER antibiotics / stabilization (5–15 min + ACBT/huffing)'),
             ('أ', 'Avoid percussion/vibration if active hemoptysis; monitor SpO2/HR'),
         ])],
         is_new=True),
]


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
    ('f2', 'ECG & أرقام', 'ST depression مقابل ST elevation مقابل Q wave؟', ['ST ↓ <2 mm = Mild–mod ischemia (monitor)', 'ST ↓ ≥2 mm = High-risk ischemia → STOP test', 'ST ↑ >1 mm (≥2 leads) = Acute MI (II/III/aVF=RCA)', 'Pathological Q (V1–V4) = Old healed MI (LAD)'], 'جدول د. لبيب ص8 — مهم جداً في الـ Cases والـ MCQ!'),
    ('f3', 'ECG & أرقام', 'Normal Pacemaker firing rates؟', ['SA node = 60–100 bpm', 'AV node = 40–60 bpm', 'Ventricular (Purkinje) = 20–45 bpm'], 'فخ PT11 #23 بيعكس أرقام SA وAV!'),
    ('f4', 'ECG & أرقام', 'PR interval & RR interval & Heart Rate؟', ['PR = 0.12–0.20s (AV delay)', 'RR = Time between 2 beats', 'HR = 300 ÷ large boxes (or 1500 ÷ small)'], 'PT10 #44 كان فيه خطأ طالب (RR مش AV delay).'),
    ('f5', 'ECG & أرقام', 'مربعات ورقة الـ ECG؟', ['Small box = 0.04 s · 0.1 mV', 'Large box = 0.2 s · 0.5 mV', 'Standardization = 1 mV (10 small / 2 large)'], 'بتتكرر في النوتس والـ MCQ.'),
    ('f6', 'ECG & أرقام', 'مكان V1 وV4 وLead II؟', ['V1 = 4th ICS right of sternum', 'V4 = 5th ICS left MCL', 'Lead II = clearest P wave for rhythm'], 'PT10 #53 و#54.'),
    ('f7', 'Rehab & أرقام', 'Cardiac Rehab Day 2 · 3 · 6؟', ['Day 2 = Sitting', 'Day 3 = Walking 50 ft', 'Day 6 = Down stairs'], 'تأكيد مباشر من د. محمود لبيب في PT10.'),
    ('f8', 'Rehab & أرقام', 'معادلة Karvonen (مثال PT10: RHR 80, MHR 180, 60%)؟', ['Target HR = RHR + % × (MHR − RHR)', '80 + 0.60 × (180 − 80) = 140 bpm'], 'الإجابة في PT10 كانت D: None of the above.'),
    ('f9', 'Rehab & أرقام', 'حدود ضغط الدم لإيقاف التمرين (BP Termination)؟', ['Systole > 220 mmHg', 'Diastole > 110 mmHg', 'BP drop > 20 mmHg (or >10 w/ ischemia)'], 'PT10 #25 و#26!'),
    ('f10', 'Rehab & أرقام', 'الـ 4 Phases للـ Cardiac Rehab (المدة والشدة)؟', ['Phase I (2–5d inpatient): RHR + 20, 2–3 METs', 'Phase II (≤6w outpt): RHR + 20, ≈4 METs', 'Phase III (6–12w): 60–70% MHR, RPE 12–13', 'Phase IV (lifelong): 70–85% HRR (detraining 2w)'], 'جدول د. لبيب الرسمي ص9 في ملف 2 يناير!'),
    ('f11', 'Rehab & أرقام', 'Stress Test: Incremental vs Ramp؟', ['Incremental = Cardiac patients (q3 min)', 'Ramp = Athletes / CPET (q3 sec)', 'Constant = Fixed workload'], 'جم الاتنين ورا بعض في PT10 وPT11.'),
    ('f12', 'Rehab & أرقام', 'Bruce vs Mod Bruce vs Naughton؟', ['Bruce = big jumps (~2–3 METs)', 'Mod Bruce = adds 2 warm-up stages', 'Naughton = gentle (~1 MET/2 min, HF/MI)'], 'كتاب PT12 ص73.'),
    ('f13', 'Rehab & أرقام', 'Precaution: Upper vs Lower body & Isometric؟', ['Arm activity needs MORE O2/energy than leg', 'Avoid heavy isometric / Valsalva'], 'PT9 + PT10 #27 و#60.'),
    ('f14', 'Rehab & أرقام', 'Contraindications للـ Rehab (دخول)؟', ['Unstable angina · Decompensated CHF', 'Resting BP >200/100 (or 110) · Severe AS', '3° AV block · Acute myocarditis/PE/DVT'], 'اتكررت ريتن في PT10 وPT11!'),
    ('f15', 'Chest & أرقام', 'أحجام وسعات الرئة (مع أرقام الشخص البالغ)؟', ['TV ~500 · IRV ~3000 · ERV ~1100 · RV ~1200 mL', 'VC = TV+IRV+ERV (~4600) · IC (~3500 mL)', 'FRC = ERV+RV (~2300) · TLC = VC+RV (~5800 mL)', 'Chest expansion normal ≥2.5 cm (3–5 cm lower)'], 'أرقام ملف د. لبيب 2 يناير (Lung Case 8)!'),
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


# =============================================================================
# 3C. BILINGUAL ARABIC + PHONETIC HOOKS FOR ALL 53 LABIB_53 QUESTIONS
# =============================================================================
_L53_AR_HOOKS = {
    1: ('اوصف ألم الذبحة الصدرية ومكانه.', 'خلف عظمة القص ويسمّع للكتف والذراع الشمال والفك، ضاغط وتقيل مش شكة.'),
    2: ('أنهي أوعية دموية مسؤولة عن الذبحة؟', 'الشرايين التاجية (ضيق جزئي بسبب تصلّب شرايين).'),
    3: ('الذبحة المستقرة بتستمر قد إيه وإيه بيريّحها؟', '10–15 دقيقة وتروح بالراحة أو النيتريت تحت اللسان.'),
    4: ('إيه فرق ألم الجلطة (MI) عن الذبحة؟', 'انسداد كامل >20 دقيقة لـ 6 ساعات، مش بيروح بالراحة/نيتريت، وST↑ + Q wave.'),
    5: ('اذكر سبب غير قلبي وأسباب قلبية لألم الصدر.', 'غير قلبي: GERD ومريء ورئة — قلبي: أنجاينا، MI، التهاب تامور، وجلطة رئوية.'),
    6: ('اذكر أعراض مريض القلب الشائعة.', 'نهجان، ألم صدر، خفقان، إجهاد، ورم رجلين، دوخة/إغماء، كحة بدم.'),
    7: ('عرّف الـ Orthopnea والـ PND.', 'أورثوبنيا: نهجان لما ينام مفرود. PND: يصحى بعد ساعتين من النوم بنهجان شديد.'),
    8: ('قارن بين هبوط القلب الشمال واليمين.', 'الشمال = احتقان رئوي (نهجان/PND/بلغم رغوي). اليمين = احتقان أوردة (ورم رجلين/كبد/استسقاء).'),
    9: ('عرّف الخفقان (Palpitation) وأسبابه.', 'إحساس مزعج بنبض القلب نفسه — بسبب تسارع/بطء/أريزميا/ضيق صمام/قلق/أنيميا.'),
    10: ('إيه علامات انخفاض ضخ القلب (Low COP)؟', 'مخ (دوخة)، قلب (ذبحة)، كلى (قلة بول)، بطن (إمساك/انتفاخ)، جلد (برد وشحوب وزرقان).'),
    11: ('إمتى توقف التمرين لمريض القلب؟', 'ألم صدر، دوخة/زرقان، ST↓≥2 مم، هبوط ضغط >10–20، ضغط >220–250/110–120، أو SpO2 قليل.'),
    12: ('سرعة نبض SA و AV ومين المنظّم الأساسي؟', 'SA = 60–100 (الأساسي)، AV = 40–60، البطين = 20–45.'),
    13: ('إيه معنى موجات P و QRS و T؟', 'P = انقباض أذيني، QRS = انقباض بطيني، T = ارتخاء بطيني.'),
    14: ('عرّف مسافة PR و QT.', 'PR (0.12–0.20 ث) تأخير العقدة AV. QT زمن انقباض وارتخاء البطين كله.'),
    15: ('إزاي تعرف النظم المنتظم وتحسب النبض؟', 'R–R متساوي ← HR = 300 ÷ المربعات الكبيرة (أو 1500 ÷ الصغيرة).'),
    16: ('فين مكان قطب V1؟', 'الرابع بين الضلوع يمين عظمة القص (V2 شماله).'),
    17: ('قارن بين Median Sternotomy و Thoracotomy.', 'القص الوسطي للقلب المفتوح والصمامات؛ الجانبي للرئة والمريء.'),
    18: ('اذكر مضاعفة رئوية وقلبية بعد القلب المفتوح.', 'رئوية: انكماش/ارتشاح/شلل حجاب حاجز. قلبية: أريزميا/هبوط مضخة.'),
    19: ('إيه أهم احتياط بعد شق القص (6–8 أسابيع)؟', 'ممنوع شيل تقيل أو زق بإيد واحدة — واحضن مخدة وقت الكحة.'),
    20: ('الرئة اليمين كام فص؟', '3 فصوص (علوي/أوسط/سفلي) والشمال فصين.'),
    21: ('عضلات الشهيق وأي قطر يزوده الحجاب الحاجز؟', 'الأساسية: الحجاب الحاجز (يزوّد القطر الرأسي 75–80%) وExt. intercostals.'),
    22: ('فرق الزفير الهادئ عن القسري؟', 'الهادئ سلبي بالارتداد المرن؛ القسري نشط بالبطن وInt. intercostals.'),
    23: ('عرّف Tidal Volume و Residual Volume.', 'TV (~500 مل) النفس العادي. RV (~1200 مل) الهوا المتبقي بعد أقصى زفير.'),
    24: ('اكتب معادلات VC و TLC.', 'VC = TV+IRV+ERV (~4600 مل) | TLC = VC+RV (~5800 مل).'),
    25: ('عرّف الـ COPD وأهم سبب والعلامة المميزة.', 'ضيق مزمن غير قابل للعكس — سببه التدخين — العلامة FEV1/FVC < 0.70.'),
    26: ('عرّف Emphysema و Bronchiectasis.', 'إيمفيزيما: تدمير جدران الحويصلات. برونكييكتاسيس: توسع دائم بالشعب مع صديد.'),
    27: ('إيه اللي يميز المرض التقييدي ومثال؟', '↓ TLC و VC مع نسبة طبيعية/عالية (مثال: تليّف رئوي، انحناء ظهر، ارتشاح).'),
    28: ('إيه المشكلة الأساسية في الرئة الصديدية وأسبابها؟', 'عدوى مدمّرة مع تكوين صديد وبلغم وحش (خراج، برونكييكتاسيس، CF، نيومونيا صديدية).'),
    29: ('إيه اللي بيتشاف بالـ Inspection و Palpation؟', 'بالنظر: الشكل/النمط/الندبات. باللمس: القصبة الهوائية/التمدد/TVF.'),
    30: ('شكل الصدر والقرع في Emphysema؟', 'صدر برميلي (Barrel) وقرع عالي الرنين (Hyperresonant).'),
    31: ('الصوت المكتوم (Dull) بيدل على إيه؟', 'صلابة أو سائل مكان الهوا: التهاب/تصلّب، ارتشاح، خراج، أو انكماش.'),
    32: ('أنهي صوت نفس طبيعي فوق الرئة؟', 'Vesicular (ناعم والشهيق أطول من الزفير).'),
    33: ('البلغم الأصفر والصدئ (Rusty) بيدلوا على إيه؟', 'الأصفر/الأخضر = عدوى صديدية. الصدئ = التهاب رئوي (Pneumonia).'),
    34: ('عرّف الـ Haemoptysis.', 'خروج دم بالكحة من تحت الأحبال الصوتية (المجرى التنفسي السفلي).'),
    35: ('رتّب مراحل الكحة الـ 4 وأول خطوة.', 'تهيّج ← شهيق عميق (الأولى MCQ!) ← ضغط ← طرد.'),
    36: ('إيه اللي يضعف أو يثبّط الكحة؟', 'إرادي (ألم/خوف/قلق) أو لا إرادي (شلل رباعي/غيبوبة/مهدئات/ETT).'),
    37: ('أفضل وضعية للكحة الفعّالة؟', 'الجلوس المستقيم أو المايل لقدام شوية والقدمين ثابتتين.'),
    38: ('إيه هو الـ Huffing (FET)؟', 'زفير قوي (هاا) ولسان المزمار مفتوح لتنظيف البلغم من غير قفل الشعب.'),
    39: ('ادّي مثال لتقنية تنظيف مجرى الهوا.', 'Postural drainage، خبط/اهتزاز، ACBT وهَفّ، Autogenic، PEP.'),
    40: ('أنهي تمرين تنفس يساعد مريض COPD وليه؟', 'Pursed-lip breathing — بيعمل PEEP يمنع انهيار الشعب ويقلل حبس الهوا.'),
    41: ('أهم هدف علاج طبيعي للـ Restrictive؟', 'زيادة حجم وتمدد الرئة ومرونة القفص الصدري ومنع فقدان اللياقة.'),
    42: ('إزاي تثبت نجاح التمرين في PAD لو ABI ثابت؟', 'زيادة المسافة بدون ألم (PFWD) وأقصى مسافة مشي (MWD).'),
    43: ('ليه الألم لوحده مش آمن مع اعتلال أعصاب السكري؟', 'فقدان الإحساس بيخفي الألم → راقب النبض والضغط وRPE ولون الجلد.'),
    44: ('إيه ضغط الراحة اللي يمنع بدء التمرين؟', 'Rehab: فوق 200/100 | Stress test: فوق 200/110 — ممنوع تبدأ.'),
    45: ('تفسر ABI = 1.50 في مريض سكري قديم إزاي؟', 'شرايين متكلسة مش بتتضغط (>1.30) ← استخدم TBI أو Duplex US.'),
    46: ('ليه ألم PAD بيزيد بالليل مع رفع الرجل ويرتاح بتنزيلها؟', 'الرفع يشيل الجاذبية فيقل الدم؛ تنزيلها يستفيد من الجاذبية ويزود التروية.'),
    47: ('إزاي تأكد ضيق مجرى الهوا وتدرّج GOLD؟', 'FEV1/FVC < 0.70 بعد الموسّع | GOLD: 1≥80 · 2(50–79) · 3(30–49) · 4<30%.'),
    48: ('إيه معنى TLC↑ و RV↑ مع DLCO↓؟', 'Emphysema (احتباس هوا + تدمير غشاء الحويصلات).'),
    49: ('اكتب Problem list لمريض COPD.', 'نهجان، كحة ببلغم، أزيز، ضيق صدر، التهابات، إجهاد، صدر برميلي، ورم كاحل.'),
    50: ('إيه مواصفات خراج الرئة؟', 'حرارة عالية، بلغم كريه غزير، كحة بدم، ألم بلوري، وتجويف بالأشعة.'),
    51: ('إزاي بيتعالج خراج الرئة طبياً؟', 'مضادات حيوية ممتدة للاهوائيات + تصريف (وضعي/منظار) + رعاية داعمة.'),
    52: ('نتائج فحص الصدر الـ 4 فوق الخراج؟', 'حركة أقل · TVF عالي · قرع مكتوم (Dull) · تنفس برونكيال وخرفشة.'),
    53: ('إزاي وإمتى تصرّف الجزء الخلفي من RUL؟', 'نوم جانبي مايل 45° لبطنه (اليمين فوق) على سرير مسطح بعد المضادات والاستقرار.'),
}

_L53_PHONETIC = {
    5: _m('جيرد وتراكيا وCA ← أنجاينا وMI وبيري وPE!', [
        ('جيرد / إيسوفيجس', 'Esophageal pain (GERD)'), ('تراكيا / CA', 'Tracheitis & Lung CA'),
        ('أنجاينا / أوورتيك', 'Angina & Aortic dissection'), ('MI (إم-آي)', 'Myocardial infarction (MI)'),
        ('بيري / PE', 'Pericarditis & Pulmonary embolism'),
    ], label='الرابط الصوتي'),
    6: _m('ديسنيا ← بين وبَلبيتيشن ← هيموب وإيديما ← سينكوبي وفاتيج!', [
        ('ديسنيا', 'Dyspnea (orthopnea / PND)'), ('بين وبَلبيتيشن', 'Chest pain & Palpitation'),
        ('هيموب وإيديما', 'Hemoptysis & LL Edema'), ('سينكوبي', 'Syncope / dizziness'),
        ('فاتيج', 'Fatigue (easy)'),
    ], label='الرابط الصوتي'),
    8: _m('ليفت = لانج (كفّ/ديسنيا/أورثو/PND/هيموب) ← رايت = رينال/ليفر/أسيتس/إيديما!', [
        ('كفّ وديسنيا', 'Cough & Dyspnea'), ('أورثو و PND', 'Orthopnea & PND (~2h)'),
        ('هيموب (رئة)', 'Hemoptysis / frothy sputum'),
    ], label='Left HF — صوتي'),
    10: _m('كيدني (أوليج) ← جي-آي (إمساك) ← سكين (بارد) ← برين (دوخة) ← هارت (أنجاينا)!', [
        ('كيدني', 'Kidney (oliguria)'), ('جي-آي (GIT)', 'GIT (constipation/distention)'),
        ('سكين (بارد)', 'Skin (cold, pallor, cyanosis)'), ('برين (دوخة)', 'Brain (dizziness/syncope)'),
        ('هارت (أنجاينا)', 'Heart (angina/claudication)'),
    ], label='الرابط الصوتي'),
    11: _m('فاتيج ← BP >220–250 / دروب >10–20 ← ST↓≥2/VT ← أنجاينا ← ديزي/SpO2!', [
        ('فاتيج / ريكويست', 'Fatigue / request'), ('BP / دروب', 'BP >220–250/110–120 or drop >10–20'),
        ('ST↓≥2 / VT', 'ST ↓ ≥2 mm / VT / LBBB'), ('أنجاينا / بلوك', 'Angina & AV block'),
        ('ديزي / SpO2', 'Dizziness, Dyspnea, Cyanosis, SpO2↓'), ('إيكويبمنت', 'Equipment failure'),
    ], label='الرابط الصوتي'),
    13: _m('بي = أتريال ← كيو-آر-إس = فينت-كونتراكت ← تي = فينت-ريلاكس!', [
        ('P = أتريال', 'P = Atrial contraction'), ('QRS = كونتراكت', 'QRS = Ventricular contraction'),
        ('T = ريلاكس', 'T = Ventricular relaxation'),
    ], label='الرابط الصوتي'),
    21: _m('ديافرام (70% فيرتيكال) + إكسترنال ← SCM وسكالين ← أبر-تراب وبيكس ← سيراتوس ولات!', [
        ('ديافرام 70%', 'Diaphragm (↑ vertical)'), ('إكسترنال', 'External intercostals'),
        ('SCM وسكالين', 'SCM & Scalenes'), ('تراب وبيكس', 'Upper trap & Pecs major/minor'),
        ('سيراتوس ولات', 'Serratus anterior & Lat dorsi'),
    ], label='الرابط الصوتي'),
    28: _m('نيومونيا (صديد) ← لَنج-أبسِس ← برونكييكتاسيس ← CF (ميوكو)!', [
        ('نيومونيا', 'Suppurative pneumonia'), ('لَنج-أبسِس', 'Lung abscess'),
        ('برونكييكتاسيس', 'Saccular bronchiectasis'), ('CF (ميوكو)', 'Mucoviscidosis (CF)'),
    ], label='الرابط الصوتي'),
    29: _m('إنسبِكت (شيب/باترن/سكار) ← بالبِيت (تراكيا/تمدد/TVF)!', [
        ('شيب وسكار', 'Shape, deformities & scars'), ('باترن / ريت', 'Breathing pattern & rate'),
        ('تراكيا وتندِرنس', 'Tracheal position & tenderness'), ('تمدد و TVF', 'Thoracic expansion & TVF'),
    ], label='الرابط الصوتي'),
    35: _m('إيريتيشن ← إنسبيريشن (ديب = الأولى MCQ!) ← كومبريشن ← إكسبَلشن!', [
        ('إيريتيشن', 'Irritation (vagal trigger)'), ('إنسبيريشن (1st!)', 'Inspiration (deep breath)'),
        ('كومبريشن', 'Compression (glottis closes)'), ('إكسبَلشن', 'Expulsion (glottis opens)'),
    ], label='الرابط الصوتي'),
    49: _m('ديسنيا ← كفّ ← ويز/ويت ← فريكونت/فاتيج ← أنكل ← باريل!', [
        ('ديسنيا', 'Progressive dyspnea'), ('كفّ / تايت', 'Productive cough & chest tightness'),
        ('ويز / ويت', 'Wheezing & weight loss'), ('فريكونت / فاتيج', 'Frequent infections & fatigue'),
        ('أنكل (كور)', 'Ankle swelling (cor pulmonale)'), ('باريل', 'Barrel chest'),
    ], label='الرابط الصوتي'),
    50: _m('فيفر ← فاول سبيوتم ← هيموب ← بلوريتك ← كافيتي إير-فلويد!', [
        ('فيفر', 'High fever & rigors'), ('فاول سبيوتم', 'Copious fetid sputum'),
        ('هيموب / أنيميا', 'Hemoptysis, anemia & weight loss'), ('بلوريتك', 'Pleuritic pain'),
        ('كافيتي إير-فلويد', 'CXR cavity w/ air-fluid level'),
    ], label='الرابط الصوتي'),
    51: _m('أنتي-بيوتك (لاهوائي) ← درينِج ← سابورت / سيرجري!', [
        ('أنتي-بيوتك', 'Prolonged anaerobic antibiotics'),
        ('درينِج', 'Drainage (postural / bronchoscopic)'),
        ('سابورت / سيرجري', 'Supportive care (± surgery if refractory)'),
    ], label='الرابط الصوتي'),
    52: _m('إنسبِكت (حركة ↓) ← بالبِيت (TVF ↑) ← بركاشن (دَل) ← أوسكالت (برونكيال)!', [
        ('إنسبِكت (↓)', 'Inspection (↓ movement)'), ('بالبِيت (TVF↑)', 'Palpation (↑ TVF)'),
        ('بركاشن (دَل)', 'Percussion (Dull)'), ('أوسكالت (برونكيال)', 'Auscultation (Bronchial + creps)'),
    ], label='الرابط الصوتي'),
    53: _m('سايد 45° برون (يمين فوق) ← فلات ← بعد أنتي-بيوتك ← بلاش لو هيموب!', [
        ('سايد 45° برون', 'Side-lying 45° toward prone (R up)'),
        ('فلات (بلاش داون)', 'Flat bed / head slightly raised'),
        ('بعد أنتي-بيوتك', 'Start after antibiotics/stabilization'),
        ('بلاش لو هيموب', 'Avoid perc/vib if active hemoptysis'),
    ], label='الرابط الصوتي'),
}

for _item in LABIB_53:
    _n = _item['num']
    if _n in _L53_AR_HOOKS:
        _item['q_ar'], _item['ans_ar'] = _L53_AR_HOOKS[_n]
    if _n in _L53_PHONETIC:
        if _n == 8:
            _item['mnemonics'] = [_L53_PHONETIC[8], _m('رينال (أوليج) ← جي-آي ← ليفر (RUQ) ← أسيتس ← إيديما!', [
                ('رينال', 'Renal (day oliguria)'), ('جي-آي', 'GIT (anorexia/N&V)'),
                ('ليفر (RUQ)', 'Liver (tender RUQ)'), ('أسيتس', 'Ascites'),
                ('إيديما', 'Bilateral pitting LL edema'),
            ], label='Right HF — صوتي')]
        else:
            _item['mnemonics'] = [_L53_PHONETIC[_n]]
