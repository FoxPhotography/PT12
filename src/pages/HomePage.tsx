import { useEffect, useMemo, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { Search, ArrowLeft, BookOpen, CheckCircle2, Flame, Layers, ArrowDown } from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';
import AnimatedContent from '../components/rb/AnimatedContent';
import RotatingText from '../components/rb/RotatingText';
import ScrollVelocity from '../components/rb/ScrollVelocity';
import ShinyText from '../components/rb/ShinyText';
import GlareHover from '../components/rb/GlareHover';
import Magnet from '../components/rb/Magnet';
import CountUp from '../components/rb/CountUp';
import SpotlightCard from '../components/rb/SpotlightCard';
import BorderGlow from '../components/rb/BorderGlow';
import { PivotWordmark } from '../components/pt/PivotBrand';
import { SegmentedControl, TabPillBar } from '../components/db/MotionPrimitives';
import { COURSE_CATALOG, CURRENT_YEAR, YEARS_META, findExamByRoute } from '../data/catalog';
import { readProgressStore } from '../utils/storage';
import type { ExamType } from '../types/course';

const TYPE_FILTERS = [
  { id: 'all', label: 'الكل' },
  { id: 'oral', label: 'عملي وشفوي' },
  { id: 'mid', label: 'ميدتيرم' },
  { id: 'fin', label: 'فاينال' },
  { id: 'rev', label: 'مراجعة' },
];

const EXAM_BADGE_MAP: Record<ExamType, { text: string; cls: string }> = {
  mid: { text: 'ميدتيرم', cls: 'pill-hot' },
  fin: { text: 'فاينال', cls: 'pill-amber' },
  oral: { text: 'عملي/شفوي', cls: 'pill-green' },
  rev: { text: 'مراجعة', cls: 'pill-muted' },
};

export default function HomePage({
  onOpenSearch,
  onOpenMenu,
}: {
  onOpenSearch: () => void;
  onOpenMenu: () => void;
}) {
  const [searchParams, setSearchParams] = useSearchParams();
  const qpYear = Number(searchParams.get('y'));
  const [year, setYear] = useState<1 | 2 | 3 | 4 | 5>(
    qpYear >= 1 && qpYear <= 5 ? (qpYear as 1 | 2 | 3 | 4 | 5) : CURRENT_YEAR
  );
  const [termFilter, setTermFilter] = useState<'all' | '1' | '2'>('all');
  const [typeFilter, setTypeFilter] = useState<string>('all');
  const [hideEmpty, setHideEmpty] = useState<boolean>(true);
  const [localQuery, setLocalQuery] = useState<string>('');

  useEffect(() => {
    if (qpYear >= 1 && qpYear <= 5 && qpYear !== year) {
      setYear(qpYear as 1 | 2 | 3 | 4 | 5);
      setTermFilter('all');
    }
  }, [qpYear, year]);

  const store = useMemo(() => readProgressStore(), []);
  const lastVisited = store.lastRoute ? findExamByRoute(store.lastRoute) : null;
  const yearMeta = YEARS_META.find(y => y.n === year) || YEARS_META[2];

  const stats = useMemo(() => {
    const totalExams = COURSE_CATALOG.reduce((s, c) => s + c.exams.length, 0);
    const activeCourses = COURSE_CATALOG.filter(c => c.exams.length > 0).length;
    const totalTrackedItems = Object.values(store.exams).reduce(
      (s, rec) => s + Object.keys(rec.doneIds).length + Object.keys(rec.mcqAnswers).length,
      0
    );
    return { totalExams, activeCourses, totalTrackedItems };
  }, [store]);

  const yearCourses = useMemo(() => COURSE_CATALOG.filter(c => c.year === year), [year]);

  const termCounts = useMemo(
    () => ({
      t1: yearCourses.filter(c => c.term === 1 && (!hideEmpty || c.exams.length > 0)).length,
      t2: yearCourses.filter(c => c.term === 2 && (!hideEmpty || c.exams.length > 0)).length,
    }),
    [yearCourses, hideEmpty]
  );

  const filteredByTerm = useMemo(() => {
    const q = localQuery.trim().toLowerCase();
    const terms: readonly (1 | 2)[] = termFilter === '1' ? [1] : termFilter === '2' ? [2] : [1, 2];
    return terms.map(term => {
      const list = yearCourses
        .filter(c => c.term === term)
        .map(course => ({
          ...course,
          exams: course.exams.filter(ex => typeFilter === 'all' || ex.type === typeFilter),
        }))
        .filter(c => {
          if (hideEmpty && c.exams.length === 0) return false;
          if (!q) return true;
          const hay = `${c.name} ${c.shortTag || ''} ${c.exams.map(e => `${e.label} ${e.note}`).join(' ')}`.toLowerCase();
          return hay.includes(q);
        });
      return { term, courses: list };
    });
  }, [yearCourses, termFilter, typeFilter, hideEmpty, localQuery]);

  const handleSelectYear = (y: 1 | 2 | 3 | 4 | 5) => {
    setYear(y);
    setTermFilter('all');
    setSearchParams({ y: String(y) });
  };

  const scrollToExplorer = () => {
    const el = document.getElementById('courses-explorer');
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  let cardSeq = 0;

  return (
    <div className="pivot-home-page">
      {/* 1. ARCHITECTURAL EDITORIAL HERO STAGE */}
      <section className="pivot-hero" aria-label="واجهة المنصة">
        {/* Subtle Goniometer Arc Watermark matching brand poster/OG motifs */}
        <svg
          className="pivot-hero-gonio"
          viewBox="0 0 360 360"
          fill="none"
          aria-hidden="true"
        >
          <circle cx="180" cy="180" r="168" stroke="rgba(251,230,206,0.09)" strokeWidth="1" strokeDasharray="3 7" />
          <circle cx="180" cy="180" r="134" stroke="rgba(251,230,206,0.07)" strokeWidth="1" />
          <circle cx="180" cy="180" r="88" stroke="rgba(181,195,147,0.09)" strokeWidth="1" />
          <path d="M180 12V50M180 310V348M12 180H50M310 180H348" stroke="rgba(251,230,206,0.11)" strokeWidth="1.2" />
        </svg>

        <div className="pivot-hero-grid">
          {/* RTL Lead Column (Right): Standalone Prominent Wordmark + Kinetic Headline + Actions */}
          <div className="pivot-hero-lead">
            <AnimatedContent
              trigger="mount"
              direction="vertical"
              reverse={true}
              distance={26}
              blur={6}
              duration={0.65}
              ease="power3.out"
            >
              <div className="pivot-eyebrow-pill">
                <ShinyText
                  text="كلية العلاج الطبيعي · جامعة كفر الشيخ · PT12"
                  color="#b6b1a3"
                  shineColor="#fbe6ce"
                  speed={3.5}
                />
              </div>

              <div className="pivot-hero-brand" dir="ltr">
                <PivotWordmark className="pivot-hero-wordmark" />
              </div>
            </AnimatedContent>

            <AnimatedContent
              trigger="mount"
              direction="vertical"
              reverse={true}
              distance={32}
              blur={6}
              delay={0.08}
              duration={0.7}
              ease="power3.out"
            >
              <h1 className="pivot-hero-headline">
                <span>لمّ المنهج في </span>
                <RotatingText
                  texts={['العملي والشفوي', 'الميدتيرم', 'الفاينال', 'ليلة الامتحان']}
                  splitBy="words"
                  direction="down"
                  rotationInterval={2600}
                  staggerDuration={0.04}
                  mainClassName="pivot-rotating-pill"
                />
              </h1>

              <p className="pivot-hero-sub">
                ملخصات سكاشن، لجان الشفوي بالترتيب، وبنوك MCQ بالشرح — مفتوحة مباشرة من غير تسجيل.
              </p>
            </AnimatedContent>

            <AnimatedContent
              trigger="mount"
              direction="vertical"
              reverse={true}
              distance={26}
              delay={0.16}
              duration={0.65}
              ease="power3.out"
            >
              <div className="pivot-hero-actions">
                <Magnet padding={34} magnetStrength={4}>
                  <button
                    type="button"
                    className="pivot-cta-primary"
                    onClick={scrollToExplorer}
                  >
                    <span>ابدأ المذاكرة دلوقتي</span>
                    <ArrowDown size={16} />
                  </button>
                </Magnet>

                <button
                  type="button"
                  className="pivot-cta-secondary"
                  onClick={onOpenMenu}
                >
                  <Layers size={15} />
                  <span>فهرس المواد</span>
                </button>

                <button
                  type="button"
                  className="pivot-cta-ghost"
                  onClick={onOpenSearch}
                >
                  <Search size={15} />
                  <span>بحث شامل</span>
                </button>
              </div>
            </AnimatedContent>
          </div>

          {/* RTL Spotlight Column (Left): GlareHover Featured Pass + CountUp Metrics */}
          <AnimatedContent
            trigger="mount"
            direction="vertical"
            reverse={true}
            distance={36}
            blur={6}
            delay={0.12}
            duration={0.75}
            ease="power3.out"
            className="pivot-hero-stage-col"
          >
            <BorderGlow
              glowColor="34 45 81"
              backgroundColor="#2c2d27"
              borderRadius={20}
              colors={['#8a2a1f', '#fbe6ce', '#b5c393']}
              fillOpacity={0.16}
            >
              <GlareHover
                glareColor="#fbe6ce"
                glareOpacity={0.18}
                glareAngle={-30}
                width="100%"
                height="auto"
                background="transparent"
                borderColor="transparent"
                borderRadius="20px"
                style={{ display: 'block', width: '100%' }}
              >
                <Link
                  to={lastVisited ? lastVisited.exam.route : '/year-3/therapeutic-exercise/oral'}
                  className="pivot-featured-pass"
                >
                  <div className="pivot-featured-top">
                    <span className="pivot-featured-kicker">
                      <Flame size={13} />
                      <span>
                        {lastVisited ? 'كمّل من آخر مكان وقفت فيه' : 'الأكثر طلباً الآن · المستوى التالت'}
                      </span>
                    </span>
                    <ArrowLeft size={17} className="pivot-featured-arrow" />
                  </div>

                  <div className="pivot-featured-title">
                    {lastVisited
                      ? `${lastVisited.course.name} — ${lastVisited.exam.label}`
                      : 'Therapeutic Exercises II — عملي وشفوي شامل'}
                  </div>

                  <div className="pivot-featured-meta">
                    {lastVisited ? (
                      <>
                        <span className="pill pill-muted">{lastVisited.course.shortTag || `المستوى ${lastVisited.course.year}`}</span>
                        <span className="pill pill-green">اضغط للمتابعة فوراً</span>
                      </>
                    ) : (
                      <>
                        <span className="pill pill-green">43 كارت شفوي</span>
                        <span className="pill pill-amber">50 MCQ</span>
                        <span className="pill pill-muted">11 سكشن + 6 لوحات</span>
                      </>
                    )}
                  </div>
                </Link>
              </GlareHover>
            </BorderGlow>

            <div className="pivot-hero-metrics">
              <div className="pivot-metric-cell">
                <strong className="pivot-metric-val">
                  <CountUp to={stats.totalExams} duration={0.85} />
                </strong>
                <span className="pivot-metric-lbl">صفحة متاحة</span>
              </div>
              <div className="pivot-metric-cell">
                <strong className="pivot-metric-val is-sage">
                  <CountUp to={stats.activeCourses} duration={0.85} />
                </strong>
                <span className="pivot-metric-lbl">مادة مفعّلة</span>
              </div>
              <div className="pivot-metric-cell">
                <strong className="pivot-metric-val is-accent">
                  <CountUp to={stats.totalTrackedItems} duration={0.85} />
                </strong>
                <span className="pivot-metric-lbl">سؤال أنجزته</span>
              </div>
            </div>
          </AnimatedContent>
        </div>
      </section>

      {/* 2. SCROLL-REACTIVE VELOCITY RIBBON */}
      <div className="pivot-velocity-band" dir="ltr" aria-hidden="true">
        <ScrollVelocity
          texts={[
            'PIVOT · PT12 · KAFRELSHEIKH PHYSICAL THERAPY',
            'THEREX II · CARDIOPULMONARY · PATHOLOGY · RADIOLOGY · IMMUNOLOGY',
          ]}
          velocity={28}
          numCopies={4}
          separator="—"
          gap={26}
          fadeEdges
          pauseOnHover
          outlineAlternate
          skewWithVelocity={1.4}
          fontSize="clamp(0.95rem, 1.9vw, 1.4rem)"
          fontWeight={800}
          color="rgba(251, 230, 206, 0.24)"
        />
      </div>

      {/* 3. ACADEMIC LEVEL RAIL + FILTER DOCK + SLIDE-DOWN COURSE DIRECTORY */}
      <section id="courses-explorer" className="pivot-explorer-section">
        <AnimatedContent
          trigger="mount"
          direction="vertical"
          reverse={true}
          distance={26}
          blur={4}
          delay={0.2}
          duration={0.6}
          ease="power3.out"
        >
          <div className="pivot-explorer-head">
            <div>
              <div className="pivot-section-kicker">اختار دفعتك والمستوى الدراسي</div>
              <h2 className="pivot-explorer-title">
                مواد {yearMeta.name}
                <span className="pivot-explorer-sub"> · {yearCourses.filter(c => c.exams.length > 0).length} مادة مفعّلة</span>
              </h2>
            </div>

            <button
              type="button"
              className="chip-btn"
              style={{ fontSize: 12 }}
              onClick={onOpenMenu}
            >
              <Layers size={14} />
              <span>القائمة الكاملة من اليمين</span>
            </button>
          </div>

          {/* 5-Tile Academic Level Rail */}
          <div className="pivot-year-rail" role="tablist" aria-label="اختيار المستوى الدراسي">
            {YEARS_META.map(ym => {
              const active = ym.n === year;
              const pageCnt = COURSE_CATALOG.filter(c => c.year === ym.n).reduce((s, c) => s + c.exams.length, 0);
              return (
                <button
                  key={ym.n}
                  type="button"
                  role="tab"
                  aria-selected={active}
                  className={`pivot-year-tile${active ? ' is-active' : ''}`}
                  onClick={() => handleSelectYear(ym.n)}
                >
                  {active && (
                    <motion.span
                      layoutId="pivotYearActiveBg"
                      className="pivot-year-active-bg"
                      transition={{ type: 'spring', stiffness: 360, damping: 30 }}
                    />
                  )}
                  <span className="pivot-year-tile-inner">
                    <span className="pivot-year-top">
                      <span className="pivot-year-num">0{ym.n}</span>
                      <span className="pivot-year-badge">
                        {ym.n === CURRENT_YEAR && <span className="pivot-live-dot" aria-hidden="true" />}
                        <span>{pageCnt ? `${pageCnt} صفحة` : 'قريباً'}</span>
                      </span>
                    </span>
                    <span className="pivot-year-label">{ym.name}</span>
                  </span>
                </button>
              );
            })}
          </div>

          {/* Streamlined Filter Dock */}
          <div className="pivot-filter-dock">
            <div className="pivot-filter-row-main">
              <SegmentedControl<'all' | '1' | '2'>
                layoutId="homeTermSeg"
                value={termFilter}
                onChange={setTermFilter}
                options={[
                  { id: 'all', label: `الكل (${termCounts.t1 + termCounts.t2})` },
                  { id: '1', label: `الترم الأول (${termCounts.t1})` },
                  { id: '2', label: `الترم التاني (${termCounts.t2})` },
                ]}
              />

              <div className="search-bar">
                <Search size={16} style={{ color: 'var(--muted)', flexShrink: 0 }} />
                <input
                  type="search"
                  value={localQuery}
                  onChange={e => setLocalQuery(e.target.value)}
                  placeholder={`فلتر سريع في مواد ${yearMeta.name}...`}
                  aria-label="فلترة المواد"
                />
              </div>
            </div>

            <div className="pivot-filter-row-sub">
              <TabPillBar
                items={TYPE_FILTERS}
                value={typeFilter}
                onChange={setTypeFilter}
                layoutId="homeTypePill"
              />
              <button
                type="button"
                className={`chip-btn${!hideEmpty ? ' is-active' : ''}`}
                style={{ padding: '6px 12px', fontSize: 11.5, whiteSpace: 'nowrap' }}
                onClick={() => setHideEmpty(v => !v)}
              >
                {hideEmpty ? 'عرض كل اللايحة' : 'المواد المفعلة فقط'}
              </button>
            </div>
          </div>
        </AnimatedContent>

        {/* Framer Motion Slide-Down Staggered Course Bento Grid */}
        <AnimatePresence mode="wait">
          <motion.div
            key={`${year}-${termFilter}-${typeFilter}-${hideEmpty}-${localQuery}`}
            initial={{ opacity: 0, y: -12 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: 8 }}
            transition={{ duration: 0.2 }}
          >
            {filteredByTerm.every(t => t.courses.length === 0) ? (
              <SpotlightCard className="study-card" style={{ textAlign: 'center', padding: 38 }}>
                <div style={{ fontSize: 16, fontWeight: 800, color: 'var(--beige)' }}>
                  مفيش مواد مفعلة في الاختيار ده حالياً
                </div>
                <p className="ex-subtitle" style={{ marginTop: 6 }}>
                  جرّب اختيار مستوى تاني من الشريط أو اضغط «عرض كل اللايحة» لاستعراض كل مواد الترم.
                </p>
                {hideEmpty && (
                  <div style={{ marginTop: 14 }}>
                    <button type="button" className="chip-btn is-active" onClick={() => setHideEmpty(false)}>
                      عرض كل مواد اللايحة
                    </button>
                  </div>
                )}
              </SpotlightCard>
            ) : (
              filteredByTerm.map(
                ({ term, courses }) =>
                  courses.length > 0 && (
                    <div key={term} className="pivot-term-block">
                      <div className="sec-heading">
                        <span>
                          <BookOpen size={15} style={{ verticalAlign: 'middle', marginLeft: 6 }} />
                          {yearMeta.name} — {term === 1 ? 'الترم الأول' : 'الترم التاني'}
                        </span>
                        <span className="sec-sub">{courses.length} مادة</span>
                      </div>

                      <div className="pivot-course-grid">
                        {courses.map(course => {
                          cardSeq += 1;
                          const idxNum = String(cardSeq).padStart(2, '0');
                          const staggerDelay = Math.min((cardSeq - 1) * 0.045, 0.32);

                          const trackedTotal = course.exams.reduce((sum, ex) => {
                            const rec = store.exams[ex.route];
                            return rec
                              ? sum + Object.keys(rec.doneIds).length + Object.keys(rec.mcqAnswers).length
                              : sum;
                          }, 0);
                          const hasProgress = trackedTotal > 0;

                          return (
                            <motion.div
                              key={course.id}
                              initial={{ opacity: 0, y: -22, filter: 'blur(4px)' }}
                              animate={{ opacity: 1, y: 0, filter: 'blur(0px)' }}
                              transition={{
                                duration: 0.34,
                                delay: staggerDelay,
                                ease: [0.22, 1, 0.36, 1],
                              }}
                            >
                              <SpotlightCard
                                className="study-card pivot-course-card"
                                spotlightColor={hasProgress ? 'rgba(181,195,147,0.2)' : 'rgba(251,230,206,0.16)'}
                                intensity={0.12}
                              >
                                <div id={`course-${course.id}`} className="pivot-course-head">
                                  <div className="pivot-course-meta">
                                    <span className="pivot-course-idx">{idxNum}</span>
                                    {course.shortTag && <span className="pill pill-muted">{course.shortTag}</span>}
                                  </div>
                                  {hasProgress && (
                                    <span className="pivot-done-badge">
                                      <CheckCircle2 size={13} />
                                      <span>{trackedTotal} منجز</span>
                                    </span>
                                  )}
                                </div>

                                <div className="pivot-course-title">{course.name}</div>

                                {course.exams.length === 0 ? (
                                  <div className="pill pill-muted" style={{ marginTop: 10 }}>
                                    قريباً — لم تُرفع امتحانات بعد
                                  </div>
                                ) : (
                                  <div className="cards-stack" style={{ gap: 7, marginTop: 12 }}>
                                    {course.exams.map(ex => {
                                      const badge = EXAM_BADGE_MAP[ex.type];
                                      const inner = (
                                        <>
                                          <div style={{ minWidth: 0, flex: 1 }}>
                                            <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
                                              <span className={`pill ${badge.cls}`}>{badge.text}</span>
                                              <span style={{ fontWeight: 800, fontSize: 13.5, color: 'var(--beige)' }}>
                                                {ex.label}
                                              </span>
                                            </div>
                                            <div className="exam-link-note">{ex.note}</div>
                                          </div>
                                          <ArrowLeft size={15} className="pivot-row-arrow" />
                                        </>
                                      );
                                      return ex.standalone ? (
                                        <a key={ex.route} href={ex.route} className="exam-link-row pivot-exam-row">
                                          {inner}
                                        </a>
                                      ) : (
                                        <Link key={ex.route} to={ex.route} className="exam-link-row pivot-exam-row">
                                          {inner}
                                        </Link>
                                      );
                                    })}
                                  </div>
                                )}
                              </SpotlightCard>
                            </motion.div>
                          );
                        })}
                      </div>
                    </div>
                  )
              )
            )}
          </motion.div>
        </AnimatePresence>
      </section>

      {/* 4. CLEAN STANDALONE WORDMARK FOOTER */}
      <footer className="pivot-home-footer">
        <div className="pivot-footer-brand" dir="ltr">
          <PivotWordmark height={32} />
        </div>
        <p className="pivot-footer-copy">كلية العلاج الطبيعي · جامعة كفر الشيخ · دفعة PT12</p>
        <button type="button" className="chip-btn" onClick={onOpenMenu}>
          فتح قائمة المواد
        </button>
      </footer>
    </div>
  );
}
