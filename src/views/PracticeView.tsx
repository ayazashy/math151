import React, { useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  Bookmark,
  Check,
  ChevronLeft,
  ChevronRight,
  Eye,
  EyeOff,
  Lightbulb,
  PenTool,
  RotateCcw,
  StickyNote,
} from 'lucide-react';
import { FigureLightbox } from '../components/FigureLightbox';
import { FoundationPanel } from '../components/FoundationPanel';
import { LatexBlock, MathText } from '../components/MathText';
import { QuestionWhiteboard } from '../components/QuestionWhiteboard';
import { fmtPoints, getText, pickBi } from '../i18n';
import { useSavedWhiteboardIds } from '../utils/whiteboardStore';
import type {
  ChapterInfo,
  Lang,
  Math151Dataset,
  PracticeFilterState,
  ProgressState,
  QuestionItem,
  QuestionSelfStatus,
  ScopeFilter,
  SkillInfo,
  SkillStudyStatus,
  ThemeMode,
} from '../types';

interface PracticeViewProps {
  lang: Lang;
  dataset: Math151Dataset;
  progress: ProgressState;
  filters: PracticeFilterState;
  onFiltersChange: (next: PracticeFilterState) => void;
  onSetRating: (qId: string, status: QuestionSelfStatus, skillId?: string) => void;
  onClearRating: (qId: string) => void;
  onSetLastVisited: (qId: string) => void;
  onToggleBookmark: (qId: string) => void;
  onMarkFoundationRead: (key: string, read?: boolean) => void;
  onSetSkillStatus: (skillId: string, status: SkillStudyStatus) => void;
  onSetSkillNote: (skillId: string, note: string) => void;
  onSetQuestionNote: (qId: string, note: string) => void;
}

interface WrittenCardProps {
  lang: Lang;
  theme: ThemeMode;
  q: QuestionItem;
  orderNumber: number;
  totalInList: number;
  chInfo?: ChapterInfo;
  skInfo?: SkillInfo;
  rating?: ProgressState['ratings'][string];
  questionNote: string;
  isBookmarked: boolean;
  hasSavedBoard: boolean;
  isRecentExam: boolean;
  blindMode: boolean;
  whiteboardOpen?: boolean;
  onToggleWhiteboard?: () => void;
  onSetRating: (qId: string, status: QuestionSelfStatus, skillId?: string) => void;
  onClearRating: (qId: string) => void;
  onToggleBookmark: (qId: string) => void;
  onSetQuestionNote: (qId: string, note: string) => void;
  revealSignal?: { action: 'hint' | 'next' | 'full'; seq: number };
}

const WrittenQuestionCard: React.FC<WrittenCardProps> = ({
  lang,
  theme,
  q,
  orderNumber,
  totalInList,
  chInfo,
  skInfo,
  rating,
  questionNote,
  isBookmarked,
  hasSavedBoard,
  isRecentExam,
  blindMode,
  whiteboardOpen,
  onToggleWhiteboard,
  onSetRating,
  onClearRating,
  onToggleBookmark,
  onSetQuestionNote,
  revealSignal,
}) => {
  const t = getText(lang);
  const pr = t.practice;
  const wb = t.whiteboard;
  const isEn = lang === 'en';
  const dir: 'ltr' | 'rtl' = isEn ? 'ltr' : 'rtl';
  const sol = q.solution;
  const solSteps = isEn && sol.stepsEn?.length ? sol.stepsEn : sol.stepsAr;
  const solRubric = isEn && sol.rubricEn?.length ? sol.rubricEn : sol.rubricAr;
  const solHint = pickBi(lang, sol.hintAr, sol.hintEn);
  const solFinal = pickBi(lang, sol.finalAr, sol.finalEn);
  const solTrap = pickBi(lang, sol.trapAr, sol.trapEn);
  const solMethod = isEn && sol.methodLabelEn ? sol.methodLabelEn : sol.methodLabel;
  const totalSteps = solSteps.length;
  const [showHint, setShowHint] = useState(false);
  const [revealedCount, setRevealedCount] = useState(0);
  const [showNoteBox, setShowNoteBox] = useState(false);
  const [localBoardOpen, setLocalBoardOpen] = useState(false);
  const [skillExposed, setSkillExposed] = useState(!blindMode);
  const isBoardOpen = whiteboardOpen !== undefined ? whiteboardOpen : localBoardOpen;
  const handleToggleBoard = onToggleWhiteboard ?? (() => setLocalBoardOpen((v) => !v));

  useEffect(() => {
    setSkillExposed(!blindMode);
  }, [blindMode, q.id]);

  useEffect(() => {
    setShowHint(false);
    setRevealedCount(0);
  }, [q.id]);

  useEffect(() => {
    if (!revealSignal) return;
    if (revealSignal.action === 'hint') setShowHint((v) => !v);
    else if (revealSignal.action === 'next') setRevealedCount((c) => Math.min(totalSteps, c + 1));
    else if (revealSignal.action === 'full') setRevealedCount((c) => (c >= totalSteps ? 0 : totalSteps));
  }, [revealSignal?.seq]);

  const allShown = revealedCount >= totalSteps;

  const examBadgeCls =
    q.isFinal && isRecentExam
      ? 'bg-rose-50 text-rose-800 border-rose-200 dark:bg-rose-950/40 dark:text-rose-300 dark:border-rose-900'
      : q.isFinal
        ? 'bg-indigo-50 text-indigo-800 border-indigo-200 dark:bg-indigo-950/40 dark:text-indigo-300 dark:border-indigo-900'
        : q.examType === 'mid2' || q.examType === 'mid1'
          ? 'bg-sky-50 text-sky-800 border-sky-200 dark:bg-sky-950/40 dark:text-sky-300 dark:border-sky-900'
          : 'bg-slate-100 text-slate-700 border-slate-200 dark:bg-slate-800 dark:text-slate-300 dark:border-slate-700';

  return (
    <article
      data-question-card={q.id}
      className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-4 sm:p-5 space-y-4"
    >
      {/* Provenance Header */}
      <div className="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-200 dark:border-slate-800">
        <div className="flex flex-wrap items-center gap-1.5">
          <span className="font-mono text-[11px] font-bold text-slate-400 dark:text-slate-500 tabular-nums">
            {orderNumber}/{totalInList}
          </span>
          <span className={`px-2 py-0.5 rounded border text-xs font-bold ${examBadgeCls}`}>
            {q.term} · {t.examKinds[q.examType]} · {q.qLabel}
          </span>
          {q.points > 0 && (
            <span className="px-1.5 py-0.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-[11px] font-bold text-slate-700 dark:text-slate-300 tabular-nums">
              {fmtPoints(lang, q.points)}
            </span>
          )}
          {isRecentExam && (
            <span className="px-1.5 py-0.5 rounded text-[11px] font-bold bg-rose-50 dark:bg-rose-950/40 text-rose-700 dark:text-rose-300 border border-rose-200 dark:border-rose-900">
              {pr.recentBadge}
            </span>
          )}
          {q.repeatCount > 1 && (
            <span className="px-1.5 py-0.5 rounded text-[11px] font-bold bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 tabular-nums">
              {q.repeatCount}×
            </span>
          )}
          {q.includedInFinal === false && (
            <span className="px-1.5 py-0.5 rounded text-[11px] font-bold bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 border border-amber-300 dark:border-amber-800">
              {pr.excluded461Badge}
            </span>
          )}
          {skillExposed && chInfo && (
            <span dir="ltr" className="px-2 py-0.5 rounded text-[11px] font-bold bg-slate-100 dark:bg-slate-800 text-blue-700 dark:text-blue-400">
              {chInfo.code} · {q.skillId}
            </span>
          )}
          {skillExposed && skInfo && (
            <span className="hidden sm:inline text-[11px] font-semibold text-slate-500 dark:text-slate-400">
              {pickBi(lang, skInfo.titleAr, skInfo.titleEn)}
            </span>
          )}
          {rating && (
            <span
              className={`px-1.5 py-0.5 rounded text-[11px] font-bold ${
                rating.status === 'mastered'
                  ? 'bg-emerald-50 text-emerald-800 dark:bg-emerald-950/40 dark:text-emerald-300'
                  : rating.status === 'review'
                    ? 'bg-amber-50 text-amber-800 dark:bg-amber-950/40 dark:text-amber-300'
                    : 'bg-red-50 text-red-700 dark:bg-red-950/40 dark:text-red-400'
              }`}
            >
              {t.ratings[rating.status]}
            </span>
          )}
        </div>

        <div className="flex items-center gap-1.5">
          {blindMode && !skillExposed && (
            <button
              type="button"
              onClick={() => setSkillExposed(true)}
              className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-blue-700 dark:text-blue-400 hover:border-blue-700 cursor-pointer"
            >
              {pr.exposeSkill}
            </button>
          )}
          <button
            type="button"
            data-wb-toggle={q.id}
            onClick={handleToggleBoard}
            className={`inline-flex items-center gap-1 px-2 py-1 rounded text-xs font-semibold border cursor-pointer ${
              isBoardOpen
                ? 'border-blue-700 bg-blue-50 dark:bg-blue-950/40 text-blue-800 dark:text-blue-300'
                : 'border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-700'
            }`}
          >
            <PenTool className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">{wb.toggle}</span>
            {hasSavedBoard && (
              <span
                data-wb-saved-dot={q.id}
                title={wb.savedBadge}
                className="w-1.5 h-1.5 rounded-full bg-emerald-500"
              />
            )}
          </button>
          <button
            type="button"
            onClick={() => setShowNoteBox((v) => !v)}
            className={`inline-flex items-center gap-1 px-2 py-1 rounded text-xs font-semibold border cursor-pointer ${
              questionNote.trim() || showNoteBox
                ? 'border-amber-300 dark:border-amber-800 bg-amber-50/70 dark:bg-amber-950/30 text-amber-900 dark:text-amber-300'
                : 'border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300'
            }`}
          >
            <StickyNote className="w-3.5 h-3.5" />
            <span className="hidden sm:inline">{pr.note}</span>
          </button>
          <button
            type="button"
            onClick={() => onToggleBookmark(q.id)}
            className={`inline-flex items-center gap-1 px-2 py-1 rounded text-xs font-semibold border cursor-pointer ${
              isBookmarked
                ? 'border-blue-700 text-blue-700 dark:border-blue-400 dark:text-blue-400 bg-blue-50 dark:bg-blue-950/30'
                : 'border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300'
            }`}
          >
            <Bookmark className={`w-3.5 h-3.5 ${isBookmarked ? 'fill-current' : ''}`} />
            <span className="hidden sm:inline">{isBookmarked ? pr.saved : pr.save}</span>
          </button>
        </div>
      </div>

      {/* Problem Stem (Strictly LTR) */}
      <div className="bg-[#FAFAF9] dark:bg-[#0B0F14] border border-slate-200 dark:border-slate-800 rounded p-3.5 space-y-3">
        <div dir="ltr" className="text-[15px] sm:text-base text-slate-900 dark:text-slate-100 leading-relaxed font-medium">
          <MathText text={q.stem} dir="ltr" />
        </div>

        <FigureLightbox lang={lang} paths={q.stemFigures} altPrefix={q.qLabel} />

        {q.subparts && q.subparts.length > 0 && (
          <div dir="ltr" className="space-y-1.5 pt-2 border-t border-slate-200 dark:border-slate-800">
            {q.subparts.map((sp, sIdx) => (
              <div key={sIdx} className="flex items-start gap-2 text-sm text-slate-800 dark:text-slate-200">
                <span className="font-mono font-bold text-blue-700 dark:text-blue-400 shrink-0">{sp.label}</span>
                <div className="min-w-0 flex-1">
                  <MathText text={sp.text} dir="ltr" />
                  {sp.points ? (
                    <span className="ms-2 text-xs font-mono text-slate-500">({sp.points} pts)</span>
                  ) : null}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Per-Question Interactive Whiteboard */}
      {isBoardOpen && (
        <QuestionWhiteboard
          questionId={q.id}
          lang={lang}
          theme={theme}
          titleLabel={`${q.term} · ${q.qLabel}`}
          promptPreview={
            <div dir="ltr" className="space-y-1.5">
              <MathText text={q.stem} dir="ltr" />
              <FigureLightbox lang={lang} paths={q.stemFigures} altPrefix={q.qLabel} />
              {q.subparts && q.subparts.length > 0 && (
                <div className="space-y-1 pt-1 border-t border-slate-200 dark:border-slate-800">
                  {q.subparts.map((sp, sIdx) => (
                    <div key={sIdx} className="flex items-start gap-1.5 text-[11px]">
                      <span className="font-mono font-bold text-blue-700 dark:text-blue-400 shrink-0">{sp.label}</span>
                      <MathText text={sp.text} dir="ltr" />
                    </div>
                  ))}
                </div>
              )}
            </div>
          }
          defaultHeight={360}
          onClose={handleToggleBoard}
        />
      )}

      {/* Progressive Reveal Controls */}
      <div className="flex flex-wrap items-center gap-2 text-xs">
        <button
          type="button"
          data-hint-toggle={q.id}
          onClick={() => setShowHint((v) => !v)}
          className={`inline-flex items-center gap-1 px-3 py-1.5 rounded border font-bold cursor-pointer ${
            showHint
              ? 'border-amber-400 bg-amber-50 dark:bg-amber-950/40 text-amber-900 dark:text-amber-300'
              : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-700'
          }`}
        >
          <Lightbulb className="w-3.5 h-3.5" />
          <span>{pr.hint}</span>
        </button>

        {revealedCount < totalSteps && (
          <button
            type="button"
            data-next-step={q.id}
            onClick={() => setRevealedCount((c) => Math.min(totalSteps, c + 1))}
            className="px-3 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white font-bold cursor-pointer tabular-nums"
          >
            {revealedCount === 0 ? pr.firstStep(totalSteps) : pr.nextStep(revealedCount + 1, totalSteps)}
          </button>
        )}

        {!allShown ? (
          <button
            type="button"
            data-solution-toggle={q.id}
            onClick={() => setRevealedCount(totalSteps)}
            className="inline-flex items-center gap-1 px-3 py-1.5 rounded border border-blue-300 dark:border-blue-800 bg-blue-50/70 dark:bg-blue-950/30 text-blue-800 dark:text-blue-300 font-bold hover:border-blue-700 cursor-pointer"
          >
            <Eye className="w-3.5 h-3.5" />
            <span>{pr.fullSolution}</span>
          </button>
        ) : (
          <button
            type="button"
            onClick={() => setRevealedCount(0)}
            className="inline-flex items-center gap-1 px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300 font-bold cursor-pointer"
          >
            <EyeOff className="w-3.5 h-3.5" />
            <span>{pr.hideSolution}</span>
          </button>
        )}
      </div>

      {/* Hint Box */}
      {showHint && (
        <div
          data-hint-box={q.id}
          dir={dir}
          className="bg-amber-50/70 dark:bg-amber-950/25 border border-amber-200 dark:border-amber-900/70 rounded px-3.5 py-2.5 text-xs text-amber-950 dark:text-amber-200 leading-6 space-y-1.5"
        >
          <div>
            <span className="font-extrabold me-1">{pr.hintPrefix}</span>
            {solMethod && (
              <span dir="ltr" className="me-1.5 px-1.5 py-0.5 rounded bg-white/80 dark:bg-slate-900/60 font-mono text-[11px] font-bold">
                {solMethod}
              </span>
            )}
            <MathText dir={dir} text={solHint} />
          </div>
          {sol.formula && revealedCount === 0 && (
            <div className="pt-1 border-t border-amber-200/70 dark:border-amber-900/50">
              <LatexBlock tex={sol.formula} displayMode={false} className="text-xs font-bold" />
            </div>
          )}
        </div>
      )}

      {/* Line-by-Line Solution */}
      {revealedCount > 0 && (
        <div
          data-solution-box={q.id}
          className="bg-[#FAFAF9] dark:bg-[#0B0F14] border border-blue-200 dark:border-blue-900/70 rounded p-3.5 text-xs sm:text-[13px] space-y-3"
        >
          {sol.formula && (
            <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded px-3 py-2">
              <LatexBlock tex={sol.formula} displayMode={true} className="text-sm text-slate-900 dark:text-slate-100" />
            </div>
          )}

          <ol dir={dir} className="space-y-2 pe-0.5">
            {solSteps.slice(0, revealedCount).map((st, sIdx) => (
              <li
                key={sIdx}
                className="flex items-start gap-2.5 bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded px-3 py-2 text-slate-800 dark:text-slate-200 leading-7"
              >
                <span className="shrink-0 w-5 h-5 mt-1 rounded bg-blue-50 dark:bg-blue-950/50 font-mono text-[11px] font-bold text-blue-700 dark:text-blue-400 flex items-center justify-center">
                  {sIdx + 1}
                </span>
                <div className="min-w-0 flex-1 overflow-x-auto">
                  <MathText dir={dir} text={st} />
                </div>
              </li>
            ))}
          </ol>

          {allShown && q.solutionFigures.length > 0 && (
            <FigureLightbox lang={lang} paths={q.solutionFigures} altPrefix={`${q.qLabel} solution`} />
          )}

          {allShown && solRubric && solRubric.length > 0 && (
            <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded px-3 py-2.5 space-y-1.5">
              <div className="text-[11px] font-extrabold text-slate-600 dark:text-slate-400">{pr.rubricTitle}</div>
              <ul dir={dir} className="space-y-1 text-xs text-slate-700 dark:text-slate-300">
                {solRubric.map((r, rIdx) => (
                  <li key={rIdx} className="flex items-start gap-1.5">
                    <Check className="w-3.5 h-3.5 mt-0.5 shrink-0 text-emerald-600" />
                    <div className="min-w-0 flex-1"><MathText dir={dir} text={r} /></div>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {allShown && solTrap && (
            <div dir={dir} className="bg-amber-50/70 dark:bg-amber-950/25 border border-amber-200 dark:border-amber-900/70 rounded px-3 py-2 text-xs text-amber-950 dark:text-amber-200 leading-6">
              <span className="font-extrabold me-1">{pr.trapPrefix}</span>
              <MathText dir={dir} text={solTrap} />
            </div>
          )}

          {allShown && (
            <div dir={dir} className="px-3 py-2 rounded border border-emerald-200 dark:border-emerald-900 bg-emerald-50/70 dark:bg-emerald-950/30 text-emerald-950 dark:text-emerald-200 font-bold leading-7">
              <span className="me-1.5">{pr.finalPrefix}</span>
              <MathText dir={dir} text={solFinal} />
            </div>
          )}
        </div>
      )}

      {/* Personal Note */}
      {showNoteBox && (
        <textarea
          rows={2}
          value={questionNote}
          onChange={(e) => onSetQuestionNote(q.id, e.target.value)}
          placeholder={pr.notePlaceholder}
          className="w-full px-3 py-2 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs text-slate-900 dark:text-slate-100 focus:outline-none focus:border-blue-700"
        />
      )}

      {/* Self-Rating Bar */}
      <div className="pt-2.5 border-t border-slate-100 dark:border-slate-800/80 flex flex-wrap items-center gap-1.5 text-xs">
        <span className="text-[11px] font-bold text-slate-500 dark:text-slate-400 me-1">{pr.yourRating}</span>
        {(
          [
            ['mastered', t.ratings.mastered, 'bg-emerald-600 text-white border-emerald-600'],
            ['review', t.ratings.review, 'bg-amber-600 text-white border-amber-600'],
            ['hard', t.ratings.hard, 'bg-red-600 text-white border-red-600'],
          ] as const
        ).map(([val, lbl, activeCls]) => {
          const active = rating?.status === val;
          return (
            <button
              key={val}
              type="button"
              data-rate-btn={`${q.id}:${val}`}
              onClick={() => onSetRating(q.id, active ? 'unseen' : val, q.skillId)}
              className={`px-3 py-1 rounded border font-bold cursor-pointer ${
                active
                  ? activeCls
                  : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-700'
              }`}
            >
              {lbl}
            </button>
          );
        })}

        {rating && (
          <button
            type="button"
            onClick={() => onClearRating(q.id)}
            className="inline-flex items-center gap-1 px-2.5 py-1 rounded border border-slate-200 dark:border-slate-700 text-slate-500 hover:text-slate-800 dark:hover:text-slate-200 font-bold cursor-pointer ms-auto"
          >
            <RotateCcw className="w-3 h-3" />
            <span>{pr.resetRating}</span>
          </button>
        )}
      </div>
    </article>
  );
};

export const PracticeView: React.FC<PracticeViewProps> = ({
  lang,
  dataset,
  progress,
  filters,
  onFiltersChange,
  onSetRating,
  onClearRating,
  onSetLastVisited,
  onToggleBookmark,
  onMarkFoundationRead,
  onSetSkillStatus,
  onSetSkillNote,
  onSetQuestionNote,
}) => {
  const t = getText(lang);
  const pr = t.practice;
  const [index, setIndex] = useState(0);
  const [showFoundation, setShowFoundation] = useState<boolean>(Boolean(filters.openFoundation));
  const [viewMode, setViewMode] = useState<'list' | 'single'>(
    filters.skillId !== 'all' || filters.examId !== 'all' ? 'list' : 'single'
  );
  const [visibleLimit, setVisibleLimit] = useState(20);
  const [revealSignal, setRevealSignal] = useState<{ action: 'hint' | 'next' | 'full'; seq: number } | undefined>(undefined);
  const [singleBoardOpen, setSingleBoardOpen] = useState(false);
  const savedBoardIds = useSavedWhiteboardIds();

  const chapterMap = useMemo(() => Object.fromEntries(dataset.chapters.map((c) => [c.id, c])), [dataset.chapters]);
  const skillMap = useMemo(() => Object.fromEntries(dataset.skills.map((s) => [s.id, s])), [dataset.skills]);

  const finalExams = useMemo(() => dataset.exams.filter((e) => e.examType === 'final'), [dataset.exams]);
  const recentFinalsCount = Math.max(1, Math.min(Math.max(1, finalExams.length), progress.recentFinalsCount ?? 5));
  const recentFinalIds = useMemo(
    () => new Set(finalExams.slice(0, recentFinalsCount).map((e) => e.id)),
    [finalExams, recentFinalsCount]
  );

  const availableSkills = useMemo(
    () => (filters.chapterId === 'all' ? dataset.skills : dataset.skills.filter((s) => s.chapterId === filters.chapterId)),
    [dataset.skills, filters.chapterId]
  );

  const availableExams = useMemo(() => {
    if (filters.examType === 'all') return dataset.exams;
    if (filters.examType === 'exercise') return dataset.exams.filter((e) => e.examType === 'exercise' || e.examType === 'hw');
    return dataset.exams.filter((e) => e.examType === filters.examType);
  }, [dataset.exams, filters.examType]);

  const scopeBaseQuestions = useMemo(() => {
    return dataset.questions.filter((q) => {
      if (filters.focusIds && filters.focusIds.length > 0 && !filters.focusIds.includes(q.id)) return false;
      if (filters.syllabus461Only && q.includedInFinal === false) return false;
      if (filters.chapterId !== 'all' && q.chapterId !== filters.chapterId) return false;
      if (filters.skillId !== 'all' && q.skillId !== filters.skillId) return false;
      if (filters.examId !== 'all' && q.examId !== filters.examId) return false;
      if (filters.repeatsOnly && q.repeatCount <= 1) return false;
      const r = progress.ratings[q.id];
      if (filters.status === 'unseen' && r) return false;
      if (filters.status === 'review' && r?.status !== 'review') return false;
      if (filters.status === 'hard' && r?.status !== 'hard') return false;
      if (filters.status === 'mastered' && r?.status !== 'mastered') return false;
      if (filters.status === 'bookmarked' && !progress.bookmarks[q.id]) return false;
      return true;
    });
  }, [dataset.questions, filters.chapterId, filters.examId, filters.focusIds, filters.repeatsOnly, filters.skillId, filters.status, filters.syllabus461Only, progress.bookmarks, progress.ratings]);

  const quickCounts = useMemo(() => {
    let finals = 0;
    let recentFinals = 0;
    for (const q of scopeBaseQuestions) {
      if (q.examType === 'final') {
        finals++;
        if (recentFinalIds.has(q.examId)) recentFinals++;
      }
    }
    return { all: scopeBaseQuestions.length, finals, recentFinals };
  }, [scopeBaseQuestions, recentFinalIds]);

  const filteredQuestions = useMemo(() => {
    const base = scopeBaseQuestions.filter((q) => {
      if (filters.examType === 'exercise') {
        if (q.examType !== 'exercise' && q.examType !== 'hw') return false;
      } else if (filters.examType !== 'all' && q.examType !== filters.examType) {
        return false;
      }
      if (filters.recency === 'recent' && !q.isRecent) return false;
      return true;
    });
    if (filters.sortOrder === 'priority') {
      return [...base].sort((a, b) => (a.isFinal === b.isFinal ? 0 : a.isFinal ? -1 : 1));
    }
    return base;
  }, [filters.examType, filters.recency, filters.sortOrder, scopeBaseQuestions]);

  useEffect(() => {
    if (filters.skillId !== 'all' || filters.examId !== 'all') setViewMode('list');
    setVisibleLimit(20);
    setIndex(0);
  }, [filters.chapterId, filters.skillId, filters.examId, filters.examType, filters.recency, filters.status, filters.focusIds]);

  useEffect(() => {
    if (filters.openFoundation) {
      setShowFoundation(true);
      return;
    }
    if (filters.skillId !== 'all') {
      setShowFoundation(!progress.foundationRead?.[filters.skillId]);
      return;
    }
    setShowFoundation(false);
  }, [filters.skillId, filters.chapterId, filters.openFoundation]);

  const safeIndex = Math.min(index, Math.max(0, filteredQuestions.length - 1));
  const current = filteredQuestions[safeIndex];

  useEffect(() => {
    if (current && viewMode === 'single') onSetLastVisited(current.id);
  }, [current?.id, viewMode, onSetLastVisited]);

  useEffect(() => {
    if (!current || viewMode !== 'single') return;
    const onKeyDown = (e: KeyboardEvent) => {
      const tag = (e.target as HTMLElement)?.tagName;
      if (tag === 'INPUT' || tag === 'SELECT' || tag === 'TEXTAREA') return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const k = e.key.toUpperCase();
      if (k === 'H') {
        e.preventDefault();
        setRevealSignal((s) => ({ action: 'hint', seq: (s?.seq ?? 0) + 1 }));
      } else if (k === 'S' || e.key === ' ') {
        e.preventDefault();
        setRevealSignal((s) => ({ action: 'next', seq: (s?.seq ?? 0) + 1 }));
      } else if (k === 'F') {
        e.preventDefault();
        setRevealSignal((s) => ({ action: 'full', seq: (s?.seq ?? 0) + 1 }));
      } else if (k === 'W') {
        e.preventDefault();
        setSingleBoardOpen((v) => !v);
      } else if (k === 'N') {
        e.preventDefault();
        setIndex((i) => Math.min(filteredQuestions.length - 1, i + 1));
      } else if (k === 'P') {
        e.preventDefault();
        setIndex((i) => Math.max(0, i - 1));
      } else if (k === 'B') {
        e.preventDefault();
        onToggleBookmark(current.id);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [current, filteredQuestions.length, onToggleBookmark, viewMode]);

  const activeFoundationSkill =
    filters.skillId !== 'all'
      ? skillMap[filters.skillId]
      : filters.chapterId === 'all' && current
        ? skillMap[current.skillId]
        : undefined;
  const activeFoundationChapter =
    !activeFoundationSkill && filters.chapterId !== 'all' ? chapterMap[filters.chapterId] : undefined;
  const foundationKey = activeFoundationSkill?.id ?? activeFoundationChapter?.id ?? '';

  const showAllDirectly = filters.skillId !== 'all' || filters.examId !== 'all';
  const listQuestions = showAllDirectly ? filteredQuestions : filteredQuestions.slice(0, visibleLimit);

  return (
    <div className="space-y-4">
      {/* Compact Filter Bar */}
      <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-2.5 space-y-2">
        <div className="flex flex-wrap items-center gap-2">
          <select
            aria-label={pr.chapterAria}
            value={filters.chapterId}
            onChange={(e) => onFiltersChange({ ...filters, chapterId: e.target.value, skillId: 'all', focusIds: undefined })}
            className="px-2 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200 max-w-[170px]"
          >
            <option value="all">{pr.allChapters}</option>
            {dataset.chapters.map((c) => (
              <option key={c.id} value={c.id}>{c.code} · {pickBi(lang, c.titleAr, c.titleEn)}</option>
            ))}
          </select>

          <select
            aria-label={pr.skillAria}
            value={filters.skillId}
            onChange={(e) => {
              const sid = e.target.value;
              const sk = skillMap[sid];
              onFiltersChange({ ...filters, skillId: sid, chapterId: sk ? sk.chapterId : filters.chapterId, focusIds: undefined });
            }}
            className="px-2 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200 max-w-[190px]"
          >
            <option value="all">{pr.allSkills}</option>
            {availableSkills.map((s) => (
              <option key={s.id} value={s.id}>{s.id} · {pickBi(lang, s.titleAr, s.titleEn)} ({s.allCount})</option>
            ))}
          </select>

          <select
            aria-label={pr.sourceAria}
            value={filters.examType}
            onChange={(e) => onFiltersChange({ ...filters, examType: e.target.value as ScopeFilter, examId: 'all', focusIds: undefined })}
            className="px-2 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200"
          >
            <option value="all">{pr.allSources}</option>
            <option value="final">{t.examKinds.final}</option>
            <option value="mid2">{t.examKinds.mid2}</option>
            <option value="mid1">{t.examKinds.mid1}</option>
            <option value="exercise">{pr.exerciseAndHw}</option>
          </select>

          <select
            aria-label={pr.examAria}
            value={filters.examId}
            onChange={(e) => onFiltersChange({ ...filters, examId: e.target.value, focusIds: undefined })}
            className="px-2 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200 max-w-[170px]"
          >
            <option value="all">{pr.allExams}</option>
            {availableExams.map((ex) => (
              <option key={ex.id} value={ex.id}>{pickBi(lang, ex.titleAr, ex.titleEn)} ({ex.questionCount})</option>
            ))}
          </select>

          <select
            aria-label={pr.statusAria}
            value={filters.status}
            onChange={(e) => onFiltersChange({ ...filters, status: e.target.value as PracticeFilterState['status'], focusIds: undefined })}
            className="px-2 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200"
          >
            <option value="all">{pr.allStatus}</option>
            <option value="unseen">{pr.unseen}</option>
            <option value="review">{t.ratings.review}</option>
            <option value="hard">{t.ratings.hard}</option>
            <option value="mastered">{t.ratings.mastered}</option>
            <option value="bookmarked">{pr.bookmarked}</option>
          </select>

          <span className="ms-auto text-xs font-bold text-slate-500 dark:text-slate-400 tabular-nums">
            {pr.questionsCount(filteredQuestions.length)}
          </span>
        </div>

        <div className="flex flex-wrap items-center gap-1.5 pt-2 border-t border-slate-100 dark:border-slate-800/80 text-xs">
          <div className="inline-flex rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] p-0.5">
            <button
              type="button"
              onClick={() => onFiltersChange({ ...filters, examType: 'all', recency: 'all', examId: 'all' })}
              className={`px-2 py-1 rounded font-bold cursor-pointer tabular-nums ${
                filters.examType === 'all' && filters.recency === 'all' ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-300'
              }`}
            >
              {pr.allQuick(quickCounts.all)}
            </button>
            <button
              type="button"
              onClick={() => onFiltersChange({ ...filters, examType: 'final', recency: 'all', examId: 'all' })}
              className={`px-2 py-1 rounded font-bold cursor-pointer tabular-nums ${
                filters.examType === 'final' && filters.recency === 'all' ? 'bg-indigo-700 text-white' : 'text-slate-600 dark:text-slate-300'
              }`}
            >
              {pr.finalQuick(quickCounts.finals)}
            </button>
            <button
              type="button"
              onClick={() => onFiltersChange({ ...filters, examType: 'final', recency: 'recent', examId: 'all' })}
              className={`px-2 py-1 rounded font-bold cursor-pointer tabular-nums ${
                filters.examType === 'final' && filters.recency === 'recent' ? 'bg-rose-700 text-white' : 'text-slate-600 dark:text-slate-300'
              }`}
            >
              {pr.recentQuick(quickCounts.recentFinals)}
            </button>
          </div>

          <button
            type="button"
            onClick={() => onFiltersChange({ ...filters, sortOrder: filters.sortOrder === 'recent' ? 'priority' : 'recent' })}
            className={`px-2.5 py-1 rounded font-bold border cursor-pointer ${
              filters.sortOrder === 'priority' ? 'bg-rose-700 text-white border-rose-700' : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
            }`}
          >
            {filters.sortOrder === 'priority' ? pr.finalFirst : pr.newest}
          </button>

          <button
            type="button"
            onClick={() => onFiltersChange({ ...filters, repeatsOnly: !filters.repeatsOnly })}
            className={`px-2.5 py-1 rounded font-bold border cursor-pointer ${
              filters.repeatsOnly ? 'bg-blue-700 text-white border-blue-700' : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
            }`}
          >
            {pr.repeats}
          </button>

          <button
            type="button"
            data-practice-syllabus="true"
            onClick={() => onFiltersChange({ ...filters, syllabus461Only: !filters.syllabus461Only })}
            className={`px-2.5 py-1 rounded font-bold border cursor-pointer ${
              filters.syllabus461Only ? 'bg-emerald-700 text-white border-emerald-700' : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
            }`}
          >
            {pr.syllabus461Only}
          </button>

          <button
            type="button"
            onClick={() => onFiltersChange({ ...filters, blindMode: !filters.blindMode })}
            className={`px-2.5 py-1 rounded font-bold border cursor-pointer ${
              filters.blindMode ? 'bg-slate-800 text-white border-slate-800 dark:bg-slate-200 dark:text-slate-900' : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
            }`}
          >
            {pr.blindMode}
          </button>

          {foundationKey && (
            <button
              type="button"
              onClick={() => setShowFoundation((v) => !v)}
              className={`inline-flex items-center gap-1 px-2.5 py-1 rounded font-bold border cursor-pointer ${
                showFoundation ? 'bg-blue-700 text-white border-blue-700' : 'border-blue-300 dark:border-blue-800 text-blue-800 dark:text-blue-300'
              }`}
            >
              <BookOpen className="w-3.5 h-3.5" />
              <span>{pr.foundation}</span>
            </button>
          )}

          <div className="ms-auto inline-flex rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] p-0.5">
            <button
              type="button"
              onClick={() => setViewMode('single')}
              className={`px-2 py-0.5 rounded font-bold cursor-pointer ${viewMode === 'single' ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-300'}`}
            >
              {pr.viewSingle}
            </button>
            <button
              type="button"
              onClick={() => setViewMode('list')}
              className={`px-2 py-0.5 rounded font-bold cursor-pointer ${viewMode === 'list' ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-300'}`}
            >
              {pr.viewList}
            </button>
          </div>
        </div>
      </div>

      {/* Foundation Drawer */}
      {showFoundation && (activeFoundationSkill || activeFoundationChapter) && (
        <FoundationPanel
          lang={lang}
          skill={activeFoundationSkill}
          chapter={activeFoundationChapter}
          chapterSkills={
            activeFoundationChapter ? dataset.skills.filter((s) => s.chapterId === activeFoundationChapter.id) : []
          }
          isRead={Boolean(foundationKey && progress.foundationRead?.[foundationKey])}
          skillStatus={activeFoundationSkill ? progress.skillStatus?.[activeFoundationSkill.id] : undefined}
          skillNote={activeFoundationSkill ? progress.skillNotes?.[activeFoundationSkill.id] : undefined}
          foundationReadMap={progress.foundationRead}
          onMarkReadAndStart={(key) => {
            onMarkFoundationRead(key, true);
            setShowFoundation(false);
          }}
          onSetSkillStatus={onSetSkillStatus}
          onSetSkillNote={onSetSkillNote}
          onSelectSkill={(sid) => {
            const sk = skillMap[sid];
            onFiltersChange({ ...filters, chapterId: sk?.chapterId ?? filters.chapterId, skillId: sid, openFoundation: true });
          }}
          onClose={() => setShowFoundation(false)}
        />
      )}

      {/* Content */}
      {filteredQuestions.length === 0 ? (
        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-6 text-center text-xs font-bold text-slate-500">
          {pr.empty}
        </div>
      ) : viewMode === 'single' && current ? (
        <div className="space-y-3">
          <WrittenQuestionCard
            lang={lang}
            theme={progress.theme}
            q={current}
            orderNumber={safeIndex + 1}
            totalInList={filteredQuestions.length}
            chInfo={chapterMap[current.chapterId]}
            skInfo={skillMap[current.skillId]}
            rating={progress.ratings[current.id]}
            questionNote={progress.questionNotes?.[current.id] ?? ''}
            isBookmarked={Boolean(progress.bookmarks[current.id])}
            hasSavedBoard={savedBoardIds.has(current.id)}
            isRecentExam={current.isRecent}
            blindMode={filters.blindMode}
            whiteboardOpen={singleBoardOpen}
            onToggleWhiteboard={() => setSingleBoardOpen((v) => !v)}
            onSetRating={onSetRating}
            onClearRating={onClearRating}
            onToggleBookmark={onToggleBookmark}
            onSetQuestionNote={onSetQuestionNote}
            revealSignal={revealSignal}
          />

          <div className="flex items-center justify-between gap-2 text-xs">
            <button
              type="button"
              disabled={safeIndex === 0}
              onClick={() => setIndex((i) => Math.max(0, i - 1))}
              className="inline-flex items-center gap-1 px-3.5 py-2 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] font-bold disabled:opacity-40 cursor-pointer"
            >
              {lang === 'ar' ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
              <span>{pr.prev}</span>
            </button>
            <span className="text-[11px] font-mono text-slate-500 hidden sm:inline">
              {pr.shortcuts}
            </span>
            <button
              type="button"
              disabled={safeIndex >= filteredQuestions.length - 1}
              onClick={() => setIndex((i) => Math.min(filteredQuestions.length - 1, i + 1))}
              className="inline-flex items-center gap-1 px-3.5 py-2 rounded bg-blue-700 hover:bg-blue-800 text-white font-bold disabled:opacity-40 cursor-pointer"
            >
              <span>{pr.next}</span>
              {lang === 'ar' ? <ChevronLeft className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
            </button>
          </div>
        </div>
      ) : (
        <div className="space-y-4">
          {listQuestions.map((q, idx) => (
            <WrittenQuestionCard
              key={q.id}
              lang={lang}
              theme={progress.theme}
              q={q}
              orderNumber={idx + 1}
              totalInList={filteredQuestions.length}
              chInfo={chapterMap[q.chapterId]}
              skInfo={skillMap[q.skillId]}
              rating={progress.ratings[q.id]}
              questionNote={progress.questionNotes?.[q.id] ?? ''}
              isBookmarked={Boolean(progress.bookmarks[q.id])}
              hasSavedBoard={savedBoardIds.has(q.id)}
              isRecentExam={q.isRecent}
              blindMode={filters.blindMode}
              onSetRating={onSetRating}
              onClearRating={onClearRating}
              onToggleBookmark={onToggleBookmark}
              onSetQuestionNote={onSetQuestionNote}
            />
          ))}
          {!showAllDirectly && visibleLimit < filteredQuestions.length && (
            <button
              type="button"
              onClick={() => setVisibleLimit((v) => v + 20)}
              className="w-full py-2.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-blue-700 dark:text-blue-400 hover:border-blue-700 cursor-pointer"
            >
              {pr.loadMore(filteredQuestions.length - visibleLimit)}
            </button>
          )}
        </div>
      )}
    </div>
  );
};
