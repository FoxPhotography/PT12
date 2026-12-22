# -*- coding: utf-8 -*-
"""
Enriches public/data/exams/year-3__ergonomics__midterm.json with:
  1. Extra TOS slides card in Lec 3 (from Yasmeen Alsawy lecture photos: 1%, women, 20-50, 1818/1956, 3 types, causes, diagnosis)
  2. NEW Lec 7 — Ergonomics of Computers & Laptops (complete summary from 88-page 7 A-ERGONOMICS COMPUTERS LONG.pdf + 22 Qs + 8 flashcards)
  3. NEW Lec 8 — Hand-Held Tools, Workplace Posture & Proper Workstation Design (from Ergonomics Lec 8.pdf + Be IN Lec 8 + 16 Qs + 6 flashcards)

Idempotent: safe to re-run without duplicating sections/cards or breaking existing l1-l6/past/tf question IDs.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
MIDTERM_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'exams', 'year-3__ergonomics__midterm.json')
SEARCH_INDEX = os.path.join(REPO_ROOT, 'public', 'data', 'search-index.json')


def mk_q(qid, num, text, options, correct_idx, badge=None, badge_label=None, explanation=None):
    q = {
        'id': qid,
        'num': num,
        'text': text,
        'options': options,
        'correctIndex': correct_idx,
    }
    if badge:
        q['badge'] = badge
    if badge_label:
        q['badgeLabel'] = badge_label
    if explanation:
        q['explanation'] = explanation
    return q


def build_l3_extra_card():
    return {
        'id': 'l3-tos-extra',
        'title': '5. Thoracic Outlet Syndrome (TOS) — سلايدات إضافية من المحاضرة',
        'badge': 'مهم',
        'tone': 'amber',
        'nodes': [
            {
                'kind': 'compare',
                'title': 'أنواع الـ TOS التلاتة (Types of TOS)',
                'headers': ['النوع', 'الأعراض الرئيسية'],
                'rows': [
                    ['<b>Neurogenic</b> (الأشهر)', 'Pain, weakness, and <b>loss of muscle at base of the thumb</b>'],
                    ['<b>Venous</b>', 'Swelling, pain, and <b>bluish coloration</b> of the arm'],
                    ['<b>Arterial</b>', 'Pain, <b>coldness, and paleness</b> of the arm'],
                ],
            },
            {
                'kind': 'html',
                'html': (
                    '<ul>'
                    '<li><b>Epidemiology:</b> بتصيب حوالي <b>1%</b> من الناس، <b>أكتر في الستات (women &gt; men)</b>، والأكثر شيوعاً بين <b>20 و 50 سنة</b>.</li>'
                    '<li><b>History:</b> اتوصفت أول مرة <b>1818</b>، ومصطلح "thoracic outlet syndrome" اتستخدم أول مرة <b>1956</b>.</li>'
                    '<li><b>Causes:</b> trauma · repetitive arm movements · tumors · pregnancy · anatomical variations مثل <b>cervical rib</b>.</li>'
                    '<li><b>Diagnosis &amp; Treatment:</b> تتأكد بـ <b>nerve conduction studies (NCS)</b> و medical imaging. تتشابه مع <b>rotator cuff tear</b>. الجراحة تُجرى عادة للـ <b>arterial و venous types</b>، وللـ neurogenic فقط لو متحسنش بالعلاج التحفظي.</li>'
                    '</ul>'
                ),
            },
        ],
    }


def build_lec7_section():
    summary_cards = [
        {
            'id': 'l7-c1',
            'title': '1. Computer Ergonomics Overview & Risk Factors',
            'badge': 'Lec 7',
            'tone': 'green',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>الهدف الأساسي:</b> Fitting job to the worker — كل عامل ليه مقاسات وحدود مختلفة، ولو الشغل مش مناسب بيزيد خطر الـ <b>MSDs</b>.</li>'
                        '<li><b>Ramazzini (1700s):</b> <i>"Father of Ergonomics"</i> — طبيب إيطالي، أول من وضع كتاب عن الأمراض المهنية (occupational diseases).</li>'
                        '<li><b>Most common CTDs (ص 16):</b> <b>Carpal Tunnel Syndrome</b> · <b>Low Back Pain</b> · وزادت هنا: <b>Cervical Pain</b>!</li>'
                        '<li><b>الإحصائيات والتدرّج:</b> <b>24%</b> من إصابات الشغل back injuries · بتكلّف شركات أمريكا (USA) <b>$36 Billion/year</b> · التدرّج: <b>Fatigue → Discomfort → Pain → Injury</b>.</li>'
                        '</ul>'
                    ),
                },
                {
                    'kind': 'compare',
                    'title': 'تطبيق الـ 5 Risk Factors على مستخدم الكمبيوتر',
                    'headers': ['Risk Factor', 'مثال عملي على الكمبيوتر'],
                    'rows': [
                        ['<b>Force</b>', 'مجهود جسدي للتحكم في الأدوات زي الماوس أو الدفع والسحب والـ reaching'],
                        ['<b>Repetition</b>', '<b>Prolonged typing</b> على الكيبورد بنفس الحركة لفترة طويلة'],
                        ['<b>Awkward postures</b>', 'لفّ الرقبة عشان تبص للشاشة، أو مدّ الدراع لقدام/للجنب عشان الماوس'],
                        ['<b>Static postures</b>', 'قعاد طويل بنفس الوضع، النظر للشاشة برقبة متنية، أو الوصول الثابت للكيبورد'],
                        ['<b>Contact stress</b>', 'سند الرسغ على حرف المكتب الحاد من غير <b>wrist pad</b>'],
                    ],
                },
                {
                    'kind': 'callout',
                    'label': 'تنبيه',
                    'html': 'مش كل الناس بتستجيب بنفس الطريقة لنفس الـ risk factor؛ شخص ممكن تظهر عليه أعراض إصابة وشخص تاني يعمل نفس الشغل من غير أعراض.',
                },
            ],
        },
        {
            'id': 'l7-c2',
            'title': '2. Preferred Sitting Posture & Angles (كيف تجلس؟)',
            'badge': 'أرقام مهمة',
            'tone': 'amber',
            'nodes': [
                {
                    'kind': 'compare',
                    'title': 'الوضعية المثالية لكل جزء في الجسم (ص 31–35)',
                    'headers': ['الجزء', 'الوضع / الزاوية المطلوبة'],
                    'rows': [
                        ['<b>Wrists</b>', '<b>Straight (neutral)</b> — مش متنية لفوق ولا لتحت ولا للجنب'],
                        ['<b>Elbows</b>', 'متنية بين <b>90° و 100°</b> (right angle)، قريبة من الجسم ومسنودة لو ينفع'],
                        ['<b>Shoulders</b>', '<b>Relaxed</b> — مش مرفوعة ولا مقوّسة (not slouched or raised)'],
                        ['<b>Neck</b>', 'مواجهة للأمام مباشرة (facing forward) من غير انحناء أو لف'],
                        ['<b>Hips</b>', 'متنية <b>90°</b> والفخذين متوازيين للأرض (parallel to floor)'],
                        ['<b>Low back</b>', 'مسنود (supported) للحفاظ على الـ <b>natural curve</b>'],
                        ['<b>Knees</b>', 'متنية <b>90°</b> + مسافة <b>قبضة إيد (fist)</b> بين خلف الركبة وحافة الكرسي'],
                        ['<b>Feet</b>', 'مفرودة ومستقرة على الأرض أو على <b>footrest</b>'],
                    ],
                },
                {
                    'kind': 'callout',
                    'label': 'صورة Ideal vs Incorrect Office (ص 26)',
                    'html': '<b>الصح:</b> رأس مرفوعة، نظر للأمام، شاشة في مستوى العين وعلى بُعد ذراع، أيدٍ على خط الساعد، ضهر مستقيم ومسنود، مواد المرجع سهلة النظر. <b>الغلط:</b> رقبة ملتوية، شاشة مش قدامك مباشرة، كيبورد مايلة تزوّد زاوية الرسغ، ووضع أباجورة غلط بيعمل انعكاس (glare).',
                },
            ],
        },
        {
            'id': 'l7-c3',
            'title': '3. Breaks — Micro-Breaks & Active Micro Break',
            'badge': 'مضمون',
            'tone': 'hot',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>القاعدة:</b> <b>Many short breaks</b> أحسن للجسم من <b>fewer, long breaks</b>.</li>'
                        '<li><b>Micro-Breaks (ص 36 نصاً):</b> بتستمر من <b>2 to 95 seconds</b> وتتعمل طول اليوم!</li>'
                        '<li><b>أثناء الـ Micro-Break:</b> بص بعيد عن الشاشة وركّز على أجسام بعيدة (لراحة العين)، شيل إيديك من على الكيبورد واعمل stretching خفيف للعضلات.</li>'
                        '<li><b>Active Micro Break (ص 38):</b> <b>5–15 seconds every 5 minutes</b> لراحة العين والجزء العلوي من الجسم.</li>'
                        '</ul>'
                    ),
                },
            ],
        },
        {
            'id': 'l7-c4',
            'title': '4. Chair — أهم جزء في المكتب (Seat Pan / Backrest / Armrests)',
            'badge': 'تفاصيل الكتاب',
            'tone': 'green',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>الكرسي (ص 40–42):</b> أهم وأغلى قطعة في مكتب الكمبيوتر. الكرسي الـ "عادي" غالباً متصمّم للـ average male ومش دايماً يناسب النساء.</li>'
                        '<li><b>إمتى الكرسي يبقى "Ergonomic"؟</b> فقط لما تقدر <b>تظبّطه ليناسبك وانت قاعد عليه بسهولة</b> (while sitting in it).</li>'
                        '</ul>'
                    ),
                },
                {
                    'kind': 'compare',
                    'title': 'أجزاء الكرسي التلاتة وشروطها (ص 43–49)',
                    'headers': ['الجزء', 'المواصفات الصحيحة', 'خطر الخطأ / ملاحظة'],
                    'rows': [
                        ['<b>A. Seat pan</b>', '• <b>Rounded front edge</b><br>• واسع وعميق كفاية<br>• زاوية قابلة للتعديل<br>• حشوة firm وقماش غير زلق ومسامي (breathable)', 'لو الكرسي <b>عالي زيادة</b>، الحافة الأمامية تضغط وتقطع في خلف الساق (back of lower leg)'],
                        ['<b>B. Backrest</b>', '• مقوّس ليناسب شكل الضهر<br>• دعم أسفل الضهر قابل لتعديل الارتفاع (منفصل)<br>• زاوية قابلة للتعديل بـ locking mechanism<br>• عريض وعالي كفاية', 'الـ <b>lumbar support</b> يحافظ على الـ normal curvature للعمود الفقري أثناء الجلوس'],
                        ['<b>C. Arm rests</b>', '• يسمح بدخول الكرسي تحت المكتب<br>• قابل لتعديل الارتفاع والعرض<br>• سهل الإزالة', 'لو الـ armrest <b>عالي زيادة</b> بيرفع الجسم لفوق خارج الكرسي أو يضغط على مفصل الكتف'],
                    ],
                },
            ],
        },
        {
            'id': 'l7-c5',
            'title': '5. Keyboard & Mouse Setup',
            'badge': 'مهم',
            'tone': 'amber',
            'nodes': [
                {
                    'kind': 'compare',
                    'title': 'ضبط الكيبورد والماوس في الوضع الـ Neutral (ص 53–66)',
                    'headers': ['الأداة', 'القواعد الذهبية'],
                    'rows': [
                        ['<b>Keyboard</b>', '• تحت أو عند <b>elbow level</b> وقريبة من الجسم<br>• مباشرة قدامك (directly in front)<br>• اكتب والرسغ <b>"floating"</b> ومستقيم (<b>Natural Straight Line = CORRECT</b>)<br>• تجنّب الـ <b>Arching-Wrist Position = INCORRECT</b><br>• عدّل ارتفاع الكرسي أو الكيبورد للوصول للوضع الـ neutral'],
                        ['<b>Mouse</b>', '• جنب الكيبورد مباشرة وعلى <b>نفس الارتفاع</b> للحفاظ على زاوية كوع <b>~90°</b><br>• أمام "mouse hand" (ممنوع تبعد دراعك للجنب — Wrong vs Right)<br>• حافظ على رسغ مستقيم واستخدم <b>whole arm</b> لتحريك الماوس<br>• اشتغل و<b>forearm supported</b><br>• استخدم <b>mouse pad</b> عشان يفضل نضيف ويتحرك بسهولة'],
                    ],
                },
            ],
        },
        {
            'id': 'l7-c6',
            'title': '6. Screen / Monitor Adjustment (الأرقام المستخبية)',
            'badge': '🔥 رقم متداري',
            'tone': 'hot',
            'nodes': [
                {
                    'kind': 'compare',
                    'title': 'ضبط شاشة الكمبيوتر (ص 70–77)',
                    'headers': ['العنصر', 'القيمة / القاعدة الصحيحة'],
                    'rows': [
                        ['<b>الاتجاه (Direction)</b>', 'مباشرة قدامك (directly in front) — ممنوع تلف رقبتك'],
                        ['<b>الارتفاع (Height)</b>', 'أعلى الشاشة وحامل الورق (document holder) عند <b>eye level</b> أو تحته بشوية بسيطة'],
                        ['<b>المسافة (Distance)</b>', '<b>18–28 inches (45–70 cm)</b> — رسمة ص 73، أو تقريباً <b>one arm\'s length</b>'],
                        ['<b>زاوية النظر (Line of Sight)</b>', 'العين بتنزل طبيعي حوالي <b>20° down</b> من الخط الأفقي → منتصف الشاشة بدون ثني الرقبة'],
                        ['<b>الميل (Tilt / Glare)</b>', 'تميل لفوق <b>بشكل خفيف</b> ناحية العين؛ لكن <b>الميل لفوق زيادة بيزوّد الـ glare</b> (الانعكاس)!'],
                    ],
                },
                {
                    'kind': 'callout',
                    'label': 'ملاحظة مهمة لـ PT12',
                    'html': 'الرقم <b>18–28 in. (45–70 cm.)</b> موجود جوّا <b>صورة ص 73</b> (مش كنص مكتوب) وهو رقم متوقّع جداً في الامتحان!',
                },
            ],
        },
        {
            'id': 'l7-c7',
            'title': '7. Laptops & Forward-Head Posture',
            'badge': 'مهم',
            'tone': 'amber',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<p><b>الـ 5 مشاكل الناتجة عن استخدام اللابتوب لفترات طويلة (ص 79–83):</b></p>'
                        '<ol>'
                        '<li>وضعه مريح للإيد والذراع → يتعب <b>الرقبة</b> من الانحناء لمشاهدة الشاشة.</li>'
                        '<li>رفعه لمستوى العين → يضع الإيد والذراع في <b>awkward postures</b>.</li>'
                        '<li>صغر حجم الشاشة → صعوبة القراءة وانحناء الرقبة وأعلى الضهر.</li>'
                        '<li>صغر المسافة بين الأزرار (small key spacing) → cramped &amp; awkward postures للإيد والذراع والكتف.</li>'
                        '<li>إمالة الشاشة لتعويض الانخفاض → زيادة الـ <b>glare</b>.</li>'
                        '</ol>'
                    ),
                },
                {
                    'kind': 'compare',
                    'title': 'تأثيرات انحناء الرأس للأمام (Forward-Head Posture — ص 85–87)',
                    'headers': ['المؤشر', 'المعلومة المهمة'],
                    'rows': [
                        ['<b>وزن الرأس</b>', 'حوالي <b>9%</b> من وزن الجسم بيتسحب لتحت'],
                        ['<b>نقطة الدوران (Rotation point)</b>', 'الفقرة العنقية الأولى <b>C1 (first cervical vertebra)</b>'],
                        ['<b>العضلات</b>', 'عضلات الرقبة وأعلى الضهر منقبضة باستمرار لمنع سقوط الرأس → ألم وإجهاد'],
                        ['<b>المضاعفات على الكتف</b>', 'Muscle imbalances → <b>rounded shoulders</b> → استعداد لحدوث <b>supraspinatus tendon impingement (rotator cuff impingement)</b> عند مدّ الإيد'],
                    ],
                },
            ],
        },
    ]

    mcqs = [
        ('Computer Overview & Risk Factors', [
            mk_q('l7-q1', 1, 'In the computer ergonomics lecture, the most common CTDs include CTS, Low Back Pain, and:', ['Cervical pain', 'Knee OA', 'Ankle sprain', 'Tennis elbow'], 0, 'imp', 'مهم', 'ص 16 ضافت Cervical Pain إلى CTS و LBP.'),
            mk_q('l7-q2', 2, 'Resting the wrist on the sharp edge of a desk without a wrist pad is an example of:', ['Repetition', 'Force', 'Contact stress', 'Static posture'], 2, 'imp', 'مهم'),
            mk_q('l7-q3', 3, 'Who is known as the "Father of Ergonomics" (1700s)?', ['Ramazzini', 'Jacobs', 'Gerr', 'Danoff'], 0, None, None, 'طبيب إيطالي أول من ألّف في الأمراض المهنية.'),
        ]),
        ('Posture & Micro-Breaks', [
            mk_q('l7-q4', 4, 'In the "preferred" sitting posture for computer work, elbows should be bent between:', ['90 and 100 degrees', '45 and 60 degrees', '120 and 140 degrees', '0 and 30 degrees'], 0, 'imp', 'مهم'),
            mk_q('l7-q5', 5, 'In preferred sitting posture, knees are bent 90° with enough space behind them to place your:', ['fist', 'foot', 'forearm', 'elbow'], 0, 'imp', 'مهم'),
            mk_q('l7-q6', 6, 'Hips in the preferred computer sitting posture should be bent:', ['90 degrees (thighs parallel to floor)', '45 degrees', '135 degrees', '160 degrees'], 0, None, None),
            mk_q('l7-q7', 7, 'Many short breaks are better for the body than fewer, long breaks.', ['True ✓', 'False ✗'], 0, 'tf', 'T / F'),
            mk_q('l7-q8', 8, 'Micro-Breaks last from:', ['2 to 95 seconds', '5 to 10 minutes', '15 to 20 minutes', '1 to 2 hours'], 0, 'imp', 'مهم', 'نصاً في ص 36: "last from 2 to 95 seconds".'),
            mk_q('l7-q9', 9, 'An "active micro break" is taking:', ['5–15 seconds every 5 minutes', '5 minutes every 5 minutes', '10 minutes every hour', '30 seconds twice daily'], 0, 'imp', 'مهم', 'لراحة العين والجزء العلوي من الجسم (ص 38).'),
        ]),
        ('Chair, Keyboard & Mouse', [
            mk_q('l7-q10', 10, 'The most important (and one of the most expensive) part of the office workstation is the:', ['chair', 'monitor', 'mouse pad', 'keyboard'], 0, 'imp', 'مهم'),
            mk_q('l7-q11', 11, 'A chair is only "ergonomic" if you can adjust it while sitting in it.', ['True ✓', 'False ✗'], 0, 'tf', 'T / F'),
            mk_q('l7-q12', 12, 'When the seat is too high, the front edge of the seat:', ['cuts into the back of the lower leg', 'supports the neck', 'reduces glare', 'relaxes the shoulders'], 0, None, None),
            mk_q('l7-q13', 13, 'If arm rests are too high, they lift the individual out of the chair or cause pressure at the shoulder joints.', ['True ✓', 'False ✗'], 0, 'tf', 'T / F'),
            mk_q('l7-q14', 14, 'Arching-wrist position is the correct angle when typing on a keyboard.', ['True ✓', 'False ✗'], 1, 'tf', 'T / F', 'الصح: Natural Straight Line و wrist "floating" فوق الكيبورد.'),
            mk_q('l7-q15', 15, 'To maintain ~90° elbow angle, the mouse should be placed:', ['right beside the keyboard at the same height', 'far away from the body', 'above shoulder level', 'on the lap'], 0, 'imp', 'مهم'),
            mk_q('l7-q16', 16, 'When using a mouse, you should move it with your whole arm and keep your forearm supported.', ['True ✓', 'False ✗'], 0, 'tf', 'T / F'),
        ]),
        ('Screen & Laptops', [
            mk_q('l7-q17', 17, 'Recommended distance between eye and computer screen is:', ['18–28 inches (45–70 cm)', '5–10 inches (12–25 cm)', '40–60 inches (100–150 cm)', '10–12 inches (25–30 cm)'], 0, 'imp', 'مهم', 'الرقم المستخبي في رسمة ص 73!'),
            mk_q('l7-q18', 18, 'Eyesight naturally falls approximately …… degrees down from horizontal to the middle of the screen:', ['20 degrees', '5 degrees', '45 degrees', '60 degrees'], 0, 'imp', 'مهم'),
            mk_q('l7-q19', 19, 'The top of the monitor and document holder should be placed:', ['at or just slightly below eye level', 'far above eye level', 'at waist level', 'at chest level'], 0, 'imp', 'مهم'),
            mk_q('l7-q20', 20, 'Angling the monitor up too high can increase:', ['glare', 'lumbar lordosis', 'elbow flexion', 'grip strength'], 0, 'imp', 'مهم'),
            mk_q('l7-q21', 21, 'When the head is bent forward, the weight of the head is approximately …… of body weight, rotating around ……:', ['9% · first cervical vertebra (C1)', '20% · C7', '2% · T4', '15% · L1'], 0, 'imp', 'مهم'),
            mk_q('l7-q22', 22, 'Forward-head posture leads to rounded shoulders, which predisposes to impingement of which tendon?', ['Supraspinatus tendon', 'Biceps short head', 'Achilles tendon', 'Flexor pollicis longus'], 0, 'imp', 'مهم', 'Rotator cuff impingement عند الوصول للأشياء.'),
        ]),
    ]

    flashcards = [
        {'id': 'l7-f1', 'category': 'Computer', 'front': 'Eye-to-Screen Distance?', 'backHtml': '<b>18–28 inches (45–70 cm)</b> (≈ one arm\'s length) — ص 73'},
        {'id': 'l7-f2', 'category': 'Computer', 'front': 'Natural Line of Sight Angle?', 'backHtml': '<b>20° down</b> from horizontal → middle of screen'},
        {'id': 'l7-f3', 'category': 'Computer', 'front': 'Micro-Break vs Active Micro Break?', 'backHtml': 'Micro-Break: <b>2–95 sec</b><br>Active micro break: <b>5–15 sec every 5 min</b>'},
        {'id': 'l7-f4', 'category': 'Computer', 'front': 'Preferred Sitting Angles?', 'backHtml': 'Elbows: <b>90–100°</b> · Hips: <b>90°</b> · Knees: <b>90°</b> (+ fist space)'},
        {'id': 'l7-f5', 'category': 'Computer', 'front': 'Monitor tilt too high → ?', 'backHtml': 'Increases <b>glare</b> (الانعكاس)'},
        {'id': 'l7-f6', 'category': 'Computer', 'front': 'Forward-head posture weight & pivot?', 'backHtml': 'Head ≈ <b>9%</b> body weight · Rotation point = <b>C1</b>'},
        {'id': 'l7-f7', 'category': 'Computer', 'front': 'Forward-head → rounded shoulders → ?', 'backHtml': '<b>Supraspinatus tendon impingement</b> (rotator cuff)'},
        {'id': 'l7-f8', 'category': 'Computer', 'front': 'Keyboard & Mouse position?', 'backHtml': 'Below/at <b>elbow level</b>, same height, <b>straight floating wrists</b>, move mouse with <b>whole arm</b>'},
    ]

    return {
        'id': 'l7',
        'label': 'Lec 7 — Ergonomics of Computers & Laptops',
        'shortLabel': 'Lec 7 Computers',
        'icon': '💻',
        'source': '7 A-ERGONOMICS COMPUTERS LONG.pdf (88 صفحة — د. أنيس غيث)',
        'summaryCards': summary_cards,
        'mcqGroups': [{'title': title, 'questions': qs} for title, qs in mcqs],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': flashcards,
        'simulatorEnabled': False,
    }


def build_lec8_section():
    summary_cards = [
        {
            'id': 'l8-c1',
            'title': '1. Hand-Held Tools (الأدوات اليدوية)',
            'badge': 'Lec 8',
            'tone': 'hot',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>Selection:</b> موديل الأداة لازم يكون مناسب للـ task والـ posture — الاستخدام الصحيح بيحقق الشغل بـ <b>minimum stresses</b> (الـ neutral position = أقل exertion وأقل stress على الـ soft tissue).</li>'
                        '<li><b>Correct handling &amp; grip dimensions:</b> القطر <b>diameter ≈ 3 cm</b> والطول <b>length ≈ 10 cm</b> (أوعى تتلخبط لو عكسهم في الامتحان 13 cm قطر!).</li>'
                        '<li><b>Shape &amp; Gloves:</b> المقبض (مكتوبة في السلايد/الامتحان typo: <i>"The hand"</i>) لازم يكون <b>somewhat convex</b> لزيادة مساحة التلامس مع الإيد. <b>Gloves are NOT recommended.</b></li>'
                        '<li><b>Wrist position:</b> ممنوع ثني الرسغ (<b>bending wrist in flexion should be prevented</b>) بتحديد مكان المقبض صح أو استخدام <b>curved tools</b>.</li>'
                        '</ul>'
                    ),
                },
                {
                    'kind': 'compare',
                    'title': 'وزن الأدوات واستخدامها',
                    'headers': ['الحالة', 'القاعدة'],
                    'rows': [
                        ['<b>One-hand tool</b> (مش مسنودة على سطح)', 'الوزن <b>لا يتجاوز 2 kg</b> (لو زاد ممكن يعمل soft tissue injury — بدّل بين الإيدين أو استخدم اتنين)'],
                        ['<b>Heavy tool</b> (5–6 kg مثلاً وتُرفع كثيراً)', 'تُعلّق على <b>counterweight suspension</b> وتجنّب رفع الوزن بنفسك'],
                        ['<b>Motorized hand-held tools</b>', '<b>تقلّل (CAN reduce)</b> الـ body stresses، الـ noise، والـ vibration'],
                    ],
                },
            ],
        },
        {
            'id': 'l8-c2',
            'title': '2. Work Level & Posture at Workplace',
            'badge': 'مهم',
            'tone': 'amber',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>Hands &amp; Elbow Level:</b> لازم يكونوا <b>well below shoulder level</b> أثناء الشغل (لتجنّب rotator cuff syndrome و supraspinatus tendinitis و frozen shoulder).</li>'
                        '<li><b>Working above shoulder level:</b> لو مضطر، لازم <b>المدة تتحدّد (limited duration)</b> وتاخد <b>regular breaks</b>.</li>'
                        '<li><b>Hands behind the body:</b> يجب <b>تجنّبها تماماً</b> (shoulder hyperextension بيزوّد الـ mechanical load).</li>'
                        '</ul>'
                    ),
                },
            ],
        },
        {
            'id': 'l8-c3',
            'title': '3. Sitting vs Standing (مميزات وعيوب الجلوس)',
            'badge': 'متكرر',
            'tone': 'green',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>Fine manipulative tasks:</b> <b>Sitting down is better</b> (مش standing!) لأن القعاد يُعتبر natural posture للمهام الدقيقة زي الكتابة أو الكيبورد.</li>'
                        '<li><b>Standing:</b> هو الـ <b>normal anatomical position</b> (ولكنه مش الأفضل للمهام الدقيقة).</li>'
                        '</ul>'
                    ),
                },
                {
                    'kind': 'compare',
                    'title': 'Advantages vs Disadvantages of Sitting Position',
                    'headers': ['المميزات (Advantages)', 'العيوب (Disadvantages / Drawbacks)'],
                    'rows': [
                        ['1. <b>↓ static muscular workload</b> لتثبيت مفاصل القدم والركبة والفخذ والعمود الفقري', '1. <b>Restriction of subject mobility</b> (حركة محدودة مقارنة بالوقوف)'],
                        ['2. <b>Energy consumption is greatly reduced</b> أثناء الجلوس', '2. <b>صعب</b> تنفيذ شغل محتاج <b>large forces</b> بالإيد أو الدراع'],
                        ['3. <b>Sitting is better than standing in circulation</b> (معتمدة في PT7 &amp; PT8)', '3. الجلوس لفترات طويلة يسبّب <b>postural problems و LBP</b> (بسبب الـ static contraction وتراكم lactic acid)'],
                        ['4. <b>More stable posture</b> (wide BOS) للمهام الدقيقة (precise/fine motion)', '—'],
                    ],
                },
            ],
        },
        {
            'id': 'l8-c4',
            'title': '4. Keys to Good Posture & Line of Gravity (LOG)',
            'badge': 'مفاهيم',
            'tone': 'green',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<p><b>4 Keys to Good Posture:</b> 1. Proper body mechanics · 2. Exercises (warm-up, stretching, strengthening) · 3. Self-awareness · 4. Proper design of tools and working equipment (وكمان حذاء مريح ومناسب للقدم!).</p>'
                        '<p><b>Proper Body Mechanics:</b> الحفاظ على الانحناءات الطبيعية الأربعة (<b>cervical &amp; lumbar = lordotic</b> · <b>thoracic &amp; sacral = kyphotic</b>) بيوازن بين الـ internal muscular forces والـ external gravitational pull → optimum pressure distribution على الـ discs وأقل static load على العضلات.</p>'
                        '<p><b>مسار الـ Line of Gravity (LOG):</b> Vertex → Mastoid process (خلف الأذن) → Atlanto-occipital joint → Posterior cervical → Anterior dorsal → Posterior lumbar → Anterior sacral → خلال/خلف الـ Hip → أمام الركبة → أمام الـ Ankle بمقدار <b>2 inches (5 cm)</b> أمام الـ tarsal bones.</p>'
                    ),
                },
            ],
        },
        {
            'id': 'l8-c5',
            'title': '5. Proper Workplace Design & 90° Backrest Inclination',
            'badge': '🔥 فخ امتحان',
            'tone': 'hot',
            'nodes': [
                {
                    'kind': 'html',
                    'html': (
                        '<ul>'
                        '<li><b>Workplace Design بيشمل 3 عناصر:</b> <b>Machine</b> · <b>Tools</b> · <b>Environment</b>.</li>'
                        '<li><b>الجلوس على كرسي بزاوية Backrest = 90°:</b> الجذع بيميل للأمام → بيحصل:<br>'
                        '  1. <b>INCREASE in thoracic kyphosis</b> (أوعى تقول decrease — ده فخ PT8 #41!).<br>'
                        '  2. <b>Flattening of lumbar curve</b>.<br>'
                        '  3. الـ <b>LOG يتحرّك أمام الـ lumbar spine</b> → يزيد الـ moment arm والـ torque على عضلات الضهر.<br>'
                        '  4. الحمل على الـ intervertebral disc بيزيد إلى <b>140% – 200%</b> (أوعى تتخدع بـ 14% – 200% — ده فخ PT8 #43!).</li>'
                        '<li><b>زاوية مريحة أفضل:</b> إرجاع الـ backrest للخلف (مثلاً نحو <b>120°</b> inclination angle) مع arm support و lumbar support.</li>'
                        '</ul>'
                    ),
                },
            ],
        },
    ]

    mcqs = [
        ('Hand-Held Tools', [
            mk_q('l8-q1', 1, 'The shape of hand grips must have a diameter of approximately …… and length of approximately ……:', ['3 cm · 10 cm', '13 cm · 10 cm', '10 cm · 3 cm', '1 cm · 25 cm'], 0, 'imp', 'مهم', 'أشهر فخ في PT8 #30 لما عكس الرقمين!'),
            mk_q('l8-q2', 2, 'The handle (written "hand" in exam typo) must be somewhat convex to increase contact surface with the hand.', ['True ✓', 'False ✗'], 0, 'tf', 'T / F', 'ومذكور في المحاضرة: Gloves are not recommended.'),
            mk_q('l8-q3', 3, 'Bending the wrist in flexion should be allowed when locating handgrips on a tool.', ['True ✓', 'False ✗'], 1, 'tf', 'T / F', 'المفروض PREVENTED باستخدام curved tools / مكان مقبض سليم.'),
            mk_q('l8-q4', 4, 'If a hand-held tool is used with one hand (not rested on a surface), its weight should not exceed:', ['2 kg', '5 kg', '10 kg', '0.5 kg'], 0, 'imp', 'مهم'),
            mk_q('l8-q5', 5, 'Heavy tools that rest on a surface and need repeated lifting should be:', ['suspended on a counterweight', 'lifted with one hand', 'held behind the body', 'used with flexed wrists'], 0, None, None),
            mk_q('l8-q6', 6, 'Motorized hand-held tools cannot reduce body stresses.', ['True ✓', 'False ✗'], 1, 'tf', 'T / F', 'CAN reduce body stresses, noise, and vibration.'),
        ]),
        ('Work Level & Sitting vs Standing', [
            mk_q('l8-q7', 7, 'Hands and elbows should be kept …… during carrying out a task:', ['well below shoulder level', 'above shoulder level', 'behind the body', 'above the head'], 0, 'imp', 'مهم'),
            mk_q('l8-q8', 8, 'When working above shoulder level, regular breaks must not be taken.', ['True ✓', 'False ✗'], 1, 'tf', 'T / F', 'لازم مدة محددة و regular breaks.'),
            mk_q('l8-q9', 9, 'Standing is better for any subject to perform a fine manipulative task.', ['True ✓', 'False ✗'], 1, 'tf', 'T / F', 'Sitting هو الأفضل للمهام الدقيقة (manipulative tasks).'),
            mk_q('l8-q10', 10, 'Sitting is better than standing in circulation.', ['True ✓', 'False ✗'], 0, 'tf', 'T / F', 'معتمدة True في PT7 و PT8 #39.'),
            mk_q('l8-q11', 11, 'Which of the following is a DISADVANTAGE of sitting?', ['Restriction of mobility and difficulty exerting large forces', 'Reduced energy consumption', 'Greater stability for fine motion', 'Reduced static muscular workload'], 0, 'imp', 'مهم'),
            mk_q('l8-q12', 12, 'The anatomical position is:', ['Standing', 'Sitting', 'Lying prone', 'Squatting'], 0, None, None),
        ]),
        ('Workplace Design & 90° Backrest', [
            mk_q('l8-q13', 13, 'Workplace design includes:', ['machine, tools, and environment', 'machine only', 'chair color only', 'salary and schedule'], 0, 'imp', 'مهم'),
            mk_q('l8-q14', 14, 'Sitting on a chair with 90° backrest inclination leads to:', ['increased thoracic kyphosis and flattening of lumbar curve', 'decreased thoracic kyphosis', 'increased lumbar lordosis', 'decreased disc pressure'], 0, 'imp', 'مهم', 'فخ PT8 #41: INCREASE مش decrease!'),
            mk_q('l8-q15', 15, 'With 90° backrest inclination, load on the intervertebral disc increases to:', ['140% – 200%', '14% – 200%', '10% – 20%', '50% – 60%'], 0, 'imp', 'مهم', 'فخ PT8 #43: 140%–200% مش 14%–200%!'),
            mk_q('l8-q16', 16, 'In normal standing alignment, the Line of Gravity passes approximately …… anterior to the ankle joint:', ['2 inches (5 cm)', '10 inches (25 cm)', '0 cm (through heel)', '15 cm'], 0, None, None),
        ]),
    ]

    flashcards = [
        {'id': 'l8-f1', 'category': 'Tools', 'front': 'Handgrip Diameter & Length?', 'backHtml': 'Diameter <b>~3 cm</b> · Length <b>~10 cm</b> (not 13/10!)'},
        {'id': 'l8-f2', 'category': 'Tools', 'front': 'Max weight of one-handed tool?', 'backHtml': '<b>2 kg</b> (heavier → counterweight suspension)'},
        {'id': 'l8-f3', 'category': 'Tools', 'front': 'Handle shape & gloves?', 'backHtml': '<b>Somewhat convex</b> · Gloves <b>NOT recommended</b>'},
        {'id': 'l8-f4', 'category': 'Posture', 'front': 'Sitting vs Standing for fine tasks?', 'backHtml': '<b>Sitting</b> (more stable, less energy, better circulation)'},
        {'id': 'l8-f5', 'category': 'Posture', 'front': 'LOG distance anterior to ankle?', 'backHtml': '<b>2 inches (5 cm)</b> anterior to tarsal bones'},
        {'id': 'l8-f6', 'category': 'Workstation', 'front': '90° Backrest Inclination effect?', 'backHtml': '<b>↑ Thoracic kyphosis</b> · Flattened lumbar · Disc load <b>140%–200%</b>'},
    ]

    return {
        'id': 'l8',
        'label': 'Lec 8 — Hand-Held Tools, Posture & Workplace Design',
        'shortLabel': 'Lec 8 Tools & Posture',
        'icon': '🛠️',
        'source': 'Ergonomics Lec 8.pdf (15p) + Lecture 8 (Be IN)',
        'summaryCards': summary_cards,
        'mcqGroups': [{'title': title, 'questions': qs} for title, qs in mcqs],
        'writtenQuestions': [],
        'oralGroups': [],
        'flashcards': flashcards,
        'simulatorEnabled': False,
    }


def main():
    data = json.load(open(MIDTERM_JSON, encoding='utf-8'))

    # 1. Enrich Lec 3 with Yasmeen's extra TOS slides (idempotent)
    for s in data['sections']:
        if s['id'] == 'l3':
            if not any(c['id'] == 'l3-tos-extra' for c in s['summaryCards']):
                s['summaryCards'].append(build_l3_extra_card())

    # 2. Remove existing l7/l8 if re-running, then insert cleanly right before 'tf'
    sections = [s for s in data['sections'] if s['id'] not in ('l7', 'l8')]
    tf_idx = next((i for i, s in enumerate(sections) if s['id'] == 'tf'), len(sections))
    sections.insert(tf_idx, build_lec7_section())
    sections.insert(tf_idx + 1, build_lec8_section())
    data['sections'] = sections

    # 3. Update subtitle
    data['subtitle'] = 'Backpack · CTDs & MSDs · WRMSDs · Library · Lifting · HMS · Computers & Laptops · Tools & Posture'

    with open(MIDTERM_JSON, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # Stats
    total_qs = sum(len(g['questions']) for s in data['sections'] for g in s.get('mcqGroups', []))
    total_cards = sum(len(s.get('summaryCards', [])) for s in data['sections'])
    print(f'[OK] Updated {MIDTERM_JSON}')
    for s in data['sections']:
        qcnt = sum(len(g['questions']) for g in s.get('mcqGroups', []))
        print(f"  {s['id']:4s} | {len(s['summaryCards']):2d} cards | {qcnt:2d} Qs | {len(s.get('flashcards', [])):2d} flashcards | {s['label']}")
    print(f'TOTAL: {len(data["sections"])} sections, {total_cards} summary cards, {total_qs} Qs')

    # 4. Refresh search-index.json entries for /year-3/ergonomics/midterm
    idx = json.load(open(SEARCH_INDEX, encoding='utf-8'))
    idx = [x for x in idx if x.get('route') != '/year-3/ergonomics/midterm']
    idx.append({
        'id': 'exam:year-3__ergonomics__midterm',
        'route': '/year-3/ergonomics/midterm',
        'courseName': 'Ergonomics',
        'examLabel': 'المحاضرات والكويز',
        'year': 3,
        'kind': 'exam',
        'title': f'Ergonomics — ملخصات الـ 8 محاضرات كاملة + كويز PT12 ({total_qs} سؤال)',
        'snippet': data['subtitle'],
    })
    for s in data['sections']:
        for c in s.get('summaryCards', []):
            idx.append({
                'id': f"ergomid:sum:{s['id']}:{c['id']}",
                'route': '/year-3/ergonomics/midterm',
                'courseName': 'Ergonomics',
                'examLabel': s['shortLabel'],
                'year': 3,
                'sectionId': s['id'],
                'sectionLabel': s['shortLabel'],
                'kind': 'summary',
                'title': c['title'],
                'snippet': s['label'],
            })
        for g in s.get('mcqGroups', []):
            for q in g.get('questions', []):
                ans = q['options'][q['correctIndex']] if q.get('options') else ''
                idx.append({
                    'id': f"ergomid:q:{q['id']}",
                    'route': '/year-3/ergonomics/midterm',
                    'courseName': 'Ergonomics',
                    'examLabel': s['shortLabel'],
                    'year': 3,
                    'sectionId': s['id'],
                    'sectionLabel': s['shortLabel'],
                    'kind': 'question',
                    'title': q['text'],
                    'snippet': ans,
                })
    json.dump(idx, open(SEARCH_INDEX, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'[OK] Refreshed search-index.json, total: {len(idx)}, private leaked: {sum(1 for x in idx if "fox-" in json.dumps(x))}')


if __name__ == '__main__':
    main()
