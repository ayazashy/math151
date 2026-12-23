import React, { useEffect, useMemo, useState } from 'react';
import { Check, PenTool } from 'lucide-react';
import { FigureLightbox } from '../components/FigureLightbox';
import { LatexBlock, MathText } from '../components/MathText';
import { QuestionWhiteboard } from '../components/QuestionWhiteboard';
import { getText, pickBi } from '../i18n';
import { useSavedWhiteboardIds } from '../utils/whiteboardStore';
import type {
  ExamAttemptRecord,
  Lang,
  Math151Dataset,
  QuestionItem,
  RubricGrade,
  ScopeFilter,
  ScopeId,
  ThemeMode,
} from '../types';

interface ExamsViewProps {
  lang: Lang;
  theme: ThemeMode;
  dataset: Math151Dataset;
  examHistory: ExamAttemptRecord[];
  onRecordAttempt: (attempt: ExamAttemptRecord) => void;
  onReviewQuestions: (ids: string[]) => void;
}

interface ActiveSession {
  title: string;
  mode: 'past' | 'mock';
  questions: QuestionItem[];
  durationSec: number;
  grades: Record<string, RubricGrade>;
  startedAtMs: number;
  submitted: boolean;
  saved: boolean;
}

function gradeFactor(g: RubricGrade | undefined): number {
  if (g === 'full') return 1;
  if (g === 'partial') return 0.5;
  return 0;
}

export const ExamsView: React.FC<ExamsViewProps> = ({
  lang,
  theme,
  dataset,
  examHistory,
  onRecordAttempt,
  onReviewQuestions,
}) => {
  const t = getText(lang);
  const ev = t.exams;
  const wb = t.whiteboard;
  const isEn = lang === 'en';
  const dir: 'ltr' | 'rtl' = isEn ? 'ltr' : 'rtl';
  const savedBoardIds = useSavedWhiteboardIds();
  const [subTab, setSubTab] = useState<'past' | 'mock'>('past');
  const [pastTypeFilter, setPastTypeFilter] = useState<ScopeFilter>('all');
  const [session, setSession] = useState<ActiveSession | null>(null);
  const [curIdx, setCurIdx] = useState(0);
  const [elapsedSec, setElapsedSec] = useState(0);
  const [activeBoardOpen, setActiveBoardOpen] = useState(true);
  const [reviewBoardOpen, setReviewBoardOpen] = useState<Record<string, boolean>>({});

  const pastExamsAll = useMemo(
    () => dataset.exams.filter((ex) => ex.examType === 'final' || ex.examType === 'mid2' || ex.examType === 'mid1'),
    [dataset.exams]
  );
  const visiblePastExams = useMemo(
    () => (pastTypeFilter === 'all' ? pastExamsAll : pastExamsAll.filter((ex) => ex.examType === pastTypeFilter)),
    [pastExamsAll, pastTypeFilter]
  );

  const qMap = useMemo(() => Object.fromEntries(dataset.questions.map((q) => [q.id, q])), [dataset.questions]);
  const chMap = useMemo(() => Object.fromEntries(dataset.chapters.map((c) => [c.id, c])), [dataset.chapters]);

  useEffect(() => {
    if (!session || session.submitted) return;
    const t = setInterval(() => {
      setElapsedSec(Math.floor((Date.now() - session.startedAtMs) / 1000));
    }, 1000);
    return () => clearInterval(t);
  }, [session?.startedAtMs, session?.submitted]);

  const startPastExam = (examId: string) => {
    const ex = dataset.exams.find((e) => e.id === examId);
    if (!ex) return;
    const qs = ex.questionIds.map((id) => qMap[id]).filter(Boolean);
    if (!qs.length) return;
    setCurIdx(0);
    setElapsedSec(0);
    setSession({
      title: pickBi(lang, ex.titleAr, ex.titleEn),
      mode: 'past',
      questions: qs,
      durationSec: ex.examType === 'final' ? 10800 : 5400,
      grades: {},
      startedAtMs: Date.now(),
      submitted: false,
      saved: false,
    });
  };

  const startMockExam = (scopeId: ScopeId) => {
    const scope = dataset.scopes.find((s) => s.id === scopeId);
    if (!scope) return;
    const allowed = new Set(scope.chapters);
    const pool = dataset.questions.filter(
      (q) => allowed.has(q.chapterId) && (scopeId !== 'final' || q.includedInFinal !== false)
    );
    // Prefer distinct skills, weight repeats higher
    const shuffled = [...pool].sort((a, b) => b.repeatCount - a.repeatCount || Math.random() - 0.5);
    const picked: QuestionItem[] = [];
    const usedSkills = new Set<string>();
    for (const q of shuffled) {
      if (picked.length >= scope.mockCount) break;
      if (!usedSkills.has(q.skillId)) {
        picked.push(q);
        usedSkills.add(q.skillId);
      }
    }
    for (const q of shuffled) {
      if (picked.length >= scope.mockCount) break;
      if (!picked.some((p) => p.id === q.id)) picked.push(q);
    }
    if (!picked.length) return;
    setCurIdx(0);
    setElapsedSec(0);
    setSession({
      title: `${ev.mockPrefix} ${pickBi(lang, scope.titleAr, scope.titleEn)}`,
      mode: 'mock',
      questions: picked,
      durationSec: scope.durationMin * 60,
      grades: {},
      startedAtMs: Date.now(),
      submitted: false,
      saved: false,
    });
  };

  if (session) {
    const curQ = session.questions[curIdx];
    const remaining = Math.max(0, session.durationSec - elapsedSec);
    const mins = Math.floor(remaining / 60);
    const secs = remaining % 60;

    if (session.submitted) {
      const maxPoints = session.questions.reduce((acc, q) => acc + (q.points || 2), 0);
      const earnedPoints = session.questions.reduce(
        (acc, q) => acc + (q.points || 2) * gradeFactor(session.grades[q.id]),
        0
      );
      const gradedCount = Object.keys(session.grades).length;
      const pct = maxPoints > 0 ? Math.round((earnedPoints / maxPoints) * 100) : 0;
      const wrongIds = session.questions
        .filter((q) => session.grades[q.id] === 'wrong' || session.grades[q.id] === 'partial')
        .map((q) => q.id);

      const byChapter: Record<string, { earned: number; max: number }> = {};
      for (const q of session.questions) {
        if (!byChapter[q.chapterId]) byChapter[q.chapterId] = { earned: 0, max: 0 };
        const pts = q.points || 2;
        byChapter[q.chapterId].max += pts;
        byChapter[q.chapterId].earned += pts * gradeFactor(session.grades[q.id]);
      }

      const handleSaveResult = () => {
        onRecordAttempt({
          id: `ex_${Date.now()}`,
          title: session.title,
          mode: session.mode,
          totalQuestions: session.questions.length,
          earnedPoints,
          maxPoints,
          durationSec: Math.max(1, elapsedSec),
          completedAt: new Date().toISOString(),
        });
        setSession({ ...session, saved: true });
      };

      return (
        <div className="space-y-4">
          <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-5 flex flex-wrap items-center justify-between gap-4">
            <div>
              <div className="text-xs font-bold text-slate-500 dark:text-slate-400">{ev.selfGradeTitle(session.title)}</div>
              <div className="text-2xl font-extrabold text-slate-900 dark:text-slate-100 mt-1 tabular-nums">
                {ev.scoreSummary(earnedPoints, maxPoints, pct)}
              </div>
              <div className="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5 tabular-nums">
                {ev.gradedCount(gradedCount, session.questions.length)}
              </div>
            </div>
            <div className="flex flex-wrap items-center gap-2">
              {!session.saved ? (
                <button
                  type="button"
                  disabled={gradedCount === 0}
                  onClick={handleSaveResult}
                  className="px-3.5 py-2 rounded bg-emerald-600 hover:bg-emerald-700 disabled:opacity-45 text-white text-xs font-bold cursor-pointer"
                >
                  {ev.saveResult}
                </button>
              ) : (
                <span className="px-3 py-2 rounded bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-900 text-xs font-bold">
                  {ev.saved}
                </span>
              )}
              {wrongIds.length > 0 && (
                <button
                  type="button"
                  onClick={() => {
                    setSession(null);
                    onReviewQuestions(wrongIds);
                  }}
                  className="px-3.5 py-2 rounded bg-blue-700 text-white text-xs font-bold cursor-pointer"
                >
                  {ev.reviewCount(wrongIds.length)}
                </button>
              )}
              <button
                type="button"
                onClick={() => setSession(null)}
                className="px-3.5 py-2 rounded border border-slate-200 dark:border-slate-700 text-xs font-bold text-slate-700 dark:text-slate-300 cursor-pointer"
              >
                {ev.back}
              </button>
            </div>
          </div>

          {/* Chapter Breakdown */}
          <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md divide-y divide-slate-200 dark:divide-slate-800">
            {Object.entries(byChapter).map(([cid, s]) => {
              const ch = chMap[cid];
              return (
                <div key={cid} className="px-4 py-2 flex items-center justify-between text-xs font-bold">
                  <span className="text-slate-800 dark:text-slate-200">{ch ? `${ch.code} · ${pickBi(lang, ch.titleAr, ch.titleEn)}` : cid}</span>
                  <span dir="ltr" className="font-mono text-slate-600 dark:text-slate-400 tabular-nums">{s.earned} / {s.max}</span>
                </div>
              );
            })}
          </div>

          {/* Per-Question Rubric Self-Grading */}
          <div className="space-y-3">
            {session.questions.map((q, idx) => {
              const g = session.grades[q.id];
              const pts = q.points || 2;
              return (
                <div
                  key={q.id}
                  className={`bg-white dark:bg-[#131920] border rounded-md p-4 space-y-3 text-xs min-w-0 overflow-hidden ${
                    g === 'full'
                      ? 'border-emerald-300 dark:border-emerald-900'
                      : g === 'partial'
                        ? 'border-amber-300 dark:border-amber-900'
                        : g === 'wrong'
                          ? 'border-red-300 dark:border-red-900'
                          : 'border-slate-200 dark:border-slate-800'
                  }`}
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-extrabold text-slate-900 dark:text-slate-100">
                      {ev.qRow(idx + 1, q.qLabel, pts)}
                    </span>
                    <div className="inline-flex items-center gap-1.5">
                      {(
                        [
                          ['full', ev.gradeFull(pts), 'bg-emerald-600 text-white border-emerald-600'],
                          ['partial', ev.gradePartial(pts * 0.5), 'bg-amber-600 text-white border-amber-600'],
                          ['wrong', ev.gradeWrong, 'bg-red-600 text-white border-red-600'],
                        ] as const
                      ).map(([val, lbl, activeCls]) => (
                        <button
                          key={val}
                          type="button"
                          onClick={() => setSession((s) => (s ? { ...s, grades: { ...s.grades, [q.id]: val } } : s))}
                          className={`px-2.5 py-1 rounded border font-bold cursor-pointer ${
                            g === val ? activeCls : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
                          }`}
                        >
                          {lbl}
                        </button>
                      ))}
                    </div>
                  </div>

                  <div dir="ltr" className="text-sm text-slate-900 dark:text-slate-100 max-w-full overflow-x-auto">
                    <MathText text={q.stem} dir="ltr" />
                  </div>
                  <FigureLightbox lang={lang} paths={q.stemFigures} altPrefix={q.qLabel} />

                  {savedBoardIds.has(q.id) && (
                    <div className="space-y-2">
                      <button
                        type="button"
                        data-exam-my-work={q.id}
                        onClick={() =>
                          setReviewBoardOpen((prev) => ({ ...prev, [q.id]: !prev[q.id] }))
                        }
                        className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded border text-[11px] font-bold cursor-pointer ${
                          reviewBoardOpen[q.id]
                            ? 'border-blue-700 bg-blue-50 dark:bg-blue-950/40 text-blue-800 dark:text-blue-300'
                            : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-600'
                        }`}
                      >
                        <PenTool className="w-3.5 h-3.5" />
                        <span>{reviewBoardOpen[q.id] ? wb.hideWork : wb.myWork}</span>
                      </button>
                      {reviewBoardOpen[q.id] && (
                        <QuestionWhiteboard
                          questionId={q.id}
                          lang={lang}
                          theme={theme}
                          titleLabel={q.qLabel}
                          defaultHeight={300}
                          onClose={() =>
                            setReviewBoardOpen((prev) => ({ ...prev, [q.id]: false }))
                          }
                        />
                      )}
                    </div>
                  )}

                  <div dir={dir} className="border-t border-slate-200 dark:border-slate-800 pt-2.5 space-y-2 bg-[#FAFAF9] dark:bg-[#0B0F14] rounded p-3 max-w-full overflow-x-auto">
                    {q.solution.formula && <LatexBlock tex={q.solution.formula} displayMode={true} className="text-xs" />}
                    {(isEn && q.solution.stepsEn?.length ? q.solution.stepsEn : q.solution.stepsAr).map((st, sIdx) => (
                      <div key={sIdx} className="text-slate-800 dark:text-slate-200 leading-6">
                        <MathText dir={dir} text={st} />
                      </div>
                    ))}
                    {(isEn && q.solution.rubricEn?.length ? q.solution.rubricEn : q.solution.rubricAr) &&
                      (isEn && q.solution.rubricEn?.length ? q.solution.rubricEn : q.solution.rubricAr)!.length > 0 && (
                        <ul className="space-y-1 pt-1 border-t border-slate-200 dark:border-slate-800 text-[11px] text-slate-600 dark:text-slate-300">
                          {(isEn && q.solution.rubricEn?.length ? q.solution.rubricEn : q.solution.rubricAr)!.map((r, rIdx) => (
                            <li key={rIdx} className="flex items-start gap-1.5">
                              <Check className="w-3.5 h-3.5 shrink-0 text-emerald-600 mt-0.5" />
                              <span><MathText dir={dir} text={r} /></span>
                            </li>
                          ))}
                        </ul>
                      )}
                    <div className="font-bold text-emerald-800 dark:text-emerald-300">
                      <MathText dir={dir} text={pickBi(lang, q.solution.finalAr, q.solution.finalEn)} />
                    </div>
                    {q.solutionFigures && q.solutionFigures.length > 0 && (
                      <FigureLightbox lang={lang} paths={q.solutionFigures} altPrefix={`${q.qLabel} solution`} />
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      );
    }

    return (
      <div className="space-y-4">
        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
          <span className="text-xs font-bold text-slate-800 dark:text-slate-200">{session.title}</span>
          <div className="flex items-center gap-3">
            <span dir="ltr" className="text-xs font-mono font-bold text-blue-700 dark:text-blue-400 tabular-nums">
              {String(mins).padStart(2, '0')}:{String(secs).padStart(2, '0')}
            </span>
            <button
              type="button"
              onClick={() => {
                const duration = Math.max(1, Math.floor((Date.now() - session.startedAtMs) / 1000));
                setElapsedSec(duration);
                setSession({ ...session, submitted: true });
              }}
              className="px-3 py-1.5 rounded bg-blue-700 text-white text-xs font-bold cursor-pointer"
            >
              {ev.submitAndGrade}
            </button>
            <button
              type="button"
              onClick={() => setSession(null)}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 text-xs font-semibold text-slate-600 dark:text-slate-400 cursor-pointer"
            >
              {ev.exit}
            </button>
          </div>
        </div>

        <div className="flex flex-wrap gap-1.5 bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-2.5">
          {session.questions.map((q, idx) => (
            <button
              key={q.id}
              type="button"
              onClick={() => setCurIdx(idx)}
              className={`px-2.5 h-8 rounded text-xs font-bold border cursor-pointer tabular-nums ${
                idx === curIdx
                  ? 'border-blue-700 bg-blue-700 text-white'
                  : 'border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-400'
              }`}
            >
              {idx + 1} · {q.qLabel}
            </button>
          ))}
        </div>

        {curQ && (
          <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-4 sm:p-6 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-bold text-slate-500 dark:text-slate-400">
              <span>{ev.questionHeader(curIdx + 1, session.questions.length, curQ.qLabel)}</span>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  data-wb-toggle={curQ.id}
                  onClick={() => setActiveBoardOpen((v) => !v)}
                  className={`inline-flex items-center gap-1 px-2.5 py-1 rounded border text-[11px] font-bold cursor-pointer ${
                    activeBoardOpen
                      ? 'border-blue-700 bg-blue-50 dark:bg-blue-950/40 text-blue-800 dark:text-blue-300'
                      : 'border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-600'
                  }`}
                >
                  <PenTool className="w-3.5 h-3.5" />
                  <span>{activeBoardOpen ? wb.hideBoard : wb.showBoard}</span>
                  {savedBoardIds.has(curQ.id) && (
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-500" />
                  )}
                </button>
                <span>{ev.pointsHeader(curQ.points)}</span>
              </div>
            </div>
            <div dir="ltr" className="text-[15px] sm:text-base text-slate-900 dark:text-slate-100 leading-relaxed font-medium">
              <MathText text={curQ.stem} dir="ltr" />
            </div>
            <FigureLightbox lang={lang} paths={curQ.stemFigures} altPrefix={curQ.qLabel} />
            {curQ.subparts && curQ.subparts.length > 0 && (
              <div dir="ltr" className="space-y-1.5 pt-2 border-t border-slate-200 dark:border-slate-800">
                {curQ.subparts.map((sp, sIdx) => (
                  <div key={sIdx} className="flex items-start gap-2 text-sm text-slate-800 dark:text-slate-200">
                    <span className="font-mono font-bold text-blue-700 dark:text-blue-400 shrink-0">{sp.label}</span>
                    <span>
                      <MathText text={sp.text} dir="ltr" />
                      {sp.points ? <span className="ms-2 text-xs font-mono text-slate-500">({sp.points} pts)</span> : null}
                    </span>
                  </div>
                ))}
              </div>
            )}
            {activeBoardOpen && (
              <QuestionWhiteboard
                questionId={curQ.id}
                lang={lang}
                theme={theme}
                titleLabel={`${curQ.term} · ${curQ.qLabel}`}
                promptPreview={
                  <div dir="ltr" className="space-y-1.5">
                    <MathText text={curQ.stem} dir="ltr" />
                    <FigureLightbox lang={lang} paths={curQ.stemFigures} altPrefix={curQ.qLabel} />
                    {curQ.subparts && curQ.subparts.length > 0 && (
                      <div className="space-y-1 pt-1 border-t border-slate-200 dark:border-slate-800">
                        {curQ.subparts.map((sp, sIdx) => (
                          <div key={sIdx} className="flex items-start gap-1.5 text-[11px]">
                            <span className="font-mono font-bold text-blue-700 dark:text-blue-400 shrink-0">{sp.label}</span>
                            <MathText text={sp.text} dir="ltr" />
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                }
                defaultHeight={320}
                onClose={() => setActiveBoardOpen(false)}
              />
            )}
            <p className="text-[11px] text-slate-500 dark:text-slate-400 pt-2 border-t border-slate-100 dark:border-slate-800">
              {ev.paperHint}
            </p>
            <div className="flex items-center justify-between pt-1">
              <button
                type="button"
                disabled={curIdx === 0}
                onClick={() => setCurIdx((i) => Math.max(0, i - 1))}
                className="px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 text-xs font-bold disabled:opacity-40 cursor-pointer"
              >
                {ev.prev}
              </button>
              <button
                type="button"
                disabled={curIdx >= session.questions.length - 1}
                onClick={() => setCurIdx((i) => Math.min(session.questions.length - 1, i + 1))}
                className="px-3 py-1.5 rounded bg-blue-700 text-white text-xs font-bold disabled:opacity-40 cursor-pointer"
              >
                {ev.next}
              </button>
            </div>
          </div>
        )}
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="inline-flex rounded border border-slate-200 dark:border-slate-800 bg-white dark:bg-[#131920] p-0.5">
        <button
          type="button"
          onClick={() => setSubTab('past')}
          className={`px-3.5 py-1.5 rounded text-xs font-bold cursor-pointer ${
            subTab === 'past' ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-400'
          }`}
        >
          {ev.tabPast}
        </button>
        <button
          type="button"
          onClick={() => setSubTab('mock')}
          className={`px-3.5 py-1.5 rounded text-xs font-bold cursor-pointer ${
            subTab === 'mock' ? 'bg-blue-700 text-white' : 'text-slate-600 dark:text-slate-400'
          }`}
        >
          {ev.tabMock}
        </button>
      </div>

      {subTab === 'past' ? (
        <div className="space-y-3">
          <div className="flex flex-wrap items-center gap-1.5">
            {(
              [
                ['all', ev.allPast(pastExamsAll.length)],
                ['final', ev.finalPast(dataset.meta.totalFinalExams)],
                ['mid2', ev.mid2Past(dataset.meta.totalMid2Exams)],
                ['mid1', ev.mid1Past(dataset.meta.totalMid1Exams)],
              ] as Array<[ScopeFilter, string]>
            ).map(([val, lbl]) => (
              <button
                key={val}
                type="button"
                onClick={() => setPastTypeFilter(val)}
                className={`px-2.5 py-1 rounded text-xs font-bold border cursor-pointer ${
                  pastTypeFilter === val
                    ? 'bg-blue-700 text-white border-blue-700'
                    : 'border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-slate-700 dark:text-slate-300'
                }`}
              >
                {lbl}
              </button>
            ))}
          </div>

          <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md divide-y divide-slate-200 dark:divide-slate-800">
            {visiblePastExams.map((ex) => (
              <div key={ex.id} className="px-4 py-3 flex items-center justify-between gap-3">
                <div>
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="text-sm font-bold text-slate-900 dark:text-slate-100">{pickBi(lang, ex.titleAr, ex.titleEn)}</span>
                    {ex.isRecent && (
                      <span className="px-1.5 py-0.5 rounded text-[10px] font-bold bg-rose-50 dark:bg-rose-950/40 text-rose-700 dark:text-rose-300 border border-rose-200 dark:border-rose-900">
                        {ev.recent}
                      </span>
                    )}
                    {!ex.isCompletePaper && (
                      <span className="px-1.5 py-0.5 rounded text-[10px] font-bold bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 border border-amber-200 dark:border-amber-800">
                        {ev.partial}
                      </span>
                    )}
                  </div>
                  <div className="text-xs text-slate-500 dark:text-slate-400 tabular-nums mt-0.5">
                    {ev.metaRow(ex.questionCount, ex.totalPoints)}
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => startPastExam(ex.id)}
                  className="px-3.5 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-xs font-bold cursor-pointer"
                >
                  {ev.start}
                </button>
              </div>
            ))}
          </div>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
          {dataset.scopes.map((sc) => (
            <div key={sc.id} className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-4 flex flex-col justify-between gap-4">
              <div>
                <div className="text-base font-extrabold text-slate-900 dark:text-slate-100">{pickBi(lang, sc.titleAr, sc.titleEn)}</div>
                <div className="text-xs text-slate-500 dark:text-slate-400 mt-1 tabular-nums">
                  {ev.mockMeta(sc.mockCount, sc.durationMin)}
                </div>
              </div>
              <button
                type="button"
                onClick={() => startMockExam(sc.id)}
                className="w-full py-2 rounded bg-blue-700 hover:bg-blue-800 text-white text-xs font-bold cursor-pointer"
              >
                {ev.start}
              </button>
            </div>
          ))}
        </div>
      )}

      {examHistory.length > 0 && (
        <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
          <div className="px-4 py-2.5 border-b border-slate-200 dark:border-slate-800 text-xs font-extrabold text-slate-900 dark:text-slate-100">
            {ev.historyTitle(examHistory.length)}
          </div>
          <div className="divide-y divide-slate-200 dark:divide-slate-800">
            {examHistory.slice(0, 8).map((h) => (
              <div key={h.id} className="px-4 py-2 flex items-center justify-between gap-2 text-xs">
                <span className="font-bold text-slate-800 dark:text-slate-200">{h.title}</span>
                <div dir="ltr" className="font-mono font-bold text-slate-600 dark:text-slate-300 tabular-nums">
                  {h.earnedPoints}/{h.maxPoints} ({Math.round((h.earnedPoints / Math.max(1, h.maxPoints)) * 100)}%)
                </div>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  );
};
