# -*- coding: utf-8 -*-
"""
Reconstructs the PT11 Pathology II Final Exam (`/year-3/pathology/final-pt11`,
tab label: `امتحان PT11`) from the Ultradata PT11 Telegram recall thread:
  - 98 text comments & captions (`pt11_comments_readable.txt`)
  - 92 Media Viewer photos (Yousef Hassan exam screenshots #1-#4, Menna Mostafa's
    98-question handwritten list #5-#9, and highlighted textbook screenshots #10-#92)

Each question records its exact source match against:
  - `year-3__pathology__expected.json` (150 highest-frequency questions)
  - `year-3__pathology__final.json`    (303-question comprehensive previous finals bank)
and asserts every match_id against the real JSON files.
"""

import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
EXAMS_DIR = os.path.join(REPO_ROOT, 'public', 'data', 'exams')


# Exact PT11 questions reconstructed from Menna Mostafa (#1-#98) + verified extra
# screenshots & comment threads. Overlap flags verified strictly against real JSON IDs:
#   overlap: 'expected' | 'final_only' | 'new'
PT11_QUESTIONS = [
    # =========================================================================
    # CH 1: NUTRITIONAL DISORDERS (Menna #1-#8 + Photo #42 skull deformities)
    # =========================================================================
    {
        'id': 'pt11-01', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Vitamin K',
        'origin': 'كراسة PT11 (#1) · صورة #40',
        'overlap': 'final_only', 'match_id': 'nut-15',
        'text': 'Defective formation of prothrombin resulting in haemorrhagic tendency and prolonged bleeding occurs in deficiency of:',
        'options': ['Vitamin A', 'Vitamin C', 'Vitamin D', 'Vitamin K'],
        'correctIndex': 3,
        'explanation': 'نقص <b>Vitamin K</b> يسبب خلل تكوين الـ Prothrombin وميل للنزيف المطوّل (صورة #40).',
    },
    {
        'id': 'pt11-02', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Vitamin K',
        'origin': 'كراسة PT11 (#2) · صورة #40',
        'overlap': 'new', 'match_id': None,
        'text': 'Vitamin K deficiency may occur due to prolonged use of:',
        'options': ['Broad-spectrum antibiotics', 'Antihistamines', 'Antacids', 'Vitamin C supplements'],
        'correctIndex': 0,
        'explanation': 'الاستخدام المطوّل للـ <b>broad-spectrum antibiotics</b> يقتل بكتيريا الأمعاء المُصنّعة لفيتامين K (صورة #40 — جديدة كسؤال مستقل عن بنك الفاينالات).',
    },
    {
        'id': 'pt11-03', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Vitamin K',
        'origin': 'كراسة PT11 (#3) · صورة #40',
        'overlap': 'expected', 'match_id': 'nut-06',
        'text': 'Vitamin K deficiency occurs in cases of:',
        'options': ['Haemolytic jaundice', 'Obstructive jaundice', 'Hepatitis A only', 'Diabetes mellitus'],
        'correctIndex': 1,
        'explanation': 'في <b>Obstructive jaundice</b> لا تصل أملاح الصفراء (Bile) للأمعاء فلا يُمتص فيتامين K الذائب في الدهون (صورة #40).',
    },
    {
        'id': 'pt11-04', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Vitamin C (Scurvy)',
        'origin': 'كراسة PT11 (#4) · صورة #41',
        'overlap': 'expected', 'match_id': 'nut-17',
        'text': 'Vitamin C deficiency (scurvy) leads to defective formation of:',
        'options': ['Prothrombin', 'Rhodopsin', 'Ground substance and collagen', 'Osteoid mineralization'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #41): نقص Vitamin C يسبب <b>defective formation of ground substance and collagen</b> ← كسور وضعف التئام الجروح ونزيف نقطي (Petechial haemorrhages).',
    },
    {
        'id': 'pt11-05', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Rickets',
        'origin': 'كراسة PT11 (#5) · صورة #43',
        'overlap': 'final_only', 'match_id': 'nut-08',
        'text': 'A malformation of the chest characterized by flattening of chest sides and forward protrusion of the sternum and ribs is called:',
        'options': ["Harrison's sulcus", 'Rachitic rosary', 'Pigeon chest (pectus carinatum)', 'Craniotabes'],
        'correctIndex': 2,
        'explanation': '<b>Pigeon chest</b> = بروز القص والضلوع للأمام مع تسطح جوانب الصدر (صورة #43).',
    },
    {
        'id': 'pt11-06', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Rickets',
        'origin': 'كراسة PT11 (#6) · صورة #45',
        'overlap': 'expected', 'match_id': 'nut-03',
        'text': 'Which of the following is an extraskeletal lesion in rickets?',
        'options': ['Craniotabes', 'Overweight', 'Trefoil pelvis', 'Pigeon chest'],
        'correctIndex': 1,
        'explanation': 'المظاهر خارج العظمية للكساح (صورة #45): <b>Overweight</b> (قلة حركة وتأخر المشي) و Pot-belly abdomen (وضعف عضلات البطن).',
    },
    {
        'id': 'pt11-07', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Rickets',
        'origin': 'كراسة PT11 (#7) · صورة #44',
        'overlap': 'expected', 'match_id': 'nut-04',
        'text': 'What is the most dangerous skeletal deformity of rickets affecting females (causing future labour problems)?',
        'options': ['Craniotabes', 'Pigeon chest', 'Rachitic rosary', 'Narrow contracted trefoil pelvis'],
        'correctIndex': 3,
        'explanation': '<b>Narrow contracted trefoil pelvis</b> أخطر تشوه يصيب الإناث لأنه يسبب مشاكل الولادة مستقبلاً (صورة #44).',
    },
    {
        'id': 'pt11-08', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Osteomalacia',
        'origin': 'كراسة PT11 (#8) · صورة #46',
        'overlap': 'final_only', 'match_id': 'nut-05',
        'text': 'Bone decalcification in osteomalacia characteristically results in:',
        'options': ['Pigeon chest', 'Lumbar lordosis', 'Craniotabes', 'Frontal bossing'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #46): <b>Osteomalacia</b> في الكبار تسبب Bowing of legs و Trefoil pelvis و <b>Lumbar lordosis</b>.',
    },
    {
        'id': 'pt11-09', 'section': 'nutrition', 'ch_tag': 'Ch 1 · Rickets (Skull)',
        'origin': 'صورة هايلايت #42',
        'overlap': 'final_only', 'match_id': 'nut-12',
        'text': 'Which of the following is a skull deformity seen in rickets?',
        'options': ["Harrison's sulcus", 'Craniotabes (flattening of occipital bones)', 'Rachitic rosary', 'Trefoil pelvis'],
        'correctIndex': 1,
        'explanation': 'صورة #42 علّمت على تشوهات الجمجمة في الكساح: <b>Delayed closure of fontanelles</b>، <b>Delayed eruption of teeth</b>، و <b>Craniotabes</b> (تسطح عظام القفا).',
    },

    # =========================================================================
    # CH 2: GENETICS & CHROMOSOMAL ABERRATIONS (Menna #9-#14 + #97)
    # =========================================================================
    {
        'id': 'pt11-10', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#9) · صورة #48',
        'overlap': 'expected', 'match_id': 'ag-21',
        'text': 'Which of the following is defined as a permanent alteration in the DNA sequence that makes up a gene?',
        'options': ['Deletion', 'Mutation', 'Non-disjunction', 'Translocation'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #48): <b>Mutation</b> = permanent alteration in the DNA sequence that makes up a gene.',
    },
    {
        'id': 'pt11-11', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#10) · صورة #47',
        'overlap': 'expected', 'match_id': 'ag-26',
        'text': 'The normal human somatic cell contains how many pairs of autosomes?',
        'options': ['21 pairs', '22 pairs', '23 pairs', '24 pairs'],
        'correctIndex': 1,
        'explanation': 'الخلية الطبيعية 46 كروموسوم = <b>22 pairs of autosomes (44)</b> + زوج واحد من sex chromosomes (XX أو XY) (صورة #47).',
    },
    {
        'id': 'pt11-12', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#11) · صورة #49',
        'overlap': 'expected', 'match_id': 'ag-02',
        'text': 'Failure of a chromosome pair to separate during cell division is termed:',
        'options': ['Deletion', 'Insertion', 'Non-disjunction', 'Translocation'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #49): <b>Non-disjunction</b> = Failure of a chromosome pair to separate (يسبب تغيّراً عددياً بالكروموسومات).',
    },
    {
        'id': 'pt11-13', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#12)',
        'overlap': 'expected', 'match_id': 'ag-25',
        'text': 'Loss of the whole or part of a chromosome which is fatal due to loss of genetic material is called:',
        'options': ['Deletion', 'Trisomy', 'Translocation', 'Non-disjunction'],
        'correctIndex': 0,
        'explanation': '<b>Deletion</b> قاتل (Fatal) بسبب فقدان جزء من المادة الوراثية.',
    },
    {
        'id': 'pt11-14', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#13) · كومنت #50 و #96',
        'overlap': 'new', 'match_id': None,
        'text': 'Trisomy refers to which of the following changes in genetic material?',
        'options': ['Loss of a chromosome', 'Gain (addition) of an extra chromosome', 'Inversion of a chromosomal segment', 'Decrease in gene activity'],
        'correctIndex': 1,
        'explanation': '<b>Trisomy</b> تعني زيادة/إضافة كروموسوم (gain/increase in chromosomes) — كومنت #50 و #96 أكدوا المعنى في امتحان PT11 (لم تأتِ كسؤال MCQ منفصل ببنك الفاينال السابق).',
    },
    {
        'id': 'pt11-15', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#14) · صورة #50',
        'overlap': 'expected', 'match_id': 'ag-27',
        'text': 'What is the total chromosomal count in patients with Down syndrome (Trisomy 21)?',
        'options': ['45', '46', '47', '48'],
        'correctIndex': 2,
        'explanation': 'متلازمة داون = Trisomy 21 ← إجمالي <b>47 كروموسوم</b> (صورة #50).',
    },
    {
        'id': 'pt11-16', 'section': 'genetics', 'ch_tag': 'Ch 2 · Genetics',
        'origin': 'كراسة PT11 (#97) · صورة #50',
        'overlap': 'expected', 'match_id': 'ag-01',
        'text': '95% of individuals with Down syndrome (Trisomy 21) result from which of the following?',
        'options': ['Deletion', 'Translocation', 'Meiotic non-disjunction', 'Inversion'],
        'correctIndex': 2,
        'explanation': '95% من حالات Down syndrome ناتجة عن <b>meiotic non-disjunction</b> (صورة #50).',
    },

    # =========================================================================
    # CH 3: INFECTIONS — VIRUSES, FUNGI & PROTOZOA (Menna #15-#26 + #98 + #1 Yousef)
    # =========================================================================
    {
        'id': 'pt11-17', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses',
        'origin': 'كراسة PT11 (#98)',
        'overlap': 'new', 'match_id': None,
        'text': 'Viruses are classified primarily according to their:',
        'options': ['Cell wall thickness', 'Type of nucleic acid (DNA or RNA)', 'Motility by flagella', 'Metabolic enzymes'],
        'correctIndex': 1,
        'explanation': 'تُصنّف الفيروسات أساساً حسب نوع الحمض النووي (<b>Nucleic acid: DNA or RNA</b>) — سؤال جديد مقارنة ببنك 2018–2023.',
    },
    {
        'id': 'pt11-18', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses',
        'origin': 'كراسة PT11 (#15) · صورة #51',
        'overlap': 'expected', 'match_id': 'inf-08',
        'text': 'Which of the following is the main tissue reaction caused by papilloma virus?',
        'options': ['Cell necrosis', 'No reaction at all', 'Cell proliferation', 'Caseation necrosis'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #51): <b>Papilloma virus</b> يسبب <b>Cell proliferation</b> (أما Hepatitis virus فيسبب Cell necrosis).',
    },
    {
        'id': 'pt11-19', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses',
        'origin': 'كراسة PT11 (#16) · صورة #53',
        'overlap': 'final_only', 'match_id': 'p24m-37',
        'text': 'Herpes zoster (shingles) is caused by which virus?',
        'options': ['Poliovirus', 'Rabies virus', 'Varicella-zoster virus', 'Human papilloma virus'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #53): <b>Herpes zoster</b> يسببه <b>Varicella-zoster virus</b>.',
    },
    {
        'id': 'pt11-20', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses',
        'origin': 'كراسة PT11 (#17) · صورة #53',
        'overlap': 'expected', 'match_id': 'inf-26',
        'text': 'Which of the following viral diseases is manifested by painful vesicles along the distribution of nerves (dermatomal distribution)?',
        'options': ['Herpes simplex', 'Herpes zoster', 'Poliomyelitis', 'Rabies'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #53): <b>Herpes zoster</b> يتميز ببثور مؤلمة على امتداد توزيع العصب (Dermatomal distribution).',
    },
    {
        'id': 'pt11-21', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses',
        'origin': 'كراسة PT11 (#18) · صورة #53',
        'overlap': 'expected', 'match_id': 'inf-14',
        'text': 'Which fatal viral disease affecting the brain causes painful spasm of the throat termed "hydrophobia"?',
        'options': ['Chickenpox', 'Herpes zoster', 'Poliomyelitis', 'Rabies'],
        'correctIndex': 3,
        'explanation': '<b>Rabies</b> (صورة #53) ينتقل بعضّة الحيوانات المصابة ويسبب <b>Hydrophobia</b>.',
    },
    {
        'id': 'pt11-22', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses (HTLV/HIV)',
        'origin': 'صورة هايلايت #54 + #37',
        'overlap': 'expected', 'match_id': 'inf-22',
        'text': 'AIDS is caused by an RNA retrovirus (HIV) which belongs to which virus family?',
        'options': ['Papilloma virus', 'Human T-cell leukaemia/lymphoma virus (HTLV)', 'Hepatitis B virus (DNA)', 'Varicella-zoster virus'],
        'correctIndex': 1,
        'explanation': 'صورة #54 و #37: فيروس <b>HIV (RNA retrovirus)</b> يتبع عائلة <b>HTLV</b>.',
    },
    {
        'id': 'pt11-23', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses (HIV/AIDS)',
        'origin': 'كراسة PT11 (#20) · صورة #37',
        'overlap': 'final_only', 'match_id': 'p22m-29',
        'text': 'Which of the following malignancies is classically associated with AIDS?',
        'options': ['Osteosarcoma', 'Kaposi sarcoma', 'Chondrosarcoma', 'Basal cell carcinoma'],
        'correctIndex': 1,
        'explanation': 'الأورام المصاحبة لمرض <b>AIDS</b> (صورة #37): <b>Kaposi sarcoma</b> و B-cell lymphoma.',
    },
    {
        'id': 'pt11-24', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Viruses (Transmission)',
        'origin': 'صورة #52',
        'overlap': 'expected', 'match_id': 'p22m-24',
        'text': 'In the textbook classification of viral transmission routes, Rabies virus is listed as an example of:',
        'options': ['Inhalation', 'Ingestion', 'Sexual transmission', 'Bites of vectors'],
        'correctIndex': 3,
        'explanation': 'صورة #52: في تصنيف طرق انتقال الفيروسات بالكتاب يأتي <b>Rabies virus</b> تحت بند <b>Bites of vectors</b>.',
    },
    {
        'id': 'pt11-25', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Protozoa (Malaria)',
        'origin': 'كراسة PT11 (#19) · صورة #60',
        'overlap': 'expected', 'match_id': 'inf-10',
        'text': 'Malaria is transmitted to humans by:',
        'options': ['Ingestion of cysts', 'Bite of infected female Anopheles mosquito (vector)', 'Sexual contact', 'Inhalation of droplets'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #60): <b>bite of infected female Anopheles mosquito</b>.',
    },
    {
        'id': 'pt11-26', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Fungi (Candidiasis)',
        'origin': 'كراسة PT11 (#21) · صورة #55',
        'overlap': 'final_only', 'match_id': 'inf-35',
        'text': 'Oral thrush (commonest form of mucocutaneous candidiasis) consists characteristically of:',
        'options': ['Black eschar', 'Creamy white pseudomembrane', 'Yellowish sandy patches', 'Vesicles along a dermatome'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #55): <b>creamy white pseudomembrane</b> على اللسان وسقف الحلق والغشاء المخاطي للفم.',
    },
    {
        'id': 'pt11-27', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Fungi (Candidiasis)',
        'origin': 'كراسة PT11 (#22) · صورة #56',
        'overlap': 'final_only', 'match_id': 'inf-31',
        'text': 'Candidal (monilial) vaginitis is characterized clinically by:',
        'options': ['Thick, yellow, curdy discharge with itching', 'Watery green discharge without itching', 'Painless ulcer with hard base', 'Blackwater urine'],
        'correctIndex': 0,
        'explanation': '⚠️ تنبيه نص الكتاب حرفياً (صورة #56): مكتوبة في كتاب الكلية <b>"thick, yellow, curdy discharge with itching"</b> (معلومة فارقة للامتحان!).',
    },
    {
        'id': 'pt11-28', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Fungi (Candidiasis)',
        'origin': 'كراسة PT11 (#23) · صورة #57',
        'overlap': 'final_only', 'match_id': 'inf-03',
        'text': 'Which of the following is a common intertriginous site affected by cutaneous candidiasis?',
        'options': ['Scalp', 'Axilla and groin', 'Palms only', 'Cornea'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #57): ثنايا الجلد الرطبة <b>Axilla &amp; groin</b> (و infra/inter-mammary و interdigital).',
    },
    {
        'id': 'pt11-29', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Fungi (Candidiasis)',
        'origin': 'كراسة PT11 (#24) · صورة #58',
        'overlap': 'expected', 'match_id': 'inf-02',
        'text': 'Systemic (disseminated) candidiasis is usually a terminal event occurring in patients with:',
        'options': ['High cellular immunity', 'Impaired immune system', 'Normal healthy adults', 'Iron excess'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #58): <b>Systemic candidiasis</b> ترتبط بضعف المناعة الشديد (<b>impaired immune system</b>).',
    },
    {
        'id': 'pt11-30', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Protozoa (Amoebiasis)',
        'origin': 'سكرينشوت الامتحان #1 (Q44) + كراسة PT11 (#25) · صورة #59',
        'overlap': 'expected', 'match_id': 'inf-12',
        'text': 'Anchovy sauce is a chocolate coloured material that characterize which of the following?',
        'options': ['Amoebic colitis', 'Amoebic liver abscess', 'Bilharzial colitis', 'Tuberculous enteritis'],
        'correctIndex': 1,
        'explanation': 'نقل حرفي من سكرينشوت امتحان (صورة #1 Q44): <b>Amoebic liver abscess</b> (محتوى بني محمر يشبه صلصة الأنشوجة — وليس صديد Pus).',
    },
    {
        'id': 'pt11-31', 'section': 'infectious-general', 'ch_tag': 'Ch 3 · Protozoa (Toxoplasmosis)',
        'origin': 'كراسة PT11 (#26) · صورة #61',
        'overlap': 'final_only', 'match_id': 'inf-37',
        'text': 'Lymph node enlargement (especially cervical), hepatosplenomegaly, and microscopic microgranulomata are characteristic of:',
        'options': ['Amoebiasis', 'Malaria', 'Toxoplasmosis', 'Candidiasis'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب المظلل (صورة #61): <b>Toxoplasmosis</b> (تضخم الغدد الليمفاوية الرقبية + تضخم الكبد والطحال + microgranulomata).',
    },

    # =========================================================================
    # CH 4: GRANULOMAS — TB, LEPROSY, BILHARZIASIS, SYPHILIS (Menna #27-#58 + #95-#96)
    # =========================================================================
    {
        'id': 'pt11-32', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Granuloma',
        'origin': 'كراسة PT11 (#96) · كومنت Enas · صورة #63',
        'overlap': 'new', 'match_id': None,
        'text': 'The lymphoid cells that are usually present in a granuloma are:',
        'options': ['Plasma cells', 'B cells', 'T cells', 'NK cells'],
        'correctIndex': 2,
        'explanation': 'نقل حرفي من كومنت Enas وصورة الكتاب #63: <b>Lymphocytes (mainly T cells)</b> — سؤال جديد لم يرد منفصلاً في بنك 2018–2023.',
    },
    {
        'id': 'pt11-33', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Granuloma',
        'origin': 'صورة هايلايت #65',
        'overlap': 'new', 'match_id': None,
        'text': 'In a granuloma, fibrosis by proliferating fibroblasts at the periphery represents a feature of:',
        'options': ['Necrosis', 'Healing', 'Malignant transformation', 'Acute suppuration'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب المظلل (صورة #65): <b>Fibrosis is a feature of healing</b> — نقطة جديدة ظهرت في هايلايت PT11.',
    },
    {
        'id': 'pt11-34', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'سكرينشوت #4 (Q13) + كراسة PT11 (#27) · صورة #62',
        'overlap': 'expected', 'match_id': 'gr1-33',
        'text': 'What is the disease characterized by "Langhan\'s giant cells"?',
        'options': ['Actinomycosis', 'Leprosy', 'Syphilis', 'Tuberculosis'],
        'correctIndex': 3,
        'explanation': 'نقل حرفي من سكرينشوت Q13 (صورة #4) و #62: <b>Tuberculosis</b>.',
    },
    {
        'id': 'pt11-35', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'سكرينشوت #4 (Q14) + كراسة PT11 (#95) · صورة #64',
        'overlap': 'expected', 'match_id': 'gr-01',
        'text': 'Which of the following is characterized by caseation necrosis?',
        'options': ['Leprosy', 'Rhinoscleroma', 'Syphilis', 'Tuberculosis'],
        'correctIndex': 3,
        'explanation': 'نقل حرفي من سكرينشوت Q14 (صورة #4) و #64: <b>Tuberculosis</b> (Cheese-like central caseation necrosis).',
    },
    {
        'id': 'pt11-36', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#28) · صورة #66',
        'overlap': 'new', 'match_id': None,
        'text': 'Only two types of Mycobacterium tuberculosis cause disease in humans. They are:',
        'options': ['Human and avian', 'Human and bovine', 'Bovine and murine', 'Human and marine'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب المظلل (صورة #66): <b>human and bovine types</b> فقط — سؤال جديد بصيغة مباشرة.',
    },
    {
        'id': 'pt11-37', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كومنت #67 + صورة #67',
        'overlap': 'final_only', 'match_id': 'gr-02',
        'text': 'Primary complex consists of all of the following EXCEPT:',
        'options': ['Tissue of portal of entry', 'Tuberculous lymphangitis', 'Tuberculous lymphadenitis', 'Miliary tuberculosis'],
        'correctIndex': 3,
        'explanation': 'نقل حرفي من كومنت PT11 (#67) وصورة الكتاب #67: مكونات الـ Primary complex ثلاثة فقط ولا تشمل <b>Miliary tuberculosis</b>.',
    },
    {
        'id': 'pt11-38', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#29)',
        'overlap': 'final_only', 'match_id': 'gr-43',
        'text': 'Miliary tuberculosis occurs when which of the following invade the bloodstream?',
        'options': ['Small number of virulent bacilli in high resistance', 'Large number of virulent bacilli in low resistance', 'Dead bacilli only', 'Bovine bacilli in raw milk only'],
        'correctIndex': 1,
        'explanation': 'الـ <b>Miliary TB</b> يحدث عند دخول <b>large number of virulent organisms</b> مع مقاومة منخفضة.',
    },
    {
        'id': 'pt11-39', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#30)',
        'overlap': 'expected', 'match_id': 'gr-07',
        'text': 'Involvement of the lung apex with fibrosis and cavity formation is characteristic of:',
        'options': ['Primary pulmonary tuberculosis', 'Secondary pulmonary tuberculosis', 'Miliary tuberculosis', 'Tuberculoid leprosy'],
        'correctIndex': 1,
        'explanation': '<b>Secondary pulmonary TB</b> يصيب قمة الرئة (Apex) ويتميز بـ fibrosis &amp; cavity formation.',
    },
    {
        'id': 'pt11-40', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#31) · صورة #68',
        'overlap': 'expected', 'match_id': 'gr-06',
        'text': 'Intestinal tuberculosis (tuberculous enteritis) affects mainly which region?',
        'options': ['Rectosigmoid', 'Ileocaecal region', 'Descending colon', 'Duodenum'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #68): <b>ileocaecal region</b> (الغني بالنسيج الليمفاوي).',
    },
    {
        'id': 'pt11-41', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#32) · صورة #69',
        'overlap': 'final_only', 'match_id': 'gr-37',
        'text': 'The source of infection in primary intestinal tuberculosis is:',
        'options': ['Swallowing infected sputum', 'Ingestion of raw milk contaminated by bovine tubercle bacilli', 'Blood transfusion', 'Vector bite'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #69): <b>Ingestion of raw milk contaminated by bovine tubercle bacilli</b>.',
    },
    {
        'id': 'pt11-42', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'سكرينشوت الامتحان #1 (Q45) + كراسة PT11 (#33) · صورة #70',
        'overlap': 'final_only', 'match_id': 'gr-42',
        'text': 'What is the type of tuberculosis that occurs in patient with open pulmonary tuberculosis due to swallowing of his own sputum?',
        'options': ['Primary intestinal', 'Primary pulmonary', 'Secondary intestinal', 'Secondary pulmonary'],
        'correctIndex': 2,
        'explanation': 'نقل حرفي من سكرينشوت Q45 (صورة #1) وصورة #70: <b>Secondary intestinal tuberculosis</b> (ulcerative type).',
    },
    {
        'id': 'pt11-43', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#34) · صورة #71',
        'overlap': 'expected', 'match_id': 'gr-45',
        'text': 'Encysted (caseous) type of tuberculous peritonitis occurs when both resistance of the patient and virulence of the organism are:',
        'options': ['High', 'Low', 'Moderate', 'Absent'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #71): <b>Encysted (caseous) type</b> يحدث عندما تكون المقاومة والضراوة <b>Moderate</b>.',
    },
    {
        'id': 'pt11-44', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis (Pott\'s)',
        'origin': 'كراسة PT11 (#35) + كومنت #72 · صورة #72',
        'overlap': 'final_only', 'match_id': 'msk-16',
        'text': "Tuberculosis of the vertebrae (Pott's disease) differs radiologically from vertebral metastases in:",
        'options': ['Destruction of the intervertebral disc', 'Sparing of the intervertebral disc', 'Affecting the skull only', 'Osteosclerotic bone thickening'],
        'correctIndex': 0,
        'explanation': "صورة #72 وكومنت #72: <b>Pott's disease</b> يدمر الفقرة + <b>intervertebral disc</b>، بعكس الانبثاثات التي تحفظ الغضروف سليماً!",
    },
    {
        'id': 'pt11-45', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Tuberculosis',
        'origin': 'كراسة PT11 (#36) · صورة #73',
        'overlap': 'final_only', 'match_id': 'gr-13',
        'text': 'Cold abscess is defined as accumulation of liquefied caseous material in soft tissues:',
        'options': ['With severe acute inflammatory signs', 'Without any signs of acute inflammation', 'Filled with anchovy sauce', 'Containing sulphur granules'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #73): <b>Cold abscess</b> = تجمّع مادة متجبنة مسالة بالأنسجة الرخوة <b>بدون علامات التهاب حاد</b>.',
    },
    {
        'id': 'pt11-46', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Leprosy',
        'origin': 'كراسة PT11 (#37) + كومنت #75 · صورة #75',
        'overlap': 'expected', 'match_id': 'gr-16',
        'text': 'Which form of leprosy is characterized by large numbers of macrophages with pale foamy cytoplasm (lepra cells) and visceral lesions?',
        'options': ['Tuberculoid leprosy', 'Lepromatous leprosy', 'Borderline leprosy', 'Indeterminate leprosy'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #75) وكومنت #75: <b>Lepromatous leprosy</b> هي الأشد وتتميز بـ <b>pale foamy cytoplasm (lepra cells)</b> و <b>visceral lesions</b>.',
    },
    {
        'id': 'pt11-47', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Leprosy',
        'origin': 'سكرينشوت #2 (Q36) + كراسة PT11 (#38) · صورة #74',
        'overlap': 'expected', 'match_id': 'gr-52',
        'text': 'What is the mildest form of leprosy?',
        'options': ['Borderline leprosy', 'Indeterminate leprosy', 'Lepromatous leprosy', 'Tuberculoid leprosy'],
        'correctIndex': 3,
        'explanation': 'نقل حرفي من سكرينشوت Q36 (صورة #2) و #74: <b>Tuberculoid leprosy</b> (بدون caseation).',
    },
    {
        'id': 'pt11-48', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'سكرينشوت #3 (Q18) + كراسة PT11 (#39) · صورة #83',
        'overlap': 'final_only', 'match_id': 'gr-70',
        'text': 'What is the commonest site of affection in bilharziasis of the large intestine?',
        'options': ['Ascending colon', 'Descending colon', 'Rectosigmoid', 'Transverse colon'],
        'correctIndex': 2,
        'explanation': 'نقل حرفي من سكرينشوت Q18 (صورة #3) و #83: <b>Rectosigmoid</b>.',
    },
    {
        'id': 'pt11-49', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#40) + رد #95 · صورة #76',
        'overlap': 'final_only', 'match_id': 'gr-66',
        'text': 'Living Bilharzia worms do not produce a tissue reaction because they:',
        'options': ['Are dead before reaching vessels', 'Acquire a protective coat from host antigens', 'Are destroyed immediately by neutrophils', 'Stay only inside the colon lumen'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #76): لا تُحدث الديدان الحية تفاعلاً لأنها <b>acquire a protective coat from host antigens</b> (فلا يتعرف عليها جهاز المناعة كجسم غريب).',
    },
    {
        'id': 'pt11-50', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#41) · صورة #77 و #87',
        'overlap': 'expected', 'match_id': 'gr-23',
        'text': 'Dead Bilharzia worms reaching the lung cause severe allergic inflammation and vascular necrosis termed:',
        'options': ["Swimmer's itch", 'Verminous pneumonia', 'Sandy patches', 'Bilharzioma'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #77 و #87): الديدان الميتة في الرئة تسبب <b>verminous pneumonia</b>.',
    },
    {
        'id': 'pt11-51', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#42) · صورة #79',
        'overlap': 'expected', 'match_id': 'gr-65',
        'text': 'In bilharziasis of the urinary bladder, ova are deposited mainly in the:',
        'options': ['Serosa', 'Lamina propria', 'Submucosa', 'Musculosa'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #79): في المثانة البولية تُرسب البويضات أساساً في <b>lamina propria</b> (أما في القولون ففي submucosa!).',
    },
    {
        'id': 'pt11-52', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#43) · صورة #81',
        'overlap': 'expected', 'match_id': 'gr2-36',
        'text': 'Sandy patches in urinary bilharziasis appear grossly as:',
        'options': ['Finger-like processes', 'Yellowish granules', 'Anchovy sauce ulcers', 'Black spots'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #81): <b>yellowish granules</b> ناتجة عن ترسيب بويضات متكلسة محاطة بتليف.',
    },
    {
        'id': 'pt11-53', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#44) · صورة #82',
        'overlap': 'new', 'match_id': None,
        'text': 'Bilharzial polyps are described morphologically as:',
        'options': ['Flat yellowish granules', 'Finger-like processes with a granulation tissue core', 'Flask-shaped ulcers', 'Painless punched-out ulcers'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #82): <b>finger-like processes</b> ذات لب من نسيج حبيبي بلهارسي مغطى بمخاطية متضخمة.',
    },
    {
        'id': 'pt11-54', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كومنت Enas · صورة #84',
        'overlap': 'expected', 'match_id': 'gr-31',
        'text': 'The most common intestinal lesion in bilharzial colitis is:',
        'options': ['Sandy patches', 'Bilharzial polyps', 'Ulcers', 'Bilharzioma'],
        'correctIndex': 1,
        'explanation': 'نقل حرفي من كومنت Enas وصورة الكتاب #84: <b>Bilharzial polyps</b> هي الأشيع في البلهارسيا المعوية.',
    },
    {
        'id': 'pt11-55', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#45) · صورة #80',
        'overlap': 'final_only', 'match_id': 'gr-26',
        'text': 'Terminal haematuria in urinary bilharziasis results from:',
        'options': ['Rupture of oesophageal varices', 'Contraction of bladder at end of micturition squeezing ova out with bleeding', 'Rupture of internal piles', 'Destruction of renal cortex'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #80): انقباض المثانة في نهاية التبول يعصر البويضات للخارج فيحدث <b>terminal haematuria</b>.',
    },
    {
        'id': 'pt11-56', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'صورة هايلايت #78',
        'overlap': 'new', 'match_id': None,
        'text': 'Most deposited Bilharzia ova escaping in urine and stools cause recurrent bleeding mainly due to:',
        'options': ['Portal vein thrombosis', 'Injury by spines of the ova', 'Exotoxins secreted by worms', 'Calcification of submucosa'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب المظلل (صورة #78): <b>recurrent bleeding due to injury by spines of the ova</b> — نقطة جديدة ظهرت بالهايلايت.',
    },
    {
        'id': 'pt11-57', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#46) · صورة #83',
        'overlap': 'expected', 'match_id': 'gr-65',
        'text': 'In intestinal bilharziasis (bilharzial colitis), ova are deposited mainly in the:',
        'options': ['Lamina propria', 'Submucosa', 'Serosa', 'Muscularis mucosae only'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #83): في القولون تُرسب البويضات أساساً في <b>submucosa</b>.',
    },
    {
        'id': 'pt11-58', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#47) · صورة #86',
        'overlap': 'new', 'match_id': None,
        'text': 'Rupture of oesophageal varices in portal hypertension leads characteristically to:',
        'options': ['Haemoptysis', 'Haematemesis', 'Terminal haematuria', 'Epistaxis'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #86): <b>haematemesis</b> (قيء دم) — بخلاف الـ piles اللي بتعمل bleeding per rectum.',
    },
    {
        'id': 'pt11-59', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#48)',
        'overlap': 'expected', 'match_id': 'gr-30',
        'text': 'Portal hypertension occurs as a complication of bilharzial fibrosis affecting the:',
        'options': ['Urinary bladder', 'Lung', 'Liver', 'Kidney'],
        'correctIndex': 2,
        'explanation': 'التليف الكبدي البلهارسي (<b>Liver</b> — من بلهارسيا الأمعاء <i>S. mansoni</i>) هو سبب الـ Portal hypertension.',
    },
    {
        'id': 'pt11-60', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Bilharziasis',
        'origin': 'كراسة PT11 (#49) + كومنت #85 و #94 · صورة #85',
        'overlap': 'expected', 'match_id': 'gr-32',
        'text': 'In closed intestinal bilharziasis, to detect trapped ova we use:',
        'options': ['Stool analysis', 'X-ray', 'Rectal snip', 'Urine analysis'],
        'correctIndex': 2,
        'explanation': 'كومنت #85 و #94 وصورة #85: بسبب التليف (Fibrosis) لا تظهر البويضات بالبراز وتُشخّص بـ <b>Rectal snip</b>.',
    },
    {
        'id': 'pt11-61', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#50) · صورة #88',
        'overlap': 'final_only', 'match_id': 'gr-17',
        'text': 'The typical lesion of primary syphilis appearing on genitals or extra-genital sites is called:',
        'options': ['Gumma', 'Chancre', 'Condyloma lata', 'Rhagades'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #88): <b>Chancre</b> هو الآفة المميزة للزهري الأولي ويظهر خلال <b>2–4 weeks</b>.',
    },
    {
        'id': 'pt11-62', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'صورة هايلايت #88',
        'overlap': 'new', 'match_id': None,
        'text': 'The primary syphilitic chancre typically appears how long after exposure to infection?',
        'options': ['2–3 days', '2–4 weeks', '2–3 months', '2–4 years'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب المظلل (صورة #88): <b>2–4 weeks</b> بعد العدوى (بينما الثانوي 2–3 months!).',
    },
    {
        'id': 'pt11-63', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#51) · صورة #89',
        'overlap': 'new', 'match_id': None,
        'text': 'Secondary acquired syphilis typically appears how long after exposure due to inadequate treatment?',
        'options': ['2–4 weeks', '2–3 months', '2–5 years', '10–20 years'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب المظلل (صورة #89): <b>2–3 months</b> بعد التعرض — نقطة جديدة لم تظهر منفصلة في 2018–2023.',
    },
    {
        'id': 'pt11-64', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#52) · صورة #90',
        'overlap': 'final_only', 'match_id': 'p22m-26',
        'text': 'In tertiary acquired syphilis, diffuse syphilitic reaction predominantly affects which systems?',
        'options': ['Respiratory and GIT', 'Cardiovascular and nervous systems', 'Renal and urinary systems', 'Musculoskeletal and endocrine systems'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #90): <b>cardiovascular and nervous systems (CVS &amp; CNS)</b>.',
    },
    {
        'id': 'pt11-65', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#53)',
        'overlap': 'final_only', 'match_id': 'wr-syph-early',
        'text': 'Which of the following is an early manifestation of congenital syphilis (< 2 years)?',
        'options': ['Skin rash', 'Sabre tibia', "Clutton's joint", "Hutchinson's teeth"],
        'correctIndex': 0,
        'explanation': '<b>Skin rash</b> (مع rhagades و pneumonia alba و epiphysitis) من المظاهر المبكرة للزهري الخلقي.',
    },
    {
        'id': 'pt11-66', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#54)',
        'overlap': 'final_only', 'match_id': 'wr-syph-early',
        'text': 'All of the following are early manifestations of congenital syphilis EXCEPT:',
        'options': ['Skin rash', 'Syphilitic rhagades', 'Pneumonia alba', 'Chancre'],
        'correctIndex': 3,
        'explanation': '<b>Chancre</b> يخص الزهري المكتسب الأولي (Primary acquired)، وليس الخلقي المبكر!',
    },
    {
        'id': 'pt11-67', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#55)',
        'overlap': 'final_only', 'match_id': 'gr-62',
        'text': 'Syphilitic rhagades (seen in early congenital syphilis) are defined as:',
        'options': ['Radial fissures/scars around the mouth and angles of lips', 'Thickening of the tibia', 'Notched peg-shaped permanent teeth', 'Corneal opacity'],
        'correctIndex': 0,
        'explanation': '<b>Syphilitic rhagades</b> = شقوق/ندبات شعاعية حول الفم في الزهري الخلقي المبكر.',
    },
    {
        'id': 'pt11-68', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#56) + كومنت #93',
        'overlap': 'final_only', 'match_id': 'gr-21',
        'text': 'The late congenital manifestations of syphilis characteristically show in the:',
        'options': ['Eye (interstitial keratitis)', 'Kidney', 'Liver', 'Spleen'],
        'correctIndex': 0,
        'explanation': 'كومنت #93 وكراسة #56: تصيب <b>Eye</b> (interstitial keratitis / corneal opacity ضمن Hutchinson\'s triad).',
    },
    {
        'id': 'pt11-69', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#57) · صورة #92',
        'overlap': 'expected', 'match_id': 'gr-19',
        'text': 'Sabre tibia (sword tibia) in late congenital syphilis means that the tibia is:',
        'options': ['Bent and thickened', 'Short and fractured', 'Hollowed with cysts', 'Absent congenitally'],
        'correctIndex': 0,
        'explanation': 'نص الكتاب (صورة #92): <b>The tibia is bent and thickened</b>.',
    },
    {
        'id': 'pt11-70', 'section': 'granulomas', 'ch_tag': 'Ch 4 · Syphilis',
        'origin': 'كراسة PT11 (#58) · صورة #91',
        'overlap': 'expected', 'match_id': 'gr-20',
        'text': "Hutchinson's teeth are described as:",
        'options': ['Large, smooth, crowded teeth', 'Small, notched, widely spaced, peg-shaped permanent teeth', 'Absent deciduous teeth', 'Loose bleeding gums'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #91): <b>small, notched, widely spaced, peg-shaped permanent teeth</b>.',
    },

    # =========================================================================
    # CH 5: NEOPLASIA & CARCINOGENESIS (Menna #59-#80 + #22 fibroma + #31 staging)
    # =========================================================================
    {
        'id': 'pt11-71', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Nomenclature',
        'origin': 'كراسة PT11 (#59) · صورة #21',
        'overlap': 'final_only', 'match_id': 'neo-13',
        'text': 'The common term used for all malignant tumours (meaning crab) is:',
        'options': ['Sarcoma', 'Carcinoma', 'Cancer', 'Adenoma'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #21): <b>Cancer</b> (بمعنى سرطان/سلطعون لأنها تلتصق بالعضو بشدة).',
    },
    {
        'id': 'pt11-72', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Benign vs Malignant',
        'origin': 'كراسة PT11 (#60) + كومنت #97 · صورة #19',
        'overlap': 'new', 'match_id': None,
        'text': 'Benign tumours differ from malignant tumours in that:',
        'options': ['Malignant tumours are always localized', 'Benign tumours lead to death', 'Malignant tumours invade and destroy surrounding tissues', 'Benign tumours grow rapidly'],
        'correctIndex': 2,
        'explanation': 'إعادة بناء كومنت #97 وصورة #19: الإجابة الصحيحة <b>Malignant tumours invade and destroy surrounding tissues</b> (ويمكن أن تسبب الوفاة). (رد #98 التبس عليه السؤال بسبب خطأ مطبعي أو تذكر جزئي لصيغة السؤال).',
    },
    {
        'id': 'pt11-73', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Nomenclature',
        'origin': 'كراسة PT11 (#61) · صورة #20',
        'overlap': 'expected', 'match_id': 'neo-01',
        'text': 'Malignant tumours of mesenchymal (connective tissue) origin are called:',
        'options': ['Carcinomas', 'Sarcomas', 'Papillomas', 'Adenomas'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #20): <b>Sarcomas</b> = Malignant tumours of mesenchymal (connective tissue) origin.',
    },
    {
        'id': 'pt11-74', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Nomenclature',
        'origin': 'كراسة PT11 (#62) · صورة #22',
        'overlap': 'final_only', 'match_id': 'p23m-33',
        'text': 'A benign tumour of fat (lipid) cells is called:',
        'options': ['Liposarcoma', 'Lipoma', 'Fibroma', 'Osteoma'],
        'correctIndex': 1,
        'explanation': 'جدول التسمية (صورة #22): Fat cells + benign = <b>Lipoma</b>.',
    },
    {
        'id': 'pt11-75', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Nomenclature',
        'origin': 'كابتشن #15 · صورة #22',
        'overlap': 'new', 'match_id': None,
        'text': 'A benign tumour of fibrous tissue is called:',
        'options': ['Fibrosarcoma', 'Lipoma', 'Fibroma', 'Chondroma'],
        'correctIndex': 2,
        'explanation': 'مذكور مباشرة في تعليق الصورة #22: <b>Fibroma</b> (Fibrous tissue + benign).',
    },
    {
        'id': 'pt11-76', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Nomenclature',
        'origin': 'كراسة PT11 (#63) · صورة #22',
        'overlap': 'new', 'match_id': None,
        'text': 'The prefix used for a tumour originating from cartilage is:',
        'options': ['Osteo-', 'Fibro-', 'Lipo-', 'Chondro-'],
        'correctIndex': 3,
        'explanation': '<b>Chondro-</b> تعني غضروف (Cartilage) مثل Chondroma / Chondrosarcoma (صورة #22).',
    },
    {
        'id': 'pt11-77', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#64) · صورة #34',
        'overlap': 'expected', 'match_id': 'neo-12',
        'text': 'The term "Metastasis" means:',
        'options': ['Local expansion only', 'Transformation of residence (spread from primary site to other parts)', 'Benign cell proliferation', 'Decreased mitotic activity'],
        'correctIndex': 1,
        'explanation': '<b>Transformation of residence</b> — انتشار الخلايا السرطانية من الموقع الأولي لمواقع بعيدة (صورة #34).',
    },
    {
        'id': 'pt11-78', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#65) · صورة #23',
        'overlap': 'expected', 'match_id': 'neo-25',
        'text': 'Metastases from malignant tumours of organs drained by the portal circulation are formed mainly in the:',
        'options': ['Lung', 'Brain', 'Liver', 'Spleen'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #23): الوريد البابي يصب في <b>Liver</b>.',
    },
    {
        'id': 'pt11-79', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#66) · صورة #25',
        'overlap': 'final_only', 'match_id': 'msk-17',
        'text': 'Metastases occurring in bone from all carcinomas are generally ______, EXCEPT prostatic carcinoma which are osteosclerotic:',
        'options': ['Osteosclerotic', 'Osteolytic (cause bone dissolution)', 'Chondroid', 'Benign'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #25): جميعها <b>osteolytic</b> ما عدا البروستاتا فهي <b>osteosclerotic</b>.',
    },
    {
        'id': 'pt11-80', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#67) + كابتشن #17 · صورة #24',
        'overlap': 'expected', 'match_id': 'neo-08',
        'text': 'Which of the following is one of the 4 main sites for metastases (LLBB)?',
        'options': ['Spleen', 'Heart', 'Brain (and Lung, Liver, Bone)', 'Bowel'],
        'correctIndex': 2,
        'explanation': 'كابتشن #17 وصورة #24: الأربعة الأساسية هي <b>Lung, Liver, Bone, Brain (LLBB)</b> — وليست Bowel أو Spleen أو Heart.',
    },
    {
        'id': 'pt11-81', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#68)',
        'overlap': 'expected', 'match_id': 'neo-07',
        'text': 'Which of the following is NOT a common site of metastases?',
        'options': ['Lung', 'Liver', 'Brain', 'Spleen'],
        'correctIndex': 3,
        'explanation': 'الطحال (<b>Spleen</b>) والقلب والعضلات الهيكلية من الأماكن النادر جداً إصابتها بالانبثاثات.',
    },
    {
        'id': 'pt11-82', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#69) · صورة #26',
        'overlap': 'final_only', 'match_id': 'neo-26',
        'text': 'Tumour spread across serous walls of coelomic cavities (peritoneum, pleura, pericardium), e.g., Krukenberg tumour, is called:',
        'options': ['Direct implantation', 'Transluminal implantation', 'Transcoelomic spread', 'Lymphatic spread'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #26): <b>Transcoelomic spread</b> (مثل Krukenberg tumour من المعدة للمبيضين).',
    },
    {
        'id': 'pt11-83', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#70) · صورة #27',
        'overlap': 'new', 'match_id': None,
        'text': 'Transfer of cancer from the lower lip to the opposing upper lip by direct contact is called:',
        'options': ['Transcoelomic spread', 'Direct implantation', 'Transluminal implantation', 'Blood spread'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #27): <b>Direct implantation</b> (مثال الشفة السفلى إلى العليا).',
    },
    {
        'id': 'pt11-84', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Spread & Metastasis',
        'origin': 'كراسة PT11 (#71) · صورة #28',
        'overlap': 'final_only', 'match_id': 'neo-11',
        'text': 'Malignant cells detached from the renal pelvis becoming implanted in the urinary bladder mucosa represent:',
        'options': ['Transcoelomic spread', 'Direct implantation', 'Transluminal implantation', 'Lymphatic spread'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #28): <b>Transluminal implantation</b> (عبر تجويف الحالب من حوض الكلية للمثانة).',
    },
    {
        'id': 'pt11-85', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Grading & Staging',
        'origin': 'كراسة PT11 (#72) · صورة #29',
        'overlap': 'expected', 'match_id': 'neo-18',
        'text': 'Tumour grading is defined as:',
        'options': ['Extent of spread within the patient', 'Degree of differentiation of the tumour cells', 'Number of mitoses only', 'Size of the patient'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #29): <b>degree of differentiation</b> (درجة تشابه الخلايا الورمية بالأصل الطبيعي).',
    },
    {
        'id': 'pt11-86', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Grading & Staging',
        'origin': 'كراسة PT11 (#73) + كومنت #6 · صورة #30',
        'overlap': 'new', 'match_id': None,
        'text': 'An intermediate grade (moderately differentiated) tumour is classified as:',
        'options': ['Grade I', 'Grade II', 'Grade III', 'Grade IV'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #30) وكومنت #6: <b>Grade II = moderately differentiated</b> (خطورة متوسطة).',
    },
    {
        'id': 'pt11-87', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Grading & Staging',
        'origin': 'صورة هايلايت #31',
        'overlap': 'expected', 'match_id': 'neo-19',
        'text': 'The extent of spread of a malignant tumour within the patient is defined as:',
        'options': ['Grading', 'Staging', 'Initiation', 'Metaplasia'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #31): <b>Staging</b> = extent of spread of the tumour within the patient (Stages 0–4).',
    },
    {
        'id': 'pt11-88', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#74) · صورة #32',
        'overlap': 'expected', 'match_id': 'neo-20',
        'text': 'The stage of carcinogenesis involving certain irreversible changes (mutation) in the genome of cells is called:',
        'options': ['Initiation', 'Promotion', 'Metastasis', 'Hyperplasia'],
        'correctIndex': 0,
        'explanation': 'نص الكتاب (صورة #32): <b>1. Initiation</b> = irreversible changes in the genome of cells.',
    },
    {
        'id': 'pt11-89', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#75) · صورة #33',
        'overlap': 'expected', 'match_id': 'neo-05',
        'text': 'The second stage of carcinogenesis in which there is proliferation (repeated division) of initiated cells is:',
        'options': ['Initiation', 'Promotion', 'Progression', 'Metastasis'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #33): <b>2. Promotion</b> = proliferation (repeated division) of initiated cells.',
    },
    {
        'id': 'pt11-90', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#76) · صورة #35',
        'overlap': 'final_only', 'match_id': 'neo-21',
        'text': 'Aflatoxins (produced by Aspergillus flavus) are examples of:',
        'options': ['Physical carcinogens', 'Chemical carcinogens', 'Viral carcinogens', 'Hormonal promoters'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #35): <b>Chemical carcinogens</b> (مع 3,4-benzpyrene).',
    },
    {
        'id': 'pt11-91', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#77) · صورة #36',
        'overlap': 'expected', 'match_id': 'neo-22',
        'text': 'Prolonged exposure to ultraviolet (UV) rays can cause:',
        'options': ['Gastric cancer', 'Colorectal cancer', 'Skin malignancy (BCC, SCC, melanoma)', 'Osteosarcoma'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #36): <b>skin malignancy</b> (basal cell, squamous cell, melanoma).',
    },
    {
        'id': 'pt11-92', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#78) · صورة #36',
        'overlap': 'new', 'match_id': None,
        'text': 'Which of the following is an example of a physical carcinogen linked to leukemia, osteosarcoma, and lung cancer?',
        'options': ['Aflatoxins', 'Ionizing radiations', 'Smoked fish', 'High-fat diet'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #36): <b>Ionizing radiations</b> (سؤال جديد بصيغته المحددة).',
    },
    {
        'id': 'pt11-93', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#79) · صورة #39',
        'overlap': 'new', 'match_id': None,
        'text': 'Diet rich in smoked fish is specifically related to:',
        'options': ['Colorectal cancer', 'Gastric cancer', 'Thyroid carcinoma', 'Urinary bladder cancer'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #39): <b>smoked fish → gastric cancer</b> (أما high fat diet → colorectal cancer) — سؤال جديد تماماً مقارنة بـ 2018–2023!',
    },
    {
        'id': 'pt11-94', 'section': 'neoplasia', 'ch_tag': 'Ch 5 · Carcinogenesis',
        'origin': 'كراسة PT11 (#80) + كابتشن #31 · صورة #38',
        'overlap': 'new', 'match_id': None,
        'text': 'Males are generally more susceptible to cancer; however, which carcinoma predominates in females?',
        'options': ['Prostatic carcinoma', 'Thyroid carcinoma', 'Gastric carcinoma', 'Squamous cell lung carcinoma'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #38) وكابتشن #31: <b>thyroid carcinoma</b> — سؤال جديد مقارنة ببنك 2018–2023!',
    },

    # =========================================================================
    # CH 6: MUSCULOSKELETAL — BONES, JOINTS & MUSCLES (Menna #81-#94)
    # =========================================================================
    {
        'id': 'pt11-95', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Disorders',
        'origin': 'كراسة PT11 (#81) + كابتشن #3 · صورة #10',
        'overlap': 'expected', 'match_id': 'msk-01',
        'text': 'Abnormalities of bone growth and structure are defined as:',
        'options': ['Osteomyelitis', 'Osteodystrophies', 'Osteoarthritis', 'Myasthenia gravis'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #10): <b>Osteodystrophies</b> = abnormalities of bone growth and structure.',
    },
    {
        'id': 'pt11-96', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Disorders',
        'origin': 'كراسة PT11 (#82) · صورة #11',
        'overlap': 'expected', 'match_id': 'p23b-23',
        'text': 'A benign condition characterized by localized replacement of bone by fibrous connective tissue (whorled pattern with woven bone trabeculae) is:',
        'options': ['Osteosarcoma', 'Fibrous dysplasia', 'Osteomyelitis', 'Osteoclastoma'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #11): <b>Fibrous dysplasia</b> (ترتبط أحياناً بـ Albright syndrome).',
    },
    {
        'id': 'pt11-97', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Disorders',
        'origin': 'كراسة PT11 (#83)',
        'overlap': 'expected', 'match_id': 'msk-02',
        'text': 'All of the following are causes of osteoporosis EXCEPT:',
        'options': ['Post-menopausal state', 'Paralysis / immobilization', 'Corticosteroid therapy', 'Increased physical activity'],
        'correctIndex': 3,
        'explanation': '<b>Increased physical activity</b> يقوّي العظم ويقي من الهشاشة ولا يسببها.',
    },
    {
        'id': 'pt11-98', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Disorders',
        'origin': 'كراسة PT11 (#84) · صورة #12',
        'overlap': 'expected', 'match_id': 'nut-01',
        'text': 'Severe and prolonged hyperparathyroidism results in:',
        'options': ['Fibrous dysplasia', 'Osteitis fibrosa cystica', 'Osteopetrosis', 'Rickets'],
        'correctIndex': 1,
        'explanation': '⚠️ تصحيح من صورة الكتاب #12: <b>hyperparathyroidism</b> (فرط الجار درقية، وليس hyperthyroidism كما ورد سهواً بالكراسة!) يسبب <b>Osteitis fibrosa cystica</b>.',
    },
    {
        'id': 'pt11-99', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Tumours',
        'origin': 'كراسة PT11 (#85)',
        'overlap': 'expected', 'match_id': 'p22m-39',
        'text': 'Which benign bone tumour has a characteristic mushroom-shaped appearance?',
        'options': ['Osteoid osteoma', 'Osteochondroma', 'Osteoclastoma', 'Osteosarcoma'],
        'correctIndex': 1,
        'explanation': '<b>Osteochondroma</b> = mushroom-shaped exostosis (يتكرر في 2022 و 2023 و PT11).',
    },
    {
        'id': 'pt11-100', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Tumours',
        'origin': 'كراسة PT11 (#86) · صورة #13',
        'overlap': 'expected', 'match_id': 'msk-13',
        'text': 'The most common site for osteoclastoma (giant cell tumour) is:',
        'options': ['Around the ankle joint', 'Around the knee joint (distal femur & proximal tibia)', 'Skull bones', 'Ribs'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #13) وتنبيه كابتشن #6: استخدم الاسم <b>Osteoclastoma</b> فقط! وأشيع موقع <b>around the knee joint</b>.',
    },
    {
        'id': 'pt11-101', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Tumours',
        'origin': 'كراسة PT11 (#87) · صورة #13',
        'overlap': 'expected', 'match_id': 'msk-15',
        'text': 'Which locally malignant bone tumour shows a markedly thinned covering cortical bone described as "egg shell-like"?',
        'options': ['Osteochondroma', 'Osteoclastoma', 'Osteoid osteoma', 'Fibrous dysplasia'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #13): <b>Osteoclastoma</b> (egg shell-like thinned cortical bone).',
    },
    {
        'id': 'pt11-102', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Tumours',
        'origin': 'كراسة PT11 (#88) · صورة #13',
        'overlap': 'expected', 'match_id': 'p23b-22',
        'text': 'Which bone tumour has a haemorrhagic, necrotic, and "honey-combed" cut surface?',
        'options': ['Osteosarcoma', 'Osteoclastoma', 'Osteoma', 'Chondroma'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #13): <b>Osteoclastoma</b> (honey-combed / soap-bubble appearance).',
    },
    {
        'id': 'pt11-103', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Tumours',
        'origin': 'كراسة PT11 (#89) · صورة #14',
        'overlap': 'expected', 'match_id': 'msk-04',
        'text': 'What is the most common PRIMARY malignant tumour of bone (sun-ray & Codman\'s triangle)?',
        'options': ['Osteoclastoma', 'Osteochondroma', 'Osteosarcoma (osteogenic sarcoma)', 'Fibrous dysplasia'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #14): <b>Osteosarcoma</b> هو أشيع ورم خبيث أولي بالعظام (بينما الأشيع عموماً Metastases!).',
    },
    {
        'id': 'pt11-104', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Bone Disorders',
        'origin': 'كراسة PT11 (#90) + كابتشن #8 · صورة #15',
        'overlap': 'expected', 'match_id': 'msk-18',
        'text': 'When a bone breaks in an area that is weakened by another disease process, this is termed:',
        'options': ['Stress fracture', 'Pathological fracture', 'Greenstick fracture', 'Comminuted fracture'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب (صورة #15): <b>Pathological fracture</b>.',
    },
    {
        'id': 'pt11-105', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Joints (RA)',
        'origin': 'كراسة PT11 (#91) · صورة #16',
        'overlap': 'expected', 'match_id': 'msk-21',
        'text': 'Rheumatoid arthritis is best described as a:',
        'options': ['Degenerative disease of weight-bearing joints', 'Chronic, systemic autoimmune disease', 'Acute bacterial infection', 'Congenital malformation'],
        'correctIndex': 1,
        'explanation': 'نص الكتاب المظلل (صورة #16): <b>It is a chronic, systemic autoimmune disease.</b>',
    },
    {
        'id': 'pt11-106', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Neuromuscular',
        'origin': 'كراسة PT11 (#92) · صورة #17',
        'overlap': 'expected', 'match_id': 'msk-22',
        'text': 'An autoimmune disease combining symmetric muscle weakness and skin rash is:',
        'options': ['Myasthenia gravis', 'Duchenne muscular dystrophy', 'Dermatomyositis', 'Becker muscular dystrophy'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #17): <b>Dermatomyositis-polymyositis</b> = symmetric muscle weakness + skin rash.',
    },
    {
        'id': 'pt11-107', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Neuromuscular',
        'origin': 'كراسة PT11 (#93) + كابتشن #11 · صورة #18',
        'overlap': 'expected', 'match_id': 'msk-23',
        'text': 'A degenerative X-linked disorder due to deletion of dystrophin causing muscle wasting and replacement of skeletal muscle by adipose tissue is:',
        'options': ['Myasthenia gravis', 'Dermatomyositis', 'Duchenne muscular dystrophy', 'Rheumatoid arthritis'],
        'correctIndex': 2,
        'explanation': 'نص الكتاب (صورة #18) وكابتشن #11: <b>Duchenne muscular dystrophy</b> (غياب Dystrophin ← استبدال العضلات بدهون).',
    },
    {
        'id': 'pt11-108', 'section': 'musculoskeletal', 'ch_tag': 'Ch 6 · Neuromuscular',
        'origin': 'كراسة PT11 (#94)',
        'overlap': 'expected', 'match_id': 'msk-22',
        'text': 'Myasthenia gravis is classified as which type of disorder?',
        'options': ['Autoimmune disease (anti-ACh receptor antibodies)', 'X-linked genetic dystrophy', 'Viral infection', 'Nutritional deficiency'],
        'correctIndex': 0,
        'explanation': '<b>Myasthenia gravis</b> مرض مناعي ذاتي (Autoimmune disease) بأجسام مضادة ضد مستقبلات الأسيتيل كولين.',
    },
]

SECTION_META = [
    ('nutrition', 'Ch 1 · التغذية والفيتامينات', 'Ch 1 · التغذية', '🦴', 'Ch 1 Nutritional Disorders — استرجاع PT11'),
    ('genetics', 'Ch 2 · الوراثة والكروموسومات', 'Ch 2 · الوراثة', '🧬', 'Ch 2 Genetics & Chromosomal Aberrations — استرجاع PT11'),
    ('infectious-general', 'Ch 3 · الفيروسات والفطريات والطفيليات', 'Ch 3 · العدوى', '🦠', 'Ch 3 General, Viral, Fungal & Protozoal — استرجاع PT11'),
    ('granulomas', 'Ch 4 · الأورام الحبيبية (TB / Leprosy / Bilharzia / Syphilis)', 'Ch 4 · الجرانيولوما', '🫁', 'Ch 4 Specific Infective Granulomas — استرجاع PT11'),
    ('neoplasia', 'Ch 5 · الأورام والسرطنة (Neoplasia)', 'Ch 5 · الأورام', '🎯', 'Ch 5 Neoplasia & Carcinogenesis — استرجاع PT11'),
    ('musculoskeletal', 'Ch 6 · العظام والمفاصل والعضلات (MSK)', 'Ch 6 · العظام والمفاصل', '🩺', 'Ch 6 Musculoskeletal Pathology — استرجاع PT11'),
]


def load_id_sets():
    def extract_ids(path):
        d = json.load(open(path, encoding='utf-8'))
        ids = set()
        for s in d['sections']:
            for g in s['mcqGroups']:
                for q in g['questions']:
                    ids.add(q['id'])
            for mb in s.get('matchingBlocks', []):
                for p in mb['pairs']:
                    ids.add(p['id'])
            for w in s['writtenQuestions']:
                ids.add(w['id'])
        return ids

    return (
        extract_ids(os.path.join(EXAMS_DIR, 'year-3__pathology__final.json')),
        extract_ids(os.path.join(EXAMS_DIR, 'year-3__pathology__expected.json')),
    )


def main():
    fin_ids, exp_ids = load_id_sets()
    # Strictly verify overlap tags against actual bank JSONs
    in_exp = 0
    in_fin_only = 0
    new_cnt = 0
    seen_qids = set()
    for q in PT11_QUESTIONS:
        assert q['id'] not in seen_qids, f'Duplicate id {q["id"]}'
        seen_qids.add(q['id'])
        assert 0 <= q['correctIndex'] < len(q['options'])
        ov = q['overlap']
        mid = q['match_id']
        if ov == 'expected':
            assert mid in exp_ids, f'{q["id"]} claims expected match {mid} but not in expected.json!'
            in_exp += 1
        elif ov == 'final_only':
            assert mid in fin_ids and mid not in exp_ids, f'{q["id"]} claims final_only {mid} invalid! (in_fin={mid in fin_ids}, in_exp={mid in exp_ids})'
            in_fin_only += 1
        elif ov == 'new':
            assert mid is None
            new_cnt += 1
        else:
            raise ValueError(f'Unknown overlap {ov}')

    total = len(PT11_QUESTIONS)
    total_repeat = in_exp + in_fin_only

    # Build exam payload grouped by Ch 1..Ch 6 with sequential numbering 1..N
    sections = []
    qnum = 1
    for idx_s, (sid, label, short_label, icon, source) in enumerate(SECTION_META):
        sec_qs = [q for q in PT11_QUESTIONS if q['section'] == sid]
        items = []
        for q in sec_qs:
            ov = q['overlap']
            if ov == 'expected':
                badge = 'high-yield'
                badge_label = '🔥 من الـ 150 الأكثر تكراراً'
            elif ov == 'final_only':
                badge = 'dr'
                badge_label = '📌 مكرر من سنين سابقة'
            else:
                badge = 'imp'
                badge_label = '🆕 نقطة جديدة في PT11'
            items.append({
                'id': q['id'],
                'num': qnum,
                'text': q['text'],
                'options': q['options'],
                'correctIndex': q['correctIndex'],
                'badge': badge,
                'badgeLabel': badge_label,
                'sourceLabel': f"{q['ch_tag']} · {q['origin']}",
                'explanation': q['explanation'],
            })
            qnum += 1

        summary_cards = []
        if idx_s == 0:
            summary_cards.append({
                'id': 'pt11-audit-overview',
                'title': f'تحليل امتحان PT11 الفعلي (تجميع 98 كومنت + 92 صورة هايلايت = {total} سؤال)',
                'badge': '📊 إحصائية التكرار الحقيقية',
                'tone': 'hot',
                'nodes': [
                    {
                        'kind': 'compare',
                        'title': 'هل امتحان PT11 مكرر من السنين اللي فاتت؟',
                        'headers': ['الفئة', 'عدد الأسئلة', 'النسبة', 'الدلالة'],
                        'rows': [
                            ['<b>إجمالي الأسئلة المُسترجعة</b>', f'<b>{total}</b>', '100%', 'مُعاد بناؤها بصيغة الدكتور من 98 كومنت + 92 صورة من الكتاب وسكرينشوتات الامتحان.'],
                            ['<b>موجود في الـ 150 الأكثر تكراراً</b>', f'<b>{in_exp}</b>', f'{in_exp*100/total:.1f}%', 'أسئلة مضمونة من ملف التوقعات مباشرة!'],
                            ['<b>موجود في بنك السنين السابقة (خارج الـ 150)</b>', f'<b>{in_fin_only}</b>', f'{in_fin_only*100/total:.1f}%', 'نقاط مكررة من بنوك 2018–2023 و PT9 Recall.'],
                            ['<b>إجمالي المتكرر من السنين السابقة</b>', f'<b>{total_repeat}</b>', f'<b>{total_repeat*100/total:.1f}%</b>', 'الامتحان كان مبني بالأساس على نفس بنوك السنين السابقة!'],
                            ['<b>نقاط / صيغ جديدة في PT11</b>', f'<b>{new_cnt}</b>', f'{new_cnt*100/total:.1f}%', 'أفكار جديدة مباشرة من هايلايت الكتاب (مثل smoked fish, thyroid CA in females, T cells, fibrosis=healing, 2–4 weeks / 2–3 months).'],
                        ],
                    },
                    {
                        'kind': 'callout',
                        'label': 'تنبيهان مهمان جداً قبل المذاكرة',
                        'html': (
                            '1) <b>Osteitis fibrosa cystica (#98):</b> تُسببها <b>hyperparathyroidism</b> (كما في صورة الكتاب #12) وليس hyperthyroidism.<br/>'
                            '2) <b>Candidal vaginitis (#27):</b> كتاب الكلية كاتب حرفياً (صورة #56) <b>thick, yellow, curdy discharge with itching</b> — التزم بنص كتاب الكلية في الامتحان.<br/>'
                            '3) <b>أمانة مصدرية:</b> الأسئلة اللي جت لها سكرينشوت من ورقة الامتحان (#30، #34، #35، #42، #47، #48) أو كومنت نصي حرفي (#32، #37، #44، #60، #68، #72) منقولة كما هي، والباقي أُعيدت صياغته بصيغة MCQ مطابقة لنص صور الكتاب.'
                        ),
                    },
                ],
            })
        else:
            s_exp = sum(1 for q in sec_qs if q['overlap'] == 'expected')
            s_fin = sum(1 for q in sec_qs if q['overlap'] == 'final_only')
            s_new = sum(1 for q in sec_qs if q['overlap'] == 'new')
            summary_cards.append({
                'id': f'pt11-sum-{sid}',
                'title': f'ملخص {short_label} في امتحان PT11 ({len(sec_qs)} سؤال)',
                'badge': f'{s_exp + s_fin} مكرر · {s_new} جديد',
                'tone': 'green' if s_new <= 2 else 'amber',
                'nodes': [
                    {
                        'kind': 'html',
                        'html': f'<p>يضم هذا الشابتر <b>{len(sec_qs)}</b> سؤالاً في استرجاع PT11: <b>{s_exp}</b> من الـ 150 الأكثر تكراراً، <b>{s_fin}</b> من بنك السنين السابقة (خارج الـ 150)، و <b>{s_new}</b> نقاط/صيغ جديدة من هايلايت الكتاب.</p>',
                    }
                ],
            })

        sections.append({
            'id': sid,
            'label': label,
            'shortLabel': short_label,
            'icon': icon,
            'source': source,
            'summaryCards': summary_cards,
            'mcqGroups': [{
                'title': f'أسئلة {short_label} — امتحان PT11 ({len(items)} سؤال)',
                'questions': items,
            }],
            'matchingBlocks': [],
            'writtenQuestions': [],
            'oralGroups': [],
            'flashcards': [],
        })

    assert qnum - 1 == total

    payload = {
        'route': '/year-3/pathology/final-pt11',
        'dataId': 'year-3__pathology__final-pt11',
        'courseId': 'y3-patho2',
        'courseName': 'Pathology II',
        'year': 3,
        'term': 1,
        'type': 'fin',
        'title': f'Pathology II — امتحان PT11 ({total} سؤال)',
        'badge': f'امتحان PT11 · {total_repeat}/{total} مكرر ({total_repeat*100/total:.0f}%)',
        'h1': 'Pathology II — امتحان PT11 (الفاينال الفعلي المُسترجع)',
        'subtitle': (
            f'إعادة بناء امتحان فاينال الدفعة اللي فاتت (PT11) من 98 كومنت و 92 صورة هايلايت وسكرينشوت، '
            f'مقسّم Ch 1–Ch 6 بإجمالي {total} سؤال مرقّمين من 1 إلى {total} مع توضيح المكرر من السنين السابقة والجديد.'
        ),
        'sourcePdf': {
            'href': '/data/sources/patho-prev-finals.pdf',
            'label': 'ملف الفاينالات الأقدم (للمقارنة)',
        },
        'sections': sections,
    }

    out_path = os.path.join(EXAMS_DIR, 'year-3__pathology__final-pt11.json')
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(f'[OK] Generated {out_path}')
    print(f'TOTAL PT11 reconstructed questions: {total}')
    print(f'  In Expected (Top 150):            {in_exp} ({in_exp*100/total:.1f}%)')
    print(f'  In Final (303) outside Top 150:   {in_fin_only} ({in_fin_only*100/total:.1f}%)')
    print(f'  TOTAL repeated from past banks:   {total_repeat} ({total_repeat*100/total:.1f}%)')
    print(f'  New / newly highlighted in PT11:  {new_cnt} ({new_cnt*100/total:.1f}%)')
    print('\nBy Chapter:')
    for sid, label, short_label, _, _ in SECTION_META:
        qs = [q for q in PT11_QUESTIONS if q['section'] == sid]
        print(f"  {short_label:24s} | total={len(qs):2d} | exp={sum(q['overlap']=='expected' for q in qs):2d} | fin_only={sum(q['overlap']=='final_only' for q in qs):2d} | new={sum(q['overlap']=='new' for q in qs):2d}")
    print('\nNEW items in PT11:')
    for q in PT11_QUESTIONS:
        if q['overlap'] == 'new':
            print(f"  - {q['id']} [{q['ch_tag']}] {q['text']}")


if __name__ == '__main__':
    main()
