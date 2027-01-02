# -*- coding: utf-8 -*-
"""
Generates a print-engineered, ink-friendly A4 PDF booklet of ALL CVP Physical Therapy
(Dr. Mahmoud Labib) written questions with official `pivot` branding & copyright:
  Source: public/data/cvp-final-rescue.json (single source of truth)
  Output: public/downloads/Pivot_CVP_PT_Written_PT12.pdf
"""

import html as html_lib
import json
import os
import re
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
DATA_JSON = os.path.join(REPO_ROOT, 'public', 'data', 'cvp-final-rescue.json')
OUT_PDF = os.path.join(REPO_ROOT, 'public', 'downloads', 'Pivot_CVP_PT_Written_PT12.pdf')

# Official vector `pivot` wordmark traced from src/components/pt/PivotBrand.tsx,
# recolored for crisp white-paper & B&W printing (maroon #590907 + olive-sage #5B6D3A).
PIVOT_WORDMARK_PRINT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="250 174 952 368" height="34" fill="none" role="img" aria-label="pivot">
  <path fill="#590907" fill-rule="evenodd" clip-rule="evenodd" d="M258.482 534.645C258.388 525.419 258.393 516.179 258.431 506.953C258.575 472.696 258.331 438.437 258.43 404.18C258.468 391.021 258.28 377.842 258.508 364.688C258.948 339.354 268.283 316.522 284.485 297.155C298.696 280.167 318.68 268.052 339.96 262.218C366.22 255.019 394.981 258.193 419.063 270.939C426.282 274.76 434.266 280.074 440.343 285.524C450.61 294.732 458.29 304.724 464.748 316.875C472.702 331.839 477.034 349.965 476.474 366.914C475.804 387.182 470.519 404.141 459.258 421.658C446.586 441.367 424.727 457.568 402.442 464.618C393.391 467.481 376.021 471.177 366.68 469.494C361.104 468.49 356.225 467.335 350.508 467.188C347.078 467.1 343.645 467.212 340.215 467.16C337.607 465.565 335.225 463.63 332.736 461.856C331.388 460.896 330.016 459.971 328.62 459.082C324.95 456.744 321.377 454.224 317.647 451.989L317.627 490.973L258.482 534.645Z M367.617 312.604C379.839 312.558 391.049 316.773 400.589 324.313C415.427 336.041 423.342 355.996 419.262 374.649C414.02 398.616 392.572 415.615 368.086 415.639C361.108 415.646 354.654 414.36 348.138 411.892C336.24 407.386 322.954 398.037 317.359 386.25C313.071 377.216 311.994 366.964 313.728 357.175C318.139 332.263 342.489 312.699 367.617 312.604Z"/>
  <path fill="#590907" d="M499.314 304.249L560.841 259.228L560.744 465.359L499.38 465.262L499.314 304.249Z"/>
  <path fill="#590907" d="M499.298 229.479L560.836 184.34L560.749 240.51L499.265 285.471L499.298 229.479Z"/>
  <path fill="#590907" d="M762.3 266.644L839.585 270.211C838.779 271.35 837.958 272.469 837.176 273.626C831.465 282.079 825.927 290.649 820.205 299.096C815.31 306.324 810.634 313.711 805.671 320.891C805.67 320.893 804.576 322.492 804.575 322.493C804.24 322.992 803.909 323.493 803.578 323.994C798.164 332.183 792.536 340.238 787.194 348.472C776.945 364.271 766.247 379.782 755.912 395.525C744.05 413.593 731.938 431.515 720.29 449.722C719.406 448.368 718.512 447.031 717.553 445.728C710.266 435.822 699.982 429.771 687.656 428.755C673.442 427.582 661.361 432.986 651.968 443.497C649.882 438.05 648.079 432.528 646.091 427.05C642.253 416.466 638.387 405.893 634.651 395.273C629.922 381.832 624.988 368.474 620.138 355.078C620.138 355.077 619.666 353.79 619.666 353.789C610.9 330.074 601.806 306.478 592.824 282.846C590.884 277.743 589.128 272.551 587.111 267.483L658.991 267.255L693.775 381.03C694.231 380.147 694.696 379.276 695.182 378.409C699.546 370.624 704.375 363.088 708.817 355.346C708.818 355.344 709.29 354.517 709.291 354.515C710.914 351.733 712.633 349.01 714.272 346.238C720.171 336.259 726.228 326.376 732.141 316.406C742.037 299.719 752.153 283.181 762.3 266.644Z"/>
  <path fill="#590907" fill-rule="evenodd" clip-rule="evenodd" d="M929.883 258.552C936.084 258.547 942.278 259.203 948.391 260.243C973.234 264.468 995.662 277.347 1012.19 296.32C1035.82 323.452 1044.01 361.081 1033.23 395.462C1019.11 440.505 976.066 470.186 929.414 470.278C901.334 470.334 874.067 459.469 853.717 440.139C825.16 413.014 813.626 371.884 825.984 334.219C835.78 304.359 855.227 282 883.829 268.784C897.951 262.258 914.28 258.565 929.883 258.552Z M929.887 312.763C958.386 312.987 981.353 336.187 981.288 364.687C981.223 393.187 958.15 416.282 929.651 416.375C900.926 416.469 877.609 393.175 877.675 364.45C877.74 335.726 901.163 312.538 929.887 312.763Z"/>
  <path fill="#590907" d="M1107.2 182.768L1107.33 262.865L1192.93 262.763L1134.46 313.512L1107.35 313.575C1107.2 323.381 1107.27 333.201 1107.29 343.008C1107.32 353.511 1107.15 364.031 1107.31 374.531C1107.48 385.482 1110.55 394.009 1117.34 402.587C1123.85 410.806 1134.73 418.092 1144.38 422.034L1144.27 475.926C1135.7 473.686 1130.05 471.919 1121.95 467.834C1114.74 464.197 1107.55 460.513 1100.51 456.555C1091.62 451.555 1077.51 443.274 1069.32 435.993C1062.5 429.932 1058.51 420.596 1055.77 412.077C1051.57 399.041 1050.66 385.18 1050.64 371.484C1050.6 343.75 1050.74 316.016 1050.71 288.281C1050.68 266.855 1050.79 245.425 1050.72 223.999L1107.2 182.768Z"/>
  <path fill="#5B6D3A" d="M684.496 440.973C699.641 441.085 711.84 453.429 711.774 468.574C711.709 483.719 699.403 495.956 684.257 495.937C669.046 495.918 656.744 483.546 656.81 468.335C656.876 453.124 669.285 440.86 684.496 440.973Z"/>
</svg>"""


def esc(s):
    return html_lib.escape(str(s or ''), quote=True)


def esc_cue(s):
    """Isolate parenthetical English/numeric expressions and comparison ops inside RTL Arabic cues."""
    parts = re.split(r'(\([^)]+\)|[<>≤≥][^\s،←]+)', str(s or ''))
    out = []
    for i, seg in enumerate(parts):
        if i % 2 == 1:
            out.append(f'<bdi dir="ltr" style="unicode-bidi:isolate;">{esc(seg)}</bdi>')
        else:
            out.append(esc(seg))
    return ''.join(out)


def render_mnems(mnems):
    if not mnems:
        return ''
    blocks = []
    for m in mnems:
        lbl = f" · {esc(m['label'])}" if m.get('label') else ''
        chips = ''.join(
            f'<span class="m-chip"><span class="m-ar">{esc_cue(it["ar"])}</span>'
            f'<bdi class="m-en" dir="ltr">{esc(it["en"])}</bdi></span>'
            for it in (m.get('items') or [])
        )
        blocks.append(
            f'<div class="mnem-box">'
            f'<div class="mnem-top"><span class="mnem-tag">مفتاح الحفظ{lbl}</span>'
            f'<span class="mnem-phrase">«{esc_cue(m["phrase"])}»</span></div>'
            f'<div class="mnem-chips">{chips}</div>'
            f'</div>'
        )
    return ''.join(blocks)


def render_data_table(tbl):
    ths = ''.join(f'<th>{esc(h)}</th>' for h in tbl['headers'])
    rows = ''.join(
        '<tr>' + ''.join(
            f'<td{" class=\"tbl-key\"" if ci == 0 else ""}>{esc(c)}</td>'
            for ci, c in enumerate(r)
        ) + '</tr>'
        for r in tbl['rows']
    )
    return f'<div class="tbl-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{rows}</tbody></table></div>'


def build_html(data):
    # ---- Part I: Dr. Labib's Official Jan 2 16-Case File (Priority-Ranked) ----
    c16_tier_meta = {
        'top4': ('الأولوية القصوى — احفظهم صم للتقفيل (#1 – #4)', 'tag-hot'),
        'backup4': ('خطة تانية — لو غيّر أو جاب Restrictive / Cardio (#5 – #8)', 'tag-amber'),
        'rest8': ('باقي ملف الـ 16 Cases — للاطلاع السريع والـ MCQ (#9 – #16)', 'tag-muted'),
    }
    master_tables_html = (
        f'<div class="cheat-box">'
        f'<div class="cheat-hdr">جدول د. لبيب الجامع (<bdi dir="ltr">pp. 8–9</bdi>) — يحل <bdi dir="ltr">Cardiac Cases 1–4</bdi> في 5 دقايق</div>'
        f'<div class="ans-body">{render_data_table(data["cardiacPhasesTable"])}'
        f'{render_data_table(data["ecgSummaryTable"])}</div>'
        f'<div class="tip-line"><b>معادلات النبض السريعة:</b> '
        f'<bdi dir="ltr">Phase I/II = RHR + 20 · Phase III = 60–70% × (220 − age) · Phase IV = RHR + (0.70–0.85) × (MHR − RHR)</bdi>'
        f'</div></div>'
    )
    p1_cases_parts = []
    cur_c16_tier = None
    tables_inserted = False
    for cs in data['officialCases16']:
        if cs['tier'] != cur_c16_tier:
            if cur_c16_tier == 'top4' and not tables_inserted:
                p1_cases_parts.append(master_tables_html)
                tables_inserted = True
            cur_c16_tier = cs['tier']
            t_title, _ = c16_tier_meta[cur_c16_tier]
            p1_cases_parts.append(f'<div class="sec-hdr sec-hdr-ar">{esc(t_title)}</div>')
        _, t_cls = c16_tier_meta[cs['tier']]
        qs_html = []
        for cq in cs['questions']:
            q_ar_html = f'<span class="q-ar">{esc(cq["q_ar"])}</span>' if cq.get('q_ar') else ''
            pts = cq.get('points') or []
            if cq.get('table_html'):
                pts_html = (
                    f'{cq["table_html"]}'
                    + (
                        '<ul class="pt-bilingual">'
                        + ''.join(
                            f'<li><span class="pt-cue-b">{esc_cue(p["cue"])}</span> '
                            f'<bdi class="pt-en-b" dir="ltr">{esc(p["en"])}</bdi> '
                            f'<span class="pt-ar-b">— {esc(p["ar"])}</span></li>'
                            for p in pts
                        )
                        + '</ul>'
                        if pts else ''
                    )
                )
            elif pts:
                pts_html = (
                    '<ul class="pt-bilingual">'
                    + ''.join(
                        f'<li><span class="pt-cue-b">{esc_cue(p["cue"])}</span> '
                        f'<bdi class="pt-en-b" dir="ltr">{esc(p["en"])}</bdi> '
                        f'<span class="pt-ar-b">— {esc(p["ar"])}</span></li>'
                        for p in pts
                    )
                    + '</ul>'
                )
            else:
                pts_html = cq['ans_html']
            qs_html.append(
                f'<div class="case-q">'
                f'<div class="q-top"><div class="badges">'
                f'<span class="tag-b tag-muted">{esc(cq["ref"])}</span>'
                f'</div>'
                f'<span class="q-text">{esc(cq["q"])}</span>'
                f'{q_ar_html}</div>'
                f'{render_mnems(cq.get("mnemonics"))}'
                f'<div class="ans-body">{pts_html}</div>'
                f'</div>'
            )
        vig_ar_html = f'<div class="case-vig-ar">{esc(cs["vignette_ar"])}</div>' if cs.get('vignette_ar') else ''
        p1_cases_parts.append(
            f'<div class="case-card">'
            f'<div class="case-hdr">'
            f'<div class="case-hdr-left"><span class="num-b">#{cs["rank"]}</span> '
            f'<span>{esc(cs["title"])}</span></div>'
            f'<span class="tag-b {t_cls}">{esc(cs["tier_label"])}</span></div>'
            f'<div class="overlap-line">{esc(cs["overlap_note"])}</div>'
            f'<div class="case-vig">{esc(cs["vignette"])}</div>'
            f'{vig_ar_html}'
            f'{"".join(qs_html)}'
            f'</div>'
        )
    if not tables_inserted:
        p1_cases_parts.append(master_tables_html)

    # ---- Part II: Dr. Labib's 53 Official Questions grouped by Section 1..10 ----
    p2_labib_parts = []
    cur_sec = None
    for item in data['labib53']:
        if item['sec'] != cur_sec:
            cur_sec = item['sec']
            p2_labib_parts.append(f'<div class="sec-hdr">{esc(item["sec_title"])}</div>')
        badges = [f'<span class="num-b">Q{item["num"]}</span>']
        if item.get('is_priority_top5'):
            badges.append('<span class="tag-b tag-hot">أولوية قصوى</span>')
        if item.get('is_new'):
            badges.append('<span class="tag-b tag-new">جديد / حرج</span>')
        q_ar_html = f'<span class="q-ar">{esc(item["q_ar"])}</span>' if item.get('q_ar') else ''
        ans_ar_html = f'<div class="ans-ar-line">{esc(item["ans_ar"])}</div>' if item.get('ans_ar') else ''
        tip_html = f'<div class="tip-line"><b>ملاحظة:</b> {esc(item["tip"])}</div>' if item.get('tip') else ''
        p2_labib_parts.append(
            f'<div class="q-card">'
            f'<div class="q-top"><div class="badges">{"".join(badges)}</div>'
            f'<span class="q-text">{esc(item["q"])}</span>'
            f'{q_ar_html}</div>'
            f'{render_mnems(item.get("mnemonics"))}'
            f'<div class="ans-body">{item["ans_html"]}</div>'
            f'{ans_ar_html}'
            f'{tip_html}'
            f'</div>'
        )

    # ---- Part III: 28 Priority-Ranked Written Questions ----
    tier_meta = {
        'tier1': ('الأولوية القصوى — أهم الأسئلة (#1 – #10)', 'tag-hot', 'أولوية قصوى'),
        'tier2': ('مرشّح بقوة — تغطية المنهج وكتاب PT12 (#11 – #22)', 'tag-amber', 'مرشّح بقوة'),
        'tier3': ('تكملة ومقارنات سريعة (#23 – #28)', 'tag-muted', 'تكملة'),
    }
    p3_written_parts = []
    cur_tier = None
    for w in data['written']:
        if w['tier'] != cur_tier:
            cur_tier = w['tier']
            t_title, _, _ = tier_meta[cur_tier]
            p3_written_parts.append(f'<div class="sec-hdr sec-hdr-ar">{esc(t_title)}</div>')
        _, t_cls, t_lbl = tier_meta[w['tier']]
        tip_html = f'<div class="tip-line"><b>ملاحظة:</b> {esc(w["tip"])}</div>' if w.get('tip') else ''
        p3_written_parts.append(
            f'<div class="q-card">'
            f'<div class="q-top"><div class="badges">'
            f'<span class="num-b">#{w["rank"]}</span>'
            f'<span class="tag-b {t_cls}">{esc(t_lbl)}</span>'
            f'<span class="tag-b tag-new">{esc(w["past_tag"])}</span>'
            f'</div>'
            f'<span class="q-text">{esc(w["title"])}</span></div>'
            f'{render_mnems(w.get("mnemonics"))}'
            f'<div class="ans-body">{w["html"]}</div>'
            f'{tip_html}'
            f'</div>'
        )

    doc = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<title>pivot PT12 — باطنة علاج طبيعي (الأسئلة المقالية)</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    background: #FFFFFF; color: #1C1D1A;
    font-family: 'Cairo', 'Segoe UI', sans-serif;
    font-size: 9.2pt; line-height: 1.45;
  }}

  /* Subtle print watermark on every page */
  .watermark {{
    position: fixed;
    top: 42%;
    left: 50%;
    transform: translate(-50%, -50%) rotate(-32deg);
    font-family: 'Inter', sans-serif;
    font-size: 56pt;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: rgba(89, 9, 7, 0.036);
    pointer-events: none;
    white-space: nowrap;
    z-index: 0;
  }}

  .content {{ position: relative; z-index: 1; }}

  /* Hero Cover Band (Page 1 Top) */
  .hero {{
    border: 1.5px solid #590907;
    border-radius: 10px;
    padding: 13px 16px 12px;
    background: #FCF9F5;
    margin-bottom: 10px;
    break-inside: avoid;
  }}
  .hero-top {{
    display: flex; align-items: center; justify-content: space-between;
    gap: 10px; padding-bottom: 8px; border-bottom: 1px solid #DFD4C6; margin-bottom: 9px;
  }}
  .brand-wrap {{ display: flex; align-items: center; gap: 8px; direction: ltr; }}
  .brand-pill {{
    background: #590907; color: #FBE6CE;
    font-family: 'Inter', sans-serif; font-size: 8.5pt; font-weight: 800;
    padding: 2px 8px; border-radius: 99px; letter-spacing: 0.04em;
  }}
  .rights-top {{
    font-size: 7.8pt; font-weight: 700; color: #590907;
    background: #F4EAE0; border: 1px solid #D9C3B0; border-radius: 99px; padding: 2px 9px;
  }}
  .hero h1 {{
    margin: 0 0 3px; font-size: 15.5pt; font-weight: 900; color: #1C1D1A; line-height: 1.3;
  }}
  .hero-sub {{
    margin: 0 0 8px; font-size: 8.8pt; color: #4A4942; font-weight: 600;
  }}
  .meta-grid {{
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-bottom: 7px;
  }}
  .meta-box {{
    background: #FFFFFF; border: 1px solid #DFD4C6; border-radius: 7px; padding: 5px 8px;
  }}
  .meta-k {{ font-size: 7pt; color: #7A756A; font-weight: 700; }}
  .meta-v {{ font-size: 8.4pt; color: #590907; font-weight: 800; }}
  .toc-row {{
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px;
    font-size: 7.6pt; color: #2F302B;
  }}
  .toc-item {{
    background: #F4F6EE; border: 1px solid #CDD5BC; border-radius: 6px; padding: 4px 7px;
    line-height: 1.35;
  }}
  .toc-item b {{ color: #3D4E23; }}

  /* Part Divider */
  .part-break {{ page-break-before: always; }}
  .part-banner {{
    background: #590907; color: #FBE6CE;
    border-radius: 8px; padding: 7px 12px; margin: 4px 0 8px;
    display: flex; align-items: center; justify-content: space-between;
    break-after: avoid; page-break-after: avoid;
  }}
  .part-banner h2 {{ margin: 0; font-size: 11.5pt; font-weight: 800; }}
  .part-banner span {{ font-size: 7.8pt; font-weight: 700; opacity: 0.92; }}

  /* Section Header */
  .sec-hdr {{
    direction: ltr; text-align: left;
    font-family: 'Inter', 'Cairo', sans-serif;
    font-size: 9.6pt; font-weight: 800; color: #590907;
    background: #F4EDE5; border-right: 3.5px solid #590907;
    border-bottom: 1px solid #DFD4C6;
    padding: 4px 10px; margin: 8px 0 5px; border-radius: 4px;
    break-after: avoid; page-break-after: avoid;
  }}

  .sec-hdr-ar {{
    direction: rtl; text-align: right;
    font-family: 'Cairo', 'Inter', sans-serif;
  }}
  .q-card {{
    border: 1px solid #DDD5C9; border-radius: 7px;
    padding: 6.5px 9px; margin-bottom: 5.5px;
    background: #FFFFFF;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .q-top {{ display: flex; flex-direction: column; gap: 2.5px; margin-bottom: 3.5px; }}
  .badges {{ display: flex; align-items: center; gap: 4px; flex-wrap: wrap; }}
  .num-b {{
    direction: ltr; font-family: 'Inter', sans-serif;
    font-size: 7.3pt; font-weight: 800;
    background: #1C1D1A; color: #FFFFFF;
    padding: 1px 6px; border-radius: 4px;
  }}
  .tag-b {{
    font-size: 6.9pt; font-weight: 800;
    padding: 1px 6px; border-radius: 99px; border: 1px solid transparent;
  }}
  .tag-hot {{ background: #FDECEA; color: #8B1A13; border-color: #E5B4AE; }}
  .tag-amber {{ background: #FCF4E6; color: #7C4F08; border-color: #E5CFA2; }}
  .tag-new {{ background: #EEF4E5; color: #3A4D1F; border-color: #C2D0A9; }}
  .tag-muted {{ background: #F3F1ED; color: #57534A; border-color: #DCD7CE; }}

  .q-text {{
    direction: ltr; text-align: left;
    font-family: 'Inter', sans-serif;
    font-size: 8.8pt; font-weight: 700; color: #161714; line-height: 1.35;
  }}

  /* Mnemonic / Memory-Key Box */
  .mnem-box {{
    background: #FAF6F0; border: 1px solid #C9B9A6;
    border-right: 3px solid #6E140E; border-radius: 6px;
    padding: 4.5px 7px; margin: 3.5px 0;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .mnem-top {{
    display: flex; align-items: baseline; gap: 6px; flex-wrap: wrap; margin-bottom: 3.5px;
  }}
  .mnem-tag {{
    font-size: 6.8pt; font-weight: 800; color: #6E140E;
    background: #EFE4D6; border: 1px solid #D3BEA6;
    padding: 0.5px 5.5px; border-radius: 99px;
  }}
  .mnem-phrase {{ font-size: 9pt; font-weight: 800; color: #4A0B07; }}
  .mnem-chips {{ display: flex; flex-wrap: wrap; gap: 3px; direction: rtl; }}
  .m-chip {{
    display: inline-flex; align-items: center; gap: 3.5px;
    background: #FFFFFF; border: 1px solid #D8CBB9;
    border-radius: 4px; padding: 1.5px 4.5px;
  }}
  .m-ar {{
    background: #6E140E; color: #FFFFFF;
    font-size: 7pt; font-weight: 800;
    min-width: 13px; text-align: center;
    padding: 0.5px 3px; border-radius: 3px; line-height: 1.25;
  }}
  .m-en {{
    direction: ltr; unicode-bidi: isolate;
    font-family: 'Inter', sans-serif;
    font-size: 6.9pt; font-weight: 600; color: #242520; line-height: 1.25;
  }}

  /* Answer / Zatonah Body */
  .ans-body {{
    direction: ltr; text-align: left;
    font-family: 'Inter', sans-serif;
    font-size: 8.1pt; line-height: 1.42; color: #262722;
  }}
  .ans-body p {{ margin: 2px 0; }}
  .ans-body ul, .ans-body ol {{ margin: 2px 0; padding-left: 16px; }}
  .ans-body li {{ margin-bottom: 1.5px; }}
  .ans-body b {{ color: #11120F; }}
  .ans-body code {{
    font-family: 'Inter', monospace; font-size: 7.5pt;
    background: #F4EFE8; border: 1px solid #DDD3C5; padding: 0 3px; border-radius: 3px;
  }}
  .tbl-wrap {{ margin: 3.5px 0; }}
  .ans-body table {{
    width: 100%; border-collapse: collapse; font-size: 7.3pt;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .ans-body th, .ans-body td {{
    border: 1px solid #CFC6B8; padding: 3px 5px; text-align: left; vertical-align: top;
  }}
  .ans-body th {{ background: #F1EAE0; color: #3D100C; font-weight: 700; }}

  .tip-line {{
    direction: rtl; text-align: right;
    margin-top: 3px; font-size: 7.3pt; color: #524B3F;
    border-right: 2.5px solid #B68A4A; background: #FDF9F2;
    padding: 2.5px 7px; border-radius: 3px;
  }}

  /* Case Studies (Part I Official 16 Cases) — natural flow, zero orphan half-pages */
  .case-card {{
    border: 1.2px solid #590907; border-radius: 8px;
    padding: 6.5px 8.5px; margin-bottom: 7px; background: #FFFFFF;
    break-inside: auto; page-break-inside: auto;
  }}
  .case-card .mnem-box {{ padding: 3px 6px; margin: 2.5px 0; }}
  .case-card .mnem-top {{ margin-bottom: 2px; }}
  .case-card .mnem-phrase {{ font-size: 8.3pt; }}
  .case-card .m-chip {{ padding: 1px 4px; }}
  .case-card .m-en {{ font-size: 6.6pt; }}
  .case-card .ans-body {{ font-size: 7.7pt; line-height: 1.35; }}
  .case-card .q-text {{ font-size: 8.2pt; line-height: 1.28; }}
  .case-hdr {{
    display: flex; align-items: center; justify-content: space-between; gap: 6px;
    font-family: 'Inter', sans-serif; font-size: 8.9pt; font-weight: 800; color: #590907;
    padding-bottom: 3px; border-bottom: 1px solid #E2D6C8; margin-bottom: 4px;
    direction: ltr;
    break-after: avoid; page-break-after: avoid;
  }}
  .case-hdr-left {{ display: flex; align-items: center; gap: 5px; flex: 1; min-width: 0; }}
  .overlap-line {{
    direction: rtl; text-align: right;
    font-size: 7.2pt; font-weight: 700; color: #2D4014;
    background: #F1F6E8; border: 1px solid #C8D6B0; border-right: 3px solid #5B6D3A;
    border-radius: 4px; padding: 2.5px 6px; margin-bottom: 3.5px;
    break-after: avoid; page-break-after: avoid;
  }}
  .case-vig {{
    direction: ltr; text-align: left;
    font-family: 'Inter', sans-serif; font-size: 7.4pt; line-height: 1.33;
    background: #FAF7F2; border: 1px solid #DDD2C3; border-radius: 5px;
    padding: 3.5px 7px; margin-bottom: 2.5px; color: #22231E;
    break-after: avoid; page-break-after: avoid;
  }}
  .case-vig-ar {{
    direction: rtl; text-align: right;
    font-size: 7.1pt; line-height: 1.38; color: #4A3F32;
    background: #F6F4EE; border: 1px solid #DED8C9; border-radius: 4px;
    padding: 2.5px 6px; margin-bottom: 3.5px;
    break-after: avoid; page-break-after: avoid;
  }}
  .q-ar {{
    direction: rtl; text-align: right;
    font-size: 7.3pt; font-weight: 700; color: #590907; line-height: 1.3;
  }}
  .pt-bilingual {{
    direction: rtl; text-align: right;
    list-style: none; padding: 0 !important; margin: 2.5px 0 0 !important;
  }}
  .pt-bilingual li {{
    margin-bottom: 2px; font-size: 7.2pt; line-height: 1.36;
    background: #FCFBF8; border: 1px solid #EAE3D8; border-radius: 4px; padding: 1.5px 5px;
  }}
  .pt-cue-b {{
    display: inline-block; background: #6E140E; color: #FFFFFF;
    font-weight: 800; font-size: 6.7pt; padding: 0 4px; border-radius: 3px; margin-left: 3px;
  }}
  .pt-en-b {{
    direction: ltr; unicode-bidi: isolate;
    font-family: 'Inter', sans-serif; font-weight: 700; color: #191A16;
  }}
  .pt-ar-b {{ color: #4C4940; font-weight: 600; }}
  .ans-ar-line {{
    direction: rtl; text-align: right;
    font-size: 7.2pt; color: #3A3832; background: #F7F5EE;
    border-right: 2.5px solid #5B6D3A; border-radius: 3px;
    padding: 2px 6px; margin-top: 2.5px;
  }}
  .case-q {{
    border-top: 1px dashed #DFD4C6; padding-top: 3.5px; margin-top: 3.5px;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .cheat-box {{
    border: 1.3px solid #3A4D1F; border-radius: 8px;
    padding: 6.5px 8.5px; margin: 7px 0 8px; background: #FBFDF7;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .cheat-hdr {{
    font-size: 8.8pt; font-weight: 800; color: #3A4D1F;
    border-bottom: 1px solid #C8D6B0; padding-bottom: 3px; margin-bottom: 5px;
  }}
  .tbl-key {{ font-weight: 700; color: #3D100C; background: #FAF6F0; }}

  .note-box {{
    background: #FCF4E6; border: 1px solid #E1C58E; border-right: 3px solid #A86F16;
    border-radius: 6px; padding: 5px 9px; font-size: 7.8pt; color: #4A3510;
    margin-bottom: 8px; break-inside: avoid;
  }}
</style>
</head>
<body>
  <div class="watermark">pivot · PT12</div>
  <div class="content">
    <section class="hero">
      <div class="hero-top">
        <div class="brand-wrap">
          {PIVOT_WORDMARK_PRINT_SVG}
          <span class="brand-pill">PT12</span>
        </div>
        <span class="rights-top">© جميع الحقوق محفوظة لمنصة pivot — نسخة مجانية للدفعة</span>
      </div>
      <h1>المرجع المطبوع الشامل — باطنة علاج طبيعي (د. محمود لبيب · تحديث 2 يناير)</h1>
      <p class="hero-sub">يشمل ملف د. لبيب الرسمي (16 Case مرتبة بالأولوية + جداول الـ 4 Phases والـ ECG) + ملف الـ 53 سؤال + الـ 28 سؤال مقالي بمفاتيح الحفظ</p>
      <div class="meta-grid">
        <div class="meta-box">
          <div class="meta-k">موعد الامتحان</div>
          <div class="meta-v">الأحد 3 يناير · 10:00 – 12:00 ظ</div>
        </div>
        <div class="meta-box">
          <div class="meta-k">النظام الرسمي (50 درجة)</div>
          <div class="meta-v" dir="ltr" style="text-align:right;">80 MCQ (30) + 2 Cases×5 (20)</div>
        </div>
        <div class="meta-box">
          <div class="meta-k">الموقع التفاعلي (MCQ + Timer)</div>
          <div class="meta-v" dir="ltr" style="text-align:right;">pt12-kfs.vercel.app</div>
        </div>
      </div>
      <div class="toc-row">
        <div class="toc-item"><b>الجزء الأول:</b> ملف الـ 16 Cases الرسمي (مرتب بالأولوية + جداول ص8–9)</div>
        <div class="toc-item"><b>الجزء الثاني:</b> ملف د. لبيب الرسمي (53 سؤال × 10 أقسام بالزتونة)</div>
        <div class="toc-item"><b>الجزء الثالث:</b> 28 سؤال مقالي مرتبين بالأولوية + جداول المقارنة</div>
      </div>
    </section>

    <div class="note-box">
      <b>خطة التقفيل السريعة (20 درجة مقالي):</b> احفظ أولاً <b>الـ 4 Cases بتوع الأولوية القصوى</b> (<b>Lung 1</b> تطابق 5/5 · <b>Lung 6</b> تطابق 4/4 · <b>Lung 2</b> COPD PT · <b>Cardiac 1</b> Phase I MI) + <b>جدول الـ 4 Phases والـ ECG</b> بعدهم مباشرة. الملف الرسمي مؤكد بجانب ملف الـ 53 سؤال (محمد هاني · 2 يناير 12:13 ص).
    </div>
    <div class="part-banner">
      <h2>الجزء الأول — ملف د. محمود لبيب الرسمي (16 Case مرتبة بالأولوية)</h2>
      <span>10 Lung + 6 Cardiac · تحديث 2 يناير 2027</span>
    </div>
    {''.join(p1_cases_parts)}

    <div class="part-break"></div>
    <div class="part-banner">
      <h2>الجزء الثاني — ملف د. محمود لبيب الرسمي (53 سؤال × 10 أقسام)</h2>
      <span>للـ MCQ والريتين · مرتب حسب الملف الأصلي</span>
    </div>
    {''.join(p2_labib_parts)}

    <div class="part-break"></div>
    <div class="part-banner">
      <h2>الجزء الثالث — أهم 28 سؤال مقالي مرتبين بالأولوية</h2>
      <span>مع مفاتيح الحفظ والجداول</span>
    </div>
    {''.join(p3_written_parts)}
  </div>
</body>
</html>
"""
    assert 'تحشيش' not in doc, 'FORBIDDEN SLANG FOUND IN PDF HTML!'
    assert 'fox-' not in doc, 'PRIVACY FAIL: fox- found in PDF HTML!'
    assert not re.search(r'(?<![\u0600-\u06FF])سيف(?![\u0600-\u06FF])', doc), 'FORBIDDEN NAME سيف IN PDF HTML!'
    assert not re.search(r'\bseif\b', doc, re.I), 'FORBIDDEN NAME Seif IN PDF HTML!'
    return doc


def main():
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader

    with open(DATA_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    html = build_html(data)
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)

    header_tpl = """
    <div style="width:100%;font-family:'Cairo','Segoe UI',sans-serif;font-size:7pt;color:#6E685E;
                border-bottom:0.6px solid #D9CFC2;padding:0 12mm 3px;margin:0;
                display:flex;justify-content:space-between;align-items:center;direction:rtl;">
      <span style="font-weight:700;color:#590907;">باطنة علاج طبيعي — الأسئلة المقالية (د. محمود لبيب)</span>
      <span style="font-family:'Inter',sans-serif;font-weight:800;color:#590907;direction:ltr;">pivot · PT12</span>
    </div>"""

    footer_tpl = """
    <div style="width:100%;font-family:'Cairo','Segoe UI',sans-serif;font-size:7pt;color:#6E685E;
                border-top:0.6px solid #D9CFC2;padding:3px 12mm 0;margin:0;
                display:flex;justify-content:space-between;align-items:center;direction:rtl;">
      <span><span dir="ltr" style="font-family:'Inter',sans-serif;unicode-bidi:isolate;font-weight:700;">© pivot · PT12 KFS · pt12-kfs.vercel.app</span> — مجاني للدفعة وغير مخصص للبيع</span>
      <span style="font-family:'Inter',sans-serif;font-weight:700;direction:ltr;"><span class="pageNumber"></span> / <span class="totalPages"></span></span>
    </div>"""

    with tempfile.NamedTemporaryFile('w', suffix='.html', encoding='utf-8', delete=False) as tf:
        tf.write(html)
        tmp_path = tf.name

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto('file:///' + tmp_path.replace('\\', '/'), wait_until='networkidle')
            page.evaluate('() => document.fonts ? document.fonts.ready : Promise.resolve()')
            page.wait_for_timeout(400)
            page.pdf(
                path=OUT_PDF,
                format='A4',
                print_background=True,
                display_header_footer=True,
                header_template=header_tpl,
                footer_template=footer_tpl,
                margin={'top': '16mm', 'bottom': '15mm', 'left': '10mm', 'right': '10mm'},
            )
            browser.close()
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    reader = PdfReader(OUT_PDF)
    size_kb = os.path.getsize(OUT_PDF) / 1024
    print(f'Wrote {OUT_PDF}')
    print(f'Pages: {len(reader.pages)} | Size: {size_kb:.1f} KB')


if __name__ == '__main__':
    main()
