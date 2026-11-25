# -*- coding: utf-8 -*-
# Electrotherapy Practical & Oral Exam Data Module
# Deduplicated & consolidated from 52 PT11 exam feedback pages + Dr. Mahmoud Ewidea's slides

META = {
    'title': 'Electrotherapy — Practical & Oral Exam Guide',
    'badge': '⚡ Electrotherapy I & II · Practical & Oral Guide',
    'h1': 'Electrotherapy — Practical & Oral Exam',
    'subtitle': 'Pain & Skin · IRR · UVR · Ultrasound & Phonophoresis · Shortwave (SWD) · Shockwave (ESWT) · Magnetic (PEMF) · Biofeedback',
    'q_prefix': 'E',
    'blueprint_title': 'Electrotherapy Practical & Oral Blueprint',
    'raw_mentions': '180+ PT11 Student Reports',
    'midterm_href': 'midterm.html',
    'midterm_label': '📘 Midterm Review',
}

BLUEPRINT_HTML = """
<div class="card"><h4>🎙️ 1. Actual Practical &amp; Oral Committee Format</h4>
<ul>
  <li><b>شكل اللجنة:</b> الطالب بيدخل يمتحن في <b>ورقة / حالة سريرية + تطبيق عملي على الجهاز</b> (مثلاً: تشغل Ultrasound على حالة Wrist sprain أو ترسم MED أو تطبق IRR أو SWD)، والدكتور بيسألك معاها <b>2 إلى 4 أسئلة شفوي سريعة</b> في الآلية أو المقارنة أو الموانع.</li>
  <li><b>ملاحظة ذكية عن الملفات:</b> بعد تحليل الـ 52 صفحة من استطلاع دفعة PT11، استبعدنا أسئلة الـ <b>Muscle Test</b> ودمجنا كل سؤال متكرر في بطاقة واحدة شاملة بإجابات العملي والشفوي والبارامترات الدقيقة عشان تذاكر صح من غير تكرار أو تشتيت.</li>
  <li><b>طريقة الإجابة اللي بتقفل الدرجة:</b> ابدأ دايماً بالتعريف أو القرار المباشر في جملة أولى، وبعدين ادخل في النقط المرقمة (أو خطوات الجهاز بالترتيب: فحص الجلد والإحساس ← التجهيز والوضع ← البارامترات ← التنبيهات).</li>
</ul></div>

<div class="card"><h4>🔥 2. Most Repeated Topics in Electrotherapy Committees</h4>
<table>
  <tr><th>Rank</th><th>Question / Modality</th><th>Frequency</th></tr>
  <tr><td><b>1</b></td><td><b>Ultrasound Contraindications &amp; Epiphyseal Plate Trap (5 / 13 / 30 yrs)</b></td><td>16+ طلاب</td></tr>
  <tr><td><b>2</b></td><td><b>UVR Indications, Contraindications &amp; Erythema Test (MED + E1–E4)</b></td><td>14+ طالب</td></tr>
  <tr><td><b>3</b></td><td><b>Ultrasound Direct vs Indirect (Wrist Sprain / Achilles) &amp; Pain Management</b></td><td>12+ طالب</td></tr>
  <tr><td><b>4</b></td><td><b>Shortwave (SWD) Capacitive vs Inductive (Compare, Electrodes &amp; Applications)</b></td><td>12+ طالب</td></tr>
  <tr><td><b>5</b></td><td><b>Phonophoresis (Definition, Drugs, Indications, Advantages &amp; Limitations)</b></td><td>11+ طالب</td></tr>
  <tr><td><b>6</b></td><td><b>US Non-Thermal Effects, Cavitation (Stable vs Unstable) &amp; Prevention</b></td><td>11+ طالب</td></tr>
  <tr><td><b>7</b></td><td><b>Infra-Red (IRR) Precautions, Indications, CI &amp; Luminous vs Non-Luminous</b></td><td>10+ طلاب</td></tr>
  <tr><td><b>8</b></td><td><b>5 Local Contraindications of Electrotherapy &amp; Heat Precautions</b></td><td>10+ طلاب</td></tr>
  <tr><td><b>9</b></td><td><b>Magnetic Therapy (PEMF) Indications (Knee OA) &amp; Use in Acute Conditions</b></td><td>9+ طلاب</td></tr>
  <tr><td><b>10</b></td><td><b>Shockwave (ESWT: Radial vs Focused, AVN Revascularization &amp; Calcaneal Spur)</b></td><td>9+ طلاب</td></tr>
</table></div>

<div class="card"><h4>📊 3. Golden Parameters &amp; Doses Cheat Sheet</h4>
<table>
  <tr><th>Modality</th><th>Key Oral &amp; Practical Parameters</th></tr>
  <tr><td><b>Infra-Red (IRR)</b></td><td>Wavelength 760–15000 nm | Distance 50–75 cm | Angle 90° (Cosine Law) | Duration 15–20 min | Pre-heat Non-luminous 5–15 min.</td></tr>
  <tr><td><b>Ultraviolet (UVR)</b></td><td>UVA (315–400) | UVB (280–315) | UVC (100–280، تعقيم 254–280 nm) | Alpine distance 24–40 inch | <br>Doses: E1=1.25×MED (+25%)، E2=2.5×MED (+50%)، E3=5×MED (+75%)، E4=10×MED (area &lt;25 cm²).</td></tr>
  <tr><td><b>Ultrasound (US)</b></td><td>1 MHz عميق (3–5 cm) | 3 MHz سطحي (1–2.5 cm) | Pulsed حاد 20% (1:4) | سرعة الرأس 2–4 cm/s | <br>Wounds: 0.8 W/cm² Pulsed 3 MHz | Fractures (LIPUS): 0.03 W/cm²، 1.5 MHz، Pulsed 1:4، 20 min | Safe Cavitation limit &lt; 4 W/cm².</td></tr>
  <tr><td><b>Shortwave (SWD)</b></td><td>Standard Freq 27.12 MHz (Wavelength 11.06 m) | Penetration ≤ 5 cm | Towels/Pads 2 cm | Electrode spacing ≥ electrode diameter | Skin-electrode gap 2–4 cm | Cable spacing 5–10 cm.</td></tr>
  <tr><td><b>Shockwave (ESWT)</b></td><td>Calcaneal spur: 8–15 Hz، 2000–3000 shocks، 1.5–3 bar، 1 session/week (3–5 sessions).</td></tr>
</table></div>

<div class="card"><h4>⚠️ 4. Top 5 Examiner Traps &amp; Clinical Scenarios</h4>
<ul>
  <li><b>Trap 1 — Ultrasound on Proximal Tibia (5 yo vs 13 yo vs 30 yo):</b> الصغيرين عندهم <b>Open Epiphyseal Plate</b> فالسونار الحراري أو العالي ممنوع تماماً (خطر توقف النمو)، إنما الـ 30 سنة عظمه مقفول وآمن مع تحريك الرأس بـ Gel كافي أو Underwater!</li>
  <li><b>Trap 2 — Bell's Palsy + Knee Internal Fixation (Is IRR Safe?):</b> حسب محاضرة د. عويضة، الـ <b>Deep metal implants</b> مش contraindication للـ IRR السطحي على عكس الـ SWD! وعلى الوجه للـ Bell's palsy ينفع بحذر شديد <b>مع تغطية العين بقطنة مبللة / جل</b> لمنع الـ cataract!</li>
  <li><b>Trap 3 — No Shower Immediately After UVR Exposure:</b> لأن <b>Vitamin D3</b> مركب دهني (oil-soluble) بيتكون على سطح الجلد وبيحتاج ساعات عشان يُمتص للدم — الغسيل بالماية الدافية والصابون بيشيله قبل ما يُمتص!</li>
  <li><b>Trap 4 — UVR Eye Protection on Face / Acne:</b> غير النظارة الواقية للمريض والمعالج، بنحط <b>قطنة مبللة أو عليها جل على جفون العين المقفولة</b>!</li>
  <li><b>Trap 5 — Pain During Achilles Tendon / Wrist Ultrasound:</b> سببه <b>Periosteal overheating / Shearing</b> على عظمة الكعب أو الرسغ — تقلل الشدة فوراً، تزود سرعة الحركة، وتحول لـ Pulsed أو Underwater! ولو الدكتور قالك جهاز معاه = <b>Combination Therapy (TENS / IFC)</b>!</li>
</ul></div>
"""

STATIONS = [
    # ------------------------------------------------------------------
    # STATION 1: Basics, Skin, Pain Pathways & Heat Transfer
    # ------------------------------------------------------------------
    (
        'basics',
        'Basics, Skin Histology, Pain Pathways & Heat Safety',
        'Basics & Pain',
        '🧬',
        'Basics, Skin & Pain Lectures (Dr. Mahmoud Ewidea)',
        """
<div class="card"><h4>Quick Summary: Basics, Skin Histology &amp; Pain Pathways</h4>
<ul>
  <li><b>وظائف الجلد (7 وظائف):</b> Protection, Moisture barrier, UV filter (melanin), Sensation, Thermoregulation (sweat/vessels), Immune defense (Langerhans), Vitamin D synthesis. أعلى طبقة مقاومة للكهرباء هي الـ <b>Stratum Corneum</b>.</li>
  <li><b>ألياف الألم:</b> <b>Aδ</b> (thinly myelinated، سريع 5–36 m/s، حاد ومحدد، Glutamate) vs <b>C-fibers</b> (unmyelinated، بطيء 0.2–2 m/s، حارق ومنتشر، Substance P، بتتشابك في Substantia Gelatinosa).</li>
  <li><b>المسارات الصاعدة:</b> <b>Spinothalamic</b> (ألم وحرارة، يتقاطع في Spinal cord) | <b>Dorsal Column</b> (لمس دقيق، اهتزاز، وعي مفصلي، يتقاطع في Medulla ← تلفه يعمل Sensory Ataxia) | <b>Spinocerebellar</b> (اتزان لا واعي للمخيخ، 2 neurons بس ← تلفه يعمل Cerebellar Ataxia).</li>
</ul></div>""",
        [
            {
                'q': 'What are the main Functions of the Skin & which skin layer offers the highest electrical resistance?',
                'ar_hint': 'من أكثر الأسئلة المباشرة في بداية اللجان (اذكر وظائف الجلد وطبقة المقاومة)',
                'kind': 'oral',
                'freq': 8,
                'ans': """<ul>
  <li><b>1. Protection:</b> حاجز واقي ضد الإصابات الميكانيكية والحرارية والكيميائية والميكروبات.</li>
  <li><b>2. Prevents Moisture Loss:</b> يمنع جفاف الجسم وفقدان السوائل (Water barrier بالـ Stratum corneum والـ Sebum).</li>
  <li><b>3. UV Protection:</b> صبغة الـ <b>Melanin</b> (في الـ Stratum basale) تمتص وتشتت أشعة الـ UV الضارة.</li>
  <li><b>4. Sensory Organ:</b> يحتوي على مستقبلات اللمس والضغط والحرارة والألم (Free nerve endings, Meissner, Pacinian, Ruffini).</li>
  <li><b>5. Thermoregulation:</b> تنظيم حرارة الجسم عبر توسع/انقباض الأوعية في الـ Dermis ووظيفة الـ Sweat glands (> 2 مليون غدة).</li>
  <li><b>6. Immune Organ:</b> وجود <b>Langerhans cells</b> (في البشرة، فيها Birbeck granules) لاكتشاف الميكروبات.</li>
  <li><b>7. Vitamin D Synthesis:</b> تحويل 7-dehydrocholesterol تحت UVB إلى كوليكالسيفيرول (فيتامين D3).</li>
</ul>""",
                'trap': 'لو الدكتور سألك: أنهي طبقة بتمثل أعلى مقاومة لمرور التيار الكهربائي؟ قول: <b>Stratum Corneum</b> لأنها خلايا ميتة جافة متقرنة (علشان كده بننضف الجلد أو بنبلله بجل/إسفنجة مبللة قبل الإلكترو!).'
            },
            {
                'q': 'Compare between the Spinothalamic Tract and the Dorsal Column Pathway.',
                'ar_hint': 'مقارنة أساسية في فيسيولوجي الألم والأعصاب (سمر، راندا، فاطمة، بسمة)',
                'kind': 'oral',
                'freq': 4,
                'ans': """<table>
  <tr><th>المقارنة</th><th>Spinothalamic Pathway</th><th>Dorsal Column Pathway</th></tr>
  <tr><td><b>الوظيفة والإحساس</b></td><td><b>Pain, Temperature</b>, Crude touch &amp; pressure</td><td><b>Fine touch, Vibration, Two-point discrimination</b> &amp; Conscious proprioception</td></tr>
  <tr><td><b>نوع الألياف</b></td><td>Small fibers (<b>Aδ &amp; C fibers</b>)</td><td>Large heavily myelinated fibers (<b>Aα &amp; Aβ</b>)</td></tr>
  <tr><td><b>مكان التقاطع (Decussation)</b></td><td><b>2nd order neuron crosses in the Spinal Cord</b> ثم يصعد للـ Thalamus</td><td>1st neuron يصعد لـ Medulla، ثم <b>2nd order crosses in the Medulla</b> (Medial lemniscus)</td></tr>
  <tr><td><b>نتيجة التلف (Lesion)</b></td><td>فقدان الألم والحرارة في الجانب <b>المقابل (Contralateral)</b> للإصابة</td><td>فقدان اللمس الدقيق والاهتزاز + <b>Sensory Ataxia</b> (ترنح يتحسن بالنظر/Visual clues)</td></tr>
</table>""",
                'trap': 'خد بالك من مكان التقاطع: الـ Spinothalamic بيتقاطع جوه الحبل الشوكي عند الدخول، فإصابة الشمال تضيع الألم في الرجل اليمين؛ أما الـ Dorsal Column بيتقاطع فوق في النخاع المستطيل (Medulla).'
            },
            {
                'q': 'Explain the Spinocerebellar Tract: type of sensation, number of neurons, and the resulting palsy/movement disorder upon damage.',
                'ar_hint': 'سؤال مهم (هايدي عاطف): المسار الشوكي المخيخي + اسم المرض (ataxia) والحركة اللي بتحصل',
                'kind': 'oral',
                'freq': 2,
                'ans': """<ul>
  <li><b>الوظيفة (Sensation Carried):</b> ينقل الـ <b>Unconscious Proprioception</b> (الإحساس اللاواعي بوضع العضلات والمفاصل وتوترها) من الـ Muscle spindles و Golgi tendon organs إلى المخيخ (<b>Cerebellum</b>).</li>
  <li><b>عدد الخلايا (Neurons):</b> يتكون من <b>2 neurons فقط</b> (1st يدخل من الـ dorsal root ← 2nd يصعد مباشرة للـ Cerebellum) — <b>لا يوجد 3rd neuron للقشرة المخية</b> ولهذا فهو لا واعي!</li>
  <li><b>نتيجة التلف (Lesion / Palsy Name):</b> يسبب <b>Cerebellar Ataxia</b> (فقدان التناسق العضلي المخيخي).</li>
  <li><b>شكل الحركة الناتجة (Movement Disorder):</b>
    <ul>
      <li>حركات خرقاء غير متناسقة (<b>Clumsy, uncoordinated movements / Dysmetria</b>).</li>
      <li>رعشة قصدية أثناء الحركة (<b>Intention Tremor</b>).</li>
      <li>مشية غير متزنة واسعة القاعدة تشبه السكران (<b>Wide-based, reeling/drunken gait</b>).</li>
    </ul>
  </li>
</ul>""",
                'trap': 'الدكتور بيسأل: إيه الفرق بين Ataxia بتاعة الـ Dorsal Column والـ Spinocerebellar؟ الأولى <b>Sensory ataxia</b> (بتتحسن لما المريض يفتح عينه ويبص على رجله)، والتانية <b>Cerebellar ataxia</b> (مش بتتحسن بالرؤية وفيها Intention tremor).'
            },
            {
                'q': 'Compare between A-delta (Aδ) and C Nerve Fibers (+ which tract carries pain).',
                'ar_hint': 'الفرق بين نوعي ألياف الألم ومسار نقل الألم في الحبل الشوكي',
                'kind': 'oral',
                'freq': 3,
                'ans': """<table>
  <tr><th>الصفة</th><th>A-delta (Aδ) Fibers</th><th>C-Fibers</th></tr>
  <tr><td><b>القطر والميالين</b></td><td>متوسطة (1–6 µm) · <b>Thinly myelinated</b></td><td>رفيعة جداً (0.2–1.5 µm) · <b>Unmyelinated</b></td></tr>
  <tr><td><b>سرعة التوصيل والعتبة</b></td><td>سريعة نسبياً (4–36 m/s) · عتبة متوسطة</td><td>بطيئة جداً (0.2–2 m/s) · عتبة عالية</td></tr>
  <tr><td><b>نوع الألم</b></td><td><b>Fast / First pain:</b> حاد واخز محدد بدقة ومدة قصيرة</td><td><b>Slow / Second pain:</b> حارق ضاغط مزمن منتشر وغير محدد</td></tr>
  <tr><td><b>الناقل العصبي</b></td><td><b>Glutamate</b></td><td><b>Substance P</b> (&amp; CGRP)</td></tr>
  <tr><td><b>التشابك في الحبل الشوكي</b></td><td>Laminae I &amp; V (ثم Lateral Spinothalamic Tract)</td><td>Laminae II &amp; III (<b>Substantia Gelatinosa</b>)</td></tr>
</table>
<p style="margin-top:8px;"><b>المسار الصاعد الناقل للألم (Pain Tract):</b> هو الـ <b>Lateral Spinothalamic Tract</b> (Neospinothalamic للألم السريع / Paleospinothalamic للبطيء).</p>""",
                'trap': ''
            },
            {
                'q': 'Enumerate two Theories of Pain Control and explain Gate Control Theory & the Descending Opioid System.',
                'ar_hint': 'من أشهر أسئلة الشفوي (نظريات التحكم في الألم وخلايا الأفيون الداخلي)',
                'kind': 'oral',
                'freq': 9,
                'ans': """<p><b>1️⃣ بوابة التحكم في الألم (Gate Control Theory — Melzack &amp; Wall, 1965):</b></p>
<ul>
  <li>تقع البوابة في الـ <b>Substantia Gelatinosa (SG — Lamina II)</b> بالقرن الخلفي للحبل الشوكي.</li>
  <li>الألياف الصغيرة المؤلمة (<b>Aδ و C</b>) تثبط خلايا الـ SG ← فتفتح البوابة ← تطلق خلايا النقل (<b>T-cells</b>) إشارات الألم للمخ.</li>
  <li>تحفيز الألياف الكبيرة سريعة التوصيل (<b>Aβ fibers</b> عن طريق اللمس أو التدليك أو التذبذب أو الـ <b>Conventional TENS / US</b>) ينشط خلايا الـ SG المثبطة ← فتفرز GABA/Enkephalin وتعمل <b>Presynaptic inhibition</b> على ألياف الألم ← <b>تقفل البوابة</b>!</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ نظام التثبيط الهابط والخلايا الأفيونية الداخلية (Descending Pain Modulatory / Opioid System):</b></p>
<ul>
  <li>يبدأ من الـ <b>Periaqueductal Gray (PAG)</b> في الدماغ المتوسط ← ينبه <b>Nucleus Raphe Magnus (NRM)</b> في النخاع المستطيل ← ينزل عبر الحبل الشوكي (بسيروتونين ونورأدرينالين).</li>
  <li>ينشط خلايا بينية في الـ SG تفرز <b>Enkephalins</b> ترتبط بمستقبلات الأفيون قبل المشبكية على نهايات الـ C-fibers فتغلق قنوات الكالسيوم وتمنع إفراز <b>Substance P</b>!</li>
  <li>أهم الببتيدات الأفيونية (Endogenous Opioids): <b>β-Endorphin</b> (من الغدة النخامية والهيبوثالاموس)، <b>Enkephalins (Met &amp; Leu)</b>، و <b>Dynorphin</b>.</li>
</ul>""",
                'trap': 'لو سألك: جهاز إيه بيشغل البوابة وإيه بيشغل الأفيون في الـ TENS؟ High-frequency Conventional TENS بينبه Aβ (Gate Control فورياً)، و Low-frequency Acupuncture-like TENS بيحفز إفراز Endorphins (أبطأ بس أطول مفعولاً).'
            },
            {
                'q': 'What are the 5 Modes (Types) of Heat / Energy Transfer in Electrotherapy?',
                'ar_hint': 'طرق انتقال الحرارة والطاقة في العلاج الطبيعي مع مثال لكل طريقة',
                'kind': 'oral',
                'freq': 2,
                'ans': """<ol>
  <li><b>Radiation (الإشعاع):</b> انتقال الطاقة عبر موجات كهرومغناطيسية دون تلامس مباشر (مثل: <b>IRR</b> و <b>UVR</b> و LASER).</li>
  <li><b>Conduction (التوصيل المباشر):</b> انتقال مباشر للطاقة الحرارية بالتلامس بين جسمين مختلفين في الحرارة (مثل: <b>Hydrocollator Hot Packs</b>، شمع البرافين، كمادات التلج).</li>
  <li><b>Convection (الحمل الحراري):</b> انتقال الحرارة عبر حركة وسط سائل أو غازي متحرك (مثل: <b>Whirlpool</b>، <b>Fluidotherapy</b> بفعل الهواء القسري).</li>
  <li><b>Conversion (التحويل):</b> تحويل طاقة غير حرارية (كهربائية/ميكانيكية/كهرومغناطيسية) إلى حرارة داخل الأنسجة العميقة (مثل: <b>Ultrasound</b>، <b>Shortwave Diathermy</b>، Microwave).</li>
  <li><b>Evaporation (التبخير):</b> سحب الحرارة بتبخر سوائل متطايرة من على سطح الجلد (مثل: <b>Vapocoolant sprays</b> كالـ Ethyl chloride والتعرق).</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'Mention 5 Local Contraindications of Electrotherapy & General Precautions of Heat Application.',
                'ar_hint': 'سؤال بيتكرر حرفياً في أغلب اللجان: 5 موانع موضعية للإلكترو + احتياطات التسخين العام',
                'kind': 'oral',
                'freq': 10,
                'ans': """<p><b>🚫 5 Local Contraindications (أشهر الموانع الموضعية للإلكتروثيرابي):</b></p>
<ol>
  <li><b>Impaired skin sensation (فقدان أو ضعف الإحساس الحراري/اللمسي):</b> خطر حرق المريض بدون ما يحس.</li>
  <li><b>Malignant tumors (الأورام الخبيثة):</b> الحرارة والتيارات بتزود انقسام الخلايا والانبثاث (Metastasis).</li>
  <li><b>Active hemorrhage / Bleeding tendency (النزيف النشط أو الهيموفيليا):</b> الحرارة والتمدد الوعائي بيزودوا النزيف.</li>
  <li><b>Deep Vein Thrombosis (DVT) / Severe PVD / Arterial Ischemia:</b> خطر تحريك جلطة للرئة أو حدوث حرق لأن الدم الضعيف مش بيقدر يبرد النسيج (Dissipate heat).</li>
  <li><b>Acute infection or open infected wounds / Metallic implants &amp; Pacemakers (للمجالات العميقة كالـ SWD):</b> خطر انتشار الصديد أو تسخين المعادن وتشويش منظم القلب.</li>
</ol>
<p style="margin-top:8px;"><b>⚠️ General Precautions of Heat Application (احتياطات تطبيق الحرارة):</b></p>
<ul>
  <li>اختبار إحساس السخن والبارد قبل الجلسة وتفقد الجلد باستمرار.</li>
  <li>تجفيف الجلد تماماً من العرق وإزالة أي زيوت/كريمات أو مجوهرات معدنية.</li>
  <li>الحذر الشديد مع كبار السن، الأطفال، مرضى الضغط غير المستقر، والحوامل (منع المنطقة الحوضية/البطن).</li>
  <li>التأكد إن المريض مش واخد مسكنات قوية أو مخدرات قبل الجلسة (عشان ما ترفعش الـ Pain threshold ويحصل حرق).</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Why is it important to record all Treatment Parameters after every session?',
                'ar_hint': 'ليه لازم تسجل كل البارامترات بعد الجلسة؟ (سؤال هديل حامد)',
                'kind': 'oral',
                'freq': 2,
                'ans': """<ol>
  <li><b>Continuity of Care:</b> لو معالج تاني كمل الجلسات بعدك يعرف المسافة، الشدة، التردد، والوقت اللي وصلتله بالظبط (خاصة في تدرج جرعات الـ UV والـ MED).</li>
  <li><b>Monitor Progression &amp; Efficacy:</b> مقارنة استجابة المريض (التحسن أو ظهور التهاب/حساسية) وتعديل الجرعة الجاية بأمان.</li>
  <li><b>Prevent Overdose &amp; Burns:</b> ضمان تكرار الجرعة الآمنة وعدم تخطي الحدود المسموحة (Safety ceiling).</li>
  <li><b>Medico-legal Documentation:</b> توثيق قانوني ومهني يثبت التزام المعالج بالبروتوكول الطبي الآمن.</li>
</ul>""",
                'trap': ''
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 2: Infra-Red Radiation (IRR)
    # ------------------------------------------------------------------
    (
        'ir',
        'Infra-Red Radiation (IRR)',
        'Infra-Red (IRR)',
        '🔴',
        'IRR Lecture (Dr. Mahmoud Ewidea) + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Infra-Red Radiation (IRR)</h4>
<ul>
  <li><b>الطول الموجي:</b> <b>760–15,000 nm</b> (IR-A near 760–1400 | IR-B 1400–3000 | IR-C 3000–15000).</li>
  <li><b>Luminous (سلك تنجستين/كربون):</b> 70% Short IR + 24% Long IR + 5% Visible + 1% UV، بيشتغل فوراً، اختراق 1–3 mm.</li>
  <li><b>Non-luminous (سلك مقاومة على خزف/بورسلين):</b> معظمه Long IR (3000–4000 nm)، بيحتاج تسخين مسبق <b>5–15 دقيقة</b>، امتصاصه سطحي (&lt; 0.5 mm) فبيحسس بحرارة أعلى على الجلد!</li>
  <li><b>القانونان:</b> <b>Cosine Law</b> (اللمبة عمودية 90° على الجلد) + <b>Inverse Square Law</b> (المسافة المعتادة 50–75 cm).</li>
</ul></div>""",
        [
            {
                'q': 'Define Infra-Red Radiation (IRR) and compare between Luminous and Non-Luminous IR Generators.',
                'ar_hint': 'تعريف الـ IRR وأنواع المولدات ومصادرها (تكرر مع ندى وعلي ومينا ومنار)',
                'kind': 'oral',
                'freq': 6,
                'ans': """<p><b>Definition:</b> موجات كهرومغناطيسية غير مرئية تقع بين الميكروويف والضوء المرئي، طولها الموجي <b>760 – 15,000 nm</b> وتنبعث من أي جسم حرارته فوق الصفر المطلق نتيجة اهتزاز الجزيئات.</p>
<table>
  <tr><th>المقارنة</th><th>Luminous Generator (مضيئة)</th><th>Non-Luminous Generator (غير مضيئة)</th></tr>
  <tr><td><b>المصدر (Source)</b></td><td>فتيلة Tungsten أو Carbon جوه لمبة زجاجية مفرغة (أو غاز خامل)</td><td>سلك مقاومة كهربي ملفوف على أسطوانة Fireclay أو Porcelain</td></tr>
  <tr><td><b>الأشعة المنبعثة</b></td><td>70% Short IR + 24% Long IR + 5% Visible + 1% UV</td><td>Long IR بشكل رئيسي (3000–4000 nm) + ~10% Short IR + توهج أحمر بسيط</td></tr>
  <tr><td><b>الاختراق (Penetration)</b></td><td>أعمق قليلاً (<b>1–3 mm</b> يصل للأدمة والشعيرات)</td><td>سطحي جداً (<b>&lt; 0.5–1 mm</b> يمتص كله في البشرة السطحية ← يحسس بسخونة أشد!)</td></tr>
  <tr><td><b>وقت التحضير (Warm-up)</b></td><td><b>فوري (Instant)</b> — لا يحتاج تسخين مسبق</td><td>يحتاج <b>5 إلى 15 دقيقة</b> تسخين مسبق قبل الجلسة</td></tr>
</table>""",
                'trap': 'تريكة الدكتور: ليه الـ Non-luminous بتحسس بسخونة أكتر من الـ Luminous على نفس المسافة والوات؟ لأن الموجات الطويلة بتاعتها بتمتص كلها في الطبقات السطحية للجلد حيث توجد مستقبلات الحرارة!'
            },
            {
                'q': 'Explain the Physiological and Therapeutic Effects of IRR.',
                'ar_hint': 'التأثيرات الفسيولوجية والعلاجية للأشعة تحت الحمراء (تكرر ×8 طلاب)',
                'kind': 'oral',
                'freq': 8,
                'ans': """<p><b>A. Physiological Effects:</b></p>
<ul>
  <li><b>Nerve Stimulation &amp; Vasodilation:</b> تنبيه المستقبلات الحرارية بالجلد وتوسيع الشعيرات السطحية عبر إطلاق <b>Histamine-like substances</b> ومنبهات مركز الحرارة بالـ Medulla.</li>
  <li><b>Mottled Erythema:</b> احمرار جلدي فوري مبرقش/متقطع يزول خلال 30–60 دقيقة.</li>
  <li><b>Reflex Heating:</b> وضع اللمبة على البطن يوسع أوعية الأطراف البعيدة لا إرادياً عبر تنبيه الـ splanchnic vessels.</li>
  <li><b>Sweating &amp; ↓ BP:</b> تعرق مع التسخين الطويل + هبوط مؤقت في ضغط الدم لو اتعملت على مساحة واسعة (زي IR Baker/Tunnel bath).</li>
  <li><b>↑ Metabolism &amp; Phagocytosis:</b> زيادة الأيض (~13%/°C) وسرعة كفاءة انقباض/ارتخاء العضلات.</li>
</ul>
<p style="margin-top:8px;"><b>B. Therapeutic Effects:</b></p>
<ul>
  <li><b>1. Pain Relief:</b> غسيل المواد المسببة للألم + تأثير مهدئ (Sedative/Endorphins) + تأثير مضاد للتهيج (Counterirritant).</li>
  <li><b>2. Muscle Relaxation &amp; ↓ Spasm:</b> قبل التمارين أو المساج.</li>
  <li><b>3. ↑ Soft Tissue Extensibility &amp; Joint ROM:</b> ممتاز قبل الاستطالة مباشرة.</li>
  <li><b>4. Chronic Edema Resolution:</b> مع رفع الطرف (Elevation) لزيادة التبادل السائلي.</li>
  <li><b>5. Accelerates Tissue Healing:</b> يزيد الأكسجين وتفكك الهيموجلوبين في الأنسجة.</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'List the Indications, Contraindications & Safety Precautions of IRR.',
                'ar_hint': 'دواعي وموانع واحتياطات استخدام الـ IRR (تكرر ×9 طلاب)',
                'kind': 'oral',
                'freq': 9,
                'ans': """<p><b>✅ Indications:</b></p>
<ul>
  <li>آلام العضلات والمفاصل تحت الحادة والمزمنة (Chronic LBP, Neck pain, Knee OA, Cervicalgia).</li>
  <li>التقلصات العضلية (Muscle spasm) والتيبس المفصلي قبل تمارين الاستطالة والحركة.</li>
  <li>شلل العصب السابع (<b>Bell's Palsy</b> — لتدفئة الوجه قبل التنبيه الكهربائي، مع تغطية العين!).</li>
  <li>الأورام الرخوة المزمنة باليد والقدم (مع Elevation) وتنشيط التئام الجروح المزمنة نظيفة الحواف.</li>
</ul>
<p style="margin-top:8px;"><b>🚫 Contraindications &amp; Precautions:</b></p>
<ul>
  <li><b>Impaired skin sensation</b> (أهم مانع — خطر الحرق المباشر) أو الندبات الكبيرة عديمة الإحساس.</li>
  <li><b>Acute inflammation / Acute hemorrhage / Acute infection / Hemophilia.</b></li>
  <li><b>Impaired arterial circulation / DVT / Atherosclerosis / Buerger's disease.</b></li>
  <li><b>Eyes</b> (يسبب <b>Cataracts &amp; Iritis</b> لو اتعرضت له لفترة طويلة ← نغطيها بقطنة مبللة!).</li>
  <li><b>Superficial Metal</b> أو دهانات وكريمات/زيوت موضعية (تعمل حساسية وحرق ← نمسحها الأول).</li>
  <li>الأورام الخبيثة، الخصيتين (تقلل الحيوانات المنوية مؤقتاً)، المسكنات القوية، والعلاج بالإشعاع العميق X-ray خلال آخر <b>3 شهور</b>.</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Compare between Infra-Red Erythema and Ultraviolet Erythema.',
                'ar_hint': 'مقارنة كلاسيكية: احمرار الـ IR vs احمرار الـ UV (أماني علاء، الشيماء جمال، فاطمة)',
                'kind': 'oral',
                'freq': 3,
                'ans': """<table>
  <tr><th>المعيار</th><th>Infra-Red Erythema</th><th>Ultraviolet Erythema</th></tr>
  <tr><td><b>وقت الظهور (Onset)</b></td><td><b>فوري (Immediate)</b> أثناء الجلسة</td><td><b>متأخر (Delayed)</b> بعد فترة كمون <b>6–8 ساعات</b></td></tr>
  <tr><td><b>الشكل (Appearance)</b></td><td>مبرقش/متقطع وغير منتظم (<b>Mottled &amp; patchy</b>)</td><td>متجانس وموحد الحواف وواضح التحديد (<b>Uniform &amp; sharp border</b>)</td></tr>
  <tr><td><b>المدة (Duration)</b></td><td>يختفي سريعاً خلال <b>30–60 دقيقة</b></td><td>يدوم من <b>24 ساعة إلى عدة أيام/أسبوع</b></td></tr>
  <tr><td><b>الآلية (Mechanism)</b></td><td>توسع وعائي حراري (Axon reflex + حرارة)</td><td>تفاعل كيميائي ضوئي يفرز <b>Nitric Oxide &amp; Prostaglandins</b> تدريجياً</td></tr>
  <tr><td><b>التسمير والتقشير</b></td><td>لا يسبب (إلا مع التعرض المزمن بيعمل <i>Erythema ab igne</i>)</td><td>يسبب تسمير (Tanning) وتقشير (Desquamation)</td></tr>
</table>""",
                'trap': ''
            },
            {
                'q': 'Practical Setup & Case: How do you apply IRR on a patient with Knee Osteoarthritis (and is it safe in Osteoporosis)?',
                'ar_hint': 'خطوات تطبيق الـ IR عملياً على مريض خشونة ركبة أو هشاشة عظام (سارة، ياسمين، علاء حسني، أحمد الديب)',
                'kind': 'prac',
                'freq': 4,
                'ans': """<p>نعم، الـ <b>IRR</b> ممتاز وآمن جداً لمرضى <b>خشونة الركبة المزمنة (Knee OA)</b> وكذلك في حالات <b>هشاشة العظام (Osteoporosis)</b> لتسكين الألم المزمن وإرخاء العضلات وتسهيل التمارين (بشرط سلامة الإحساس والدورة الدموية وعدم وجود معدن سطحي).</p>""",
                'steps': """<ol>
  <li><b>Check &amp; Prepare Patient:</b> كشف الركبة في وضع مريح (Supine مع مخدة صغيرة تحت الركبة لو في قليل من الألم)، فحص الجلد، <b>اختبار الإحساس الحراري (Hot vs Cold)</b>، ومسح أي زيوت/كريمات وإزالة أي معادن سطحية.</li>
  <li><b>Warm-up Lamp:</b> تسخين اللمبة لو كانت Non-luminous لمدة 5–10 دقائق قبل توجيهها للمريض (وتجربة الحرارة على ظهر إيد المعالج).</li>
  <li><b>Positioning Laws:</b> ضبط اللمبة على مسافة <b>50–75 cm (20–30 inches)</b> حسب قانون التربيع العكسي (Inverse Square)، وتوجيهها <b>عمودية بزاوية 90°</b> حسب قانون جيب التمام (Cosine Law).</li>
  <li><b>Dosage &amp; Duration:</b> المدة <b>15–20 دقيقة</b>، والشعور المطلوب هو <b>دفء مريح لطيف (Mild comfortable warmth)</b>.</li>
  <li><b>Safety Monitoring:</b> نسأل المريض كل كام دقيقة عن إحساس الحرارة — لو حاسس بسخونة زيادة نبعد اللمبة فوراً. وفي الـ Osteoporosis نتجنب أي ضغط وزن ثقيل ونكتفي بحرارة لطيفة قبل تمارين التقوية الآمنة.</li>
</ol>""",
                'trap': ''
            },
            {
                'q': "Clinical Trap Case: A patient has Bell's Palsy (CN VII) AND a Knee Internal Fixation — Can you apply IR on his Face/Head? Can you apply IR on his Knee?",
                'ar_hint': 'سؤال أماني خليل الخطير: عنده عصب سابع + شرايح ومسامير في الركبة؛ ينفع IR على الدماغ/الوجه؟ وينفع على الركبة؟',
                'kind': 'case',
                'freq': 2,
                'ans': """<ul>
  <li><b>1️⃣ على الركبة (مع Internal Fixation):</b>
    <ul>
      <li><b>ينفع بحذر!</b> طبقاً لمحاضرة د. عويضة (<i>"Deep metal implants are not a contraindication"</i>): الأشعة تحت الحمراء (IRR) اختراقها سطحي جداً (أقل من <b>1–3 mm</b> في الجلد والأدمة)، وبالتالي مش بتوصل لعمق العضم عشان تسخن الشرائح والمسامير الداخلية (عكس الـ <b>Shortwave</b> اللي ممنوعة تماماً مع المعادن الداخلية!).</li>
      <li><i>الشروط:</i> نتأكد إن الإحساس سليم حوالين جرح العملية وإن مفيش <b>معدن سطحي مكشوف أو خارجي (External Fixation)</b> لأن المعدن السطحي بيمتص الحرارة ويعمل حرق!</li>
    </ul>
  </li>
  <li><b>2️⃣ على الوجه / الدماغ (حالة Bell's Palsy):</b>
    <ul>
      <li><b>على الدماغ مباشرة لأ</b> (تسخين المخ أو العين خطر)، لكن <b>على جانب الوجه المصاب وأمام الأذن (Stylomastoid area) ينفع جداً</b> لتقليل التشنج وزيادة الدورة الدموية للعصب السابع وتدفئة عضلات الوجه قبل المساج والتنبيه الكهربائي!</li>
      <li><i>الشرط الإلزامي للسلامة:</i> تغطية كلتا العينين جيداً بـ <b>قطنة مبللة بالماء (Moistened cotton pads)</b> لمنع الأشعة من اختراق العين وإحداث <b>Cataracts أو Iritis</b>، والحفاظ على مسافة آمنة (~60 cm) دون تسخين مباشر للعين أو الرأس كلها!</li>
    </ul>
  </li>
</ul>""",
                'trap': 'الدكتور بيلخبطك بين الـ IR السطحي والـ SWD العميق! افتكر القاعدة: Internal fixation ممنوع قطعياً في SWD، لكنه مش مانع مطلق في IRR السطحي (بس امنع المعدن السطحي وتغطي جروح العملية لو الإحساس ضايع).'
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 3: Ultraviolet Radiation (UVR)
    # ------------------------------------------------------------------
    (
        'uv',
        'Ultraviolet Radiation (UVR)',
        'Ultraviolet (UVR)',
        '🟣',
        'UV 2025 Lecture (Dr. Mahmoud Ewidea) + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: UVR Parameters &amp; Erythema Doses</h4>
<ul>
  <li><b>النطاقات:</b> <b>UV-A</b> (315–400 nm) · <b>UV-B</b> (280–315 nm، فيتامين D والصدفية والحروق) · <b>UV-C</b> (100–280 nm، قاتل للبكتيريا عند 254–280 nm).</li>
  <li><b>الأجهزة:</b> <b>Alpine Sunlamp</b> (تبريد هوائي، مسافة 24–40 inch) vs <b>Kromayer Lamp</b> (تبريد مائي، تلامس مباشر للقرح والجيوب والفم).</li>
  <li><b>الوقاية:</b> نظارات حامية للمريض والمعالج لمنع الـ <b>Photokeratitis</b> (يظهر بعد 6–24 ساعة)، وعلى الوجه نحط <b>قطنة مبللة أو عليها جل على العين</b>!</li>
  <li><b>قاعدة الدرجات:</b> E1 = 1.25×MED (+25%) | E2 = 2.5×MED (+50%) | E3 = 5×MED (+75%) | E4 = 10×MED (صغيرة &lt; 25 cm²).</li>
</ul></div>""",
        [
            {
                'q': 'What are the Benefits, Clinical Indications, and Contraindications of Ultraviolet (UV) Therapy?',
                'ar_hint': 'أشهر سؤال في الـ UV (المنافع والاستخدامات والموانع — تكرر مع أكتر من 13 طالب)',
                'kind': 'oral',
                'freq': 13,
                'ans': """<p><b>✅ Benefits &amp; Clinical Indications:</b></p>
<ul>
  <li><b>Vitamin D Production:</b> علاج الكساح (Rickets) ولين العظام (Osteomalacia) واضطرابات الكالسيوم والفوسفور.</li>
  <li><b>Psoriasis (الصدفية):</b> تثبيط خلايا Langerhans وتقليل التكاثر السريع لخلايا البشرة.</li>
  <li><b>Acne Vulgaris (حب الشباب):</b> إحداث تقشير لطيف وتأثير قاتل لبكتيريا الجلد.</li>
  <li><b>Septic &amp; Aseptic Open Wounds / Pressure Sores:</b> التعقيم بـ UV-C (254–280 nm) وتحفيز بناء الأنسجة.</li>
  <li><b>Other uses:</b> تحسين سريان الدم واللمف، إخراج الفضلات، التسمير (Tanning)، تشخيص الأمراض الفطرية (Wood's lamp)، وتعقيم الأدوات.</li>
</ul>
<p style="margin-top:8px;"><b>🚫 Contraindications:</b></p>
<ul>
  <li><b>Acute psoriasis</b> (الصدفية الحادة المنتشرة) &amp; <b>Acute eczema / Generalized dermatitis</b>.</li>
  <li><b>Herpes simplex</b> &amp; <b>Systemic Lupus Erythematosus (SLE)</b>.</li>
  <li><b>Active &amp; progressive pulmonary tuberculosis (TB)</b>.</li>
  <li><b>Photosensitizing medications</b> (مثل Tetracyclines، Sulfonamides، Psoralens دون بروتوكول PUVA).</li>
  <li><b>Severe Diabetes, Hyperthyroidism, Renal/Hepatic insufficiency, Advanced arteriosclerosis, &amp; Skin cancer.</b></li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Define the Erythema Test (MED), describe its practical procedure, and explain the Erythema Progression (E1, E2, E3, E4).',
                'ar_hint': 'اختبار الـ MED بيتعمل إزاي خطوة بخطوة؟ وتدرج الـ E1–E4 (تكرر ×12 طالب)',
                'kind': 'prac',
                'freq': 12,
                'ans': """<p><b>Definition of MED:</b> هي أقل مدة تعرض للـ UV تنتج احمراراً خفيفاً بالكاد يُرى بعد <b>6–8 ساعات</b> ويختفي خلال <b>24 ساعة</b> بدون أي تقشير (No peeling).</p>
<table>
  <tr><th>الدرجة</th><th>المضاعف</th><th>التأثير والشكل</th><th>تدرج الجلسة (Progression)</th></tr>
  <tr><td><b>E1</b></td><td>1.25 × MED</td><td>احمرار وردي خفيف يختفي خلال 24–48 ساعة بلا ألم/تقشير</td><td>تزيد الجرعة <b>+25%</b> كل جلسة</td></tr>
  <tr><td><b>E2</b></td><td>2.5 × MED</td><td>احمرار واضح كحرق شمس خفيف، ألم بسيط وتقشير دقيق (Powdery)، يدوم 2–3 أيام</td><td>تزيد الجرعة <b>+50%</b> كل جلسة</td></tr>
  <tr><td><b>E3</b></td><td>5 × MED</td><td>احمرار ناري غامق + تورم + حرقان، يدوم 3–5 أيام وتقشير على شكل صفائح رقيقة</td><td>تزيد الجرعة <b>+75%</b></td></tr>
  <tr><td><b>E4</b></td><td>10 × MED</td><td>التهاب مدمر وفقاعات (Blisters)، للأسطح الصغيرة جداً فقط (<b>&lt; 25 cm²</b>)</td><td>لا يُكرر إلا بعد زوال التقشير أو على مساحات صغيرة</td></tr>
</table>""",
                'steps': """<ol>
  <li>تغطية المريض بالكامل ما عدا منطقة الاختبار (أمام الذراع Volar forearm أو البطن — منطقة فاتحة غير متعرضة للشمس عادة).</li>
  <li>وضع شريط اختبار جلدي به <b>5–6 فتحات مربعة</b> قابلة للغطاء والتعرية.</li>
  <li>ارتداء <b>نظارات الحماية</b> للمعالج والمريض، ووضع اللمبة (Alpine) عمودية على مسافة ثابتة (<b>24–40 inches</b>، مثلاً 30 inch).</li>
  <li>كشف الفتحات واحدة تلو الأخرى بفاصل زمني ثابت (مثلاً كل <b>15 أو 30 ثانية</b>: آخر فتحة بتاخد أقل وقت وأول فتحة بتاخد أطول وقت).</li>
  <li>تقييم المنطقة بعد <b>24 ساعة</b> لتحديد المربع اللي طلع فيه أول احمرار خفيف متلاشي خلال 24h ← ده هو الـ <b>MED</b>!</li>
</ol>""",
                'trap': 'ليه بنزود مدة التعرض 25%–50% في الجلسات الجاية؟ لأن الجلد بيتكيف بزيادة سمك الـ <b>Stratum Corneum (Hyperplasia)</b> وزيادة صبغة الـ <b>Melanin</b> كفلتر حيوي!'
            },
            {
                'q': 'Discuss the Mechanism of Vitamin D3 Formation by UV — AND why shouldn’t the patient take a shower right after exposure?',
                'ar_hint': 'سؤال سارة عماد وألشيماء وأمجد وخلود: تكوين فيتامين D + ليه المريض ممنوع ياخد Shower بعد الـ UV؟',
                'kind': 'oral',
                'freq': 5,
                'ans': """<p><b>1️⃣ آلية تكوين فيتامين D3:</b></p>
<ul>
  <li>عند تعرض الجلد لأشعة <b>UV-B (280–315 nm)</b>، تقوم بتحويل مادة دهنية (Sterol) موجودة طبيعياً في زيوت سطح الجلد تُسمى <b>7-Dehydrocholesterol</b> إلى <b>Cholecalciferol (Vitamin D3)</b>.</li>
  <li>بعدها يمتص الدم هذا الفيتامين ويتجه إلى الكبد ثم الكليتين لتنشيطه (Calcitriol) مما يسهل امتصاص <b>الكالسيوم والفوسفور</b> من الأمعاء لبناء العظام.</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ ليه المريض ممنوع ياخد Shower (بالماية السخنة والصابون) فوراً بعد جلسة الـ UV؟</b></p>
<ul>
  <li>لأن <b>Vitamin D3 مركب دهني (Oil-soluble steroid hormone)</b> يتكون في الزيوت الموجودة على <b>السطح الخارجي للبشرة</b>، ولا يدخل الدورة الدموية لحظياً — بل يحتاج <b>عدة ساعات</b> ليمتص تدريجياً عبر الجلد إلى الدم!</li>
  <li>الاستحمام فوراً بالصابون والماء الدافئ يغسل ويزيل طبقة دهون الجلد المحتوية على فيتامين D3 حديث التكوين قبل امتصاصه، فتفقد الجلسة فائدتها!</li>
</ul>""",
                'trap': 'مهم كمان لو الدكتور قالك: وليه مينفعش صابون قبل الجلسة أحياناً؟ الدهون السطحية بتحتوي الـ precursor 7-dehydrocholesterol، وكمان بعض الصابونات والعطور بتعمل Photosensitization!'
            },
            {
                'q': 'What is the Setup & Eye Precaution when applying UV on the Face (e.g., for Acne)?',
                'ar_hint': 'سؤال زينب الجمل وندى ناصر: تحضير لمبة الـ UV واحتياط العين لما اشتغل على الوجه',
                'kind': 'prac',
                'freq': 3,
                'ans': """<p>الهدف الأساسي هو حماية قرنية وملتحمة العين للمريض والمعالج تماماً لمنع حدوث <b>Photokeratitis (التهاب القرنية الضوئي)</b> الذي يظهر بألم شديد وتدميع وحساسية للضوء بعد <b>6 إلى 24 ساعة</b>، ومنع الـ Cataracts مستقبلاً.</p>""",
                'steps': """<ol>
  <li><b>المعالج والمريض:</b> المعالج يلبس <b>Opaque UV protective goggles</b> طول الجلسة.</li>
  <li><b>حماية عين المريض في جلسة الوجه:</b> يغمض المريض عينيه ونضع فوق كل جفن <b>قطنة مبللة بالماء أو مدهونة بجل (Wet cotton / Gel-soaked cotton pads)</b> بحيث تقفل العين كلياً وتمنع تسرب أي شعاع UV للقرنية (لأن النظارة بتغطي نص الوجه وبتحجب المنطقة اللي بنعالجها حول الخدود والأنف في الـ Acne!).</li>
  <li>تغطية باقي الجسم والشفايف والأجزاء غير المطلوب علاجها بمناشف سميكة معتمة أو شاش.</li>
  <li>وضع اللمبة على مسافة ثابتة (<b>24–40 inch</b>، بزاوية 90° حسب Cosine Law)، وتسخين لمبة الزئبق مسبقاً حوالي 5 دقائق قبل فتح الغطاء (Shutter) وحساب الزمن بالساعة.</li>
</ol>""",
                'trap': 'تريكة زينب الجمل في اللجنة بالنص: الدكتور سألها لو هتطبقي UV على الوش، حماية العين هتكون إزاي؟ الإجابة المطلوبة: <b>قطنة عليها جل (أو مبللة بالماء) تغطي العين المغلقة</b> لأن النظارة العادية هتمنع الأشعة عن الجلد المحيط في الـ Acne!'
            },
            {
                'q': 'How do you apply UV in a Non-Infected Open Wound — and why do doses progress at the outer edges?',
                'ar_hint': 'سؤال عبدالله وشرف ومحمد وندى ومحمود الجنجيهي: استخدام الـ UV في الجروح غير المصابة + ليه التدرج عند الحواف؟',
                'kind': 'prac',
                'freq': 8,
                'ans': """<p>في <b>Non-infected (Aseptic) Open Wound</b>، الهدف هو <b>تحفيز التئام الجرح (Tissue granulation &amp; Epithelialization)</b> وليس التدمير البكتيري.</p>""",
                'steps': """<ol>
  <li><b>Clean &amp; Shield:</b> تنظيف الجرح من أي إفرازات بمحلول ملحي، وتغطية حواف الجلد السليم المحيط بـ <b>مرهم أكسيد الزنك (Zinc oxide paste)</b> أو شاش معتم لحماية الجلد الطبيعي من الحرق.</li>
  <li><b>Generator &amp; Spectrum:</b> استخدام <b>Kromayer Lamp</b> (أو لمبة موضعية UV-B / قريب المدى) عمودياً على قاع الجرح.</li>
  <li><b>Dosage:</b> تطبيق جرعة خفيفة منبهة للخلايا (<b>Suberythemal / E1 = 1.25× MED، أو E2 خفيفة</b>) — لزيادة التروية الدموية (Vasodilation)، وتنشيط الفاجوسيتوزس، وتحفيز نمو الأوعية والـ Fibroblasts.</li>
  <li><b>Progression:</b> مع تحسن التئام الجلد وتضاعف الخلايا السطحية على الحواف (Epidermal thickening / adaptation)، ندرج الجرعة تدريجياً (<b>+25% للـ E1</b>) على الحواف المتكيفة، بينما لو ظهر نسيج حبيبي وردي رقيق في المركز نحميه بـ E1 لطيفة أو نغطي الجزء الملتئم!</li>
</ol>""",
                'trap': 'لاحظ الفرق مع الدكتور: لو الجرح <b>نظيف (Non-infected)</b> ندي <b>E1 / E2 خفيفة</b> للتنشيط؛ أما لو الجرح <b>ملوث بصديد (Infected)</b> ندي <b>UV-C / E3–E4</b> للتعقيم وقتل البكتيريا!'
            },
            {
                'q': 'How do you treat an Infected Open Wound using UV, and what Erythema Dose is used?',
                'ar_hint': 'سؤال محمد رأفت وعلياء عبدالصمد: جرعة الإريثيما وطريقة استخدام الـ UV في الجرح المتقيح (Infected)',
                'kind': 'prac',
                'freq': 4,
                'ans': """<p>في <b>Infected / Septic Open Wound</b>، الهدف الأساسي هو <b>قتل البكتيريا (Bactericidal effect)</b> وإزالة الأنسجة الميتة والصديد (Slough) عبر موجات <b>UV-C (254–280 nm)</b> التي تكسر الـ DNA البكتيري (Thymine dimers).</p>""",
                'steps': """<ol>
  <li><b>Preparation &amp; Shielding:</b> إزالة الغيار وتنظيف الصديد السطحي، ثم <b>عزل الجلد السليم المحيط بدقة بالغة بـ Zinc Oxide + فوط معتمة</b> لأن الجرعة هنا عالية ومدمرة لو لمست جلد سليم!</li>
  <li><b>Lamp:</b> نستخدم غالباً <b>Kromayer Lamp</b> (تبريد مائي، يوصل قريب جداً أو مباشر بغطاء Quartz معقم).</li>
  <li><b>Erythema Dose:</b> نستخدم <b>High Bactericidal Dose = E3 (5×MED) أو E4 (10×MED)</b> مباشرة على أرضية الجرح الملوث!</li>
  <li><b>Step-down Rule:</b> بمجرد اختفاء العدوى والصديد وبداية ظهور Granulation tissue نظيف، ننزل بالجرعة فوراً إلى <b>E1</b> فقط لتشجيع الالتئام!</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'Clinical Protocol: Describe the UV Dosage & Application in Psoriasis.',
                'ar_hint': 'سؤال أميرة ومنار ومني عز: جرعة الـ UV وتطبيقه لمرض الصدفية (Psoriasis)',
                'kind': 'prac',
                'freq': 6,
                'ans': """<ul>
  <li><b>الآلية في الصدفية:</b> الـ <b>UV-B (أو Narrowband 311 nm)</b> والـ PUVA بتدمر خلايا <b>Langerhans</b> في البشرة وتحفز خلايا Suppressor T-cells، وبتقلل الانقسام الخلوي المتسارع جداً للـ Keratinocytes (توقف تكوين القشور السميكة).</li>
  <li><b>الجرعة والتدرج (Dose):</b>
    <ul>
      <li>عمل اختبار MED أولاً، ثم نبدأ بجرعة <b>Sub-erythemal إلى E1 (1.25 × MED)</b> كـ Mild therapeutic dose.</li>
      <li>نكرر الجلسة <b>3 مرات أسبوعياً</b>، ونزود الزمن في كل جلسة بنسبة <b>+25%</b> للتغلب على تكيف الجلد.</li>
    </ul>
  </li>
  <li><b>البروتوكولات الشهيرة:</b>
    <ul>
      <li><b>Goeckerman Regimen:</b> دهان Coal Tar (قطران الفحم كمزود للحساسية الضوئية ومقشر) ثم التعرض لـ UVB.</li>
      <li><b>PUVA Therapy:</b> تناول أو دهان عقار <b>Psoralen</b> ثم التعرض لأشعة <b>UV-A</b> بعد ساعتين.</li>
    </ul>
  </li>
</ul>""",
                'trap': 'تحذير مهم: الـ <b>Acute eruptive psoriasis</b> (الصدفية الحادة النشطة الملتهبة) تُعد <b>Contraindication</b> لـ UV لأنه هيهيج الجلد ويزود الانتشار (Koebner phenomenon) — نعالج فقط الـ Chronic plaque psoriasis!'
            },
            {
                'q': 'Clinical Protocol: Explain the UV Dose & Technique in Acne Vulgaris.',
                'ar_hint': 'سؤال آلاء هشام وعبدالرحمن خليل: جرعة وتكنيك الـ UV لحب الشباب (Acne)',
                'kind': 'prac',
                'freq': 3,
                'ans': """<ul>
  <li><b>الجرعة المعتمدة (Dose):</b> <b>E2 (Second-degree Erythema = 2.5 × MED)</b> وتُدرّج بزيادة <b>50%</b> عند زوال التقشير أو تكيف الجلد (جلسة كل 2–3 أيام بعد هدوء الاحمرار).</li>
  <li><b>الفائدة العلاجية لـ E2:</b>
    <ol>
      <li>تحدث <b>Powdery Desquamation (تقشير سطحي ناعم)</b> يفتح المسام الدهنية المسدودة والرؤوس السوداء.</li>
      <li>تأثير <b>Bactericidal &amp; Anti-inflammatory</b> يقضي على بكتيريا حب الشباب ويجفف البثور.</li>
    </ol>
  </li>
  <li><b>خطوات التطبيق على الوجه/الظهر:</b> إزالة أي كريمات أو مكياج، تغطية العين المقفولة بـ <b>قطنة مبللة بالماء/الجل</b>، تدرع الملابس، ضبط Alpine Lamp عمودية على مسافة <b>24–30 inch</b>، وزمن الـ E2 المحسوب بعد تقييم الـ MED!</li>
</ul>""",
                'trap': ''
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 4: Ultrasound (US) & Phonophoresis
    # ------------------------------------------------------------------
    (
        'us',
        'Therapeutic Ultrasound & Phonophoresis',
        'Ultrasound & Phonophoresis',
        '🔊',
        'Ultrasound 2025 Lecture (Dr. Mahmoud Ewidea) + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Ultrasound &amp; Phonophoresis Parameters</h4>
<ul>
  <li><b>فكرة العمل:</b> <b>Reverse Piezoelectric Effect</b> على كريستال <b>PZT (Lead Zirconate Titanate)</b>.</li>
  <li><b>التردد والعمق:</b> <b>1 MHz</b> عميق (3–5 cm) للورك والفخذ والظهر | <b>3 MHz</b> سطحي (1–2.5 cm) للوتر/الرسغ/الكوع والندبات (يمتص أسرع 3 مرات!).</li>
  <li><b>النمط:</b> <b>Continuous (100%)</b> حراري للمزمن | <b>Pulsed 20% (1:4)</b> غير حراري للحاد والالتئام.</li>
  <li><b>حساب المدة والمساحة:</b> المساحة المعالجة ≤ <b>2–3 × ERA</b>، وسرعة التحريك <b>2–4 cm/sec</b> بلا توقف لمنع Standing waves.</li>
  <li><b>بارامترات خاصة:</b> الجروح (<b>0.8 W/cm² Pulsed 3 MHz</b>) | التئام الكسور LIPUS (<b>0.03 W/cm²، 1.5 MHz، Pulsed 1:4، 20 min</b>).</li>
</ul></div>""",
        [
            {
                'q': 'Explain the Components of an Ultrasound Device / Transducer and the Reverse Piezoelectric Effect.',
                'ar_hint': 'سؤال علياء: تركيب جهاز الالتراساوند وشرح ظاهرة الـ Piezoelectricity',
                'kind': 'oral',
                'freq': 3,
                'ans': """<p><b>1️⃣ تركيب الجهاز والـ Transducer (Soundhead):</b></p>
<ol>
  <li><b>Generator:</b> ينتج تياراً كهربائياً متردداً عالي التردد (<b>H.F.A.C.</b> — 1 أو 3 MHz).</li>
  <li><b>Coaxial Cable:</b> ينقل التيار إلى داخل رأس السونار (Transducer head).</li>
  <li><b>Link Electrode + Piezoelectric Crystal:</b> يمر التيار عبر قطب متصل ببلورة من <b>Synthetic PZT (Lead Zirconate Titanate)</b> أو Natural Quartz مثبّتة على <b>Metal Front Plate</b>.</li>
</ol>
<p style="margin-top:8px;"><b>2️⃣ Reverse (Converse) Piezoelectric Effect:</b></p>
<ul>
  <li>عند تعرض البلورة للتيار المتردد عالي التردد، تتمدد وتنكمش ميكانيكياً بسرعة هائلة (Deformation)، فتهتز اللوحة المعدنية الأمامية مولدة <b>موجات صوتية طولية (Longitudinal compression-rarefaction waves)</b> بنفس التردد تدخل الأنسجة!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'What are the Acoustic Coupling Media used in Ultrasound, their ideal properties, and why are they mandatory?',
                'ar_hint': 'ليه بنستخدم الجل أو الماية وإيه شروط الـ Coupling media المثالية؟ (علياء وأساسي)',
                'kind': 'oral',
                'freq': 3,
                'ans': """<ul>
  <li><b>لماذا هو إجباري؟</b> لأن وجود أي فجوة هواء دقيقة بين رأس السونار المعدني والجلد يسبب انعكاس <b>99.9%</b> من طاقة الموجات بسبب اختلاف المعاوقة الصوتية (Acoustic Impedance Mismatch: الهواء 213 مقابل الجلد 1.5×10⁶)!</li>
  <li><b>الأنواع الشائعة:</b> <b>Aqueous Gel</b> (الأفضل)، <b>Degassed Water</b> (للتطبيق غير المباشر Underwater)، وبعض الزيوت/الكريمات الطبية (في الفونوفوريسيس).</li>
  <li><b>الشروط الأربعة للميديا المثالية (Ideal Properties):</b>
    <ol>
      <li>سائلة بدرجة تملأ كل المسام (Fluid to fill air gaps).</li>
      <li>لزجة نسبياً عشان تثبت وما تسيلش بعيد عن المنطقة (Relatively viscous).</li>
      <li>معاوقتها الصوتية مناسبة للجلد والرأس وخالية من فقاعات الهواء.</li>
      <li>لا تمتص ولا تشتت موجات الـ US ولا تسبب تهيج الجلد.</li>
    </ol>
  </li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Compare 1 MHz vs 3 MHz Ultrasound Frequencies.',
                'ar_hint': 'سؤال أميرة: متى نختار 1 MHz ومتى نختار 3 MHz؟',
                'kind': 'oral',
                'freq': 3,
                'ans': """<table>
  <tr><th>المعيار</th><th>1 MHz Ultrasound</th><th>3 MHz Ultrasound</th></tr>
  <tr><td><b>عمق الاختراق</b></td><td><b>عميق (3 إلى 5 cm)</b></td><td><b>سطحي (1 إلى 2.5 cm)</b></td></tr>
  <tr><td><b>معدل الامتصاص السطحي</b></td><td>أقل (بينفذ أعمق حسب Grotthus-Draper Law)</td><td>يمتص <b>أسرع بـ 3 مرات</b> في الأنسجة السطحية</td></tr>
  <tr><td><b>الحالات المناسبة</b></td><td>مفصل الفخذ (Hip)، عضلة Quadriceps، Piriformis، أسفل الظهر والعمود الفقري</td><td>أربطة الرسغ (Wrist sprain)، أوتار السطحية (Achilles, Patellar tendon)، كوع التنس والغولف (Epicondylitis)، الندبات السطحية</td></tr>
</table>""",
                'trap': ''
            },
            {
                'q': 'Compare between Continuous Ultrasound and Pulsed Ultrasound (Mechanism, Effects & Clinical Stage).',
                'ar_hint': 'من أهم أسئلة المقارنة (تكرر ×10 طلاب — أيهما للحاد وأيهما للمزمن؟)',
                'kind': 'oral',
                'freq': 10,
                'ans': """<table>
  <tr><th>المعيار</th><th>Continuous Ultrasound</th><th>Pulsed Ultrasound</th></tr>
  <tr><td><b>نسبة التشغيل (Duty Cycle)</b></td><td><b>100%</b> (خروج مستمر للموجات بلا انقطاع)</td><td><b>20% عادة (1:4)</b> (أو 50% — يتخلله فترات OFF)</td></tr>
  <tr><td><b>التأثير الغالب</b></td><td><b>Thermal Effect</b> (تسخين عميق بالأنسجة غنية الكولاجين)</td><td><b>Non-Thermal / Mechanical</b> (الحرارة تتشتت في الـ OFF time)</td></tr>
  <tr><td><b>المرحلة السريرية</b></td><td><b>Chronic lesions (الحالات المزمنة):</b> تيبس المفاصل، الندبات، الالتصاقات، التشنج العضلي المزمن</td><td><b>Acute &amp; Subacute lesions (الحالات الحادة):</b> التهابات الأوتار الحادة، التورم، التئام الجروح والكسور</td></tr>
  <tr><td><b>شدة الجرعة</b></td><td>عادة <span dir="ltr">0.8 – 2.0 W/cm²</span></td><td>عادة <span dir="ltr">0.5 – 0.8 W/cm²</span> (أو 0.03 للكسور)</td></tr>
</table>""",
                'trap': 'سؤال منة حتحوت: الـ Pulsed بيستخدم في الـ Acute ولا Chronic؟ بنستخدمه في الـ <b>Acute</b> (وتلتئم الجروح/الكسور) عشان نتجنب الحرارة اللي بتزود النزيف والالتهاب، ونكسب الـ Stable cavitation و Acoustic streaming!'
            },
            {
                'q': 'Discuss the Physiological Effects of Ultrasound (Thermal vs Non-Thermal: Cavitation, Acoustic Streaming, Micromassage).',
                'ar_hint': 'التأثيرات الفسيولوجية وغير الحرارية للالتراساوند (تكرر ×11 طالب)',
                'kind': 'oral',
                'freq': 11,
                'ans': """<p><b>1️⃣ Thermal Effects (التأثير الحراري — مع Continuous):</b></p>
<ul>
  <li>اهتزاز الجزيئات يولد حرارة تتركز في الأنسجة عالية البروتين والكولاجين: <b>السمحاق العظمي (Periosteum) &gt; الأوتار والأربطة &gt; الكبسولة واللفافة &gt; العضلات الليفية</b> (بدون فقد حرارة في الجلد/الدهون!).</li>
  <li>يزيد مطاطية الكولاجين قبل التمارين، ويرفع سريان الدم حتى 45 دقيقة بعد الجلسة، ويقلل التشنج المزمن.</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ Non-Thermal / Mechanical Effects (التأثيرات الميكانيكية — أساسية في Pulsed):</b></p>
<ul>
  <li><b>Cavitation:</b> تكوين واهتزاز فقاعات غازية دقيقة في سوائل الأنسجة خلال طور التخلخل (Rarefaction).</li>
  <li><b>Acoustic Streaming (التدفق الصوتي):</b> تيارات دوامية أحادية الاتجاه للسوائل حول أغشية الخلايا وفقاعات التجويف ← تغير نفاذية أيونات <b>Ca²⁺ و Na⁺</b> وتحفز تخليق البروتين والكولاجين بالـ Fibroblasts.</li>
  <li><b>Micromassage (المساج الميكروسكوبي):</b> اهتزاز مجهري يضغط ويمدد الخلايا فيحسن تبادل السوائل ويصرف التورم والـ Edema!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Compare Stable vs Unstable (Transient) Cavitation — AND list the 3 exact ways to Minimize the Danger of Cavitation.',
                'ar_hint': 'سؤال تريكات شهير (هديل، أمينة، سلمى، نور): الفرق بين Stable و Transient وإزاي نقلل خطر الـ Cavitation؟',
                'kind': 'oral',
                'freq': 8,
                'ans': """<table>
  <tr><th>المقارنة</th><th>Stable Cavitation (مفيد وآمن)</th><th>Unstable / Transient Cavitation (خطير ومدمر)</th></tr>
  <tr><td><b>سلوك الفقاعات</b></td><td>تتذبذب وتهتز في الحجم لدورات كثيرة <b>دون أن تنفجر</b></td><td>تكبر بسرعة ثم <b>تنهار وتنفجر بعنف (Implode)</b></td></tr>
  <tr><td><b>التأثير النسيجي</b></td><td>يزيد نفاذية الأغشية الخلوية وينشط الـ Acoustic streaming لإصلاح الأنسجة</td><td>يولد ضغط وحرارة لحظية هائلة + <b>Free radicals</b> + تلف خلوي وتمزق الأنسجة</td></tr>
</table>
<p style="margin-top:8px;"><b>🛡️ 3 طرق لمنع وتقليل خطر الـ Cavitation (سلايد د. عويضة):</b></p>
<ol>
  <li>استخدام شدات متوسطة مكانية أقل من <b>4 W/cm²</b> (عملياً أقل من 2 W/cm²).</li>
  <li>استخدام النمط النبضي <b>Pulsed Ultrasound</b>.</li>
  <li><b>تحريك رأس السونار باستمرار (Moving the treatment head)</b> بسرعة 2–4 cm/s وعدم تثبيته أبداً!</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'List the Indications, Absolute Contraindications & Dangers / Precautions of Therapeutic Ultrasound.',
                'ar_hint': 'أشهر سؤال في السونار (تكرر مع 13 طالب: الموانع + المخاطر + الدواعي)',
                'kind': 'oral',
                'freq': 13,
                'ans': """<p><b>✅ Indications:</b> التهاب الأوتار والأربطة (Tendinitis/Sprain)، تيبس المفاصل والالتصاقات والندبات (Scars)، تقليل الألم والتشنج العضلي، التئام الجروح والكسور (بـ Pulsed)، وإدخال الأدوية (Phonophoresis).</p>
<p style="margin-top:8px;"><b>🚫 Contraindications:</b></p>
<ul>
  <li><b>Pregnant Uterus (الرحم الحامل)</b> &amp; <b>Reproductive organs (Testes/Ovaries)</b>.</li>
  <li><b>Cardiac Pacemaker</b> (أو فوق منطقة القلب).</li>
  <li><b>Eyes (العينين)</b> &amp; <b>Exposed Spinal Cord / Brain / Post-laminectomy</b>.</li>
  <li><b>Malignant Tumors</b> &amp; <b>Acute Bacterial Infection / Sepsis</b>.</li>
  <li><b>DVT / Thrombophlebitis / Hemorrhagic areas</b>.</li>
  <li><b>Open Epiphyseal Growth Plates in children</b> (مراكز النمو المفتوحة — مانع للجرعات الحرارية/العالية!).</li>
  <li><b>Plastic/Methylmethacrylate Bone Cement</b> في المفاصل الصناعية و <b>Impaired thermal sensation</b>.</li>
</ul>
<p style="margin-top:8px;"><b>⚠️ Dangers (المخاطر):</b> <b>Standing Waves &amp; Shearing Effect</b> (تتحول الموجات لعرضية على السمحاق وتعكس 40% فتحرق الـ Periosteum وتعمل ألم عظمي حاد)، و <b>Transient Cavitation</b> عند التثبيت أو الشدة الزائدة.</p>""",
                'trap': ''
            },
            {
                'q': 'Explain the Mechanisms of Pain Reduction by US — AND why is Ultrasound best for Ligaments?',
                'ar_hint': 'سؤال زينب النجار ونورهان وذكرى: إزاي الـ US بيقلل الألم؟ وليه ممتاز مع الأربطة (Ligaments)؟',
                'kind': 'oral',
                'freq': 4,
                'ans': """<p><b>1️⃣ آلية تسكين الألم بـ Ultrasound (تأثير مباشر وغير مباشر):</b></p>
<ul>
  <li><b>Direct Effect:</b> يغير نفاذية أغشية الخلايا العصبية ← يرفع عتبة الألم (↑ Pain threshold)، يقلل توصيل نبضات الألم (↓ Nerve transmission)، ويعمل تأثير Counterirritant / Gate control.</li>
  <li><b>Indirect Effect:</b> يزيل سبب الألم نفسه عبر زيادة نفاذية الشعيرات وغسيل المواد المسببة للألم، تقليل التورم (Edema)، إرخاء العضلات، وفك الالتصاقات!</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ ليه السونار أفضل وسيلة لعلاج الأربطة (Ligaments) والأوتار؟</b></p>
<ul>
  <li>لأن الأربطة والأوتار تتكون من نسيج ضام كثيف غني جداً بألياف البروتين/<b>الكولاجين (High Collagen &amp; Protein Content)</b> وقليل الماء!</li>
  <li>امتصاص موجات السونار يتناسب طردياً مع محتوى الكولاجين (العظم &gt; الغضاريف &gt; الأوتار &gt; <b>الأربطة</b> &gt; العضلات &gt; الدهون &gt; الدم)، وبالتالي بتتركز طاقة السونار داخل الرباط نفسه لتحفيز التئام الكولاجين وزيادة مرونته بدون هدر في الدهون!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Explain how Ultrasound Repairs Scars and Breaks Down Adhesions.',
                'ar_hint': 'دور الـ US في الندبات وفك الالتصاقات (تكرر ×9 طلاب — سلايد 49)',
                'kind': 'oral',
                'freq': 9,
                'ans': """<ul>
  <li><b>1. Collagen Thermal Extensibility:</b> الكولاجين يمتص الـ US بكفاءة عالية، فيسخن ويزيد مطاطية الألياف الليفية للندبة (<b>Stronger &amp; more elastic scar</b>) خاصة لو اتعمل قبل تمارين الإطالة (Stretching) مباشرة!</li>
  <li><b>2. Depolymerization (التفكيك الكيميائي الميكانيكي):</b> موجات السونار تفكك روابط الـ <b>Mucopolysaccharides, Mucoproteins &amp; Glycoproteins</b> وتقلل لزوجة حمض الهيالورونيك (<b>↓ Viscosity of Hyaluronic Acid</b>) داخل الأنسجة والمفاصل!</li>
  <li><b>3. Gel-to-Sol Conversion:</b> الحرارة مع الـ <b>Micromassage</b> يحولان المادة الملتصقة بين الخلايا من الحالة الصلبة/الهلامية (<b>Gel state</b>) إلى الحالة السائلة القابلة للامتصاص (<b>Sol state</b>) فيتسهل فك وامتصاص الالتصاقات!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'What are the exact Ultrasound Parameters & Mechanisms for Wound Healing and Bone Fracture Healing?',
                'ar_hint': 'بارامترات وآلية الـ US في التئام الجروح والتئام الكسور (سؤال مريم بدران وأماني وألشيماء)',
                'kind': 'prac',
                'freq': 5,
                'ans': """<p><b>1️⃣ التئام الجروح (Wound Healing):</b></p>
<ul>
  <li><b>البارامترات:</b> تردد <b>3 MHz</b>، نمط <b>Pulsed 20% (1:4)</b>، شدة منخفضة <b>0.5 – 0.8 W/cm²</b> لمدة 5–8 دقائق على حواف الجرح النظيف (أو عبر غيار شفاف معقم / غمر بالماء).</li>
  <li><b>الآلية:</b> 1) يحفز خلايا الـ <b>Fibroblasts</b> لإنتاج الكولاجين، 2) يرفع مستوى الكالسيوم داخل الخلايا، 3) يحفز تكوين شعيرات دموية جديدة (Angiogenesis)، 4) ينشط انقباض الـ <b>Myofibroblasts</b> لإغلاق الجرح بسرعة!</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ التئام الكسور (Bone Fracture Healing — LIPUS):</b></p>
<ul>
  <li><b>البارامترات القياسية (من سلايد د. عويضة):</b> تردد <b>1.5 MHz</b>، نمط <b>Pulsed 1:4 (20%)</b>، شدة فائقة الانخفاض <b>0.03 W/cm² (30 mW/cm²)</b> لمدة <b>20 دقيقة يومياً</b>!</li>
  <li><b>النتيجة:</b> تسرّع التئام الكسر بمعدل يصل إلى <b>1.6× (أو ~40% أسرع)</b> عبر الـ Mechanotransduction وتنشيط الـ Osteoblasts.</li>
</ul>""",
                'trap': 'تحذير امتحان هام جداً: استخدام الجرعات العالية العادية (<b>1 – 2 W/cm²</b>) على موضع الكسر بيعمل نتيجة عكسية و<b>بيأخر أو بيدمر التئام الكسر</b>!'
            },
            {
                'q': 'Case Study & Practical: Application of Ultrasound in Wrist Sprain, Torn Achilles Tendon & Golfer’s Elbow (+ What to do if Pain occurs + Combination Therapy).',
                'ar_hint': 'أشهر 3 حالات عملي في اللجان: Wrist sprain (direct vs indirect) + Achilles tear + Golfer elbow + لو المريض حاس بوجع؟',
                'kind': 'case',
                'freq': 12,
                'ans': """<ul>
  <li><b>1️⃣ Wrist Sprain (Direct vs Indirect):</b> المنطقة كلها عظام بارزة (<b>Bony Prominences</b>: Styloid processes &amp; Carpals). لو استخدمت Direct method الرأس مش هيلامس الجلد بالكامل فيدخل هواء أو تنعكس 40% على العضم وتعمل <b>Periosteal Burn</b>! الحل هو <b>Indirect Method (Water Immersion / Underwater technique)</b>!</li>
  <li><b>2️⃣ Torn Achilles Tendon / Tendinopathy:</b> وتر سطحي بجانب عظم الكعب (Malleoli/Calcaneus). نختار <b>3 MHz</b>، وفي المرحلة الحادة/التمزق الجزئي نستخدم <b>Pulsed 20%</b> بشدة <b>0.5–0.8 W/cm²</b> لمدة 5 min بجل وفير أو Underwater!</li>
  <li><b>3️⃣ Golfer's Elbow (Medial Epicondylitis) vs Tennis Elbow (Lateral):</b> أوتار سطحية على بروزات عظمية ← نستخدم <b>3 MHz</b> (شدة 0.5–1.0 W/cm²، Pulsed لو حاد / Continuous لو مزمن) أو نطبق <b>Phonophoresis (Diclofenac/Hydrocortisone)</b> لتسكين الألم!</li>
</ul>""",
                'steps': """<ol>
  <li><b>طريقة الغمر بالماء (Underwater / Indirect Setup):</b> وعاء بلاستيكي أو سيراميك (ممنوع وعاء معدني عشان ما يعكسش الموجات!) مملوء بماء دافئ فاتر (مزال الفقاعات)، تغمر اليد/الكاحل بالكامل.</li>
  <li>تضع رأس السونار جوه الماية على بعد <b>1–2 cm</b> موازياً للجلد بدون لمسه، وتتحرك في دوائر بطيئة <b>2–4 cm/s</b> وتمسح أي فقاعات هواء تتجمع على الرأس أو الجلد!</li>
</ol>""",
                'trap': '<b>متابعة الدكاترة الثابتة (أسئلة مريم ميدان وعلياء):</b><br>1) <i>لو المريض حس بألم عميق أثناء السونار (Achilles أو Wrist) تعمل إيه؟</i> ده علامة <b>Periosteal Overheating / Standing waves</b> ← توقف فوراً وتقلل الـ Intensity، تسرّع حركة الرأس شوية، أو تحول من Continuous لـ Pulsed / Underwater!<br>2) <i>إيه الجهاز التاني اللي ينفع يشتغل مع السونار في نفس اللحظة؟</i> جهاز <b>TENS أو Interferential Current (IFC)</b> فيما يُعرف بـ <b>Combination Therapy</b>!'
            },
            {
                'q': 'Clinical Trap Case: Application of Ultrasound on the Proximal Tibia in a 30-year-old Adult vs a 5-year-old or 13-year-old Child — Use it or NOT and Why?',
                'ar_hint': 'فخ اللجان الشهير (نورهان وعبدالله وياسمين): راجل 30 سنة vs طفل 5 أو 13 سنة عايز تعمله US على الـ Proximal tibia؟',
                'kind': 'case',
                'freq': 4,
                'ans': """<ul>
  <li><b>👨‍💼 1. المريض البالغ (30 سنة):</b> مراكز النمو العظمي (<b>Epiphyseal Growth Plates</b>) عنده <b>مغلقة تماماً (Fused)</b>. بالتالي استخدام الـ <b>Ultrasound آمن ومتاح</b> لعلاج التهاب وتر الصابونة أو أربطة الركبة أو الخشونة — لكن لأن الـ Proximal tibia سطحها قريب من الجلد وبها بروز عظمي، نختار <b>3 MHz</b> مع جل وفير وحركة مستمرة (أو Gel pad/Pulsed) لتجنب ألم السمحاق!</li>
  <li><b>👦 2. الطفل (5 سنين أو 13 سنة):</b> الـ Proximal tibia هي موقع حيوي لـ <b>Open Epiphyseal Growth Plate</b> (بيكتمل التحامها بعد سن 16–20 سنة!). <b>ممنوع تماماً (Contraindicated)</b> استخدام الـ Continuous / High-Intensity Thermal Ultrasound فوق منطقة النمو المفتوحة لأن التسخين والـ Cavitation قد يتلفان الخلايا الغضروفية ويسببان <b>إغلاق مبكر لمركز النمو (Premature Epiphyseal Closure) وقِصَر أو اعوجاج في الساق</b>!</li>
</ul>""",
                'trap': 'البديل الآمن لطفل 5 أو 13 سنة لو عنده وجع/إصابة في الركبة (مثل Osgood-Schlatter أو كدمة): نستخدم <b>Cryotherapy (كمادات باردة)</b> أو <b>TENS</b> أو تمارين إطالة لطيفة بدل السونار الحراري!'
            },
            {
                'q': 'Define Phonophoresis — discuss its Mechanism, Drugs Used, Clinical Uses, Advantages & Disadvantages / Limitations.',
                'ar_hint': 'سؤال متكرر جداً (11 طالب: التعريف + الآلية + الأدوية + الاستخدامات + المميزات + العيوب)',
                'kind': 'oral',
                'freq': 11,
                'ans': """<p><b>Definition:</b> هو استخدام الموجات الميكانيكية والصوتية للـ <b>Ultrasound</b> لدفع جزيئات الأدوية الموضعية (Gels/Creams) عبر الجلد السليم إلى الأنسجة العميقة (بدل الحَقن).</p>
<ul>
  <li><b>Mechanism:</b> زيادة نفاذية الطبقة القرنية للجلد عبر الـ <b>Cavitation</b> والـ <b>Acoustic Streaming</b> وتوسيع المسام والمسافات بين الخلايا + التسخين الموضعي (تردد 0.7–1.1 أو 3 MHz، شدة 0.5–1.5 W/cm² لمدة 5–8 دقائق).</li>
  <li><b>Common Drugs:</b> مضادات الالتهاب الستيرويدية (<b>Hydrocortisone, Dexamethasone</b>)، مسكنات NSAIDs (<b>Diclofenac — الأعلى امتصاصاً!</b>, Ketoprofen, Salicylates)، ومخدرات موضعية (<b>Lidocaine</b>).</li>
  <li><b>Recent / Clinical Uses:</b> Lateral &amp; medial epicondylitis, TMJ pain, Knee OA, Tendinopathies, Carpal tunnel syndrome — وأبحاث حديثة في توصيل الجينات (<b>Topical Gene Therapy</b>).</li>
  <li><b>Advantages:</b> غير جراحي (Non-invasive) وبلا ألم إبر، يتفادى مشاكل المعدة (GI upset) وتكسير الكبد (First-pass metabolism)، ويركز الدواء في المنطقة المصابة مباشرة.</li>
  <li><b>Disadvantages / Limitations:</b> صعوبة اختراق الأدوية ذات الوزن الجزيئي الكبير، صعوبة تحديد الجرعة الممتصة بدقة مقارنة بالحقن، بعض الكريمات الكثيفة تعكس موجات الـ US (فلازم الجل المائي أو خلطه به)، احتمالية حساسية الجلد للدواء، وممنوع على الجروح المفتوحة!</li>
</ul>""",
                'trap': 'معلومة مميزة من سلايد 63: أعلى مسكن NSAID قدرة على الاختراق في الفونوفوريسيس هو <b>Diclofenac Gel</b>!'
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 5: Shortwave Diathermy (SWD)
    # ------------------------------------------------------------------
    (
        'swd',
        'Shortwave Diathermy (SWD)',
        'Shortwave (SWD)',
        '⚡',
        'Shortwave 2025 Lecture (Dr. Mahmoud Ewidea) + PT11 Committees',
        """
<div class="card"><h4>Quick Summary: Shortwave Diathermy (SWD)</h4>
<ul>
  <li><b>التردد المعتمد:</b> <b>27.12 MHz</b> (طول موجي 11.06 m). يخترق حتى <b>3–5 cm</b>.</li>
  <li><b>Capacitive (مجال كهربي):</b> أقطاب Space plates أو Rubber pads ← يسخن الدهون (Fat) وواجهات العظام (عالية المقاومة: P=I²R).</li>
  <li><b>Inductive (مجال مغناطيسي):</b> Drum (Monode/Diplode) أو Cable coil ← يولد Eddy currents في العضلات والدم (عالية الموصلية) بشرط سمك الدهون ≤ 2 cm.</li>
  <li><b>طرق وضع الـ Plates:</b> Contraplanar (عميق على جانبين)، Coplanar (سطحي على نفس الجانب)، Cross-fire (جيوب/رحم)، Longitudinal.</li>
</ul></div>""",
        [
            {
                'q': 'What is the standard Frequency of Shortwave Diathermy, and compare Continuous vs Pulsed SWD?',
                'ar_hint': 'سؤال الشيماء وهايدي ومنة: تردد الـ SWD كام؟ وإيه الفرق بين Continuous و Pulsed SWD؟',
                'kind': 'oral',
                'freq': 6,
                'ans': """<p><b>Standard Frequency:</b> التردد الدولي القياسي لجهاز الـ Shortwave Diathermy هو <b>27.12 MHz</b> (ويقابله طول موجي <b>11.06 meters</b>).</p>
<table>
  <tr><th>المقارنة</th><th>Continuous SWD (المستمر)</th><th>Pulsed SWD / PSWD (النبضي)</th></tr>
  <tr><td><b>إخراج الطاقة</b></td><td>تيار كهرومغناطيسي مستمر طوال مدة الجلسة</td><td>نبضات قصيرة جداً (µsec) يليها فترة راحة طويلة (OFF time)</td></tr>
  <tr><td><b>التأثير الحراري</b></td><td><b>Thermal Effect</b> (تسخين عميق لـ 3–5 cm عبر احتكاك الجزيئات وتيارات Eddy)</td><td><b>Non-Thermal / Athermal</b> (فترة الـ OFF الطويلة تسمح بتشتت الحرارة!)</td></tr>
  <tr><td><b>الاستخدام السريري</b></td><td><b>Chronic conditions:</b> تقلصات عضلية عميقة، تيبس المفاصل، خشونة مزمنة (15–20 min)</td><td><b>Acute &amp; Subacute:</b> تقليل التورم والالتهاب، تحفيز تصنيع ATP والبروتين والتئام الجروح والكسور</td></tr>
</table>""",
                'trap': 'تريكة هامة من سلايد 9: عشان الـ Pulsed SWD يفضل Non-thermal لازم 3 شروط: <b>Short pulse width + Low pulse repetition frequency (Hz/PPS) + Short duration</b>!'
            },
            {
                'q': 'Compare between the two methods of Shortwave application: Capacitive vs Inductive SWD (with Electrode Configurations & Uses).',
                'ar_hint': 'أشهر سؤال في الـ SWD باللجان (تكرر مع 12 طالب — المقارنة والتطبيق والاستخدام)',
                'kind': 'oral',
                'freq': 12,
                'ans': """<table>
  <tr><th>المعيار</th><th>Capacitive Method (Electric Field)</th><th>Inductive Method (Magnetic Field)</th></tr>
  <tr><td><b>المبدأ (Mechanism)</b></td><td>المريض يقع داخل دائرة مكثف؛ مجال كهربي متردد يمر على التوالي حسب <b>Joule's Law (P = I²R)</b></td><td>ملف يولد مجالاً مغناطيسياً ينفذ بلا مقاومة ويولد <b>Eddy Currents</b> دائرية في الأنسجة الموصلة</td></tr>
  <tr><td><b>الأنسجة المستهدفة</b></td><td><b>High-resistance / Low-conductivity:</b> الدهون تحت الجلد (Adipose) وواجهات العظم/العضلة (تسخين سطحي نسبياً)</td><td><b>High-conductivity / Vascular tissues:</b> العضلات العميقة، الدم، والسائل الزلالي (عمق 3–5 cm، بشرط الدهون &lt; 2 cm)</td></tr>
  <tr><td><b>الأقطاب (Electrodes)</b></td><td><b>Air-Space Plates</b> (صلبة) أو <b>Flexible Rubber Pads</b> (مع فوط جافة بسمك 2 cm)</td><td><b>Housed Drum</b> (Monode / Diplode / Minode) أو <b>Insulated Cable Coil</b> (ملفوف أو Pancake)</td></tr>
  <tr><td><b>الاستخدام المفضل</b></td><td>المفاصل السطحية (ركبة، كوع، كاحل)، الجيوب الأنفية والحوض (Cross-fire)، العمود الفقري السطحي (Coplanar)</td><td>تشنج وتيبس <b>العضلات الكبيرة العميقة</b> (Quadriceps, Hamstrings, Deep back muscles)</td></tr>
</table>
<p style="margin-top:8px;"><b>أوضاع الـ Electrodes في الـ Capacitive (تطبيق عملي):</b>
<br>1) <b>Contraplanar:</b> قطبين متقابلين على جانبي المفصل (تسخين عميق متجانس للمفصل).
<br>2) <b>Coplanar:</b> قطبين على نفس السطح مثل الظهر (تسخين سطحي، بشرط المسافة بين القطبين ≥ قطر القطب لمنع القفزة الكهربية!).
<br>3) <b>Cross-fire:</b> نصف الوقت بوضع قطري والنصف التاني بوضع قطري متعامد (ممتاز للتجاويف الهوائية كالـ Sinuses والرحم).
<br>4) <b>Longitudinal:</b> على امتداد طرف كامل.</p>""",
                'trap': 'سؤال زينب الجمل: لو استخدمت Inductive Coil لف على الطرف، أسيب مسافة قد إيه بين اللفات؟ <b>5–10 cm</b> بـ spacers لباد، ولو على الظهر بحطه بشكل دائري <b>Pancake coil</b>!'
            },
            {
                'q': 'What Factors influence Field Concentration in Capacitive SWD? (Spacing & Size Rules)',
                'ar_hint': 'سؤال تطبيق: لو قربت قطب أو صغّرت قطب الحرارة تتركز فين؟',
                'kind': 'prac',
                'freq': 2,
                'ans': """<ul>
  <li><b>1. Skin-Electrode Distance:</b> المسافة الطبيعية بين القطب والجلد <b>2–4 cm</b> تعطي مجالاً متجانساً. لو أحد القطبين أقرب من التاني ← الحرارة تتركز وتبقى سطحية تحت <b>القطب الأقرب</b>!</li>
  <li><b>2. Size of Electrodes:</b> الحجم المثالي أكبر قليلاً من المنطقة المعالجة. لو قطب أصغر من التاني ← خطوط المجال تتزاحم وتتركز الحرارة تحت <b>القطب الأصغر</b> (والعكس: لو كبير جداً يحصل Heat loss في الهواء!).</li>
  <li><b>3. Position relative to Skin:</b> لازم يكونوا <b>Parallel للجلد</b> — لو مائل، الطرف القريب هيحرق الجلد!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Enumerate the Clinical Indications of Shortwave Diathermy.',
                'ar_hint': 'دواعي استخدام الـ Shortwave (تكرر ×6 طلاب)',
                'kind': 'oral',
                'freq': 6,
                'ans': """<ul>
  <li><b>Chronic Musculoskeletal Conditions:</b> تيبس المفاصل المزمن، خشونة المفاصل الكبيرة (Hip/Knee OA)، الالتصاقات الليفية، وتقلصات العضلات العميقة (Back, Hamstrings, Piriformis).</li>
  <li><b>Chronic Inflammatory Disorders:</b> Chronic Sinusitis (بـ Cross-fire)، التهاب الحوض المزمن، التهاب الأوتار والأكياس الزلالية المزمن (Chronic bursitis/tendinitis).</li>
  <li><b>Pain Control &amp; Post-Immobilization Stiffness:</b> إرخاء العضلات وتمديد الكولاجين قبل التمارين.</li>
  <li><b>Acute/Subacute Conditions (Using Pulsed SWD ONLY):</b> تسريع التئام الجروح والكسور، امتصاص الارتشاح وتورم ما بعد الكدمات والالتواءات الحديثة!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'List the Dangers, Safety Precautions, and Absolute Contraindications of Shortwave Diathermy.',
                'ar_hint': 'مخاطر واحتياطات وموانع الـ SWD (مي، زينب، عبدالله)',
                'kind': 'oral',
                'freq': 5,
                'ans': """<p><b>🚫 Absolute Contraindications:</b></p>
<ul>
  <li><b>Metallic Implants / Pins / Jewelry / Watch:</b> المعادن معاوقتها منخفضة جداً فتجمع خطوط المجال وتسخن بعنف مسببة حروقاً عميقة!</li>
  <li><b>Cardiac Pacemakers &amp; Electronic Implants:</b> تداخل موجات الراديو يوقف منظم القلب (يبعد حامله ≥ 3–5 أمتار عن الجهاز!).</li>
  <li><b>Pregnancy:</b> الحرارة والمجال في الحوض/البطن قد تسبب تشوهات جنينية أو إجهاض.</li>
  <li><b>Impaired Thermal Sensation</b> (المريض مش هيحس بالحرق) و <b>Malignancy / Hemorrhage / Menstruation / DVT / Arterial Ischemia</b>.</li>
  <li><b>Open Epiphyseal Plates</b> (تجنب التسخين العميق فوقها) و المنطقة المحيطة بالعين/الخصيتين.</li>
</ul>
<p style="margin-top:8px;"><b>⚠️ Dangers &amp; Practical Precautions:</b></p>
<ul>
  <li><b>Sweat / Moisture Burns:</b> العرق موصل قوي جداً يركز المجال على الجلد ويعمل Scalding burns ← لازم <b>تجفيف الجلد تماماً</b> ووضع فوط جافة بسمك <b>2 cm</b> بين الـ Pads والجلد.</li>
  <li>منع جلوس المريض على سرير أو كرسي معدني (يُفضل سرير خشبي!) ومنع تلامس كابلات الجهاز مع جلد المريض أو مع بعضها.</li>
</ul>""",
                'trap': ''
            },
            {
                'q': "Outline Schliephake's Thermal Dosage Classification (Grades I–IV) for SWD.",
                'ar_hint': 'سؤال نظري ومهم: درجات حرارة الـ SWD على إحساس المريض',
                'kind': 'oral',
                'freq': 2,
                'ans': """<ol>
  <li><b>Grade I (Sub-thermal / Lowest):</b> لا يوجد أي إحساس بالدفء (No heat sensation) ← للحالات <b>Acute</b> مع PSWD.</li>
  <li><b>Grade II (Mild / Low thermal):</b> دفء خفيف بالكاد يُحس (Barely perceptible warmth) ← للحالات <b>Subacute</b>.</li>
  <li><b>Grade III (Moderate / Medium thermal):</b> دفء واضح ومريح (Distinct pleasant warmth) ← للحالات المزمنة والألم.</li>
  <li><b>Grade IV (Vigorous / Heavy thermal):</b> سخونة قوية تحت عتبة الألم مباشرة ← لتليين الالتصاقات الليفية والتيبس الشديد.</li>
</ol>""",
                'trap': ''
            },
        ],
    ),

    # ------------------------------------------------------------------
    # STATION 6: Shockwave (ESWT), Magnetic Therapy & Biofeedback
    # ------------------------------------------------------------------
    (
        'adv',
        'Shockwave (ESWT), Magnetic Field & Biofeedback',
        'Shockwave, Magnetic & Biofeedback',
        '💥',
        'Electrotherapy II Lectures + PT11 Case Committees',
        """
<div class="card"><h4>Quick Summary: Shockwave (ESWT), Magnetic Field &amp; Biofeedback</h4>
<ul>
  <li><b>Shockwave (ESWT):</b> <b>Focused</b> عميق (10–12 cm، لـ AVN و Non-union والكلس العميق) vs <b>Radial</b> سطحي واسع (3–4 cm، هوائي/Pneumatic لشوكة الكعب والـ Tendinopathy).</li>
  <li><b>ليه Shockwave في الـ Chronic وبيعمل Long-lasting Effect؟</b> ميكانوترانسداكشن ← Microtrauma مقنن يرجّع الالتهاب المتوقف لالتئام نشط + <b>Neovascularization (VEGF)</b> + استنفاد <b>Substance P</b>!</li>
  <li><b>Magnetic Field (PEMF):</b> مجال مغناطيسي نبضي غير حراري (Athermal) ← آمن جداً في <b>Acute</b> (يمنع الالتهاب والتورم بدون تسخين، وينشط التئام العظم والغضاريف في Knee OA).</li>
  <li><b>Biofeedback:</b> قياس إلكتروني فوري (EMG/Pressure) يحوله لصوت/صورة لتعليم المريض تنبيه أو إرخاء عضلة معينة.</li>
</ul></div>""",
        [
            {
                'q': 'Compare between Focused Shockwave (f-ESWT) and Radial Shockwave (r-ESWT).',
                'ar_hint': 'سؤال ندى محمد ومودّة وميرنا ورضوى: مقارنة الـ Focused vs Radial Shockwave',
                'kind': 'oral',
                'freq': 4,
                'ans': """<table>
  <tr><th>المقارنة</th><th>Focused Shockwave (f-ESWT)</th><th>Radial Shockwave / Pressure Wave (r-ESWT)</th></tr>
  <tr><td><b>طريقة التوليد</b></td><td>كهرومغناطيسي / كهروهيدروليكي / بيزوإلكتريك</td><td>هوائي تصادمي (<b>Pneumatic ballistic projectile</b>)</td></tr>
  <tr><td><b>شكل الموجة والعمق</b></td><td>الموجات تتجمع في بؤرة عميقة حتى <b>10–12 cm</b></td><td>تتشتت شعاعياً بسطحية حتى <b>3–4 cm</b> (أعلى طاقة عند الجلد)</td></tr>
  <tr><td><b>الضغط وزمن الصعود</b></td><td>ضغط قمي عالي جداً وسرعة صعود نانوية حقيقية</td><td>ضغط أقل ومساحة تغطية أوسع (Acoustic pressure wave)</td></tr>
  <tr><td><b>الاستخدام الأساسي</b></td><td><b>الأنسجة العميقة والعظام:</b> Avascular Necrosis (AVN)، تأخر التئام الكسور (Non-union)، التكلسات العميقة (Calcific shoulder)</td><td><b>الأوتار واللفافات السطحية:</b> <b>Calcaneal spur (Plantar fasciitis)</b>، Tennis/Golfer's elbow، Achilles &amp; Patellar tendinopathy، Trigger points</td></tr>
</table>""",
                'trap': ''
            },
            {
                'q': 'Enumerate the Clinical Indications (and Contraindications) of Shockwave Therapy (ESWT).',
                'ar_hint': 'دواعي وموانع استخدام الشوك ويف (تكرر ×5 طلاب)',
                'kind': 'oral',
                'freq': 5,
                'ans': """<p><b>✅ Indications:</b></p>
<ul>
  <li><b>Plantar Fasciitis &amp; Calcaneal Spur</b> (شوكة الكعب — أشهر استخدام عملي).</li>
  <li><b>Tendinopathies:</b> Calcific Supraspinatus tendinitis، Tennis/Golfer's elbow، Patellar &amp; Achilles tendinopathy.</li>
  <li><b>Bone Pathologies:</b> Delayed &amp; Non-union fractures (تأخر التئام العظام)، <b>Avascular Necrosis (AVN)</b> لرأس عظمة الفخذ أو الكاحل.</li>
  <li><b>Chronic Myofascial Trigger Points</b> و Trigger points المتليفة.</li>
</ul>
<p style="margin-top:8px;"><b>🚫 Contraindications:</b></p>
<ul>
  <li>الحمل، الأورام الخبيثة، اضطرابات التجلط والسيولة (Anticoagulants/Hemophilia).</li>
  <li>فوق الرئتين، المخ، الحبل الشوكي، الأوعية والأعصاب الكبرى مباشرة.</li>
  <li>مراكز النمو المفتوحة في الأطفال (Open epiphyses)، الالتهابات والعدوى الصديدية الحادة.</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Why is Shockwave used in CHRONIC conditions, and why does it have a Long-Lasting Effect?',
                'ar_hint': 'سؤال ذكرى نصر وهاجر رضا: ليه الشوك ويف بيستخدم في حالات الـ Chronic؟ وليه بيعمل Long-lasting effect؟',
                'kind': 'oral',
                'freq': 3,
                'ans': """<p><b>1️⃣ ليه بيستخدم في الـ Chronic Conditions (وليس الحاد عادة)؟</b></p>
<ul>
  <li>في الإصابات المزمنة (زي الأوتار المزمنة والندبات)، الجسم بيدخل في حالة ركود وتوقف لعملية الالتئام (<b>Stalled / Arrested healing</b>).</li>
  <li>الشوك ويف بيعمل <b>Controlled Microtrauma &amp; Mechanotransduction</b> في النسيج المزمن، فبيرجع يحفز استجابة التئام جديدة ونشطة (يقلبه من ركود مزمن لبداية تجديد خلوي وكولاجيني نشط)!</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ ليه بيعمل Long-Lasting Effect (مفعول ممتد طويل الأمد)؟</b></p>
<ol>
  <li><b>Neovascularization (توليد أوعية دموية جديدة دائمة):</b> يحفز عوامل النمو (<b>VEGF, eNOS, BMP</b>) فتتبني شعيرات جديدة تغذي النسيج بشكل دائم بدل المسكن المؤقت!</li>
  <li><b>Depletion of Substance P &amp; Hyperstimulation Analgesia:</b> بيستنفد مخزون مادة الألم (Substance P) ويثبط نهايات ألياف C المسببة للألم المزمن لأسابيع وشهور.</li>
  <li><b>Calcific Fragmentation:</b> يفتت التكلسات الميكروسكوبية في الأوتار فتبلعها خلايا الماكروفاج وتنتهي المشكلة ميكانيكياً!</li>
</ol>""",
                'trap': ''
            },
            {
                'q': 'Discuss the effect of Shockwave Therapy on Avascular Necrosis (AVN) & Tissue Revascularization.',
                'ar_hint': 'سؤال أميرة و أيمن والزهراء وشماء وهاي دي: تأثير الشوك ويف على موت العظام اللاوعائي وإعادة التروية',
                'kind': 'oral',
                'freq': 6,
                'ans': """<ul>
  <li><b>الآلية الأساسية (Mechanotransduction → Revascularization):</b> موجات الصدمة (يفضل <b>Focused ESWT</b> للعمق) تضغط ميكانيكياً على جدران الخلايا الوعائية والعظمية المحيطة بمنطقة الـ Necrosis (زي رأس الفخذ Femoral head AVN).</li>
  <li><b>1. Angiogenesis &amp; Neovascularization:</b> ترفع إفراز أكسيد النيتريك البطاني (<b>eNOS</b>) وعامل نمو بطانة الأوعية (<b>VEGF</b>) فتتفتح أوعية جديدة وتتكون شعيرات دموية تعيد الأكسجين والتروية للجزء الميت!</li>
  <li><b>2. Osteogenesis &amp; Bone Remodeling:</b> تنشط <b>BMP-2 (Bone Morphogenetic Protein)</b> وخلايا الجذع الميزنكيمية (MSCs) للتحول لـ Osteoblasts فتعيد بناء النسيج العظمي وتقلل الـ Bone marrow edema والألم وتمنع انهيار المفصل مبكراً!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Case Study: A patient presents with a Calcaneal Spur (Plantar Fasciitis) — How do you use Shockwave and what are its Parameters?',
                'ar_hint': 'حالة هاجر رضا وإيمان أبو ستة: حالة شوكة الكعب + بارامترات الشوك ويف المستخدمة',
                'kind': 'case',
                'freq': 2,
                'ans': """<p><b>نعم، الشوك ويف هو العلاج الأول (Gold-Standard) لحالة Calcaneal Spur / Chronic Plantar Fasciitis</b> (ملاحظة طبية مهمة: الهدف في الشوك ويف هو علاج التهاب وتليف الـ Plantar fascia نفسه عند منشأها بالـ Medial calcaneal tubercle وتنشيط التروية وتفكيك الألم، وليس بالضرورة تكسير الشوكة العظمية نفسها!).</p>""",
                'steps': """<ol>
  <li><b>Position &amp; Marking:</b> المريض Prone والكاحل بره حافة السرير؛ تحديد نقطة أقصى ألم (Trigger/Tenderness at Medial Calcaneal Tubercle) بالجس ووضع طبقة وفيرة من <b>Ultrasound Gel</b>.</li>
  <li><b>Type:</b> استخدام <b>Radial ESWT</b> (أو Focused للعمق).</li>
  <li><b>Parameters:</b>
    <ul>
      <li><b>Frequency:</b> <span dir="ltr">8 – 15 Hz</span></li>
      <li><b>Number of Shocks:</b> <span dir="ltr">2,000 – 3,000 impulses</span> per session</li>
      <li><b>Energy / Pressure:</b> <span dir="ltr">1.5 – 3.0 bar</span> (تبدأ منخفض وتزيد حسب تحمل المريض)</li>
      <li><b>Schedule:</b> جلسة واحدة أسبوعياً لمدة <b>3 إلى 5 أسابيع</b></li>
    </ul>
  </li>
  <li><b>Post-session:</b> عمل <b>Stretching</b> لعضلة السمانة والـ Plantar fascia + نصيحة بارتداء Silicone heel pad وتجنب التلج فوراً بعد الجلسة (عشان ما يوقفش الاستجابة الالتهابية الإيجابية للالتئام!).</li>
</ol>""",
                'trap': 'تريكة عيادة: المريض يسألك ينفع أحط تلج بعد جلسة الشوك ويف عشان الوجع؟ قوله <b>يفضل نتجنب التلج ومضادات الالتهاب القوية (NSAIDs)</b> بعد الشوك ويف مباشرة عشان ما تعطلش شلال الالتئام الطبيعي اللي الجهاز بدأه!'
            },
            {
                'q': 'Discuss the Physiological Effects & Indications of Magnetic Field Therapy (PEMF) — specifically on the Knee Joint (OA).',
                'ar_hint': 'سؤال تكرر ×9 طلاب (وسام، زينب، أماني، أدهم، عبير، مريم، كريم): استخدامات وتأثير المجال المغناطيسي خصوصاً على مفصل الركبة',
                'kind': 'oral',
                'freq': 9,
                'ans': """<p><b>1️⃣ Physiological Effects (خاصة في الركبة):</b></p>
<ul>
  <li><b>Cellular &amp; Ionic Effect:</b> يعيد اتزان جهد الغشاء الخلوي المختل في الخلايا المريضة وينشط مضخات الصوديوم والبوتاسيوم والكالسيوم (Ca²⁺/Na⁺/K⁺).</li>
  <li><b>Chondroprotective &amp; Anti-inflammatory:</b> يقلل السيتوكينات الالتهابية (IL-1β, TNF-α) داخل مفصل الركبة، فيخفف الـ Synovitis والارتشاح (Effusion) ويحفز خلايا الغضروف (Chondrocytes) لبناء الكولاجين والبروتيوجليكان!</li>
  <li><b>Vascular &amp; Bone Repair:</b> يحسن الدورة الدموية الدقيقة (Microcirculation) بدون تسخين، وينشط التئام العظام (Osteogenesis via piezoelectric stimulus).</li>
</ul>
<p style="margin-top:8px;"><b>2️⃣ Clinical Indications:</b></p>
<ul>
  <li><b>Osteoarthritis (Knee OA &amp; Spine)</b> وتآكل الغضاريف.</li>
  <li><b>Delayed &amp; Non-union Bone Fractures &amp; Osteoporosis</b> (ينشط ترسب الكالسيوم).</li>
  <li><b>Acute &amp; Chronic Soft Tissue Trauma, Sprains, Edema</b> والجروح والقرح المزمنة.</li>
  <li><b>Peripheral Neuropathy &amp; Chronic Pain</b> (والممنوعات: Pacemaker، الحمل، الأورام، النزيف النشط).</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Why do we use Magnetic Field Therapy (PEMF) specifically in ACUTE conditions?',
                'ar_hint': 'سؤال سلمى مصطفى وزينب النجار: ليه بنستخدم الـ Magnetic في الـ Acute؟',
                'kind': 'oral',
                'freq': 2,
                'ans': """<ul>
  <li><b>1. Non-Thermal (Athermal) Mechanism:</b> الموجات المغناطيسية النبضية لا ترفع درجة حرارة الأنسجة إطلاقاً، وبالتالي <b>لا تسبب توسعاً وعائياً حرارياً يزيد النزيف أو التورم</b> في المرحلة الحادة (عكس الحرارة الممنوعة في الحاد!).</li>
  <li><b>2. Fast Edema &amp; Inflammation Control:</b> تعيد استقرار جهد أغشية الخلايا وتقلل نفاذية الشعيرات المفرطة فبتحاصر الـ Acute edema والـ Hematoma وتخفف السيتوكينات الالتهابية سريعاً!</li>
  <li><b>3. No Physical Contact Needed:</b> بتنفذ عبر الجبس والضمادات والملابس بدون لمس أو ضغط على الجزء الحاد المؤلم!</li>
</ul>""",
                'trap': ''
            },
            {
                'q': 'Define Biofeedback and list its main Clinical Indications in Physical Therapy.',
                'ar_hint': 'سؤال زينب النجار وأميرة نصر وأميرة دراز: تعريف الـ Biofeedback واستخداماته',
                'kind': 'oral',
                'freq': 3,
                'ans': """<p><b>Definition:</b> أسلوب تدريب وإعادة تأهيل بيستخدم أجهزة إلكترونية حساسة (مثل <b>Surface EMG</b> أو مجسات الضغط) لرصد النشاط العصبي أو العضلي اللاواعي للمريض وتحويله فوراً إلى <b>إشارات بصرية أو سمعية (Visual/Auditory cues)</b> عشان المريض يتعلم يتحكم إرادياً في انقباض أو ارتخاء عضلاته!</p>
<p style="margin-top:8px;"><b>Clinical Indications:</b></p>
<ul>
  <li><b>1. Muscle Re-education &amp; Facilitation (تقوية وتنبيه):</b> ضعف العضلات بعد العمليات (مثل تنبيه الـ VMO بعد ACL)، شلل العصب السابع، السكتة الدماغية (Stroke)، وسقوط القدم (Foot drop).</li>
  <li><b>2. Muscle Relaxation / Down-training (تهدئة التشنج):</b> التقلص العضلي والحماية العضلية (Muscle guarding)، الصداع التوتري (Tension headache)، واعوجاج الرقبة (Torticollis).</li>
  <li><b>3. Pelvic Floor Rehabilitation:</b> حالات سلس البول والبراز (Urinary &amp; Fecal Incontinence).</li>
  <li><b>4. Postural &amp; Gait Balance Feedback:</b> تدريب تحميل الوزن واتزان الجسم.</li>
</ul>""",
                'trap': ''
            },
        ],
    ),
]

COMMITTEES = [
    {
        'name': 'Ultrasound Case + Electro Contraindications + UVR',
        'note': 'نمط متكرر جداً مع عبدالله شرف وياسمين علي: تطبيق عملي لحالة كبر/صغر السن + موانع موضعية + علاج جرح',
        'qs': [
            'Case: طفل 13 أو 5 سنوات محتاج Ultrasound على الـ Proximal Tibia — تستخدمه أم لا ولماذا؟ (وإيه الوضع لو مريض 30 سنة؟)',
            'How do you apply UV on a Non-infected Open Wound?',
            'Mention 5 Local Contraindications of Electrotherapy.',
        ],
    },
    {
        'name': 'Achilles / Wrist Ultrasound + Combination Therapy + IRR',
        'note': 'نمط مريم ميدان وشيرين صادق وأحمد عمران: بيسألوا لو المريض اشتكى من وجع أثناء السونار وإيه الجهاز اللي يركب معاه',
        'qs': [
            'Case Study: مريضة عندها Tear in Achilles Tendon (أو Wrist Sprain) — طبق معاها Ultrasound، ولو حست بألم تعمل إيه؟ وإيه الجهاز التاني اللي ينفع يشتغل مع الـ US؟',
            'Define Phonophoresis, mention drugs used & limitations/disadvantages.',
            'Therapeutic effects of IR & Pain Control Theory.',
        ],
    },
    {
        'name': 'Bell’s Palsy & Knee Internal Fixation Trap + Facial UVR',
        'note': 'نمط أماني خليل وزينب الجمل: أسئلة مواقف سريرية وتفكير',
        'qs': [
            "Case Trap: مريض عنده Bell's Palsy وعامل Internal Fixation في الركبة — ينفع تطبق Infrared على الوجه/الدماغ؟ وينفع على الركبة؟ Explain.",
            'Precaution of UV when treating the Face (قطنة عليها جل على العين)',
            'Why should the patient NOT take a shower immediately after UV exposure?',
        ],
    },
    {
        'name': 'Shockwave (ESWT) + LIPUS Fractures + Shortwave (SWD)',
        'note': 'نمط هاجر رضا وأماني علاء ومنة حتحوت: أرقام ومقارنات دقيقة',
        'qs': [
            'Case Study: مريض عنده Calcaneal Spur — تطبيق Shockwave والـ Parameters، وليه الشوك ويف له Long-lasting effect + دوره في Avascular Necrosis؟',
            'Parameters of Ultrasound for Bone Fracture Healing (0.03 W/cm²) vs Wound Healing.',
            'Compare between Capacitive & Inductive Shortwave Diathermy.',
        ],
    },
    {
        'name': 'Pain Pathways, Skin Histology & US Cavitation',
        'note': 'نمط سمر شعبان وهايدي عاطف وهديل حامد: تركيز على الفيسيولوجي والتريكات',
        'qs': [
            'Compare Spinothalamic vs Dorsal Column Tract + Spinocerebellar Tract palsy & movement.',
            'Difference between Stable vs Unstable Cavitation & how to minimize cavitation danger.',
            'Explain UV Erythema progression (E1, E2=E1×2.5, E3=E1×5, E4=E1×10) & Acne/Psoriasis protocols.',
        ],
    },
    {
        'name': 'Magnetic Therapy (PEMF) + Biofeedback + US Adhesions',
        'note': 'نمط زينب النجار وكريم مصطفى وسلمى مصطفى',
        'qs': [
            'Indications of Magnetic Therapy (especially Knee OA) — and why is it used in ACUTE conditions?',
            'Define Biofeedback & mention its clinical indications.',
            'How does Ultrasound break down adhesions and repair scars? (And why is US best for ligaments?)',
        ],
    },
]

SIM_CONFIG = {
    'subtitle': 'سحب ورقة لجنة إلكترو عشوائية (عملي / حالة + شفوي ومقارنات) مع تايمر امتحان 4 دقائق',
    'desc': 'كل ضغطة بتطلعلك ورقة امتحان مصغرة مكونة من سؤال حالة/عملي + 2 لـ 3 أسئلة شفوي من محطات مختلفة. سمّع لنفسك أو طبق الخطوات على المريض الافتراضي قبل ما تكشف الإجابة!',
}
