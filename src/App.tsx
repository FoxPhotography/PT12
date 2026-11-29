import { useEffect, useState } from 'react';
import { Route, Routes, useLocation, useNavigate, Navigate } from 'react-router-dom';
import { Home, Search, BookOpen, FileText, Layers } from 'lucide-react';
import HomePage from './pages/HomePage';
import ExamPage from './pages/ExamPage';
import { BottomBar, type BottomBarItem } from './components/db/MotionPrimitives';
import { CommandSearchModal } from './components/pt/CommandSearchModal';
import { findExamByRoute } from './data/catalog';

function HtmlStripRedirect() {
  const { pathname, search } = useLocation();
  const clean = pathname.replace(/\.html$/, '') || '/';
  return <Navigate to={`${clean}${search}`} replace />;
}

export default function App() {
  const { pathname } = useLocation();
  const navigate = useNavigate();
  const [cmdOpen, setCmdOpen] = useState(false);
  const [examMode, setExamMode] = useState<'summary' | 'practice' | 'cards'>('practice');

  const isExamRoute = !!findExamByRoute(pathname);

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

  const dockItems: BottomBarItem[] = isExamRoute
    ? [
        { id: 'home', label: 'الرئيسية', Icon: Home, onClick: () => navigate('/') },
        { id: 'search', label: 'بحث', Icon: Search, onClick: () => setCmdOpen(true) },
        { id: 'summary', label: 'الملخص', Icon: BookOpen, onClick: () => setExamMode('summary') },
        { id: 'practice', label: 'الأسئلة', Icon: FileText, onClick: () => setExamMode('practice') },
        { id: 'cards', label: 'كروت', Icon: Layers, onClick: () => setExamMode('cards') },
      ]
    : [
        { id: 'home', label: 'PT Hub', Icon: Home, onClick: () => navigate('/') },
        { id: 'search', label: 'بحث ⌘K', Icon: Search, onClick: () => setCmdOpen(true) },
      ];

  return (
    <>
      <div className="pt-aura" aria-hidden="true" />
      <div className="pt-shell">
        <Routes>
          <Route path="/" element={<HomePage onOpenSearch={() => setCmdOpen(true)} />} />
          <Route path="/index.html" element={<Navigate to="/" replace />} />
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
                />
              )
            }
          />
        </Routes>
      </div>

      <BottomBar
        items={dockItems}
        activeId={isExamRoute ? examMode : 'home'}
        onSelect={id => {
          if (id === 'home') navigate('/');
        }}
      />

      <CommandSearchModal open={cmdOpen} onClose={() => setCmdOpen(false)} />
    </>
  );
}
