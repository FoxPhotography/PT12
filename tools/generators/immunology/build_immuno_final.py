# -*- coding: utf-8 -*-
"""
Builds the PUBLIC Immunology Final Exam Page (Sat Jan 9, 2027 — Electronic: 50 MCQ & T/F × 1.6 = 80 Marks):
  Output: public/year-3/immunology/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/immunology/final

Sources verified from Telegram & local midterm bank:
  - Final PT8 2023 (40 Qs: 20 MCQ + 20 T/F, verified from yellow highlights & inline T/F marks)
  - PT11 Final Recall (Nov 24 comments: FOXP3 Nobel 2025, Leptin, Type I/II HS, IgA, Haptens, etc.)
  - Final 2017 / 2021 / 2022 unique T/F & MCQs (from اللي هيتبصمج.pdf)
  - Key Lec 1–3 high-yield MCQs from local public/data/exams/year-3__immunology__midterm.json
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'tools', 'generators'))

from shared_exam_page import render_exam_page, upsert_search_index  # noqa: E402

OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'immunology', 'final.html')


def q_mcq(uid, text, opts, ci, srcs, cat, flts, hook='', corr='', tag='PT8 2023', tag_cls='pill-hot'):
    return {
        'uid': uid, 'kind': 'mcq', 'text': text, 'options': opts, 'correctIndex': ci,
        'sources': srcs, 'tag': tag, 'tag_cls': tag_cls, 'cat': cat,
        'hook': hook, 'correction': corr, 'filters': flts,
    }


def q_tf(uid, text, is_true, srcs, cat, flts, hook='', corr='', tag='PT8 2023', tag_cls='pill-hot'):
    return {
        'uid': uid, 'kind': 'tf', 'text': text, 'options': ['True', 'False'], 'correctIndex': 0 if is_true else 1,
        'sources': srcs, 'tag': tag, 'tag_cls': tag_cls, 'cat': cat,
        'hook': hook, 'correction': corr, 'filters': flts,
    }


ITEMS = [
    # ---- PT8 FINAL 2023: 20 VERBATIM MCQs ----
    q_mcq('im_p8_m1', 'Innate immunity involves all of the following EXCEPT:',
          ['Anatomic barriers', 'Lysozymes', 'Phagocytes', 'Antibody production'], 3,
          ['Final PT8 2023 #1', 'Final 2017 #1'], 'innate', ['past']),
    q_mcq('im_p8_m2', 'Professional phagocytes include all of the following EXCEPT:',
          ['Macrophages', 'Neutrophils', 'Monocytes', 'Epithelial cells'], 3,
          ['Final PT8 2023 #2', 'Final 2017 #2'], 'innate', ['past']),
    q_mcq('im_p8_m3', 'Which one of the following is the most potent antigen presenting cell (APC)?',
          ['B lymphocytes', 'T cells', 'Macrophages', 'Dendritic cells'], 3,
          ['Final PT8 2023 #3', 'PT11 Recall'], 'cmi', ['past', 'postmid'],
          hook='Dendritic cells = أقوى APCs بتنشّط الـ naive T cells.'),
    q_mcq('im_p8_m4', 'Immunological unresponsiveness to self-antigens is called:',
          ['Tolerance', 'Immunodeficiency', 'Memory', 'Acquired immunity'], 0,
          ['Final PT8 2023 #4'], 'auto', ['past', 'postmid']),
    q_mcq('im_p8_m5', 'All of the following are characteristics of Myasthenia Gravis EXCEPT:',
          ['Mediated by blocking antibodies', 'Inducing complement-mediated lysis of the cells', 'Weakening of the skeletal muscles', 'Affected individuals may produce autoantibodies to a vast array of tissue antigens'], 3,
          ['Final PT8 2023 #5'], 'auto', ['past', 'postmid'],
          hook='MG مرض organ-specific ضد ACh receptors بس (الـ SLE هو اللي بيعمل autoantibodies كتيرة لأنواع أنسجة مختلفة).'),
    q_mcq('im_p8_m6', 'Plasma cell secretes:',
          ['Antibody of a single specificity related to that on the surface of the B-cell', 'Antibody of two antigen specificities', 'The antigen it recognizes', 'Many different types of antibody'], 0,
          ['Final PT8 2023 #6'], 'humoral', ['past', 'postmid']),
    q_mcq('im_p8_m7', 'All of the following are true for the adaptive immune system EXCEPT:',
          ['Pathogen and Ag specific response', 'Lag time between exposure and maximal response', 'Cell mediated and humoral components', 'No immunological memory'], 3,
          ['Final PT8 2023 #7'], 'cmi', ['past', 'postmid']),
    q_mcq('im_p8_m8', 'Diagnosis of autoimmune diseases includes in addition to physical examination:',
          ['Elevated C-reactive protein', 'Elevated ESR', 'Antinuclear antibodies', 'All of the above'], 3,
          ['Final PT8 2023 #8', 'Final 2017 #7'], 'auto', ['past', 'postmid']),
    q_mcq('im_p8_m9', 'Which of the following immunoglobulins is associated with allergic reaction?',
          ['IgM', 'IgA', 'IgD', 'None of the above'], 3,
          ['Final PT8 2023 #9', 'Final 2017 #8'], 'hs', ['past', 'postmid'],
          hook='الصح IgE (ومش موجود في الاختيارات عشان كده الإجابة D: None of the above)!'),
    q_mcq('im_p8_m10', 'If you have an autoimmune disease, what happens with the immune system?',
          ['Your immune cells die', 'Antibodies from your immune system attack foreign body', 'Your immune system makes too many immune cells', 'None of the above'], 2,
          ['Final PT8 2023 #10'], 'auto', ['past', 'postmid'],
          hook='مفتاح فاينل 2023 مظلل (c) Your immune system makes too many immune cells (راجع إن الفكرة الأساسية مهاجمة خلايا الجسم).',
          corr='تنبيه مفتاح فاينل 2023: مظلل (c) باللون الأصفر — احفظه لو جه بنفس نص PT8.'),
    q_mcq('im_p8_m11', 'Which of the following is/are true for Multiple Sclerosis (MS)?',
          ['Attacks the CNS', 'Common between the ages of 20 and 40 years', 'The most common cause of neurologic disability', 'All of the above'], 3,
          ['Final PT8 2023 #11'], 'auto', ['past', 'postmid']),
    q_mcq('im_p8_m12', 'The major disadvantage of passive immunization is that it:',
          ['Induces short-lived immunity', 'Induces rapid onset of immunity', 'Uses ready prepared antibodies', 'Causes serum sickness'], 0,
          ['Final PT8 2023 #12', 'PT11 Recall'], 'vax', ['past', 'postmid']),
    q_mcq('im_p8_m13', 'Secondary immune response during COVID-19 second dose is better because:',
          ['They provide defense against antigens', 'The antibody can be made by both T and B cells', 'They do not require T-cell help', 'They are stronger and faster'], 3,
          ['Final PT8 2023 #13', 'PT11 Recall'], 'vax', ['past', 'postmid']),
    q_mcq('im_p8_m14', "DiGeorge's syndrome results from the:",
          ['Failure of stem cells to develop lymphoid precursors', 'Failure of B cell to signal pre-B receptor', 'Failure of the thymus to mature T-cells', 'Failure of T-cells to develop IL-2 receptors'], 2,
          ['Final PT8 2023 #14', 'Final 2021 #19'], 'defic', ['past', 'postmid']),
    q_mcq('im_p8_m15', 'Systemic Lupus Erythematosus (SLE) is most characteristically associated with the presence of:',
          ['Rheumatoid arthritis', 'Severe combined immunodeficiency', 'Lymphoid cell tumors', 'Antinuclear antibodies'], 3,
          ['Final PT8 2023 #15'], 'auto', ['past', 'postmid']),
    q_mcq('im_p8_m16', 'COVID-19 vaccination is an example of:',
          ['Naturally acquired active immunity', 'Artificially acquired active immunity', 'Naturally acquired passive immunity', 'Artificially acquired passive immunity'], 1,
          ['Final PT8 2023 #16', 'PT11 Recall'], 'vax', ['past', 'postmid']),
    q_mcq('im_p8_m17', 'A 35-year-old male presents with fatigue, numbness of arms and legs, and blurred vision (2 months) with several areas of CNS demyelination. Diagnosis?',
          ['Ankylosing spondylitis', 'Hashimoto thyroiditis', 'Multiple sclerosis', 'Reactive arthritis'], 2,
          ['Final PT8 2023 #17'], 'auto', ['past', 'postmid']),
    q_mcq('im_p8_m18', 'IgE:',
          ['Is abundant in saliva', 'Binds strongly to mast cells', 'Cannot bind to macrophages', 'Activates the complement'], 1,
          ['Final PT8 2023 #18'], 'hs', ['past', 'postmid']),
    q_mcq('im_p8_m19', 'Opsonization is:',
          ['Membrane attack complex lysing a bacterium', 'Coating of a bacterium with antibody to make it more susceptible to phagocytosis', 'When complement causes inflammation', 'When the nine complement factors cascade in order'], 1,
          ['Final PT8 2023 #19', 'Final 2017 #14'], 'humoral', ['past', 'postmid']),
    q_mcq('im_p8_m20', 'The circulation of a two-month-old breast-fed baby will contain maternal:',
          ['IgA', 'IgD', 'IgE', 'IgG'], 3,
          ['Final PT8 2023 #20'], 'ig', ['past'],
          hook='الـ IgG هو الوحيد اللي بيعدي المشيمة وبيفضل في دم الطفل (أما IgA في لبن الأم للحماية المخاطية).'),

    # ---- EXTRA UNIQUE MCQs FROM 2017 / 2021 ----
    q_mcq('im_21_m9', 'Which of the following granulated leukocytes contain heparin and are important in inflammatory response?',
          ['Basophils', 'Monocytes', 'Macrophages', 'Neutrophils'], 0,
          ['Final 2021 #9'], 'innate', ['past'], tag='2017–2022', tag_cls='pill-amber'),
    q_mcq('im_21_m10', 'Rheumatoid arthritis is a(n) ______ disease that affects the ______:',
          ['Allergic / cartilage', 'Autoimmune / nerves', 'Autoimmune / joints', 'Immunodeficiency / muscles'], 2,
          ['Final 2021 #10'], 'auto', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_mcq('im_17_m13', '______ are responsible for the production of antibody against pathogens:',
          ['Cytotoxic T cells, B cells', 'Macrophages, T cells', 'B cells, helper T cells', 'B cells, cytotoxic T cells'], 2,
          ['Final 2017 #13', 'Final 2021 #13'], 'humoral', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_mcq('im_21_m18', 'Immune disorders include:',
          ['Hypersensitivity', 'Autoimmune disease', 'Immunodeficiency', 'All of the above'], 3,
          ['Final 2021 #18'], 'auto', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),

    # ---- PT8 FINAL 2023: 20 VERBATIM T/F ----
    q_tf('im_p8_t1', 'Pandemic disease is usually present or prevalent in a population or geographic area at all times.', False,
         ['Final PT8 2023 T/F #1'], 'epi', ['past'], hook='اللي موجود طول الوقت في منطقة = Endemic (مش Pandemic!).'),
    q_tf('im_p8_t2', 'Agammaglobulinemia is an immunodeficiency disease due to a deficiency in T- and B-cells.', False,
         ['Final PT8 2023 T/F #2', 'Final 2021 T/F #7'], 'defic', ['past', 'postmid'], hook='نقص في B-cells / antibodies فقط (SCID هو اللي T وB سوا).'),
    q_tf('im_p8_t3', 'During vaccination, people with normal immune systems should NOT get live virus vaccines.', False,
         ['Final PT8 2023 T/F #3'], 'vax', ['past', 'postmid'], hook='المناعة السليمة بتاخد live attenuated عادي (ممنوع بس في immunocompromised).'),
    q_tf('im_p8_t4', 'Autoimmune diseases result because the immune system fails to recognize host cells as foreign.', False,
         ['Final PT8 2023 T/F #4', 'Final 2017 T/F #4'], 'auto', ['past', 'postmid'], hook='فخ صياغة: الصح fails to recognize host cells as SELF (مش foreign!).'),
    q_tf('im_p8_t5', "A patient with Graves' disease produces auto-antibodies that bind the receptor for TSH and mimic the normal action of TSH.", True,
         ['Final PT8 2023 T/F #5/#10'], 'auto', ['past', 'postmid']),
    q_tf('im_p8_t6', 'From the outcomes of COP27 in Egypt, climate changes affect the immune system of humans and animals.', True,
         ['Final PT8 2023 T/F #6'], 'general', ['past']),
    q_tf('im_p8_t7', 'Goiter is a visible enlargement of the thyroid gland, a physiological response to hyperthyroidism.', False,
         ['Final PT8 2023 T/F #7'], 'auto', ['past', 'postmid'], hook='استجابة مرضية (مش physiological).'),
    q_tf('im_p8_t8', 'The cell-mediated immune response is most effective against bacterial but not viral infections located within cells.', False,
         ['Final PT8 2023 T/F #8'], 'cmi', ['past', 'postmid'], hook='الـ CMI أساسية ضد الـ viral infections والـ intracellular pathogens!'),
    q_tf('im_p8_t9', 'Natural Killer (NK) cells represent a first line of defense to infections, tumor growth and other pathogenic alterations because they non-specifically kill any cancerous or virus-infected cells.', True,
         ['Final PT8 2023 T/F #9'], 'tumor', ['past', 'postmid']),
    q_tf('im_p8_t11', 'Transplant of skin grafts from one person to another person is a type of isograft.', False,
         ['Final PT8 2023 T/F #11'], 'tx', ['past', 'postmid'], hook='من شخص لآخر = Allograft · توأم متطابق = Isograft · نفس الشخص = Autograft · فصيلة تانية = Xenograft.'),
    q_tf('im_p8_t12', 'Wiskott-Aldrich syndrome is a primary immunodeficiency disease involving only B-lymphocytes.', False,
         ['Final PT8 2023 T/F #12'], 'defic', ['past', 'postmid'], hook='Wiskott-Aldrich بيشمل T وB cells + thrombocytopenia + eczema.'),
    q_tf('im_p8_t13', 'Haptens are small molecules which are not antigenic except when binding to carrier protein.', True,
         ['Final PT8 2023 T/F #13', 'PT11 Recall'], 'ag', ['past']),
    q_tf('im_p8_t14', 'The use of a piece of leg vein to repair a damaged coronary artery in a bypass operation is called heterograft.', False,
         ['Final PT8 2023 T/F #14'], 'tx', ['past', 'postmid'], hook='نفس الشخص = Autograft (مش heterograft!).'),
    q_tf('im_p8_t15', 'Cytokine storm is a massive immunological reaction that may cause death in COVID-19 patients.', True,
         ['Final PT8 2023 T/F #15'], 'cyto', ['past', 'postmid']),
    q_tf('im_p8_t16', 'Cytotoxic T cell secretes a protein called perforin, which makes a hole in the cell membrane, causing the cell to lyse and die.', True,
         ['Final PT8 2023 T/F #16', 'Final 2017'], 'cmi', ['past', 'postmid']),
    q_tf('im_p8_t17', 'Regulatory T cells are named for their ability to help other cells in the immune system achieve maximum efficiency.', False,
         ['Final PT8 2023 T/F #17'], 'cmi', ['past', 'postmid'], hook='ده تعريف Helper T cells! الـ Regulatory T cells (Treg) بتثبّط المناعة وتمنع الـ autoimmunity.'),
    q_tf('im_p8_t18', 'Cytokines are soluble proteins through which the immune system communicates.', True,
         ['Final PT8 2023 T/F #18', 'PT10 Errata'], 'cyto', ['past', 'postmid'],
         corr='تصحيح PT10: Cytokines = SOLUBLE proteins (مش insoluble!).'),
    q_tf('im_p8_t19', 'Treatment for autoimmune diseases should be aimed at reducing only the autoimmune response while leaving the rest of the immune system intact.', True,
         ['Final PT8 2023 T/F #19'], 'auto', ['past', 'postmid']),
    q_tf('im_p8_t20', 'T helper cells regulate the immune response in both B and T cells.', False,
         ['Final PT8 2023 T/F #20'], 'cmi', ['past', 'postmid'],
         corr='مفتاح فاينل PT8 كاتب F (مع إن T helper بتساعد B وT cells، لكن ده المفتاح المطبوع في الورقة PT8 #20).'),

    # ---- PT11 RECALL ITEMS (NOV 24) ----
    q_tf('im_p11_foxp3', 'The Nobel Prize for 2025 was awarded for the FOXP3 gene, which is responsible for regulating peripheral immune tolerance.', True,
         ['PT11 Recall (Nov 24)'], 'auto', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new',
         hook='FOXP3 يتحكم في Regulatory T cells (Treg) والـ peripheral immune tolerance.'),
    q_tf('im_p11_leptin', 'Leptin is a hormone produced by adipocytes that suppresses appetite.', True,
         ['PT11 Recall (Nov 24)'], 'cyto', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new'),
    q_tf('im_p11_hs1_anaph', 'Type I hypersensitivity is anaphylactic (IgE-mediated).', True,
         ['PT11 Recall (Nov 24)'], 'hs', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new'),
    q_tf('im_p11_hs1_tcell', 'Type I hypersensitivity is T-cell mediated.', False,
         ['PT11 Recall (Nov 24)'], 'hs', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new',
         hook='Type I = IgE mediated · Type IV = T-cell mediated (delayed).'),
    q_tf('im_p11_hs2_ige', 'Type II hypersensitivity is mediated by IgE.', False,
         ['PT11 Recall (Nov 24)'], 'hs', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new',
         hook='Type II (cytotoxic) = IgG or IgM (NOT IgE!).'),
    q_tf('im_p11_thymus', 'Thymus gland is a secondary lymphoid organ.', False,
         ['PT11 Recall (Nov 24)'], 'innate', ['past'], tag='PT11 Recall', tag_cls='pill-new',
         hook='Primary lymphoid organs = Bone marrow & Thymus!'),
    q_tf('im_p11_iga', 'IgA molecule protects the mucous membranes (secretory antibody).', True,
         ['PT11 Recall (Nov 24)', 'Final 2022 #19'], 'ig', ['past'], tag='PT11 Recall', tag_cls='pill-new'),
    q_tf('im_p11_tol_def', 'Immune tolerance is the inability to differentiate between self and non-self cells.', False,
         ['PT11 Recall (Nov 24)'], 'auto', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new',
         hook='ده تعريف Autoimmunity! الـ Tolerance هو التسامح مع self-antigens.'),
    q_tf('im_p11_ifn', 'Interferon is a cytokine especially effective against viral infections.', True,
         ['PT11 Recall (Nov 24)'], 'cyto', ['past', 'postmid'], tag='PT11 Recall', tag_cls='pill-new'),
    q_tf('im_p11_mac', 'Macrophages are the main phagocytic cells fixed in tissues and serous cavities.', True,
         ['PT11 Recall (Nov 24)', 'Final 2022 #15'], 'innate', ['past'], tag='PT11 Recall', tag_cls='pill-new'),

    # ---- EXTRA UNIQUE VERIFIED T/F FROM 2017 / 2021 / 2022 ----
    q_tf('im_17_t1', 'Cytotoxicity is the ability of an immune cell to kill target cells such as tumor cells and virus-infected cells.', True,
         ['Final 2017 T/F #1', 'Final 2021 T/F #6'], 'tumor', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_17_t3', 'In adults, both T- and B-cells originate from bone marrow; T-cells mature in the thymus whereas B-cells mature in bone marrow.', True,
         ['Final 2017 T/F #3', 'Final 2021 T/F #8'], 'cmi', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_17_t6', 'Faulty blood transfusion is considered a Type II hypersensitivity reaction.', True,
         ['Final 2017 T/F #6'], 'hs', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_17_t7', 'Tuberculin skin test is an example of delayed-type hypersensitivity (Type IV).', True,
         ['Final 2017 T/F #7'], 'hs', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_22_t8', 'Many of the cytokines are designated interleukins because they mediate interactions between leukocytes.', True,
         ['Final 2022 T/F #8'], 'cyto', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_22_t9', 'The process of introducing a weakened pathogen into the human body is called vaccination.', True,
         ['Final 2022 T/F #9'], 'vax', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_22_t10', 'Plasma cells are seldom seen in the blood since they live only several days and are found in spleen and lymph nodes.', True,
         ['Final 2022 T/F #10'], 'humoral', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_22_t12', 'Commensalism is a mutually beneficial relationship between two species.', False,
         ['Final 2022 T/F #12'], 'general', ['past'], tag='2017–2022', tag_cls='pill-amber', hook='المتبادل المنفعة = Mutualism.'),
    q_tf('im_22_t5', 'IgM is the antibody that is able to cross the placenta.', False,
         ['Final 2022 T/F #5', 'Mid 2021'], 'ig', ['past'], tag='2017–2022', tag_cls='pill-amber', hook='IgG هو الوحيد اللي بيعدي المشيمة!'),
    q_tf('im_22_t8mhc', 'MHC is a soluble protein through which the immune system communicates.', False,
         ['Final 2022 T/F #8', 'Mid 2021'], 'cyto', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber', hook='ده تعريف Cytokines (مش MHC!).'),
    q_tf('im_22_t10c', 'Complement is a biochemical cascade which helps clear pathogens from an organism.', True,
         ['Final 2022 T/F #10'], 'humoral', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_22_t17', 'IgE is the antibody associated with most allergic reactions.', True,
         ['Final 2022 T/F #17'], 'hs', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_22_t13ad', 'Adaptive immunity is an immediate, specific response with no memory.', False,
         ['Final 2022 T/F #13', 'PT11 Recall'], 'cmi', ['past', 'postmid'], tag='2017–2022', tag_cls='pill-amber', hook='Adaptive: slow (lag time), specific, WITH memory!'),
    q_tf('im_22_t17end', 'Endogenous antigens are generated within the cell as a result of normal cell metabolism or extracellular bacterial infection.', False,
         ['Final 2022 T/F #17', 'PT11 Recall'], 'ag', ['past'], tag='2017–2022', tag_cls='pill-amber', hook='Intracellular viral/bacterial infection (مش extracellular).'),
    q_tf('im_22_t2', 'Heterophile antigens share antigenic determinants and the antibody formed to any of them can react with the other.', True,
         ['Final 2022 T/F #2'], 'ag', ['past'], tag='2017–2022', tag_cls='pill-amber'),
    q_tf('im_21_t11', 'Heterologous antigen is derived from one species and capable of stimulating an immune response in the SAME species.', False,
         ['Final 2021 T/F #11'], 'ag', ['past'], tag='2017–2022', tag_cls='pill-amber', hook='Heterologous = يحفز مناعة في ANOTHER species (مش same).'),
]

SUMMARIES = [
    {'tag': 'Lec 4', 'tag_cls': 'pill-hot', 'title': 'CMI & Humoral Immunity', 'bullets': [
        'T & B originate in bone marrow; T matures in THYMUS, B matures in bone marrow (both = primary lymphoid organs).',
        'CMI (T-cells): defends against intracellular viruses & tumor cells. Cytotoxic T secretes Perforin (lyses target).',
        'Humoral (B-cells + Helper T): Plasma cells secrete antibody of ONE specificity. Opsonization = antibody coats bacteria for phagocytosis.',
        'Adaptive = lag time, specific, WITH memory. Secondary response = faster & stronger.',
    ]},
    {'tag': 'Lec 5', 'tag_cls': 'pill-hot', 'title': 'Cytokines & Key Molecules', 'bullets': [
        'Cytokines are SOLUBLE proteins for immune communication (NOT insoluble; NOT MHC!).',
        'Interleukins = communicate between leukocytes. Interferons = antiviral cytokines.',
        'Cytokine storm = massive hyper-inflammatory reaction (fatal in severe COVID-19).',
        'Leptin (PT11): adipocyte hormone suppressing appetite.',
    ]},
    {'tag': 'Lec 7', 'tag_cls': 'pill-hot', 'title': 'Protective Immunity & Vaccination', 'bullets': [
        'Active artificial = Vaccination (long-lived, memory). Passive = ready-made antibodies (rapid, SHORT-lived).',
        'People with normal immune systems CAN receive live attenuated virus vaccines (avoid in immunocompromised).',
        'Vaccination introduces weakened/killed pathogen to induce protective immunity.',
    ]},
    {'tag': 'Lec 8', 'tag_cls': 'pill-amber', 'title': 'Tumor Immunology & Transplantation', 'bullets': [
        'NK cells kill tumor & virus-infected cells non-specifically (first line).',
        'Grafts: Autograft (same person, e.g., leg vein CABG) · Isograft (identical twin) · Allograft (same species) · Xenograft/Heterograft (different species).',
    ]},
    {'tag': 'Lec 9', 'tag_cls': 'pill-hot', 'title': 'Hypersensitivity (Types I–IV)', 'bullets': [
        'Type I (Immediate/Anaphylactic): IgE on mast cells (food allergy, hay fever) — NOT T-cell.',
        'Type II (Cytotoxic): IgG / IgM (faulty blood transfusion, Myasthenia Gravis, Graves).',
        'Type III (Immune Complex): antigen-antibody complexes (SLE).',
        'Type IV (Delayed): T-cell mediated (Tuberculin skin test, contact dermatitis).',
    ]},
    {'tag': 'Tolerance', 'tag_cls': 'pill-new', 'title': 'Tolerance, Autoimmunity & Immunodeficiency', 'bullets': [
        'Tolerance = unresponsiveness to self-antigens. FOXP3 / Treg regulates peripheral tolerance (Nobel 2025 — PT11!).',
        'Autoimmunity = failure to recognize self as self (SLE = ANA/dsDNA, MS = CNS demyelination, RA = joints, Graves = TSH-mimicking Abs).',
        'DiGeorge = thymus failure (no T-cells). Agammaglobulinemia = B-cell/Ab defect. Wiskott-Aldrich = T+B+platelets.',
    ]},
]

BLUEPRINT_HTML = """
<div class="panel-box" style="border-color:rgba(142,197,252,0.44);background:var(--blue-bg);">
  <h2 class="panel-title" style="color:var(--blue);">نظام امتحان المناعة الرسمي (السبت 9 يناير · 10–11 ص)</h2>
  <ul class="bp-list">
    <li><b>الشكل الرسمي (إعلان د. سالي في Immunology PT12):</b> إلكتروني، <b>ساعة واحدة</b>، <b>50 سؤال MCQ &amp; T/F × 1.6 = 80 درجة</b> (مفيش ريتن — "هيبقى سهل جداً زي الميد").</li>
    <li><b>الأساس:</b> الكتاب هو المصدر الرئيسي وأي جزء متشرحش قراءة فقط.</li>
    <li><b>التركيز الأكبر في الفاينل:</b> محاضرات ما بعد الميد (<b>Lec 4–9:</b> CMI/Humoral · Cytokines · Vaccination · Tumor · Hypersensitivity · Tolerance/Autoimmunity).</li>
    <li><b>أهم تصحيحات PT10 · PT11:</b> Cytokines = <b>SOLUBLE</b> proteins (مش insoluble) · Thymus = <b>PRIMARY</b> lymphoid organ · FOXP3 = Nobel 2025 peripheral tolerance.</li>
  </ul>
</div>
"""

FLASHCARDS = [
    {'uid': 'imf1', 'cat': 'Hypersensitivity', 'q': 'أنواع Hypersensitivity الـ 4 وأمثلتهم؟', 'ans': ['I: IgE (Anaphylaxis, food)', 'II: IgG/IgM (blood transfusion)', 'III: Immune complex (SLE)', 'IV: T-cell (Tuberculin test)'], 'note': 'PT11 ركّز على Type I وII.'},
    {'uid': 'imf2', 'cat': 'Autoimmunity', 'q': 'FOXP3 & Treg (نوبل 2025)؟', 'ans': ['Regulates peripheral immune tolerance'], 'note': 'جه في PT11 T/F = True!'},
    {'uid': 'imf3', 'cat': 'Autoimmunity', 'q': 'SLE · MS · RA · Graves؟', 'ans': ['SLE: ANA / anti-dsDNA', 'MS: CNS demyelination (20–40 yrs)', 'RA: Autoimmune joints', 'Graves: auto-Ab mimics TSH'], 'note': 'PT8 2023.'},
    {'uid': 'imf4', 'cat': 'Autoimmunity', 'q': 'Tolerance مقابل Autoimmunity؟', 'ans': ['Tolerance = unresponsiveness to self', 'Autoimmunity = failure to recognize self as self'], 'note': 'فخ PT8 #4: NOT foreign!'},
    {'uid': 'imf5', 'cat': 'Deficiency & Grafts', 'q': 'DiGeorge vs Agammaglobulinemia vs Wiskott-Aldrich؟', 'ans': ['DiGeorge = Thymus failure (T-cells)', 'Agammaglobulinemia = B-cell/Ab only', 'Wiskott-Aldrich = T + B + platelets'], 'note': 'PT8 2023.'},
    {'uid': 'imf6', 'cat': 'Deficiency & Grafts', 'q': 'أنواع الـ Grafts الـ 4؟', 'ans': ['Autograft: same person (CABG leg vein)', 'Isograft: identical twin', 'Allograft: same species', 'Xenograft/Heterograft: different species'], 'note': 'PT8 #11 · #14.'},
    {'uid': 'imf7', 'cat': 'Cytokines & Cells', 'q': 'Cytokines: Soluble ولا Insoluble؟', 'ans': ['SOLUBLE proteins for immune communication', 'Interferon = antiviral cytokine'], 'note': 'NOT MHC! (فخ متكرر)'},
    {'uid': 'imf8', 'cat': 'Cytokines & Cells', 'q': 'أقوى APC وPerforin وNK cells؟', 'ans': ['Most potent APC = Dendritic cells', 'Cytotoxic T = Perforin', 'NK cells = non-specific tumor/virus killing'], 'note': 'PT8 + PT11.'},
    {'uid': 'imf9', 'cat': 'Vaccines & Igs', 'q': 'Vaccination vs Passive immunity؟', 'ans': ['Vaccine = artificial active (memory, long-lived)', 'Passive = ready-made Ab (fast, SHORT-lived)'], 'note': 'Healthy people CAN take live vaccines.'},
    {'uid': 'imf10', 'cat': 'Vaccines & Igs', 'q': 'IgG · IgA · IgE · IgM؟', 'ans': ['IgG: crosses placenta (2-mo baby)', 'IgA: secretory (mucous membranes)', 'IgE: allergy / mast cells', 'IgM: does NOT cross placenta'], 'note': 'PT8 #9 · #18 · #20.'},
    {'uid': 'imf11', 'cat': 'Basics', 'q': 'Thymus & Bone marrow = Primary ولا Secondary؟', 'ans': ['PRIMARY lymphoid organs'], 'note': 'T matures in Thymus; B in Bone marrow.'},
    {'uid': 'imf12', 'cat': 'Basics', 'q': 'Endemic vs Pandemic & Haptens؟', 'ans': ['Endemic = always present in region', 'Hapten = small, needs carrier protein to be antigenic'], 'note': 'PT8 T/F #1 · #13.'},
]


def main():
    seen = set()
    items = []
    for it in ITEMS:
        k = it['text'].lower().strip()
        if k in seen:
            continue
        seen.add(k)
        items.append(it)
    for idx, it in enumerate(items, 1):
        it['num'] = idx

    c_pm = sum(1 for x in items if 'postmid' in x['filters'])
    c_mcq = sum(1 for x in items if x['kind'] == 'mcq')
    c_tf = sum(1 for x in items if x['kind'] == 'tf')
    c_true = sum(1 for x in items if x['kind'] == 'tf' and x['correctIndex'] == 0)
    c_fix = sum(1 for x in items if x['correction'])

    render_exam_page({
        'out_path': OUT_HTML,
        'store_key': 'pt12_immuno_final_v1',
        'title': f'Immunology — الفاينل الشامل ({len(items)} سؤال)',
        'meta_desc': f'نظام 50 سؤال MCQ & T/F × 1.6 = 80 · {len(items)} سؤال من فاينل PT8 2023 وPT11 و2017–2022 + ملخص Lec 4–9 وكبسولة True.',
        'h1': f'المناعة — الفاينل ({len(items)} سؤال)',
        'search_placeholder': 'ابحث (FOXP3, IgE, Type IV, DiGeorge, Cytokines, MS...)',
        'nav_links': [('/year-3/immunology/midterm', 'الميد (Lec 1–3)'), ('/', 'الرئيسية')],
        'intro_title': 'علم المناعة — الامتحان الإلكتروني (السبت 9 يناير · 10–11 ص)',
        'intro_sub_html': f'إعلان د. سالي الرسمي: <b>50 سؤال MCQ &amp; T/F × 1.6 = 80 درجة</b> (ساعة واحدة، سهل زي الميد). هنا <b>{len(items)} سؤال</b> متصفيين من <span dir="ltr">PT8 2023 · PT11 · 2017–2022</span> مع تركيز على ما بعد الميد.',
        'stats_boxes': [(len(items), 'إجمالي الأسئلة'), (c_mcq, 'MCQ'), (c_tf, 'True / False'), (c_pm, 'بعد الميد')],
        'callout_html': '<b>أهم التحديثات والأفخاخ:</b> <b>Cytokines</b> = <span dir="ltr"><b>SOLUBLE</b> proteins</span> (مش insoluble) · <b>Thymus</b> = <span dir="ltr"><b>PRIMARY</b> lymphoid</span> · <b>FOXP3</b> = Nobel 2025 peripheral tolerance (PT11) · في سؤال الحساسية لو <code>IgE</code> مش موجود اختار <code>None of the above</code>.',
        'teasers': [
            ('postmid', 't-blue', f'بعد الميد Lec 4–9 ({c_pm})', 'افتحه ←'),
            ('trueonly', 't-green', f'جمل True بس ({c_true} جملة)', 'افتحها ←'),
            ('summary', 't-amber', 'زبدة Lec 4–9 + التعديلات', 'افتحها ←'),
        ],
        'sidebar_groups': [
            (f'الأسئلة ({len(items)})', [
                ('all', 'الكل', len(items), ''),
                ('postmid', 'بعد الميد (Lec 4–9)', c_pm, 'sb-item-blue'),
                ('past', 'امتحانات PT8 · PT11 · 2017–22', len(items), ''),
                ('mcq', 'MCQ فقط', c_mcq, ''),
                ('tf', 'True / False', c_tf, ''),
                ('fixes', 'فيها تعديل / تنبيه', c_fix, ''),
                ('unsaved', 'لسه ما اتحفظش', '•••', ''),
            ]),
            ('المراجعة السريعة', [
                ('summary', 'زبدة المحاضرات (Lec 4–9)', len(SUMMARIES), 'sb-item-true'),
                ('blueprint', 'شكل الامتحان والتنبيهات', 'ملخص', 'sb-item-blue'),
                ('cards', 'كاردات سريعة', len(FLASHCARDS), 'sb-item-mc'),
                ('trueonly', 'جمل True بس', c_true, 'sb-item-true'),
            ]),
        ],
        'default_filter': 'all',
        'items': items,
        'summaries': SUMMARIES,
        'blueprint_html': BLUEPRINT_HTML,
        'flashcards': FLASHCARDS,
        'card_cats': ['Hypersensitivity', 'Autoimmunity', 'Deficiency & Grafts', 'Cytokines & Cells', 'Vaccines & Igs', 'Basics'],
    })

    upsert_search_index({
        'id': 'exam:year-3__immunology__final',
        'route': '/year-3/immunology/final',
        'courseName': 'Immunology',
        'examLabel': 'الفاينل الشامل (Lec 1–9)',
        'year': 3,
        'kind': 'exam',
        'title': f'المناعة — الفاينل الشامل ({len(items)} سؤال · نظام 50 MCQ & T/F)',
        'snippet': 'إعلان د. سالي: 50 سؤال MCQ & T/F × 1.6 = 80 · PT8 2023 + PT11 + 2017–2022 + ملخص Lec 4–9',
    }, '/year-3/immunology/')


if __name__ == '__main__':
    main()
