import { motion, AnimatePresence } from 'motion/react';
import SpotlightCard from '../rb/SpotlightCard';
import type { McqQuestionData } from '../../types/course';

const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

export interface McqCardProps {
  q: McqQuestionData;
  selectedOption: number | undefined;
  showAllMode: boolean;
  onSelect: (optIdx: number) => void;
}

export default function McqCard({ q, selectedOption, showAllMode, onSelect }: McqCardProps) {
  const answered = selectedOption !== undefined;
  const reveal = answered || showAllMode;
  const hasAnswerKey =
    q.correctIndex !== undefined && q.correctIndex >= 0 && q.correctIndex < q.options.length;
  const isRight = answered && hasAnswerKey && selectedOption === q.correctIndex;

  return (
    <SpotlightCard
      className={`study-card${q.badge === 'dr' ? ' study-card-hot' : isRight ? ' study-card-done' : ''}`}
      spotlightColor={
        isRight
          ? 'rgba(194, 208, 159, 0.24)'
          : q.badge === 'dr'
            ? 'rgba(138, 42, 31, 0.34)'
            : 'rgba(232, 210, 181, 0.2)'
      }
      intensity={0.14}
      borderGlow={0.45}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 8 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
          <span className="pill pill-muted">Q{q.num}</span>
          {q.badge === 'dr' && <span className="pill pill-hot">{q.badgeLabel || '★ أسئلة الدفعة'}</span>}
          {q.badge === 'high-yield' && <span className="pill pill-hot">{q.badgeLabel || '★ الأعلى تكراراً'}</span>}
          {q.badge === 'imp' && <span className="pill pill-amber">{q.badgeLabel || 'مهم'}</span>}
          {q.badge === 'tf' && <span className="pill pill-muted">T / F</span>}
          {q.freq && <span className="pill pill-hot">{q.freq}</span>}
          {q.sourceLabel && <span className="pill pill-muted">{q.sourceLabel}</span>}
        </div>
        {answered && (
          <span className={`pill ${hasAnswerKey ? (isRight ? 'pill-green' : 'pill-hot') : 'pill-muted'}`}>
            {hasAnswerKey ? (isRight ? '✓ صح' : '✗ راجع الإجابة') : 'لا توجد إجابة مؤكدة في المصدر'}
          </span>
        )}
      </div>

      <div className="ex-title-ltr" style={{ marginBottom: 12 }} dangerouslySetInnerHTML={{ __html: q.text }} />

      <div className="mcq-options">
        {q.options.map((opt, idx) => {
          const isCorrect = hasAnswerKey && idx === q.correctIndex;
          const isSelected = answered && selectedOption === idx;
          const isWrongSelected = hasAnswerKey && isSelected && !isCorrect;
          const cls = [
            'mcq-opt',
            reveal && isCorrect ? 'is-correct' : '',
            isWrongSelected ? 'is-wrong' : '',
            !hasAnswerKey && isSelected ? 'is-selected' : '',
            hasAnswerKey && reveal && !isCorrect && !isWrongSelected ? 'is-dimmed' : '',
          ]
            .filter(Boolean)
            .join(' ');

          return (
            <button
              key={idx}
              type="button"
              disabled={reveal}
              className={cls}
              onClick={() => onSelect(idx)}
            >
              <span className="mcq-opt-letter">{reveal && isCorrect ? '✓' : isWrongSelected ? '✗' : LETTERS[idx] || idx + 1}</span>
              <span style={{ flex: 1, overflowWrap: 'break-word' }} dangerouslySetInnerHTML={{ __html: opt }} />
            </button>
          );
        })}
      </div>

      <AnimatePresence initial={false}>
        {reveal && !hasAnswerKey && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.24, ease: [0.22, 1, 0.36, 1] }}
            style={{ overflow: 'hidden' }}
          >
            <div className="hook-box" style={{ marginTop: 12 }}>
              لم يحدد المصدر إجابة موثوقة لهذا السؤال؛ إجابتك محفوظة للتدريب دون احتسابها صح أو خطأ.
            </div>
          </motion.div>
        )}
        {reveal && q.explanation && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.24, ease: [0.22, 1, 0.36, 1] }}
            style={{ overflow: 'hidden' }}
          >
            <div className="hook-box" style={{ marginTop: 12 }}>
              <b>💡 التوضيح:</b> <span dangerouslySetInnerHTML={{ __html: q.explanation }} />
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </SpotlightCard>
  );
}
