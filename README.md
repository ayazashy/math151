# MATH 151 (ريض 151) — منصة المذاكرة التفاعلية

A clean, fully bilingual (**AR/EN** toggle with RTL/LTR mirroring and **strictly LTR English/KaTeX mathematics**) interactive study platform for King Saud University **MATH 151 (Discrete Mathematics)**.

## Features
- **Example-First Learning Pages (`التعلم`):** 26 full textbook lessons (**100 ready-to-read worked examples**, expanded by default) synthesized from official KSU slides and Dr. Malek Zein Al-Abidin's 1448H notes, complete with boxed definitions/theorems/laws/tables, step-by-step playbooks, common pitfalls, and diagrams.
- **Syllabus-461 Final-Exam Scope Alignment:** Default toggle (`منهج 461 للنهائي (23)`) filters Final plans, mocks, lessons, and practice strictly to `Math 151-New Syllabus-461.pdf` (including `S2.6` Strong Induction `5.2`), while keeping excluded sections (`S2.4` [1.8], `S5.3` [11.3], `S6.4` [12.3]) accessible as labeled optional references.
- **6 Chapters & 26 Skills (`S1.1`–`S6.4`):** Propositional Logic & Quantifiers, Methods of Proof & Induction (incl. Strong Induction), Relations, Graph Theory, Trees, and Boolean Algebra.
- **Written Past-Exam Practice:** **234 verified questions** (from 278 raw records, 34 repeated across sources) across **26 sources** (**16 complete papers**: 10 Finals [`1441-1`–`1447-2`], 5 Mid2 [`1445-1`–`1448-1`], 1 Mid1 [`1447-2`]; plus 10 partial/exercise collections) and **83 WebP diagram crops** (**25,206 KaTeX checks, 0 errors**), with **Hint → Step-by-Step → Full Solution**, **Full-Mark Grading Rubrics**, common pitfalls, zoomable stem & solution diagram lightboxes, and self-rating (`متقن` / `مراجعة` / `صعب`).
- **Full Bilingual Parity & Analytics:** Pure English content overlay across all 26 lessons, foundations, and solutions when switched to EN mode, paired with a consistent bilingual footer and Google Tag Manager (`GTM-MJSQSJ38`).
- **Per-Question Interactive Whiteboard (`السبورة` / `Whiteboard`):** Dedicated HiDPI HTML5 canvas powered by `perfect-freehand` embedded below every question in **Practice** and **Exams** (with `"My whiteboard work"` review during self-grading). Supports pressure-sensitive styluses (Apple Pencil / iPad / phones / mouse), **Pen-only** palm rejection, hardware stylus erasers, Pen / Highlighter / Line / Eraser tools, 6 adaptive theme colors, Dots/Grid/Blank paper, expandable height (`+ Space`), Undo/Redo, 2-step Clear (reversible), PNG export, Fullscreen focus mode with collapsible question preview, and automatic **IndexedDB** persistence per question (never wiped on progress reset).
- **Study Plan, Exams & Reference Sheet:** Auto-generated daily skill checklist (`ترحيل المتأخر`), custom revision lists, timed past exams & mock exams with **Guided Rubric Self-Grading**, bilingual quick reference formulas, and JSON backup/restore in `localStorage`.

## Local Development

```bash
npm install
npm run dev
npm run typecheck
npm run build
```

## GitHub Pages Deployment
Pushes to `main` build `./dist` (`base: '/math151/'` with `404.html` SPA fallback) and deploy via `.github/workflows/deploy.yml`.
