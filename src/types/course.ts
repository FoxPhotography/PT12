export type ExamType = 'mid' | 'fin' | 'oral' | 'rev';

export type CourseTagTone = 'green' | 'hot' | 'amber' | 'muted' | 'neutral';

export interface ExamLinkMeta {
  /** URL route without .html, matching cleanUrls e.g. '/year-3/pathology/quiz-ch3-4' */
  route: string;
  /** Data file id inside /data/exams/<dataId>.json */
  dataId: string;
  type: ExamType;
  label: string;
  note: string;
  legacyHtmlPath?: string;
  /** Served as a standalone static HTML page (full-page navigation, not ExamPage JSON) */
  standalone?: boolean;
}

export interface CourseCatalogItem {
  id: string;
  year: 1 | 2 | 3 | 4 | 5;
  term: 1 | 2;
  name: string;
  shortTag?: string;
  exams: ExamLinkMeta[];
}

export interface YearCatalogMeta {
  n: 1 | 2 | 3 | 4 | 5;
  name: string;
  short: string;
  ghostWord: string;
}

export type SummaryContentNode =
  | { kind: 'html'; html: string }
  | { kind: 'callout'; label?: string; html: string }
  | {
      kind: 'compare';
      title?: string;
      headers: string[];
      rows: string[][];
    };

export interface SummaryCardData {
  id: string;
  title: string;
  badge?: string;
  tone?: CourseTagTone;
  nodes: SummaryContentNode[];
}

export interface McqQuestionData {
  id: string;
  num: number;
  text: string;
  options: string[];
  correctIndex?: number;
  badge?: 'dr' | 'imp' | 'tf' | 'high-yield';
  badgeLabel?: string;
  sourceLabel?: string;
  freq?: string;
  explanation?: string;
}

export interface McqGroupData {
  title: string;
  questions: McqQuestionData[];
}

export interface MatchingPairItem {
  id: string;
  num: number;
  prompt: string;
  correctOptionIndex: number;
  explanation?: string;
}

export interface MatchingBlockData {
  id: string;
  title?: string;
  startNum: number;
  endNum: number;
  badge?: 'dr' | 'imp' | 'high-yield';
  badgeLabel?: string;
  sourceLabel?: string;
  freq?: string;
  options: string[];
  pairs: MatchingPairItem[];
}

export interface WrittenQuestionData {
  id: string;
  num: number;
  question: string;
  badge?: string;
  sourceLabel?: string;
  freq?: string;
  isHot?: boolean;
  points: string[];
  hook?: string;
}

export interface OralQuestionData {
  id: string;
  num: string | number;
  question: string;
  answerHtml: string;
  isHot?: boolean;
  badges?: string[];
  freq?: string;
}

export interface OralTopicGroup {
  title: string;
  questions: OralQuestionData[];
}

export interface FlashcardItem {
  id: string;
  category?: string;
  front: string;
  backHtml: string;
  badge?: string;
}

export interface ExamTopicSection {
  id: string;
  label: string;
  shortLabel: string;
  icon: string;
  source?: string;
  summaryCards: SummaryCardData[];
  mcqGroups: McqGroupData[];
  matchingBlocks?: MatchingBlockData[];
  writtenQuestions: WrittenQuestionData[];
  oralGroups: OralTopicGroup[];
  flashcards: FlashcardItem[];
  simulatorEnabled?: boolean;
}

export interface ExamPagePayload {
  route: string;
  dataId: string;
  courseId: string;
  courseName: string;
  year: 1 | 2 | 3 | 4 | 5;
  term: 1 | 2;
  type: ExamType;
  title: string;
  badge: string;
  h1: string;
  subtitle: string;
  sourcePdf?: {
    href: string;
    label: string;
  };
  legacyStorageKeys?: string[];
  sections: ExamTopicSection[];
  /** Custom chooser links (e.g. electrotherapy/exams hub) */
  chooserLinks?: Array<{
    title: string;
    subtitle: string;
    route: string;
    badge?: string;
  }>;
  /** Structured clinical dashboard tabs (e.g. muscle-test MMT / Goniometry / Special Tests / Nerves) */
  clinicalTables?: Array<{
    id: string;
    label: string;
    headers: string[];
    rows: string[][];
  }>;
}

export interface SearchIndexItem {
  id: string;
  route: string;
  courseName: string;
  examLabel: string;
  year: number;
  sectionId?: string;
  sectionLabel?: string;
  kind: 'exam' | 'question' | 'matching' | 'written' | 'oral' | 'summary';
  title: string;
  snippet: string;
}
