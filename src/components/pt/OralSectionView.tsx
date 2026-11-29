import { useMemo, useState } from 'react';
import { Shuffle } from 'lucide-react';
import Stepper, { Step } from '../rb/Stepper';
import SpotlightCard from '../rb/SpotlightCard';
import { ExpandableStudyCard, CheckboxDoneChip } from '../db/MotionPrimitives';
import type { OralTopicGroup } from '../../types/course';

export default function OralSectionView({
  groups,
  doneMap,
  onToggleDone,
  showAll,
  simulatorEnabled = false,
}: {
  groups: OralTopicGroup[];
  doneMap: Record<string, boolean>;
  onToggleDone: (id: string) => void;
  showAll: boolean;
  simulatorEnabled?: boolean;
}) {
  const [openMap, setOpenMap] = useState<Record<string, boolean>>({});
  const [simSeed, setSimSeed] = useState(0);
  const [showSim, setShowSim] = useState(false);

  const allFlat = useMemo(() => groups.flatMap(g => g.questions), [groups]);

  const simQuestions = useMemo(() => {
    if (!showSim || allFlat.length === 0) return [];
    const copy = [...allFlat];
    // Deterministic shuffle mixed with simSeed
    for (let i = copy.length - 1; i > 0; i--) {
      const j = (i * 17 + simSeed * 7 + 3) % (i + 1);
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy.slice(0, Math.min(3, copy.length));
  }, [allFlat, simSeed, showSim]);

  return (
    <div className="cards-stack">
      {simulatorEnabled && allFlat.length >= 3 && (
        <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.22)" intensity={0.14}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
            <div>
              <div className="ex-title-rtl">🎲 محاكي لجنة الشفوي (3 أسئلة عشوائية)</div>
              <p className="ex-subtitle">اختبر نفسك في سحب لجنة حقيقية عبر خطوات Stepper التفاعلية.</p>
            </div>
            <button
              type="button"
              className="chip-btn is-active"
              onClick={() => {
                setShowSim(true);
                setSimSeed(s => s + 1);
              }}
            >
              <Shuffle size={14} /> {showSim ? 'اسحب لجنة جديدة' : 'ابدأ المحاكاة'}
            </button>
          </div>

          {showSim && simQuestions.length > 0 && (
            <div style={{ marginTop: 14, direction: 'rtl' }}>
              <Stepper
                key={simSeed}
                initialStep={1}
                indicator="bars"
                width="100%"
                accentColor="#c2d09f"
                backButtonText="السابق"
                nextButtonText="التالي"
                completeButtonText="تمت اللجنة ✓"
                completedContent={
                  <div style={{ textAlign: 'center', padding: '14px 10px', color: '#c2d09f', fontWeight: 700 }}>
                    أداء ممتاز! خلصت الـ 3 أسئلة بنجاح — اضغط «اسحب لجنة جديدة» للتدريب على دور تاني.
                  </div>
                }
                style={{
                  width: '100%',
                  ['--stepper-frame' as string]: 'rgba(38, 39, 32, 0.88)',
                  ['--stepper-frame-edge' as string]: 'rgba(232, 210, 181, 0.2)',
                  ['--stepper-tile' as string]: 'linear-gradient(180deg, #33342d 0%, #26271f 100%)',
                  ['--stepper-tile-edge' as string]: 'rgba(232, 210, 181, 0.16)',
                  ['--stepper-well' as string]: 'rgba(232, 210, 181, 0.08)',
                  ['--stepper-track' as string]: 'rgba(232, 210, 181, 0.12)',
                  ['--stepper-ink' as string]: '#e8d2b5',
                  ['--stepper-muted' as string]: 'rgba(232, 210, 181, 0.68)',
                  ['--stepper-solid' as string]: '#8a2a1f',
                  ['--stepper-solid-ink' as string]: '#f4e7d4',
                }}
              >
                {simQuestions.map((sq, idx) => (
                  <Step key={sq.id}>
                    <div style={{ padding: '6px 0' }}>
                      <div className="pill pill-hot" style={{ marginBottom: 8 }}>سؤال لجنة {idx + 1}</div>
                      <div className="ex-title-ltr" style={{ marginBottom: 10 }} dangerouslySetInnerHTML={{ __html: sq.question }} />
                      <div className="rich-html" dangerouslySetInnerHTML={{ __html: sq.answerHtml }} />
                    </div>
                  </Step>
                ))}
              </Stepper>
            </div>
          )}
        </SpotlightCard>
      )}

      {groups.map((grp, gIdx) => (
        <div key={gIdx}>
          {grp.title && (
            <div className="sec-heading">
              <span>{grp.title}</span>
              <span className="sec-sub">{grp.questions.length} سؤال</span>
            </div>
          )}
          <div className="cards-stack">
            {grp.questions.map(q => {
              const isOpen = showAll || !!openMap[q.id];
              const isDone = !!doneMap[q.id];
              return (
                <ExpandableStudyCard
                  key={q.id}
                  isOpen={isOpen}
                  onToggle={() => setOpenMap(p => ({ ...p, [q.id]: !p[q.id] }))}
                  variant={isDone ? 'done' : q.isHot ? 'hot' : 'default'}
                  headerContent={
                    <>
                      <div className="ex-title-ltr" dangerouslySetInnerHTML={{ __html: q.question }} />
                      <div className="ex-meta">
                        <span className="pill pill-muted">{q.num}</span>
                        {q.freq && <span className="pill pill-hot">{q.freq}</span>}
                        {q.badges?.map((b, bi) => (
                          <span key={bi} className="pill pill-amber">{b}</span>
                        ))}
                        <CheckboxDoneChip checked={isDone} onToggle={() => onToggleDone(q.id)} />
                      </div>
                    </>
                  }
                >
                  <div className="rich-html" dangerouslySetInnerHTML={{ __html: q.answerHtml }} />
                </ExpandableStudyCard>
              );
            })}
          </div>
        </div>
      ))}
    </div>
  );
}
