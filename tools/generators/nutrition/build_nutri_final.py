# -*- coding: utf-8 -*-
"""
Builds the PUBLIC Nutrition Final Exam Page (Thu Jan 21, 2027 — Paper, NO bubble sheet):
  Official PT12 Format (Dec 31 — Mai Elsharkawy):
    5 Written (Short Note) × 7 = 35 Marks
    15 MCQ × 2 = 30 Marks
    10 T/F × 1.5 = 15 Marks
    Total = 80 Marks (from what Dr. Sayed Hanoura & Dr. Doaa explained only)

  Output: public/year-3/nutrition/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/nutrition/final
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'tools', 'generators'))

from shared_exam_page import render_exam_page, upsert_search_index  # noqa: E402

OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'nutrition', 'final.html')
MID_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__nutrition__mid-compilation.json')


def q_mcq(uid, text, opts, ci, srcs, cat, flts, hook='', corr='', tag='PT8 Final', tag_cls='pill-hot'):
    return {
        'uid': uid, 'kind': 'mcq', 'text': text, 'options': opts, 'correctIndex': ci,
        'sources': srcs, 'tag': tag, 'tag_cls': tag_cls, 'cat': cat,
        'hook': hook, 'correction': corr, 'filters': flts,
    }


def q_tf(uid, text, is_true, srcs, cat, flts, hook='', corr='', tag='PT8 Final', tag_cls='pill-hot'):
    return {
        'uid': uid, 'kind': 'tf', 'text': text, 'options': ['True', 'False'],
        'correctIndex': 0 if is_true else 1,
        'sources': srcs, 'tag': tag, 'tag_cls': tag_cls, 'cat': cat,
        'hook': hook, 'correction': corr, 'filters': flts,
    }


# ---------------------------------------------------------------------------
# 1. VERIFIED PT8 FINAL (Model A — 25 MCQs + 30 T/F ticked by Dr. Hanoura)
# ---------------------------------------------------------------------------
ITEMS = [
    q_mcq('nu_p8_m1', 'A balanced diet should contain:',
          ['Carbohydrates, protein and fats', 'Vitamins, minerals and water', 'Both a and b', 'Neither a nor b'], 2,
          ['PT8 Final A #1', 'PT Answer Bank #1'], 'basics', ['past', 'core'],
          hook='الـ 6 عناصر الأساسية في أي Balanced diet: Carbs, Fat, Protein, Vitamins, Minerals, Water.'),
    q_mcq('nu_p8_m2', 'Healthy eating goals include:',
          ['Improve health', 'Increase happiness', 'Prevention of many chronic diseases', 'All of the above'], 3,
          ['PT8 Final A #2', 'PT Answer Bank'], 'healthy', ['past', 'core']),
    q_mcq('nu_p8_m3', 'From Harvard School of Public Health recommendation of a healthy diet are:',
          ['Whole grains, vegetables, fruits and beans as good carbohydrates',
           'Red meat as a good protein',
           'Saturated and trans fat as healthy fat',
           'Sugary drinks, coffee, tea and sweeteners as fluid source'], 0,
          ['PT8 Final A #3', 'PT Answer Bank'], 'healthy', ['past', 'core'],
          hook='هارفارد: أبعد عن Red meat وTrans fat والمشروبات السكرية.'),
    q_mcq('nu_p8_m4', 'Cracks and sores in mouth and lips, increased sensitivity to light, dermatitis and flaking of skin around nose, eyebrows, and earlobes are all symptoms of:',
          ['Hyperphosphatemia', 'Hypokalemia', 'Beri Beri', 'Ariboflavinosis'], 3,
          ['PT8 Final A #4', 'PT Answer Bank #8'], 'vitamins', ['past', 'core'],
          hook='Ariboflavinosis = نقص Vitamin B2 (Riboflavin).'),
    q_mcq('nu_p8_m5', 'Poor wound healing, weakened blood vessels, bone fractures, bleeding gums, and loose teeth are symptoms due to deficiency of:',
          ['Zinc', 'Vitamin B-1', 'Vitamin B-6', 'None of the above'], 3,
          ['PT8 Final A #5', 'PT Answer Bank #9'], 'vitamins', ['past', 'core'],
          hook='دي أعراض Scurvy (نقص Vitamin C) — مش موجودة في الاختيارات فالحل D: None of the above!'),
    q_mcq('nu_p8_m6', 'Night blindness, xerophthalmia and permanent blindness are symptoms of:',
          ['Vitamin A deficiency', 'Zinc toxicity', 'Selenium reduction in diet', 'Copper over upper intake level'], 0,
          ['PT8 Final A #6', 'PT10 #44', 'PT Answer Bank #10'], 'vitamins', ['past', 'core']),
    q_mcq('nu_p8_m7', 'Rickets, osteomalacia and osteoporosis are due to deficiency of:',
          ['Vitamin B complex', 'Phosphorus and magnesium', 'Vitamin D and calcium', 'Vitamin E'], 2,
          ['PT8 Final A #7', 'PT Answer Bank #11'], 'vitamins', ['past', 'core']),
    q_mcq('nu_p8_m8', 'Wilson and Menkes disease is due to:',
          ['Zinc toxicity', 'Selenium deficiency', 'Copper deficiency', 'Chromium over intake'], 2,
          ['PT8 Final A #8', 'PT Answer Bank #14'], 'minerals', ['past', 'core'],
          hook='مفتاح PT8 وPT Answer Bank مختار Copper deficiency (مع إن علمياً Wilson تراكم نحاس وMenkes نقص — احفظها كما في كتاب الدكتور).',
          corr='ملاحظة من الامتحانات: كتاب الدكتور حاطط Wilson & Menkes تحت Copper.'),
    q_mcq('nu_p8_m9', 'Antioxidant that neutralizes reactive oxygen compounds and protects cells from damage caused by heavy metals, such as lead and mercury:',
          ['Vitamin C', 'Vitamin K', 'Vitamin E', 'Vitamin B12'], 2,
          ['PT8 Final A #9', 'PT Answer Bank #12'], 'antiox', ['past', 'core'],
          hook='Vitamin E هو الـ primary fat-soluble antioxidant اللي بيحمي من heavy metals.'),
    q_mcq('nu_p8_m10', 'Fish, seafood, seaweed, and plants grown close to the sea are all a rich dietary source of:',
          ['Iron', 'Iodine', 'Chromium', 'Vitamin C'], 1,
          ['PT8 Final A #10', 'PT Answer Bank #15'], 'minerals', ['past', 'core']),
    q_mcq('nu_p8_m11', 'Viscous dietary fibers such as that in guar, pectin, and legumes (though carbohydrates):',
          ['Improve diabetic control', 'Reduce LDL cholesterol', 'Increase water intake', 'All of the above'], 3,
          ['PT8 Final A #11', 'PT Answer Bank #13'], 'chronic', ['past', 'core']),
    q_mcq('nu_p8_m12', 'Non-insulin dependent diabetes (NIDDM) treatment includes:',
          ['Reduce body weight', 'Reduce polyunsaturated fat', 'Emphasize high glycemic index foods', 'All of the above'], 0,
          ['PT8 Final A #12', 'PT Answer Bank #14'], 'chronic', ['past', 'core'],
          hook='أهم علاج لـ Type 2 DM = Reduce body weight (وقلل saturated fat واستخدم low GI).'),
    q_mcq('nu_p8_m13', 'What does water do?',
          ['Transports nutrients and provides structure',
           'Involved in chemical reactions in the body, and regulates body temperature',
           'Both a and b', 'None of the above'], 2,
          ['PT8 Final A #13', 'PT Answer Bank #15'], 'water', ['past', 'core']),
    q_mcq('nu_p8_m14', 'Causes of gallstones formation:',
          ['Rapid weight loss',
           'During fasting the gall bladder does not contract normally',
           'Vegetarian and high cereal fiber diets',
           'All of the above'], 3,
          ['PT8 Final A #14', 'PT Answer Bank #16'], 'chronic', ['past', 'core'],
          hook='مظلّل D: All of the above في نموذج PT8 (ورقة الإجابة الرسمية).'),
    q_mcq('nu_p8_m15', 'To avoid dehydration with exercise, person should intake fluid for about:',
          ['2 cups before exercise', '0.2–0.4 L every 15–20 minutes', '2–3 cups for each pound lost post exercise', 'All of the above'], 3,
          ['PT8 Final A #15', 'PT Answer Bank'], 'water', ['past', 'core'],
          hook='الأرقام دي أساسية في السؤال المقالي: Water during exercise!'),
    q_mcq('nu_p8_m16', 'Which of the following diet lifestyle changes provides larger outcomes to fight against LDL cholesterol and CHD?',
          ['Dietary cholesterol less than 200 mg/day', 'Viscous fiber 5–10 g/day', 'Plant sterol or ester 2 g/day', 'All of the above'], 2,
          ['PT8 Final A #16', 'PT10 #37', 'PT11 Recall'], 'chronic', ['past', 'core'],
          hook='متعلّم (C) في PT8 — Plant sterol/ester 2 g/day بيقلل LDL بنسبة 6–15%.',
          corr='في PT8 Model A متعلّم C (Plant sterol or ester 2 g/day) لأن تأثيرها الأكبر، بينما في نسخة PT Answer Bank ممكن يظهر All of the above.'),
    q_mcq('nu_p8_m17', 'The Current National Guideline of Lifestyle Modification for BP:',
          ['Adopt DASH eating plan', 'Weight reduction', 'Physical activity', 'All of the above'], 3,
          ['PT8 Final A #17', 'PT Answer Bank #19'], 'chronic', ['past', 'core']),
    q_mcq('nu_p8_m18', 'The DASH eating plan should contain:',
          ['6–8 daily servings of grain', '2–3 daily servings of vegetables and fruits', '2–3 daily servings of nuts and legumes', '4–5 daily servings of fats and oils'], 0,
          ['PT8 Final A #18', 'PT Answer Bank #20'], 'chronic', ['past', 'core'],
          hook='الصح 6–8 servings of grains يومياً (الخضار والفواكه 4–5 لكل واحد، والمكسرات 4–5 أسبوعياً).'),
    q_mcq('nu_p8_m19', 'Sodium has a direct relationship on blood pressure as it causes:',
          ['Salt and water retention', 'Increase blood volume', 'Denormalization of blood pressure regulating hormones', 'All of the above'], 3,
          ['PT8 Final A #19', 'PT Answer Bank #21'], 'chronic', ['past', 'core']),
    q_mcq('nu_p8_m20', 'Potential mechanisms for the positive effect of weight loss on BP include:',
          ['Stimulation of sympathetic nervous system activity', 'Increased insulin resistance', 'Normalization of BP regulating hormones', 'Increased body sodium stores'], 2,
          ['PT8 Final A #20', 'PT Answer Bank #22'], 'chronic', ['past', 'core'],
          hook='خسارة الوزن بتقلل الـ SNS والـ insulin resistance والـ sodium، وبتظبط هرمونات الضغط.'),
    q_mcq('nu_p8_m21', 'Weight gain in adult life increases the risk of postmenopausal breast cancer due to increase of estrogen level; protective food includes:',
          ['Red meat and eggs', 'Wheat fiber and soya', 'Dietary fat', 'Low skim milk and cheese'], 1,
          ['PT8 Final A #21', 'PT Answer Bank #23'], 'cancer', ['past', 'core']),
    q_mcq('nu_p8_m22', 'Food safety in pregnancy includes:',
          ['Stress on milk, soft cheeses and raw eggs — danger of listeria and salmonella is more serious',
           'Pre-cooked foods (e.g., pies) should be thoroughly re-heated before eating',
           'Retinoic acid above 10,000 IU to avoid birth defects',
           'None of the above'], 1,
          ['PT8 Final A #22', 'PT Answer Bank #23'], 'preg', ['past', 'core'],
          hook='متعلّم (B) في PT8 — تسخين الأكل المطبوخ مسبقاً كويس جداً (الجبن الطري والبيض الني يتمنعوا، وزيادة Retinoic acid بتعمل تشوهات).'),
    q_mcq('nu_p8_m23', 'In early pregnancy as it requires increase in some nutrients, also increase in another in excess amount may be fatal for the newborns especially:',
          ['Vitamin B complex', 'Vitamin C', 'Vitamin E', 'Selenium'], 3,
          ['PT8 Final A #23', 'PT Answer Bank #25'], 'preg', ['past', 'core'],
          hook='متعلّم (D) Selenium في مفتاح PT8 الرسمي.'),
    q_mcq('nu_p8_m24', 'Salted fish, bacon, pickles, leftover food are a contaminated source for a potent mutagen:',
          ['Nitrosamine', 'Molybdenum', 'Selenium', 'None of the above'], 0,
          ['PT8 Final A #24', 'PT10 #30', 'PT Answer Bank #25'], 'cancer', ['past', 'core'],
          hook='Nitrosamine في المملحات والمخللات، وAflatoxin في الأكل المعفن!'),
    q_mcq('nu_p8_m25', 'Mouldy food (Chinese) is carcinogenic as it contains a potent mutagen:',
          ['Molybdenum', 'Aflatoxin', 'Garlic and green tea', 'All of the above'], 1,
          ['PT8 Final A #25', 'PT Answer Bank #22'], 'cancer', ['past', 'core']),

    # ---- PT8 FINAL MODEL A: 30 VERIFIED TRUE/FALSE ----
    q_tf('nu_p8_t1', 'Well-developed body, ideal weight for height and body composition, good muscle development, smooth and clear skin and clear and bright eyes are a sign of over nutrition.',
         False, ['PT8 Final A #26', 'PT Answer Bank'], 'basics', ['past', 'core'],
         hook='دي علامات Optimal nutrition مش Over nutrition.'),
    q_tf('nu_p8_t2', 'Calorie have been used as a guide to determine energy intakes for groups of normal, healthy people, at levels well above those estimated to minimize deficiency syndromes.',
         False, ['PT8 Final A #27', 'PT Answer Bank #2'], 'basics', ['past', 'core'],
         hook='ده تعريف الـ RDA مش Calorie.'),
    q_tf('nu_p8_t3', 'Fat is the primary source of fuel for heat and energy while carbohydrate is the most efficient form of energy.',
         False, ['PT8 Final A #28', 'PT Answer Bank #3'], 'basics', ['past', 'core'],
         hook='عكسهم! Carbohydrate = primary source، Fat = most efficient form.'),
    q_tf('nu_p8_t4', 'Water, soluble and insoluble fiber, various antioxidants and other phytonutrients are classified as a protective nutrient.',
         True, ['PT8 Final A #29', 'PT Answer Bank #4'], 'basics', ['past', 'core']),
    q_tf('nu_p8_t5', 'Excessive amounts of arachidonic acid (AA) can promote inflammations that may cause arthritis, artery diseases or even cancer.',
         True, ['PT8 Final A #30', 'PT10 #46', 'PT Answer Bank #5'], 'chronic', ['past', 'core']),
    q_tf('nu_p8_t6', 'People with chronic renal disease or diabetes appear to be at particular risk of death from hyperkalemia, because of the risk of sudden cardiac arrest.',
         True, ['PT8 Final A #31', 'PT Answer Bank #6'], 'minerals', ['past', 'core']),
    q_tf('nu_p8_t7', 'The most serious adverse effect of abnormally elevated blood levels of phosphate (hyperphosphatemia) is the calcification of non-skeletal tissues, most commonly the kidneys.',
         True, ['PT8 Final A #32', 'PT Answer Bank #7'], 'minerals', ['past', 'core']),
    q_tf('nu_p8_t8', 'The earliest symptoms of vitamin B12 deficiency are depression and weakness.',
         False, ['PT8 Final A #33', 'PT Answer Bank #8'], 'vitamins', ['past', 'core'],
         hook='دي أعراض نقص Thiamine (Vitamin B1) مش B12.'),
    q_tf('nu_p8_t9', 'Large doses of nicotinic acid (vitamin B1) can cause dilation of blood vessels and potentially painful tingling, diarrhea, nausea, vomiting, and long-term liver damage.',
         False, ['PT8 Final A #34'], 'vitamins', ['past', 'core'],
         hook='Nicotinic acid هو Vitamin B3 (Niacin) مش Vitamin B1! عشان كده في PT8 متعلّمة ✗.',
         corr='انتبه للفخ: الجملة لو مكتوب فيها nicotinic acid لوحدها (زي PT Answer Bank #9) تبقى True، لكن لو كاتبة بين قوسين (vitamin B1) زي ورقة PT8 تبقى False!'),
    q_tf('nu_p8_t10', 'Whole grains, soybeans, sunflower seeds, and some fruits and vegetables such as bananas, broccoli, and spinach are a good source for vitamin B-12.',
         False, ['PT8 Final A #35', 'PT Answer Bank #10'], 'vitamins', ['past', 'core'],
         hook='Vitamin B12 موجود في المنتجات الحيوانية بس (مش النباتية).'),
    q_tf('nu_p8_t11', 'It is important to provide folic acid at large doses in diet for pregnant women, so as to prevent neural tube deficits in new-born.',
         True, ['PT8 Final A #36', 'PT Answer Bank #11'], 'preg', ['past', 'core']),
    q_tf('nu_p8_t12', 'Omega 3 is a saturated fatty acid that can be synthesized by the body and plays a role in reducing total and LDL cholesterol.',
         False, ['PT8 Final A #37', 'PT Answer Bank'], 'basics', ['past', 'core'],
         hook='Omega-3 ده essential PUFA (غير مشبع ومش بيتصنع في الجسم).'),
    q_tf('nu_p8_t13', 'The typical syndrome of zinc deficiency consists of growth retardation, hypogonadism and anemia.',
         True, ['PT8 Final A #38', 'PT Answer Bank #13'], 'minerals', ['past', 'core']),
    q_tf('nu_p8_t14', 'On vegetarian and high cereal fiber diets, the subject is more likely to develop gallbladder stones and reduced HDL cholesterol.',
         False, ['PT8 Final A #39', 'PT Answer Bank'], 'chronic', ['past', 'core'],
         hook='متعلّم ✗ في PT8 — النظام النباتي والألياف بيقللوا الحصوات مش بيزودوها (ورقة PT8).'),
    q_tf('nu_p8_t15', 'Water intake increased in cases of: increase protein in diet, increase salt, during weight loss and in cold environment.',
         False, ['PT8 Final A #40', 'PT Answer Bank #15'], 'water', ['past', 'core'],
         hook='الغلط في كلمة cold environment (الصح hot environment).'),
    q_tf('nu_p8_t16', 'Infants, elderly and athletes are at a high risk for water intoxication.',
         False, ['PT8 Final A #41', 'PT Answer Bank #16'], 'water', ['past', 'core'],
         hook='معرضين للـ dehydration مش water intoxication.'),
    q_tf('nu_p8_t17', 'HDL-cholesterols tend to be lower in overweight, diabetes, smoke and low carb (that is, high fat) diet.',
         False, ['PT8 Final A #42', 'PT Answer Bank #17'], 'chronic', ['past', 'core'],
         hook='الـ HDL بيقل مع high carb (low fat) diet، مش low carb!'),
    q_tf('nu_p8_t18', 'Coronary heart disease usually affects women at older ages than men.',
         True, ['PT8 Final A #43', 'PT Answer Bank #18'], 'chronic', ['past', 'core']),
    q_tf('nu_p8_t19', 'The principal antioxidant in LDL cholesterol is vitamin C so as to provide some protections against CHD.',
         False, ['PT8 Final A #44', 'PT Answer Bank #19'], 'antiox', ['past', 'core'],
         hook='الصح Vitamin E (لأنه fat-soluble).'),
    q_tf('nu_p8_t20', 'Viscous dietary fibers such as that in guar, pectin, and legumes improve diabetic control, while eating sugar causes diabetes.',
         False, ['PT8 Final A #45', 'PT Answer Bank #20'], 'chronic', ['past', 'core'],
         hook='أكل السكر نفسه مش سبب مباشر للـ diabetes (السبب سمنة ومقاومة إنسولين أو وراثة).'),
    q_tf('nu_p8_t21', 'The overall goal of therapy for diabetes is to normalize metabolism with emphasis on blood glucose, LDL cholesterol and blood pressure.',
         True, ['PT8 Final A #46', 'PT10 #5', 'PT Answer Bank #21'], 'chronic', ['past', 'core']),
    q_tf('nu_p8_t22', 'In obese diabetic patients, 7% weight loss may result in 16% reduction of diabetic risk and 5–20 mmHg reduction in blood pressure.',
         False, ['PT8 Final A #47', 'PT10 #45'], 'chronic', ['past', 'core'],
         hook='1 kg خسارة = 16% reduction in diabetes risk و 1 mmHg reduction in BP (و10 kg = 5–20 mmHg).'),
    q_tf('nu_p8_t23', 'Breast feeding reduces the risk of gastrointestinal, respiratory and other infections (otitis media, meningitis, UTI), childhood lymphomas, early allergic diseases, and type 1 diabetes.',
         True, ['PT8 Final A #48', 'PT10 #9', 'PT Answer Bank #23'], 'preg', ['past', 'core']),
    q_tf('nu_p8_t24', 'Bottle feeding nutrient composition is the standard against which infant formulas for breast milk feeding must be judged.',
         False, ['PT8 Final A #49', 'PT Answer Bank #24'], 'preg', ['past', 'core'],
         hook='العكس! Breast milk هو الـ standard.'),
    q_tf('nu_p8_t25', 'Recommended daily intakes for six critical nutrients in pregnancy are doubled as she eats for two.',
         False, ['PT8 Final A #50', 'PT Answer Bank #25'], 'preg', ['past', 'core'],
         hook='بتزيد الضعف لـ Folate & Iron بس (مش 6 nutrients ومش أكل لفردين).'),
    q_tf('nu_p8_t26', 'Wheat bran plus low fat prevented polyp development, while vitamin E is ineffective.',
         True, ['PT8 Final A #52', 'PT10 #28', 'PT Answer Bank #27'], 'cancer', ['past', 'core']),
    q_tf('nu_p8_t27', 'The normal calcium, low protein and low salt diet reduce urinary excretion of both calcium and oxalate.',
         True, ['PT8 Final A #53', 'PT Answer Bank #28'], 'chronic', ['past', 'core']),
    q_tf('nu_p8_t28', 'In treatment of DM, macronutrient intake may vary based on matching insulin to lifestyle in type 1 diabetes and weight loss in type 2 diabetes.',
         True, ['PT8 Final A #54', 'PT Answer Bank #29'], 'chronic', ['past', 'core']),
    q_tf('nu_p8_t29', 'Idiopathic hemochromatosis is associated with diabetes mellitus due to excessive zinc deposition in the pancreas and the destruction of beta cells.',
         False, ['PT8 Final A #55', 'PT Answer Bank #30'], 'chronic', ['past', 'core'],
         hook='الغلط في كلمة zinc (الصح IRON deposition).'),
    q_tf('nu_p8_t30', 'Retinoids are toxic in large doses while carotenoids are not.',
         True, ['PT Answer Bank #12'], 'vitamins', ['past', 'core']),

    # -----------------------------------------------------------------------
    # 2. PT11 FINAL RECALLS (Jan 11 comments — exact high-priority items!)
    # -----------------------------------------------------------------------
    q_mcq('nu_p11_1', 'Minimum amount of water / weight loss that causes impaired physical and cognitive performance:',
          ['0.5–1%', '2–3%', '5–7%', '10–20%'], 1,
          ['PT11 Recall', 'Mid Compilation'], 'water', ['pt11', 'core'], tag='PT11 Recall', tag_cls='pill-new',
          hook='2–3% = الأداء يقل · ≥3% = heat exhaustion · 10–20% = death.'),
    q_mcq('nu_p11_2', 'Ginkgo biloba improves cognitive function primarily through:',
          ['Reducing blood glucose', 'Improving blood flow to the brain', 'Increasing iron absorption', 'Lowering calcium'], 1,
          ['PT11 Recall', 'PT10 #41'], 'supp', ['pt11', 'core'], tag='PT11 · PT10', tag_cls='pill-new'),
    q_mcq('nu_p11_3', 'Most abundant antioxidant catechin found in green tea (p.99):',
          ['Lutein', 'Curcumin', 'EGCG', 'CoQ10'], 2,
          ['PT11 Recall', 'PT10 #21'], 'antiox', ['pt11', 'core'], tag='PT11 · PT10', tag_cls='pill-new',
          hook='EGCG = Epigallocatechin gallate (الأكثر وفرة والأشهر في الشاي الأخضر).'),
    q_mcq('nu_p11_4', 'Antioxidant carotenoid present in colorful fruits and vegetables (p.87):',
          ['Lutein', 'Vitamin B12', 'Zinc', 'Selenium'], 0,
          ['PT11 Recall'], 'antiox', ['pt11', 'core'], tag='PT11 Recall', tag_cls='pill-new'),
    q_mcq('nu_p11_5', 'The Recommended Dietary Allowance (RDA) for carbohydrate is set at …… for adults and children; below it results in ketosis / fat used as fuel:',
          ['50 g/day', '130 g/day', '250 g/day', '350 g/day'], 1,
          ['PT11 Recall', 'PT Answer Bank #6'], 'basics', ['pt11', 'core'], tag='PT11 · Bank', tag_cls='pill-new'),
    q_mcq('nu_p11_6', 'What is the recommended intake of plant sterols/esters for achieving a 6–15% reduction in LDL cholesterol?',
          ['0.5 g/day', '2 g/day', '5 g/day', '10 g/day'], 1,
          ['PT11 Recall', 'PT10 #37'], 'chronic', ['pt11', 'core'], tag='PT11 · PT10', tag_cls='pill-new'),
    q_tf('nu_p11_t1', 'Copper and zinc combined help reduce the risk of age-related macular degeneration (AMD).',
         True, ['PT11 Recall', 'PT10 #23'], 'supp', ['pt11', 'core'], tag='PT11 · PT10', tag_cls='pill-new'),
    q_tf('nu_p11_t2', 'Curcumin (turmeric) has anti-inflammatory properties (p.111).',
         True, ['PT11 Recall'], 'supp', ['pt11', 'core'], tag='PT11 Recall', tag_cls='pill-new',
         hook='في PT11 جه الفخ بعبارة isn\'t anti-inflammatory — ركّز في النفي!'),
    q_tf('nu_p11_t3', 'Proteolytic enzymes have anti-inflammatory properties and reduce muscle soreness (p.107), and magnesium prevents muscle cramping.',
         True, ['PT11 Recall', 'PT10 #43'], 'supp', ['pt11', 'core'], tag='PT11 · PT10', tag_cls='pill-new'),
    q_tf('nu_p11_t4', 'High intake of cereal fibers decreases the incidence of urinary calcium stones (p.155).',
         True, ['PT11 Recall'], 'chronic', ['pt11', 'core'], tag='PT11 Recall', tag_cls='pill-new',
         hook='علاقة عكسية ص 155: زيادة الـ cereal fiber تقلل urinary calcium stones.'),
    q_tf('nu_p11_t5', 'Increasing reabsorption of estrogen is the mechanism by which wheat fiber reduces breast cancer risk.',
         False, ['PT11 Recall'], 'cancer', ['pt11', 'core'], tag='PT11 Recall', tag_cls='pill-new',
         hook='فخ PT11! Wheat fiber يقلل إعادة امتصاص الإستروجين (binds & excretes estrogen)، مش بيزوده.'),
    q_tf('nu_p11_t6', 'Type 1 diabetes mellitus has a stronger hereditary profile than Type 2 diabetes mellitus.',
         False, ['PT11 Recall'], 'chronic', ['pt11', 'core'], tag='PT11 Recall', tag_cls='pill-new',
         hook='العكس! Type 2 DM عنده hereditary/genetic profile أقوى من Type 1.'),

    # -----------------------------------------------------------------------
    # 3. PT10 FINAL HANDWRITTEN UNIQUE QUESTIONS (with 3 Official Errata)
    # -----------------------------------------------------------------------
    q_mcq('nu_p10_1', 'Which water- and fat-soluble antioxidant has a potential neuroprotective effect?',
          ['Vitamin C', 'Alpha-lipoic acid', 'Beta-carotene', 'Vitamin D'], 1,
          ['PT10 #2'], 'antiox', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_mcq('nu_p10_2', 'Which trace mineral may help improve insulin sensitivity and regulate blood sugar level?',
          ['Copper', 'Iodine', 'Chromium', 'Sodium'], 2,
          ['PT10 #8', 'PT Answer Bank #5'], 'minerals', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber',
          hook='نفس سؤال PT Answer Bank: نقص Chromium → elevated blood glucose & insulin.'),
    q_mcq('nu_p10_3', 'Which dietary fiber type produces a moderate reduction in plasma cholesterol? (Errata Q26)',
          ['Wheat fiber', 'Cellulose', 'Oat fiber', 'Lignin'], 2,
          ['PT10 #26 (Errata C)'], 'chronic', ['past', 'core'], tag='PT10 Errata', tag_cls='pill-amber',
          hook='تعديل PT10 Q26 الرسمي = C (Oat fiber) لأن فيها soluble viscous fiber (beta-glucan).',
          corr='تصحيح PT10 #26: الإجابة الصح C (Oat fiber) — مش wheat fiber.'),
    q_mcq('nu_p10_4', 'What is the primary concern associated with excess amounts of linoleic acid? (Errata Q32)',
          ['Hypoglycemia', 'Promotion of inflammation and related diseases', 'Calcium kidney stones', 'Vitamin B12 deficiency'], 1,
          ['PT10 #32 (Errata)'], 'basics', ['past', 'core'], tag='PT10 Errata', tag_cls='pill-amber',
          hook='Linoleic acid (omega-6) زيادة ← arachidonic acid ← inflammation.',
          corr='تصحيح PT10 #32: النص الرسمي = promotion of inflammation and related diseases.'),
    q_mcq('nu_p10_5', 'What is the primary mechanism by which saturated fatty acids affect LDL cholesterol?',
          ['Increase cholesterol absorption', 'Upregulate LDL receptor', 'Enhance reverse cholesterol transport', 'Downregulate LDL receptor'], 3,
          ['PT10 #33'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber',
          hook='الميكانيزم الأساسي: Downregulate LDL receptors على خلايا الكبد ← يعلى LDL في الدم.'),
    q_mcq('nu_p10_6', 'What is the primary role of angiotensin in regulating blood pressure?',
          ['Increase sodium excretion and vasodilation', 'Increase sodium reabsorption and cause blood vessel constriction', 'Decrease blood volume', 'Lower aldosterone'], 1,
          ['PT10 #39'], 'water', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_mcq('nu_p10_7', 'What is the primary role of Coenzyme Q10 (CoQ10) in cardiovascular health?',
          ['Bone mineralization', 'Produce cellular energy and support heart health', 'Blood clotting', 'Calcium excretion'], 1,
          ['PT10 #20'], 'supp', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_mcq('nu_p10_8', 'What role does MSM (methylsulfonylmethane) play in joint health?',
          ['Increases joint stiffness', 'Reduces inflammation', 'Causes osteoporosis', 'Blocks vitamin D'], 1,
          ['PT10 #17'], 'supp', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_mcq('nu_p10_9', 'Which dietary factor is inversely associated with blood pressure?',
          ['Sodium', 'Calcium', 'Trans fat', 'Saturated fat'], 1,
          ['PT10 #16'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_mcq('nu_p10_10', 'Which minerals are considered key antioxidant minerals?',
          ['Sodium and chloride', 'Selenium and zinc', 'Calcium and iron', 'Potassium and phosphorus'], 1,
          ['PT10 #4'], 'antiox', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_mcq('nu_p10_11', 'What is salt sensitivity in the context of hypertension?',
          ['Complete allergy to sodium', 'Mean arterial pressure reduction in response to salt reduction', 'Elevated blood glucose after salt', 'Reduced urine volume in winter'], 1,
          ['PT10 #27'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_tf('nu_p10_t1', 'Individuals with a BMI less than 30 kg/m² showed minimal effect on the action of insulin. (Errata Q36)',
         False, ['PT10 #36 (Errata F)'], 'chronic', ['past', 'core'], tag='PT10 Errata', tag_cls='pill-amber',
         corr='تصحيح PT10 #36: الإجابة الصح False.'),
    q_tf('nu_p10_t2', 'Filtered coffee contains cafestol and kahweol that raise plasma total and LDL cholesterol.',
         False, ['PT10 #6'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber',
         hook='القهوة الـ UNFILTERED (المش متصفية، زي التركي/French press) هي اللي بتحتوي cafestol وkahweol.'),
    q_tf('nu_p10_t3', 'High plasma homocysteine is one of the three best-established risk factors for CHD.',
         False, ['PT10 #38'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber',
         hook='التلاتة الأساسيين: Elevated LDL · Cigarette smoking · High blood pressure (الـ homocysteine مش منهم).'),
    q_tf('nu_p10_t4', 'The glycemic effect of sucrose is higher than most starchy foods (white bread / rice).',
         False, ['PT10 #34'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_tf('nu_p10_t5', 'Phytosterols compete with cholesterol for absorption in the digestive system, providing protection against CHD.',
         True, ['PT10 #48'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_tf('nu_p10_t6', 'Hypertension is NOT a cause of coronary artery disease.',
         False, ['PT10 #48'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_tf('nu_p10_t7', 'Consuming 1/4 cup dried fruit is considered one serving from the fruit group, while 1/2 cup cooked rice is one serving from the grain group.',
         True, ['PT10 #49'], 'healthy', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_tf('nu_p10_t8', 'Wheat fiber (such as that found in bran or whole meal) has a stronger cholesterol-lowering effect than saturated fat reduction.',
         False, ['PT10 #22'], 'chronic', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber'),
    q_tf('nu_p10_t9', 'During pregnancy, calcium absorption becomes less efficient, requiring extra vitamin D.',
         False, ['PT10 #29'], 'preg', ['past', 'core'], tag='PT10 Final', tag_cls='pill-amber',
         hook='في الحمل امتصاص الكالسيوم بيبقى MORE efficient (مش less).'),

    # -----------------------------------------------------------------------
    # 4. EXTRA VERIFIED ITEMS FROM PT ANSWER BANK (p.2–10)
    # -----------------------------------------------------------------------
    q_mcq('nu_bk_1', 'Basic functions of food are:',
          ['Provide energy', 'Build tissues', 'Regulate metabolic process', 'All of the above'], 3,
          ['PT Answer Bank #2'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_2', 'Tissue building is the primary function of:',
          ['Carbohydrates', 'Proteins', 'Fat', 'Vitamins and minerals'], 1,
          ['PT Answer Bank #3'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_3', 'Regulation and control of metabolism is the function of:',
          ['Carbohydrates', 'Proteins', 'Fat', 'Vitamins and minerals'], 3,
          ['PT Answer Bank Exam3 #3'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_4', 'Nutritional reserves are depleted, insufficient intake to meet daily needs or added stress, especially affects most vulnerable and can occur in hospitals — these characterize:',
          ['Optimal nutrition', 'Malnutrition', 'Undernutrition', 'Over nutrition'], 2,
          ['PT Answer Bank #5'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_5', 'Deficiency of …… results in Marasmus and Kwashiorkor.',
          ['Selenium', 'Protein', 'Fat', 'Copper'], 1,
          ['PT Answer Bank #7', 'PT10 #7'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_6', 'Components of Total Energy Expenditure (TEE) include:',
          ['Physical activity', 'Thermic effect of food', 'Basal metabolic rate', 'All of the above'], 3,
          ['PT Answer Bank Exam3 #17'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_7', 'Which dietary component highly increases plasma LDL-cholesterol?',
          ['Phytosterols', 'Trans fatty acids', 'Monounsaturated fatty acids', 'Dietary fibers'], 1,
          ['PT Answer Bank Exam3 #18'], 'chronic', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_8', 'Maintain the right balance of fluid, transmit nerve impulse and influence muscle contraction and relaxation are functions of:',
          ['Zinc', 'Sodium', 'Vitamin K', 'Iron'], 1,
          ['PT Answer Bank Exam2 #7'], 'minerals', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_9', 'Vitamin needed to prevent coagulation defect due to hypoprothrombinemia (hemorrhagic disease of newborn):',
          ['Iron', 'Vitamin K', 'Folic acid', 'Copper'], 1,
          ['PT Answer Bank Exam3 #13'], 'vitamins', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_10', 'Main dietary source of Omega-3 fatty acids is:',
          ['Full fat milk', 'Whole grain', 'Fish and seafood', 'Red meat and poultry'], 2,
          ['PT Answer Bank Exam2 #5'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_mcq('nu_bk_11', 'Macro-minerals required in large amounts include:',
          ['Calcium', 'Copper', 'Both a and b', 'Neither a nor b'], 0,
          ['PT Answer Bank Exam2 #4'], 'minerals', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_tf('nu_bk_t1', 'Calorie is the amount of heat required to raise the temperature of 1 kg of water by 1°C.',
         True, ['PT Answer Bank Exam2 #1'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_tf('nu_bk_t2', 'Essential nutrients cannot be synthesized by the body and must be consumed in the diet.',
         True, ['PT Answer Bank Exam2 #4'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_tf('nu_bk_t3', 'Plant food is the main dietary source of retinoids, while animal food is the source of carotenoids.',
         False, ['PT Answer Bank Exam2 #5'], 'vitamins', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot',
         hook='العكس! Animal = retinoids، Plant = carotenoids.'),
    q_tf('nu_bk_t4', 'The earliest symptoms of thiamine (vitamin B1) deficiency are depression and weakness.',
         True, ['PT Answer Bank Exam2 #9'], 'vitamins', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_tf('nu_bk_t5', 'Nutrition studies the interaction between the individual and the environment mediated by food.',
         True, ['PT Answer Bank Exam2 #7'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_tf('nu_bk_t6', 'Copper is needed to maintain normal function of insulin.',
         False, ['PT Answer Bank #14'], 'minerals', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot',
         hook='Chromium (مش Copper) هو اللي بيحافظ على شغل الـ insulin.'),
    q_tf('nu_bk_t7', 'Refined grain is a good source for niacin and beta-carotene.',
         False, ['PT Answer Bank Exam2 #2'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
    q_tf('nu_bk_t8', 'There is a connection between lifetime nutritional habits and chronic diseases (CVD, diabetes, cancer).',
         True, ['PT Answer Bank #1'], 'basics', ['past', 'core'], tag='Answer Bank', tag_cls='pill-hot'),
]


def load_mid_water_healthy():
    """Import curated Lec 5 (Water/Beverages) & Lec 6 (Healthy Eating/Pyramid) items from local midterm JSON."""
    if not os.path.exists(MID_JSON):
        return []
    with open(MID_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)
    out = []
    skip_titles = {'⚠️ زيادة (مش في الكتاب) — Milk, meat & fats'}
    for sec in data.get('sections', []):
        for g in sec.get('mcqGroups', []):
            gt = g.get('title', '')
            if gt in skip_titles:
                continue
            is_tf = 'true or false' in gt.lower()
            for q in g.get('questions', []):
                if not q.get('badge') and not is_tf:
                    continue
                opts = ['True', 'False'] if is_tf else q['options']
                uid = 'nu_mid_' + q['id'].replace('-', '_')
                out.append({
                    'uid': uid,
                    'kind': 'tf' if is_tf else 'mcq',
                    'text': q['text'],
                    'options': opts,
                    'correctIndex': q['correctIndex'],
                    'sources': [f'Mid Compilation ({gt})'],
                    'tag': 'Water/Pyramid',
                    'tag_cls': 'pill-blue',
                    'cat': 'water' if 'water' in gt.lower() or 'beverage' in gt.lower() else 'healthy',
                    'hook': q.get('explanation', ''),
                    'correction': '',
                    'filters': ['mid'],
                })
    return out


# ---------------------------------------------------------------------------
# 5. 18 PRIORITY-RANKED WRITTEN / SHORT-NOTE QUESTIONS (5×7 = 35 MARKS!)
# ---------------------------------------------------------------------------
WRITTEN = [
    {
        'id': 'nw1', 'rank': 1, 'tier': 't1', 'past_tag': 'PT11 + PT10 Written',
        'title': 'Nutrients in a Balanced Diet (6 Essential Classes)',
        'mnemonic': 'كل فيل بيحب فيتامينات ومية ودهون = C · F · P · V · M · W',
        'html': '<ul><li><b>Macronutrients (energy-yielding):</b> Carbohydrates (primary fuel), Fats / Lipids (most efficient energy), Proteins (tissue building &amp; repair).</li><li><b>Micronutrients:</b> Vitamins (fat-soluble ADEK, water-soluble B &amp; C), Minerals (macro &amp; micro/trace).</li><li><b>Water:</b> Essential solvent, transport, thermoregulation (~60% of body weight).</li></ul>',
        'tip': 'جه في PT10 و PT11 ورا بعض — أضمن 7 درجات لو كتبت التقسيمة دي واضحة.',
        'filters': ['written_t1', 'written_past'],
    },
    {
        'id': 'nw2', 'rank': 2, 'tier': 't1', 'past_tag': 'PT11 Written',
        'title': 'Basic Functions of Food',
        'mnemonic': 'طاقة · بناء · تنظيم = E · B · R',
        'html': '<ol><li><b>Provide energy (heat &amp; fuel):</b> Carbohydrates (primary source), Fats (most concentrated), Proteins (backup).</li><li><b>Build &amp; repair body tissues:</b> Proteins, Calcium/Phosphorus (bones/teeth), Iron (blood), Water.</li><li><b>Regulate metabolic processes:</b> Vitamins, Minerals, Water, Fiber, Antioxidants.</li></ol>',
        'tip': 'سؤال متكرر MCQ و Written — اكتبه بـ 3 نقط + مثال واحد لكل نقطة.',
        'filters': ['written_t1', 'written_past'],
    },
    {
        'id': 'nw3', 'rank': 3, 'tier': 't1', 'past_tag': 'PT11 Written',
        'title': 'Water Intake Recommendations During Exercise',
        'mnemonic': 'نص قبلها (4 س) · كل ربع ساعة · 3 كوبايات لكل رطل',
        'html': '<ul><li><b>Before exercise (4 hrs):</b> ~<b>0.5 L</b> (2 cups).</li><li><b>During exercise (every 15–20 min):</b> <b>0.2–0.4 L</b> (plain water if ≤60 min; sports drink with carbs/Na if &gt;60 min).</li><li><b>After exercise:</b> <b>2–3 cups</b> for every pound (0.5 kg) of body weight lost.</li><li><b>Warning:</b> Losing <b>2–3%</b> body weight impairs physical &amp; cognitive performance; plain water only after heavy sweating risks <b>hyponatremia</b>.</li></ul>',
        'tip': 'الأرقام هنا حرفية من الكتاب و PT8 #15 — لازم تحفظ 0.5 L · 0.2–0.4 L · 15–20 min · 2–3 cups/lb.',
        'filters': ['written_t1', 'written_past'],
    },
    {
        'id': 'nw4', 'rank': 4, 'tier': 't1', 'past_tag': 'PT11 Written',
        'title': 'WHO Recommendations for a Healthy Diet',
        'mnemonic': 'خضار · سكر &lt;10% · ملح يودي · دهون غير مشبعة · توازن طاقة',
        'html': '<ul><li>Achieve <b>energy balance</b> &amp; healthy body weight.</li><li>Limit energy from total fats; shift from <b>saturated &amp; trans fats → unsaturated fats</b>.</li><li>Increase <b>fruits, vegetables</b>, legumes, whole grains &amp; nuts (low intake = 2.7M deaths/yr).</li><li>Limit <b>free/simple sugars to &lt;10%</b> of total intake.</li><li>Limit <b>salt (sodium)</b> &amp; ensure salt is <b>iodized</b>.</li></ul>',
        'tip': 'جه نصاً في PT11 — اكتب الـ 5 نقاط واضحة بالأرقام (<10% sugar).',
        'filters': ['written_t1', 'written_past'],
    },
    {
        'id': 'nw5', 'rank': 5, 'tier': 't1', 'past_tag': 'PT10 Written',
        'title': 'Nutritional Status (4 Categories)',
        'mnemonic': 'أفضل · سوء · زيادة · نقص = Optimal · Mal · Over · Under',
        'html': '<ul><li><b>Optimal nutrition:</b> Balanced intake — ideal weight, good muscle, smooth skin, bright eyes.</li><li><b>Malnutrition:</b> Any imbalance (excess or deficiency) impairing health.</li><li><b>Undernutrition:</b> Depleted reserves, insufficient intake/stress (hospitalized &amp; vulnerable).</li><li><b>Overnutrition:</b> Excess intake/calories → obesity &amp; chronic diseases (CVD, DM, HTN).</li></ul>',
        'tip': 'جه نصاً في PT10 — سؤال سهل جداً وغالباً بيرجع يتكرر.',
        'filters': ['written_t1', 'written_past'],
    },
    {
        'id': 'nw6', 'rank': 6, 'tier': 't1', 'past_tag': 'High Yield',
        'title': 'Functions of Water in the Human Body',
        'mnemonic': 'نقل · حرارة · تفاعلات · مفاصل · هيكل',
        'html': '<ul><li>Transports nutrients &amp; oxygen; removes waste (urine/feces).</li><li>Regulates body temperature (sweat evaporation, vasodilation).</li><li>Medium for chemical reactions (hydrolysis).</li><li>Lubricates joints &amp; cushions organs/tissues.</li><li>Provides structural integrity to cells (~60% body weight).</li></ul>',
        'tip': 'البديل الأول لو الدكتور بدّل Water during exercise.',
        'filters': ['written_t1'],
    },
    {
        'id': 'nw7', 'rank': 7, 'tier': 't1', 'past_tag': 'High Yield',
        'title': 'Lifestyle Modifications to Control Blood Pressure (DASH & JNC)',
        'mnemonic': 'DASH · خسارة وزن (1 كجم = 1 ملم) · رياضة · قلل ملح',
        'html': '<ul><li><b>DASH eating plan:</b> 6–8 grains, 4–5 veggies, 4–5 fruits, low-fat dairy, nuts/legumes (rich in K+, Mg2+, Ca2+).</li><li><b>Weight reduction:</b> ~1 kg loss ≈ 1 mmHg SBP/DBP drop (10 kg ≈ 5–20 mmHg).</li><li><b>Sodium reduction:</b> limit salt intake (&lt;2.3 g Na).</li><li><b>Physical activity:</b> regular aerobic exercise; limit alcohol &amp; stop smoking.</li></ul>',
        'tip': 'مربوط مباشرة بـ PT8 #17–#20.',
        'filters': ['written_t1'],
    },
    {
        'id': 'nw8', 'rank': 8, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Dietary Strategies to Lower LDL Cholesterol & Prevent CHD',
        'mnemonic': 'ستيرول 2 جم · فايبر 5–10 · كوليسترول &lt;200 · ابعد عن Trans',
        'html': '<ul><li><b>Plant sterols/esters (2 g/day):</b> competes for absorption → <b>6–15% LDL reduction</b>.</li><li><b>Viscous/soluble fiber (5–10 g/day):</b> oats, pectin, guar, legumes.</li><li><b>Dietary cholesterol &lt;200 mg/day</b>; minimize <b>saturated &amp; trans fats</b>.</li><li>Replace with <b>MUFA/PUFA (Omega-3)</b>; weight control &amp; exercise (raises HDL).</li></ul>',
        'tip': 'أهم رقمين: Plant sterol 2 g/d و Cholesterol <200 mg/d.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw9', 'rank': 9, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Fat-Soluble Vitamins (A, D, E, K): Functions & Deficiency',
        'mnemonic': 'A نظر · D عظم · E مضاد أكسدة · K تجلط',
        'html': '<table><tr><th>Vitamin</th><th>Key Role</th><th>Deficiency</th></tr><tr><td><b>A</b></td><td>Vision, epithelium (carotenoids safe; retinoids toxic)</td><td>Night blindness, xerophthalmia</td></tr><tr><td><b>D</b></td><td>Ca2+ absorption, bone</td><td>Rickets, osteomalacia, osteoporosis</td></tr><tr><td><b>E</b></td><td>Main fat-soluble antioxidant (LDL, heavy metals)</td><td>Hemolysis, neuropathy</td></tr><tr><td><b>K</b></td><td>Clotting factors / prothrombin</td><td>Hemorrhagic disease of newborn</td></tr></table>',
        'tip': 'جدول واحد يضمنلك Short note + 4 أسئلة MCQ.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw10', 'rank': 10, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Key Water-Soluble Vitamin Deficiencies (B1, B2, B3, C, Folate)',
        'mnemonic': 'B1 اكتئاب وبري · B2 شفايف · B3 نياثين · C نزيف لثة · Folate أنبوب عصبي',
        'html': '<ul><li><b>B1 (Thiamine):</b> Beri-Beri; earliest = depression &amp; weakness.</li><li><b>B2 (Riboflavin):</b> Ariboflavinosis (mouth/lip cracks, light sensitivity, nose/ear dermatitis).</li><li><b>B3 (Niacin/Nicotinic acid):</b> Pellagra; excess = flushing, tingling, liver damage.</li><li><b>Vitamin C:</b> Scurvy (poor wound healing, bleeding gums, loose teeth, bone fractures).</li><li><b>Folate (B9):</b> Neural tube defects in pregnancy.</li></ul>',
        'tip': 'ملاحظة PT8: أعراض Scurvy = None of the above لو Vit C مش مكتوب!',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw11', 'rank': 11, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Key Trace Minerals (Zn, Se, Cu, Cr, I)',
        'mnemonic': 'Zn نمو ومناعة · Se مضاد أكسدة · Cr سكر · I غدة · Cu نحاس',
        'html': '<ul><li><b>Zinc:</b> 90% in bone/muscle; deficiency = growth retardation, hypogonadism, anemia, acrodermatitis enteropathica.</li><li><b>Selenium:</b> Antioxidant with Vit E; deficiency = Keshan disease.</li><li><b>Chromium:</b> Normal insulin function; deficiency = DM-like symptoms.</li><li><b>Iodine:</b> Seaweed/seafood; deficiency = goiter, hypothyroidism.</li><li><b>Copper:</b> Mentioned with Wilson &amp; Menkes in course text.</li></ul>',
        'tip': 'احفظ الجدول ده سريعاً لـ MCQ و Short Note.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw12', 'rank': 12, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Overall Goals & Dietary Therapy for Diabetes Mellitus',
        'mnemonic': 'جلوكوز + LDL + ضغط · فايبر لزجة · 1 كجم = 16%',
        'html': '<ul><li><b>Overall goal:</b> Normalize metabolism — emphasis on <b>blood glucose, LDL cholesterol, and blood pressure</b>.</li><li><b>Type 1 DM:</b> Match insulin to lifestyle &amp; carb intake.</li><li><b>Type 2 DM:</b> Weight loss (<b>1 kg = 16% risk drop</b>), viscous fibers (guar, pectin, legumes) reduce postprandial glucose.</li><li><b>Note:</b> Eating sugar alone does NOT directly cause diabetes.</li></ul>',
        'tip': 'السطر الأول جه حرفي في PT8 و PT10.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw13', 'rank': 13, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Causes of Gallstones & Prevention of Urinary Calcium Stones',
        'mnemonic': 'صيام + خسارة وزن سريعة · كالسيوم عادي + قلل بروتين وملح',
        'html': '<ul><li><b>Gallstones causes:</b> Rapid weight loss (↑ cholesterol secretion), fasting (poor GB contraction), low fluid intake.</li><li><b>Prevention of urinary Ca stones:</b> Normal calcium + <b>low protein + low salt</b> (↓ urinary Ca &amp; oxalate). High cereal fiber also ↓ urinary Ca stones (p.155).</li></ul>',
        'tip': 'ركز في فرق gallstones vs urinary calcium stones.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw14', 'rank': 14, 'tier': 't2', 'past_tag': 'Dr. Doaa / PT11',
        'title': 'Popular Dietary Supplements & Antioxidants (High-Yield List)',
        'mnemonic': 'EGCG شاي · Curcumin التهاب · Ginkgo مخ · CoQ10 قلب · MSM مفاصل · Mg شد',
        'html': '<ul><li><b>EGCG:</b> Most abundant catechin in green tea (p.99).</li><li><b>Lutein:</b> Carotenoid antioxidant in colorful vegetables (p.87).</li><li><b>Curcumin (turmeric) &amp; Proteolytic enzymes:</b> Anti-inflammatory / ↓ muscle soreness (p.107, 111).</li><li><b>Ginkgo biloba:</b> ↑ blood flow to brain (cognitive function).</li><li><b>CoQ10:</b> Cellular energy / heart health. <b>Alpha-lipoic acid:</b> water+fat soluble neuroprotective.</li><li><b>Cu + Zn:</b> ↓ AMD risk. <b>MSM:</b> ↓ joint inflammation. <b>Mg:</b> prevents muscle cramp.</li></ul>',
        'tip': 'دي حصة د. دعاء و PT11 اللي اتكرر منها 6 أسئلة!',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw15', 'rank': 15, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Nutrition & Food Safety in Pregnancy',
        'mnemonic': 'فوليت وحديد الضعف · ابعد عن ليستریا وني · ريتينويك ممنوع فوق 10 آلاف',
        'html': '<ul><li><b>Doubled RDIs (only 2):</b> <b>Folate</b> (prevents neural tube defects) &amp; <b>Iron</b> (not 6 nutrients!).</li><li><b>Food safety:</b> Avoid soft cheeses, unpasteurized milk, raw eggs (<i>Listeria, Salmonella</i>); thoroughly reheat pre-cooked foods.</li><li><b>Avoid excess Retinoic acid (&gt;10,000 IU):</b> teratogenic (head, heart, brain, spinal cord defects).</li><li><b>Calcium absorption:</b> becomes MORE efficient during pregnancy.</li></ul>',
        'tip': 'خلي بالك من الثلاثة: Folate/Iron · Reheat · Retinoic acid.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw16', 'rank': 16, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Benefits of Breastfeeding (vs Bottle Feeding)',
        'mnemonic': 'عدوى · ليمفوما · حساسية · سكر نوع 1 · معيار الرضاعة',
        'html': '<ul><li>Breast milk is the <b>standard</b> against which infant formulas are judged.</li><li>Provides anti-infective components (macrophages, lymphocytes) &amp; mother-child bonding.</li><li>Reduces risk of GI &amp; respiratory infections, <b>otitis media, meningitis, UTI</b>, childhood lymphomas, early allergies, and <b>Type 1 DM</b>.</li></ul>',
        'tip': 'جه في PT8 و PT10.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw17', 'rank': 17, 'tier': 't2', 'past_tag': 'Predicted',
        'title': 'Carcinogens & Protective Foods in Cancer Prevention',
        'mnemonic': 'نيتروسامين مملح · أفلاتوكسين معفن · قمح وصويا للصدر',
        'html': '<ul><li><b>Mutagens / Carcinogens:</b> <b>Nitrosamine</b> (salted fish, bacon, pickles, leftovers) · <b>Aflatoxin</b> (moldy food).</li><li><b>Protective foods:</b> <b>Wheat fiber &amp; soya</b> ↓ postmenopausal breast cancer risk (binds estrogen — does NOT ↑ reabsorption).</li><li><b>Wheat bran + low fat:</b> prevents colon polyp development (Vit E ineffective).</li></ul>',
        'tip': 'أشهر سؤالين T/F و MCQ في محاضرة الكانسر.',
        'filters': ['written_t2'],
    },
    {
        'id': 'nw18', 'rank': 18, 'tier': 't2', 'past_tag': 'Mid/Final',
        'title': 'Food Guide Pyramid & Harvard Healthy Eating Principles',
        'mnemonic': '6–11 نشويات · 3–5 خضار · 2–4 فاكهة · 2–3 لبن/لحم',
        'html': '<ul><li><b>Bread/cereal/rice/pasta (base):</b> <b>6–11</b> servings (1 slice, ½ cup cooked).</li><li><b>Vegetables:</b> <b>3–5</b> servings (½ cup cooked, 1 cup raw leafy, ¾ cup juice).</li><li><b>Fruits:</b> <b>2–4</b> servings (1 whole, ¾ cup juice, ¼ cup dried).</li><li><b>Milk &amp; Meat groups:</b> <b>2–3</b> servings each. <b>Fats/sweets:</b> sparingly.</li></ul>',
        'tip': 'الأرقام دي مهمة جداً في T/F والـ MCQ.',
        'filters': ['written_t2'],
    },
]

# ---------------------------------------------------------------------------
# 6. PREDICTED PT12 EXAM (EXACT OFFICIAL FORMAT: 15 MCQ + 10 T/F + 5 Written = 80)
# ---------------------------------------------------------------------------
PREDICTED_EXAM = {
    'title': 'النموذج المتوقع لـ PT12 (80 درجة بالضبط)',
    'sub_html': 'مطابق لإعلان 31 ديسمبر الرسمي (ورقي بدون بابل شيت): <span dir="ltr"><b>5 Written × 7 = 35</b> + <b>15 MCQ × 2 = 30</b> + <b>10 T/F × 1.5 = 15</b></span>.',
    'mcq_uids': [
        'nu_p8_m1', 'nu_p8_m4', 'nu_p8_m5', 'nu_p8_m6', 'nu_p8_m7',
        'nu_p8_m9', 'nu_p8_m15', 'nu_p8_m16', 'nu_p8_m18', 'nu_p8_m24',
        'nu_p11_1', 'nu_p11_2', 'nu_p11_3', 'nu_p11_5', 'nu_p10_5',
    ],
    'tf_uids': [
        'nu_p8_t3', 'nu_p8_t5', 'nu_p8_t8', 'nu_p8_t10', 'nu_p8_t11',
        'nu_p8_t17', 'nu_p8_t21', 'nu_p11_t3', 'nu_p11_t4', 'nu_p11_t5',
    ],
    'written_ids': ['nw1', 'nw2', 'nw3', 'nw4', 'nw5'],
}

# ---------------------------------------------------------------------------
# 7. LEC 1–10 CHEAT SHEET SUMMARIES
# ---------------------------------------------------------------------------
SUMMARIES = [
    {'tag': 'Lec 1–2', 'tag_cls': 'pill-hot', 'title': 'Basics, Energy & Macronutrients', 'bullets': [
        '6 classes: Carbs (primary fuel, RDA 130 g/d) · Fat (most efficient fuel) · Protein (tissue building; deficiency = Marasmus/Kwashiorkor) · Vitamins · Minerals · Water.',
        'TEE = BMR/RMR (60–75%) + Physical activity (15–30%) + Thermic effect of food (10%).',
        'Excess omega-6 (linoleic / arachidonic acid) promotes inflammation. Omega-3 = fish/seafood (essential PUFA).',
    ]},
    {'tag': 'Lec 3–4', 'tag_cls': 'pill-hot', 'title': 'Vitamins & Minerals (Deficiencies)', 'bullets': [
        'Vit A (night blindness, xerophthalmia; retinoids toxic, carotenoids safe) · D+Ca (rickets/osteomalacia/osteoporosis) · E (fat-soluble antioxidant) · K (bleeding).',
        'B1 (depression/weakness, Beri-Beri) · B2 (ariboflavinosis: mouth cracks) · B3 (nicotinic acid flushing) · B12 (animal only!) · C (scurvy = bleeding gums).',
        'Zn (growth/hypogonadism/anemia) · Se (Keshan, antioxidant) · Cr (insulin) · I (goiter, seafood) · Hyperkalemia (cardiac arrest in CKD/DM).',
    ]},
    {'tag': 'Lec 5', 'tag_cls': 'pill-blue', 'title': 'Water & Beverage Levels', 'bullets': [
        'Body 60% water · Blood 90% · Muscle 75% · Bone 25%. Needs: women 2.7 L, men 3.7 L (~12–15 cups).',
        '2–3% dehydration ↓ physical & cognitive performance · ≥3% heat exhaustion · 10–20% death.',
        'Exercise: 0.5 L before (4 hrs) · 0.2–0.4 L every 15–20 min · 2–3 cups/lb lost after. Plain water ≤60 min.',
    ]},
    {'tag': 'Lec 6–7', 'tag_cls': 'pill-new', 'title': 'Antioxidants & Dietary Supplements (Dr. Doaa)', 'bullets': [
        'Green tea main catechin = EGCG (p.99). Carotenoid in colorful veg = Lutein (p.87).',
        'Anti-inflammatory: Curcumin (turmeric, p.111) · Proteolytic enzymes (↓ muscle soreness, p.107) · MSM (joints).',
        'Ginkgo biloba (brain blood flow) · CoQ10 (heart energy) · Alpha-lipoic acid (neuroprotective) · Cu+Zn (↓ AMD) · Mg (cramping).',
    ]},
    {'tag': 'Lec 8–9', 'tag_cls': 'pill-amber', 'title': 'CHD, Blood Pressure, Diabetes & Stones', 'bullets': [
        'CHD: 3 main risks = LDL, smoking, HTN (NOT homocysteine). Plant sterols 2 g/d → ↓ LDL 6–15%. Sat fat downregulates LDL receptors.',
        'BP/DASH: 6–8 grains, 4–5 veg/fruit, ↓ Na; 1 kg weight loss = 1 mmHg BP drop + 16% ↓ DM risk.',
        'DM goal: normalize glucose + LDL + BP. Gallstones = rapid weight loss/fasting. Urinary Ca stones: normal Ca, low protein/salt + cereal fiber (p.155).',
    ]},
    {'tag': 'Lec 10', 'tag_cls': 'pill-hot', 'title': 'Cancer, Pregnancy & Healthy Eating', 'bullets': [
        'Mutagens: Nitrosamine (salted/pickled/leftover) · Aflatoxin (moldy food).',
        'Breast cancer: wheat fiber + soya protective (binds estrogen). Colon polyps: wheat bran + low fat.',
        'Pregnancy: double Folate + Iron ONLY; avoid soft cheese/raw eggs (Listeria/Salmonella) & >10,000 IU retinoic acid. Breast milk is the standard.',
    ]},
]

BLUEPRINT_HTML = """
<div class="panel-box" style="border-color:rgba(142,197,252,0.44);background:var(--blue-bg);">
  <h2 class="panel-title" style="color:var(--blue);">نظام امتحان التغذية الرسمي (الخميس 21 يناير · 12:30–1:30 ظ)</h2>
  <ul class="bp-list">
    <li><b>الشكل الرسمي (إعلان 31 ديسمبر — Mai Elsharkawy):</b> <b>ورقي بدون بابل شيت</b> (توفير وقت التظليل)، إجمالي <b>80 درجة</b>:
      <br>· <b>5 أسئلة Written (Short Note) × 7 = 35 درجة</b>
      <br>· <b>15 سؤال MCQ × 2 = 30 درجة</b>
      <br>· <b>10 أسئلة T/F × 1.5 = 15 درجة</b></li>
    <li><b>المحتوى الداخل:</b> ما شرحه <b>د. سيد حنورة</b> و<b>د. دعاء</b> فقط.</li>
    <li><b>أهم أخطاء PT10 / PT11 المصححة:</b> <code>Q36=F</code> (BMI &lt;30) · <code>Q26=C</code> (Oat fiber) · <code>Q32</code> = promotion of inflammation and related diseases · <b>Nicotinic acid</b> = Vit B3 (لو مكتوب B1 يبقى False!).</li>
  </ul>
</div>
<div class="panel-box" style="border-color:rgba(234,184,108,0.44);background:var(--amber-bg);">
  <h2 class="panel-title" style="color:var(--amber);">تحديدات الكتاب (Nutrition PT12)</h2>
  <ul class="bp-list">
    <li><b>ص 1–3:</b> قراءة فقط · <b>ص 4–15:</b> معانا بالكامل · <b>ص 16:</b> الاستخدامات (uses) فقط.</li>
    <li><b>ص 17–23:</b> معانا · <b>ص 24–29:</b> ملغي ما عدا <b>ص 26</b> · <b>ص 30–52:</b> معانا · <b>ص 53–59:</b> قراءة خفيفة.</li>
    <li><b>Healthy Eating:</b> معانا ما عدا <b>ص 124 و 128</b> قراءة فقط.</li>
    <li><b>Coronary Artery Disease:</b> جدول <b>ص 139</b> و <b>effects of fish oil ص 144</b> قراءة فقط.</li>
  </ul>
</div>
"""

# ---------------------------------------------------------------------------
# 8. 24 HIGH-YIELD FLASHCARDS
# ---------------------------------------------------------------------------
FLASHCARDS = [
    {'uid': 'nuf1', 'cat': 'Written Core', 'q': '6 Nutrients in a Balanced Diet؟', 'ans': ['Carbs · Fat · Protein', 'Vitamins · Minerals · Water'], 'note': 'PT10 + PT11 Written.'},
    {'uid': 'nuf2', 'cat': 'Written Core', 'q': 'Basic Functions of Food (3)؟', 'ans': ['Provide energy', 'Build & repair tissues', 'Regulate metabolic processes'], 'note': 'PT11 Written.'},
    {'uid': 'nuf3', 'cat': 'Written Core', 'q': 'Water during exercise (3 أرقام)؟', 'ans': ['0.5 L before (4 hrs)', '0.2–0.4 L every 15–20 min', '2–3 cups per lb lost after'], 'note': 'PT11 Written + PT8 #15.'},
    {'uid': 'nuf4', 'cat': 'Written Core', 'q': 'Nutritional Status (4 أنواع)؟', 'ans': ['Optimal · Malnutrition', 'Undernutrition · Overnutrition'], 'note': 'PT10 Written.'},
    {'uid': 'nuf5', 'cat': 'Numbers', 'q': 'RDA للـ Carbohydrate؟', 'ans': ['130 g/day (adults & children)'], 'note': 'PT11 Recall.'},
    {'uid': 'nuf6', 'cat': 'Numbers', 'q': 'أقل نسبة فقد مية بتقلل الأداء البدني والذهني؟', 'ans': ['2–3% body weight'], 'note': '≥3% heat exhaustion · 10–20% death.'},
    {'uid': 'nuf7', 'cat': 'Numbers', 'q': 'جرعة Plant sterols لتقليل LDL 6–15%؟', 'ans': ['2 g/day'], 'note': 'PT8 #16 · PT10 #37 · PT11.'},
    {'uid': 'nuf8', 'cat': 'Numbers', 'q': '1 kg خسارة وزن = كام DM و كام BP؟', 'ans': ['16% ↓ diabetes risk', '1 mmHg ↓ BP (10 kg = 5–20 mmHg)'], 'note': 'فخ PT8 #47.'},
    {'uid': 'nuf9', 'cat': 'Numbers', 'q': 'DASH servings للحبوب والخضار؟', 'ans': ['6–8 grains / day', '4–5 veg & 4–5 fruit / day'], 'note': 'PT8 #18.'},
    {'uid': 'nuf10', 'cat': 'Numbers', 'q': 'WHO limit للسكر البسيط ووفيات قلة الخضار؟', 'ans': ['Simple sugars <10%', '2.7 million deaths/year'], 'note': 'PT11 Written.'},
    {'uid': 'nuf11', 'cat': 'Supplements', 'q': 'أكثر catechin في الشاي الأخضر (p.99)؟', 'ans': ['EGCG'], 'note': 'PT11 + PT10 #21.'},
    {'uid': 'nuf12', 'cat': 'Supplements', 'q': 'Ginkgo biloba · CoQ10 · MSM؟', 'ans': ['Ginkgo = brain blood flow', 'CoQ10 = heart energy', 'MSM = ↓ joint inflammation'], 'note': 'PT10 + PT11.'},
    {'uid': 'nuf13', 'cat': 'Supplements', 'q': 'Curcumin & Proteolytic enzymes & Mg؟', 'ans': ['Curcumin & proteolytic = anti-inflammatory', 'Mg = prevents muscle cramping'], 'note': 'PT11 T/F = True.'},
    {'uid': 'nuf14', 'cat': 'Supplements', 'q': 'Lutein & Cu+Zn؟', 'ans': ['Lutein = carotenoid (colorful veg)', 'Cu + Zn = ↓ AMD risk'], 'note': 'PT11 + PT10 #23.'},
    {'uid': 'nuf15', 'cat': 'Vitamins', 'q': 'Ariboflavinosis (B2) vs Scurvy (C)؟', 'ans': ['B2 = mouth/lip cracks, light sens.', 'C = bleeding gums, poor wound healing'], 'note': 'PT8 #5 (Vit C = None of above!).'},
    {'uid': 'nuf16', 'cat': 'Vitamins', 'q': 'Vitamin B12 في النباتات؟', 'ans': ['FALSE — Animal foods ONLY'], 'note': 'متكرر جداً.'},
    {'uid': 'nuf17', 'cat': 'Vitamins', 'q': 'Vitamin E vs Vitamin C في الـ LDL؟', 'ans': ['Vitamin E = main antioxidant in LDL'], 'note': 'فخ PT8 #44.'},
    {'uid': 'nuf18', 'cat': 'Vitamins', 'q': 'Nicotinic acid = Vit B1 ولا B3؟', 'ans': ['Vitamin B3 (Niacin)'], 'note': 'لو مكتوب B1 يبقى False!'},
    {'uid': 'nuf19', 'cat': 'Chronic & Cancer', 'q': 'Sat fat بتعلي LDL إزاي؟', 'ans': ['Downregulates LDL receptors'], 'note': 'PT10 #33.'},
    {'uid': 'nuf20', 'cat': 'Chronic & Cancer', 'q': '3 أسباب رئيسية للـ CHD (هل homocysteine منهم)؟', 'ans': ['LDL · Smoking · HTN', 'Homocysteine is NOT one of the 3'], 'note': 'PT10 #38.'},
    {'uid': 'nuf21', 'cat': 'Chronic & Cancer', 'q': 'Nitrosamine vs Aflatoxin؟', 'ans': ['Nitrosamine = salted fish/bacon/pickles', 'Aflatoxin = moldy food'], 'note': 'PT8 #24–25.'},
    {'uid': 'nuf22', 'cat': 'Chronic & Cancer', 'q': 'Wheat fiber & Breast cancer؟', 'ans': ['Protective (binds estrogen)', 'Does NOT increase reabsorption'], 'note': 'فخ PT11.'},
    {'uid': 'nuf23', 'cat': 'Chronic & Cancer', 'q': 'High cereal fiber و Urinary Ca stones؟', 'ans': ['Decreases calcium stones (TRUE, p.155)'], 'note': 'PT11 Recall.'},
    {'uid': 'nuf24', 'cat': 'Pregnancy', 'q': 'إيه العنصرين اللي بيتضاعفوا في الحمل؟', 'ans': ['Folate & Iron ONLY (NOT 6 nutrients)'], 'note': 'PT8 #50.'},
]


def main():
    combined = list(ITEMS) + load_mid_water_healthy()
    seen = set()
    items = []
    for it in combined:
        k = it['text'].lower().strip()
        if k in seen:
            continue
        seen.add(k)
        items.append(it)
    for idx, it in enumerate(items, 1):
        it['num'] = idx

    c_past = sum(1 for x in items if 'past' in x['filters'])
    c_pt11 = sum(1 for x in items if 'pt11' in x['filters'])
    c_mid = sum(1 for x in items if 'mid' in x['filters'])
    c_mcq = sum(1 for x in items if x['kind'] == 'mcq')
    c_tf = sum(1 for x in items if x['kind'] == 'tf')
    c_true = sum(1 for x in items if x['kind'] == 'tf' and x['correctIndex'] == 0)
    c_fix = sum(1 for x in items if x['correction'])
    c_wr_past = sum(1 for w in WRITTEN if 'written_past' in w['filters'])

    render_exam_page({
        'out_path': OUT_HTML,
        'store_key': 'pt12_nutri_final_v1',
        'title': f'Nutrition — الفاينل المتوقع والبنك (80 درجة)',
        'meta_desc': f'نظام PT12 الرسمي: 5 Written × 7 + 15 MCQ × 2 + 10 T/F × 1.5 = 80 درجة · {len(items)} سؤال + {len(WRITTEN)} ريتن بالتحشيشة + تحديدات الكتاب.',
        'h1': f'التغذية العلاجية — الفاينل ({len(items)} سؤال + {len(WRITTEN)} ريتن)',
        'search_placeholder': 'ابحث (EGCG, Sterol, WHO, DASH, Nitrosamine, 130 g...)',
        'nav_links': [('/year-3/nutrition/mid-compilation', 'تجميعة الميد'), ('/', 'الرئيسية')],
        'intro_title': 'التغذية العلاجية — الفاينل الورقي (الخميس 21 يناير · 12:30–1:30 ظ)',
        'intro_sub_html': f'إعلان 31 ديسمبر الرسمي (بدون بابل شيت): <span dir="ltr"><b>5 Written × 7 + 15 MCQ × 2 + 10 T/F × 1.5 = 80</b></span> درجة. هنا النموذج المتوقع كامل + <b>{len(WRITTEN)} ريتن بالتحشيشة</b> + <b>{len(items)} سؤال</b> متصفيين من <span dir="ltr">PT8 · PT10 · PT11 · Answer Bank · Water/Pyramid</span>.',
        'stats_boxes': [(len(items), 'إجمالي الأسئلة'), (len(WRITTEN), 'ريتن بالتحشيشة'), (c_tf, 'True / False'), ('80', 'درجة النموذج')],
        'callout_html': '<b>أهم التصحيحات وتنبيهات PT10 · PT11:</b> <code>Q36=F</code> (BMI &lt;30) · <code>Q26=C</code> (Oat fiber) · <code>Q32</code> = promotion of inflammation · <b>Nicotinic acid</b> = Vit B3 (لو B1 يبقى False!) · <b>Wheat fiber</b> بيقلل إعادة امتصاص الإستروجين (مش بيزودها) · <b>Cereal fiber</b> بيقلل حصوات الكالسيوم ص 155.',
        'teasers': [
            ('predicted', 't-blue', 'النموذج المتوقع (80 درجة)', 'افتحه ←'),
            ('written_t1', 't-amber', f'الريتن بالتحشيشة ({len(WRITTEN)})', 'افتحها ←'),
            ('trueonly', 't-green', f'جمل True بس ({c_true} جملة)', 'افتحها ←'),
        ],
        'sidebar_groups': [
            ('الأهم لليلة الامتحان', [
                ('predicted', 'النموذج المتوقع (80 درجة)', '15+10+5', 'sb-item-blue'),
                ('written_past', 'ريتن PT10 · PT11 الفعلي', c_wr_past, 'sb-item-amber'),
                ('written_all', 'كل الريتن بالتحشيشة', len(WRITTEN), 'sb-item-amber'),
                ('pt11', 'تحديثات PT11 الجديدة', c_pt11, 'sb-item-true'),
            ]),
            (f'بنك الأسئلة ({len(items)})', [
                ('all', 'الكل', len(items), ''),
                ('past', 'PT8 · PT10 · Answer Bank', c_past, ''),
                ('mid', 'Water & Pyramid (ميد)', c_mid, ''),
                ('mcq', 'MCQ فقط', c_mcq, ''),
                ('tf', 'True / False', c_tf, ''),
                ('fixes', 'فيها تعديل / فخ', c_fix, ''),
                ('unsaved', 'لسه ما اتحفظش', '•••', ''),
            ]),
            ('المراجعة السريعة', [
                ('summary', 'زبدة Lec 1–10', len(SUMMARIES), 'sb-item-true'),
                ('blueprint', 'شكل الامتحان + تحديدات الكتاب', 'مهم', 'sb-item-blue'),
                ('cards', 'كاردات سريعة', len(FLASHCARDS), 'sb-item-mc'),
                ('trueonly', 'جمل True بس', c_true, 'sb-item-true'),
            ]),
        ],
        'default_filter': 'predicted',
        'items': items,
        'written': WRITTEN,
        'predicted': PREDICTED_EXAM,
        'summaries': SUMMARIES,
        'blueprint_html': BLUEPRINT_HTML,
        'flashcards': FLASHCARDS,
        'card_cats': ['Written Core', 'Numbers', 'Supplements', 'Vitamins', 'Chronic & Cancer', 'Pregnancy'],
    })

    upsert_search_index({
        'id': 'exam:year-3__nutrition__final',
        'route': '/year-3/nutrition/final',
        'courseName': 'Nutrition',
        'examLabel': 'الفاينل المتوقع والبنك (80 درجة)',
        'year': 3,
        'kind': 'exam',
        'title': f'التغذية العلاجية — الفاينل المتوقع ({len(items)} سؤال + {len(WRITTEN)} ريتن · 80 درجة)',
        'snippet': 'نموذج 5 ريتن + 15 MCQ + 10 T/F · PT8 + PT10 + PT11 + تحديدات الكتاب د. سيد حنورة ود. دعاء',
    }, '/year-3/nutrition/')


if __name__ == '__main__':
    main()
