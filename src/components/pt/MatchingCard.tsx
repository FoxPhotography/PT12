import { Check, RotateCcw } from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';
import SpotlightCard from '../rb/SpotlightCard';
import type { MatchingBlockData } from '../../types/course';

const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

export interface MatchingCardProps {
  block: MatchingBlockData;
  selections: Record<string, number>;
  isChecked: boolean;
  showAllMode: boolean;
  onPick: (pairId: string, optIdx: number) => void;
  onCheck: () => void;
  onResetBlock: () => void;
}

export default function MatchingCard({
  block,
  selections,
  isChecked,
  showAllMode,
  onPick,
  onCheck,
  onResetBlock,
}: MatchingCardProps) {
  const totalPairs = block.pairs.length;
  const pickedCount = block.pairs.filter(p => selections[p.id] !== undefined).length;
  const revealed = isChecked || showAllMode;

  const correctCount = block.pairs.reduce((acc, p) => {
    const picked = selections[p.id];
    return acc + (picked !== undefined && picked === p.correctOptionIndex ? 1 : 0);
  }, 0);
  const allCorrect = revealed && pickedCount === totalPairs && correctCount === totalPairs;

  // Map optionIndex -> list of prompt numbers currently using it (helps student avoid accidental duplicates)
  const usedByNums: Record<number, number[]> = {};
  for (const p of block.pairs) {
    const pick = selections[p.id];
    if (pick !== undefined) {
      if (!usedByNums[pick]) usedByNums[pick] = [];
      usedByNums[pick].push(p.num);
    }
  }

  return (
    <SpotlightCard
      className={`study-card${allCorrect ? ' study-card-done' : block.badge === 'dr' ? ' study-card-hot' : ''}`}
      spotlightColor={
        allCorrect
          ? 'rgba(194, 208, 159, 0.24)'
          : block.badge === 'dr'
            ? 'rgba(138, 42, 31, 0.34)'
            : 'rgba(232, 210, 181, 0.2)'
      }
      intensity={0.14}
      borderGlow={0.45}
    >
      {/* Header Badges */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 10 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
          <span className="pill pill-amber">
            توصيل Q{block.startNum}–{block.endNum}
          </span>
          {block.badge === 'dr' && <span className="pill pill-hot">{block.badgeLabel || '★ متكرر بالفاينال'}</span>}
          {block.badge === 'high-yield' && <span className="pill pill-hot">{block.badgeLabel || '★ الأعلى تكراراً'}</span>}
          {block.badge === 'imp' && <span className="pill pill-amber">{block.badgeLabel || 'مهم'}</span>}
          {block.freq && <span className="pill pill-hot">{block.freq}</span>}
          {block.sourceLabel && <span className="pill pill-muted">{block.sourceLabel}</span>}
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
          {revealed ? (
            <span className={`pill ${correctCount === totalPairs ? 'pill-green' : pickedCount > 0 ? 'pill-amber' : 'pill-muted'}`}>
              {pickedCount > 0 ? `${correctCount} / ${totalPairs} صح` : 'وضع المراجعة'}
            </span>
          ) : (
            <span className="pill pill-muted">
              مختار: {pickedCount} / {totalPairs}
            </span>
          )}
        </div>
      </div>

      {block.title && (
        <div className="ex-title-rtl" style={{ fontSize: 14, marginBottom: 10 }}>
          {block.title}
        </div>
      )}

      {/* Column B Bank */}
      <div className="match-pool-wrap">
        <div className="match-col-kicker">العمود B — الاختيارات المتاحة</div>
        <div className="match-pool-grid">
          {block.options.map((opt, idx) => {
            const letter = LETTERS[idx] || String(idx + 1);
            const claimants = usedByNums[idx] || [];
            const isUsed = claimants.length > 0;
            return (
              <div key={idx} className={`match-pool-item${isUsed && !revealed ? ' is-used' : ''}`}>
                <span className="mcq-opt-letter">{letter}</span>
                <span className="match-pool-text" dangerouslySetInnerHTML={{ __html: opt }} />
                {!revealed && isUsed && (
                  <span className="match-used-badge">Q{claimants.join(',')}</span>
                )}
              </div>
            );
          })}
        </div>
      </div>

      {/* Column A Interactive Rows */}
      <div className="match-col-kicker" style={{ marginTop: 12 }}>
        العمود A — صل كل عنصر بالحرف المناسب (يتم التقييم تلقائياً عند إكمال الصفوف)
      </div>
      <div className="match-rows">
        {block.pairs.map(pair => {
          const picked = selections[pair.id];
          const hasPick = picked !== undefined;
          const isRowRight = revealed && hasPick && picked === pair.correctOptionIndex;
          const isRowWrong = revealed && hasPick && picked !== pair.correctOptionIndex;
          const isRowUnansweredReveal = revealed && !hasPick;
          const targetIdx = revealed ? pair.correctOptionIndex : picked;
          const targetLetter = targetIdx !== undefined ? LETTERS[targetIdx] || String(targetIdx + 1) : '';
          const targetText = targetIdx !== undefined ? block.options[targetIdx] : '';

          return (
            <div
              key={pair.id}
              className={`match-row${isRowRight ? ' is-correct' : isRowWrong ? ' is-wrong' : isRowUnansweredReveal ? ' is-correct' : ''}`}
            >
              <div className="match-row-top">
                <div className="match-prompt-wrap">
                  <span className="pill pill-muted">Q{pair.num}</span>
                  <span className="match-prompt-text" dangerouslySetInnerHTML={{ __html: pair.prompt }} />
                </div>

                <div className="match-letter-group" role="group" aria-label={`اختيار التوصيل لسؤال ${pair.num}`}>
                  {block.options.map((_, oi) => {
                    const letter = LETTERS[oi] || String(oi + 1);
                    const isPickedHere = picked === oi;
                    const isCorrectOpt = revealed && oi === pair.correctOptionIndex;
                    const isWrongOpt = isRowWrong && isPickedHere;
                    const cls = [
                      'match-letter-btn',
                      !revealed && isPickedHere ? 'is-selected' : '',
                      revealed && isCorrectOpt ? 'is-correct' : '',
                      revealed && isWrongOpt ? 'is-wrong' : '',
                    ]
                      .filter(Boolean)
                      .join(' ');
                    return (
                      <button
                        key={oi}
                        type="button"
                        disabled={revealed}
                        className={cls}
                        onClick={() => onPick(pair.id, oi)}
                      >
                        {isCorrectOpt ? '✓' : isWrongOpt ? '✗' : letter}
                      </button>
                    );
                  })}
                </div>
              </div>

              {(targetIdx !== undefined || revealed) && (
                <div className={`match-pair-preview${isRowWrong ? ' is-wrong-preview' : ''}`}>
                  {isRowWrong && (
                    <span className="match-wrong-note">
                      اختيارك: [{LETTERS[picked]}] ← الصحيح:
                    </span>
                  )}
                  <span className="match-answer-chip">
                    <b>{targetLetter}.</b> <span dangerouslySetInnerHTML={{ __html: targetText }} />
                  </span>
                </div>
              )}

              <AnimatePresence initial={false}>
                {revealed && pair.explanation && (
                  <motion.div
                    initial={{ opacity: 0, height: 0 }}
                    animate={{ opacity: 1, height: 'auto' }}
                    exit={{ opacity: 0, height: 0 }}
                    transition={{ duration: 0.2 }}
                    style={{ overflow: 'hidden' }}
                  >
                    <div className="match-exp" dir="rtl">
                      <b>💡 التوضيح:</b> <span dangerouslySetInnerHTML={{ __html: pair.explanation }} />
                    </div>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          );
        })}
      </div>

      {/* Block Footer Action */}
      <div className="match-actions-footer">
        {!revealed && pickedCount > 0 && (
          <button type="button" className="chip-btn is-active" onClick={onCheck}>
            <Check size={14} /> تحقق من التوصيل ({pickedCount}/{totalPairs})
          </button>
        )}
        {isChecked && (
          <button type="button" className="chip-btn" onClick={onResetBlock}>
            <RotateCcw size={13} /> إعادة التوصيل
          </button>
        )}
      </div>
    </SpotlightCard>
  );
}
