import { useEffect, useMemo, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion, AnimatePresence } from 'motion/react';
import { Search, X, CornerDownLeft } from 'lucide-react';
import { COURSE_CATALOG } from '../../data/catalog';
import type { SearchIndexItem } from '../../types/course';

let cachedIndex: SearchIndexItem[] | null = null;

function getCatalogExamItems(): SearchIndexItem[] {
  const items: SearchIndexItem[] = [];
  for (const c of COURSE_CATALOG) {
    for (const ex of c.exams) {
      items.push({
        id: ex.route,
        route: ex.route,
        courseName: c.name,
        examLabel: ex.label,
        year: c.year,
        kind: 'exam',
        title: `${c.name} — ${ex.label}`,
        snippet: ex.note,
      });
    }
  }
  return items;
}

export function CommandSearchModal({
  open,
  onClose,
}: {
  open: boolean;
  onClose: () => void;
}) {
  const navigate = useNavigate();
  const inputRef = useRef<HTMLInputElement>(null);
  const [query, setQuery] = useState('');
  const [selectedIdx, setSelectedIdx] = useState(0);
  const [indexItems, setIndexItems] = useState<SearchIndexItem[]>(() => cachedIndex || getCatalogExamItems());

  useEffect(() => {
    if (!open) {
      setQuery('');
      setSelectedIdx(0);
      return;
    }
    setTimeout(() => inputRef.current?.focus(), 40);
    if (!cachedIndex) {
      fetch(`/data/search-index.json?v=${__APP_BUILD_ID__}`, { cache: 'no-store' })
        .then(r => (r.ok ? r.json() : null))
        .then((data: SearchIndexItem[] | null) => {
          if (Array.isArray(data) && data.length > 0) {
            const indexedRoutes = new Set(data.filter(item => item.kind === 'exam').map(item => item.route));
            const missingCatalogItems = getCatalogExamItems().filter(item => !indexedRoutes.has(item.route));
            cachedIndex = [...missingCatalogItems, ...data];
            setIndexItems(cachedIndex);
          }
        })
        .catch(() => {
          // keep catalog fallback
        });
    }
  }, [open]);

  const results = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) {
      return indexItems.filter(it => it.kind === 'exam').slice(0, 12);
    }
    const hits: SearchIndexItem[] = [];
    for (const item of indexItems) {
      const hay = `${item.courseName} ${item.examLabel} ${item.title} ${item.snippet} ${item.sectionLabel || ''}`.toLowerCase();
      if (hay.includes(q)) {
        hits.push(item);
        if (hits.length >= 25) break;
      }
    }
    return hits;
  }, [indexItems, query]);

  useEffect(() => {
    setSelectedIdx(0);
  }, [query]);

  const openItem = (item: SearchIndexItem) => {
    onClose();
    if (
      item.route === '/year-3/ergonomics/final' ||
      item.route === '/year-3/ergonomics/final-pt11' ||
      item.route === '/year-3/therapeutic-exercise/final' ||
      item.route === '/year-3/therapeutic-exercise/final-pt11'
    ) {
      window.location.href = item.route;
      return;
    }
    const targetUrl = item.sectionId ? `${item.route}?sec=${encodeURIComponent(item.sectionId)}` : item.route;
    navigate(targetUrl);
  };

  return (
    <AnimatePresence>
      {open && (
        <motion.div
          className="cmdk-scrim"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.18 }}
          onClick={onClose}
        >
          <motion.div
            className="cmdk-panel"
            initial={{ opacity: 0, scale: 0.96, y: -12 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.96, y: -10 }}
            transition={{ type: 'spring', stiffness: 360, damping: 28 }}
            onClick={e => e.stopPropagation()}
            onKeyDown={e => {
              if (e.key === 'Escape') onClose();
              if (e.key === 'ArrowDown') {
                e.preventDefault();
                setSelectedIdx(i => Math.min(results.length - 1, i + 1));
              }
              if (e.key === 'ArrowUp') {
                e.preventDefault();
                setSelectedIdx(i => Math.max(0, i - 1));
              }
              if (e.key === 'Enter' && results[selectedIdx]) {
                openItem(results[selectedIdx]);
              }
            }}
          >
            <div className="search-bar" style={{ borderRadius: 0, border: 0, borderBottom: '1px solid var(--line)' }}>
              <Search size={18} style={{ color: 'var(--muted)', flexShrink: 0 }} />
              <input
                ref={inputRef}
                value={query}
                onChange={e => setQuery(e.target.value)}
                placeholder="ابحث عن أي مادة أو مرض أو سؤال في الموقع كله..."
                aria-label="البحث الشامل"
              />
              <button
                type="button"
                onClick={onClose}
                aria-label="إغلاق البحث"
                style={{ border: 0, background: 'none', color: 'var(--muted)', cursor: 'pointer', display: 'grid', placeItems: 'center' }}
              >
                <X size={18} />
              </button>
            </div>

            <div className="cmdk-list">
              {results.length === 0 ? (
                <div style={{ padding: 24, textAlign: 'center', color: 'var(--muted)', fontSize: 13.5 }}>
                  مفيش نتائج مطابقة لـ «{query}»
                </div>
              ) : (
                results.map((item, idx) => (
                  <button
                    key={item.id + idx}
                    type="button"
                    className={`cmdk-row${idx === selectedIdx ? ' is-active' : ''}`}
                    onClick={() => openItem(item)}
                    onMouseEnter={() => setSelectedIdx(idx)}
                  >
                    <div style={{ minWidth: 0, flex: 1 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
                        <span className="pill pill-muted">المستوى {item.year}</span>
                        <span className={`pill ${item.kind === 'exam' ? 'pill-hot' : 'pill-green'}`}>
                          {item.courseName} · {item.examLabel}
                        </span>
                      </div>
                      <div style={{ fontSize: 13.5, fontWeight: 700, marginTop: 4, color: 'var(--text)', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap', direction: 'ltr', textAlign: 'left' }}>
                        {item.title}
                      </div>
                    </div>
                    <CornerDownLeft size={14} style={{ color: 'var(--muted)', flexShrink: 0 }} />
                  </button>
                ))
              )}
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
