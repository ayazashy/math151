import React, { useEffect, useState } from 'react';
import { X } from 'lucide-react';
import { getText } from '../i18n';
import { todayLocalIso } from '../utils/planGenerator';
import type { ExamInfo, Lang, LearnerGoalTarget, LearnerProfile } from '../types';

interface GoalSetupModalProps {
  lang: Lang;
  open: boolean;
  initialProfile?: LearnerProfile;
  recentFinalsCount: number;
  finalExams: ExamInfo[];
  isFirstRun: boolean;
  onSave: (profile: LearnerProfile, recentFinalsCount: number) => void;
  onClose: () => void;
}

const TARGET_IDS: LearnerGoalTarget[] = ['final', 'mid2', 'mid1', 'all'];

export const GoalSetupModal: React.FC<GoalSetupModalProps> = ({
  lang,
  open,
  initialProfile,
  recentFinalsCount,
  finalExams,
  isFirstRun,
  onSave,
  onClose,
}) => {
  const t = getText(lang);
  const [name, setName] = useState(initialProfile?.name ?? '');
  const [goalTarget, setGoalTarget] = useState<LearnerGoalTarget>(initialProfile?.goalTarget ?? 'final');
  const [examDate, setExamDate] = useState(initialProfile?.examDate ?? '');
  const [dailyGoal, setDailyGoal] = useState(initialProfile?.dailyGoal ?? 8);
  const [recentCount, setRecentCount] = useState(recentFinalsCount);

  useEffect(() => {
    if (open) {
      setName(initialProfile?.name ?? '');
      setGoalTarget(initialProfile?.goalTarget ?? 'final');
      setExamDate(initialProfile?.examDate ?? '');
      setDailyGoal(initialProfile?.dailyGoal ?? 8);
      setRecentCount(recentFinalsCount);
    }
  }, [open, initialProfile, recentFinalsCount]);

  if (!open) return null;

  const maxFinals = Math.max(1, finalExams.length);

  return (
    <div
      role="dialog"
      aria-modal="true"
      className="fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4"
      onClick={onClose}
    >
      <div
        onClick={(e) => e.stopPropagation()}
        className="w-full max-w-md bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-700 rounded-md overflow-hidden"
      >
        <div className="px-4 py-3 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
          <h2 className="text-sm font-extrabold text-slate-900 dark:text-slate-100">
            {isFirstRun ? t.goalModal.titleFirst : t.goalModal.titleEdit}
          </h2>
          <button
            type="button"
            onClick={onClose}
            aria-label={t.goalModal.closeAria}
            className="p-1 rounded text-slate-500 hover:text-slate-900 dark:hover:text-slate-200 cursor-pointer"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <form
          onSubmit={(e) => {
            e.preventDefault();
            onSave(
              {
                name: name.trim(),
                goalTarget,
                examDate,
                dailyGoal: Math.max(1, Math.min(50, Number(dailyGoal) || 8)),
                onboarded: true,
              },
              Math.max(1, Math.min(maxFinals, Number(recentCount) || 5))
            );
          }}
          className="p-4 space-y-4 text-xs"
        >
          <div className="space-y-1.5">
            <label htmlFor="goal-name" className="block font-bold text-slate-700 dark:text-slate-300">
              {t.goalModal.nameLabel}
            </label>
            <input
              id="goal-name"
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder={t.goalModal.namePlaceholder}
              className="w-full px-3 py-2 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] text-slate-900 dark:text-slate-100 focus:outline-none focus:border-blue-700"
            />
          </div>

          <div className="space-y-1.5">
            <span className="block font-bold text-slate-700 dark:text-slate-300">{t.goalModal.scopeLabel}</span>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-1.5">
              {TARGET_IDS.map((id) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => setGoalTarget(id)}
                  className={`py-2 rounded border font-bold cursor-pointer ${
                    goalTarget === id
                      ? 'bg-blue-700 text-white border-blue-700'
                      : 'border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300'
                  }`}
                >
                  {t.goals[id]}
                </button>
              ))}
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div className="space-y-1.5">
              <label htmlFor="goal-daily" className="block font-bold text-slate-700 dark:text-slate-300">
                {t.goalModal.dailyGoalLabel}
              </label>
              <input
                id="goal-daily"
                type="number"
                min={1}
                max={50}
                value={dailyGoal}
                onChange={(e) => setDailyGoal(Number(e.target.value))}
                className="w-full px-3 py-2 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] font-mono text-slate-900 dark:text-slate-100"
              />
            </div>

            <div className="space-y-1.5">
              <label htmlFor="goal-date" className="block font-bold text-slate-700 dark:text-slate-300">
                {t.goalModal.examDateLabel}
              </label>
              <input
                id="goal-date"
                type="date"
                min={todayLocalIso()}
                value={examDate}
                onChange={(e) => setExamDate(e.target.value)}
                className="w-full px-2.5 py-2 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] font-mono text-slate-900 dark:text-slate-100"
              />
            </div>
          </div>

          <div className="space-y-1.5">
            <label htmlFor="goal-recent" className="block font-bold text-slate-700 dark:text-slate-300">
              {t.goalModal.recentFinalsLabel(maxFinals)}
            </label>
            <input
              id="goal-recent"
              type="number"
              min={1}
              max={maxFinals}
              value={recentCount}
              onChange={(e) => setRecentCount(Number(e.target.value))}
              className="w-28 px-3 py-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] font-mono text-slate-900 dark:text-slate-100"
            />
          </div>

          <div className="pt-2 border-t border-slate-200 dark:border-slate-800 flex items-center justify-end gap-2">
            <button
              type="button"
              onClick={onClose}
              className="px-3.5 py-2 rounded border border-slate-200 dark:border-slate-700 font-bold text-slate-700 dark:text-slate-300 cursor-pointer"
            >
              {t.goalModal.skip}
            </button>
            <button
              type="submit"
              data-save-goal="true"
              className="px-4 py-2 rounded bg-blue-700 hover:bg-blue-800 text-white font-bold cursor-pointer"
            >
              {t.goalModal.save}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
