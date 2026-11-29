import { useMemo, useState, type CSSProperties } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { Search, ArrowLeft, BookOpen, CheckCircle2, Flame } from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';
import BlurText from '../components/rb/BlurText';
import CountUp from '../components/rb/CountUp';
import SpotlightCard from '../components/rb/SpotlightCard';
import BorderGlow from '../components/rb/BorderGlow';
import AnimatedList, { type AnimatedListEntry } from '../components/rb/AnimatedList';
import { TabPillBar } from '../components/db/MotionPrimitives';
import { COURSE_CATALOG, CURRENT_YEAR, YEARS_META, findExamByRoute } from '../data/catalog';
import { readProgressStore } from '../utils/storage';
import type { ExamType } from '../types/course';

const TYPE_FILTERS = [
  { id: 'all', label: 'الكل' },
  { id: 'mid', label: 'ميدتيرم' },
  { id: 'fin', label: 'فاينال' },
  { id: 'oral', label: 'عملي وشفوي' },
  { id: 'rev', label: 'مراجعة' },
];

const EXAM_BADGE_MAP: Record<ExamType, { text: string; cls: string }> = {
  mid: { text: 'ميدتيرم', cls: 'pill-hot' },
  fin: { text: 'فاينال', cls: 'pill-amber' },
  oral: { text: 'عملي/شفوي', cls: 'pill-green' },
  rev: { text: 'مراجعة', cls: 'pill-muted' },
};

export default function HomePage({ onOpenSearch }: { onOpenSearch: () => void }) {
  const [searchParams, setSearchParams] = useSearchParams();
  const initialYear = Number(searchParams.get('y')) || CURRENT_YEAR;
  const [year, setYear] = useState<1 | 2 | 3 | 4 | 5>(
    initialYear >= 1 && initialYear <= 5 ? (initialYear as 1 | 2 | 3 | 4 | 5) : CURRENT_YEAR
  );
  const [typeFilter, setTypeFilter] = useState<string>('all');
  const [hideEmpty, setHideEmpty] = useState<boolean>(true);
  const [localQuery, setLocalQuery] = useState<string>('');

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

  const filteredByTerm = useMemo(() => {
    const q = localQuery.trim().toLowerCase();
    return ([1, 2] as const).map(term => {
      const list = yearCourses
        .filter(c => c.term === term)
        .map(course => {
          const filteredExams = course.exams.filter(ex => typeFilter === 'all' || ex.type === typeFilter);
          return { ...course, exams: filteredExams };
        })
        .filter(c => {
          if (hideEmpty && c.exams.length === 0) return false;
          if (!q) return true;
          const hay = `${c.name} ${c.shortTag || ''} ${c.exams.map(e => `${e.label} ${e.note}`).join(' ')}`.toLowerCase();
          return hay.includes(q);
        });
      return { term, courses: list };
    });
  }, [yearCourses, typeFilter, hideEmpty, localQuery]);

  const levelListItems: AnimatedListEntry[] = useMemo(
    () =>
      YEARS_META.map(ym => {
        const pageCount = COURSE_CATALOG.filter(c => c.year === ym.n).reduce((s, c) => s + c.exams.length, 0);
        return {
          id: ym.n,
          title: ym.name,
          description: ym.n === CURRENT_YEAR ? 'المستوى الحالي (الدفعة)' : ym.ghostWord,
          meta: pageCount ? `${pageCount} صفحة` : 'قريباً',
        };
      }),
    []
  );

  const handleSelectYear = (y: 1 | 2 | 3 | 4 | 5) => {
    setYear(y);
    setSearchParams({ y: String(y) });
  };

  return (
    <div>
      {/* BENTO HERO (Responsive 2-Col on Desktop, 1-Col on Mobile) */}
      <div className="home-hero-bento">
        <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.22)" intensity={0.14}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 12 }}>
            <div className="hero-badge">
              <span className="hero-badge-dot" aria-hidden="true" />
              <span>PT HUB · كلية العلاج الطبيعي كفر الشيخ</span>
            </div>
            <button type="button" className="chip-btn" onClick={onOpenSearch}>
              <Search size={14} /> بحث سريع ⌘K
            </button>
          </div>

          <BlurText
            text="لم المنهج ف السريع"
            animateBy="words"
            trigger="load"
            direction="top"
            delay={55}
            stepDuration={0.3}
            className="hero-title-rb"
          />

          <p className="hero-sub">
            ملخصات منظمة، بنوك MCQ و Enumerate بالشرح، محاكي لجان الشفوي، وكروت مراجعة سريعة — اختار المستوى والمادة وابدأ فوراً.
          </p>

          <div className="stat-row" style={{ marginTop: 18 }}>
            <div className="db-stat-tile">
              <div className="db-stat-num">
                <CountUp to={stats.totalExams} duration={1} />
              </div>
              <div className="db-stat-label">صفحة امتحان</div>
            </div>
            <div className="db-stat-tile">
              <div className="db-stat-num">
                <CountUp to={stats.activeCourses} duration={0.9} />
              </div>
              <div className="db-stat-label">مادة مفعّلة</div>
            </div>
            <div className="db-stat-tile">
              <div className="db-stat-num is-green">
                <CountUp to={stats.totalTrackedItems} duration={0.9} />
              </div>
              <div className="db-stat-label">سؤال أنجزته</div>
            </div>
          </div>

          {/* Resume Last Studied Banner OR Tomorrow's Highlight */}
          <div style={{ marginTop: 14 }}>
            <BorderGlow
              glowColor="34 45 81"
              backgroundColor="#33342d"
              borderRadius={16}
              colors={['#8a2a1f', '#e8d2b5', '#c2d09f']}
              fillOpacity={0.18}
            >
              <Link
                to={lastVisited ? lastVisited.exam.route : '/year-3/pathology/quiz-ch3-4'}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  gap: 10,
                  padding: '13px 16px',
                  textDecoration: 'none',
                  color: 'var(--text)',
                }}
              >
                <div style={{ minWidth: 0 }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--green-text)', fontWeight: 800 }}>
                    <Flame size={13} />
                    <span>{lastVisited ? 'كمّل من آخر مكان وقفت فيه' : 'أحدث مراجعة مضافة (المستوى التالت)'}</span>
                  </div>
                  <div style={{ fontSize: 14.5, fontWeight: 800, marginTop: 2, color: 'var(--beige)' }}>
                    {lastVisited
                      ? `${lastVisited.course.name} — ${lastVisited.exam.label}`
                      : 'Pathology II — مراجعة كويز Ch 3 & 4 (49 سؤال Enumerate)'}
                  </div>
                </div>
                <ArrowLeft size={18} style={{ color: 'var(--beige)', flexShrink: 0 }} />
              </Link>
            </BorderGlow>
          </div>
        </SpotlightCard>

        {/* Right/Secondary Bento Card: Level Switcher using React-Bits AnimatedList */}
        <SpotlightCard className="study-card" spotlightColor="rgba(194,208,159,0.18)" intensity={0.12}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <span style={{ fontSize: 15, fontWeight: 800, color: 'var(--beige)' }}>اختار المستوى الدراسي</span>
            <span className="pill pill-hot">{yearMeta.name}</span>
          </div>

          <div className="pt-rb-list-wrap">
            <AnimatedList
              items={levelListItems}
              initialSelectedIndex={year - 1}
              onItemSelect={(_, idx) => handleSelectYear((idx + 1) as 1 | 2 | 3 | 4 | 5)}
              frame={false}
              showGradients={false}
              animation="fade"
              enableArrowNavigation
              style={
                {
                  '--al-frame': 'transparent',
                  '--al-tile': 'var(--surface)',
                  '--al-tile-edge': 'rgba(232,210,181,0.12)',
                  '--al-tile-highlight': 'rgba(232,210,181,0.08)',
                  '--al-ink': 'var(--text)',
                  '--al-muted': 'var(--muted)',
                  '--al-ring': 'rgba(232,210,181,0.5)',
                  '--al-ring-fill': 'rgba(138,42,31,0.22)',
                  '--al-well': 'rgba(232,210,181,0.12)',
                } as CSSProperties
              }
            />
          </div>
        </SpotlightCard>
      </div>

      {/* FILTER & SEARCH BAR FOR COURSES */}
      <div className="cards-stack" style={{ marginBottom: 16 }}>
        <div className="bento-2">
          <TabPillBar
            items={TYPE_FILTERS}
            value={typeFilter}
            onChange={setTypeFilter}
            layoutId="homeTypePill"
          />

          <div className="search-bar">
            <Search size={17} style={{ color: 'var(--muted)', flexShrink: 0 }} />
            <input
              type="search"
              value={localQuery}
              onChange={e => setLocalQuery(e.target.value)}
              placeholder={`ابحث في مواد ${yearMeta.name}...`}
              aria-label="فلترة المواد"
            />
            <button
              type="button"
              className={`chip-btn${!hideEmpty ? ' is-active' : ''}`}
              style={{ padding: '5px 10px', fontSize: 11.5 }}
              onClick={() => setHideEmpty(v => !v)}
            >
              {hideEmpty ? 'عرض كل المواد' : 'المواد المفعلة فقط'}
            </button>
          </div>
        </div>
      </div>
      {/* COURSE GRID BY TERM */}
      <AnimatePresence mode="wait">
        <motion.div
          key={`${year}-${typeFilter}`}
          initial={{ opacity: 0, y: 8 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -6 }}
          transition={{ duration: 0.2 }}
        >
          {filteredByTerm.every(t => t.courses.length === 0) ? (
            <SpotlightCard className="study-card" style={{ textAlign: 'center', padding: 36 }}>
              <div style={{ fontSize: 16, fontWeight: 800, color: 'var(--beige)' }}>
                لسه مفيش امتحانات مرفوعة للمستوى ده أو الفلتر ده
              </div>
              <p className="ex-subtitle" style={{ marginTop: 6 }}>
                تقدر تقلّب المستوى أو تدوس على «عرض كل المواد» عشان تشوف خريطة اللايحة.
              </p>
            </SpotlightCard>
          ) : (
            filteredByTerm.map(
              ({ term, courses }) =>
                courses.length > 0 && (
                  <div key={term} style={{ marginBottom: 24 }}>
                    <div className="sec-heading">
                      <span>
                        <BookOpen size={16} style={{ verticalAlign: 'middle', marginLeft: 6 }} />
                        {term === 1 ? 'الترم الأول' : 'الترم التاني'}
                      </span>
                      <span className="sec-sub">{courses.length} مادة</span>
                    </div>

                    <div className="course-grid">
                      {courses.map(course => {
                        const hasProgress = course.exams.some(ex => {
                          const rec = store.exams[ex.route];
                          return rec && (Object.keys(rec.doneIds).length > 0 || Object.keys(rec.mcqAnswers).length > 0);
                        });
                        return (
                          <SpotlightCard
                            key={course.id}
                            className={`study-card${course.exams.length > 0 ? '' : ''}`}
                            spotlightColor={hasProgress ? 'rgba(194,208,159,0.22)' : 'rgba(232,210,181,0.2)'}
                            intensity={0.13}
                          >
                            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8, marginBottom: 10 }}>
                              <div style={{ direction: 'ltr', textAlign: 'left', fontWeight: 800, fontSize: 15.5, color: 'var(--text)' }}>
                                {course.name}
                              </div>
                              <div style={{ display: 'flex', gap: 4, alignItems: 'center', flexShrink: 0 }}>
                                {course.shortTag && <span className="pill pill-muted">{course.shortTag}</span>}
                                {hasProgress && <CheckCircle2 size={15} style={{ color: 'var(--green-text)' }} />}
                              </div>
                            </div>

                            {course.exams.length === 0 ? (
                              <div className="pill pill-muted">لسه مفيش امتحانات مرفوعة</div>
                            ) : (
                              <div className="cards-stack" style={{ gap: 7 }}>
                                {course.exams.map(ex => {
                                  const badge = EXAM_BADGE_MAP[ex.type];
                                  return (
                                    <Link key={ex.route} to={ex.route} className="exam-link-row">
                                      <div style={{ minWidth: 0 }}>
                                        <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
                                          <span className={`pill ${badge.cls}`}>{badge.text}</span>
                                          <span style={{ fontWeight: 800, fontSize: 13.5, color: 'var(--beige)' }}>{ex.label}</span>
                                        </div>
                                        <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 3, lineHeight: 1.5 }}>
                                          {ex.note}
                                        </div>
                                      </div>
                                      <ArrowLeft size={15} style={{ color: 'var(--muted)', flexShrink: 0 }} />
                                    </Link>
                                  );
                                })}
                              </div>
                            )}
                          </SpotlightCard>
                        );
                      })}
                    </div>
                  </div>
                )
            )
          )}
        </motion.div>
      </AnimatePresence>
    </div>
  );
}
