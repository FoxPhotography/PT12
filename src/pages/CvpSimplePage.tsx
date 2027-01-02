import { useDeferredValue, useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Search,
  X,
  Sun,
  Moon,
  Check,
  ChevronDown,
  RotateCcw,
  Languages,
} from 'lucide-react';
import Stepper, { Step } from '../components/rb/Stepper';
import AnimatedList, { type AnimatedListEntry } from '../components/rb/AnimatedList';
import { SegmentedControl } from '../components/db/MotionPrimitives';
import '../styles/cvp-simple.css';

interface SimpleTable {
  headers: string[];
  rows: string[][];
}

interface SimpleCaseQ {
  id: string;
  q: string;
  qAr: string;
  answers: string[];
  ar: string;
  table?: SimpleTable;
}

interface SimpleCase {
  id: string;
  rank: number;
  label: string;
  part: 'lung' | 'cardiac';
  priority: 'high' | 'medium' | 'normal';
  title: string;
  vignette: string;
  vignetteAr: string;
  questions: SimpleCaseQ[];
}

interface SimpleLabibQ {
  num: number;
  q: string;
  qAr: string;
  answers: string[];
  ar: string;
}

interface SimpleMcq {
  uid: string;
  num: number;
  q: string;
  options: string[];
  correctIndex: number;
  arNote: string;
}

interface SimpleData {
  updatedAt: string;
  cases: SimpleCase[];
  labib53: SimpleLabibQ[];
  mcqs: SimpleMcq[];
  tables: {
    cardiacPhases: SimpleTable;
    ecgSummary: SimpleTable;
  };
}

type SectionId = 'cases' | 'labib' | 'mcq';
type ThemeId = 'dark' | 'light';

interface SimpleStore {
  theme: ThemeId;
  done: Record<string, 1>;
  quiz: Record<string, number>;
}

const STORE_KEY = 'pt12_cvp_simple_v1';
const LETTERS = ['A', 'B', 'C', 'D', 'E'];

function readStore(): SimpleStore {
  try {
    const raw = localStorage.getItem(STORE_KEY);
    if (raw) {
      const p = JSON.parse(raw);
      return {
        theme: p.theme === 'light' ? 'light' : 'dark',
        done: p.done || {},
        quiz: p.quiz || {},
      };
    }
  } catch {
    // ignore storage failures
  }
  return { theme: 'dark', done: {}, quiz: {} };
}

function SimpleDataTable({ table }: { table: SimpleTable }) {
  return (
    <div className="cvpsim-tbl-wrap">
      <table className="cvpsim-table">
        <thead>
          <tr>
            {table.headers.map((h, i) => (
              <th key={i}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {table.rows.map((row, ri) => (
            <tr key={ri}>
              {row.map((cell, ci) => (
                <td key={ci} style={ci === 0 ? { fontWeight: 700, color: 'var(--s-text)' } : undefined}>
                  {cell}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default function CvpSimplePage() {
  const [data, setData] = useState<SimpleData | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [store, setStore] = useState<SimpleStore>(() => readStore());

  const [section, setSection] = useState<SectionId>('cases');
  const [query, setQuery] = useState('');
  const deferredQuery = useDeferredValue(query);
  const [globalAr, setGlobalAr] = useState(false);
  const [openArMap, setOpenArMap] = useState<Record<string, boolean>>({});

  // Cases state
  const [activeCaseId, setActiveCaseId] = useState<string>('lung_1');
  const [stepNum, setStepNum] = useState<number>(1);
  const [pickerOpen, setPickerOpen] = useState(false);
  const [vigOpen, setVigOpen] = useState(false);
  const [refTablesOpen, setRefTablesOpen] = useState(false);

  // MCQ state
  const [showAllMcqAns, setShowAllMcqAns] = useState(false);

  useEffect(() => {
    let alive = true;
    fetch(`/data/cvp-simple.json?v=${__APP_BUILD_ID__}`, { cache: 'no-store' })
      .then(r => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((d: SimpleData) => {
        if (!alive) return;
        setData(d);
        if (d.cases[0]) setActiveCaseId(d.cases[0].id);
      })
      .catch(e => {
        if (alive) setErr(String(e));
      });
    return () => {
      alive = false;
    };
  }, []);

  useEffect(() => {
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify(store));
    } catch {
      // ignore
    }
  }, [store]);

  useEffect(() => {
    document.title = 'pivot. — باطنة · النسخة المبسّطة';
  }, []);

  const toggleDone = (id: string) =>
    setStore(prev => {
      const next = { ...prev.done };
      if (next[id]) delete next[id];
      else next[id] = 1;
      return { ...prev, done: next };
    });

  const toggleTheme = () =>
    setStore(prev => ({ ...prev, theme: prev.theme === 'dark' ? 'light' : 'dark' }));

  const toggleAr = (key: string) =>
    setOpenArMap(prev => ({ ...prev, [key]: !prev[key] }));

  const isArShown = (key: string) => globalAr || !!openArMap[key];

  const qLower = deferredQuery.trim().toLowerCase();

  const filteredCases = useMemo(() => {
    if (!data) return [];
    if (!qLower) return data.cases;
    return data.cases.filter(c => {
      const blob = [
        c.label,
        c.title,
        c.vignette,
        ...c.questions.map(q => `${q.q} ${q.answers.join(' ')} ${q.ar}`),
      ]
        .join(' ')
        .toLowerCase();
      return blob.includes(qLower);
    });
  }, [data, qLower]);

  const activeCaseIdx = useMemo(() => {
    const i = filteredCases.findIndex(c => c.id === activeCaseId);
    return i >= 0 ? i : 0;
  }, [filteredCases, activeCaseId]);

  const activeCase = filteredCases[activeCaseIdx] || null;
  const hasNextCase = activeCaseIdx >= 0 && activeCaseIdx < filteredCases.length - 1;

  const caseListEntries: AnimatedListEntry[] = useMemo(
    () =>
      filteredCases.map(c => {
        const doneCount = c.questions.filter(q => store.done[q.id]).length;
        return {
          id: c.id,
          title: c.title,
          description: c.label,
          meta: `${doneCount}/${c.questions.length}`,
        };
      }),
    [filteredCases, store.done]
  );

  const selectCaseById = (id: string) => {
    setActiveCaseId(id);
    setStepNum(1);
    setVigOpen(false);
    setPickerOpen(false);
    window.scrollTo({ top: 0, behavior: 'auto' });
  };

  const goNextCase = () => {
    if (hasNextCase) {
      selectCaseById(filteredCases[activeCaseIdx + 1].id);
    } else {
      setStepNum(1);
    }
  };

  const filteredLabib = useMemo(() => {
    if (!data || section !== 'labib') return [];
    if (!qLower) return data.labib53;
    return data.labib53.filter(x =>
      `${x.num} ${x.q} ${x.answers.join(' ')} ${x.ar}`.toLowerCase().includes(qLower)
    );
  }, [data, section, qLower]);

  const filteredMcqs = useMemo(() => {
    if (!data || section !== 'mcq') return [];
    if (!qLower) return data.mcqs;
    return data.mcqs.filter(m =>
      `${m.num} ${m.q} ${m.options.join(' ')} ${m.arNote}`.toLowerCase().includes(qLower)
    );
  }, [data, section, qLower]);

  const mcqStats = useMemo(() => {
    if (!data || section !== 'mcq') return { answered: 0, right: 0 };
    let answered = 0;
    let right = 0;
    for (const m of data.mcqs) {
      const picked = store.quiz[m.uid];
      if (picked !== undefined) {
        answered++;
        if (picked === m.correctIndex) right++;
      }
    }
    return { answered, right };
  }, [data, section, store.quiz]);

  const labibDone = useMemo(
    () => (data ? data.labib53.filter(x => store.done[`l53_${x.num}`]).length : 0),
    [data, store.done]
  );

  if (err) {
    return (
      <div className="cvpsim-root" data-theme={store.theme}>
        <div className="cvpsim-loading">مشكلة في تحميل البيانات: {err}</div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="cvpsim-root" data-theme={store.theme}>
        <div className="cvpsim-loading">جاري تجهيز النسخة المبسّطة...</div>
      </div>
    );
  }

  const renderAnimatedCaseItem = (item: AnimatedListEntry) => {
    const cs = filteredCases.find(c => c.id === item.id);
    if (!cs) return null;
    const doneCnt = cs.questions.filter(q => store.done[q.id]).length;
    return (
      <div className="cvpsim-al-row">
        <div className="cvpsim-al-top">
          <span className="cvpsim-al-rank">
            {cs.priority === 'high' && <span className="cvpsim-priority-dot" aria-label="الأهم" />}
            <span>#{cs.rank} · {cs.label}</span>
          </span>
          <span className="cvpsim-al-count">
            {doneCnt}/{cs.questions.length}
          </span>
        </div>
        <div className="cvpsim-al-title">{cs.title}</div>
      </div>
    );
  };

  return (
    <div className="cvpsim-root" data-theme={store.theme}>
      {/* Calm 1-row sticky header */}
      <header className="cvpsim-header">
        <div className="cvpsim-header-inner">
          <Link to="/" className="cvpsim-brand-link" aria-label="العودة للرئيسية">
            <span className="cvpsim-brand-dot" aria-hidden="true" />
            <span className="cvpsim-brand-name">pivot</span>
            <span className="cvpsim-brand-sub">· باطنة</span>
            <span className="cvpsim-brand-sub-extra">· النسخة المبسّطة</span>
          </Link>

          <div className="cvpsim-head-actions">
            <Link to="/year-3/cvp/final" className="cvpsim-ghost-btn">
              الاستوديو الكامل
            </Link>
            <button
              type="button"
              className="cvpsim-ghost-btn cvpsim-icon-only"
              onClick={toggleTheme}
              aria-label={store.theme === 'dark' ? 'الوضع الفاتح' : 'الوضع الداكن'}
              title={store.theme === 'dark' ? 'ورقة فاتحة' : 'داكن هادي'}
            >
              {store.theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
            </button>
          </div>
        </div>
      </header>

      <main className="cvpsim-container">
        {/* Flat 3-section switcher + 1 search + 1 Arabic toggle */}
        <div className="cvpsim-controls">
          <SegmentedControl
            layoutId="cvpsimSection"
            value={section}
            onChange={v => {
              setSection(v as SectionId);
              window.scrollTo({ top: 0, behavior: 'auto' });
            }}
            options={[
              { id: 'cases', label: 'الحالات (16)' },
              { id: 'labib', label: 'الـ 53 سؤال' },
              { id: 'mcq', label: 'الـ 115 MCQ' },
            ]}
          />

          <div className="cvpsim-toolbar-row">
            <div className="cvpsim-search-wrap">
              <Search size={15} className="cvpsim-search-ico" />
              <input
                type="search"
                className="cvpsim-search"
                placeholder="ابحث بكلمة..."
                value={query}
                onChange={e => setQuery(e.target.value)}
              />
              {query && (
                <button
                  type="button"
                  className="cvpsim-search-clear"
                  onClick={() => setQuery('')}
                  aria-label="مسح البحث"
                >
                  <X size={13} />
                </button>
              )}
            </div>

            {section !== 'mcq' && (
              <button
                type="button"
                className={`cvpsim-ar-global-btn${globalAr ? ' is-on' : ''}`}
                onClick={() => setGlobalAr(g => !g)}
                aria-pressed={globalAr}
              >
                <Languages size={14} />
                <span>الشرح بالعربي</span>
              </button>
            )}
          </div>
        </div>

        {/* =================== SECTION 1: 16 CASES =================== */}
        {section === 'cases' && (
          <>
            {filteredCases.length === 0 ? (
              <div className="cvpsim-stream">
                <div className="cvpsim-empty">مفيش حالات مطابقة لبحثك.</div>
              </div>
            ) : (
              <div className="cvpsim-cases-grid">
                {/* Mobile 1-row selector button */}
                {activeCase && (
                  <button
                    type="button"
                    className="cvpsim-mobile-picker-btn"
                    onClick={() => setPickerOpen(true)}
                  >
                    <div className="cvpsim-picker-main">
                      <span className="cvpsim-picker-meta">
                        حالة {activeCaseIdx + 1} من {filteredCases.length} · {activeCase.label}
                        {activeCase.priority === 'high' ? ' · الأهم' : ''}
                      </span>
                      <span className="cvpsim-picker-title">{activeCase.title}</span>
                    </div>
                    <span className="cvpsim-picker-action">
                      <span>تبديل</span>
                      <ChevronDown size={15} />
                    </span>
                  </button>
                )}

                {/* Desktop calm sidebar powered by React Bits AnimatedList */}
                <aside className="cvpsim-sidebar-desktop" aria-label="اختيار الحالة">
                  <div className="cvpsim-sidebar-label">الحالات ({filteredCases.length})</div>
                  <AnimatedList
                    className="cvpsim-anim-list"
                    items={caseListEntries}
                    initialSelectedIndex={activeCaseIdx}
                    selectOnHover={false}
                    showGradients={false}
                    frame={false}
                    animation="fade"
                    theme={store.theme}
                    accentColor={store.theme === 'dark' ? '#9dc295' : '#2e6b46'}
                    width="100%"
                    maxHeight="calc(100vh - 190px)"
                    onItemSelect={item => {
                      if (typeof item === 'object' && item.id) selectCaseById(String(item.id));
                    }}
                    renderItem={item =>
                      typeof item === 'object' ? renderAnimatedCaseItem(item) : null
                    }
                  />
                </aside>

                {/* Active Case reading stage powered by React Bits Stepper */}
                {activeCase && (
                  <div className="cvpsim-stage-col">
                    <div className="cvpsim-case-card">
                      <div className="cvpsim-case-head">
                        <div className="cvpsim-case-meta-row">
                          <div className="cvpsim-case-kicker">
                            <span>
                              حالة {activeCase.rank} / 16 · {activeCase.label}
                            </span>
                            {activeCase.priority === 'high' && (
                              <span className="cvpsim-top-tag">الأهم</span>
                            )}
                          </div>

                          <button
                            type="button"
                            className={`cvpsim-soft-toggle${vigOpen ? ' is-open' : ''}`}
                            onClick={() => setVigOpen(v => !v)}
                          >
                            <span>{vigOpen ? 'إخفاء الملخص' : 'ملخص الحالة'}</span>
                          </button>
                        </div>

                        <h1 className="cvpsim-case-title">{activeCase.title}</h1>
                      </div>

                      {vigOpen && (
                        <div className="cvpsim-vignette">
                          <div className="cvpsim-vig-en">{activeCase.vignette}</div>
                          <div className="cvpsim-vig-ar">{activeCase.vignetteAr}</div>
                        </div>
                      )}

                      <Stepper
                        key={activeCase.id}
                        className="cvpsim-stepper"
                        step={stepNum}
                        onStepChange={setStepNum}
                        onFinalStepCompleted={goNextCase}
                        indicator="bars"
                        transition="fade"
                        linear={false}
                        frame={false}
                        theme={store.theme}
                        accentColor={store.theme === 'dark' ? '#9dc295' : '#2e6b46'}
                        width="100%"
                        backButtonText="السابق"
                        nextButtonText="السؤال التالي"
                        completeButtonText={hasNextCase ? 'الحالة التالية' : 'الرجوع لأول سؤال'}
                      >
                        {activeCase.questions.map((q, qi) => {
                          const arKey = `c_${q.id}`;
                          const arOpen = isArShown(arKey);
                          const isDone = !!store.done[q.id];
                          return (
                            <Step key={q.id} title={`Q${qi + 1}`}>
                              <div className="cvpsim-q-meta">
                                <span className="cvpsim-q-num">
                                  Q{qi + 1} of {activeCase.questions.length}
                                </span>
                                <button
                                  type="button"
                                  className={`cvpsim-done-btn${isDone ? ' is-done' : ''}`}
                                  onClick={() => toggleDone(q.id)}
                                  aria-pressed={isDone}
                                >
                                  <Check size={13} />
                                  <span>{isDone ? 'اتحفظ' : 'تم الحفظ'}</span>
                                </button>
                              </div>

                              <h2 className="cvpsim-q">{q.q}</h2>

                              <ol className="cvpsim-ans-list">
                                {q.answers.map((line, li) => (
                                  <li key={li} className="cvpsim-ans-item">
                                    <span className="cvpsim-ans-dot">{li + 1}</span>
                                    <span>{line}</span>
                                  </li>
                                ))}
                              </ol>

                              {q.table && <SimpleDataTable table={q.table} />}

                              <div>
                                <button
                                  type="button"
                                  className={`cvpsim-soft-toggle${arOpen ? ' is-open' : ''}`}
                                  onClick={() => toggleAr(arKey)}
                                  aria-expanded={arOpen}
                                >
                                  <Languages size={13} />
                                  <span>{arOpen ? 'إخفاء الشرح بالعربي' : 'الشرح بالعربي'}</span>
                                </button>
                              </div>

                              {arOpen && (
                                <div className="cvpsim-ar-box">
                                  {q.qAr && <div className="cvpsim-ar-q">{q.qAr}</div>}
                                  <div className="cvpsim-ar-text">{q.ar}</div>
                                </div>
                              )}
                            </Step>
                          );
                        })}
                      </Stepper>
                    </div>

                    {/* Single quiet collapsed reference row */}
                    <button
                      type="button"
                      className={`cvpsim-ref-toggle${refTablesOpen ? ' is-open' : ''}`}
                      onClick={() => setRefTablesOpen(o => !o)}
                    >
                      <span>
                        {refTablesOpen
                          ? 'إخفاء جدول المراحل الـ 4 و ECG'
                          : 'جدول المراحل الـ 4 و ECG السريع'}
                      </span>
                      <ChevronDown
                        size={15}
                        style={{
                          transform: refTablesOpen ? 'rotate(180deg)' : 'none',
                          transition: 'transform 0.16s ease',
                        }}
                      />
                    </button>

                    {refTablesOpen && (
                      <div className="cvpsim-ref-box">
                        <SimpleDataTable table={data.tables.cardiacPhases} />
                        <SimpleDataTable table={data.tables.ecgSummary} />
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}

            {/* Mobile bottom sheet case picker */}
            {pickerOpen && (
              <div
                className="cvpsim-modal-scrim"
                role="dialog"
                aria-modal="true"
                aria-label="اختيار الحالة"
                onClick={() => setPickerOpen(false)}
              >
                <div className="cvpsim-modal" onClick={e => e.stopPropagation()}>
                  <div className="cvpsim-modal-head">
                    <h3>اختار الحالة ({filteredCases.length})</h3>
                    <button
                      type="button"
                      className="cvpsim-ghost-btn cvpsim-icon-only"
                      onClick={() => setPickerOpen(false)}
                      aria-label="إغلاق"
                    >
                      <X size={15} />
                    </button>
                  </div>
                  <AnimatedList
                    className="cvpsim-anim-list"
                    items={caseListEntries}
                    initialSelectedIndex={activeCaseIdx}
                    selectOnHover={false}
                    showGradients={false}
                    frame={false}
                    animation="fade"
                    theme={store.theme}
                    accentColor={store.theme === 'dark' ? '#9dc295' : '#2e6b46'}
                    width="100%"
                    maxHeight="62vh"
                    onItemSelect={item => {
                      if (typeof item === 'object' && item.id) selectCaseById(String(item.id));
                    }}
                    renderItem={item =>
                      typeof item === 'object' ? renderAnimatedCaseItem(item) : null
                    }
                  />
                </div>
              </div>
            )}
          </>
        )}

        {/* =================== SECTION 2: 53 LABIB Qs =================== */}
        {section === 'labib' && (
          <div className="cvpsim-stream">
            <div className="cvpsim-stream-bar">
              <span>إجمالي {filteredLabib.length} سؤال</span>
              <span>تم الحفظ: {labibDone} / {data.labib53.length}</span>
            </div>

            {filteredLabib.length === 0 ? (
              <div className="cvpsim-empty">مفيش أسئلة مطابقة لبحثك.</div>
            ) : (
              filteredLabib.map(item => {
                const arKey = `l_${item.num}`;
                const arOpen = isArShown(arKey);
                const doneId = `l53_${item.num}`;
                const isDone = !!store.done[doneId];
                return (
                  <article
                    key={item.num}
                    className={`cvpsim-card${isDone ? ' is-done' : ''}`}
                  >
                    <div className="cvpsim-q-meta">
                      <span className="cvpsim-q-num">Q{item.num}</span>
                      <button
                        type="button"
                        className={`cvpsim-done-btn${isDone ? ' is-done' : ''}`}
                        onClick={() => toggleDone(doneId)}
                        aria-pressed={isDone}
                      >
                        <Check size={13} />
                        <span>{isDone ? 'اتحفظ' : 'تم الحفظ'}</span>
                      </button>
                    </div>

                    <h2 className="cvpsim-q">{item.q}</h2>

                    <ol className="cvpsim-ans-list">
                      {item.answers.map((line, li) => (
                        <li key={li} className="cvpsim-ans-item">
                          <span className="cvpsim-ans-dot">{li + 1}</span>
                          <span>{line}</span>
                        </li>
                      ))}
                    </ol>

                    <div>
                      <button
                        type="button"
                        className={`cvpsim-soft-toggle${arOpen ? ' is-open' : ''}`}
                        onClick={() => toggleAr(arKey)}
                        aria-expanded={arOpen}
                      >
                        <Languages size={13} />
                        <span>{arOpen ? 'إخفاء الشرح بالعربي' : 'الشرح بالعربي'}</span>
                      </button>
                    </div>

                    {arOpen && (
                      <div className="cvpsim-ar-box">
                        {item.qAr && <div className="cvpsim-ar-q">{item.qAr}</div>}
                        <div className="cvpsim-ar-text">{item.ar}</div>
                      </div>
                    )}
                  </article>
                );
              })
            )}
          </div>
        )}

        {/* =================== SECTION 3: 115 MCQs =================== */}
        {section === 'mcq' && (
          <div className="cvpsim-stream">
            <div className="cvpsim-stream-bar">
              <span>
                {mcqStats.answered > 0
                  ? `النتيجة: ${mcqStats.right} / ${mcqStats.answered}`
                  : `${filteredMcqs.length} سؤال اختياري`}
              </span>
              <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                <button
                  type="button"
                  className={`cvpsim-soft-toggle${showAllMcqAns ? ' is-open' : ''}`}
                  onClick={() => setShowAllMcqAns(s => !s)}
                >
                  <span>{showAllMcqAns ? 'إخفاء الإجابات' : 'إظهار كل الإجابات'}</span>
                </button>
                {mcqStats.answered > 0 && (
                  <button
                    type="button"
                    className="cvpsim-soft-toggle"
                    onClick={() => setStore(prev => ({ ...prev, quiz: {} }))}
                  >
                    <RotateCcw size={12} />
                    <span>إعادة</span>
                  </button>
                )}
              </div>
            </div>

            {filteredMcqs.length === 0 ? (
              <div className="cvpsim-empty">مفيش أسئلة مطابقة لبحثك.</div>
            ) : (
              filteredMcqs.map(m => {
                const picked = store.quiz[m.uid];
                const answered = picked !== undefined;
                const reveal = showAllMcqAns || answered;
                const arKey = `m_${m.uid}`;
                const arOpen = !!openArMap[arKey];
                return (
                  <article key={m.uid} className="cvpsim-card">
                    <div className="cvpsim-q-meta">
                      <span className="cvpsim-q-num">#{m.num}</span>
                    </div>

                    <h2 className="cvpsim-q" style={{ fontSize: 15.5 }}>
                      {m.q}
                    </h2>

                    <div className="cvpsim-opts">
                      {m.options.map((opt, idx) => {
                        const cls = ['cvpsim-opt'];
                        if (reveal) {
                          if (idx === m.correctIndex) cls.push('is-correct');
                          else if (answered && idx === picked) cls.push('is-wrong');
                        }
                        return (
                          <button
                            key={idx}
                            type="button"
                            className={cls.join(' ')}
                            onClick={() =>
                              setStore(prev => ({
                                ...prev,
                                quiz: { ...prev.quiz, [m.uid]: idx },
                              }))
                            }
                          >
                            <span className="cvpsim-opt-ltr">{LETTERS[idx]}</span>
                            <span>{opt}</span>
                          </button>
                        );
                      })}
                    </div>

                    {m.arNote && (
                      <>
                        <div>
                          <button
                            type="button"
                            className={`cvpsim-soft-toggle${arOpen ? ' is-open' : ''}`}
                            onClick={() => toggleAr(arKey)}
                            aria-expanded={arOpen}
                          >
                            <Languages size={13} />
                            <span>{arOpen ? 'إخفاء الشرح بالعربي' : 'الشرح بالعربي'}</span>
                          </button>
                        </div>
                        {arOpen && (
                          <div className="cvpsim-ar-box">
                            <div className="cvpsim-ar-text">{m.arNote}</div>
                          </div>
                        )}
                      </>
                    )}
                  </article>
                );
              })
            )}
          </div>
        )}
      </main>
    </div>
  );
}
