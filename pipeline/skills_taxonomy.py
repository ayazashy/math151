# -*- coding: utf-8 -*-
"""
Official KSU MATH 151 (Discrete Mathematics) 6-Chapter / 26-Skill Taxonomy.
Strictly aligned with Math 151-New Syllabus-461.pdf (Rosen 7th ed.) + Dr. Malek 1448H files.

Final-Exam Included Skills: 23
Excluded from Final per Syllabus-461 (kept clearly tagged for completeness/Mid-1 reference):
  - S2.4 (Rosen 1.8: Proof by Cases & Exhaustive Proof)
  - S5.3 (Rosen 11.3: Tree Traversals & Expression Trees)
  - S6.4 (Rosen 12.3: Logic Gates & Combinational Circuits)
"""

SCOPES = [
    {
        "id": "mid1",
        "titleAr": "الاختبار النصفي الأول",
        "titleEn": "Midterm 1",
        "chapters": ["ch1", "ch2"],
        "mockCount": 5,
        "durationMin": 90,
    },
    {
        "id": "mid2",
        "titleAr": "الاختبار النصفي الثاني",
        "titleEn": "Midterm 2",
        "chapters": ["ch3", "ch4"],
        "mockCount": 6,
        "durationMin": 90,
    },
    {
        "id": "final",
        "titleAr": "الاختبار النهائي الشامل",
        "titleEn": "Final Exam",
        "chapters": ["ch1", "ch2", "ch3", "ch4", "ch5", "ch6"],
        "mockCount": 8,
        "durationMin": 180,
    },
]

CHAPTERS_META = [
    {
        "id": "ch1",
        "code": "Ch. 1",
        "scope": "mid1",
        "sections": "1.1, 1.3, 1.4",
        "includedSections": "1.1, 1.3, 1.4",
        "excludedSectionsAr": "غير داخل في النهائي: 1.2، 1.5، 1.6",
        "titleAr": "المنطق القضوي والكميات",
        "titleEn": "Propositional Logic & Quantifiers",
        "skillIds": ["S1.1", "S1.2", "S1.3", "S1.4"],
    },
    {
        "id": "ch2",
        "code": "Ch. 2",
        "scope": "mid1",
        "sections": "1.7, 5.1, 5.2",
        "includedSections": "1.7, 5.1, 5.2",
        "excludedSectionsAr": "غير داخل في النهائي: 1.8 (البرهان بالحالات والاستقصاء — S2.4)",
        "titleAr": "طرق البرهان والاستقراء",
        "titleEn": "Methods of Proof & Induction",
        "skillIds": ["S2.1", "S2.2", "S2.3", "S2.4", "S2.5", "S2.6"],
    },
    {
        "id": "ch3",
        "code": "Ch. 3",
        "scope": "mid2",
        "sections": "9.1, 9.3, 9.5, 9.6",
        "includedSections": "9.1, 9.3, 9.5, 9.6",
        "excludedSectionsAr": "غير داخل في النهائي: 9.2، 9.4",
        "titleAr": "العلاقات",
        "titleEn": "Relations",
        "skillIds": ["S3.1", "S3.2", "S3.3", "S3.4"],
    },
    {
        "id": "ch4",
        "code": "Ch. 4",
        "scope": "mid2",
        "sections": "10.1 – 10.4",
        "includedSections": "10.1 (دون Graph Models), 10.2, 10.3, 10.4",
        "excludedSectionsAr": "غير داخل في النهائي: Graph Models من 10.1، والأقسام 10.5–10.8",
        "titleAr": "نظرية الرسوم",
        "titleEn": "Graph Theory",
        "skillIds": ["S4.1", "S4.2", "S4.3", "S4.4"],
    },
    {
        "id": "ch5",
        "code": "Ch. 5",
        "scope": "final",
        "sections": "11.1, 11.2 (Ex.1), 11.4",
        "includedSections": "11.1, 11.2 (Ex.1 فقط: BST), 11.4",
        "excludedSectionsAr": "غير داخل في النهائي: 11.3 (اجتياز الأشجار والتعابير — S5.3) و 11.5",
        "titleAr": "الأشجار",
        "titleEn": "Trees",
        "skillIds": ["S5.1", "S5.2", "S5.3", "S5.4"],
    },
    {
        "id": "ch6",
        "code": "Ch. 6",
        "scope": "final",
        "sections": "12.1, 12.2, 12.4",
        "includedSections": "12.1, 12.2, 12.4 (حتى ص 835)",
        "excludedSectionsAr": "غير داخل في النهائي: 12.3 (البوابات والدوائر — S6.4) و Quine-McCluskey و Don't-Cares",
        "titleAr": "الجبر البولي",
        "titleEn": "Boolean Algebra",
        "skillIds": ["S6.1", "S6.2", "S6.3", "S6.4"],
    },
]

SKILLS_META = [
    # Ch 1 (All included per Syllabus-461: 1.1, 1.3, 1.4)
    {
        "id": "S1.1", "chapterId": "ch1", "section": "1.1", "rosenSection": "1.1", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #1-Propositional Logic (pp. 1–28)",
        "titleAr": "القضايا وجداول الصواب والروابط", "titleEn": "Propositions, Connectives & Truth Tables",
    },
    {
        "id": "S1.2", "chapterId": "ch1", "section": "1.1", "rosenSection": "1.1", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #1-Propositional Logic (pp. 29–36)",
        "titleAr": "العبارة الشرطية والعكس والمعكوس وعكس النقيض", "titleEn": "Conditionals: Converse, Inverse & Contrapositive",
    },
    {
        "id": "S1.3", "chapterId": "ch1", "section": "1.3", "rosenSection": "1.3", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #1-Propositional Logic (pp. 37–42) + logic_1.pdf",
        "titleAr": "التكافؤ المنطقي بدون جداول الصواب", "titleEn": "Logical Equivalences & Tautologies",
    },
    {
        "id": "S1.4", "chapterId": "ch1", "section": "1.4", "rosenSection": "1.4", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #(2) The Universal Quantifier",
        "titleAr": "المسندات والكميات ونفيها", "titleEn": "Predicates, Quantifiers & Negation",
    },
    # Ch 2 (Included: 1.7, 5.1, 5.2 | Excluded: 1.8 -> S2.4)
    {
        "id": "S2.1", "chapterId": "ch2", "section": "1.7", "rosenSection": "1.7", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #(3,1) (A) Direct proof",
        "titleAr": "البرهان المباشر", "titleEn": "Direct Proof",
    },
    {
        "id": "S2.2", "chapterId": "ch2", "section": "1.7", "rosenSection": "1.7", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #(3,1) (B) Proof by contraposition",
        "titleAr": "البرهان بعكس النقيض", "titleEn": "Proof by Contraposition",
    },
    {
        "id": "S2.3", "chapterId": "ch2", "section": "1.7", "rosenSection": "1.7", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 #(3.1) (C) Proof by Contradiction",
        "titleAr": "البرهان بالتناقض", "titleEn": "Proof by Contradiction",
    },
    {
        "id": "S2.4", "chapterId": "ch2", "section": "1.8", "rosenSection": "1.8", "scope": "mid1",
        "includedInFinal": False, "malekRef": "proofs_1.pdf (pp. 23–37) — غير داخل في النهائي",
        "titleAr": "البرهان بالحالات والاستقصاء", "titleEn": "Proof by Cases & Exhaustive Proof",
    },
    {
        "id": "S2.5", "chapterId": "ch2", "section": "5.1", "rosenSection": "5.1", "scope": "mid1",
        "includedInFinal": True, "malekRef": "2027 Math151 # (3.2) Mathematical Induction 1st Principle",
        "titleAr": "الاستقراء الرياضي — المبدأ الأول", "titleEn": "Mathematical Induction (1st Principle)",
    },
    {
        "id": "S2.6", "chapterId": "ch2", "section": "5.2", "rosenSection": "5.2", "scope": "mid1",
        "includedInFinal": True, "malekRef": "proofs_1.pdf (pp. 52–56) + Math 151-New Syllabus-461 Q1–Q3",
        "titleAr": "الاستقراء القوي — المبدأ الثاني", "titleEn": "Strong Induction (2nd Principle)",
    },
    # Ch 3 (All included per Syllabus-461: 9.1, 9.3, 9.5, 9.6)
    {
        "id": "S3.1", "chapterId": "ch3", "section": "9.1/9.3", "rosenSection": "9.1, 9.3", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #(4.1) Operations on Relations",
        "titleAr": "عمليات العلاقات والمصفوفات والرسوم الموجهة", "titleEn": "Operations, Inverse, Complement, Matrices & Digraphs",
    },
    {
        "id": "S3.2", "chapterId": "ch3", "section": "9.1/9.3", "rosenSection": "9.1, 9.3", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #(4.4) Properties of Relations",
        "titleAr": "خصائص العلاقات", "titleEn": "Properties of Relations",
    },
    {
        "id": "S3.3", "chapterId": "ch3", "section": "9.5", "rosenSection": "9.5", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #(4.2) Equivalence Relation",
        "titleAr": "علاقات التكافؤ وصفوف التكافؤ والتجزئة", "titleEn": "Equivalence Relations, Classes & Partitions",
    },
    {
        "id": "S3.4", "chapterId": "ch3", "section": "9.6", "rosenSection": "9.6", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #(4.3) Partial order Relation",
        "titleAr": "الترتيب الجزئي والكلي ومخطط هاس", "titleEn": "Partial & Total Orders and Hasse Diagrams",
    },
    # Ch 4 (All included per Syllabus-461: 10.1 defs, 10.2, 10.3, 10.4)
    {
        "id": "S4.1", "chapterId": "ch4", "section": "10.1/10.2", "rosenSection": "10.1, 10.2", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #5.1+5.2 Graph Terminology",
        "titleAr": "المصطلحات ومتتاليات الدرجات ومبرهنة المصافحة", "titleEn": "Graph Terminology, Degree Sequences & Handshaking",
    },
    {
        "id": "S4.2", "chapterId": "ch4", "section": "10.2", "rosenSection": "10.2", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #5.1+5.2 Special Types of Graphs",
        "titleAr": "الرسوم الخاصة وثنائية التجزئة والمتمم", "titleEn": "Special Graphs, r-Regular, Bipartite & Complements",
    },
    {
        "id": "S4.3", "chapterId": "ch4", "section": "10.3/10.4", "rosenSection": "10.3, 10.4", "scope": "mid2",
        "includedInFinal": True, "malekRef": "graph_1.pdf (pp. 34–65)",
        "titleAr": "مصفوفة التجاور والمسارات والترابط", "titleEn": "Adjacency Lists/Matrix, Paths & Connectivity",
    },
    {
        "id": "S4.4", "chapterId": "ch4", "section": "10.3", "rosenSection": "10.3", "scope": "mid2",
        "includedInFinal": True, "malekRef": "2027 Math151 #(5.3) Isomorphic Graphs",
        "titleAr": "تشاكل الرسوم", "titleEn": "Graph Isomorphism & Invariants",
    },
    # Ch 5 (Included: 11.1, 11.2 Ex.1, 11.4 | Excluded: 11.3 -> S5.3)
    {
        "id": "S5.1", "chapterId": "ch5", "section": "11.1", "rosenSection": "11.1", "scope": "final",
        "includedInFinal": True, "malekRef": "2027 Math151 #(5.5) Trees",
        "titleAr": "خصائص الأشجار وعلاقة الرؤوس والحواف", "titleEn": "Introduction to Trees & m-ary Formulas",
    },
    {
        "id": "S5.2", "chapterId": "ch5", "section": "11.2", "rosenSection": "11.2 (Ex.1)", "scope": "final",
        "includedInFinal": True, "malekRef": "2027 Math151 #(5.5) Trees & Search Trees + Tree.pdf",
        "titleAr": "الأشجار الثنائية وأشجار البحث الثنائية", "titleEn": "Binary Trees & Binary Search Trees (BST)",
    },
    {
        "id": "S5.3", "chapterId": "ch5", "section": "11.3", "rosenSection": "11.3", "scope": "final",
        "includedInFinal": False, "malekRef": "2027 Math151 #(5.6) Traversal — غير داخل في النهائي",
        "titleAr": "اجتياز الأشجار وأشجار التعابير", "titleEn": "Tree Traversals & Expression Trees",
    },
    {
        "id": "S5.4", "chapterId": "ch5", "section": "11.4", "rosenSection": "11.4", "scope": "final",
        "includedInFinal": True, "malekRef": "Tree.pdf (pp. 66–71) + Syllabus-461 p.2",
        "titleAr": "الأشجار الممتدة وبحث العمق والعرض", "titleEn": "Spanning Trees: DFS & BFS",
    },
    # Ch 6 (Included: 12.1, 12.2, 12.4 | Excluded: 12.3 -> S6.4)
    {
        "id": "S6.1", "chapterId": "ch6", "section": "12.1", "rosenSection": "12.1", "scope": "final",
        "includedInFinal": True, "malekRef": "(6) BOOLEAN ALGEBRAS 2023 + boolean algebra_0.pdf",
        "titleAr": "الدوال البولية وقوانين الجبر والثنائية", "titleEn": "Boolean Functions, Table 5 Identities & Duality",
    },
    {
        "id": "S6.2", "chapterId": "ch6", "section": "12.2", "rosenSection": "12.2", "scope": "final",
        "includedInFinal": True, "malekRef": "Syllabus-461 p.3 + boolean algebra_0.pdf",
        "titleAr": "الصيغ القانونية CSP و CPS", "titleEn": "Canonical Forms: CSP & CPS (Table + Duality)",
    },
    {
        "id": "S6.3", "chapterId": "ch6", "section": "12.4", "rosenSection": "12.4", "scope": "final",
        "includedInFinal": True, "malekRef": "boolean algebra_0.pdf (pp. 38–51) + Syllabus-461",
        "titleAr": "خرائط كارنو والتبسيط MSP", "titleEn": "Karnaugh Maps & MSP Minimization",
    },
    {
        "id": "S6.4", "chapterId": "ch6", "section": "12.3", "rosenSection": "12.3", "scope": "final",
        "includedInFinal": False, "malekRef": "boolean algebra_0.pdf (pp. 31–37) — غير داخل في النهائي",
        "titleAr": "البوابات والدوائر المنطقية", "titleEn": "Logic Gates & Combinational Circuits",
    },
]

VALID_CHAPTER_IDS = {c["id"] for c in CHAPTERS_META}
VALID_SKILL_MAP = {s["id"]: s for s in SKILLS_META}
