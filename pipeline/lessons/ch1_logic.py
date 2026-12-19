# -*- coding: utf-8 -*-
"""
Chapter 1: Propositional Logic & Quantifiers — Rich Textbook-Quality Learning Modules.
Grounded in:
  - KSU Official Beamer Slides (ch1_beamer.txt)
  - Dr. Malek Zein Al-Abidin 1448H files (ch1_malek.txt, ch2_quantifiers.txt)
  - Math 151-New Syllabus-461.pdf (Rosen 7th ed.: Sections 1.1, 1.3, 1.4)

All LaTeX strings use raw Python strings (r"..." / r\"\"\"...\"\"\") to prevent escape corruption.
"""

LESSONS_CH1 = {
    "S1.1": {
        "summaryAr": (
            r"القضية المنطقية (Proposition) هي جملة خبرية لها قيمة صواب واحدة فقط: إما صائبة ($T$) أو خاطئة ($F$)، ولا يمكن أن تكون كليهما معاً. "
            r"الجمل الاستفهامية والأمرية، أو المعادلات التي تحوي متغيرات مجهولة القيمة مثل $x + 1 = 2$، ليست قضايا. "
            r"لإنشاء قضايا مركّبة، نربط القضايا البسيطة بروابط منطقية أساسية ($\neg, \land, \lor, \oplus, \to, \leftrightarrow$) ونفحص جميع حالاتها الممكنة باستخدام جدول الصواب (Truth Table) الذي يحتوي على $2^n$ صفاً لـ $n$ متغير."
        ),
        "summaryEn": (
            r"Propositions are declarative sentences that are strictly true ($T$) or false ($F$), never both. "
            r"We build compound propositions using the logical connectives $\neg, \land, \lor, \oplus, \to, \leftrightarrow$, "
            r"evaluate them via operator precedence, and analyze every possible assignment in a $2^n$-row truth table."
        ),
        "terms": [
            {"ar": "القضية المنطقية", "en": "Proposition", "symbol": r"p, q, r"},
            {"ar": "النفي", "en": "Negation (NOT)", "symbol": r"\neg p"},
            {"ar": "العطف (و)", "en": "Conjunction (AND)", "symbol": r"p \land q"},
            {"ar": "الفصل الشامل (أو)", "en": "Disjunction (OR)", "symbol": r"p \lor q"},
            {"ar": "أو الحصرية", "en": "Exclusive OR (XOR)", "symbol": r"p \oplus q"},
            {"ar": "جدول الصواب", "en": "Truth Table", "symbol": r"2^n"},
        ],
        "definitions": [
            {
                "kind": "definition",
                "titleAr": "تعريف القضية المنطقية والقضية المركّبة",
                "titleEn": "Proposition & Compound Proposition (Rosen 1.1 Def. 1)",
                "bodyAr": (
                    r"القضية (Proposition) جملة خبرية صائبة ($T$) أو خاطئة ($F$) فقط وليست كليهما. "
                    r"نرمز للمتغيرات القضوية بأحرف مثل $p, q, r, s$. "
                    r"عند دمج قضية أو أكثر باستخدام الروابط المنطقية نحصل على قضية مركّبة (Compound Proposition). "
                    r"أما العبارات التي تتضمن متغيراً غير محدّد القيمة مثل $x + y = z$ فهي ليست قضايا حتى نُعيّن قيماً للمتغيرات."
                ),
                "tex": r"\text{Rows in truth table} = 2^n \quad (n = \text{number of distinct propositional variables})",
                "noteAr": r"إذا كان $n=1$ فعدد الصفوف $2$، وإذا $n=2$ فـ $4$، وإذا $n=3$ فـ $8$، وإذا $n=4$ فـ $16$."
            },
            {
                "kind": "table",
                "titleAr": "جدول الصواب الكامل لجميع الروابط المنطقية الستة",
                "titleEn": "Complete Truth Table of Logical Connectives",
                "bodyAr": (
                    r"احفظ شرط الاستثناء الوحيد لكل رابط بدلاً من حفظ كل الصفوف: "
                    r"العطف $\land$ صائب فقط إذا كان كلا الطرفين $T$؛ "
                    r"الفصل $\lor$ خاطئ فقط إذا كان كلا الطرفين $F$؛ "
                    r"الشرطية $\to$ خاطئة فقط عندما $p=T$ و $q=F$؛ "
                    r"ثنائية الشرط $\leftrightarrow$ صائبة عند التطابق، بينما أو الحصرية $\oplus$ صائبة عند الاختلاف."
                ),
                "table": {
                    "headers": [
                        r"$p$", r"$q$", r"$\neg p$", r"$p \land q$",
                        r"$p \lor q$", r"$p \oplus q$", r"$p \to q$", r"$p \leftrightarrow q$"
                    ],
                    "rows": [
                        [r"$T$", r"$T$", r"$F$", r"$T$", r"$T$", r"$F$", r"$T$", r"$T$"],
                        [r"$T$", r"$F$", r"$F$", r"$F$", r"$T$", r"$T$", r"$F$", r"$F$"],
                        [r"$F$", r"$T$", r"$T$", r"$F$", r"$T$", r"$T$", r"$T$", r"$F$"],
                        [r"$F$", r"$F$", r"$T$", r"$F$", r"$F$", r"$F$", r"$T$", r"$T$"],
                    ],
                },
                "noteAr": r"لاحظ العلاقة المباشرة: $p \oplus q \equiv \neg(p \leftrightarrow q)$ (تذكّرها كقاعدة سريعة في أسئلة الاختيار من متعدد)."
            },
            {
                "kind": "table",
                "titleAr": "ترتيب أولوية الروابط المنطقية (Precedence)",
                "titleEn": "Precedence of Logical Operators (Rosen 1.1 Table 8)",
                "bodyAr": (
                    r"عند غياب الأقواس في عبارة مركّبة، تُنفّذ العمليات من الأعلى أولوية (1) إلى الأدنى (5). "
                    r"الأقواس دائماً لها الأولوية القصوى قبل كل الروابط."
                ),
                "table": {
                    "headers": ["الأولوية", "الرابط المنطقي", "الاسم الإنجليزي", "مثال توضيحي"],
                    "rows": [
                        ["1 (الأعلى)", r"$\neg$", "Negation", r"$\neg p \land q$ تُقرأ $(\neg p) \land q$"],
                        ["2", r"$\land$", "Conjunction", r"$p \lor q \land r$ تُقرأ $p \lor (q \land r)$"],
                        ["3", r"$\lor$", "Disjunction", r"$p \lor q \to r$ تُقرأ $(p \lor q) \to r$"],
                        ["4", r"$\to$", "Conditional", r"$p \to q \leftrightarrow r$ تُقرأ $(p \to q) \leftrightarrow r$"],
                        ["5 (الأدنى)", r"$\leftrightarrow$", "Biconditional", r"يُنفّذ أخيراً إلا إذا فُرِض بأقواس"],
                    ],
                },
                "noteAr": r"في الاختبار، انتبه أن $\neg p \to q$ تعني $(\neg p) \to q$ وليست $\neg(p \to q)$!"
            },
        ],
        "playbookAr": [
            r"حدّد عدد المتغيرات المختلفة $n$، ثم احسب عدد صفوف الجدول $2^n$.",
            r"رتّب قيم المتغيرات بنمط منتظم لا يُضيّع أي صف: العمود الأول نصفه $T$ ثم نصفه $F$، وكل عمود تالٍ يقسم النمط إلى النصف.",
            r"أضف أعمدة وسيطة حسب ترتيب الأولوية: ابدأ بالنفي $\neg$، ثم الأقواس الداخلية، ثم $\land$ و $\lor$، ثم $\to$ و $\leftrightarrow$.",
            r"تحقّق في كل عمود من قاعدة الاستثناء السريعة بدلاً من التفكير المطوّل بكل صف.",
            r"للتصنيف في نهاية الجدول: كل القيم $T$ $\implies$ تحصيل حاصل (Tautology)؛ كلها $F$ $\implies$ تناقض (Contradiction)؛ مزيج من $T$ و $F$ $\implies$ عبارة محتملة (Contingency)."
        ],
        "workedExamples": [
            {
                "titleAr": "تمييز القضايا المنطقية ونفيها",
                "sourceTag": "شرائح الجامعة (Ch.1 Ex.1.1–1.3)",
                "problem": (
                    r"Classify each sentence as a proposition (with truth value $T$/$F$) or not a proposition, and negate the propositions: "
                    r"(a) $\sqrt{2}$ is a real number. "
                    r"(b) What time is it? "
                    r"(c) $x + 1 = 2$. "
                    r"(d) $6 \le 4$. "
                    r"(e) $-1$ is a negative integer."
                ),
                "ideaAr": (
                    r"نطبّق اختبارين سريعين: هل الجملة خبرية (وليست سؤالاً أو أمراً)؟ وهل يمكن الحكم عليها بـ $T$ أو $F$ الآن دون معرفة قيمة مجهول؟ "
                    r"وعند نفي المتباينات نقلب العلامة مع عكس وجود المساواة ($\le$ تصبح $>$، و $<$ تصبح $\ge$)."
                ),
                "stepsAr": [
                    r"(a) جملة خبرية صحيحة $\implies$ قضية قيمتها $T$. نفيها: $\sqrt{2}$ is not a real number.",
                    r"(b) جملة استفهامية وليست خبرية $\implies$ ليست قضية.",
                    r"(c) تحوي متغيراً مجهولاً $x$ لا نعرف قيمته $\implies$ ليست قضية (لكنها تصبح قضية عند إسناد قيمة لـ $x$).",
                    r"(d) جملة خبرية خاطئة $\implies$ قضية قيمتها $F$. نفيها: $6 > 4$ (لاحظ اختفاء المساواة عند نفي $\le$).",
                    r"(e) جملة خبرية صحيحة $\implies$ قضية قيمتها $T$. نفيها: $-1$ is a non-negative integer (انتبه: ليس «موجباً» لأن الصفر ليس سالباً ولا موجباً!)."
                ],
                "answerAr": r"القضايا هي (a) $T$، (d) $F$، (e) $T$؛ بينما (b) و (c) ليستا قضايا.",
                "checkAr": r"فخ كلاسيكي في جامعة الملك سعود: نفي «negative» هو «non-negative» (أي $\ge 0$)، وليس «positive» ($> 0$)."
            },
            {
                "titleAr": "جدول صواب بمتغيرين وتصنيف العبارة",
                "sourceTag": "شرائح د. مالك (Ex#2) + شرائح الجامعة (Ex.1.9)",
                "problem": r"Construct the truth table of $(p \lor \neg q) \to (p \land q)$ and classify it.",
                "ideaAr": (
                    r"لدينا متغيران ($n = 2$) إذن الجدول يتكون من $2^2 = 4$ صفوف. "
                    r"نجهّز الأعمدة الوسيطة بالترتيب: $\neg q$، ثم الطرف الأيسر $p \lor \neg q$، ثم الطرف الأيمن $p \land q$، ثم نحسب الشرطية الأخيرة."
                ),
                "stepsAr": [
                    r"نكتب قيم $(p, q)$ بالترتيب القياسي: $(T,T), (T,F), (F,T), (F,F)$.",
                    r"نحسب $\neg q$ بعكس عمود $q$: $F, T, F, T$.",
                    r"نحسب $p \lor \neg q$ (خاطئ فقط إذا كان كلاهما $F$): $T, T, F, T$.",
                    r"نحسب $p \land q$ (صائب فقط إذا كان كلاهما $T$): $T, F, F, F$.",
                    r"نحسب $(p \lor \neg q) \to (p \land q)$ (خاطئ فقط إذا كان الأيسر $T$ والأيمن $F$): "
                    r"الصف 1: $T \to T = T$؛ الصف 2: $T \to F = F$؛ الصف 3: $F \to F = T$؛ الصف 4: $T \to F = F$."
                ],
                "answerAr": r"العمود النهائي هو $(T, F, T, F)$، ولأنه يحتوي على $T$ و $F$ معاً فالعبارة محتملة (Contingency).",
                "checkAr": r"ملخص الجدول: $(T,T)\mapsto T,\; (T,F)\mapsto F,\; (F,T)\mapsto T,\; (F,F)\mapsto F$. لاحظ أن العمود النهائي يطابق عمود $q$!"
            },
            {
                "titleAr": "جدول صواب بثلاثة متغيرات (8 صفوف) — إثبات تناقض",
                "sourceTag": "شرائح د. مالك (Ex#3)",
                "problem": r"Construct the truth table of $p \land \neg[q \to (p \lor r)]$ and classify it.",
                "ideaAr": (
                    r"مع 3 متغيرات ($p, q, r$) لدينا $2^3 = 8$ صفوف. "
                    r"قبل بناء الجدول فكّر منطقياً: لكي تكون العبارة $p \land \neg[q \to (p \lor r)]$ صائبة يجب أن يكون $p = T$، "
                    r"وعندها يصبح $p \lor r = T$، فيصبح $q \to T = T$، ونفيه $F$! لذا نتوقع أن كل الصفوف $F$ (Contradiction)."
                ),
                "stepsAr": [
                    r"ننشئ الصفوف الثمانية لـ $(p, q, r)$: أول 4 صفوف فيها $p = T$ وآخر 4 صفوف فيها $p = F$.",
                    r"نحسب $p \lor r$: يكون $T$ في الصفوف 1, 2, 3, 4, 5, 7، ويكون $F$ في الصفين 6 و 8 فقط.",
                    r"نحسب $q \to (p \lor r)$: يكون $F$ فقط عندما $q=T$ و $p\lor r = F$، أي في الصف 6 فقط $(F,T,F)$. باقي الصفوف السبعة كلها $T$.",
                    r"نحسب $\neg[q \to (p \lor r)]$: يكون $T$ في الصف 6 فقط، و $F$ في جميع الصفوف الأخرى (1–5 و 7–8).",
                    r"أخيراً نحسب $p \land \neg[q \to (p \lor r)]$: في الصف 6 قيمة $p = F$ فيكون الناتج $F \land T = F$، وفي باقي الصفوف الطرف الثاني $F$ فيكون الناتج $F$. إذن جميع الصفوف الـ 8 هي $F$."
                ],
                "answerAr": r"العمود النهائي هو $(F, F, F, F, F, F, F, F)$، لذا العبارة تناقض (Contradiction).",
                "checkAr": r"فحص منطقي فوري: إذا أردت التحقق بسرعة في الاختبار، اسأل: «هل يمكن جعل كل طرف من $\land$ يساوي $T$؟» هنا يستحيل ذلك."
            },
            {
                "titleAr": "جدول صواب بثلاثة متغيرات مع أولوية النفي والشرطية",
                "sourceTag": "شرائح د. مالك (Ex#8 / تمرين 18)",
                "problem": r"Construct the truth table of $\neg(p \land \neg q) \to (\neg p \lor r)$ and determine its classification.",
                "ideaAr": (
                    r"انتبه للأقواس! النفي خارج القوس الأول يشمل $(p \land \neg q)$ بالكامل، بينما في الطرف الثاني $\neg p \lor r$ يشمل النفي $p$ فقط (بسبب أولوية $\neg$ قبل $\lor$). "
                    r"نحتاج 8 صفوف، ونركز عند تقييم الشرطية الأخيرة على البحث عن أي صف يجعل المقدمة $T$ والنتيجة $F$."
                ),
                "stepsAr": [
                    r"نجهّز الأعمدة الوسيطة: $\neg p$، $\neg q$، $p \land \neg q$، $\neg(p \land \neg q)$، $\neg p \lor r$.",
                    r"نحسب $\neg(p \land \neg q)$: يكون $F$ فقط عندما $p=T$ و $q=F$ (أي الصفين 3 و 4)، ويكون $T$ في الصفوف 1, 2, 5, 6, 7, 8.",
                    r"نحسب $\neg p \lor r$: يكون $F$ فقط عندما $p=T$ و $r=F$ (أي الصفين 2 و 4)، ويكون $T$ في الصفوف 1, 3, 5, 6, 7, 8.",
                    r"نحسب الشرطية $\neg(p \land \neg q) \to (\neg p \lor r)$: نبحث عن صف فيه الأيسر $T$ والأيمن $F$. "
                    r"الصف 2 هو $(T, T, F)$: الأيسر $T$ والأيمن $F$ $\implies$ النتيجة $F$!",
                    r"في الصف 4 الأيسر $F$ والأيمن $F$ $\implies F \to F = T$. في كل الصفوف الأخرى الأيمن $T$ $\implies T$. "
                    r"إذن القيم النهائية مرتبة من $(T,T,T)$ إلى $(F,F,F)$ هي: $(T, F, T, T, T, T, T, T)$."
                ],
                "answerAr": r"النتيجة $(T, F, T, T, T, T, T, T)$، فهي خاطئة في حالة واحدة فقط $(p,q,r)=(T,T,F)$، وبالتالي العبارة محتملة (Contingency).",
                "checkAr": r"تحقّق جبري سريع: العبارة تكافئ $(p\land\neg q)\lor(\neg p\lor r) \equiv \neg p\lor\neg q\lor r$، وهي لا تكون $F$ إلا عند $p=T, q=T, r=F$!"
            },
        ],
        "pitfallsAr": [
            r"الخلط بين «أو الشاملة» ($\lor$) و«أو الحصرية» ($\oplus$): في الرياضيات والمنطق، كلمة or تعني الشاملة (تقبل الحالتين معاً) ما لم يُنص على عكس ذلك.",
            r"نسيان الحالة الصفرية أو المساواة عند النفي: نفي $x > 0$ هو $x \le 0$ وليس $x < 0$، ونفي «سالب» هو «غير سالب».",
            r"أخطاء ترتيب الأولوية: كتابة $\neg p \lor q$ كأنها $\neg(p \lor q)$ يُفسد كل صفوف الجدول.",
            r"نسيان صف عند 3 متغيرات: تأكد دائماً أن عدد الصفوف $2^3 = 8$ وأن عمود $p$ يبدأ بـ 4 قيم $T$ تليها 4 قيم $F$."
        ],
    },

    "S1.2": {
        "summaryAr": (
            r"تظهر العبارة الشرطية $p \to q$ في الاختبارات الإنجليزية بأكثر من 10 صياغات لغوية مختلفة، أشهرها «$p$ only if $q$» و«$q$ whenever $p$» و«$p$ is sufficient for $q$» و«$q$ is necessary for $p$». "
            r"المفتاح الذهني السهل: المقدمة $p$ هي الشرط الكافي (sufficient) وهي التي تتبع كلمات if / whenever / when، بينما النتيجة $q$ هي الشرط الضروري (necessary) وهي التي تتبع only if / then. "
            r"ومن كل عبارة شرطية $p \to q$ نُكوّن ثلاث عبارات مرتبطة: العكس ($q \to p$)، المعكوس ($\neg p \to \neg q$)، وعكس النقيض ($\neg q \to \neg p$) الذي يكافئ الأصلية دائماً."
        ),
        "summaryEn": (
            r"Master translating English phrasings into $p \to q$ and $p \leftrightarrow q$, and forming the converse ($q \to p$), "
            r"inverse ($\neg p \to \neg q$), and contrapositive ($\neg q \to \neg p$)—knowing exactly which pairs are logically equivalent."
        ),
        "terms": [
            {"ar": "المقدمة (الفرض)", "en": "Hypothesis / Antecedent", "symbol": r"p"},
            {"ar": "النتيجة", "en": "Conclusion / Consequent", "symbol": r"q"},
            {"ar": "العكس", "en": "Converse", "symbol": r"q \to p"},
            {"ar": "المعكوس", "en": "Inverse", "symbol": r"\neg p \to \neg q"},
            {"ar": "عكس النقيض (المكافئ العكسي)", "en": "Contrapositive", "symbol": r"\neg q \to \neg p"},
            {"ar": "ثنائية الشرط", "en": "Biconditional (iff)", "symbol": r"p \leftrightarrow q"},
        ],
        "definitions": [
            {
                "kind": "table",
                "titleAr": "جدول جميع الصياغات الإنجليزية للعبارة الشرطية وثنائية الشرط",
                "titleEn": "English Phrasings for p → q and p ↔ q (KSU Slides p.18 & p.22)",
                "bodyAr": (
                    r"احفظ اتجاه السهم لكل صياغة بدقة؛ كثير من طلاب 151 ريض يعكسون «$p$ only if $q$» أو «$q$ whenever $p$» فيضيع سؤال كامل."
                ),
                "table": {
                    "headers": ["الصياغة الإنجليزية", "الترجمة الرمزية", "فخ أو ملاحظة سريعة"],
                    "rows": [
                        [r"if $p$, then $q$ / if $p$, $q$", r"$p \to q$", "الصيغة المباشرة"],
                        [r"$p$ implies $q$", r"$p \to q$", "مباشرة"],
                        [r"$p$ only if $q$", r"$p \to q$", r"احذر: السهم من $p$ إلى $q$ وليس العكس!"],
                        [r"$q$ if $p$", r"$p \to q$", r"ما بعد كلمة if هو المقدمة $p$ دائماً"],
                        [r"$q$ whenever $p$ / $q$ when $p$", r"$p \to q$", r"ما بعد whenever / when هو $p$"],
                        [r"$p$ is sufficient for $q$", r"$p \to q$", r"الكافي (sufficient) = المقدمة $p$"],
                        [r"$q$ is necessary for $p$", r"$p \to q$", r"الضروري (necessary) = النتيجة $q$"],
                        [r"$q$ follows from $p$", r"$p \to q$", r"$q$ تترتب على $p$"],
                        [r"$q$ unless $\neg p$", r"$p \to q$", r"تعني: إذا لم يتحقق $\neg p$ (أي $p$) فإن $q$"],
                        [r"$p$ if and only if $q$ ($p$ iff $q$)", r"$p \leftrightarrow q$", r"يكافئ $(p\to q)\land(q\to p)$"],
                        [r"$p$ is necessary and sufficient for $q$", r"$p \leftrightarrow q$", "اتجاهان معاً"],
                    ],
                },
                "noteAr": r"قاعدة ذهبية للاختبار: أينما رأيت if أو whenever أو sufficient ضع ما بعدها يسار السهم ($p$). وأينما رأيت only if أو necessary ضع ما بعدها يمين السهم ($q$)."
            },
            {
                "kind": "table",
                "titleAr": "المقارنة الكاملة: الأصلية، العكس، المعكوس، وعكس النقيض",
                "titleEn": "Related Conditional Statements & Equivalence Pairs",
                "bodyAr": (
                    r"تتجمع العبارات الأربع في زوجين متكافئين منطقياً: الأصلية $\equiv$ عكس النقيض، والعكس $\equiv$ المعكوس. "
                    r"لاحظ أن العبارة الأصلية لا تكافئ عكسها ولا معكوسها عموماً!"
                ),
                "table": {
                    "headers": ["الاسم", "الصيغة", "مكافئ منطقياً لـ", "ملاحظة"],
                    "rows": [
                        ["الأصلية (Original)", r"$p \to q$", r"$\neg q \to \neg p$", "الأساس"],
                        ["العكس (Converse)", r"$q \to p$", r"$\neg p \to \neg q$", "تبديل الطرفين فقط"],
                        ["المعكوس (Inverse)", r"$\neg p \to \neg q$", r"$q \to p$", "نفي الطرفين فقط"],
                        ["عكس النقيض (Contrapositive)", r"$\neg q \to \neg p$", r"$p \to q$", "تبديل + نفي (يُستخدم في البرهان!)"],
                    ],
                },
                "noteAr": r"عندما يكون $p$ أو $q$ عبارة مركّبة تحوي and/or، طبّق قانون دي مورجان عند أخذ النفي $\neg p$ أو $\neg q$!"
            },
        ],
        "playbookAr": [
            r"حوّل الجملة الإنجليزية أولاً إلى صيغة «If $p$, then $q$» لتحديد المقدمة $p$ والنتيجة $q$ دون لبس (انتبه لكلمات whenever و only if و unless).",
            r"اكتب النفي الصحيح $\neg p$ و $\neg q$ على جنب؛ وتذكّر قلب $\land \leftrightarrow \lor$ (دي مورجان) وقلب المتباينات ($<$ $\leftrightarrow$ $\ge$، $>$ $\leftrightarrow$ $\le$، $=$ $\leftrightarrow$ $\neq$).",
            r"كوّن المطلوب بدقة: Converse $= q \to p$، Inverse $= \neg p \to \neg q$، Contrapositive $= \neg q \to \neg p$.",
            r"إذا سُئلت «أي عبارة تكافئ الأصلية؟» فالإجابة دائماً عكس النقيض $\neg q \to \neg p$ (أو $\neg p \lor q$)."
        ],
        "workedExamples": [
            {
                "titleAr": "التحويل من صياغة whenever واستخراج العبارات الثلاث",
                "sourceTag": "شرائح د. مالك (p.34 Q5) + شرائح الجامعة (Ex.1.7)",
                "problem": r"State the converse, inverse, and contrapositive of: 'I sleep until noon, whenever I stay up late the night before.'",
                "ideaAr": (
                    r"الجملة مكتوبة بصيغة «$q$ whenever $p$». الفخ هنا أن الجملة التي تأتي في البداية ليست هي المقدمة $p$! "
                    r"بل ما يلي كلمة whenever هو المقدمة $p$."
                ),
                "stepsAr": [
                    r"نعيد الصياغة على شكل «If $p$, then $q$»: 'If I stay up late the night before, then I sleep until noon.'",
                    r"نحدّد: $p$: I stay up late the night before، و $q$: I sleep until noon.",
                    r"نكتب النفي: $\neg p$: I do not stay up late the night before، و $\neg q$: I do not sleep until noon.",
                    r"Converse ($q \to p$): If I sleep until noon, then I stay up late the night before.",
                    r"Inverse ($\neg p \to \neg q$): If I do not stay up late the night before, then I do not sleep until noon.",
                    r"Contrapositive ($\neg q \to \neg p$): If I do not sleep until noon, then I do not stay up late the night before."
                ],
                "answerAr": r"تم استخراج العبارات الثلاث بدقة، وعكس النقيض هو الوحيد المكافئ للجملة الأصلية.",
                "checkAr": r"قارن بعبارة الجامعة (Ex.1.7): '$\sqrt{2}$ exists whenever the real number $2$ is positive' تُعاد صياغتها كـ 'If $2$ is positive, then $\sqrt{2}$ exists'."
            },
            {
                "titleAr": "عكس النقيض مع متباينات وعطف (قانون دي مورجان)",
                "sourceTag": "شرائح د. مالك (p.32 Q1 & p.42 Q3)",
                "problem": r"State the converse, inverse, and contrapositive of: 'If $x \ge 3$ and $y < 3$, then $x - y > 0$.'",
                "ideaAr": (
                    r"المقدمة $p$ تحوي الرابط **and** ($\land$). عند نفيها لتكوين Inverse أو Contrapositive، "
                    r"يجب تطبيق قانون دي مورجان فتحوّل and إلى **or** وتنفي كل متباينة بشكل صحيح!"
                ),
                "stepsAr": [
                    r"نحدّد: $p$: ($x \ge 3 \land y < 3$)، و $q$: ($x - y > 0$).",
                    r"نفي $p$ بدي مورجان: $\neg p$: ($x < 3 \lor y \ge 3$). لاحظ أن $\ge$ أصبحت $<$ و $<$ أصبحت $\ge$ و and أصبحت or.",
                    r"نفي $q$: $\neg q$: ($x - y \le 0$).",
                    r"Converse ($q \to p$): If $x - y > 0$, then $x \ge 3$ and $y < 3$.",
                    r"Inverse ($\neg p \to \neg q$): If $x < 3$ or $y \ge 3$, then $x - y \le 0$.",
                    r"Contrapositive ($\neg q \to \neg p$): If $x - y \le 0$, then $x < 3$ or $y \ge 3$."
                ],
                "answerAr": r"Contrapositive: 'If $x - y \le 0$, then $x < 3$ or $y \ge 3$'.",
                "checkAr": r"هذا نفس فخ سؤال د. مالك Q3: عكس النقيض لـ 'If $a+b=0$ and $a>0$, then $b<0$' هو 'If $b\ge 0$, then $a+b\neq 0$ **or** $a\le 0$' (الاختيار d، وليس b!)."
            },
            {
                "titleAr": "تحديد قيم الصواب التي تجعل عبارة شرطية خاطئة",
                "sourceTag": "شرائح د. مالك (p.42 Q4 & Q5)",
                "problem": (
                    r"(a) Find the truth values of $p$ and $q$ that make $q \to \neg p$ false. "
                    r"(b) Which implication is logically equivalent to $\neg r \to s$?"
                ),
                "ideaAr": (
                    r"الشرطية $A \to B$ تكون خاطئة في حالة وحيدة: المقدمة $A = T$ والنتيجة $B = F$. "
                    r"ولتحديد المكافئ لأي شرطية، نأخذ عكس نقيضها $\neg B \to \neg A$ مع تطبيق النفي المزدوج."
                ),
                "stepsAr": [
                    r"(a) لكي تكون $q \to \neg p$ خاطئة يجب أن تكون المقدمة صائبة ($q = T$) والنتيجة خاطئة ($\neg p = F$).",
                    r"من $\neg p = F$ نستنتج أن $p = T$. إذن $(p, q) = (T, T)$.",
                    r"(b) نأخذ عكس النقيض للعبارة $\neg r \to s$: نعكس الموضعين وننفي الطرفين فنحصل على $\neg s \to \neg(\neg r)$.",
                    r"بقانون النفي المزدوج $\neg(\neg r) \equiv r$ نحصل على $\neg s \to r$."
                ],
                "answerAr": r"(a) $p$ صائبة و $q$ صائبة ($p=T, q=T$). (b) العبارة المكافئة هي $\neg s \to r$.",
                "checkAr": r"تحقّق في (a): عوّض $p=T, q=T$ في $q \to \neg p$ تحصل على $T \to F = F$. مضمون 100%!"
            },
        ],
        "pitfallsAr": [
            r"قلب السهم مع «$p$ only if $q$»: تعني $p \to q$ وليس $q \to p$! (مثال: ستنجح فقط إذا ذاكرت $\implies$ نجاحك يعني أنك ذاكرت، وليس العكس).",
            r"نسيان تحويل and $\leftrightarrow$ or عند نفي طرفي عكس النقيض (دي مورجان) — أشهر خطأ في MCQ.",
            r"افتراض أن العكس ($q \to p$) يكافئ الأصلية ($p \to q$): الصحيح أن العكس يكافئ المعكوس فقط.",
            r"الخلط بين المتباينات عند النفي: نفي $a > 0$ هو $a \le 0$ وليس $a < 0$."
        ],
    },

    "S1.3": {
        "summaryAr": (
            r"نقول إن القضيتين المركّبتين $p$ و $q$ متكافئتان منطقياً ($p \equiv q$) إذا كانت ثنائية الشرط $p \leftrightarrow q$ تحصيل حاصل (Tautology)، أي لهما نفس قيم الصواب في كل الصفوف. "
            r"في اختبارات جامعة الملك سعود يأتي السؤال الأشهر دائماً بصيغة: «Without using truth tables, show that...». "
            r"هنا نستبدل كل عبارة بمكافئها مستخدمين قوانين الجداول القياسية (Tables 6, 7, 8) خطوة واحدة أو واضحة في كل سطر مع تسمية القانون."
        ),
        "summaryEn": (
            r"Master tautologies, contradictions, and contingencies, and prove logical equivalences algebraically without truth tables "
            r"using Rosen's complete Tables 6, 7, and 8."
        ),
        "terms": [
            {"ar": "تحصيل حاصل", "en": "Tautology", "symbol": r"\mathbf{T}"},
            {"ar": "تناقض", "en": "Contradiction", "symbol": r"\mathbf{F}"},
            {"ar": "عبارة محتملة", "en": "Contingency", "symbol": r"p \to q"},
            {"ar": "التكافؤ المنطقي", "en": "Logical Equivalence", "symbol": r"p \equiv q"},
            {"ar": "قانونا دي مورجان", "en": "De Morgan's Laws", "symbol": r"\neg(p \land q) \equiv \neg p \lor \neg q"},
            {"ar": "قانون الامتصاص", "en": "Absorption Law", "symbol": r"p \lor (p \land q) \equiv p"},
        ],
        "definitions": [
            {
                "kind": "definition",
                "titleAr": "التحصيل حاصل والتناقض والتكافؤ المنطقي",
                "titleEn": "Tautology, Contradiction & Logical Equivalence (Rosen 1.3 Def. 1 & 2)",
                "bodyAr": (
                    r"القضية المركّبة تكون **تحصيل حاصل** (Tautology) إذا كانت دائماً $T$، و**تناقضاً** (Contradiction) إذا كانت دائماً $F$، "
                    r"و**محتملة** (Contingency) إذا لم تكن أياً منهما. وتكون $p \equiv q$ إذا كان $p \leftrightarrow q$ تحصيل حاصل."
                ),
                "tex": r"p \equiv q \iff (p \leftrightarrow q) \text{ is a tautology} \quad (\text{e.g. } p \lor \neg p \equiv \mathbf{T},\; p \land \neg p \equiv \mathbf{F})",
                "noteAr": r"لإثبات أن عبارة ما تحصيل حاصل بدون جدول صواب، نبسّطها بسلسلة تكافؤات حتى نصل إلى $\mathbf{T}$. ولإثبات أنها تناقض نصل إلى $\mathbf{F}$."
            },
            {
                "kind": "table",
                "titleAr": "Table 6: جميع قوانين التكافؤ المنطقي الأساسية (10 قوانين)",
                "titleEn": "Table 6 — Logical Equivalences (Rosen 1.3 / KSU Slides p.35)",
                "bodyAr": r"هذه القوانين العشرة هي أساس كل براهين التكافؤ بدون جداول صواب — احفظ أسماءها الإنجليزية لكتابتها بجانب كل خطوة.",
                "table": {
                    "headers": ["اسم القانون (English)", "القانون بالرموز"],
                    "rows": [
                        ["Identity laws (الهوية)", r"$p \land \mathbf{T} \equiv p, \quad p \lor \mathbf{F} \equiv p$"],
                        ["Domination laws (الهيمنة)", r"$p \lor \mathbf{T} \equiv \mathbf{T}, \quad p \land \mathbf{F} \equiv \mathbf{F}$"],
                        ["Idempotent laws (الذاتية)", r"$p \lor p \equiv p, \quad p \land p \equiv p$"],
                        ["Double negation law (النفي المزدوج)", r"$\neg(\neg p) \equiv p$"],
                        ["Commutative laws (الإبدال)", r"$p \lor q \equiv q \lor p, \quad p \land q \equiv q \land p$"],
                        ["Associative laws (التجميع)", r"$(p \lor q) \lor r \equiv p \lor (q \lor r), \quad (p \land q) \land r \equiv p \land (q \land r)$"],
                        ["Distributive laws (التوزيع)", r"$p \lor (q \land r) \equiv (p \lor q) \land (p \lor r), \quad p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$"],
                        ["De Morgan's laws (دي مورجان)", r"$\neg(p \land q) \equiv \neg p \lor \neg q, \quad \neg(p \lor q) \equiv \neg p \land \neg q$"],
                        ["Absorption laws (الامتصاص)", r"$p \lor (p \land q) \equiv p, \quad p \land (p \lor q) \equiv p$"],
                        ["Negation / Complement laws (النفي)", r"$p \lor \neg p \equiv \mathbf{T}, \quad p \land \neg p \equiv \mathbf{F}$"],
                    ],
                },
                "noteAr": r"نصيحة ذهبية: راجع التوزيع في الاتجاهين! كثير من الطلاب يتقنون فك القوس وينسون سحب العامل المشترك (Factoring) في العكس."
            },
            {
                "kind": "table",
                "titleAr": "Table 7: تكافؤات العبارات الشرطية (9 تكافؤات)",
                "titleEn": "Table 7 — Equivalences Involving Conditional Statements (Rosen 1.3)",
                "bodyAr": r"أول خطوة في أغلب المسائل هي التخلص من السهم $\to$ باستخدام القانون الأول: $p \to q \equiv \neg p \lor q$.",
                "table": {
                    "headers": ["التكافؤ", "الاستخدام العملي في الاختبار"],
                    "rows": [
                        [r"$p \to q \equiv \neg p \lor q$", "أهم قانون: تفكيك السهم"],
                        [r"$p \to q \equiv \neg q \to \neg p$", "عكس النقيض"],
                        [r"$p \lor q \equiv \neg p \to q$", "تحويل الفصل إلى شرطية"],
                        [r"$p \land q \equiv \neg(p \to \neg q)$", "تحويل العطف إلى نفي شرطية"],
                        [r"$\neg(p \to q) \equiv p \land \neg q$", "نفي الشرطية (مهم جداً في التناقض والكميات!)"],
                        [r"$(p \to q) \land (p \to r) \equiv p \to (q \land r)$", "دمج مقدمتين متطابقتين"],
                        [r"$(p \to r) \land (q \to r) \equiv (p \lor q) \to r$", "دمج نتيجتين متطابقتين (برهان بالحالات!)"],
                        [r"$(p \to q) \lor (p \to r) \equiv p \to (q \lor r)$", r"توزيع السهم على $\lor$"],
                        [r"$(p \to r) \lor (q \to r) \equiv (p \land q) \to r$", "تحويل أو بين شرطيتين"],
                    ],
                },
            },
            {
                "kind": "table",
                "titleAr": "Table 8: تكافؤات ثنائية الشرط (4 تكافؤات)",
                "titleEn": "Table 8 — Equivalences Involving Biconditional Statements (Rosen 1.3)",
                "bodyAr": r"استخدم الصورة الثالثة $(p\land q)\lor(\neg p\land\neg q)$ عند إثبات $p\leftrightarrow q \equiv \neg p\leftrightarrow\neg q$ أو التبسيط المباشر.",
                "table": {
                    "headers": ["التكافؤ", "الاستخدام"],
                    "rows": [
                        [r"$p \leftrightarrow q \equiv (p \to q) \land (q \to p)$", "تفكيك ثنائية الشرط إلى اتجاهين"],
                        [r"$p \leftrightarrow q \equiv \neg p \leftrightarrow \neg q$", "نفي الطرفين يحفظ التكافؤ"],
                        [r"$p \leftrightarrow q \equiv (p \land q) \lor (\neg p \land \neg q)$", "متى يتطابق الطرفان؟ كلاهما $T$ أو كلاهما $F$"],
                        [r"$\neg(p \leftrightarrow q) \equiv p \leftrightarrow \neg q$", r"نفي ثنائية الشرط (يكافئ $p \oplus q$)"],
                    ],
                },
            },
        ],
        "playbookAr": [
            r"الخطوة 1 (إزالة الأسهم): حوّل كل $\to$ إلى $\neg A \lor B$ وكل $\leftrightarrow$ إلى $(A \to B)\land(B \to A)$ أو $(A\land B)\lor(\neg A\land\neg B)$.",
            r"الخطوة 2 (دفع النفي للداخل): طبّق قوانين دي مورجان والنفي المزدوج حتى يلاصق كل $\neg$ متغيراً واحداً فقط.",
            r"الخطوة 3 (التجميع والاختصار): استخدم الإبدال والتجميع والتوزيع لإنتاج أزواج مثل $p \lor \neg p \equiv \mathbf{T}$ أو $p \land \neg p \equiv \mathbf{F}$ أو استخدم قانون الامتصاص.",
            r"الخطوة 4 (التبسيط النهائي): طبّق قوانين الهوية/الهيمنة/الذاتية حتى تصل إلى الطرف الآخر أو $\mathbf{T}$ أو $\mathbf{F}$، واكتب اسم القانون بجانب كل سطر!"
        ],
        "workedExamples": [
            {
                "titleAr": "إثبات نفي العبارة الشرطية بدون جدول صواب",
                "sourceTag": "شرائح الجامعة (Ex.2.5) / Rosen 1.3 Ex.5",
                "problem": r"Without using truth tables, show that $\neg(p \to q) \equiv p \land \neg q$.",
                "ideaAr": (
                    r"هذه القاعدة من أكثر ما ستحتاجه في الفصل الأول (الكميات) والثاني (البرهان بالتناقض). "
                    r"ابدأ بالطرف الأيسر وتخلّص من السهم أولاً ثم أدخل النفي بدي مورجان."
                ),
                "stepsAr": [
                    r"$\neg(p \to q) \equiv \neg(\neg p \lor q)$ (Conditional law: $p \to q \equiv \neg p \lor q$).",
                    r"$\equiv \neg(\neg p) \land \neg q$ (De Morgan's law).",
                    r"$\equiv p \land \neg q$ (Double negation law)."
                ],
                "answerAr": r"تم إثبات $\neg(p \to q) \equiv p \land \neg q$ بثلاث خطوات جبرية.",
                "checkAr": r"تفسير سريع: الوعد «إذا ذاكرت ستنجح» ينكسر (يصبح كاذباً) فقط إذا ذاكرت ($p$) ولم تنجح ($\neg q$)."
            },
            {
                "titleAr": "تطبيق دي مورجان مرتين والتوزيع",
                "sourceTag": "شرائح الجامعة (Ex.2.6) / Rosen 1.3 Ex.6",
                "problem": r"Without using truth tables, show that $\neg(p \lor (\neg p \land q)) \equiv \neg p \land \neg q$.",
                "ideaAr": (
                    r"ادفع النفي الخارجي خطوة بخطوة إلى الداخل عبر قانونَي دي مورجان، ثم وزّع $\neg p$ على القوس فتظهر حالة التناقض $\neg p \land p \equiv \mathbf{F}$."
                ),
                "stepsAr": [
                    r"$\neg(p \lor (\neg p \land q)) \equiv \neg p \land \neg(\neg p \land q)$ (De Morgan's law).",
                    r"$\equiv \neg p \land [\neg(\neg p) \lor \neg q]$ (De Morgan's law).",
                    r"$\equiv \neg p \land (p \lor \neg q)$ (Double negation law).",
                    r"$\equiv (\neg p \land p) \lor (\neg p \land \neg q)$ (Distributive law).",
                    r"$\equiv \mathbf{F} \lor (\neg p \land \neg q)$ (Negation law: $\neg p \land p \equiv \mathbf{F}$).",
                    r"$\equiv (\neg p \land \neg q) \lor \mathbf{F}$ (Commutative law).",
                    r"$\equiv \neg p \land \neg q$ (Identity law)."
                ],
                "answerAr": r"$\neg(p \lor (\neg p \land q)) \equiv \neg p \land \neg q$."
            },
            {
                "titleAr": "إثبات أن عبارة ما تحصيل حاصل (Tautology)",
                "sourceTag": "شرائح الجامعة (Ex.2.7) / Rosen 1.3 Ex.7",
                "problem": r"Without using truth tables, show that $(p \land q) \to (p \lor q)$ is a tautology.",
                "ideaAr": (
                    r"نستبدل السهم، ثم ندفع النفي بدي مورجان، ثم نُقرّب كل متغير من نفيه بالإبدال والتجميع لنصل إلى $\mathbf{T} \lor \mathbf{T} \equiv \mathbf{T}$."
                ),
                "stepsAr": [
                    r"$(p \land q) \to (p \lor q) \equiv \neg(p \land q) \lor (p \lor q)$ (Conditional law).",
                    r"$\equiv (\neg p \lor \neg q) \lor (p \lor q)$ (De Morgan's law).",
                    r"$\equiv (\neg p \lor p) \lor (\neg q \lor q)$ (Commutative & Associative laws).",
                    r"$\equiv \mathbf{T} \lor \mathbf{T}$ (Negation law).",
                    r"$\equiv \mathbf{T}$ (Domination / Idempotent law)."
                ],
                "answerAr": r"العبارة تكافئ $\mathbf{T}$، إذن هي تحصيل حاصل (Tautology).",
                "checkAr": r"جرب بنفس الطريقة سؤال د. مالك (Exam 2): $[(p\to q)\land p]\to q \equiv \mathbf{T}$ (Modus Ponens)."
            },
            {
                "titleAr": "تبسيط بعامل مشترك (التوزيع العكسي) — نموذج اختبار د. مالك",
                "sourceTag": "شرائح د. مالك (Exam 1 p.37 & Exam 5 p.39)",
                "problem": r"Without using truth tables, show that $(p \lor q) \land (p \lor \neg q) \land (\neg p \lor q) \equiv p \land q$.",
                "ideaAr": (
                    r"انظر إلى أول قوسين: $(p \lor q) \land (p \lor \neg q)$. كلاهما يبدأ بـ $(p \lor \dots)$! "
                    r"هذا إشارة صريحة لسحب $p \lor$ كعامل مشترك (Distributive law عكسياً)، فتختفي $q \land \neg q$ فوراً!"
                ),
                "stepsAr": [
                    r"$[(p \lor q) \land (p \lor \neg q)] \land (\neg p \lor q) \equiv [p \lor (q \land \neg q)] \land (\neg p \lor q)$ (Distributive law).",
                    r"$\equiv [p \lor \mathbf{F}] \land (\neg p \lor q)$ (Negation / Complement law).",
                    r"$\equiv p \land (\neg p \lor q)$ (Identity law).",
                    r"$\equiv (p \land \neg p) \lor (p \land q)$ (Distributive law).",
                    r"$\equiv \mathbf{F} \lor (p \land q)$ (Negation / Complement law).",
                    r"$\equiv p \land q$ (Identity law)."
                ],
                "answerAr": r"تم إثبات أن العبارة تكافئ $p \land q$ بدون استخدام جدول الصواب.",
                "checkAr": r"نفس الحيلة تُستخدم في د. مالك Exam 4: $(p\land q)\lor(\neg p\land q)\lor(p\land\neg q) \equiv p\lor q$."
            },
        ],
        "pitfallsAr": [
            r"الخلط بين Identity و Domination: $p \land \mathbf{T} \equiv p$ (هوية) بينما $p \lor \mathbf{T} \equiv \mathbf{T}$ (هيمنة).",
            r"توزيع $\land$ على $\land$ أو $\lor$ على $\lor$: التوزيع يكون فقط عند اختلاف الرابطين (داخل القوس غير خارج القوس).",
            r"ترك السهم $\to$ دون تحويل، أو نسيان كتابة اسم القانون بجانب كل خطوة في الاختبار المقالي (يُخصم عليه درجات).",
            r"الخطأ في دمج شرطيتين: $(p\to q)\land(p\to r) \equiv p\to(q\land r)$، لكن $(p\to r)\land(q\to r) \equiv (p\lor q)\to r$ (انتبه لتغيّر $\land$ إلى $\lor$!)."
        ],
    },

    "S1.4": {
        "summaryAr": (
            r"الجملة المفتوحة مثل $P(x)$: «$x > 3$» أو $R(x,y,z)$: «$x+y=z$» تُسمى **مسنداً** (Predicate)، وليست قضية حتى نُعيّن قيماً للمتغيرات أو نُقيّدها بـ **كمية** (Quantifier) مع تحديد مجالها (Domain). "
            r"الكمية الكلية $\forall x\, P(x)$ تعني أن $P(x)$ صائبة لكل عنصر في المجال (ويكفي مثال مضاد واحد لإثبات خطئها)، "
            r"والكمية الوجودية $\exists x\, P(x)$ تعني وجود عنصر واحد على الأقل يحققها. "
            r"وعند نفي أي كمية، نبدّل $\forall \leftrightarrow \exists$ وندفع النفي إلى الداخل (قانونا دي مورجان للكميات)."
        ),
        "summaryEn": (
            r"Convert propositional functions $P(x_1,\dots,x_n)$ into propositions via substitution or quantification "
            r"($\forall$, $\exists$) over a specified domain, evaluate truth values using witnesses or counterexamples, and negate quantified expressions with De Morgan's laws."
        ),
        "terms": [
            {"ar": "المسند (دالة قضوية)", "en": "Predicate / Propositional Function", "symbol": r"P(x_1,\dots,x_n)"},
            {"ar": "الكمية الكلية (لكل)", "en": "Universal Quantifier", "symbol": r"\forall x\, P(x)"},
            {"ar": "الكمية الوجودية (يوجد)", "en": "Existential Quantifier", "symbol": r"\exists x\, P(x)"},
            {"ar": "المثال المضاد", "en": "Counterexample", "symbol": r"\neg P(x_0)"},
            {"ar": "نفي الكمية الكلية", "en": "Negation of Universal", "symbol": r"\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)"},
            {"ar": "نفي الكمية الوجودية", "en": "Negation of Existential", "symbol": r"\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)"},
        ],
        "definitions": [
            {
                "kind": "definition",
                "titleAr": "المسند وأهمية المجال (Domain)",
                "titleEn": "Predicates & Domain Dependence",
                "bodyAr": (
                    r"العبارة التي تتضمن متغيرات $x_1, \dots, x_n$ مثل $P(x)$ أو $Q(x,y)$ تُسمّى مسنداً (Predicate). "
                    r"وتتحول إلى قضية ذات قيمة صواب ($T$ أو $F$) بإحدى طريقتين: "
                    r"(1) تعويض قيم محددة مكان المتغيرات، مثل $P(4)$ أو $Q(3,0)$؛ "
                    r"(2) ربطها بكمية ($\forall$ أو $\exists$) على **مجال معيّن (Domain / Universe of Discourse)** — "
                    r"وتغيّر المجال قد يقلب قيمة الصواب تماماً!"
                ),
                "tex": r"\forall x\, P(x) \equiv P(x_1)\land P(x_2)\land\cdots\land P(x_n), \qquad \exists x\, P(x) \equiv P(x_1)\lor P(x_2)\lor\cdots\lor P(x_n)",
                "noteAr": r"هذه المفكوكات تنطبق مباشرة عندما يكون المجال محدوداً مثل $\{1, 2, 3, 4\}$ (مثال مهم في شرائح د. مالك Ex.3 و Ex.7 و Q8)."
            },
            {
                "kind": "table",
                "titleAr": "Table 1 & Table 2: متى تصح الكميات وقانونا دي مورجان للكميات",
                "titleEn": "Truth Conditions & De Morgan's Laws for Quantifiers",
                "bodyAr": (
                    r"احفظ هذه الخلاصة المزدوجة: لإثبات خطأ $\forall x$ يكفي مثال مضاد **واحد**، ولإثبات صواب $\exists x$ يكفي مثال محقق **واحد**!"
                ),
                "table": {
                    "headers": ["العبارة", "متى تكون صائبة ($T$)؟", "متى تكون خاطئة ($F$)؟", "نفيها المكافئ"],
                    "rows": [
                        [r"$\forall x\, P(x)$", r"$P(x)$ صائبة لكل $x$ في المجال", r"يوجد $x$ واحد على الأقل يجعل $P(x)$ خاطئة (مثال مضاد)", r"$\exists x\, \neg P(x)$"],
                        [r"$\exists x\, P(x)$", r"يوجد $x$ واحد على الأقل يجعل $P(x)$ صائبة", r"$P(x)$ خاطئة لكل $x$ في المجال", r"$\forall x\, \neg P(x)$"],
                    ],
                },
                "noteAr": r"أهم قانون نفي مركّب في الاختبار: $\neg\forall x\,(P(x) \to Q(x)) \equiv \exists x\,(P(x) \land \neg Q(x))$."
            },
        ],
        "playbookAr": [
            r"اقرأ **المجال (Domain)** أولاً قبل أي حساب ($\mathbb{R}$ أم $\mathbb{Z}$ أم $\mathbb{Q}$ أم مجموعة منتهية؟).",
            r"لتقييم $\forall x\, P(x)$: حاول أولاً إيجاد **مثال مضاد** ($x_0$ داخل المجال يجعل $P(x_0)$ خاطئة) — جرب $0, 1, -1, \frac{1}{2}$! إن لم يوجد، أثبتها جبرياً لجميع $x$.",
            r"لتقييم $\exists x\, P(x)$: ابحث عن **شاهد** ($x_0$ داخل المجال يجعل $P(x_0)$ صائبة). إذا استحال ذلك فأثبت أنها خاطئة لكل $x$.",
            r"لنفي أي عبارة مكمّمة: (أ) اقلب $\forall \leftrightarrow \exists$، (ب) أدخل $\neg$ إلى داخل المسند، (ج) طبّق دي مورجان أو $\neg(A\to B)\equiv A\land\neg B$، مع **إبقاء المجال كما هو**."
        ],
        "workedExamples": [
            {
                "titleAr": "تغيّر قيمة الصواب بتغيّر المجال (Domain)",
                "sourceTag": "شرائح د. مالك (Ex.4) + شرائح الجامعة (Ex.3.8)",
                "problem": r"Determine the truth value of $\forall x\,(x^2 \ge x)$ when the domain is: (a) all real numbers $\mathbb{R}$, (b) all integers $\mathbb{Z}$.",
                "ideaAr": (
                    r"دائماً حلّ المتباينة جبرياً لترى أين تفشل! كل القيم التي تجعلها خاطئة تكشف لك فوراً هل توجد في $\mathbb{R}$ أو في $\mathbb{Z}$."
                ),
                "stepsAr": [
                    r"نعيد ترتيب المتباينة: $x^2 \ge x \iff x^2 - x \ge 0 \iff x(x - 1) \ge 0$.",
                    r"الجذران هما $x = 0$ و $x = 1$، فتتحقق المتباينة عندما $x \le 0$ أو $x \ge 1$، وتفشل تماماً في الفترة المفتوحة $(0, 1)$.",
                    r"(a) إذا كان المجال $\mathbb{R}$: نختار مثالاً مضاداً مثل $x = \frac{1}{2} \in \mathbb{R}$. نتحقق: $\left(\frac{1}{2}\right)^2 = \frac{1}{4} \not\ge \frac{1}{2}$. إذن العبارة خاطئة ($F$).",
                    r"(b) إذا كان المجال $\mathbb{Z}$: لا يوجد أي عدد صحيح في الفترة المفتوحة $(0, 1)$، إذن كل عدد صحيح يحقق إما $x \le 0$ أو $x \ge 1$. إذن العبارة صائبة ($T$)."
                ],
                "answerAr": r"على $\mathbb{R}$: خاطئة ($F$) (مثال مضاد $x = \frac{1}{2}$). على $\mathbb{Z}$: صائبة ($T$).",
                "checkAr": r"تذكّر أن تختبر الكسر $\frac{1}{2}$ كلما رأيت مقارنة بين قوى مثل $x^2$ و $x$ أو $x^4$ و $x^2$ على $\mathbb{R}$!"
            },
            {
                "titleAr": "المجال المنتهي وتحويل الكمية إلى عطف أو فصل",
                "sourceTag": "شرائح د. مالك (Ex.3, Ex.7 & Q8)",
                "problem": (
                    r"Let the domain be $\{1, 2, 3, 4\}$. "
                    r"(a) Find the truth value of $\forall x\,(x^2 < 10)$ and $\exists x\,(x^2 > 10)$. "
                    r"(b) Rewrite $\neg \exists x\, P(x)$ without quantifiers."
                ),
                "ideaAr": (
                    r"بما أن المجال منتهٍ وصغير $\{1,2,3,4\}$، فإن $\forall$ هي عطف ($\land$) لجميع العناصر، "
                    r"و $\exists$ هي فصل ($\lor$) لجميع العناصر."
                ),
                "stepsAr": [
                    r"(a) العبارة $\forall x\,(x^2 < 10)$ تكافئ $P(1)\land P(2)\land P(3)\land P(4)$. نفحص $x=4$: $4^2 = 16 \not< 10$، إذن $P(4)$ خاطئة، وبالتالي العطف كله خاطئ ($F$).",
                    r"العبارة $\exists x\,(x^2 > 10)$ تكافئ $Q(1)\lor Q(2)\lor Q(3)\lor Q(4)$. نفحص $x=4$: $4^2 = 16 > 10$ صائبة، إذن الفصل كله صائب ($T$).",
                    r"(b) بقانون دي مورجان للكميات: $\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$.",
                    r"وبفك الكمية الكلية على $\{1,2,3,4\}$ نحصل على: $\neg P(1) \land \neg P(2) \land \neg P(3) \land \neg P(4)$."
                ],
                "answerAr": r"(a) $\forall x\,(x^2 < 10)$ خاطئة ($F$)، و $\exists x\,(x^2 > 10)$ صائبة ($T$). (b) $\neg P(1) \land \neg P(2) \land \neg P(3) \land \neg P(4)$."
            },
            {
                "titleAr": "نفي عبارة شرطية مكمّمة (سؤال اختبار أساسي!)",
                "sourceTag": "شرائح الجامعة (Ex.3.10) + شرائح د. مالك (Ex.15)",
                "problem": r"Show that $\neg \forall x\,(P(x) \to Q(x))$ is logically equivalent to $\exists x\,(P(x) \land \neg Q(x))$.",
                "ideaAr": (
                    r"هذا السؤال يجمع قانونَي الفصل الأول: دي مورجان للكميات أولاً، ثم نفي العبارة الشرطية $\neg(A \to B) \equiv A \land \neg B$!"
                ),
                "stepsAr": [
                    r"نبدأ بـ $\neg \forall x\,(P(x) \to Q(x))$.",
                    r"بقانون دي مورجان للكمية الكلية: $\equiv \exists x\, \neg(P(x) \to Q(x))$.",
                    r"بتكافؤ الشرطية (Table 7): $\equiv \exists x\, \neg(\neg P(x) \lor Q(x))$.",
                    r"بقانون دي مورجان والنفي المزدوج (أو مباشرة من Table 7: $\neg(p\to q)\equiv p\land\neg q$): $\equiv \exists x\,(P(x) \land \neg Q(x))$."
                ],
                "answerAr": r"$\neg \forall x\,(P(x) \to Q(x)) \equiv \exists x\,(P(x) \land \neg Q(x))$.",
                "checkAr": r"خطأ شائع في الاختبار: كتابة $\exists x\,(\neg P(x) \to \neg Q(x))$ — هذا خطأ فادح! نفي «كل طالب ذاكر نجح» هو «يوجد طالب ذاكر ولم ينجح»."
            },
            {
                "titleAr": "تقييم عبارات مكمّمة على ℝ و ℤ و ℚ مع أمثلة مضادة",
                "sourceTag": "شرائح د. مالك (Ex.10, Ex.13, Ex.14 & Q1)",
                "problem": (
                    r"Determine the truth value and justify: "
                    r"(a) $\forall x \in \mathbb{R},\; x^2 - 5x + 6 \ge 0$; "
                    r"(b) $\forall x \in \mathbb{R},\; x^2 - 6x + 9 \ge 0$; "
                    r"(c) $\exists x \in \mathbb{R},\; x^4 < x^2$; "
                    r"(d) $\exists x \in \mathbb{Q},\; x^2 = 7$."
                ),
                "ideaAr": (
                    r"حلّل كثيرات الحدود دائماً! المربع الكامل مثل $(x-3)^2$ غير سالب دائماً، بينما وجود جذرين مختلفين يخلق فترة سالبة بينهما."
                ),
                "stepsAr": [
                    r"(a) نحلّل: $x^2 - 5x + 6 = (x - 2)(x - 3)$. تكون سالبة لكل $x \in (2, 3)$. "
                    r"نأخذ $x = \frac{5}{2} \in \mathbb{R}$: نحصل على $(2.5)^2 - 5(2.5) + 6 = -0.25 < 0$. إذن خاطئة ($F$).",
                    r"(b) نحلّل: $x^2 - 6x + 9 = (x - 3)^2 \ge 0$ لكل $x \in \mathbb{R}$ (مربع أي عدد حقيقي غير سالب). إذن صائبة ($T$).",
                    r"(c) نأخذ الشاهد $x = \frac{1}{2} \in \mathbb{R}$: $x^4 = \frac{1}{16} < \frac{1}{4} = x^2$. إذن صائبة ($T$).",
                    r"(d) حلول $x^2 = 7$ هي $x = \pm\sqrt{7}$، وكلاهما غير نسبي ($\pm\sqrt{7} \notin \mathbb{Q}$). إذن خاطئة ($F$)."
                ],
                "answerAr": r"(a) False، (b) True، (c) True، (d) False.",
                "checkAr": r"لو تغيّر مجال (d) من $\mathbb{Q}$ إلى $\mathbb{R}$ لانقلبت إلى True فوراً!"
            },
        ],
        "pitfallsAr": [
            r"إهمال قراءة المجال: $\exists x\,(x^2 = 2)$ صائبة في $\mathbb{R}$ وخاطئة في $\mathbb{Z}$ و $\mathbb{Q}$!",
            r"نفي $\forall x\,(P(x) \to Q(x))$ كـ $\exists x\,(P(x) \to \neg Q(x))$ بدلاً من الصواب $\exists x\,(P(x) \land \neg Q(x))$.",
            r"تغيير المجال عند النفي: إذا كانت العبارة على $\mathbb{R}$ فنفيها يبقى على $\mathbb{R}$ (لا تنفِ رمز الانتماء $\in$!).",
            r"نسيان تجربة $x = 0$ أو $x = 1$ أو $x = \frac{1}{2}$ عند البحث عن مثال مضاد (مثل $\forall x \in \mathbb{Z},\; x^2 > 0$ التي يُفشلها $x = 0$)."
        ],
    },
}
