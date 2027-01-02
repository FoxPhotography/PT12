import { useEffect, useMemo, useState } from 'react';
import { Link, useLocation, useNavigate, useSearchParams } from 'react-router-dom';
import {
  ArrowRight,
  Search,
  Eye,
  EyeOff,
  RotateCcw,
  ArrowLeft,
  Check,
  ListFilter,
  X,
  ChevronRight,
  ChevronLeft,
  FileText,
} from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';
import SpotlightCard from '../components/rb/SpotlightCard';
import Stack from '../components/rb/Stack';
import { SegmentedControl } from '../components/db/MotionPrimitives';
import SummaryRenderer from '../components/pt/SummaryRenderer';
import McqCard from '../components/pt/McqCard';
import MatchingCard from '../components/pt/MatchingCard';
import WrittenCard from '../components/pt/WrittenCard';
import OralSectionView from '../components/pt/OralSectionView';
import { ImageLightboxModal, type LightboxImage } from '../components/pt/ImageLightboxModal';
import { findExamByRoute } from '../data/catalog';
import { getExamProgress, saveExamProgress, touchLastVisited, type ExamProgressRecord } from '../utils/storage';
import type { ExamPagePayload, ExamTopicSection, FlashcardItem } from '../types/course';

type ViewMode = 'summary' | 'practice' | 'cards';

function sectionCounts(sec: ExamTopicSection) {
  const mcqCnt = sec.mcqGroups.reduce((a, g) => a + g.questions.length, 0);
  const matchCnt = (sec.matchingBlocks || []).reduce((a, b) => a + b.pairs.length, 0);
  const wCnt = sec.writtenQuestions.length;
  const oCnt = sec.oralGroups.reduce((a, g) => a + g.questions.length, 0);
  const qCnt = mcqCnt + matchCnt + wCnt + oCnt;
  return {
    qCnt,
    sumCnt: sec.summaryCards.length,
    hasPractice: qCnt > 0,
    hasSummary: sec.summaryCards.length > 0,
  };
}

export default function ExamPage({
  onOpenSearch,
  externalMode,
  onSyncBottomMode,
  onReportModes,
}: {
  onOpenSearch: () => void;
  externalMode?: ViewMode;
  onSyncBottomMode?: (m: ViewMode) => void;
  onReportModes?: (avail: { summary: boolean; practice: boolean; cards: boolean }) => void;
}) {
  const { pathname } = useLocation();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const match = useMemo(() => findExamByRoute(pathname), [pathname]);

  const [payload, setPayload] = useState<ExamPagePayload | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [errorMsg, setErrorMsg] = useState<string>('');

  const [mode, setMode] = useState<ViewMode>('practice');
  const [activeSecIdx, setActiveSecIdx] = useState<number>(0);
  const [query, setQuery] = useState<string>('');
  const [badgeFilter, setBadgeFilter] = useState<'all' | 'dr' | 'imp'>('all');
  const [showAllAnswers, setShowAllAnswers] = useState<boolean>(false);
  const [confirmReset, setConfirmReset] = useState<boolean>(false);
  const [secSheetOpen, setSecSheetOpen] = useState<boolean>(false);
  const [lightboxImg, setLightboxImg] = useState<LightboxImage | null>(null);
  const [openWritten, setOpenWritten] = useState<Record<string, boolean>>({});
  const [progress, setProgress] = useState<ExamProgressRecord>({ doneIds: {}, mcqAnswers: {}, lastVisitedAt: 0 });

  // Flashcards deck state
  const [deckRevealed, setDeckRevealed] = useState<boolean>(false);
  const [deckIdx, setDeckIdx] = useState<number>(0);
  const [deckNonce, setDeckNonce] = useState<number>(0);

  // Safe two-tap reset auto-timeout
  useEffect(() => {
    if (!confirmReset) return;
    const t = setTimeout(() => setConfirmReset(false), 3000);
    return () => clearTimeout(t);
  }, [confirmReset]);

  useEffect(() => {
    if (!match) {
      setErrorMsg('الصفحة دي مش موجودة في الفهرس.');
      setLoading(false);
      return;
    }
    let alive = true;
    setLoading(true);
    setErrorMsg('');
    setQuery('');
    setShowAllAnswers(false);
    setConfirmReset(false);
    setBadgeFilter('all');
    setSecSheetOpen(false);
    setProgress(getExamProgress(match.exam.route));
    touchLastVisited(match.exam.route);

    fetch(`/data/exams/${match.exam.dataId}.json?v=${__APP_BUILD_ID__}`, { cache: 'no-store' })
      .then(r => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((data: ExamPagePayload) => {
        if (!alive) return;
        setPayload(data);

        const secParam = searchParams.get('sec');
        let idx = 0;
        if (secParam) {
          const foundIdx = data.sections.findIndex(s => s.id === secParam);
          if (foundIdx >= 0) idx = foundIdx;
        }
        setActiveSecIdx(idx);

        const sec = data.sections[idx];
        const hasPractice = data.sections.some(s => sectionCounts(s).hasPractice);
        const hasSummary = data.sections.some(s => s.summaryCards.length > 0) || (data.clinicalTables?.length ?? 0) > 0;
        const startMode: ViewMode =
          sec && sec.summaryCards.length > 0 && !sectionCounts(sec).hasPractice
            ? 'summary'
            : hasPractice
              ? 'practice'
              : hasSummary
                ? 'summary'
                : 'cards';
        setMode(startMode);
        onSyncBottomMode?.(startMode);
        setLoading(false);
      })
      .catch(() => {
        if (!alive) return;
        setErrorMsg('حصل خطأ في تحميل بيانات الامتحان.');
        setLoading(false);
      });

    return () => {
      alive = false;
    };
  }, [match?.exam.route]);

  const allFlashcards: FlashcardItem[] = useMemo(() => {
    if (!payload) return [];
    const list: FlashcardItem[] = [];
    for (const sec of payload.sections) {
      list.push(...sec.flashcards);
      for (const w of sec.writtenQuestions) {
        list.push({
          id: w.id,
          category: sec.shortLabel,
          badge: w.badge,
          front: w.question,
          backHtml:
            `<div class="enum-steps">${w.points.map(p => `<div class="enum-step">${p}</div>`).join('')}</div>` +
            (w.hook ? `<div class="hook-box"><b>💡 ملاحظة:</b> ${w.hook}</div>` : ''),
        });
      }
      for (const g of sec.mcqGroups) {
        for (const q of g.questions) {
          list.push({
            id: q.id,
            category: sec.shortLabel,
            badge: q.badge === 'dr' ? '★ أسئلة الدفعة' : q.badge === 'high-yield' ? '★ الأعلى تكراراً' : q.badge === 'imp' ? 'مهم' : undefined,
            front: q.text,
            backHtml:
              (q.correctIndex !== undefined
                ? `<div class="enum-step" style="border-color:var(--green);color:var(--green-text)"><b>✓ الإجابة:</b> ${q.options[q.correctIndex] || ''}</div>`
                : '<div class="hook-box">لا توجد إجابة مؤكدة لهذا السؤال في المصدر.</div>') +
              (q.explanation ? `<div class="hook-box"><b>💡 التوضيح:</b> ${q.explanation}</div>` : ''),
          });
        }
      }
      for (const mb of sec.matchingBlocks || []) {
        list.push({
          id: mb.id,
          category: sec.shortLabel,
          badge: mb.badge === 'dr' || mb.badge === 'high-yield' ? 'توصيل متكرر' : 'توصيل',
          front: mb.title || `Matching (Q${mb.startNum}–Q${mb.endNum})`,
          backHtml: `<div class="enum-steps">${mb.pairs
            .map(p => `<div class="enum-step"><b>${p.prompt}</b> → <span style="color:var(--green-text)">${mb.options[p.correctOptionIndex] || ''}</span></div>`)
            .join('')}</div>`,
        });
      }
    }
    return list;
  }, [payload]);

  const avail = useMemo(() => {
    if (!payload) return { summary: false, practice: false, cards: false };
    const summary = payload.sections.some(s => s.summaryCards.length > 0) || (payload.clinicalTables?.length ?? 0) > 0;
    const practice = payload.sections.some(s => sectionCounts(s).hasPractice);
    const cards = allFlashcards.length > 0;
    return { summary, practice, cards };
  }, [payload, allFlashcards.length]);

  useEffect(() => {
    if (payload) onReportModes?.(avail);
  }, [payload, avail, onReportModes]);

  const currentSection = payload?.sections[activeSecIdx] ?? payload?.sections[0];

  const handleModeSwitch = (m: ViewMode) => {
    setMode(m);
    onSyncBottomMode?.(m);
    if (payload) {
      const curr = payload.sections[activeSecIdx];
      if (m === 'practice' && curr && !sectionCounts(curr).hasPractice) {
        const firstPracticeIdx = payload.sections.findIndex(s => sectionCounts(s).hasPractice);
        if (firstPracticeIdx >= 0) setActiveSecIdx(firstPracticeIdx);
      } else if (m === 'summary' && curr && curr.summaryCards.length === 0 && !(payload.clinicalTables?.length)) {
        const firstSummaryIdx = payload.sections.findIndex(s => s.summaryCards.length > 0);
        if (firstSummaryIdx >= 0) setActiveSecIdx(firstSummaryIdx);
      }
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // Sync mode when controlled from BottomBar
  useEffect(() => {
    if (externalMode && externalMode !== mode) {
      handleModeSwitch(externalMode);
    }
  }, [externalMode]);

  const selectSection = (idx: number) => {
    if (!payload || idx < 0 || idx >= payload.sections.length) return;
    setActiveSecIdx(idx);
    setBadgeFilter('all');
    setQuery('');
    const sec = payload.sections[idx];
    const sc = sectionCounts(sec);
    if (mode === 'summary' && !sc.hasSummary && !(payload.clinicalTables?.length) && sc.hasPractice) {
      setMode('practice');
      onSyncBottomMode?.('practice');
    } else if (mode === 'practice' && !sc.hasPractice && sc.hasSummary) {
      setMode('summary');
      onSyncBottomMode?.('summary');
    } else if (mode === 'cards') {
      const targetMode: ViewMode = sc.hasPractice ? 'practice' : sc.hasSummary ? 'summary' : 'cards';
      setMode(targetMode);
      onSyncBottomMode?.(targetMode);
    }
    setSecSheetOpen(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const updateProgress = (updater: (prev: ExamProgressRecord) => ExamProgressRecord) => {
    if (!match) return;
    setProgress(prev => {
      const next = updater(prev);
      next.lastVisitedAt = Date.now();
      saveExamProgress(match.exam.route, next);
      return next;
    });
  };

  const totals = useMemo(() => {
    if (!payload) return { mcqTotal: 0, mcqScoredTotal: 0, mcqAnswered: 0, mcqCorrect: 0, writtenTotal: 0, oralTotal: 0, doneCount: 0, totalItems: 0, doneItems: 0, pct: 0 };
    let mcqTotal = 0;
    let mcqScoredTotal = 0;
    let mcqCorrect = 0;
    let matchTotal = 0;
    let matchCheckedPairs = 0;
    let writtenTotal = 0;
    let oralTotal = 0;
    for (const s of payload.sections) {
      for (const g of s.mcqGroups) {
        for (const q of g.questions) {
          mcqTotal++;
          if (q.correctIndex !== undefined) {
            mcqScoredTotal++;
            if (progress.mcqAnswers[q.id] === q.correctIndex) mcqCorrect++;
          }
        }
      }
      for (const mb of s.matchingBlocks || []) {
        const blockAnswers = progress.matchingAnswers?.[mb.id] || {};
        const checked = !!progress.matchingChecked?.[mb.id];
        for (const p of mb.pairs) {
          matchTotal++;
          mcqScoredTotal++;
          if (checked) {
            matchCheckedPairs++;
            if (blockAnswers[p.id] === p.correctOptionIndex) mcqCorrect++;
          }
        }
      }
      writtenTotal += s.writtenQuestions.length;
      for (const og of s.oralGroups) oralTotal += og.questions.length;
    }
    const mcqAnswered = Object.keys(progress.mcqAnswers).length;
    const doneCount = Object.keys(progress.doneIds).length;
    const totalItems = mcqTotal + matchTotal + writtenTotal + oralTotal;
    const doneItems = Math.min(totalItems, mcqAnswered + matchCheckedPairs + doneCount);
    const pct = totalItems > 0 ? Math.round((doneItems / totalItems) * 100) : 0;
    return { mcqTotal, mcqScoredTotal, mcqAnswered, mcqCorrect, writtenTotal, oralTotal, doneCount, totalItems, doneItems, pct };
  }, [payload, progress]);

  // Check which badge filters actually exist in currentSection (avoid empty dead filter buttons!)
  const badgeAvail = useMemo(() => {
    if (!currentSection) return { hasDr: false, hasImp: false };
    let hasDr = false;
    let hasImp = false;
    for (const g of currentSection.mcqGroups) {
      for (const q of g.questions) {
        if (q.badge === 'dr' || q.badge === 'high-yield') hasDr = true;
        if (q.badge === 'imp') hasImp = true;
      }
    }
    for (const mb of currentSection.matchingBlocks || []) {
      if (mb.badge === 'dr' || mb.badge === 'high-yield') hasDr = true;
      if (mb.badge === 'imp') hasImp = true;
    }
    for (const w of currentSection.writtenQuestions) {
      if (w.isHot) hasDr = true;
    }
    for (const og of currentSection.oralGroups) {
      for (const oq of og.questions) {
        if (oq.isHot) hasDr = true;
      }
    }
    return { hasDr, hasImp };
  }, [currentSection]);

  if (loading) {
    return (
      <div className="cards-stack" style={{ padding: '40px 0', alignItems: 'center' }}>
        <SpotlightCard className="study-card" style={{ width: 'min(480px, 100%)', textAlign: 'center' }}>
          <div className="ex-title-rtl">جاري تحميل الصفحة والملخصات...</div>
          <p className="ex-subtitle">ثوانٍ وتفتح كل الأقسام والأسئلة</p>
        </SpotlightCard>
      </div>
    );
  }

  if (errorMsg || !payload || !match) {
    return (
      <SpotlightCard className="study-card" style={{ maxWidth: 520, margin: '40px auto', textAlign: 'center' }}>
        <div className="ex-title-rtl">{errorMsg || 'الصفحة غير متاحة'}</div>
        <div style={{ marginTop: 14 }}>
          <Link to="/" className="chip-btn is-active">
            <ArrowRight size={15} /> العودة للرئيسية
          </Link>
        </div>
      </SpotlightCard>
    );
  }

  const qSearch = query.trim().toLowerCase();

  const filteredMcqGroups = (currentSection?.mcqGroups || [])
    .map(g => ({
      title: g.title,
      questions: g.questions.filter(q => {
        if (badgeFilter === 'dr' && q.badge !== 'dr' && q.badge !== 'high-yield') return false;
        if (badgeFilter === 'imp' && q.badge !== 'imp') return false;
        if (!qSearch) return true;
        return `${q.text} ${q.options.join(' ')} ${q.explanation || ''}`.toLowerCase().includes(qSearch);
      }),
    }))
    .filter(g => g.questions.length > 0);

  const filteredMatchingBlocks = (currentSection?.matchingBlocks || []).filter(mb => {
    if (badgeFilter === 'dr' && mb.badge !== 'dr' && mb.badge !== 'high-yield') return false;
    if (badgeFilter === 'imp' && mb.badge !== 'imp') return false;
    if (!qSearch) return true;
    return `${mb.title || ''} ${mb.options.join(' ')} ${mb.pairs.map(p => `${p.prompt} ${p.explanation || ''}`).join(' ')}`
      .toLowerCase()
      .includes(qSearch);
  });

  const filteredWritten = (currentSection?.writtenQuestions || []).filter(w => {
    if (badgeFilter === 'dr' && !w.isHot) return false;
    if (!qSearch) return true;
    return `${w.question} ${w.points.join(' ')} ${w.hook || ''}`.toLowerCase().includes(qSearch);
  });

  const filteredOralGroups = (currentSection?.oralGroups || [])
    .map(og => ({
      title: og.title,
      questions: og.questions.filter(oq => {
        if (badgeFilter === 'dr' && !oq.isHot) return false;
        if (!qSearch) return true;
        return `${oq.question} ${oq.answerHtml}`.toLowerCase().includes(qSearch);
      }),
    }))
    .filter(og => og.questions.length > 0);

  const hasPracticeInSection =
    filteredMcqGroups.length > 0 || filteredMatchingBlocks.length > 0 || filteredWritten.length > 0 || filteredOralGroups.length > 0;
  const hasSummaryInSection = (currentSection?.summaryCards.length || 0) > 0 || (payload.clinicalTables?.length || 0) > 0;

  const modeOptions: Array<{ id: ViewMode; label: string; icon: string }> = [
    ...(avail.summary ? [{ id: 'summary' as const, label: 'الملخص', icon: '📖' }] : []),
    ...(avail.practice ? [{ id: 'practice' as const, label: 'الأسئلة', icon: '✍️' }] : []),
    ...(avail.cards ? [{ id: 'cards' as const, label: `كروت (${allFlashcards.length})`, icon: '⚡' }] : []),
  ];

  const prevSec = activeSecIdx > 0 ? payload.sections[activeSecIdx - 1] : null;
  const nextSec = activeSecIdx < payload.sections.length - 1 ? payload.sections[activeSecIdx + 1] : null;

  const handleWorkspaceClick = (e: React.MouseEvent<HTMLDivElement>) => {
    const target = e.target as HTMLElement | null;
    if (!target) return;
    const img = target.closest('.study-fig img, .rich-html img') as HTMLImageElement | null;
    if (!img) return;
    const fig = img.closest('.study-fig');
    const caption = fig?.querySelector('.study-figcap')?.textContent?.trim() || undefined;
    setLightboxImg({
      src: img.currentSrc || img.src,
      alt: img.alt || caption || 'لوحة تشريحية',
      caption,
    });
  };

  return (
    <div className="exam-workspace" onClick={handleWorkspaceClick}>
      {/* DESKTOP STICKY SIDE RAIL (Clean Sections + Sibling Pages) */}
      <aside className="exam-sidebar-desktop">
        <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.18)" intensity={0.12}>
          <Link to={`/?y=${match.course.year}`} className="chip-btn" style={{ padding: '5px 10px', marginBottom: 10 }}>
            <ArrowRight size={14} /> كل مواد المستوى {match.course.year}
          </Link>

          <div style={{ direction: 'ltr', textAlign: 'left', fontWeight: 800, fontSize: 15.5, color: 'var(--beige)' }}>
            {match.course.name}
          </div>
          <p className="ex-subtitle" style={{ marginTop: 2 }}>{match.exam.label}</p>

          {match.course.exams.length > 1 && (
            <div style={{ marginTop: 12, paddingTop: 10, borderTop: '1px solid var(--line)' }}>
              <div className="sidebar-kicker">صفحات تانية للمادة</div>
              <div className="cards-stack" style={{ gap: 5 }}>
                {match.course.exams.map(sib => {
                  const isCurr = sib.route === match.exam.route;
                  return (
                    <button
                      key={sib.route}
                      type="button"
                      className={`chip-btn${isCurr ? ' is-active' : ''}`}
                      style={{ justifyContent: 'space-between', width: '100%' }}
                      onClick={() => navigate(sib.route)}
                    >
                      <span style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{sib.label}</span>
                      <ArrowLeft size={13} style={{ flexShrink: 0 }} />
                    </button>
                  );
                })}
              </div>
            </div>
          )}
        </SpotlightCard>

        {payload.sections.length > 1 && (
          <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.16)" intensity={0.12}>
            <div className="sidebar-kicker">أقسام الصفحة ({payload.sections.length})</div>
            <div className="exam-sec-rail">
              {payload.sections.map((sec, idx) => {
                const active = idx === activeSecIdx;
                const sc = sectionCounts(sec);
                const badgeText = sc.qCnt > 0 ? `${sc.qCnt} س` : sc.sumCnt > 0 ? `${sc.sumCnt} م` : '';
                return (
                  <button
                    key={sec.id}
                    type="button"
                    className={`exam-sec-btn${active ? ' is-active' : ''}`}
                    onClick={() => selectSection(idx)}
                  >
                    <span className="exam-sec-ico">{sec.icon || '📄'}</span>
                    <span className="exam-sec-lbl">{sec.shortLabel || sec.label}</span>
                    {badgeText && <span className="exam-sec-cnt">{badgeText}</span>}
                  </button>
                );
              })}
            </div>
          </SpotlightCard>
        )}
      </aside>

      {/* MAIN STUDY STAGE */}
      <div className="exam-main-col" style={{ minWidth: 0, maxWidth: '100%' }}>
        {/* Compact, Clear Header Card */}
        <SpotlightCard className="study-card exam-hero-compact" spotlightColor="rgba(232,210,181,0.2)" intensity={0.12}>
          <div className="exam-breadcrumb-row">
            <Link to={`/?y=${match.course.year}`} className="chip-btn mobile-only-nav" style={{ padding: '5px 10px' }}>
              <ArrowRight size={13} /> المواد
            </Link>
            <div className="hero-badge">
              <span className="hero-badge-dot" aria-hidden="true" />
              <span>{payload.badge}</span>
            </div>
            <button type="button" className="chip-btn" onClick={onOpenSearch} style={{ padding: '5px 10px' }}>
              <Search size={13} /> بحث في المادة
            </button>
            {payload.sourcePdf && (
              <a
                className="chip-btn"
                href={payload.sourcePdf.href}
                target="_blank"
                rel="noreferrer"
                style={{ padding: '5px 10px' }}
              >
                <FileText size={13} /> {payload.sourcePdf.label}
              </a>
            )}
          </div>

          <h1 className="exam-h1">{payload.h1}</h1>
          {payload.subtitle && <p className="exam-sub">{payload.subtitle}</p>}

          {/* Clean Single-Row Progress Bar */}
          {totals.totalItems > 0 && (
            <div className="exam-progress-wrap">
              <div className="exam-progress-meta">
                <span>
                  التقدم: <strong style={{ color: 'var(--green-text)' }}>{totals.doneItems}</strong> من{' '}
                  <strong>{totals.totalItems}</strong>
                  {totals.mcqScoredTotal > 0 && ` · صح: ${totals.mcqCorrect}/${totals.mcqScoredTotal}`}
                </span>
                <span className="pill pill-green" style={{ fontSize: 11 }}>{totals.pct}%</span>
              </div>
              <div className="exam-progress-track" aria-hidden="true">
                <div className="exam-progress-fill" style={{ width: `${totals.pct}%` }} />
              </div>
            </div>
          )}

          {/* Mobile Sibling Switcher */}
          {match.course.exams.length > 1 && (
            <div className="mobile-only-nav exam-siblings-mobile">
              {match.course.exams.map(sib => (
                <button
                  key={sib.route}
                  type="button"
                  className={`chip-btn${sib.route === match.exam.route ? ' is-active' : ''}`}
                  style={{ fontSize: 11.5, padding: '5px 10px', flexShrink: 0 }}
                  onClick={() => navigate(sib.route)}
                >
                  {sib.label}
                </button>
              ))}
            </div>
          )}
        </SpotlightCard>

        {/* CHOOSER HUB (if applicable) */}
        {payload.chooserLinks && payload.chooserLinks.length > 0 && (
          <div className="cards-stack" style={{ marginBottom: 16 }}>
            <div className="sec-heading"><span>اختار الامتحان</span></div>
            <div className="bento-2">
              {payload.chooserLinks.map(cl => (
                <SpotlightCard key={cl.route} className="study-card">
                  <Link to={cl.route} style={{ textDecoration: 'none', color: 'inherit', display: 'block' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                      <span className="ex-title-rtl">{cl.title}</span>
                      {cl.badge && <span className="pill pill-hot">{cl.badge}</span>}
                    </div>
                    <p className="ex-subtitle">{cl.subtitle}</p>
                  </Link>
                </SpotlightCard>
              ))}
            </div>
          </div>
        )}

        {/* UNIFIED NAVIGATION STRIP: MODE SWITCH + MOBILE 1-ROW SECTIONS */}
        {payload.sections.length > 0 && (
          <div className="exam-nav-sticky">
            {modeOptions.length > 1 && (
              <SegmentedControl<ViewMode>
                layoutId="examModeSeg"
                value={mode}
                onChange={handleModeSwitch}
                options={modeOptions}
              />
            )}

            {payload.sections.length > 1 && mode !== 'cards' && (
              <div className="mobile-only-nav">
                <div className="mobile-sec-bar">
                  <button
                    type="button"
                    className="chip-btn is-active"
                    style={{ flexShrink: 0, padding: '6px 11px' }}
                    onClick={() => setSecSheetOpen(true)}
                  >
                    <ListFilter size={14} /> الأقسام ({payload.sections.length})
                  </button>

                  <div className="mobile-sec-strip" role="tablist" aria-label="أقسام الصفحة">
                    {payload.sections.map((s, idx) => {
                      const active = idx === activeSecIdx;
                      return (
                        <button
                          key={s.id}
                          type="button"
                          role="tab"
                          aria-selected={active}
                          className={`mobile-sec-pill${active ? ' is-active' : ''}`}
                          onClick={() => selectSection(idx)}
                        >
                          <span>{s.icon}</span>
                          <span>{s.shortLabel || s.label}</span>
                        </button>
                      );
                    })}
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* CONTENT STAGE */}
        <AnimatePresence mode="wait">
          {mode === 'summary' && (
            <motion.div
              key={`sum-${currentSection?.id}`}
              initial={{ opacity: 0, y: 8 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -6 }}
              transition={{ duration: 0.18 }}
              className="cards-stack"
            >
              {!hasSummaryInSection ? (
                <SpotlightCard className="study-card" style={{ textAlign: 'center', padding: 28 }}>
                  <div className="ex-title-rtl">القسم ده عبارة عن أسئلة تطبيقية</div>
                  <p className="ex-subtitle" style={{ margin: '6px 0 12px' }}>انتقل لتبويب «الأسئلة» لعرضها وحلها.</p>
                  <button type="button" className="chip-btn is-active" onClick={() => handleModeSwitch('practice')}>
                    افتح الأسئلة الآن
                  </button>
                </SpotlightCard>
              ) : (
                <>
                  {currentSection && currentSection.summaryCards.length > 0 && (
                    <>
                      <div className="sec-heading">
                        <span>{currentSection.icon} {currentSection.label}</span>
                        {currentSection.source && <span className="sec-sub">{currentSection.source}</span>}
                      </div>
                      <SummaryRenderer cards={currentSection.summaryCards} />
                    </>
                  )}
                  {payload.clinicalTables && payload.clinicalTables.length > 0 && (
                    <>
                      <div className="sec-heading"><span>جداول المراجعة السريرية</span></div>
                      <SummaryRenderer
                        cards={payload.clinicalTables.map(ct => ({
                          id: ct.id,
                          title: ct.label,
                          nodes: [{ kind: 'compare', headers: ct.headers, rows: ct.rows }],
                        }))}
                      />
                    </>
                  )}
                </>
              )}
            </motion.div>
          )}

          {mode === 'practice' && (
            <motion.div
              key={`prac-${currentSection?.id}`}
              initial={{ opacity: 0, y: 8 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -6 }}
              transition={{ duration: 0.18 }}
              className="cards-stack"
            >
              {/* Streamlined Practice Action Bar */}
              <div className="practice-toolbar-card">
                <div className="search-bar" style={{ background: 'var(--surface)' }}>
                  <Search size={16} style={{ color: 'var(--muted)', flexShrink: 0 }} />
                  <input
                    type="search"
                    value={query}
                    onChange={e => setQuery(e.target.value)}
                    placeholder={`ابحث في أسئلة ${currentSection?.shortLabel || match.course.name}...`}
                  />
                  {query && (
                    <button
                      type="button"
                      onClick={() => setQuery('')}
                      aria-label="مسح البحث"
                      style={{ border: 0, background: 'none', color: 'var(--muted)', cursor: 'pointer', display: 'grid', placeItems: 'center' }}
                    >
                      <X size={15} />
                    </button>
                  )}
                </div>

                <div className="practice-actions-row">
                  <div className="toolbar-chips">
                    <button
                      type="button"
                      className={`chip-btn${showAllAnswers ? ' is-active' : ''}`}
                      onClick={() => setShowAllAnswers(v => !v)}
                    >
                      {showAllAnswers ? <EyeOff size={14} /> : <Eye size={14} />}
                      <span>{showAllAnswers ? 'إخفاء الإجابات' : 'إظهار الإجابات'}</span>
                    </button>

                    {(badgeAvail.hasDr || badgeAvail.hasImp) && (
                      <>
                        <button
                          type="button"
                          className={`chip-btn${badgeFilter === 'all' ? ' is-active' : ''}`}
                          onClick={() => setBadgeFilter('all')}
                        >
                          الكل
                        </button>
                        {badgeAvail.hasDr && (
                          <button
                            type="button"
                            className={`chip-btn${badgeFilter === 'dr' ? ' is-active' : ''}`}
                            onClick={() => setBadgeFilter('dr')}
                          >
                            ★ الأهم / متكرر
                          </button>
                        )}
                        {badgeAvail.hasImp && (
                          <button
                            type="button"
                            className={`chip-btn${badgeFilter === 'imp' ? ' is-active' : ''}`}
                            onClick={() => setBadgeFilter('imp')}
                          >
                            مهم
                          </button>
                        )}
                      </>
                    )}
                  </div>

                  <button
                    type="button"
                    className={`chip-btn${confirmReset ? ' is-active' : ''}`}
                    style={confirmReset ? { background: 'var(--maroon-bright)', color: 'var(--text)' } : undefined}
                    onClick={() => {
                      if (!confirmReset) {
                        setConfirmReset(true);
                        return;
                      }
                      setShowAllAnswers(false);
                      setConfirmReset(false);
                      updateProgress(() => ({ doneIds: {}, mcqAnswers: {}, matchingAnswers: {}, matchingChecked: {}, lastVisitedAt: Date.now() }));
                    }}
                  >
                    <RotateCcw size={13} />
                    <span>{confirmReset ? 'تأكيد التصفير؟' : 'تصفير'}</span>
                  </button>
                </div>
              </div>

              {!hasPracticeInSection ? (
                <SpotlightCard className="study-card" style={{ textAlign: 'center', padding: 28 }}>
                  <div className="ex-title-rtl">مفيش أسئلة مطابقة للبحث ده</div>
                  <p className="ex-subtitle" style={{ marginTop: 4 }}>
                    {query || badgeFilter !== 'all' ? 'امسح الفلتر أو البحث لعرض كل أسئلة القسم.' : 'القسم ده مخصص للملخصات.'}
                  </p>
                </SpotlightCard>
              ) : (
                <>
                  {filteredMcqGroups.map((grp, gi) => (
                    <div key={gi} className="cards-stack">
                      {grp.title && (
                        <div className="sec-heading">
                          <span>{grp.title}</span>
                          <span className="sec-sub">{grp.questions.length} سؤال</span>
                        </div>
                      )}
                      {grp.questions.map(q => (
                        <McqCard
                          key={q.id}
                          q={q}
                          selectedOption={progress.mcqAnswers[q.id]}
                          showAllMode={showAllAnswers}
                          onSelect={optIdx =>
                            updateProgress(prev => ({
                              ...prev,
                              mcqAnswers: { ...prev.mcqAnswers, [q.id]: optIdx },
                            }))
                          }
                        />
                      ))}
                    </div>
                  ))}

                  {filteredMatchingBlocks.length > 0 && (
                    <div className="cards-stack">
                      <div className="sec-heading">
                        <span>🔗 أسئلة التوصيل التفاعلية (Matching)</span>
                        <span className="sec-sub">{filteredMatchingBlocks.reduce((a, b) => a + b.pairs.length, 0)} فقرة</span>
                      </div>
                      {filteredMatchingBlocks.map(mb => (
                        <MatchingCard
                          key={mb.id}
                          block={mb}
                          selections={progress.matchingAnswers?.[mb.id] || {}}
                          isChecked={!!progress.matchingChecked?.[mb.id]}
                          showAllMode={showAllAnswers}
                          onPick={(pairId, optIdx) =>
                            updateProgress(prev => {
                              const prevBlock = prev.matchingAnswers?.[mb.id] || {};
                              const nextBlock = { ...prevBlock, [pairId]: optIdx };
                              const allFilled = mb.pairs.every(p => nextBlock[p.id] !== undefined);
                              return {
                                ...prev,
                                matchingAnswers: { ...(prev.matchingAnswers || {}), [mb.id]: nextBlock },
                                matchingChecked: { ...(prev.matchingChecked || {}), [mb.id]: allFilled },
                              };
                            })
                          }
                          onCheck={() =>
                            updateProgress(prev => ({
                              ...prev,
                              matchingChecked: { ...(prev.matchingChecked || {}), [mb.id]: true },
                            }))
                          }
                          onResetBlock={() =>
                            updateProgress(prev => {
                              const nextAns = { ...(prev.matchingAnswers || {}) };
                              delete nextAns[mb.id];
                              const nextChk = { ...(prev.matchingChecked || {}) };
                              delete nextChk[mb.id];
                              return { ...prev, matchingAnswers: nextAns, matchingChecked: nextChk };
                            })
                          }
                        />
                      ))}
                    </div>
                  )}

                  {filteredWritten.length > 0 && (
                    <div className="cards-stack">
                      <div className="sec-heading">
                        <span>✍️ أسئلة Enumerate / مقالي</span>
                        <span className="sec-sub">{filteredWritten.length} سؤال</span>
                      </div>
                      {filteredWritten.map(w => (
                        <WrittenCard
                          key={w.id}
                          q={w}
                          isOpen={showAllAnswers || !!openWritten[w.id]}
                          isDone={!!progress.doneIds[w.id]}
                          onToggleOpen={() => setOpenWritten(p => ({ ...p, [w.id]: !p[w.id] }))}
                          onToggleDone={() =>
                            updateProgress(prev => {
                              const next = { ...prev.doneIds };
                              if (next[w.id]) delete next[w.id];
                              else next[w.id] = true;
                              return { ...prev, doneIds: next };
                            })
                          }
                        />
                      ))}
                    </div>
                  )}

                  {filteredOralGroups.length > 0 && (
                    <OralSectionView
                      groups={filteredOralGroups}
                      doneMap={progress.doneIds}
                      showAll={showAllAnswers}
                      simulatorEnabled={!!currentSection?.simulatorEnabled}
                      onToggleDone={id =>
                        updateProgress(prev => {
                          const next = { ...prev.doneIds };
                          if (next[id]) delete next[id];
                          else next[id] = true;
                          return { ...prev, doneIds: next };
                        })
                      }
                    />
                  )}
                </>
              )}
            </motion.div>
          )}

          {mode === 'cards' && (
            <motion.div
              key="cards-mode"
              initial={{ opacity: 0, y: 8 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -6 }}
              transition={{ duration: 0.18 }}
            >
              {allFlashcards.length === 0 ? (
                <SpotlightCard className="study-card" style={{ textAlign: 'center', padding: 28 }}>
                  <div className="ex-title-rtl">مفيش كروت مراجعة متاحة للصفحة دي</div>
                </SpotlightCard>
              ) : (
                <div className="deck-stage">
                  <div className="flash-controls">
                    <button type="button" className={`chip-btn${deckRevealed ? ' is-active' : ''}`} onClick={() => setDeckRevealed(r => !r)}>
                      {deckRevealed ? <EyeOff size={14} /> : <Eye size={14} />}
                      <span>{deckRevealed ? 'إخفاء الإجابة' : 'اعرض الإجابة'}</span>
                    </button>

                    {allFlashcards[deckIdx] && (
                      <button
                        type="button"
                        className={`done-toggle${progress.doneIds[allFlashcards[deckIdx].id] ? ' is-done' : ''}`}
                        style={{ padding: '7px 14px', fontSize: 12.5 }}
                        onClick={() => {
                          const cid = allFlashcards[deckIdx].id;
                          updateProgress(prev => {
                            const next = { ...prev.doneIds };
                            if (next[cid]) delete next[cid];
                            else next[cid] = true;
                            return { ...prev, doneIds: next };
                          });
                        }}
                      >
                        <Check size={14} />
                        <span>{progress.doneIds[allFlashcards[deckIdx].id] ? 'حفظته' : 'علّم حفظته'}</span>
                      </button>
                    )}

                    <button
                      type="button"
                      className="chip-btn"
                      onClick={() => {
                        setDeckRevealed(false);
                        setDeckIdx(i => (i + 1) % allFlashcards.length);
                        setDeckNonce(n => n + 1);
                      }}
                    >
                      <ArrowLeft size={14} /> التالي
                    </button>
                  </div>

                  <div className="sec-sub">
                    كارت {deckIdx + 1} من {allFlashcards.length} · اسحب الكارت يمين أو شمال للمراجعة السريعة
                  </div>

                  <div className="deck-box">
                    <Stack
                      key={deckNonce}
                      layout="deck"
                      visible={3}
                      spread={0.4}
                      depth={0.5}
                      radius={24}
                      threshold={55}
                      sendToBackOnClick={false}
                      onChange={idx => {
                        setDeckIdx(idx);
                        setDeckRevealed(false);
                      }}
                      cards={allFlashcards.slice(0, 60).map(fc => (
                        <div key={fc.id} className="flash-face" dir="rtl">
                          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
                            {fc.badge && <span className="pill pill-hot">{fc.badge}</span>}
                            {fc.category && <span className="pill pill-muted">{fc.category}</span>}
                          </div>
                          <div className="ex-title-ltr" style={{ fontSize: 15.5 }} dangerouslySetInnerHTML={{ __html: fc.front }} />
                          {!deckRevealed ? (
                            <div style={{ flex: 1, display: 'grid', placeItems: 'center', textAlign: 'center', borderRadius: 14, background: 'var(--fill-1)', padding: 14, color: 'var(--muted)', fontSize: 13 }}>
                              فكر في الإجابة الأول، وبعدين دوس على «اعرض الإجابة» فوق أو اسحب الكارت.
                            </div>
                          ) : (
                            <div className="flash-face-scroll rich-html" dangerouslySetInnerHTML={{ __html: fc.backHtml }} />
                          )}
                        </div>
                      ))}
                    />
                  </div>
                </div>
              )}
            </motion.div>
          )}
        </AnimatePresence>

        {/* Next / Previous Section Pager Footer (Summary & Practice) */}
        {payload.sections.length > 1 && mode !== 'cards' && (prevSec || nextSec) && (
          <div className="sec-pager">
            {prevSec ? (
              <button
                type="button"
                className="sec-pager-btn"
                onClick={() => selectSection(activeSecIdx - 1)}
              >
                <ChevronRight size={16} />
                <div>
                  <div className="sec-pager-kicker">القسم السابق</div>
                  <div className="sec-pager-title">{prevSec.icon} {prevSec.shortLabel || prevSec.label}</div>
                </div>
              </button>
            ) : <div />}

            {nextSec && (
              <button
                type="button"
                className="sec-pager-btn sec-pager-btn--next"
                onClick={() => selectSection(activeSecIdx + 1)}
              >
                <div style={{ textAlign: 'left' }}>
                  <div className="sec-pager-kicker">القسم التالي</div>
                  <div className="sec-pager-title">{nextSec.icon} {nextSec.shortLabel || nextSec.label}</div>
                </div>
                <ChevronLeft size={16} />
              </button>
            )}
          </div>
        )}
      </div>

      {/* MOBILE SECTION PICKER SHEET */}
      <AnimatePresence>
        {secSheetOpen && (
          <div className="sec-sheet-portal" role="dialog" aria-modal="true" aria-label="اختيار القسم">
            <motion.div
              className="sm-scrim"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setSecSheetOpen(false)}
            />
            <motion.div
              className="sec-sheet-panel"
              initial={{ y: '100%' }}
              animate={{ y: 0 }}
              exit={{ y: '100%' }}
              transition={{ type: 'spring', stiffness: 360, damping: 32 }}
            >
              <div className="sec-sheet-head">
                <span style={{ fontWeight: 800, fontSize: 15, color: 'var(--beige)' }}>
                  أقسام الصفحة ({payload.sections.length})
                </span>
                <button
                  type="button"
                  className="sm-close-btn"
                  onClick={() => setSecSheetOpen(false)}
                  aria-label="إغلاق"
                >
                  <X size={16} />
                </button>
              </div>

              <div className="sec-sheet-list">
                {payload.sections.map((sec, idx) => {
                  const active = idx === activeSecIdx;
                  const sc = sectionCounts(sec);
                  const badgeText = sc.qCnt > 0 ? `${sc.qCnt} سؤال` : sc.sumCnt > 0 ? `${sc.sumCnt} ملخص` : '';
                  return (
                    <button
                      key={sec.id}
                      type="button"
                      className={`exam-sec-btn${active ? ' is-active' : ''}`}
                      onClick={() => selectSection(idx)}
                    >
                      <span className="exam-sec-ico">{sec.icon || '📄'}</span>
                      <span className="exam-sec-lbl">{sec.label}</span>
                      {badgeText && <span className="exam-sec-cnt">{badgeText}</span>}
                    </button>
                  );
                })}
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>

      {/* INTERACTIVE DIAGRAM LIGHTBOX & ZOOM VIEWER */}
      <ImageLightboxModal image={lightboxImg} onClose={() => setLightboxImg(null)} />
    </div>
  );
}
