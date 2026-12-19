export type ScopeId = 'mid1' | 'mid2' | 'final';
export type ExamKind = 'mid1' | 'mid2' | 'final' | 'exercise' | 'hw';
export type ScopeFilter = 'all' | ScopeId | 'exercise';
export type NavTab = 'roadmap' | 'learn' | 'plan' | 'practice' | 'exams' | 'formulas';
export type ThemeMode = 'light' | 'dark';
export type Lang = 'ar' | 'en';
export type DashboardTargetMode = 'all' | 'mid1' | 'mid2' | 'final' | 'exercise' | 'last_x';
export type LearnerGoalTarget = 'all' | 'mid1' | 'mid2' | 'final';
export type QuestionSelfStatus = 'unseen' | 'mastered' | 'review' | 'hard';
export type SkillStudyStatus = 'not_started' | 'in_progress' | 'mastered';
export type PracticeSortOrder = 'recent' | 'priority';
export type RecencyFilter = 'all' | 'recent';

export interface TermDef {
  symbol: string;
  nameAr: string;
  nameEn: string;
  note?: string;
}

export interface QuickRefItem {
  categoryAr: string;
  categoryEn: string;
  labelAr: string;
  labelEn: string;
  tex: string;
}

export interface SkillTerm {
  en: string;
  ar: string;
  symbol?: string;
}

export interface SkillFormulaCard {
  labelAr: string;
  labelEn: string;
  tex: string;
  noteAr?: string;
}

export interface ChapterFoundation {
  summaryAr: string;
  summaryEn?: string;
  keyPointsAr: string[];
  keyPointsEn?: string[];
  examFocusAr: string;
  examFocusEn?: string;
}

export interface SkillWorkedExample {
  problemAr: string;
  problemEn?: string;
  stepsAr: string[];
  stepsEn?: string[];
  answerAr: string;
  answerEn?: string;
}

export interface SkillFoundation {
  conceptAr: string;
  conceptEn?: string;
  stepsAr: string[];
  stepsEn?: string[];
  pitfallAr: string;
  pitfallEn?: string;
  terms?: SkillTerm[];
  formulaCards?: SkillFormulaCard[];
  example: SkillWorkedExample;
}

export interface LessonTable {
  headers: string[];
  rows: string[][];
}

export interface LessonDefinition {
  kind: 'definition' | 'theorem' | 'law' | 'table';
  titleAr: string;
  titleEn: string;
  bodyAr: string;
  bodyEn?: string;
  tex?: string;
  table?: LessonTable;
  tableEn?: LessonTable;
  noteAr?: string;
  noteEn?: string;
}

export interface LessonWorkedExample {
  titleAr: string;
  titleEn?: string;
  sourceTag: string;
  sourceTagEn?: string;
  problem: string;
  problemEn?: string;
  figure?: string;
  table?: LessonTable;
  tableEn?: LessonTable;
  ideaAr: string;
  ideaEn?: string;
  stepsAr: string[];
  stepsEn?: string[];
  answerAr: string;
  answerEn?: string;
  checkAr?: string;
  checkEn?: string;
}

export interface SkillLesson {
  summaryAr: string;
  summaryEn: string;
  terms: SkillTerm[];
  definitions: LessonDefinition[];
  playbookAr: string[];
  playbookEn?: string[];
  workedExamples: LessonWorkedExample[];
  pitfallsAr: string[];
  pitfallsEn?: string[];
}

export interface LearnerProfile {
  name: string;
  goalTarget: LearnerGoalTarget;
  examDate?: string;
  dailyGoal: number;
  onboarded: boolean;
}

export interface ScopeConfig {
  id: ScopeId;
  titleAr: string;
  titleEn: string;
  chapters: string[];
  mockCount: number;
  durationMin: number;
}

export interface FormulaItem {
  labelAr: string;
  labelEn: string;
  tex: string;
  whenAr?: string;
  whenEn?: string;
  variables?: TermDef[];
}

export interface ChapterInfo {
  id: string;
  code: string;
  scope: ScopeId;
  sections: string;
  includedSections?: string;
  includedSectionsEn?: string;
  excludedSectionsAr?: string;
  excludedSectionsEn?: string;
  titleAr: string;
  titleEn: string;
  skillIds: string[];
  questionCount: number;
  repeatQuestionCount: number;
  mid1Count: number;
  mid2Count: number;
  finalCount: number;
  exerciseCount: number;
  formulas: FormulaItem[];
  glossary?: TermDef[];
  foundation?: ChapterFoundation;
}

export interface SkillInfo {
  id: string;
  chapterId: string;
  section: string;
  rosenSection?: string;
  malekRef?: string;
  malekRefEn?: string;
  includedInFinal: boolean;
  scope: ScopeId;
  titleAr: string;
  titleEn: string;
  formulas: string[];
  foundation?: SkillFoundation;
  lesson?: SkillLesson;
  allCount: number;
  mid1Count: number;
  mid2Count: number;
  finalCount: number;
  exerciseCount: number;
  distinctFinals: number;
  recentFinalCount: number;
  distinctRecentFinals: number;
  finalTier: 0 | 1 | 2 | 3 | 4;
  finalRank: number | null;
}

export interface ExamInfo {
  id: string;
  examType: ExamKind;
  term: string;
  titleAr: string;
  titleEn: string;
  questionCount: number;
  totalPoints: number;
  isCompletePaper: boolean;
  completenessNoteAr?: string;
  questionIds: string[];
  isRecent?: boolean;
}

export interface QuestionSubpart {
  label: string;
  text: string;
  points?: number;
}

export interface QuestionOccurrence {
  examId: string;
  term: string;
  qLabel: string;
}

export interface QuestionSolution {
  hintAr: string;
  hintEn?: string;
  methodLabel?: string;
  methodLabelEn?: string;
  formula?: string;
  stepsAr: string[];
  stepsEn?: string[];
  rubricAr?: string[];
  rubricEn?: string[];
  finalAr: string;
  finalEn?: string;
  trapAr?: string;
  trapEn?: string;
}

export interface QuestionItem {
  id: string;
  kind: 'written';
  examId: string;
  examType: ExamKind;
  term: string;
  qLabel: string;
  qOrder: number;
  points: number;
  chapterId: string;
  skillId: string;
  section: string;
  includedInFinal: boolean;
  isFinal: boolean;
  isRecent: boolean;
  stem: string;
  subparts?: QuestionSubpart[];
  stemFigures: string[];
  solutionFigures: string[];
  repeatCount: number;
  occurrences: QuestionOccurrence[];
  solution: QuestionSolution;
}

export interface Math151Dataset {
  meta: {
    totalQuestions: number;
    totalExams: number;
    completePapersCount: number;
    partialCollectionsCount: number;
    totalSkills: number;
    includedSkillsCount: number;
    excludedSkillsCount: number;
    totalWorkedExamples: number;
    totalMid1Questions: number;
    totalMid2Questions: number;
    totalFinalQuestions: number;
    totalExerciseQuestions: number;
    totalMid1Exams: number;
    totalMid2Exams: number;
    totalFinalExams: number;
    totalExerciseSets: number;
    recentFinalCount: number;
    totalRepeats: number;
    totalFigures: number;
    chaptersCovered: number;
    totalPoints: number;
    katexChecked: number;
  };
  quickReference: QuickRefItem[];
  scopes: ScopeConfig[];
  chapters: ChapterInfo[];
  skills: SkillInfo[];
  exams: ExamInfo[];
  questions: QuestionItem[];
}

export interface RatingEntry {
  status: Exclude<QuestionSelfStatus, 'unseen'>;
  attempts: number;
  updatedAt: string;
}

export type RubricGrade = 'full' | 'partial' | 'wrong';

export interface ExamAttemptRecord {
  id: string;
  title: string;
  mode: 'past' | 'mock';
  totalQuestions: number;
  earnedPoints: number;
  maxPoints: number;
  durationSec: number;
  completedAt: string;
}

export interface StudyPlanDay {
  dayIndex: number;
  date: string;
  isReviewDay: boolean;
  skillIds: string[];
  completedSkillIds: string[];
  targetQuestions: number;
}

export interface AutoStudyPlan {
  id: string;
  target: LearnerGoalTarget;
  dailyGoal: number;
  startDate: string;
  examDate: string;
  days: StudyPlanDay[];
  createdAt: string;
}

export interface CustomSkillList {
  id: string;
  name: string;
  skillIds: string[];
  completedSkillIds: string[];
}

export interface ProgressState {
  version: 1;
  theme: ThemeMode;
  lang?: Lang;
  ratings: Record<string, RatingEntry>;
  bookmarks: Record<string, boolean>;
  examHistory: ExamAttemptRecord[];
  lastQuestionId: string | null;
  dashboardTargetMode?: DashboardTargetMode;
  dashboardLastExamType?: ScopeId;
  dashboardLastCount?: number;
  recentFinalsCount?: number;
  profile?: LearnerProfile;
  foundationRead?: Record<string, boolean>;
  skillStatus?: Record<string, SkillStudyStatus>;
  skillNotes?: Record<string, string>;
  questionNotes?: Record<string, string>;
  dailyActivity?: Record<string, number>;
  studyPlan?: {
    autoPlan: AutoStudyPlan | null;
    customLists: CustomSkillList[];
  };
}

export interface PracticeFilterState {
  chapterId: string;
  skillId: string;
  examType: ScopeFilter;
  examId: string;
  recency: RecencyFilter;
  sortOrder: PracticeSortOrder;
  status: 'all' | 'unseen' | 'review' | 'hard' | 'mastered' | 'bookmarked';
  repeatsOnly: boolean;
  blindMode: boolean;
  syllabus461Only: boolean;
  focusIds?: string[];
  openFoundation?: boolean;
}
