import { useEffect, useMemo, useState, type CSSProperties } from 'react';
import { Link, useLocation, useNavigate, useSearchParams } from 'react-router-dom';
import { ArrowRight, Search, Eye, EyeOff, RotateCcw, ArrowLeft, Check } from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';
import BlurText from '../components/rb/BlurText';
import CountUp from '../components/rb/CountUp';
import SpotlightCard from '../components/rb/SpotlightCard';
import Stack from '../components/rb/Stack';
import AnimatedList, { type AnimatedListEntry } from '../components/rb/AnimatedList';
import { SegmentedControl, TabPillBar } from '../components/db/MotionPrimitives';
import SummaryRenderer from '../components/pt/SummaryRenderer';
import McqCard from '../components/pt/McqCard';
import WrittenCard from '../components/pt/WrittenCard';
import OralSectionView from '../components/pt/OralSectionView';
import { findExamByRoute } from '../data/catalog';
import { getExamProgress, saveExamProgress, touchLastVisited, type ExamProgressRecord } from '../utils/storage';
import type { ExamPagePayload, FlashcardItem } from '../types/course';

type ViewMode = 'summary' | 'practice' | 'cards';

export default function ExamPage({
  onOpenSearch,
  externalMode,
  onSyncBottomMode,
}: {
  onOpenSearch: () => void;
  externalMode?: ViewMode;
  onSyncBottomMode?: (m: ViewMode) => void;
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
  const [openWritten, setOpenWritten] = useState<Record<string, boolean>>({});
  const [progress, setProgress] = useState<ExamProgressRecord>({ doneIds: {}, mcqAnswers: {}, lastVisitedAt: 0 });

  // Flashcards deck state
  const [deckRevealed, setDeckRevealed] = useState<boolean>(false);
  const [deckIdx, setDeckIdx] = useState<number>(0);
  const [deckNonce, setDeckNonce] = useState<number>(0);

  // Sync mode when controlled from BottomBar
  useEffect(() => {
    if (externalMode && externalMode !== mode) {
      handleModeSwitch(externalMode);
    }
  }, [externalMode]);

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
    setBadgeFilter('all');
    setProgress(getExamProgress(match.exam.route));
    touchLastVisited(match.exam.route);

    fetch(`/data/exams/${match.exam.dataId}.json`)
      .then(r => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((data: ExamPagePayload) => {
        if (!alive) return;
        setPayload(data);

        // Determine smart default mode (summary-first if exam has rich summary/blueprint and few/no questions or query asks)
        const secParam = searchParams.get('sec');
        let idx = 0;
        if (secParam) {
          const foundIdx = data.sections.findIndex(s => s.id === secParam);
          if (foundIdx >= 0) idx = foundIdx;
        }
        setActiveSecIdx(idx);

        const sec = data.sections[idx];
        const hasPractice =
          data.sections.some(s => s.mcqGroups.length > 0 || s.writtenQuestions.length > 0 || s.oralGroups.length > 0);
        const hasSummary = data.sections.some(s => s.summaryCards.length > 0) || (data.clinicalTables?.length ?? 0) > 0;
        const startMode: ViewMode =
          sec && sec.summaryCards.length > 0 && sec.mcqGroups.length === 0 && sec.writtenQuestions.length === 0 && sec.oralGroups.length === 0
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
    if (!payload) return { mcqTotal: 0, mcqAnswered: 0, mcqCorrect: 0, writtenTotal: 0, oralTotal: 0, doneCount: 0 };
    let mcqTotal = 0;
    let mcqCorrect = 0;
    let writtenTotal = 0;
    let oralTotal = 0;
    for (const s of payload.sections) {
      for (const g of s.mcqGroups) {
        for (const q of g.questions) {
          mcqTotal++;
          if (progress.mcqAnswers[q.id] === q.correctIndex) mcqCorrect++;
        }
      }
      writtenTotal += s.writtenQuestions.length;
      for (const og of s.oralGroups) oralTotal += og.questions.length;
    }
    return {
      mcqTotal,
      mcqAnswered: Object.keys(progress.mcqAnswers).length,
      mcqCorrect,
      writtenTotal,
      oralTotal,
      doneCount: Object.keys(progress.doneIds).length,
    };
  }, [payload, progress]);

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
            (w.hook ? `<div class="hook-box"><b>💡 بصمجة:</b> ${w.hook}</div>` : ''),
        });
      }
      for (const g of sec.mcqGroups) {
        for (const q of g.questions) {
          list.push({
            id: q.id,
            category: sec.shortLabel,
            badge: q.badge === 'dr' ? '★ أسئلة الدفعة' : q.badge === 'imp' ? 'مهم' : undefined,
            front: q.text,
            backHtml:
              `<div class="enum-step" style="border-color:var(--green);color:var(--green-text)"><b>✓ الإجابة:</b> ${q.options[q.correctIndex] || ''}</div>` +
              (q.explanation ? `<div class="hook-box"><b>💡 التوضيح:</b> ${q.explanation}</div>` : ''),
          });
        }
      }
    }
    return list;
  }, [payload]);

  const currentSection = payload?.sections[activeSecIdx] ?? payload?.sections[0];

  const handleModeSwitch = (m: ViewMode) => {
    setMode(m);
    onSyncBottomMode?.(m);
    if (payload) {
      const curr = payload.sections[activeSecIdx];
      if (m === 'practice' && curr && curr.mcqGroups.length === 0 && curr.writtenQuestions.length === 0 && curr.oralGroups.length === 0) {
        const firstPracticeIdx = payload.sections.findIndex(
          s => s.mcqGroups.length > 0 || s.writtenQuestions.length > 0 || s.oralGroups.length > 0
        );
        if (firstPracticeIdx >= 0) setActiveSecIdx(firstPracticeIdx);
      } else if (m === 'summary' && curr && curr.summaryCards.length === 0) {
        const firstSummaryIdx = payload.sections.findIndex(s => s.summaryCards.length > 0);
        if (firstSummaryIdx >= 0) setActiveSecIdx(firstSummaryIdx);
      }
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  if (loading) {
    return (
      <div className="cards-stack" style={{ padding: '40px 0', alignItems: 'center' }}>
        <SpotlightCard className="study-card" style={{ width: 'min(480px, 100%)', textAlign: 'center' }}>
          <div className="ex-title-rtl">بنحضّرلك الامتحان والملخصات...</div>
          <p className="ex-subtitle">لحظة واحدة وهتفتح الأسئلة كاملة</p>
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
            <ArrowRight size={15} /> ارجع للصفحة الرئيسية
          </Link>
        </div>
      </SpotlightCard>
    );
  }

  const sidebarItems: AnimatedListEntry[] = payload.sections.map(sec => {
    const qCnt =
      sec.mcqGroups.reduce((a, g) => a + g.questions.length, 0) +
      sec.writtenQuestions.length +
      sec.oralGroups.reduce((a, g) => a + g.questions.length, 0);
    return {
      id: sec.id,
      icon: <span>{sec.icon || '📄'}</span>,
      title: sec.shortLabel || sec.label,
      meta: qCnt > 0 ? `${qCnt}` : sec.summaryCards.length > 0 ? `${sec.summaryCards.length} ملخص` : '',
    };
  });

  const qSearch = query.trim().toLowerCase();

  // Filtered Practice questions for active section
  const filteredMcqGroups = (currentSection?.mcqGroups || [])
    .map(g => ({
      title: g.title,
      questions: g.questions.filter(q => {
        if (badgeFilter !== 'all' && q.badge !== badgeFilter) return false;
        if (!qSearch) return true;
        return `${q.text} ${q.options.join(' ')} ${q.explanation || ''}`.toLowerCase().includes(qSearch);
      }),
    }))
    .filter(g => g.questions.length > 0);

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
    filteredMcqGroups.length > 0 || filteredWritten.length > 0 || filteredOralGroups.length > 0;
  const hasSummaryInSection = (currentSection?.summaryCards.length || 0) > 0 || (payload.clinicalTables?.length || 0) > 0;

  return (
    <div className="exam-workspace">
      {/* DESKTOP SIDE RAIL (Sticky 300px Productivity Panel) */}
      <aside className="exam-sidebar-desktop">
        <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.2)">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <Link to={`/?y=${match.course.year}`} className="chip-btn" style={{ padding: '5px 10px' }}>
              <ArrowRight size={14} /> PT Hub
            </Link>
            <span className="pill pill-muted">المستوى {match.course.year}</span>
          </div>
          <div style={{ direction: 'ltr', textAlign: 'left', fontWeight: 800, fontSize: 16, color: 'var(--beige)' }}>
            {match.course.name}
          </div>
          <p className="ex-subtitle" style={{ marginTop: 3 }}>{match.exam.label}</p>

          {/* Smart Sibling Exam Switcher */}
          {match.course.exams.length > 1 && (
            <div style={{ marginTop: 12, paddingTop: 12, borderTop: '1px solid var(--line)' }}>
              <div style={{ fontSize: 11.5, color: 'var(--muted)', fontWeight: 700, marginBottom: 6 }}>
                امتحانات تانية لنفس المادة:
              </div>
              <div className="cards-stack" style={{ gap: 6 }}>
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
                      <span>{sib.label}</span>
                      <ArrowLeft size={13} />
                    </button>
                  );
                })}
              </div>
            </div>
          )}
        </SpotlightCard>

        {payload.sections.length > 1 && (
          <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.18)">
            <div style={{ fontSize: 13.5, fontWeight: 800, color: 'var(--beige)', marginBottom: 8 }}>
              أقسام المادة ({payload.sections.length})
            </div>
            <div className="pt-rb-list-wrap">
              <AnimatedList
                items={sidebarItems}
                initialSelectedIndex={activeSecIdx}
                onItemSelect={(_, idx) => {
                  setActiveSecIdx(idx);
                  const sec = payload.sections[idx];
                  if (mode === 'summary' && sec.summaryCards.length === 0) handleModeSwitch('practice');
                  if (mode === 'practice' && sec.mcqGroups.length === 0 && sec.writtenQuestions.length === 0 && sec.oralGroups.length === 0 && sec.summaryCards.length > 0) {
                    handleModeSwitch('summary');
                  }
                }}
                frame={false}
                showGradients={false}
                maxHeight={420}
                enableArrowNavigation
                style={
                  {
                    '--al-frame': 'transparent',
                    '--al-tile': 'var(--surface)',
                    '--al-ink': 'var(--text)',
                    '--al-muted': 'var(--muted)',
                    '--al-ring': 'rgba(232,210,181,0.45)',
                    '--al-ring-fill': 'rgba(138,42,31,0.25)',
                    '--al-well': 'rgba(232,210,181,0.1)',
                  } as CSSProperties
                }
              />
            </div>
          </SpotlightCard>
        )}
      </aside>

      {/* MAIN STAGE (Adaptive Full Width) */}
      <div className="exam-main-col" style={{ minWidth: 0, maxWidth: '100%' }}>
        {/* Course Hero Card */}
        <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.22)" style={{ marginBottom: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 10 }}>
            <div className="hero-badge">
              <span className="hero-badge-dot" aria-hidden="true" />
              <span>{payload.badge}</span>
            </div>
            <div style={{ display: 'flex', gap: 6, alignItems: 'center' }}>
              <button type="button" className="chip-btn" onClick={onOpenSearch} style={{ padding: '5px 10px' }}>
                <Search size={13} /> بحث ⌘K
              </button>
              <Link to={`/?y=${match.course.year}`} className="chip-btn mobile-only-nav" style={{ padding: '5px 10px' }}>
                <ArrowRight size={13} /> الرئيسية
              </Link>
            </div>
          </div>

          <BlurText
            text={payload.h1}
            animateBy="words"
            trigger="load"
            direction="top"
            delay={50}
            stepDuration={0.3}
            className="hero-title-rb"
          />

          {payload.subtitle && <p className="hero-sub">{payload.subtitle}</p>}

          <div className="stat-row" style={{ marginTop: 14 }}>
            <div className="db-stat-tile">
              <div className="db-stat-num">
                <CountUp to={payload.sections.length} duration={0.7} />
              </div>
              <div className="db-stat-label">أقسام</div>
            </div>
            <div className="db-stat-tile">
              <div className="db-stat-num">
                <CountUp to={totals.mcqTotal + totals.writtenTotal + totals.oralTotal} duration={1} />
              </div>
              <div className="db-stat-label">سؤال</div>
            </div>
            <div className="db-stat-tile">
              <div className="db-stat-num is-green">
                <span>
                  {totals.mcqTotal > 0
                    ? `${totals.mcqCorrect}/${totals.mcqTotal}`
                    : `${totals.doneCount}/${Math.max(1, totals.writtenTotal + totals.oralTotal)}`}
                </span>
              </div>
              <div className="db-stat-label">إنجازك</div>
            </div>
          </div>

          {/* Mobile Sibling Switcher */}
          {match.course.exams.length > 1 && (
            <div className="mobile-only-nav" style={{ marginTop: 12, paddingTop: 10, borderTop: '1px solid var(--line)' }}>
              <div className="toolbar-chips">
                {match.course.exams.map(sib => (
                  <button
                    key={sib.route}
                    type="button"
                    className={`chip-btn${sib.route === match.exam.route ? ' is-active' : ''}`}
                    style={{ fontSize: 11.5, padding: '5px 10px' }}
                    onClick={() => navigate(sib.route)}
                  >
                    {sib.label}
                  </button>
                ))}
              </div>
            </div>
          )}
        </SpotlightCard>

        {/* CHOOSER HUB (for Electrotherapy Exams chooser page) */}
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

        {/* STICKY TOOLBAR: MODE SWITCH + SECTION TABS (Mobile/Tablet) */}
        {payload.sections.length > 0 && (
          <div style={{ marginBottom: 14, display: 'flex', flexDirection: 'column', gap: 8 }}>
            <SegmentedControl<ViewMode>
              layoutId="examModeSeg"
              value={mode}
              onChange={handleModeSwitch}
              options={[
                { id: 'summary', label: 'الملخصات', icon: '📖' },
                { id: 'practice', label: 'بنك الأسئلة', icon: '✍️' },
                { id: 'cards', label: `كروت (${allFlashcards.length})`, icon: '⚡' },
              ]}
            />

            {payload.sections.length > 1 && mode !== 'cards' && (
              <div className="mobile-only-nav">
                <TabPillBar
                  layoutId="mobSecPills"
                  value={currentSection?.id || ''}
                  onChange={sid => {
                    const i = payload.sections.findIndex(s => s.id === sid);
                    if (i >= 0) setActiveSecIdx(i);
                  }}
                  items={payload.sections.map(s => ({ id: s.id, label: s.shortLabel || s.label, icon: s.icon }))}
                />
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
                  <div className="ex-title-rtl">القسم ده عبارة عن أسئلة مباشرة</div>
                  <p className="ex-subtitle" style={{ margin: '6px 0 12px' }}>انتقل لتبويب «بنك الأسئلة» أو «كروت سريعة» للحل والمراجعة.</p>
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
              {/* Practice Filter & Search Toolbar */}
              <div className="search-bar">
                <Search size={16} style={{ color: 'var(--muted)', flexShrink: 0 }} />
                <input
                  type="search"
                  value={query}
                  onChange={e => setQuery(e.target.value)}
                  placeholder={`ابحث في أسئلة ${currentSection?.shortLabel || match.course.name}...`}
                />
              </div>

              <div className="toolbar-chips">
                <button type="button" className={`chip-btn${badgeFilter === 'all' ? ' is-active' : ''}`} onClick={() => setBadgeFilter('all')}>
                  الكل
                </button>
                <button type="button" className={`chip-btn${badgeFilter === 'dr' ? ' is-active' : ''}`} onClick={() => setBadgeFilter('dr')}>
                  ★ أسئلة الدفعة / متوقع
                </button>
                <button type="button" className={`chip-btn${badgeFilter === 'imp' ? ' is-active' : ''}`} onClick={() => setBadgeFilter('imp')}>
                  مهم
                </button>
                <button type="button" className={`chip-btn${showAllAnswers ? ' is-active' : ''}`} onClick={() => setShowAllAnswers(v => !v)}>
                  {showAllAnswers ? <EyeOff size={14} /> : <Eye size={14} />}
                  <span>{showAllAnswers ? 'إخفاء الحل' : 'إظهار الإجابات'}</span>
                </button>
                <button
                  type="button"
                  className="chip-btn"
                  onClick={() => {
                    setShowAllAnswers(false);
                    updateProgress(() => ({ doneIds: {}, mcqAnswers: {}, lastVisitedAt: Date.now() }));
                  }}
                >
                  <RotateCcw size={13} /> تصفير
                </button>
              </div>

              {!hasPracticeInSection ? (
                <SpotlightCard className="study-card" style={{ textAlign: 'center', padding: 28 }}>
                  <div className="ex-title-rtl">مفيش أسئلة مطابقة هنا</div>
                  <p className="ex-subtitle">جرّب تمسح البحث أو تروح لتبويب «الملخصات».</p>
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
                  <div className="ex-title-rtl">مفيش كروت متاحة للقسم ده</div>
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
      </div>
    </div>
  );
}
