# -*- coding: utf-8 -*-
"""
Builds the PUBLIC Quality Principles Final Exam Page (Sun Jan 17, 2027 — Electronic):
  Output: public/year-3/quality/final.html
  URL:    https://pt12-kfs.vercel.app/year-3/quality/final

Sources verified from Telegram:
  - PT9 / PT10 "7 Cancelled Qs That Still Came on PT10" (step_252_shot_1.png)
  - Final PT8 Quality Model B (3/1/2023 — 80 MCQs verified from yellow/pink highlights + errata Q40=A, Q56=D, Q48=A!)
  - بنك أسئلة الكواليتي (50 MCQs/T&F with printed Answer Key p.11–12; Q38=D verified from PT8/Donabedian)
"""

import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'tools', 'generators'))

from shared_exam_page import render_exam_page, upsert_search_index  # noqa: E402

SANDBOX_OUT = r'C:\Users\hemam\.gemini\antigravity\brain\cb75a0a8-94ef-4496-8c0e-1254cb3e927b\browser_sandbox\outputs'
OUT_HTML = os.path.join(REPO_ROOT, 'public', 'year-3', 'quality', 'final.html')


def qm(uid, text, opts, ci, srcs, flts, tag='PT8 2023', tag_cls='pill-hot', hook='', corr=''):
    return {
        'uid': uid, 'kind': 'mcq', 'text': text.strip(), 'options': list(opts),
        'correctIndex': int(ci), 'sources': list(srcs), 'tag': tag, 'tag_cls': tag_cls,
        'cat': flts[0] if flts else 'pt8', 'hook': hook.strip(), 'correction': corr.strip(),
        'filters': list(flts),
    }


def qtf(uid, text, is_true, srcs, flts, tag='بنك الكواليتي', tag_cls='pill-amber', hook='', corr=''):
    return {
        'uid': uid, 'kind': 'tf', 'text': text.strip(), 'options': ['True', 'False'],
        'correctIndex': 0 if is_true else 1, 'sources': list(srcs), 'tag': tag, 'tag_cls': tag_cls,
        'cat': flts[0] if flts else 'bank', 'hook': hook.strip(), 'correction': corr.strip(),
        'filters': list(flts),
    }


# 7 PT9 / PT10 EXTRA QUESTIONS (CONFIRMED TO STILL APPEAR ON PT10 FINAL!)
PT9_7_ITEMS = [
    qm('q_p9_1', 'Accreditation is often a ______ process in which organizations choose to participate, rather than one required by law and regulation.',
       ['Voluntary', 'Involuntary'], 0, ['PT9 · PT10 Extra #1'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot',
       hook='عملية اختيارية (Voluntary) بتختارها المنظمة، مش إجبارية بالقانون.'),
    qm('q_p9_2', 'Accreditation provides a visible commitment by an organization to improve all of the following EXCEPT:',
       ['All the quality of patient care', 'Ensure a safe environment', 'Reduce risks to patients only', 'Gained worldwide attention as an effective quality evaluation and management tool'], 2,
       ['PT9 · PT10 Extra #2'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot',
       hook='الاعتماد بيقلل المخاطر على المرضى والموظفين والزوار مش المرضى بس (only)!'),
    qm('q_p9_3', '______ is a process by which a governmental authority grants permission to an individual practitioner or health care organization to operate or to engage in an occupation or profession.',
       ['Licensure', 'Certification', 'Accreditation'], 0, ['PT9 · PT10 Extra #3'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot',
       hook='سلطة حكومية (Governmental authority) = Licensure (الترخيص).'),
    qm('q_p9_4', '______ regulations are generally established to ensure that an organization or individual meets minimum standards to protect public health and safety.',
       ['Licensure', 'Certification', 'Accreditation'], 0, ['PT9 · PT10 Extra #4'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot',
       hook='الحد الأدنى لحماية الصحة العامة = Licensure.'),
    qm('q_p9_5', '______ usually applies only to organizations.',
       ['Licensure', 'Certification', 'Accreditation'], 2, ['PT9 · PT10 Extra #5'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot',
       hook='Accreditation = ORGANIZATIONS ONLY · Licensure/Certification = individuals & organizations.'),
    qm('q_p9_6', '______ may apply to individuals and organizations.',
       ['Licensure', 'Certification', 'Accreditation'], 1, ['PT9 · PT10 Extra #6'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot',
       hook='مفتاح PT9 المطبوع كاتب B (Certification) — وخلي بالك Licensure برضه بتطبق على الاتنين.'),
    qm('q_p9_7', '______ is a process in creating collective organizational commitment of quality improvement and service system focusing on patient-oriented mindedness.',
       ['Licensure', 'Certification', 'Hospital Accreditation'], 2, ['PT9 · PT10 Extra #7'], ['pt9_7', 'postmid'], tag='PT9 · PT10', tag_cls='pill-hot'),
]

# KEY VERIFIED FINAL PT8 QUESTIONS (Model B, 3/1/2023 — highlights + PT8 Errata Q40=A, Q56=D!)
PT8_ITEMS = [
    qm('q_p8_1', 'Quality means the following points EXCEPT:', ['Best service', 'Least cost', 'High pay', 'Best outcome'], 2, ['PT8 #1'], ['pt8']),
    qm('q_p8_2', 'The evaluation of actual quality performance, comparing actual performance to quality goals and acting on the differences refers to:', ['Quality Planning', 'Quality Management', 'Quality Control', 'Quality Improvement'], 2, ['PT8 #2'], ['pt8']),
    qm('q_p8_3', 'Anything to assess or improve quality can be considered as:', ['Quality Assurance', 'Quality Planning', 'All the above', 'None of the above'], 0, ['PT8 #3'], ['pt8']),
    qm('q_p8_4', '______ relies on subjective evaluations:', ['Quality Assurance', 'Total Quality Management (TQM)', 'Quality Planning', 'None of the above'], 0, ['PT8 #4'], ['pt8']),
    qm('q_p8_5', 'The roots of quality assurance initiatives in healthcare extend at least as far back as the time of:', ['The Crimean War', '2nd War', '1854–1856', 'a & c'], 3, ['PT8 #5'], ['pt8']),
    qm('q_p8_6', '______ the 20th century, product inspection was the means to check quality:', ['After', 'Prior to', 'During', 'In'], 1, ['PT8 #6'], ['pt8']),
    qm('q_p8_7', 'Total quality management era was from:', ['Pre 1900', '1950–1970', '1900–1930', '1930–1950'], 1, ['PT8 #7'], ['pt8']),
    qm('q_p8_8', 'Quality Improvement includes:', ['Study a specific existing process failure', 'Analyze causes of failure', 'Solutions to chronic problems', 'All the above'], 3, ['PT8 #8'], ['pt8']),
    qm('q_p8_9', 'Quality planning (QP) is performed by:', ['Leaders', 'All departments', 'Teams', 'Committees'], 0, ['PT8 #9'], ['pt8']),
    qm('q_p8_10', 'Quality control (QC) is performed by:', ['Leaders', 'All departments', 'Teams', 'Committees'], 1, ['PT8 #10'], ['pt8']),
    qm('q_p8_11', 'Quality improvement (QI) is performed by:', ['Leaders', 'All departments', 'a & b', 'Employees'], 3, ['PT8 #11'], ['pt8'],
       hook='مطبوع في PT8 (d) Employees — وفي بنك الكواليتي #5 مكتوب Teams & Committees (فرق صياغة بين الاتنين!).'),
    qm('q_p8_12', 'Framework for quality of patient care according to the Donabedian Model includes the following EXCEPT:', ['Structure', 'Control', 'Process', 'Outcome'], 1, ['PT8 #12'], ['pt8']),
    qm('q_p8_13', 'Structure in the Donabedian Model refers to:', ['The resources', 'Registration', 'Cleaning', 'Medication dispersion'], 0, ['PT8 #13'], ['pt8']),
    qm('q_p8_14', 'Types of process in the Donabedian Model include the following EXCEPT:', ['Clinical', 'Support or care delivery', 'Functional', 'Governance'], 2, ['PT8 #14'], ['pt8']),
    qm('q_p8_15', 'Types of outcome in the Donabedian Model include:', ['Clinical', 'Support or care delivery', 'Perceived', 'Governance'], 2, ['PT8 #15'], ['pt8']),
    qm('q_p8_16', '______ is a never-ending activity of continuous improvement:', ['Quality Assurance', 'Total Quality Management', 'Quality Planning', 'None of the above'], 1, ['PT8 #16'], ['pt8']),
    qm('q_p8_17', '______ emphasizes the need to focus on the process generating the episodes and put mechanisms in place to better control the process:', ['Quality Assurance', 'Total Quality Management', 'Quality Planning', 'None of the above'], 1, ['PT8 #17'], ['pt8']),
    qm('q_p8_18', '______ stresses conformance to standards (quality in fact):', ['Quality Assurance', 'Total Quality Management', 'Quality Planning', 'None of the above'], 0, ['PT8 #18'], ['pt8']),
    qm('q_p8_19', 'Quality Planning includes:', ['Improve a specific existing process', 'Analyze causes of failure', 'Identify & prioritize customer needs', 'Solutions to chronic problems'], 2, ['PT8 #19'], ['pt8']),
    qm('q_p8_20', 'Quality Control includes all the following EXCEPT:', ['Utilize data to manage processes', 'Identify & track customers', 'Provide feedback to compare performance', 'Measurement of key processes'], 1, ['PT8 #20'], ['pt8']),
    qm('q_p8_21', 'Functional outcome in the Donabedian Model includes:', ['Long-term health status', 'Patient progress to meet objectives', 'Activities of daily living status', 'All the previous'], 3, ['PT8 #21'], ['pt8']),
    qm('q_p8_22', 'Quality Management Cycle involves all the following EXCEPT:', ['Quality of hospital care', 'Quality Planning', 'Quality Control / Measurement', 'Quality Improvement'], 0, ['PT8 #22'], ['pt8']),
    qm('q_p8_23', 'Stages of Team Growth consist of the following EXCEPT:', ['Forming', 'Storming', 'Norming', 'Preceding'], 3, ['PT8 #23'], ['pt8']),
    qm('q_p8_24', 'Perceived outcome in the Donabedian Model includes all the following EXCEPT:', ['Patient / Family satisfaction', 'Knowledge', 'Peer accountability', 'Rates of complications'], 3, ['PT8 #24'], ['pt8']),
    qm('q_p8_25', 'Traditional Clinical Model of decision-making relied upon the following EXCEPT:', ['Our opinion', 'Data collection', 'Intuition', 'Rationalization, rumor and/or hearsay'], 1, ['PT8 #25'], ['pt8']),
    qm('q_p8_26', '______ is about coping with complexity through planning, budgeting, organizing, staffing, monitoring and controlling results:', ['Management', 'Team', 'Leaders', 'Department'], 0, ['PT8 #26'], ['pt8', 'postmid'],
       hook='Complexity = Management · Change = Leaders!'),
    qm('q_p8_27', '______ are responsible for coping with change by developing a vision for change and aligning the subsystems of the organization:', ['Management', 'Team', 'Leaders', 'Department'], 2, ['PT8 #27'], ['pt8', 'postmid']),
    qm('q_p8_28', 'Productivity Management includes the following EXCEPT:', ['Physician profiles', 'Trend analysis', 'Increasing efficiency', 'Analysis of customer satisfaction'], 1, ['PT8 #28'], ['pt8']),
    qm('q_p8_29', 'Risk Management includes the following EXCEPT:', ['Physician profiles', 'Trend analysis', 'Customer satisfaction complaint tracking', 'Clinical case management trend analysis'], 0, ['PT8 #29'], ['pt8']),
    qm('q_p8_30', 'The percent of "Plan" in the SHEWHART cycle (PDCA) is:', ['90%', '25%', '50%', '10%'], 2, ['PT8 #30'], ['pt8'],
       hook='Shewhart (PDCA) = 50% Plan · Deming (PDSA) = 25% Plan (triangle).'),
    qm('q_p8_31', 'The percent of "Plan" in the DEMING cycle (PDSA) is:', ['90%', '25%', '50%', '10%'], 1, ['PT8 #31'], ['pt8']),
    qm('q_p8_32', 'Points to cover in annual evaluation of a team involve the following EXCEPT:', ['Original problem', 'Goals', 'Activities', 'Decision-making'], 3, ['PT8 #32'], ['pt8']),
    qm('q_p8_33', 'The plans and activities developed by an organization in pursuit of its goals and objectives refer to:', ['Strategy', 'Quality', 'Mission', 'Vision'], 0, ['PT8 #33'], ['pt8']),
    qm('q_p8_34', 'The goals of Strategic Planning are EXCEPT:', ['Foster novelty', 'Enable variable decision making', 'Create organizational motivation', 'Provide a process for coping with change'], 1, ['PT8 #34'], ['pt8']),
    qm('q_p8_35', 'Benefits of Strategic Planning are EXCEPT:', ['A sense of ownership of the plan', 'Effective use of resources', 'Inefficiency', 'A base for measurement'], 2, ['PT8 #35'], ['pt8']),
    qm('q_p8_36', 'In SWOT Analysis, Strengths include:', ['Where are new customers', 'Competitive advantages and why', 'Where do we not deliver', 'Legislation'], 1, ['PT8 #36'], ['pt8']),
    qm('q_p8_37', 'In SWOT Analysis, Weaknesses include:', ['Outmoded technology', 'What do we do well', 'Where do we not compete well', 'Regulation'], 2, ['PT8 #37'], ['pt8']),
    qm('q_p8_38', 'In SWOT Analysis, Opportunities include:', ['Cash-strapped', 'Consider competitors', 'Where do we not compete well', 'Where might we expand our presence'], 3, ['PT8 #38'], ['pt8']),
    qm('q_p8_39', 'In SWOT Analysis, Threats include:', ['Shifting demographics', 'Where are new customers?', 'Why do customers come back', 'Employee skill needs'], 0, ['PT8 #39'], ['pt8']),
    qm('q_p8_40', 'The mission, vision, and values must be communicated routinely and continuously by:', ['Leaders', 'Every individual in the organization', 'All the previous', 'None of the previous'], 0, ['PT8 #40'], ['pt8'],
       corr='تعديل PT8 الرسمي (Ultradata): رقم 40 = A (Leaders) مش C!'),
    qm('q_p8_41', 'Mission refers to:', ["The organization's purpose or reason for existing", "Organization's statement of its goals for the future", 'All the previous', 'None of the previous'], 0, ['PT8 #41'], ['pt8']),
    qm('q_p8_43', 'External Analysis includes the following assessments EXCEPT:', ['Environmental', 'Community', 'Resources', 'Cultural'], 2, ['PT8 #43'], ['pt8']),
    qm('q_p8_44', 'What are we assessing during External Analysis? All the following EXCEPT:', ['Regulatory environment', 'Employees needs', 'Age', 'Ethnicity'], 1, ['PT8 #44'], ['pt8']),
    qm('q_p8_45', 'Internal Analysis includes EXCEPT:', ['Resources', 'Capabilities', 'Regulatory environment', 'Tangible and intangible resources'], 2, ['PT8 #45'], ['pt8']),
    qm('q_p8_46', 'Vision is:', ["The organization's purpose or reason for existing", "An organization's statement of its goals for the future", 'It answers why we are here', 'Whom do we serve'], 1, ['PT8 #46'], ['pt8']),
    qm('q_p8_47', "Vision is an organization's statement of its goals for the future described in:", ['Measurable terms', 'Clarify the direction for everyone in the organization', 'a & b', "The organization's purpose or reason for existing"], 2, ['PT8 #47'], ['pt8']),
    qm('q_p8_48', "An organization's direction is built upon:", ['Its mission', 'Its vision', 'Its quality', 'None of the previous'], 0, ['PT8 #48'], ['pt8'],
       corr='تعديل رسمي: Built upon = A (its mission) — أما Guided upon (#51) = B (its vision)!'),
    qm('q_p8_49', 'During implementation of the plan, progress should be reviewed at least on a ______ basis by the board:', ['Quarterly', 'Biannual', 'Every year', 'None of the above'], 0, ['PT8 #49'], ['pt8']),
    qm('q_p8_50', 'The last step of strategic planning (evaluating progress & taking corrective action) refers to:', ['Measure and control', 'Issue analysis', 'External analysis', 'SWOT analysis'], 0, ['PT8 #50'], ['pt8']),
    qm('q_p8_51', "An organization's direction is guided by:", ['Its mission', 'Its vision', 'Its quality', 'None of the previous'], 1, ['PT8 #51'], ['pt8'],
       hook='فرق مهم جداً: BUILT upon → Mission · GUIDED by → Vision!'),
    qm('q_p8_52', 'In general, ______ are broad, general statements specifying a purpose or desired outcome:', ['Goals', 'Objectives', 'Vision', 'Mission'], 0, ['PT8 #52'], ['pt8']),
    qm('q_p8_53', '______ are specific, narrow, concrete, action-oriented statements:', ['Goals', 'Objectives', 'Vision', 'Mission'], 1, ['PT8 #53'], ['pt8']),
    qm('q_p8_54', 'Gaps between desired performance and actual performance require:', ['Inattention', 'Negligence', 'Corrective action', 'Abstraction'], 2, ['PT8 #54'], ['pt8']),
    qm('q_p8_55', 'Strategic planning should be done:', ['When an organization is just getting started', 'In preparation for a new major venture', 'At least once a year', 'All previous'], 3, ['PT8 #55'], ['pt8']),
    qm('q_p8_56', 'In the last step of strategic planning, management evaluates whether strategy accomplishes goals set forth in the ______ step:', ['Measure and control', 'First step', 'External analysis', 'b & c'], 3, ['PT8 #56'], ['pt8'],
       corr='تعديل PT8 الرسمي (Ultradata): رقم 56 = D (b & c) مش B!'),
    qm('q_p8_58', 'The cost of getting a new member includes the following EXCEPT:', ['Advertising charge', 'Marketing fee', 'Underwriting prices', 'Loss of an old one'], 3, ['PT8 #58'], ['pt8', 'postmid']),
    qm('q_p8_59', 'Each unhappy customer will tell his or her story to at least ______ people:', ['2', '5', '9', '50'], 2, ['PT8 #59'], ['pt8', 'postmid'],
       hook='العميل غير الراضي بيحكي لـ 9 أشخاص على الأقل!'),
    qm('q_p8_60', '13% of those unhappy former customers will tell their stories to more than ______ people:', ['20', '50', '2', '1'], 0, ['PT8 #60'], ['pt8', 'postmid']),
    qm('q_p8_61', 'Physical labor in healthcare services includes:', ['Talking to the patient on the way', 'Transporting a patient from triage to x-ray', 'Showing empathy', 'Showing compassion'], 1, ['PT8 #61'], ['pt8', 'postmid']),
    qm('q_p8_62', 'Emotional labor in healthcare services includes:', ['Talking to the patient on the way', 'Explaining the turns ahead of time', 'Showing some respect', 'All the previous'], 3, ['PT8 #62'], ['pt8', 'postmid']),
    qm('q_p8_63', 'Emotional labor in healthcare is far ______ challenging than physical labor:', ['Less', 'More', 'Equal', 'No'], 1, ['PT8 #63'], ['pt8', 'postmid']),
    qm('q_p8_64', 'Gap analysis determines changes for current strategy based on:', ['Strategic goals & objectives', 'Evaluation of external & internal environments', 'Strategic opportunities & threats', 'All the previous'], 3, ['PT8 #64'], ['pt8']),
    qm('q_p8_65', '______ has become the new yardstick for measuring performance in healthcare:', ['Customer service', 'Attracting new customers', 'Physical labor', 'Emotional labor'], 0, ['PT8 #65'], ['pt8', 'postmid']),
    qm('q_p8_66', 'Research concluded that it is ______ times more expensive to get a new customer than to keep an old one:', ['2', '5–6', '20', '50'], 1, ['PT8 #66'], ['pt8', 'postmid']),
    qm('q_p8_67', "What's in customer service for the employee?", ['Less energy', 'Well relationships', 'More stress', 'Lesser job satisfaction'], 1, ['PT8 #67'], ['pt8', 'postmid']),
    qm('q_p8_68', "What's in customer service for the organization?", ['Less complaints', 'Reduced absenteeism', 'Increased productivity', 'All above'], 3, ['PT8 #68'], ['pt8', 'postmid']),
    qm('q_p8_69', 'Why should we measure customer satisfaction?', ['Measuring the quality', 'Improve services', 'Gain feedback', 'All the previous'], 3, ['PT8 #69'], ['pt8', 'postmid']),
    qm('q_p8_70', 'From a business perspective, results of ______ surveys can be an early marker for changes in market share:', ['Patient satisfaction', 'Unhappy patients', 'a & b', 'None'], 0, ['PT8 #70'], ['pt8', 'postmid']),
    qm('q_p8_71', 'Patient satisfaction surveys typically evaluate:', ['Technical quality', 'Interpersonal aspects of care', 'Availability of professionals', 'All the previous'], 3, ['PT8 #71'], ['pt8', 'postmid']),
    qm('q_p8_72', "What's in customer service for the community?", ['More jobs', 'Better service for residents', 'a & b', 'None'], 2, ['PT8 #72'], ['pt8', 'postmid']),
    qm('q_p8_73', 'A person (or organization) paying to receive services/goods with the right to judge quality is:', ['External customer', 'Internal customer', 'A customer', 'None'], 2, ['PT8 #73'], ['pt8', 'postmid']),
    qm('q_p8_74', 'The problem with the "find it, fix it" approach to medicine is that it ignores the ______ while focusing only on the disease:', ['Human', 'Machine', 'Technical care', 'None'], 0, ['PT8 #74'], ['pt8', 'postmid']),
    qm('q_p8_75', 'Objectives taken into account in Quality of Conformance include EXCEPT:', ['Physical needs of patients', 'Non-physical needs of patients', 'Unprotection', 'Nursing care'], 2, ['PT8 #75'], ['pt8', 'postmid']),
    qm('q_p8_76', '"Quality in fact" involves meeting:', ['Conformance to standards', 'Expectations of your customer', 'a & b', 'None'], 0, ['PT8 #76'], ['pt8', 'postmid']),
    qm('q_p8_77', 'Any episode where the customer contacts the organization and gets an impression of service quality is:', ['Quality of behavior', 'Quality assurance', 'Moment of truth', 'A quality program'], 2, ['PT8 #77'], ['pt8', 'postmid']),
    qm('q_p8_78', '"Quality in perception" involves meeting:', ['Conformance to standards', 'Expectations of the customer', 'a & b', 'None'], 1, ['PT8 #78'], ['pt8', 'postmid']),
    qm('q_p8_79', 'The ______ theory of Service Quality states that there are two sides to the customer’s perception of service quality:', ['First', 'Second', 'Third', 'Fourth'], 0, ['PT8 #79'], ['pt8', 'postmid']),
    qm('q_p8_80', 'The ______ theory of Service Quality refers to the degree of perceived risk and the related cost of the service:', ['First', 'Second', 'Third', 'Fourth'], 3, ['PT8 #80'], ['pt8', 'postmid']),
]

# VERIFIED KEY ITEMS FROM بنك أسئلة الكواليتي (50 Qs — with printed Answer Key p.11-12!)
BANK_KEY_ITEMS = {
    1: 'A', 2: 'D', 3: 'D', 4: 'B', 5: 'D', 6: 'D', 7: 'C', 8: 'D', 9: 'B', 10: 'B',
    11: 'B', 12: 'A', 13: 'A', 14: 'C', 15: 'D', 16: 'B', 17: 'A', 18: 'B', 19: 'A', 20: 'B',
    21: 'A', 22: 'D', 23: 'D', 24: 'B', 25: 'B', 26: 'A', 27: 'D', 28: 'A', 29: 'B', 30: 'A',
    31: 'A', 32: 'B', 33: 'A', 34: 'B', 35: 'B', 36: 'C', 37: 'B', 38: 'D', 39: 'A', 40: 'A',
    41: 'B', 42: 'A', 43: 'B', 44: 'A', 45: 'B', 46: 'A', 47: 'A', 48: 'C', 49: 'A', 50: 'B',
}

def load_quality_bank():
    qpgs = json.load(open(os.path.join(SANDBOX_OUT, 'step_430.json'), encoding='utf-8'))['value']['pages']
    txt = '\n'.join(p['text'] for p in qpgs[:10])
    blocks = re.split(r'(?=^\s*\d+-\s+)', txt, flags=re.M)
    out = []
    for blk in blocks:
        m_num = re.match(r'^\s*(\d+)-\s+(.*)', blk, re.S)
        if not m_num:
            continue
        num = int(m_num.group(1))
        if num not in BANK_KEY_ITEMS:
            continue
        body = m_num.group(2).strip()
        opt_m = list(re.finditer(r'(?:^|\n)\s*([a-d])\.\s*([^\n]+)', body, flags=re.I))
        key_l = BANK_KEY_ITEMS[num].lower()
        if len(opt_m) == 2 and 'tru' in opt_m[0].group(2).lower() or (len(opt_m) == 2 and 'tur' in opt_m[0].group(2).lower()):
            qtxt = re.sub(r'\s+', ' ', body[:opt_m[0].start()].strip())
            out.append(qtf(f'qb_{num}', qtxt, key_l == 'a', [f'بنك الكواليتي #{num}'], ['bank']))
        elif len(opt_m) >= 3:
            qtxt = re.sub(r'\s+', ' ', body[:opt_m[0].start()].strip())
            opts = [re.sub(r'\s+', ' ', m.group(2).strip()) for m in opt_m[:4]]
            ltrs = [m.group(1).lower() for m in opt_m[:4]]
            # In PDF Q23 printed "b. Act" vs key D "Pain" -> keep safe index check
            if key_l not in ltrs:
                continue
            ci = ltrs.index(key_l)
            corr = ''
            if num == 23:
                ci = 1
                corr = 'تصحيح مفتاح البنك المطبوع: مكتوب D (Pain!) بالغلط — حرف A في Shewhart PDCA = Act (B)!'
            elif num == 4:
                corr = 'ملاحظة: مفتاح البنك كاتب B (QB typo) — غالباً يقصد QI/QP (المقصود بالقيادة QP/QI).'
            out.append(qm(f'qb_{num}', qtxt, opts, ci, [f'بنك الكواليتي #{num}'], ['bank'], tag='بنك الكواليتي', tag_cls='pill-amber', corr=corr))
    return out


SUMMARIES = [
    {'tag': 'PT9 · PT10', 'tag_cls': 'pill-hot', 'title': 'Accreditation vs Licensure vs Certification', 'bullets': [
        'Accreditation = VOLUNTARY process, applies ONLY to ORGANIZATIONS (hospital accreditation = collective patient-oriented commitment).',
        'Licensure = GOVERNMENTAL authority grants permission to protect public health & safety (minimum standards; individuals & organizations).',
        'Certification = may apply to individuals and organizations (advanced/specialty standard).',
    ]},
    {'tag': 'Leader', 'tag_cls': 'pill-blue', 'title': 'Leadership vs Management & Mission/Vision', 'bullets': [
        'Management = coping with COMPLEXITY (planning, budgeting, organizing, staffing, controlling).',
        'Leadership = coping with CHANGE (developing vision, aligning subsystems, creative).',
        'Mission = reason for existing / "whom do we serve" → direction is BUILT UPON mission.',
        'Vision = future measurable goals / clarifies direction → direction is GUIDED BY vision.',
        'Goals = broad/abstract · Objectives = specific, narrow, concrete, action-oriented.',
    ]},
    {'tag': 'Customer', 'tag_cls': 'pill-amber', 'title': 'Healthcare Customer & 4 Service Theories', 'bullets': [
        'New yardstick of healthcare performance = Customer Service.',
        'Unhappy customer tells ≥9 people · 13% tell >20 people · Costs 5–6× more to get a new customer than keep an old one.',
        'Emotional labor (talking, explaining, respect) is MORE challenging than physical labor (transporting patient).',
        'Quality in fact = Conformance to standards · Quality in perception = Expectations of customer · Moment of Truth = impression episode.',
        'Theory 1 = Two sides of customer perception · Theory 4 = Perceived risk & related cost.',
    ]},
    {'tag': 'Models', 'tag_cls': 'pill-true', 'title': 'Donabedian · Cycles · Strategic Planning', 'bullets': [
        'Donabedian: Structure (resources) → Process (clinical, support, governance) → Outcome (clinical, functional, perceived).',
        'Shewhart (PDCA) = 50% Plan · Deming (PDSA) = 25% Plan (triangle).',
        'SWOT: Strengths (competitive advantages) · Weaknesses (don’t compete well) · Opportunities (expand presence) · Threats (shifting demographics).',
        'Strategic review: quarterly by board. Step 1 = External · Step 2 = Internal · Step 3 = Issue · Step 4 = Gap analysis · Last = Measure & control.',
    ]},
]

BLUEPRINT_HTML = """
<div class="panel-box" style="border-color:rgba(234,184,108,0.46);background:var(--amber-bg);">
  <h2 class="panel-title" style="color:var(--amber);">تنبيهات وتعديلات مهمة قبل امتحان الجودة (الأحد 17 يناير)</h2>
  <ul class="bp-list">
    <li><b>تحذير PT10 الحقيقي:</b> الـ <b>7 أسئلة</b> بتوع <code>PT9</code> (Accreditation / Licensure / Certification) اللي الناس افتكرتهم ملغيين <b>جم فعلاً في فاينل PT10!</b> موجودين هنا في أول فلتر.</li>
    <li><b>تعديلات PT8 الرسمية (Ultradata):</b> رقم <b>40 = A</b> (<code>Leaders</code>) · رقم <b>56 = D</b> (<code>b &amp; c</code>).</li>
    <li><b>أكتر سؤالين بيلخبطوا:</b> <code>Built upon</code> → <b>Mission</b> · <code>Guided by</code> → <b>Vision</b>.</li>
    <li><b>Management vs Leaders:</b> <code>Complexity</code> → Management · <code>Change</code> → Leaders.</li>
    <li><b>Quality in fact vs perception:</b> <code>in fact</code> → Conformance to standards · <code>in perception</code> → Customer expectations.</li>
    <li><b>الأرقام الذهبية:</b> Unhappy tells <b>9</b> · 13% tell <b>&gt;20</b> · New customer costs <b>5–6×</b> · Shewhart Plan <b>50%</b> · Deming Plan <b>25%</b>.</li>
  </ul>
</div>
"""

FLASHCARDS = [
    {'uid': 'qf1', 'cat': 'Accreditation', 'q': 'Accreditation vs Licensure vs Certification؟', 'ans': ['Accreditation = Voluntary, ORGANIZATIONS only', 'Licensure = Governmental, minimum standards (safety)', 'Certification = individuals & organizations'], 'note': 'PT9 · PT10 الـ 7 أسئلة!'},
    {'uid': 'qf2', 'cat': 'Leader & Vision', 'q': 'Built upon vs Guided by؟', 'ans': ['BUILT upon = Mission', 'GUIDED by = Vision'], 'note': 'PT8 #48 و#51!'},
    {'uid': 'qf3', 'cat': 'Leader & Vision', 'q': 'Complexity vs Change؟', 'ans': ['Complexity = Management', 'Change = Leaders'], 'note': 'PT8 #26 و#27.'},
    {'uid': 'qf4', 'cat': 'Leader & Vision', 'q': 'Goals vs Objectives؟', 'ans': ['Goals = broad / abstract', 'Objectives = specific, narrow, concrete'], 'note': 'PT8 #52 و#53.'},
    {'uid': 'qf5', 'cat': 'Customer', 'q': 'أرقام العميل غير الراضي وتكلفة العميل الجديد؟', 'ans': ['Unhappy tells ≥ 9 people', '13% tell > 20 people', 'New customer costs 5–6× more'], 'note': 'PT8 #59 · #60 · #66.'},
    {'uid': 'qf6', 'cat': 'Customer', 'q': 'Quality in fact vs Quality in perception؟', 'ans': ['Quality in fact = Conformance to standards', 'Quality in perception = Customer expectations'], 'note': 'PT8 #76 و#78.'},
    {'uid': 'qf7', 'cat': 'Customer', 'q': 'Theory 1 vs Theory 4 & Moment of Truth؟', 'ans': ['1st theory = two sides of perception', '4th theory = perceived risk & cost', 'Moment of truth = contact/impression episode'], 'note': 'PT8 #77 · #79 · #80.'},
    {'uid': 'qf8', 'cat': 'Models & Cycles', 'q': 'Shewhart Plan % مقابل Deming Plan %؟', 'ans': ['Shewhart (PDCA) = 50% Plan', 'Deming (PDSA) = 25% Plan'], 'note': 'PT8 #30 و#31.'},
    {'uid': 'qf9', 'cat': 'Models & Cycles', 'q': 'SWOT: Strengths · Weaknesses · Opportunities · Threats؟', 'ans': ['S: competitive advantages · W: not compete well', 'O: expand presence · T: shifting demographics'], 'note': 'PT8 #36–39.'},
    {'uid': 'qf10', 'cat': 'Models & Cycles', 'q': 'Donabedian Model الـ 3 مكونات؟', 'ans': ['Structure (resources) · Process · Outcome'], 'note': 'Control مش من Donabedian!'},
    {'uid': 'qf11', 'cat': 'Models & Cycles', 'q': 'مراجعة خطة الاستراتيجية وتكرارها؟', 'ans': ['Board review: Quarterly', 'Strategic planning: at least once/year'], 'note': 'PT8 #49 و#55.'},
    {'uid': 'qf12', 'cat': 'Models & Cycles', 'q': 'TQM era & Crimean War dates؟', 'ans': ['TQM era = 1950–1970', 'Crimean War = 1854–1856'], 'note': 'PT8 #5 و#7.'},
]


def main():
    bank = load_quality_bank()
    seen = set()
    items = []
    for it in PT9_7_ITEMS + PT8_ITEMS + bank:
        k = re.sub(r'\s+', ' ', it['text'].lower()).strip()
        if k in seen:
            continue
        seen.add(k)
        items.append(it)
    for idx, it in enumerate(items, 1):
        it['num'] = idx

    c_p9 = sum(1 for x in items if 'pt9_7' in x['filters'])
    c_bank = sum(1 for x in items if 'bank' in x['filters'])
    c_pm = sum(1 for x in items if 'postmid' in x['filters'])
    c_pt8 = sum(1 for x in items if 'pt8' in x['filters'])
    c_tf = sum(1 for x in items if x['kind'] == 'tf')
    c_true = sum(1 for x in items if x['kind'] == 'tf' and x['correctIndex'] == 0)
    c_fix = sum(1 for x in items if x['correction'])

    render_exam_page({
        'out_path': OUT_HTML,
        'store_key': 'pt12_quality_final_v1',
        'title': f'Quality Principles — الفاينل الشامل ({len(items)} سؤال)',
        'meta_desc': f'الـ 7 أسئلة المتكررة PT9/PT10 + فاينل PT8 (بتعديلات Q40=A, Q56=D) + بنك الكواليتي + ملخصات وتعديلات.',
        'h1': f'الجودة — الفاينل ({len(items)} سؤال)',
        'search_placeholder': 'ابحث (Accreditation, Mission, Vision, SWOT, Customer, Deming...)',
        'nav_links': [('/year-3/quality/midterm', 'الميد (Ch 1–4)'), ('/', 'الرئيسية')],
        'intro_title': 'مبادئ الجودة — الامتحان الإلكتروني (الأحد 17 يناير · 12:30–2:30)',
        'intro_sub_html': f'مجمّع من <b>الـ 7 أسئلة المتكررة (PT9 · PT10)</b> + <b>فاينل PT8 Model B</b> (مع تعديلات Ultradata) + <b>بنك الكواليتي</b> بإجمالي <b>{len(items)} سؤال</b>.',
        'stats_boxes': [(len(items), 'إجمالي الأسئلة'), (c_p9, 'PT9 · PT10'), (c_pt8, 'PT8 Final'), (c_bank, 'بنك الكواليتي')],
        'callout_html': '<b>تعديلات وتحذير مهم:</b> الـ <b>7 أسئلة</b> بتوع <span dir="ltr"><code>PT9</code> (Accreditation · Licensure · Certification)</span> جُم فعلاً في فاينل <span dir="ltr"><code>PT10</code></span>! وتعديلات <span dir="ltr"><code>PT8</code></span> الرسمية: <span dir="ltr"><b>#40 = A (Leaders)</b> · <b>#56 = D (b &amp; c)</b></span> · <span dir="ltr"><code>Built upon</code> = <b>Mission</b></span> · <span dir="ltr"><code>Guided by</code> = <b>Vision</b></span>.',
        'teasers': [
            ('pt9_7', 't-amber', f'الـ 7 أسئلة المتكررة PT9 · PT10', 'افتحهم ←'),
            ('postmid', 't-blue', f'بعد الميد ({c_pm} سؤال)', 'افتحه ←'),
            ('summary', 't-green', 'زبدة المواضيع + الأرقام الذهبية', 'افتحها ←'),
        ],
        'sidebar_groups': [
            (f'الأسئلة ({len(items)})', [
                ('all', 'الكل', len(items), ''),
                ('pt9_7', 'الـ 7 المتكررة PT9 · PT10', c_p9, 'sb-item-mc'),
                ('postmid', 'بعد الميد (Leader · Accred)', c_pm, 'sb-item-blue'),
                ('pt8', 'فاينل PT8 (Model B)', c_pt8, ''),
                ('bank', 'بنك الكواليتي', c_bank, ''),
                ('tf', 'True / False', c_tf, ''),
                ('fixes', 'فيها تعديل', c_fix, ''),
                ('unsaved', 'لسه ما اتحفظش', '•••', ''),
            ]),
            ('المراجعة السريعة', [
                ('summary', 'زبدة المواضيع والأرقام', len(SUMMARIES), 'sb-item-true'),
                ('blueprint', 'أفخاخ وتعديلات PT8–PT10', 'ملخص', 'sb-item-blue'),
                ('cards', 'كاردات سريعة', len(FLASHCARDS), 'sb-item-mc'),
                ('trueonly', 'جمل True بس', c_true, 'sb-item-true'),
            ]),
        ],
        'default_filter': 'all',
        'items': items,
        'summaries': SUMMARIES,
        'blueprint_html': BLUEPRINT_HTML,
        'flashcards': FLASHCARDS,
        'card_cats': ['Accreditation', 'Leader & Vision', 'Customer', 'Models & Cycles'],
    })

    upsert_search_index({
        'id': 'exam:year-3__quality__final',
        'route': '/year-3/quality/final',
        'courseName': 'Quality Principles',
        'examLabel': 'الفاينل الشامل (بنك + PT8–PT10)',
        'year': 3,
        'kind': 'exam',
        'title': f'الجودة — الفاينل الشامل ({len(items)} سؤال · PT8–PT10 + البنك)',
        'snippet': 'الـ 7 أسئلة المتكررة PT9/PT10 + فاينل PT8 (تعديل Q40=A, Q56=D) + بنك الكواليتي + ملخصات',
    }, '/year-3/quality/')


if __name__ == '__main__':
    main()
