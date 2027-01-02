import { useEffect, useMemo, useRef, useState } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import {
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  Play,
  Pause,
  RotateCcw,
  Shuffle,
  Eye,
  EyeOff,
  CheckCircle2,
  AlertCircle,
  XCircle,
  Layers,
  PenLine,
  List,
  Footprints,
  Stethoscope,
  Lightbulb,
} from 'lucide-react';
import BorderGlow from '../rb/BorderGlow';
import BlurText from '../rb/BlurText';
import GlareHover from '../rb/GlareHover';
import { SegmentedControl, CheckboxDoneChip } from '../db/MotionPrimitives';
import {
  gradeFreeRecall,
  gradeCueByCue,
  gradePhoneticStory,
  type StudyPoint,
  type FreeRecallGrade,
  type StoryGrade,
} from '../../utils/cvpGrader';

export interface StudioQuestion {
  id: string;
  q: string;
  q_ar: string;
  ref: string;
  story_hook: string;
  points: StudyPoint[];
  mnemonics: { label?: string; phrase: string; items: { ar: string; en: string }[] }[];
  ans_html: string;
  table_html?: string;
}

export interface StudioCase {
  id: string;
  rank: number;
  part: 'lung' | 'cardiac';
  orig_label: string;
  tier: 'top4' | 'backup4' | 'rest8';
  tier_label: string;
  overlap_note: string;
  title: string;
  badge: string;
  vignette: string;
  vignette_ar: string;
  questions: StudioQuestion[];
}

interface TableData {
  headers: string[];
  rows: string[][];
}

interface Props {
  cases: StudioCase[];
  cardiacPhasesTable: TableData;
  ecgSummaryTable: TableData;
  mastered: Record<string, 1>;
  onToggleMastered: (qid: string) => void;
  onMarkMastered?: (qid: string) => void;
  searchQuery: string;
}

type TierFilter = 'all' | 'top4' | 'backup4' | 'rest8' | 'lung' | 'cardiac' | 'unsaved';
type StudyMode = 'step' | 'cards' | 'write' | 'list';

function tierPillClass(tier: StudioCase['tier']) {
  if (tier === 'top4') return 'cvpr-pill-hot';
  if (tier === 'backup4') return 'cvpr-pill-amber';
  return 'cvpr-pill-muted';
}

function renderCue(text: string) {
  // Isolate parenthetical English/numeric expressions and comparison operators so `<0.70` never flips to `>0.70` in RTL
  const parts = text.split(/(\([^)]+\)|[<>≤≥][^\s،←]+)/g);
  return parts.map((seg, i) =>
    i % 2 === 1 ? (
      <bdi key={i} dir="ltr" style={{ unicodeBidi: 'isolate' }}>
        {seg}
      </bdi>
    ) : (
      <span key={i}>{seg}</span>
    )
  );
}

export default function CvpMemorizeStudio({
  cases,
  cardiacPhasesTable,
  ecgSummaryTable,
  mastered,
  onToggleMastered,
  onMarkMastered,
  searchQuery,
}: Props) {
  const [tierFilter, setTierFilter] = useState<TierFilter>('all');
  const [studyMode, setStudyMode] = useState<StudyMode>('step');
  const [activeCaseId, setActiveCaseId] = useState<string>(cases[0]?.id || 'lung_1');
  const [activeQIdx, setActiveQIdx] = useState(0);
  const [vignetteOpen, setVignetteOpen] = useState(true);
  const [cheatOpen, setCheatOpen] = useState(false);

  // Step-by-step animated learning state
  const [stepLimit, setStepLimit] = useState<number>(99);
  const [autoPlay, setAutoPlay] = useState(false);
  const [activeCueIdx, setActiveCueIdx] = useState<number | null>(null);
  const ptRefs = useRef<Record<number, HTMLDivElement | null>>({});

  // 3D Flip Cards state
  const [showCardHints, setShowCardHints] = useState(true);
  const [cardSubMode, setCardSubMode] = useState<'points' | 'full'>('points');
  const [flippedPts, setFlippedPts] = useState<Record<number, boolean>>({});
  const [fullFlipped, setFullFlipped] = useState(false);

  // Write & Grade state
  const [writeSub, setWriteSub] = useState<'free' | 'cues'>('free');
  const [storyWarmupOpen, setStoryWarmupOpen] = useState(false);
  const [storyText, setStoryText] = useState('');
  const [storyGrade, setStoryGrade] = useState<StoryGrade | null>(null);
  const [freeText, setFreeText] = useState('');
  const [cueInputs, setCueInputs] = useState<Record<number, string>>({});
  const [shuffleCues, setShuffleCues] = useState(false);
  const [cueOrder, setCueOrder] = useState<number[]>([]);
  const [showFirstLetter, setShowFirstLetter] = useState(false);
  const [gradeResult, setGradeResult] = useState<FreeRecallGrade | null>(null);
  const [retryIndices, setRetryIndices] = useState<number[] | null>(null);

  const qLower = searchQuery.trim().toLowerCase();

  const totalQs = useMemo(() => cases.reduce((s, c) => s + c.questions.length, 0), [cases]);
  const doneQs = useMemo(
    () => cases.reduce((s, c) => s + c.questions.filter(q => mastered[q.id]).length, 0),
    [cases, mastered]
  );

  const filteredCases = useMemo(() => {
    return cases.filter(c => {
      if (tierFilter === 'top4' && c.tier !== 'top4') return false;
      if (tierFilter === 'backup4' && c.tier !== 'backup4') return false;
      if (tierFilter === 'rest8' && c.tier !== 'rest8') return false;
      if (tierFilter === 'lung' && c.part !== 'lung') return false;
      if (tierFilter === 'cardiac' && c.part !== 'cardiac') return false;
      if (tierFilter === 'unsaved' && c.questions.every(q => mastered[q.id])) return false;
      if (!qLower) return true;
      const blob = [
        c.orig_label,
        c.title,
        c.overlap_note,
        c.vignette,
        c.vignette_ar,
        ...c.questions.map(q =>
          [
            q.q,
            q.q_ar,
            q.ref,
            q.story_hook,
            q.ans_html,
            ...q.points.map(p => `${p.cue} ${p.en} ${p.ar}`),
          ].join(' ')
        ),
      ]
        .join(' ')
        .toLowerCase();
      return blob.includes(qLower);
    });
  }, [cases, tierFilter, mastered, qLower]);

  // Keep active case valid inside filteredCases
  const activeCase = useMemo(() => {
    return filteredCases.find(c => c.id === activeCaseId) || filteredCases[0] || null;
  }, [filteredCases, activeCaseId]);

  const safeQIdx = activeCase ? Math.min(activeQIdx, Math.max(0, activeCase.questions.length - 1)) : 0;
  const activeQ = activeCase ? activeCase.questions[safeQIdx] : null;
  const points = activeQ?.points || [];

  // Reset per-question interactive state cleanly when switching questions
  useEffect(() => {
    setAutoPlay(false);
    setStepLimit(99);
    setActiveCueIdx(null);
    setFlippedPts({});
    setFullFlipped(false);
    setStoryText('');
    setStoryGrade(null);
    setFreeText('');
    setCueInputs({});
    setGradeResult(null);
    setRetryIndices(null);
    setCueOrder(points.map((_, i) => i));
    setShuffleCues(false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeCase?.id, safeQIdx]);

  // Auto-Step timed reveal engine
  useEffect(() => {
    if (!autoPlay || !activeQ) return;
    const total = activeQ.points.length;
    if (stepLimit >= total) {
      setAutoPlay(false);
      return;
    }
    const id = window.setTimeout(() => {
      const next = stepLimit + 1;
      setStepLimit(next);
      setActiveCueIdx(next - 1);
    }, 2200);
    return () => window.clearTimeout(id);
  }, [autoPlay, stepLimit, activeQ]);

  const selectCase = (id: string) => {
    setActiveCaseId(id);
    setActiveQIdx(0);
  };

  const goPrevQ = () => {
    if (!activeCase) return;
    if (safeQIdx > 0) {
      setActiveQIdx(safeQIdx - 1);
      return;
    }
    const ci = filteredCases.findIndex(c => c.id === activeCase.id);
    if (ci > 0) {
      const prevC = filteredCases[ci - 1];
      setActiveCaseId(prevC.id);
      setActiveQIdx(prevC.questions.length - 1);
    }
  };

  const goNextQ = () => {
    if (!activeCase) return;
    if (safeQIdx < activeCase.questions.length - 1) {
      setActiveQIdx(safeQIdx + 1);
      return;
    }
    const ci = filteredCases.findIndex(c => c.id === activeCase.id);
    if (ci >= 0 && ci < filteredCases.length - 1) {
      const nextC = filteredCases[ci + 1];
      setActiveCaseId(nextC.id);
      setActiveQIdx(0);
    }
  };

  const handleCueClick = (idx: number) => {
    setActiveCueIdx(idx);
    if (studyMode === 'step' && stepLimit <= idx) {
      setStepLimit(idx + 1);
    }
    window.setTimeout(() => {
      ptRefs.current[idx]?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 80);
  };

  const startStepByStep = () => {
    setAutoPlay(false);
    setStepLimit(1);
    setActiveCueIdx(0);
  };

  const toggleAutoPlay = () => {
    if (autoPlay) {
      setAutoPlay(false);
      return;
    }
    if (stepLimit >= points.length) {
      setStepLimit(1);
      setActiveCueIdx(0);
    }
    setAutoPlay(true);
  };

  const handleToggleShuffleCues = () => {
    if (!shuffleCues) {
      const arr = [...(retryIndices ?? points.map((_, i) => i))];
      for (let i = arr.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [arr[i], arr[j]] = [arr[j], arr[i]];
      }
      setCueOrder(arr);
      setShuffleCues(true);
    } else {
      setCueOrder(retryIndices ?? points.map((_, i) => i));
      setShuffleCues(false);
    }
  };

  const handleGradeNow = () => {
    if (!activeQ) return;
    const activeIndices = retryIndices ?? points.map((_, i) => i);
    const subsetPts = activeIndices.map(i => points[i]);

    let result: FreeRecallGrade;
    if (writeSub === 'free') {
      result = gradeFreeRecall(freeText, subsetPts);
    } else {
      const mapped: Record<number, string> = {};
      activeIndices.forEach((origIdx, pos) => {
        mapped[pos] = cueInputs[origIdx] || '';
      });
      result = gradeCueByCue(mapped, subsetPts);
    }

    // Re-index results back to original point indices for display
    const fixedResults = result.results.map((r, pos) => ({
      ...r,
      index: activeIndices[pos],
    }));
    const finalGrade: FreeRecallGrade = { ...result, results: fixedResults };
    setGradeResult(finalGrade);

    if (storyText.trim()) {
      setStoryGrade(gradePhoneticStory(storyText, points));
    }
    if (!retryIndices && finalGrade.scorePct >= 85 && onMarkMastered) {
      onMarkMastered(activeQ.id);
    }
  };

  const handleRetryMissed = () => {
    if (!gradeResult) return;
    const missedIdx = gradeResult.results
      .filter(r => r.status !== 'correct')
      .map(r => r.index);
    if (!missedIdx.length) return;
    setRetryIndices(missedIdx);
    setCueOrder(missedIdx);
    setShuffleCues(false);
    setFreeText('');
    setCueInputs({});
    setGradeResult(null);
  };

  const handleResetWrite = () => {
    setRetryIndices(null);
    setCueOrder(points.map((_, i) => i));
    setShuffleCues(false);
    setFreeText('');
    setCueInputs({});
    setStoryText('');
    setStoryGrade(null);
    setGradeResult(null);
  };

  const activeIndicesForWrite = retryIndices ?? (cueOrder.length ? cueOrder : points.map((_, i) => i));
  const pctDone = totalQs ? Math.round((doneQs / totalQs) * 100) : 0;

  return (
    <div className="cvps-root">
      {/* Progress Bar */}
      <div className="cvpr-prog-wrap">
        <span style={{ whiteSpace: 'nowrap' }}>
          حفظت <span className="cvpr-en">{doneQs} / {totalQs}</span> سؤال في الـ 16 Cases
        </span>
        <div className="cvpr-prog-track">
          <div className="cvpr-prog-fill" style={{ width: `${pctDone}%` }} />
        </div>
        <span className="cvpr-en" style={{ color: 'var(--green)' }}>
          {pctDone}%
        </span>
      </div>

      {/* Tier Filter Pills */}
      <div className="cvpr-subbar">
        {[
          { id: 'all', label: 'الكل (16)' },
          { id: 'top4', label: 'الأولوية القصوى — للتقفيل (4)' },
          { id: 'backup4', label: 'خطة تانية (4)' },
          { id: 'rest8', label: 'باقي الملف (8)' },
          { id: 'lung', label: 'Part I: Lung (10)' },
          { id: 'cardiac', label: 'Part II: Cardiac (6)' },
          { id: 'unsaved', label: 'لسه ما اتحفظش' },
        ].map(f => (
          <button
            key={f.id}
            type="button"
            className={`cvpr-subpill${tierFilter === f.id ? ' is-active' : ''}`}
            onClick={() => {
              setTierFilter(f.id as TierFilter);
              setActiveQIdx(0);
            }}
          >
            {f.label}
          </button>
        ))}
      </div>

      {/* Collapsible Master Cardiac Tables */}
      <div className="cvpr-panel" style={{ gap: 8 }}>
        <button
          type="button"
          className="cvpr-alert-toggle"
          onClick={() => setCheatOpen(o => !o)}
          aria-expanded={cheatOpen}
        >
          <span style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
            <Stethoscope size={15} color="#c2d09f" />
            <span>جدول د. لبيب الجامع: الـ 4 Phases + الـ ECG (يحل Cardiac 1–4 في 5 دقايق)</span>
          </span>
          <ChevronDown
            size={16}
            style={{
              transform: cheatOpen ? 'rotate(180deg)' : 'rotate(0)',
              transition: 'transform 0.2s ease',
            }}
          />
        </button>
        <AnimatePresence initial={false}>
          {cheatOpen && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              exit={{ opacity: 0, height: 0 }}
              transition={{ duration: 0.2 }}
              style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column', gap: 10 }}
            >
              <div className="cvpr-tbl-wrap">
                <table className="cvpr-table">
                  <thead>
                    <tr>
                      {cardiacPhasesTable.headers.map((h, i) => (
                        <th key={i}>{h}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {cardiacPhasesTable.rows.map((row, ri) => (
                      <tr key={ri}>
                        {row.map((cell, ci) => (
                          <td
                            key={ci}
                            style={ci === 0 ? { fontWeight: 700, color: 'var(--beige)' } : undefined}
                          >
                            {cell}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div className="cvpr-tbl-wrap">
                <table className="cvpr-table">
                  <thead>
                    <tr>
                      {ecgSummaryTable.headers.map((h, i) => (
                        <th key={i}>{h}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {ecgSummaryTable.rows.map((row, ri) => (
                      <tr key={ri}>
                        {row.map((cell, ci) => (
                          <td
                            key={ci}
                            style={ci === 0 ? { fontWeight: 700, color: 'var(--beige)' } : undefined}
                          >
                            {cell}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div className="cvpr-tip">
                <b>معادلات النبض السريعة:</b>{' '}
                <span className="cvpr-en">
                  Phase I/II = RHR + 20 · Phase III = 60–70% × (220 − age) · Phase IV = RHR + (0.70–0.85) × (MHR − RHR)
                </span>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Mode Switcher */}
      <div className="cvps-mode-bar">
        <SegmentedControl
          layoutId="cvpsStudyMode"
          value={studyMode}
          onChange={v => setStudyMode(v as StudyMode)}
          options={[
            { id: 'step', label: 'خطوة بخطوة' },
            { id: 'cards', label: 'كاردات 3D' },
            { id: 'write', label: 'سمّع بالكتابة' },
            { id: 'list', label: 'عرض الكل' },
          ]}
        />
      </div>

      {filteredCases.length === 0 ? (
        <div className="cvpr-empty">مفيش Cases مطابقة للفلتر أو البحث ده.</div>
      ) : studyMode === 'list' ? (
        /* ================= MODE 4: QUICK LIST (ALL CASES) ================= */
        <div className="cvpr-list">
          {filteredCases.map(cs => {
            const doneInCase = cs.questions.filter(q => mastered[q.id]).length;
            return (
              <div key={cs.id} className="cvpr-case-box">
                <div className="cvpr-card-head">
                  <div className="cvpr-badges">
                    <span className="cvpr-num">#{cs.rank}</span>
                    <span className={`cvpr-pill ${tierPillClass(cs.tier)}`}>{cs.tier_label}</span>
                    <span className="cvpr-pill cvpr-pill-green">{cs.orig_label}</span>
                    <span className="cvpr-pill cvpr-pill-muted">
                      {doneInCase}/{cs.questions.length}
                    </span>
                  </div>
                  <button
                    type="button"
                    className="cvpr-subpill"
                    onClick={() => {
                      setActiveCaseId(cs.id);
                      setActiveQIdx(0);
                      setStudyMode('write');
                    }}
                  >
                    <PenLine size={12} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                    سمّع الحالة دي
                  </button>
                </div>

                <b className="cvpr-q-en" style={{ color: 'var(--beige)', fontSize: 14.5 }}>
                  {cs.title}
                </b>
                <div className="cvpr-overlap-note">{cs.overlap_note}</div>
                <div className="cvpr-case-vignette">{cs.vignette}</div>
                <div className="cvps-vig-ar">{cs.vignette_ar}</div>

                {cs.questions.map(q => {
                  const isDone = !!mastered[q.id];
                  return (
                    <div key={q.id} className={`cvpr-card${isDone ? ' is-done' : ''}`}>
                      <div className="cvpr-card-head">
                        <span className="cvpr-pill cvpr-pill-muted">{q.ref}</span>
                        <CheckboxDoneChip
                          checked={isDone}
                          labelChecked="حفظته"
                          labelUnchecked="حفظته"
                          onToggle={() => onToggleMastered(q.id)}
                        />
                      </div>
                      <p className="cvpr-q-en">{q.q}</p>
                      <div className="cvps-q-ar">{q.q_ar}</div>
                      <div className="cvps-story-box">
                        <div className="cvps-story-head">
                          <span className="cvps-story-tag">الرابط الصوتي</span>
                          <span className="cvps-story-phrase">{renderCue(q.story_hook)}</span>
                        </div>
                      </div>
                      {q.table_html && (
                        <div
                          className="cvpr-body"
                          dangerouslySetInnerHTML={{ __html: q.table_html }}
                        />
                      )}
                      <div className="cvps-pts-grid">
                        {q.points.map((pt, pi) => (
                          <div key={pi} className="cvps-pt-card">
                            <div className="cvps-pt-top">
                              <span className="cvps-pt-idx">{pi + 1}</span>
                              <span className="cvps-pt-cue">{renderCue(pt.cue)}</span>
                            </div>
                            <div className="cvps-pt-en">{pt.en}</div>
                            <div className="cvps-pt-ar">{pt.ar}</div>
                          </div>
                        ))}
                      </div>
                    </div>
                  );
                })}
              </div>
            );
          })}
        </div>
      ) : (
        /* ================= STUDIO 2-COLUMN (DESKTOP) / STRIP + STAGE (MOBILE) ================= */
        <div className="cvps-layout">
          {/* Case Selector Sidebar (Desktop) / Horizontal Pill Strip (Mobile) */}
          <aside className="cvps-sidebar" aria-label="اختيار الحالة">
            <div className="cvps-sidebar-title">الحالات المتاحة ({filteredCases.length})</div>
            <div className="cvps-case-strip">
              {filteredCases.map(cs => {
                const isActive = activeCase?.id === cs.id;
                const dCount = cs.questions.filter(q => mastered[q.id]).length;
                const pct = cs.questions.length ? Math.round((dCount / cs.questions.length) * 100) : 0;
                return (
                  <button
                    key={cs.id}
                    type="button"
                    className={`cvps-case-item${isActive ? ' is-active' : ''}`}
                    onClick={() => selectCase(cs.id)}
                  >
                    <div className="cvps-case-item-top">
                      <span className="cvpr-num">#{cs.rank}</span>
                      <span className={`cvpr-pill ${tierPillClass(cs.tier)}`}>
                        {cs.orig_label}
                      </span>
                      <span className="cvps-case-prog-txt">
                        {dCount}/{cs.questions.length}
                      </span>
                    </div>
                    <div className="cvps-case-item-title">{cs.title.replace(/^[^—]+—\s*/, '')}</div>
                    <div className="cvps-mini-bar">
                      <div className="cvps-mini-bar-fill" style={{ width: `${pct}%` }} />
                    </div>
                  </button>
                );
              })}
            </div>
          </aside>

          {/* Main Active Memorization Stage */}
          {activeCase && activeQ && (
            <div className="cvps-stage-wrap">
              <BorderGlow
                className="cvps-stage-glow"
                colors={['#8a2a1f', '#e8b878', '#c2d09f']}
                backgroundColor="#262721"
                borderRadius={20}
                glowRadius={28}
                glowIntensity={0.55}
                fillOpacity={0.18}
                animated
              >
                <div className="cvps-stage">
                  {/* Case Header + Collapsible Bilingual Vignette */}
                  <div className="cvps-stage-head">
                    <div className="cvpr-badges">
                      <span className="cvpr-num">#{activeCase.rank}</span>
                      <span className={`cvpr-pill ${tierPillClass(activeCase.tier)}`}>
                        {activeCase.tier_label}
                      </span>
                      <span className="cvpr-pill cvpr-pill-green">{activeCase.orig_label}</span>
                    </div>
                    <button
                      type="button"
                      className="cvpr-subpill"
                      onClick={() => setVignetteOpen(o => !o)}
                    >
                      {vignetteOpen ? 'اخفِ نص الحالة' : 'اقرأ نص الحالة'}
                    </button>
                  </div>

                  <div className="cvps-case-title">{activeCase.title}</div>

                  <AnimatePresence initial={false}>
                    {vignetteOpen && (
                      <motion.div
                        initial={{ opacity: 0, height: 0 }}
                        animate={{ opacity: 1, height: 'auto' }}
                        exit={{ opacity: 0, height: 0 }}
                        transition={{ duration: 0.2 }}
                        style={{ overflow: 'hidden', display: 'flex', flexDirection: 'column', gap: 6 }}
                      >
                        <div className="cvpr-overlap-note">{activeCase.overlap_note}</div>
                        <div className="cvpr-case-vignette">{activeCase.vignette}</div>
                        <div className="cvps-vig-ar">{activeCase.vignette_ar}</div>
                      </motion.div>
                    )}
                  </AnimatePresence>

                  {/* Question Pills Strip inside active case */}
                  <div className="cvps-q-strip">
                    {activeCase.questions.map((q, qi) => {
                      const done = !!mastered[q.id];
                      const active = qi === safeQIdx;
                      return (
                        <button
                          key={q.id}
                          type="button"
                          className={`cvps-q-pill${active ? ' is-active' : ''}${done ? ' is-done' : ''}`}
                          onClick={() => setActiveQIdx(qi)}
                        >
                          <span>{done ? '✓ ' : ''}Q{qi + 1}</span>
                        </button>
                      );
                    })}
                    <div style={{ marginRight: 'auto' }}>
                      <CheckboxDoneChip
                        checked={!!mastered[activeQ.id]}
                        labelChecked="حفظته صم"
                        labelUnchecked="علّم إنه اتحفظ"
                        onToggle={() => onToggleMastered(activeQ.id)}
                      />
                    </div>
                  </div>

                  {/* Animated Question Stage */}
                  <AnimatePresence mode="wait">
                    <motion.div
                      key={`${activeCase.id}_${activeQ.id}_${studyMode}`}
                      initial={{ opacity: 0, y: 12 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, y: -10 }}
                      transition={{ duration: 0.24, ease: [0.22, 1, 0.36, 1] }}
                      className="cvps-q-stage"
                    >
                      <div className="cvpr-badges">
                        <span className="cvpr-pill cvpr-pill-amber">{activeQ.ref}</span>
                        <span className="cvpr-pill cvpr-pill-muted">
                          {points.length} {points.length === 1 ? 'نقطة' : 'نقط'}
                        </span>
                      </div>

                      <h3 className="cvps-q-en">
                        <BlurText
                          key={activeQ.id}
                          text={activeQ.q}
                          trigger="load"
                          animateBy="words"
                          delay={18}
                          stepDuration={0.18}
                          distance={10}
                          blur={4}
                        />
                      </h3>
                      <div className="cvps-q-ar">{activeQ.q_ar}</div>

                      {/* ---------- SUB-STAGE A: STEP-BY-STEP ANIMATED ---------- */}
                      {studyMode === 'step' && (
                        <div className="cvps-mode-body">
                          {/* Phonetic Story Bar with clickable Cue Chips */}
                          <div className="cvps-story-box">
                            <div className="cvps-story-head">
                              <span className="cvps-story-tag">
                                <Lightbulb size={12} style={{ verticalAlign: '-2px', marginLeft: 3 }} />
                                الرابط الصوتي
                              </span>
                              <span className="cvps-story-phrase">{renderCue(activeQ.story_hook)}</span>
                            </div>
                            <div className="cvps-cue-strip">
                              {points.map((pt, idx) => (
                                <button
                                  key={idx}
                                  type="button"
                                  className={`cvps-cue-pill${activeCueIdx === idx ? ' is-active' : ''}`}
                                  onClick={() => handleCueClick(idx)}
                                >
                                  <span className="cvps-cue-num">{idx + 1}</span>
                                  <span>{renderCue(pt.cue)}</span>
                                </button>
                              ))}
                            </div>
                          </div>

                          {/* Animation Playback Controls */}
                          <div className="cvps-step-controls">
                            <button
                              type="button"
                              className="cvpr-subpill"
                              onClick={startStepByStep}
                            >
                              <Footprints size={13} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                              ابدأ خطوة بخطوة (1→{points.length})
                            </button>
                            <button
                              type="button"
                              className={`cvpr-subpill${autoPlay ? ' is-active' : ''}`}
                              onClick={toggleAutoPlay}
                            >
                              {autoPlay ? (
                                <>
                                  <Pause size={13} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                                  إيقاف
                                </>
                              ) : (
                                <>
                                  <Play size={13} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                                  تشغيل تلقائي
                                </>
                              )}
                            </button>
                            {stepLimit < points.length && (
                              <button
                                type="button"
                                className="cvpr-subpill is-active"
                                onClick={() => {
                                  const next = Math.min(points.length, stepLimit + 1);
                                  setStepLimit(next);
                                  setActiveCueIdx(next - 1);
                                }}
                              >
                                اكشف النقطة التالية ({Math.min(points.length, stepLimit + 1)}/{points.length}) ↓
                              </button>
                            )}
                            {stepLimit < points.length && (
                              <button
                                type="button"
                                className="cvpr-subpill"
                                onClick={() => {
                                  setAutoPlay(false);
                                  setStepLimit(99);
                                }}
                              >
                                اكشف الكل
                              </button>
                            )}
                          </div>

                          {activeQ.table_html && (
                            <div
                              className="cvpr-body"
                              dangerouslySetInnerHTML={{ __html: activeQ.table_html }}
                            />
                          )}

                          {/* Atomic Bilingual Point Cards */}
                          <div className="cvps-pts-grid">
                            {points.slice(0, stepLimit).map((pt, idx) => (
                              <motion.div
                                key={`${activeQ.id}_pt_${idx}`}
                                ref={el => {
                                  ptRefs.current[idx] = el;
                                }}
                                initial={{ opacity: 0, y: 14, scale: 0.97 }}
                                animate={{
                                  opacity: 1,
                                  y: 0,
                                  scale: activeCueIdx === idx ? 1.015 : 1,
                                }}
                                transition={{
                                  duration: 0.28,
                                  delay: stepLimit >= 99 ? idx * 0.055 : 0,
                                  ease: [0.22, 1, 0.36, 1],
                                }}
                                className={`cvps-pt-card${activeCueIdx === idx ? ' is-highlight' : ''}`}
                                onClick={() => setActiveCueIdx(idx)}
                              >
                                <div className="cvps-pt-top">
                                  <span className="cvps-pt-idx">{idx + 1}</span>
                                  <span className="cvps-pt-cue">{renderCue(pt.cue)}</span>
                                </div>
                                <div className="cvps-pt-en">{pt.en}</div>
                                <div className="cvps-pt-ar">{pt.ar}</div>
                              </motion.div>
                            ))}
                          </div>
                        </div>
                      )}

                      {/* ---------- SUB-STAGE B: 3D FLIP CARDS ---------- */}
                      {studyMode === 'cards' && (
                        <div className="cvps-mode-body">
                          <div className="cvps-step-controls">
                            <SegmentedControl
                              layoutId="cvpsCardSub"
                              subtle
                              value={cardSubMode}
                              onChange={v => setCardSubMode(v as 'points' | 'full')}
                              options={[
                                { id: 'points', label: `كروت النقط (${points.length})` },
                                { id: 'full', label: 'كارت السؤال كامل' },
                              ]}
                            />
                            <button
                              type="button"
                              className={`cvpr-subpill${showCardHints ? ' is-active' : ''}`}
                              onClick={() => setShowCardHints(h => !h)}
                            >
                              {showCardHints ? (
                                <>
                                  <Eye size={13} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                                  الرابط الصوتي ظاهر
                                </>
                              ) : (
                                <>
                                  <EyeOff size={13} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                                  الرابط الصوتي مخفي
                                </>
                              )}
                            </button>
                            <button
                              type="button"
                              className="cvpr-subpill"
                              onClick={() => {
                                setFlippedPts({});
                                setFullFlipped(false);
                              }}
                            >
                              اقلب الكل للوش
                            </button>
                          </div>

                          {cardSubMode === 'full' ? (
                            <GlareHover
                              mode="click"
                              glareColor="#f6d59f"
                              glareOpacity={0.22}
                              borderRadius="18px"
                              className="cvps-flip-glare"
                            >
                              <div
                                className="cvps-flip-scene cvps-flip-full"
                                role="button"
                                tabIndex={0}
                                onClick={() => setFullFlipped(f => !f)}
                                onKeyDown={e => {
                                  if (e.key === 'Enter' || e.key === ' ') {
                                    e.preventDefault();
                                    setFullFlipped(f => !f);
                                  }
                                }}
                              >
                                <div className={`cvps-flip-inner${fullFlipped ? ' is-flipped' : ''}`}>
                                  <div className="cvps-flip-front">
                                    <span className="cvpr-pill cvpr-pill-amber">الوش · اضغط لتكشف الإجابة ↻</span>
                                    <div className="cvps-flip-q-en">{activeQ.q}</div>
                                    <div className="cvps-flip-q-ar">{activeQ.q_ar}</div>
                                    {showCardHints && (
                                      <div className="cvps-story-box" style={{ width: '100%' }}>
                                        <span className="cvps-story-tag">الرابط الصوتي</span>
                                        <div className="cvps-story-phrase">{renderCue(activeQ.story_hook)}</div>
                                      </div>
                                    )}
                                  </div>
                                  <div className="cvps-flip-back">
                                    <span className="cvpr-pill cvpr-pill-green">الضهر · الإجابة النموذجية</span>
                                    {activeQ.table_html && (
                                      <div
                                        className="cvpr-body"
                                        style={{ width: '100%' }}
                                        dangerouslySetInnerHTML={{ __html: activeQ.table_html }}
                                      />
                                    )}
                                    <div className="cvps-pts-grid" style={{ width: '100%' }}>
                                      {points.map((pt, idx) => (
                                        <div key={idx} className="cvps-pt-card" style={{ padding: '8px 10px' }}>
                                          <div className="cvps-pt-top">
                                            <span className="cvps-pt-idx">{idx + 1}</span>
                                            <span className="cvps-pt-cue">{renderCue(pt.cue)}</span>
                                          </div>
                                          <div className="cvps-pt-en">{pt.en}</div>
                                          <div className="cvps-pt-ar">{pt.ar}</div>
                                        </div>
                                      ))}
                                    </div>
                                  </div>
                                </div>
                              </div>
                            </GlareHover>
                          ) : (
                            <div className="cvps-flip-grid">
                              {points.map((pt, idx) => {
                                const isFlip = !!flippedPts[idx];
                                return (
                                  <GlareHover
                                    key={`${activeQ.id}_fc_${idx}`}
                                    mode="click"
                                    glareColor="#f6d59f"
                                    glareOpacity={0.2}
                                    borderRadius="16px"
                                    className="cvps-flip-glare"
                                  >
                                    <div
                                      className="cvps-flip-scene"
                                      role="button"
                                      tabIndex={0}
                                      onClick={() =>
                                        setFlippedPts(p => ({ ...p, [idx]: !p[idx] }))
                                      }
                                      onKeyDown={e => {
                                        if (e.key === 'Enter' || e.key === ' ') {
                                          e.preventDefault();
                                          setFlippedPts(p => ({ ...p, [idx]: !p[idx] }));
                                        }
                                      }}
                                    >
                                      <div className={`cvps-flip-inner${isFlip ? ' is-flipped' : ''}`}>
                                        <div className="cvps-flip-front">
                                          <div className="cvps-pt-top" style={{ width: '100%', justifyContent: 'space-between' }}>
                                            <span className="cvps-pt-idx">{idx + 1}</span>
                                            <span className="cvpr-pill cvpr-pill-amber">
                                              اضغط ↻
                                            </span>
                                          </div>
                                          {showCardHints ? (
                                            <div className="cvps-flip-cue-big">{renderCue(pt.cue)}</div>
                                          ) : (
                                            <div className="cvps-flip-cue-big" style={{ color: 'var(--muted)' }}>
                                              نقطة #{idx + 1} — فاكرها؟
                                            </div>
                                          )}
                                          <div className="cvps-pt-ar" style={{ textAlign: 'center' }}>
                                            {pt.ar}
                                          </div>
                                        </div>
                                        <div className="cvps-flip-back">
                                          <div className="cvps-pt-top" style={{ width: '100%', justifyContent: 'space-between' }}>
                                            <span className="cvps-pt-cue">{renderCue(pt.cue)}</span>
                                            <span className="cvpr-pill cvpr-pill-green">EN</span>
                                          </div>
                                          <div className="cvps-flip-en-big">{pt.en}</div>
                                          <div className="cvps-pt-ar" style={{ textAlign: 'center' }}>
                                            {pt.ar}
                                          </div>
                                        </div>
                                      </div>
                                    </div>
                                  </GlareHover>
                                );
                              })}
                            </div>
                          )}
                        </div>
                      )}

                      {/* ---------- SUB-STAGE C: WRITE & AUTO-GRADE ---------- */}
                      {studyMode === 'write' && (
                        <div className="cvps-mode-body">
                          <div className="cvps-step-controls">
                            <SegmentedControl
                              layoutId="cvpsWriteSub"
                              subtle
                              value={writeSub}
                              onChange={v => {
                                setWriteSub(v as 'free' | 'cues');
                                setGradeResult(null);
                              }}
                              options={[
                                { id: 'free', label: 'سمّع حر (بأي ترتيب)' },
                                { id: 'cues', label: 'نقطة بنقطة بالرابط الصوتي' },
                              ]}
                            />
                            <button
                              type="button"
                              className={`cvpr-subpill${storyWarmupOpen ? ' is-active' : ''}`}
                              onClick={() => setStoryWarmupOpen(o => !o)}
                            >
                              {storyWarmupOpen ? 'إخفاء خطوة الرابط الصوتي' : '+ اكتب الرابط الصوتي الأول'}
                            </button>
                            {writeSub === 'cues' && (
                              <>
                                <button
                                  type="button"
                                  className={`cvpr-subpill${shuffleCues ? ' is-active' : ''}`}
                                  onClick={handleToggleShuffleCues}
                                >
                                  <Shuffle size={12} style={{ verticalAlign: '-2px', marginLeft: 4 }} />
                                  خلط الروابط
                                </button>
                                <button
                                  type="button"
                                  className={`cvpr-subpill${showFirstLetter ? ' is-active' : ''}`}
                                  onClick={() => setShowFirstLetter(s => !s)}
                                >
                                  تلميح أول حرف
                                </button>
                              </>
                            )}
                          </div>

                          {retryIndices && (
                            <div className="cvpr-tip">
                              وضع المراجعة المركّزة: بتمتحن نفسك حالياً في الـ{' '}
                              <b>{retryIndices.length}</b> {retryIndices.length === 1 ? 'نقطة اللي فاتتك' : 'نقط اللي فاتتك'} بس!
                            </div>
                          )}

                          {/* Optional Step 1: Recall Phonetic Story First */}
                          <AnimatePresence initial={false}>
                            {storyWarmupOpen && (
                              <motion.div
                                initial={{ opacity: 0, height: 0 }}
                                animate={{ opacity: 1, height: 'auto' }}
                                exit={{ opacity: 0, height: 0 }}
                                style={{ overflow: 'hidden' }}
                              >
                                <div className="cvps-write-box">
                                  <label className="cvps-write-lbl">
                                    الخطوة 1 (اختياري): اكتب الرابط الصوتي أو الكلمات اللي فاكرك بيها بالعربي
                                  </label>
                                  <textarea
                                    className="cvps-textarea"
                                    rows={2}
                                    dir="rtl"
                                    placeholder="مثلاً: بريفِنت، برسيستنت، بروجرسيف، نَكَش، توباكو، إيمفيزيما..."
                                    value={storyText}
                                    onChange={e => setStoryText(e.target.value)}
                                  />
                                  {storyGrade && (
                                    <div className="cvps-cue-strip">
                                      {points.map((pt, i) => (
                                        <span
                                          key={i}
                                          className={`cvps-cue-pill${
                                            storyGrade.matchedCues[i] ? ' is-hit' : ' is-miss'
                                          }`}
                                        >
                                          {storyGrade.matchedCues[i] ? '✓' : '✗'} {renderCue(pt.cue)}
                                        </span>
                                      ))}
                                    </div>
                                  )}
                                </div>
                              </motion.div>
                            )}
                          </AnimatePresence>

                          {/* Free Recall Textarea OR Cue-by-Cue Inputs */}
                          {writeSub === 'free' ? (
                            <div className="cvps-write-box">
                              <label className="cvps-write-lbl">
                                اكتب كل النقط اللي فاكرها بأي ترتيب (إنجليزي أو أرقام أو اختصارات زي PLB / PD / BP):
                              </label>
                              <textarea
                                className="cvps-textarea"
                                rows={5}
                                dir="auto"
                                placeholder="Example: preventable, persistent symptoms, FEV1/FVC < 0.70, noxious exposure, tobacco, emphysema..."
                                value={freeText}
                                onChange={e => setFreeText(e.target.value)}
                              />
                            </div>
                          ) : (
                            <div className="cvps-cue-inputs">
                              {activeIndicesForWrite.map((origIdx, pos) => {
                                const pt = points[origIdx];
                                const firstHint = pt.en.trim().slice(0, 3);
                                return (
                                  <div key={origIdx} className="cvps-cue-input-row">
                                    <div className="cvps-pt-top">
                                      <span className="cvps-pt-idx">{pos + 1}</span>
                                      <span className="cvps-pt-cue">{renderCue(pt.cue)}</span>
                                      {showFirstLetter && (
                                        <span className="cvpr-pill cvpr-pill-muted">
                                          <bdi dir="ltr">{firstHint}...</bdi>
                                        </span>
                                      )}
                                    </div>
                                    <input
                                      type="text"
                                      className="cvps-input"
                                      dir="auto"
                                      placeholder="اكتب معناها بالإنجليزي..."
                                      value={cueInputs[origIdx] || ''}
                                      onChange={e =>
                                        setCueInputs(prev => ({
                                          ...prev,
                                          [origIdx]: e.target.value,
                                        }))
                                      }
                                    />
                                  </div>
                                );
                              })}
                            </div>
                          )}

                          {/* Grade Actions */}
                          <div className="cvps-grade-actions">
                            <button
                              type="button"
                              className="cvps-primary-btn"
                              onClick={handleGradeNow}
                            >
                              <CheckCircle2 size={16} />
                              <span>صحّح إجابتي</span>
                            </button>
                            {gradeResult &&
                              gradeResult.results.some(r => r.status !== 'correct') && (
                                <button
                                  type="button"
                                  className="cvps-secondary-btn"
                                  onClick={handleRetryMissed}
                                >
                                  <RotateCcw size={14} />
                                  <span>
                                    أعد تسميع اللي نسيته بس (
                                    {gradeResult.results.filter(r => r.status !== 'correct').length})
                                  </span>
                                </button>
                              )}
                            <button
                              type="button"
                              className="cvpr-icon-btn"
                              onClick={handleResetWrite}
                            >
                              <RotateCcw size={13} />
                              <span>مسح وابدأ تاني</span>
                            </button>
                          </div>

                          {/* Instant Grading Feedback Cards */}
                          <AnimatePresence>
                            {gradeResult && (
                              <motion.div
                                initial={{ opacity: 0, y: 12, scale: 0.98 }}
                                animate={{ opacity: 1, y: 0, scale: 1 }}
                                exit={{ opacity: 0 }}
                                transition={{ duration: 0.28 }}
                                className="cvps-grade-panel"
                              >
                                <div className="cvps-score-header">
                                  <div>
                                    <div className="cvps-score-title">
                                      نتيجتك: <span className="cvpr-en">{gradeResult.scorePct}%</span>
                                    </div>
                                    <div className="cvps-score-sub">
                                      صح كامل: <b>{gradeResult.correctCount}</b> · ناقص جزء:{' '}
                                      <b>{gradeResult.partialCount}</b> · نسيتها:{' '}
                                      <b>
                                        {gradeResult.total -
                                          gradeResult.correctCount -
                                          gradeResult.partialCount}
                                      </b>{' '}
                                      من {gradeResult.total}
                                    </div>
                                  </div>
                                  <div className="cvps-score-ring">
                                    <span>{gradeResult.scorePct}%</span>
                                  </div>
                                </div>

                                <div className="cvps-pts-grid">
                                  {gradeResult.results.map(r => (
                                    <div
                                      key={r.index}
                                      className={`cvps-grade-card is-${r.status}`}
                                    >
                                      <div className="cvps-pt-top" style={{ justifyContent: 'space-between' }}>
                                        <span className="cvps-grade-badge">
                                          {r.status === 'correct' ? (
                                            <>
                                              <CheckCircle2 size={14} /> صح
                                            </>
                                          ) : r.status === 'partial' ? (
                                            <>
                                              <AlertCircle size={14} /> ناقص جزء
                                            </>
                                          ) : (
                                            <>
                                              <XCircle size={14} /> نسيتها
                                            </>
                                          )}
                                        </span>
                                        <span className="cvps-pt-cue">{renderCue(r.point.cue)}</span>
                                      </div>
                                      <div className="cvps-pt-en">{r.point.en}</div>
                                      <div className="cvps-pt-ar">{r.point.ar}</div>
                                      {r.matchedTerms.length > 0 && (
                                        <div className="cvps-matched-line">
                                          لقطها من:{' '}
                                          <span className="cvpr-en">
                                            {r.matchedTerms.slice(0, 4).join(' · ')}
                                          </span>
                                        </div>
                                      )}
                                    </div>
                                  ))}
                                </div>
                              </motion.div>
                            )}
                          </AnimatePresence>
                        </div>
                      )}
                    </motion.div>
                  </AnimatePresence>

                  {/* Bottom Thumb Navigation */}
                  <div className="cvps-footer-nav">
                    <button type="button" className="cvpr-subpill" onClick={goPrevQ}>
                      <ChevronRight size={15} style={{ verticalAlign: '-3px' }} />
                      السؤال اللي فات
                    </button>
                    <div className="cvps-footer-modes">
                      <button
                        type="button"
                        className={`cvpr-icon-btn${studyMode === 'cards' ? ' is-active-ico' : ''}`}
                        onClick={() => setStudyMode('cards')}
                        title="كاردات 3D"
                      >
                        <Layers size={14} />
                      </button>
                      <button
                        type="button"
                        className={`cvpr-icon-btn${studyMode === 'write' ? ' is-active-ico' : ''}`}
                        onClick={() => setStudyMode('write')}
                        title="سمّع بالكتابة"
                      >
                        <PenLine size={14} />
                      </button>
                      <button
                        type="button"
                        className="cvpr-icon-btn"
                        onClick={() => setStudyMode('list')}
                        title="عرض الكل"
                      >
                        <List size={14} />
                      </button>
                    </div>
                    <button type="button" className="cvpr-subpill is-active" onClick={goNextQ}>
                      السؤال الجاي
                      <ChevronLeft size={15} style={{ verticalAlign: '-3px' }} />
                    </button>
                  </div>
                </div>
              </BorderGlow>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
