import React, { useMemo, useState } from 'react';
import { ChevronDown } from 'lucide-react';
import { LatexBlock, MathText } from '../components/MathText';
import { getText, pickBi, pickSecondary } from '../i18n';
import type { Lang, Math151Dataset } from '../types';

interface FormulasViewProps {
  lang: Lang;
  dataset: Math151Dataset;
  onOpenChapter?: (chapterId: string) => void;
  onOpenChapterLesson?: (chapterId: string) => void;
}

export const FormulasView: React.FC<FormulasViewProps> = ({ lang, dataset, onOpenChapter, onOpenChapterLesson }) => {
  const t = getText(lang);
  const fv = t.formulas;
  const [query, setQuery] = useState('');
  const [chapterId, setChapterId] = useState('all');
  const [showQuickRef, setShowQuickRef] = useState(true);

  const quickReference = dataset.quickReference ?? [];

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return dataset.chapters
      .filter((ch) => chapterId === 'all' || ch.id === chapterId)
      .map((ch) => {
        const chMatch =
          !q ||
          ch.titleAr.toLowerCase().includes(q) ||
          ch.titleEn.toLowerCase().includes(q) ||
          ch.code.toLowerCase().includes(q);
        const matchingGlossary = (ch.glossary ?? []).filter(
          (g) =>
            chMatch ||
            g.nameAr.toLowerCase().includes(q) ||
            g.nameEn.toLowerCase().includes(q) ||
            g.symbol.toLowerCase().includes(q)
        );
        const matchingFormulas = ch.formulas.filter((f) => {
          if (chMatch) return true;
          const hay = [f.labelAr, f.labelEn, f.whenAr ?? '', f.whenEn ?? '', f.tex].join(' ').toLowerCase();
          return hay.includes(q);
        });
        return { ...ch, glossary: matchingGlossary, formulas: matchingFormulas };
      })
      .filter((ch) => ch.formulas.length > 0 || (ch.glossary?.length ?? 0) > 0);
  }, [dataset.chapters, chapterId, query]);

  return (
    <div className="space-y-4">
      {quickReference.length > 0 && (
        <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
          <button
            type="button"
            onClick={() => setShowQuickRef((v) => !v)}
            className="w-full px-4 py-2.5 flex items-center justify-between gap-2 text-xs font-extrabold text-slate-900 dark:text-slate-100 hover:bg-slate-50 dark:hover:bg-slate-800/40 cursor-pointer"
          >
            <span>{fv.quickRefTitle}</span>
            <ChevronDown className={`w-4 h-4 text-slate-400 transition-transform ${showQuickRef ? 'rotate-180' : ''}`} />
          </button>
          {showQuickRef && (
            <div className="px-4 pb-3 pt-2 border-t border-slate-200 dark:border-slate-800 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
              {quickReference.map((item, idx) => (
                <div key={idx} className="px-3 py-2 rounded border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] space-y-1">
                  <div className="flex items-center justify-between gap-2 text-[11px]">
                    <span className="font-bold text-slate-800 dark:text-slate-200">{pickBi(lang, item.labelAr, item.labelEn)}</span>
                    <span dir={lang === 'en' ? 'rtl' : 'ltr'} className="text-[10px] text-slate-500">{pickSecondary(lang, item.labelAr, item.labelEn)}</span>
                  </div>
                  <LatexBlock tex={item.tex} displayMode={false} className="text-xs font-bold text-blue-800 dark:text-blue-300" />
                </div>
              ))}
            </div>
          )}
        </section>
      )}

      <div className="flex flex-wrap items-center gap-2 bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-2.5">
        <input
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder={fv.searchPlaceholder}
          className="px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-medium text-slate-900 dark:text-slate-100 w-52 sm:w-64"
        />

        <div className="flex items-center gap-1 overflow-x-auto">
          <button
            type="button"
            onClick={() => setChapterId('all')}
            className={`px-2.5 py-1 rounded text-xs font-bold cursor-pointer whitespace-nowrap ${
              chapterId === 'all' ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-400'
            }`}
          >
            {fv.all}
          </button>
          {dataset.chapters.map((ch) => (
            <button
              key={ch.id}
              type="button"
              dir="ltr"
              onClick={() => setChapterId(ch.id)}
              className={`px-2.5 py-1 rounded text-xs font-bold cursor-pointer whitespace-nowrap ${
                chapterId === ch.id ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-400'
              }`}
            >
              {ch.code}
            </button>
          ))}
        </div>
      </div>

      <div className="space-y-4">
        {filtered.map((ch) => (
          <section key={ch.id} className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
            <div className="px-4 py-2.5 border-b border-slate-200 dark:border-slate-800 flex flex-wrap items-center justify-between gap-2 bg-[#FAFAF9] dark:bg-[#0B0F14]">
              <div className="flex flex-wrap items-center gap-2">
                <span dir="ltr" className="text-xs font-bold text-blue-700 dark:text-blue-400">{ch.code}</span>
                <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100">{pickBi(lang, ch.titleAr, ch.titleEn)}</h2>
                <span dir={lang === 'en' ? 'rtl' : 'ltr'} className="text-xs font-semibold text-slate-500 dark:text-slate-400">· {pickSecondary(lang, ch.titleAr, ch.titleEn)}</span>
              </div>
              <div className="flex items-center gap-1.5">
                {onOpenChapterLesson && (
                  <button
                    type="button"
                    onClick={() => onOpenChapterLesson(ch.id)}
                    className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
                  >
                    {fv.studyLesson}
                  </button>
                )}
                {onOpenChapter && (
                  <button
                    type="button"
                    onClick={() => onOpenChapter(ch.id)}
                    className="px-2.5 py-1 rounded border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-700 text-[11px] font-bold cursor-pointer"
                  >
                    {fv.problems}
                  </button>
                )}
              </div>
            </div>

            {ch.glossary && ch.glossary.length > 0 && (
              <div className="px-4 py-3 border-b border-slate-200 dark:border-slate-800 space-y-2">
                <div className="text-[11px] font-extrabold text-slate-500 dark:text-slate-400">
                  {fv.termsTitle}
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
                  {ch.glossary.map((g, gidx) => (
                    <div key={gidx} className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex items-center justify-between gap-2 text-xs">
                      <div className="min-w-0">
                        <div className="font-bold text-slate-900 dark:text-slate-100 truncate">{pickBi(lang, g.nameAr, g.nameEn)}</div>
                        <div dir={lang === 'en' ? 'rtl' : 'ltr'} className="text-[11px] text-slate-500 dark:text-slate-400 truncate text-start">{pickSecondary(lang, g.nameAr, g.nameEn)}</div>
                      </div>
                      <div dir="ltr" className="font-bold text-blue-700 dark:text-blue-400 shrink-0">
                        <MathText text={`$${g.symbol}$`} />
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            <div className="divide-y divide-slate-200 dark:divide-slate-800">
              {ch.formulas.map((f, idx) => (
                <div key={idx} className="px-4 py-3 space-y-2">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="text-xs font-extrabold text-slate-900 dark:text-slate-100">{pickBi(lang, f.labelAr, f.labelEn)}</span>
                    <span dir={lang === 'en' ? 'rtl' : 'ltr'} className="text-[11px] font-bold text-slate-500 dark:text-slate-400">{pickSecondary(lang, f.labelAr, f.labelEn)}</span>
                  </div>
                  <LatexBlock tex={f.tex} displayMode={true} className="text-sm text-slate-900 dark:text-slate-100" />
                  {(f.whenAr || f.whenEn) && (
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-1.5 text-[11px] leading-5">
                      {lang === 'en' ? (
                        <>
                          {f.whenEn && (
                            <div dir="ltr" className="text-slate-700 dark:text-slate-300">
                              <MathText dir="ltr" text={f.whenEn} />
                            </div>
                          )}
                          {f.whenAr && (
                            <div dir="rtl" className="text-slate-500 dark:text-slate-400">
                              <MathText dir="rtl" text={f.whenAr} />
                            </div>
                          )}
                        </>
                      ) : (
                        <>
                          {f.whenAr && (
                            <div dir="rtl" className="text-slate-700 dark:text-slate-300">
                              <MathText dir="rtl" text={f.whenAr} />
                            </div>
                          )}
                          {f.whenEn && (
                            <div dir="ltr" className="text-slate-500 dark:text-slate-400">
                              <MathText dir="ltr" text={f.whenEn} />
                            </div>
                          )}
                        </>
                      )}
                    </div>
                  )}
                </div>
              ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
};
