# -*- coding: utf-8 -*-
"""
Rich KSU MATH 151 (Discrete Mathematics) Foundations, Bilingual Glossaries,
Formulas/Laws, Quick Reference Sheet & Worked Examples for all 6 Chapters and 25 Skills.
"""

QUICK_REFERENCE = [
    {"categoryAr": "المنطق", "categoryEn": "Logic", "labelAr": "دي مورجان", "labelEn": "De Morgan's Laws",
     "tex": r"\neg(p \land q) \equiv \neg p \lor \neg q, \quad \neg(p \lor q) \equiv \neg p \land \neg q"},
    {"categoryAr": "المنطق", "categoryEn": "Logic", "labelAr": "الشرطية", "labelEn": "Conditional Equivalence",
     "tex": r"p \to q \equiv \neg p \lor q \equiv \neg q \to \neg p"},
    {"categoryAr": "المنطق", "categoryEn": "Logic", "labelAr": "ثنائية الشرط", "labelEn": "Biconditional",
     "tex": r"p \leftrightarrow q \equiv (p \to q) \land (q \to p) \equiv (p \land q) \lor (\neg p \land \neg q)"},
    {"categoryAr": "المنطق", "categoryEn": "Logic", "labelAr": "التوزيع", "labelEn": "Distributive Laws",
     "tex": r"p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)"},
    {"categoryAr": "المنطق", "categoryEn": "Logic", "labelAr": "الامتصاص", "labelEn": "Absorption Laws",
     "tex": r"p \lor (p \land q) \equiv p, \quad p \land (p \lor q) \equiv p"},
    {"categoryAr": "المنطق", "categoryEn": "Logic", "labelAr": "نفي الكميات", "labelEn": "Quantifier Negation",
     "tex": r"\neg \forall x\, P(x) \equiv \exists x\, \neg P(x), \quad \neg \exists x\, P(x) \equiv \forall x\, \neg P(x)"},
    {"categoryAr": "البرهان", "categoryEn": "Proofs", "labelAr": "البرهان المباشر", "labelEn": "Direct Proof",
     "tex": r"\text{Assume } p \implies \dots \implies q"},
    {"categoryAr": "البرهان", "categoryEn": "Proofs", "labelAr": "عكس النقيض", "labelEn": "Contraposition",
     "tex": r"\text{Assume } \neg q \implies \dots \implies \neg p"},
    {"categoryAr": "البرهان", "categoryEn": "Proofs", "labelAr": "التناقض", "labelEn": "Contradiction",
     "tex": r"\text{Assume } p \land \neg q \implies \bot"},
    {"categoryAr": "الاستقراء", "categoryEn": "Induction", "labelAr": "الاستقراء القوي", "labelEn": "Strong Induction (5.2)",
     "tex": r"\big[P(n_0)\land\dots\land P(n_1) \land \forall k\ge n_1\,((\forall j\le k,\,P(j))\to P(k+1))\big]\implies \forall n\ge n_0\,P(n)"},
    {"categoryAr": "الرسوم", "categoryEn": "Graphs", "labelAr": "مبرهنة المصافحة والمنتظم", "labelEn": "Handshaking & r-Regular",
     "tex": r"\sum_{v \in V} \deg(v) = 2|E|, \quad |E(G)|=\frac{nr}{2}"},
    {"categoryAr": "الأشجار", "categoryEn": "Trees", "labelAr": "حواف الشجرة", "labelEn": "Tree Edges",
     "tex": r"e = v - 1, \quad n = mi + 1"},
    {"categoryAr": "البولي", "categoryEn": "Boolean", "labelAr": "ثنائية بول و CPS", "labelEn": "De Morgan & Duality CPS",
     "tex": r"\overline{x + y} = \bar{x}\bar{y}, \quad \operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d"},
]

CHAPTER_DATA = {
    "ch1": {
        "foundation": {
            "summaryAr": r"يدرس هذا الفصل القضايا المنطقية والروابط ($\neg, \land, \lor, \to, \leftrightarrow$)، وجداول الصواب، وقوانين التكافؤ المنطقي، ثم المسندات والكميات الكلية ($\forall$) والوجودية ($\exists$) ونفيها.",
            "keyPointsAr": [
                "القضية جملة خبرية تحمل قيمة صواب واحدة فقط ($T$ أو $F$).",
                r"العبارة الشرطية $p \to q$ تكون خاطئة في حالة واحدة فقط: $p=T$ و $q=F$.",
                "في إثبات التكافؤ بدون جداول الصواب، استخدم القوانين القياسية واذكر اسم كل قانون خطوة بخطوة.",
                r"عند نفي الكميات: يتبدل $\forall \leftrightarrow \exists$ ويدخل النفي إلى داخل المسند."
            ],
            "examFocusAr": "يكثر في النهائي سؤال: «Without using truth tables, show that...» لإثبات تكافؤ منطقي أو أن عبارة ما $Tautology$."
        },
        "glossary": [
            {"symbol": r"\neg p", "nameAr": "نفي", "nameEn": "Negation (NOT)"},
            {"symbol": r"p \land q", "nameAr": "عطف (و)", "nameEn": "Conjunction (AND)"},
            {"symbol": r"p \lor q", "nameAr": "فصل (أو)", "nameEn": "Disjunction (OR)"},
            {"symbol": r"p \to q", "nameAr": "عبارة شرطية", "nameEn": "Conditional (Implies)"},
            {"symbol": r"p \leftrightarrow q", "nameAr": "ثنائية الشرط", "nameEn": "Biconditional (iff)"},
            {"symbol": r"\equiv", "nameAr": "تكافؤ منطقي", "nameEn": "Logical Equivalence"},
            {"symbol": r"\forall x", "nameAr": "لكل (كمية كلية)", "nameEn": "Universal Quantifier"},
            {"symbol": r"\exists x", "nameAr": "يوجد (كمية وجودية)", "nameEn": "Existential Quantifier"},
            {"symbol": r"\mathbf{T} / \mathbf{F}", "nameAr": "تحصيل حاصل / تناقض", "nameEn": "Tautology / Contradiction"},
        ],
        "formulas": [
            {"labelAr": "الشرطية والعكس وعكس النقيض", "labelEn": "Converse, Inverse & Contrapositive",
             "tex": r"\text{Original: } p\to q,\quad \text{Converse: } q\to p,\quad \text{Inverse: } \neg p\to \neg q,\quad \text{Contrapositive: } \neg q\to \neg p",
             "whenAr": "الأصلية تكافئ عكس النقيض دائماً، والعكس يكافئ المعكوس."},
            {"labelAr": "قانونا دي مورجان والنفي المزدوج", "labelEn": "De Morgan & Double Negation",
             "tex": r"\neg(\neg p)\equiv p,\qquad \neg(p\land q)\equiv \neg p\lor\neg q,\qquad \neg(p\lor q)\equiv \neg p\land\neg q"},
            {"labelAr": "تفكيك الشرطية وثنائية الشرط", "labelEn": "Conditional & Biconditional Laws",
             "tex": r"p\to q \equiv \neg p\lor q,\qquad p\leftrightarrow q \equiv (p\land q)\lor(\neg p\land\neg q)"},
            {"labelAr": "الهوية والهيمنة والنفي", "labelEn": "Identity, Domination & Negation",
             "tex": r"p\land \mathbf{T}\equiv p,\; p\lor \mathbf{F}\equiv p,\; p\lor \mathbf{T}\equiv \mathbf{T},\; p\land \mathbf{F}\equiv \mathbf{F},\; p\lor\neg p\equiv\mathbf{T},\; p\land\neg p\equiv\mathbf{F}"},
        ],
    },
    "ch2": {
        "foundation": {
            "summaryAr": "يركز هذا الفصل على أساليب البرهان الرياضي الأساسية: المباشر، عكس النقيض، التناقض، البرهان بالحالات، والاستقراء الرياضي (المبدأ الأول) للمتتابعات والقسمة والمتباينات.",
            "keyPointsAr": [
                r"تعريف الزوجي $n=2k$ والفردي $n=2k+1$ وقابلية القسمة $a\mid b \iff b=ka$ حيث $k\in\mathbb{Z}$.",
                r"في عكس النقيض نثبت $\neg q \to \neg p$ بدلاً من $p \to q$.",
                r"في التناقض نفرض $p \land \neg q$ حتى نصل إلى تناقض صريح.",
                "الاستقراء الرياضي يتطلب: (1) صياغة $P(n)$، (2) خطوة الأساس، (3) فرض $P(k)$، (4) إثبات $P(k+1)$ مع الإشارة لمكان استخدام الفرض."
            ],
            "examFocusAr": "الاستقراء الرياضي (4 درجات) وبرهان مباشر أو بالتناقض (2–3 درجات) من أكثر أسئلة النهائي ثباتاً في 151 ريض."
        },
        "glossary": [
            {"symbol": r"a \mid b", "nameAr": "يقسم", "nameEn": "a divides b (b=ka)"},
            {"symbol": r"\mathbb{Z}", "nameAr": "الأعداد الصحيحة", "nameEn": "Integers"},
            {"symbol": r"\mathbb{N}", "nameAr": "الأعداد الطبيعية", "nameEn": "Natural Numbers"},
            {"symbol": r"\mathbb{Q}", "nameAr": "الأعداد النسبية", "nameEn": "Rational Numbers"},
            {"symbol": r"P(n_0)", "nameAr": "خطوة الأساس", "nameEn": "Basis Step"},
            {"symbol": r"P(k)\implies P(k+1)", "nameAr": "الخطوة الاستقرائية", "nameEn": "Inductive Step"},
        ],
        "formulas": [
            {"labelAr": "تعريفات الأعداد الأساسية", "labelEn": "Core Number Definitions",
             "tex": r"n\text{ even}\iff n=2k,\quad n\text{ odd}\iff n=2k+1,\quad a\mid b\iff \exists k\in\mathbb{Z},\; b=ka"},
            {"labelAr": "قالب البرهان بالاستقراء الرياضي", "labelEn": "Mathematical Induction Template",
             "tex": r"\big[P(n_0) \land \forall k\ge n_0\,(P(k)\to P(k+1))\big] \implies \forall n\ge n_0\, P(n)",
             "whenAr": r"تأكد من بدء الأساس بالعدد المذكور في نص السؤال ($n\ge 0$ أو $n\ge 1$ أو $n\ge 3$)."},
        ],
    },
    "ch3": {
        "foundation": {
            "summaryAr": r"يتناول الفصل العلاقات الثنائية وطرق تمثيلها (أزواج مرتبة، مصفوفة، رسم موجه)، والعمليات عليها ($R^{-1}, R\circ S, R^2$)، والخصائص الأربع، ثم علاقات التكافؤ والترتيب الجزئي ومخطط هاس.",
            "keyPointsAr": [
                r"انعكاسية: كل $(a,a)\in R$. متماثلة: $(a,b)\in R\Rightarrow (b,a)\in R$. ضد متماثلة: $(a,b),(b,a)\in R\Rightarrow a=b$. متعدية: $(a,b),(b,c)\in R\Rightarrow (a,c)\in R$.",
                "علاقة التكافؤ = انعكاسية + متماثلة + متعدية. صفوف التكافؤ تشكّل تجزئة للمجموعة.",
                "الترتيب الجزئي = انعكاسية + ضد متماثلة + متعدية. الترتيب الكلي يتطلب مقارنة كل عنصرين.",
                "مخطط هاس يُحذف فيه الحلقات الذاتية وأسهم التعدي وتُوجّه الروابط للأعلى."
            ],
            "examFocusAr": "في النصفي الثاني والنهائي: تحديد الخصائص الأربع، إثبات علاقة تكافؤ وإيجاد صفوفها، ومخطط هاس وعكسية قراءته."
        },
        "glossary": [
            {"symbol": r"R \subseteq A\times B", "nameAr": "علاقة ثنائية", "nameEn": "Binary Relation"},
            {"symbol": r"R^{-1}", "nameAr": "العلاقة العكسية", "nameEn": "Inverse Relation"},
            {"symbol": r"S \circ R", "nameAr": "تركيب العلاقات", "nameEn": "Composition"},
            {"symbol": r"[a]_R", "nameAr": "صف التكافؤ", "nameEn": "Equivalence Class"},
            {"symbol": r"(A, \preceq)", "nameAr": "مجموعة مرتبة جزئياً", "nameEn": "Poset"},
            {"symbol": r"M_R", "nameAr": "مصفوفة العلاقة", "nameEn": "Relation Matrix"},
        ],
        "formulas": [
            {"labelAr": "تركيب العلاقات", "labelEn": "Composition of Relations",
             "tex": r"(a,c)\in S\circ R \iff \exists b\in B:\; (a,b)\in R \land (b,c)\in S",
             "whenAr": r"انتبه لترتيب القراءة: في $S\circ R$ نطبق $R$ أولاً ثم $S$."},
            {"labelAr": "معايير المصفوفة للخصائص", "labelEn": "Matrix Criteria for Properties",
             "tex": r"\text{Refl: } m_{ii}=1;\quad \text{Sym: } M_R = M_R^T;\quad \text{Antisym: } m_{ij}=1\;(i\neq j)\Rightarrow m_{ji}=0"},
            {"labelAr": "مصفوفة التركيب (ضرب بولي)", "labelEn": "Boolean Matrix Product",
             "tex": r"M_{S\circ R} = M_R \odot M_S"},
            {"labelAr": "العلاقة العكسية والمتممة", "labelEn": "Inverse & Complementary Relation (9.1)",
             "tex": r"R^{-1}=\{(b,a):(a,b)\in R\},\qquad \bar{R}=(A\times B)-R"},
        ],
    },
    "ch4": {
        "foundation": {
            "summaryAr": r"يدرس هذا الفصل نظرية الرسوم غير الموجهة: درجات الرؤوس ومبرهنة المصافحة، الرسوم الخاصة ($K_n, C_n, W_n, K_{m,n}$)، متمم الرسم، مصفوفة التجاور، ثنائية التجزئة، وتشاكُل الرسوم ($G\cong H$).",
            "keyPointsAr": [
                "مجموع درجات جميع الرؤوس يساوي $2|E|$، لذا عدد الرؤوس ذات الدرجة الفردية زوجي دائماً.",
                "الرسم يكون ثنائي التجزئة إذا وفقط إذا لم يحتوِ على دورة ذات طول فردي.",
                "لإثبات عدم التشاكل يكفي إيجاد لامتغير (Invariant) مختلف: عدد الرؤوس، الحواف، متتالية الدرجات، طول الدورات، أو الترابط.",
                r"لإثبات التشاكل يجب إعطاء دالة تقابل $f:V(G)\to V(H)$ والتحقق من حفظ جميع الحواف (أو مطابقة مصفوفة التجاور)."
            ],
            "examFocusAr": r"مسائل متتاليات الدرجات، فحص $K_{m,n}$ وثنائية التجزئة، المتمم $\overline{G}$، ومقارنة التشاكل تتكرر في كل اختبار تقريباً."
        },
        "glossary": [
            {"symbol": r"\deg(v)", "nameAr": "درجة الرأس", "nameEn": "Degree of vertex"},
            {"symbol": r"K_n", "nameAr": "رسم كامل", "nameEn": "Complete Graph"},
            {"symbol": r"K_{m,n}", "nameAr": "كامل ثنائي التجزئة", "nameEn": "Complete Bipartite"},
            {"symbol": r"\overline{G}", "nameAr": "متمم الرسم", "nameEn": "Complement Graph"},
            {"symbol": r"G \cong H", "nameAr": "رسمين متشاكلين", "nameEn": "Isomorphic Graphs"},
            {"symbol": r"A_G", "nameAr": "مصفوفة التجاور", "nameEn": "Adjacency Matrix"},
        ],
        "formulas": [
            {"labelAr": "مبرهنة المصافحة", "labelEn": "Handshaking Theorem",
             "tex": r"\sum_{v\in V} \deg(v) = 2|E|"},
            {"labelAr": "عدد حواف الرسوم الخاصة", "labelEn": "Edges of Special Graphs",
             "tex": r"|E(K_n)| = \frac{n(n-1)}{2},\quad |E(K_{m,n})| = mn,\quad |E(C_n)| = n,\quad |E(W_n)| = 2n"},
            {"labelAr": "متمم الرسم البسيط", "labelEn": "Complement Graph Edges",
             "tex": r"|E(\overline{G})| = \frac{n(n-1)}{2} - |E(G)|,\qquad \deg_{\overline{G}}(v) = (n-1) - \deg_G(v)"},
        ],
    },
    "ch5": {
        "foundation": {
            "summaryAr": "يتناول الفصل الأشجار كرسوم مترابطة بلا دورات، وقوانين الرؤوس والحواف والأشجار $m$-آرية الكاملة، وأشجار البحث الثنائية (BST)، وطرق الاجتياز الثلاث (Pre/In/Postorder)، وأشجار التعابير، والأشجار الممتدة (DFS و BFS).",
            "keyPointsAr": [
                "كل شجرة بـ $v$ رأساً لها $e = v - 1$ حافة.",
                "في الشجرة $m$-آرية الكاملة: $n = mi + 1$ و $l = (m-1)i + 1$ حيث $i$ الرؤوس الداخلية و $l$ الأوراق.",
                "ترتيب الاجتياز: Preorder (جذر–يسار–يمين)، Inorder (يسار–جذر–يمين)، Postorder (يسار–يمين–جذر).",
                "في BST: العناصر الأصغر في الشجرة الفرعية اليسرى، والأكبر في اليمنى."
            ],
            "examFocusAr": "في النهائي دائماً: بناء BST لكلمات، اجتياز شجرة مجذرة، تمثيل تعبير حسابي (Prefix/Infix/Postfix)، وبحث DFS/BFS."
        },
        "glossary": [
            {"symbol": r"e = v-1", "nameAr": "حواف الشجرة", "nameEn": "Edges of a tree"},
            {"symbol": r"i,\, l", "nameAr": "رؤوس داخلية / أوراق", "nameEn": "Internal vertices / Leaves"},
            {"symbol": r"\text{BST}", "nameAr": "شجرة بحث ثنائية", "nameEn": "Binary Search Tree"},
            {"symbol": r"\text{Pre/In/Post}", "nameAr": "اجتياز قبلي/وسَطي/بعدي", "nameEn": "Tree Traversals"},
            {"symbol": r"\text{DFS / BFS}", "nameAr": "بحث العمق / العرض", "nameEn": "Depth-/Breadth-First Search"},
        ],
        "formulas": [
            {"labelAr": "قوانين الشجرة m-آرية الكاملة", "labelEn": "Full m-ary Tree Formulas",
             "tex": r"n = mi + 1,\qquad n = i + l,\qquad l = (m-1)i + 1"},
            {"labelAr": "عدد الأوراق والارتفاع", "labelEn": "Balanced Tree Height Bound",
             "tex": r"l \le m^h,\qquad h \ge \lceil \log_m l \rceil"},
            {"labelAr": "قواعد الاجتياز", "labelEn": "Traversal Orders",
             "tex": r"\text{Pre: }(R,L,\dots),\quad \text{In: }(L,R,\dots),\quad \text{Post: }(L,\dots,R)"},
        ],
    },
    "ch6": {
        "foundation": {
            "summaryAr": r"يركز الفصل على الجبر البولي على $\{0,1\}$: إثبات المتطابقات البولية ومبدأ الثنائية (Duality)، الصيغ القانونية CSP و CPS، تبسيط الدوال بخرائط كارنو (MSP)، وتمثيلها بالبوابات والدوائر المنطقية.",
            "keyPointsAr": [
                r"الثنائية $E^d$: بدّل $+$ مع $\cdot$ و $0$ مع $1$ **دون** أخذ متمّم للمتغيرات.",
                "CSP (مجموع المضاريب القانونية): كل حد أدنى (minterm) يحتوي على جميع المتغيرات ويساوي $1$ عند صف محدد.",
                r"CPS (مضروب المجاميع القانونية): نستخدم القيم التي تكون فيها الدالة $0$ (أو نأخذ متمم $\text{CSP}(\bar{f})$).",
                "في خريطة كارنو: رتّب الرموز بترتيب Gray Code ($00, 01, 11, 10$) وجمّع الواحدات في مستطيلات قوى $2$ (تشمل الالتفاف حول الحواف)."
            ],
            "examFocusAr": "في النهائي: إيجاد CSP و CPS (4 درجات)، استخراج MSP من خريطة كارنو (2–3 درجات)، وإثبات متطابقة بولية أو الثنائية."
        },
        "glossary": [
            {"symbol": r"\bar{x}", "nameAr": "متمم", "nameEn": "Complement"},
            {"symbol": r"E^d", "nameAr": "المثنوي (الثنائية)", "nameEn": "Dual of expression"},
            {"symbol": r"\text{CSP}", "nameAr": "مجموع المضاريب القانوني", "nameEn": "Complete Sum-of-Products"},
            {"symbol": r"\text{CPS}", "nameAr": "مضروب المجاميع القانوني", "nameEn": "Complete Product-of-Sums"},
            {"symbol": r"\text{MSP}", "nameAr": "أبسط مجموع مضاريب", "nameEn": "Minimal Sum-of-Products"},
            {"symbol": r"\text{K-map}", "nameAr": "خريطة كارنو", "nameEn": "Karnaugh Map"},
        ],
        "formulas": [
            {"labelAr": "قوانين الجبر البولي الأساسية", "labelEn": "Core Boolean Algebra Laws",
             "tex": r"x+1=1,\; x\cdot 0=0,\; x+\bar{x}=1,\; x\bar{x}=0,\; x+xy=x,\; x(x+y)=x,\; x+\bar{x}y=x+y"},
            {"labelAr": "العلاقة بين CPS و CSP (منهج 461)", "labelEn": "CPS via Duality & Complement",
             "tex": r"\operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d = \overline{\operatorname{CSP}(\bar{f})}"},
            {"labelAr": "قانونا دي مورجان البوليان", "labelEn": "Boolean De Morgan's Laws",
             "tex": r"\overline{x+y} = \bar{x}\bar{y},\qquad \overline{xy} = \bar{x}+\bar{y}"},
        ],
    },
}

SKILL_FOUNDATIONS = {
    "S1.1": {
        "conceptAr": r"القضية جملة خبرية إما صائبة ($T$) أو خاطئة ($F$). الروابط الأساسية هي النفي $\neg$ والعطف $\land$ والفصل $\lor$ والشرط $\to$ وثنائية الشرط $\leftrightarrow$. لبناء جدول صواب لـ $n$ متغير نحتاج $2^n$ صفاً.",
        "conceptEn": r"Build truth tables with $2^n$ rows respecting operator precedence: $\neg$, $\land$, $\lor$, $\to$, $\leftrightarrow$.",
        "stepsAr": [
            "عدّ المتغيرات المختلفة $n$ وأنشئ $2^n$ صفاً بالتوزيع القياسي.",
            r"احسب التعابير الداخلية المنفية أولاً مثل $\neg p, \neg q$.",
            "طبّق الأقواس وفق الأولوية حتى تصل إلى العمود النهائي للعبارة."
        ],
        "pitfallAr": r"ترتيب الأولوية: النفي $\neg$ يُنفذ قبل $\land$ و $\lor$، وهما قبل $\to$ و $\leftrightarrow$.",
        "terms": [{"ar": "نفي", "en": "Negation", "symbol": r"\neg p"}, {"ar": "عطف", "en": "AND", "symbol": r"\land"}, {"ar": "فصل", "en": "OR", "symbol": r"\lor"}],
        "formulaCards": [{"labelAr": "عدد الصفوف", "labelEn": "Truth Table Rows", "tex": r"\text{Rows} = 2^n"}],
        "example": {
            "problemAr": r"Construct the truth table of $\neg p \to q$.",
            "stepsAr": [
                "بما أن لدينا متغيرين ($p, q$) فننشئ $2^2 = 4$ صفوف: $(T,T),(T,F),(F,T),(F,F)$.",
                r"نحسب عمود $\neg p$: $(F, F, T, T)$.",
                r"نحسب $\neg p \to q$: تكون $F$ فقط عند $\neg p = T$ و $q = F$ (الصف الأخير)، فتكون القيم $(T, T, T, F)$."
            ],
            "answerAr": r"قيم العمود النهائي: $T, T, T, F$ (تكافئ $p \lor q$)."
        }
    },
    "S1.2": {
        "conceptAr": r"من العبارة الشرطية $p \to q$ نشتق ثلاث عبارات: العكس ($q \to p$)، المعكوس ($\neg p \to \neg q$)، وعكس النقيض ($\neg q \to \neg p$). الأصلية تكافئ عكس النقيض فقط.",
        "conceptEn": r"Derive converse, inverse, and contrapositive of $p \to q$ and identify equivalent pairs.",
        "stepsAr": [
            "حدّد الفرض $p$ والنتيجة $q$ بدقة (انتبه لصيغ مثل $q$ whenever $p$ أو $p$ only if $q$).",
            "العكس: بدّل $p$ و $q$. المعكوس: انفِ كليهما. عكس النقيض: بدّل ثم انفِ.",
        ],
        "pitfallAr": r"عبارة «$p$ only if $q$» تعني $p \to q$ وليس $q \to p$، بينما «$q$ if $p$» تعني أيضاً $p \to q$.",
        "terms": [{"ar": "العكس", "en": "Converse", "symbol": r"q\to p"}, {"ar": "المعكوس", "en": "Inverse", "symbol": r"\neg p\to\neg q"}, {"ar": "عكس النقيض", "en": "Contrapositive", "symbol": r"\neg q\to\neg p"}],
        "formulaCards": [{"labelAr": "التكافؤ الأساسي", "labelEn": "Equivalence", "tex": r"p\to q \equiv \neg q\to \neg p"}],
        "example": {
            "problemAr": "Find the contrapositive of: 'If $x^2$ is even, then $x$ is even.'",
            "stepsAr": [
                "$p$: $x^2$ زوجي، $q$: $x$ زوجي.",
                r"عكس النقيض هو $\neg q \to \neg p$."
            ],
            "answerAr": "If $x$ is odd, then $x^2$ is odd."
        }
    },
    "S1.3": {
        "conceptAr": r"إثبات التكافؤ المنطقي $A \equiv B$ أو أن العبارة تحصيل حاصل ($\mathbf{T}$) أو تناقض ($\mathbf{F}$) باستخدام قوانين المنطق فقط دون جداول الصواب.",
        "conceptEn": "Prove logical equivalences and tautologies algebraically using standard laws.",
        "stepsAr": [
            r"أزل الأسهم $\to$ و $\leftrightarrow$ باستخدام $p\to q \equiv \neg p\lor q$.",
            "ادفع النفي للداخل بقانوني دي مورجان والنفي المزدوج.",
            r"طبّق التوزيع، الامتصاص، النفي، الهوية، والهيمنة حتى تصل للطرف الآخر أو إلى $\mathbf{T}/\mathbf{F}$."
        ],
        "pitfallAr": "لا تترك أي خطوة دون تبرير، وتأكد من إبقاء الأقواس عند تطبيق التوزيع.",
        "terms": [{"ar": "تحصيل حاصل", "en": "Tautology", "symbol": r"\mathbf{T}"}, {"ar": "تناقض", "en": "Contradiction", "symbol": r"\mathbf{F}"}],
        "formulaCards": [{"labelAr": "قوانين دي مورجان والشرطية", "labelEn": "Core Laws", "tex": r"p\to q\equiv \neg p\lor q, \quad \neg(p\land q)\equiv \neg p\lor\neg q"}],
        "example": {
            "problemAr": r"Show without truth tables that $(p\land q)\to p \equiv \mathbf{T}$.",
            "stepsAr": [
                r"$(p\land q)\to p \equiv \neg(p\land q)\lor p$ (قانون الشرطية).",
                r"$\equiv (\neg p\lor \neg q)\lor p$ (دي مورجان).",
                r"$\equiv (p\lor\neg p)\lor \neg q \equiv \mathbf{T}\lor\neg q \equiv \mathbf{T}$ (التجميع والنفي والهيمنة)."
            ],
            "answerAr": r"العبارة تحصيل حاصل ($\mathbf{T}$)."
        }
    },
    "S1.4": {
        "conceptAr": r"المسند $P(x)$ يصبح قضية عند تحديد قيمة $x$ أو استخدام كمية: $\forall x\,P(x)$ (صحيحة لجميع عناصر المجال) و $\exists x\,P(x)$ (يوجد عنصر واحد على الأقل يحققها).",
        "conceptEn": "Evaluate quantified statements on a domain and apply negation rules.",
        "stepsAr": [
            r"تحقق من المجال ($\mathbb{R}, \mathbb{Z}, \mathbb{N}$) أولاً لأن صدق العبارة يعتمد عليه.",
            r"لإبطال $\forall x\,P(x)$ يكفي مثال مضاد واحد. لإثبات $\exists x\,P(x)$ يكفي مثال واحد.",
            "عند النفي: اعكس كل كمية وانفِ المسند الداخلي."
        ],
        "pitfallAr": r"في الكميات المتداخلة $\forall x\,\exists y \neq \exists y\,\forall x$، فالترتيب يغيّر المعنى جذرياً.",
        "terms": [{"ar": "كمية كلية", "en": "For all", "symbol": r"\forall"}, {"ar": "كمية وجودية", "en": "There exists", "symbol": r"\exists"}],
        "formulaCards": [{"labelAr": "نفي الكميات", "labelEn": "Negating Quantifiers", "tex": r"\neg(\forall x\exists y\, P(x,y)) \equiv \exists x\forall y\, \neg P(x,y)"}],
        "example": {
            "problemAr": r"Negate $\forall x \in \mathbb{Z}\\, (x^2 > x)$.",
            "stepsAr": [
                r"نبدّل $\forall$ إلى $\exists$.",
                r"ننفي $x^2 > x$ لتصبح $x^2 \le x$."
            ],
            "answerAr": r"$\exists x \in \mathbb{Z}\\, (x^2 \le x)$ (صائبة مثلاً عند $x=0$ أو $x=1$)."
        }
    },
    "S2.1": {
        "conceptAr": r"في البرهان المباشر للعبارة $p \to q$ نفرض صحة الفرض $p$ ونستخدم التعريفات والجبر لنستنتج $q$ مباشرة.",
        "conceptEn": "Assume $p$ is true, expand definitions algebraically, and conclude $q$.",
        "stepsAr": [
            r"اكتب فرضيات البداية صراحةً مع نوع المتغير ($k\in\mathbb{Z}$).",
            "عوّض بتعريف الزوجي/الفردي/القابلية للقسمة.",
            r"أعد التجميع على صورة المطلوب $q$ (مثل $4m$ لإثبات القسمة على $4$) وأكد أن $m\in\mathbb{Z}$."
        ],
        "pitfallAr": "استخدم رموزاً مختلفة ($k$ و $h$) إذا كان لديك معطيان مستقلان، ولا تستخدم نفس الحرف $k$ لهما.",
        "terms": [{"ar": "عدد زوجي", "en": "Even", "symbol": r"2k"}, {"ar": "عدد فردي", "en": "Odd", "symbol": r"2k+1"}],
        "formulaCards": [{"labelAr": "تعريف القسمة", "labelEn": "Divisibility", "tex": r"a\mid b \iff \exists k\in\mathbb{Z},\; b=ak"}],
        "example": {
            "problemAr": "Prove directly that if $n$ is odd, then $n^2$ is odd.",
            "stepsAr": [
                r"افرض $n=2k+1$ حيث $k\in\mathbb{Z}$.",
                "$n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$.",
                r"بوضع $m=2k^2+2k\in\mathbb{Z}$ يكون $n^2=2m+1$."
            ],
            "answerAr": "إذن $n^2$ عدد فردي."
        }
    },
    "S2.2": {
        "conceptAr": r"نستخدم البرهان بعكس النقيض عندما يكون نفي النتيجة $\neg q$ أبسط من الفرض $p$. نثبت $\neg q \to \neg p$.",
        "conceptEn": r"To prove $p \to q$, assume $\neg q$ and derive $\neg p$ directly.",
        "stepsAr": [
            r"صرّح بأنك تستخدم عكس النقيض: «We prove the contrapositive: assume $\neg q$...».",
            r"طبّق التعريفات الجبرية على $\neg q$.",
            r"استنتج $\neg p$ واختم بربطها بالعبارة الأصلية."
        ],
        "pitfallAr": r"لا تبدأ بفرض $p$ عند استخدام عكس النقيض — البداية الصحيحة هي $\neg q$ دائماً.",
        "terms": [{"ar": "عكس النقيض", "en": "Contrapositive", "symbol": r"\neg q\to\neg p"}],
        "formulaCards": [{"labelAr": "مبدأ البرهان", "labelEn": "Principle", "tex": r"(p\to q) \equiv (\neg q\to\neg p)"}],
        "example": {
            "problemAr": "Prove by contraposition: if $3n+2$ is odd, then $n$ is odd.",
            "stepsAr": [
                r"افرض $\neg q$: $n$ زوجي، أي $n=2k$ حيث $k\in\mathbb{Z}$.",
                r"$3n+2 = 6k+2 = 2(3k+1)$ وهو عدد زوجي ($\neg p$)."
            ],
            "answerAr": "ثبت عكس النقيض، إذن العبارة الأصلية صحيحة."
        }
    },
    "S2.3": {
        "conceptAr": r"في البرهان بالتناقض نفرض أن العبارة المطلوبة خاطئة ($p \land \neg q$) ونستنتج تناقضاً منطقياً أو رياضياً مستحيلاً (مثل $n$ زوجي وفردي في آن واحد أو $\gcd(a,b)\ge 2$).",
        "conceptEn": r"Assume $p \land \neg q$ and derive a logical contradiction.",
        "stepsAr": [
            "افرض العكس صراحةً: «Suppose for contradiction that...».",
            "اشتق نتائج جبرية باستخدام تعريفات الأعداد الصحيحة/النسبية.",
            "أظهر التناقض بوضوح ثم استنتج صحة العبارة الأصلية."
        ],
        "pitfallAr": r"عند إثبات عدم نسبية جذر (مثل $\sqrt{2}$)، لا تنسَ فرض الكسر $\frac{a}{b}$ في أبسط صورة ($\gcd(a,b)=1$).",
        "terms": [{"ar": "تناقض", "en": "Contradiction", "symbol": r"\bot"}],
        "formulaCards": [{"labelAr": "بنية البرهان", "labelEn": "Structure", "tex": r"(p\land\neg q)\implies \bot \;\therefore\; (p\to q)"}],
        "example": {
            "problemAr": "Prove by contradiction that there is no smallest positive rational number.",
            "stepsAr": [
                "افرض وجود أصغر عدد نسبي موجب $r$.",
                "العدد $r/2$ نسبي وموجب و $0 < r/2 < r$، وهذا يناقض كون $r$ هو الأصغر."
            ],
            "answerAr": "تناقض؛ إذن لا يوجد أصغر عدد نسبي موجب."
        }
    },
    "S2.4": {
        "conceptAr": "البرهان بالحالات يقسم المجال إلى حالات شاملة متنافية (مثل زوجي/فردي، موجب/سالب/صفر، باقي القسمة على 3). البرهان بالاستقصاء يفحص كل قيمة ممكنة في مجال منتهٍ صغير.",
        "conceptEn": "Partition the domain into exhaustive cases and verify the conclusion in every case.",
        "stepsAr": [
            "اختر تقسيماً يغطي جميع القيم دون استثناء.",
            "أثبت صحة العبارة في كل حالة على حدة.",
            "اجمع الحالات في استنتاج ختامي."
        ],
        "pitfallAr": "نسيان حالة $x=0$ أو أحد بواقي القسمة يفقد البرهان صحته الكاملة.",
        "terms": [{"ar": "حالة", "en": "Case", "symbol": r"c_i"}],
        "formulaCards": [{"labelAr": "التقسيم", "labelEn": "Case Analysis", "tex": r"(p_1\lor p_2\lor\dots\lor p_k)\to q \equiv \bigwedge_i (p_i\to q)"}],
        "example": {
            "problemAr": r"Show that $n^2+n$ is always even for $n\in\mathbb{Z}$.",
            "stepsAr": [
                "الحالة 1 ($n$ زوجي، $n=2k$): $n(n+1)=2k(2k+1)$ زوجي.",
                "الحالة 2 ($n$ فردي، $n=2k+1$): $n(n+1)=(2k+1)(2k+2)=2(k+1)(2k+1)$ زوجي."
            ],
            "answerAr": "$n^2+n$ زوجي في جميع الحالات."
        }
    },
    "S2.5": {
        "conceptAr": r"يستخدم الاستقراء الرياضي (المبدأ الأول) لإثبات صحة عبارة $P(n)$ لكل عدد صحيح $n \ge n_0$ في خطوتين: الأساس والخطوة الاستقرائية.",
        "conceptEn": r"Prove $P(n_0)$ and prove $P(k) \to P(k+1)$ for all $k \ge n_0$.",
        "stepsAr": [
            "عرّف $P(n)$ بوضوح.",
            "خطوة الأساس: تحقق من $P(n_0)$ بحساب الطرف الأيسر والأيمن منفصلَين.",
            r"فرض الاستقراء: افرض صحة $P(k)$ لعدد $k\ge n_0$ (سمِّ المعادلة $(*)$).",
            "اكتب الهدف $P(k+1)$، ثم أضف الحد رقم $k+1$ (في المتسلسلات) أو استبدل $(*)$ (في القسمة والمتباينات) وبسّط للوصول للطرف الأيمن."
        ],
        "pitfallAr": r"احذر البدء بـ $n=1$ عندما ينص السؤال على $n\ge 0$ أو $n\ge 2$! وكذلك لا تكتب أن $P(k+1)$ صحيحة قبل إثباتها.",
        "terms": [{"ar": "خطوة الأساس", "en": "Basis Step", "symbol": r"P(n_0)"}, {"ar": "فرض الاستقراء", "en": "IH", "symbol": r"P(k)"}],
        "formulaCards": [{"labelAr": "مجموع أول n عدد", "labelEn": "Sum Example", "tex": r"1+2+\dots+n = \frac{n(n+1)}{2}"}],
        "example": {
            "problemAr": r"Show by induction that $1+3+5+\dots+(2n-1)=n^2$ for all $n\ge 1$.",
            "stepsAr": [
                "الأساس ($n=1$): LHS $=1$، RHS $=1^2=1$، إذن $P(1)$ صحيحة.",
                r"الفرض: $1+3+\dots+(2k-1)=k^2$.",
                "الهدف ($k+1$): إضافة $(2(k+1)-1)=2k+1$ للطرفين: $k^2+2k+1=(k+1)^2$."
            ],
            "answerAr": r"إذن $P(k+1)$ صحيحة وبالتالي $P(n)$ صحيحة لكل $n\ge 1$."
        }
    },
    "S2.6": {
        "conceptAr": r"الاستقراء القوي (المبدأ الثاني) يشبه المبدأ الأول لكننا في الخطوة الاستقرائية نفترض صحة $P(n_0), P(n_0+1), \dots, P(k)$ جميعاً معاً لإثبات $P(k+1)$. نستخدمه خصوصاً في المتتاليات التكرارية التي تعتمد على حدّين سابقين ($a_{n-1}$ و $a_{n-2}$).",
        "conceptEn": r"Assume $P(j)$ holds for all $n_0 \le j \le k$ to prove $P(k+1)$; typically verify 2 base cases.",
        "stepsAr": [
            r"تحقق من حالتَي أساس ($P(n_0)$ و $P(n_0+1)$) عند وجود علاقة تكرارية من الرتبة الثانية.",
            r"افرض صحة $P(j)$ لجميع القيم $n_0 \le j \le k$.",
            r"استخدم الفرض للحدّين $k$ و $k-1$ معاً لإثبات $P(k+1)$."
        ],
        "pitfallAr": r"عدم إثبات حالتَي الأساس يترك حالة $n=n_0+2$ غير مبررة عند التعويض في $a_{n-1}$ و $a_{n-2}$!",
        "terms": [{"ar": "استقراء قوي", "en": "Strong Induction", "symbol": r"\forall j\le k\,P(j)"}, {"ar": "متتالية فيبوناتشي", "en": "Fibonacci", "symbol": r"a_n=a_{n-1}+a_{n-2}"}],
        "formulaCards": [{"labelAr": "مبدأ الاستقراء القوي", "labelEn": "Strong Induction", "tex": r"(\forall j\in [n_0, k],\; P(j)) \implies P(k+1)"}],
        "example": {
            "problemAr": r"Let $a_0=1, a_1=1, a_n=2a_{n-1}+a_{n-2}$ ($n\ge 2$). Prove $a_n$ is odd.",
            "stepsAr": [
                r"الأساس: $a_0=1$ فردي و $a_1=1$ فردي.",
                r"الفرض: $a_j$ فردي لكل $0\le j\le k$.",
                r"بما أن $a_{k-1}=2m+1$، إذن $a_{k+1}=2a_k+2m+1=2(a_k+m)+1$ فردي."
            ],
            "answerAr": r"إذن $a_n$ عدد فردي لجميع $n\ge 0$."
        }
    },
    "S3.1": {
        "conceptAr": r"العلاقة $R$ من $A$ إلى $B$ مجموعة جزئية من $A\times B$. يمكن تمثيلها بمصفوفة ثنائية $M_R$ أو برسم موجه (Digraph)، وإجراء الاتحاد والتقاطع والعكس $R^{-1}$ والتركيب $S\circ R$.",
        "conceptEn": "Perform inverse, union, intersection, composition, matrix and digraph representations.",
        "stepsAr": [
            r"في $R^{-1}$: اعكس كل زوج $(a,b)\to (b,a)$ (أو خذ منقول المصفوفة $M_R^T$).",
            r"في $S\circ R$: ابحث عن أزواج $(a,b)\in R$ و $(b,c)\in S$ واكتب $(a,c)$.",
            r"في $R^2=R\circ R$: طبق العلاقة على نفسها مرتين."
        ],
        "pitfallAr": r"في تركيب $S\circ R$ الترتيب من اليمين إلى اليسار: نبدأ بـ $R$ ثم نكمل بـ $S$.",
        "terms": [{"ar": "تركيب", "en": "Composition", "symbol": r"S\circ R"}, {"ar": "عكسية", "en": "Inverse", "symbol": r"R^{-1}"}],
        "formulaCards": [{"labelAr": "ضرب المصفوفات البولي", "labelEn": "Composition Matrix", "tex": r"M_{S\circ R} = M_R \odot M_S"}],
        "example": {
            "problemAr": r"Let $R=\{(1,2),(2,3)\}$ on $\{1,2,3\}$. Find $R^{-1}$ and $R^2$.",
            "stepsAr": [
                r"$R^{-1} = \{(2,1),(3,2)\}$.",
                r"$R^2 = R\circ R$: بما أن $(1,2)\in R$ و $(2,3)\in R$ إذن $(1,3)\in R^2$."
            ],
            "answerAr": r"$R^{-1}=\{(2,1),(3,2)\}$، $R^2=\{(1,3)\}$."
        }
    },
    "S3.2": {
        "conceptAr": "فحص الخصائص الأربع لعلاقة $R$ على مجموعة $A$: الانعكاسية، التماثل، ضد التماثل، والتعدي — إما جبرياً أو عبر الأزواج أو المصفوفة أو الرسم الموجه.",
        "conceptEn": "Check reflexive, symmetric, antisymmetric, and transitive properties with counterexamples.",
        "stepsAr": [
            r"انعكاسية: هل $(a,a)\in R$ لكل $a\in A$؟",
            r"تماثل: لكل $(a,b)\in R$ هل $(b,a)\in R$؟",
            r"ضد تماثل: هل لا يوجد $a\neq b$ بحيث $(a,b)\in R$ و $(b,a)\in R$ معاً؟",
            r"تعدي: لكل $(a,b),(b,c)\in R$ هل $(a,c)\in R$؟ (يكفي $R^2\subseteq R$)."
        ],
        "pitfallAr": "«ليست متماثلة» لا تعني «ضد متماثلة»؛ فقد تفشل الخاصيتان معاً أو تتحققان معاً (مثل علاقة المساواة).",
        "terms": [{"ar": "انعكاسية", "en": "Reflexive"}, {"ar": "متماثلة", "en": "Symmetric"}, {"ar": "ضد متماثلة", "en": "Antisymmetric"}, {"ar": "متعدية", "en": "Transitive"}],
        "formulaCards": [{"labelAr": "شرط التعدي", "labelEn": "Transitivity Test", "tex": r"R \text{ transitive} \iff R^2 \subseteq R"}],
        "example": {
            "problemAr": r"On $\{1,2,3\}$, check $R=\{(1,1),(1,2),(2,1),(2,2)\}$.",
            "stepsAr": [
                r"ليست انعكاسية لأن $(3,3)\notin R$.",
                "متماثلة لأن $(1,2)$ يقابلها $(2,1)$.",
                r"ليست ضد متماثلة لأن $(1,2),(2,1)\in R$ مع $1\neq 2$.",
                r"متعدية لأن $R^2=R\subseteq R$."
            ],
            "answerAr": "متماثلة ومتعدية فقط."
        }
    },
    "S3.3": {
        "conceptAr": r"العلاقة $R$ على $A$ علاقة تكافؤ إذا كانت انعكاسية ومتماثلة ومتعدية. صف التكافؤ $[a]=\{x\in A : (x,a)\in R\}$ يجمع كل العناصر المكافئة لـ $a$.",
        "conceptEn": "Prove equivalence relations, find equivalence classes, and verify class equality $[a]=[b]$.",
        "stepsAr": [
            "أثبت الانعكاسية والتماثل والتعدي بشكل عام لجميع العناصر.",
            r"لإثبات $[a]=[b]$ يكفي إثبات $(a,b)\in R$.",
            "اكتب صف التكافؤ كشرط مبسّط على $x$."
        ],
        "pitfallAr": "تذكر في التعدي أن $xEy$ و $yEz$ يُثبت منهما $xEz$ (لا تخلطها بعكسها).",
        "terms": [{"ar": "صف التكافؤ", "en": "Equivalence Class", "symbol": r"[a]"}, {"ar": "تجزئة", "en": "Partition"}],
        "formulaCards": [{"labelAr": "تساوي الصفوف", "labelEn": "Class Equality", "tex": r"[a]=[b] \iff (a,b)\in R"}],
        "example": {
            "problemAr": r"On $\mathbb{Z}$, $mRn \iff 3\mid(m-n)$. Is $[4]=[1]$?",
            "stepsAr": [
                r"$4-1=3$ ويقبل القسمة على $3$، إذن $(4,1)\in R$."
            ],
            "answerAr": r"نعم، $[4]=[1]=\{\dots,-2,1,4,7,\dots\}$."
        }
    },
    "S3.4": {
        "conceptAr": r"الترتيب الجزئي $(A,\preceq)$ هو علاقة انعكاسية وضد متماثلة ومتعدية. يُرسم بمخطط هاس (دون حلقات ذاتية أو أسهم تعدي). ويكون ترتيباً كلياً إذا كان كل عنصرين قابلين للمقارنة.",
        "conceptEn": "Prove partial orders, test total orders, draw Hasse diagrams, and read pairs from them.",
        "stepsAr": [
            "تحقق من الانعكاس وضد التماثل والتعدي.",
            r"للترتيب الكلي: ابحث عن عنصرين غير قابلين للمقارنة ($(a,b)\notin P$ و $(b,a)\notin P$).",
            "لرسم هاس: ضع الأصغر أسفل والأكبر أعلى، واحذف الحلقات الذاتية والحواف المستنتجة بالتعدي."
        ],
        "pitfallAr": r"عند قراءة الأزواج من مخطط هاس، لا تنسَ الأزواج الانعكاسية $(a,a)$ ولا أزواج التعدي (مثل $e\le b\le d \Rightarrow (e,d)$).",
        "terms": [{"ar": "مخطط هاس", "en": "Hasse Diagram"}, {"ar": "ترتيب كلي", "en": "Total Order"}],
        "formulaCards": [{"labelAr": "المقارنة", "labelEn": "Comparability", "tex": r"a,b\text{ comparable}\iff (a\preceq b)\lor(b\preceq a)"}],
        "example": {
            "problemAr": r"Draw the Hasse diagram of divides relation on $\{1,2,4\}$.",
            "stepsAr": [
                r"$1\mid 2$ و $2\mid 4$، ونحذف $1\mid 4$ لأنه تعدٍ، ونحذف الحلقات."
            ],
            "answerAr": "سلسلة رأسية: $1$ أسفل، $2$ وسط، $4$ أعلى (وهو ترتيب كلي)."
        }
    },
    "S4.1": {
        "conceptAr": r"تربط مبرهنة المصافحة بين درجات الرؤوس وعدد الحواف: $\sum \deg(v)=2|E|$. تستخدم لاختبار قابلية وجود متتالية درجات وإيجاد المجاهيل.",
        "conceptEn": "Apply the Handshaking Theorem and degree-sequence validity rules.",
        "stepsAr": [
            "اجمع الدرجات وساوها بـ $2|E|$.",
            r"في الرسم البسيط ذي $n$ رأساً: يجب أن تكون كل درجة $\le n-1$ والمجموع زوجياً."
        ],
        "pitfallAr": "إذا كان مجموع متتالية الدرجات فردياً، فلا يوجد أي رسم يمثلها إطلاقاً.",
        "terms": [{"ar": "درجة الرأس", "en": "Degree", "symbol": r"\deg(v)"}, {"ar": "متتالية الدرجات", "en": "Degree Sequence"}],
        "formulaCards": [{"labelAr": "مبرهنة المصافحة", "labelEn": "Handshaking", "tex": r"\sum_{v\in V}\deg(v) = 2|E|"}],
        "example": {
            "problemAr": "Find $|E|$ for a simple graph with degree sequence $2,2,3,3$.",
            "stepsAr": [
                r"$2|E| = 2+2+3+3 = 10 \implies |E| = 5$."
            ],
            "answerAr": "$|E| = 5$ حواف."
        }
    },
    "S4.2": {
        "conceptAr": r"الرسوم الخاصة تشمل: الكامل $K_n$، المنتظم $r$-regular، الدورة $C_n$، العجلة $W_n$، ثنائي التجزئة الكامل $K_{m,n}$، ومتمم الرسم $\overline{G}$.",
        "conceptEn": "Identify complete, regular, bipartite, and complement graphs and compute edges.",
        "stepsAr": [
            "لإثبات ثنائية التجزئة: لوّن الرؤوس بلونين بحيث لا تتصل نفس الألوان (أو تأكد من عدم وجود دورة فردية).",
            r"في المتمم $\overline{G}$: $|E(\overline{G})| = \binom{n}{2} - |E(G)|$."
        ],
        "pitfallAr": "عدد رؤوس $W_n$ هو $n+1$ وليس $n$، وعدد حوافه $2n$.",
        "terms": [{"ar": "ثنائي التجزئة", "en": "Bipartite"}, {"ar": "متمم", "en": "Complement", "symbol": r"\overline{G}"}],
        "formulaCards": [{"labelAr": "حواف $K_n$ و $K_{m,n}$", "labelEn": "Special Graph Edges", "tex": r"|E(K_n)|=\frac{n(n-1)}{2},\quad |E(K_{m,n})|=mn"}],
        "example": {
            "problemAr": "Find $m,n$ if $K_{m,n}$ has $6$ vertices and $9$ edges.",
            "stepsAr": [
                r"$m+n=6$ و $mn=9 \implies m=3, n=3$."
            ],
            "answerAr": "$K_{3,3}$."
        }
    },
    "S4.3": {
        "conceptAr": "تمثّل مصفوفة التجاور $A_G$ الحواف بين الرؤوس ($a_{ij}=1$ إذا وُجدت حافة). وتُقرأ منها الدرجات (مجموع الصف) والثنائية والترابط والمسارات والدورات.",
        "conceptEn": "Read degrees, edges, paths, cycles, and bipartiteness from adjacency matrices.",
        "stepsAr": [
            "لرسم بسيط غير موجه: المصفوفة متماثلة وقطرها أصفار.",
            "درجة الرأس $i$ = مجموع الصف $i$. عدد الحواف = نصف مجموع كل العناصر."
        ],
        "pitfallAr": "عند فحص الترابط أو ثنائية التجزئة من مصفوفة، ارسم الرسم أولاً أو لوّن الرؤوس بدقة لتجنب الخطأ.",
        "terms": [{"ar": "مصفوفة التجاور", "en": "Adjacency Matrix", "symbol": r"A_G"}],
        "formulaCards": [{"labelAr": "عدد المسارات بطول k", "labelEn": "Paths of Length k", "tex": r"\text{\# walks of length }k\text{ from }i\text{ to }j = (A_G^k)_{ij}"}],
        "example": {
            "problemAr": r"In a simple graph, if a row of $A_G$ is $[0,1,1,0]$, what is $\deg(v_1)$?",
            "stepsAr": [
                "مجموع مدخلات الصف الأول = $0+1+1+0 = 2$."
            ],
            "answerAr": r"$\deg(v_1) = 2$."
        }
    },
    "S4.4": {
        "conceptAr": r"يكون $G\cong H$ إذا وُجد تقابل $f:V(G)\to V(H)$ يحافظ على التجاور وعدم التجاور. إذا اختلف أي لامتغير (رؤوس، حواف، درجات، طول دورة)، فهما غير متشاكلين.",
        "conceptEn": "Decide graph isomorphism via invariants or an explicit edge-preserving bijection.",
        "stepsAr": [
            "قارن اللامتغيرات: $|V|$، $|E|$، متتالية الدرجات.",
            "إذا تطابقت، افحص الدورات (مثل وجود مثلث $C_3$ أو $C_4$) وجيران الرؤوس ذات نفس الدرجة.",
            "لإثبات التشاكل: اكتب جدول التقابل $f$ وتحقق من كل حافة."
        ],
        "pitfallAr": "تطابق متتالية الدرجات شرط **ضروري** فقط وليس كافياً للتشاكل!",
        "terms": [{"ar": "متشاكل", "en": "Isomorphic", "symbol": r"G\cong H"}, {"ar": "لامتغير", "en": "Invariant"}],
        "formulaCards": [{"labelAr": "شرط التشاكل", "labelEn": "Definition", "tex": r"\{u,v\}\in E(G) \iff \{f(u),f(v)\}\in E(H)"}],
        "example": {
            "problemAr": "Can a graph with $2$ components be isomorphic to a connected graph?",
            "stepsAr": [
                "عدد المركبات المترابطة لامتغير تشاكلي."
            ],
            "answerAr": "لا، لأنهما يختلفان في الترابط."
        }
    },
    "S5.1": {
        "conceptAr": "الشجرة رسم مترابط غير موجه لا يحتوي على دورات بسيطة. في أي شجرة $e=v-1$. وفي الشجرة $m$-آرية الكاملة نطبق $n=mi+1$ و $l=(m-1)i+1$.",
        "conceptEn": "Use tree edge formulas and full $m$-ary tree identities.",
        "stepsAr": [
            "حدّد نوع الشجرة (شجرة عامة أم $m$-آرية كاملة).",
            "استخدم المعادلات الثلاث: $e=v-1$، $n=mi+1$، $n=i+l$."
        ],
        "pitfallAr": "انتبه لمعادلة $l=(m-1)i+1$؛ فهي لا تنطبق إلا على الشجرة $m$-آرية **الكاملة** (Full).",
        "terms": [{"ar": "أوراق", "en": "Leaves", "symbol": r"l"}, {"ar": "رؤوس داخلية", "en": "Internal Vertices", "symbol": r"i"}],
        "formulaCards": [{"labelAr": "القوانين الثلاثة", "labelEn": "Identities", "tex": r"e=v-1,\quad n=mi+1,\quad l=(m-1)i+1"}],
        "example": {
            "problemAr": "How many leaves does a full binary tree with $5$ internal vertices have?",
            "stepsAr": [
                r"$m=2, i=5 \implies l = (2-1)(5)+1 = 6$."
            ],
            "answerAr": "$6$ أوراق (وإجمالي الرؤوس $11$)."
        }
    },
    "S5.2": {
        "conceptAr": "في شجرة البحث الثنائية (BST) يكون الجذر أول عنصر، وكل عنصر جديد يُقارن من الجذر: الأصغر (أو الأسبق أبجدياً) يذهب يساراً والأكبر يذهب يميناً.",
        "conceptEn": "Build Binary Search Trees (BST) in insertion order and classify full binary trees.",
        "stepsAr": [
            "اجعل العنصر الأول هو الجذر.",
            "أدرج كل عنصر تالٍ بالمقارنة من الجذر حتى تجد موضعاً فارغاً.",
            "لتفحّص هل هي Full binary tree: كل رأس إما له 0 أو 2 من الأبناء."
        ],
        "pitfallAr": "الترتيب الأبجدي غير حساس لحالة الأحرف ($A=a$) — راقب أول حرف مختلف بدقة.",
        "terms": [{"ar": "جذر", "en": "Root"}, {"ar": "شجرة ثنائية كاملة", "en": "Full Binary Tree"}],
        "formulaCards": [{"labelAr": "خاصية BST", "labelEn": "BST Property", "tex": r"\text{Left} < \text{Node} < \text{Right}"}],
        "example": {
            "problemAr": "Insert $5, 3, 8, 1$ into a BST.",
            "stepsAr": [
                "الجذر $5$. $3<5$ يسار $5$. $8>5$ يمين $5$. $1<5$ ثم $1<3$ يسار $3$."
            ],
            "answerAr": "ليست Full لأن الرأس $3$ له ابن واحد فقط ($1$)."
        }
    },
    "S5.3": {
        "conceptAr": "اجتياز الشجرة يزور جميع الرؤوس بترتيب محدد: Preorder (جذر أولاً)، Inorder (يسار، جذر، يميناً...)، Postorder (أبناء أولاً ثم جذر). وأشجار التعابير تمثل العمليات الحسابية.",
        "conceptEn": "Compute preorder, inorder, and postorder traversals and expression trees.",
        "stepsAr": [
            "Preorder: اكتب الجذر ثم ادخل لكل شجرة فرعية من اليسار لليمين.",
            "Inorder: ادخل لأول شجرة فرعية، ثم اكتب الجذر، ثم بقية الأشجار الفرعية.",
            "Postorder: أنهِ كل الأشجار الفرعية ثم اكتب الجذر أخيراً."
        ],
        "pitfallAr": "في أشجار التعابير الحسابية تكون العمليات في الرؤوس الداخلية والمعاملات/الأعداد في الأوراق، وأقواس الأولوية تحدد أي عملية تكون أقرب للجذر (آخر ما يُنفذ).",
        "terms": [{"ar": "بادئة", "en": "Prefix (Preorder)"}, {"ar": "وسطية", "en": "Infix (Inorder)"}, {"ar": "لاحقة", "en": "Postfix (Postorder)"}],
        "formulaCards": [{"labelAr": "الترتيب", "labelEn": "Order", "tex": r"\text{Pre: } R,T_1,T_2 \quad \text{Post: } T_1,T_2,R"}],
        "example": {
            "problemAr": "For $(x+y)*z$, write prefix and postfix.",
            "stepsAr": [
                "الجذر $*$، ابنه الأيسر $+$ (أبناؤه $x,y$)، وابنه الأيمن $z$."
            ],
            "answerAr": "Prefix: $*+xyz$، Postfix: $xy+z*$."
        }
    },
    "S5.4": {
        "conceptAr": "الشجرة الممتدة لـ $G$ تحتوي جميع رؤوس $G$ دون دورات ($|V|-1$ حافة). DFS يغوص للعمق ثم يتراجع (backtrack)، و BFS يضيف جميع جيران المستوى الحالي قبل الانتقال للمستوى التالي.",
        "conceptEn": "Construct spanning trees using Depth-First Search (DFS) and Breadth-First Search (BFS).",
        "stepsAr": [
            "DFS: ابدأ من الجذر، اختر الجار الأول غير المزار واستمر عمقاً؛ عند الانسداد تراجع.",
            "BFS: ابدأ من الجذر، أضف كل جيرانه غير المزارين (بترتيب أبجدي عادةً) في طابور، ثم عالجهم بالترتيب."
        ],
        "pitfallAr": "تأكد أن الناتج يغطي كل رؤوس الرسم الأصلي دون تكوين أي دورة ($e=v-1$).",
        "terms": [{"ar": "شجرة ممتدة", "en": "Spanning Tree"}, {"ar": "بحث العمق", "en": "DFS"}, {"ar": "بحث العرض", "en": "BFS"}],
        "formulaCards": [{"labelAr": "عدد حواف الشجرة الممتدة", "labelEn": "Edge Count", "tex": r"|E(T)| = |V(G)| - 1"}],
        "example": {
            "problemAr": "How many edges must be removed from a connected graph with $6$ vertices and $9$ edges to form a spanning tree?",
            "stepsAr": [
                "الشجرة الممتدة لها $6-1=5$ حواف، لذا نحذف $9-5=4$ حواف."
            ],
            "answerAr": "$4$ حواف."
        }
    },
    "S6.1": {
        "conceptAr": r"يستخدم الجبر البولي قوانين الإبدال والتجميع والتوزيع والهوية والمتمم والامتصاص ودي مورجان لتبسيط الدوال أو إثبات المتطابقات. الثنائية $E^d$ تبدّل $+$ بـ $\cdot$ و $0$ بـ $1$ فقط.",
        "conceptEn": "Simplify Boolean expressions, prove identities, and compute duals $E^d$.",
        "stepsAr": [
            r"لإثبات متطابقة: بسّط الطرف الأكثر تعقيداً أو فكّك المتغيرات بالضرب في $(x+\bar{x})=1$ أو جمع $(x\bar{x})=0$.",
            r"لإيجاد الثنائية $E^d$: بدّل $+$ مع $\cdot$ و $0$ مع $1$ وأبقِ المتممات فوق المتغيرات كما هي."
        ],
        "pitfallAr": r"خطأ شائع جداً في الثنائية: لا تغيّر $\bar{x}$ إلى $x$! الثنائية تبدّل العمليات والثوابت فقط.",
        "terms": [{"ar": "الثنائية", "en": "Duality", "symbol": r"E^d"}, {"ar": "المتمم", "en": "Complement", "symbol": r"\bar{x}"}],
        "formulaCards": [{"labelAr": "قانون الامتصاص والاختصار", "labelEn": "Absorption & Consensus", "tex": r"x+xy=x,\quad x+\bar{x}y=x+y"}],
        "example": {
            "problemAr": r"Find the dual of $x + \bar{y}\cdot 0 = x$.",
            "stepsAr": [
                r"نبدل $+$ بـ $\cdot$ و $\cdot$ بـ $+$ و $0$ بـ $1$."
            ],
            "answerAr": r"$x \cdot (\bar{y} + 1) = x$."
        }
    },
    "S6.2": {
        "conceptAr": r"CSP هو مجموع جميع الحدود الدنيا (minterms) التي تعطي $f=1$. CPS هو مضروب جميع الحدود العظمى (maxterms) التي تعطي $f=0$، ويمكن حسابه سريعاً عبر $\text{CPS}(f)=\overline{\text{CSP}(\bar{f})}$.",
        "conceptEn": "Find Complete Sum-of-Products (CSP) and Complete Product-of-Sums (CPS) expansions.",
        "stepsAr": [
            r"لـ CSP: وسّع كل حد بالضرب في $(v+\bar{v})$ للمتغير الناقص، ثم احذف المكررات.",
            r"لـ CPS: كوّن جدول الصواب أو خريطة كارنو، خذ صفوف الصفر (كل $1$ يصبح $\bar{v}$ وكل $0$ يصبح $v$)."
        ],
        "pitfallAr": "تأكد أن كل حد في CSP و CPS يحتوي على **جميع** متغيرات الدالة دون نقص!",
        "terms": [{"ar": "حد أدنى", "en": "Minterm"}, {"ar": "حد أعظم", "en": "Maxterm"}],
        "formulaCards": [{"labelAr": "تحويل CSP إلى CPS", "labelEn": "Complement Relation", "tex": r"\text{CPS}(f) = \overline{\text{CSP}(\bar{f})}"}],
        "example": {
            "problemAr": "Find CSP of $f(x,y)=x$.",
            "stepsAr": [
                r"$x = x(y+\bar{y}) = xy + x\bar{y}$."
            ],
            "answerAr": r"$\text{CSP}(f) = xy + x\bar{y}$."
        }
    },
    "S6.3": {
        "conceptAr": r"خريطة كارنو أداة بصرية لتجميع الواحدات المتجاورة (بأحجام $1,2,4,8,\dots$) لاستخراج أبسط صورة مجموع مضاريب (MSP).",
        "conceptEn": "Minimize Boolean functions into Minimal Sum-of-Products (MSP) using K-maps.",
        "stepsAr": [
            "ضع الواحدات في مواقعها بترتيب Gray Code ($00,01,11,10$).",
            "كوّن أكبر مجموعات مستطيلة ممكنة (بقوى 2)، مع مراعاة الالتفاف حول الحواف.",
            "من كل مجموعة، أبقِ فقط المتغيرات الثابتة واحذف المتغيرات التي تتغير بين $0$ و $1$."
        ],
        "pitfallAr": "لا تنسَ أن الصف الأول متجاور مع الأخير والعمود الأول متجاور مع الأخير (التفاف الخريطة).",
        "terms": [{"ar": "أبسط مجموع مضاريب", "en": "MSP"}, {"ar": "كود غراي", "en": "Gray Code"}],
        "formulaCards": [{"labelAr": "حجم المجموعة", "labelEn": "Group Size", "tex": r"|G| \in \{1, 2, 4, 8, 16\}"}],
        "example": {
            "problemAr": r"Simplify $f(x,y)=xy+x\bar{y}+\bar{x}y$.",
            "stepsAr": [
                r"مجموعتان ثنائيتان: $(xy, x\bar{y})\to x$ و $(xy, \bar{x}y)\to y$."
            ],
            "answerAr": r"$\text{MSP}(f) = x + y$."
        }
    },
    "S6.4": {
        "conceptAr": r"الدائرة المنطقية تحوّل التعبير البولي إلى بوابات أساسية: Inverter ($\neg$) و AND ($\cdot$) و OR ($+$) (أو NAND/NOR).",
        "conceptEn": "Translate between Boolean expressions and combinational logic gate circuits.",
        "stepsAr": [
            "تتبع المدخلات من اليسار لليمين واحسب خرج كل بوابة بالترتيب.",
            "بسّط الدالة البولية أولاً عند تصميم دائرة بأقل عدد من البوابات."
        ],
        "pitfallAr": "انتبه لفقاعة النفي الصغيرة عند مخرج بوابات NAND و NOR أو عند مدخل البوابة.",
        "terms": [{"ar": "عاكس", "en": "Inverter (NOT)"}, {"ar": "بوابة و", "en": "AND Gate"}, {"ar": "بوابة أو", "en": "OR Gate"}],
        "formulaCards": [{"labelAr": "بوابات أساسية", "labelEn": "Basic Gates", "tex": r"\text{NOT: }\bar{x},\quad \text{AND: }xy,\quad \text{OR: }x+y"}],
        "example": {
            "problemAr": r"What is the output of an AND gate fed by $x$ and $\bar{y}$?",
            "stepsAr": [
                r"المدخل الأول $x$، المدخل الثاني $\bar{y}$، وبوابة AND تضربهما."
            ],
            "answerAr": r"$x\bar{y}$."
        }
    },
}
