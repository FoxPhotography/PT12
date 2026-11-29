import type {
  ExamRule,
  SyllabusItem,
  CapsuleItem,
  LessonItem,
  SegOption,
  LeprosyRow,
  SchistoReactionItem,
  SchistoRow,
  SyphilisStage,
} from '../types';

export const EXAM_RULES: ExamRule[] = [
  {
    id: 'rule-paper',
    title: 'هات ورقة وقلم معاك',
    badge: 'الأساسي',
    tone: 'neutral',
    body: 'الدكتورة هتقول السؤال أو تعرضه على الشاشة، واكتب فوق على طول: اسمك بالكامل + الكلية + رقمك في الكشف.',
  },
  {
    id: 'rule-enum',
    title: 'سؤال واحد Enumerate فقط (نقط بس)',
    badge: 'ممنوع الشرح',
    tone: 'hot',
    body: 'مفيش MCQ ومفيش كتابة تفاصيل. رقّم النقط 1, 2, 3... واكتب الكلمات المفتاحية الإنجليزية (Keywords) بوضوح.',
  },
  {
    id: 'rule-shifts',
    title: 'الدفعة متقسمة شيفتين مختلفين',
    badge: 'شيفت 1 ≠ شيفت 2',
    tone: 'warn',
    body: 'كل شيفت ليه سؤال غير التاني (مثلاً Ch 3 للشيفت الأول و Ch 4 للتاني، أو موضوعين مختلفين) — ذاكر الشابترين كاملين.',
  },
];

export const SYLLABUS_MAP: SyllabusItem[] = [
  {
    id: 'syl-inf2',
    title: 'Infectious 2 (محاضرة 3)',
    status: 'معانا في الكويز',
    tone: 'green',
    summary: 'AIDS (HIV) · Candidiasis · Amebiasis · Malaria · Toxoplasmosis + مقدمة Ch 4',
    keywords: ['HTLV / CD4', '4 Forms Candida', 'Ameboma & Liver abscess', 'Blackwater fever', 'Toxoplasma'],
  },
  {
    id: 'syl-schisto',
    title: 'Schistosomiasis (محاضرة 4)',
    status: 'معانا في الكويز',
    tone: 'green',
    summary: 'Worm vs Ovum · Urinary vs Intestinal · Bilharzial Hepatic Fibrosis & Portal HTN',
    keywords: ["Swimmer's itch", 'Protective coat', 'Verminous pneumonia', 'Sandy patches / SCC', 'Rectal snip / NO CA'],
  },
  {
    id: 'syl-syph',
    title: 'Syphilis (محاضرة 5)',
    status: 'معانا في الكويز',
    tone: 'green',
    summary: 'Acquired (Primary, Secondary, Tertiary) & Congenital (4 outcomes + Early vs Late) + الـ 4 أمراض',
    keywords: ['Treponema pallidum', 'Chancre (no scar)', 'Condyloma lata & Snail-track', 'Gumma', "Hutchinson's triad"],
  },
  {
    id: 'syl-safety',
    title: 'Infectious 1 + TB & Leprosy',
    status: 'مهم للشيفتين',
    tone: 'amber',
    summary: 'General bacterial & toxins + Tuberculosis + Leprosy (الدكتورة أكدت إن TB & Leprosy اتشرحوا قبل البلهارسيا)',
    keywords: ['Bacteremia / Septicemia / Pyemia', 'Exotoxin vs Endotoxin', "Ghon's complex", 'Miliary TB', 'Leprosy TT vs LL'],
  },
  {
    id: 'syl-out',
    title: 'Neoplasia & Musculoskeletal (6 و 7)',
    status: 'بره الكويز',
    tone: 'muted',
    summary: 'Tumors (Chapter 5) و Bone & Joint pathology — متسابين للميد والفاينال بس، ما تضيعش وقتك فيهم الليلة.',
    keywords: ['بره كويز الإثنين'],
  },
];

export const CAPSULE_ITEMS: CapsuleItem[] = [
  {
    id: 'cap-aids',
    chapter: 'Ch 3',
    title: 'AIDS / HIV',
    prompt: 'Transmission (3) · Pathological manifestations (4)',
    keywords: [
      'HTLV RNA virus',
      'Destroys CD4 T-helper',
      '1. Sexual (homosexuals)',
      '2. IV (blood, needles, organ transplant)',
      '3. Maternal (placenta + milk)',
      'Opportunistic (TB, Candida, Herpes)',
      'Non-Hodgkin B-cell lymphoma + Kaposi sarcoma',
      'CNS (AIDS dementia complex)',
      'Generalized lymphadenopathy',
    ],
    note: 'أول كلمة تكتبها: Target cell = CD4 T-helper، وبعدها طرق الانتقال الـ 3 والمظاهر الـ 4.',
  },
  {
    id: 'cap-candida',
    chapter: 'Ch 3',
    title: 'Candidiasis (Moniliasis)',
    prompt: 'Predisposing factors · 4 Clinical / Pathological forms',
    keywords: [
      'Candida albicans',
      'Predisposing: congenital neutrophil defect, steroids/chemo, pregnancy, obesity, diabetes, chronic diseases',
      '1. Oral thrush (commonest, white patches → painful ulcers)',
      '2. Candida vaginitis (curdy white + itching)',
      '3. Cutaneous (intertriginous folds + Paronychia)',
      '4. Systemic (terminal; endogenous OR iatrogenic cannula/catheter)',
    ],
    note: '1 و 2 و 3 كلهم Endogenous، الوحيدة اللي ممكن تكون Exogenous Iatrogenic هي Systemic.',
  },
  {
    id: 'cap-ameba',
    chapter: 'Ch 3',
    title: 'Amebiasis (Entamoeba histolytica)',
    prompt: 'Colon protection · 6 Complications of colitis · Liver abscess',
    keywords: [
      'Infective stage: Mature cyst (ingestion)',
      'Mouth/Esophagus: Strat. squamous · Stomach: HCl · Small intestine: Bile',
      '1. Ameboma (mimics carcinoma clinically)',
      '2. Fibrosis & stricture → intestinal obstruction',
      '3. Secondary bacterial infection',
      '4. Perforation & peritonitis (fatal)',
      '5. Rectal prolapse (dysentery + tenesmus)',
      '6. Portal spread → Amebic liver abscess (upper right lobe, chocolate / anchovy sauce)',
    ],
    note: 'ركز في كلمة Ameboma (بيفتكروها سرطان والبايوبسي يفرقهم) ومكان الـ Liver abscess في Upper right lobe.',
  },
  {
    id: 'cap-malaria',
    chapter: 'Ch 3',
    title: 'Malaria & Toxoplasmosis',
    prompt: '4 Species · Malignant malaria · 2 Forms of Toxoplasma',
    keywords: [
      'Malaria: P. vivax, P. falciparum (fatal), P. ovale, P. malariae',
      'Vector: Female Anopheles mosquito',
      'RBC lysis → anemia + malaria pigment (HSM + LN)',
      'Falciparum → Blackwater fever (black urine) + brain microhemorrhage & microinfarcts',
      'Toxoplasma Congenital → repeated abortion',
      'Toxoplasma Acquired (oocyst) → cervical LN + hepatosplenomegaly + microgranulomas (Giemsa + Serology)',
    ],
    note: 'في الملاريا P. falciparum أخطر نوع بيعمل Blackwater fever وإصابات المخ.',
  },
  {
    id: 'cap-bilharz',
    chapter: 'Ch 4',
    title: 'Schistosomiasis (Bilharziasis)',
    prompt: 'Worm vs Ovum · Urinary (5+6) · Intestinal · Portal HTN',
    keywords: [
      "Cercaria → Swimmer's itch",
      'Living worm: protective coat (no rxn) + pigment',
      'Dead worm: necrotizing / Verminous pneumonia',
      'Living ovum: Bilharzial granuloma (eosinophils) → Bilharzioma',
      'Dead ovum: dystrophic calcification',
      'Urinary (posterior wall & trigone, lamina propria): Sandy patches + 6 comp (SCC & AdenoCA + Lung)',
      'Intestinal (rectosigmoid, submucosa): Polyps + Closed bilharziasis (rectal snip) + NO colon CA',
      'Liver → Portal HTN: Splenomegaly, Ascites, Esophageal varices, Piles, Caput medusae, PVT',
    ],
    note: 'تفرقة الدكتورة المهمة: البولية بتعمل سرطان مثانة (SCC + Adeno) وبتبعت للرئة، المعوية ملهاش علاقة مؤكدة بالسرطان وبتبعت للكبد.',
  },
  {
    id: 'cap-syph',
    chapter: 'Ch 4',
    title: 'Syphilis (Treponema pallidum)',
    prompt: 'Acquired 3 stages · Congenital 4 outcomes (Early vs Late)',
    keywords: [
      'Acquired: sexual, intimate contact, blood · Congenital: transplacental > 4th month',
      '1ry (2-4w): Chancre + regional LN (heals WITHOUT scar)',
      '2ry (2-3m): Skin (Rash M/P/P, Alopecia, Condyloma lata, Leukoderma) · Mucous (Patches, Snail-track ulcers) · Painless generalized LN',
      '3ry: Localized Gumma + Diffuse (CVS & CNS)',
      'Congenital outcomes: Abortion, Stillbirth, Early (<2y), Late (>2y)',
      'Early (<2y): 2ry-like (NO alopecia/leukoderma) + Rhagades, Pneumonia alba, Liver cirrhosis, Epiphysitis',
      "Late (>2y): Saddle nose, Perforated palate, Hutchinson's triad (teeth + keratitis + 8th nerve deafness), Sabre tibia, Clutton's joints",
    ],
    note: 'افتكر: الـ Chancre بيخف من غير Scar، والـ Congenital بيعدي المشيمة بعد الشهر الرابع.',
  },
  {
    id: 'cap-missing',
    chapter: 'Ch 3 & 4',
    title: 'Infectious 1 + TB & Leprosy',
    prompt: 'Blood spread & Toxins · TB Complex & Spread · Leprosy TT vs LL',
    keywords: [
      'Blood spread: Bacteremia, Septicemia, Toxemia, Pyemia, Sapremia',
      'Exotoxin (Gram +, heat-labile, protein, toxoid) vs Endotoxin (Gram -, LPS, heat-stable, shock/DIC)',
      'Primary TB Complex: Ghon focus + lymphangitis + caseating hilar LN',
      'TB Spread: Direct, Lymphatic, Blood (Miliary TB), Natural passages',
      '4 Granulomas: TB, Leprosy, Bilharziasis, Syphilis',
      'Leprosy: Tuberculoid (+ve Lepromin, granuloma) vs Lepromatous (-ve Lepromin, Virchow foamy cells, Leonine facies)',
    ],
    note: 'دي تغطية المحاضرة الأولى و TB & Leprosy عشان ما تتفاجئش لو جت لشيفت من الشيفتين.',
  },
];

export const CH3_LESSONS: LessonItem[] = [
  {
    id: 'ch3-aids',
    part: 'Infectious 2 (شرح الدكتورة)',
    title: '1) AIDS / HIV',
    tag: 'Ch 3 · مهم جداً',
    blocks: [
      {
        label: 'Causative Agent & Target',
        items: [
          'RNA virus (HIV) from <b>HTLV</b> family (Human T-cell Leukemia/Lymphoma Virus).',
          'Target cell: selective destruction of <b>CD4 T-helper cells</b> → impairs macrophages, B-lymphocytes &amp; immune system.',
        ],
      },
      {
        label: 'Modes of Transmission (3)',
        items: [
          '<b>1. Sexual transmission</b> (especially homosexuals).',
          '<b>2. Intravenous route:</b> blood transfusion, contaminated needles (drug abusers), organ transplantation.',
          '<b>3. Maternal transmission:</b> transplacental + breast milk.',
        ],
      },
      {
        label: 'Pathological Manifestations (4)',
        items: [
          '<b>1. Opportunistic infections:</b> bacterial (TB), fungal (Candidiasis), viral (Herpes simplex).',
          '<b>2. Malignant tumors:</b> Non-Hodgkin B-cell lymphoma &amp; Kaposi sarcoma (vascular tumor).',
          '<b>3. CNS pathology:</b> meningitis, peripheral neuropathy, progressive encephalopathy (<b>AIDS dementia complex</b>).',
          '<b>4. Generalized lymphadenopathy.</b>',
        ],
      },
    ],
  },
  {
    id: 'ch3-candida',
    part: 'Infectious 2 (شرح الدكتورة)',
    title: '2) Candidiasis / Moniliasis (Candida albicans)',
    tag: 'Ch 3 · 4 أشكال',
    blocks: [
      {
        label: 'Predisposing Factors (Low Immunity)',
        items: [
          'Congenital (defective neutrophil function), Drugs (corticosteroids, chemotherapy), Pregnancy, Obesity, Diabetes mellitus, Chronic diseases.',
        ],
      },
      {
        label: 'Clinical / Pathological Forms (4)',
        items: [
          '<b>1. Oral thrush:</b> commonest mucocutaneous form; white patches on tongue, mouth &amp; pharynx → coalesce into painful ulcers (<i>endogenous</i>).',
          '<b>2. Candida vaginitis:</b> curdy white vaginal discharge + severe itching (<i>endogenous</i>).',
          '<b>3. Cutaneous candidiasis:</b> skin in <b>intertriginous areas</b> (between fingers/toes, under/between breasts, axilla, groin) + nails (<b>Paronychia</b> — brittle discolored nails) (<i>endogenous</i>).',
          '<b>4. Systemic candidiasis:</b> terminal multi-organ involvement in severely immunocompromised patients (<i>endogenous OR exogenous iatrogenic</i> via contaminated IV cannula or urinary catheter).',
        ],
      },
    ],
  },
  {
    id: 'ch3-ameba',
    part: 'Infectious 2 (شرح الدكتورة)',
    title: '3) Amebiasis (Entamoeba histolytica)',
    tag: 'Ch 3 · 6 مضاعفات',
    blocks: [
      {
        label: 'Infection & Why Colon Only?',
        items: [
          '<b>Mode:</b> Ingestion of <b>mature amebic cyst</b> in contaminated water/food (food handlers, poor sanitation).',
          '<b>Protection barriers above colon:</b> Mouth/esophagus (stratified squamous epithelium), Stomach (<b>HCl</b>), Small intestine (<b>bile</b>) → Colon develops <b>Amebic colitis</b> (amebic ulcers).',
        ],
      },
      {
        label: 'Complications of Amebic Colitis (6)',
        items: [
          '<b>1. Ameboma:</b> tumor-like inflammatory mass (<i>misdiagnosed clinically as carcinoma</i> — biopsy confirms).',
          '<b>2. Fibrosis &amp; stricture</b> → intestinal obstruction.',
          '<b>3. Secondary bacterial infection.</b>',
          '<b>4. Perforation &amp; peritonitis</b> (<i>fatal complication</i>).',
          '<b>5. Rectal prolapse</b> (from dysentery + straining/tenesmus).',
          '<b>6. Portal spread → Amebic liver abscess:</b> commonest site = <b>upper right lobe</b>; filled with <b>chocolate-colored / anchovy sauce</b> necrotic tissue (complicates by 2ry infection, rupture, spread).',
        ],
      },
    ],
  },
  {
    id: 'ch3-malaria',
    part: 'Infectious 2 (شرح الدكتورة)',
    title: '4) Malaria (Plasmodium) & 5) Toxoplasmosis',
    tag: 'Ch 3 · البروتوزوا',
    blocks: [
      {
        label: 'Malaria (4 Species & Malignant Malaria)',
        items: [
          '<b>4 Species:</b> <i>P. vivax</i>, <i>P. falciparum</i> (<b>most dangerous</b>), <i>P. ovale</i>, <i>P. malariae</i>. Vector: bite of <b>female Anopheles mosquito</b>.',
          '<b>General pathology:</b> RBC destruction → anemia; <b>malaria pigment</b> → hepatomegaly, splenomegaly, lymphadenopathy.',
          '<b>Malignant malaria (P. falciparum):</b> <b>Blackwater fever</b> (kidney damage → <b>black urine</b>) + brain <b>microhemorrhage &amp; microinfarcts</b>.',
        ],
      },
      {
        label: 'Toxoplasmosis (مرض القطط — 2 Forms)',
        items: [
          '<b>1. Congenital:</b> transplacental → <b>repeated abortion</b>.',
          '<b>2. Acquired:</b> ingestion of <b>oocyst</b> (undercooked meat or cat stool).',
          '<b>Pathology &amp; Dx:</b> Lymphadenopathy (especially <b>cervical</b>), hepatosplenomegaly, <b>microgranulomas</b>. Diagnosed by Serology + <b>Giemsa stain</b>.',
        ],
      },
    ],
  },
  {
    id: 'ch3-inf1',
    part: 'Infectious 1 (أساسيات المحاضرة الأولى)',
    title: 'Infectious 1: Entry, Spread, Blood Syndromes & Toxins',
    tag: 'Ch 3 · المحاضرة 1',
    blocks: [
      {
        label: 'Portals of Entry (5) & Spread Routes (5)',
        items: [
          '<b>Portals (5):</b> Respiratory (inhalation), GIT (ingestion), Skin/mucous breaks, Genitourinary/sexual, Parenteral/Transplacental.',
          '<b>Spread (5):</b> Direct extension, Lymphatics, Bloodstream, Natural passages (bronchi/ureters), Perineural.',
        ],
      },
      {
        label: '5 Blood-borne Bacterial Syndromes',
        items: [
          '<b>1. Bacteremia:</b> transient bacteria in blood without multiplication or toxemia.',
          '<b>2. Septicemia:</b> active multiplication of virulent bacteria + toxins in blood → severe systemic shock, DIC.',
          '<b>3. Toxemia:</b> circulating bacterial toxins without bacteria (Diphtheria, Tetanus).',
          '<b>4. Pyemia:</b> septic emboli producing multiple <b>pyemic abscesses</b> (lungs, liver, brain, kidneys).',
          '<b>5. Sapremia:</b> absorption of putrefactive toxic products from saprophytes acting on dead tissue.',
        ],
      },
      {
        label: 'Exotoxins vs Endotoxins',
        items: [
          '<b>Exotoxins:</b> secreted proteins mainly from <b>Gram (+)</b>, heat-labile, strongly antigenic (form toxoids), specific action.',
          '<b>Endotoxins:</b> LPS cell wall of <b>Gram (−)</b> released on lysis, heat-stable, poorly antigenic, non-specific (fever, shock, DIC).',
        ],
      },
    ],
  },
];

export const TB_LESSONS: LessonItem[] = [
  {
    id: 'tb-granuloma',
    title: '1) Chronic Specific (Granulomatous) Inflammation',
    tag: '4 أمراض فقط في الشابتر',
    blocks: [
      {
        label: 'الـ 4 أمراض المقررة في Ch 4',
        items: [
          '<b>4 Granulomatous diseases:</b> Tuberculosis (TB), Leprosy, Bilharziasis (Schistosomiasis), and Syphilis.',
          '<b>Cellular components (5):</b> Epithelioid cells (activated macrophages), Multinucleated giant cells (Langhans / Foreign body), Lymphocytes, Plasma cells, Fibroblasts.',
        ],
      },
      {
        label: 'Classification of Granulomas',
        items: [
          '<b>1. Infective (Specific):</b> Bacterial (TB, Leprosy, Syphilis, Rhinoscleroma), Parasitic (Bilharziasis), Fungal (Actinomycosis).',
          '<b>2. Non-infective:</b> Immune (Sarcoidosis, Crohn disease) &amp; Foreign-body (suture, talc, silica, urate crystals).',
        ],
      },
    ],
  },
  {
    id: 'tb-disease',
    title: '2) Tuberculosis (Mycobacterium tuberculosis)',
    tag: 'Primary · Spread · Complications',
    blocks: [
      {
        label: "Primary TB Complex (Ghon's Complex)",
        items: [
          '<b>3 Components:</b> (1) <b>Ghon focus</b> (subpleural caseous focus), (2) <b>Tuberculous lymphangitis</b>, (3) <b>Caseating hilar lymphadenitis</b>.',
          '<b>Fates:</b> Healing by <b>fibrosis &amp; calcification</b> (commonest) OR Progression (progressive primary TB, cavitation, bronchopneumonia, pleural effusion, miliary TB).',
        ],
      },
      {
        label: 'Spread Routes (4) & Secondary Pulmonary Complications (6)',
        items: [
          '<b>4 Spread routes:</b> Direct, Lymphatic, Blood (<b>Miliary TB</b> → lungs, liver, spleen, kidneys, meninges, spine/Pott’s disease), Natural passages (bronchi, GIT).',
          '<b>6 Pulmonary TB complications:</b> Hemoptysis (Rasmussen aneurysm), Pneumothorax / Empyema / Fistula, Bronchiectasis, Miliary spread, Cor pulmonale, Secondary amyloidosis.',
        ],
      },
    ],
  },
];

export const LEPROSY_COMPARE: {
  options: SegOption<'tt' | 'll'>[];
  rows: LeprosyRow[];
  complications: string[];
} = {
  options: [
    { id: 'tt', label: 'Tuberculoid (TT)' },
    { id: 'll', label: 'Lepromatous (LL)' },
  ],
  rows: [
    {
      aspect: 'المناعة الخلوية (CMI)',
      tt: 'قوية (Strong cell-mediated immunity) — المرض محدود.',
      ll: 'ضعيفة جداً (Poor CMI) — المرض بينتشر بسرعة.',
    },
    {
      aspect: 'تحت الميكروسكوب (Microscopic)',
      tt: 'Well-formed epithelioid granuloma + Langhans giant cells + <b>few bacilli</b>.',
      ll: 'Diffuse foamy macrophages (<b>Virchow / Lepra cells</b>) مليانة bacilli (<b>Globi</b>).',
    },
    {
      aspect: 'الأعراض والآفات (Lesions)',
      tt: 'Few well-defined hypopigmented anesthetic patches + early thickened peripheral nerves.',
      ll: 'Multiple symmetrical nodules → <b>Leonine facies</b> (وجه الأسد) + madarosis + saddle nose + late glove-and-stocking anesthesia.',
    },
    {
      aspect: 'Lepromin Test',
      tt: '<b>Positive (+ve)</b>',
      ll: '<b>Negative (−ve)</b>',
    },
  ],
  complications: [
    'Peripheral nerve destruction → trophic ulcers &amp; auto-amputation of digits',
    'Blindness (corneal / uveal involvement)',
    'Saddle nose &amp; palatal perforation',
    'Testicular atrophy → sterility &amp; gynecomastia',
    'Secondary amyloidosis',
  ],
};

export const SCHISTO_REACTION: SchistoReactionItem[] = [
  {
    stage: 'Cercaria (Infective stage)',
    tag: 'في المية الراكدة',
    desc: "Penetrates skin → <b>Swimmer's itch</b> (acute allergic dermatitis: red itchy papules + eosinophils).",
  },
  {
    stage: 'Living Adult Worm',
    tag: 'سؤال أكدت عليه الدكتورة',
    desc: '<b>NO inflammatory reaction</b> because it wears a <b>protective coat</b> of host antigens. Consumes RBCs → <b>bilharzial pigment</b> → hepatosplenomegaly &amp; lymphadenopathy.',
  },
  {
    stage: 'Dead Adult Worm',
    tag: 'سؤال أكدت عليه الدكتورة',
    desc: 'Loses protective coat → severe acute necrotizing reaction (in lung = <b>verminous pneumonia</b>).',
  },
  {
    stage: 'Living Ovum',
    tag: 'تفاعل Granuloma',
    desc: 'Triggers <b>Bilharzial granuloma</b> (central ovum + epithelioid macrophages + lymphocytes + plasma cells + <b>abundant eosinophils</b> + giant cells). Aggregated granulomas = <b>Bilharzioma</b>.',
  },
  {
    stage: 'Dead Ovum',
    tag: 'Calcification',
    desc: 'Undergoes <b>dystrophic calcification</b> (no active inflammation → forms Sandy patches).',
  },
];

export const SCHISTO_COMPARE: {
  options: SegOption<'urinary' | 'intestinal'>[];
  rows: SchistoRow[];
  hepaticAndDx: { portalHtn: string[]; diagnosis: string[] };
} = {
  options: [
    { id: 'urinary', label: 'Urinary (S. haematobium)' },
    { id: 'intestinal', label: 'Intestinal (S. mansoni)' },
  ],
  rows: [
    {
      aspect: 'Anatomical Site',
      urinary: '<b>Posterior wall &amp; trigone</b> of urinary bladder.',
      intestinal: '<b>Rectosigmoid</b> colon (commonest).',
    },
    {
      aspect: 'Histological Layer',
      urinary: '<b>Lamina propria</b> (most vascular), less commonly muscularis.',
      intestinal: '<b>Submucosa</b> (most vascular), less commonly muscularis/serosa.',
    },
    {
      aspect: 'Pathological Lesions',
      urinary:
        '1. Early (congestion, edema, petechiae)<br>2. <b>Sandy patches</b> (dirty yellow calcified ova — <i>more common in urinary</i>)<br>3. Bilharzial ulcers (+ terminal hematuria)<br>4. Bilharzial polyps (less common than colon)<br>5. Fibrosis &amp; urothelial changes (squamous metaplasia)',
      intestinal:
        '1. Early (congestion, edema, petechiae)<br>2. Sandy patches (less common)<br>3. <b>Bilharzial polyps</b> (<b>most common lesion</b> in colon)<br>4. Bilharzial ulcers<br>5. <b>Bilharzioma</b> (<i>mimics cancer clinically</i>)<br>6. Fibrosis → <b>Closed intestinal bilharziasis</b> (diagnose by <b>rectal snip</b>)',
    },
    {
      aspect: 'Complications & Spread',
      urinary:
        '1. Anemia · 2. Stone formation · 3. 2ry bacterial infection<br>4. Fistula (vesico-vaginal / vesico-rectal)<br>5. Bladder neck obstruction → hydronephrosis → <b>renal failure</b><br>6. <b>Carcinoma of bladder</b> (<b>Squamous cell CA &amp; Adenocarcinoma</b> — most serious!) + Systemic spread → <b>Lung</b>',
      intestinal:
        '1. Anemia · 2. Bilharzial dysentery (2nd cause after amebiasis)<br>3. Pericolitis · 4. Stricture &amp; intestinal obstruction (fibrosis/polyps)<br>5. Portal spread → <b>Liver</b><br>⚠️ <b>NO definite relation</b> to colorectal carcinoma!',
    },
  ],
  hepaticAndDx: {
    portalHtn: [
      '<b>1. Splenomegaly</b> (congestive / bilharzial).',
      '<b>2. Ascites.</b>',
      '<b>3. Portosystemic anastomoses (3 sites):</b> Esophageal varices (hematemesis &amp; melena), Piles (bleeding per rectum), Caput medusae (around umbilicus).',
      '<b>4. Portal vein thrombosis.</b>',
    ],
    diagnosis: ['Urine / Stool analysis (spined ova)', 'Rectal snip (essential for closed intestinal)', 'Serological tests'],
  },
};

export const SYPHILIS_DATA: {
  intro: string[];
  stages: SyphilisStage[];
} = {
  intro: [
    '<b>Organism:</b> Chronic specific granulomatous venereal (STD) disease caused by spirochete <b>Treponema pallidum</b> (spiral bacteria).',
    '<b>Acquired transmission (3):</b> Sexual intercourse (commonest), Intimate person-to-person contact, Infected blood transfusion.',
    '<b>Congenital transmission:</b> Materno-fetal (<b>transplacental</b>) transmission <b>after the 4th month</b> of gestation.',
  ],
  stages: [
    {
      id: 'primary',
      label: 'Primary (2–4w)',
      title: '1. Primary Syphilis (2–4 weeks)',
      items: [
        '<b>Syphilitic Chancre:</b> genital or extragenital (lip, tongue, finger); starts as red papule → central painless ulcer.',
        '<b>Regional lymphadenitis.</b>',
        '<b>معلومة مهمة:</b> Heals spontaneously <b>without scarring</b> even if untreated.',
      ],
    },
    {
      id: 'secondary',
      label: 'Secondary (2–3m)',
      title: '2. Secondary Syphilis (2–3 months — 3 Sites)',
      items: [
        '<b>1. Skin (4 lesions):</b> Generalized skin rash (macules, papules, pustules), Alopecia, <b>Condyloma lata</b> (moist flat anogenital plaques), Leukoderma (large white patches).',
        '<b>2. Mucous membranes (2 lesions):</b> Mucous patches + <b>Snail-track ulcers</b>.',
        '<b>3. Lymph nodes:</b> <b>Generalized painless lymphadenopathy</b>.',
      ],
    },
    {
      id: 'tertiary',
      label: 'Tertiary (Years)',
      title: '3. Tertiary Syphilis (After years — 2 Forms)',
      items: [
        '<b>1. Localized — Syphilitic Gumma:</b> Rubbery mass with central necrosis + ulceration (liver, testis, bone, palate, brain).',
        '<b>2. Diffuse syphilitic reaction:</b> Affecting <b>Cardiovascular system (CVS)</b> &amp; <b>Nervous system (CNS)</b> (endarteritis obliterans + plasma/lymphocytes).',
      ],
    },
    {
      id: 'congenital',
      label: 'Congenital',
      title: '4. Congenital Syphilis (4 Outcomes)',
      items: [
        '<b>Outcomes (4):</b> (1) Abortion, (2) Stillbirth, (3) Early (&lt; 2 years), (4) Late (&gt; 2 years).',
        '<b>Early (&lt; 2 yrs):</b> Resembles 2ry acquired (rash, condyloma lata, mucous patches, painless LN; <i>NO alopecia/leukoderma</i>) + <b>4 specific signs:</b> <b>Syphilitic rhagades</b>, <b>Pneumonia alba</b>, <b>Syphilitic liver cirrhosis</b>, <b>Syphilitic epiphysitis</b>.',
        "<b>Late (&gt; 2 yrs — 7 stigmata):</b> <b>Saddle-shaped nose</b> · <b>Hutchinson's teeth</b> · <b>Perforation of palate</b> · <b>Interstitial keratitis → corneal opacity</b> · <b>8th nerve deafness</b> <i>(Triad = Teeth + Keratitis + Deafness)</i> · <b>Sabre/Sword tibia</b> · <b>Clutton's joints</b>.",
      ],
    },
  ],
};
