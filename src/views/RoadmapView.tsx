import React, { useMemo, useState } from 'react';
import { ChevronDown, Minus, Plus } from 'lucide-react';
import { fmtCompletenessNote, fmtDaysLeft, fmtExcludedSections, getText, pickBi, pickSecondary } from '../i18n';
import { todayLocalIso } from '../store/useProgress';
import { getTodayPlanDay } from '../utils/planGenerator';
import type {
  DashboardTargetMode,
  ExamKind,
  Lang,
  Math151Dataset,
  ProgressState,
  RecencyFilter,
  ScopeFilter,
  ScopeId,
} from '../types';

export interface OpenPracticeOptions {
  examType?: ScopeFilter;
  recency?: RecencyFilter;
  focusIds?: string[];
  openFoundation?: boolean;
}

interface RoadmapViewProps {
  lang: Lang;
  dataset: Math151Dataset;
  progress: ProgressState;
  onOpenGoalModal: () => void;
  onOpenPlanTab: () => void;
  onTogglePlanDaySkill: (dayIndex: number, skillId: string) => void;
  onGenerateQuickPlan: () => void;
  onSetDashboardTarget: (mode: DashboardTargetMode, lastExamType?: ScopeId, lastCount?: number) => void;
  onOpenLesson: (skillId: string) => void;
  onOpenChapterLesson: (chapterId: string) => void;
  onOpenSkill: (skillId: string, opts?: OpenPracticeOptions) => void;
  onOpenChapter: (chapterId: string, opts?: OpenPracticeOptions) => void;
  onResumeLast: () => void;
  onOpenReviewQueue: () => void;
  onOpenHardQueue: () => void;
  onOpenBookmarkedQueue: () => void;
}

const TARGET_MODE_IDS: DashboardTargetMode[] = ['all', 'mid1', 'mid2', 'final', 'exercise', 'last_x'];

type TierFilter = 'all' | 1 | 2 | 3 | 4 | 0;

function tierBadgeClass(tier: number): string {
  if (tier === 1) return 'bg-rose-50 text-rose-800 border-rose-200 dark:bg-rose-950/40 dark:text-rose-300 dark:border-rose-900';
  if (tier === 2) return 'bg-amber-50 text-amber-800 border-amber-200 dark:bg-amber-950/40 dark:text-amber-300 dark:border-amber-900';
  if (tier === 3) return 'bg-blue-50 text-blue-800 border-blue-200 dark:bg-blue-950/40 dark:text-blue-300 dark:border-blue-900';
  if (tier === 4) return 'bg-slate-100 text-slate-700 border-slate-200 dark:bg-slate-800 dark:text-slate-300 dark:border-slate-700';
  return 'bg-slate-50 text-slate-500 border-slate-200 dark:bg-slate-900 dark:text-slate-400 dark:border-slate-800';
}

function tierLabel(tier: number, practiceLabel: string): string {
  if (tier >= 1 && tier <= 4) return `T${tier}`;
  return practiceLabel;
}

function computeDaysLeft(examDate?: string): number | null {
  if (!examDate) return null;
  const target = new Date(`${examDate}T00:00:00`);
  if (Number.isNaN(target.getTime())) return null;
  const now = new Date(`${todayLocalIso()}T00:00:00`);
  return Math.ceil((target.getTime() - now.getTime()) / (1000 * 60 * 60 * 24));
}

function isExerciseKind(t: ExamKind): boolean {
  return t === 'exercise' || t === 'hw';
}

export const RoadmapView: React.FC<RoadmapViewProps> = ({
  lang,
  dataset,
  progress,
  onOpenGoalModal,
  onOpenPlanTab,
  onTogglePlanDaySkill,
  onGenerateQuickPlan,
  onSetDashboardTarget,
  onOpenLesson,
  onOpenChapterLesson,
  onOpenSkill,
  onOpenChapter,
  onResumeLast,
  onOpenReviewQueue,
  onOpenHardQueue,
  onOpenBookmarkedQueue,
}) => {
  const t = getText(lang);
  const rv = t.roadmap;
  const targetMode: DashboardTargetMode = progress.dashboardTargetMode ?? 'all';
  const lastExamType: ScopeId = progress.dashboardLastExamType ?? 'final';

  const examsOfLastType = useMemo(
    () => dataset.exams.filter((e) => e.examType === lastExamType),
    [dataset.exams, lastExamType]
  );
  const maxLastExams = Math.max(1, examsOfLastType.length);
  const lastX = Math.max(1, Math.min(maxLastExams, progress.dashboardLastCount ?? 5));

  const [tierFilter, setTierFilter] = useState<TierFilter>('all');
  const [scopeFilter, setScopeFilter] = useState<ScopeFilter>('all');
  const [chapterFilter, setChapterFilter] = useState<string>('all');
  const [syllabusOnly, setSyllabusOnly] = useState<boolean>(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [showTransparency, setShowTransparency] = useState(false);
  const [expandedChapterId, setExpandedChapterId] = useState<string | null>(null);

  const profile = progress.profile;
  const todaySolved = progress.dailyActivity?.[todayLocalIso()] ?? 0;
  const dailyGoal = profile?.dailyGoal ?? 8;
  const dailyPct = Math.min(100, Math.round((todaySolved / Math.max(1, dailyGoal)) * 100));
  const daysLeft = computeDaysLeft(profile?.examDate);
  const foundationReadMap = progress.foundationRead ?? {};
  const includedSkills = useMemo(() => dataset.skills.filter((s) => s.includedInFinal !== false), [dataset.skills]);
  const includedReadCount = useMemo(
    () => includedSkills.filter((s) => foundationReadMap[s.id]).length,
    [includedSkills, foundationReadMap]
  );
  const skillMap = useMemo(() => Object.fromEntries(dataset.skills.map((s) => [s.id, s])), [dataset.skills]);
  const skillsByChapter = useMemo(() => {
    const map: Record<string, typeof dataset.skills> = {};
    for (const sk of dataset.skills) {
      if (!map[sk.chapterId]) map[sk.chapterId] = [];
      map[sk.chapterId].push(sk);
    }
    return map;
  }, [dataset.skills]);

  const readSkillsCount = useMemo(
    () => dataset.skills.filter((s) => foundationReadMap[s.id]).length,
    [dataset.skills, foundationReadMap]
  );
  const autoPlan = progress.studyPlan?.autoPlan ?? null;
  const todayPlanDay = useMemo(() => getTodayPlanDay(autoPlan), [autoPlan]);

  const stats = useMemo(() => {
    const selectedLastExams = targetMode === 'last_x' ? examsOfLastType.slice(0, lastX) : [];
    const selectedLastIds = new Set(selectedLastExams.map((e) => e.id));

    const targetQSet = new Set<string>();
    const targetExamsSet = new Set<string>();

    for (const q of dataset.questions) {
      let include = false;
      if (targetMode === 'all') include = true;
      else if (targetMode === 'mid1' || targetMode === 'mid2' || targetMode === 'final') include = q.examType === targetMode;
      else if (targetMode === 'exercise') include = isExerciseKind(q.examType);
      else include = selectedLastIds.has(q.examId);
      if (include) {
        targetQSet.add(q.id);
        targetExamsSet.add(q.examId);
      }
    }

    const rangeLabel =
      selectedLastExams.length > 1
        ? `${selectedLastExams[selectedLastExams.length - 1].term} — ${selectedLastExams[0].term}`
        : selectedLastExams[0]?.term ?? '';

    let mastered = 0;
    let review = 0;
    let hard = 0;
    let globalReview = 0;
    let globalHard = 0;
    let globalBookmarked = 0;

    const byType = { mid1: 0, mid2: 0, final: 0, exercise: 0 };
    const byChapterMastered: Record<string, number> = {};
    const byChapterTotal: Record<string, number> = {};
    const bySkillMastered: Record<string, number> = {};
    const bySkillTotal: Record<string, number> = {};

    for (const q of dataset.questions) {
      const r = progress.ratings[q.id];
      if (r?.status === 'review') globalReview++;
      if (r?.status === 'hard') globalHard++;
      if (progress.bookmarks[q.id]) globalBookmarked++;

      if (!targetQSet.has(q.id)) continue;

      if (q.examType === 'mid1') byType.mid1++;
      else if (q.examType === 'mid2') byType.mid2++;
      else if (q.examType === 'final') byType.final++;
      else byType.exercise++;

      byChapterTotal[q.chapterId] = (byChapterTotal[q.chapterId] ?? 0) + 1;
      bySkillTotal[q.skillId] = (bySkillTotal[q.skillId] ?? 0) + 1;

      if (r?.status === 'mastered') {
        mastered++;
        byChapterMastered[q.chapterId] = (byChapterMastered[q.chapterId] ?? 0) + 1;
        bySkillMastered[q.skillId] = (bySkillMastered[q.skillId] ?? 0) + 1;
      } else if (r?.status === 'review') {
        review++;
      } else if (r?.status === 'hard') {
        hard++;
      }
    }

    const total = targetQSet.size;
    const masteryPct = total > 0 ? Math.round((mastered / total) * 100) : 0;

    const rankedSkills = [...dataset.skills].sort(
      (a, b) => (a.finalRank ?? 999) - (b.finalRank ?? 999) || b.allCount - a.allCount
    );
    const recommendedSkill =
      rankedSkills.find((s) => (bySkillMastered[s.id] ?? 0) < (bySkillTotal[s.id] ?? 0)) ?? rankedSkills[0];

    const practiceExamType: ScopeFilter =
      targetMode === 'mid1' || targetMode === 'mid2' || targetMode === 'final' || targetMode === 'exercise'
        ? targetMode
        : targetMode === 'last_x'
          ? lastExamType
          : 'all';

    return {
      total,
      mastered,
      review,
      hard,
      masteryPct,
      globalReview,
      globalHard,
      globalBookmarked,
      examsCount: targetExamsSet.size,
      skillsCovered: Object.keys(bySkillTotal).length,
      byType,
      byChapterMastered,
      byChapterTotal,
      bySkillMastered,
      bySkillTotal,
      recommendedSkill,
      rangeLabel,
      targetFocusIds: targetMode === 'last_x' ? Array.from(targetQSet) : undefined,
      practiceExamType,
    };
  }, [dataset.questions, dataset.skills, examsOfLastType, lastExamType, lastX, progress.bookmarks, progress.ratings, targetMode]);

  const tierSummary = useMemo(() => {
    const counts: Record<number, number> = { 1: 0, 2: 0, 3: 0, 4: 0, 0: 0 };
    for (const sk of dataset.skills) counts[sk.finalTier] = (counts[sk.finalTier] ?? 0) + 1;
    return counts;
  }, [dataset.skills]);

  const filteredSkills = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return [...dataset.skills]
      .filter((sk) => {
        if (syllabusOnly && sk.includedInFinal === false) return false;
        if (tierFilter !== 'all' && sk.finalTier !== tierFilter) return false;
        if (scopeFilter !== 'all' && scopeFilter !== 'exercise' && sk.scope !== scopeFilter) return false;
        if (chapterFilter !== 'all' && sk.chapterId !== chapterFilter) return false;
        if (q) {
          return (
            sk.id.toLowerCase().includes(q) ||
            sk.section.toLowerCase().includes(q) ||
            sk.titleAr.toLowerCase().includes(q) ||
            sk.titleEn.toLowerCase().includes(q)
          );
        }
        return true;
      })
      .sort(
        (a, b) =>
          (a.finalRank ?? 999) - (b.finalRank ?? 999) ||
          b.allCount - a.allCount ||
          a.id.localeCompare(b.id)
      );
  }, [chapterFilter, dataset.skills, scopeFilter, searchQuery, syllabusOnly, tierFilter]);

  const visibleChapters = useMemo(() => {
    if (targetMode === 'mid1') return dataset.chapters.filter((ch) => ch.scope === 'mid1');
    if (targetMode === 'mid2') return dataset.chapters.filter((ch) => ch.scope === 'mid2');
    return dataset.chapters;
  }, [dataset.chapters, targetMode]);

  const openOpts: OpenPracticeOptions = {
    examType: stats.practiceExamType,
    focusIds: stats.targetFocusIds,
  };

  return (
    <div className="space-y-5">
      {/* Personal Learner Goal Strip */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3 flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2 text-xs">
          <span className="text-sm font-extrabold text-slate-900 dark:text-slate-100">
            {profile?.name ? rv.welcomeName(profile.name) : rv.welcomeFallback}
          </span>
          <span className="px-2 py-0.5 rounded bg-blue-50 dark:bg-blue-950/40 text-blue-800 dark:text-blue-300 border border-blue-200 dark:border-blue-900 font-bold">
            {rv.goalPrefix} {t.goals[profile?.goalTarget ?? 'final']}
          </span>
          {daysLeft !== null && (
            <span className="px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 font-bold tabular-nums">
              {fmtDaysLeft(lang, daysLeft)}
            </span>
          )}
          <span className="px-2 py-0.5 rounded bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-900 font-bold tabular-nums">
            {rv.lessonsCount(includedReadCount, includedSkills.length)}
          </span>
          <span className="px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 font-bold tabular-nums hidden sm:inline">
            {rv.workedExamplesCount(dataset.meta.totalWorkedExamples)}
          </span>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <div className="flex items-center gap-2 text-xs">
            <span className="font-bold text-slate-600 dark:text-slate-400">{rv.today}</span>
            <div className="w-20 h-1.5 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
              <div
                className={`h-full ${dailyPct >= 100 ? 'bg-emerald-600' : 'bg-blue-700 dark:bg-blue-500'}`}
                style={{ width: `${dailyPct}%` }}
              />
            </div>
            <span dir="ltr" className="font-mono font-bold text-slate-800 dark:text-slate-200 tabular-nums">
              {todaySolved}/{dailyGoal}
            </span>
          </div>

          <button
            type="button"
            onClick={onOpenGoalModal}
            className="px-2.5 py-1 rounded border border-slate-200 dark:border-slate-700 text-xs font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
          >
            {profile?.name ? rv.editGoal : rv.setGoal}
          </button>
        </div>
      </section>

      {/* Today's Checklist Strip */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3 space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
          <div className="flex items-center gap-2">
            <span className="font-extrabold text-slate-900 dark:text-slate-100">{rv.todayTasks}</span>
            {todayPlanDay && (
              <span dir={lang === 'en' ? 'ltr' : 'rtl'} className="px-1.5 py-0.5 rounded bg-slate-100 dark:bg-slate-800 font-mono text-[11px] font-bold text-slate-600 dark:text-slate-300 tabular-nums">
                {rv.todayProgress(todayPlanDay.completedSkillIds.length, todayPlanDay.skillIds.length, todayPlanDay.dayIndex)}
              </span>
            )}
          </div>
          {todayPlanDay ? (
            <button
              type="button"
              onClick={onOpenPlanTab}
              className="text-[11px] font-bold text-blue-700 dark:text-blue-400 hover:underline cursor-pointer"
            >
              {rv.fullPlan(autoPlan?.days.length ?? 0)}
            </button>
          ) : (
            <button
              type="button"
              onClick={onGenerateQuickPlan}
              className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
            >
              {rv.generatePlan}
            </button>
          )}
        </div>

        {todayPlanDay && (
          <div className="flex flex-wrap gap-2">
            {todayPlanDay.skillIds.map((sid) => {
              const sk = skillMap[sid];
              if (!sk) return null;
              const done = todayPlanDay.completedSkillIds.includes(sid);
              return (
                <div
                  key={sid}
                  className={`inline-flex items-center gap-2 px-2.5 py-1.5 rounded border text-xs ${
                    done
                      ? 'border-emerald-200 dark:border-emerald-900 bg-emerald-50/60 dark:bg-emerald-950/25'
                      : 'border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14]'
                  }`}
                >
                  <label className="inline-flex items-center gap-1.5 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={done}
                      onChange={() => onTogglePlanDaySkill(todayPlanDay.dayIndex, sid)}
                      className="accent-blue-700 cursor-pointer"
                    />
                    <span dir="ltr" className="font-mono font-bold text-blue-700 dark:text-blue-400">
                      {sk.id}
                    </span>
                    <span className={`font-bold max-w-[160px] truncate ${done ? 'line-through text-slate-400' : 'text-slate-900 dark:text-slate-100'}`}>
                      {pickBi(lang, sk.titleAr, sk.titleEn)}
                    </span>
                  </label>
                  <button
                    type="button"
                    onClick={() => onOpenLesson(sk.id)}
                    className="px-2 py-0.5 rounded bg-blue-700 text-white text-[10px] font-bold cursor-pointer"
                  >
                    {rv.studyShort}
                  </button>
                  <button
                    type="button"
                    onClick={() => onOpenSkill(sk.id)}
                    className="px-1.5 py-0.5 rounded border border-slate-200 dark:border-slate-700 text-[10px] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                  >
                    {rv.problemsShort}
                  </button>
                </div>
              );
            })}
          </div>
        )}
      </section>

      {/* Target Scope Bar */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-3 space-y-2.5">
        <div className="flex flex-wrap items-center justify-between gap-2.5">
          <div className="flex flex-wrap items-center gap-2">
            <div className="inline-flex flex-wrap rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] p-0.5">
              {TARGET_MODE_IDS.map((id) => (
                <button
                  key={id}
                  type="button"
                  data-dashboard-target={id}
                  onClick={() => onSetDashboardTarget(id)}
                  className={`px-2.5 py-1.5 rounded text-xs font-bold transition-colors cursor-pointer ${
                    targetMode === id
                      ? 'bg-blue-700 text-white'
                      : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200'
                  }`}
                >
                  {t.targetModes[id]}
                </button>
              ))}
            </div>

            <span className="px-2 py-1 rounded text-xs font-bold bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-200 tabular-nums">
              {rv.problemsCount(stats.total)}
            </span>

            {targetMode === 'last_x' && stats.rangeLabel && (
              <span dir="ltr" className="px-2 py-1 rounded text-[11px] font-mono font-bold bg-rose-50 dark:bg-rose-950/40 text-rose-800 dark:text-rose-300 border border-rose-200 dark:border-rose-900">
                {stats.rangeLabel}
              </span>
            )}
          </div>

          <div className="flex flex-wrap items-center gap-1.5">
            <button
              type="button"
              onClick={onResumeLast}
              className="px-3 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-xs font-bold cursor-pointer"
            >
              {progress.lastQuestionId ? rv.resume : rv.startNow}
            </button>
            {stats.recommendedSkill && (
              <button
                type="button"
                onClick={() => onOpenSkill(stats.recommendedSkill.id, openOpts)}
                className="px-3 py-1.5 rounded border border-rose-300 dark:border-rose-900 bg-rose-50 dark:bg-rose-950/35 text-rose-800 dark:text-rose-300 hover:border-rose-500 text-xs font-bold cursor-pointer"
              >
                {rv.priority(stats.recommendedSkill.id)}
              </button>
            )}
            <button
              type="button"
              onClick={onOpenReviewQueue}
              disabled={stats.globalReview === 0}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-amber-800 dark:text-amber-300 disabled:opacity-45 hover:border-amber-500 cursor-pointer tabular-nums"
            >
              {rv.reviewCount(stats.globalReview)}
            </button>
            <button
              type="button"
              onClick={onOpenHardQueue}
              disabled={stats.globalHard === 0}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-red-700 dark:text-red-400 disabled:opacity-45 hover:border-red-500 cursor-pointer tabular-nums"
            >
              {rv.hardCount(stats.globalHard)}
            </button>
            <button
              type="button"
              onClick={onOpenBookmarkedQueue}
              disabled={stats.globalBookmarked === 0}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-slate-700 dark:text-slate-300 disabled:opacity-45 hover:border-blue-700 cursor-pointer tabular-nums"
            >
              {rv.savedCount(stats.globalBookmarked)}
            </button>
          </div>
        </div>

        {targetMode === 'last_x' && (
          <div className="flex flex-wrap items-center gap-2 pt-2 border-t border-slate-200 dark:border-slate-800">
            <div className="inline-flex rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] p-0.5">
              {(['final', 'mid2', 'mid1'] as ScopeId[]).map((et) => (
                <button
                  key={et}
                  type="button"
                  onClick={() => onSetDashboardTarget('last_x', et, lastX)}
                  className={`px-2.5 py-1 rounded text-[11px] font-bold cursor-pointer ${
                    lastExamType === et
                      ? 'bg-slate-800 dark:bg-slate-200 text-white dark:text-slate-900'
                      : 'text-slate-600 dark:text-slate-400'
                  }`}
                >
                  {t.scopes[et]}
                </button>
              ))}
            </div>
            <div className="inline-flex items-center rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14]">
              <button
                type="button"
                aria-label={rv.decAria}
                onClick={() => onSetDashboardTarget('last_x', lastExamType, Math.max(1, lastX - 1))}
                className="p-1 text-slate-600 dark:text-slate-300 cursor-pointer"
              >
                <Minus className="w-3.5 h-3.5" />
              </button>
              <input
                type="number"
                min={1}
                max={maxLastExams}
                value={lastX}
                onChange={(e) => {
                  const val = parseInt(e.target.value, 10);
                  if (!Number.isNaN(val)) onSetDashboardTarget('last_x', lastExamType, Math.max(1, Math.min(maxLastExams, val)));
                }}
                className="w-10 bg-transparent text-center font-mono text-xs font-bold text-slate-900 dark:text-slate-100 focus:outline-none"
              />
              <button
                type="button"
                aria-label={rv.incAria}
                onClick={() => onSetDashboardTarget('last_x', lastExamType, Math.min(maxLastExams, lastX + 1))}
                className="p-1 text-slate-600 dark:text-slate-300 cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        )}
      </section>

      {/* 4-Card Telemetry Strip */}
      <section className="grid grid-cols-2 lg:grid-cols-4 gap-3">
        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3">
          <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400">{rv.mastery}</div>
          <div className="flex items-baseline justify-between mt-1">
            <span className="text-lg font-extrabold text-slate-900 dark:text-slate-100 tabular-nums">{stats.masteryPct}%</span>
            <span dir="ltr" className="text-xs font-mono text-slate-500 dark:text-slate-400 tabular-nums">
              {stats.mastered}/{stats.total}
            </span>
          </div>
          <div className="mt-2 h-1.5 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
            <div className="h-full bg-emerald-600" style={{ width: `${stats.masteryPct}%` }} />
          </div>
        </div>

        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3">
          <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400">{rv.reviewAndHard}</div>
          <div className="mt-1.5 flex flex-wrap items-center gap-1.5 text-xs font-bold tabular-nums">
            <span className="px-2 py-0.5 rounded bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300">
              {rv.reviewVal(stats.review)}
            </span>
            <span className="px-2 py-0.5 rounded bg-red-50 dark:bg-red-950/40 text-red-700 dark:text-red-400">
              {rv.hardVal(stats.hard)}
            </span>
          </div>
        </div>

        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3">
          <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400">{rv.distTitle}</div>
          <div className="mt-1.5 flex flex-wrap items-center gap-1 text-[11px] font-bold tabular-nums">
            <span className="px-1.5 py-0.5 rounded bg-rose-50 dark:bg-rose-950/40 text-rose-800 dark:text-rose-300">{rv.distFinal(stats.byType.final)}</span>
            <span className="px-1.5 py-0.5 rounded bg-sky-50 dark:bg-sky-950/40 text-sky-800 dark:text-sky-300">{rv.distMid2(stats.byType.mid2)}</span>
            <span className="px-1.5 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300">{rv.distMid1(stats.byType.mid1)}</span>
            <span className="px-1.5 py-0.5 rounded bg-indigo-50 dark:bg-indigo-950/40 text-indigo-800 dark:text-indigo-300">{rv.distEx(stats.byType.exercise)}</span>
          </div>
        </div>

        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3">
          <div className="flex items-center justify-between gap-1">
            <span className="text-[11px] font-medium text-slate-500 dark:text-slate-400">{rv.coverage}</span>
            <button
              type="button"
              onClick={() => setShowTransparency((v) => !v)}
              className="text-[10px] font-bold text-blue-700 dark:text-blue-400 hover:underline cursor-pointer"
            >
              {rv.transparency}
            </button>
          </div>
          <div className="mt-1 flex items-baseline justify-between">
            <span className="text-lg font-extrabold text-slate-900 dark:text-slate-100 tabular-nums">{rv.sourcesCount(stats.examsCount)}</span>
            <span className="text-xs font-mono text-slate-500 dark:text-slate-400 tabular-nums">{rv.skillsCount(stats.skillsCovered)}</span>
          </div>
        </div>
      </section>

      {/* Collapsible Transparency Table */}
      {showTransparency && (
        <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
          <div className="px-4 py-2.5 border-b border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex flex-wrap items-center justify-between gap-2 text-xs">
            <span className="font-extrabold text-slate-900 dark:text-slate-100">
              {rv.archiveTitle(dataset.meta.completePapersCount, dataset.meta.partialCollectionsCount)}
            </span>
            <span className="font-mono text-[11px] text-slate-500 dark:text-slate-400 tabular-nums">
              {rv.archiveMeta(dataset.meta.totalQuestions, dataset.meta.totalFigures, dataset.meta.katexChecked)}
            </span>
          </div>
          <div className="max-h-60 overflow-auto">
            <table className="w-full text-xs border-collapse">
              <thead className="bg-[#FAFAF9] dark:bg-[#0B0F14] border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400">
                <tr>
                  <th className="px-3 py-1.5 text-start">{rv.colSource}</th>
                  <th className="px-2 py-1.5 text-center">{rv.colQuestions}</th>
                  <th className="px-2 py-1.5 text-center">{rv.colPoints}</th>
                  <th className="px-3 py-1.5 text-start">{rv.colStatus}</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
                {dataset.exams.map((ex) => (
                  <tr key={ex.id}>
                    <td className="px-3 py-1.5 font-bold text-slate-800 dark:text-slate-200 whitespace-nowrap">{pickBi(lang, ex.titleAr, ex.titleEn)}</td>
                    <td className="px-2 py-1.5 text-center font-mono tabular-nums">{ex.questionCount}</td>
                    <td className="px-2 py-1.5 text-center font-mono tabular-nums">{ex.totalPoints}</td>
                    <td className="px-3 py-1.5 text-slate-600 dark:text-slate-400">
                      {ex.isCompletePaper ? (
                        <span className="text-emerald-700 dark:text-emerald-400 font-bold">{rv.complete}</span>
                      ) : (
                        fmtCompletenessNote(lang, ex)
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}

      {/* 6-Chapter Collapsible Roadmap Table */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
        <div className="px-4 py-3 border-b border-slate-200 dark:border-slate-800">
          <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100">{rv.chaptersTitle(visibleChapters.length)}</h2>
        </div>
        <div className="divide-y divide-slate-200 dark:divide-slate-800">
          {visibleChapters.map((ch) => {
            const m = stats.byChapterMastered[ch.id] ?? 0;
            const tot = stats.byChapterTotal[ch.id] ?? ch.questionCount;
            const pct = tot > 0 ? Math.round((m / tot) * 100) : 0;
            const open = expandedChapterId === ch.id;
            const chSkills = skillsByChapter[ch.id] ?? [];

            return (
              <div key={ch.id}>
                <div className="px-4 py-3 flex flex-wrap items-center justify-between gap-3 hover:bg-slate-50/70 dark:hover:bg-slate-800/30">
                  <button
                    type="button"
                    onClick={() => setExpandedChapterId(open ? null : ch.id)}
                    className="flex items-center gap-2.5 min-w-0 flex-1 text-start cursor-pointer"
                  >
                    <ChevronDown className={`w-4 h-4 text-slate-400 shrink-0 transition-transform ${open ? 'rotate-180' : ''}`} />
                    <span dir="ltr" className="font-mono text-xs font-extrabold text-blue-700 dark:text-blue-400 shrink-0">
                      {ch.code}
                    </span>
                    <div className="min-w-0">
                      <div className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-slate-100 truncate">
                        {pickBi(lang, ch.titleAr, ch.titleEn)}
                      </div>
                      <div dir="ltr" className="text-[11px] text-slate-500 dark:text-slate-400 truncate text-start">
                        {pickSecondary(lang, ch.titleAr, ch.titleEn) ? (
                          <>{pickSecondary(lang, ch.titleAr, ch.titleEn)} · </>
                        ) : null}
                        <span className="font-mono text-emerald-700 dark:text-emerald-400">
                          {pickBi(lang, ch.includedSections || ch.sections, ch.includedSectionsEn || ch.sections)}
                        </span>
                      </div>
                      {ch.excludedSectionsAr && (
                        <div className="text-[10px] text-amber-800 dark:text-amber-300 truncate mt-0.5">
                          {fmtExcludedSections(lang, ch)}
                        </div>
                      )}
                    </div>
                  </button>

                  <div className="flex items-center gap-2 shrink-0 text-xs">
                    <div className="hidden sm:flex items-center gap-2 w-24">
                      <div className="flex-1 h-1.5 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
                        <div className="h-full bg-emerald-600" style={{ width: `${pct}%` }} />
                      </div>
                      <span dir="ltr" className="font-mono text-[11px] font-bold text-slate-600 dark:text-slate-400 tabular-nums w-9 text-end">
                        {m}/{tot}
                      </span>
                    </div>
                    <button
                      type="button"
                      onClick={() => onOpenChapterLesson(ch.id)}
                      className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
                    >
                      {rv.studyLesson}
                    </button>
                    <button
                      type="button"
                      onClick={() => onOpenChapter(ch.id, openOpts)}
                      className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                    >
                      {rv.problemsBtn(tot)}
                    </button>
                  </div>
                </div>

                {open && (
                  <div className="px-4 pb-3 pt-1 bg-[#FAFAF9] dark:bg-[#0B0F14] border-t border-slate-200/70 dark:border-slate-800/80 grid grid-cols-1 md:grid-cols-2 gap-2">
                    {chSkills.map((sk) => {
                      const sm = stats.bySkillMastered[sk.id] ?? 0;
                      const st = stats.bySkillTotal[sk.id] ?? sk.allCount;
                      const exCnt = sk.lesson?.workedExamples.length ?? 0;
                      return (
                        <div
                          key={sk.id}
                          className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded px-3 py-2 flex items-center justify-between gap-2 text-xs"
                        >
                          <div className="min-w-0">
                            <div className="flex flex-wrap items-center gap-1.5">
                              <span dir="ltr" className="font-mono font-bold text-blue-700 dark:text-blue-400">{sk.id}</span>
                              {sk.includedInFinal ? (
                                <span className={`px-1 py-0.5 rounded border text-[10px] font-bold ${tierBadgeClass(sk.finalTier)}`}>
                                  {tierLabel(sk.finalTier, rv.tierPracticeLabel)}
                                </span>
                              ) : (
                                <span className="px-1 py-0.5 rounded border border-amber-300 dark:border-amber-800 bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 text-[10px] font-bold">
                                  {rv.excluded461}
                                </span>
                              )}
                              <span className="text-[10px] text-slate-400">{rv.examplesShort(exCnt)}</span>
                            </div>
                            <div className="font-bold text-slate-800 dark:text-slate-200 truncate mt-0.5">{pickBi(lang, sk.titleAr, sk.titleEn)}</div>
                          </div>
                          <div className="flex items-center gap-1.5 shrink-0">
                            <button
                              type="button"
                              onClick={() => onOpenLesson(sk.id)}
                              className="px-2.5 py-0.5 rounded bg-blue-700 text-white text-[10px] font-bold cursor-pointer"
                            >
                              {rv.studyShort}
                            </button>
                            <button
                              type="button"
                              onClick={() => onOpenSkill(sk.id)}
                              className="px-2 py-0.5 rounded border border-slate-200 dark:border-slate-700 text-[10px] font-bold text-slate-700 dark:text-slate-300 cursor-pointer"
                            >
                              {sm}/{st}
                            </button>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </section>

      {/* Skills Priority Table */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
        <div className="px-4 py-3 border-b border-slate-200 dark:border-slate-800 space-y-2.5">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100">
              {rv.skillsAnalysis(filteredSkills.length)}
            </h2>
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={() => setSyllabusOnly((v) => !v)}
                className={`px-2.5 py-1 rounded border text-[11px] font-bold cursor-pointer ${
                  syllabusOnly
                    ? 'bg-emerald-700 text-white border-emerald-700'
                    : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
                }`}
              >
                {syllabusOnly ? rv.syllabusOnly(includedSkills.length) : rv.allCount(dataset.skills.length)}
              </button>
              <select
                aria-label={rv.filterChapterAria}
                value={chapterFilter}
                onChange={(e) => setChapterFilter(e.target.value)}
                className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200"
              >
                <option value="all">{rv.allChapters}</option>
                {dataset.chapters.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.code} · {pickBi(lang, c.titleAr, c.titleEn)}
                  </option>
                ))}
              </select>
              <input
                type="search"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder={rv.searchSkillPlaceholder}
                className="px-2.5 py-1 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs text-slate-900 dark:text-slate-100 w-36 sm:w-44 focus:outline-none focus:border-blue-700"
              />
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-1.5 text-xs">
            {(
              [
                ['all', rv.allFilter],
                [1, `T1 (${tierSummary[1]})`],
                [2, `T2 (${tierSummary[2]})`],
                [3, `T3 (${tierSummary[3]})`],
                [4, `T4 (${tierSummary[4]})`],
                [0, rv.tierPractice(tierSummary[0])],
              ] as const
            ).map(([val, lbl]) => (
              <button
                key={String(val)}
                type="button"
                onClick={() => setTierFilter(val)}
                className={`px-2 py-1 rounded text-[11px] font-bold border cursor-pointer ${
                  tierFilter === val
                    ? 'bg-rose-700 text-white border-rose-700'
                    : 'border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300'
                }`}
              >
                {lbl}
              </button>
            ))}

            <span className="mx-1 text-slate-300 dark:text-slate-700">|</span>

            {(['all', 'mid1', 'mid2', 'final'] as ScopeFilter[]).map((sc) => (
              <button
                key={sc}
                type="button"
                onClick={() => setScopeFilter(sc)}
                className={`px-2 py-1 rounded text-[11px] font-bold border cursor-pointer ${
                  scopeFilter === sc
                    ? 'bg-blue-700 text-white border-blue-700'
                    : 'border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300'
                }`}
              >
                {sc === 'all' ? rv.allScopes : sc === 'mid1' ? rv.mid1Short : sc === 'mid2' ? rv.mid2Short : rv.finalShort}
              </button>
            ))}
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-xs border-collapse">
            <thead className="bg-[#FAFAF9] dark:bg-[#0B0F14] border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400">
              <tr>
                <th className="px-3 py-2 text-start">{rv.colSkill}</th>
                <th className="px-2 py-2 text-center">{rv.colPriority}</th>
                <th className="px-2 py-2 text-center">{rv.colFinal}</th>
                <th className="px-2 py-2 text-center">{rv.colAll}</th>
                <th className="px-2 py-2 text-center">{rv.colMastery}</th>
                <th className="px-3 py-2 text-end">{rv.colAction}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
              {filteredSkills.map((sk) => {
                const sm = stats.bySkillMastered[sk.id] ?? 0;
                const tot = sk.allCount;
                return (
                  <tr key={sk.id} className="hover:bg-slate-50/70 dark:hover:bg-slate-800/25">
                    <td className="px-3 py-2">
                      <div className="flex items-center gap-1.5">
                        <span dir="ltr" className="font-mono font-bold text-blue-700 dark:text-blue-400">{sk.id}</span>
                        <span className="font-bold text-slate-900 dark:text-slate-100">{pickBi(lang, sk.titleAr, sk.titleEn)}</span>
                      </div>
                      {pickSecondary(lang, sk.titleAr, sk.titleEn) && (
                        <div dir="ltr" className="text-[10px] text-slate-500 dark:text-slate-400 text-start">{pickSecondary(lang, sk.titleAr, sk.titleEn)}</div>
                      )}
                    </td>
                    <td className="px-2 py-2 text-center">
                      <span className={`px-1.5 py-0.5 rounded border text-[10px] font-bold ${tierBadgeClass(sk.finalTier)}`}>
                        {tierLabel(sk.finalTier, rv.tierPracticeLabel)}
                      </span>
                    </td>
                    <td className="px-2 py-2 text-center font-mono font-bold text-rose-700 dark:text-rose-300 tabular-nums">
                      {sk.finalCount}
                    </td>
                    <td className="px-2 py-2 text-center font-mono text-slate-600 dark:text-slate-300 tabular-nums">
                      {tot}
                    </td>
                    <td dir="ltr" className="px-2 py-2 text-center font-mono text-slate-600 dark:text-slate-300 tabular-nums">
                      {sm}/{tot}
                    </td>
                    <td className="px-3 py-2 text-end whitespace-nowrap">
                      <div className="inline-flex items-center gap-1">
                        <button
                          type="button"
                          onClick={() => onOpenLesson(sk.id)}
                          className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
                        >
                          {rv.studyLesson}
                        </button>
                        <button
                          type="button"
                          onClick={() => onOpenSkill(sk.id)}
                          className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                        >
                          {rv.problemsShort}
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
};
