# MATH 151 (ريض 151 — Discrete Mathematics) Study Platform — Living Plan

> **Status:** `COMPLETE — SYLLABUS-461 BILINGUAL EDITION + 16 COMPLETE EXAMS + GTM & FOOTER`
> **Workspace Root:** `c:\Users\f\Documents\cmds\New folder\!inprog\math151`
> **Source Materials:** `C:\Users\f\OneDrive - King Saud University\academic\448\ريض151`
> **Privacy Exclusion:** `Adobe Scan 17 Nov 2026.pdf` is strictly excluded (0 references verified in export & assets).

---

## 1. Context Synthesized from Sibling Platforms
- **From `phys103` (Primary UI/UX & Pipeline Architecture):**
  - Scientific-instrument restraint (`#FAFAF9`/`#FFFFFF` light, `#0B0F14`/`#131920` dark, `1px` borders, single cobalt accent `#1D4ED8`/`#3B82F6`). Zero glows, gradients, glassmorphism, streaks, or cheerleading copy.
  - Arabic RTL shell (`Tajawal`) with strictly LTR English/KaTeX equations and zero horizontal scrollbars on `.math-inline`.
  - 6 terse 1-word tabs fitting 390px mobile: `الخريطة`, `التعلم`, `الخطة`, `التدريب`, `الاختبارات`, `القوانين` (no `العملي` tab).
  - Personal goal/daily-progress strip, `مهام اليوم` synced daily plan, `الشفافية` completeness panel, `FoundationPanel` drawer with bilingual terms & worked examples, `check_katex.mjs` gate, GitHub Pages deploy workflow (`base: '/math151/'` + `404.html`).
- **From `math106` (Written-Math Pedagogy):**
  - Written multi-part free-response problems with explicit point values (`kind: 'written'`), progressive line-by-line solution reveal (`تلميح` → `الخطوة التالية` → `الحل الكامل`), Full-Mark Grading Rubric checklist, Common Pitfalls (`trapAr`), and self-rating bar (`متقن` / `مراجعة` / `صعب`).
  - Timed past exams with post-submission **Guided Rubric Self-Grading** (`كامل` / `جزئي` / `خطأ` → computed points score & per-chapter breakdown).

## 2. Official 6-Chapter / 26-Skill Taxonomy (`S1.1`–`S6.4`) — Aligned with `Math 151-New Syllabus-461.pdf`
- **Ch. 1 (`mid1`) — Propositional Logic & Quantifiers:** `S1.1`, `S1.2`, `S1.3`, `S1.4` (`1.1, 1.3, 1.4` included; `1.2, 1.5, 1.6` excluded)
- **Ch. 2 (`mid1`) — Methods of Proof & Induction:** `S2.1`, `S2.2`, `S2.3`, ~~`S2.4`~~ *(excluded `1.8`)*, `S2.5`, **`S2.6`** *(added `5.2` Strong Induction Q1–Q3)*
- **Ch. 3 (`mid2`) — Relations:** `S3.1`, `S3.2`, `S3.3`, `S3.4` (`9.1, 9.3, 9.5, 9.6` included, incl. inverse/complement & `6a≡b mod 5`)
- **Ch. 4 (`mid2`) — Graph Theory:** `S4.1`, `S4.2`, `S4.3`, `S4.4` (`10.1` no Graph Models, `10.2, 10.3, 10.4` incl. `r`-regular `|E|=nr/2` & `iso_pqrstu`)
- **Ch. 5 (`final`) — Trees:** `S5.1`, `S5.2` *(BST only)*, ~~`S5.3`~~ *(excluded `11.3`)*, `S5.4` *(incl. `span_abcdgh` root `g`)*
- **Ch. 6 (`final`) — Boolean Algebra:** `S6.1`, `S6.2` *(incl. duality `CPS(f)=[CSP(f^d)]^d`)*, `S6.3` *(up to p.835; no Quine–McCluskey/Don't-Cares)*, ~~`S6.4`~~ *(excluded `12.3`)*

**Final-Exam Included Skills:** `23` included + `3` optional/excluded (`S2.4`, `S5.3`, `S6.4`).

## 3. Milestone Tracker
| Phase | Milestone | Status |
|---|---|---|
| **1** | Scaffolding, config, `PLAN.md`, `check_katex.mjs`, `npm install` | **Done** |
| **2** | Render **11** exam/exercise PDFs (`142p`) + **8** standalone images & extract 22 lecture/syllabus PDFs (`773p`) | **Done** |
| **3** | Complete visual transcription & independent verification across **11 batches** (`278` raw records, incl. `batch_h_syllabus_461.json`, `batch_i_final_461.json`, `batch_j_final_462.json`, `batch_k_471_472_mid1.json` + bonus Finals + `23` KSU 1448H lecture gap-fillers) + **`83` unique WebP diagram crops** | **Done** |
| **4** | `26` rich textbook lessons (`pipeline/lessons/ch*.py`, **`100` fully-explained worked examples**), Syllabus-461 flags, full **EN overlay parity** (`pipeline/en_overlay/*.json`), repeat linking (`34` repeats), KaTeX gate (**`25,206` checked, `0` errors**), privacy check (**`0` leaks**), export (`234` verified Qs, `26` sources [`16` complete papers: 10 Finals (`41-1`–`47-2`), 5 Mid2 (`45-1`–`48-1`), 1 Mid1 (`47-2`); `10` partial/exercise sets], `public/data/math151.json`) | **Done** |
| **5** | React 18 + TS + Tailwind + KaTeX web app (`src/`, **6 views** centered on **`LearnView`**, full bilingual **AR/EN** toggle with RTL/LTR mirroring, **GTM `GTM-MJSQSJ38` + bilingual Footer**, `ExamsView` `solutionFigures` lightbox in submitted rubric view, and `MathText` fenced code-block + recursive `**bold**`/`` `code` ``/`$math$` tokenizer) | **Done** |
| **6** | `tsc --noEmit` (`0` errors), `vite build` (`dist/` verified, `83` WebPs), live Playwright QA v3 (`1280×800` & `390×844`, AR/EN, light & dark mode, all 26 lessons + all 5 new exams: **`0` Arabic leaks in EN mode**, `0` console errors, `0` HTTP `>=400`, `0px` overflow, `0` `.math-inline` scrollbars, `0` raw LaTeX/MD/tick leaks, **`19/19` new WebPs loaded / `0` broken images**) | **Done** |
| **7** | Per-question interactive **Whiteboard** (`src/components/QuestionWhiteboard.tsx` + `src/utils/whiteboardStore.ts`, `perfect-freehand` + HiDPI Canvas 2D + Pointer Events + IndexedDB auto-save, Apple Pencil palm rejection, Undo/Redo, Highlighter, Line, Eraser, PNG export, Fullscreen focus mode with question preview, right-wall clamp & frozen `fitScale` fix, 1:1 fullscreen `ResizeObserver` fix, wired into `PracticeView` & `ExamsView`). Verified via `tsc --noEmit`, `vite build`, and Playwright (`verify_whiteboard.py`: right-wall regression, fullscreen pixel alignment, reload persistence, per-question isolation, palm rejection, AR/EN light/dark, `390×844` mobile, `0` errors) | **Done** |
