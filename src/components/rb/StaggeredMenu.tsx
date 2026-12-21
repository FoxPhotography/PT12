import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { AnimatePresence, motion } from 'motion/react';
import { X, ArrowLeft, BookOpen, Flame, ChevronDown } from 'lucide-react';
import { COURSE_CATALOG, CURRENT_YEAR, YEARS_META, findExamByRoute } from '../../data/catalog';
import { readProgressStore } from '../../utils/storage';
import PivotBrand from '../pt/PivotBrand';
import type { ExamType } from '../../types/course';
import './StaggeredMenu.css';

const EXAM_BADGE_MAP: Record<ExamType, { text: string; cls: string }> = {
  mid: { text: 'ميدتيرم', cls: 'pill-hot' },
  fin: { text: 'فاينال', cls: 'pill-amber' },
  oral: { text: 'عملي/شفوي', cls: 'pill-green' },
  rev: { text: 'مراجعة', cls: 'pill-muted' },
};

export interface StaggeredMenuProps {
  open: boolean;
  onClose: () => void;
  activeYear: 1 | 2 | 3 | 4 | 5;
  onSelectYear: (y: 1 | 2 | 3 | 4 | 5) => void;
  currentRoute?: string;
}

/**
 * React-Bits inspired StaggeredMenu Drawer (RTL right-anchored):
 * Multi-layer burgundy + olive curtain entrance with staggered level/course cascade.
 */
export default function StaggeredMenu({
  open,
  onClose,
  activeYear,
  onSelectYear,
  currentRoute,
}: StaggeredMenuProps) {
  const [drawerYear, setDrawerYear] = useState<1 | 2 | 3 | 4 | 5>(activeYear);
  const [expandedCourseId, setExpandedCourseId] = useState<string | null>(null);

  useEffect(() => {
    setDrawerYear(activeYear);
  }, [activeYear]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    window.addEventListener('keydown', onKey);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKey);
    };
  }, [open, onClose]);

  const store = useMemo(() => (open ? readProgressStore() : { exams: {}, lastRoute: undefined }), [open]);
  const lastVisited = store.lastRoute ? findExamByRoute(store.lastRoute) : null;

  const activeByTerm = useMemo(() => {
    const list = COURSE_CATALOG.filter(c => c.year === drawerYear && c.exams.length > 0);
    return ([1, 2] as const).map(term => ({
      term,
      courses: list.filter(c => c.term === term),
    }));
  }, [drawerYear]);

  // Auto-expand the course matching currentRoute when drawer opens
  useEffect(() => {
    if (!open || !currentRoute) return;
    const match = findExamByRoute(currentRoute);
    if (match) {
      setDrawerYear(match.course.year);
      setExpandedCourseId(match.course.id);
    }
  }, [open, currentRoute]);

  let itemIdx = 0;

  return (
    <AnimatePresence>
      {open && (
        <div className="sm-portal" role="dialog" aria-modal="true" aria-label="قائمة المواد والمستويات">
          {/* Backdrop Scrim */}
          <motion.div
            className="sm-scrim"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.22 }}
            onClick={onClose}
          />

          {/* React-Bits Multi-Layer Staggered Curtains (Right-anchored RTL) */}
          <motion.div
            className="sm-prelayer sm-prelayer--maroon"
            initial={{ x: '100%' }}
            animate={{ x: '0%' }}
            exit={{ x: '100%' }}
            transition={{ duration: 0.32, ease: [0.22, 1, 0.36, 1] }}
            aria-hidden="true"
          />
          <motion.div
            className="sm-prelayer sm-prelayer--olive"
            initial={{ x: '100%' }}
            animate={{ x: '0%' }}
            exit={{ x: '100%' }}
            transition={{ duration: 0.34, delay: 0.05, ease: [0.22, 1, 0.36, 1] }}
            aria-hidden="true"
          />

          {/* Main Interactive Drawer Panel */}
          <motion.aside
            className="sm-panel"
            initial={{ x: '100%' }}
            animate={{ x: '0%' }}
            exit={{ x: '100%' }}
            transition={{ duration: 0.36, delay: 0.09, ease: [0.22, 1, 0.36, 1] }}
          >
            {/* Header */}
            <div className="sm-header">
              <Link to="/" onClick={onClose} className="sm-brand-link">
                <PivotBrand size="sm" showTag />
              </Link>
              <button
                type="button"
                className="sm-close-btn"
                onClick={onClose}
                aria-label="إغلاق القائمة"
              >
                <X size={18} />
              </button>
            </div>

            {/* Scrollable Body */}
            <div className="sm-scroll">
              {/* Quick Resume */}
              <motion.div
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.18, duration: 0.25 }}
              >
                <Link
                  to={lastVisited ? lastVisited.exam.route : '/year-3/therapeutic-exercise/oral'}
                  onClick={onClose}
                  className="sm-resume-card"
                >
                  <div className="sm-resume-kicker">
                    <Flame size={12} />
                    <span>{lastVisited ? 'كمّل آخر مذاكرة' : 'الأكثر أهمية الآن'}</span>
                  </div>
                  <div className="sm-resume-title">
                    {lastVisited
                      ? `${lastVisited.course.name} — ${lastVisited.exam.label}`
                      : 'Therapeutic Exercises II — عملي وشفوي شامل'}
                  </div>
                </Link>
              </motion.div>

              {/* Level Switcher Pills */}
              <div className="sm-section-label">اختار المستوى</div>
              <div className="sm-year-pills">
                {YEARS_META.map(ym => {
                  const isActive = ym.n === drawerYear;
                  const count = COURSE_CATALOG.filter(c => c.year === ym.n).reduce((s, c) => s + c.exams.length, 0);
                  return (
                    <button
                      key={ym.n}
                      type="button"
                      className={`sm-year-pill${isActive ? ' is-active' : ''}`}
                      onClick={() => {
                        setDrawerYear(ym.n);
                        onSelectYear(ym.n);
                        setExpandedCourseId(null);
                      }}
                    >
                      <span className="sm-year-num">0{ym.n}</span>
                      <span className="sm-year-name">{ym.short}</span>
                      {ym.n === CURRENT_YEAR && <span className="sm-current-dot" title="المستوى الحالي" />}
                      <span className="sm-year-cnt">{count}</span>
                    </button>
                  );
                })}
              </div>

              {/* Staggered Course & Exam Directory */}
              {activeByTerm.every(t => t.courses.length === 0) ? (
                <div className="sm-empty">
                  لسه مفيش امتحانات مرفوعة للمستوى ده حالياً.
                </div>
              ) : (
                activeByTerm.map(
                  ({ term, courses }) =>
                    courses.length > 0 && (
                      <div key={term} className="sm-term-group">
                        <div className="sm-section-label">
                          <BookOpen size={13} />
                          <span>{term === 1 ? 'الترم الأول' : 'الترم التاني'}</span>
                          <span className="sm-term-cnt">({courses.length})</span>
                        </div>

                        <div className="sm-course-list">
                          {courses.map(course => {
                            itemIdx += 1;
                            const delay = Math.min(0.45, 0.16 + itemIdx * 0.035);
                            const isOpen = expandedCourseId === course.id || courses.length <= 3;

                            // Single exam course opens directly in 1 tap!
                            if (course.exams.length === 1) {
                              const ex = course.exams[0];
                              const isCurr = currentRoute === ex.route;
                              return (
                                <motion.div
                                  key={course.id}
                                  initial={{ opacity: 0, x: 18 }}
                                  animate={{ opacity: 1, x: 0 }}
                                  transition={{ delay, duration: 0.24, ease: [0.22, 1, 0.36, 1] }}
                                >
                                  <Link
                                    to={ex.route}
                                    onClick={onClose}
                                    className={`sm-course-row sm-course-row--direct${isCurr ? ' is-current' : ''}`}
                                  >
                                    <span className="sm-idx">{String(itemIdx).padStart(2, '0')}</span>
                                    <div className="sm-course-main">
                                      <div className="sm-course-en">{course.name}</div>
                                      <div className="sm-course-sub">{ex.label}</div>
                                    </div>
                                    <ArrowLeft size={14} className="sm-arrow" />
                                  </Link>
                                </motion.div>
                              );
                            }

                            return (
                              <motion.div
                                key={course.id}
                                initial={{ opacity: 0, x: 18 }}
                                animate={{ opacity: 1, x: 0 }}
                                transition={{ delay, duration: 0.24, ease: [0.22, 1, 0.36, 1] }}
                                className="sm-course-accordion"
                              >
                                <button
                                  type="button"
                                  className={`sm-course-row${isOpen ? ' is-open' : ''}`}
                                  onClick={() => setExpandedCourseId(prev => (prev === course.id ? null : course.id))}
                                >
                                  <span className="sm-idx">{String(itemIdx).padStart(2, '0')}</span>
                                  <div className="sm-course-main">
                                    <div className="sm-course-en">{course.name}</div>
                                    <div className="sm-course-sub">{course.exams.length} صفحات متاحة</div>
                                  </div>
                                  <ChevronDown
                                    size={15}
                                    className="sm-chev"
                                    style={{ transform: isOpen ? 'rotate(180deg)' : 'rotate(0deg)' }}
                                  />
                                </button>

                                {isOpen && (
                                  <div className="sm-exam-sublist">
                                    {course.exams.map(ex => {
                                      const b = EXAM_BADGE_MAP[ex.type];
                                      const isCurr = currentRoute === ex.route;
                                      return ex.standalone ? (
                                        <a
                                          key={ex.route}
                                          href={ex.route}
                                          onClick={onClose}
                                          className={`sm-exam-item${isCurr ? ' is-current' : ''}`}
                                        >
                                          <span className={`pill ${b.cls}`}>{b.text}</span>
                                          <span className="sm-exam-lbl">{ex.label}</span>
                                          <ArrowLeft size={13} className="sm-arrow" />
                                        </a>
                                      ) : (
                                        <Link
                                          key={ex.route}
                                          to={ex.route}
                                          onClick={onClose}
                                          className={`sm-exam-item${isCurr ? ' is-current' : ''}`}
                                        >
                                          <span className={`pill ${b.cls}`}>{b.text}</span>
                                          <span className="sm-exam-lbl">{ex.label}</span>
                                          <ArrowLeft size={13} className="sm-arrow" />
                                        </Link>
                                      );
                                    })}
                                  </div>
                                )}
                              </motion.div>
                            );
                          })}
                        </div>
                      </div>
                    )
                )
              )}
            </div>

            {/* Footer */}
            <div className="sm-footer">
              <span>pivot. · كلية العلاج الطبيعي كفر الشيخ PT12</span>
            </div>
          </motion.aside>
        </div>
      )}
    </AnimatePresence>
  );
}
