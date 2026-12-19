import React, { useState } from 'react';
import { BookOpen, Check, ChevronUp } from 'lucide-react';
import { getText, pickBi } from '../i18n';
import { LatexBlock, MathText } from './MathText';
import type { ChapterInfo, Lang, SkillInfo, SkillStudyStatus } from '../types';

interface FoundationPanelProps {
  lang?: Lang;
  skill?: SkillInfo;
  chapter?: ChapterInfo;
  chapterSkills?: SkillInfo[];
  isRead: boolean;
  skillStatus?: SkillStudyStatus;
  skillNote?: string;
  foundationReadMap?: Record<string, boolean>;
  onMarkReadAndStart: (key: string) => void;
  onSetSkillStatus?: (skillId: string, status: SkillStudyStatus) => void;
  onSetSkillNote?: (skillId: string, note: string) => void;
  onSelectSkill?: (skillId: string) => void;
  onClose: () => void;
}

const STATUS_IDS: SkillStudyStatus[] = ['not_started', 'in_progress', 'mastered'];

export const FoundationPanel: React.FC<FoundationPanelProps> = ({
  lang = 'ar',
  skill,
  chapter,
  chapterSkills = [],
  isRead,
  skillStatus = 'not_started',
  skillNote = '',
  foundationReadMap = {},
  onMarkReadAndStart,
  onSetSkillStatus,
  onSetSkillNote,
  onSelectSkill,
  onClose,
}) => {
  const [tab, setTab] = useState<'concept' | 'example' | 'notes'>('concept');
  const t = getText(lang);
  const fp = t.foundationPanel;
  const isEn = lang === 'en';
  const dir: 'ltr' | 'rtl' = isEn ? 'ltr' : 'rtl';

  if (skill && skill.foundation) {
    const f = skill.foundation;
    const formulaCards = f.formulaCards ?? [];
    const terms = f.terms ?? [];

    return (
      <section
        id="foundation-panel"
        data-foundation-panel={skill.id}
        className="bg-white dark:bg-[#131920] border border-blue-200 dark:border-blue-900/70 rounded-md overflow-hidden"
      >
        <div className="px-4 py-2.5 bg-blue-50/60 dark:bg-blue-950/25 border-b border-blue-200/70 dark:border-blue-900/60 flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap items-center gap-2 min-w-0">
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-blue-700 text-white text-[11px] font-bold">
              <BookOpen className="w-3 h-3" />
              <span>{fp.badge}</span>
            </span>
            <span dir="ltr" className="font-mono text-xs font-extrabold text-blue-800 dark:text-blue-300">
              {skill.id}
            </span>
            <span dir="ltr" className="px-1.5 py-0.5 rounded bg-white dark:bg-[#0B0F14] border border-slate-200 dark:border-slate-700 font-mono text-[10px] text-slate-600 dark:text-slate-400">
              Sec. {skill.section}
            </span>
            <h3 className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-slate-100 truncate">
              {pickBi(lang, skill.titleAr, skill.titleEn)}
            </h3>
            {isRead && (
              <span className="inline-flex items-center gap-0.5 px-1.5 py-0.5 rounded bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-900 text-[10px] font-bold">
                <Check className="w-3 h-3" />
                <span>{fp.done}</span>
              </span>
            )}
          </div>

          <button
            type="button"
            onClick={onClose}
            aria-label={fp.hideAria}
            className="inline-flex items-center gap-1 px-2 py-1 rounded text-[11px] font-bold text-slate-600 dark:text-slate-300 hover:bg-white/70 dark:hover:bg-slate-800 cursor-pointer"
          >
            <span>{fp.hide}</span>
            <ChevronUp className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="flex items-center gap-1 px-3 pt-2 border-b border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14]">
          {(
            [
              ['concept', fp.tabConcept],
              ['example', fp.tabExample],
              ['notes', fp.tabNotes],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              type="button"
              data-foundation-tab={id}
              onClick={() => setTab(id)}
              className={`px-3 py-1.5 text-xs font-bold border-b-2 transition-colors cursor-pointer ${
                tab === id
                  ? 'border-blue-700 dark:border-blue-400 text-blue-700 dark:text-blue-400 bg-white dark:bg-[#131920]'
                  : 'border-transparent text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        <div className="p-4 space-y-3.5 text-xs sm:text-[13px]">
          {tab === 'concept' && (
            <>
              <div className="space-y-1">
                {lang === 'en' && f.conceptEn ? (
                  <div dir="ltr" className="text-slate-800 dark:text-slate-200 leading-7">
                    <MathText dir="ltr" text={f.conceptEn} />
                  </div>
                ) : (
                  <div className="text-slate-800 dark:text-slate-200 leading-7">
                    <MathText dir="rtl" text={f.conceptAr} />
                  </div>
                )}
                {lang === 'ar' && f.conceptEn && (
                  <div dir="ltr" className="text-[11px] font-medium text-slate-500 dark:text-slate-400 leading-relaxed">
                    <MathText dir="ltr" text={f.conceptEn} />
                  </div>
                )}
              </div>

              {terms.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[11px] font-bold text-slate-500 dark:text-slate-400">
                    {fp.termsTitle}
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-1.5">
                    {terms.map((t, i) => (
                      <div
                        key={i}
                        className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex items-center justify-between gap-2 text-[11px]"
                      >
                        <div className="min-w-0">
                          <div className="font-bold text-slate-900 dark:text-slate-100 truncate">
                            {pickBi(lang, t.ar, t.en)}
                          </div>
                          {!isEn && (
                            <div dir="ltr" className="text-[10px] text-slate-500 dark:text-slate-400 truncate">
                              {t.en}
                            </div>
                          )}
                        </div>
                        {t.symbol && (
                          <div dir="ltr" className="font-bold text-blue-700 dark:text-blue-400 shrink-0">
                            <MathText text={`$${t.symbol}$`} />
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {formulaCards.length > 0 && (
                <div className="space-y-2">
                  <div className="text-[11px] font-bold text-slate-500 dark:text-slate-400">
                    {fp.rulesTitle}
                  </div>
                  {formulaCards.map((fc, i) => (
                    <div
                      key={i}
                      className="bg-[#FAFAF9] dark:bg-[#0B0F14] border border-slate-200 dark:border-slate-800 rounded px-3 py-2.5 space-y-1.5"
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2 text-[11px]">
                        <span className="font-extrabold text-slate-800 dark:text-slate-200">{pickBi(lang, fc.labelAr, fc.labelEn)}</span>
                        {!isEn && (
                          <span dir="ltr" className="font-semibold text-slate-500 dark:text-slate-400">
                            {fc.labelEn}
                          </span>
                        )}
                      </div>
                      <LatexBlock tex={fc.tex} displayMode={true} className="text-sm text-slate-900 dark:text-slate-100" />
                      {!isEn && fc.noteAr && (
                        <div className="text-[11px] text-slate-600 dark:text-slate-400">
                          <MathText dir="rtl" text={fc.noteAr} />
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              )}

              <div className="space-y-1.5">
                <div className="text-[11px] font-bold text-slate-500 dark:text-slate-400">
                  {fp.stepsTitle}
                </div>
                <ol dir={dir} className="space-y-1.5 pe-1">
                  {(isEn && f.stepsEn?.length ? f.stepsEn : f.stepsAr).map((st, idx) => (
                    <li key={idx} className="flex items-start gap-2 text-slate-800 dark:text-slate-200 leading-6">
                      <span className="shrink-0 w-5 h-5 mt-0.5 rounded bg-slate-100 dark:bg-slate-800 font-mono text-[11px] font-bold text-blue-700 dark:text-blue-400 flex items-center justify-center">
                        {idx + 1}
                      </span>
                      <div className="min-w-0 flex-1">
                        <MathText dir={dir} text={st} />
                      </div>
                    </li>
                  ))}
                </ol>
              </div>

              <div dir={dir} className="bg-amber-50/70 dark:bg-amber-950/25 border border-amber-200 dark:border-amber-900/70 rounded px-3 py-2 text-amber-950 dark:text-amber-200 leading-6">
                <span className="font-extrabold me-1">
                  {fp.pitfallPrefix}
                </span>
                <div dir={dir} className="inline"><MathText dir={dir} text={pickBi(lang, f.pitfallAr, f.pitfallEn)} /></div>
              </div>
            </>
          )}

          {tab === 'example' && (
            <div className="space-y-3">
              <div className="bg-[#FAFAF9] dark:bg-[#0B0F14] border border-slate-200 dark:border-slate-800 rounded px-3.5 py-2.5 leading-7 text-slate-900 dark:text-slate-100 font-semibold">
                <span className="text-[11px] font-extrabold text-blue-700 dark:text-blue-400 me-1.5">{fp.examplePrefix}</span>
                <MathText dir="ltr" text={pickBi(lang, f.example.problemAr, f.example.problemEn)} />
              </div>

              <div dir={dir} className="space-y-2">
                {(isEn && f.example.stepsEn?.length ? f.example.stepsEn : f.example.stepsAr).map((st, idx) => (
                  <div
                    key={idx}
                    className="flex items-start gap-2 px-3 py-2 rounded border border-slate-200 dark:border-slate-800 bg-white dark:bg-[#131920] leading-6 text-slate-800 dark:text-slate-200"
                  >
                    <span className="shrink-0 w-5 h-5 mt-0.5 rounded bg-blue-50 dark:bg-blue-950/50 font-mono text-[11px] font-bold text-blue-700 dark:text-blue-400 flex items-center justify-center">
                      {idx + 1}
                    </span>
                    <div className="min-w-0 flex-1">
                      <MathText dir={dir} text={st} />
                    </div>
                  </div>
                ))}
              </div>

              <div dir={dir} className="px-3.5 py-2 rounded border border-emerald-200 dark:border-emerald-900 bg-emerald-50/70 dark:bg-emerald-950/30 text-emerald-950 dark:text-emerald-200 font-bold">
                <span className="me-1.5">{fp.answerPrefix}</span>
                <MathText dir={dir} text={pickBi(lang, f.example.answerAr, f.example.answerEn)} />
              </div>
            </div>
          )}

          {tab === 'notes' && (
            <div className="space-y-3">
              {onSetSkillStatus && (
                <div className="space-y-1.5">
                  <div className="text-[11px] font-bold text-slate-500 dark:text-slate-400">{fp.statusTitle}</div>
                  <div className="flex flex-wrap gap-1.5">
                    {STATUS_IDS.map((id) => (
                      <button
                        key={id}
                        type="button"
                        onClick={() => onSetSkillStatus(skill.id, id)}
                        className={`px-3 py-1.5 rounded border text-xs font-bold cursor-pointer ${
                          skillStatus === id
                            ? 'bg-blue-700 text-white border-blue-700'
                            : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-slate-400'
                        }`}
                      >
                        {t.skillStatus[id]}
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {onSetSkillNote && (
                <div className="space-y-1.5">
                  <label htmlFor="skill-note-area" className="block text-[11px] font-bold text-slate-500 dark:text-slate-400">
                    {fp.notesLabel}
                  </label>
                  <textarea
                    id="skill-note-area"
                    rows={3}
                    value={skillNote}
                    onChange={(e) => onSetSkillNote(skill.id, e.target.value)}
                    placeholder={fp.notesPlaceholder}
                    className="w-full px-3 py-2 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs text-slate-900 dark:text-slate-100 focus:outline-none focus:border-blue-700"
                  />
                </div>
              )}
            </div>
          )}

          <div className="pt-2 border-t border-slate-200 dark:border-slate-800 flex flex-wrap items-center justify-between gap-2">
            <div>
              {tab === 'concept' && (
                <button
                  type="button"
                  onClick={() => setTab('example')}
                  className="px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 text-xs font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                >
                  {fp.showExample}
                </button>
              )}
            </div>
            <button
              type="button"
              data-complete-foundation="true"
              onClick={() => onMarkReadAndStart(skill.id)}
              className="px-3.5 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-xs font-bold cursor-pointer"
            >
              {isRead ? fp.startSolving : fp.markReadAndStart}
            </button>
          </div>
        </div>
      </section>
    );
  }

  if (chapter && chapter.foundation) {
    const cf = chapter.foundation;
    const glossary = chapter.glossary ?? [];
    return (
      <section
        id="foundation-panel"
        data-foundation-panel={chapter.id}
        className="bg-white dark:bg-[#131920] border border-blue-200 dark:border-blue-900/70 rounded-md overflow-hidden"
      >
        <div className="px-4 py-2.5 bg-blue-50/60 dark:bg-blue-950/25 border-b border-blue-200/70 dark:border-blue-900/60 flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap items-center gap-2 min-w-0">
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-blue-700 text-white text-[11px] font-bold">
              <BookOpen className="w-3 h-3" />
              <span>{fp.chapterBadge}</span>
            </span>
            <span dir="ltr" className="font-mono text-xs font-extrabold text-blue-800 dark:text-blue-300">
              {chapter.code}
            </span>
            <h3 className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-slate-100 truncate">
              {pickBi(lang, chapter.titleAr, chapter.titleEn)}
            </h3>
            {!isEn && (
              <span className="text-[11px] font-semibold text-slate-500 dark:text-slate-400 hidden sm:inline">
                ({chapter.titleEn})
              </span>
            )}
          </div>

          <button
            type="button"
            onClick={onClose}
            className="inline-flex items-center gap-1 px-2 py-1 rounded text-[11px] font-bold text-slate-600 dark:text-slate-300 hover:bg-white/70 dark:hover:bg-slate-800 cursor-pointer"
          >
            <span>{fp.hide}</span>
            <ChevronUp className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="p-4 space-y-3 text-xs sm:text-[13px]">
          <div dir={dir} className="text-slate-800 dark:text-slate-200 leading-7">
            <MathText dir={dir} text={pickBi(lang, cf.summaryAr, cf.summaryEn)} />
          </div>

          {glossary.length > 0 && (
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-1.5">
              {glossary.map((g, i) => (
                <div
                  key={i}
                  className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex items-center justify-between gap-2 text-[11px]"
                >
                  <div className="min-w-0">
                    <div className="font-bold text-slate-900 dark:text-slate-100 truncate">{pickBi(lang, g.nameAr, g.nameEn)}</div>
                    {!isEn && (
                      <div dir="ltr" className="text-[10px] text-slate-500 dark:text-slate-400 truncate">
                        {g.nameEn}
                      </div>
                    )}
                  </div>
                  <div dir="ltr" className="font-bold text-blue-700 dark:text-blue-400 shrink-0">
                    <MathText text={`$${g.symbol}$`} />
                  </div>
                </div>
              ))}
            </div>
          )}

          <ul dir={dir} className="space-y-1.5 pe-1">
            {(isEn && cf.keyPointsEn?.length ? cf.keyPointsEn : cf.keyPointsAr).map((kp, i) => (
              <li key={i} className="flex items-start gap-2 text-slate-800 dark:text-slate-200 leading-6">
                <span className="mt-2 w-1.5 h-1.5 rounded-full bg-blue-700 dark:bg-blue-400 shrink-0" />
                <div className="min-w-0 flex-1">
                  <MathText dir={dir} text={kp} />
                </div>
              </li>
            ))}
          </ul>

          <div dir={dir} className="bg-amber-50/70 dark:bg-amber-950/25 border border-amber-200 dark:border-amber-900/70 rounded px-3 py-2 text-amber-950 dark:text-amber-200 leading-6">
            <span className="font-extrabold me-1">
              {fp.examFocusPrefix}
            </span>
            <MathText dir={dir} text={pickBi(lang, cf.examFocusAr, cf.examFocusEn)} />
          </div>

          {chapterSkills.length > 0 && onSelectSkill && (
            <div className="flex flex-wrap gap-1.5">
              {chapterSkills.map((sk) => {
                const read = Boolean(foundationReadMap[sk.id]);
                return (
                  <button
                    key={sk.id}
                    type="button"
                    onClick={() => onSelectSkill(sk.id)}
                    className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded border text-xs font-bold cursor-pointer ${
                      read
                        ? 'border-emerald-200 dark:border-emerald-900 bg-emerald-50/60 dark:bg-emerald-950/30 text-emerald-900 dark:text-emerald-200'
                        : 'border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-slate-800 dark:text-slate-200 hover:border-blue-700'
                    }`}
                  >
                    <span dir="ltr" className="font-mono text-blue-700 dark:text-blue-400">
                      {sk.id}
                    </span>
                    <span>{pickBi(lang, sk.titleAr, sk.titleEn)}</span>
                  </button>
                );
              })}
            </div>
          )}

          <div className="pt-2 border-t border-slate-200 dark:border-slate-800 flex justify-end">
            <button
              type="button"
              data-complete-foundation="true"
              onClick={() => onMarkReadAndStart(chapter.id)}
              className="px-3.5 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-xs font-bold cursor-pointer"
            >
              {isRead ? fp.startSolving : fp.markReadAndStart}
            </button>
          </div>
        </div>
      </section>
    );
  }

  return null;
};
