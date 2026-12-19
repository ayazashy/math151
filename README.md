# MATH 151 (ريض 151) — منصة المذاكرة التفاعلية

A clean, bilingual (**Arabic RTL shell** + **strictly LTR English/KaTeX mathematics**) interactive study platform for King Saud University **MATH 151 (Discrete Mathematics)**.

## Features
- **Example-First Learning Pages (`التعلم`):** 26 full textbook lessons (**100 ready-to-read worked examples**, expanded by default) synthesized from official KSU slides and Dr. Malek Zein Al-Abidin's 1448H notes, complete with boxed definitions/theorems/laws/tables, step-by-step playbooks, common pitfalls, and diagrams.
- **Syllabus-461 Final-Exam Scope Alignment:** Default toggle (`منهج 461 للنهائي (23)`) filters Final plans, mocks, lessons, and practice strictly to `Math 151-New Syllabus-461.pdf` (including `S2.6` Strong Induction `5.2`), while keeping excluded sections (`S2.4` [1.8], `S5.3` [11.3], `S6.4` [12.3]) accessible as labeled optional references.
- **6 Chapters & 26 Skills (`S1.1`–`S6.4`):** Propositional Logic & Quantifiers, Methods of Proof & Induction (incl. Strong Induction), Relations, Graph Theory, Trees, and Boolean Algebra.
- **Written Past-Exam Practice:** **170 verified questions** across **21 sources** (11 complete exams) and **64 WebP diagram crops**, with **Hint → Step-by-Step → Full Solution**, **Full-Mark Grading Rubrics**, common pitfalls, zoomable diagram lightboxes, and self-rating (`متقن` / `مراجعة` / `صعب`).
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
