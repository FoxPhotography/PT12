import { useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { AnimatePresence, motion } from 'motion/react';
import { X, ZoomIn, ZoomOut, RotateCcw } from 'lucide-react';

export interface LightboxImage {
  src: string;
  alt: string;
  caption?: string;
}

const MIN_SCALE = 1;
const MAX_SCALE = 3;
const STEP_SCALE = 0.5;

/**
 * Interactive image viewer & zoom modal for study diagrams and anatomy plates.
 * Rendered via portal on `document.body` so it clears `.pt-shell` stacking context,
 * and uses explicit width + `flex-shrink: 0` + `margin: auto` for crisp native panning.
 */
export function ImageLightboxModal({
  image,
  onClose,
}: {
  image: LightboxImage | null;
  onClose: () => void;
}) {
  const [scale, setScale] = useState<number>(1);
  const imgRef = useRef<HTMLImageElement>(null);
  const stageRef = useRef<HTMLDivElement>(null);
  const baseWidthRef = useRef<number | null>(null);

  useEffect(() => {
    setScale(1);
    baseWidthRef.current = null;
  }, [image?.src]);

  const applyZoom = (next: number) => {
    const clamped = Math.max(MIN_SCALE, Math.min(MAX_SCALE, Math.round(next * 100) / 100));
    if (clamped > 1 && baseWidthRef.current === null && imgRef.current) {
      baseWidthRef.current = imgRef.current.clientWidth || null;
    }
    if (clamped <= 1) {
      baseWidthRef.current = null;
    }
    setScale(clamped);
  };

  useEffect(() => {
    if (!image) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';

    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        onClose();
      } else if (e.key === '+' || e.key === '=') {
        e.preventDefault();
        setScale(s => {
          const nxt = Math.min(MAX_SCALE, s + STEP_SCALE);
          if (nxt > 1 && baseWidthRef.current === null && imgRef.current) {
            baseWidthRef.current = imgRef.current.clientWidth || null;
          }
          return nxt;
        });
      } else if (e.key === '-') {
        e.preventDefault();
        setScale(s => {
          const nxt = Math.max(MIN_SCALE, s - STEP_SCALE);
          if (nxt <= 1) baseWidthRef.current = null;
          return nxt;
        });
      } else if (e.key === '0') {
        e.preventDefault();
        baseWidthRef.current = null;
        setScale(1);
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [image, onClose]);

  const zoomedStyle =
    scale > 1 && baseWidthRef.current
      ? {
          width: `${Math.round(baseWidthRef.current * scale)}px`,
          maxWidth: 'none',
          maxHeight: 'none',
        }
      : undefined;

  const content = (
    <AnimatePresence>
      {image && (
        <motion.div
          className="lightbox-portal"
          role="dialog"
          aria-modal="true"
          aria-label={image.caption || image.alt || 'معاينة الصورة'}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0, transition: { duration: 0.14 } }}
          transition={{ duration: 0.16 }}
          onClick={onClose}
        >
          {/* Floating Toolbar */}
          <div className="lightbox-topbar" onClick={e => e.stopPropagation()}>
            <div className="lightbox-caption-head">
              {image.caption || image.alt || 'لوحة تشريحية'}
            </div>

            <div className="lightbox-controls" dir="ltr">
              <button
                type="button"
                className="lightbox-btn"
                onClick={() => applyZoom(scale - STEP_SCALE)}
                disabled={scale <= MIN_SCALE}
                aria-label="تصغير"
                title="تصغير (-)"
              >
                <ZoomOut size={16} />
              </button>

              <span className="lightbox-pct">{Math.round(scale * 100)}%</span>

              <button
                type="button"
                className="lightbox-btn"
                onClick={() => applyZoom(scale + STEP_SCALE)}
                disabled={scale >= MAX_SCALE}
                aria-label="تكبير"
                title="تكبير (+)"
              >
                <ZoomIn size={16} />
              </button>

              {scale > 1 && (
                <button
                  type="button"
                  className="lightbox-btn"
                  onClick={() => applyZoom(1)}
                  aria-label="إعادة الحجم الطبيعي"
                  title="إعادة (0)"
                >
                  <RotateCcw size={15} />
                </button>
              )}

              <button
                type="button"
                className="lightbox-btn lightbox-btn--close"
                onClick={onClose}
                aria-label="إغلاق"
                title="إغلاق (Esc)"
              >
                <X size={18} />
              </button>
            </div>
          </div>

          {/* Scrollable / Pannable Stage */}
          <motion.div
            ref={stageRef}
            className="lightbox-stage"
            initial={{ scale: 0.96, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            exit={{ scale: 0.96, opacity: 0, transition: { duration: 0.12 } }}
            transition={{ duration: 0.18, ease: [0.22, 1, 0.36, 1] }}
            onClick={e => {
              if (e.target === stageRef.current) onClose();
            }}
          >
            <img
              ref={imgRef}
              src={image.src}
              alt={image.alt}
              className={`lightbox-img${scale > 1 ? ' is-zoomed' : ''}`}
              style={zoomedStyle}
              onClick={e => {
                e.stopPropagation();
                applyZoom(scale > 1 ? 1 : 2);
              }}
            />
          </motion.div>

          {/* Bottom Hint */}
          <div className="lightbox-footer-hint" onClick={e => e.stopPropagation()}>
            اضغط على الصورة للتكبير السريع (200%) أو استخدم + / − للتفاصيل · اضغط في الخارج للإغلاق
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );

  if (typeof document === 'undefined') return null;
  return createPortal(content, document.body);
}
