import type { ComponentType, ReactNode } from 'react';
import { motion, AnimatePresence } from 'motion/react';
import { ChevronDown, Check } from 'lucide-react';
import SpotlightCard from '../rb/SpotlightCard';

export interface SegOption<T extends string = string> {
  id: T;
  label: string;
  icon?: string;
}

export interface SegmentedControlProps<T extends string> {
  options: SegOption<T>[];
  value: T;
  onChange: (value: T) => void;
  layoutId: string;
  subtle?: boolean;
}

/**
 * DesignBookmark SegmentedControl (`motion-src/segmented-control`)
 */
export function SegmentedControl<T extends string>({
  options,
  value,
  onChange,
  layoutId,
  subtle = false,
}: SegmentedControlProps<T>) {
  return (
    <div className={`db-seg${subtle ? ' db-seg--subtle' : ''}`} role="tablist">
      {options.map(opt => {
        const active = opt.id === value;
        return (
          <button
            key={opt.id}
            type="button"
            role="tab"
            aria-selected={active}
            className="db-seg-btn"
            onClick={() => onChange(opt.id)}
          >
            {active && (
              <motion.span
                layoutId={layoutId}
                className="db-seg-pill"
                transition={{ type: 'spring', stiffness: 300, damping: 26 }}
              />
            )}
            {opt.icon && <span>{opt.icon}</span>}
            <span>{opt.label}</span>
          </button>
        );
      })}
    </div>
  );
}

export interface TabPillItem {
  id: string;
  label: string;
  icon?: string;
}

export interface TabPillBarProps {
  items: TabPillItem[];
  value: string;
  onChange: (id: string) => void;
  layoutId?: string;
}

/**
 * DesignBookmark TabPillBar (`motion-src/tab-pill`)
 */
export function TabPillBar({ items, value, onChange, layoutId = 'topicPill' }: TabPillBarProps) {
  return (
    <div className="db-tabs-wrap" role="tablist">
      {items.map(item => {
        const active = item.id === value;
        return (
          <button
            key={item.id}
            type="button"
            role="tab"
            aria-selected={active}
            className="db-tab-btn"
            onClick={() => onChange(item.id)}
          >
            {active && (
              <motion.span
                layoutId={layoutId}
                className="db-tab-pill-bg"
                transition={{ type: 'spring', stiffness: 420, damping: 32 }}
              />
            )}
            {item.icon && <span>{item.icon}</span>}
            <span>{item.label}</span>
          </button>
        );
      })}
    </div>
  );
}

export interface ExpandableStudyCardProps {
  isOpen: boolean;
  onToggle: () => void;
  headerContent: ReactNode;
  children: ReactNode;
  variant?: 'default' | 'hot' | 'done';
  spotlightColor?: string;
  className?: string;
}

/**
 * ExpandableStudyCard: React-Bits `SpotlightCard` + DesignBookmark `expand-card` Framer accordion.
 */
export function ExpandableStudyCard({
  isOpen,
  onToggle,
  headerContent,
  children,
  variant = 'default',
  spotlightColor = 'rgba(232, 210, 181, 0.22)',
  className = '',
}: ExpandableStudyCardProps) {
  const variantCls =
    variant === 'hot' ? ' study-card-hot' : variant === 'done' ? ' study-card-done' : '';

  return (
    <motion.div
      layout
      transition={{ layout: { type: 'spring', stiffness: 320, damping: 30 } }}
    >
      <SpotlightCard
        className={`study-card${variantCls} ${className}`.trim()}
        spotlightColor={spotlightColor}
        intensity={0.14}
        borderGlow={0.45}
      >
        <div
          role="button"
          tabIndex={0}
          aria-expanded={isOpen}
          className="ex-head"
          onClick={onToggle}
          onKeyDown={e => {
            if (e.key === 'Enter' || e.key === ' ') {
              e.preventDefault();
              onToggle();
            }
          }}
        >
          <div className="ex-head-main">{headerContent}</div>
          <motion.span
            className="ex-chev"
            animate={{ rotate: isOpen ? 180 : 0 }}
            transition={{ type: 'spring', stiffness: 340, damping: 26 }}
            aria-hidden="true"
          >
            <ChevronDown size={16} />
          </motion.span>
        </div>

        <AnimatePresence initial={false}>
          {isOpen && (
            <motion.div
              className="ex-body"
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              exit={{ opacity: 0, height: 0 }}
              transition={{ duration: 0.26, ease: [0.22, 1, 0.36, 1] }}
            >
              <div className="ex-inner">{children}</div>
            </motion.div>
          )}
        </AnimatePresence>
      </SpotlightCard>
    </motion.div>
  );
}

/**
 * DesignBookmark Checkbox Toggle (`motion-src/checkbox-list`)
 */
export function CheckboxDoneChip({
  checked,
  labelChecked = 'حفظته',
  labelUnchecked = 'علّم حفظته',
  onToggle,
}: {
  checked: boolean;
  labelChecked?: string;
  labelUnchecked?: string;
  onToggle: () => void;
}) {
  return (
    <motion.button
      type="button"
      role="checkbox"
      aria-checked={checked}
      whileTap={{ scale: 0.94 }}
      transition={{ type: 'spring', stiffness: 480, damping: 24 }}
      className={`done-toggle${checked ? ' is-done' : ''}`}
      onClick={e => {
        e.stopPropagation();
        onToggle();
      }}
    >
      <Check size={12} />
      <span>{checked ? labelChecked : labelUnchecked}</span>
    </motion.button>
  );
}

export interface BottomBarItem {
  id: string;
  label: string;
  Icon: ComponentType<{ size?: number }>;
  onClick?: () => void;
}

export interface BottomBarProps {
  items: BottomBarItem[];
  activeId: string;
  onSelect: (id: string) => void;
}

/**
 * DesignBookmark BottomBar (`motion-src/bottom-bar`)
 */
export function BottomBar({ items, activeId, onSelect }: BottomBarProps) {
  return (
    <div className="db-bottom-bar-wrap">
      <nav className="db-bottom-bar" aria-label="التنقل السريع">
        {items.map(item => {
          const Icon = item.Icon;
          const active = item.id === activeId;
          return (
            <button
              key={item.id}
              type="button"
              role="tab"
              aria-selected={active}
              className="db-bar-item"
              onClick={() => (item.onClick ? item.onClick() : onSelect(item.id))}
            >
              {active && (
                <motion.span
                  layoutId="bottomBarHl"
                  className="db-bar-hl"
                  transition={{ type: 'spring', stiffness: 340, damping: 28 }}
                />
              )}
              <motion.span
                style={{ display: 'inline-flex' }}
                animate={{ scale: active ? 1.1 : 1 }}
                transition={{ type: 'spring', stiffness: 520, damping: 22 }}
              >
                <Icon size={17} />
              </motion.span>
              <span>{item.label}</span>
            </button>
          );
        })}
      </nav>
    </div>
  );
}
