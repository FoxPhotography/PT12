# -*- coding: utf-8 -*-
"""Data bank for Pathology II Written Enumerate Quiz (Chapters 3 & 4).

Sources:
- Verbatim from doctor's recorded lectures in Telegram Desktop:
  * patho lec 3.aac (71.8m) -> Ch 3: Infectious Diseases 2 (AIDS, Candidiasis, Amebiasis, Malaria, Toxoplasmosis) + Ch 4 intro
  * Pathology lec 4.aac (67.2m) -> Ch 4: Schistosomiasis (Bilharziasis)
  * pathology 5.aac (40.0m) -> Ch 4: Syphilis + 4 Granulomatous diseases summary
  * Note: pathology 6.aac = Neoplasia (Ch 5) & pathology 7.aac = Musculoskeletal (outside Ch 3-4 quiz)
- Standard Egyptian medical curriculum prediction for lectures absent from the 5 uploaded audio files:
  * Infectious Diseases 1 (General bacterial, toxins, bacteremia/septicemia/toxemia/pyemia/sapremia, barriers & spread)
  * Tuberculosis (TB 1 & 2) & Leprosy (confirmed taught before lec 4 by doctor's opening sentence in lec 4)
"""

META = {
    'title': 'كويز الباثو (Ch 3 & 4) — بنك Enumerate من الريكوردات + التوقعات',
    'badge': 'Pathology II · كويز الإثنين الريتن (Ch 3 & 4)',
    'h1': 'بنك توقعات كويز الباثو — سؤال واحد Enumerate',
    'subtitle': 'تفريغ ريكوردات الدكتورة الفعلية (lec 3, 4, 5) + تغطية الأجزاء المفقودة (Infectious 1 و TB/Leprosy) في نقط مختصرة جاهزة للورقة',
    'stat_note': 'نظام الكويز: سؤال واحد Enumerate بالورقة والقلم (ممنوع MCQ وممنوع شرح) · شيفتين مختلفين',
}


SUMMARY_TABS = [
    (
        'blueprint',
        '🎯 خطة الليلة + الجداول الذهبية',
        'خطة الليلة',
        '🎯',
        'تحليل الـ 5 ريكوردات المرفوعة + تعليمات ورقة الكويز',
        """
<div class="summary-box">
  <h3>1) خريطة ملفات الأوديو الـ 5 الحقيقية vs المنهج المطلوب</h3>
  <p>بعد تفريغ الـ <span dir="ltr">5</span> ريكوردات اللي نزلتهم بالكامل، دي الخريطة الفعلية لكل تسجيل — ودي حاجة مهمة جداً عشان ما تضيعش وقتك ليلة الكويز في شابتر بره الامتحان:</p>
  <table>
    <thead>
      <tr>
        <th>ملف التسجيل</th>
        <th>المحتوى الحقيقي جوه التسجيل</th>
        <th>حالته في كويز الإثنين (<span dir="ltr">Ch 3 &amp; 4</span>)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong dir="ltr">patho lec 3.aac</strong> (<span dir="ltr">71.8m</span>)</td>
        <td><strong>Infectious Diseases 2:</strong> AIDS (HIV), Candidiasis, Amebiasis, Malaria, Toxoplasmosis + مقدمة Ch 4</td>
        <td>🔥 <strong>صميم الكويز (<span dir="ltr">Ch 3</span>)</strong> — مفرّغ بالكامل</td>
      </tr>
      <tr>
        <td><strong dir="ltr">Pathology lec 4.aac</strong> (<span dir="ltr">67.2m</span>)</td>
        <td><strong>Schistosomiasis (Bilharziasis):</strong> Worm vs Ovum, Urinary, Intestinal, Hepatic &amp; Portal HTN</td>
        <td>🔥 <strong>صميم الكويز (<span dir="ltr">Ch 4</span>)</strong> — مفرّغ بالكامل</td>
      </tr>
      <tr>
        <td><strong dir="ltr">pathology 5.aac</strong> (<span dir="ltr">40.0m</span>)</td>
        <td><strong>Syphilis:</strong> Acquired (Primary, Secondary, Tertiary) &amp; Congenital + تلخيص 4 أمراض Granulomatous</td>
        <td>🔥 <strong>صميم الكويز (<span dir="ltr">Ch 4</span>)</strong> — مفرّغ بالكامل</td>
      </tr>
      <tr>
        <td><strong dir="ltr">pathology 6.aac</strong> (<span dir="ltr">53.6m</span>)</td>
        <td><strong>Neoplasia / Tumors (Chapter 5)</strong></td>
        <td>⛔ <strong>بره الكويز</strong> (للميد/الفاينال فقط)</td>
      </tr>
      <tr>
        <td><strong dir="ltr">pathology 7.aac</strong> (<span dir="ltr">53.3m</span>)</td>
        <td><strong>Musculoskeletal System</strong> (Bone &amp; Joint) + تأكيد نظام الكويز الريتن</td>
        <td>⛔ <strong>بره الكويز</strong> (للميد/الفاينال فقط)</td>
      </tr>
      <tr>
        <td>⚠️ <strong>غير مرفوع في الملفات</strong></td>
        <td><strong>Infectious Diseases 1</strong> + <strong>TB (1 &amp; 2) &amp; Leprosy</strong></td>
        <td>🔮 <strong>مغطّى بالتوقع القياسي</strong> (الدكتورة بدأت <code>lec 4</code> بـ: "اتكلمنا المرة اللي فاتت عن TB و Leprosy")</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="summary-box">
  <h3>2) تكتيك الإجابة في اللجنة (كلام الدكتورة في lec 3 و lec 7)</h3>
  <ul>
    <li><strong>ورقة وقلم جاهزين من البيت:</strong> الدكتورة هتقول السؤال شفهي أو تعرضه على الشاشة، وتكتب عليه فوراً: <strong>الاسم بالكامل + الكلية (العلاج الطبيعي) + رقمك في الكشف</strong> (أنت رقم <span dir="ltr">2</span> في الكشف ← غالباً <strong>Shift 1</strong>).</li>
    <li><strong>ممنوع تكتب سطر شرح:</strong> الدكتورة أكدت بالنص: <em>"سؤال Enumerate بسيط، نقط بس من غير شرح ولا تفاصيل"</em>. المصحح بيدوّر على الكلمات المفتاحية الإنجليزية (<strong>Keywords</strong>) مرقّمة <span dir="ltr">1, 2, 3...</span></li>
    <li><strong>قاعدة الشيفتين:</strong> كل شيفت له سؤال مختلف (مثلاً شيفت ياخد نقطة من <code>Ch 3</code> والتاني من <code>Ch 4</code>، أو واحد Urinary/Amebiasis والتاني Intestinal/Syphilis). لازم تقفل الاتنين.</li>
  </ul>
</div>

<div class="summary-box">
  <h3>3) الجداول الذهبية للمراجعة في آخر 10 دقايق</h3>
  <table>
    <thead>
      <tr>
        <th>الموضوع</th>
        <th>أهم أسئلة Enumerate المرشحة</th>
        <th>الكلمات الإلزامية في الورقة</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>AIDS / HIV</strong> (<code>lec 3</code>)</td>
        <td>Modes of transmission (3) · Pathological manifestations (4)</td>
        <td>HTLV RNA, CD4 T-helper · Sexual, IV (blood/needles/transplant), Maternal · Opportunistic, Non-Hodgkin B-cell lymphoma &amp; Kaposi sarcoma, CNS (AIDS dementia), Generalized LN</td>
      </tr>
      <tr>
        <td><strong>Candidiasis</strong> (<code>lec 3</code>)</td>
        <td>Predisposing factors · 4 Clinical/Pathological forms</td>
        <td>Oral thrush, Candida vaginitis (curdy white), Cutaneous (intertriginous + Paronychia), Systemic (endogenous or exogenous iatrogenic cannula/catheter)</td>
      </tr>
      <tr>
        <td><strong>Amebiasis</strong> (<code>lec 3</code>)</td>
        <td>Colon protection · 6 Complications of colitis · Liver abscess</td>
        <td>Mature cyst · Strat. sq. / HCl / Bile · Ameboma (mimics CA), Stricture, 2ry bacterial, Perforation/peritonitis (fatal), Rectal prolapse, Liver abscess (upper right lobe, chocolate/anchovy sauce)</td>
      </tr>
      <tr>
        <td><strong>Malaria &amp; Toxo</strong> (<code>lec 3</code>)</td>
        <td>4 Species · Malignant malaria · 2 Forms of Toxoplasma</td>
        <td>P. vivax, P. falciparum (Blackwater fever, brain microhemorrhage/microinfarct), P. ovale, P. malariae · Female Anopheles · Congenital (abortion) vs Acquired (oocyst, cervical LN, hepatosplenomegaly, microgranulomas)</td>
      </tr>
      <tr>
        <td><strong>Bilharziasis</strong> (<code>lec 4</code>)</td>
        <td>Worm vs Ovum · Urinary (5+6) · Intestinal · Portal HTN</td>
        <td>Swimmer's itch · Living worm coat vs Dead verminous pneumonia · Living ovum granuloma (Bilharzioma) vs Dead calcification · Urinary: posterior wall/trigone, lamina propria, sandy patches, SCC + AdenoCA, lung · Intestinal: rectosigmoid, submucosa, polyps, closed bilharziasis (rectal snip), NO CA, liver -> Portal HTN (splenomegaly, ascites, esophageal varices, piles, caput medusae)</td>
      </tr>
      <tr>
        <td><strong>Syphilis</strong> (<code>lec 5</code>)</td>
        <td>Acquired 3 stages · Congenital 4 outcomes (Early vs Late)</td>
        <td>Treponema pallidum · 1ry: Chancre (no scar) · 2ry: Skin (rash M/P/P, alopecia, condyloma lata, leukoderma), Mucous (patches, snail-track ulcers), Generalized painless LN · 3ry: Gumma vs diffuse CVS/CNS · Congenital: Abortion, Stillbirth, Early (&lt;2y: rhagades, pneumonia alba, cirrhosis, epiphysitis), Late (&gt;2y: saddle nose, Hutchinson's triad, perforated palate, sabre tibia, Clutton's joints)</td>
      </tr>
      <tr>
        <td><strong>Missing Audio Safety Net</strong></td>
        <td>Infectious 1 (Blood spread, Toxins) · TB (Primary, Spread, Miliary) · Leprosy</td>
        <td>Bacteremia/Septicemia/Toxemia/Pyemia/Sapremia · Exotoxin vs Endotoxin · Primary complex (Ghon's focus + lymphangitis + hilar LN) · Tuberculoid vs Lepromatous (Virchow foam cells)</td>
      </tr>
    </tbody>
  </table>
</div>
""",
    ),
    (
        'sum-ch3',
        '🦠 Ch 3: Infectious Diseases',
        'Ch 3 الخلاصة',
        '🦠',
        'الجزء الأول (lec 3 المفرّغ بالكامل) + الجزء الثاني (توقع Infectious 1 المفقود)',
        """
<div class="summary-box">
  <h3>الجزء الأول — من ريكورد الدكتورة فعلياً (<span dir="ltr">patho lec 3.aac</span>)</h3>
  <p><strong>1) AIDS (Acquired Immunodeficiency Syndrome):</strong></p>
  <ul>
    <li><strong>Causative virus:</strong> RNA virus (HIV), belongs to <strong>HTLV</strong> family (Human T-cell Leukemia/Lymphoma Virus).</li>
    <li><strong>Target cell:</strong> Selective destruction of <strong>CD4 T-helper cells</strong> (which are essential for function of macrophages, B-lymphocytes &amp; whole immune system).</li>
    <li><strong>Modes of transmission (<span dir="ltr">3</span>):</strong> (1) <strong>Sexual transmission</strong> (especially homosexuals), (2) <strong>Intravenous route</strong> (blood transfusion, contaminated needles — drug abusers, organ transplantation), (3) <strong>Maternal transmission</strong> (transplacental + breast milk).</li>
    <li><strong>Pathological manifestations (<span dir="ltr">4</span>):</strong> (1) <strong>Opportunistic infections</strong> (bacterial e.g. TB; fungal e.g. Candidiasis; viral e.g. Herpes simplex), (2) <strong>Malignant tumors</strong> (<strong>Non-Hodgkin B-cell lymphoma</strong> &amp; <strong>Kaposi sarcoma</strong> [vascular tumor]), (3) <strong>CNS pathology</strong> (meningitis, peripheral neuropathy, progressive encephalopathy / <strong>AIDS dementia complex</strong>), (4) <strong>Generalized lymphadenopathy</strong>.</li>
  </ul>

  <p><strong>2) Candidiasis / Moniliasis (*Candida albicans* — Fungal):</strong></p>
  <ul>
    <li><strong>Predisposing conditions (impaired immunity):</strong> Congenital (defective neutrophil function), drugs (corticosteroids, chemotherapy), pregnancy, obesity, diabetes mellitus, chronic debilitating diseases.</li>
    <li><strong>Pathological / Clinical forms (<span dir="ltr">4</span>):</strong>
      <br>1. <strong>Oral thrush:</strong> Commonest mucocutaneous form (white patches on tongue, mouth &amp; pharynx → coalesce into painful ulcers) — <em>endogenous</em>.
      <br>2. <strong>Candida vaginitis:</strong> Curdy white vaginal discharge + severe itching — <em>endogenous</em>.
      <br>3. <strong>Cutaneous candidiasis:</strong> Moist skin in <strong>intertriginous areas</strong> (skin-on-skin: between fingers, between toes, under/between breasts, axilla, groin) + nail fold inflammation (<strong>Paronychia</strong> — brittle discolored nails) — <em>endogenous</em>.
      <br>4. <strong>Systemic candidiasis:</strong> Terminal event affecting multiple organs in severely immunocompromised patients — <em>endogenous or exogenous iatrogenic</em> (contaminated IV cannula or urinary catheterization).</li>
  </ul>

  <p><strong>3) Amebiasis (*Entamoeba histolytica* — "histolytica = tissue lysis"):</strong></p>
  <ul>
    <li><strong>Mode of infection:</strong> Ingestion of <strong>mature amebic cyst</strong> (infective stage) in contaminated food/water (food handlers, poor sanitation).</li>
    <li><strong>Why colon only?</strong> Mouth/esophagus protected by <strong>stratified squamous epithelium</strong>; stomach protected by <strong>HCl</strong>; small intestine protected by <strong>bile</strong> → colon gets <strong>Amebic colitis</strong> (amebic ulcers).</li>
    <li><strong>Complications of Amebic colitis (<span dir="ltr">6</span>):</strong> (1) <strong>Ameboma</strong> (tumor-like inflammatory mass, <em>misdiagnosed clinically as carcinoma</em> — biopsy distinguishes it), (2) <strong>Fibrosis &amp; stricture → intestinal obstruction</strong>, (3) <strong>Secondary bacterial infection</strong>, (4) <strong>Perforation &amp; peritonitis</strong> (<em>fatal complication</em>), (5) <strong>Rectal prolapse</strong> (from dysentery + straining/tenesmus), (6) <strong>Portal venous spread → Amebic liver abscess</strong> (commonest site: <strong>upper right lobe</strong>; filled with <strong>chocolate-colored / anchovy sauce</strong> necrotic material; enlarged tender liver; complicates by secondary bacterial infection, rupture, direct/distant spread).</li>
  </ul>

  <p><strong>4) Malaria (*Plasmodium*) &amp; 5) Toxoplasmosis (*Toxoplasma gondii*):</strong></p>
  <ul>
    <li><strong>Malaria — <span dir="ltr">4</span> species:</strong> <em>P. vivax</em>, <em>P. falciparum</em> (<strong>most dangerous</strong>), <em>P. ovale</em>, <em>P. malariae</em>. Vector: bite of <strong>female <em>Anopheles</em> mosquito</strong>. Pathology: RBC destruction → <strong>anemia</strong>; <strong>malaria pigment</strong> → <strong>hepatomegaly, splenomegaly, lymphadenopathy</strong>. <em>P. falciparum</em> causes <strong>Malignant malaria / Blackwater fever</strong> (renal pathology → <strong>black urine</strong>; brain → <strong>microhemorrhage &amp; microinfarcts</strong>).</li>
    <li><strong>Toxoplasmosis ("مرض القطط") — <span dir="ltr">2</span> forms:</strong> <strong>Congenital</strong> (transplacental → <strong>repeated abortion</strong>) &amp; <strong>Acquired</strong> (ingestion of <strong>oocyst</strong> via undercooked meat or cat stool). Pathology: <strong>Lymphadenopathy (especially cervical)</strong>, <strong>hepatosplenomegaly</strong>, <strong>microgranulomas</strong>. Diagnosis: Serology + <strong>Giemsa stain</strong>.</li>
  </ul>
</div>

<div class="summary-box">
  <h3>الجزء الثاني — توقع الجزء المفقود (<span dir="ltr">Infectious Diseases 1</span> — غير مرفوع أوديو)</h3>
  <p>لو شيفت خد سؤال من المحاضرة الأولى، الأسئلة الكلاسيكية في المنهج المصري هي:</p>
  <ul>
    <li><strong>Portals of entry (<span dir="ltr">5</span>):</strong> Respiratory (inhalation), GIT (ingestion), Skin/mucous breaks, Genitourinary/sexual, Parenteral/vector/transplacental.</li>
    <li><strong>Host defense barriers:</strong> Mechanical (intact skin, mucociliary escalator), Chemical (stomach HCl, lysozyme, bile), Normal flora, Immune response (phagocytes, antibodies, T-cells).</li>
    <li><strong>Routes of spread (<span dir="ltr">5</span>):</strong> Direct extension, Lymphatics, Bloodstream, Natural passages (bronchi/ureters), Perineural (e.g. rabies).</li>
    <li><strong>Blood-borne bacterial syndromes (<span dir="ltr">5</span>):</strong>
      <br>• <strong>Bacteremia:</strong> Transient bacteria in blood without multiplication or toxemia.
      <br>• <strong>Septicemia:</strong> Active multiplication of virulent bacteria + toxins in blood → severe systemic shock, DIC, splenic swelling.
      <br>• <strong>Toxemia:</strong> Circulating bacterial toxins in blood without bacteria themselves (e.g. Diphtheria, Tetanus).
      <br>• <strong>Pyemia:</strong> Septic emboli from a focus (thrombophlebitis / infective endocarditis) → multiple <strong>pyemic abscesses</strong> (lungs, liver, brain, kidneys).
      <br>• <strong>Sapremia:</strong> Absorption of toxic putrefactive products by saprophytic bacteria acting on necrotic tissue.</li>
    <li><strong>Exotoxins vs Endotoxins:</strong> Exotoxins = secreted proteins from Gram (+), heat-labile, highly antigenic/toxoids, specific action; Endotoxins = LPS cell wall of Gram (−), heat-stable, poorly antigenic, non-specific (fever, shock, DIC).</li>
  </ul>
</div>
""",
    ),
    (
        'sum-tb',
        '🫁 Ch 4: TB & Leprosy (توقع)',
        'TB & Leprosy',
        '🫁',
        'توقع المنهج القياسي — غير مرفوع في أوديوهات Telegram Desktop (مؤكدة الشرح قبل lec 4)',
        """
<div class="summary-box">
  <h3>1) Chronic Specific (Granulomatous) Inflammation — Overview</h3>
  <p>في نهاية <span dir="ltr">pathology 5.aac</span> وبداية <span dir="ltr">Pathology lec 4.aac</span> الدكتورة لخصت إن الـ <strong>Granulomatous diseases</strong> في الشابتر أربعة أمراض: <strong>Tuberculosis, Leprosy, Bilharziasis (Schistosomiasis), Syphilis</strong>.</p>
  <ul>
    <li><strong>Granuloma definition:</strong> Focal aggregation of activated macrophages (<strong>epithelioid cells</strong>), <strong>multinucleated giant cells</strong> (Langhans or foreign body), lymphocytes, plasma cells &amp; fibroblasts.</li>
    <li><strong>Classification of Granulomas:</strong>
      <br>1. <strong>Infective (Specific):</strong> Bacterial (TB, Leprosy, Syphilis, Rhinoscleroma), Parasitic (Bilharziasis), Fungal (Actinomycosis, Histoplasmosis).
      <br>2. <strong>Non-infective:</strong> Immune (Sarcoidosis, Crohn disease) &amp; Foreign-body (suture, talc, silica, urate crystals).</li>
  </ul>
</div>

<div class="summary-box">
  <h3>2) Tuberculosis (<em>Mycobacterium tuberculosis</em> — Acid-fast bacilli)</h3>
  <ul>
    <li><strong>Routes of infection:</strong> Inhalation (pulmonary — commonest), Ingestion (milk/bovine TB → intestinal/tonsillar), Inoculation (skin), Congenital (rare).</li>
    <li><strong>Components of Primary TB Complex (Ghon's Complex — lung):</strong> (1) <strong>Ghon focus</strong> (subpleural caseating lesion at lower upper / upper lower lobe), (2) <strong>Tuberculous lymphangitis</strong>, (3) <strong>Caseating hilar lymphadenitis</strong>.</li>
    <li><strong>Fates of Primary TB:</strong> Healing by <strong>fibrosis &amp; dystrophic calcification</strong> (commonest) OR Progression to <strong>progressive primary TB</strong>, tuberculous bronchopneumonia, cavitation, pleural effusion, or <strong>miliary TB</strong>.</li>
    <li><strong>Routes of spread of TB (<span dir="ltr">4</span>):</strong> (1) Direct extension, (2) Lymphatic spread, (3) Blood spread (<strong>Miliary TB</strong> → lung, liver, spleen, kidneys, meninges, bone/Pott's disease), (4) Natural passages (bronchi, GIT).</li>
    <li><strong>Complications of Secondary (Fibrocaseous) Pulmonary TB:</strong> Hemoptysis (Rasmussen aneurysm rupture), Pneumothorax / Empyema / Bronchopleural fistula, Bronchiectasis, Miliary spread, Cor pulmonale, Secondary amyloidosis.</li>
  </ul>
</div>

<div class="summary-box">
  <h3>3) Leprosy / Hansen Disease (<em>Mycobacterium leprae</em>)</h3>
  <p>ثبت في أول <span dir="ltr">Pathology lec 4.aac</span> إن الدكتورة شرحت <strong>Leprosy</strong> مع الـ TB في المحاضرة السابقة:</p>
  <table>
    <thead>
      <tr>
        <th>المقارنة</th>
        <th>Tuberculoid Leprosy (TT)</th>
        <th>Lepromatous Leprosy (LL)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>المناعة (CMI)</strong></td>
        <td>قوية (Strong cell-mediated immunity)</td>
        <td>ضعيفة جداً (Poor CMI — progressive)</td>
      </tr>
      <tr>
        <td><strong>الميكروسكوب</strong></td>
        <td>Well-formed epithelioid granuloma + Langhans giant cells, <strong>few bacilli</strong></td>
        <td>Diffuse foamy macrophages (<strong>Virchow / Lepra cells</strong>) packed with <strong>numerous bacilli (Globi)</strong></td>
      </tr>
      <tr>
        <td><strong>الأعراض والآفات</strong></td>
        <td>Few well-defined hypopigmented anesthetic patches + early thickened peripheral nerves</td>
        <td>Multiple symmetrical nodules → <strong>Leonine facies</strong> (وجه الأسد) + madarosis + saddle nose + late glove-and-stocking anesthesia</td>
      </tr>
      <tr>
        <td><strong>Lepromin Test</strong></td>
        <td>Positive (<span dir="ltr">+ve</span>)</td>
        <td>Negative (<span dir="ltr">−ve</span>)</td>
      </tr>
    </tbody>
  </table>
  <p><strong>Complications of Leprosy:</strong> Peripheral nerve destruction → trophic ulcers &amp; auto-amputation of digits, blindness (corneal/uveal involvement), saddle nose &amp; palatal perforation, testicular atrophy → sterility/gynecomastia, secondary amyloidosis.</p>
</div>
""",
    ),
    (
        'sum-schisto',
        '🪱 Ch 4: Schistosomiasis',
        'Schistosomiasis',
        '🪱',
        'مفرّغ 100% من ريكورد الدكتورة (Pathology lec 4.aac)',
        """
<div class="summary-box">
  <h3>1) أساسيات وردود فعل الجسم (<span dir="ltr">Pathology lec 4.aac</span>)</h3>
  <ul>
    <li><strong>Species in Egypt (<span dir="ltr">2</span>):</strong> <em>Schistosoma haematobium</em> (urinary tract) &amp; <em>Schistosoma mansoni</em> (GIT / colon).</li>
    <li><strong>Stages causing lesions in human (<span dir="ltr">3</span>):</strong> (1) <strong>Cercaria</strong> (infective stage, penetrates skin in stagnant water → <strong>Swimmer's itch</strong>: acute allergic dermatitis with red itchy papules &amp; eosinophils), (2) <strong>Adult worm</strong> (inside veins), (3) <strong>Ova</strong> (bear spine → trauma &amp; hemorrhage).</li>
    <li><strong>سؤال أكدت عليه الدكتورة — الفرق بين Living/Dead Worm و Living/Dead Ovum:</strong>
      <br>• <strong>Living worm:</strong> NO inflammatory reaction (wears a <strong>protective coat</strong> of host antigens); consumes RBCs → <strong>bilharzial pigment</strong> → hepatosplenomegaly &amp; lymphadenopathy.
      <br>• <strong>Dead worm:</strong> Loses protective coat → severe acute necrotizing inflammatory reaction (e.g., in lung = <strong>verminous pneumonia</strong>).
      <br>• <strong>Living ovum:</strong> Triggers <strong>chronic granulomatous inflammation (Bilharzial granuloma)</strong> = central ovum + macrophages (<strong>epithelioid cells</strong>) + lymphocytes + plasma cells + <strong>abundant eosinophils</strong> + giant cells (coalesced granulomas = <strong>Bilharzioma</strong>).
      <br>• <strong>Dead ovum:</strong> Undergoes <strong>dystrophic calcification</strong> (no active granuloma).</li>
  </ul>
</div>

<div class="summary-box">
  <h3>2) مقارنة الشاملة: Urinary vs Intestinal Bilharziasis (كلام الدكتورة بالنص)</h3>
  <table>
    <thead>
      <tr>
        <th>وجه المقارنة</th>
        <th>Urinary (<span dir="ltr">S. haematobium</span>) — Cystitis</th>
        <th>Intestinal (<span dir="ltr">S. mansoni</span>) — Colitis</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Anatomical site</strong></td>
        <td><strong>Posterior wall &amp; trigone</strong> of urinary bladder</td>
        <td><strong>Rectosigmoid</strong> colon (commonest)</td>
      </tr>
      <tr>
        <td><strong>Histological layer</strong></td>
        <td><strong>Lamina propria</strong> (most vascular), less commonly muscularis</td>
        <td><strong>Submucosa</strong> (most vascular), less commonly muscularis/serosa</td>
      </tr>
      <tr>
        <td><strong>Pathological lesions</strong></td>
        <td>1. Early (congestion, edema, petechiae)<br>2. <strong>Sandy patches</strong> (more common in urinary)<br>3. Bilharzial ulcers (+ terminal hematuria)<br>4. Bilharzial polyps (less common)<br>5. Fibrosis &amp; urothelial changes (squamous metaplasia)</td>
        <td>1. Early (congestion, edema, petechiae)<br>2. Sandy patches (less common)<br>3. <strong>Bilharzial polyps</strong> (<strong>most common lesion</strong> in colon)<br>4. Bilharzial ulcers<br>5. <strong>Bilharzioma</strong> (<strong>mimics cancer clinically</strong>)<br>6. Fibrosis → <strong>Closed intestinal bilharziasis</strong> (diagnose by <strong>rectal snip</strong>)</td>
      </tr>
      <tr>
        <td><strong>Complications</strong></td>
        <td>1. Anemia<br>2. Stone formation<br>3. Secondary bacterial infection<br>4. Fistula (vesico-vaginal / vesico-rectal)<br>5. Bladder neck obstruction → hydronephrosis → <strong>renal failure</strong><br>6. <strong>Carcinoma of bladder</strong> (<strong>Squamous cell CA &amp; Adenocarcinoma</strong> — most serious!) + Spread via systemic circulation → <strong>Lung</strong></td>
        <td>1. Anemia<br>2. Bilharzial dysentery (2nd cause after amebiasis)<br>3. Pericolitis<br>4. Stricture &amp; intestinal obstruction (fibrosis / polyps)<br>5. Spread via portal circulation → <strong>Liver</strong><br>⚠️ <strong>مهم جداً: NO definite relation</strong> to colorectal carcinoma!</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="summary-box">
  <h3>3) Bilharzial Hepatic Fibrosis, Portal HTN &amp; Diagnosis</h3>
  <ul>
    <li><strong>Pathogenesis:</strong> Ova from colon travel via portal circulation → deposited in <strong>portal tracts</strong> of liver → granulomas → heal by <strong>fibrosis</strong> → compresses portal vein radicles → <strong>Portal hypertension</strong>.</li>
    <li><strong>Consequences of Portal Hypertension (<span dir="ltr">4</span>):</strong> (1) <strong>Splenomegaly</strong> (bilharzial/congestive), (2) <strong>Ascites</strong>, (3) <strong>Opening of portosystemic anastomoses (<span dir="ltr">3</span> sites):</strong> <strong>Esophageal varices</strong> (hematemesis &amp; melena), <strong>Piles</strong> (bleeding per rectum), <strong>Caput medusae</strong> (dilated veins around umbilicus), (4) Portal vein thrombosis.</li>
    <li><strong>Methods of Diagnosis (<span dir="ltr">3</span>):</strong> Urine / Stool analysis, <strong>Rectal snip</strong> (for closed intestinal bilharziasis), Serological tests.</li>
  </ul>
</div>
""",
    ),
    (
        'sum-syph',
        '🧬 Ch 4: Syphilis (من ريكورد lec 5)',
        'Syphilis',
        '🧬',
        'مفرّغ 100% من ريكورد الدكتورة (pathology 5.aac)',
        """
<div class="summary-box">
  <h3>1) الميكروب وطرق العدوى (<span dir="ltr">pathology 5.aac</span>)</h3>
  <ul>
    <li><strong>Definition:</strong> Chronic specific granulomatous venereal (<strong>STD</strong>) disease caused by spirochete <strong><em>Treponema pallidum</em></strong> (spiral bacteria).</li>
    <li><strong>Modes of transmission:</strong>
      <br>• <strong>Acquired (<span dir="ltr">3</span>):</strong> (1) <strong>Sexual intercourse</strong> (commonest), (2) Intimate person-to-person contact, (3) Infected blood transfusion.
      <br>• <strong>Congenital (<span dir="ltr">1</span>):</strong> Materno-fetal (<strong>transplacental</strong>) transmission <strong>after the <span dir="ltr">4</span>th month</strong> of gestation (once placenta is formed).</li>
  </ul>
</div>

<div class="summary-box">
  <h3>2) المراحل الثلاثة للـ Acquired Syphilis (بالتفصيل المذكور في المحاضرة)</h3>
  <table>
    <thead>
      <tr>
        <th>المرحلة والتوقيت</th>
        <th>الأنسجة المصابة والآفات (Pathological Lesions)</th>
        <th>ملاحظات ومصايد مهمة</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Primary Syphilis</strong><br>(<span dir="ltr">2–4 weeks</span>)</td>
        <td>• <strong>Syphilitic Chancre</strong> (genital or extragenital e.g. lip, tongue, finger): starts as red papule → central painless ulcer<br>• <strong>Regional lymphadenitis</strong></td>
        <td>Heals spontaneously <strong>without scarring</strong> even if untreated</td>
      </tr>
      <tr>
        <td><strong>2. Secondary Syphilis</strong><br>(<span dir="ltr">2–3 months</span>)</td>
        <td><strong>3 Anatomical Sites:</strong><br>1. <strong>Skin (<span dir="ltr">4</span> lesions):</strong> Generalized skin rash (<strong>macules, papules, pustules</strong>), <strong>Alopecia</strong>, <strong>Condyloma lata</strong> (moist flat anogenital plaques), <strong>Leukoderma</strong> (large white patches)<br>2. <strong>Mucous membranes (<span dir="ltr">2</span>):</strong> <strong>Mucous patches</strong> + <strong>Snail-track ulcers</strong><br>3. <strong>Lymph nodes:</strong> <strong>Generalized painless lymphadenopathy</strong></td>
        <td>Highly infective systemic stage</td>
      </tr>
      <tr>
        <td><strong>3. Tertiary Syphilis</strong><br>(after years)</td>
        <td>1. <strong>Localized — Syphilitic Gumma:</strong> Rubbery necrotic mass + ulceration (affecting liver, testis, bone, palate, brain)<br>2. <strong>Diffuse syphilitic reaction:</strong> Affecting <strong>Cardiovascular system (CVS)</strong> &amp; <strong>Nervous system (CNS)</strong></td>
        <td>Endarteritis obliterans + plasma cells/lymphocytes around vessels</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="summary-box">
  <h3>3) Congenital Syphilis — 4 Outcomes &amp; Signs (<span dir="ltr">pathology 5.aac</span>)</h3>
  <ul>
    <li><strong>4 Possible Outcomes:</strong> (1) <strong>Abortion</strong>, (2) <strong>Stillbirth</strong>, (3) <strong>Early congenital syphilis (<span dir="ltr">&lt; 2 years</span>)</strong>, (4) <strong>Late congenital syphilis (<span dir="ltr">&gt; 2 years</span>)</strong>.</li>
    <li><strong>Early Congenital (<span dir="ltr">&lt; 2 yrs</span>):</strong> Resembles secondary acquired (skin rash, condyloma lata, mucous patches, painless generalized lymphadenopathy — <em>NO alopecia or leukoderma</em>) <strong>PLUS <span dir="ltr">4</span> characteristic lesions:</strong> <strong>Syphilitic rhagades</strong> (radiating fissured scars at mouth/ear angles), <strong>Pneumonia alba</strong>, <strong>Syphilitic liver cirrhosis</strong>, <strong>Syphilitic epiphysitis</strong>.</li>
    <li><strong>Late Congenital (<span dir="ltr">&gt; 2 yrs</span>) — <span dir="ltr">7</span> classic stigmata:</strong>
      <br>1. <strong>Saddle-shaped nose</strong>
      <br>2. <strong>Hutchinson's teeth</strong> (notched widely spaced upper central incisors + peg-shaped permanent teeth)
      <br>3. <strong>Perforation of palate</strong> (gumma)
      <br>4. <strong>Interstitial keratitis → corneal opacity</strong>
      <br>5. <strong><span dir="ltr">8</span>th cranial nerve deafness</strong> <em>(Hutchinson's triad = Teeth + Interstitial keratitis + Nerve deafness)</em>
      <br>6. <strong>Sabre (Sword) tibia</strong> (anterior/lateral bowing of tibia)
      <br>7. <strong>Clutton's joints</strong> (swollen painless joints with abnormally wide range of motion due to ligament destruction)</li>
  </ul>
</div>
""",
    ),
]


QUESTION_TABS = [
    (
        'q-top',
        '🔥 توب التوقعات — الأقرب لورقة بكرة',
        'توب التوقعات',
        '🔥',
        'أهم الأسئلة المرشحة للشيفتين (أغلبها من كلام الدكتورة المباشر في lec 3/4/5 + أهم أسئلة الجزء المفقود Infectious 1 & TB/Leprosy)',
        [
            (
                'Enumerate the modes of transmission and pathological manifestations of AIDS (HIV).',
                '🎙️ من ريكورد الدكتورة (lec 3) · مرشح بقوة',
                [
                    '<strong>Modes of transmission (<span dir="ltr">3</span>):</strong>',
                    '1. <strong>Sexual transmission</strong> (especially homosexuals).',
                    '2. <strong>Intravenous route:</strong> blood transfusion, contaminated needles (drug abusers), and organ transplantation.',
                    '3. <strong>Maternal transmission:</strong> transplacental and breast milk.',
                    '<strong>Pathological manifestations (<span dir="ltr">4</span>):</strong>',
                    '1. <strong>Opportunistic infections:</strong> bacterial (TB), fungal (Candidiasis), viral (Herpes simplex).',
                    '2. <strong>Malignant tumors:</strong> Non-Hodgkin B-cell lymphoma &amp; Kaposi sarcoma.',
                    '3. <strong>CNS pathology:</strong> meningitis, peripheral neuropathy, and AIDS dementia complex (progressive encephalopathy).',
                    '4. <strong>Generalized lymphadenopathy.</strong>',
                ],
                'Transmission = S-I-M (Sexual, IV, Maternal) | Pathology = 4 O-M-C-G (Opportunistic, Malignancy [NHL + Kaposi], CNS dementia, Generalized LN).',
            ),
            (
                'Enumerate the pathological / clinical forms of Candidiasis (Moniliasis).',
                '🎙️ من ريكورد الدكتورة (lec 3) · مرشح بقوة',
                [
                    '1. <strong>Oral thrush:</strong> white patches on tongue, mouth &amp; pharynx → coalesce into painful ulcers (<em>commonest mucocutaneous, endogenous</em>).',
                    '2. <strong>Candida vaginitis:</strong> curdy white vaginal discharge + severe itching (<em>endogenous</em>).',
                    '3. <strong>Cutaneous candidiasis:</strong> affects <strong>intertriginous areas</strong> (between fingers/toes, under/between breasts, axilla, groin) and nails (<strong>Paronychia</strong> — brittle discolored nails) (<em>endogenous</em>).',
                    '4. <strong>Systemic candidiasis:</strong> terminal multi-organ involvement in severely impaired immunity (<em>endogenous or exogenous iatrogenic</em> via contaminated IV cannula or urinary catheter).',
                ],
                '4 Forms = Mouth (Oral thrush) + Vagina (curdy discharge) + Skin/Nails (Intertriginous + Paronychia) + Systemic (cannula/catheter iatrogenic).',
            ),
            (
                'Enumerate the complications of Amebic colitis (Amebiasis).',
                '🎙️ من ريكورد الدكتورة (lec 3) · مرشح بقوة',
                [
                    '1. <strong>Ameboma:</strong> tumor-like inflammatory mass in colon (<em>misdiagnosed clinically as carcinoma</em>).',
                    '2. <strong>Fibrosis and stricture → intestinal obstruction.</strong>',
                    '3. <strong>Secondary bacterial infection.</strong>',
                    '4. <strong>Perforation and peritonitis</strong> (<em>fatal complication</em>).',
                    '5. <strong>Rectal prolapse</strong> (due to dysentery and straining/tenesmus).',
                    '6. <strong>Spread via portal circulation → Amebic liver abscess</strong> (commonest site: upper right lobe; chocolate / anchovy-sauce necrotic material).',
                ],
                '6 A-F-S-P-R-L: Ameboma, Fibrosis/obstruction, 2ry bacterial, Perforation/peritonitis, Rectal prolapse, Liver abscess (upper right lobe, anchovy sauce).',
            ),
            (
                'Enumerate the four species of Malaria (Plasmodium) and main pathological manifestations (including Malignant malaria).',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Four species:</strong> (1) <em>Plasmodium vivax</em>, (2) <em>Plasmodium falciparum</em> (<strong>most dangerous</strong>), (3) <em>Plasmodium ovale</em>, (4) <em>Plasmodium malariae</em>.',
                    '<strong>General pathological effects:</strong>',
                    '1. RBC invasion and destruction → <strong>anemia</strong>.',
                    '2. Release of <strong>malaria pigment</strong> → <strong>hepatomegaly, splenomegaly, and lymphadenopathy</strong>.',
                    '<strong>Malignant malaria (<em>P. falciparum</em>) — <span dir="ltr">2</span> serious complications:</strong>',
                    '1. <strong>Blackwater fever:</strong> kidney pathology causing dark/<strong>black urine</strong>.',
                    '2. <strong>Cerebral/brain lesions:</strong> <strong>microhemorrhage and microinfarcts</strong>.',
                ],
                '4 Species = V-F-O-M (Falciparum = Fatal: Blackwater fever in kidney + microhemorrhage/microinfarcts in brain).',
            ),
            (
                'Enumerate the forms and pathological lesions of Toxoplasmosis.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Two forms (<span dir="ltr">2</span>):</strong>',
                    '1. <strong>Congenital toxoplasmosis:</strong> transplacental transmission → leads to <strong>repeated abortion</strong>.',
                    '2. <strong>Acquired toxoplasmosis:</strong> ingestion of <strong>oocyst</strong> via undercooked meat or cat stool.',
                    '<strong>Main pathological findings:</strong>',
                    '1. <strong>Lymphadenopathy</strong> (especially <strong>cervical</strong> lymph nodes).',
                    '2. <strong>Hepatosplenomegaly.</strong>',
                    '3. <strong>Microgranulomas</strong> in tissues.',
                ],
                '2 Forms: Congenital (repeated abortion) + Acquired (oocyst → Cervical LN + Hepatosplenomegaly + Microgranulomas).',
            ),
            (
                'Enumerate the four Chronic Specific (Granulomatous) diseases and compare host tissue reaction to Living/Dead Bilharzial Worm vs Ovum.',
                '🎙️ من ريكورد الدكتورة (lec 4 & lec 5) · أكدت عليه الدكتورة',
                [
                    '<strong>Four Granulomatous diseases (<span dir="ltr">4</span>):</strong> Tuberculosis (TB), Leprosy, Bilharziasis (Schistosomiasis), and Syphilis.',
                    '<strong>Tissue reaction in Bilharziasis (<span dir="ltr">4</span>):</strong>',
                    '1. <strong>Living adult worm:</strong> NO inflammatory reaction (protected by <strong>coat of host antigens</strong>); consumes RBCs → <strong>bilharzial pigment</strong> → hepatosplenomegaly &amp; lymphadenopathy.',
                    '2. <strong>Dead adult worm:</strong> loses coat → severe acute necrotizing reaction (in lung = <strong>verminous pneumonia</strong>).',
                    '3. <strong>Living ovum:</strong> chronic granulomatous reaction (<strong>Bilharzial granuloma</strong> = central ovum + epithelioid cells + lymphocytes + plasma cells + abundant eosinophils + giant cells → aggregates form <strong>Bilharzioma</strong>).',
                    '4. <strong>Dead ovum:</strong> <strong>dystrophic calcification</strong>.',
                ],
                'Living Worm = Coat (No rxn) | Dead Worm = Verminous pneumonia | Living Ovum = Granuloma/Bilharzioma | Dead Ovum = Calcification.',
            ),
            (
                'Enumerate the pathological lesions and complications of Urinary Bilharziasis (S. haematobium).',
                '🎙️ من ريكورد الدكتورة (lec 4) · مرشح بقوة',
                [
                    '<strong>Pathological lesions (<span dir="ltr">5</span>):</strong>',
                    '1. <strong>Early lesions:</strong> congestion (hyperemia), edema, petechial hemorrhage.',
                    '2. <strong>Sandy patches:</strong> dirty yellow granules of calcified ova (<em>more common in urinary bladder</em>).',
                    '3. <strong>Bilharzial ulcers</strong> (causing terminal hematuria).',
                    '4. <strong>Bilharzial polyps</strong> (finger-like projections; <em>less common than in colon</em>).',
                    '5. <strong>Fibrosis and urothelial changes</strong> (e.g. squamous metaplasia).',
                    '<strong>Complications (<span dir="ltr">6</span>):</strong>',
                    '1. Anemia · 2. Stone formation · 3. Secondary bacterial infection.',
                    '4. Fistula (vesico-vaginal / vesico-rectal).',
                    '5. Bladder neck fibrosis/obstruction → back pressure → hydronephrosis → <strong>renal failure</strong>.',
                    '6. <strong>Carcinoma of bladder</strong> (<strong>Squamous cell carcinoma &amp; Adenocarcinoma</strong> — most dangerous) + <strong>Systemic spread → Lung</strong>.',
                ],
                'Urinary (Posterior wall/Trigone · Lamina propria) = 5 Lesions (Early, Sandy, Ulcer, Polyp, Fibrosis) + 6 Complications (Anemia, Stone, Infection, Fistula, Obstruction->Renal failure, CA [SCC+Adeno] + Lung).',
            ),
            (
                'Enumerate the pathological lesions and complications of Intestinal Bilharziasis (S. mansoni).',
                '🎙️ من ريكورد الدكتورة (lec 4) · مرشح بقوة',
                [
                    '<strong>Pathological lesions:</strong> Early lesions (congestion/edema/petechiae), Sandy patches (less common), <strong>Bilharzial polyps</strong> (<strong>most common lesion in intestine</strong>), Bilharzial ulcers, <strong>Bilharzioma</strong> (<em>mistaken clinically for cancer</em>), and <strong>Fibrosis → Closed intestinal bilharziasis</strong> (diagnose by <strong>rectal snip</strong>).',
                    '<strong>Complications (<span dir="ltr">5</span>):</strong>',
                    '1. <strong>Anemia</strong>.',
                    '2. <strong>Bilharzial dysentery</strong> (2nd commonest cause in Egypt after amebiasis).',
                    '3. <strong>Pericolitis</strong>.',
                    '4. <strong>Stricture and intestinal obstruction</strong> (due to fibrosis or excessive polyps).',
                    '5. <strong>Spread via portal circulation → Liver</strong> (<em>Note: NO definite relation to colorectal carcinoma!</em>).',
                ],
                'Intestinal (Rectosigmoid · Submucosa) = Polyps commonest + Closed bilharziasis (rectal snip) | Complications = Anemia, Dysentery, Pericolitis, Obstruction, Liver (NO colon CA!).',
            ),
            (
                'Enumerate the consequences of Bilharzial Hepatic Fibrosis / Portal Hypertension.',
                '🎙️ من ريكورد الدكتورة (lec 4) · مرشح بقوة',
                [
                    '1. <strong>Splenomegaly</strong> (congestive/bilharzial).',
                    '2. <strong>Ascites.</strong>',
                    '3. <strong>Opening of portosystemic anastomoses (<span dir="ltr">3</span> sites):</strong>',
                    '   • <strong>Esophageal varices</strong> (lower esophagus → hematemesis &amp; melena).',
                    '   • <strong>Piles / Hemorrhoids</strong> (anal canal → bleeding per rectum).',
                    '   • <strong>Caput medusae</strong> (dilated veins around umbilicus).',
                    '4. <strong>Portal vein thrombosis.</strong>',
                ],
                'Portal HTN = S-A-P-T: Splenomegaly, Ascites, Portosystemic (Varices + Piles + Caput medusae), Thrombosis.',
            ),
            (
                'Enumerate the pathological lesions of Secondary Syphilis (by site) and Tertiary Syphilis.',
                '🎙️ من ريكورد الدكتورة (lec 5) · مرشح بقوة',
                [
                    '<strong>Secondary Syphilis (<span dir="ltr">3</span> sites):</strong>',
                    '1. <strong>Skin (<span dir="ltr">4</span>):</strong> Generalized skin rash (macules, papules, pustules), Alopecia, <strong>Condyloma lata</strong> (moist flat anogenital plaques), Leukoderma.',
                    '2. <strong>Mucous membranes (<span dir="ltr">2</span>):</strong> Mucous patches + <strong>Snail-track ulcers</strong>.',
                    '3. <strong>Lymph nodes:</strong> <strong>Generalized painless lymphadenopathy.</strong>',
                    '<strong>Tertiary Syphilis (<span dir="ltr">2</span> forms):</strong>',
                    '1. <strong>Localized — Syphilitic gumma:</strong> rubbery necrotic mass with ulceration (liver, testis, bone, palate, brain).',
                    '2. <strong>Diffuse syphilitic reaction:</strong> affecting <strong>Cardiovascular system (CVS)</strong> &amp; <strong>Nervous system (CNS)</strong>.',
                ],
                '2ry = Skin (Rash, Alopecia, Condyloma lata, Leukoderma) + Mucous (Patches, Snail-track) + Painless LN | 3ry = Localized Gumma + Diffuse CVS/CNS.',
            ),
            (
                'Enumerate the four outcomes of Congenital Syphilis and the late (> 2 years) stigmata (including Hutchinson’s triad).',
                '🎙️ من ريكورد الدكتورة (lec 5) · مرشح بقوة',
                [
                    '<strong>Four outcomes (<span dir="ltr">4</span>):</strong> (1) Abortion, (2) Stillbirth, (3) Early congenital (<span dir="ltr">&lt; 2 years</span>), (4) Late congenital (<span dir="ltr">&gt; 2 years</span>).',
                    '<strong>Late congenital syphilitic stigmata (<span dir="ltr">7</span>):</strong>',
                    '1. <strong>Saddle-shaped nose</strong>.',
                    '2. <strong>Hutchinson’s teeth</strong> (notched widely spaced central incisors + peg-shaped teeth).',
                    '3. <strong>Perforation of palate</strong> (gumma).',
                    '4. <strong>Interstitial keratitis → corneal opacity.</strong>',
                    '5. <strong><span dir="ltr">8</span>th cranial nerve deafness.</strong> <em>(Hutchinson’s triad = Hutchinson’s teeth + Interstitial keratitis + Nerve deafness)</em>.',
                    '6. <strong>Sabre (Sword) tibia</strong> (lateral/anterior bowing of tibia).',
                    '7. <strong>Clutton’s joints</strong> (swollen painless joints with abnormally wide range of motion).',
                ],
                'Late Congenital: Nose (Saddle), Mouth (Hutchinson teeth + Perforated palate), Eye/Ear (Keratitis + Deafness = Triad), Legs (Sabre tibia + Clutton joints).',
            ),
            (
                'Enumerate the types of blood-borne bacterial spread (Bacteremia, Septicemia, Toxemia, Pyemia, Sapremia).',
                '🔮 توقع المنهج (Infectious 1 — أوديو غير مرفوع)',
                [
                    '1. <strong>Bacteremia:</strong> transient presence of bacteria in blood without multiplication or toxemia.',
                    '2. <strong>Septicemia:</strong> active multiplication of virulent bacteria + toxins inside blood causing severe systemic toxicity/shock.',
                    '3. <strong>Toxemia:</strong> circulation of bacterial toxins in blood without bacteria themselves (e.g. Diphtheria, Tetanus).',
                    '4. <strong>Pyemia:</strong> circulation of septic emboli producing multiple metastatic <strong>pyemic abscesses</strong> (lungs, liver, brain, kidneys).',
                    '5. <strong>Sapremia:</strong> absorption of toxic putrefactive products formed by saprophytic bacteria acting on necrotic tissue.',
                ],
                'B-S-T-P-S = عابر (Bacteremia) / بيتكاثر (Septicemia) / سموم بس (Toxemia) / صديد منتشر (Pyemia) / تعفن أنسجة ميتة (Sapremia).',
            ),
            (
                'Enumerate the components of Primary TB Complex (Ghon’s complex), its fates, and routes of spread of TB.',
                '🔮 توقع المنهج (TB — أوديو غير مرفوع)',
                [
                    '<strong>Primary TB Complex (lung — <span dir="ltr">3</span> components):</strong> (1) <strong>Ghon focus</strong> (subpleural caseous focus), (2) <strong>Tuberculous lymphangitis</strong>, (3) <strong>Caseating hilar lymphadenitis</strong>.',
                    '<strong>Fates (<span dir="ltr">2</span>):</strong> Healing by <strong>fibrosis &amp; calcification</strong> (most common) OR Progression (progressive primary TB, cavitation, bronchopneumonia, pleural effusion, miliary spread).',
                    '<strong>Routes of spread (<span dir="ltr">4</span>):</strong> (1) Direct extension, (2) Lymphatic spread, (3) Blood spread (<strong>Miliary TB</strong>), (4) Natural passages (bronchi, GIT).',
                ],
                'Ghon Complex = Focus + Lymphangitis + Hilar LN | Fates = Heal (Fibrosis/Calcification) or Spread (Direct, Lymph, Blood/Miliary, Passages).',
            ),
            (
                'Enumerate the types of Leprosy and its main complications.',
                '🔮 توقع المنهج (Leprosy — أوديو غير مرفوع)',
                [
                    '<strong>Main types (<span dir="ltr">2</span> polar types + Borderline):</strong>',
                    '1. <strong>Tuberculoid Leprosy (TT):</strong> high CMI, well-formed granuloma, few bacilli, positive Lepromin test, early thickened nerves &amp; anesthetic patches.',
                    '2. <strong>Lepromatous Leprosy (LL):</strong> low CMI, Virchow foamy cells loaded with bacilli (Globi), negative Lepromin test, leonine facies &amp; symmetrical nodules.',
                    '<strong>Complications (<span dir="ltr">5</span>):</strong> Peripheral nerve destruction &amp; trophic ulcers/auto-amputation, Blindness, Saddle nose &amp; palatal perforation, Testicular atrophy (sterility), Secondary amyloidosis.',
                ],
                'Types = TT (high immunity, +ve Lepromin) vs LL (low immunity, Virchow cells, -ve Lepromin, Leonine facies).',
            ),
        ],
    ),
    (
        'q-ch3',
        '🦠 Ch 3: Infectious Diseases (بنك كامل)',
        'Ch 3 الأسئلة',
        '🦠',
        'كل أسئلة Enumerate الممكنة من محاضرة Infectious 2 (lec 3 المفرّغة) + محاضرة Infectious 1 المتوقعة',
        [
            (
                'Define AIDS and enumerate its causative virus family and target cell.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Definition:</strong> Acquired Immunodeficiency Syndrome causing profound defect in cell-mediated immunity.',
                    '<strong>Causative agent:</strong> HIV — RNA virus belonging to <strong>HTLV</strong> (Human T-cell Leukemia/Lymphoma Virus) family.',
                    '<strong>Target cell:</strong> Selective infection/destruction of <strong>CD4 T-helper cells</strong> (impairing macrophages, B-lymphocytes &amp; immune response).',
                ],
                'HIV = HTLV RNA virus destroying CD4 T-helper cells → Macrophages &amp; B-cells fail.',
            ),
            (
                'Enumerate the modes of transmission of AIDS (HIV).',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '1. <strong>Sexual transmission</strong> (especially homosexuals).',
                    '2. <strong>Intravenous transmission:</strong> blood transfusion, contaminated needles (drug abusers), organ transplantation.',
                    '3. <strong>Maternal transmission:</strong> transplacental and breast milk.',
                ],
                '3 Routes: Sexual · IV (Blood/Needles/Transplant) · Maternal (Placenta/Milk).',
            ),
            (
                'Enumerate the four pathological manifestations / problems in AIDS.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '1. <strong>Opportunistic infections</strong> (bacterial e.g. TB; fungal e.g. Candidiasis; viral e.g. Herpes simplex).',
                    '2. <strong>Malignant tumors</strong> (<strong>Non-Hodgkin B-cell lymphoma</strong> &amp; <strong>Kaposi sarcoma</strong>).',
                    '3. <strong>CNS pathology</strong> (meningitis, peripheral neuropathy, progressive encephalopathy / <strong>AIDS dementia complex</strong>).',
                    '4. <strong>Generalized lymphadenopathy.</strong>',
                ],
                '4 Manifestations: Opportunistic · Malignancy (NHL B-cell + Kaposi) · CNS (AIDS dementia) · Generalized LN.',
            ),
            (
                'Enumerate the predisposing conditions lowering immunity in Candidiasis (Moniliasis).',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '1. <strong>Congenital immunodeficiency</strong> (e.g. defective neutrophil function).',
                    '2. <strong>Drugs:</strong> corticosteroids and cytotoxic chemotherapy.',
                    '3. <strong>Physiological / metabolic conditions:</strong> pregnancy, obesity, diabetes mellitus.',
                    '4. <strong>Chronic debilitating diseases.</strong>',
                ],
                'P-O-D-C-C: Pregnancy, Obesity, Diabetes, Corticosteroids/Chemo, Congenital neutrophil defect &amp; Chronic diseases.',
            ),
            (
                'Enumerate the intertriginous sites of Cutaneous Candidiasis and define Paronychia.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Intertriginous sites (skin in contact with skin):</strong> (1) Between fingers, (2) Between toes, (3) Under/between breasts, (4) Axilla, (5) Groin.',
                    '<strong>Paronychia:</strong> candidal nail fold infection making nails brittle and discolored.',
                    '<strong>Origin:</strong> Oral thrush, Candida vaginitis &amp; Cutaneous candidiasis are <strong>endogenous</strong> (commensal organisms).',
                ],
                '5 Skin folds (Fingers, Toes, Breasts, Axilla, Groin) + Nails = Paronychia.',
            ),
            (
                'Compare endogenous vs exogenous sources of Systemic Candidiasis.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '1. <strong>Endogenous:</strong> spread of commensal <em>Candida</em> from mouth/vagina/GIT during severe immunosuppression.',
                    '2. <strong>Exogenous (iatrogenic):</strong> introduced via contaminated <strong>IV cannula</strong> or <strong>urinary catheterization</strong>.',
                    '<strong>Outcome:</strong> Terminal multi-organ event in markedly impaired immunity.',
                ],
                'Systemic Candida = Terminal; Endogenous OR Exogenous Iatrogenic (IV cannula / Urinary catheter).',
            ),
            (
                'Enumerate the protective barriers explaining why Amebiasis mainly affects the Colon (and not upper GIT).',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '1. <strong>Mouth and esophagus:</strong> protected by <strong>stratified squamous epithelium</strong>.',
                    '2. <strong>Stomach:</strong> protected by gastric <strong>HCl</strong>.',
                    '3. <strong>Small intestine:</strong> protected by <strong>bile</strong>.',
                    '<strong>Result:</strong> <em>Entamoeba histolytica</em> only invades the <strong>colon</strong> → <strong>Amebic colitis</strong> (amebic ulcers).',
                ],
                'Mouth/Esophagus = Strat. Sq. | Stomach = HCl | Small Intestine = Bile → Colon gets Amebic colitis.',
            ),
            (
                'Enumerate the mode of infection and six complications of Amebic colitis.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Mode of infection:</strong> Ingestion of <strong>mature amebic cyst</strong> in contaminated water/food (poor sanitation, food handlers).',
                    '<strong>Complications (<span dir="ltr">6</span>):</strong>',
                    '1. <strong>Ameboma</strong> (tumor-like mass mimicking carcinoma clinically).',
                    '2. <strong>Fibrosis and stricture → intestinal obstruction.</strong>',
                    '3. <strong>Secondary bacterial infection.</strong>',
                    '4. <strong>Perforation and peritonitis</strong> (<em>fatal</em>).',
                    '5. <strong>Rectal prolapse</strong> (due to dysentery + straining/tenesmus).',
                    '6. <strong>Portal spread → Amebic liver abscess.</strong>',
                ],
                'Infective stage = Mature cyst | 6 Complications = Ameboma, Obstruction, 2ry infection, Perforation/peritonitis, Rectal prolapse, Liver abscess.',
            ),
            (
                'Enumerate the features and complications of Amebic Liver Abscess.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Route of spread:</strong> From colon via <strong>portal circulation</strong> to liver.',
                    '<strong>Most common site:</strong> <strong>Upper right lobe</strong> of the liver.',
                    '<strong>Contents &amp; Gross features:</strong> Enlarged, tender liver; cavity filled with necrotic liver tissue resembling <strong>chocolate-colored / anchovy sauce material</strong>.',
                    '<strong>Complications (<span dir="ltr">3</span>):</strong> (1) Secondary bacterial infection, (2) Rupture (into peritoneum/pleura/pericardium), (3) Direct or distant spread.',
                ],
                'Upper right lobe + Chocolate/Anchovy sauce necrotic tissue | Complications: 2ry infection, Rupture, Spread.',
            ),
            (
                'Enumerate the four species of Malaria and mode of transmission.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Mode of transmission:</strong> Bite of infected <strong>female <em>Anopheles</em> mosquito</strong> (saliva injection).',
                    '<strong>Four <em>Plasmodium</em> species:</strong> (1) <em>P. vivax</em>, (2) <em>P. falciparum</em> (<strong>most dangerous</strong>), (3) <em>P. ovale</em>, (4) <em>P. malariae</em>.',
                ],
                'Female Anopheles | 4 Species: vivax, falciparum (most dangerous), ovale, malariae.',
            ),
            (
                'Enumerate the general pathological effects of Malaria and features of Malignant Malaria (Blackwater fever).',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>General pathology:</strong> (1) Destruction of RBCs → <strong>anemia</strong>, (2) Deposition of <strong>malaria pigment</strong> (Hb breakdown) → <strong>hepatomegaly, splenomegaly &amp; lymphadenopathy</strong>.',
                    '<strong>Malignant malaria (<em>P. falciparum</em>):</strong>',
                    '1. <strong>Blackwater fever:</strong> severe kidney pathology producing <strong>black urine</strong>.',
                    '2. <strong>Brain pathology:</strong> <strong>microhemorrhage and microinfarcts</strong>.',
                ],
                'Anemia + Malaria pigment (HSM + LN) | Falciparum: Kidney = Blackwater fever; Brain = Microhemorrhage &amp; microinfarcts.',
            ),
            (
                'Enumerate the forms, mode of infection, pathology, and diagnostic methods of Toxoplasmosis.',
                '🎙️ من ريكورد الدكتورة (lec 3)',
                [
                    '<strong>Two forms (<span dir="ltr">2</span>):</strong> (1) <strong>Congenital</strong> (transplacental → <strong>repeated abortion</strong>), (2) <strong>Acquired</strong> (ingestion of <strong>oocyst</strong> via undercooked meat or cat stool).',
                    '<strong>Pathological manifestations (<span dir="ltr">3</span>):</strong> (1) <strong>Lymphadenopathy (especially cervical)</strong>, (2) <strong>Hepatosplenomegaly</strong>, (3) <strong>Microgranulomas</strong>.',
                    '<strong>Diagnosis (<span dir="ltr">2</span>):</strong> Serological tests &amp; <strong>Giemsa stain</strong>.',
                ],
                'Congenital (repeated abortion) vs Acquired (oocyst) | Pathology: Cervical LN, HSM, Microgranulomas | Dx: Serology + Giemsa.',
            ),
            (
                'Enumerate the portals of entry of infectious agents into the human body.',
                '🔮 توقع المنهج (Infectious 1 — أوديو غير مرفوع)',
                [
                    '1. <strong>Respiratory tract</strong> (inhalation of droplets/dust).',
                    '2. <strong>Gastrointestinal tract</strong> (ingestion of contaminated food/water).',
                    '3. <strong>Skin and mucous membranes</strong> (trauma, wounds, burns, insect bites).',
                    '4. <strong>Genitourinary tract</strong> (sexual contact, ascending infection).',
                    '5. <strong>Parenteral / Transplacental routes</strong> (needles, transfusion, mother-to-fetus).',
                ],
                '5 Portals: Resp · GIT · Skin · GU/Sexual · Parenteral/Placental.',
            ),
            (
                'Enumerate the host defense barriers against infection.',
                '🔮 توقع المنهج (Infectious 1 — أوديو غير مرفوع)',
                [
                    '1. <strong>Mechanical / anatomical barriers:</strong> intact skin, mucosal epithelium, mucociliary escalator.',
                    '2. <strong>Chemical barriers:</strong> gastric HCl, bile, lysozyme in tears/saliva, acidic vaginal pH.',
                    '3. <strong>Normal commensal flora</strong> (competitive inhibition).',
                    '4. <strong>Innate &amp; adaptive immunity:</strong> phagocytes (neutrophils, macrophages), complement, antibodies, T-lymphocytes.',
                ],
                '4 Barriers: Mechanical · Chemical (HCl/Bile/Lysozyme) · Normal flora · Immunity.',
            ),
            (
                'Enumerate the routes of spread of infection within the body.',
                '🔮 توقع المنهج (Infectious 1 — أوديو غير مرفوع)',
                [
                    '1. <strong>Direct extension</strong> (along tissue planes or serous cavities).',
                    '2. <strong>Lymphatic spread</strong> (lymphangitis and regional lymphadenitis).',
                    '3. <strong>Bloodstream spread</strong> (bacteremia, septicemia, toxemia, pyemia).',
                    '4. <strong>Spread along natural passages</strong> (bronchi, ureters, GIT lumen).',
                    '5. <strong>Perineural spread</strong> (along nerve trunks e.g. rabies, herpes).',
                ],
                '5 Spreads: Direct · Lymphatic · Blood · Natural passages · Perineural.',
            ),
            (
                'Enumerate the main pathological differences between Bacterial Exotoxins and Endotoxins.',
                '🔮 توقع المنهج (Infectious 1 — أوديو غير مرفوع)',
                [
                    '1. <strong>Source:</strong> Exotoxins secreted actively mainly by <strong>Gram (+)</strong> bacteria vs Endotoxins form <strong>LPS cell wall</strong> of <strong>Gram (−)</strong> bacteria (released on lysis).',
                    '2. <strong>Chemical nature &amp; Heat:</strong> Protein, <strong>heat-labile</strong> (Exo) vs Lipopolysaccharide, <strong>heat-stable</strong> (Endo).',
                    '3. <strong>Antigenicity / Toxoid:</strong> Strongly antigenic, form <strong>toxoids</strong> (Exo) vs Poorly antigenic, no toxoids (Endo).',
                    '4. <strong>Action &amp; Potency:</strong> Specific organ/cell action &amp; high potency (Exo) vs Non-specific fever, shock &amp; DIC (Endo).',
                ],
                'Exo = Gram (+), Protein, Heat-labile, Toxoid (+), Specific | Endo = Gram (−), LPS, Heat-stable, Fever/Shock/DIC.',
            ),
            (
                'Enumerate the types and sequelae (effects) of Pyemia.',
                '🔮 توقع المنهج (Infectious 1 — أوديو غير مرفوع)',
                [
                    '<strong>Types by site of origin (<span dir="ltr">2</span>):</strong>',
                    '1. <strong>Systemic (arterial) pyemia:</strong> septic emboli from left-sided infective endocarditis → kidneys, brain, spleen, bone.',
                    '2. <strong>Venous / Portal pyemia:</strong> septic emboli from septic thrombophlebitis (e.g. appendicitis → portal vein → liver pyemic abscesses; systemic veins → lungs).',
                    '<strong>Pathological features of Pyemic abscesses:</strong> Multiple, small, uniform size, surrounded by hyperemia, central pus &amp; bacteria.',
                ],
                'Pyemia = Septic emboli → Multiple uniform pyemic abscesses (Portal → Liver; Systemic veins → Lungs; Left heart → Brain/Kidney/Spleen).',
            ),
        ],
    ),
    (
        'q-ch4',
        '🪱 Ch 4: Granulomatous Diseases (بنك كامل)',
        'Ch 4 الأسئلة',
        '🪱',
        'بنك شامل لكل أسئلة Schistosomiasis (lec 4) + Syphilis (lec 5) + توقعات TB & Leprosy',
        [
            (
                'Enumerate the Bilharzia species in Egypt and the three parasite stages causing lesions inside the human body.',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '<strong>Species in Egypt (<span dir="ltr">2</span>):</strong> (1) <em>Schistosoma haematobium</em> (urinary tract), (2) <em>Schistosoma mansoni</em> (GIT / colon).',
                    '<strong>Stages causing lesions (<span dir="ltr">3</span>):</strong>',
                    '1. <strong>Cercaria:</strong> infective stage penetrates skin → <strong>Swimmer’s itch</strong> (acute allergic dermatitis: red itchy papules + eosinophils).',
                    '2. <strong>Adult worm</strong> (resides in blood vessels).',
                    '3. <strong>Ova</strong> (bear spines → mechanical trauma and bleeding).',
                ],
                '2 Species (haematobium + mansoni) | 3 Stages: Cercaria (Swimmer itch) · Worm · Ova (spine).',
            ),
            (
                'Enumerate the tissue reactions to Living Worm, Dead Worm, Living Ovum, and Dead Ovum in Bilharziasis.',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '1. <strong>Living adult worm:</strong> NO inflammatory reaction (wears a <strong>protective coat</strong> of host antigens); produces <strong>bilharzial pigment</strong> → hepatosplenomegaly &amp; lymphadenopathy.',
                    '2. <strong>Dead adult worm:</strong> loses protective coat → severe acute necrotizing inflammatory reaction (in lung = <strong>verminous pneumonia</strong>).',
                    '3. <strong>Living ovum:</strong> triggers chronic granulomatous inflammation (<strong>Bilharzial granuloma</strong>) → aggregates form <strong>Bilharzioma</strong>.',
                    '4. <strong>Dead ovum:</strong> undergoes <strong>dystrophic calcification</strong>.',
                ],
                'Living Worm = Coat (No rxn) · Dead Worm = Verminous pneumonia · Living Ovum = Granuloma/Bilharzioma · Dead Ovum = Calcification.',
            ),
            (
                'Enumerate the cellular components of a Bilharzial Granuloma and define Bilharzioma.',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '<strong>Components of Bilharzial granuloma (<span dir="ltr">6</span>):</strong>',
                    '1. Central <strong>living bilharzial ovum</strong>.',
                    '2. Macrophages (<strong>epithelioid cells</strong>).',
                    '3. <strong>Lymphocytes</strong>.',
                    '4. <strong>Plasma cells</strong>.',
                    '5. <strong>Abundant eosinophils</strong>.',
                    '6. <strong>Multinucleated giant cells</strong> (surrounded later by fibroblasts).',
                    '<strong>Bilharzioma:</strong> Large tumor-like mass formed by aggregation/coalescence of multiple bilharzial granulomas.',
                ],
                'Ovum + Epithelioid + Lymphocytes + Plasma + Abundant Eosinophils + Giant cells → aggregate = Bilharzioma.',
            ),
            (
                'State the anatomical site and histological layer affected in Urinary vs Intestinal Bilharziasis.',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '<strong>Urinary Bilharziasis (<em>S. haematobium</em>):</strong>',
                    '• Anatomical site: <strong>Posterior wall and trigone</strong> of urinary bladder.',
                    '• Histological layer: <strong>Lamina propria</strong> (most vascular), less commonly muscularis.',
                    '<strong>Intestinal Bilharziasis (<em>S. mansoni</em>):</strong>',
                    '• Anatomical site: <strong>Rectosigmoid</strong> colon.',
                    '• Histological layer: <strong>Submucosa</strong> (most vascular), less commonly muscularis &amp; serosa.',
                ],
                'Urinary = Posterior wall &amp; trigone + Lamina propria | Intestinal = Rectosigmoid + Submucosa.',
            ),
            (
                'Enumerate the five pathological lesions of Urinary Bilharziasis (Bilharzial Cystitis).',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '1. <strong>Early lesions:</strong> congestion (hyperemia), edema, and petechial hemorrhage.',
                    '2. <strong>Sandy patches:</strong> dirty yellow granules of calcified ova (<em>more common in urinary than intestinal</em>).',
                    '3. <strong>Bilharzial ulcers</strong> (causing terminal hematuria).',
                    '4. <strong>Bilharzial polyps</strong> (finger-like projections; <em>less common than in colon</em>).',
                    '5. <strong>Fibrosis and urothelial changes</strong> (e.g. squamous metaplasia).',
                ],
                '5 Urinary Lesions: Early · Sandy patches (more common) · Ulcers · Polyps (less common) · Fibrosis &amp; Metaplasia.',
            ),
            (
                'Enumerate the six complications of Urinary Bilharziasis.',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '1. <strong>Anemia</strong> (due to chronic hematuria).',
                    '2. <strong>Stone formation</strong> (calculi).',
                    '3. <strong>Secondary bacterial infection.</strong>',
                    '4. <strong>Fistula formation</strong> (vesico-vaginal or vesico-rectal).',
                    '5. <strong>Bladder neck fibrosis/obstruction → back pressure → hydronephrosis → renal failure.</strong>',
                    '6. <strong>Carcinoma of urinary bladder</strong> (<strong>Squamous cell carcinoma &amp; Adenocarcinoma</strong> — most dangerous) + <strong>Spread via systemic circulation → Lung</strong>.',
                ],
                '6 Urinary Comp: Anemia, Stones, 2ry infection, Fistula, Hydronephrosis/Renal failure, Carcinoma (SCC + AdenoCA) + Lung spread.',
            ),
            (
                'Enumerate the pathological lesions and complications of Intestinal Bilharziasis (and explain Closed Bilharziasis).',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '<strong>Pathological lesions (<span dir="ltr">6</span>):</strong> Early lesions, Sandy patches (less common), <strong>Bilharzial polyps</strong> (<strong>most common lesion</strong>), Bilharzial ulcers, <strong>Bilharzioma</strong> (mimics carcinoma clinically), Fibrosis → <strong>Closed intestinal bilharziasis</strong>.',
                    '<strong>Closed intestinal bilharziasis:</strong> Severe submucosal fibrosis traps ova preventing their passage into stool (false-negative stool test) → diagnosed by <strong>rectal snip</strong>.',
                    '<strong>Complications (<span dir="ltr">5</span>):</strong> (1) Anemia, (2) Bilharzial dysentery (2nd cause after amebiasis), (3) Pericolitis, (4) Stricture &amp; intestinal obstruction (fibrosis/polyps), (5) Spread via portal vein → Liver. <em>(NO definite relation to colorectal carcinoma!)</em>.',
                ],
                'Colon = Polyps commonest + Closed bilharziasis (Rectal snip) | NO Colon Carcinoma relation!',
            ),
            (
                'Enumerate the methods of diagnosis of Bilharziasis.',
                '🎙️ من ريكورد الدكتورة (lec 4)',
                [
                    '1. <strong>Urine and stool analysis</strong> (detection of characteristic spined ova).',
                    '2. <strong>Rectal snip</strong> (biopsy of rectal mucosa — essential in closed intestinal bilharziasis).',
                    '3. <strong>Serological tests</strong> (antigen/antibody detection).',
                ],
                '3 Dx: Urine/Stool · Rectal snip · Serology.',
            ),
            (
                'Enumerate the modes of transmission of Syphilis (Acquired and Congenital).',
                '🎙️ من ريكورد الدكتورة (lec 5)',
                [
                    '<strong>Causative organism:</strong> <em>Treponema pallidum</em> (spiral spirochete; venereal / STD).',
                    '<strong>Acquired transmission (<span dir="ltr">3</span>):</strong>',
                    '1. <strong>Sexual intercourse</strong> (most common).',
                    '2. <strong>Intimate person-to-person contact.</strong>',
                    '3. <strong>Infected blood transfusion.</strong>',
                    '<strong>Congenital transmission (<span dir="ltr">1</span>):</strong> <strong>Materno-fetal (transplacental)</strong> transmission <strong>after the <span dir="ltr">4</span>th month</strong> of gestation.',
                ],
                'Acquired = Sexual · Intimate contact · Blood transfusion | Congenital = Transplacental AFTER 4th month.',
            ),
            (
                'Enumerate the characteristics of Primary Syphilis (Chancre).',
                '🎙️ من ريكورد الدكتورة (lec 5)',
                [
                    '1. Incubation period: <strong><span dir="ltr">2–4 weeks</span></strong>.',
                    '2. Characteristic lesion: <strong>Chancre</strong> (genital or extragenital e.g. lip, tongue, finger).',
                    '3. Morphology: starts as a red papule → central painless ulceration.',
                    '4. Associated <strong>regional lymphadenitis.</strong>',
                    '5. Healing: heals spontaneously <strong>without scarring</strong> even if untreated.',
                ],
                'Primary (2-4w) = Chancre (genital/extragenital, papule→painless ulcer) + Regional LN + Heals WITHOUT scar.',
            ),
            (
                'Enumerate the pathological lesions of Secondary Syphilis across all three anatomical sites.',
                '🎙️ من ريكورد الدكتورة (lec 5)',
                [
                    '<strong>Onset:</strong> <span dir="ltr">2–3 months</span> after primary infection.',
                    '1. <strong>Skin (<span dir="ltr">4</span> lesions):</strong> Generalized skin rash (macules, papules, pustules), Alopecia, <strong>Condyloma lata</strong> (moist flat anogenital plaques), Leukoderma (large white patches).',
                    '2. <strong>Mucous membranes (<span dir="ltr">2</span> lesions):</strong> Mucous patches &amp; <strong>Snail-track ulcers.</strong>',
                    '3. <strong>Lymph nodes:</strong> <strong>Generalized painless lymphadenopathy.</strong>',
                ],
                '2ry (2-3m): Skin (Rash M/P/P, Alopecia, Condyloma lata, Leukoderma) · Mucous (Patches + Snail-track) · Painless Generalized LN.',
            ),
            (
                'Enumerate the forms and affected organs of Tertiary Syphilis.',
                '🎙️ من ريكورد الدكتورة (lec 5)',
                [
                    '1. <strong>Localized — Syphilitic gumma:</strong> rubbery mass with central necrosis and ulceration; affects liver, testis, bone, palate, brain.',
                    '2. <strong>Diffuse syphilitic reaction:</strong> affects <strong>Cardiovascular system (CVS)</strong> and <strong>Nervous system (CNS)</strong>.',
                ],
                '3ry = Localized Gumma (Liver, Testis, Bone, Palate, Brain) + Diffuse (CVS &amp; CNS).',
            ),
            (
                'Enumerate the four outcomes of Congenital Syphilis and the characteristic lesions of Early Congenital (< 2 years).',
                '🎙️ من ريكورد الدكتورة (lec 5)',
                [
                    '<strong>Four outcomes (<span dir="ltr">4</span>):</strong> (1) Abortion, (2) Stillbirth, (3) Early congenital (<span dir="ltr">&lt; 2 years</span>), (4) Late congenital (<span dir="ltr">&gt; 2 years</span>).',
                    '<strong>Early Congenital (<span dir="ltr">&lt; 2 yrs</span>) lesions:</strong>',
                    '• Resembles secondary acquired (rash, condyloma lata, mucous patches, painless generalized LN; <em>NO alopecia or leukoderma</em>).',
                    '• <strong>Plus <span dir="ltr">4</span> characteristic early features:</strong> (1) <strong>Syphilitic rhagades</strong> (radiating scars at mouth/ear angles), (2) <strong>Pneumonia alba</strong>, (3) <strong>Syphilitic liver cirrhosis</strong>, (4) <strong>Syphilitic epiphysitis</strong>.',
                ],
                'Early (<2y) = 2ry-like (No alopecia/leukoderma) + 4 specific: Rhagades · Pneumonia alba · Liver cirrhosis · Epiphysitis.',
            ),
            (
                'Enumerate the seven late Congenital Syphilis stigmata (> 2 years) and state Hutchinson’s triad.',
                '🎙️ من ريكورد الدكتورة (lec 5)',
                [
                    '1. <strong>Saddle-shaped nose.</strong>',
                    '2. <strong>Hutchinson’s teeth</strong> (notched widely spaced central incisors + peg-shaped teeth).',
                    '3. <strong>Perforation of hard palate</strong> (gumma).',
                    '4. <strong>Interstitial keratitis → corneal opacity.</strong>',
                    '5. <strong><span dir="ltr">8</span>th cranial nerve deafness.</strong>',
                    '6. <strong>Sabre (Sword) tibia</strong> (lateral bowing of tibia).',
                    '7. <strong>Clutton’s joints</strong> (swollen painless joints with abnormally wide range of motion due to ligament destruction).',
                    '<strong>Hutchinson’s triad:</strong> Hutchinson’s teeth + Interstitial keratitis + <span dir="ltr">8</span>th cranial nerve deafness.',
                ],
                '7 Late: Saddle nose · Hutchinson teeth · Palate perf · Keratitis · 8th nerve deafness · Sabre tibia · Clutton joints (Triad = Teeth+Eye+Ear).',
            ),
            (
                'Classify Granulomatous inflammation (Infective vs Non-infective) and enumerate cellular components of a Granuloma.',
                '🔮 توقع المنهج (Granuloma General — أوديو غير مرفوع)',
                [
                    '<strong>Classification:</strong>',
                    '1. <strong>Infective (Specific):</strong> Bacterial (TB, Leprosy, Syphilis, Rhinoscleroma), Parasitic (Bilharziasis), Fungal (Actinomycosis).',
                    '2. <strong>Non-infective:</strong> Immune (Sarcoidosis, Crohn disease) &amp; Foreign-body (suture, talc, silica).',
                    '<strong>Cellular components (<span dir="ltr">5</span>):</strong> Epithelioid cells (activated macrophages), Multinucleated giant cells (Langhans / Foreign body), Lymphocytes, Plasma cells, Fibroblasts.',
                ],
                'Infective vs Non-infective (Immune/FB) | Cells: Epithelioid, Giant, Lymphocytes, Plasma, Fibroblasts.',
            ),
            (
                'Enumerate the routes of infection, Primary TB complex components, and fates of Primary TB.',
                '🔮 توقع المنهج (TB — أوديو غير مرفوع)',
                [
                    '<strong>Routes of infection (<span dir="ltr">4</span>):</strong> Inhalation (commonest), Ingestion (milk/bovine), Skin inoculation, Congenital.',
                    '<strong>Primary TB Complex (<span dir="ltr">3</span>):</strong> (1) Ghon focus, (2) Tuberculous lymphangitis, (3) Caseating hilar lymphadenitis.',
                    '<strong>Fates (<span dir="ltr">2</span>):</strong> Healing (fibrosis &amp; calcification) OR Progression (progressive primary TB, cavitation, bronchopneumonia, effusion, miliary TB).',
                ],
                'Routes (Inhale/Ingest/Skin/Congenital) · Complex (Ghon + Lymphangitis + Hilar LN) · Heal vs Progress.',
            ),
            (
                'Enumerate the complications of Secondary Pulmonary TB and common organs of Miliary TB.',
                '🔮 توقع المنهج (TB — أوديو غير مرفوع)',
                [
                    '<strong>Complications of Pulmonary TB (<span dir="ltr">6</span>):</strong> (1) Hemoptysis (Rasmussen aneurysm), (2) Pneumothorax / Empyema, (3) Bronchiectasis, (4) Miliary spread, (5) Cor pulmonale, (6) Secondary amyloidosis.',
                    '<strong>Organs of Miliary TB (<span dir="ltr">6</span>):</strong> Lungs, Liver, Spleen, Kidneys, Meninges (TB meningitis), Bone (Pott’s disease of spine).',
                ],
                'Pulm TB: Hemoptysis, Pneumothorax/Empyema, Bronchiectasis, Miliary, Cor pulmonale, Amyloidosis | Miliary: Lungs, Liver, Spleen, Kidneys, Meninges, Spine.',
            ),
            (
                'Enumerate the types, microscopic features, and complications of Leprosy (Hansen disease).',
                '🔮 توقع المنهج (Leprosy — أوديو غير مرفوع)',
                [
                    '<strong>Types:</strong> (1) <strong>Tuberculoid (TT)</strong> (high CMI, granuloma, few bacilli, +ve Lepromin), (2) <strong>Lepromatous (LL)</strong> (low CMI, <strong>Virchow foamy cells</strong> + Globi, −ve Lepromin, Leonine facies), (3) Borderline/Indeterminate.',
                    '<strong>Complications (<span dir="ltr">5</span>):</strong> Peripheral nerve damage (anesthesia, trophic ulcers, digit auto-amputation), Blindness, Saddle nose &amp; palatal perforation, Testicular atrophy (sterility), Secondary amyloidosis.',
                ],
                'TT vs LL (Virchow cells + Leonine facies) | Comp: Nerve/ulcers, Blindness, Nose/Palate, Sterility, Amyloidosis.',
            ),
        ],
    ),
]
