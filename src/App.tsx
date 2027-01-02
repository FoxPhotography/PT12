import { lazy, Suspense, useEffect, useMemo, useState } from 'react';
import { Route, Routes, useLocation, useNavigate, useSearchParams, Navigate, Link } from 'react-router-dom';
import { Home, Search, BookOpen, FileText, Layers, Plus, ClipboardCheck, Brain } from 'lucide-react';
import type { CvpMainTab } from './pages/CvpFinalRescuePage';
import PivotBrand from './components/pt/PivotBrand';
import StaggeredMenu from './components/rb/StaggeredMenu';
import { BottomBar, type BottomBarItem } from './components/db/MotionPrimitives';
import { CommandSearchModal } from './components/pt/CommandSearchModal';
import { CURRENT_YEAR, findExamByRoute } from './data/catalog';

const HomePage = lazy(() => import('./pages/HomePage'));
const ExamPage = lazy(() => import('./pages/ExamPage'));
const CvpFinalRescuePage = lazy(() => import('./pages/CvpFinalRescuePage'));
const CvpSimplePage = lazy(() => import('./pages/CvpSimplePage'));

function HtmlStripRedirect() {
  const { pathname, search } = useLocation();
  const clean = pathname.replace(/\.html$/, '') || '/';
  return <Navigate to={`${clean}${search}`} replace />;
}

function StandaloneRedirect({ to }: { to: string }) {
  useEffect(() => {
    window.location.replace(to);
  }, [to]);
  return null;
}

export default function App() {
  const { pathname } = useLocation();
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const [cmdOpen, setCmdOpen] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [examMode, setExamMode] = useState<'summary' | 'practice' | 'cards'>('practice');
  const [cvpTab, setCvpTab] = useState<CvpMainTab>('cases16');
  const [examModesAvail, setExamModesAvail] = useState<{ summary: boolean; practice: boolean; cards: boolean }>({
    summary: true,
    practice: true,
    cards: true,
  });

  const examMatch = useMemo(() => findExamByRoute(pathname), [pathname]);
  const isCvpFinal = pathname === '/year-3/cvp/final' || pathname === '/year-3/cvp/final/';
  const isCvpSimple = pathname === '/year-3/cvp/simple' || pathname === '/year-3/cvp/simple/';
  const isExamRoute = !!examMatch && !isCvpFinal && !isCvpSimple;

  const activeYear: 1 | 2 | 3 | 4 | 5 = useMemo(() => {
    if (examMatch) return examMatch.course.year;
    const qp = Number(searchParams.get('y'));
    if (qp >= 1 && qp <= 5) return qp as 1 | 2 | 3 | 4 | 5;
    return CURRENT_YEAR;
  }, [examMatch, searchParams]);

  const handleSelectYear = (y: 1 | 2 | 3 | 4 | 5) => {
    if (pathname === '/' || pathname === '/index.html') {
      setSearchParams({ y: String(y) });
    } else {
      navigate(`/?y=${y}`);
    }
  };

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setCmdOpen(o => !o);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, []);

  const dockItems: BottomBarItem[] = isCvpFinal
    ? [
        { id: 'menu', label: 'المواد', Icon: Home, onClick: () => setMenuOpen(true) },
        { id: 'cases16', label: 'Cases 16', Icon: BookOpen, onClick: () => setCvpTab('cases16') },
        { id: 'labib53', label: '53 سؤال', Icon: ClipboardCheck, onClick: () => setCvpTab('labib53') },
        { id: 'predicted', label: '80+2', Icon: Brain, onClick: () => setCvpTab('predicted') },
        { id: 'mcq', label: 'MCQ', Icon: FileText, onClick: () => setCvpTab('mcq') },
      ]
    : isExamRoute
      ? [
          { id: 'menu', label: 'المواد', Icon: Home, onClick: () => setMenuOpen(true) },
          ...(examModesAvail.summary
            ? [{ id: 'summary', label: 'الملخص', Icon: BookOpen, onClick: () => setExamMode('summary') }]
            : []),
          ...(examModesAvail.practice
            ? [{ id: 'practice', label: 'الأسئلة', Icon: FileText, onClick: () => setExamMode('practice') }]
            : []),
          ...(examModesAvail.cards
            ? [{ id: 'cards', label: 'كروت', Icon: Layers, onClick: () => setExamMode('cards') }]
            : []),
          { id: 'search', label: 'بحث', Icon: Search, onClick: () => setCmdOpen(true) },
        ]
      : [
          { id: 'home', label: 'الرئيسية', Icon: Home, onClick: () => navigate('/') },
          { id: 'menu', label: 'فهرس المواد', Icon: Layers, onClick: () => setMenuOpen(true) },
          { id: 'search', label: 'بحث', Icon: Search, onClick: () => setCmdOpen(true) },
        ];

  if (isCvpSimple) {
    return (
      <Suspense fallback={<div style={{ padding: 48, textAlign: 'center', color: '#a19e96' }}>جاري التحميل...</div>}>
        <Routes>
          <Route path="/year-3/cvp/simple" element={<CvpSimplePage />} />
          <Route path="*" element={<CvpSimplePage />} />
        </Routes>
      </Suspense>
    );
  }

  return (
    <>
      <div className="pt-aura" aria-hidden="true" />

      {/* Unified Sticky Brand Topbar (Menu RIGHT + Wordmark LEFT in RTL) */}
      <header className="pivot-topbar">
        <div className="pivot-topbar-inner">
          <div className="pivot-topbar-actions">
            <button
              type="button"
              className={`sm-toggle-btn${menuOpen ? ' is-open' : ''}`}
              onClick={() => setMenuOpen(o => !o)}
              aria-expanded={menuOpen}
              aria-label="قائمة المواد والمستويات"
            >
              <span>المواد</span>
              <span className="sm-toggle-plus" aria-hidden="true">
                <Plus size={15} />
              </span>
            </button>

            <button
              type="button"
              className="chip-btn pivot-search-btn"
              onClick={() => setCmdOpen(true)}
              aria-label="بحث سريع"
            >
              <Search size={14} />
              <span className="pivot-hide-xs">بحث</span>
              <kbd className="pivot-kbd">⌘K</kbd>
            </button>
          </div>

          <Link to="/" className="pivot-topbar-brand" aria-label="pivot الرئيسية">
            <PivotBrand size="md" showTag />
          </Link>
        </div>
      </header>

      <div className="pt-shell">
        <Suspense fallback={<div style={{ padding: 32, textAlign: 'center', color: 'var(--muted)' }}>جاري التحميل...</div>}>
          <Routes>
            <Route
              path="/"
              element={
                <HomePage
                  onOpenSearch={() => setCmdOpen(true)}
                  onOpenMenu={() => setMenuOpen(true)}
                />
              }
            />
            <Route path="/index.html" element={<Navigate to="/" replace />} />
            <Route
              path="/year-3/ergonomics/final"
              element={<StandaloneRedirect to="/year-3/ergonomics/final.html" />}
            />
            <Route
              path="/year-3/ergonomics/final-pt11"
              element={<StandaloneRedirect to="/year-3/ergonomics/final-pt11.html" />}
            />
            <Route
              path="/year-3/therapeutic-exercise/final"
              element={<StandaloneRedirect to="/year-3/therapeutic-exercise/final.html" />}
            />
            <Route
              path="/year-3/cvp/final"
              element={<CvpFinalRescuePage externalTab={cvpTab} onSyncTab={setCvpTab} />}
            />
            <Route
              path="/year-3/therapeutic-exercise/final-pt11"
              element={<StandaloneRedirect to="/year-3/therapeutic-exercise/final-pt11.html" />}
            />
            <Route
              path="*"
              element={
                pathname.endsWith('.html') ? (
                  <HtmlStripRedirect />
                ) : (
                  <ExamPage
                    onOpenSearch={() => setCmdOpen(true)}
                    externalMode={examMode}
                    onSyncBottomMode={setExamMode}
                    onReportModes={setExamModesAvail}
                  />
                )
              }
            />
          </Routes>
        </Suspense>
      </div>

      {/* Mobile-only Bottom Dock (Hidden >= 1024px via CSS) */}
      <BottomBar
        items={dockItems}
        activeId={isCvpFinal ? cvpTab : isExamRoute ? examMode : menuOpen ? 'menu' : 'home'}
        onSelect={id => {
          if (id === 'home') navigate('/');
        }}
      />

      <StaggeredMenu
        open={menuOpen}
        onClose={() => setMenuOpen(false)}
        activeYear={activeYear}
        onSelectYear={handleSelectYear}
        currentRoute={pathname}
      />

      <CommandSearchModal open={cmdOpen} onClose={() => setCmdOpen(false)} />
    </>
  );
}
