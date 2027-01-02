import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { motion, AnimatePresence } from 'motion/react';
import {
  Search,
  X,
  RotateCcw,
  ChevronDown,
  Clock,
  Pause,
  Play,
  Shuffle,
  ArrowLeft,
  ArrowRight,
  Calculator,
  AlertTriangle,
  Stethoscope,
  ClipboardList,
  Download,
} from 'lucide-react';
import BorderGlow from '../components/rb/BorderGlow';
import ShinyText from '../components/rb/ShinyText';
import BlurText from '../components/rb/BlurText';
import CountUp from '../components/rb/CountUp';
import SpotlightCard from '../components/rb/SpotlightCard';
import Stack from '../components/rb/Stack';
import {
  SegmentedControl,
  TabPillBar,
  CheckboxDoneChip,
} from '../components/db/MotionPrimitives';
import '../styles/cvp-rescue.css';

export type CvpMainTab = 'cases16' | 'labib53' | 'predicted' | 'written' | 'mcq' | 'hub';

interface MnemItem {
  ar: string;
  en: string;
}

interface MnemBlock {
  label?: string;
  phrase: string;
  items: MnemItem[];
}

interface LabibItem {
  num: number;
  sec: number;
  sec_title: string;
  q: string;
  is_new: boolean;
  is_seif_top5: boolean;
  mnemonics: MnemBlock[];
  ans_html: string;
  tip?: string;
}

interface McqItem {
  uid: string;
  num: number;
  kind: 'mcq';
  text: string;
  options: string[];
  correctIndex: number;
  sources: string[];
  topic: string;
  pt11: boolean;
  pt10: boolean;
  pt12: boolean;
  hook: string;
  correction: string;
  prob_label: string;
  badge_kind: string;
}

interface WrittenItem {
  id: string;
  rank: number;
  tier: 'tier1' | 'tier2' | 'tier3';
  title: string;
  past_tag: string;
  tags: string[];
  mnemonics: MnemBlock[];
  html: string;
  tip: string;
  in_pt12_book: boolean;
  in_past_written: boolean;
}

interface CaseQuestion {
  id: string;
  marks: number;
  ref: string;
  q: string;
  mnemonics: MnemBlock[];
  ans_html: string;
}

interface CaseStudy {
  id: string;
  title: string;
  badge: string;
  vignette: string;
  questions: CaseQuestion[];
}

interface Flashcard {
  uid: string;
  cat: string;
  q: string;
  ans: string[];
  note: string;
}

interface OfficialCaseQ {
  id: string;
  q: string;
  ref: string;
  mnemonics: MnemBlock[];
  ans_html: string;
}

interface OfficialCase {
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
  questions: OfficialCaseQ[];
}

interface RescueData {
  meta: {
    updatedAt: string;
    examDate: string;
    format: string;
    casesDropNote: string;
  };
  stats: Record<string, number>;
  officialCases16: OfficialCase[];
  cardiacPhasesTable: { headers: string[]; rows: string[][] };
  ecgSummaryTable: { headers: string[]; rows: string[][] };
  labib53: LabibItem[];
  mcqs: McqItem[];
  written: WrittenItem[];
  predicted: {
    mcq_uids: string[];
    written_ids: string[];
    cases: CaseStudy[];
  };
  tuhdidat: { group: string; items: string[] }[];
  casesTable: { headers: string[]; rows: string[][] };
  flashcards: Flashcard[];
}

interface PersistState {
  c16: Record<string, 1>;
  l53: Record<number, 1>;
  saved: Record<string, 1>;
  quiz: Record<string, number>;
  wrongFirst: Record<string, 1>;
  chk: Record<string, 1>;
}

const STORE_KEY = 'pt12_cvp_rescue_v2';
const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

function readState(): PersistState {
  try {
    const raw = localStorage.getItem(STORE_KEY);
    if (raw) {
      const p = JSON.parse(raw);
      return {
        c16: p.c16 || {},
        l53: p.l53 || {},
        saved: p.saved || {},
        quiz: p.quiz || {},
        wrongFirst: p.wrongFirst || {},
        chk: p.chk || {},
      };
    }
  } catch {
    // ignore storage failures
  }
  return { c16: {}, l53: {}, saved: {}, quiz: {}, wrongFirst: {}, chk: {} };
}

function MnemonicBlocks({ mnems }: { mnems?: MnemBlock[] }) {
  if (!mnems || !mnems.length) return null;
  return (
    <div className="cvpr-mnems-wrap">
      {mnems.map((m, idx) => (
        <div key={idx} className="cvpr-mnem">
          <span className="cvpr-mnem-tag">
            مفتاح الحفظ{m.label ? ` · ${m.label}` : ''}
          </span>
          <div className="cvpr-mnem-phrase">«{m.phrase}»</div>
          <div className="cvpr-mnem-map">
            {m.items.map((it, ii) => (
              <div key={ii} className="cvpr-mnem-chip">
                <span className="cvpr-mnem-ar">{it.ar}</span>
                <bdi className="cvpr-mnem-en" dir="ltr">
                  {it.en}
                </bdi>
              </div>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}

function badgeCls(kind: string) {
  if (kind === 'hot') return 'cvpr-pill-hot';
  if (kind === 'amber') return 'cvpr-pill-amber';
  if (kind === 'new') return 'cvpr-pill-green';
  return 'cvpr-pill-muted';
}

function formatTimer(sec: number) {
  const s = Math.max(0, sec);
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const r = s % 60;
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
}

export default function CvpFinalRescuePage({
  externalTab,
  onSyncTab,
}: {
  externalTab?: CvpMainTab;
  onSyncTab?: (t: CvpMainTab) => void;
}) {
  const [data, setData] = useState<RescueData | null>(null);
  const [loadErr, setLoadErr] = useState<string | null>(null);
  const [tab, setTab] = useState<CvpMainTab>(externalTab || 'cases16');
  const [query, setQuery] = useState('');
  const [alertOpen, setAlertOpen] = useState(true);
  const [cardiacCheatOpen, setCardiacCheatOpen] = useState(true);

  const [store, setStore] = useState<PersistState>(() => readState());
  const [recallMode, setRecallMode] = useState(false);
  const [revealed, setRevealed] = useState<Record<string, boolean>>({});
  const [quizMode, setQuizMode] = useState<'cram' | 'quiz'>('cram');
  const [expandedOpts, setExpandedOpts] = useState<Record<string, boolean>>({});
  const [onlyWrong, setOnlyWrong] = useState(false);

  const [c16Filter, setC16Filter] = useState('all');
  const [l53Filter, setL53Filter] = useState('all');
  const [predPart, setPredPart] = useState<'both' | 'mcq' | 'cases'>('both');
  const [wrFilter, setWrFilter] = useState('all');
  const [mcqFilter, setMcqFilter] = useState('all');
  const [hubSub, setHubSub] = useState<'analysis' | 'cards' | 'checklist'>('analysis');

  const [cardCat, setCardCat] = useState('all');
  const [cardView, setCardView] = useState<'deck' | 'stack' | 'grid'>('deck');
  const [cardIdx, setCardIdx] = useState(0);
  const [cardOrder, setCardOrder] = useState<number[]>([]);
  const [flipped, setFlipped] = useState<Record<string, boolean>>({});

  // Karvonen quick calculator
  const [rhr, setRhr] = useState(80);
  const [mhr, setMhr] = useState(180);
  const [pct, setPct] = useState(60);

  // 2-hour sprint timer
  const [timerSec, setTimerSec] = useState(7200);
  const [timerOn, setTimerOn] = useState(false);
  const searchRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (externalTab && externalTab !== tab) {
      setTab(externalTab);
    }
  }, [externalTab, tab]);

  const changeTab = (next: CvpMainTab) => {
    setTab(next);
    onSyncTab?.(next);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  useEffect(() => {
    let alive = true;
    fetch('/data/cvp-final-rescue.json')
      .then(r => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((d: RescueData) => {
        if (!alive) return;
        setData(d);
        setCardOrder(d.flashcards.map((_, i) => i));
      })
      .catch(e => {
        if (alive) setLoadErr(String(e));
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
    if (!timerOn) return;
    const id = window.setInterval(() => {
      setTimerSec(prev => (prev > 0 ? prev - 1 : 0));
    }, 1000);
    return () => window.clearInterval(id);
  }, [timerOn]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const el = document.activeElement;
      const inInput =
        el && (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA');
      if (e.key === '/' && !inInput) {
        e.preventDefault();
        searchRef.current?.focus();
      } else if (e.key.toLowerCase() === 'h' && !inInput) {
        if (tab === 'cases16' || tab === 'labib53' || tab === 'written') {
          setRecallMode(r => !r);
          setRevealed({});
        }
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [tab]);

  const toggleC16 = (qid: string) =>
    setStore(prev => {
      const next = { ...prev.c16 };
      if (next[qid]) delete next[qid];
      else next[qid] = 1;
      return { ...prev, c16: next };
    });

  const toggleL53 = (num: number) =>
    setStore(prev => {
      const next = { ...prev.l53 };
      if (next[num]) delete next[num];
      else next[num] = 1;
      return { ...prev, l53: next };
    });

  const toggleSaved = (uid: string) =>
    setStore(prev => {
      const next = { ...prev.saved };
      if (next[uid]) delete next[uid];
      else next[uid] = 1;
      return { ...prev, saved: next };
    });

  const toggleChk = (key: string) =>
    setStore(prev => {
      const next = { ...prev.chk };
      if (next[key]) delete next[key];
      else next[key] = 1;
      return { ...prev, chk: next };
    });

  const handlePickMcq = (it: McqItem, idx: number) => {
    setStore(prev => {
      const isFirst = prev.quiz[it.uid] === undefined && !prev.wrongFirst[it.uid];
      const nextQuiz = { ...prev.quiz, [it.uid]: idx };
      const nextSaved = { ...prev.saved };
      const nextWrong = { ...prev.wrongFirst };
      if (idx === it.correctIndex && isFirst) {
        nextSaved[it.uid] = 1;
      } else if (idx !== it.correctIndex && isFirst) {
        nextWrong[it.uid] = 1;
      }
      return { ...prev, quiz: nextQuiz, saved: nextSaved, wrongFirst: nextWrong };
    });
  };

  const resetQuizOnly = () => {
    setStore(prev => ({ ...prev, quiz: {}, wrongFirst: {} }));
    setOnlyWrong(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const resetAll = () => {
    if (!window.confirm('متأكد تمسح كل التقدم وعلامات الحفظ؟')) return;
    setStore({ c16: {}, l53: {}, saved: {}, quiz: {}, wrongFirst: {}, chk: {} });
    setRevealed({});
    setOnlyWrong(false);
  };

  const qLower = query.trim().toLowerCase();

  const predMcqs = useMemo(() => {
    if (!data) return [];
    const map = new Map(data.mcqs.map(m => [m.uid, m]));
    return data.predicted.mcq_uids.map(id => map.get(id)).filter((x): x is McqItem => !!x);
  }, [data]);

  const c16TotalQs = useMemo(
    () => (data ? data.officialCases16.reduce((sum, c) => sum + c.questions.length, 0) : 0),
    [data]
  );
  const c16DoneCount = useMemo(() => Object.keys(store.c16).length, [store.c16]);
  const l53DoneCount = useMemo(() => Object.keys(store.l53).length, [store.l53]);
  const mcqDoneCount = useMemo(() => Object.keys(store.saved).length, [store.saved]);
  const chkDoneCount = useMemo(() => Object.keys(store.chk).length, [store.chk]);

  const overallPct = useMemo(() => {
    if (!data) return 0;
    const total = c16TotalQs + data.labib53.length + data.mcqs.length;
    const done = c16DoneCount + l53DoneCount + mcqDoneCount;
    return total ? Math.round((done / total) * 100) : 0;
  }, [data, c16TotalQs, c16DoneCount, l53DoneCount, mcqDoneCount]);

  if (loadErr) {
    return (
      <div className="cvpr-empty">
        مشكلة في تحميل البيانات: <span className="cvpr-en">{loadErr}</span>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="cvpr-page">
        <div className="cvpr-panel" style={{ padding: 28, textAlign: 'center', color: 'var(--muted)' }}>
          بنجهزلك خطة الساعتين وملف د. لبيب...
        </div>
      </div>
    );
  }

  const renderMcqCard = (it: McqItem, displayNum: number) => {
    const isSaved = !!store.saved[it.uid];
    const rightText = it.options[it.correctIndex];
    const picked = store.quiz[it.uid];
    const answered = picked !== undefined;
    const showOpts = !!expandedOpts[it.uid];

    return (
      <SpotlightCard
        key={it.uid}
        className={`cvpr-card${isSaved ? ' is-done' : ''}`}
        spotlightColor="rgba(232, 210, 181, 0.18)"
        intensity={0.11}
        borderGlow={0.35}
      >
        <div className="cvpr-card-head">
          <div className="cvpr-badges">
            <span className="cvpr-num">#{displayNum}</span>
            <span className={`cvpr-pill ${badgeCls(it.badge_kind)}`}>{it.prob_label}</span>
            {it.correction && <span className="cvpr-pill cvpr-pill-hot">تعديل</span>}
          </div>
          <CheckboxDoneChip
            checked={isSaved}
            labelChecked="حفظته"
            labelUnchecked="احفظه"
            onToggle={() => toggleSaved(it.uid)}
          />
        </div>
        <div className="cvpr-src">{it.sources.join(' · ')}</div>
        <p className="cvpr-q-en">{it.text}</p>

        {quizMode === 'cram' ? (
          <>
            <div className="cvpr-cram-ans">
              <span>✓</span>
              <span>{rightText}</span>
            </div>
            <button
              type="button"
              className="cvpr-opts-toggle"
              onClick={() => setExpandedOpts(p => ({ ...p, [it.uid]: !p[it.uid] }))}
            >
              {showOpts ? 'إخفاء الاختيارات' : 'عرض باقي الاختيارات'}
            </button>
            {showOpts && (
              <div className="cvpr-mini-opts">
                {it.options.map((o, i) => (
                  <div
                    key={i}
                    className={`cvpr-mini-opt${i === it.correctIndex ? ' is-right' : ''}`}
                  >
                    {LETTERS[i]}. {o}
                  </div>
                ))}
              </div>
            )}
            {it.hook && (
              <div className="cvpr-tip">
                <b>ملحوظة:</b> {it.hook}
              </div>
            )}
            {it.correction && <div className="cvpr-fix">{it.correction}</div>}
          </>
        ) : (
          <>
            <div className="cvpr-quiz-opts">
              {it.options.map((o, i) => {
                const cls = ['cvpr-quiz-opt'];
                if (answered) {
                  if (i === it.correctIndex) cls.push('is-correct');
                  else if (i === picked) cls.push('is-wrong');
                }
                return (
                  <button
                    key={i}
                    type="button"
                    className={cls.join(' ')}
                    onClick={() => handlePickMcq(it, i)}
                  >
                    <span className="cvpr-opt-ltr">{LETTERS[i]}</span>
                    <span>{o}</span>
                  </button>
                );
              })}
            </div>
            {answered && it.hook && (
              <div className="cvpr-tip">
                <b>ملحوظة:</b> {it.hook}
              </div>
            )}
            {answered && it.correction && <div className="cvpr-fix">{it.correction}</div>}
          </>
        )}
      </SpotlightCard>
    );
  };

  // Filtered views
  const filteredCases16 = data.officialCases16.filter(c => {
    if (c16Filter === 'top4' && c.tier !== 'top4') return false;
    if (c16Filter === 'backup4' && c.tier !== 'backup4') return false;
    if (c16Filter === 'rest8' && c.tier !== 'rest8') return false;
    if (c16Filter === 'lung' && c.part !== 'lung') return false;
    if (c16Filter === 'cardiac' && c.part !== 'cardiac') return false;
    if (c16Filter === 'unsaved' && c.questions.every(cq => store.c16[cq.id])) return false;
    if (!qLower) return true;
    const qsStr = c.questions
      .map(
        cq =>
          `${cq.q} ${cq.ref} ${cq.ans_html} ${cq.mnemonics
            .map(m => `${m.phrase} ${m.items.map(i => i.en).join(' ')}`)
            .join(' ')}`
      )
      .join(' ');
    return `${c.orig_label} ${c.title} ${c.overlap_note} ${c.vignette} ${qsStr}`
      .toLowerCase()
      .includes(qLower);
  });

  const cases16Grouped: { tier: OfficialCase['tier']; title: string; items: OfficialCase[] }[] = [];
  const tierTitles: Record<OfficialCase['tier'], string> = {
    top4: 'الأولوية القصوى — احفظهم صم للتقفيل (#1 – #4)',
    backup4: 'خطة تانية — لو غيّر أو جاب Restrictive / Cardio (#5 – #8)',
    rest8: 'باقي ملف الـ 16 Cases — للاطلاع السريع والـ MCQ (#9 – #16)',
  };
  for (const cs of filteredCases16) {
    const last = cases16Grouped[cases16Grouped.length - 1];
    if (last && last.tier === cs.tier) last.items.push(cs);
    else cases16Grouped.push({ tier: cs.tier, title: tierTitles[cs.tier], items: [cs] });
  }

  const filteredLabib = data.labib53.filter(x => {
    if (l53Filter === 'seif' && !x.is_seif_top5) return false;
    if (l53Filter === 's14' && (x.sec < 1 || x.sec > 4)) return false;
    if (l53Filter === 's58' && (x.sec < 5 || x.sec > 8)) return false;
    if (l53Filter === 's910' && x.sec < 9) return false;
    if (l53Filter === 'unsaved' && store.l53[x.num]) return false;
    if (!qLower) return true;
    const mStr = x.mnemonics.map(m => `${m.phrase} ${m.items.map(i => i.en).join(' ')}`).join(' ');
    return `${x.num} ${x.sec_title} ${x.q} ${x.ans_html} ${mStr} ${x.tip || ''}`
      .toLowerCase()
      .includes(qLower);
  });

  const labibGrouped: { sec: number; title: string; items: LabibItem[] }[] = [];
  for (const item of filteredLabib) {
    const last = labibGrouped[labibGrouped.length - 1];
    if (last && last.sec === item.sec) last.items.push(item);
    else labibGrouped.push({ sec: item.sec, title: item.sec_title, items: [item] });
  }

  const predQuizAnswered = predMcqs.filter(m => store.quiz[m.uid] !== undefined).length;
  const predQuizRight = predMcqs.filter(m => store.quiz[m.uid] === m.correctIndex).length;
  const predMarkOutOf30 = ((predQuizRight * 30) / 80).toFixed(2);

  const visiblePredMcqs = predMcqs.filter(m => {
    if (onlyWrong && store.quiz[m.uid] !== undefined && store.quiz[m.uid] === m.correctIndex) return false;
    if (onlyWrong && store.quiz[m.uid] === undefined) return false;
    if (!qLower) return true;
    return `${m.text} ${m.options.join(' ')} ${m.hook} ${m.correction} ${m.sources.join(' ')}`
      .toLowerCase()
      .includes(qLower);
  });

  const visibleWritten = data.written.filter(w => {
    if (wrFilter === 't1' && w.tier !== 'tier1') return false;
    if (wrFilter === 'past' && !w.in_past_written) return false;
    if (wrFilter === 'pt12' && !w.in_pt12_book) return false;
    if (!qLower) return true;
    const mStr = w.mnemonics.map(m => `${m.phrase} ${m.items.map(i => i.en).join(' ')}`).join(' ');
    return `${w.title} ${w.past_tag} ${w.html} ${mStr} ${w.tip}`.toLowerCase().includes(qLower);
  });

  const visibleBankMcqs = data.mcqs.filter(m => {
    if (mcqFilter === 'pt11' && !m.pt11) return false;
    if (mcqFilter === 'pt10' && !m.pt10) return false;
    if (mcqFilter === 'pt12' && !m.pt12) return false;
    if (mcqFilter === 'fixes' && !m.correction) return false;
    if (mcqFilter === 'unsaved' && store.saved[m.uid]) return false;
    if (mcqFilter === 'wrong' && !(store.quiz[m.uid] !== undefined && store.quiz[m.uid] !== m.correctIndex)) return false;
    if (!qLower) return true;
    return `${m.num} ${m.text} ${m.options.join(' ')} ${m.hook} ${m.correction} ${m.sources.join(' ')}`
      .toLowerCase()
      .includes(qLower);
  });

  const bankQuizAnswered = visibleBankMcqs.filter(m => store.quiz[m.uid] !== undefined).length;
  const bankQuizRight = visibleBankMcqs.filter(m => store.quiz[m.uid] === m.correctIndex).length;

  const cardCats = ['all', 'ECG & أرقام', 'Rehab & أرقام', 'Chest & أرقام', 'Cardio & جراحة', 'ICU & تصحيحات', 'Vascular PT12'];
  const orderedCards = (cardOrder.length ? cardOrder : data.flashcards.map((_, i) => i)).map(
    i => data.flashcards[i]
  );
  const visibleCards = orderedCards.filter(c => {
    if (cardCat !== 'all' && c.cat !== cardCat) return false;
    if (!qLower) return true;
    return `${c.cat} ${c.q} ${c.ans.join(' ')} ${c.note}`.toLowerCase().includes(qLower);
  });
  const safeCardIdx = visibleCards.length ? cardIdx % visibleCards.length : 0;

  const karvTarget = Math.round(rhr + (pct / 100) * (mhr - rhr));

  return (
    <div className="cvpr-page">
      {/* 1. REACT BITS HERO */}
      <BorderGlow
        className="cvpr-hero-glow"
        colors={['#8a2a1f', '#e8b878', '#c2d09f']}
        backgroundColor="#262721"
        borderRadius={22}
        glowRadius={32}
        glowIntensity={0.65}
        fillOpacity={0.22}
        animated
      >
        <section className="cvpr-hero">
          <div className="cvpr-hero-top">
            <div className="cvpr-status-pill">
              <span className="cvpr-dot" aria-hidden="true" />
              <ShinyText
                text="تحديث 2 يناير · نزل ملف الـ 16 Cases الرسمي (د. محمود لبيب)"
                color="#e8d2b5"
                shineColor="#fff4de"
                speed={4}
              />
            </div>
            <div className="cvpr-hero-links">
              <a
                className="cvpr-link-pill cvpr-link-pdf"
                href="/downloads/Pivot_CVP_PT_Written_PT12.pdf"
                download
              >
                <Download size={13} />
                <span>تحميل PDF للطباعة</span>
              </a>
              <Link className="cvpr-link-pill" to="/year-3/cvp/oral">
                العملي والشفوي
              </Link>
              <Link className="cvpr-link-pill" to="/year-3/cvp/midterm">
                الميد
              </Link>
            </div>
          </div>

          <h1 className="cvpr-hero-title">
            <BlurText
              text="خطة التقفيل — ملف الـ 16 Cases الرسمي + الـ 53 سؤال + نظام 80+2"
              trigger="load"
              animateBy="words"
              delay={22}
              stepDuration={0.22}
              distance={18}
              blur={6}
            />
          </h1>

          <p className="cvpr-hero-sub">
            نزل رسمياً ملف الـ <span className="cvpr-en">16 Cases</span> (<span className="cvpr-en">10 Lung + 6 Cardiac</span>) — مرتبينلك بالأولوية القصوى بمفاتيح الحفظ مع الـ{' '}
            <span className="cvpr-en">53</span> سؤال و<span className="cvpr-en">{data.mcqs.length} MCQ</span>. معاد الامتحان: <b>الأحد 3 يناير · 10–12 ظ</b>.
          </p>

          <div className="cvpr-kpi-grid">
            <div className="cvpr-kpi">
              <div className="cvpr-kpi-num">
                <CountUp to={data.stats.officialCases} trigger="load" duration={0.85} />
              </div>
              <div className="cvpr-kpi-lbl">Case رسمية مرتبة بالأهمية</div>
            </div>
            <div className="cvpr-kpi">
              <div className="cvpr-kpi-num">
                <CountUp to={data.stats.labib53} trigger="load" duration={0.9} />
              </div>
              <div className="cvpr-kpi-lbl">سؤال ملف د. لبيب (بالزتونة)</div>
            </div>
            <div className="cvpr-kpi">
              <div className="cvpr-kpi-num">
                <CountUp to={80} trigger="load" duration={0.95} />
              </div>
              <div className="cvpr-kpi-lbl">MCQ بابل شيت (30 درجة)</div>
            </div>
            <div className="cvpr-kpi">
              <div className="cvpr-kpi-num">
                <CountUp to={overallPct} suffix="%" trigger="load" duration={0.85} />
              </div>
              <div className="cvpr-kpi-lbl">نسبة إنجازك الإجمالية</div>
            </div>
          </div>

          <div>
            <button
              type="button"
              className="cvpr-alert-toggle"
              onClick={() => setAlertOpen(o => !o)}
              aria-expanded={alertOpen}
            >
              <span style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
                <AlertTriangle size={15} color="#e8b878" />
                <span>خلاصة الموقف النهائي — تحديث 2 يناير (الملفين معانا)</span>
              </span>
              <ChevronDown
                size={16}
                style={{
                  transform: alertOpen ? 'rotate(180deg)' : 'rotate(0)',
                  transition: 'transform 0.2s ease',
                }}
              />
            </button>
            <AnimatePresence initial={false}>
              {alertOpen && (
                <motion.div
                  className="cvpr-alert-body"
                  initial={{ opacity: 0, height: 0 }}
                  animate={{ opacity: 1, height: 'auto' }}
                  exit={{ opacity: 0, height: 0 }}
                  transition={{ duration: 0.22 }}
                  style={{ overflow: 'hidden' }}
                >
                  <ul>
                    <li>
                      <b>التأكيد الرسمي (2 يناير · 12:13 ص):</b> محمد هاني أكد إن <b>الملفين معانا</b>: ملف الـ{' '}
                      <span className="cvpr-en"><b>53</b></span> سؤال + ملف الـ <span className="cvpr-en"><b>16 Cases</b></span> (<span className="cvpr-en">10 Lung + 6 Cardiac</span>) — والامتحان ثابت: <span className="cvpr-en"><b>80 MCQ</b></span> (30 درجة) + <span className="cvpr-en"><b>2 Cases × 5</b></span> ريتن (20 درجة).
                    </li>
                    <li>
                      <b>اكتشاف التطابق القاتل:</b> <span className="cvpr-en"><b>Lung Case 1 (COPD/Emphysema)</b></span> مطابقة{' '}
                      <b>5/5</b> لملف 31 ديسمبر (<span className="cvpr-en">Q25, Q26, Q40, Q47–49</span>)، و<span className="cvpr-en"><b>Lung Case 6 (Lung Abscess RUL)</b></span> مطابقة <b>4/4</b> لآخر <span className="cvpr-en">Section 10 (Q28, Q50–53)</span>!
                    </li>
                    <li>
                      <b>أقل عدد تذاكره وتقفّل الـ 20 درجة مقالي:</b> الـ <b>4 Cases بتوع الأولوية القصوى</b> (
                      <span className="cvpr-en">Lung 1 · Lung 6 · Lung 2 · Cardiac 1</span>) + <b>جدول الـ 4 Phases والـ ECG</b> (يحل <span className="cvpr-en">Cardiac Cases 1–4</span> في 5 دقائق!).
                    </li>
                    <li>
                      <b>ملف الـ 53 سؤال بعد الفلترة:</b> <b>26 سؤالاً</b> متقاطعين مع ملف الـ <span className="cvpr-en">Cases</span> (<span className="cvpr-en">Q11, Q21–31, Q35–36, Q38–41, Q44, Q47–53</span>) و<b>27 سؤالاً</b> يتذاكروا سريع كـ <span className="cvpr-en">MCQ</span>.
                    </li>
                  </ul>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </section>
      </BorderGlow>

      {/* 2. PRIMARY 6 TABS */}
      <div className="cvpr-nav-row">
        <TabPillBar
          layoutId="cvprMainTab"
          value={tab}
          onChange={id => changeTab(id as CvpMainTab)}
          items={[
            { id: 'cases16', label: 'ملف الـ Cases (16)' },
            { id: 'labib53', label: 'ملف د. لبيب (53)' },
            { id: 'predicted', label: 'الامتحان المتوقع (80+2)' },
            { id: 'written', label: 'المقالي (28)' },
            { id: 'mcq', label: `بنك الـ MCQ (${data.mcqs.length})` },
            { id: 'hub', label: 'التحليل والكاردات' },
          ]}
        />
      </div>

      {/* 3. COMPACT STICKY STUDY TOOLBAR */}
      <div className="cvpr-toolbar">
        <div className="cvpr-search-wrap">
          <Search size={15} className="cvpr-search-ico" />
          <input
            ref={searchRef}
            type="search"
            className="cvpr-search"
            placeholder="ابحث (COPD, ABI, Q51, Karvonen, RUL, ECG...) — اختصار /"
            value={query}
            onChange={e => setQuery(e.target.value)}
          />
          {query && (
            <button
              type="button"
              className="cvpr-search-clear"
              onClick={() => setQuery('')}
              aria-label="مسح البحث"
            >
              <X size={13} />
            </button>
          )}
        </div>

        <div className="cvpr-tool-actions">
          {tab === 'cases16' || tab === 'labib53' || tab === 'written' ? (
            <SegmentedControl
              layoutId="cvprRecallSeg"
              subtle
              value={recallMode ? 'hide' : 'show'}
              onChange={v => {
                setRecallMode(v === 'hide');
                setRevealed({});
              }}
              options={[
                { id: 'show', label: 'عرض الحل' },
                { id: 'hide', label: 'اختبر نفسك (H)' },
              ]}
            />
          ) : tab === 'mcq' || tab === 'predicted' ? (
            <SegmentedControl
              layoutId="cvprQuizSeg"
              subtle
              value={quizMode}
              onChange={v => setQuizMode(v as 'cram' | 'quiz')}
              options={[
                { id: 'cram', label: 'حفظ سريع' },
                { id: 'quiz', label: 'اختبر نفسك' },
              ]}
            />
          ) : null}

          <button
            type="button"
            className={`cvpr-timer-pill${timerOn ? ' is-running' : ''}`}
            onClick={() => setTimerOn(t => !t)}
            title="تايمر خطة الساعتين"
          >
            {timerOn ? <Pause size={13} /> : <Play size={13} />}
            <Clock size={13} />
            <span>{formatTimer(timerSec)}</span>
          </button>

          <button
            type="button"
            className="cvpr-icon-btn"
            onClick={resetAll}
            title="تصفير كل التقدم"
          >
            <RotateCcw size={13} />
            <span>تصفير</span>
          </button>
        </div>
      </div>

      {/* 4. TAB CONTENT */}
      {tab === 'cases16' && (
        <div className="cvpr-list">
          <div className="cvpr-prog-wrap">
            <span style={{ whiteSpace: 'nowrap' }}>
              حفظت <span className="cvpr-en">{c16DoneCount} / {c16TotalQs}</span> سؤال في الـ 16 Cases
            </span>
            <div className="cvpr-prog-track">
              <div
                className="cvpr-prog-fill"
                style={{
                  width: `${c16TotalQs ? Math.round((c16DoneCount / c16TotalQs) * 100) : 0}%`,
                }}
              />
            </div>
            <span className="cvpr-en" style={{ color: 'var(--green)' }}>
              {c16TotalQs ? Math.round((c16DoneCount / c16TotalQs) * 100) : 0}%
            </span>
          </div>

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
                className={`cvpr-subpill${c16Filter === f.id ? ' is-active' : ''}`}
                onClick={() => setC16Filter(f.id)}
              >
                {f.label}
              </button>
            ))}
          </div>

          <div className="cvpr-panel" style={{ gap: 8 }}>
            <button
              type="button"
              className="cvpr-alert-toggle"
              onClick={() => setCardiacCheatOpen(o => !o)}
              aria-expanded={cardiacCheatOpen}
            >
              <span style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
                <Stethoscope size={15} color="#c2d09f" />
                <span>جدول د. لبيب الجامع: الـ 4 Phases + الـ ECG (يحل Cardiac 1–4 في 5 دقايق)</span>
              </span>
              <ChevronDown
                size={16}
                style={{
                  transform: cardiacCheatOpen ? 'rotate(180deg)' : 'rotate(0)',
                  transition: 'transform 0.2s ease',
                }}
              />
            </button>
            <AnimatePresence initial={false}>
              {cardiacCheatOpen && (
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
                          {data.cardiacPhasesTable.headers.map((h, i) => (
                            <th key={i}>{h}</th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {data.cardiacPhasesTable.rows.map((row, ri) => (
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
                          {data.ecgSummaryTable.headers.map((h, i) => (
                            <th key={i}>{h}</th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {data.ecgSummaryTable.rows.map((row, ri) => (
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

          {cases16Grouped.length === 0 ? (
            <div className="cvpr-empty">مفيش Cases مطابقة للفلتر أو البحث ده.</div>
          ) : (
            cases16Grouped.map(grp => (
              <div key={grp.tier} style={{ display: 'flex', flexDirection: 'column', gap: 11 }}>
                <div className="cvpr-sec-banner cvpr-sec-banner-ar">
                  <h3>{grp.title}</h3>
                  <span
                    className={`cvpr-pill ${
                      grp.tier === 'top4'
                        ? 'cvpr-pill-hot'
                        : grp.tier === 'backup4'
                          ? 'cvpr-pill-amber'
                          : 'cvpr-pill-muted'
                    }`}
                  >
                    {grp.items.length} Cases
                  </span>
                </div>
                {grp.items.map(cs => {
                  const tierPillCls =
                    cs.tier === 'top4'
                      ? 'cvpr-pill-hot'
                      : cs.tier === 'backup4'
                        ? 'cvpr-pill-amber'
                        : 'cvpr-pill-muted';
                  const doneInCase = cs.questions.filter(q => store.c16[q.id]).length;
                  return (
                    <div key={cs.id} className="cvpr-case-box">
                      <div className="cvpr-card-head">
                        <div className="cvpr-badges">
                          <span className="cvpr-num">#{cs.rank}</span>
                          <span className={`cvpr-pill ${tierPillCls}`}>{cs.tier_label}</span>
                          <span className="cvpr-pill cvpr-pill-green">{cs.orig_label}</span>
                          <span className="cvpr-pill cvpr-pill-muted">
                            {doneInCase}/{cs.questions.length}
                          </span>
                        </div>
                        <span className="cvpr-pill cvpr-pill-amber">{cs.badge}</span>
                      </div>

                      <b className="cvpr-q-en" style={{ color: 'var(--beige)', fontSize: 14.5 }}>
                        {cs.title}
                      </b>

                      <div className="cvpr-overlap-note">{cs.overlap_note}</div>
                      <div className="cvpr-case-vignette">{cs.vignette}</div>

                      {cs.questions.map(cq => {
                        const done = !!store.c16[cq.id];
                        const isHidden = recallMode && !revealed[cq.id];
                        return (
                          <SpotlightCard
                            key={cq.id}
                            className={`cvpr-card${done ? ' is-done' : ''}`}
                            spotlightColor={
                              cs.tier === 'top4'
                                ? 'rgba(240, 147, 127, 0.18)'
                                : 'rgba(232, 210, 181, 0.14)'
                            }
                            intensity={0.1}
                            borderGlow={0.32}
                          >
                            <div className="cvpr-card-head">
                              <span className="cvpr-badges">
                                <span className="cvpr-pill cvpr-pill-muted">{cq.ref}</span>
                              </span>
                              <CheckboxDoneChip
                                checked={done}
                                labelChecked="حفظته"
                                labelUnchecked="حفظته"
                                onToggle={() => toggleC16(cq.id)}
                              />
                            </div>
                            <p className="cvpr-q-en">{cq.q}</p>
                            {isHidden ? (
                              <button
                                type="button"
                                className="cvpr-reveal-btn"
                                onClick={() => setRevealed(p => ({ ...p, [cq.id]: true }))}
                              >
                                اكشف مفتاح الحفظ والإجابة الرسمية ↓
                              </button>
                            ) : (
                              <>
                                <MnemonicBlocks mnems={cq.mnemonics} />
                                <div
                                  className="cvpr-body"
                                  dangerouslySetInnerHTML={{ __html: cq.ans_html }}
                                />
                              </>
                            )}
                          </SpotlightCard>
                        );
                      })}
                    </div>
                  );
                })}
              </div>
            ))
          )}
        </div>
      )}

      {tab === 'labib53' && (
        <div className="cvpr-list">
          <div className="cvpr-prog-wrap">
            <span style={{ whiteSpace: 'nowrap' }}>
              حفظت <span className="cvpr-en">{l53DoneCount} / {data.labib53.length}</span>
            </span>
            <div className="cvpr-prog-track">
              <div
                className="cvpr-prog-fill"
                style={{ width: `${Math.round((l53DoneCount / data.labib53.length) * 100)}%` }}
              />
            </div>
            <span className="cvpr-en" style={{ color: 'var(--green)' }}>
              {Math.round((l53DoneCount / data.labib53.length) * 100)}%
            </span>
          </div>

          <div className="cvpr-subbar">
            {[
              { id: 'all', label: `الكل (${data.labib53.length})` },
              { id: 'seif', label: `أولوية سيف الـ 5 (${data.stats.labib53Seif})` },
              { id: 's14', label: '1–4 القلب وECG (19)' },
              { id: 's58', label: '5–8 الرئة والكحة (22)' },
              { id: 's910', label: '9–10 PAD & Cases (12)' },
              { id: 'unsaved', label: `لسه (${data.labib53.length - l53DoneCount})` },
            ].map(f => (
              <button
                key={f.id}
                type="button"
                className={`cvpr-subpill${l53Filter === f.id ? ' is-active' : ''}`}
                onClick={() => setL53Filter(f.id)}
              >
                {f.label}
              </button>
            ))}
          </div>

          {labibGrouped.length === 0 ? (
            <div className="cvpr-empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>
          ) : (
            labibGrouped.map(grp => (
              <div key={grp.sec} style={{ display: 'flex', flexDirection: 'column', gap: 9 }}>
                <div className="cvpr-sec-banner">
                  <h3>{grp.title}</h3>
                  <span className="cvpr-pill cvpr-pill-amber">{grp.items.length} Qs</span>
                </div>
                {grp.items.map(item => {
                  const done = !!store.l53[item.num];
                  const isHidden = recallMode && !revealed[`l_${item.num}`];
                  return (
                    <SpotlightCard
                      key={item.num}
                      className={`cvpr-card${done ? ' is-done' : ''}`}
                      spotlightColor={
                        item.is_seif_top5
                          ? 'rgba(240, 147, 127, 0.2)'
                          : 'rgba(232, 210, 181, 0.16)'
                      }
                      intensity={0.11}
                      borderGlow={0.38}
                    >
                      <div className="cvpr-card-head">
                        <div className="cvpr-badges">
                          <span className="cvpr-num">Q{item.num}</span>
                          {item.is_seif_top5 && (
                            <span className="cvpr-pill cvpr-pill-hot">أولوية قصوى</span>
                          )}
                          {item.is_new && (
                            <span className="cvpr-pill cvpr-pill-green">جديد/حرج</span>
                          )}
                        </div>
                        <CheckboxDoneChip
                          checked={done}
                          labelChecked="حفظته"
                          labelUnchecked="حفظته"
                          onToggle={() => toggleL53(item.num)}
                        />
                      </div>

                      <p className="cvpr-q-en">{item.q}</p>

                      {isHidden ? (
                        <button
                          type="button"
                          className="cvpr-reveal-btn"
                          onClick={() =>
                            setRevealed(p => ({ ...p, [`l_${item.num}`]: true }))
                          }
                        >
                          اكشف مفتاح الحفظ والزتونة ↓
                        </button>
                      ) : (
                        <>
                          <MnemonicBlocks mnems={item.mnemonics} />
                          <div
                            className="cvpr-body"
                            dangerouslySetInnerHTML={{ __html: item.ans_html }}
                          />
                          {item.tip && <div className="cvpr-tip">{item.tip}</div>}
                        </>
                      )}
                    </SpotlightCard>
                  );
                })}
              </div>
            ))
          )}
        </div>
      )}

      {tab === 'predicted' && (
        <div className="cvpr-list">
          <div className="cvpr-panel">
            <h3>
              الامتحان المتوقع على النظام الجديد (50 درجة · <span className="cvpr-en">80 MCQ + 2 Cases × 5</span>)
            </h3>
            <p className="cvpr-hero-sub" style={{ fontSize: 12.5 }}>
              {data.meta.casesDropNote}
            </p>
            <SegmentedControl
              layoutId="cvprPredPart"
              value={predPart}
              onChange={v => setPredPart(v as 'both' | 'mcq' | 'cases')}
              options={[
                { id: 'both', label: 'الكل (80 + 2)' },
                { id: 'mcq', label: 'Part I: 80 MCQ (30 درجة)' },
                { id: 'cases', label: 'Part II: 2 Cases (20 درجة)' },
              ]}
            />
          </div>

          {quizMode === 'quiz' && predPart !== 'cases' && (
            <div className="cvpr-score-bar">
              <span>
                نتيجتك: <span className="cvpr-en">{predQuizRight} / {predQuizAnswered}</span> · درجتك:{' '}
                <span className="cvpr-en">{predMarkOutOf30} / 30</span>
              </span>
              <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                <button
                  type="button"
                  className={`cvpr-subpill${onlyWrong ? ' is-active' : ''}`}
                  onClick={() => setOnlyWrong(w => !w)}
                >
                  غلطاتي بس
                </button>
                <button type="button" className="cvpr-icon-btn" onClick={resetQuizOnly}>
                  <RotateCcw size={13} />
                  <span>إعادة الاختبار</span>
                </button>
              </div>
            </div>
          )}

          {predPart !== 'cases' && (
            <>
              <div className="cvpr-sec-banner">
                <h3>Part I — 80 MCQs (30 Marks · Bubble Sheet)</h3>
                <span className="cvpr-pill cvpr-pill-green">{visiblePredMcqs.length} MCQ</span>
              </div>
              {visiblePredMcqs.map((m, idx) => renderMcqCard(m, idx + 1))}
            </>
          )}

          {predPart !== 'mcq' && (
            <>
              <div className="cvpr-sec-banner">
                <h3>Part II — 2 Case Studies × 5 Written Qs (20 Marks)</h3>
                <button
                  type="button"
                  className="cvpr-subpill"
                  onClick={() => {
                    setRecallMode(r => !r);
                    setRevealed({});
                  }}
                >
                  {recallMode ? 'إظهار كل الإجابات' : 'اخفِ الإجابات'}
                </button>
              </div>
              {data.predicted.cases.map(cs => (
                <div key={cs.id} className="cvpr-case-box">
                  <div className="cvpr-card-head">
                    <span className="cvpr-badges">
                      <Stethoscope size={16} color="#e8b878" />
                      <b className="cvpr-en" style={{ color: 'var(--beige)', fontSize: 14 }}>
                        {cs.title}
                      </b>
                    </span>
                    <span className="cvpr-pill cvpr-pill-amber">{cs.badge}</span>
                  </div>
                  <div className="cvpr-case-vignette">{cs.vignette}</div>
                  {cs.questions.map(cq => {
                    const isHidden = recallMode && !revealed[cq.id];
                    return (
                      <div key={cq.id} className="cvpr-card" style={{ padding: '11px 12px' }}>
                        <div className="cvpr-card-head">
                          <span className="cvpr-badges">
                            <span className="cvpr-pill cvpr-pill-green">{cq.marks} Marks</span>
                            <span className="cvpr-pill cvpr-pill-muted">{cq.ref}</span>
                          </span>
                        </div>
                        <p className="cvpr-q-en">{cq.q}</p>
                        {isHidden ? (
                          <button
                            type="button"
                            className="cvpr-reveal-btn"
                            onClick={() => setRevealed(p => ({ ...p, [cq.id]: true }))}
                          >
                            اكشف الإجابة ومفتاح الحفظ ↓
                          </button>
                        ) : (
                          <>
                            <MnemonicBlocks mnems={cq.mnemonics} />
                            <div
                              className="cvpr-body"
                              dangerouslySetInnerHTML={{ __html: cq.ans_html }}
                            />
                          </>
                        )}
                      </div>
                    );
                  })}
                </div>
              ))}
            </>
          )}
        </div>
      )}

      {tab === 'written' && (
        <div className="cvpr-list">
          <div className="cvpr-subbar">
            {[
              { id: 'all', label: `الكل (${data.written.length})` },
              { id: 't1', label: `الأولوية القصوى (${data.stats.wt1})` },
              { id: 'past', label: `الفعلي PT10·PT11 (${data.stats.wpast})` },
              { id: 'pt12', label: `كتاب PT12 (${data.stats.wpt12})` },
            ].map(f => (
              <button
                key={f.id}
                type="button"
                className={`cvpr-subpill${wrFilter === f.id ? ' is-active' : ''}`}
                onClick={() => setWrFilter(f.id)}
              >
                {f.label}
              </button>
            ))}
          </div>

          {visibleWritten.map(w => {
            const isHidden = recallMode && !revealed[w.id];
            const tierCls =
              w.tier === 'tier1'
                ? 'cvpr-pill-hot'
                : w.tier === 'tier2'
                  ? 'cvpr-pill-amber'
                  : 'cvpr-pill-muted';
            const tierTxt =
              w.tier === 'tier1' ? 'أولوية قصوى' : w.tier === 'tier2' ? 'مرشّح بقوة' : 'تكملة';
            return (
              <SpotlightCard
                key={w.id}
                className="cvpr-card"
                spotlightColor="rgba(232, 184, 120, 0.16)"
                intensity={0.11}
                borderGlow={0.35}
              >
                <div className="cvpr-card-head">
                  <div className="cvpr-badges">
                    <span className="cvpr-num">#{w.rank}</span>
                    <span className={`cvpr-pill ${tierCls}`}>{tierTxt}</span>
                    <span className="cvpr-pill cvpr-pill-green">{w.past_tag}</span>
                  </div>
                </div>
                <p className="cvpr-q-en">{w.title}</p>
                {isHidden ? (
                  <button
                    type="button"
                    className="cvpr-reveal-btn"
                    onClick={() => setRevealed(p => ({ ...p, [w.id]: true }))}
                  >
                    اكشف مفتاح الحفظ والإجابة ↓
                  </button>
                ) : (
                  <>
                    <MnemonicBlocks mnems={w.mnemonics} />
                    <div className="cvpr-body" dangerouslySetInnerHTML={{ __html: w.html }} />
                    {w.tip && <div className="cvpr-tip">{w.tip}</div>}
                  </>
                )}
              </SpotlightCard>
            );
          })}
        </div>
      )}

      {tab === 'mcq' && (
        <div className="cvpr-list">
          <div className="cvpr-subbar">
            {[
              { id: 'all', label: `الكل (${data.mcqs.length})` },
              { id: 'pt11', label: `PT11 (${data.stats.pt11})` },
              { id: 'pt10', label: `PT10 (${data.stats.pt10})` },
              { id: 'pt12', label: `ملف لبيب + PT12 (${data.stats.pt12})` },
              { id: 'fixes', label: `فيها تعديل (${data.stats.fixes})` },
              { id: 'unsaved', label: 'لسه ما اتحفظش' },
              { id: 'wrong', label: 'غلطت فيها' },
            ].map(f => (
              <button
                key={f.id}
                type="button"
                className={`cvpr-subpill${mcqFilter === f.id ? ' is-active' : ''}`}
                onClick={() => setMcqFilter(f.id)}
              >
                {f.label}
              </button>
            ))}
          </div>

          {quizMode === 'quiz' && (
            <div className="cvpr-score-bar">
              <span>
                نتيجتك:{' '}
                <span className="cvpr-en">
                  {bankQuizRight} / {bankQuizAnswered}
                </span>{' '}
                (إجمالي <span className="cvpr-en">{visibleBankMcqs.length}</span>)
              </span>
              <button type="button" className="cvpr-icon-btn" onClick={resetQuizOnly}>
                <RotateCcw size={13} />
                <span>إعادة الاختبار</span>
              </button>
            </div>
          )}

          {visibleBankMcqs.length === 0 ? (
            <div className="cvpr-empty">مفيش أسئلة مطابقة للفلتر أو البحث ده.</div>
          ) : (
            visibleBankMcqs.map(m => renderMcqCard(m, m.num))
          )}
        </div>
      )}

      {tab === 'hub' && (
        <div className="cvpr-list">
          <SegmentedControl
            layoutId="cvprHubSub"
            value={hubSub}
            onChange={v => setHubSub(v as 'analysis' | 'cards' | 'checklist')}
            options={[
              { id: 'analysis', label: 'التحليل والخطة' },
              { id: 'cards', label: `كاردات 3D (${data.flashcards.length})` },
              { id: 'checklist', label: `تحديدات 61 (${chkDoneCount}/61)` },
            ]}
          />

          {hubSub === 'analysis' && (
            <>
              <div className="cvpr-panel">
                <h3>تحليل الموقف بالكامل (ملف الـ 16 Cases الرسمي 2 يناير + الامتحانات السابقة)</h3>
                <ul>
                  <li>
                    <b>مقارنة الدفعات:</b> <span className="cvpr-en">PT7/8</span> (100 موضوعي) ←{' '}
                    <span className="cvpr-en">PT9</span> (61 نقطة تحديدات) ←{' '}
                    <span className="cvpr-en">PT10</span> (75 MCQ + 2 ريتن) ←{' '}
                    <span className="cvpr-en">PT11</span> (30 MCQ بـ 30 + 5 ريتن بـ 20) ←{' '}
                    <b><span className="cvpr-en">PT12</span> (ثابت رسمياً: 80 MCQ بـ 30 + 2 Cases × 5 بـ 20 = 50 درجة)</b>.
                  </li>
                  <li>
                    <b>تأكيد 2 يناير (00:08 &amp; 00:13 ص):</b> نزل ملف{' '}
                    <span className="cvpr-en"><b>Cardiopulmonary_Case_Studies__Merged___Concise_.pdf</b></span> (9 صفحات: 10 Lung + 6 Cardiac) ومحمد هاني أكد إن <b>الملفين معانا</b> (ملف 53 سؤال + ملف الـ 16 Cases).
                  </li>
                  <li>
                    <b>الخطة المختصرة لتقفيل الـ 20 درجة مقالي:</b> احفظ أولاً <b>4 Cases بس</b> (
                    <span className="cvpr-en"><b>Lung 1</b></span> تطابق 5/5 · <span className="cvpr-en"><b>Lung 6</b></span> تطابق 4/4 · <span className="cvpr-en"><b>Lung 2</b></span> أولوية سيف COPD PT · <span className="cvpr-en"><b>Cardiac 1</b></span> Phase I MI) + <b>جدول الـ 4 Phases والـ ECG</b> — ده لوحده يضمنلك العمود الفقري لكل Part I وPart II!
                  </li>
                  <li>
                    <b>لو عندك وقت زيادة:</b> راجع الـ 4 Cases بتوع الخطة التانية (<span className="cvpr-en">Cardiac 4 · Lung 3 · Lung 8 · Lung 9</span>) — وباقي ملف الـ 16 Cases و27 سؤال متبقين من الـ 53 تتذاكر سريع للـ <span className="cvpr-en">MCQ</span>.
                  </li>
                </ul>
              </div>

              <div className="cvpr-panel">
                <h3>
                  <Calculator size={15} style={{ verticalAlign: '-3px', marginLeft: 6 }} />
                  حاسبة <span className="cvpr-en">Karvonen</span> السريعة (جت مسألة في <span className="cvpr-en">PT10</span>)
                </h3>
                <div className="cvpr-karv-grid">
                  <label className="cvpr-karv-field">
                    <span>RHR</span>
                    <input
                      type="number"
                      value={rhr}
                      onChange={e => setRhr(Number(e.target.value) || 0)}
                    />
                  </label>
                  <label className="cvpr-karv-field">
                    <span>MHR</span>
                    <input
                      type="number"
                      value={mhr}
                      onChange={e => setMhr(Number(e.target.value) || 0)}
                    />
                  </label>
                  <label className="cvpr-karv-field">
                    <span>Intensity %</span>
                    <input
                      type="number"
                      value={pct}
                      onChange={e => setPct(Number(e.target.value) || 0)}
                    />
                  </label>
                </div>
                <div className="cvpr-karv-result">
                  <span className="cvpr-en">
                    {rhr} + {pct / 100} × ({mhr} − {rhr})
                  </span>
                  <span className="cvpr-en" style={{ fontSize: 18 }}>
                    = {karvTarget} bpm
                  </span>
                </div>
              </div>

              <div className="cvpr-panel">
                <h3>أهم 8 أخطاء اتصلّحت من ورق طلاب <span className="cvpr-en">PT10</span></h3>
                <div className="cvpr-tbl-wrap">
                  <table className="cvpr-table">
                    <thead>
                      <tr>
                        <th>Question</th>
                        <th>Correct Answer</th>
                        <th>Trap / Wrong Mark</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr><td><b>P-QRS-T</b></td><td>One cardiac cycle</td><td>QT interval</td></tr>
                      <tr><td><b>RR interval</b></td><td>Time between 2 beats</td><td>AV delay (that&apos;s PR!)</td></tr>
                      <tr><td><b>Benefits of exercise</b></td><td>↓ LDL &amp; cholesterol</td><td>None of them</td></tr>
                      <tr><td><b>Cardiac edema ↓ by</b></td><td>Leg elevation</td><td>None of them</td></tr>
                      <tr><td><b>BP Stop Cutoff</b></td><td>Sys &gt;220 · Dia &gt;110</td><td>Swapped Q25/Q26</td></tr>
                      <tr><td><b>Avoid in cardiac</b></td><td>Isometric</td><td>Aerobic</td></tr>
                      <tr><td><b>Stair walking day</b></td><td>Day 6 (Sit D2 · Walk D3)</td><td>Day 4 / Day 5</td></tr>
                      <tr><td><b>MVR / Pulm. valve</b></td><td>Median sternotomy / Rt heart</td><td>Anterolateral / Lt</td></tr>
                    </tbody>
                  </table>
                </div>
              </div>
            </>
          )}

          {hubSub === 'cards' && (
            <div className="cvpr-list">
              <div className="cvpr-subbar" style={{ justifyContent: 'space-between' }}>
                <div style={{ display: 'flex', gap: 5, flexWrap: 'wrap' }}>
                  {cardCats.map(cat => (
                    <button
                      key={cat}
                      type="button"
                      className={`cvpr-subpill${cardCat === cat ? ' is-active' : ''}`}
                      onClick={() => {
                        setCardCat(cat);
                        setCardIdx(0);
                      }}
                    >
                      {cat === 'all' ? 'الكل' : cat}
                    </button>
                  ))}
                </div>
                <div style={{ display: 'flex', gap: 5 }}>
                  <button
                    type="button"
                    className={`cvpr-subpill${cardView === 'deck' ? ' is-active' : ''}`}
                    onClick={() => setCardView('deck')}
                  >
                    كارت واحد
                  </button>
                  <button
                    type="button"
                    className={`cvpr-subpill${cardView === 'stack' ? ' is-active' : ''}`}
                    onClick={() => setCardView('stack')}
                  >
                    سحب Stack
                  </button>
                  <button
                    type="button"
                    className={`cvpr-subpill${cardView === 'grid' ? ' is-active' : ''}`}
                    onClick={() => setCardView('grid')}
                  >
                    الكل
                  </button>
                  <button
                    type="button"
                    className="cvpr-subpill"
                    onClick={() => {
                      const arr = [...cardOrder];
                      for (let i = arr.length - 1; i > 0; i--) {
                        const j = Math.floor(Math.random() * (i + 1));
                        [arr[i], arr[j]] = [arr[j], arr[i]];
                      }
                      setCardOrder(arr);
                      setCardIdx(0);
                    }}
                  >
                    <Shuffle size={12} style={{ verticalAlign: '-2px' }} /> خلط
                  </button>
                </div>
              </div>

              {visibleCards.length === 0 ? (
                <div className="cvpr-empty">مفيش كاردات مطابقة.</div>
              ) : cardView === 'stack' ? (
                <div style={{ display: 'flex', justifyContent: 'center', padding: '18px 0 36px' }}>
                  <div style={{ width: 'min(92vw, 390px)', height: 270 }}>
                    <Stack
                      layout="deck"
                      visible={4}
                      sendToBackOnClick
                      cards={visibleCards.slice(0, 12).map((c, idx) => (
                        <div key={c.uid} className="cvpr-stack-card">
                          <div className="cvpr-card-head">
                            <span className="cvpr-num">C{idx + 1}</span>
                            <span className="cvpr-pill cvpr-pill-amber">{c.cat}</span>
                          </div>
                          <div className="cvpr-fc-q" style={{ fontSize: 14.5 }}>
                            {c.q}
                          </div>
                          <div className="cvpr-fc-ans">
                            {c.ans.map((a, ai) => (
                              <div key={ai} className="cvpr-fc-bullet" style={{ fontSize: 11.8 }}>
                                {a}
                              </div>
                            ))}
                          </div>
                        </div>
                      ))}
                    />
                  </div>
                </div>
              ) : cardView === 'deck' ? (
                <div className="cvpr-deck-wrap">
                  <div style={{ fontSize: 12, color: 'var(--muted)', fontWeight: 700 }}>
                    كارت {safeCardIdx + 1} من {visibleCards.length}
                  </div>
                  {(() => {
                    const c = visibleCards[safeCardIdx];
                    const isFlip = !!flipped[c.uid];
                    return (
                      <div
                        className="cvpr-fc-scene"
                        role="button"
                        tabIndex={0}
                        onClick={() => setFlipped(p => ({ ...p, [c.uid]: !p[c.uid] }))}
                      >
                        <div className={`cvpr-fc-3d${isFlip ? ' is-flipped' : ''}`}>
                          <div className="cvpr-fc-face">
                            <div className="cvpr-card-head">
                              <span className="cvpr-num">C{safeCardIdx + 1}</span>
                              <span className="cvpr-pill cvpr-pill-amber">{c.cat}</span>
                            </div>
                            <div className="cvpr-fc-q">{c.q}</div>
                            <div style={{ textAlign: 'center', fontSize: 11.5, color: 'var(--muted)' }}>
                              اضغط عشان الكارت يلف ↻
                            </div>
                          </div>
                          <div className="cvpr-fc-face cvpr-fc-back">
                            <div className="cvpr-card-head">
                              <span className="cvpr-num">C{safeCardIdx + 1}</span>
                              <span className="cvpr-pill cvpr-pill-green">الإجابة</span>
                            </div>
                            <div className="cvpr-fc-ans">
                              {c.ans.map((a, ai) => (
                                <div key={ai} className="cvpr-fc-bullet">
                                  {a}
                                </div>
                              ))}
                              {c.note && <div className="cvpr-fc-note">{c.note}</div>}
                            </div>
                            <div style={{ textAlign: 'center', fontSize: 11.5, color: 'var(--muted)' }}>
                              اضغط تاني ترجع ↺
                            </div>
                          </div>
                        </div>
                      </div>
                    );
                  })()}
                  <div style={{ display: 'flex', gap: 8 }}>
                    <button
                      type="button"
                      className="cvpr-subpill"
                      onClick={() =>
                        setCardIdx(i => (i - 1 + visibleCards.length) % visibleCards.length)
                      }
                    >
                      <ArrowRight size={13} style={{ verticalAlign: '-2px' }} /> السابق
                    </button>
                    <button
                      type="button"
                      className="cvpr-subpill is-active"
                      onClick={() => {
                        const c = visibleCards[safeCardIdx];
                        setFlipped(p => ({ ...p, [c.uid]: !p[c.uid] }));
                      }}
                    >
                      اقلب الكارت ↻
                    </button>
                    <button
                      type="button"
                      className="cvpr-subpill"
                      onClick={() => setCardIdx(i => (i + 1) % visibleCards.length)}
                    >
                      التالي <ArrowLeft size={13} style={{ verticalAlign: '-2px' }} />
                    </button>
                  </div>
                </div>
              ) : (
                <div className="cvpr-fc-grid">
                  {visibleCards.map((c, idx) => {
                    const isFlip = !!flipped[c.uid];
                    return (
                      <div
                        key={c.uid}
                        className="cvpr-fc-scene"
                        style={{ maxWidth: 'none' }}
                        role="button"
                        tabIndex={0}
                        onClick={() => setFlipped(p => ({ ...p, [c.uid]: !p[c.uid] }))}
                      >
                        <div className={`cvpr-fc-3d${isFlip ? ' is-flipped' : ''}`}>
                          <div className="cvpr-fc-face">
                            <div className="cvpr-card-head">
                              <span className="cvpr-num">C{idx + 1}</span>
                              <span className="cvpr-pill cvpr-pill-amber">{c.cat}</span>
                            </div>
                            <div className="cvpr-fc-q" style={{ fontSize: 14.5 }}>
                              {c.q}
                            </div>
                            <div style={{ textAlign: 'center', fontSize: 11, color: 'var(--muted)' }}>
                              اضغط ↻
                            </div>
                          </div>
                          <div className="cvpr-fc-face cvpr-fc-back">
                            <div className="cvpr-card-head">
                              <span className="cvpr-num">C{idx + 1}</span>
                              <span className="cvpr-pill cvpr-pill-green">الإجابة</span>
                            </div>
                            <div className="cvpr-fc-ans">
                              {c.ans.map((a, ai) => (
                                <div key={ai} className="cvpr-fc-bullet" style={{ fontSize: 12 }}>
                                  {a}
                                </div>
                              ))}
                              {c.note && <div className="cvpr-fc-note">{c.note}</div>}
                            </div>
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          )}

          {hubSub === 'checklist' && (
            <div className="cvpr-list">
              <div className="cvpr-panel">
                <div className="cvpr-card-head">
                  <h3>
                    <ClipboardList size={15} style={{ verticalAlign: '-3px', marginLeft: 6 }} />
                    تحديدات د. لبيب الرسمية (<span className="cvpr-en">61</span> نقطة)
                  </h3>
                  <span className="cvpr-pill cvpr-pill-green">
                    {chkDoneCount} / 61
                  </span>
                </div>
                <div className="cvpr-chk-grid">
                  {data.tuhdidat.map((g, gi) => (
                    <div key={gi} className="cvpr-panel" style={{ padding: 11 }}>
                      <b style={{ color: 'var(--orange)', fontSize: 13 }}>{g.group}</b>
                      {g.items.map((txt, ii) => {
                        const key = `${gi}_${ii}`;
                        const done = !!store.chk[key];
                        return (
                          <button
                            key={key}
                            type="button"
                            className={`cvpr-chk-item${done ? ' is-done' : ''}`}
                            onClick={() => toggleChk(key)}
                          >
                            <span className="cvpr-chk-box">{done ? '✓' : ''}</span>
                            <span>{txt}</span>
                          </button>
                        );
                      })}
                    </div>
                  ))}
                </div>
              </div>

              <div className="cvpr-panel">
                <h3>جدول مقارنة الحالات الأربعة (<span className="cvpr-en">Cases.pdf</span>)</h3>
                <div className="cvpr-tbl-wrap">
                  <table className="cvpr-table">
                    <thead>
                      <tr>
                        {data.casesTable.headers.map((h, i) => (
                          <th key={i}>{h}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {data.casesTable.rows.map((row, ri) => (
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
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
