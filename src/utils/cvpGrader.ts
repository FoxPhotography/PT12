/**
 * Smart offline fuzzy grader for CVP Physical Therapy active-recall typing.
 * - Order-independent free recall grading
 * - Cue-by-cue grading
 * - Phonetic Arabic story warm-up grading
 * - Abbreviation expansion + Levenshtein typo forgiveness + Arabic normalization
 */

export interface StudyPoint {
  cue: string;
  en: string;
  ar: string;
  keywords: string[];
  must?: string[];
}

export type PointGradeStatus = 'correct' | 'partial' | 'missed';

export interface PointGradeResult {
  index: number;
  point: StudyPoint;
  status: PointGradeStatus;
  matchedTerms: string[];
  missingHint: string;
}

export interface FreeRecallGrade {
  results: PointGradeResult[];
  correctCount: number;
  partialCount: number;
  total: number;
  scorePct: number;
}

export interface StoryGrade {
  matchedCues: boolean[];
  matchedCount: number;
  total: number;
}

const ABBREV_EXPANSIONS: Array<[RegExp, string]> = [
  [/\bplb\b/g, 'pursed lip breathing peep'],
  [/\bpd\b/g, 'postural drainage'],
  [/\bbd\b/g, 'bronchodilator'],
  [/\bsob\b/g, 'dyspnea shortness breath'],
  [/\bsbp\b/g, 'systolic bp drop'],
  [/\bdbp\b/g, 'diastolic bp'],
  [/\bbp\b/g, 'blood pressure'],
  [/\brhr\b/g, 'rest hr resting heart rate'],
  [/\bmhr\b/g, 'max hr maximum heart rate'],
  [/\bhrr\b/g, 'heart rate reserve karvonen'],
  [/\bhr\b/g, 'heart rate'],
  [/\btvf\b/g, 'fremitus tactile vocal fremitus'],
  [/\brul\b/g, 'right upper lobe'],
  [/\bis\b/g, 'incentive spirometry'],
  [/\bwob\b/g, 'work breathing'],
  [/\bad\b/g, 'autogenic drainage'],
  [/\bacbt\b/g, 'active cycle breathing'],
  [/\bfet\b/g, 'huffing huff forced expiration'],
  [/\bmi\b/g, 'myocardial infarction'],
  [/\bhf\b/g, 'heart failure'],
  [/\bchf\b/g, 'congestive heart failure'],
  [/\bci\b/g, 'contraindication'],
  [/\bex\b/g, 'exercise exertion'],
  [/\bo2\b/g, 'oxygen'],
  [/\bco2\b/g, 'carbon dioxide co2 retainer'],
  [/\bspo2\b/g, 'spo2 oxygen saturation'],
  [/\brr\b/g, 'respiratory rate'],
  [/\bqol\b/g, 'quality life adl'],
  [/\babx\b/g, 'antibiotics'],
  [/\biv\b/g, 'intravenous iv'],
  [/\bfb\b/g, 'foreign body'],
  [/\bas\b/g, 'aortic stenosis'],
  [/\bvt\b/g, 'ventricular tachycardia'],
  [/\bpe\b/g, 'pulmonary embolism'],
  [/\bdm\b/g, 'diabetes mellitus'],
  [/\bscm\b/g, 'sternocleidomastoid scm'],
  [/\bql\b/g, 'quadratus lumborum'],
  [/\bimt\b/g, 'inspiratory muscle training'],
  [/\bpcf\b/g, 'peak cough flow'],
  [/\bpep\b/g, 'positive expiratory pressure'],
  [/\bopep\b/g, 'oscillating pep flutter acapella'],
  [/\bcxr\b/g, 'chest xray cavity'],
  [/\bhrct\b/g, 'hrct ct'],
  [/\binsp\b/g, 'inspiration inspiratory'],
  [/\bexp\b/g, 'expiration expiratory'],
  [/\bant\b/g, 'anterior'],
  [/\bpost\b/g, 'posterior'],
  [/\bext\b/g, 'external'],
  [/\bint\b/g, 'internal'],
  [/\bmod\b/g, 'moderate modified'],
  [/\brev\b/g, 'reversible'],
  [/\bdef\b/g, 'deficiency'],
  [/\bobstr\b/g, 'obstructive obstruction'],
  [/\brestr\b/g, 'restrictive restriction'],
];

const ARABIC_STOPWORDS = new Set([
  'في', 'من', 'علي', 'على', 'الي', 'إلى', 'عن', 'مع', 'او', 'أو', 'و', 'ان', 'إن', 'ده', 'دي', 'دا',
  'هو', 'هي', 'هم', 'التي', 'الذي', 'اللي', 'مش', 'لا', 'ما', 'عن', 'كل', 'اي', 'أي', 'عند', 'بين',
  'بعد', 'قبل', 'تحت', 'فوق', 'جوه', 'بره', 'له', 'لها', 'به', 'بها', 'قد', 'اكتر', 'اقل', 'زي', 'عشان',
]);

export function normalizeArabic(raw: string): string {
  return (raw || '')
    .replace(/[\u064B-\u065F\u0670\u0640]/g, '')
    .replace(/[أإآٱ]/g, 'ا')
    .replace(/ة/g, 'ه')
    .replace(/ى/g, 'ي')
    .replace(/ؤ/g, 'و')
    .replace(/ئ/g, 'ي')
    .replace(/[^\u0600-\u06FFa-zA-Z0-9\s%./<>+-]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .toLowerCase();
}

export function normalizeEnglish(raw: string): string {
  let s = (raw || '')
    .toLowerCase()
    .replace(/≤/g, '<=')
    .replace(/≥/g, '>=')
    .replace(/[−–—]/g, '-')
    .replace(/×/g, 'x')
    .replace(/↑↑/g, ' high increase very high ')
    .replace(/↑/g, ' high increase up ')
    .replace(/↓/g, ' low decrease down ')
    .replace(/cl-/g, 'cl ')
    .replace(/cl−/g, 'cl ')
    .replace(/fev₁/g, 'fev1')
    .replace(/spo₂/g, 'spo2')
    .replace(/vo₂/g, 'vo2')
    .replace(/paco₂/g, 'paco2')
    .replace(/o₂/g, 'o2')
    .replace(/co₂/g, 'co2')
    .replace(/['’`]/g, '')
    .replace(/[,;:!?(){}[\]«»"“”·•|→←]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();

  for (const [re, rep] of ABBREV_EXPANSIONS) {
    s = s.replace(re, ` ${rep} `);
  }
  return s.replace(/\s+/g, ' ').trim();
}

export function levenshtein(a: string, b: string): number {
  if (a === b) return 0;
  if (!a.length) return b.length;
  if (!b.length) return a.length;
  const dp: number[] = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    let prev = dp[0];
    dp[0] = i;
    for (let j = 1; j <= b.length; j++) {
      const temp = dp[j];
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      dp[j] = Math.min(dp[j] + 1, dp[j - 1] + 1, prev + cost);
      prev = temp;
    }
  }
  return dp[b.length];
}

function extractWords(norm: string): string[] {
  return norm.split(/[\s/+]+/).filter(w => w.length > 0);
}

function extractNumericTokens(text: string): string[] {
  return (text.match(/\d+(?:\.\d+)?(?:\/\d+)?(?:-\d+)?/g) || []).map(t => t.replace(/^0+(?=\d)/, ''));
}

function tokenMatches(rawKw: string, normText: string, words: string[], numTokens: string[], isArabicSource: boolean): boolean {
  const kw = isArabicSource ? normalizeArabic(rawKw) : normalizeEnglish(rawKw);
  if (!kw) return false;

  // Exact operator/numeric pattern (e.g., "0.70", "88-92", "200/100", "<0.70", ">60")
  if (/\d/.test(kw)) {
    const compactText = normText.replace(/\s+/g, '');
    const compactKw = kw.replace(/\s+/g, '').replace(/[<>=-]+/g, '');
    if (compactKw && (compactText.includes(compactKw) || numTokens.some(nt => nt === compactKw || nt.includes(compactKw)))) {
      return true;
    }
    const kwNums = extractNumericTokens(kw);
    if (kwNums.length > 0 && kwNums.every(n => numTokens.some(nt => nt === n || nt.includes(n)))) {
      return true;
    }
  }

  // Multi-word phrase check: direct substring OR every word fuzzy-matches
  if (kw.includes(' ')) {
    if (normText.includes(kw)) return true;
    const parts = extractWords(kw).filter(p => p.length >= 2);
    if (parts.length >= 2) {
      return parts.every(part =>
        words.some(w => {
          if (w === part) return true;
          if (part.length >= 4 && w.length >= 4) {
            const maxDist = part.length >= 7 ? 2 : 1;
            return levenshtein(w, part) <= maxDist;
          }
          return false;
        })
      );
    }
  }

  // Single short word / acronym (exact word or substring for length 2-3)
  if (kw.length <= 3) {
    return words.some(w => w === kw) || (kw.length === 3 && normText.includes(kw));
  }

  // Single word fuzzy match (typo-tolerant for mobile typing)
  if (normText.includes(kw)) return true;
  const maxDist = kw.length >= 7 ? 2 : 1;
  return words.some(w => {
    if (w === kw) return true;
    if (w.length < 3) return false;
    // Allow prefix stem match (e.g., "obstruct" -> "obstructive")
    if (kw.length >= 5 && w.length >= 5 && (w.startsWith(kw.slice(0, 5)) || kw.startsWith(w.slice(0, 5)))) {
      return true;
    }
    if (Math.abs(w.length - kw.length) > maxDist) return false;
    return levenshtein(w, kw) <= maxDist;
  });
}

function getArabicKeyWords(arText: string): string[] {
  const norm = normalizeArabic(arText);
  return norm
    .split(/\s+/)
    .filter(w => w.length >= 4 && !ARABIC_STOPWORDS.has(w) && /^[\u0600-\u06FF]+$/.test(w));
}

function evaluatePoint(point: StudyPoint, rawInput: string, index: number): PointGradeResult {
  const trimmed = (rawInput || '').trim();
  if (!trimmed) {
    return {
      index,
      point,
      status: 'missed',
      matchedTerms: [],
      missingHint: point.en,
    };
  }

  const normEn = normalizeEnglish(trimmed);
  const enWords = extractWords(normEn);
  const numTokens = extractNumericTokens(normEn);
  const normAr = normalizeArabic(trimmed);
  const arWords = extractWords(normAr);

  // Deduplicate matched English keywords
  const matched: string[] = [];
  for (const kw of point.keywords) {
    if (tokenMatches(kw, normEn, enWords, numTokens, false)) {
      if (!matched.includes(kw)) matched.push(kw);
    }
  }

  // Check core `must` tokens if defined
  const mustList = point.must || [];
  const mustHits = mustList.filter(m => tokenMatches(m, normEn, enWords, numTokens, false));

  // Fallback: check if user answered in Arabic matching key explanation words or phonetic cue core
  const cueArabicOnly = point.cue.replace(/\([^)]*\)/g, '').trim();
  const arCueHit =
    cueArabicOnly.length >= 3 &&
    extractWords(normalizeArabic(cueArabicOnly)).some(
      cw => cw.length >= 3 && tokenMatches(cw, normAr, arWords, numTokens, true)
    );
  const arMeaningHits = getArabicKeyWords(point.ar).filter(aw =>
    tokenMatches(aw, normAr, arWords, numTokens, true)
  );

  let status: PointGradeStatus = 'missed';

  if (mustList.length > 0) {
    if (mustHits.length === mustList.length && (matched.length >= 1 || mustHits.length >= 1)) {
      status = 'correct';
    } else if (mustHits.length > 0 || matched.length >= 1 || arMeaningHits.length >= 2) {
      status = 'partial';
    } else if (arCueHit && arMeaningHits.length >= 1) {
      status = 'partial';
    }
  } else {
    if (matched.length >= 2 || (matched.length === 1 && point.keywords.length <= 2)) {
      status = 'correct';
    } else if (matched.length === 1) {
      // Single strong long keyword (>=5 chars or numeric) counts as correct for compact atomic points
      const hit = matched[0];
      status = hit.length >= 5 || /\d/.test(hit) ? 'correct' : 'partial';
    } else if (arMeaningHits.length >= 2) {
      status = 'correct';
    } else if (arMeaningHits.length === 1 || arCueHit) {
      status = 'partial';
    }
  }

  if (arMeaningHits.length > 0 && matched.length === 0) {
    matched.push(...arMeaningHits.slice(0, 2));
  }

  return {
    index,
    point,
    status,
    matchedTerms: matched,
    missingHint: status === 'correct' ? '' : point.en,
  };
}

function finalizeGrade(results: PointGradeResult[]): FreeRecallGrade {
  const total = results.length || 1;
  const correctCount = results.filter(r => r.status === 'correct').length;
  const partialCount = results.filter(r => r.status === 'partial').length;
  const scorePct = Math.round(((correctCount + partialCount * 0.5) / total) * 100);
  return { results, correctCount, partialCount, total: results.length, scorePct };
}

export function gradeFreeRecall(userInput: string, points: StudyPoint[]): FreeRecallGrade {
  const results = points.map((pt, idx) => evaluatePoint(pt, userInput, idx));
  return finalizeGrade(results);
}

export function gradeCueByCue(answersByIndex: Record<number, string>, points: StudyPoint[]): FreeRecallGrade {
  const results = points.map((pt, idx) => evaluatePoint(pt, answersByIndex[idx] || '', idx));
  return finalizeGrade(results);
}

export function gradePhoneticStory(userStory: string, points: StudyPoint[]): StoryGrade {
  const normAr = normalizeArabic(userStory);
  const arWords = extractWords(normAr);
  const normEn = normalizeEnglish(userStory);
  const enWords = extractWords(normEn);
  const numTokens = extractNumericTokens(normEn);

  const matchedCues = points.map(pt => {
    const arPart = normalizeArabic(pt.cue.replace(/\([^)]*\)/g, ''));
    const arTokens = extractWords(arPart).filter(t => t.length >= 2);
    const arHit =
      arTokens.length > 0 &&
      arTokens.some(t => tokenMatches(t, normAr, arWords, numTokens, true));
    if (arHit) return true;

    // Also allow writing the English cue inside parentheses e.g. "(Noxious)"
    const enMatch = pt.cue.match(/\(([^)]+)\)/);
    if (enMatch) {
      const enCueTokens = extractWords(normalizeEnglish(enMatch[1])).filter(t => t.length >= 2);
      if (enCueTokens.some(t => tokenMatches(t, normEn, enWords, numTokens, false))) return true;
    }
    return false;
  });

  return {
    matchedCues,
    matchedCount: matchedCues.filter(Boolean).length,
    total: points.length,
  };
}
