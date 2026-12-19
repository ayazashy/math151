import React, { useMemo, useState } from 'react';
import { ChevronDown, Minus, Plus } from 'lucide-react';
import { todayLocalIso } from '../store/useProgress';
import { getTodayPlanDay } from '../utils/planGenerator';
import type {
  DashboardTargetMode,
  ExamKind,
  LearnerGoalTarget,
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

const TARGET_MODES: Array<{ id: DashboardTargetMode; label: string }> = [
  { id: 'all', label: 'الكل' },
  { id: 'mid1', label: 'النصفي 1' },
  { id: 'mid2', label: 'النصفي 2' },
  { id: 'final', label: 'النهائي' },
  { id: 'exercise', label: 'التمارين' },
  { id: 'last_x', label: 'آخر X' },
];

const SCOPE_LABEL: Record<ScopeId, string> = {
  mid1: 'النصفي 1',
  mid2: 'النصفي 2',
  final: 'النهائي',
};

const GOAL_LABEL: Record<LearnerGoalTarget, string> = {
  all: 'المقرر كامل',
  mid1: 'النصفي 1',
  mid2: 'النصفي 2',
  final: 'النهائي',
};

type TierFilter = 'all' | 1 | 2 | 3 | 4 | 0;

function tierBadgeClass(tier: number): string {
  if (tier === 1) return 'bg-rose-50 text-rose-800 border-rose-200 dark:bg-rose-950/40 dark:text-rose-300 dark:border-rose-900';
  if (tier === 2) return 'bg-amber-50 text-amber-800 border-amber-200 dark:bg-amber-950/40 dark:text-amber-300 dark:border-amber-900';
  if (tier === 3) return 'bg-blue-50 text-blue-800 border-blue-200 dark:bg-blue-950/40 dark:text-blue-300 dark:border-blue-900';
  if (tier === 4) return 'bg-slate-100 text-slate-700 border-slate-200 dark:bg-slate-800 dark:text-slate-300 dark:border-slate-700';
  return 'bg-slate-50 text-slate-500 border-slate-200 dark:bg-slate-900 dark:text-slate-400 dark:border-slate-800';
}

function tierLabel(tier: number): string {
  if (tier >= 1 && tier <= 4) return `T${tier}`;
  return 'تدريب';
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
            {profile?.name ? `أهلاً، ${profile.name}` : 'رحلتك في 151 ريض'}
          </span>
          <span className="px-2 py-0.5 rounded bg-blue-50 dark:bg-blue-950/40 text-blue-800 dark:text-blue-300 border border-blue-200 dark:border-blue-900 font-bold">
            الهدف: {GOAL_LABEL[profile?.goalTarget ?? 'final']}
          </span>
          {daysLeft !== null && (
            <span className="px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 font-bold tabular-nums">
              {daysLeft > 0 ? `باقي ${daysLeft} يوم` : daysLeft === 0 ? 'اليوم الاختبار' : 'مضى الموعد'}
            </span>
          )}
          <span className="px-2 py-0.5 rounded bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-900 font-bold tabular-nums">
            الدروس {includedReadCount}/{includedSkills.length}
          </span>
          <span className="px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 font-bold tabular-nums hidden sm:inline">
            {dataset.meta.totalWorkedExamples} مثال مشروح
          </span>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <div className="flex items-center gap-2 text-xs">
            <span className="font-bold text-slate-600 dark:text-slate-400">اليوم</span>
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
            {profile?.name ? 'تعديل الهدف' : 'حدد هدفك'}
          </button>
        </div>
      </section>

      {/* Today's Checklist Strip */}
      <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3 space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
          <div className="flex items-center gap-2">
            <span className="font-extrabold text-slate-900 dark:text-slate-100">مهام اليوم</span>
            {todayPlanDay && (
              <span dir="ltr" className="px-1.5 py-0.5 rounded bg-slate-100 dark:bg-slate-800 font-mono text-[11px] font-bold text-slate-600 dark:text-slate-300 tabular-nums">
                {todayPlanDay.completedSkillIds.length}/{todayPlanDay.skillIds.length} · اليوم {todayPlanDay.dayIndex}
              </span>
            )}
          </div>
          {todayPlanDay ? (
            <button
              type="button"
              onClick={onOpenPlanTab}
              className="text-[11px] font-bold text-blue-700 dark:text-blue-400 hover:underline cursor-pointer"
            >
              الخطة الكاملة ({autoPlan?.days.length ?? 0} يوم)
            </button>
          ) : (
            <button
              type="button"
              onClick={onGenerateQuickPlan}
              className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
            >
              توليد خطة يومية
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
                      {sk.titleAr}
                    </span>
                  </label>
                  <button
                    type="button"
                    onClick={() => onOpenLesson(sk.id)}
                    className="px-2 py-0.5 rounded bg-blue-700 text-white text-[10px] font-bold cursor-pointer"
                  >
                    ادرس
                  </button>
                  <button
                    type="button"
                    onClick={() => onOpenSkill(sk.id)}
                    className="px-1.5 py-0.5 rounded border border-slate-200 dark:border-slate-700 text-[10px] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                  >
                    مسائل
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
              {TARGET_MODES.map((m) => (
                <button
                  key={m.id}
                  type="button"
                  data-dashboard-target={m.id}
                  onClick={() => onSetDashboardTarget(m.id)}
                  className={`px-2.5 py-1.5 rounded text-xs font-bold transition-colors cursor-pointer ${
                    targetMode === m.id
                      ? 'bg-blue-700 text-white'
                      : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200'
                  }`}
                >
                  {m.label}
                </button>
              ))}
            </div>

            <span className="px-2 py-1 rounded text-xs font-bold bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-200 tabular-nums">
              {stats.total} مسألة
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
              {progress.lastQuestionId ? 'متابعة' : 'ابدأ الآن'}
            </button>
            {stats.recommendedSkill && (
              <button
                type="button"
                onClick={() => onOpenSkill(stats.recommendedSkill.id, openOpts)}
                className="px-3 py-1.5 rounded border border-rose-300 dark:border-rose-900 bg-rose-50 dark:bg-rose-950/35 text-rose-800 dark:text-rose-300 hover:border-rose-500 text-xs font-bold cursor-pointer"
              >
                أولوية {stats.recommendedSkill.id}
              </button>
            )}
            <button
              type="button"
              onClick={onOpenReviewQueue}
              disabled={stats.globalReview === 0}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-amber-800 dark:text-amber-300 disabled:opacity-45 hover:border-amber-500 cursor-pointer tabular-nums"
            >
              مراجعة ({stats.globalReview})
            </button>
            <button
              type="button"
              onClick={onOpenHardQueue}
              disabled={stats.globalHard === 0}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-red-700 dark:text-red-400 disabled:opacity-45 hover:border-red-500 cursor-pointer tabular-nums"
            >
              صعب ({stats.globalHard})
            </button>
            <button
              type="button"
              onClick={onOpenBookmarkedQueue}
              disabled={stats.globalBookmarked === 0}
              className="px-2.5 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-white dark:bg-[#131920] text-xs font-bold text-slate-700 dark:text-slate-300 disabled:opacity-45 hover:border-blue-700 cursor-pointer tabular-nums"
            >
              المحفوظ ({stats.globalBookmarked})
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
                  {SCOPE_LABEL[et]}
                </button>
              ))}
            </div>
            <div className="inline-flex items-center rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14]">
              <button
                type="button"
                aria-label="إنقاص العدد"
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
                aria-label="زيادة العدد"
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
          <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400">الإتقان</div>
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
          <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400">مراجعة وصعب</div>
          <div className="mt-1.5 flex flex-wrap items-center gap-1.5 text-xs font-bold tabular-nums">
            <span className="px-2 py-0.5 rounded bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300">
              مراجعة {stats.review}
            </span>
            <span className="px-2 py-0.5 rounded bg-red-50 dark:bg-red-950/40 text-red-700 dark:text-red-400">
              صعب {stats.hard}
            </span>
          </div>
        </div>

        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3">
          <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400">توزيع المسائل</div>
          <div className="mt-1.5 flex flex-wrap items-center gap-1 text-[11px] font-bold tabular-nums">
            <span className="px-1.5 py-0.5 rounded bg-rose-50 dark:bg-rose-950/40 text-rose-800 dark:text-rose-300">نهائي {stats.byType.final}</span>
            <span className="px-1.5 py-0.5 rounded bg-sky-50 dark:bg-sky-950/40 text-sky-800 dark:text-sky-300">ن2 {stats.byType.mid2}</span>
            <span className="px-1.5 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300">ن1 {stats.byType.mid1}</span>
            <span className="px-1.5 py-0.5 rounded bg-indigo-50 dark:bg-indigo-950/40 text-indigo-800 dark:text-indigo-300">تمارين {stats.byType.exercise}</span>
          </div>
        </div>

        <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md px-4 py-3">
          <div className="flex items-center justify-between gap-1">
            <span className="text-[11px] font-medium text-slate-500 dark:text-slate-400">التغطية</span>
            <button
              type="button"
              onClick={() => setShowTransparency((v) => !v)}
              className="text-[10px] font-bold text-blue-700 dark:text-blue-400 hover:underline cursor-pointer"
            >
              الشفافية
            </button>
          </div>
          <div className="mt-1 flex items-baseline justify-between">
            <span className="text-lg font-extrabold text-slate-900 dark:text-slate-100 tabular-nums">{stats.examsCount} مصدر</span>
            <span className="text-xs font-mono text-slate-500 dark:text-slate-400 tabular-nums">{stats.skillsCovered} مهارة</span>
          </div>
        </div>
      </section>

      {/* Collapsible Transparency Table */}
      {showTransparency && (
        <section className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md overflow-hidden">
          <div className="px-4 py-2.5 border-b border-slate-200 dark:border-slate-800 bg-[#FAFAF9] dark:bg-[#0B0F14] flex flex-wrap items-center justify-between gap-2 text-xs">
            <span className="font-extrabold text-slate-900 dark:text-slate-100">
              مصادر الأرشيف ({dataset.meta.completePapersCount} اختبار مكتمل · {dataset.meta.partialCollectionsCount} مجموعات/تمارين)
            </span>
            <span className="font-mono text-[11px] text-slate-500 dark:text-slate-400 tabular-nums">
              {dataset.meta.totalQuestions} مسألة · {dataset.meta.totalFigures} شكل · {dataset.meta.katexChecked} فحص KaTeX
            </span>
          </div>
          <div className="max-h-60 overflow-auto">
            <table className="w-full text-xs border-collapse">
              <thead className="bg-[#FAFAF9] dark:bg-[#0B0F14] border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400">
                <tr>
                  <th className="px-3 py-1.5 text-start">المصدر</th>
                  <th className="px-2 py-1.5 text-center">المسائل</th>
                  <th className="px-2 py-1.5 text-center">الدرجات</th>
                  <th className="px-3 py-1.5 text-start">الحالة</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
                {dataset.exams.map((ex) => (
                  <tr key={ex.id}>
                    <td className="px-3 py-1.5 font-bold text-slate-800 dark:text-slate-200 whitespace-nowrap">{ex.titleAr}</td>
                    <td className="px-2 py-1.5 text-center font-mono tabular-nums">{ex.questionCount}</td>
                    <td className="px-2 py-1.5 text-center font-mono tabular-nums">{ex.totalPoints}</td>
                    <td className="px-3 py-1.5 text-slate-600 dark:text-slate-400">
                      {ex.isCompletePaper ? (
                        <span className="text-emerald-700 dark:text-emerald-400 font-bold">مكتمل</span>
                      ) : (
                        ex.completenessNoteAr || 'مقتطفات/تمارين'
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
          <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100">خريطة الفصول ({visibleChapters.length})</h2>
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
                    className="flex items-center gap-2.5 min-w-0 flex-1 text-right cursor-pointer"
                  >
                    <ChevronDown className={`w-4 h-4 text-slate-400 shrink-0 transition-transform ${open ? 'rotate-180' : ''}`} />
                    <span dir="ltr" className="font-mono text-xs font-extrabold text-blue-700 dark:text-blue-400 shrink-0">
                      {ch.code}
                    </span>
                    <div className="min-w-0">
                      <div className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-slate-100 truncate">
                        {ch.titleAr}
                      </div>
                      <div dir="ltr" className="text-[11px] text-slate-500 dark:text-slate-400 truncate text-right">
                        {ch.titleEn} · <span className="font-mono text-emerald-700 dark:text-emerald-400">{ch.includedSections || ch.sections}</span>
                      </div>
                      {ch.excludedSectionsAr && (
                        <div className="text-[10px] text-amber-800 dark:text-amber-300 truncate mt-0.5">
                          {ch.excludedSectionsAr}
                        </div>
                      )}
                    </div>
                  </button>

                  <div className="flex items-center gap-2 shrink-0 text-xs">
                    <div className="hidden sm:flex items-center gap-2 w-24">
                      <div className="flex-1 h-1.5 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
                        <div className="h-full bg-emerald-600" style={{ width: `${pct}%` }} />
                      </div>
                      <span dir="ltr" className="font-mono text-[11px] font-bold text-slate-600 dark:text-slate-400 tabular-nums w-9 text-left">
                        {m}/{tot}
                      </span>
                    </div>
                    <button
                      type="button"
                      onClick={() => onOpenChapterLesson(ch.id)}
                      className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
                    >
                      ادرس الدرس
                    </button>
                    <button
                      type="button"
                      onClick={() => onOpenChapter(ch.id, openOpts)}
                      className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                    >
                      مسائل ({tot})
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
                                  {tierLabel(sk.finalTier)}
                                </span>
                              ) : (
                                <span className="px-1 py-0.5 rounded border border-amber-300 dark:border-amber-800 bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 text-[10px] font-bold">
                                  مستثنى 461
                                </span>
                              )}
                              <span className="text-[10px] text-slate-400">{exCnt} أمثلة</span>
                            </div>
                            <div className="font-bold text-slate-800 dark:text-slate-200 truncate mt-0.5">{sk.titleAr}</div>
                          </div>
                          <div className="flex items-center gap-1.5 shrink-0">
                            <button
                              type="button"
                              onClick={() => onOpenLesson(sk.id)}
                              className="px-2.5 py-0.5 rounded bg-blue-700 text-white text-[10px] font-bold cursor-pointer"
                            >
                              ادرس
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
              تحليل المهارات ({filteredSkills.length})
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
                {syllabusOnly ? `منهج 461 فقط (${includedSkills.length})` : `الكل (${dataset.skills.length})`}
              </button>
              <select
                aria-label="تصفية الفصل"
                value={chapterFilter}
                onChange={(e) => setChapterFilter(e.target.value)}
                className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs font-semibold text-slate-800 dark:text-slate-200"
              >
                <option value="all">كل الفصول</option>
                {dataset.chapters.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.code} · {c.titleAr}
                  </option>
                ))}
              </select>
              <input
                type="search"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="بحث مهارة..."
                className="px-2.5 py-1 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-xs text-slate-900 dark:text-slate-100 w-36 sm:w-44 focus:outline-none focus:border-blue-700"
              />
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-1.5 text-xs">
            {(
              [
                ['all', 'الكل'],
                [1, `T1 (${tierSummary[1]})`],
                [2, `T2 (${tierSummary[2]})`],
                [3, `T3 (${tierSummary[3]})`],
                [4, `T4 (${tierSummary[4]})`],
                [0, `تدريب (${tierSummary[0]})`],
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
                {sc === 'all' ? 'كل النطاق' : sc === 'mid1' ? 'ن1' : sc === 'mid2' ? 'ن2' : 'نهائي'}
              </button>
            ))}
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-xs border-collapse">
            <thead className="bg-[#FAFAF9] dark:bg-[#0B0F14] border-b border-slate-200 dark:border-slate-800 text-[11px] font-bold text-slate-500 dark:text-slate-400">
              <tr>
                <th className="px-3 py-2 text-start">المهارة</th>
                <th className="px-2 py-2 text-center">الأولوية</th>
                <th className="px-2 py-2 text-center">نهائي</th>
                <th className="px-2 py-2 text-center">الكل</th>
                <th className="px-2 py-2 text-center">الإتقان</th>
                <th className="px-3 py-2 text-end">إجراء</th>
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
                        <span className="font-bold text-slate-900 dark:text-slate-100">{sk.titleAr}</span>
                      </div>
                      <div dir="ltr" className="text-[10px] text-slate-500 dark:text-slate-400 text-right">{sk.titleEn}</div>
                    </td>
                    <td className="px-2 py-2 text-center">
                      <span className={`px-1.5 py-0.5 rounded border text-[10px] font-bold ${tierBadgeClass(sk.finalTier)}`}>
                        {tierLabel(sk.finalTier)}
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
                    <td className="px-3 py-2 text-end whitespace-nowrap space-x-1 space-x-reverse">
                      <button
                        type="button"
                        onClick={() => onOpenLesson(sk.id)}
                        className="px-2.5 py-1 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold cursor-pointer"
                      >
                        ادرس الدرس
                      </button>
                      <button
                        type="button"
                        onClick={() => onOpenSkill(sk.id)}
                        className="px-2 py-1 rounded border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-slate-700 dark:text-slate-300 hover:border-blue-700 cursor-pointer"
                      >
                        مسائل
                      </button>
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
