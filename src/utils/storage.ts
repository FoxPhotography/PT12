export interface ExamProgressRecord {
  doneIds: Record<string, boolean>;
  mcqAnswers: Record<string, number>;
  matchingAnswers?: Record<string, Record<string, number>>;
  matchingChecked?: Record<string, boolean>;
  lastVisitedAt: number;
}

export interface GlobalProgressStore {
  lastRoute?: string;
  exams: Record<string, ExamProgressRecord>;
}

const V2_STORE_KEY = 'pthub:v2:progress';
const LEGACY_PATHO_KEY = 'pthub:patho:ch3_4:done';

export function readProgressStore(): GlobalProgressStore {
  try {
    const raw = localStorage.getItem(V2_STORE_KEY);
    const parsed: GlobalProgressStore = raw ? JSON.parse(raw) : { exams: {} };
    if (!parsed || typeof parsed !== 'object' || !parsed.exams) {
      return { exams: {} };
    }
    // Preserve previous progress from Pathology Quiz Ch 3 & 4 seamlessly
    const legacyRaw = localStorage.getItem(LEGACY_PATHO_KEY);
    if (legacyRaw && !parsed.exams['/year-3/pathology/quiz-ch3-4']) {
      try {
        const legacyDone = JSON.parse(legacyRaw) as Record<string, boolean>;
        parsed.exams['/year-3/pathology/quiz-ch3-4'] = {
          doneIds: legacyDone || {},
          mcqAnswers: {},
          lastVisitedAt: Date.now(),
        };
      } catch {
        // ignore invalid legacy JSON
      }
    }
    return parsed;
  } catch {
    return { exams: {} };
  }
}

export function writeProgressStore(store: GlobalProgressStore): void {
  try {
    localStorage.setItem(V2_STORE_KEY, JSON.stringify(store));
    const pathoRec = store.exams['/year-3/pathology/quiz-ch3-4'];
    if (pathoRec) {
      localStorage.setItem(LEGACY_PATHO_KEY, JSON.stringify(pathoRec.doneIds));
    }
  } catch {
    // ignore storage quota errors
  }
}

export function getExamProgress(route: string): ExamProgressRecord {
  const store = readProgressStore();
  return store.exams[route] || { doneIds: {}, mcqAnswers: {}, matchingAnswers: {}, matchingChecked: {}, lastVisitedAt: 0 };
}

export function saveExamProgress(route: string, rec: ExamProgressRecord, updateLastRoute = true): void {
  const store = readProgressStore();
  store.exams[route] = rec;
  if (updateLastRoute) {
    store.lastRoute = route;
  }
  writeProgressStore(store);
}

export function touchLastVisited(route: string): void {
  const store = readProgressStore();
  store.lastRoute = route;
  const existing = store.exams[route] || { doneIds: {}, mcqAnswers: {}, lastVisitedAt: Date.now() };
  existing.lastVisitedAt = Date.now();
  store.exams[route] = existing;
  writeProgressStore(store);
}
