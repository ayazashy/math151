import { useCallback, useEffect, useState } from 'react';
import { todayLocalIso } from '../utils/planGenerator';
import type {
  AutoStudyPlan,
  CustomSkillList,
  DashboardTargetMode,
  ExamAttemptRecord,
  Lang,
  LearnerGoalTarget,
  LearnerProfile,
  ProgressState,
  QuestionSelfStatus,
  RatingEntry,
  ScopeId,
  SkillStudyStatus,
  ThemeMode,
} from '../types';

export { todayLocalIso };

const STORAGE_KEY = 'math151_progress_v1';
const THEME_KEY = 'math151_theme_v1';
const LANG_KEY = 'math151_lang_v1';

const DEFAULT_PROFILE: LearnerProfile = {
  name: '',
  goalTarget: 'final',
  examDate: '',
  dailyGoal: 8,
  onboarded: false,
};

const DEFAULT_STATE: ProgressState = {
  version: 1,
  theme: 'light',
  lang: 'ar',
  ratings: {},
  bookmarks: {},
  examHistory: [],
  lastQuestionId: null,
  dashboardTargetMode: 'all',
  dashboardLastExamType: 'final',
  dashboardLastCount: 5,
  recentFinalsCount: 5,
  profile: DEFAULT_PROFILE,
  foundationRead: {},
  skillStatus: {},
  skillNotes: {},
  questionNotes: {},
  dailyActivity: {},
  studyPlan: {
    autoPlan: null,
    customLists: [],
  },
};

function sanitizeTargetMode(val: unknown): DashboardTargetMode {
  if (val === 'mid1' || val === 'mid2' || val === 'final' || val === 'exercise' || val === 'last_x') return val;
  return 'all';
}

function sanitizeGoalTarget(val: unknown): LearnerGoalTarget {
  if (val === 'mid1' || val === 'mid2' || val === 'final' || val === 'all') return val;
  return 'final';
}

function sanitizeLastExamType(val: unknown): ScopeId {
  if (val === 'mid1' || val === 'mid2' || val === 'final') return val;
  return 'final';
}

function sanitizeProfile(raw: unknown): LearnerProfile {
  if (!raw || typeof raw !== 'object') return DEFAULT_PROFILE;
  const p = raw as Partial<LearnerProfile>;
  return {
    name: typeof p.name === 'string' ? p.name.slice(0, 40) : '',
    goalTarget: sanitizeGoalTarget(p.goalTarget),
    examDate: typeof p.examDate === 'string' ? p.examDate.slice(0, 10) : '',
    dailyGoal:
      typeof p.dailyGoal === 'number' && p.dailyGoal >= 1
        ? Math.min(50, Math.round(p.dailyGoal))
        : 8,
    onboarded: Boolean(p.onboarded),
  };
}

function sanitizeStudyPlan(raw: unknown): { autoPlan: AutoStudyPlan | null; customLists: CustomSkillList[] } {
  if (!raw || typeof raw !== 'object') return { autoPlan: null, customLists: [] };
  const s = raw as { autoPlan?: unknown; customLists?: unknown };
  const autoPlan =
    s.autoPlan && typeof s.autoPlan === 'object' && Array.isArray((s.autoPlan as AutoStudyPlan).days)
      ? (s.autoPlan as AutoStudyPlan)
      : null;
  const customLists = Array.isArray(s.customLists)
    ? (s.customLists as CustomSkillList[]).filter((l) => l && typeof l.id === 'string' && Array.isArray(l.skillIds))
    : [];
  return { autoPlan, customLists };
}

function readInitialState(): ProgressState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    const savedTheme = localStorage.getItem(THEME_KEY) as ThemeMode | null;
    const savedLang = localStorage.getItem(LANG_KEY) as Lang | null;
    const initLang: Lang = savedLang === 'en' ? 'en' : 'ar';
    if (!raw) {
      return {
        ...DEFAULT_STATE,
        theme: savedTheme === 'dark' ? 'dark' : 'light',
        lang: initLang,
      };
    }
    const parsed = JSON.parse(raw) as Partial<ProgressState>;
    return {
      version: 1,
      theme: savedTheme === 'dark' || parsed.theme === 'dark' ? 'dark' : 'light',
      lang: savedLang === 'en' || savedLang === 'ar' ? savedLang : parsed.lang === 'en' ? 'en' : 'ar',
      ratings: parsed.ratings && typeof parsed.ratings === 'object' ? parsed.ratings : {},
      bookmarks: parsed.bookmarks && typeof parsed.bookmarks === 'object' ? parsed.bookmarks : {},
      examHistory: Array.isArray(parsed.examHistory) ? parsed.examHistory : [],
      lastQuestionId: typeof parsed.lastQuestionId === 'string' ? parsed.lastQuestionId : null,
      dashboardTargetMode: sanitizeTargetMode(parsed.dashboardTargetMode),
      dashboardLastExamType: sanitizeLastExamType(parsed.dashboardLastExamType),
      dashboardLastCount:
        typeof parsed.dashboardLastCount === 'number' && parsed.dashboardLastCount >= 1
          ? Math.round(parsed.dashboardLastCount)
          : 5,
      recentFinalsCount:
        typeof parsed.recentFinalsCount === 'number' && parsed.recentFinalsCount >= 1
          ? Math.min(30, Math.round(parsed.recentFinalsCount))
          : 5,
      profile: sanitizeProfile(parsed.profile),
      foundationRead:
        parsed.foundationRead && typeof parsed.foundationRead === 'object' ? parsed.foundationRead : {},
      skillStatus:
        parsed.skillStatus && typeof parsed.skillStatus === 'object' ? parsed.skillStatus : {},
      skillNotes:
        parsed.skillNotes && typeof parsed.skillNotes === 'object' ? parsed.skillNotes : {},
      questionNotes:
        parsed.questionNotes && typeof parsed.questionNotes === 'object' ? parsed.questionNotes : {},
      dailyActivity:
        parsed.dailyActivity && typeof parsed.dailyActivity === 'object' ? parsed.dailyActivity : {},
      studyPlan: sanitizeStudyPlan(parsed.studyPlan),
    };
  } catch {
    return DEFAULT_STATE;
  }
}

export function useProgress() {
  const [state, setState] = useState<ProgressState>(readInitialState);

  useEffect(() => {
    const lang: Lang = state.lang === 'en' ? 'en' : 'ar';
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
      localStorage.setItem(THEME_KEY, state.theme);
      localStorage.setItem(LANG_KEY, lang);
    } catch {
      // Ignore quota errors
    }
    document.documentElement.classList.toggle('dark', state.theme === 'dark');
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'en' ? 'ltr' : 'rtl';
    document.title = lang === 'en' ? 'MATH 151 | Discrete Mathematics' : '151 ريض | الرياضيات المتقطعة';
  }, [state]);

  const toggleTheme = useCallback(() => {
    setState((prev) => ({
      ...prev,
      theme: prev.theme === 'dark' ? 'light' : 'dark',
    }));
  }, []);

  const setLang = useCallback((lang: Lang) => {
    setState((prev) => (prev.lang === lang ? prev : { ...prev, lang }));
  }, []);

  const toggleLang = useCallback(() => {
    setState((prev) => ({
      ...prev,
      lang: prev.lang === 'en' ? 'ar' : 'en',
    }));
  }, []);

  const saveProfile = useCallback(
    (nextProfile: LearnerProfile, recentFinalsCount?: number, generatedPlan?: AutoStudyPlan | null) => {
      const clean = sanitizeProfile({ ...nextProfile, onboarded: true });
      setState((prev) => ({
        ...prev,
        profile: clean,
        dashboardTargetMode: clean.goalTarget,
        recentFinalsCount:
          typeof recentFinalsCount === 'number' && recentFinalsCount >= 1
            ? Math.min(30, Math.round(recentFinalsCount))
            : prev.recentFinalsCount ?? 5,
        studyPlan:
          generatedPlan !== undefined
            ? { ...(prev.studyPlan ?? { autoPlan: null, customLists: [] }), autoPlan: generatedPlan }
            : prev.studyPlan,
      }));
    },
    []
  );

  const dismissOnboarding = useCallback(() => {
    setState((prev) => ({
      ...prev,
      profile: {
        ...(prev.profile ?? DEFAULT_PROFILE),
        onboarded: true,
      },
    }));
  }, []);

  const setQuestionRating = useCallback(
    (questionId: string, status: QuestionSelfStatus, skillId?: string) => {
      const now = new Date().toISOString();
      const today = todayLocalIso();
      setState((prev) => {
        if (status === 'unseen') {
          if (!prev.ratings[questionId]) return prev;
          const nextRatings = { ...prev.ratings };
          delete nextRatings[questionId];
          return { ...prev, ratings: nextRatings };
        }
        const old = prev.ratings[questionId];
        const entry: RatingEntry = {
          status,
          attempts: (old?.attempts ?? 0) + 1,
          updatedAt: now,
        };
        const prevDaily = prev.dailyActivity ?? {};
        const nextDaily = old
          ? prevDaily
          : { ...prevDaily, [today]: (prevDaily[today] ?? 0) + 1 };

        const prevSkillStatus = prev.skillStatus ?? {};
        const nextSkillStatus =
          skillId && (!prevSkillStatus[skillId] || prevSkillStatus[skillId] === 'not_started')
            ? { ...prevSkillStatus, [skillId]: 'in_progress' as SkillStudyStatus }
            : prevSkillStatus;

        return {
          ...prev,
          lastQuestionId: questionId,
          ratings: { ...prev.ratings, [questionId]: entry },
          dailyActivity: nextDaily,
          skillStatus: nextSkillStatus,
        };
      });
    },
    []
  );

  const clearQuestionRating = useCallback((questionId: string) => {
    setState((prev) => {
      if (!prev.ratings[questionId]) return prev;
      const nextRatings = { ...prev.ratings };
      delete nextRatings[questionId];
      return { ...prev, ratings: nextRatings };
    });
  }, []);

  const setLastQuestionId = useCallback((questionId: string) => {
    setState((prev) => (prev.lastQuestionId === questionId ? prev : { ...prev, lastQuestionId: questionId }));
  }, []);

  const setDashboardTarget = useCallback(
    (mode: DashboardTargetMode, lastExamType?: ScopeId, lastCount?: number) => {
      setState((prev) => ({
        ...prev,
        dashboardTargetMode: mode,
        dashboardLastExamType: lastExamType ?? prev.dashboardLastExamType ?? 'final',
        dashboardLastCount:
          typeof lastCount === 'number' && lastCount >= 1
            ? Math.round(lastCount)
            : prev.dashboardLastCount ?? 5,
      }));
    },
    []
  );

  const markFoundationRead = useCallback((key: string, read = true) => {
    setState((prev) => {
      const nextRead = { ...(prev.foundationRead ?? {}) };
      if (read) nextRead[key] = true;
      else delete nextRead[key];
      const prevSt = prev.skillStatus ?? {};
      const nextSt =
        read && key.startsWith('S') && (!prevSt[key] || prevSt[key] === 'not_started')
          ? { ...prevSt, [key]: 'in_progress' as SkillStudyStatus }
          : prevSt;
      return { ...prev, foundationRead: nextRead, skillStatus: nextSt };
    });
  }, []);

  const setSkillStatus = useCallback((skillId: string, status: SkillStudyStatus) => {
    setState((prev) => ({
      ...prev,
      skillStatus: { ...(prev.skillStatus ?? {}), [skillId]: status },
    }));
  }, []);

  const setSkillNote = useCallback((skillId: string, note: string) => {
    setState((prev) => {
      const next = { ...(prev.skillNotes ?? {}) };
      if (note.trim()) next[skillId] = note;
      else delete next[skillId];
      return { ...prev, skillNotes: next };
    });
  }, []);

  const setQuestionNote = useCallback((questionId: string, note: string) => {
    setState((prev) => {
      const next = { ...(prev.questionNotes ?? {}) };
      if (note.trim()) next[questionId] = note;
      else delete next[questionId];
      return { ...prev, questionNotes: next };
    });
  }, []);

  const setAutoPlan = useCallback((plan: AutoStudyPlan | null) => {
    setState((prev) => ({
      ...prev,
      studyPlan: {
        ...(prev.studyPlan ?? { autoPlan: null, customLists: [] }),
        autoPlan: plan,
      },
    }));
  }, []);

  const togglePlanDaySkill = useCallback((dayIndex: number, skillId: string) => {
    setState((prev) => {
      const sp = prev.studyPlan;
      if (!sp?.autoPlan) return prev;
      const days = sp.autoPlan.days.map((d) => {
        if (d.dayIndex !== dayIndex) return d;
        const done = new Set(d.completedSkillIds);
        if (done.has(skillId)) done.delete(skillId);
        else done.add(skillId);
        return { ...d, completedSkillIds: Array.from(done) };
      });
      return { ...prev, studyPlan: { ...sp, autoPlan: { ...sp.autoPlan, days } } };
    });
  }, []);

  const createCustomList = useCallback((name: string, skillIds: string[]) => {
    const cleanName = name.trim();
    if (!cleanName || skillIds.length === 0) return;
    setState((prev) => {
      const sp = prev.studyPlan ?? { autoPlan: null, customLists: [] };
      const item: CustomSkillList = {
        id: `list_${Date.now()}`,
        name: cleanName,
        skillIds: Array.from(new Set(skillIds)),
        completedSkillIds: [],
      };
      return { ...prev, studyPlan: { ...sp, customLists: [item, ...sp.customLists] } };
    });
  }, []);

  const toggleCustomListSkill = useCallback((listId: string, skillId: string) => {
    setState((prev) => {
      const sp = prev.studyPlan;
      if (!sp) return prev;
      const customLists = sp.customLists.map((l) => {
        if (l.id !== listId) return l;
        const done = new Set(l.completedSkillIds);
        if (done.has(skillId)) done.delete(skillId);
        else done.add(skillId);
        return { ...l, completedSkillIds: Array.from(done) };
      });
      return { ...prev, studyPlan: { ...sp, customLists } };
    });
  }, []);

  const deleteCustomList = useCallback((listId: string) => {
    setState((prev) => {
      const sp = prev.studyPlan;
      if (!sp) return prev;
      return { ...prev, studyPlan: { ...sp, customLists: sp.customLists.filter((l) => l.id !== listId) } };
    });
  }, []);

  const toggleBookmark = useCallback((questionId: string) => {
    setState((prev) => {
      const next = { ...prev.bookmarks };
      if (next[questionId]) delete next[questionId];
      else next[questionId] = true;
      return { ...prev, bookmarks: next };
    });
  }, []);

  const recordExamAttempt = useCallback((attempt: ExamAttemptRecord) => {
    setState((prev) => ({
      ...prev,
      examHistory: [attempt, ...prev.examHistory].slice(0, 30),
    }));
  }, []);

  const exportProgressJson = useCallback(() => JSON.stringify(state, null, 2), [state]);

  const importProgressJson = useCallback((rawJson: string, mode: 'merge' | 'replace'): boolean => {
    try {
      const parsed = JSON.parse(rawJson) as Partial<ProgressState>;
      if (!parsed || typeof parsed !== 'object') return false;
      setState((prev) => {
        if (mode === 'replace') {
          return {
            version: 1,
            theme: parsed.theme === 'dark' ? 'dark' : 'light',
            lang: parsed.lang === 'en' ? 'en' : 'ar',
            ratings: parsed.ratings && typeof parsed.ratings === 'object' ? parsed.ratings : {},
            bookmarks: parsed.bookmarks && typeof parsed.bookmarks === 'object' ? parsed.bookmarks : {},
            examHistory: Array.isArray(parsed.examHistory) ? parsed.examHistory : [],
            lastQuestionId: typeof parsed.lastQuestionId === 'string' ? parsed.lastQuestionId : null,
            dashboardTargetMode: sanitizeTargetMode(parsed.dashboardTargetMode),
            dashboardLastExamType: sanitizeLastExamType(parsed.dashboardLastExamType),
            dashboardLastCount:
              typeof parsed.dashboardLastCount === 'number' && parsed.dashboardLastCount >= 1
                ? Math.round(parsed.dashboardLastCount)
                : 5,
            recentFinalsCount:
              typeof parsed.recentFinalsCount === 'number' && parsed.recentFinalsCount >= 1
                ? Math.min(30, Math.round(parsed.recentFinalsCount))
                : 5,
            profile: sanitizeProfile(parsed.profile),
            foundationRead:
              parsed.foundationRead && typeof parsed.foundationRead === 'object' ? parsed.foundationRead : {},
            skillStatus:
              parsed.skillStatus && typeof parsed.skillStatus === 'object' ? parsed.skillStatus : {},
            skillNotes:
              parsed.skillNotes && typeof parsed.skillNotes === 'object' ? parsed.skillNotes : {},
            questionNotes:
              parsed.questionNotes && typeof parsed.questionNotes === 'object' ? parsed.questionNotes : {},
            dailyActivity:
              parsed.dailyActivity && typeof parsed.dailyActivity === 'object' ? parsed.dailyActivity : {},
            studyPlan: sanitizeStudyPlan(parsed.studyPlan),
          };
        }
        return {
          ...prev,
          profile: parsed.profile ? sanitizeProfile(parsed.profile) : prev.profile,
          recentFinalsCount:
            typeof parsed.recentFinalsCount === 'number' && parsed.recentFinalsCount >= 1
              ? Math.min(30, Math.round(parsed.recentFinalsCount))
              : prev.recentFinalsCount ?? 5,
          ratings: { ...prev.ratings, ...(parsed.ratings || {}) },
          bookmarks: { ...prev.bookmarks, ...(parsed.bookmarks || {}) },
          foundationRead: { ...(prev.foundationRead || {}), ...(parsed.foundationRead || {}) },
          skillStatus: { ...(prev.skillStatus || {}), ...(parsed.skillStatus || {}) },
          skillNotes: { ...(prev.skillNotes || {}), ...(parsed.skillNotes || {}) },
          questionNotes: { ...(prev.questionNotes || {}), ...(parsed.questionNotes || {}) },
          dailyActivity: { ...(prev.dailyActivity || {}), ...(parsed.dailyActivity || {}) },
          studyPlan: parsed.studyPlan ? sanitizeStudyPlan(parsed.studyPlan) : prev.studyPlan,
          examHistory: [...(parsed.examHistory || []), ...prev.examHistory].slice(0, 30),
        };
      });
      return true;
    } catch {
      return false;
    }
  }, []);

  const resetProgress = useCallback(() => {
    setState((prev) => ({
      ...DEFAULT_STATE,
      theme: prev.theme,
      lang: prev.lang ?? 'ar',
      profile: prev.profile,
    }));
  }, []);

  return {
    state,
    toggleTheme,
    setLang,
    toggleLang,
    saveProfile,
    dismissOnboarding,
    setQuestionRating,
    clearQuestionRating,
    setLastQuestionId,
    setDashboardTarget,
    markFoundationRead,
    setSkillStatus,
    setSkillNote,
    setQuestionNote,
    setAutoPlan,
    togglePlanDaySkill,
    createCustomList,
    toggleCustomListSkill,
    deleteCustomList,
    toggleBookmark,
    recordExamAttempt,
    exportProgressJson,
    importProgressJson,
    resetProgress,
  };
}
