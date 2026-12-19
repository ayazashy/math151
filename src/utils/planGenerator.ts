import type { AutoStudyPlan, LearnerGoalTarget, QuestionItem, SkillInfo, StudyPlanDay } from '../types';

export function todayLocalIso(): string {
  const d = new Date();
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

export function addDaysIso(baseIso: string, delta: number): string {
  const dt = new Date(`${baseIso}T00:00:00`);
  if (Number.isNaN(dt.getTime())) {
    const fallback = new Date();
    fallback.setDate(fallback.getDate() + delta);
    return fallback.toISOString().slice(0, 10);
  }
  dt.setDate(dt.getDate() + delta);
  const y = dt.getFullYear();
  const m = String(dt.getMonth() + 1).padStart(2, '0');
  const day = String(dt.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

export function daysBetweenIso(startIso: string, endIso: string): number {
  const s = new Date(`${startIso}T00:00:00`);
  const e = new Date(`${endIso}T00:00:00`);
  if (Number.isNaN(s.getTime()) || Number.isNaN(e.getTime())) return 0;
  return Math.round((e.getTime() - s.getTime()) / (1000 * 60 * 60 * 24));
}

export function generateDailySkillPlan(
  target: LearnerGoalTarget,
  dailyGoal: number,
  examDateIso: string,
  skills: SkillInfo[],
  questions: QuestionItem[]
): AutoStudyPlan {
  const safeDaily = Math.max(2, Math.min(50, Math.round(dailyGoal) || 8));
  const startIso = todayLocalIso();

  const poolSkills = skills.filter((s) => {
    if (target === 'mid1') return s.scope === 'mid1';
    if (target === 'mid2') return s.scope === 'mid2';
    if (target === 'final') return s.includedInFinal !== false;
    return true;
  });

  // Sort by Final priority rank first, then scope/section order
  const ordered = [...poolSkills].sort((a, b) => {
    const ra = a.finalRank ?? 999;
    const rb = b.finalRank ?? 999;
    if (ra !== rb) return ra - rb;
    if (b.allCount !== a.allCount) return b.allCount - a.allCount;
    return a.id.localeCompare(b.id);
  });

  // Count relevant questions per skill (capped load per skill for realistic written pacing)
  const qLoad: Record<string, number> = {};
  for (const s of ordered) {
    const raw = questions.filter((q) => {
      if (q.skillId !== s.id) return false;
      if (target === 'mid1') return q.chapterId === 'ch1' || q.chapterId === 'ch2';
      if (target === 'mid2') return q.chapterId === 'ch3' || q.chapterId === 'ch4';
      return true;
    }).length;
    qLoad[s.id] = Math.max(1, Math.min(raw || s.allCount || 2, 12));
  }

  let totalDays = 7;
  const rawDays = examDateIso ? daysBetweenIso(startIso, examDateIso) : 0;
  if (rawDays >= 2) {
    totalDays = Math.min(60, rawDays);
  } else {
    const totalLoad = ordered.reduce((acc, s) => acc + qLoad[s.id], 0);
    totalDays = Math.max(3, Math.min(28, Math.ceil(totalLoad / safeDaily)));
  }

  const reserveReview = totalDays >= 4 ? 1 : 0;
  const studyDaysCount = Math.max(1, totalDays - reserveReview);

  const buckets: string[][] = Array.from({ length: studyDaysCount }, () => []);
  const bucketLoads: number[] = Array(studyDaysCount).fill(0);

  let dayCursor = 0;
  for (const sk of ordered) {
    const load = qLoad[sk.id];
    while (
      dayCursor < studyDaysCount - 1 &&
      buckets[dayCursor].length > 0 &&
      bucketLoads[dayCursor] + load > safeDaily * 1.25
    ) {
      dayCursor++;
    }
    buckets[dayCursor].push(sk.id);
    bucketLoads[dayCursor] += load;
  }

  const days: StudyPlanDay[] = buckets
    .map((skillIds, idx) => ({
      dayIndex: idx + 1,
      date: addDaysIso(startIso, idx),
      isReviewDay: false,
      skillIds,
      completedSkillIds: [],
      targetQuestions: bucketLoads[idx],
    }))
    .filter((d) => d.skillIds.length > 0);

  if (reserveReview && days.length > 0) {
    const topReviewSkills = ordered.slice(0, Math.min(5, ordered.length)).map((s) => s.id);
    days.push({
      dayIndex: days.length + 1,
      date: addDaysIso(startIso, days.length),
      isReviewDay: true,
      skillIds: topReviewSkills,
      completedSkillIds: [],
      targetQuestions: safeDaily,
    });
  }

  const finalExamDate = examDateIso || addDaysIso(startIso, days.length);
  return {
    id: `plan_${Date.now()}`,
    target,
    dailyGoal: safeDaily,
    startDate: startIso,
    examDate: finalExamDate,
    days,
    createdAt: new Date().toISOString(),
  };
}

export function getTodayPlanDay(plan: AutoStudyPlan | null | undefined): StudyPlanDay | null {
  if (!plan || !plan.days.length) return null;
  const today = todayLocalIso();
  const exact = plan.days.find((d) => d.date === today);
  if (exact) return exact;
  const firstUnfinished = plan.days.find((d) => d.completedSkillIds.length < d.skillIds.length);
  return firstUnfinished ?? plan.days[plan.days.length - 1];
}

export function shiftUnfinishedDays(plan: AutoStudyPlan): AutoStudyPlan {
  const today = todayLocalIso();
  const unfinishedIdx = plan.days.findIndex((d) => d.completedSkillIds.length < d.skillIds.length);
  if (unfinishedIdx < 0) return plan;
  const shiftFrom = plan.days[unfinishedIdx].date;
  const delta = daysBetweenIso(shiftFrom, today);
  const bump = delta > 0 ? delta : 1;
  return {
    ...plan,
    days: plan.days.map((d, idx) =>
      idx >= unfinishedIdx ? { ...d, date: addDaysIso(d.date, bump) } : d
    ),
  };
}
