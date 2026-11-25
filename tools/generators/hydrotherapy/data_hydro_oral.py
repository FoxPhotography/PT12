# -*- coding: utf-8 -*-
# Hydrotherapy Practical & Oral Exam Data Module
# Deduplicated & consolidated from PT11 exam feedback pages + Dr. Mahmoud Ewidea's Hydrotherapy lectures

META = {
    'title': 'Hydrotherapy — Practical & Oral Exam Guide',
    'badge': '🌊 Hydrotherapy · Practical & Oral Guide',
    'h1': 'Hydrotherapy — Practical & Oral Exam',
    'subtitle': 'Water Properties · Immersion Physiology · Aquatic Exercise · Hydrocollator · Paraffin Wax · Mud (Peloids) · Fluidotherapy · Cryotherapy',
    'q_prefix': 'H',
    'blueprint_title': 'Hydrotherapy Practical & Oral Blueprint',
    'raw_mentions': '120+ PT11 Student Reports',
    'midterm_href': 'midterm.html',
    'midterm_label': '📘 Midterm Review',
}

BLUEPRINT_HTML = """
<div class="card"><h4>🎙️ 1. Actual Practical &amp; Oral Committee Format</h4>
<ul>
  <li><b>شكل اللجنة:</b> تدخل تسحب أو تُسأل في <b>Modality</b> بالتطبيق العملي والموانع والمخاطر (مثلاً: Hydrocollator أو Paraffin dip-wrap أو Mud Therapy أو Fluidotherapy) + <b>سؤال في Water Properties و Aquatic Exercises (Types, Progression &amp; Modifications)</b> أو <b>Cryotherapy ومقارنة Heat vs Cold</b> + حالة سريرية مثل <b>ACL injury with stiffness</b>!</li>
  <li><b>تصفية وتنقية كاملة:</b> فصلنا مادة Hydrotherapy تماماً عن Electrotherapy والميكانيكا (Biomechanics / Muscle Test)، وشلنا كل الأسئلة المكررة بين استطلاعات الدفعة وجمعناها هنا في بطاقات مركزة بموديل الإجابة الصوتي والعملي.</li>
  <li><b>نصيحة الدكاترة في الهيدرو:</b> لو اتسألت عن تطبيق عملي (زي Paraffin أو Hydrocollator أو Cold pack)، متنساش تقول <b>أول خطوة: فحص الجلد واختبار الإحساس</b> (Thermal/Pain sensation)، وبعدها <b>حماية الجلد (6–8 layers of towels أو damp towel للتلج)</b> ثم <b>الزمن والدرجة</b>!</li>
</ul></div>

<div class="card"><h4>🔥 2. Most Repeated Questions in Hydrotherapy Committees</h4>
<table>
  <tr><th>Rank</th><th>Question / Modality</th><th>Frequency</th></tr>
  <tr><td><b>1</b></td><td><b>Mud Therapy (Peloids): Types, Indications, Ion Transfer &amp; Contraindications</b></td><td>14+ طالب</td></tr>
  <tr><td><b>2</b></td><td><b>Hydrocollator Hot Packs (Principle, Indications, CI, Dangers &amp; Spasm)</b></td><td>14+ طالب</td></tr>
  <tr><td><b>3</b></td><td><b>Paraffin Wax Bath (Physiological Effects, Dip-Wrap / Immerse / Painting, Adv &amp; Disadv)</b></td><td>13+ طالب</td></tr>
  <tr><td><b>4</b></td><td><b>Aquatic Exercises (Types, Progression &amp; Modifications) + Water Properties</b></td><td>13+ طالب</td></tr>
  <tr><td><b>5</b></td><td><b>Cryotherapy (Definition, Local Effects / CIVD, Cooling Methods &amp; Safest Manner, CI)</b></td><td>12+ طالب</td></tr>
  <tr><td><b>6</b></td><td><b>Comparison between Physiological Effects &amp; Indications of HEAT vs COLD</b></td><td>5+ طلاب</td></tr>
  <tr><td><b>7</b></td><td><b>Factors Influencing Aquatic Exercise &amp; Contraindications (+ Land vs Water)</b></td><td>6+ طلاب</td></tr>
  <tr><td><b>8</b></td><td><b>Fluidotherapy (Definition, Characteristics, Physiological Effects &amp; Advantages)</b></td><td>3 طلاب</td></tr>
  <tr><td><b>9</b></td><td><b>Clinical Case: ACL Injury &amp; Stiffness + Pain/Spasm Relief in Hydrotherapy</b></td><td>4 طلاب</td></tr>
</table></div>

<div class="card"><h4>📊 3. Golden Temperatures &amp; Parameters Cheat Sheet</h4>
<table>
  <tr><th>Modality / Property</th><th>Key Committee Parameters &amp; Temperatures</th></tr>
  <tr><td><b>Water &amp; Immersion</b></td><td>Specific Gravity <b>0.974</b> (&lt;1.0) | Hydrostatic Pressure <b>22.4 mmHg/ft</b> | Weight-bearing: C7 (10%)، Xiphoid (30–33%)، ASIS (50%) | Diuresis <b>7×</b> (جلسة ≤ <b>45 min</b>) | Specific Heat <b>1000× Air</b> | MS Pool Temp <b>80–84°F</b> وممنوع &gt; <b>88°F (31°C)</b>!</td></tr>
  <tr><td><b>Hydrocollator Tank</b></td><td>Tank Temp <b>160–170°F (71–79°C)</b> | Towels <b>6–8 layers</b> | Duration <b>15–20 min</b> | Tissue Temp Rise: Skin <b>+20°F</b>، Subcutaneous <b>+15°F</b>، Muscle <b>+6°F</b>!</td></tr>
  <tr><td><b>Paraffin Wax Bath</b></td><td>Ratio <b>4 Wax : 1 Mineral Oil</b> (lowers melting point from <b>54°C</b> to <b>45–50°C / 113–122°F</b>) | Dip <b>8–12 times</b> (½ inch) + wrap <b>20 min</b> | Clean tank twice/year (every 6 months).</td></tr>
  <tr><td><b>Whirlpool &amp; Contrast</b></td><td>Wounds Whirlpool: <b>92–96°F (33.5–35.5°C)</b> | Contrast Bath: Hot <b>100–105°F (40–45°C)</b> لـ <b>4–6 min</b> : Cold <b>59–68°F (15–20°C)</b> لـ <b>1–4 min</b> (3:1 or 4:1، total 15–30 min، ↑ Blood flow <b>100%</b>).</td></tr>
  <tr><td><b>Fluidotherapy &amp; Mud (Peloids)</b></td><td>Fluidotherapy: Dry forced convection (Corn cobs)، Temp <b>100–125°F (38–51.7°C)</b> | Mud (Peloids): Collected depth <b>≥ 2 feet</b>، Pack thickness <b>1–2 cm</b>، Duration <b>20–30 min</b>.</td></tr>
  <tr><td><b>Cryotherapy</b></td><td>Van 't Hoff Law: Metabolism ↓ <b>13% (1/8) per 1°C drop</b> | Vapocoolant Spray: Angle <b>30°</b>، Distance <b>12 inch</b> (skin temp to <b>-4°C</b>) | Hunting response cycle <b>4–6 min</b>.</td></tr>
</table></div>
"""

STATIONS = [
    # ------------------------------------------------------------------
    # STATION 1: Water Properties & Physiological Effects
    # ------------------------------------------------------------------
    (
        'water',
        'Water Properties & Immersion Physiology',
        'Water & Physiology',
        '🌊',
        'Hydrotherapy Lectures 1 & 2 (Dr. Mahmoud Ewidea) + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Water Properties &amp; Immersion Physiology</h4>
<ul>
  <li><b>Buoyancy (طفو أرشميدس):</b> عكس الجاذبية، يشيل لحد 90% من الوزن عند C7 — يستخدم لتخفيف التحميل أو المساعدة/المقاومة.</li>
  <li><b>Hydrostatic Pressure (باسكال):</b> 22.4 mmHg لكل قدم — يدعم التوازن ويصرف الارتشاح (Toothpaste effect).</li>
  <li><b>Viscosity &amp; Turbulence:</b> احتكاك داخلي (يقل بالسخونة) ودوامات (Eddy currents) — كل ما تزود السرعة أو المساحة تزيد المقاومة!</li>
  <li><b>التأثير الفسيولوجي عند الغمر للرقبة:</b> ↑ CVP والدم المركزي (700 ml)، ↑ Cardiac Output <b>30–60%</b>، ↓ Vital Capacity <b>6–9%</b> و↑ مجهود التنفس <b>60%</b>، ↓ ADH ← زيادة البول <b>7 أضعاف</b>!</li>
</ul></div>""",
        [
            {
                'q': 'Explain the Physical Properties of Water and how each property is utilized clinically in Aquatic Exercises.',
                'ar_hint': 'سؤال يمنى وميرنا وإسلام وبسنت ومحمد علي: اشرح خواص الماء وإزاي بتستفيد منها في التمارين المائية',
                'kind': 'oral',
                'freq': 7,
                'ans': """<ul>
  <li><b>1. Buoyancy &amp; Specific Gravity (الطفو والكثافة النوعية):</b> كثافة الجسم <b>0.974</b> &lt; الماء (1.0)، فبيتولد دفع لأعلى عكس الجاذبية:
    <ul>
      <li><i>تخفيف التحميل (Unweighting):</i> 10% عند C7، 33% عند القص، 50% عند الحوض (ASIS) ← حركة بدري بألم أقل لخشونة الركبة والديسك!</li>
      <li><i>تدريج العضلات:</i> الحركة لأعلى = مساعدة (<b>Buoyancy-assisted</b>)، أفقية = مدعومة (Supported)، لأسفل بعوامة = مقاومة (<b>Buoyancy-resisted</b>)!</li>
    </ul>
  </li>
  <li><b>2. Hydrostatic Pressure (الضغط الهيدروستاتيكي — قانون باسكال):</b> يزيد مع العمق (<b>22.4 mmHg/ft</b>):
    <ul>
      <li>يعصر السوائل من القدمين لأعلى (Toothpaste effect) فيعالج <b>Edema</b> الطرف السفلي.</li>
      <li>يدعم الجسم عمودياً أثناء تدريبات الاتزان ويمنع السقوط المفاجئ!</li>
    </ul>
  </li>
  <li><b>3. Viscosity (اللزوجة):</b> الاحتكاك الداخلي بين جزيئات الماء (يزيد المقاومة في كل الاتجاهات طردياً مع <b>السرعة</b> و<b>مساحة السطح</b> — وتقل اللزوجة قليلاً مع تسخين الماء).</li>
  <li><b>4. Turbulence &amp; Eddy Currents (الاضطراب والتيارات الدوامية):</b> مقاومة ديناميكية لتحدي الاتزان الأساسي + تأثير مساج يقلل الألم ويخفف تحسس الندبات!</li>
  <li><b>5. Surface Tension (التوتر السطحي):</b> مقاومة خفيفة عند كسر سطح الماء باليد أو الأصابع الضعيفة.</li>
  <li><b>6. Specific Heat (السعة الحرارية):</b> الماء يحتفظ وينقل الحرارة بمقدار <b>1,000 ضعف الهواء</b>، فيدفي العضلات والمفاصل بسرعة ويزيد مرونتها!</li>
</ul>""",
                'trap': 'لو الدكتور سألك: ليه السباحة في البحر أسهل من النهر؟ لأن ماء البحر به أملاح كثيرة فتزيد كثافته وبالتالي تزيد قوة الطفو لأعلى! والعضلة المتشنجة (Spastic) كثافتها أعلى فبتميل للغوص وتحتاج عوامات دعم!'
            },
            {
                'q': 'Discuss the Physiological & Therapeutic Effects of Hydrotherapy on Major Body Systems (Cardiovascular, Pulmonary, Renal & Musculoskeletal).',
                'ar_hint': 'سؤال سهيلة سعيد وزياد محمد: التأثيرات الفسيولوجية والعلاجية للغمر المائي على أجهزة الجسم',
                'kind': 'oral',
                'freq': 3,
                'ans': """<ul>
  <li><b>1. Cardiovascular System (القلب والأوعية):</b> الضغط الهيدروستاتيكي يعصر حوالي <b>700 ml</b> دم من الأطراف نحو الصدر ← يرفع <b>CVP</b> وضغط الأذين الأيمن ← يزيد حجم الضربة (<b>Stroke Volume +35%</b>) والنتاج القلبي (<b>Cardiac Output +30% إلى 60%</b> من 5 إلى 8.6 L/min) ← يرفع تدفق الدم للعضلات بالراحة بنسبة <b>100% إلى 225%</b>، والاسترخاء يميل لنشاط العصب الحائر (Vagal tone)!</li>
  <li><b>2. Pulmonary System (الجهاز التنفسي):</b> ضغط الماء على جدار الصدر والبطن + زيادة الدم بالرئة يقللان تمدد الرئة ← فتقل السعة الحيوية (<b>Vital Capacity ↓ 6–9%</b>)، يقل محيط الصدر ~10%، ويزيد مجهود التنفس (<b>Work of Breathing ↑ 60%</b>) مما يقوي عضلات التنفس المساعدة!</li>
  <li><b>3. Renal System (الكلى وإدرار البول):</b> تمدد مستقبلات الأذين يثبط هرمون <b>ADH</b> و <b>Aldosterone</b> ويفرز <b>ANP</b> ← يرفع إدرار البول <b>7 أضعاف</b> (من 1 إلى 6.2–7.6 ml/min) + إخراج الصوديوم والبوتاسيوم ← لذلك الجلسة <b>≤ 45 دقيقة</b>!</li>
  <li><b>4. Musculoskeletal &amp; Edema:</b> تخفيف الوزن عن الغضاريف، زيادة حرارة وليونة الأنسجة (↑ ROM)، تصريف الوذمة، وإزالة اللاكتات!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'How does Hydrotherapy reduce Muscle Spasm and relieve Pain — and what are the general Advantages & Disadvantages of Hydrotherapy?',
                'ar_hint': 'سؤال أسماء محمود شاهين: إزاي الهيدرو بتقلل الـ muscle spasm والألم + المميزات والعيوب',
                'kind': 'oral',
                'freq': 3,
                'ans': """<p><b>1️⃣ كيف يقلل التقلص العضلي ويسكن الألم؟</b></p>
<ul>
  <li><b>Pain Relief (Gate Control Theory):</b> حركة الماء والتيارات الدوامية والضغط الهيدروستاتيكي تنبه مستقبلات اللمس السريعة (<b>Aβ mechanoreceptors</b>) فتغلق بوابة الألم في الحبل الشوكي، مع غسيل المواد المسببة للألم وتقليل الضغط المفصلي!</li>
  <li><b>Muscle Spasm Reduction:</b> الماء الدافئ يرفع حرارة الأنسجة السطحية ويوسع الأوعية ← يحسن تروية العضلة ويكسر حلقة (ألم ← تشنج ← نقص تروية)، ويقلل حساسية المغازل العضلية (Muscle spindles)!</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ Advantages vs Disadvantages of Hydrotherapy:</b></p>
<table>
  <tr><th>Advantages (المميزات)</th><th>Disadvantages (العيوب والمخاطر)</th></tr>
  <tr><td>• تخفيف التحميل عن المفاصل (↓ Weight bearing)<br>• حركة حرة 360° بألم وإصابة أقل<br>• مساعدة العضلات الضعيفة (درجة 1–2) بالطفو<br>• يؤثر إيجابياً على كل أجهزة الجسم معاً</td><td>• أرضية زلقة ← خطر السقوط حول الحمام<br>• خطر الغرق (Drowning) ومراقبة مستمرة<br>• خطر نقل العدوى (Cross-infection)<br>• صعوبة عزل وتثبيت مفصل واحد بدقة (Stabilization)</td></tr>
</table>""",
                'trap': ''
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 2: Aquatic Exercises, Progression & Cases
    # ------------------------------------------------------------------
    (
        'aquatic',
        'Aquatic Exercises, Modifications & Clinical Cases',
        'Aquatic Exercises',
        '🏊',
        'Hydrotherapy Lectures 1, 2 & 5 + PT11 Clinical Cases',
        """
<div class="card"><h4>Quick Summary: Aquatic Exercises &amp; Progression</h4>
<ul>
  <li><b>الأنواع بالطفو:</b> <b>Buoyancy-Assisted</b> (لأعلى) | <b>Buoyancy-Supported</b> (أفقي موازي) | <b>Buoyancy-Resisted</b> (لأسفل ضد الطفو).</li>
  <li><b>طرق التدريج الـ 5 (Progression &amp; Modification):</b> العمق (Position/Depth) · طول الذراع (Lever arm: المثني أسهل، المفرود أصعب) · شكل الأداة ومساحة السطح (Balls/Paddles/Floats) · سرعة الحركة والتيارات الدوامية · قاعدة الاتزان (Base of support)!</li>
  <li><b>حرارات البول:</b> التمارين <b>80–86°F (27–30°C)</b> · مرضى <b>MS</b> حرارة باردة نسبياً <b>80–84°F</b> وممنوع فوق <b>88°F</b> · الجروح والتأهيل اللطيف <b>92–96°F</b>.</li>
</ul></div>""",
        [
            {
                'q': 'Discuss the Types of Aquatic Exercises in Physical Therapy.',
                'ar_hint': 'سؤال متكرر جداً (حنان، هاي دي، حبيبة، ريهام، منار، مي، هاجر): أنواع التمارين المائية',
                'kind': 'oral',
                'freq': 7,
                'ans': """<ol>
  <li><b>تصنيف حسب العلاقة بقوة الطفو (Buoyancy-Based Exercises):</b>
    <ul>
      <li><b>Buoyancy-Assisted Exercises:</b> تحريك الطرف <b>لأعلى</b> نحو سطح الماء (بقوة الطفو)، مثالي للعضلات الضعيفة جداً (Grade 1–2) ولزيادة الـ ROM المبكر.</li>
      <li><b>Buoyancy-Supported Exercises:</b> حركة <b>أفقية</b> موازية لسطح الماء، تلغي تأثير الجاذبية بالكامل (موازي لـ Gravity-eliminated على الأرض).</li>
      <li><b>Buoyancy-Resisted Exercises:</b> دفع الطرف (أو لوح طفو/عوامة) <b>لأسفل</b> في الماء عكس اتجاه الطفو لتقوية العضلات (مثل Quadriceps/Triceps).</li>
    </ul>
  </li>
  <li><b>أنواع الأنشطة والبرامج العلاجية بالماء:</b>
    <ul>
      <li><b>Walking &amp; Deep-Water Running (Calisthenics with Vest/Belt):</b> مشي وتمرينات في المياه العميقة مع سترة طفو لشد الظهر (Spinal traction) وتفريغ الركبة.</li>
      <li><b>Aquatic Stretching Exercises:</b> إطالة مرنة لعضلات الحوض والضامة والكتف باستخدام عوامات الطفو.</li>
      <li><b>Aquatic Balance &amp; Stabilization:</b> تدريبات الاتزان بتقليل قاعدة الارتكاز ومقاومة الدوامات.</li>
      <li><b>Aerobic &amp; Functional Pool Conditioning:</b> السباحة، ركوب الدراجة المائية (Underwater cycle ergometry).</li>
      <li><b>Specialized Methods:</b> تقنية <b>Bad Ragaz Ring Method</b> (مقاومة PNF بالعوامات) و <b>Halliwick Concept</b> و <b>Watsu</b> (استرخاء).</li>
    </ul>
  </li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'Explain the Progression and Modifications of Aquatic Exercises (How to make an exercise easier or harder in water).',
                'ar_hint': 'سؤال يتلازم دايماً مع السؤال السابق (سلايد 23–24: إزاي تصعّب أو تدرّج التمرين في الماية؟)',
                'kind': 'prac',
                'freq': 6,
                'ans': """<p>للتدريج في القوة والمقاومة والمدى الحركي داخل المسبح نتحكم في <b>5 متغيرات رئيسية</b>:</p>
<ol>
  <li><b>Changing Depth &amp; Body Position (تغيير العمق ووضع المريض):</b> النزول لعمق الرقبة C7 (10% وزن) يجعل المشي والوقوف أسهل ما يمكن؛ الانتقال تدريجياً للماء الضحل (Xiphoid 33% ← ASIS 50% ← الخروج للأرض) يزيد التحميل والمقاومة!</li>
  <li><b>Changing Lever Arm Length (تغيير طول ذراع الرافعة):</b> الطرف <b>المثني (Flexed limb / Short lever arm)</b> يواجه مساعدة أو مقاومة أقل من الطرف <b>المفرود (Straight limb / Long lever arm)</b>!</li>
  <li><b>Alteration of Shape / Surface Area (تعديل الشكل بمسكة الأدوات):</b> وضع كرة (Ball) أو مضرب (Paddle) أو عوامة (Buoy/Float) في اليد أو الكاحل يزيد المساحة المواجهة للماء ← فتزداد مقاومة اللزوجة والـ Drag بشدة!</li>
  <li><b>Speed &amp; Turbulence (تغيير السرعة والتيارات):</b> زيادة سرعة تحريك الطرف يضاعف مقاومة الاحتكاك المائي أُسياً، والحركة ضد اتجاه التوربينات أو موجات المعالج أصعب بكثير من الحركة الهادئة!</li>
  <li><b>Base of Support &amp; Vision (لتحدي الاتزان):</b> ضم القدمين (Feet together) ← وضع Tandem ← الوقوف على رجل واحدة ← إغماض العينين!</li>
</ol>""",
                'trap': 'قاعدة السلايد المهمة: <i>"A flexed limb is less assisted or resisted by water than a straight limb."</i> احفظ الجملة دي لأن الدكاترة بيحبوها!'
            },
            {
                'q': 'Compare between Water Exercise and Land Exercise.',
                'ar_hint': 'سؤال هاي دي: قارن بين التمارين في الماية والتمارين على الأرض',
                'kind': 'oral',
                'freq': 2,
                'ans': """<table>
  <tr><th>وجه المقارنة</th><th>Water Exercise (في الماء)</th><th>Land Exercise (على الأرض)</th></tr>
  <tr><td><b>الجاذبية والتحميل</b></td><td>الطفو يلغي أو يقلل الوزن (<b>10–50%</b> فقط) ← حماية عالية للمفاصل والعمود الفقري</td><td>تحمل وزن كامل (<b>100%</b> gravity) وزيادة الضغط والصدمات على الغضاريف</td></tr>
  <tr><td><b>طبيعة المقاومة</b></td><td>مقاومة ثلاثية الأبعاد <b>متغيرة حسب السرعة (Accommodative)</b> تتوقف بمجرد توقف المريض (آمنة جداً)</td><td>مقاومة ثابتة الجاذبية (أوزان/أستك) تعتمد على زاوية الشد</td></tr>
  <tr><td><b>نوع الانقباض</b></td><td>تعتمد على <b>Concentric Contractions</b> غالباً في الاتجاهين (DOMS ووجع عضلي أقل!)</td><td>انقباض <b>Concentric + Eccentric</b> (الأوزان تسقط بالجاذبية فتتطلب فرملة eccentric)</td></tr>
  <tr><td><b>الأمان والسقوط</b></td><td>لا يوجد سقوط مفاجئ مؤذٍ ← مثالية للاتزان المبكر وكبار السن والسمنة</td><td>خطر السقوط والإصابة أعلى للمرضى الضعفاء</td></tr>
  <tr><td><b>العزل والاستقرار</b></td><td>صعوبة تثبيت وعزل مفصل واحد بدقة بسبب حركة الجسم الكلية</td><td>سهولة التثبيت والعزل الموضعي لمفصل أو عضلة واحدة</td></tr>
</table>""",
                'trap': ''
            },
            {
                'q': 'Mention the Factors Influencing Aquatic Exercise — and list its Indications & Contraindications.',
                'ar_hint': 'سؤال أبرار وآلاء المنيسي وأمينة ومحمد علي: العوامل المؤثرة في التمارين المائية وموانعها',
                'kind': 'oral',
                'freq': 5,
                'ans': """<p><b>1️⃣ Factors Influencing Aquatic Exercise:</b></p>
<ul>
  <li><b>Water Depth &amp; Body Immersion Level:</b> تحدد نسبة الـ Weight-bearing وضغط الصدر.</li>
  <li><b>Water Temperature:</b> باردة (&lt; 80°F) تبطئ عمل العضلات؛ دافئة (87–98°F) للتمارين اللطيفة والمرونة مع شرب ماء؛ مريض <b>MS</b> ممنوع فوق <b>88°F (Uhthoff phenomenon)</b>!</li>
  <li><b>Physical Properties (Speed, Lever arm, Surface area / Floats, Turbulence).</b></li>
  <li><b>Duration:</b> بحد أقصى <b>≤ 45 دقيقة</b> بسبب إدرار البول 7 أضعاف وإجهاد المريض.</li>
  <li><b>Patient Factors:</b> الخوف من الماء (Hydrophobia)، الكفاءة القلبية والتنفسية، سلامة الجلد.</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ Absolute Contraindications for Pool Immersion:</b></p>
<ul>
  <li><b>Bowel or Bladder Incontinence</b> / Suprapubic catheter / Acute UTI / Vomiting.</li>
  <li><b>Open Septic / Infected Wounds</b> (مانع لنزول المسبح الجماعي لمنع نقل العدوى!).</li>
  <li><b>Uncontrolled Cardiac Dysfunction (Severe CHF)</b> أو <b>Unstable BP</b> أو <b>Severe Respiratory Dysfunction</b>.</li>
  <li><b>Infectious Diseases &amp; Fever</b> / <b>Ruptured membranes in pregnancy</b> / Uncontrolled Epilepsy / Severe PVD or DVT.</li>
  <li><b>Atopic Eczema, Hydrophobia شديد، Acute Rheumatoid Arthritis, أو Impaired thermal sensation بالحروق الشديدة.</b></li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Case Study: A patient presents with ACL Injury and Knee Joint Stiffness — Design the Hydrotherapy Management Program.',
                'ar_hint': 'حالة شيماء ممدوح والامتحان العملي: مريض عنده ACL injury وتيبس (stiffness) هتتعامل معاه بالهيدرو إزاي؟',
                'kind': 'case',
                'freq': 2,
                'ans': """<p>خطة التأهيل بالهيدرو بتتحدد حسب <b>المرحلة</b> وسلامة الجلد/الجرح الجراحي:</p>
<ol>
  <li><b>أولاً — لو فيه Acute Swelling أو Effusion بعد الإصابة/التمرين:</b> نبدأ بـ <b>Cryotherapy</b> (كمادات تلج بغطاء مبلل 15–20 min + رفع الساق) أو <b>Cryokinetics</b> لتقليل النزيف والارتشاح والألم.</li>
  <li><b>ثانياً — لفك الـ Stiffness واستعادة الـ ROM (بعد التئام الجرح والتأكد من عدم وجود Septic wound!):</b>
    <ul>
      <li><b>Heating First:</b> قبل التمرين نسخن المفصل والعضلات بـ <b>Whirlpool دافئ (Lowboy tank أو Pool دافئ 92–96°F / 33–35°C)</b> لزيادة مطاطية الكولاجين وفك تقلص العضلات.</li>
      <li><b>Buoyancy-Assisted Knee ROM:</b> في الماء، المريض يثني ويفرد الركبة بمساعدة الطفو (حركة لطيفة بلا ضغط وزني على الرباط!).</li>
      <li><b>Deep-Water Walking &amp; Squats:</b> عند مستوى الصدر (C7/Xiphoid) يمشي ويعمل ميني-سكوات بأمان لأن الطفو بيحمي الـ ACL graft من قوى القص والوزن الكامل!</li>
    </ul>
  </li>
  <li><b>ثالثاً — التدريج والتقوية:</b> تقليل عمق الماية تدريجياً للوصول لنص الوزن (ASIS) ← إضافة عوامات أو زيادة السرعة لمقاومة عضلات <b>Hamstrings &amp; Quadriceps (Buoyancy-resisted)</b> + تمارين اتزان في دوامات الماء!</li>
</ol>""",
                'trap': 'تحذير حالة امتحان 2021 بالكلية: لو جايلك مريض ACL ومعاه <b>Septic Foot/Axillary Ulcer</b> ← <b>ممنوع تماماً ينزل البول العام</b>! تعالجه بره (كمادات محلية أو تمارين جافة) أو Whirlpool معقم مخصص للجروح بعد السيطرة على العدوى!'
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 3: Hydrocollator Packs & Paraffin Wax
    # ------------------------------------------------------------------
    (
        'thermo',
        'Hydrocollator Hot Packs & Paraffin Wax Bath',
        'Hydrocollator & Paraffin',
        '♨️',
        'Thermal Modalities Lecture + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Hydrocollator Packs &amp; Paraffin Wax Bath</h4>
<ul>
  <li><b>Hydrocollator:</b> جل سيليكا في أغطية قطن ← خزان مية <b>160–170°F (71–79°C)</b> ← حرارة رطبة (<b>Moist Heat</b>) ← لف في <b>6–8 طبقات فوط جافة</b> لـ <b>15–20 دقيقة</b>! (يرفع الجلد 20°F، تحت الجلد 15°F، والعضلة 6°F فقط).</li>
  <li><b>قاعدة خطرة:</b> <b>ممنوع تماماً المريض ينام فوق الكمادة!</b> (وزنه بيعصر الميه ويعجل نقل الحرارة ← حرق مؤكد!).</li>
  <li><b>Paraffin Wax:</b> نسبة <b>4 شمع : 1 زيت برافين</b> (يقلل الانصهار من 54°C إلى <b>45–50°C</b>) ← 3 طرق: <b>Dip-and-Wrap</b> (8–12 غمسة + لف 20 min) / <b>Dip-and-Immerse</b> / <b>Painting</b> (للركبة والكتف).</li>
</ul></div>""",
        [
            {
                'q': 'Define the Hydrocollator Unit, explain its Principle of Operation, and demonstrate its Practical Application steps.',
                'ar_hint': 'سؤال محمد علي وإسراء فوزي: تعريف الـ Hydrocollator ومبدأ العمل والتطبيق العملي',
                'kind': 'prac',
                'freq': 5,
                'ans': """<p><b>Definition &amp; Principle:</b> وحدة تسخين أوتوماتيكية (Thermostat-controlled stainless-steel tank) تحفظ الماء عند <b>160–170°F (71–79°C)</b> لتسخين كمادات قماشية محشوة بـ <b>Silica Gel granules</b>، اللي بتمتص كميات هائلة من الماء وتكوّن جل يحتفظ بالـ <b>Moist Conductive Heat</b> لفترة طويلة.</p>""",
                'steps': """<ol>
  <li><b>Assessment:</b> كشف المنطقة، فحص سلامة الجلد (لا قرح أو التهابات حادة)، <b>اختبار الإحساس الحراري (Hot vs Cold)</b>، وإزالة المجوهرات والكريمات.</li>
  <li><b>Towel Wrapping:</b> إخراج الكمادة بملقط، تصفيتها ثواني، ولفها في <b>6 إلى 8 طبقات</b> من الفوط الجافة السميكة (أو Commercial terry cover + فوطتين).</li>
  <li><b>Safe Placement:</b> وضع الكمادة <b>فوق المريض (On top of body part)</b> وليس تحته! وضع مريح للمريض مع <b>جرس نداء (Call bell)</b>.</li>
  <li><b>Inspection &amp; Duration:</b> مراجعة لون الجلد بعد أول <b>5 دقائق</b> (احمرار مبرقش مقبول؛ لو أبيض/فقاعات أو وجع لاذع نزود فوط أو نوقف!). المدة القياسية <b>15 إلى 20 دقيقة</b> (أو حتى تبرد).</li>
</ol>""",
                'trap': 'اختراق الحرارة بالأرقام (سؤال امتحان): الجلد يرتفع حتى <b>20°F</b>، النسيج تحت الجلد حتى <b>15°F</b>، والعضلات تحته حتى <b>6°F فقط</b>!'
            },
            {
                'q': 'Explain how Hydrocollator Packs reduce Pain & Muscle Spasm (+ Clinical Indications).',
                'ar_hint': 'سؤال الشيماء محمد: إزاي كمادات الهيدروكوليتور بتقلل الألم والتقلص العضلي + الدواعي',
                'kind': 'oral',
                'freq': 8,
                'ans': """<p><b>1️⃣ آلية تسكين الألم (Pain Relief):</b></p>
<ul>
  <li>تنبيه المستقبلات الحرارية السطحية وإغلاق بوابة الألم (<b>Gate Control Theory</b>) + ارتفاع سريع في الحرارة يخلق <b>Counter-irritant effect</b> ويرفع الـ Pain threshold.</li>
  <li>التوسع الوعائي السطحي (Vasodilation) يزود سريان الدم فيغسل الفضلات الأيضية والوسائط المهيّجة للأعصاب (Bradykinin/Lactic acid).</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ آلية تقليل التقلص العضلي (Muscle Spasm Reduction):</b></p>
<ul>
  <li>الحرارة الرطبة تزيد سريان الدم للعضلة فتكسر حلقة الـ Ischemia-Spasm، وتقلل نشاط الـ Gamma efferent &amp; Muscle spindle firing فتسترخي العضلة وتزيد مطاطية الكولاجين!</li>
</ul>
<p style="margin-top:8px;"><b>✅ Indications:</b> الألم وتقلص العضلات السطحية (زي Upper trapezius / Neck / LBP)، الالتهاب المزمن لامتصاص الارتشاح، تيبس المفاصل السطحية والالتصاقات قبل التمارين و Mobilization.</p>""",
                'trap': ''
            },
            {
                'q': 'List the Contraindications, Dangers, and Disadvantages of Hydrocollator Packs in detail.',
                'ar_hint': 'أشهر سؤال في الكمادات الساخنة (تكرر ×9 طلاب: الموانع + المخاطر + العيوب بالتفصيل!)',
                'kind': 'oral',
                'freq': 9,
                'ans': """<p><b>🚫 Contraindications:</b></p>
<ul>
  <li><b>Impaired skin thermal sensation</b> (خطر الحرق الصامت).</li>
  <li><b>Open or infected wounds</b> / Skin lesions (Eczema, Athlete's foot, Severe acne).</li>
  <li><b>Acute inflammation / Acute hemorrhage / Gross edema</b>.</li>
  <li><b>Circulatory dysfunction:</b> DVT, Severe varicose veins, Severe PVD / Arterial disease.</li>
  <li><b>Malignant tumors &amp; Active TB</b> / <b>Strong narcotics or analgesics</b> (ترفع عتبة الألم) / Recent deep X-ray therapy (&lt;3 mo) / Unreliable patients (أطفال/كبار سن جداً).</li>
</ul>
<p style="margin-top:8px;"><b>⚠️ Dangers &amp; Disadvantages in Detail:</b></p>
<ol>
  <li><b>Risk of Severe Skin Burns:</b> خصوصاً لو الفوط أقل من 6–8 طبقات أو رطبة زيادة، أو لو <b>استلقى المريض فوق الكمادة (Supine on pack)</b> فوزن جسمه يعصر الفوط ويسرّع انتقال الماء الساخن للجلد بلا مهرب للحرارة!</li>
  <li><b>Superficial Penetration Only:</b> تسخين سطحي (العضلة بتزيد 6°F بس — مش مناسب للعضلات العميقة زي الـ Hip).</li>
  <li><b>Heavy Weight of Pack:</b> وزن الكمادة المشبعة بالماء قد يضغط ويسبب ألماً على المفاصل الرقيقة أو الملتهبة (مثل الرقبة الحادة).</li>
  <li><b>Static &amp; Cooling Modality:</b> لا تسمح للمريض بأداء التمارين أثناء وجود الكمادة، وحرارتها بتبرد تدريجياً أثناء الجلسة + ممنوع لبس Dynamic splints أثناء وضع الكمادة!</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'Paraffin Wax: Explain its Mixing Ratio (4:1), why Mineral Oil is added, and its Physiological Effects.',
                'ar_hint': 'نسبة البرافين والزيت + فائدة الزيت + التأثيرات الفسيولوجية للشمع (تكرر ×6 طلاب)',
                'kind': 'oral',
                'freq': 6,
                'ans': """<p><b>النسبة وسبب إضافة الزيت (4:1 Ratio):</b></p>
<ul>
  <li>يتكون الحوض من خليط <b>4 أجزاء شمع برافين : 1 جزء زيت معدني/برافين (4:1)</b>.</li>
  <li><b>ليه بنضيف الزيت المعدني؟</b>
    <ol>
      <li>يخفض درجة انصهار الشمع من <b>54°C (129°F)</b> إلى <b>45–50°C (113–122°F)</b> ليظل الشمع سائلاً ودافئاً بلا حرق للجلد!</li>
      <li>يجعل الشمع طرياً سهل التقشير بعد الجلسة وينعم الجلد.</li>
    </ol>
  </li>
</ul>
<p style="margin-top:8px;"><b>Physiological Effects (4 تأثيرات أساسية):</b></p>
<ul>
  <li><b>1. Heat Production (التسخين):</b> بعد 30 دقيقة لف، ترتفع حرارة الجلد <b>8–13°C</b>، اللفافة تحت الجلد <b>5°C</b>، والعضلات السطحية <b>2–3°C</b> (يرتفع الجلد سريعاً لكن بعد 15–20 دقيقة يبدأ يبرد).</li>
  <li><b>2. Circulatory Hyperemia:</b> توسع وعائي سطحي وزيادة سريان الدم للأنسجة الضامة السطحية.</li>
  <li><b>3. Analgesic / Sedative Effect:</b> تسكين الألم وإرخاء التقلصات باليدين والقدمين.</li>
  <li><b>4. Skin Softening &amp; Stretching:</b> يترك الجلد رطباً ناعماً طرياً (Moist, pliable)، مما يسهل فك الندبات والالتصاقات وتنفيذ Mobilization فوراً بعده!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Describe the 3 Practical Techniques of Paraffin Wax application (Dip-and-Wrap vs Dip-and-Immerse vs Painting).',
                'ar_hint': 'خطوات طرق تطبيق شمع البرافين عملياً (تكرر ×6 طلاب: dip-wrap / dip-immerse / painting)',
                'kind': 'prac',
                'freq': 6,
                'ans': """<p>قبل أي طريقة: غسل وتجفيف اليد/القدم جيداً بالماء والصابون، فحص الإحساس والجلد (خالي من الجروح)، وخلع الخواتم والساعات. تأكد من حرارة الحوض (45–50°C).</p>""",
                'steps': """<ol>
  <li><b>1. Dip-and-Wrap (الأكثر أماناً وشيوعاً — للأطراف البعيدة):</b>
    <br>• غمس اليد (بأصابع مفرودة قليلاً بلا تحريك الأصابع عشان الطبقة ما تتشققش!) وإخراجها لتنشف ثواني.
    <br>• تكرار الغمس <b>8 إلى 12 مرة</b> (مع الحرص إن كل غمسة تبقى تحت حرف الطبقة السابقة حتى لا يتسلل شمع ساخن للجلد!) لتكوين قفاز سميك (≈ ½ inch).
    <br>• تغليف القفاز بكيس بلاستيك ثم فوطة سميكة لمدة <b>20 دقيقة</b>، ثم تقشيره وإرجاع الشمع (لو نظيف).
  </li>
  <li><b>2. Dip-and-Immerse (الأكثر حرارة وفاعلية):</b>
    <br>• بعد تكوين القفاز المبدئي (8–12 غمسة)، يُترك الطرف <b>مغموراً جوه حمام الشمع</b> لمدة الـ <b>20 دقيقة</b> (تجنبه لو الإحساس ضعيف أو الحمام ساخن جداً!).
  </li>
  <li><b>3. Painting / Brushing Technique:</b>
    <br>• للأماكن التي يصعب غمسها (<b>الركبة، الكوع، الكتف، الظهر</b>): دهان 8–12 طبقة من الشمع بالفرشاة بالتتابع ثم التغطية بكيس وفوطة 20 دقيقة!
  </li>
</ol>""",
                'trap': 'لو الدكتور سألك في اللجنة: ليه مينفعش المريض يحرك صوابعه جوه القفاز الشمعي وهو في البلاستيك؟ لأن تحريك الأصابع يكسر طبقة الشمع الصلبة فينفتح فراغ يدخل منه هواء أو يتسرب شمع ساخن يعمل حرق!'
            },
            {
                'q': 'Enumerate the Indications, Contraindications, Advantages & Disadvantages of Paraffin Wax Therapy.',
                'ar_hint': 'سؤال رحاب ومحمود وفاطمة ومحمد علي وريهام ودعاء: مميزات وعيوب ودواعي وموانع شمع البرافين',
                'kind': 'oral',
                'freq': 7,
                'ans': """<p><b>✅ Indications:</b> تيبس المفاصل الصغيرة (اليدين والقدمين بعد الجبس)، الروماتويد في المرحلة غير الحادة (Subacute/Chronic RA)، التهاب المفاصل التنكسي (OA)، الالتصاقات وندبات الحروق (بعد اكتمال التئام الجلد)، والـ Tenosynovitis والتقلصات القديمة.</p>
<p style="margin-top:8px;"><b>🚫 Contraindications:</b> فقدان الإحساس بالجلد، الجروح المفتوحة أو العدوى الجلدية/الإكزيما، أمراض الأوعية الدموية والدوالي والـ PVD/DVT، التورم الشديد (Gross edema)، الأورام والسل، والمسكنات القوية.</p>
<table>
  <tr><th>Advantages (المميزات)</th><th>Disadvantages (العيوب)</th></tr>
  <tr><td>• يلتف بانتظام حول التضاريس المعقدة للأصابع والرسغ<br>• يترك الجلد رطباً ومرناً جداً قبل الإطالة<br>• متاح لعلاج عدة مرضى وممكن تجهيزه بالمنزل<br>• يحافظ على حرارة موحدة نسبياً</td><td>• محدود عملياً للأطراف البعيدة غالباً<br>• وسيلة سلبية (Passive — صعوبة التمرين أثناء اللف)<br>• الحرارة بتقل بعد 20 دقيقة ولا يمكن ضبطها بعد اللف<br>• فوضى وتراكم رواسب في القاع ← يحتاج تفريغ وتنظيف <b>مرتين سنوياً على الأقل (كل 6 شهور)</b>!</td></tr>
</table>""",
                'trap': ''
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 4: Mud Therapy (Peloids) & Fluidotherapy
    # ------------------------------------------------------------------
    (
        'peloid',
        'Peloids (Mud Therapy) & Fluidotherapy',
        'Mud & Fluidotherapy',
        '🌿',
        'Lecture 4 (Dr. Mahmoud Ewidea) + Mindcraft & PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Mud Therapy (Peloids) &amp; Fluidotherapy</h4>
<ul>
  <li><b>الخواص الفيزيائية للطمي:</b> <b>High Heat Capacity + Low Thermal Conductivity</b> (يحتفظ بالحرارة وينقلها ببطء عميقاً!). يُجمع من عمق <b>≥ 2 feet</b>، سُمك الكمادة <b>1–2 cm</b> لمدة <b>20–30 min</b>.</li>
  <li><b>جدول الأيونات (حفظ 100%):</b> <b>Zinc</b> = فطريات | <b>Copper</b> = حساسية | <b>Iodine</b> = التصاقات و ROM | <b>Magnesium</b> = تورم/Edema | <b>Salicylates</b> = ألم.</li>
  <li><b>ألوان الطمي داخلياً:</b> Yellow (هضم وسكر وكبد) | White (مخ وكبد) | Black (تسمم وجلد) | Red (بطن وروماتويد وشلل).</li>
  <li><b>Fluidotherapy:</b> حرارة <b>جافة</b> بالحمل القسري (Forced convection) ببودرة سليلوز مطحونة من <b>كيزان الذرة (Corn cobs)</b> عند <b>100–125°F (38–51.7°C)</b> — ميزته الكبرى: المريض بيتمرن جواه ويزيل التحسس (Desensitization)!</li>
</ul></div>""",
        [
            {
                'q': 'Classify the Types of Therapeutic Mud (Origin & Composition) and state how Mud is Prepared.',
                'ar_hint': 'سؤال متكرر جداً (9 طلاب: أماني، دينا، نور، هديل، عمرو، محمد جمال، نور الدين): أنواع الطمي وشروط تحضيره',
                'kind': 'oral',
                'freq': 9,
                'ans': """<p><b>1️⃣ أنواع الطمي حسب المنشأ (Origin-Based Types — 4 أنواع):</b></p>
<ol>
  <li><b>Moor Mud (Peat / طمي المستنقعات):</b> يتكون على مدار آلاف السنين من تحلل النباتات والطحالب؛ غني جداً بأحماض <b>Humic &amp; Fulvic Acids</b> القوية كمضاد التهاب ومجدد للخلايا.</li>
  <li><b>Black Sulfurous Mud (الطمي الكبريتي الأسود):</b> يوجد في قاع البحيرات المالحة والخلجان؛ غني بالكبريت والأملاح، ممتاز للأمراض الجلدية المزمنة والمفاصل.</li>
  <li><b>Mineral Clay (Fuller's Earth / Multani Mitti):</b> طمي معدني عالي الامتصاص، يستخدم غالباً ككمادات باردة/دافئة لسحب السموم وتهدئة الجلد.</li>
  <li><b>Dead Sea Mud (طمي البحر الميت):</b> فائق الملوحة غني بالماغنسيوم والكالسيوم والسيليكا؛ مشهور عالمياً بعلاج <b>الصدفية (Psoriasis)</b> والإكزيما.</li>
</ol>
<p style="margin-top:8px;"><b>2️⃣ حسب التكوين الحبيبي (Composition):</b> <b>Clay Mud</b> (ناعم ولزج جداً)، <b>Silt Mud</b> (ناعم وزلق بلا التصاق)، و <b>Sandy Mud</b> (خشن ويصرف الماء سريعاً).</p>
<p style="margin-top:8px;"><b>3️⃣ شروط التحضير (Preparation):</b> يُجمع من منطقة نقية على عمق لا يقل عن <b>قدمين (at least 2 feet depth)</b> بعيداً عن التلوث السطحي، ثم يُجفف جيداً ويُطحن ويُنخل (Sieved) لفصل الحصى والشوائب النباتية.</p>""",
                'trap': ''
            },
            {
                'q': 'Explain the Thermal, Mechanical, and CHEMICAL Effects of Mud (Ion Transfer + Internal Color Usage).',
                'ar_hint': 'سؤال فاطمة الشرقاوي وفاطمة مجدي: التأثير الكيميائي للطمي وأيوناته + استخداماته حسب اللون',
                'kind': 'oral',
                'freq': 5,
                'ans': """<ul>
  <li><b>1. Physical / Thermal Effect:</b> يتميز الطمي بـ <b>سعة حرارية عالية وتوصيل حراري منخفض جداً (High heat capacity &amp; low thermal conductivity)</b> فيحتفظ بالحرارة ويوصلها ببطء وثبات لأعماق الأنسجة.</li>
  <li><b>2. Mechanical Effect:</b> ضغطه اللين المتجانس ولزوجته البلاستيكية مع الأسموزية تليّن الجلد وتساعد على امتصاص التجمعات السائلة.</li>
  <li><b>3. Chemical Effect (Ion Transfer / مثل Iontophoresis):</b> المعادن والأيونات في الطمي تنتقل عبر مسام الجلد لتحقيق التأثير العلاجي:
    <table>
      <tr><th>الأيون / المادة</th><th>الاستخدام والتأثير العلاجي</th></tr>
      <tr><td><b>Zinc (الزنك)</b></td><td>مضاد للفطريات (<b>Fungal infections</b>)</td></tr>
      <tr><td><b>Copper (النحاس)</b></td><td>لحالات الحساسية (<b>Allergic conditions</b>)</td></tr>
      <tr><td><b>Iodine (اليود)</b></td><td>تليين الالتصاقات وزيادة المدى الحركي (<b>Adhesions &amp; ↑ ROM</b>)</td></tr>
      <tr><td><b>Magnesium (الماغنسيوم)</b></td><td>علاج التورم والارتشاح (<b>Edema treatment</b>)</td></tr>
      <tr><td><b>Salicylates (الساليسيلات)</b></td><td>تسكين الألم وتخفيف الالتهاب (<b>Pain relief</b>)</td></tr>
    </table>
  </li>
  <li><b>4. الاستخدام الداخلي للطمي حسب اللون (Internal Clay Drug — 1–2 tsp مع كوب ماء):</b>
    <br>• <b>Yellow mud:</b> أمراض الهضم والبطن والسكر (Diabetes) وتضخم الكبد والطحال.
    <br>• <b>White mud:</b> اضطرابات المخ والكبد.
    <br>• <b>Black mud:</b> حالات التسمم والأمراض الجلدية.
    <br>• <b>Red mud:</b> آلام البطن، الروماتويد (RA)، والشلل (Paralysis).
  </li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Mud Therapy: Discuss its Indications, Contraindications, Disadvantages, and explain its Application Techniques.',
                'ar_hint': 'دواعي وموانع وعيوب وتكنيك تطبيق الطمي (تكرر ×7 طلاب)',
                'kind': 'prac',
                'freq': 7,
                'ans': """<p><b>✅ Indications:</b> أمراض المفاصل المزمنة (OA &amp; Chronic arthritis)، آلام أسفل الظهر المزمنة، التيبس بعد الإصابات، التهاب الأعصاب السكري (Diabetic peripheral neuritis)، النقرس (Gout)، الألم العصبي (Neuralgia)، السمنة، والأمراض الجلدية المزمنة كالصدفية.</p>
<p style="margin-top:8px;"><b>🚫 Contraindications &amp; Disadvantages:</b></p>
<ul>
  <li><b>Contraindications:</b> الالتهاب الحاد، أمراض القلب وارتفاع الضغط والقصور الوعائي، أمراض الجهاز التنفسي، <b>الجروح المفتوحة المعدية</b> (إلا في استخدام فردي مخصص لمرة واحدة)، <b>السل النشط (TB)</b>، الأورام، حساسية الجلد، و<b>رهاب الأماكن المغلقة / عدم تحمل ثقل الطمي (Claustrophobia / Sensitivity to pressure)</b>!</li>
  <li><b>Disadvantages:</b> صعوبة وفوضى التنظيف بعد الجلسة، ثقل الوزن على المريض (خاصة في الحمام الكامل على الصدر)، وخطر نقل العدوى لو تم إعادة استخدام نفس الطمي لأكثر من مريض!</li>
</ul>""",
                'steps': """<ol>
  <li><b>طريقة الكمادات الموضعية (Local Mud Pack Application):</b>
    <br>• تحضير عجينة ناعمة دافئة (أو باردة لو للالتهاب) من الطمي المنخول في وعاء غير تفاعلي.
    <br>• فرد طبقة بسمك <b>1 إلى 2 cm (0.5–1 inch)</b> مباشرة على المنطقة المصابة (الركبة، الظهر، الكتف).
    <br>• التغطية بمفرش بلاستيك وفوطة/بطانية دافئة لحفظ الحرارة لمدة <b>20 إلى 30 دقيقة</b> ثم الغسل بالماء الدافئ والتجفيف!
  </li>
  <li><b>حمام الطمي الكامل (Full Mud Bath):</b> غمر الجسم في حوض طمي دافئ حتى الصدر/الرقبة لمدة 20–30 دقيقة (مراقبة النبض والضغط باستمرار!) ثم شطف الجسم بماء فاتر.</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'Define Fluidotherapy and mention its main Characteristics & Operating Parameters.',
                'ar_hint': 'سؤال محمد شوقي: تعريف الفلويدوثيرابي وخصائصه ووسط التسخين ودرجات حرارته',
                'kind': 'oral',
                'freq': 3,
                'ans': """<p><b>Definition:</b> جهاز تسخين سطحي <b>جاف (Dry Superficial Heat)</b> ينقل الحرارة عبر <b>الحمل القسري (Forced Convection)</b> باستخدام تيار هواء ساخن يُدفع من أسفل عبر حبيبات دقيقة فيُعلقها بالهواء فتتصرف كالسائل!</p>
<ul>
  <li><b>Medium (الوسط المعلق):</b> حبيبات سليلوز ناعمة جداً مطحونة من <b>كيزان الذرة الطبيعية (Finely ground cellulose particles from corn cobs)</b>.</li>
  <li><b>Operating Temperature:</b> <b>100°F إلى 125°F (38°C إلى 51.7°C)</b> — الشائع سريرياً حوالي 115°F؛ وللمرضى المعرضين للـ <b>Edema</b> بنستخدم <b>أقل حرارة (~100–105°F)</b> مع تقليل حركة الهواء لتجنب التورم!</li>
  <li><b>Body Regions &amp; Duration:</b> مخصص للأطراف البعيدة فقط (<b>Distal extremities: اليدين، الرسغ، القدمين، الكاحل</b>) عبر فتحات كمّية محكمة، ولمدة <b>15–20 دقيقة</b>.</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Discuss the Physiological Effects and Therapeutic Advantages of Fluidotherapy (over Paraffin & Hot Packs).',
                'ar_hint': 'سؤال مني عز: التأثيرات الفسيولوجية ومميزات الفلويدوثيرابي عن الشمع والكمادات',
                'kind': 'oral',
                'freq': 2,
                'ans': """<p><b>Physiological Effects:</b></p>
<ul>
  <li>توسع وعائي سطحي وزيادة سريان الدم والأيض بدون رطوبة.</li>
  <li>تسكين الألم عبر آلية <b>Gate Control Theory</b> بتحفيز مستقبلات اللمس المستمر مع التسخين.</li>
  <li><b>Tactile Desensitization (إزالة التحسس المفرط):</b> قصف الجزيئات اللينة المتحركة للجلد ممتاز للندبات المؤلمة (Hypersensitive scars) وبقايا الأطراف المبتورة (Amputation stumps) وحالات الـ CRPS!</li>
  <li>تليين الكولاجين وتقليل تيبس مفاصل اليد والقدم.</li>
</ul>
<p style="margin-top:8px;"><b>✅ Key Advantages over Paraffin &amp; Hydrocollator:</b></p>
<ol>
  <li><b>Active Exercise During Heating:</b> الميزة الأعظم — يقدر المريض يدخل إيده ويعمل <b>تمارين نشطة ومقاومة (Active ROM &amp; Squeeze exercises)</b> وهو بيتدفى جوه الكابينة (المعالج يقدر يدخل إيده من فتحة تانية يساعده في Mobilization!).</li>
  <li><b>Dry &amp; Hygienic:</b> حرارة جافة لا تسبب بلل أو تقشير شمعي أو وزن ثقيل على اليد الحساسة.</li>
  <li><b>Precise Temperature &amp; Agitation Control:</b> تقدر تضبط الحرارة وسرعة الهواء بدقة في أي ثانية!</li>
</ol>""",
                'trap': ''
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 5: Cryotherapy & Heat vs Cold Comparison
    # ------------------------------------------------------------------
    (
        'cryo',
        'Cryotherapy & Heat vs Cold Comparison',
        'Cryotherapy & Heat vs Cold',
        '❄️',
        'Lecture 5 (Cryotherapy) + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Cryotherapy &amp; Heat vs Cold</h4>
<ul>
  <li><b>تعريف التبريد:</b> سحب الطاقة الحرارية بعيداً عن الأنسجة (Transfer of energy away from tissue).</li>
  <li><b>قانون Van 't Hoff:</b> كل انخفاض <b>1°C</b> يقلل الأيض بـ <b>13% (1/8)</b> ← يحمي من <b>Secondary Hypoxic Injury</b>!</li>
  <li><b>Hunting Response (CIVD):</b> لو التبريد طال فوق 10–15 دقيقة، الجسم يفرز <b>Histamine-like</b> لعمل دورات تمدد وعائي (4–6 دقائق)؛ الجلد بيبان وردي بسبب كثرة الـ <b>Oxyhemoglobin</b>!</li>
  <li><b>قواعد الأمان:</b> دايماً فوطة مبللة عازلة بين الكمادة والجلد، المدة <b>15–20 min</b>، وتجنب التبريد المطول على الأعصاب السطحية (زي <b>Peroneal nerve</b> عند رأس الـ Fibula عشان مايحصلش Neuropraxia!).</li>
</ul></div>""",
        [
            {
                'q': 'Define Cryotherapy and explain all Local & Physiological Effects of Cold (including Van ’t Hoff Law & Hunting Response CIVD).',
                'ar_hint': 'سؤال نور راضي ومصطفى المرسي وخلود وسناء: تعريف التبريد وتأثيراته الموضعية والفسيولوجية',
                'kind': 'oral',
                'freq': 6,
                'ans': """<p><b>Definition:</b> الاستخدام العلاجي للبرودة موضعياً أو عاماً لعلاج الإصابات والالتهابات؛ والفيزياء بتاعته هي <b>نقل وسحب الطاقة الحرارية بعيداً عن أنسجة الجسم (Transfer of energy away from tissues)</b>.</p>
<p style="margin-top:8px;"><b>Local &amp; Physiological Effects:</b></p>
<ol>
  <li><b>Immediate Vasoconstriction &amp; ↓ Blood Flow:</b> انقباض فوري للأوعية الجلدية (تنبيه مباشر للعضلات الملساء + رد فعل سمبثاوي) + <b>زيادة لزوجة الدم (↑ Viscosity)</b> ← يقلل النزيف والـ Hematoma فوراً بعد الإصابة.</li>
  <li><b>Edema Control (السيطرة على التورم):</b> تقليل الضغط الهيدروستاتيكي في الشعيرات + تقليل نفاذية جدران الشعيرات ← منع تسرب السوائل للأنسجة.</li>
  <li><b>Cellular Metabolism &amp; Secondary Hypoxic Injury (Van 't Hoff's Law):</b> يقل معدل الأيض بـ <b>13% (1/8) لكل انخفاض 1°C</b> ← فيقل استهلاك الخلايا للأكسجين وتُحمى الأنسجة المجاورة للإصابة من الموت بنقص الأكسجين الثانوي!</li>
  <li><b>Analgesia (تسكين الألم):</b> إبطاء سرعة توصيل الأعصاب الحسية (<b>↓ NCV</b>) + رفع عتبة الألم + تأثير Counterirritant (Gate control).</li>
  <li><b>Modulation of Muscle Spasm &amp; Spasticity:</b> التطبيق المطول (15–20 min) يقلل نشاط <b>Gamma motor neurons</b> وحساسية مغازل العضلات (<b>Muscle spindles</b>) فيكسر التشنج والسباستيستي؛ بينما التلج الخاطف (Brief icing ثواني) يحفز Alpha motor!</li>
  <li><b>Hunting Response / CIVD:</b> مع التبريد الشديد المطول (&gt; 10–15 min) يحصل تعاقب انقباض وتمدد (4–6 min) بفعل مواد <b>Histamine-like</b> لحماية الجلد من التجمد — ويظهر لون وردي لأن البرودة تمنع تفكك الأكسجين فيبقى الدم ممتلئاً بـ <b>Oxyhemoglobin</b>!</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'What are the different Methods of Tissue Cooling, and how do you apply Cold in the Safest Practical Manner?',
                'ar_hint': 'سؤال أميرة وآلاء وسارة وندى ومريم بدران: طرق التبريد وإزاي تطبق التلج بأأمن طريقة (safest manner)؟',
                'kind': 'prac',
                'freq': 6,
                'ans': """<p><b>طرق التبريد الفيزيائية الـ 3 (Methods of Cooling):</b></p>
<ol>
  <li><b>Conductive Cooling (التوصيل المباشر):</b> مثل <b>Crushed Ice Packs</b>، Frozen gel packs، Ice massage (كوباية تلج)، Wet iced towels.</li>
  <li><b>Convective Cooling (الحمل الحراري):</b> مثل <b>Cold Whirlpool / Ice immersion bath</b> أو مروحة هواء بارد لتقليل الحرارة العالية.</li>
  <li><b>Evaporative Cooling (التبخير):</b> سوائل متطايرة باردة مثل <b>Vapocoolant Sprays (Ethyl chloride &amp; Fluoromethane)</b> تنزل حرارة الجلد حتى <b>-4°C</b> (تُرش بزاوية 30° على بعد 12 inch في خطوط متوازية من الـ Trigger point لمنطقة الألم).</li>
</ol>""",
                'steps': """<ol>
  <li><b>Check Contraindications:</b> استبعاد حساسية البرد، رينود، الجروح المكشوفة، وضعف الإحساس/الدورة الدموية.</li>
  <li><b>Damp Barrier Towel Rule (الأهم عملياً!):</b> خاصة مع <b>Frozen Gel Packs</b> (اللي حرارتها تحت الصفر ممكن تعمل Frostbite!) — ممنوع تلامس الجلد عاري؛ لازم تضع <b>فوطة مبللة (Damp towel)</b> بين الكمادة والجلد لأنها تنقل البرودة وتحمي الجلد من حرق الصقيع!</li>
  <li><b>Nerve Protection:</b> تجنب وضع التلج لمدة طويلة مباشرة فوق الأعصاب السطحية (زي <b>Common Peroneal Nerve</b> عند رأس الـ Fibula أو Ulnar nerve عند الكوع) لمنع شلل العصب المؤقت (<b>Cold-induced Neuropraxia</b>).</li>
  <li><b>Duration Monitoring:</b> الجلسة <b>15–20 دقيقة فقط</b>، وراقب لون الجلد في أول 5 دقائق لو ظهر لون شاحب/أزرق شديد أو تنميل مستمر أوقف فوراً! (حالات <b>CBAN stages</b>: Cold ← Burning ← Aching ← Numbness!).</li>
</ol>""",
                'trap': 'سؤال مريم بدران وندى أحمد ("كان سؤال صدمة: apply cold in safest manner"): السر في كلمتين قدام الدكتور هما <b>Damp barrier towel (عشان الـ Frostbite من الـ Gel pack) + 15–20 min limit + Avoid superficial peroneal/ulnar nerves</b>!'
            },
            {
                'q': 'List the Indications (including Cryokinetics & Cryostretch), Contraindications & Precautions of Cryotherapy.',
                'ar_hint': 'سؤال أميرة عثمان وسارة وآلاء: دواعي التلج والموانع والاحتياطات',
                'kind': 'oral',
                'freq': 5,
                'ans': """<p><b>✅ Indications:</b></p>
<ul>
  <li><b>Acute Soft Tissue Trauma (أول 24–48 ساعة):</b> التواءات، تمزق عضلي، كدمات، نزيف حاد وتورم مفصلي (Effusion).</li>
  <li><b>Acute Tendinitis / Bursitis &amp; Acute Pain/Spasm</b> (ما عدا التقلص بسبب Ischemia!).</li>
  <li><b>Spasticity Reduction:</b> تبريد مطول 15–20 دقيقة لمرضى UMN lesions / Stroke.</li>
  <li><b>Cryokinetics:</b> تبريد حتى التخدير ← يليه <b>Active pain-free exercise</b> لاستعادة الحركة والمدى بدري!</li>
  <li><b>Cryostretch:</b> تبريد حتى التخدير ← Static stretch ← Isometric contraction ← تكرار!</li>
</ul>
<p style="margin-top:8px;"><b>🚫 Contraindications &amp; Precautions:</b></p>
<ul>
  <li><b>Raynaud's Disease / Phenomenon</b> (انقباض شرياني عنيف يسبب زرقة وغرغرينا!).</li>
  <li><b>Cold Hypersensitivity (Cold urticaria / Cryoglobulinemia / Hemoglobinuria).</b></li>
  <li><b>Regenerating Peripheral Nerves</b> (بيأخر تجديد العصب!) &amp; <b>Over superficial nerves</b> لمدة طويلة (Neuropraxia).</li>
  <li><b>Severe Arterial Insufficiency / PVD / Impaired Thermal Sensation / Uncovered open wounds.</b></li>
  <li><b>Ischemic Muscle Spasm</b> (في نقص التروية البرودة تزيد الألم والـ Ischemia سوءاً!) وبعض حالات RA لو التلج يزود تيبسهم.</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Compare in full between the Physiological Effects and Clinical Indications of HEAT vs COLD.',
                'ar_hint': 'سؤال أحمد النحاس وسلمى وعنان وإبراهيم وعبدالعزيز: مقارنة كاملة بين تأثير ودواعي الحرارة vs البرودة',
                'kind': 'oral',
                'freq': 5,
                'ans': """<table>
  <tr><th>المعيار</th><th>Heat (Thermotherapy)</th><th>Cold (Cryotherapy)</th></tr>
  <tr><td><b>الأوعية وسريان الدم</b></td><td><b>Vasodilation (تمدد وعائي)</b> و ↑ سريان الدم الموضعي</td><td><b>Vasoconstriction (انقباض وعائي)</b> أولاً و ↑ لزوجة الدم و ↓ سريان الدم</td></tr>
  <tr><td><b>معدل الأيض (Metabolism)</b></td><td><b>يزيد (↑ 10–13% لكل +1°C)</b> واستهلاك الأكسجين</td><td><b>يقل (↓ 13% لكل -1°C — Van 't Hoff)</b> ← يحمي من Secondary hypoxia</td></tr>
  <tr><td><b>الوذمة والنزيف (Edema)</b></td><td><b>يزيد النزيف والارتشاح في الحاد</b> (يستخدم فقط لتصريف الـ Chronic edema)</td><td><b>يقلل النزيف والـ Hematoma والوذمة الحادة</b> بتقليل نفاذية وضغط الشعيرات</td></tr>
  <tr><td><b>الألم (Pain Relief)</b></td><td>يسكن الألم بـ Gate control، غسيل الفضلات، وتهدئة الأعصاب</td><td>يسكن الألم بـ Gate control، <b>إبطاء NCV</b>، وتخدير المستقبلات</td></tr>
  <tr><td><b>التقلص والتشنج</b></td><td>يرخي الـ <b>Myofascial spasm (والمزمن/نقص التروية)</b></td><td>يقلل التقلص الحاد و<b>يخفض الـ Spasticity</b> بتقليل الـ Gamma و Spindles</td></tr>
  <tr><td><b>الكولاجين والتيبس</b></td><td><b>يزيد مرونة الكولاجين (↑ Extensibility) ويقلل التيبس</b></td><td><b>يزيد تيبس المفصل (↑ Stiffness)</b> ويقلل مطاطية الأنسجة الضامة!</td></tr>
  <tr><td><b>أهم الدواعي (Indications)</b></td><td>• الآلام المزمنة وتحت الحادة<br>• تيبس المفاصل والندبات (قبل الإطالة!)<br>• تشنج العضلات المزمن / نقص التروية<br>• تسريع التئام الأنسجة المزمنة</td><td>• <b>أول 24–48 ساعة للإصابات الحادة</b><br>• تقليل الوذمة الحادة والارتشاح والنزيف<br>• السيطرة على الـ Spasticity الحركية<br>• بروتوكولات <b>Cryokinetics &amp; Cryostretch</b></td></tr>
</table>""",
                'trap': ''
            },
        ],
    ),
]

COMMITTEES = [
    {
        'name': 'Mud Therapy (Peloids) + Hydrocollator + Fluidotherapy',
        'note': 'نمط محمد علي ودينا الشاعر ومنى عز',
        'qs': [
            'Types of Therapeutic Mud (Peloids), Chemical Effects (Ion Transfer), Indications & 1 Application Technique.',
            'Hydrocollator Unit: Definition, Principle, Application Steps, Contraindications & Dangers.',
            'Fluidotherapy: Definition, Medium, Physiological Effects & Advantages over Paraffin/Packs.',
        ],
    },
    {
        'name': 'Aquatic Exercises + Water Properties + Heat vs Cold',
        'note': 'نمط حبيبة محمد وحنان الشحات وهاي دي وميرنا منتصر',
        'qs': [
            'Properties of Water & how to utilize them clinically in Aquatic Exercises.',
            'Types of Aquatic Exercises, their Progression and Modifications (+ Water vs Land exercise).',
            'Compare between Physiological Effects and Indications of Heat vs Cold.',
        ],
    },
    {
        'name': 'Paraffin Wax Practical + Safe Cryotherapy + ACL Case',
        'note': 'نمط شيماء ممدوح ورحاب حجاج ومريم بدران',
        'qs': [
            'Case Study: Patient with ACL Injury & Knee Joint Stiffness — How do you manage with Hydrotherapy?',
            'Paraffin Wax: 4:1 Ratio, Physiological Effects, Advantages/Disadvantages & Dip-and-Wrap Technique.',
            'Different Methods of Tissue Cooling & How to Apply Cold in the Safest Manner.',
        ],
    },
    {
        'name': 'Immersion Physiology + Pain & Spasm + Cold Contraindications',
        'note': 'نمط سهيلة سعيد وأسماء شاهين وأميرة عثمان وأبرار محمد',
        'qs': [
            'Therapeutic & Physiological Effects of Hydrotherapy on Body Systems (CV, Pulmonary, Renal, MSK).',
            'How does Hydrotherapy reduce Muscle Spasm & Pain (+ Advantages & Disadvantages)?',
            'Cryotherapy Local Effects (Van \'t Hoff & CIVD/Hunting) + Contraindications & Precautions.',
        ],
    },
]

SIM_CONFIG = {
    'subtitle': 'سحب ورقة لجنة هيدرو عشوائية (وسيلة عملي / حالة + تمارين مائية / فسيولوجيا / تبريد) مع تايمر 4 دقائق',
    'desc': 'كل ضغطة بتطلعلك ورقة امتحان مصغرة تحاكي لجنة عملي وشفوي الهيدرو بالظبط. جاوب بصوت عالي واشرح الخطوات بالبارامترات قبل ما تكشف الإجابة!',
}
