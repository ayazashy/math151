import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  BookOpen,
  Check,
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  ListChecks,
  StickyNote,
} from 'lucide-react';
import { FigureLightbox } from '../components/FigureLightbox';
import { LatexBlock, MathText } from '../components/MathText';
import { getText, pickBi, pickSecondary } from '../i18n';
import type { Lang, LessonDefinition, Math151Dataset, ProgressState, SkillInfo } from '../types';

interface LearnViewProps {
  lang: Lang;
  dataset: Math151Dataset;
  progress: ProgressState;
  selectedSkillId: string;
  onSelectSkill: (skillId: string) => void;
  onMarkRead: (skillId: string, read?: boolean) => void;
  onSetSkillNote: (skillId: string, note: string) => void;
  onOpenPractice: (skillId: string) => void;
}

const DEF_KIND_CLS: Record<LessonDefinition['kind'], string> = {
  definition: 'bg-blue-50 text-blue-800 border-blue-200 dark:bg-blue-950/40 dark:text-blue-300 dark:border-blue-900',
  theorem: 'bg-indigo-50 text-indigo-800 border-indigo-200 dark:bg-indigo-950/40 dark:text-indigo-300 dark:border-indigo-900',
  law: 'bg-emerald-50 text-emerald-800 border-emerald-200 dark:bg-emerald-950/40 dark:text-emerald-300 dark:border-emerald-900',
  table: 'bg-slate-100 text-slate-700 border-slate-200 dark:bg-slate-800 dark:text-slate-300 dark:border-slate-700',
};

export const LearnView: React.FC<LearnViewProps> = ({
  lang,
  dataset,
  progress,
  selectedSkillId,
  onSelectSkill,
  onMarkRead,
  onSetSkillNote,
  onOpenPractice,
}) => {
  const t = getText(lang);
  const lv = t.learn;
  const isEn = lang === 'en';
  const dir: 'ltr' | 'rtl' = isEn ? 'ltr' : 'rtl';
  const [syllabusOnly, setSyllabusOnly] = useState(true);
  const [mobileListOpen, setMobileListOpen] = useState(false);

  const visibleSkills = useMemo(
    () => (syllabusOnly ? dataset.skills.filter((s) => s.includedInFinal) : dataset.skills),
    [dataset.skills, syllabusOnly]
  );

  const includedSkills = useMemo(() => dataset.skills.filter((s) => s.includedInFinal), [dataset.skills]);
  const readMap = progress.foundationRead ?? {};
  const includedReadCount = useMemo(
    () => includedSkills.filter((s) => Boolean(readMap[s.id])).length,
    [includedSkills, readMap]
  );

  const activeSkill: SkillInfo | undefined = useMemo(() => {
    const exact = dataset.skills.find((s) => s.id === selectedSkillId);
    if (exact) return exact;
    return visibleSkills[0] ?? dataset.skills[0];
  }, [dataset.skills, selectedSkillId, visibleSkills]);

  // If user turns ON syllabusOnly while standing on an excluded skill, keep viewing it with its warning banner
  const activeChapter = useMemo(
    () => dataset.chapters.find((c) => c.id === activeSkill?.chapterId),
    [dataset.chapters, activeSkill?.chapterId]
  );

  const activeIdx = visibleSkills.findIndex((s) => s.id === activeSkill?.id);
  const prevSkill = activeIdx > 0 ? visibleSkills[activeIdx - 1] : undefined;
  const nextSkill = activeIdx >= 0 && activeIdx < visibleSkills.length - 1 ? visibleSkills[activeIdx + 1] : undefined;

  useEffect(() => {
    window.scrollTo({ top: 0, behavior: 'auto' });
  }, [activeSkill?.id]);

  if (!activeSkill) return null;

  const lesson = activeSkill.lesson;
  const isRead = Boolean(readMap[activeSkill.id]);
  const skillNote = progress.skillNotes?.[activeSkill.id] ?? '';

  const renderSidebarContent = () => (
    <div className="space-y-3">
      {dataset.chapters.map((ch) => {
        const chSkills = visibleSkills.filter((s) => s.chapterId === ch.id);
        if (chSkills.length === 0) return null;
        const chRead = chSkills.filter((s) => Boolean(readMap[s.id])).length;
        return (
          <div key={ch.id} className="space-y-1">
            <div className="px-2 py-1 flex items-center justify-between gap-2 text-[11px] font-extrabold text-slate-500 dark:text-slate-400">
              <div className="flex items-center gap-1.5 min-w-0">
                <span dir="ltr" className="font-mono text-blue-700 dark:text-blue-400 shrink-0">
                  {ch.code}
                </span>
                <span className="truncate text-slate-800 dark:text-slate-200">{pickBi(lang, ch.titleAr, ch.titleEn)}</span>
              </div>
              <span dir="ltr" className="font-mono tabular-nums shrink-0">
                {chRead}/{chSkills.length}
              </span>
            </div>

            {(ch.includedSectionsEn || ch.includedSections) && (
              <div dir="ltr" className="px-2 text-[10px] font-mono text-slate-400 dark:text-slate-500 text-start">
                {pickBi(lang, ch.includedSections, ch.includedSectionsEn)}
              </div>
            )}

            <div className="space-y-0.5">
              {chSkills.map((sk) => {
                const selected = sk.id === activeSkill.id;
                const skRead = Boolean(readMap[sk.id]);
                const exCount = sk.lesson?.workedExamples.length ?? 0;
                return (
                  <button
                    key={sk.id}
                    type="button"
                    data-learn-skill-btn={sk.id}
                    onClick={() => {
                      onSelectSkill(sk.id);
                      setMobileListOpen(false);
                    }}
                    className={`w-full text-start px-2.5 py-2 rounded border text-xs flex items-start justify-between gap-2 transition-colors cursor-pointer ${
                      selected
                        ? 'bg-blue-50 dark:bg-blue-950/40 border-blue-700 dark:border-blue-500 text-slate-900 dark:text-slate-100'
                        : 'border-transparent hover:bg-slate-100 dark:hover:bg-slate-800/50 text-slate-700 dark:text-slate-300'
                    }`}
                  >
                    <div className="min-w-0 flex-1 space-y-0.5">
                      <div className="flex items-center gap-1.5">
                        <span dir="ltr" className="font-mono text-[11px] font-bold text-blue-700 dark:text-blue-400 shrink-0">
                          {sk.id}
                        </span>
                        {!sk.includedInFinal && (
                          <span className="px-1 py-0 rounded bg-amber-100 dark:bg-amber-950/60 text-amber-800 dark:text-amber-300 text-[9px] font-bold">
                            {lv.excludedShort}
                          </span>
                        )}
                      </div>
                      <div className="font-bold leading-snug truncate">{pickBi(lang, sk.titleAr, sk.titleEn)}</div>
                      <div className="text-[10px] text-slate-500 dark:text-slate-400 tabular-nums">
                        {lv.examplesCount(exCount)}
                      </div>
                    </div>
                    <span
                      className={`mt-0.5 w-4 h-4 rounded-full flex items-center justify-center shrink-0 border ${
                        skRead
                          ? 'bg-emerald-600 border-emerald-600 text-white'
                          : 'border-slate-300 dark:border-slate-600'
                      }`}
                    >
                      {skRead && <Check className="w-2.5 h-2.5" />}
                    </span>
                  </button>
                );
              })}
            </div>
          </div>
        );
      })}
    </div>
  );

  return (
    <div className="space-y-4">
      {/* Top Syllabus Filter & Mastery Bar */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3 flex flex-wrap items-center justify-between gap-3 text-xs">
        <div className="flex flex-wrap items-center gap-2">
          <span className="inline-flex items-center gap-1.5 font-extrabold text-slate-900 dark:text-slate-100">
            <BookOpen className="w-4 h-4 text-blue-700 dark:text-blue-400" />
            <span>{lv.headerTitle}</span>
          </span>
          <span className="px-2 py-0.5 rounded bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-900 font-bold tabular-nums">
            {lv.readProgress(includedReadCount, includedSkills.length)}
          </span>
          <span className="px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 font-bold tabular-nums hidden sm:inline">
            {lv.totalWorkedExamples(dataset.meta.totalWorkedExamples)}
          </span>
        </div>

        <div className="inline-flex rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] p-0.5">
          <button
            type="button"
            data-syllabus-toggle="included"
            onClick={() => setSyllabusOnly(true)}
            className={`px-2.5 py-1 rounded font-bold cursor-pointer tabular-nums ${
              syllabusOnly ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-300'
            }`}
          >
            {lv.syllabusToggle(includedSkills.length)}
          </button>
          <button
            type="button"
            data-syllabus-toggle="all"
            onClick={() => setSyllabusOnly(false)}
            className={`px-2.5 py-1 rounded font-bold cursor-pointer tabular-nums ${
              !syllabusOnly ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-300'
            }`}
          >
            {lv.allToggle(dataset.skills.length)}
          </button>
        </div>
      </section>

      {/* Mobile Collapsible Lesson Picker */}
      <div className="lg:hidden bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
        <button
          type="button"
          onClick={() => setMobileListOpen((v) => !v)}
          className="w-full px-3.5 py-2.5 flex items-center justify-between gap-2 text-xs font-bold text-slate-900 dark:text-slate-100 cursor-pointer"
        >
          <span className="truncate">
            <span dir="ltr" className="font-mono text-blue-700 dark:text-blue-400 me-1.5">
              {activeSkill.id}
            </span>
            {pickBi(lang, activeSkill.titleAr, activeSkill.titleEn)}
          </span>
          <ChevronDown className={`w-4 h-4 text-slate-400 shrink-0 transition-transform ${mobileListOpen ? 'rotate-180' : ''}`} />
        </button>
        {mobileListOpen && (
          <div className="px-2 pb-3 pt-1 border-t border-slate-200 dark:border-slate-800 max-h-80 overflow-y-auto">
            {renderSidebarContent()}
          </div>
        )}
      </div>

      {/* Main Split Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-[260px_minmax(0,1fr)] gap-4 items-start">
        {/* Desktop Sidebar */}
        <aside className="hidden lg:block sticky top-[72px] max-h-[calc(100vh-88px)] overflow-y-auto bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-2.5">
          {renderSidebarContent()}
        </aside>

        {/* Lesson Content Reader */}
        <article
          data-lesson-view={activeSkill.id}
          className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden"
        >
          {/* Lesson Header */}
          <header className="px-4 sm:px-6 py-4 border-b border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] space-y-2">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex flex-wrap items-center gap-2 text-xs">
                <span dir="ltr" className="px-2 py-0.5 rounded bg-blue-700 text-white font-mono font-bold">
                  {activeSkill.id}
                </span>
                {activeChapter && (
                  <span dir="ltr" className="font-mono font-bold text-slate-600 dark:text-slate-400">
                    {activeChapter.code}
                  </span>
                )}
                <span dir="ltr" className="px-1.5 py-0.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] font-mono text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                  Sec. {activeSkill.rosenSection || activeSkill.section}
                </span>
                {activeSkill.includedInFinal ? (
                  <span className="px-2 py-0.5 rounded border border-emerald-200 dark:border-emerald-900 bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-300 font-bold">
                    {lv.includedBadge}
                  </span>
                ) : (
                  <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded border border-amber-300 dark:border-amber-800 bg-amber-50 dark:bg-amber-950/40 text-amber-900 dark:text-amber-300 font-bold">
                    <AlertTriangle className="w-3 h-3" />
                    <span>{lv.excludedBadge}</span>
                  </span>
                )}
              </div>

              <button
                type="button"
                onClick={() => onMarkRead(activeSkill.id, !isRead)}
                className={`inline-flex items-center gap-1 px-2.5 py-1 rounded border text-xs font-bold cursor-pointer ${
                  isRead
                    ? 'bg-emerald-600 text-white border-emerald-600'
                    : 'border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-slate-700 dark:text-slate-300 hover:border-blue-700'
                }`}
              >
                <Check className="w-3.5 h-3.5" />
                <span>{isRead ? lv.understood : lv.markUnderstood}</span>
              </button>
            </div>

            <div className="space-y-0.5">
              <h1 className="text-lg sm:text-xl font-extrabold text-slate-900 dark:text-slate-100 leading-snug">
                {pickBi(lang, activeSkill.titleAr, activeSkill.titleEn)}
              </h1>
              {pickSecondary(lang, activeSkill.titleAr, activeSkill.titleEn) && (
                <p dir="ltr" className="text-xs font-semibold text-slate-500 dark:text-slate-400 text-start">
                  {pickSecondary(lang, activeSkill.titleAr, activeSkill.titleEn)}
                </p>
              )}
            </div>

            {(activeSkill.malekRefEn || activeSkill.malekRef) && (
              <div dir="ltr" className="text-[11px] font-mono text-slate-500 dark:text-slate-400 text-start pt-0.5">
                Ref: {pickBi(lang, activeSkill.malekRef, activeSkill.malekRefEn)}
              </div>
            )}
          </header>

          {!activeSkill.includedInFinal && (
            <div className="mx-4 sm:mx-6 mt-4 px-3.5 py-2.5 rounded border border-amber-300 dark:border-amber-800 bg-amber-50/70 dark:bg-amber-950/25 text-xs text-amber-950 dark:text-amber-200 leading-6">
              <strong>{lv.excludedBannerTitle}</strong> {lv.excludedBannerBody(activeSkill.rosenSection || activeSkill.section)}
            </div>
          )}

          {lesson ? (
            <div className="px-4 sm:px-6 py-5 space-y-6 text-sm">
              {/* 1. Core Concept Intuition */}
              <section className="space-y-2">
                <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100 border-b border-slate-200 dark:border-slate-800 pb-1.5">
                  {lv.sec1}
                </h2>
                {isEn ? (
                  <div dir="ltr" className="text-slate-800 dark:text-slate-200 leading-7 text-[14px]">
                    <MathText text={lesson.summaryEn || lesson.summaryAr} dir="ltr" />
                  </div>
                ) : (
                  <>
                    <div className="text-slate-800 dark:text-slate-200 leading-8 text-[14px]">
                      <MathText dir="rtl" text={lesson.summaryAr} />
                    </div>
                    {lesson.summaryEn && (
                      <div dir="ltr" className="text-xs text-slate-500 dark:text-slate-400 leading-relaxed">
                        <MathText text={lesson.summaryEn} dir="ltr" />
                      </div>
                    )}
                  </>
                )}

                {lesson.terms.length > 0 && (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-2">
                    {lesson.terms.map((t, i) => {
                      const secTerm = pickSecondary(lang, t.ar, t.en);
                      return (
                        <div
                          key={i}
                          className="px-3 py-2 rounded border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex flex-wrap items-center justify-between gap-2 text-xs"
                        >
                          <div className="min-w-0">
                            <div className="font-bold text-slate-900 dark:text-slate-100 leading-snug">
                              <MathText text={pickBi(lang, t.ar, t.en)} dir={dir} />
                            </div>
                            {secTerm && (
                              <div dir="ltr" className="text-[11px] text-slate-500 dark:text-slate-400 leading-snug text-start">
                                <MathText text={secTerm} dir="ltr" />
                              </div>
                            )}
                          </div>
                          {t.symbol && (
                            <span dir="ltr" className="font-bold text-blue-700 dark:text-blue-400 shrink-0 max-w-full">
                              <MathText text={`$${t.symbol}$`} />
                            </span>
                          )}
                        </div>
                      );
                    })}
                  </div>
                )}
              </section>

              {/* 2. Official Definitions, Theorems, Laws & Tables */}
              {lesson.definitions.length > 0 && (
                <section className="space-y-3">
                  <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100 border-b border-slate-200 dark:border-slate-800 pb-1.5">
                    {lv.sec2}
                  </h2>
                  <div className="space-y-3">
                    {lesson.definitions.map((def, dIdx) => {
                      const cls = DEF_KIND_CLS[def.kind] ?? DEF_KIND_CLS.definition;
                      const defBody = pickBi(lang, def.bodyAr, def.bodyEn);
                      const defNote = pickBi(lang, def.noteAr, def.noteEn);
                      const defTable = isEn && def.tableEn ? def.tableEn : def.table;
                      const defSecTitle = pickSecondary(lang, def.titleAr, def.titleEn);
                      return (
                        <div
                          key={dIdx}
                          className="rounded-md border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] p-3.5 sm:p-4 space-y-2.5"
                        >
                          <div className="flex flex-wrap items-center justify-between gap-2">
                            <div className="flex flex-wrap items-center gap-2">
                              <span className={`px-2 py-0.5 rounded border text-[11px] font-bold ${cls}`}>
                                {lv.defKind[def.kind] ?? lv.defKind.definition}
                              </span>
                              <h3 className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-slate-100">
                                <MathText dir={dir} text={pickBi(lang, def.titleAr, def.titleEn)} />
                              </h3>
                            </div>
                            {defSecTitle && (
                              <span dir="ltr" className="text-[11px] font-semibold text-slate-500 dark:text-slate-400">
                                <MathText dir="ltr" text={defSecTitle} />
                              </span>
                            )}
                          </div>

                          <div dir={dir} className="text-xs sm:text-[13px] text-slate-800 dark:text-slate-200 leading-7">
                            <MathText dir={dir} text={defBody} />
                          </div>

                          {def.tex && (
                            <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded px-3 py-2">
                              <LatexBlock tex={def.tex} displayMode={true} className="text-sm text-slate-900 dark:text-slate-100" />
                            </div>
                          )}

                          {defTable && defTable.headers.length > 0 && (
                            <div dir={dir} className="overflow-x-auto rounded border border-slate-200 dark:border-slate-800 bg-white dark:bg-[#131920]">
                              <table className="w-full text-xs border-collapse">
                                <thead className="bg-slate-100 dark:bg-slate-800/70 border-b border-slate-200 dark:border-slate-700">
                                  <tr>
                                    {defTable.headers.map((h, hIdx) => (
                                      <th key={hIdx} className="px-3 py-2 text-start font-extrabold text-slate-800 dark:text-slate-100 whitespace-nowrap">
                                        <MathText dir={dir} text={h} />
                                      </th>
                                    ))}
                                  </tr>
                                </thead>
                                <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
                                  {defTable.rows.map((row, rIdx) => (
                                    <tr key={rIdx} className="hover:bg-slate-50/70 dark:hover:bg-slate-800/30">
                                      {row.map((cell, cIdx) => (
                                        <td key={cIdx} className="px-3 py-2 text-slate-800 dark:text-slate-200 align-top">
                                          <MathText dir={dir} text={cell} />
                                        </td>
                                      ))}
                                    </tr>
                                  ))}
                                </tbody>
                              </table>
                            </div>
                          )}

                          {defNote && (
                            <div dir={dir} className="text-xs text-blue-900 dark:text-blue-200 bg-blue-50/70 dark:bg-blue-950/30 border border-blue-200/80 dark:border-blue-900/60 rounded px-3 py-1.5 leading-6">
                              <MathText dir={dir} text={defNote} />
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                </section>
              )}

              {/* 3. Playbook / Step-by-Step Method */}
              {(isEn && lesson.playbookEn?.length ? lesson.playbookEn : lesson.playbookAr).length > 0 && (
                <section className="space-y-2.5">
                  <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100 border-b border-slate-200 dark:border-slate-800 pb-1.5 flex items-center gap-1.5">
                    <ListChecks className="w-4 h-4 text-blue-700 dark:text-blue-400" />
                    <span>{lv.sec3}</span>
                  </h2>
                  <ol dir={dir} className="space-y-2">
                    {(isEn && lesson.playbookEn?.length ? lesson.playbookEn : lesson.playbookAr).map((st, idx) => (
                      <li
                        key={idx}
                        className="flex items-start gap-2.5 px-3 py-2 rounded border border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs sm:text-[13px] text-slate-800 dark:text-slate-200 leading-7"
                      >
                        <span className="shrink-0 w-5 h-5 mt-1 rounded bg-blue-700 text-white font-mono text-[11px] font-bold flex items-center justify-center">
                          {idx + 1}
                        </span>
                        <div className="min-w-0 flex-1 overflow-x-auto">
                          <MathText dir={dir} text={st} />
                        </div>
                      </li>
                    ))}
                  </ol>
                </section>
              )}

              {/* 4. Worked Examples — ALWAYS EXPANDED (Example-First Learning!) */}
              <section className="space-y-4">
                <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100 border-b border-slate-200 dark:border-slate-800 pb-1.5">
                  {lv.sec4(lesson.workedExamples.length)}
                </h2>

                <div className="space-y-4">
                  {lesson.workedExamples.map((ex, eIdx) => {
                    const exTitle = pickBi(lang, ex.titleAr, ex.titleEn);
                    const exSource = pickBi(lang, ex.sourceTag, ex.sourceTagEn);
                    const exProb = pickBi(lang, ex.problem, ex.problemEn);
                    const exIdea = pickBi(lang, ex.ideaAr, ex.ideaEn);
                    const exSteps = isEn && ex.stepsEn?.length ? ex.stepsEn : ex.stepsAr;
                    const exAns = pickBi(lang, ex.answerAr, ex.answerEn);
                    const exCheck = pickBi(lang, ex.checkAr, ex.checkEn);
                    const exTable = isEn && ex.tableEn ? ex.tableEn : ex.table;
                    return (
                      <div
                        key={eIdx}
                        data-worked-example={`${activeSkill.id}-${eIdx + 1}`}
                        className="rounded-md border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] overflow-hidden"
                      >
                        <div className="px-4 py-2.5 bg-slate-50 dark:bg-slate-800/50 border-b border-slate-200 dark:border-slate-700 flex flex-wrap items-center justify-between gap-2 text-xs">
                          <span dir={dir} className="font-extrabold text-slate-900 dark:text-slate-100">
                            <MathText dir={dir} text={exTitle} />
                          </span>
                          <span className="px-2 py-0.5 rounded border border-slate-200 dark:border-slate-600 bg-white dark:bg-[#131920] text-[11px] font-bold text-slate-600 dark:text-slate-300">
                            {exSource}
                          </span>
                        </div>

                        <div className="p-4 space-y-3 text-xs sm:text-[13px]">
                          {/* Problem statement */}
                          <div className="bg-[#FAFAF9] dark:bg-[#0B0F14] border border-slate-200 dark:border-slate-800 rounded px-3.5 py-2.5 space-y-2">
                            <div dir={isEn ? 'ltr' : 'ltr'} className="text-slate-900 dark:text-slate-100 font-semibold leading-relaxed text-[13px] sm:text-sm">
                              <MathText text={exProb} dir="ltr" />
                            </div>
                            {ex.figure && <FigureLightbox lang={lang} paths={[ex.figure]} altPrefix={exTitle} />}
                            {exTable && exTable.headers.length > 0 && (
                              <div dir={dir} className="overflow-x-auto rounded border border-slate-200 dark:border-slate-800 bg-white dark:bg-[#131920]">
                                <table className="w-full text-xs border-collapse">
                                  <thead className="bg-slate-100 dark:bg-slate-800/70 border-b border-slate-200 dark:border-slate-700">
                                    <tr>
                                      {exTable.headers.map((h, hIdx) => (
                                        <th key={hIdx} className="px-3 py-1.5 text-start font-extrabold text-slate-800 dark:text-slate-100 whitespace-nowrap">
                                          <MathText dir={dir} text={h} />
                                        </th>
                                      ))}
                                    </tr>
                                  </thead>
                                  <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
                                    {exTable.rows.map((row, rIdx) => (
                                      <tr key={rIdx}>
                                        {row.map((cell, cIdx) => (
                                          <td key={cIdx} className="px-3 py-1.5 text-slate-800 dark:text-slate-200 align-top">
                                            <MathText dir={dir} text={cell} />
                                          </td>
                                        ))}
                                      </tr>
                                    ))}
                                  </tbody>
                                </table>
                              </div>
                            )}
                          </div>

                          {/* Strategic Idea */}
                          <div dir={dir} className="bg-blue-50/70 dark:bg-blue-950/25 border border-blue-200 dark:border-blue-900/60 rounded px-3 py-2 text-blue-950 dark:text-blue-200 leading-6">
                            <span className="font-extrabold me-1">{lv.ideaPrefix}</span>
                            <MathText dir={dir} text={exIdea} />
                          </div>

                          {/* Detailed Steps */}
                          <ol dir={dir} className="space-y-2">
                            {exSteps.map((st, sIdx) => (
                              <li
                                key={sIdx}
                                className="flex items-start gap-2.5 bg-[#FAFAF9] dark:bg-[#0B0F14] border border-slate-200 dark:border-slate-800 rounded px-3 py-2 text-slate-800 dark:text-slate-200 leading-7"
                              >
                                <span className="shrink-0 w-5 h-5 mt-1 rounded bg-blue-50 dark:bg-blue-950/60 font-mono text-[11px] font-bold text-blue-700 dark:text-blue-400 flex items-center justify-center">
                                  {sIdx + 1}
                                </span>
                                <div className="min-w-0 flex-1 overflow-x-auto">
                                  <MathText dir={dir} text={st} />
                                </div>
                              </li>
                            ))}
                          </ol>

                          {/* Final Answer */}
                          <div dir={dir} className="px-3.5 py-2 rounded border border-emerald-200 dark:border-emerald-900 bg-emerald-50/70 dark:bg-emerald-950/30 text-emerald-950 dark:text-emerald-200 font-bold leading-7">
                            <span className="me-1.5">{lv.answerPrefix}</span>
                            <MathText dir={dir} text={exAns} />
                          </div>

                          {exCheck && (
                            <div dir={dir} className="text-xs text-slate-600 dark:text-slate-400 bg-slate-50 dark:bg-slate-800/40 rounded px-3 py-1.5 leading-6">
                              <span className="font-bold me-1">{lv.checkPrefix}</span>
                              <MathText dir={dir} text={exCheck} />
                            </div>
                          )}
                        </div>
                      </div>
                    );
                  })}
                </div>
              </section>

              {/* 5. Common Pitfalls */}
              {(isEn && lesson.pitfallsEn?.length ? lesson.pitfallsEn : lesson.pitfallsAr).length > 0 && (
                <section className="space-y-2">
                  <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100 border-b border-slate-200 dark:border-slate-800 pb-1.5">
                    {lv.sec5}
                  </h2>
                  <ul dir={dir} className="space-y-1.5 bg-amber-50/70 dark:bg-amber-950/25 border border-amber-200 dark:border-amber-900/70 rounded-md p-3.5 text-xs sm:text-[13px] text-amber-950 dark:text-amber-200 leading-6">
                    {(isEn && lesson.pitfallsEn?.length ? lesson.pitfallsEn : lesson.pitfallsAr).map((pf, idx) => (
                      <li key={idx} className="flex items-start gap-2">
                        <AlertTriangle className="w-3.5 h-3.5 mt-1 shrink-0 text-amber-700 dark:text-amber-400" />
                        <div className="min-w-0 flex-1">
                          <MathText dir={dir} text={pf} />
                        </div>
                      </li>
                    ))}
                  </ul>
                </section>
              )}

              {/* 6. Personal Notes */}
              <section className="space-y-1.5">
                <label htmlFor="learn-skill-note" className="flex items-center gap-1.5 text-xs font-extrabold text-slate-700 dark:text-slate-300">
                  <StickyNote className="w-3.5 h-3.5 text-amber-600" />
                  <span>{lv.notesLabel}</span>
                </label>
                <textarea
                  id="learn-skill-note"
                  rows={2}
                  value={skillNote}
                  onChange={(e) => onSetSkillNote(activeSkill.id, e.target.value)}
                  placeholder={lv.notesPlaceholder}
                  className="w-full px-3 py-2 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs text-slate-900 dark:text-slate-100 focus:outline-none focus:border-blue-700"
                />
              </section>
            </div>
          ) : (
            <div className="p-6 text-xs text-slate-500">{lv.noLesson}</div>
          )}

          {/* Footer Navigation */}
          <footer className="px-4 sm:px-6 py-3.5 border-t border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex flex-wrap items-center justify-between gap-2 text-xs">
            <div className="flex items-center gap-2">
              {prevSkill && (
                <button
                  type="button"
                  onClick={() => onSelectSkill(prevSkill.id)}
                  className="inline-flex items-center gap-1 px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                >
                  {lang === 'ar' ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
                  <span dir="ltr" className="font-mono">{prevSkill.id}</span>
                </button>
              )}
              <button
                type="button"
                onClick={() => onOpenPractice(activeSkill.id)}
                className="px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
              >
                {lv.practiceBtn(activeSkill.allCount)}
              </button>
            </div>

            <div className="flex items-center gap-2">
              {nextSkill ? (
                <button
                  type="button"
                  data-lesson-next="true"
                  onClick={() => {
                    onMarkRead(activeSkill.id, true);
                    onSelectSkill(nextSkill.id);
                  }}
                  className="inline-flex items-center gap-1 px-3.5 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white font-bold cursor-pointer"
                >
                  <span>{lv.nextBtn(nextSkill.id)}</span>
                  {lang === 'ar' ? <ChevronLeft className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
                </button>
              ) : (
                <button
                  type="button"
                  onClick={() => onMarkRead(activeSkill.id, true)}
                  className="inline-flex items-center gap-1 px-3.5 py-1.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white font-bold cursor-pointer"
                >
                  <Check className="w-4 h-4" />
                  <span>{lv.finishLastBtn}</span>
                </button>
              )}
            </div>
          </footer>
        </article>
      </div>
    </div>
  );
};
