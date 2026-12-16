import { ExpandableStudyCard, CheckboxDoneChip } from '../db/MotionPrimitives';
import type { WrittenQuestionData } from '../../types/course';

export interface WrittenCardProps {
  q: WrittenQuestionData;
  isOpen: boolean;
  isDone: boolean;
  onToggleOpen: () => void;
  onToggleDone: () => void;
}

export default function WrittenCard({ q, isOpen, isDone, onToggleOpen, onToggleDone }: WrittenCardProps) {
  return (
    <ExpandableStudyCard
      isOpen={isOpen}
      onToggle={onToggleOpen}
      variant={isDone ? 'done' : q.isHot ? 'hot' : 'default'}
      spotlightColor={
        isDone
          ? 'rgba(194, 208, 159, 0.24)'
          : q.isHot
            ? 'rgba(138, 42, 31, 0.34)'
            : 'rgba(232, 210, 181, 0.22)'
      }
      headerContent={
        <>
          <div className="ex-title-ltr" dangerouslySetInnerHTML={{ __html: q.question }} />
          <div className="ex-meta">
            <span className="pill pill-muted">Q{q.num}</span>
            {q.badge && <span className={`pill ${q.isHot ? 'pill-hot' : 'pill-muted'}`}>{q.badge}</span>}
            {q.freq && <span className="pill pill-hot">{q.freq}</span>}
            {q.sourceLabel && <span className="pill pill-muted">{q.sourceLabel}</span>}
            <CheckboxDoneChip checked={isDone} onToggle={onToggleDone} />
          </div>
        </>
      }
    >
      <div className="enum-steps">
        {q.points.map((pt, idx) => (
          <div key={idx} className="enum-step" dangerouslySetInnerHTML={{ __html: pt }} />
        ))}
      </div>
      {q.hook && (
        <div className="hook-box">
          <b>💡 بصمجة سريعة:</b> {q.hook}
        </div>
      )}
    </ExpandableStudyCard>
  );
}
