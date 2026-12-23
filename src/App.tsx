import React, { useEffect, useState } from 'react';
import { Footer } from './components/Footer';
import { GoalSetupModal } from './components/GoalSetupModal';
import { TopNav } from './components/TopNav';
import { useProgress } from './store/useProgress';
import { generateDailySkillPlan } from './utils/planGenerator';
import { getText } from './i18n';
import type { Lang, Math151Dataset, NavTab, PracticeFilterState } from './types';
import { ExamsView } from './views/ExamsView';
import { FormulasView } from './views/FormulasView';
import { LearnView } from './views/LearnView';
import { PlanView } from './views/PlanView';
import { PracticeView } from './views/PracticeView';
import { RoadmapView, type OpenPracticeOptions } from './views/RoadmapView';

function tabFromHash(): NavTab {
  const h = window.location.hash.replace(/^#\/?/, '');
  if (h === 'learn' || h === 'plan' || h === 'practice' || h === 'exams' || h === 'formulas') return h;
  return 'roadmap';
}

const DEFAULT_FILTERS: PracticeFilterState = {
  chapterId: 'all',
  skillId: 'all',
  examType: 'all',
  examId: 'all',
  recency: 'all',
  sortOrder: 'recent',
  status: 'all',
  repeatsOnly: false,
  blindMode: false,
  syllabus461Only: true,
  openFoundation: false,
};

export default function App() {
  const [dataset, setDataset] = useState<Math151Dataset | null>(null);
  const [loadErr, setLoadErr] = useState<string>('');
  const [activeTab, setActiveTab] = useState<NavTab>(tabFromHash);
  const [practiceFilters, setPracticeFilters] = useState<PracticeFilterState>(DEFAULT_FILTERS);
  const [selectedLessonSkillId, setSelectedLessonSkillId] = useState<string>('S1.1');
  const [goalModalOpen, setGoalModalOpen] = useState(false);

  const {
    state: progress,
    toggleTheme,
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
  } = useProgress();

  const lang: Lang = progress.lang === 'en' ? 'en' : 'ar';
  const isRtl = lang === 'ar';
  const t = getText(lang);
  const isFirstRun = !progress.profile?.onboarded;

  useEffect(() => {
    const base = import.meta.env.BASE_URL || '/';
    const url = `${base.endsWith('/') ? base : `${base}/`}data/math151.json`;
    fetch(url)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((json: Math151Dataset) => setDataset(json))
      .catch((err) => setLoadErr(String(err)));
  }, []);

  useEffect(() => {
    const onHash = () => setActiveTab(tabFromHash());
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  const navigateTab = (tab: NavTab) => {
    setActiveTab(tab);
    window.location.hash = tab === 'roadmap' ? '' : `#/${tab}`;
  };

  const openPracticeWith = (partial: Partial<PracticeFilterState>, opts?: OpenPracticeOptions) => {
    setPracticeFilters({
      ...DEFAULT_FILTERS,
      ...partial,
      examType: opts?.examType ?? partial.examType ?? 'all',
      recency: opts?.recency ?? partial.recency ?? 'all',
      focusIds: opts?.focusIds ?? partial.focusIds,
      openFoundation: opts?.openFoundation ?? partial.openFoundation ?? false,
    });
    navigateTab('practice');
  };

  const handleOpenSkill = (skillId: string, opts?: OpenPracticeOptions) => {
    const sk = dataset?.skills.find((s) => s.id === skillId);
    openPracticeWith(
      {
        chapterId: sk?.chapterId ?? 'all',
        skillId,
        examType: 'all',
        recency: 'all',
        syllabus461Only: sk?.includedInFinal === false ? false : true,
        sortOrder: 'priority',
      },
      opts
    );
  };

  const handleOpenLesson = (skillId: string) => {
    setSelectedLessonSkillId(skillId);
    navigateTab('learn');
  };

  const handleOpenChapterLesson = (chapterId: string) => {
    const first =
      dataset?.skills.find((s) => s.chapterId === chapterId && s.includedInFinal) ??
      dataset?.skills.find((s) => s.chapterId === chapterId);
    if (first) setSelectedLessonSkillId(first.id);
    navigateTab('learn');
  };

  const handleQuickGeneratePlan = () => {
    if (!dataset) return;
    const prof = progress.profile;
    setAutoPlan(
      generateDailySkillPlan(
        prof?.goalTarget ?? 'final',
        prof?.dailyGoal ?? 8,
        prof?.examDate ?? '',
        dataset.skills,
        dataset.questions
      )
    );
  };

  return (
    <div dir={isRtl ? 'rtl' : 'ltr'} className="min-h-screen flex flex-col bg-[#FAFAF9] dark:bg-[#0B0F14] text-slate-900 dark:text-slate-100">
      <TopNav
        activeTab={activeTab}
        onTabChange={navigateTab}
        learnerName={progress.profile?.name}
        onOpenGoalModal={() => setGoalModalOpen(true)}
        theme={progress.theme}
        onToggleTheme={toggleTheme}
        lang={lang}
        onToggleLang={toggleLang}
        onExportJson={exportProgressJson}
        onImportJson={importProgressJson}
        onResetProgress={resetProgress}
      />

      <main className={`${activeTab === 'learn' ? 'max-w-6xl' : 'max-w-5xl'} w-full flex-1 mx-auto px-3 sm:px-5 py-5`}>
        {loadErr ? (
          <div className="bg-white dark:bg-[#131920] border border-red-300 dark:border-red-800 rounded-md p-4 text-xs font-bold text-red-700 dark:text-red-400">
            {t.loadError(loadErr)}
          </div>
        ) : !dataset ? (
          <div className="bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-800 rounded-md p-6 text-xs font-bold text-slate-500">
            {t.loading}
          </div>
        ) : activeTab === 'roadmap' ? (
          <RoadmapView
            lang={lang}
            dataset={dataset}
            progress={progress}
            onOpenGoalModal={() => setGoalModalOpen(true)}
            onOpenPlanTab={() => navigateTab('plan')}
            onTogglePlanDaySkill={togglePlanDaySkill}
            onGenerateQuickPlan={handleQuickGeneratePlan}
            onSetDashboardTarget={setDashboardTarget}
            onOpenLesson={handleOpenLesson}
            onOpenChapterLesson={handleOpenChapterLesson}
            onOpenSkill={handleOpenSkill}
            onOpenChapter={(chapterId, opts) => openPracticeWith({ chapterId }, opts)}
            onResumeLast={() => openPracticeWith({})}
            onOpenReviewQueue={() => openPracticeWith({ status: 'review', syllabus461Only: false })}
            onOpenHardQueue={() => openPracticeWith({ status: 'hard', syllabus461Only: false })}
            onOpenBookmarkedQueue={() => openPracticeWith({ status: 'bookmarked', syllabus461Only: false })}
          />
        ) : activeTab === 'learn' ? (
          <LearnView
            lang={lang}
            dataset={dataset}
            progress={progress}
            selectedSkillId={selectedLessonSkillId}
            onSelectSkill={setSelectedLessonSkillId}
            onMarkRead={markFoundationRead}
            onSetSkillNote={setSkillNote}
            onOpenPractice={(sid) => handleOpenSkill(sid)}
          />
        ) : activeTab === 'plan' ? (
          <PlanView
            lang={lang}
            dataset={dataset}
            progress={progress}
            onSetAutoPlan={setAutoPlan}
            onTogglePlanDaySkill={togglePlanDaySkill}
            onCreateCustomList={createCustomList}
            onToggleCustomListSkill={toggleCustomListSkill}
            onDeleteCustomList={deleteCustomList}
            onSetSkillStatus={setSkillStatus}
            onSetSkillNote={setSkillNote}
            onSetQuestionNote={setQuestionNote}
            onOpenLesson={handleOpenLesson}
            onOpenSkill={handleOpenSkill}
            onOpenQuestion={(qid) => openPracticeWith({ focusIds: [qid], syllabus461Only: false })}
          />
        ) : activeTab === 'practice' ? (
          <PracticeView
            lang={lang}
            dataset={dataset}
            progress={progress}
            filters={practiceFilters}
            onFiltersChange={setPracticeFilters}
            onSetRating={setQuestionRating}
            onClearRating={clearQuestionRating}
            onSetLastVisited={setLastQuestionId}
            onToggleBookmark={toggleBookmark}
            onMarkFoundationRead={markFoundationRead}
            onSetSkillStatus={setSkillStatus}
            onSetSkillNote={setSkillNote}
            onSetQuestionNote={setQuestionNote}
          />
        ) : activeTab === 'exams' ? (
          <ExamsView
            lang={lang}
            theme={progress.theme}
            dataset={dataset}
            examHistory={progress.examHistory}
            onRecordAttempt={recordExamAttempt}
            onReviewQuestions={(ids) => openPracticeWith({ focusIds: ids, syllabus461Only: false })}
          />
        ) : (
          <FormulasView
            lang={lang}
            dataset={dataset}
            onOpenChapter={(chapterId) => openPracticeWith({ chapterId })}
            onOpenChapterLesson={handleOpenChapterLesson}
          />
        )}
      </main>

      <Footer lang={lang} onStartPractice={() => navigateTab('practice')} />

      <GoalSetupModal
        lang={lang}
        open={Boolean(dataset) && (goalModalOpen || isFirstRun)}
        initialProfile={progress.profile}
        recentFinalsCount={progress.recentFinalsCount ?? 5}
        finalExams={dataset ? dataset.exams.filter((e) => e.examType === 'final') : []}
        isFirstRun={isFirstRun && !goalModalOpen}
        onSave={(nextProfile, nextRecentCount) => {
          let generatedPlan = undefined;
          if (dataset) {
            const old = progress.profile;
            const changedGoal =
              !progress.studyPlan?.autoPlan ||
              old?.goalTarget !== nextProfile.goalTarget ||
              old?.dailyGoal !== nextProfile.dailyGoal ||
              (old?.examDate ?? '') !== (nextProfile.examDate ?? '');
            if (changedGoal) {
              generatedPlan = generateDailySkillPlan(
                nextProfile.goalTarget,
                nextProfile.dailyGoal,
                nextProfile.examDate ?? '',
                dataset.skills,
                dataset.questions
              );
            }
          }
          saveProfile(nextProfile, nextRecentCount, generatedPlan);
          setGoalModalOpen(false);
        }}
        onClose={() => {
          if (isFirstRun) dismissOnboarding();
          setGoalModalOpen(false);
        }}
      />
    </div>
  );
}
