import React, { useRef, useState } from 'react';
import { Download, Languages, Moon, RotateCcw, Sun, Upload, User } from 'lucide-react';
import { getText } from '../i18n';
import type { Lang, NavTab, ThemeMode } from '../types';

interface TopNavProps {
  activeTab: NavTab;
  onTabChange: (tab: NavTab) => void;
  learnerName?: string;
  onOpenGoalModal: () => void;
  theme: ThemeMode;
  onToggleTheme: () => void;
  lang: Lang;
  onToggleLang: () => void;
  onExportJson: () => string;
  onImportJson: (raw: string, mode: 'merge' | 'replace') => boolean;
  onResetProgress: () => void;
}

const TAB_IDS: NavTab[] = ['roadmap', 'learn', 'plan', 'practice', 'exams', 'formulas'];

export const TopNav: React.FC<TopNavProps> = ({
  activeTab,
  onTabChange,
  learnerName,
  onOpenGoalModal,
  theme,
  onToggleTheme,
  lang,
  onToggleLang,
  onExportJson,
  onImportJson,
  onResetProgress,
}) => {
  const [backupOpen, setBackupOpen] = useState(false);
  const [backupMsg, setBackupMsg] = useState('');
  const fileRef = useRef<HTMLInputElement | null>(null);
  const t = getText(lang);

  const handleDownload = () => {
    const json = onExportJson();
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `math151_progress_${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    setBackupMsg(t.topNav.exported);
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const ok = onImportJson(String(reader.result || ''), 'merge');
      setBackupMsg(ok ? t.topNav.merged : t.topNav.invalidFile);
    };
    reader.readAsText(file);
    e.target.value = '';
  };

  return (
    <header className="sticky top-0 z-40 bg-white dark:bg-[#131920] border-b border-slate-200 dark:border-slate-800">
      <div className="max-w-6xl mx-auto h-14 px-3 sm:px-5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-3 sm:gap-5 min-w-0">
          <button
            type="button"
            onClick={() => onTabChange('roadmap')}
            className="font-extrabold text-base tracking-tight text-slate-900 dark:text-slate-100 whitespace-nowrap cursor-pointer"
          >
            {t.brand}
          </button>

          <nav className="hidden sm:flex items-center gap-1">
            {TAB_IDS.map((id) => {
              const active = activeTab === id;
              return (
                <button
                  key={id}
                  type="button"
                  data-nav-tab={id}
                  onClick={() => onTabChange(id)}
                  className={`h-14 px-2.5 text-sm whitespace-nowrap border-b-2 cursor-pointer ${
                    active
                      ? 'border-blue-700 dark:border-blue-400 text-blue-700 dark:text-blue-400 font-bold'
                      : 'border-transparent text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200 font-medium'
                  }`}
                >
                  {t.nav[id]}
                </button>
              );
            })}
          </nav>
        </div>

        <div className="flex items-center gap-1.5 relative shrink-0">
          <button
            type="button"
            data-open-goal="nav"
            onClick={onOpenGoalModal}
            className="inline-flex items-center gap-1 px-2 py-1.5 rounded text-xs font-bold border border-slate-200 dark:border-slate-700 text-slate-800 dark:text-slate-200 hover:border-blue-700 dark:hover:border-blue-400 cursor-pointer whitespace-nowrap max-w-[96px] sm:max-w-[116px] truncate"
          >
            <User className="w-3.5 h-3.5 shrink-0 text-blue-700 dark:text-blue-400" />
            <span className="truncate">{learnerName || t.topNav.goalFallback}</span>
          </button>

          <button
            type="button"
            onClick={() => {
              setBackupMsg('');
              setBackupOpen((v) => !v);
            }}
            className="px-2 py-1.5 rounded text-xs font-semibold border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-700 dark:hover:border-blue-400 cursor-pointer whitespace-nowrap"
          >
            {t.topNav.backup}
          </button>

          <button
            type="button"
            data-lang-toggle="true"
            onClick={onToggleLang}
            aria-label={t.topNav.switchLangAria}
            title={t.topNav.switchLangAria}
            className="inline-flex items-center gap-1 px-2 py-1.5 rounded text-xs font-bold border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-700 dark:hover:border-blue-400 cursor-pointer whitespace-nowrap"
          >
            <Languages className="w-3.5 h-3.5 text-blue-700 dark:text-blue-400" />
            <span>{t.topNav.switchLangLabel}</span>
          </button>

          <button
            type="button"
            onClick={onToggleTheme}
            aria-label={t.topNav.toggleTheme}
            className="p-1.5 rounded border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 hover:border-blue-700 dark:hover:border-blue-400 cursor-pointer"
          >
            {theme === 'dark' ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
          </button>

          {backupOpen && (
            <div className="absolute end-0 top-12 w-52 bg-white dark:bg-[#131920] border border-slate-200 dark:border-slate-700 rounded-md p-2.5 z-50 space-y-2">
              <button
                type="button"
                onClick={handleDownload}
                className="w-full flex items-center justify-between px-2.5 py-1.5 rounded text-xs font-semibold text-slate-800 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
              >
                <span>{t.topNav.exportJson}</span>
                <Download className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => fileRef.current?.click()}
                className="w-full flex items-center justify-between px-2.5 py-1.5 rounded text-xs font-semibold text-slate-800 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
              >
                <span>{t.topNav.importJson}</span>
                <Upload className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => {
                  onResetProgress();
                  setBackupMsg(t.topNav.resetDone);
                }}
                className="w-full flex items-center justify-between px-2.5 py-1.5 rounded text-xs font-semibold text-red-700 dark:text-red-400 hover:bg-red-50 dark:hover:bg-red-950/40 cursor-pointer"
              >
                <span>{t.topNav.resetProgress}</span>
                <RotateCcw className="w-3.5 h-3.5" />
              </button>
              {backupMsg && <p className="text-[11px] font-semibold text-blue-700 dark:text-blue-400 px-2">{backupMsg}</p>}
              <input ref={fileRef} type="file" accept=".json,application/json" className="hidden" onChange={handleFileChange} />
            </div>
          )}
        </div>
      </div>

      {/* Mobile navigation row — 6 terse 1-word tabs fit cleanly on 390px */}
      <nav className="sm:hidden grid grid-cols-6 border-t border-slate-200 dark:border-slate-800">
        {TAB_IDS.map((id) => {
          const active = activeTab === id;
          return (
            <button
              key={`mob-${id}`}
              type="button"
              data-nav-tab={id}
              onClick={() => onTabChange(id)}
              className={`py-2.5 px-0.5 text-[10.5px] text-center border-b-2 cursor-pointer whitespace-nowrap truncate ${
                active
                  ? 'border-blue-700 dark:border-blue-400 text-blue-700 dark:text-blue-400 font-bold'
                  : 'border-transparent text-slate-600 dark:text-slate-400 font-medium'
              }`}
            >
              {t.nav[id]}
            </button>
          );
        })}
      </nav>
    </header>
  );
};
