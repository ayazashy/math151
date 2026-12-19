# -*- coding: utf-8 -*-
"""
Chapter 6: Boolean Algebra (KSU MATH 151)
Grounded in official KSU Beamer slides (boolean algebra_0.pdf), Dr. Malek Zein Al-Abidin
1448H/2023 file ((6) Boolean Algebras & Logic Networks), and Math 151-New Syllabus-461.pdf (p.2–3).

Syllabus-461 scope note:
  - S6.1 (12.1): INCLUDED in Final (Ex.1, Ex.4, Ex.5, Table 5, Ex.10, Ex.11, Ex.12)
  - S6.2 (12.2): INCLUDED in Final — official p.3 handout (CSP, CPS via Table + Duality + Complement)
  - S6.3 (12.4): INCLUDED in Final (Ex.1–4 and definitions up to p.835; Quine–McCluskey & Don't-Cares EXCLUDED)
  - S6.4 (12.3): EXCLUDED from Final per Syllabus-461 (included here for completeness)
"""

LESSONS_CH6 = {
    "S6.1": {
        "summaryAr": r"يدرس هذا الدرس العمليات البولية الأساسية على المجموعة $B = \{0, 1\}$، وترتيب أولوياتها، ومطابقتها مع المنطق القضوي، و**جدول القوانين الكامل (Table 5)**، و**مبدأ الثنائية ($Duality\ Principle$)** لتحويل أي تعبير أو قانون إلى ثنائيه $E^d$. داخل بالكامل في الاختبار النهائي حسب خطة 461 (Rosen 12.1).",
        "summaryEn": r"Boolean operations on $\{0,1\}$, operator precedence, Boolean functions, complete Table 5 Boolean identities, and the Principle of Duality ($E^d$: swap $+\leftrightarrow\cdot$ and $0\leftrightarrow 1$ without complementing literals).",
        "terms": [
            {"ar": "المجموعة البولية", "en": "Boolean Set", "symbol": r"B = \{0, 1\}"},
            {"ar": "المتمم (النفي)", "en": "Complement", "symbol": r"\bar{0}=1,\; \bar{1}=0"},
            {"ar": "الجمع البولي", "en": "Boolean Sum (OR)", "symbol": r"x + y"},
            {"ar": "الضرب البولي", "en": "Boolean Product (AND)", "symbol": r"x \cdot y = xy"},
            {"ar": "دالة بولية", "en": "Boolean Function of degree n", "symbol": r"F : B^n \to B"},
            {"ar": "ثنائي التعبير", "en": "Dual of an Expression", "symbol": r"E^d"},
        ],
        "definitions": [
            {
                "kind": "definition",
                "titleAr": "العمليات البولية الثلاث وأولوية التنفيذ",
                "titleEn": "Boolean Operations on {0, 1} & Precedence",
                "bodyAr": r"يعمل الجبر البولي على $B = \{0, 1\}$ بثلاث عمليات أساسية تُناظر المنطق القضوي ($0 \leftrightarrow F,\ 1 \leftrightarrow T,\ + \leftrightarrow \lor,\ \cdot \leftrightarrow \land,\ \bar{\phantom{x}} \leftrightarrow \neg$): **المتمم**: $\bar{0} = 1,\ \bar{1} = 0$؛ **الجمع البولي**: $1+1=1,\ 1+0=1,\ 0+1=1,\ 0+0=0$؛ **الضرب البولي**: $1\cdot 1=1,\ 1\cdot 0=0,\ 0\cdot 1=0,\ 0\cdot 0=0$. وعند غياب الأقواس يكون ترتيب الأولويات من الأعلى للأدنى: (1) المتمم ($\bar{x}$)، (2) الضرب ($\cdot$)، (3) الجمع ($+$).",
                "tex": r"\text{Precedence: } (\;\;) \;\longrightarrow\; \overline{(\;\;)} \;\longrightarrow\; (\cdot) \;\longrightarrow\; (+)",
            },
            {
                "kind": "table",
                "titleAr": "الجدول الكامل لقوانين الجبر البولي (Table 5 — Rosen 12.1)",
                "titleEn": "Complete Table 5 Boolean Identities",
                "bodyAr": r"هذه هي جميع القوانين المعتمدة رسمياً في منهج جامعة الملك سعود (Table 5). لاحظ أن كل صف يحتوي على **زوج ثنائي** (إلا المتمم المزدوج وقانوني الوحدة/الصفر اللذين يرتبطان بنفسهما أو ببعضهما):",
                "table": {
                    "headers": ["اسم القانون (AR / EN)", "الصيغة الأولى", "الثنائي ($E^d$)"],
                    "rows": [
                        ["المتمم المزدوج (Double Complement)", r"$\overline{\bar{x}} = x$", r"$\overline{\bar{x}} = x$"],
                        ["الأحادية / التساوي (Idempotent)", r"$x + x = x$", r"$x \cdot x = x$"],
                        ["المحايد (Identity)", r"$x + 0 = x$", r"$x \cdot 1 = x$"],
                        ["الهيمنة (Domination)", r"$x + 1 = 1$", r"$x \cdot 0 = 0$"],
                        ["الإبدال (Commutative)", r"$x + y = y + x$", r"$xy = yx$"],
                        ["التجميع (Associative)", r"$x + (y + z) = (x + y) + z$", r"$x(yz) = (xy)z$"],
                        ["التوزيع (Distributive)", r"$x + yz = (x + y)(x + z)$", r"$x(y + z) = xy + xz$"],
                        ["دي مورجان (De Morgan)", r"$\overline{xy} = \bar{x} + \bar{y}$", r"$\overline{x + y} = \bar{x}\bar{y}$"],
                        ["الامتصاص (Absorption)", r"$x + xy = x$", r"$x(x + y) = x$"],
                        ["الوحدة والصفر (Unit / Zero)", r"$x + \bar{x} = 1$", r"$x \cdot \bar{x} = 0$"],
                    ],
                },
                "noteAr": r"انتبه للفرق الجوهري عن الجبر العادي: في الجبر البولي **الجمع يتوزع على الضرب** ($x + yz = (x+y)(x+z)$)، كما أن $1 + 1 = 1$ وليس $2$!",
            },
            {
                "kind": "law",
                "titleAr": "مبدأ الثنائية (Principle of Duality)",
                "titleEn": "Principle of Duality (E^d)",
                "bodyAr": r"يُحصل على **ثنائي ($Dual$)** التعبير البولي $E$ — ويرمز له $E^d$ — بتبديل كل جمع وضرب ($+ \leftrightarrow \cdot$) وتبديل كل $0$ و $1$ ($0 \leftrightarrow 1$) **مع الحفاظ على الأقواس وبنية المتممات دون المساس بالمتغيرات أو عكسها أبداً!**. وإذا كانت المتطابقة $E_1 = E_2$ صحيحة، فإن متطابقتها الثنائية $E_1^d = E_2^d$ صحيحة أيضاً تلقائياً.",
                "tex": r"E \;\xrightarrow[\;0 \leftrightarrow 1\;]{\;+ \leftrightarrow \cdot\;}\; E^d \qquad \text{(Do NOT complement literals!)}",
                "noteAr": r"لأخذ ثنائي متطابقة، ضع أقواساً حول الضرب الضمني أولاً قبل التبديل! مثلاً: $x + yz = x + (y\cdot z)$ فيصبح ثنائيه $x \cdot (y + z)$. كذلك ثنائي $\overline{y+z}$ هو $\overline{y\cdot z}$ وليس $\bar{y}\bar{z}$ (مع أن القيمتين متساويتان بعد تطبيق دي مورجان!).",
            },
        ],
        "playbookAr": [
            r"عند تقييم تعبير بولي عددي: احسب داخل الأقواس والمتممات أولاً، ثم الضرب البولي ($\cdot$)، وأخيراً الجمع البولي ($+$).",
            r"عند إيجاد الثنائي $E^d$: اكتب **كل** عمليات الضرب الضمنية بصراحة بنقطة ($\cdot$) وأقواس، ثم نفّذ التبديلين فقط ($+ \leftrightarrow \cdot$ و $0 \leftrightarrow 1$) **ولا تعكس أي متغير**.",
            r"لإثبات صحة قانون بولي جديد: إما أن تنشئ جدول قيم كامل من $2^n$ صفاً (وتبين تطابق العمودين)، أو تستخدم قوانين **Table 5** خطوة بخطوة مع كتابة اسم القانون المستخدم في كل خطوة.",
            r"للتحقق السريع من أي ثنائي $F^d$ أوجدته: تحقق بالمعادلة $F^d(x_1,\dots,x_n) = \overline{F(\bar{x}_1,\dots,\bar{x}_n)}$ عند زوج من القيم.",
        ],
        "workedExamples": [
            {
                "titleAr": "تقييم تعبير بولي وترجمته إلى المنطق القضوي",
                "sourceTag": "KSU Beamer — Ex. 1.1 & 1.2 / Dr. Malek Ex. 1",
                "problem": r"(a) أوجد قيمة التعبير البولي $1 \cdot 0 + \overline{(0 + 1)}$. (b) ترجم المساواة الناتجة إلى تكافؤ منطقي في المنطق القضوي.",
                "ideaAr": r"نطبّق أولويات العمليات البولية بدقة (الأقواس والمتمم، ثم الضرب، ثم الجمع)، ثم نحوّل كل رمز إلى نظيره المنطقي.",
                "stepsAr": [
                    r"الفرع (a): نحسب داخل القوس أولاً: $0 + 1 = 1$.",
                    r"نأخذ المتمم: $\overline{(0 + 1)} = \bar{1} = 0$.",
                    r"نحسب الضرب البولي: $1 \cdot 0 = 0$.",
                    r"نجمع الناتجين: $0 + 0 = 0$. إذن $1 \cdot 0 + \overline{(0 + 1)} = 0$.",
                    r"الفرع (b): نستبدل $1 \to T$، $0 \to F$، $\cdot \to \land$، $+ \to \lor$، والمتمم $\to \neg$:",
                    r"$$(T \land F) \lor \neg(F \lor T) \equiv F.$$",
                ],
                "answerAr": r"(a) القيمة تساوي $0$. (b) التكافؤ المنطقي: $(T \land F) \lor \neg(F \lor T) \equiv F$.",
                "checkAr": r"تحقق في المنطق: $T \land F \equiv F$، و $F \lor T \equiv T$ ونفيها $F$، وفصل $F \lor F \equiv F$ ✓.",
            },
            {
                "titleAr": "إيجاد ثنائي تعابير بولية (Duality) مع المتممات والأقواس",
                "sourceTag": "KSU Beamer — Ex. 1.9 / Dr. Malek Ex. 2",
                "problem": r"أوجد ثنائي ($Dual$) كل من التعابير البولية التالية: (a) $x(y + 0)$، (b) $x \cdot 1 + \overline{(y + z)}$، (c) المتطابقة $x(x + y) = x$.",
                "ideaAr": r"نُظهر جميع النقاط والأقواس أولاً حتى لا نخطئ في أولويات العمليات بعد التبديل، ثم نبدّل $+ \leftrightarrow \cdot$ و $0 \leftrightarrow 1$ دون المساس بأي متغير أو متمم.",
                "stepsAr": [
                    r"الفرع (a): نكتبه $x \cdot (y + 0)$. نبدّل $\cdot \leftrightarrow +$ و $0 \to 1$: ينتج $x + (y \cdot 1)$ (ويمكن تبسيطه لاحقاً إلى $x + y$، لكن **الثنائي المباشر** هو $x + (y \cdot 1)$).",
                    r"الفرع (b): نكتبه $(x \cdot 1) + \overline{(y + z)}$. نبدّل كل $+$ و $\cdot$ و $1 \to 0$ مع إبقاء الشرطة العلوية فوق القوس: ينتج $(x + 0) \cdot \overline{(y \cdot z)} = (x + 0)\overline{yz}$.",
                    r"الفرع (c): نأخذ ثنائي الطرفين في $x \cdot (x + y) = x$: نحصل على متطابقة الامتصاص الثانية $x + xy = x$.",
                ],
                "answerAr": r"(a) $x + (y \cdot 1)$ | (b) $(x + 0)\overline{yz}$ | (c) $x + xy = x$.",
                "checkAr": r"تحقق من (b) بالعلاقة $F^d(x,y,z) = \overline{F(\bar{x},\bar{y},\bar{z})}$ عند $(x,y,z)=(1,1,0)$: $F(0,0,1) = 0 \cdot 1 + \overline{0+1} = 0+0 = 0 \implies \bar{F}=1$، و $F^d(1,1,0) = (1+0)\overline{1\cdot 0} = 1\cdot 1 = 1$ ✓.",
            },
            {
                "titleAr": "إثبات قانون الامتصاص باستخدام قوانين Table 5",
                "sourceTag": "KSU Beamer — Ex. 1.8 (Rosen 12.1)",
                "problem": r"أثبت قانون الامتصاص $x(x + y) = x$ باستخدام القوانين الأخرى في Table 5 دون استعمال جدول القيم، مع ذكر اسم كل قانون في كل خطوة.",
                "ideaAr": r"نُحوّل $x$ إلى $(x + 0)$ لكي يصبح الطرفان قابلَين لتطبيق قانون توزيع الجمع على الضرب عكسياً.",
                "stepsAr": [
                    r"$x(x + y) = (x + 0)(x + y)$ — قانون المحايد للجمع ($Identity\ Law$).",
                    r"$= x + (0 \cdot y)$ — قانون توزيع الجمع على الضرب ($Distributive\ Law$).",
                    r"$= x + (y \cdot 0)$ — قانون الإبدال للضرب ($Commutative\ Law$).",
                    r"$= x + 0$ — قانون الهيمنة للضرب ($Domination\ Law$).",
                    r"$= x$ — قانون المحايد للجمع ($Identity\ Law$).",
                ],
                "answerAr": r"إذن $x(x + y) = x$ لكل $x, y \in B$، وبمبدأ الثنائية يثبت أيضاً $x + xy = x$.",
                "checkAr": r"تحقق سريع بالقيم الأربع $(x,y)\in\{0,1\}^2$: إذا $x=0$ فـ $0(0+y)=0=x$؛ وإذا $x=1$ فـ $1(1+y)=1\cdot 1=1=x$ ✓.",
            },
            {
                "titleAr": "التحقق من قانون التوزيع بجدول القيم الكامل",
                "sourceTag": "KSU Beamer — Ex. 1.6 / Dr. Malek p.3",
                "problem": r"تحقق من صحة قانون التوزيع $x(y + z) = xy + xz$ باستخدام جدول القيم الكامل ($8$ صفوف).",
                "ideaAr": r"نُقيّم الطرف الأيسر $x(y+z)$ والطرف الأيمن $xy + xz$ عند جميع التركيبات الثماني $(x,y,z) \in \{0,1\}^3$ ونبين تطابق العمودين تماماً.",
                "stepsAr": [
                    r"نبني الجدول لكل من $x, y, z \in \{0, 1\}$ بالترتيب الرسمي التنازلي (من $1,1,1$ إلى $0,0,0$).",
                    r"نلاحظ أن عند $x = 0$ يكون كلا الطرفين صفراً مباشرة؛ وعند $x = 1$ يصبح كلا الطرفين مساوياً لـ $y + z$.",
                    r"بما أن العمودين $x(y+z)$ و $xy + xz$ متطابقان في جميع الصفوف الثمانية، فإن المتطابقة صحيحة.",
                ],
                "answerAr": r"قيم العمودين متطابقة بالكامل: $(1, 1, 1, 0, 0, 0, 0, 0)$، إذن $x(y+z) = xy + xz$ متطابقة صحيحة.",
                "checkAr": r"جدول التحقق الكامل (مرتب من $1,1,1$ إلى $0,0,0$): $(1,1,1)\!\to\!1$, $(1,1,0)\!\to\!1$, $(1,0,1)\!\to\!1$, $(1,0,0)\!\to\!0$, وجميع صفوف $x=0$ تعطي $0$ في الطرفين ✓.",
            },
        ],
        "pitfallsAr": [
            r"عكس المتغيرات عند حساب الثنائي $E^d$! هذا **أكثر خطأ شيوعاً**: ثنائي $x + \bar{y}$ هو $x \cdot \bar{y}$ وليس $\bar{x} \cdot y$! الثنائي يبدّل العمليات ($+ \leftrightarrow \cdot$) والثوابت ($0 \leftrightarrow 1$) فقط.",
            r"نسيان الأقواس عند أخذ الثنائي: ثنائي $x + yz$ هو $x(y + z)$ وليس $x \cdot y + z$!",
            r"الخلط بين أولوية الضرب والجمع في الجبر البولي: $1 + 1 \cdot 0 = 1 + 0 = 1$ وليس $(1+1)\cdot 0 = 0$.",
            r"خطأ كتابة $x + x = 2x$ أو $x \cdot x = x^2$! في الجبر البولي: $x + x = x$ و $x \cdot x = x$ دائماً (قانون الأحادية $Idempotent$).",
        ],
    },
    "S6.2": {
        "summaryAr": r"يتناول هذا الدرس المتغيرات الحرفية ($Literals$)، والحدود الصغرى ($Minterms$) والحدود الكبرى ($Maxterms$)، وطرق إيجاد الصيغتين القانونيتين **$\operatorname{CSP}(f)$** (مجموع الحدود الصغرى) و **$\operatorname{CPS}(f)$** (حاصل ضرب الحدود الكبرى) بالطرق الثلاث الرسمية من **ملف خطة 461 (ص 3)**: (1) من جدول القيم، (2) بقاعدة الثنائية الرسمية $\operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d$، (3) بقاعدة المتمم $\operatorname{CPS}(f) = \overline{\operatorname{CSP}(\bar{f})}$. داخل بالكامل في النهائي (Rosen 12.2).",
        "summaryEn": r"Literals, minterms, maxterms, Complete Sum-of-Products $\operatorname{CSP}(f)$ (truth table + algebraic expansion), and Complete Product-of-Sums $\operatorname{CPS}(f)$ via ALL 3 methods: truth table zeros, official Syllabus-461 duality identity $\operatorname{CPS}(f)=[\operatorname{CSP}(f^d)]^d$, and complement identity $\operatorname{CPS}(f)=\overline{\operatorname{CSP}(\bar{f})}$.",
        "terms": [
            {"ar": "متغير حرفي", "en": "Literal", "symbol": r"x_i \;\text{or}\; \bar{x}_i"},
            {"ar": "حد أصغر (مينترم)", "en": "Minterm", "symbol": r"y_1 y_2 \cdots y_n"},
            {"ar": "حد أكبر (ماكسترم)", "en": "Maxterm", "symbol": r"y_1 + y_2 + \cdots + y_n"},
            {"ar": "مجموع المضروبات الكامل", "en": "CSP (DNF)", "symbol": r"\operatorname{CSP}(f)"},
            {"ar": "مضروب المجاميع الكامل", "en": "CPS (CNF)", "symbol": r"\operatorname{CPS}(f)"},
            {"ar": "ثنائي الدالة", "en": "Dual Function", "symbol": r"f^d"},
        ],
        "definitions": [
            {
                "kind": "definition",
                "titleAr": "المتغير الحرفي والحد الأصغر والحد الأكبر",
                "titleEn": "Literals, Minterms & Maxterms (Syllabus-461 p.3)",
                "bodyAr": (
                    r"**المتغير الحرفي ($Literal$)** هو متغير بولي $x_i$ أو متممه $\bar{x}_i$. لـ $n$ متغيراً:" "\n"
                    r"• **الحد الأصغر ($Minterm$)**: حاصل ضرب $n$ من الحرفيات (حرف واحد لكل متغير بالضبط)، ويساوي $1$ عند **تركيبة وحيدة فقط** (نضع $x_i$ إذا كانت قيمته $1$، ونضع $\bar{x}_i$ إذا كانت قيمته $0$)." "\n"
                    r"• **الحد الأكبر ($Maxterm$)**: حاصل جمع $n$ من الحرفيات (حرف واحد لكل متغير بالضبط)، ويساوي $0$ عند **تركيبة وحيدة فقط** (نضع $x_i$ إذا كانت قيمته $0$، ونضع $\bar{x}_i$ إذا كانت قيمته $1$)."
                ),
                "table": {
                    "headers": ["المفهوم", "العملية", "متى نأخذه من الجدول؟", "ترميز المتغير عند القيمة $1$", "ترميز المتغير عند القيمة $0$"],
                    "rows": [
                        ["Minterm ← $\\operatorname{CSP}(f)$", "ضرب (ثم جمعها)", r"صفوف $f = 1$", r"$x_i$", r"$\bar{x}_i$"],
                        ["Maxterm ← $\\operatorname{CPS}(f)$", "جمع (ثم ضربها)", r"صفوف $f = 0$", r"$\bar{x}_i$ (انتبه: العكس!)", r"$x_i$ (انتبه: العكس!)"],
                    ],
                },
            },
            {
                "kind": "law",
                "titleAr": "الطرق الثلاث المعتمدة لإيجاد CPS(f) — خطة 461 ص 3",
                "titleEn": "Three Official Methods for CPS(f)",
                "bodyAr": r"لإيجاد **$\operatorname{CSP}(f)$** نجمع الحدود الصغرى لصفوف $f = 1$ (أو نحوّل جبرياً بإدخال $(x_i + \bar{x}_i) = 1$ لكل متغير غائب والتوزيع وحذف المكرر). ولإيجاد **$\operatorname{CPS}(f)$** لدينا ثلاث طرق متكافئة تماماً:",
                "tex": r"\text{(1) Zeros of } f \qquad \text{(2) } \operatorname{CPS}(f) = \bigl[\operatorname{CSP}(f^d)\bigr]^d \qquad \text{(3) } \operatorname{CPS}(f) = \overline{\operatorname{CSP}(\bar{f})}",
                "noteAr": r"في الاختبار النهائي في جامعة الملك سعود (راجع `Syllabus-461 p.3`)، يُطلب غالباً استخدام **الطريقة (2) بالثنائية** $\operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d$ عندما يقول السؤال «Using Boolean identities». تأكد أن الناتج يطابق طريقة الجدول (1) حرفاً بحرف!",
            },
        ],
        "playbookAr": [
            r"في طريقة الجدول لـ $\operatorname{CSP}(f)$: ظلّل فقط صفوف $f = 1$، واكتب المتغير بدون شرطة للـ $1$ وبشرطة للـ $0$.",
            r"في طريقة الجدول لـ $\operatorname{CPS}(f)$: ظلّل فقط صفوف $f = 0$، واعكس القاعدة: اكتب المتغير **بشرطة** للـ $1$ و**بدون شرطة** للـ $0$ داخل أقواس جمع، ثم اضرب الأقواس.",
            r"في الطريقة الجبرية لـ $\operatorname{CSP}(f)$: افكك الأقواس بالتوزيع، ثم في كل حد ناقص اضرب في $(x_i + \bar{x}_i) = 1$ للمتغير الغائب، ووزّع، واحذف الحدود المتناقضة ($x\bar{x}=0$) والمكررة ($m+m=m$).",
            r"في طريقة الثنائية لـ $\operatorname{CPS}(f)$: (أ) أوجد $f^d$ بتبديل $+ \leftrightarrow \cdot$، (ب) أوجد $\operatorname{CSP}(f^d)$ جبرياً أو بالجدول، (ج) خذ ثنائي الناتج النهائي بتبديل كل جمع وضرب — **لا تعكس أي متغير!**.",
            r"فحص سلامة سريع: يجب أن يكون $(\text{عدد حدود } \operatorname{CSP}) + (\text{عدد حدود } \operatorname{CPS}) = 2^n$ دائماً!",
        ],
        "workedExamples": [
            {
                "titleAr": "المثال الرسمي 1 من خطة 461 (ص 3): f(x, y) = x̄ + y",
                "sourceTag": "Syllabus-461 p.3 — Official Example (2 variables)",
                "problem": r"أوجد $\operatorname{CSP}(f)$ و $\operatorname{CPS}(f)$ للدالة البولية $f(x, y) = \bar{x} + y$ بطريقتين: (1) جدول القيم الكامل، (2) المتطابقات البولية ومبدأ الثنائية.",
                "ideaAr": r"دالة بمتغيرَين فقط ($2^2 = 4$ صفوف)؛ نتحقق أن طريقة الجدول وطريقة التوسيع الجبري والثنائية تعطيان نفس النتيجة حرفياً.",
                "stepsAr": [
                    r"**الطريقة (1): جدول القيم الكامل** (انظر الجدول أدناه):",
                    r"• صفوف $f = 1$ هي $(1,1),\ (0,1),\ (0,0) \implies \operatorname{CSP}(f) = xy + \bar{x}y + \bar{x}\bar{y}$.",
                    r"• صف $f = 0$ الوحيد هو $(1,0) \implies \operatorname{CPS}(f) = (\bar{x} + y)$ (قوس واحد فقط).",
                    r"**الطريقة (2): المتطابقات البولية والثنائية**:",
                    r"• لإيجاد $\operatorname{CSP}(f)$: نُدخل $(y+\bar{y})=1$ للحد الأول و $(x+\bar{x})=1$ للثاني: $$\operatorname{CSP}(f) = \bar{x}(y + \bar{y}) + (x + \bar{x})y = \bar{x}y + \bar{x}\bar{y} + xy + \bar{x}y = xy + \bar{x}y + \bar{x}\bar{y}.$$",
                    r"• لإيجاد $\operatorname{CPS}(f)$ بقاعدة الثنائية: $f^d(x,y) = (\bar{x} + y)^d = \bar{x}y$، وهي حد أصغر جاهز! إذن: $$\operatorname{CPS}(f) = \bigl[\operatorname{CSP}(f^d)\bigr]^d = \bigl[\operatorname{CSP}(\bar{x}y)\bigr]^d = [\bar{x}y]^d = \bar{x} + y.$$",
                    r"**الطريقة (3) للتحقق (بالمتمم)**: $\bar{f} = \overline{\bar{x}+y} = x\bar{y}$ (دي مورجان)، إذن $\operatorname{CPS}(f) = \overline{x\bar{y}} = \bar{x} + y$.",
                ],
                "table": {
                    "headers": ["$x$", "$y$", "$\\bar{x}$", "$f(x,y)=\\bar{x}+y$", "الحد القانوني"],
                    "rows": [
                        ["1", "1", "0", "1", r"Minterm: $xy$"],
                        ["1", "0", "0", "0", r"Maxterm: $(\bar{x} + y)$"],
                        ["0", "1", "1", "1", r"Minterm: $\bar{x}y$"],
                        ["0", "0", "1", "1", r"Minterm: $\bar{x}\bar{y}$"],
                    ],
                },
                "answerAr": r"$\operatorname{CSP}(f) = xy + \bar{x}y + \bar{x}\bar{y}$، و $\operatorname{CPS}(f) = (\bar{x} + y)$.",
                "checkAr": r"مجموع عدد الحدود $= 3 + 1 = 4 = 2^2$، والطرق الثلاث متطابقة تماماً مع ورقة خطة 461 ص 3 ✓.",
            },
            {
                "titleAr": "المثال الرسمي 2 من خطة 461 (ص 3): Rosen Ex. 3 — f(x,y,z) = (x+y)z̄",
                "sourceTag": "Syllabus-461 p.3 — Official Example 3 (f^d = xy + z̄)",
                "problem": r"لتكن $f(x, y, z) = (x + y)\bar{z}$ (حيث $f^d(x, y, z) = xy + \bar{z}$). أوجد $\operatorname{CSP}(f)$ و $\operatorname{CPS}(f)$ بجميع الطرق الثلاث: (1) جدول القيم، (2) الثنائية $\operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d$، (3) المتمم $\operatorname{CPS}(f) = \overline{\operatorname{CSP}(\bar{f})}$.",
                "ideaAr": r"نتوسع جبرياً في $f$ لإيجاد $\operatorname{CSP}(f)$ ($3$ حدود صغرى)، ثم نحسب الـ $5$ حدود كبرى بكل طريقة من الطرق الثلاث للتحقق التام.",
                "stepsAr": [
                    r"**إيجاد $\operatorname{CSP}(f)$ جبرياً**: $$f(x,y,z) = (x+y)\bar{z} = x\bar{z} + y\bar{z} = x(y+\bar{y})\bar{z} + (x+\bar{x})y\bar{z} = xy\bar{z} + x\bar{y}\bar{z} + \bar{x}y\bar{z}.$$",
                    r"**(1) $\operatorname{CPS}(f)$ من جدول القيم** (صفوف $f = 0$ الخمسة هي $(1,1,1),\ (1,0,1),\ (0,1,1),\ (0,0,1),\ (0,0,0)$): $$\operatorname{CPS}(f) = (\bar{x}+\bar{y}+\bar{z})(\bar{x}+y+\bar{z})(x+\bar{y}+\bar{z})(x+y+\bar{z})(x+y+z).$$",
                    r"**(2) $\operatorname{CPS}(f)$ بالثنائية الرسمية** $\operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d$:",
                    r"• نأخذ الثنائي: $f^d(x,y,z) = xy + \bar{z}$.",
                    r"• نوسّع $\operatorname{CSP}(f^d)$: $$\operatorname{CSP}(f^d) = xy(z+\bar{z}) + (x+\bar{x})(y+\bar{y})\bar{z} = xyz + xy\bar{z} + x\bar{y}\bar{z} + \bar{x}y\bar{z} + \bar{x}\bar{y}\bar{z}.$$",
                    r"• نأخذ ثنائي الناتج (نبدّل $+ \leftrightarrow \cdot$ فقط دون عكس أي حرف): $$\bigl[\operatorname{CSP}(f^d)\bigr]^d = (x+y+z)(x+y+\bar{z})(x+\bar{y}+\bar{z})(\bar{x}+y+\bar{z})(\bar{x}+\bar{y}+\bar{z}).$$",
                    r"**(3) $\operatorname{CPS}(f)$ بالمتمم**: $\bar{f} = \overline{(x+y)\bar{z}} = \bar{x}\bar{y} + z$، إذن $\operatorname{CSP}(\bar{f}) = \bar{x}\bar{y}\bar{z} + \bar{x}\bar{y}z + \bar{x}yz + x\bar{y}z + xyz$، وبأخذ متممها (بدي مورجان) نحصل على نفس الـ $5$ حدود كبرى!",
                ],
                "table": {
                    "headers": ["$x$", "$y$", "$z$", "$f=(x+y)\\bar{z}$", "$f^d=xy+\\bar{z}$", "Maxterm لـ $f=0$ / Minterm لـ $f^d=1$"],
                    "rows": [
                        ["1", "1", "1", "0", "1", r"$M: (\bar{x}+\bar{y}+\bar{z})$ | $m^d: xyz$"],
                        ["1", "1", "0", "1", "1", r"$m: xy\bar{z}$ | $m^d: xy\bar{z}$"],
                        ["1", "0", "1", "0", "0", r"$M: (\bar{x}+y+\bar{z})$"],
                        ["1", "0", "0", "1", "1", r"$m: x\bar{y}\bar{z}$ | $m^d: x\bar{y}\bar{z}$"],
                        ["0", "1", "1", "0", "0", r"$M: (x+\bar{y}+\bar{z})$"],
                        ["0", "1", "0", "1", "1", r"$m: \bar{x}y\bar{z}$ | $m^d: \bar{x}y\bar{z}$"],
                        ["0", "0", "1", "0", "0", r"$M: (x+y+\bar{z})$"],
                        ["0", "0", "0", "0", "1", r"$M: (x+y+z)$ | $m^d: \bar{x}\bar{y}\bar{z}$"],
                    ],
                },
                "answerAr": r"$\operatorname{CSP}(f) = xy\bar{z} + x\bar{y}\bar{z} + \bar{x}y\bar{z}$، و $\operatorname{CPS}(f) = (x+y+z)(x+y+\bar{z})(x+\bar{y}+\bar{z})(\bar{x}+y+\bar{z})(\bar{x}+\bar{y}+\bar{z})$.",
                "checkAr": r"لاحظ لماذا تطابقت الطريقتان رغم انعكاس الترتيب: حد $m^d = xyz$ يعطي عند الثنائي $(x+y+z)$ وهو ماكسترم صف $(0,0,0)$ بالضبط! ومجموع الحدود $3 + 5 = 8 = 2^3$ ✓.",
            },
            {
                "titleAr": "بناء CSP و CPS من وصف شرطي للدالة (سؤال د. مالك)",
                "sourceTag": "Dr. Malek 1448H — Ch. 6 Q6",
                "problem": r"لتكن $f(x, y, z) = 1$ إذا وفقط إذا كان $x = y$ و $x \neq z$ (وتساوي $0$ فيما عدا ذلك). أوجد $\operatorname{CSP}(f)$ و $\operatorname{CPS}(f)$.",
                "ideaAr": r"نستخرج مباشرةً جميع الثلاثيات $(x,y,z)\in\{0,1\}^3$ التي تحقق الشرط: لا توجد سوى حالتين ($x=y=1, z=0$ أو $x=y=0, z=1$).",
                "stepsAr": [
                    r"تحديد صفوف $f = 1$: (1) $x=1, y=1, z=0 \implies$ المينترم $xy\bar{z}$؛ (2) $x=0, y=0, z=1 \implies$ المينترم $\bar{x}\bar{y}z$.",
                    r"إذن مباشرةً: $\operatorname{CSP}(f) = xy\bar{z} + \bar{x}\bar{y}z$.",
                    r"تحديد صفوف $f = 0$: الست ثلاثيات المتبقية هي $(1,1,1),\ (1,0,1),\ (1,0,0),\ (0,1,1),\ (0,1,0),\ (0,0,0)$.",
                    r"نكتب الماكسترم لكل صف من الصفوف الستة (عكس الإشارة: $1\to\bar{\phantom{x}},\ 0\to$ بدون شرطة).",
                ],
                "answerAr": r"$\operatorname{CSP}(f) = xy\bar{z} + \bar{x}\bar{y}z$، و $\operatorname{CPS}(f) = (\bar{x}+\bar{y}+\bar{z})(\bar{x}+y+\bar{z})(\bar{x}+y+z)(x+\bar{y}+\bar{z})(x+\bar{y}+z)(x+y+z)$.",
                "checkAr": r"عدد المينترمز ($2$) + عدد الماكسترمس ($6$) $= 8 = 2^3$؛ واختبار $(1,1,0)$ يعطي $1$ في $\operatorname{CSP}$ ولا يجعل أي قوس صفراً في $\operatorname{CPS}$ ✓.",
            },
            {
                "titleAr": "التحويل الجبري المباشر لدالة ثلاثية إلى CSP و CPS بالثنائية",
                "sourceTag": "Exam-Style (Dr. Malek Q3–Q5 style)",
                "problem": r"لتكن $f(x, y, z) = (x + \bar{y})(\bar{x} + z)$. أوجد $\operatorname{CSP}(f)$ و $\operatorname{CPS}(f)$ باستخدام المتطابقات البولية فقط.",
                "ideaAr": r"نفكّك $f$ بالتوزيع ونلغي $x\bar{x}=0$ لإيجاد $\operatorname{CSP}(f)$، ثم نطبق $\operatorname{CPS}(f) = [\operatorname{CSP}(f^d)]^d$ لإيجاد $\operatorname{CPS}(f)$.",
                "stepsAr": [
                    r"**$\operatorname{CSP}(f)$**: نفكك بالتوزيع: $$f = x\bar{x} + xz + \bar{x}\bar{y} + \bar{y}z = 0 + xz + \bar{x}\bar{y} + \bar{y}z.$$",
                    r"نوسّع كل حد بالمتغير الغائب: $xz(y+\bar{y}) = xyz + x\bar{y}z$؛ $\bar{x}\bar{y}(z+\bar{z}) = \bar{x}\bar{y}z + \bar{x}\bar{y}\bar{z}$؛ $\bar{y}z(x+\bar{x}) = x\bar{y}z + \bar{x}\bar{y}z$.",
                    r"نحذف المكرر ($m+m=m$): $$\operatorname{CSP}(f) = xyz + x\bar{y}z + \bar{x}\bar{y}z + \bar{x}\bar{y}\bar{z}.$$",
                    r"**$\operatorname{CPS}(f)$ بالثنائية**: أولاً $f^d = x\bar{y} + \bar{x}z$.",
                    r"نوسّع $\operatorname{CSP}(f^d) = x\bar{y}(z+\bar{z}) + \bar{x}(y+\bar{y})z = x\bar{y}z + x\bar{y}\bar{z} + \bar{x}yz + \bar{x}\bar{y}z$.",
                    r"نأخذ الثنائي (تبديل $+ \leftrightarrow \cdot$ فقط): $$\operatorname{CPS}(f) = (x+\bar{y}+z)(x+\bar{y}+\bar{z})(\bar{x}+y+z)(\bar{x}+\bar{y}+z).$$",
                ],
                "answerAr": r"$\operatorname{CSP}(f) = xyz + x\bar{y}z + \bar{x}\bar{y}z + \bar{x}\bar{y}\bar{z}$، و $\operatorname{CPS}(f) = (x+\bar{y}+z)(x+\bar{y}+\bar{z})(\bar{x}+y+z)(\bar{x}+\bar{y}+z)$.",
                "checkAr": r"تحقق عند $(x,y,z)=(1,1,0)$: $f=(1+0)(0+0)=0$؛ وفي $\operatorname{CPS}$ القوس $(\bar{x}+\bar{y}+z)=(0+0+0)=0$ ✓. ومجموع الحدود $4+4=8=2^3$ ✓.",
            },
        ],
        "pitfallsAr": [
            r"الخلط بين قاعدة كتابة المينترم وقاعدة كتابة الماكسترم! المينترم يكتب المتغير **بشرطة عند $0$**، أما الماكسترم فيكتب المتغير **بشرطة عند $1$**.",
            r"عكس المتغيرات في الخطوة الأخيرة من طريقة الثنائية $[\operatorname{CSP}(f^d)]^d$! لا تعكس أي شرطة أبداً؛ فقط بدّل الجمع وضرب الحدود.",
            r"نسيان حذف الحدود المكررة بعد التوزيع (مثل $\bar{x}y + \bar{x}y = \bar{x}y$) أو نسيان أن $x\bar{x} = 0$ و $x + \bar{x} = 1$.",
            r"التوقف عند حد ناقص متغير (مثل كتابة $x\bar{z}$ في $\operatorname{CSP}$ لدالة ثلاثية) — كل حد في $\operatorname{CSP}$ و $\operatorname{CPS}$ يجب أن يضم **جميع** المتغيرات الـ $n$!",
        ],
    },
    "S6.3": {
        "summaryAr": r"يتناول هذا الدرس تبسيط الدوال البولية بيانياً باستخدام **خرائط كارنو ($Karnaugh\ Maps\ /\ K\text{-}maps$)** لـ $2$ و $3$ و $4$ متغيرات، بترتيب **كود جراي ($Gray\ Code$: `00, 01, 11, 10`)**، والتجاور الدائري ($Wrap\text{-}around$)، وقواعد تجميع المستطيلات ذات الحجم $2^k$ لإيجاد **$\operatorname{MSP}(f)$**. **تنبيه خطة 461**: المطلوب حتى ص 835 من Rosen 12.4؛ طريقتا **Quine–McCluskey** و **Don't-Cares غير داخلتين** في الاختبار النهائي.",
        "summaryEn": r"2-, 3-, and 4-variable Karnaugh maps with Gray code ordering (`00, 01, 11, 10`), wrap-around adjacency, power-of-2 rectangle grouping rules, prime & essential prime implicants, and reading $\operatorname{MSP}(f)$. Note: Quine–McCluskey and Don't-Cares are excluded per Syllabus-461.",
        "terms": [
            {"ar": "خريطة كارنو", "en": "Karnaugh Map (K-map)", "symbol": r"2^n \text{ cells}"},
            {"ar": "ترتيب كود جراي", "en": "Gray Code Order", "symbol": r"00,\, 01,\, 11,\, 10"},
            {"ar": "أدنى مجموع مضروبات", "en": "Minimal Sum-of-Products", "symbol": r"\operatorname{MSP}(f)"},
            {"ar": "متضمّن أولي", "en": "Prime Implicant", "symbol": r"\text{Maximal } 2^k \text{ block}"},
            {"ar": "متضمّن أولي أساسي", "en": "Essential Prime Implicant", "symbol": r"\text{Unique } 1\text{-cell cover}"},
        ],
        "definitions": [
            {
                "kind": "definition",
                "titleAr": "بنية خرائط كارنو وترتيب كود جراي",
                "titleEn": "Gray Code Ordering & Adjacency (2, 3, 4 variables)",
                "bodyAr": r"في خريطة كارنو تمثل كل خلية **مينترماً واحداً**. نرتّب الصفوف والأعمدة بترتيب **كود جراي (`00, 01, 11, 10`)** — أو أي إزاحة دائرية له مثل ترتيب شرائح KSU (`11, 10, 00, 01`) — بحيث يختلف كل صفين متجاورين أو عمودين متجاورين في **متغير واحد فقط**. كما أن الخريطة **ملتفة دائرياً ($Wrap\text{-}around$)**: العمود الأول مجاور للعمود الأخير، والصف الأول مجاور للصف الأخير، والزوايا الأربع متجاورة معاً في مجموعة حجمها $4$!",
                "table": {
                    "headers": ["عدد المتغيرات", "الأبعاد", "التسمية القياسية (Gray Code)", "تأثير حجم المجموعة ($2^k$)"],
                    "rows": [
                        [r"$n = 2$", r"$2 \times 2$ ($4$ خلايا)", r"صف: $x\in\{0,1\}$، عمود: $y\in\{0,1\}$", "خلية = حد بمتغيرَين؛ 2 = متغير واحد؛ 4 = الثابت $1$."],
                        [r"$n = 3$", r"$2 \times 4$ ($8$ خلايا)", r"صف: $\bar{x}, x$؛ عمود: $yz = 00, 01, 11, 10$", "1 = 3 حروف؛ 2 = حرفان؛ 4 = حرف واحد؛ 8 = $1$."],
                        [r"$n = 4$", r"$4 \times 4$ ($16$ خلية)", r"صف: $xy = 00, 01, 11, 10$؛ عمود: $zw = 00, 01, 11, 10$", "1 = 4؛ 2 = 3؛ 4 = 2؛ 8 = 1؛ 16 = $1$."],
                    ],
                },
                "noteAr": r"خريطة القالب لـ 3 متغيرات: في `00, 01, 11, 10` تكون الأعمدة بالترتيب $\bar{y}\bar{z},\ \bar{y}z,\ yz,\ y\bar{z}$. وتذكّر: **Quine–McCluskey و Don't-Cares مستبعدتان في خطة 461**.",
            },
            {
                "kind": "law",
                "titleAr": "قواعد تجميع الخلايا وقراءة MSP(f)",
                "titleEn": "K-map Grouping Rules for MSP(f)",
                "bodyAr": (
                    r"لإيجاد **$\operatorname{MSP}(f)$** (أبسط مجموع مضروبات) من خريطة كارنو:" "\n"
                    r"1. نجمع الخلايا التي تحمل **`1`** فقط (ولا نضم أي خلية **`0`**)." "\n"
                    r"2. يجب أن يكون كل تجمع **مستطيلاً** (بما يشمل الالتفاف الدائري بين الطرفين أو الزوايا الأربع) وحجمه **قوة للعدد $2$**: $1, 2, 4, 8,$ أو $16$." "\n"
                    r"3. نختار **أكبر مستطيلات ممكنة** (لتقليل عدد الحرفيات في كل حد)، ونسمح **بالتداخل ($Overlap$)** إذا سمح بتكبير مجموعة." "\n"
                    r"4. نأخذ **أقل عدد من المجموعات** لتغطية جميع الـ `1`s: نبدأ أولاً بـ **المتضمّنات الأولية الأساسية ($Essential\ Prime\ Implicants$)** التي تغطي `1` لا يمكن تغطيته بغيرها، ثم نحذف أي مجموعة صارت مغطاة بالكامل بغيرها (مثل الصف الزائد في Slide 50!)." "\n"
                    r"5. لقراءة حد كل مجموعة: نحتفظ فقط بـ **المتغيرات الثابتة القيمة** داخل جميع خلايا المجموعة، ونحذف المتغير الذي يتغير بين $0$ و $1$."
                ),
                "tex": r"\text{Block of size } 2^k \text{ in } n\text{-var K-map} \;\implies\; (n - k) \text{ literals in its product term}",
            },
        ],
        "playbookAr": [
            r"قبل التجميع، **تأكد من ترتيب `00, 01, 11, 10`** (أو اكتب تسميات الحروف فوق كل عمود ويسار كل صف حتى لا تخطئ أبداً في الخانة الثالثة والرابعة).",
            r"ابحث دائماً عن المجموعات الكبرى أولاً بالترتيب: $8 \to 4 \to 2 \to 1$، وتفقد صراحةً **الالتفاف اليمين-يسار** و **الالتفاف الأعلى-أسفل** و **الزوايا الأربع**.",
            r"لا تضف مجموعة «جميلة» كبيرة إذا كانت **كل** خلاياها مغطاة بالفعل بمجموعات أساسية أخرى (راجع المثال 3 من Slide 50 أدناه!).",
            r"تحقق دوماً بالتعويض المباشر: اختر صفين فيهما $f=1$ وصفين فيهما $f=0$ وتأكد أن $\operatorname{MSP}(f)$ يطابق الخريطة، كما تأكد أن مجموع أوزان القوى يعطي $(n-k)$ حرفيات لكل مجموعة حجمها $2^k$.",
        ],
        "workedExamples": [
            {
                "titleAr": "خرائط كارنو لمتغيرَين (ثلاث حالات من شرائح KSU)",
                "sourceTag": "KSU Beamer — Ex. 4.1 & 4.2 (Rosen 12.4)",
                "problem": r"استخدم خرائط كارنو لتبسيط كل من: (a) $xy + \bar{x}y$، (b) $xy + \bar{x}\bar{y}$، (c) $xy + x\bar{y} + \bar{x}y$.",
                "ideaAr": r"في خريطة $2 \times 2$، أي خليتين متجاورتين أفقياً أو رأسياً تندمجان في حرف واحد، أما الخلايا القطرية فقط فلا تجاور بينها أبداً.",
                "stepsAr": [
                    r"الفرع (a) $xy + \bar{x}y$: نضع `1` في خانتَي $y=1$ (العمود الثاني لكل من $x=0$ و $x=1$). تتكون مجموعة واحدة بحجم $2$؛ المتغير $x$ يتغير و $y=1$ ثابت ← $\operatorname{MSP} = y$.",
                    r"الفرع (b) $xy + \bar{x}\bar{y}$: الـ `1`s تقع في القطر الرئيسي فقط ($\bar{x}\bar{y}$ و $xy$)، وهما **غير متجاورتين** (تختلفان في متغيرَين!). لذا تبقى كل خلية وحدها ← $\operatorname{MSP} = xy + \bar{x}\bar{y}$.",
                    r"الفرع (c) $xy + x\bar{y} + \bar{x}y$: نغطي الـ $3$ وحدات بمجموعتين متداخلتين حجم كل منهما $2$: صف $x=1$ يعطي $x$، وعمود $y=1$ يعطي $y$ ← $\operatorname{MSP} = x + y$.",
                ],
                "table": {
                    "headers": ["الحالة (c): $xy+x\\bar{y}+\\bar{x}y$", "$\\bar{y}$ (0)", "$y$ (1)"],
                    "rows": [
                        [r"$\bar{x}$ (0)", "0", "**1**"],
                        [r"$x$ (1)", "**1**", "**1**"],
                    ],
                },
                "answerAr": r"(a) $y$ | (b) $xy + \bar{x}\bar{y}$ | (c) $x + y$.",
                "checkAr": r"في (c) بالتعويض الجبري: $xy + x\bar{y} + \bar{x}y = x(y+\bar{y}) + \bar{x}y = x + \bar{x}y = x + y$ ✓.",
            },
            {
                "titleAr": "خريطة كارنو لثلاثة متغيرات مع التفاف أفقي (Wrap-Around)",
                "sourceTag": "Standard KSU 3-var K-map (verified by QM)",
                "problem": r"بسّط الدالة الثلاثية $f(x, y, z) = \sum m(0, 2, 4, 5, 6)$ (حيث المينترمات بالترتيب $xyz$: $000, 010, 100, 101, 110$) باستخدام خريطة كارنو لإيجاد $\operatorname{MSP}(f)$.",
                "ideaAr": r"نضع `1`s في الخريطة ذات ترتيب كود جراي `00, 01, 11, 10` للأعمدة $yz$، ثم نستفيد من التفاف العمود الأول `00` مع العمود الأخير `10`.",
                "stepsAr": [
                    r"نرسم خريطة $2 \times 4$ بصفوف $\bar{x}(0), x(1)$ وأعمدة $yz = 00, 01, 11, 10$ (انظر الجدول أدناه).",
                    r"**المجموعة 1 (التفاف أفقي بحجم $4$)**: العمود الأول ($\bar{y}\bar{z}$) مع العمود الرابع ($y\bar{z}$) عبر الصفين معاً ($\bar{x}$ و $x$). يتغير $x$ و $y$، ويبقى **`z=0`** ثابتاً ← الحد **$\bar{z}$**.",
                    r"**المجموعة 2 (بحجم $2$)**: الخلية $x\bar{y}z$ (`101`) الوحيدة المتبقية غير مغطاة تتجاور أفقياً مع $x\bar{y}\bar{z}$ (`100`). يتغير $z$، ويبقى $x=1, y=0$ ← الحد **$x\bar{y}$**.",
                    r"تمت تغطية جميع الـ $5$ وحدات بمجموعتين أساسيتين (كل منهما تغطي `1` وحيدة لها فقط).",
                ],
                "table": {
                    "headers": ["$x \\setminus yz$", "$\\bar{y}\\bar{z}$ (00)", "$\\bar{y}z$ (01)", "$yz$ (11)", "$y\\bar{z}$ (10)"],
                    "rows": [
                        [r"$\bar{x}$ (0)", "**1**", "0", "0", "**1**"],
                        [r"$x$ (1)", "**1**", "**1**", "0", "**1**"],
                    ],
                },
                "answerAr": r"$\operatorname{MSP}(f) = \bar{z} + x\bar{y}$.",
                "checkAr": r"التحقق بجدول الحقيقة الكامل (8 صفوف): القيمة `1` عند $z=0$ (أربعة صفوف: $000,010,100,110$) أو $x=1,y=0$ (صف إضافي: $101$)، وهو ما يطابق تماماً $m(0,2,4,5,6)$! ومؤكد أنه الأدنى بـ Quine–McCluskey ✓.",
            },
            {
                "titleAr": "خريطة كارنو لأربعة متغيرات: التفاف أعلى–أسفل + فخّ الحد الزائد!",
                "sourceTag": "KSU Beamer — Slide 50 Official Exercise (verified by QM)",
                "problem": r"بسّط الدالة الرباعية $f(x, y, z, w)$ المعطاة بخريطة كارنو الرسمية من شرائح KSU (الجدول أدناه، بترتيب الشرائح `11, 10, 00, 01`) لإيجاد $\operatorname{MSP}(f)$.",
                "ideaAr": r"انتبه في هذا السؤال الشهير! يوجد صف كامل من أربع وحدات ($x\bar{y}$)، لكن جميع خلاياه ستُغطى بمجموعات ثنائية أساسية (تغطي وحدات منفردة في الصفّين الأعلى والأسفل) — لذا فإن الصف $x\bar{y}$ **زائد وغير داخل** في الحل الأدنى!",
                "stepsAr": [
                    r"تذكّر أن الترتيب هنا `11, 10, 00, 01` هو ترتيب كود جراي سليم أيضاً (كل جارَين يختلفان بمتغير واحد، والأول يجاور الأخير).",
                    r"نحدّد **المتضمّنات الأولية الأساسية ($Essential$)** بالبحث عن كل `1` ليس له سوى شريك واحد:",
                    r"1. الخلية $(xy, z\bar{w})$ لا تجاور سوى $(x\bar{y}, z\bar{w})$ ← مجموعة أساسية حجم $2$: **$xz\bar{w}$**.",
                    r"2. الخلية $(xy, \bar{z}w)$ لا تجاور سوى $(x\bar{y}, \bar{z}w)$ ← مجموعة أساسية حجم $2$: **$x\bar{z}w$**.",
                    r"3. الخلية $(\bar{x}\bar{y}, zw)$ لا تجاور سوى $(x\bar{y}, zw)$ ← مجموعة أساسية حجم $2$: **$\bar{y}zw$**.",
                    r"4. الخلية $(\bar{x}\bar{y}, \bar{z}\bar{w})$ لا تجاور سوى $(x\bar{y}, \bar{z}\bar{w})$ ← مجموعة أساسية حجم $2$: **$\bar{y}\bar{z}\bar{w}$**.",
                    r"**الفحص الحاسم**: المجموعات الأساسية الأربع السابقة غطّت بالفعل **جميع** الخلايا الأربع في الصف $x\bar{y}$! لذا فإن مجموعة الصف $x\bar{y}$ (رغم كبر حجمها $4$!) تُعد **زائدة ($Redundant$)** ونحذفها.",
                ],
                "table": {
                    "headers": ["$xy \\setminus zw$", "$zw$ (11)", "$z\\bar{w}$ (10)", "$\\bar{z}\\bar{w}$ (00)", "$\\bar{z}w$ (01)"],
                    "rows": [
                        [r"$xy$ (11)", "0", "**1**", "0", "**1**"],
                        [r"$x\bar{y}$ (10)", "**1**", "**1**", "**1**", "**1**"],
                        [r"$\bar{x}\bar{y}$ (00)", "**1**", "0", "**1**", "0"],
                        [r"$\bar{x}y$ (01)", "0", "0", "0", "0"],
                    ],
                },
                "answerAr": r"$\operatorname{MSP}(f) = xz\bar{w} + x\bar{z}w + \bar{y}zw + \bar{y}\bar{z}\bar{w}$.",
                "checkAr": r"مُؤكّد بـ Quine–McCluskey الشامل: الـ $5$ متضمّنات أولية هي $\{\bar{y}\bar{z}\bar{w}, \bar{y}zw, x\bar{z}w, xz\bar{w}, x\bar{y}\}$، والحل الأدنى الوحيد هو الأربع الأولى فقط (بدون $x\bar{y}$!)، وتغطي جميع الـ $8$ وحدات بدقة ✓.",
            },
            {
                "titleAr": "من صيغة جبرية إلى خريطة كارنو ثم MSP(f)",
                "sourceTag": "Exam-Style Practice (3-var algebraic → K-map)",
                "problem": r"بسّط الدالة $f(x, y, z) = \bar{x}\bar{y} + xz + yz + x\bar{y}\bar{z}$ برسم خريطة كارنو ثم استخراج $\operatorname{MSP}(f)$.",
                "ideaAr": r"نضع `1` في كل خلية تغطيها أي من الحدود المعطاة في التعبير (لا يشترط أن تكون مينترمات كاملة أولاً!)، ثم نجمّع أكبر مستطيلات.",
                "stepsAr": [
                    r"تعبئة الخريطة:",
                    r"• $\bar{x}\bar{y}$ يملأ خليتي صف $\bar{x}$ تحت $\bar{y}\bar{z}(00)$ و $\bar{y}z(01)$.",
                    r"• $xz$ يملأ خليتي صف $x$ تحت $\bar{y}z(01)$ و $yz(11)$.",
                    r"• $yz$ يملأ عمود $yz(11)$ كاملاً (خليتي $\bar{x}yz$ و $xyz$).",
                    r"• $x\bar{y}\bar{z}$ يملأ خلية $(x, \bar{y}\bar{z}) = (100)$.",
                    r"نحصل على $6$ وحدات في الخريطة (الصفاران الوحيدان هما $\bar{x}y\bar{z}(010)$ و $xy\bar{z}(110)$).",
                    r"**المجموعة 1 (التفاف أفقي بحجم $4$)**: العمود الأول ($\bar{y}\bar{z}$) مع العمود الثاني ($\bar{y}z$) عبر الصفين ← يبقى **`y=0`** ثابتاً ← **$\bar{y}$**.",
                    r"**المجموعة 2 (مربع بحجم $4$)**: العمود الثاني ($\bar{y}z$) مع العمود الثالث ($yz$) عبر الصفين ← يبقى **`z=1`** ثابتاً ← **$z$**.",
                ],
                "table": {
                    "headers": ["$x \\setminus yz$", "$\\bar{y}\\bar{z}$ (00)", "$\\bar{y}z$ (01)", "$yz$ (11)", "$y\\bar{z}$ (10)"],
                    "rows": [
                        [r"$\bar{x}$ (0)", "**1**", "**1**", "**1**", "0"],
                        [r"$x$ (1)", "**1**", "**1**", "**1**", "0"],
                    ],
                },
                "answerAr": r"$\operatorname{MSP}(f) = \bar{y} + z$.",
                "checkAr": r"الخلايا الصفرية في الجدول هما $010$ و $110$، أي بالضبط عندما $y = 1$ و $z = 0$ ($\overline{\bar{y}+z} = y\bar{z}$)! ومؤكّد بـ Quine–McCluskey كأدنى حل وحيد ✓.",
            },
        ],
        "pitfallsAr": [
            r"ترتيب الأعمدة أو الصفوف بالترتيب الثنائي العادي `00, 01, 10, 11` بدلاً من **كود جراي `00, 01, 11, 10`**! هذا يدمّر خاصية التجاور ويعطي حدوداً خاطئة تماماً.",
            r"تشكيل مجموعة حجمها $3$ أو $6$ أو مجموعة قطرية! حجم أي مجموعة في كارنو يجب أن يكون حصراً من القوى: $1, 2, 4, 8, 16$ ومستطيلة الشكل.",
            r"إغفال الالتفاف الدائري بين العمود الأول والأخير، أو بين الصف الأول والأخير، أو بين الزوايا الأربع في خريطة $4 \times 4$.",
            r"إبقاء متضمّن أولي زائد (غير أساسي) بعد تغطية جميع خلاياه بغيره — كما في مثال Slide 50 حيث أُلغي الصف $x\bar{y}$!",
        ],
    },
    "S6.4": {
        "summaryAr": r"**تنبيه مهم (خطة 461): القسم 12.3 (البوابات المنطقية والدوائر التوافقية) غير داخل في الاختبار النهائي حسب `Math 151-New Syllabus-461.pdf`**، لكنه أُبقي هنا للمرجعية وفهم دوائر التصميم. يغطي العاكس ($NOT$)، وبوابات $AND, OR, NAND, NOR$، وتصميم دوائر توافقية منها دائرة التصويت بالأغلبية ($Majority\ Voting$).",
        "summaryEn": r"Note: Per Math 151-New Syllabus-461.pdf, Rosen Section 12.3 is EXCLUDED from the Final Exam (included here for completeness). Covers inverter (NOT), AND, OR, NAND, NOR gates, universality, and combinational circuits including majority voting.",
        "terms": [
            {"ar": "بوابة العاكس", "en": "Inverter (NOT)", "symbol": r"\bar{x}"},
            {"ar": "بوابة AND", "en": "AND Gate", "symbol": r"xy"},
            {"ar": "بوابة OR", "en": "OR Gate", "symbol": r"x + y"},
            {"ar": "بوابة NAND", "en": "NAND Gate", "symbol": r"x \mid y = \overline{xy}"},
            {"ar": "بوابة NOR", "en": "NOR Gate", "symbol": r"x \downarrow y = \overline{x + y}"},
            {"ar": "دائرة توافقية", "en": "Combinational Circuit", "symbol": r"f(x_1,\dots,x_n)"},
        ],
        "definitions": [
            {
                "kind": "table",
                "titleAr": "البوابات المنطقية الأساسية والشمولية (Universal Gates)",
                "titleEn": "Logic Gates & Truth Equations (Rosen 12.3)",
                "bodyAr": r"تمثل كل بوابة منطقية عملية بولية واحدة بدون ذاكرة (يعتمد الخرج على الدخل الحالي فقط). تُسمى بوابتا **$NAND$** و **$NOR$** **شاملتين ($Functionally\ complete$)** لأن أي دالة بولية يمكن بناؤها باستخدام إحداهما فقط.",
                "table": {
                    "headers": ["البوابة", "التعبير البولي", "متى يكون الخرج $= 1$؟", "تمثيل NOT / AND / OR بها"],
                    "rows": [
                        ["NOT (Inverter)", r"$\bar{x}$", r"عند $x = 0$", "—"],
                        ["AND", r"$xy$", "فقط عندما تكون جميع المداخل $1$", "—"],
                        ["OR", r"$x + y$", "عندما يكون مدخل واحد على الأقل $1$", "—"],
                        ["NAND", r"$\overline{xy}$", "في كل الحالات ما عدا $(1,1)$", r"$\bar{x}=x\mid x$، $xy=(x\mid y)\mid(x\mid y)$، $x+y=(x\mid x)\mid(y\mid y)$"],
                        ["NOR", r"$\overline{x+y}$", "فقط عندما تكون جميع المداخل $0$", r"$\bar{x}=x\downarrow x$، $x+y=(x\downarrow y)\downarrow(x\downarrow y)$، $xy=(x\downarrow x)\downarrow(y\downarrow y)$"],
                    ],
                },
                "noteAr": r"تذكير: **القسم 12.3 (S6.4) غير داخل في الاختبار النهائي حسب خطة 461**.",
            },
        ],
        "playbookAr": [
            r"لبناء دائرة من تعبير بولي: طبّق أولوية العمليات من المداخل (العاكسات $NOT$ أولاً ← بوابات $AND$ ← بوابة $OR$ النهائية).",
            r"لتحويل دائرة $AND\text{-}OR$ إلى $NAND$ فقط: ضع دائرة نفي مزدوج $\overline{\overline{E}}$ وطبّق دي مورجان لاستبدال كل $AND$ و $OR$ بـ $NAND$.",
            r"لتحقيق أقل تكلفة (أقل عدد بوابات): بسّط الدالة أولاً بخريطة كارنو ($\operatorname{MSP}$) قبل رسم الدائرة!",
        ],
        "workedExamples": [
            {
                "titleAr": "دائرة التصويت بالأغلبية للجنة من ثلاثة أعضاء",
                "sourceTag": "KSU Beamer — Ex. 3.2 (Rosen 12.3)",
                "problem": r"تتكون لجنة من $3$ أشخاص ($x, y, z$) يصوّت كل منهم بـ نعم ($1$) أو لا ($0$). يُقرَّر تمرير الاقتراح إذا حصل على صوتين نعم على الأقل. صمّم التعبير البولي والدائرة المنطقية لهذا النظام.",
                "ideaAr": r"الخرج $F(x,y,z) = 1$ إذا كان هناك متغيران أو ثلاثة بقيمة $1$؛ نبنيه من $\operatorname{CSP}$ ثم نبسطه لأدنى دائرة.",
                "stepsAr": [
                    r"الحالات الأربع التي يُمرَّر فيها الاقتراح: $(1,1,1),\ (1,1,0),\ (1,0,1),\ (0,1,1)$.",
                    r"صيغة المجموع الكامل: $F = xyz + xy\bar{z} + x\bar{y}z + \bar{x}yz$ (تحتاج $4$ بوابات AND و $3$ عاكسات و بوابة OR).",
                    r"بعد التبسيط بخريطة كارنو (أو تكرار $xyz$ ثلاث مرات): $$F(x, y, z) = xy + xz + yz.$$",
                    r"تصميم الدائرة المبسّطة: $3$ بوابات $AND$ ثنائية المدخل للمتغيرات $(x,y)$، $(x,z)$، $(y,z)$، ثم تُغذّي مخارجها بوابة $OR$ ثلاثية المدخل (بدون أي عاكسات!).",
                ],
                "answerAr": r"الدالة المبسّطة: $F(x, y, z) = xy + xz + yz$ (وتُنفّذ بـ $3$ بوابات AND وبوابة OR واحدة فقط).",
                "checkAr": r"اختبار: $(1,0,0)\to 0+0+0=0$ (صوت واحد فقط، مرفوض)؛ $(1,0,1)\to 0+1+0=1$ (صوتان، مقبول)؛ $(1,1,1)\to 1$ ✓.",
            },
            {
                "titleAr": "تحليل وبناء دوائر توافقية من تعابير بولية",
                "sourceTag": "KSU Beamer — Ex. 3.1 (Rosen 12.3)",
                "problem": r"صف تصميم الدوائر التوافقية التي تنتج المخرجات التالية باستخدام بوابات $NOT, AND, OR$، وبيّن أيها يبسط لثابت: (a) $(x + y)\bar{x}$، (b) $\bar{x}(y + \bar{z})$، (c) $(x + y + z)(\bar{x}\bar{y}\bar{z})$.",
                "ideaAr": r"نقسم كل تعبير إلى طبقات البوابات من الداخل (المداخل والعاكسات) إلى الخارج (البوابة النهائية)، ثم نتحقق بالتبسيط الجبري.",
                "stepsAr": [
                    r"الفرع (a) $(x + y)\bar{x}$: بوابة $OR$ لـ $(x, y)$، وعاكس $NOT$ لـ $x$، ثم بوابة $AND$ تجمع المخرجين. (بالتبسيط: $x\bar{x} + \bar{x}y = \bar{x}y$).",
                    r"الفرع (b) $\bar{x}(y + \bar{z})$: عاكس لـ $x$ وعاكس لـ $z$، ثم بوابة $OR$ لـ $(y, \bar{z})$، ثم بوابة $AND$ تجمع $\bar{x}$ مع مخرج الـ $OR$.",
                    r"الفرع (c) $(x + y + z)(\bar{x}\bar{y}\bar{z})$: بوابة $OR$ ثلاثية لـ $(x,y,z)$، وثلاث عاكسات تغذي بوابة $AND$ ثلاثية لـ $(\bar{x},\bar{y},\bar{z})$، ثم بوابة $AND$ نهائية. وبقانون دي مورجان $\bar{x}\bar{y}\bar{z} = \overline{x+y+z}$، إذن الناتج هو $A \cdot \bar{A} = 0$ دائماً!",
                ],
                "answerAr": r"(a) يكافئ $\bar{x}y$ | (b) $\bar{x}(y+\bar{z})$ (مبسّط أصلاً) | (c) دائرة متناقضة خرجها $0$ دائماً.",
                "checkAr": r"اختبار (a) عند $(0,1)$: $(0+1)\cdot 1 = 1 = \bar{0}\cdot 1$؛ وعند $(1,1)$: $1\cdot 0 = 0 = \bar{1}\cdot 1$. وفي (c) كل التركيبات الثماني تعطي $0$ ✓.",
            },
            {
                "titleAr": "بناء الدوال الأساسية باستخدام بوابات NAND فقط أو NOR فقط",
                "sourceTag": "KSU Beamer — Slides 50–51 (Universality)",
                "problem": r"بيّن كيف نبني الدالة $g(x, y, z) = xy + \bar{z}$ باستخدام بوابات $NAND$ فقط، والدالة $h(x, y, z) = (x + y)\bar{z}$ باستخدام بوابات $NOR$ فقط.",
                "ideaAr": r"نستعمل قانون المتمم المزدوج $E = \overline{\overline{E}}$ ثم نطبّق قانونَي دي مورجان لتحويل كل $+$ إلى $\overline{(\cdot)}$ في حالة $NAND$، أو كل $\cdot$ إلى $\overline{(+)}$ في حالة $NOR$.",
                "stepsAr": [
                    r"لبناء $g(x, y, z) = xy + \bar{z}$ بـ **$NAND$ فقط**:",
                    r"• نضع نفي مزدوج: $g = \overline{\overline{xy + \bar{z}}}$.",
                    r"• ندخل الشرطة الداخلية بدي مورجان: $g = \overline{(\overline{xy}) \cdot (\overline{\bar{z}})} = \overline{(\overline{xy}) \cdot z}$.",
                    r"• لاحظ أن $\overline{xy} = x \mid y$، والجمع الخارجي صار $(x \mid y) \mid z$! أي **بوابتان NAND فقط** (حتى بدون عاكس لـ $z$!).",
                    r"لبناء $h(x, y, z) = (x + y)\bar{z}$ بـ **$NOR$ فقط**:",
                    r"• نضع نفي مزدوج: $h = \overline{\overline{(x + y)\bar{z}}} = \overline{\overline{x + y} + z} = (x \downarrow y) \downarrow z$ (بوابتان NOR فقط!).",
                ],
                "answerAr": r"$xy + \bar{z} = (x \mid y) \mid z$ (بوابتا $NAND$)، و $(x + y)\bar{z} = (x \downarrow y) \downarrow z$ (بوابتا $NOR$).",
                "checkAr": r"تحقق: $(x \mid y) \mid z = \overline{\overline{xy}\cdot z} = \overline{\overline{xy}} + \bar{z} = xy + \bar{z}$ ✓. و $(x \downarrow y) \downarrow z = \overline{\overline{x+y} + z} = (x+y)\bar{z}$ ✓.",
            },
        ],
        "pitfallsAr": [
            r"نسيان أن **القسم 12.3 مستبعد من النهائي في خطة 461** — ركّز وقت المراجعة النهائية على 12.1 و 12.2 و 12.4.",
            r"عدم التمييز بين $\overline{xy}$ (بوابة $NAND$) وبين $\bar{x}\bar{y}$ (عاكسان ثم $AND$، وهي تكافئ $NOR$!).",
            r"القفز إلى رسم الدائرة مباشرة من $\operatorname{CSP}$ دون تبسيط، مما ينتج عدداً ضخماً من البوابات غير الضرورية.",
        ],
    },
}
