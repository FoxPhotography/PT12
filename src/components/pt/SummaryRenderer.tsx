import { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import SpotlightCard from '../rb/SpotlightCard';
import { SegmentedControl, ExpandableStudyCard } from '../db/MotionPrimitives';
import type { SummaryCardData } from '../../types/course';

function useIsDesktopWide() {
  const [wide, setWide] = useState<boolean>(() =>
    typeof window !== 'undefined' ? window.innerWidth >= 768 : true
  );
  useEffect(() => {
    const mq = window.matchMedia('(min-width: 768px)');
    const onChange = () => setWide(mq.matches);
    onChange();
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);
  return wide;
}

/**
 * Renders comparison tables responsively:
 * - Mobile (<768px): DesignBookmark SegmentedControl + stacked single-column aspect cards (ZERO sideways scrolling!)
 * - Desktop (>=768px): Clean wrapped grid rows inside SpotlightCard
 */
function ResponsiveCompareBlock({
  title,
  headers,
  rows,
  segId,
}: {
  title?: string;
  headers: string[];
  rows: string[][];
  segId: string;
}) {
  const isWide = useIsDesktopWide();
  const colIndices = headers.length >= 2 ? headers.slice(1).map((_, idx) => idx + 1) : [0];
  const [selectedCol, setSelectedCol] = useState<string>(String(colIndices[0] ?? 0));

  if (rows.length === 0 || headers.length === 0) return null;

  // On wide tablet/desktop with <= 5 columns, show clean side-by-side grid
  if (isWide && headers.length <= 5) {
    return (
      <div style={{ marginTop: 10 }}>
        {title && <div className="lesson-lbl">{title}</div>}
        <div className="compare-desktop-grid">
          <div
            className="compare-row-card"
            style={{
              display: 'grid',
              gridTemplateColumns: `repeat(${headers.length}, minmax(0, 1fr))`,
              gap: 10,
              background: 'linear-gradient(135deg, rgba(138,42,31,0.55), rgba(89,9,7,0.65))',
              borderColor: 'rgba(232,210,181,0.2)',
            }}
          >
            {headers.map((h, i) => (
              <div key={i} style={{ fontWeight: 800, fontSize: 12.5, color: 'var(--beige)', overflowWrap: 'break-word' }}>
                {h}
              </div>
            ))}
          </div>
          {rows.map((r, rIdx) => (
            <div
              key={rIdx}
              className="compare-row-card"
              style={{
                display: 'grid',
                gridTemplateColumns: `repeat(${headers.length}, minmax(0, 1fr))`,
                gap: 10,
              }}
            >
              {headers.map((_, cIdx) => (
                <div
                  key={cIdx}
                  className="rich-html"
                  style={{ fontSize: 13, color: cIdx === 0 ? 'var(--beige)' : 'var(--text-2)', fontWeight: cIdx === 0 ? 700 : 400 }}
                  dangerouslySetInnerHTML={{ __html: r[cIdx] || '—' }}
                />
              ))}
            </div>
          ))}
        </div>
      </div>
    );
  }

  // On Mobile (<768px): SegmentedControl column switcher + single-column vertical cards!
  const activeColIdx = Number(selectedCol);
  const segOptions = colIndices.map(ci => ({
    id: String(ci),
    label: headers[ci] || `عمود ${ci}`,
  }));

  return (
    <div style={{ marginTop: 10 }}>
      {title && <div className="lesson-lbl">{title}</div>}
      {segOptions.length > 1 && (
        <div style={{ marginBottom: 8 }}>
          <SegmentedControl
            options={segOptions}
            value={selectedCol}
            onChange={setSelectedCol}
            layoutId={segId}
            subtle
          />
        </div>
      )}
      <AnimatePresence mode="wait">
        <motion.div
          key={selectedCol}
          initial={{ opacity: 0, y: 6 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -4 }}
          transition={{ duration: 0.16 }}
          className="cards-stack"
        >
          {rows.map((r, rIdx) => (
            <div key={rIdx} className="compare-row-card">
              {headers.length >= 2 && (
                <div
                  style={{ fontSize: 12, fontWeight: 800, color: 'var(--accent)', marginBottom: 4 }}
                  dangerouslySetInnerHTML={{ __html: r[0] || headers[0] }}
                />
              )}
              <div
                className="rich-html"
                style={{ fontSize: 13.5 }}
                dangerouslySetInnerHTML={{ __html: r[activeColIdx] || r[0] || '—' }}
              />
            </div>
          ))}
        </motion.div>
      </AnimatePresence>
    </div>
  );
}

export default function SummaryRenderer({ cards }: { cards: SummaryCardData[] }) {
  const [openMap, setOpenMap] = useState<Record<string, boolean>>(() => {
    const init: Record<string, boolean> = {};
    cards.slice(0, 2).forEach(c => {
      init[c.id] = true;
    });
    return init;
  });

  if (cards.length === 0) return null;

  return (
    <div className={cards.length >= 2 && cards.every(c => c.nodes.length <= 2) ? 'bento-2' : 'cards-stack'}>
      {cards.map((card, idx) => (
        <ExpandableStudyCard
          key={card.id}
          isOpen={!!openMap[card.id]}
          onToggle={() => setOpenMap(p => ({ ...p, [card.id]: !p[card.id] }))}
          headerContent={
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
              <span className="ex-title-rtl">{card.title}</span>
              {card.badge && (
                <span className={`pill ${card.tone === 'green' ? 'pill-green' : card.tone === 'hot' ? 'pill-hot' : 'pill-muted'}`}>
                  {card.badge}
                </span>
              )}
            </div>
          }
        >
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {card.nodes.map((node, nIdx) => {
              if (node.kind === 'html') {
                return <div key={nIdx} className="rich-html" dangerouslySetInnerHTML={{ __html: node.html }} />;
              }
              if (node.kind === 'callout') {
                return (
                  <div key={nIdx} className="callout-box">
                    {node.label && <b>{node.label}: </b>}
                    <span dangerouslySetInnerHTML={{ __html: node.html }} />
                  </div>
                );
              }
              return (
                <ResponsiveCompareBlock
                  key={nIdx}
                  title={node.title}
                  headers={node.headers}
                  rows={node.rows}
                  segId={`cmp-${card.id}-${idx}-${nIdx}`}
                />
              );
            })}
          </div>
        </ExpandableStudyCard>
      ))}
    </div>
  );
}

export function SimpleNoticeCard({ title, text }: { title: string; text: string }) {
  return (
    <SpotlightCard className="study-card" spotlightColor="rgba(232,210,181,0.22)" intensity={0.12}>
      <div className="ex-title-rtl">{title}</div>
      <p className="ex-subtitle">{text}</p>
    </SpotlightCard>
  );
}
