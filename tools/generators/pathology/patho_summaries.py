# -*- coding: utf-8 -*-
"""Comprehensive Pathology II curriculum summaries and high-yield capsule cards."""


def get_full_summaries():
    """Return complete, structured summaryCards keyed by section id."""
    return {
        "nutrition": [
            {
                "id": "nut-vit-overview",
                "title": "1) مقدمة الفيتامينات ونقص التغذية (Fat vs Water Soluble)",
                "badge": "Ch 1 · أساسي",
                "tone": "green",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>RDA (Recommended Dietary Allowance):</b> الكمية اليومية اللازمة للحفاظ على صحة الجسم.</li>"
                            "<li><b>Nutritional Deficiency:</b> يحدث عندما لا يمتص الجسم أو لا يحصل على الكمية اللازمة من عنصر غذائي، ويؤدي إلى اضطرابات هضمية وجلدية، <b>stunted/defective bone growth</b>، وحتى <b>dementia</b>.</li>"
                            "<li><b>Fat-soluble vitamins (<span dir=\"ltr\">4</span>):</b> <span dir=\"ltr\">A, D, E, K</span> (تحتاج <b>Bile salts</b> لامتصاصها وتُخزّن بالكبد).</li>"
                            "<li><b>Water-soluble vitamins:</b> <span dir=\"ltr\">Vitamin C</span> و مجموعة <span dir=\"ltr\">B-complex</span>.</li>"
                            "</ul>"
                        ),
                    },
                    {
                        "kind": "compare",
                        "title": "مقارنة نقص فيتامينات A و K و C",
                        "headers": ["الفيتامين", "آلية المرض", "أهم المظاهر والآفات (Pathological Lesions)", "فخاخ الامتحان"],
                        "rows": [
                            [
                                "<b>Vitamin A</b>",
                                "حماية الظهارة (Epithelium) وصبغة الإبصار (Rhodopsin)",
                                "<b>Skin/Mucosa:</b> Hyperkeratosis + <b>Squamous metaplasia</b><br/><b>Eye:</b> Night blindness → Xerophthalmia (جفاف) → <b>Keratomalacia</b> (تليّن القرنية)<br/><b>Children:</b> Retarded growth",
                                "Xerophthalmia = جفاف القرنية/الدموع؛ أما Keratomalacia = ليونة وتلف القرنية.",
                            ],
                            [
                                "<b>Vitamin K</b>",
                                "تصنيع عوامل التجلط بالـ Liver (خاصة <b>Prothrombin</b>). يُصنّع بواسطة <b>Intestinal bacteria</b> ويحتاج <b>Bile</b> للامتصاص",
                                "<b>Defective prothrombin formation</b> → <b>Hemorrhagic tendency</b> و <b>Prolonged bleeding</b> (مهدد للحياة)",
                                "سببان شهيران: (1) <b>Obstructive jaundice</b> (انسداد القنوات الصفراوية يمنع وصول الـ bile فلا يُمتص)، (2) <b>Broad-spectrum antibiotics</b> لمدة طويلة.",
                            ],
                            [
                                "<b>Vitamin C<br/>(Scurvy)</b>",
                                "مطلوب لتكوين <b>Ground substance &amp; Collagen</b>",
                                "1) <b>Bone fractures &amp; delayed healing</b><br/>2) <b>Bleeding gums</b> &amp; unhealthy teeth<br/>3) Defective wound healing<br/>4) Defective capillary walls → <b>Petechial haemorrhages</b>",
                                "النزيف في Vit C نقاط صغيرة (Petechial) وضعف كولاجين؛ أما في Vit K بسبب نقص Prothrombin!",
                            ],
                        ],
                    },
                ],
            },
            {
                "id": "nut-rickets-osteo",
                "title": "2) نقص فيتامين D: الكساح (Rickets) vs لين العظام (Osteomalacia)",
                "badge": "🔥 عالي التكرار بالفاينال",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "callout",
                        "label": "الفرق الجوهري قبل أي حفظ",
                        "html": "<b>Rickets</b> = <b>defective mineralization</b> (نقص تمعدن، وليس excessive!) يحدث في الأطفال <b>قبل غلق الـ Epiphysis (Before epiphyseal closure)</b> بسبب نقص <span dir=\"ltr\">Vit D, Calcium, or Phosphorus</span>. أما <b>Osteomalacia</b> فتحدث في الكبار <b>بعد غلق الـ Epiphysis</b> غالباً في السيدات مع تكرار الحمل والرضاعة.",
                    },
                    {
                        "kind": "compare",
                        "title": "تشوهات الكساح ولين العظام الكاملة",
                        "headers": ["النظام / المكان", "Rickets (الأطفال)", "Osteomalacia (الكبار)"],
                        "rows": [
                            [
                                "<b>Skull (الجمجمة)</b>",
                                "• <b>Delayed closure of fontanelles</b> (المفروض تقفل ~18 شهر)<br/>• <b>Craniotabes:</b> تليّن وتسطح عظام القفا (<b>Occipital bones</b>)<br/>• <b>Frontal &amp; parietal bossing</b><br/>• Delayed eruption of teeth + hypoplasia",
                                "نادر (الجمجمة اكتمل تعظمها بالفعل — قد يحدث ترقق بسيط بالعظام فقط).",
                            ],
                            [
                                "<b>Chest (القفص الصدري)</b>",
                                "• <b>Rosary chest (Rachitic rosary):</b> انتفاخات بالـ costochondral junctions<br/>• <b>Harrison's sulcus:</b> أخدود عرضي مقابل insertion الـ diaphragm<br/>• <b>Pigeon chest (Pectus carinatum):</b> بروز القص للأمام",
                                "غالباً غائبة أو ثانوية فقط لتشوه العمود الفقري.",
                            ],
                            [
                                "<b>Spine &amp; Pelvis</b>",
                                "• Spine: Dorsal <b>kyphosis</b> (الأكثر شيوعاً بالكساح)، lumbar lordosis، scoliosis<br/>• Pelvis: <b>Narrow contracted trefoil pelvis</b> (<b>أخطر تشوه يصيب الإناث</b> لمشاكل الولادة مستقبلاً)",
                                "• <b>Lumbar lordosis</b> (أشهر تشوه في الـ Osteomalacia!)<br/>• <b>Trefoil pelvis</b> + <b>Bowing of legs</b> (لا يوجد pigeon chest أو radial deviation!).",
                            ],
                            [
                                "<b>Long bones &amp; Extraskeletal</b>",
                                "• Thick swollen metaphysis (wrist/ankle) + bowing<br/>• <b>Extraskeletal (3):</b> <b>Pot-belly abdomen</b> (ضعف عضلات البطن)، <b>Overweight</b> (قلة حركة)، <b>Lymphoid hyperplasia</b> (عدوى متكررة)",
                                "Pathological fractures + bone pain + proximal muscle weakness.",
                            ],
                        ],
                    },
                ],
            },
            {
                "id": "nut-vitb-pem",
                "title": "3) نقص فيتامين B وسوء التغذية البروتيني (PEM)",
                "badge": "مكمّل المنهج",
                "tone": "muted",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "Beri-Beri, Pellagra, Megaloblastic Anemia, Marasmus vs Kwashiorkor",
                        "headers": ["المرض", "السبب", "أهم المظاهر السريرية والباثولوجية"],
                        "rows": [
                            [
                                "<b>Beri-Beri (Vit B1)</b>",
                                "نقص Thiamine",
                                "• <b>Dry Beri-Beri:</b> Symmetrical <b>peripheral neuritis</b><br/>• <b>Wet Beri-Beri:</b> Congestive heart failure (الـ <b>Right ventricle</b> يتمدد ويتأثر أكثر مع fatty change).",
                            ],
                            [
                                "<b>Pellagra (Niacin)</b>",
                                "نقص Vit B3 / Tryptophan",
                                "الثلاثي <b>3 Ds:</b> <b>Dermatitis</b> (بأماكن الشمس)، <b>Diarrhea</b>، <b>Dementia</b>.",
                            ],
                            [
                                "<b>Vit B12 &amp; Folate</b>",
                                "نقص B12 (غالبًا نقص Intrinsic factor = Pernicious anemia) أو الفولات",
                                "<b>Megaloblastic anemia</b>؛ ونقص B12 فقط يسبب <b>Subacute combined degeneration of spinal cord</b> (أعمدة خلفية وجانبية).",
                            ],
                            [
                                "<b>Marasmus vs Kwashiorkor</b>",
                                "نقص كلي للسعرات (Marasmus) vs نقص بروتين مع سعرات شبه كافية (Kwashiorkor)",
                                "<b>Marasmus:</b> هزال شديد، فقدان دهون وعضلات، albumin شبه طبيعي.<br/><b>Kwashiorkor:</b> <b>Low serum albumin → Generalized Edema</b>، <b>Fatty liver</b>، تغير الجلد والشعر.",
                            ],
                        ],
                    },
                ],
            },
        ],
        "adaptations-genetics": [
            {
                "id": "ag-adaptations",
                "title": "1) التكيف الخلوي (Atrophy, Hypertrophy, Hyperplasia, Metaplasia & Dysplasia)",
                "badge": "Ch 2 · أساسي جداً",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "جدول التكيفات الخلوية الشامل + أمثلة الفاينال",
                        "headers": ["التكيف الخلوي", "التعريف الدقيق", "أهم الأنواع والأمثلة (تحفظ بالاسم!)"],
                        "rows": [
                            [
                                "<b>Atrophy</b>",
                                "نقص حجم العضو/النسيج بعد تمام نموه نتيجة صغر حجم الخلايا وقلة عددها",
                                "• <b>Physiologic:</b> <b>Thymus gland after puberty</b> · Uterus post-partum · Senile brain<br/>• <b>Pathologic types (6):</b><br/>1. <b>Ischaemic:</b> Brain atrophy due to <b>cerebral atherosclerosis</b><br/>2. <b>Neuropathic:</b> Muscle atrophy in <b>poliomyelitis</b> or nerve injury<br/>3. <b>Pressure:</b> Kidneys in hydronephrosis / sternum by aortic aneurysm<br/>4. <b>Disuse:</b> Fractured limb in cast / prolonged paralysis<br/>5. <b>Starvation &amp; Hormonal (Endocrine)</b>",
                            ],
                            [
                                "<b>Hypertrophy</b>",
                                "زيادة حجم العضو/النسيج نتيجة <b>زيادة حجم الخلايا</b> (دون زيادة عددها)",
                                "• <b>Physiologic:</b> Skeletal muscles in athletes · Gravid uterus (مع hyperplasia)<br/>• <b>Pathologic Adaptive/Compensatory:</b> <b>Hypertrophy of one kidney after surgical removal (nephrectomy) of the other</b><br/>• <b>Working hypertrophy:</b> Left ventricle in hypertension / Bladder proximal to stricture",
                            ],
                            [
                                "<b>Hyperplasia</b>",
                                "زيادة حجم العضو/النسيج نتيجة <b>زيادة عدد الخلايا المكونة له</b>",
                                "• <b>Physiologic:</b> Female breast at puberty/lactation · Compensatory liver regeneration<br/>• <b>Pathologic Hormonal:</b> <b>Endometrial hyperplasia due to estrogenic excess</b> · Benign prostatic hyperplasia · Lymphoid hyperplasia",
                            ],
                            [
                                "<b>Metaplasia</b>",
                                "تحول عكسي (Reversible) لنوع نسيج بالغ إلى نوع آخر بالغ أكثر تحملاً للتهيج المزمن",
                                "• <b>Squamous metaplasia</b> (تحول ظهارة غير حرشفية → <b>Stratified squamous</b>): <b>Bronchi in chronic smokers</b> · Urinary bladder in <b>bilharziasis</b> · Pancreatic/salivary ducts with stones<br/>• <b>Columnar metaplasia:</b> <b>Barrett's oesophagus</b> (Stratified squamous → Columnar mucus epithelium)<br/>⚠️ <b>هام:</b> Epithelial metaplasia قد تتحول إلى dysplasia ثم <b>Cancer</b>!",
                            ],
                            [
                                "<b>Dysplasia</b>",
                                "اضطراب غير سرطاني في نمو وتمايز الظهارة (متكرر التهيج — يسبق السرطان)",
                                "• <b>Loss of polarity</b> (الأنوية تبعد عن الغشاء القاعدي)<br/>• <b>Enlarged hyperchromatic pleomorphic nuclei</b> (<b>وليست أصغر!</b>)<br/>• <b>INCREASED mitotic activity</b> (زيادة الانقسامات — <b>وليست أقل!</b>)",
                            ],
                        ],
                    },
                ],
            },
            {
                "id": "ag-hypersensitivity",
                "title": "2) تفاعلات الحساسية المناعية (Hypersensitivity Reactions Types I–IV)",
                "badge": "مهم للأسئلة",
                "tone": "green",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "أنواع الحساسية الأربعة",
                        "headers": ["النوع", "الوسيط المناعي (Mediator)", "أشهر الأمثلة المقررة بالامتحان"],
                        "rows": [
                            ["<b>Type I (Anaphylactic / Immediate)</b>", "<b>IgE antibodies</b> على Mast cells &amp; Basophils", "Anaphylaxis · Bronchial asthma · Allergic rhinitis · Swimmer's itch"],
                            ["<b>Type II (Cytotoxic Antibody-mediated)</b>", "<b>IgG / IgM</b> ضد مستضدات على سطح الخلية", "<b>Rh incompatibility (Erythroblastosis foetalis)</b> · Incompatible blood transfusion"],
                            ["<b>Type III (Immune Complex-mediated)</b>", "<b>Antigen-Antibody complexes</b> + Complement", "Arthus reaction · Serum sickness · Post-streptococcal glomerulonephritis"],
                            ["<b>Type IV (Delayed / Cell-mediated)</b>", "<b>Sensitized T-lymphocytes</b> + Macrophages (بدون أجسام مضادة)", "<b>Tuberculosis</b> · <b>Leprosy</b> · Contact dermatitis · Transplant rejection"],
                        ],
                    },
                ],
            },
            {
                "id": "ag-genetics",
                "title": "3) الوراثة، الطفرات، وتشوهات الكروموسومات (Down Syndrome & Aberrations)",
                "badge": "Ch 2 · Genetics (يتكرر سنوياً)",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>Normal Human Karyotype:</b> يتكون من <span dir=\"ltr\">46</span> كروموسوم = <b><span dir=\"ltr\">22</span> pairs of autosomes + <span dir=\"ltr\">2</span> sex chromosomes</b> (<span dir=\"ltr\">XX</span> أو <span dir=\"ltr\">XY</span>) — انتبه من الفخ: ليس <span dir=\"ltr\">23</span> أو <span dir=\"ltr\">24</span> زوج autosomes ولا sex chromosome واحد!</li>"
                            "<li><b>Mutation:</b> هو <b>Permanent (irreversible) alteration</b> في تسلسل الـ DNA المكون للجين (وليس transient مؤقت!).</li>"
                            "<li><b>أسباب التشوهات الكروموسومية (<span dir=\"ltr\">Causes of Chromosomal Aberrations</span>):</b><br/>1) <b>Increased maternal age</b> (<span dir=\"ltr\">&gt; 35 years</span> — أهم سبب لعدم الانفصال)<br/>2) <b>Environmental factors during pregnancy:</b> <b>Hypoxia</b>، <b>Nutritional disturbances</b>، <b>Maternal infections</b> (مثل Rubella)<br/>3) <b>Ionizing radiation, cytotoxic drugs &amp; chemicals</b> (mutagens).</li>"
                            "<li><b>Down Syndrome (Trisomy 21):</b> العدد الكلي = <b><span dir=\"ltr\">47</span> كروموسوم</b>؛ السبب = <b>Non-disjunction</b> (تكرار رقم <span dir=\"ltr\">21</span>، وليس 20!). أهم الملامح: <b>Flat facial profile</b>، <b>Single transverse palmar crease (<span dir=\"ltr\">1</span> palmar crease</b> فقط، وليس 2 أو 3!)، epicanthic folds، وإعاقة ذهنية.</li>"
                            "</ul>"
                        ),
                    },
                    {
                        "kind": "compare",
                        "title": "Structural vs Numerical Chromosomal Aberrations",
                        "headers": ["النوع والتصنيف", "التعريف الدقيق", "الأهمية والفخاخ"],
                        "rows": [
                            [
                                "<b>Non-disjunction<br/>(Numerical)</b>",
                                "<b>Failure of a chromosome pair to separate</b> أثناء الانقسام الميوزي أو الميتوزي",
                                "يؤثر على <b>عدد الكروموسومات فقط (Number)</b> وليس تركيبها! ويسبب <b>Trisomy (47)</b> مثل Down syndrome أو Monosomy (45).",
                            ],
                            [
                                "<b>Trisomy<br/>(Numerical)</b>",
                                "<b>Gain of an extra chromosome</b> (زيادة كروموسوم على الزوج الطبيعى ليصبح ثلاثياً — المجموع 47)",
                                "مثال: Trisomy 21 (Down syndrome).",
                            ],
                            [
                                "<b>Deletion<br/>(Structural)</b>",
                                "<b>Loss of the whole or part of a chromosome</b> (فقدان جزء من المادة الوراثية)",
                                "قد تكون <b>Fatal due to loss of genetic material</b>!",
                            ],
                            [
                                "<b>Translocation<br/>(Structural)</b>",
                                "<b>Transfer of a broken segment of one chromosome to another chromosome</b>",
                                "يغيّر <b>تركيب الكروموسومات (Structure)</b> (متكرر سؤال التعريف حرفياً!).",
                            ],
                            [
                                "<b>Insertion / Inversion<br/>(Structural)</b>",
                                "إدراج أو انقلاب جزء كروموسومي داخل الكروموسوم نفسه أو كروموسوم آخر",
                                "كلاهما تغيّر <b>تركيبي (Structural)</b> وليس عددياً.",
                            ],
                        ],
                    },
                ],
            },
        ],
        "infectious-general": [
            {
                "id": "inf-principles",
                "title": "1) أساسيات العدوى، الفيروسات، ومتلازمات الدم والبكتيريا",
                "badge": "Ch 3 · المحاضرة 1",
                "tone": "green",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>ترتيب الأحجام (Microorganism Size):</b> <b>Viruses</b> هي <b>أصغر الكائنات الدقيقة (Smallest microorganisms)</b> — وليست البكتيريا ولا الفطريات!</li>"
                            "<li><b>Host-Parasite Balance:</b> الكائن يصبح ممرضاً (Pathogenic) فقط عند <b>اختلال التوازن / ضعف مناعة العائل</b> (وليس في وجود توازن!).</li>"
                            "<li><b>Acute vs Chronic Bacterial Infections:</b> <b>Typhoid fever, Bacillary dysentery &amp; Cholera</b> كلها عدوى بكتيرية <b>حادة (Acute)</b> — وليست مزمنة! أما المزمنة فهي <b>TB, Leprosy, Syphilis, Actinomycosis, Rhinoscleroma</b>.</li>"
                            "<li><b>خصائص العدوى الفيروسية (<span dir=\"ltr\">Viral Principles</span>):</b><br/>• الفيروس يتكاثر <b>داخل الخلايا فقط (Intracellularly only)</b>.<br/>• الخلايا الالتهابية السائدة في التهاب الفيروسات هي <b>Lymphocytes (Mononuclear cells)</b> — <b>وليست Neutrophils</b>!<br/>• آثار الفيروسات على الخلايا: <b>Cell death / Necrosis</b>، <b>Inflammation</b> (مثل Hepatitis)، <b>Cell proliferation</b> (مثل <b>Papilloma virus / HPV</b>)، أو Latency.</li>"
                            "<li><b>متلازمات انتشار البكتيريا بالدم (<span dir=\"ltr\">5</span>):</b> <b>Bacteremia</b> (عابرة بدون تكاثر) · <b>Septicemia</b> (تكاثر + سموم + صدمة) · <b>Toxemia</b> (سموم فقط بدون بكتيريا: Diphtheria/Tetanus) · <b>Pyemia</b> (جلطات قيحية تسبب Multiple uniform pyemic abscesses) · <b>Sapremia</b> (امتصاص سموم تعفن الأنسجة الميتة).</li>"
                            "</ul>"
                        ),
                    },
                    {
                        "kind": "compare",
                        "title": "Exotoxins vs Endotoxins & طرق انتقال الفيروسات",
                        "headers": ["البند / الفيروس", "التفاصيل والأمثلة (تحفظ لأسئلة الـ Matching)"],
                        "rows": [
                            ["<b>Exotoxins vs Endotoxins</b>", "<b>Exotoxins:</b> بروتينات يفرزها <b>Gram (+)</b>، تتلف بالحرارة (Heat-labile)، تُكوّن Toxoids، عمل نوعي دقيق.<br/><b>Endotoxins:</b> جدار خلية <b>Gram (−) (LPS)</b>، تتحرر بتحلل الخلية، مقاومة للحرارة (Heat-stable)، تسبب Fever &amp; DIC shock."],
                            ["<b>Inhalation (الهواء)</b>", "<b>Influenza virus</b> (شائع جداً بأسئلة التوصيل) · Varicella-zoster (Chickenpox)."],
                            ["<b>Ingestion (الفم)</b>", "<b>Hepatitis A virus (HAV)</b> · Poliomyelitis."],
                            ["<b>Inoculation (الجلد/الجروح)</b>", "<b>Varicella-zoster virus</b> (في جدول توصيل الكلية 2021–2023) · Herpes simplex · Rabies (عضّة حيوان)."],
                            ["<b>Injection / Parenteral</b>", "<b>Hepatitis B virus (HBV — DNA!)</b> · <b>HIV / AIDS</b> (نقل دم / إبر ملوثة)."],
                            ["<b>Bite of Vector / Animal</b>", "<b>Rabies virus</b> (عضّة كلب/حيوان مسعور ← <b>Hydrophobia</b>؛ يصيب الجهاز العصبي CNS وليس الرئة!) · Malaria (أنثى بعوضة Anopheles)."],
                        ],
                    },
                ],
            },
            {
                "id": "inf-hiv-viruses",
                "title": "2) الإيدز (HIV/AIDS) وفيروسات الجلد والأعصاب والكبد",
                "badge": "🔥 يتكرر في كل امتحان",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>HIV / AIDS:</b> فيروس <b>RNA</b> من عائلة <b>HTLV</b> (Human T-cell Leukemia/Lymphoma Virus — انتبه: <b>RNA وليس DNA!</b>). الخلية المستهدفة الأساسية هي <b>CD4+ T-helper lymphocytes</b> (<b>وليس CD8+ ولا Monocytes/Macrophages بشكل رئيسي</b>).</li>"
                            "<li><b>طرق انتقال HIV (<span dir=\"ltr\">3</span>):</b> (1) <b>Sexual</b> (الأشيع خصوصًا الشذوذ)، (2) <b>IV / Injection</b> (نقل دم، إبر ملوثة، زراعة أعضاء)، (3) <b>Maternal</b> (عبر المشيمة و<b>لبن الأم — Breast milk</b>!).</li>"
                            "<li><b>مظاهر ومضاعفات AIDS (<span dir=\"ltr\">4</span>):</b> (1) عدوى انتهازية (TB, Candida, Herpes)، (2) أورام خبيثة: <b>Kaposi's sarcoma</b> (ورم وعائي مميز جداً بالامتحان!) و Non-Hodgkin B-cell lymphoma، (3) <b>CNS pathology</b> (meningitis, peripheral neuropathy, و <b>progressive encephalopathy / AIDS dementia complex</b>)، (4) تضخم عام بالغدد الليمفاوية.</li>"
                            "<li><b>Herpes Zoster vs Herpes Simplex:</b> <b>Herpes zoster</b> يظهر كـ <b>painful vesicles along the distribution of nerves (dermatomal distribution)</b> (وليس Herpes simplex!). بينما <b>Herpes simplex</b> يصيب الجلد/المخاطية كما يصيب <b>الجهاز العصبي (Viral encephalitis)</b>.</li>"
                            "<li><b>Hepatitis B vs HPV (Oncogenic DNA Viruses):</b> كلا من <b>Hepatitis B virus (HBV)</b> و <b>Human Papilloma Virus (HPV)</b> فيروسات <b>DNA</b> مسرطنة (وليست RNA!)، وفيروس Hepatitis يسبب <b>Inflammation</b>/نخر بالكبد، بينما HPV يسبب <b>Cell proliferation</b>.</li>"
                            "</ul>"
                        ),
                    },
                ],
            },
            {
                "id": "inf-fungi-protozoa",
                "title": "3) الفطريات (Candidiasis & Actinomycosis) والطفيليات الأولية (Amoeba, Malaria, Toxoplasma)",
                "badge": "🔥 مهم جداً",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "مقارنة الأمراض الفطرية والطفيليات الأولية",
                        "headers": ["المرض والعامل المسبب", "العدوى والطبيعة", "أهم المظاهر السريرية والباثولوجية (موضع الأسئلة!)"],
                        "rows": [
                            [
                                "<b>Candidiasis (Moniliasis)<br/><i>Candida albicans</i></b>",
                                "<b>فطر انتهازي (Opportunistic Fungus — وليس Protozoa!)</b> يعيش طبيعيًا في الجسم (Normal flora)، يمرض عند ضعف المناعة/الكورتيزون/السكر",
                                "1) <b>Oral thrush:</b> <b>Creamy white pseudomembrane + painful ulceration</b><br/>2) <b>Candidal vaginitis:</b> إفرازات بيضاء كثيفة كالجبن وحكة (شائعة جداً وليست نادرة!)<br/>3) <b>Cutaneous:</b> ثنايا الجلد الرطبة (<b>Axilla</b>, groin, interdigital) + الأظافر (<b>Paronychia</b>)<br/>4) <b>Systemic:</b> في ناقصي المناعة وقد ينتقل <b>Iatrogenically</b> (كانيولا/قسطرة)",
                            ],
                            [
                                "<b>Actinomycosis<br/><i>Actinomyces israelii</i></b>",
                                "بكتيريا خيطية تعطي صورة شبيهة بالفطر (Endogenous)",
                                "جرانيولوما قيحية تتميز عيانياً بحبيبات صفراء اسمها <b>\"Sulphur granules\"</b>.<br/><b>4 أنواع (2018 Enumerate):</b> <b>Cervicofacial (الأشيع)</b>، Thoracic، Abdominal (ileocaecal)، Pelvic.",
                            ],
                            [
                                "<b>Amoebiasis<br/><i>Entamoeba histolytica</i></b>",
                                "طفيلي أولي (Protozoa) ينتقل بالـ <b>Ingestion of mature cysts</b>",
                                "• القولون فقط يُصاب (حماية الفم/المعدة HCl/الأمعاء بالصفراء) ← <b>Dysentery &amp; flask-shaped ulcers</b>.<br/>• <b>6 مضاعفات:</b> <b>Ameboma</b> (ورم التهابي يُشخص خطأ كسرطان!)، Fibrosis/stricture، 2ry bacterial، Perforation/peritonitis، <b>Rectal prolapse</b>، <b>Amoebic liver abscess</b> (بالفص الأيمن العلوي، يحتوي مادة بنية <b>Chocolate / Anchovy-sauce</b> — <b>وليس صديد Pus!</b>).",
                            ],
                            [
                                "<b>Malaria<br/><i>Plasmodium (V, F, O, M)</i></b>",
                                "طفيلي أولي (Protozoa) ينتقل بـ <b>Bite of vector (Female Anopheles)</b>",
                                "• تكسير كرات الدم → أنيميا + ترسيب <b>Malarial pigment in RES → Hepatosplenomegaly</b>.<br/>• <b>أخطر نوع:</b> <b><i>P. falciparum</i></b> (الملايا الخبيثة: <b>Blackwater fever</b> + نزيف/جلطات دقيقة بالمخ).",
                            ],
                            [
                                "<b>Toxoplasmosis<br/><i>Toxoplasma gondii</i></b>",
                                "طفيلي أولي ينتقل بالمشيمة (Congenital) أو <b>Ingestion</b> (لحم غير مطهو جيدًا / تلوث فضلات القطط المصابة)",
                                "• <b>Congenital:</b> إجهاض متكرر.<br/>• <b>Acquired:</b> <b>Lymph node enlargement (خاصة Cervical)</b> + <b>Hepatosplenomegaly</b> + <b>Microgranulomata</b>.",
                            ],
                        ],
                    },
                ],
            },
        ],
        "granulomas": [
            {
                "id": "gr-overview-tb",
                "title": "1) الجرانيلوما والدرن (Tuberculosis, Primary Complex, Intestinal TB & Pott's Disease)",
                "badge": "Ch 4 · ركيزة الفاينال",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>Granuloma Cells:</b> الخلايا السائدة في الجرانيلوما هي <b>Modified macrophages تُسمى Epithelioid cells</b> (<b>وليس modified lymphocytes!</b>) + <b>Langhans' giant cells</b> (مميزة للـ TB) + lymphocytes + plasma cells + fibroblasts.</li>"
                            "<li><b>طبيعة الـ TB وبقاء البكتيريا:</b> مرض بكتيري مزمن يتميز بـ <b>Caseation necrosis</b>؛ <b>Diabetes mellitus</b> عامل مهيئ للعدوى؛ وفي الآفات المتليفة المتكلسة المتعافية تبقى البكتيريا <b>حية (Alive)</b> قابلة للتنشيط لاحقاً (لذلك Secondary TB لا يشترط عدوى جديدة دائماً!).</li>"
                            "<li><b>طرق العدوى بالـ TB:</b> <b>Inhalation</b> (الأشيع)، <b>Ingestion</b> (لبن ملوث خام → bovine TB معوي/لوزي)، <b>Skin inoculation</b> — أما <b>Injection فليس من طرق العدوى</b>!</li>"
                            "<li><b>Primary Complex (<span dir=\"ltr\">3</span> مكونات في <span dir=\"ltr\">4</span> أماكن فقط):</b> آفة موضع الدخول (مثل <b>Ghon's focus</b> بالرئة) + <b>TB lymphangitis</b> + <b>Caseating lymphadenitis</b> (لا يشمل Arteritis!). ولا يحدث إلا في <b><span dir=\"ltr\">4</span> أعضاء: Lung, Intestine (ileocaecal), Tonsil, Skin</b> — ولا يوجد في Liver / Kidney / Brain / Spleen!</li>"
                            "<li><b>Secondary Pulmonary TB:</b> يصيب <b>الكبار (Adulthood)</b>، أشيع موضع = <b>Lung Apex</b>، ويتميز بـ <b>Cavity formation</b>.</li>"
                            "<li><b>Secondary Intestinal TB &amp; Peritonitis:</b> أشيع موضع للأمعاء = <b>Ileocaecal region</b> (وليس rectosigmoid ولا large intestine!) → قرح عرضية ومضاعفات مثل التضيق، <b>Bleeding per rectum</b>، أو التهاب بريتوني. في <b>TB Peritonitis</b>: نوع <b>Dry</b> = مناعة عالية و<b>أفضل إنذار (Best prognosis)</b>، ونوع <b>Wet</b> = مناعة منخفضة و<b>أسوأ إنذار (Worst prognosis)</b>.</li>"
                            "<li><b>TB of Bone &amp; Pott's Disease:</b> يصيب أطراف العظام الطويلة والفقرات (<b>Long bones &amp; vertebrae</b> — وليس flat/short bones!). <b>Pott's disease</b> تصيب أشيعًا <b>Lower thoracic &amp; upper lumbar vertebrae</b>، وتُدمر <b>جسم الفقرة والـ Intervertebral disc معاً</b> (عكس سرطان العمود الفقري الذي يترك الغضروف سليماً!). المضاعفات: <b>Kyphosis، Paraplegia، و Cold abscess</b> (يحتوي <b>Caseous material</b> وليس صديد ولا علامات التهاب حاد!).</li>"
                            "<li><b>Miliary vs Isolated Organ TB:</b> عدد كبير من البكتيريا مع <b>مناعة ضعيفة (Low resistance)</b> ← <b>Miliary TB</b>؛ عدد قليل مع مناعة عالية ← Isolated organ TB.</li>"
                            "</ul>"
                        ),
                    },
                ],
            },
            {
                "id": "gr-leprosy-rhino",
                "title": "2) الجذام (Leprosy) والجرانيولوما الأنفية (Rhinoscleroma — 2018)",
                "badge": "Ch 4 · هام جداً",
                "tone": "green",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "Tuberculoid (TT) vs Lepromatous (LL) Leprosy",
                        "headers": ["المقارنة", "Tuberculoid Leprosy (TT)", "Lepromatous Leprosy (LL)"],
                        "rows": [
                            ["<b>الحالة والشدة</b>", "<b>Least severe (Mildest type)</b> · مناعة خلوية قوية", "<b>Severest progressive type</b> · مناعة خلوية ضعيفة"],
                            ["<b>الخلايا المميزة</b>", "Well-formed granuloma + Langhans giant cells + قليل بكتيريا", "كثرة هائلة من Macrophages بسيتوبلازم رغوي باهت (<b>Pale foamy cytoplasm — Lepra/Virchow cells</b>)"],
                            ["<b>الآفات المصابة</b>", "Skin lesions, <b>Neural lesions</b> (يؤثر على الأعصاب بشدة!), Trophic lesions — <b>NO Visceral lesions!</b>", "Skin nodules (<b>Leonine facies</b>), Neural, Trophic + <b>Visceral lesions (ONLY in LL!)</b>"],
                            ["<b>الانتقال وفترة الحضانة</b>", "فترة حضانة <b>طويلة (Long incubation period)</b>؛ ينتقل بـ <b>Direct prolonged contact with untreated patient</b> (لا توجد أماكن محصورة بالـ lower thoracic/upper lumbar كما يُفبرك في الأسئلة!)", "نفس طرق الانتقال؛ Lepromin test: TT <b>+ve</b> vs LL <b>−ve</b>."],
                        ],
                    },
                    {
                        "kind": "callout",
                        "label": "Gross Picture of Rhinoscleroma (سؤال مقالي 2018!)",
                        "html": "جرانيولوما مزمنة بالأنف تسببها <i>Klebsiella rhinoscleromatis</i> وتمر بثلاثة أطوار عيانياً: (1) <b>Atrophic/catarrhal stage</b> (اتساع التجويف الأنفي وقشور)، (2) <b>Granulomatous/nodular stage</b> (عقيدات صلبة وردية إلى رمادية مطاطية تسد فتحتي الأنف والبلعوم الأنفي مع تشوه <b>Hebrà nose</b>)، (3) <b>Cicatricial/fibrotic stage</b> (تليف وضيق شديد بالممر الهوائي). مجهرياً: <b>Mikulicz foamy cells</b> + <b>Russell bodies</b>.",
                    },
                ],
            },
            {
                "id": "gr-syphilis",
                "title": "3) الزهري (Syphilis — المكتسب والخلقي بكل المراحل والفخاخ)",
                "badge": "🔥 منجم أسئلة Matching & T/F",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "جدول مراحل Syphilis الكامل",
                        "headers": ["المرحلة", "الآفات المميزة (Pathological Manifestations)", "فخاخ التمييز بالامتحان"],
                        "rows": [
                            [
                                "<b>Primary Acquired<br/>(<span dir=\"ltr\">2–4 wks</span>)</b>",
                                "• <b>Chancre</b> (تقرح غير مؤلم تناسلي أو خارج تناسلي)<br/>• تضخم الغدد الليمفاوية الإقليمية",
                                "يلتئم تلقائياً <b>دون ترك ندبة (Without scarring even in absence of treatment!)</b> — الفخ: يقولك 'only when treated' ← غلط!",
                            ],
                            [
                                "<b>Secondary Acquired<br/>(<span dir=\"ltr\">2–3 mos</span>)</b>",
                                "• <b>Skin:</b> Rash (macules/papules/pustules)، <b>Alopecia</b>، <b>Condyloma lata</b>، Leukoderma<br/>• <b>Mucosa:</b> Mucous patches + Snail-track ulcers<br/>• <b>Generalized PAINLESS lymphadenopathy</b> + Diffuse syphilitic reaction",
                                "• هي <b>أعلى مرحلة في العدوى (Highly infective stage)</b>.<br/>• الغدد هنا <b>PAINLESS (ليست مؤلمة!)</b> — الفخ: لو كتب 'painful' تبقى False!",
                            ],
                            [
                                "<b>Tertiary Acquired<br/>(Years later)</b>",
                                "• <b>Localized: Syphilitic Gumma</b> (كتلة مطاطية بها نخر في الكبد/الخصية/العظم/سقف الحلق/المخ)<br/>• <b>Diffuse: CVS &amp; CNS lesions</b> (Aortitis/aneurysm, Neurosyphilis)",
                                "الـ <b>Gumma آفة موضعية (Localized، وليست diffuse!)</b>، أما التفاعل الـ diffuse هنا يصيب CVS &amp; CNS.",
                            ],
                            [
                                "<b>Early Congenital<br/>(<span dir=\"ltr\">&lt; 2 yrs</span>)</b>",
                                "• تشبه الثانوي (طفح، Condyloma lata، mucous patches)<br/>• + علامات مبكرة خاصة: <b>Syphilitic rhagades</b>، <b>Pneumonia alba</b>، <b>Syphilitic liver cirrhosis</b>، <b>Syphilitic epiphysitis</b>",
                                "<b>لا يشترط ظهورها عند الولادة فوراً (must appear at birth = FALSE!)</b>؛ قد تظهر في أي وقت خلال <b>أول سنتين</b>!",
                            ],
                            [
                                "<b>Late Congenital<br/>(<span dir=\"ltr\">&gt; 2 yrs</span>)</b>",
                                "• <b>Saddle-shaped nose deformity</b> (الأنف)<br/>• <b>Hutchinson's teeth</b> (صغيرة، مشقوقة notched، متباعدة widely spaced)<br/>• <b>Interstitial keratitis → Corneal opacity</b><br/>• <b>8th cranial nerve deafness</b><br/>• <b>Sabre tibia</b> + <b>Clutton's joints</b> + Palatal perforation",
                                "<b>Hutchinson's triad (3):</b> Hutchinson's teeth + Interstitial keratitis + Nerve deafness (<b>لا تشمل Sabre tibia ولا Saddle nose!</b>).",
                            ],
                        ],
                    },
                ],
            },
            {
                "id": "gr-schisto",
                "title": "4) البلهارسيا (Schistosomiasis — الطور الممرض، المثانة، القولون، والكبد)",
                "badge": "🔥 الأعلى تكراراً على الإطلاق",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "callout",
                        "label": "قاعدة التفاعل الخماسي (Worm vs Ovum)",
                        "html": "• <b>Cercaria</b> ← <b>Swimmer's itch</b> (وليس من البويضات ولا الديدان الميتة!).<br/>• <b>Living Adult Worm</b> ← لا يسبب تفاعلاً التهابيًا بسبب الـ <b>Protective coat</b>؛ ينتج صبغة تسبب hepatosplenomegaly.<br/>• <b>Dead Adult Worm</b> ← نخر حاد شديد، بالرئة = <b>Verminous pneumonia</b> (وليس البويضات!).<br/>• <b>Living Ovum</b> ← يثير <b>Bilharzial granuloma</b> (macrophages, lymphocytes, plasma cells, eosinophils, giant cells) ← <b>Bilharzioma</b>.<br/>• <b>Dead Ovum</b> ← <b>Calcification → Sandy patches</b>.",
                    },
                    {
                        "kind": "compare",
                        "title": "مقارنة Urinary vs Intestinal Bilharziasis و Portal Hypertension",
                        "headers": ["وجه المقارنة", "Urinary (S. haematobium)", "Intestinal (S. mansoni)"],
                        "rows": [
                            ["<b>الموضع والنسيج</b>", "المثانة (Posterior wall &amp; trigone) في طبقة <b>Lamina propria</b>", "القولون السيني والمستقيم (<b>Rectosigmoid</b> — وليس ascending!) في طبقة <b>Submucosa</b>"],
                            ["<b>الآفة الأشهر والأبرز</b>", "<b>Sandy patches</b> (dirty yellow calcified ova — أشيع بالبولية) + <b>Terminal haematuria</b>", "<b>Bilharzial polyps</b> (أشيع بالقولون؛ تسبب ضيق معوي لو كثرت) + <b>Closed bilharziasis</b> (بسبب <b>Fibrosis</b> وتُشخص بـ <b>Rectal snip</b> وليس دائماً بالبراز!)"],
                            ["<b>أهم المضاعفات والانتشار</b>", "• قرح، حصوات، ناسور، انسداد عنق المثانة ← <b>Hydronephrosis &amp; Chronic renal failure</b><br/>• <b>Carcinoma of bladder (SCC &amp; AdenoCA)</b><br/>• ينتشر للرئة (<b>Lung</b>)", "• ديسنتاريا، نزيف، انسداد معوي، ينتشر عبر البوابة إلى <b>Liver → Bilharzial hepatic fibrosis</b><br/>• <b>ملاحظة المنهج بالامتحان:</b> لا علاقة مؤكدة حتمية لـ S. mansoni بسرطان القولون (يأتي في الصح والغلط بصياغة كلاسيكية، وإن ورد سؤال استنتاجي في 2021-tf-07 انتبه للصياغة!)."],
                            ["<b>Portal Hypertension</b>", "لا يحدث مع البولية المعزولة (مضاعفة كبَدية معوية فقط!)", "• <b>Splenomegaly</b> + <b>Ascites</b> + <b>Portal vein thrombosis</b><br/>• <b>Portosystemic anastomoses (3):</b> Esophageal varices (hematemesis + melena)، <b>Piles</b> (تسبب <b>Bleeding per rectum</b> وليس melena!)، <b>Caput medusae</b> (لا تسبب hemoptysis!)."],
                        ],
                    },
                ],
            },
        ],
        "neoplasia": [
            {
                "id": "neo-nomenclature",
                "title": "1) التسمية والتفرقة بين الحميد والخبيث ومعايير الخلية الخبيثة",
                "badge": "Ch 5 · مهم جداً",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "جدول التسمية + المقارنة بين Benign و Malignant",
                        "headers": ["القاعدة / المعيار", "الحميد (Benign)", "الخبيث (Malignant — Cancer)"],
                        "rows": [
                            ["<b>التسمية الظهارية (Epithelial)</b>", "Surface → <b>Papilloma</b><br/>Glandular → <b>Adenoma</b>", "Surface / Glandular → <b>Carcinoma</b> (Squamous / Adenocarcinoma)"],
                            ["<b>تسمية النسيج الضام (Connective / Mesenchymal)</b>", "اسم النسيج + <b>-oma</b> (Lipoma, Fibroma, Osteoma, Chondroma)", "اسم النسيج + <b>Sarcoma</b> (Liposarcoma, Osteosarcoma, Chondrosarcoma)"],
                            ["<b>الاستثناءات والـ Origin</b>", "نمو محدود مغلف بدون غزو؛ لاحقة -oma ليست خبيثة عادةً", "جميع الأورام الخبيثة تبدأ من <b>خلية واحدة (Single cell origin)</b>. الاستثناءات الخبيثة بـ -oma: Osteoclastoma (locally malignant)، Melanoma، Lymphoma."],
                            ["<b>معايير الخلية الخبيثة<br/>(Cellular Criteria — 2019)</b>", "تمايز منتظم (Well-differentiated)، أنوية طبيعية متساوية الحجم، قطبية سليمة، انقسامات نادرة منتظمة", "1) Pleomorphism (تعدد الأشكال)<br/>2) <b>Large hyperchromatic nuclei</b> (نواة كبيرة داكنة — <b>وليست صغيرة!</b>)<br/>3) <b>Loss of polarity</b> (ابتعاد النواة عن basement membrane)<br/>4) Prominent nucleoli &amp; <b>High abnormal mitoses</b><br/>5) Tumour giant cells"],
                        ],
                    },
                ],
            },
            {
                "id": "neo-grade-stage",
                "title": "2) التدرج والتصنيف المرحلي (Grading vs Staging) ومراحل التسرطن (Carcinogenesis)",
                "badge": "🔥 تكرر 5 مرات",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "Grading vs Staging & Stages of Carcinogenesis",
                        "headers": ["المفهوم", "التعريف الدقيق (من الامتحانات حرفياً)", "تأثيره على الإنذار (Prognosis)"],
                        "rows": [
                            ["<b>Tumour Grading</b>", "<b>Degree of differentiation of the tumour</b> (درجة تشابه خلايا الورم بالخلايا الطبيعية الأصلية)", "<b>Grade 1 = Best prognosis</b> | <b>Grade 4 = Worst prognosis</b> (كلما قل الـ Grade زاد التمايز وتحسن الإنذار)."],
                            ["<b>Tumour Staging</b>", "<b>Extent of spread of the tumour within the patient</b> (حجم الورم والغدد والانبثاث TNM)", "<b>Stage 1 = Best prognosis</b> | <b>Stage 4 = Worst prognosis</b> (كلما قل الـ Stage تحسن الإنذار)."],
                            ["<b>1. Initiation (المرحلة الأولى)</b>", "تغيرات جينية دائمة لا رجعة فيها بالحمض النووي — <b>Irreversible changes in the genome (mutation)</b>", "سريعة وتحدث بفعل Initiators (أشعة، مواد كيميائية، فيروسات)."],
                            ["<b>2. Promotion (المرحلة الثانية)</b>", "تكاثر وانتشار الخلايا المبدوءة بفعل محفزات غير طفورية (<b>Promoters</b> مثل الهرمونات!)", "قابلة للرجوع نسبيًا عند إزالة المحفز — لاحظ: الهرمونات تعمل كـ <b>Promoters وليس Initiators</b>!"],
                            ["<b>3. Progression (المرحلة الثالثة)</b>", "تحول مستمر نحو السلوك الخبيث (عدم استقرار جيني، غزو الأنسجة، <b>Metastasis</b>)", "غير عكوسة ومسؤولة عن خطورة الورم السريرية."],
                        ],
                    },
                    {
                        "kind": "callout",
                        "label": "Aetiological Factors of Cancer (2018 & p19 Enumerate)",
                        "html": "<b>1) Physical:</b> <b>UV rays</b> (الجلد: <b>White races أكثر عرضة و Dark races أقل عرضة</b>)، Ionizing radiation.<br/><b>2) Chemical:</b> <b>Aflatoxins</b> (كبد — كيميائي وليس فيزيائي!)، قطران التدخين.<br/><b>3) Biological / Oncogenic viruses:</b> DNA (<b>HBV, HPV, EBV</b>) vs RNA (<b>HTLV, HCV</b>).<br/><b>4) Hormonal promoters</b> (estrogen/endometrial carcinoma).<br/><b>5) Heredity &amp; Predisposition:</b> <b>Colorectal carcinoma</b>، <b>Ovarian carcinoma</b>، Retinoblastoma؛ وبوجه عام <b>Males أكثر عرضة للسرطان من Females</b>.",
                    },
                ],
            },
            {
                "id": "neo-spread",
                "title": "3) طرق انتشار الأورام الخبيثة (Methods of Spread & Metastasis)",
                "badge": "🔥 الأعلى بالامتحانات",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>معنى Metastasis حرفياً:</b> انتقال الورم من الموضع الأساسي لموضع بعيد مستقل — <b>\"Transformation of residence\"</b>.</li>"
                            "<li><b>1. Direct Spread (الانتشار المباشر):</b> تسلل الخلايا الخبيثة للأنسجة المجاورة عبر المسارات الأقل مقاومة (<b>Planes of least resistance</b>).</li>"
                            "<li><b>2. Lymphatic Spread:</b> هو الطريق المبكر المميز للـ <b>Carcinomas</b> وصولاً للغدد الليمفاوية الإقليمية (أما Sarcomas فدموياً مبكراً).</li>"
                            "<li><b>3. Blood Spread (Hematogenous):</b> عبر الوريد البابي ← <b>Liver</b> (أورام المعدة والقولون والمريء)، وعبر الأوردة الجهازية ← <b>Lung</b> (مثل <b>Thyroid carcinoma</b> والكلية والساركوما).<br/>• <b>الأعضاء الشائعة للانبثاث (Common sites):</b> <b>Lung, Liver, Bone, Brain</b>.<br/>• <b>الأعضاء النادرة (Rare — ليست شائعة!):</b> <b>Spleen, Heart, Skeletal muscle, Large intestine, Pancreas</b>!</li>"
                            "<li><b>4. Transcoelomic Spread:</b> انتقال عبر تجويف البريتون أو البلورة — وأشهر مثال بالامتحان: <b>Krukenberg tumour</b> (ورم بالمعدة ينتقل للمبيضين عبر البريتون — <b>وليس Direct implantation!</b>).</li>"
                            "<li><b>5. Direct Implantation:</b> انتقال مباشر بالتماس مثل انتقال السرطان من <b>الشفة العليا للشفة السفلى (Upper lip to lower lip)</b>.</li>"
                            "<li><b>6. Transluminal Implantation:</b> انتقال عبر تجويف قناة طبيعية مثل انتقال ورم من <b>الكلية إلى المثانة البولية (Kidney to urinary bladder)</b> مع البول عبر الحالب!</li>"
                            "</ul>"
                        ),
                    },
                ],
            },
        ],
        "musculoskeletal": [
            {
                "id": "msk-dystrophy-om",
                "title": "1) أمراض نمو العظم، هشاشة العظام، والتهاب العظم والنخاع (Osteomyelitis)",
                "badge": "Ch 6 · أساسي",
                "tone": "green",
                "nodes": [
                    {
                        "kind": "html",
                        "html": (
                            "<ul>"
                            "<li><b>Osteodystrophies (تعريف مهم):</b> هي <b>Abnormalities of bone growth and structure</b> وتشمل: <b>Fibrous dysplasia</b> (قد ترتبط بمتلازمة <b>Albright syndrome</b> وتتحول إلى <b>Osteosarcoma</b>)، <b>Paget's disease of bone</b> (قد يتحول إلى <b>Osteosarcoma</b> أيضًا)، <b>Osteitis fibrosa cystica</b> (بسبب <b>prolonged hyperparathyroidism</b>)، و <b>Osteoporosis</b> — <b>بينما Rickets/Osteomalacia تتبع نقص الفيتامينات لا الـ Osteodystrophies!</b></li>"
                            "<li><b>Osteoporosis (هشاشة العظام):</b> نقص كثافة العظم مع بقاء التمعدن طبيعياً. الأسباب: التقدم بالعمر، ما بعد انقطاع الطمث، الكورتيزون، وسوء التغذية، والـ <b>Paralysis / immobilization (عدم الحركة)</b> — أما <b>Increased physical activity</b> فتقوي العظم ولا تسبب هشاشة! أهم مضاعفة: <b>Pathological fracture</b>.</li>"
                            "<li><b>توضيح مهم بين 3 مصطلحات:</b> <b>Osteoporosis</b> = ترقق/فقدان الكتلة العظمية (لا يسبب تسمك!). <b>Osteolytic lesions</b> = تآكل العظم (<b>لا يسبب تسمك Bone thickening!</b>). <b>Osteosclerotic / Osteopetrosis</b> = تصلب وتسمك كثافة العظم.</li>"
                            "<li><b>Complications of Osteomyelitis (سؤال مقالي 2019):</b> (1) Septicemia &amp; Pyemia، (2) <b>Pathological fracture</b>، (3) الإزمان وتكون Sequestrum/Involucrum، (4) Suppurative arthritis، (5) Secondary amyloidosis، (6) <b>Squamous cell carcinoma (Marjolin ulcer)</b> بمسار الناسور المزمن.</li>"
                            "</ul>"
                        ),
                    },
                ],
            },
            {
                "id": "msk-bone-tumours",
                "title": "2) أورام العظام (الموقع، الشكل، الأشعة، والتمييز بين الورم والدرن)",
                "badge": "🔥 يتكرر بالماتشينج والـ MCQ",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "كل أورام العظام في جدول واحد",
                        "headers": ["الورم العظمي", "السلوك والموقع الأشهر", "الأعراض والمظهر العياني والإشعاعي المميز"],
                        "rows": [
                            [
                                "<b>Compact Osteoma</b><br/>(Benign)",
                                "حميد — <b>Skull &amp; paranasal sinuses</b>",
                                "غير مؤلم عادةً (بطيء النمو، كثيف بالعظم — <b>الفخ: ليس مؤلماً بالليل ولا يُخفف بالأسبرين!</b>).",
                            ],
                            [
                                "<b>Osteoid Osteoma</b><br/>(Benign)",
                                "حميد — <b>Long bones (Femur &amp; Tibia)</b> (<b>وليس عظام الجمجمة!</b>)",
                                "<b>ورم مؤلم جداً (Painful tumour)</b>: ألم ليلي (<b>Nocturnal pain</b>) يتحسن بالـ <b>Aspirin</b>!",
                            ],
                            [
                                "<b>Osteochondroma</b><br/>(Benign — الأشيع حميدًا)",
                                "حميد (عظم + غضروف) — <b>Around the knee joint</b> (<b>وليس الحوض!</b>)",
                                "بروز عظمي مغطى بغضروف يشبه عيش الغراب — <b>\"Mushroom-shaped\"</b>.",
                            ],
                            [
                                "<b>Osteoclastoma</b><br/>(Giant Cell Tumour)",
                                "<b>Locally malignant bone tumour</b> — <b>Around the knee joint</b> (<b>وليس الكاحل Ankle!</b>)",
                                "خلايا عملاقة متعددة الأنوية (<b>Giant cells</b>) + قشرة رقيقة تتكسر بـ <b>\"Egg-shell like\"</b> + أشعة <b>\"Honey-combed / Soap-bubble\"</b>.",
                            ],
                            [
                                "<b>Osteosarcoma</b><br/>(Primary Malignant)",
                                "<b>أشيع ورم خبيث أولي (Commonest PRIMARY malignant)</b> — <b>Around knee joint</b> (<b>وليس الورك ولا الكاحل!</b>)",
                                "الأشعة المميزة جداً: <b>\"Codman's triangle\"</b> + <b>\"Sun-ray appearance\"</b>.",
                            ],
                            [
                                "<b>Metastatic Bone Tumours</b>",
                                "<b>أشيع ورم خبيث بالعظام عموماً (Commonest malignant bone tumour overall!)</b>",
                                "• معظمها <b>Osteolytic</b> يسبب كسوراً مرضية؛ <b>Prostatic carcinoma</b> تعطي <b>Osteosclerotic</b> metastases.<br/>• <b>فارق العمود الفقري القاتل:</b> انبثاثات العمود الفقري تدمر جسم الفقرة مع <b>سلامة الـ Intervertebral disc</b> (بعكس <b>Pott's disease</b> اللي بيدمر الفقرة والغضروف!).",
                            ],
                        ],
                    },
                ],
            },
            {
                "id": "msk-joints-muscle",
                "title": "3) التهابات المفاصل (OA vs RA) وأمراض الأعصاب والعضلات",
                "badge": "Ch 6 · حاسم جداً",
                "tone": "green",
                "nodes": [
                    {
                        "kind": "compare",
                        "title": "Osteoarthritis vs Rheumatoid Arthritis",
                        "headers": ["المعيار", "Osteoarthritis (OA)", "Rheumatoid Arthritis (RA)"],
                        "rows": [
                            ["<b>الطبيعة والتوزيع</b>", "تآكل تنكسي (Degenerative) يصيب بالأساس <b>Weight-bearing joints</b> (الركبة، الورك)", "التهاب مناعي ذاتي متماثل (<b>Symmetrical — وليس asymmetrical!</b>) يصيب <b>Small peripheral joints</b> (<b>وليس Axial skeleton!</b>)"],
                            ["<b>التشوهات والأشعة</b>", "<b>Osteophytes</b> (نتوءات عظمية) + ضيق مسافة المفصل + subchondral sclerosis", "<b>Pannus</b> + <b>Swan-neck deformity in the FINGERS</b> (<b>وليس مفصل الرسغ Wrist!</b>)"],
                            ["<b>توقيت التيبس<br/>(Joint Stiffness)</b>", "تيبس قصير صباحاً أو بعد الراحة، والألم والتيبس <b>يسوءان مع النشاط والحركة خلال اليوم (لا يتحسن بالنشاط!)</b>", "تيبس صباحي طويل مميز (<b>Morning stiffness &gt; 1 hour</b>) <b>ويتحسن مع الحركة</b>!"],
                        ],
                    },
                    {
                        "kind": "compare",
                        "title": "الأمراض العصبية العضلية (Neuromuscular)",
                        "headers": ["المرض", "السبب / الآلية الدقيقية (لأسئلة الصح والغلط)", "أهم المظاهر"],
                        "rows": [
                            ["<b>Duchenne Muscular Dystrophy</b>", "<b>مرض وراثي (X-linked recessive — وليس Autoimmune!)</b> بسبب <b>غياب (Absence)</b> جين وبروتين <b>Dystrophin</b>", "ضعف عضلي تدريجي مبكر + Pseudohypertrophy بسمانة الساق + علامة Gowers."],
                            ["<b>Becker Muscular Dystrophy</b>", "مرض وراثي (X-linked) بسبب <b>تحوّر/طفرة في الـ Dystrophin (Mutated dystrophin)</b> (<b>وليس غياب الجين بالكامل!</b>)", "أخف وأبطأ تقدمًا من Duchenne لأنه يوجد dystrophin متحور جزئي الوظيفة."],
                            ["<b>Myasthenia Gravis</b>", "مرض مناعي ذاتي: <b>Autoantibodies against postsynaptic acetylcholine receptors</b>", "ضعف وإعياء عضلي يزداد مع المجهود (Ptosis, diplopia, dysphagia)."],
                            ["<b>Dermatomyositis</b>", "التهاب مناعي للعضلات والجلد", "<b>Proximal muscle weakness + characteristic skin rash</b> (طفح بالوجه/الجفون والمفاصل)."],
                        ],
                    },
                ],
            },
        ],
    }


def get_expected_summaries():
    """Return high-yield condensed revision summary cards focused on top repeated traps & numbers."""
    return {
        "exp-capsule": [
            {
                "id": "exp-top-rules",
                "title": "🔥 كبسولة التوقعات (أهم 12 قاعدة تحللك نص الامتحان فوراً)",
                "badge": "أعلى تكرار 2018–2023 + PT9",
                "tone": "hot",
                "nodes": [
                    {
                        "kind": "callout",
                        "label": "تقسيمة الشباتر بالمنهج + خريطة الأسئلة",
                        "html": "<b>الشامل</b> مُقسّم حسب الشباتر الـ 6 بالمنهج (<b>Ch 1</b> Nutrition · <b>Ch 2</b> Adaptation, Hypersensitivity &amp; Genetics · <b>Ch 3</b> Infectious · <b>Ch 4</b> Granulomas · <b>Ch 5</b> Neoplasia · <b>Ch 6</b> MSK)، وكل سؤال في الصفحتين مكتوب عليه اسم الشابتر والدرس مباشرة!",
                    },
                    {
                        "kind": "compare",
                        "title": "فخاخ الصح والغلط المتكررة (الكلمة اللي بتقلب الجملة)",
                        "headers": ["الموضوع", "الصح الأكيد ✓", "الفخ اللي بيتعكس ✗"],
                        "rows": [
                            ["<b>TB Primary &amp; Healing</b>", "3 مكونات في <b>4 أماكن فقط (Lung, Intestine/ileocaecal, Tonsil, Skin)</b>؛ والبكتيريا تبقى <b>Alive</b>؛ و <b>Pott's</b> يصيب <b>Lower thoracic / upper lumbar</b> ويدمر <b>الفقرة + IVD</b>؛ و <b>Dry</b> الأفضل (high resistance) و <b>Wet</b> الأسوأ", "Primary TB in kidney/spleen/any organ أو includes arteritis (✗) · Bacteria die in healed lesions (✗) · Pott's in lower lumbar/sacral (✗) · Metastases destroy IVD (✗)"],
                            ["<b>Leprosy</b>", "<b>Long</b> incubation؛ <b>Tuberculoid</b> = الأخف؛ <b>Lepromatous</b> = الأشد + <b>Lepra foamy cells</b> + <b>Visceral lesions</b> (الوحيد!)؛ وتؤثر على الأعصاب", "Short incubation (✗) · Doesn't affect nerves (✗) · Most common site lower thoracic/upper lumbar (✗)"],
                            ["<b>Syphilis</b>", "<b>Chancre</b> يلتئم <b>بدون scar حتى بلا علاج</b>؛ <b>2ry</b> أعلى عدوى + <b>PAINLESS generalized LN</b> + alopecia + condyloma lata؛ <b>3ry</b> Localized Gumma؛ <b>Early congenital</b> بأول سنتين؛ <b>Late</b> = Nose (Saddle), <b>Sabre tibia</b>, <b>Clutton's joints</b>, <b>Triad (Teeth + Keratitis + Deafness)</b>", "Heals only when treated (✗) · Painful LN (✗) · Early must appear at birth (✗) · Gumma diffuse / Condyloma in 3ry (✗) · Clutton's/Rhagades/Pneumonia alba مقلوبين (✗)"],
                            ["<b>Bilharziasis</b>", "<b>S. haematobium</b> = Urinary, <b>Lamina propria</b>, <b>Sandy patches</b>, Bladder CA, spreads to <b>Lung</b>؛ <b>S. mansoni</b> = Rectosigmoid, Submucosa, <b>Polyps commonest</b>, Fibrosis → <b>Closed bilharziasis</b> (Rectal snip), spreads to <b>Liver → Portal HTN</b> (Piles → bleeding PR; Esophageal → hematemesis/melena). <b>Cercaria</b> = Swimmer's itch؛ <b>Dead worm</b> = Verminous pneumonia؛ <b>Living ova</b> = Granuloma", "Urinary Portal HTN (✗) · Ascending colon (✗) · Piles cause melena / HTN causes hemoptysis (✗) · Dead ova / Living worm cause Swimmer's itch or pneumonia (✗) · Worms excite granuloma (✗)"],
                            ["<b>Neoplasia &amp; Viruses</b>", "<b>Carcinoma</b> (epithelial) · <b>Sarcoma</b> (CT) · <b>Papilloma</b> (benign surface) · <b>Adenoma</b> (benign gland) · <b>Grading</b> = differentiation · <b>Staging</b> = spread · <b>1: Initiation</b> (irreversible mutation) · <b>2: Promotion</b> · <b>3: Progression</b> · Portal → <b>Liver</b> · Systemic → <b>Lung (Thyroid)</b> · Rare: <b>Spleen, Heart, Large intestine</b> · <b>HBV &amp; HPV = DNA</b> · <b>HIV &amp; HTLV = RNA</b> · <b>HIV → CD4+</b>", "-oma = malignant CT (✗) · Hepatits B/HPV RNA or HTLV DNA (✗) · Neutrophils in viral inflammation (✗) · Hormones cause initiation (✗) · Dysplasia: smaller nuclei / decreased mitosis (✗)"],
                            ["<b>Bones, Joints &amp; Genetics</b>", "<b>Osteoid osteoma</b> = Painful (aspirin، مش جمجمة!) · <b>Osteoclastoma</b> = Locally malignant, egg-shell, honey-combed, حول <b>الركبة</b> (مش كاحل!) · <b>Osteochondroma</b> = حول الركبة, mushroom · <b>Osteosarcoma</b> = Commonest PRIMARY malignant (حول الركبة، Codman + Sun-ray) · <b>Metastases</b> = Commonest malignant overall (Prostate = osteosclerotic) · <b>RA</b> = peripheral small joints + morning stiffness + swan-neck fingers · <b>OA</b> = weight-bearing + osteophytes + worsens with activity · <b>Down</b> = 47, Trisomy 21, <b>Non-disjunction</b>, <b>1 palmar crease</b> · <b>Becker</b> = Mutated dystrophin", "Osteosarcoma commonest overall / hip / ankle (✗) · Osteoclastoma ankle (✗) · RA axial / wrist swan-neck (✗) · Karyotype 23/24 autosomes or 1 sex (✗) · Down 46/48 or 2/3 palmar creases (✗)"],
                        ],
                    },
                ],
            },
        ],
    }
