import React, { useState } from 'react';
import { X, ZoomIn } from 'lucide-react';

import { getText } from '../i18n';
import type { Lang } from '../types';

interface FigureLightboxProps {
  paths: string[];
  altPrefix?: string;
  lang?: Lang;
}

export const FigureLightbox: React.FC<FigureLightboxProps> = ({ paths, altPrefix = 'Figure', lang = 'ar' }) => {
  const [zoomSrc, setZoomSrc] = useState<string | null>(null);
  const t = getText(lang);
  if (!paths || paths.length === 0) return null;

  const base = import.meta.env.BASE_URL || '/';
  const toUrl = (p: string) => `${base.endsWith('/') ? base : `${base}/`}${p.replace(/^\//, '')}`;

  return (
    <>
      <div className="flex flex-wrap gap-3 my-2">
        {paths.map((p, idx) => {
          const src = toUrl(p);
          return (
            <button
              key={`${p}-${idx}`}
              type="button"
              onClick={() => setZoomSrc(src)}
              className="group relative bg-white p-2 rounded border border-slate-200 dark:border-slate-700 hover:border-blue-700 cursor-zoom-in overflow-hidden max-w-full"
              aria-label={t.lightbox.zoomAria(idx + 1)}
            >
              <img
                src={src}
                alt={`${altPrefix} ${idx + 1}`}
                loading="lazy"
                className="max-h-72 w-auto object-contain mx-auto"
              />
              <span className="absolute bottom-1.5 right-1.5 p-1 rounded bg-slate-900/70 text-white opacity-0 group-hover:opacity-100 transition-opacity">
                <ZoomIn className="w-3.5 h-3.5" />
              </span>
            </button>
          );
        })}
      </div>

      {zoomSrc && (
        <div
          role="dialog"
          aria-modal="true"
          onClick={() => setZoomSrc(null)}
          className="fixed inset-0 z-50 bg-slate-950/80 flex items-center justify-center p-4"
        >
          <div
            onClick={(e) => e.stopPropagation()}
            className="relative bg-white rounded-md p-3 max-w-4xl max-h-[90vh] overflow-auto border border-slate-300"
          >
            <button
              type="button"
              onClick={() => setZoomSrc(null)}
              aria-label={t.lightbox.closeAria}
              className="sticky top-0 float-end p-1.5 rounded border border-slate-200 bg-white text-slate-700 hover:border-slate-400 cursor-pointer"
            >
              <X className="w-4 h-4" />
            </button>
            <img src={zoomSrc} alt={altPrefix} className="max-w-full h-auto mx-auto" />
          </div>
        </div>
      )}
    </>
  );
};
