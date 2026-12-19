# -*- coding: utf-8 -*-
"""
Chapter 2: Methods of Proof & Induction — Rich Textbook-Quality Learning Modules.
Grounded in:
  - KSU Official Beamer Slides (ch2_beamer.txt)
  - Dr. Malek Zein Al-Abidin 1448H files (ch2_direct.txt, ch2_contraposition.txt,
    ch2_contradiction.txt, ch2_induction.txt)
  - Math 151-New Syllabus-461.pdf (Rosen 7th ed.: Sections 1.7, 5.1, 5.2; note 1.8 excluded from Final)

All LaTeX strings use raw Python strings (r"..." / r\"\"\"...\"\"\") to prevent escape corruption.
"""

LESSONS_CH2 = {
    "S2.1": {
        "summaryAr": (
            r"في البرهان المباشر (Direct Proof) لإثبات العبارة الشرطية $p \to q$، نفترض أن المقدمة $p$ صائبة، ثم نستبدل كل مصطلح رياضي بتعريفه الرسمي (زوجي، فردي، مربع كامل، عدد نسبي، قابلية القسمة، التطابق المعياري)، "
            r"ونجري عمليات جبرية منطقية متسلسلة حتى نصل صراحةً إلى أن النتيجة $q$ صائبة. "
            r"سر الإتقان في 151 ريض هو استخدام رموز صحيحة مستقلة ($k, h, s, t \in \mathbb{Z}$) وتسمية المتغير الوسيط في النهاية لإبراز صورة التعريف المطلوب!"
        ),
        "summaryEn": (
            r"To prove $p \to q$ directly, assume $p$ is true, apply exact definitions (even, odd, perfect square, rational, divisibility, congruence), "
            r"and deduce $q$ algebraically while carefully tracking integer witnesses and nonzero denominators."
        ),
        "terms": [
            {"ar": "عدد زوجي / فردي", "en": "Even / Odd Integer", "symbol": r"n = 2k \; / \; n = 2k+1"},
            {"ar": "مربع كامل", "en": "Perfect Square", "symbol": r"a = b^2"},
            {"ar": "عدد نسبي", "en": "Rational Number", "symbol": r"r = \frac{p}{q},\; q \neq 0"},
            {"ar": "قابلية القسمة", "en": "Divisibility ($a$ divides $b$)", "symbol": r"a \mid b \iff b = ac"},
            {"ar": "التطابق المعياري", "en": "Congruence Modulo $n$", "symbol": r"a \equiv b \pmod{n}"},
        ],
        "definitions": [
            {
                "kind": "table",
                "titleAr": "التعريفات الرسمية الستة لبراهين الفصل الثاني",
                "titleEn": "Core Number-Theory Definitions (Dr. Malek 3.1A & KSU Slides)",
                "bodyAr": r"كل برهان في أقسام 1.7 يبدأ بترجمة كلمات السؤال إلى إحدى هذه المعادلات الجبرية الدقيقة:",
                "table": {
                    "headers": ["المصطلح", "التعريف الرياضي", "الشرط الأساسي"],
                    "rows": [
                        ["عدد زوجي (Even)", r"$n = 2k$", r"$k \in \mathbb{Z}$"],
                        ["عدد فردي (Odd)", r"$n = 2k + 1$", r"$k \in \mathbb{Z}$"],
                        ["مربع كامل (Perfect Square)", r"$a = b^2$", r"$b \in \mathbb{Z}$"],
                        ["عدد نسبي (Rational)", r"$r = \dfrac{p}{q}$", r"$p, q \in \mathbb{Z},\; q \neq 0$"],
                        [r"قابلية القسمة ($a \mid b$)", r"$b = ac$", r"$a, b, c \in \mathbb{Z},\; a \neq 0$"],
                        [r"التطابق $a \equiv b \pmod{n}$", r"$n \mid (a - b)$, أي $a - b = kn$", r"$n \in \mathbb{Z}^+,\; k \in \mathbb{Z}$"],
                    ],
                },
                "noteAr": r"كل عدد صحيح يكون إما زوجياً أو فردياً ولا يمكن أن يكون كليهما معاً. كما أن تعريف «لهما نفس الشفعية (same parity)» يعني كلاهما زوجي أو كلاهما فردي."
            },
            {
                "kind": "theorem",
                "titleAr": "قالب البرهان المباشر للعبارة الشرطية",
                "titleEn": "Direct Proof Structure (p → q)",
                "bodyAr": r"نستخدم البرهان المباشر عندما يقودنا التعريف الجبري للمقدمة $p$ مباشرةً نحو النتيجة $q$ دون جذور أو عكس معقد:",
                "tex": r"\text{Assume } p \implies \text{(apply definitions \& algebra)} \implies q \qquad \therefore\; p \to q",
                "noteAr": r"متى نتوقف عن البرهان المباشر وننتقل لعكس النقيض؟ عندما يعطينا $p$ شكلاً معقداً مثل «$3n+2$ فردي» أو «$n^2$ فردي» ويطلب استنتاج خاصية عن $n$!"
            },
        ],
        "playbookAr": [
            r"حدّد المقدمة $p$ والنتيجة $q$ من صيغة «If $p$, then $q$».",
            r"اكتب: Assume $p$، ثم ترجم $p$ فوراً بالتعريف الرياضي مع التصريح بأن كل وسيط ينتمي إلى $\mathbb{Z}$ (وأن المقام $\neq 0$ في الكسور).",
            r"إذا كان هناك متغيران في الفرض (مثل $m$ و $n$ كلاهما فرديان)، استعمل رمزين مختلفين ($k$ و $h$) ولا تكرر نفس الرمز!",
            r"عوّض في التعبير الموجود في النتيجة $q$، وبسّط جبرياً لإخراج الشكل المطلوب (مثل $2(\dots)+1$ أو $a(\dots)$ أو $(\dots)^2$).",
            r"صرّح باسم المتغير الوسيط الجديد مثل $M = \dots \in \mathbb{Z}$ (مع تبرير أنه صحيح لأن $\mathbb{Z}$ مغلقة تحت الجمع والضرب)، ثم اختم بـ $\therefore\; q$."
        ],
        "workedExamples": [
            {
                "titleAr": "إذا كان n فردياً فإن n² فردي",
                "sourceTag": "شرائح د. مالك (3.1A Ex.1) + شرائح الجامعة (Ex.1.1)",
                "problem": r"Give a direct proof of the theorem: 'If $n$ is an odd integer, then $n^2$ is odd.'",
                "ideaAr": (
                    r"المقدمة تعطي شكلاً مباشراً لـ $n$ وهو $2k+1$. نربّع الطرفين، ثم نسحب $2$ عاملاً مشتركاً من الحدود الزوجية لنحصل على صورة $2h + 1$."
                ),
                "stepsAr": [
                    r"Assume $n$ is an odd integer. بتعريف العدد الفردي، يوجد $k \in \mathbb{Z}$ بحيث $n = 2k + 1$.",
                    r"نربّع الطرفين: $n^2 = (2k + 1)^2 = 4k^2 + 4k + 1$.",
                    r"نسحب $2$ من أول حدين: $n^2 = 2(2k^2 + 2k) + 1$.",
                    r"نضع $h = 2k^2 + 2k$. بما أن $k \in \mathbb{Z}$ فإن $h \in \mathbb{Z}$ (انغلاق $\mathbb{Z}$ تحت الجمع والضرب).",
                    r"إذن $n^2 = 2h + 1$ حيث $h \in \mathbb{Z}$، ومن تعريف الفردي فإن $n^2$ عدد فردي."
                ],
                "answerAr": r"$\therefore\; n^2$ is an odd integer."
            },
            {
                "titleAr": "حاصل ضرب مربعين كاملين هو مربع كامل",
                "sourceTag": "شرائح د. مالك (3.1A Ex.2) + شرائح الجامعة (Ex.1.2)",
                "problem": r"Give a direct proof that if $m$ and $n$ are both perfect squares, then $mn$ is also a perfect square.",
                "ideaAr": (
                    r"نستخدم حرفين مختلفين $s$ و $t$ حتى لا نفرض خطأً أن $m = n$! ثم نجمع الأسّين بتجميع وإبدال الضرب في $\mathbb{Z}$."
                ),
                "stepsAr": [
                    r"Assume $m$ and $n$ are both perfect squares.",
                    r"بتعريف المربع الكامل، يوجد عددان صحيحان $s, t \in \mathbb{Z}$ بحيث $m = s^2$ و $n = t^2$.",
                    r"نضرب المعادلتين: $mn = s^2 t^2 = (ss)(tt) = (st)(st) = (st)^2$ (بخاصيتي الإبدال والتجميع).",
                    r"نضع $h = st$. بما أن $s, t \in \mathbb{Z}$ فإن $h \in \mathbb{Z}$، وبالتالي $mn = h^2$.",
                    r"إذن بتعريف المربع الكامل، $mn$ مربع كامل."
                ],
                "answerAr": r"$\therefore\; mn$ is a perfect square.",
                "checkAr": r"لو كتبت $m = k^2$ و $n = k^2$ لكنت برهنت حالة $m = n$ فقط وخسرت درجة السؤال!"
            },
            {
                "titleAr": "مجموع عددين نسبيين هو عدد نسبي",
                "sourceTag": "شرائح د. مالك (3.1A Ex.3) / Rosen 1.7 Ex.4",
                "problem": r"Prove that the sum of two rational numbers is rational.",
                "ideaAr": (
                    r"نوحد المقامين ونحرص على إثبات شرطين في النهاية: أن البسط عدد صحيح، وأن المقام عدد صحيح **لا يساوي الصفر**."
                ),
                "stepsAr": [
                    r"Let $r$ and $s$ be two rational numbers.",
                    r"بتعريف العدد النسبي، يوجد $p, q, t, u \in \mathbb{Z}$ بحيث $r = \dfrac{p}{q}$ مع $q \neq 0$، و $s = \dfrac{t}{u}$ مع $u \neq 0$.",
                    r"نجمع بعد توحيد المقامين: $r + s = \dfrac{p}{q} + \dfrac{t}{u} = \dfrac{pu + qt}{qu}$.",
                    r"بما أن $p, q, t, u \in \mathbb{Z}$ فإن البسط $pu + qt \in \mathbb{Z}$ والمقام $qu \in \mathbb{Z}$.",
                    r"وبما أن $q \neq 0$ و $u \neq 0$ فإن $qu \neq 0$. إذن $r + s$ عدد نسبي بالتعريف."
                ],
                "answerAr": r"$\therefore\; r + s$ is rational.",
                "checkAr": r"لا تنسَ كتابة $qu \neq 0$ صراحةً — كثير من المصححين يخصصون لها نصف درجة!"
            },
            {
                "titleAr": "برهان مباشر في قابلية القسمة",
                "sourceTag": "شرائح د. مالك (3.1A Ex.8)",
                "problem": r"Suppose $a, b, c \in \mathbb{Z}$ ($a \neq 0$). Use a direct proof to show that if $a \mid (b - 1)$ and $a \mid (c - 1)$, then $a \mid (bc - 1)$.",
                "ideaAr": (
                    r"نكتب $b$ و $c$ بدلالة $a$ (من تعريف قابلية القسمة)، ثم نعوّضهما في $bc - 1$ ليختفي الثابت $1$ ويبقى مضاعف صريح للعدد $a$!"
                ),
                "stepsAr": [
                    r"من $a \mid (b - 1)$ يوجد $h \in \mathbb{Z}$ بحيث $b - 1 = ah \implies b = ah + 1$.",
                    r"من $a \mid (c - 1)$ يوجد $k \in \mathbb{Z}$ بحيث $c - 1 = ak \implies c = ak + 1$.",
                    r"نعوّض في المطلوب: $bc - 1 = (ah + 1)(ak + 1) - 1 = a^2hk + ah + ak + 1 - 1$.",
                    r"نختصر $+1-1$ ونسحب $a$ عاملاً مشتركاً: $bc - 1 = a(ahk + h + k)$.",
                    r"نضع $M = ahk + h + k$. بما أن $a, h, k \in \mathbb{Z}$ فإن $M \in \mathbb{Z}$، إذن $bc - 1 = aM$ ومنه $a \mid (bc - 1)$."
                ],
                "answerAr": r"$\therefore\; a \mid (bc - 1)$.",
                "checkAr": r"لاحظ أن هذه النتيجة تعني بلغة التطابق المعياري: إذا كان $b \equiv 1 \pmod a$ و $c \equiv 1 \pmod a$ فإن $bc \equiv 1 \pmod a$."
            },
        ],
        "pitfallsAr": [
            r"إعادة استخدام نفس الوسيط $k$ لعددين مختلفين (مثل فرض $x=2k+1$ و $y=2k+1$ مما يعني ضمنياً $x=y$!). استخدم $k$ و $h$.",
            r"نسيان الشرط $q \neq 0$ عند استخدام تعريف العدد النسبي أو $a \neq 0$ في قابلية القسمة.",
            r"نسيان التصريح بأن المتغير الوسيط النهائي (مثل $h$ أو $M$) ينتمي إلى $\mathbb{Z}$ — وهو ركن أساسي في التعريف.",
            r"الخلط في اتجاه رمز القسمة: $a \mid b$ تعني $b = ac$ ($a$ يقسم $b$)، وليست الكسر $a/b$!"
        ],
    },

    "S2.2": {
        "summaryAr": (
            r"البرهان بعكس النقيض (Proof by Contraposition) هو برهان غير مباشر يستند إلى التكافؤ المنطقي الشهير: $p \to q \equiv \neg q \to \neg p$. "
            r"بدلاً من الانطلاق من مقدمة معقدة ($p$) نحو نتيجة بسيطة ($q$)، نقلب الاتجاه وننفي الطرفين: نفترض أن النتيجة خاطئة ($\neg q$) ثم نثبت مباشرةً أن المقدمة خاطئة ($\neg p$). "
            r"نختاره فوراً كلما كانت $q$ أبسط من $p$، أو عندما تحتوي $q$ على «or» فتحوّلها $\neg q$ إلى «and» مفيدة جداً!"
        ),
        "summaryEn": (
            r"Prove $p \to q$ indirectly by proving its equivalent contrapositive $\neg q \to \neg p$: assume $\neg q$ and derive $\neg p$. "
            r"Ideal whenever $q$ is simpler than $p$ or $q$ is a disjunction whose negation yields two usable assumptions."
        ),
        "terms": [
            {"ar": "البرهان غير المباشر", "en": "Indirect Proof", "symbol": r"\neg q \to \neg p"},
            {"ar": "عكس النقيض", "en": "Contrapositive", "symbol": r"(p \to q) \equiv (\neg q \to \neg p)"},
            {"ar": "نفي الفصل (دي مورجان)", "en": "Negation of Disjunction", "symbol": r"\neg(A \lor B) \equiv \neg A \land \neg B"},
            {"ar": "مبرهنة غاوس", "en": "Gauss's Lemma", "symbol": r"\gcd(a,b)=1 \land a\mid bc \implies a\mid c"},
        ],
        "definitions": [
            {
                "kind": "theorem",
                "titleAr": "مبدأ البرهان بعكس النقيض",
                "titleEn": "Principle of Proof by Contraposition",
                "bodyAr": r"لأن العبارة الشرطية تكافئ عكس نقيضها منطقياً في كل الحالات، فإن إثبات $\neg q \to \neg p$ يثبت $p \to q$ بالكامل.",
                "tex": r"(p \to q) \equiv (\neg q \to \neg p)",
                "noteAr": r"احذر في الاختبار: لا تقل «نفرض $p$ و $\neg q$» في عكس النقيض! ذلك هو البرهان بالتناقض. في عكس النقيض نفرض **$\neg q$ فقط** ونُنتج $\neg p$."
            },
            {
                "kind": "table",
                "titleAr": "البرهان المباشر أم عكس النقيض؟ (متى نختار كل طريقة؟)",
                "titleEn": "Direct Proof vs. Proof by Contraposition",
                "bodyAr": r"قاعدة الاختيار السريعة في اختبارات 151 ريض:",
                "table": {
                    "headers": ["المقارنة", "البرهان المباشر", "البرهان بعكس النقيض"],
                    "rows": [
                        ["البداية (الفرض)", r"نفرض $p$", r"نفرض $\neg q$"],
                        ["الهدف (الوصول إلى)", r"نُثبت $q$", r"نُثبت $\neg p$"],
                        ["أفضل حالة للاستخدام", r"$p$ بسيطة (مثل $n$ فردي) و $q$ مركّبة ($n^2+5$)", r"$q$ بسيطة ($n$ فردي) و $p$ مركّبة ($3n+2$ فردي / $n^2$ فردي)"],
                        ["مع كلمة «or» في $q$", "صعب عادةً", r"ممتاز! لأن $\neg q$ تصبح «and» فتعطيك معطيين"],
                        [r"مع «$\nmid$» أو «irrational»", "صعب جداً", r"ممتاز! لأن نفيها يعطي معادلة ($a\mid b$ أو عدد نسبي)"],
                    ],
                },
            },
        ],
        "playbookAr": [
            r"حدّد $p$ و $q$ بوضوح، ثم اكتب صراحةً: We prove the contrapositive: if $\neg q$, then $\neg p$.",
            r"اكتب النفي الدقيق $\neg q$ (انتبه لدي مورجان: $A \lor B$ تصبح $\neg A \land \neg B$؛ والمتباينات تنقلب؛ و«not odd» للأعداد الصحيحة تعني «even»).",
            r"ترجم $\neg q$ بالتعريف الرياضي، ثم عوّض في التعبير الموجود داخل $p$.",
            r"استنتج $\neg p$ بوضوح، ثم اختم بعبارة: Since $\neg q \to \neg p$, by contraposition $p \to q$ is true."
        ],
        "workedExamples": [
            {
                "titleAr": "إذا كان 3n+2 فردياً فإن n فردي",
                "sourceTag": "شرائح د. مالك (3.1B Ex.1) + شرائح الجامعة (Ex.1.3)",
                "problem": r"Prove by contraposition that if $n$ is an integer and $3n + 2$ is odd, then $n$ is odd.",
                "ideaAr": (
                    r"المباشر يتعثر عند $3n + 2 = 2k + 1$ لأننا لا نملك طريقة جبرية سهلة لعزل $n$ كعدد صحيح. "
                    r"عكس النقيض أسهل بكثير: نفرض $n$ زوجياً فنُعوض $n=2k$ مباشرةً!"
                ),
                "stepsAr": [
                    r"نحدّد: $p$: $3n+2$ is odd، و $q$: $n$ is odd.",
                    r"عكس النقيض: Assume $\neg q$, i.e., $n$ is not odd (so $n$ is even).",
                    r"بتعريف الزوجي، يوجد $k \in \mathbb{Z}$ بحيث $n = 2k$.",
                    r"نعوّض في $3n + 2$: $3n + 2 = 3(2k) + 2 = 6k + 2 = 2(3k + 1)$.",
                    r"نضع $h = 3k + 1 \in \mathbb{Z}$. إذن $3n + 2 = 2h$ فهو زوجي، أي ليس فردياً ($\neg p$).",
                    r"بما أن $\neg q \to \neg p$، إذن $p \to q$ صائبة بعكس النقيض."
                ],
                "answerAr": r"$\therefore$ If $3n + 2$ is odd, then $n$ is odd."
            },
            {
                "titleAr": "إذا كان n = ab فإن a ≤ √n أو b ≤ √n",
                "sourceTag": "شرائح د. مالك (3.1B Ex.2) + شرائح الجامعة (Ex.1.4)",
                "problem": r"Prove that if $n = ab$, where $a$ and $b$ are positive integers, then $a \le \sqrt{n}$ or $b \le \sqrt{n}$.",
                "ideaAr": (
                    r"النتيجة $q$ تحوي الرابط **or**! عند أخذ $\neg q$ بدي مورجان تتحول إلى **and** فتعطينا متباينتين موجبتين نضربهما ببعضهما فوراً."
                ),
                "stepsAr": [
                    r"نحدّد: $p$: $n = ab$، و $q$: $(a \le \sqrt{n}) \lor (b \le \sqrt{n})$.",
                    r"Assume $\neg q$: بتطبيق قانون دي مورجان، نفترض أن $a > \sqrt{n}$ **و** $b > \sqrt{n}$.",
                    r"بما أن $a, b > 0$ فإن $\sqrt{n} > 0$ (لأن $n = ab > 0$). وبضرب متباينتين موجبتين ($0 < s < t,\; 0 < u < v \implies su < tv$):",
                    r"$ab > \sqrt{n} \cdot \sqrt{n} = n$.",
                    r"إذن $ab > n$، مما يعني $ab \neq n$، وهو $\neg p$.",
                    r"بما أن $\neg q \to \neg p$، إذن العبارة الأصلية $p \to q$ صائبة بعكس النقيض."
                ],
                "answerAr": r"$\therefore\; a \le \sqrt{n}$ or $b \le \sqrt{n}$.",
                "checkAr": r"هذه المبرهنة هي السبب في أنك لفحص أولية العدد $n$ تحتاج فقط لقسمته على الأعداد الأولية $\le \sqrt{n}$!"
            },
            {
                "titleAr": "إذا كان n² فردياً فإن n فردي",
                "sourceTag": "شرائح د. مالك (3.1B Ex.3) + شرائح الجامعة (Ex.1.5)",
                "problem": r"Prove that if $n$ is an integer and $n^2$ is odd, then $n$ is odd.",
                "ideaAr": (
                    r"المباشر يورطنا في الجذر $n = \pm\sqrt{2k+1}$ وهو غير مفيد. عكس النقيض يجعلنا نفرض $n$ زوجياً ($n=2k$) ونربع بسهولة!"
                ),
                "stepsAr": [
                    r"نحدّد: $p$: $n^2$ is odd، و $q$: $n$ is odd.",
                    r"Assume $\neg q$: $n$ is even. إذن يوجد $k \in \mathbb{Z}$ بحيث $n = 2k$.",
                    r"نربّع الطرفين: $n^2 = (2k)^2 = 4k^2 = 2(2k^2)$.",
                    r"نضع $t = 2k^2 \in \mathbb{Z}$. إذن $n^2 = 2t$، أي أن $n^2$ زوجي ($\neg p$).",
                    r"بما أن $\neg q \to \neg p$، إذن $p \to q$ صائبة."
                ],
                "answerAr": r"$\therefore$ If $n^2$ is odd, then $n$ is odd.",
                "checkAr": r"لاحظ أن هذه النتيجة مع مثال S2.1 #1 ($n$ odd $\implies n^2$ odd) تثبت التكافؤ: $n$ odd $\iff n^2$ odd (شرائح الجامعة Ex.1.9)!"
            },
            {
                "titleAr": "عكس النقيض مع متباينات الأعداد الحقيقية",
                "sourceTag": "شرائح د. مالك (3.1B Ex.4)",
                "problem": r"Let $a, b, c \in \mathbb{R}$. Use contraposition to show that if $2a - c > 7$, then $a - b > 1$ or $c - 2b < -5$.",
                "ideaAr": (
                    r"وجود **or** في النتيجة يجعل عكس النقيض مثالياً: نحصل على متباينتين نجمعهما بعد موازنة معاملات $a$ و $c$ بحيث يختفي المتغير $b$ تماماً!"
                ),
                "stepsAr": [
                    r"نحدّد: $p$: $2a - c > 7$، و $q$: $(a - b > 1) \lor (c - 2b < -5)$.",
                    r"Assume $\neg q$ (بدي مورجان): $a - b \le 1$ **و** $c - 2b \ge -5$.",
                    r"نضرب المتباينة الأولى في $2$ (عدد موجب، لا تتغير الإشارة): $2a - 2b \le 2$.",
                    r"نضرب المتباينة الثانية في $-1$ (عدد سالب، **نقلب** الإشارة): $-c + 2b \le 5$.",
                    r"نجمع المتباينتين معاً: $(2a - 2b) + (-c + 2b) \le 2 + 5 \implies 2a - c \le 7$, وهو $\neg p$!",
                    r"بما أن $\neg q \to \neg p$، إذن العبارة الأصلية صائبة بعكس النقيض."
                ],
                "answerAr": r"$\therefore\; 2a - c > 7 \implies (a - b > 1 \lor c - 2b < -5)$.",
                "checkAr": r"ملاحظة ذكية: اختفاء المتغير $b$ بعد الجمع ($-2b + 2b = 0$) هو الدليل القاطع على أن اختيار المعاملين $(+2, -1)$ كان مثالياً."
            },
        ],
        "pitfallsAr": [
            r"إثبات العكس ($q \to p$) أو المعكوس ($\neg p \to \neg q$) بدلاً من عكس النقيض ($\neg q \to \neg p$) — هذا لا يثبت شيئاً ويساوي صفراً!",
            r"نسيان تطبيق دي مورجان عند نفي $q$ التي تحوي or (أو and)؛ أو نسيان قلب إشارة المتباينة عند الضرب في $-1$.",
            r"الخلط بين عكس النقيض والتناقض: في عكس النقيض لا تفترض $p$ أبداً، بل تنطلق من $\neg q$ لتستنتج $\neg p$.",
            r"نسيان أن في $\mathbb{Z}$ نفي «$\nmid$» هو «$\mid$»، ونفي «$a$ is odd» هو «$a$ is even» (مهمة للتبرير المكتوب)."
        ],
    },

    "S2.3": {
        "summaryAr": (
            r"البرهان بالتناقض (Proof by Contradiction) هو أقوى سلاح لإثبات العبارات غير الشرطية مثل «$\sqrt{2}$ عدد غير نسبي» أو عبارات الاستحالة «لا يوجد...». "
            r"لإثبات عبارة $p$ نفترض نفيها ($\neg p$)، ثم نُشتق تناقضاً منطقياً مستحيلاً من الشكل $r \land \neg r$ (أو $\bot$). "
            r"ولإثبات عبارة شرطية $p \to q$ بالتناقض، نفترض نفيها وهو $\neg(p \to q) \equiv p \land \neg q$ حتى نصل إلى تناقض مع $p$ أو مع حقيقة رياضية ثابتة مثل $4 \mid 2$."
        ),
        "summaryEn": (
            r"Prove $p$ by assuming $\neg p$ and deriving a contradiction $r \land \neg r$ ($\bot$). "
            r"For a conditional $p \to q$, assume $\neg(p \to q) \equiv p \land \neg q$ and derive a contradiction."
        ),
        "terms": [
            {"ar": "البرهان بالتناقض", "en": "Proof by Contradiction", "symbol": r"\neg p \to (r \land \neg r)"},
            {"ar": "التناقض", "en": "Contradiction", "symbol": r"\bot"},
            {"ar": "نفي الشرطية", "en": "Negation of Conditional", "symbol": r"\neg(p \to q) \equiv p \land \neg q"},
            {"ar": "أبسط صورة للكسر", "en": "Lowest Terms (Coprime)", "symbol": r"\gcd(a, b) = 1"},
            {"ar": "عدد غير نسبي", "en": "Irrational Number", "symbol": r"x \notin \mathbb{Q}"},
        ],
        "definitions": [
            {
                "kind": "theorem",
                "titleAr": "الأساس المنطقي للبرهان بالتناقض",
                "titleEn": "Logic of Proof by Contradiction (Rosen 1.7)",
                "bodyAr": (
                    r"بما أن التناقض $r \land \neg r$ خاطئ دائماً ($\mathbf{F}$)، فإذا أثبتنا أن $\neg p \to (r \land \neg r)$ صائبة، "
                    r"يستحيل أن تكون $\neg p$ صائبة (وإلا لكان $T \to F = F$). إذن $\neg p$ خاطئة وبالتالي $p$ صائبة حتماً!"
                ),
                "tex": r"\text{For } p: \; \neg p \to (r \land \neg r) \quad\Big|\quad \text{For } p \to q: \; (p \land \neg q) \to \bot",
                "noteAr": r"في الاختبار، سمِّ التناقض صراحةً في السطر قبل الأخير! مثل: «This contradicts $\gcd(a,b)=1$» أو «Contradiction, because $4 \nmid 2$»."
            },
            {
                "kind": "definition",
                "titleAr": "تمثيل العدد النسبي في أبسط صورة",
                "titleEn": "Rational Number in Lowest Terms",
                "bodyAr": (
                    r"كل عدد نسبي $r \in \mathbb{Q}$ يمكن كتابته ككسر مختزل في أبسط صورة $r = \dfrac{a}{b}$ حيث $a, b \in \mathbb{Z}$، $b \neq 0$، "
                    r"ولا يوجد عامل مشترك بين $a$ و $b$ أكبر من $1$، أي $\gcd(a, b) = 1$."
                ),
                "tex": r"r \in \mathbb{Q} \implies \exists a, b \in \mathbb{Z},\; b \neq 0,\; \gcd(a,b) = 1:\; r = \frac{a}{b}",
                "noteAr": r"شرط $\gcd(a,b)=1$ هو المفتاح الذي يولّد التناقض في براهين لا نسبية $\sqrt{2}, \sqrt{3}, \sqrt{5}$!"
            },
        ],
        "playbookAr": [
            r"اكتب بوضوح: Assume for contradiction that... ثم انفي المطلوب بدقة ($\neg p$ لعبارة بسيطة، أو $p \land \neg q$ لعبارة شرطية $p \to q$).",
            r"إذا كان الفرض عدداً نسبياً لجذر، اكتبه في أبسط صورة $\dfrac{a}{b}$ مع $b \neq 0$ و **$\gcd(a,b) = 1$**.",
            r"اشتق معادلات جبرية مستمرة من الفرض حتى تصطدم بأحد ثلاثة: (أ) نقيض أحد معطياتك، (ب) تعارض مع $\gcd(a,b)=1$، (ج) استحالة حسابية مثل $4 \mid 2$ أو $7 \mid 500$.",
            r"صرّح بـ «Contradiction!» واذكر سبب التناقض، ثم اختم بـ «Therefore, the original statement is true»."
        ],
        "workedExamples": [
            {
                "titleAr": "إثبات أن √2 عدد غير نسبي (البرهان الأشهر في المقرر)",
                "sourceTag": "شرائح د. مالك (3.1C Ex.1) + شرائح الجامعة (Ex.1.7)",
                "problem": r"Prove that $\sqrt{2}$ is irrational by giving a proof by contradiction.",
                "ideaAr": (
                    r"لأن «غير نسبي» عبارة سلبية لا تملك معادلة جبرية، نفرض عكسها (نسبي في أبسط صورة $\gcd(a,b)=1$) ثم نثبت أن كلاً من $a$ و $b$ زوجي، مما يكسر أبسط صورة!"
                ),
                "stepsAr": [
                    r"Assume for contradiction that $\sqrt{2}$ is rational.",
                    r"إذن يوجد $a, b \in \mathbb{Z}$ بحيث $\sqrt{2} = \dfrac{a}{b}$ حيث $b \neq 0$ و $\gcd(a, b) = 1$ (في أبسط صورة).",
                    r"بتربيع الطرفين: $2 = \dfrac{a^2}{b^2} \implies a^2 = 2b^2$ … $(1)$.",
                    r"إذن $a^2$ زوجي ($2 \mid a^2$). وبالنتيجة المعروفة (إذا كان $a^2$ زوجياً فإن $a$ زوجي)، نجد أن $a$ زوجي ($2 \mid a$).",
                    r"إذن يوجد $k \in \mathbb{Z}$ بحيث $a = 2k$. نعوّض في $(1)$: $(2k)^2 = 2b^2 \implies 4k^2 = 2b^2 \implies b^2 = 2k^2$.",
                    r"إذن $b^2$ زوجي، وبالتالي $b$ زوجي أيضاً ($2 \mid b$).",
                    r"وجدنا أن $2 \mid a$ و $2 \mid b$ معاً، وهذا **تناقض** مع فرضنا أن $\gcd(a, b) = 1$! إذن $\sqrt{2}$ عدد غير نسبي."
                ],
                "answerAr": r"$\therefore\; \sqrt{2}$ is irrational.",
                "checkAr": r"نفس القالب يُستخدم حرفياً لـ $\sqrt{3}$ و $\sqrt{5}$ بتبديل $2$ بالعدد الأولي (مع ملاحظة: إذا كان $p$ أولياً و $p \mid a^2$ فإن $p \mid a$)."
            },
            {
                "titleAr": "إذا كان 3n+2 فردياً فإن n فردي (بالتناقض)",
                "sourceTag": "شرائح د. مالك (3.1C Ex.2) + شرائح الجامعة (Ex.1.8)",
                "problem": r"Give a proof by contradiction of the theorem: 'If $3n + 2$ is odd, then $n$ is odd.'",
                "ideaAr": (
                    r"نفرض نفي الشرطية: $p$ صائبة ($3n+2$ فردي) **و** $\neg q$ صائبة ($n$ زوجي). نحسب $3n+2$ من فرض $n$ فنصل إلى أنه زوجي — تناقض صريح مع $p$!"
                ),
                "stepsAr": [
                    r"Assume for contradiction that $p \land \neg q$: أي $3n + 2$ فردي **و** $n$ ليس فردياً (فهو زوجي).",
                    r"بما أن $n$ زوجي، يوجد $k \in \mathbb{Z}$ بحيث $n = 2k$.",
                    r"نعوّض: $3n + 2 = 3(2k) + 2 = 6k + 2 = 2(3k + 1) = 2h$ حيث $h = 3k + 1 \in \mathbb{Z}$.",
                    r"إذن $3n + 2$ عدد زوجي ($\neg p$).",
                    r"هذا **تناقض** مع فرضنا أن $3n + 2$ عدد فردي ($p \land \neg p$). إذن العبارة الأصلية صائبة."
                ],
                "answerAr": r"$\therefore$ If $3n + 2$ is odd, then $n$ is odd.",
                "checkAr": r"قارن بين S2.2 #1 و S2.3 #2: في عكس النقيض لا نفرض $p$، بينما في التناقض نفرض $p \land \neg q$ معاً."
            },
            {
                "titleAr": "إثبات عدم قابلية القسمة بالتناقض: 4 ∤ (n² − 3)",
                "sourceTag": "شرائح د. مالك (3.1C Ex.3)",
                "problem": r"If $n$ is an odd integer, prove by contradiction that $4 \nmid (n^2 - 3)$.",
                "ideaAr": (
                    r"الرمز $\nmid$ لا يعطي معادلة، لذا نفرض عكسه ($4 \mid (n^2 - 3)$) مع فرض $n$ فردياً، لنحصل على استحالة حسابية بسيطة: $4 \mid 2$!"
                ),
                "stepsAr": [
                    r"Assume $p$: $n$ is odd، إذن $n = 2k + 1$ حيث $k \in \mathbb{Z}$.",
                    r"Assume for contradiction $\neg q$: $4 \mid (n^2 - 3)$، إذن يوجد $h \in \mathbb{Z}$ بحيث $n^2 - 3 = 4h$.",
                    r"نعوّض $n = 2k + 1$: $(2k + 1)^2 - 3 = 4h \implies 4k^2 + 4k + 1 - 3 = 4h \implies 4k^2 + 4k - 2 = 4h$.",
                    r"ننقل الحدود التي تحوي $4$ لجهة واحدة: $4k^2 + 4k - 4h = 2 \implies 4(k^2 + k - h) = 2$.",
                    r"نضع $M = k^2 + k - h \in \mathbb{Z}$، فنحصل على $4M = 2 \implies 4 \mid 2$.",
                    r"هذا **تناقض** لأن $4 \nmid 2$. إذن العبارة الأصلية $4 \nmid (n^2 - 3)$ صائبة."
                ],
                "answerAr": r"$\therefore\; 4 \nmid (n^2 - 3)$ for every odd integer $n$."
            },
            {
                "titleAr": "قابلية القسمة مع «or» في النتيجة: 4 | (a² + 5b²)",
                "sourceTag": "شرائح د. مالك (3.1C Ex.4 & Ex.25)",
                "problem": r"Let $a, b \in \mathbb{Z}$ such that $4 \mid (a^2 + 5b^2)$. Use a proof by contradiction to show that $a$ is even or $b$ is even.",
                "ideaAr": (
                    r"نفي «$a$ زوجي أو $b$ زوجي» بدي مورجان يعطينا «كلاهما فردي»! نستخدم رمزين مختلفين ($k, h$) لنحصل على باقي قسمة $2$ عند القسمة على $4$."
                ),
                "stepsAr": [
                    r"Assume $p$: $4 \mid (a^2 + 5b^2)$, و Assume for contradiction $\neg q$: $a$ odd **و** $b$ odd.",
                    r"بتعريف الفردي، يوجد $k, h \in \mathbb{Z}$ بحيث $a = 2k + 1$ و $b = 2h + 1$.",
                    r"نعوّض: $a^2 + 5b^2 = (2k + 1)^2 + 5(2h + 1)^2 = (4k^2 + 4k + 1) + 5(4h^2 + 4h + 1)$.",
                    r"نبسّط: $= 4k^2 + 4k + 20h^2 + 20h + 6 = 4(k^2 + k + 5h^2 + 5h + 1) + 2$.",
                    r"نضع $M = k^2 + k + 5h^2 + 5h + 1 \in \mathbb{Z}$، فيصبح $a^2 + 5b^2 = 4M + 2$.",
                    r"هذا يعني $4 \nmid (a^2 + 5b^2)$ (الباقي $2 \neq 0$)، وهو **تناقض** مع الفرض $4 \mid (a^2 + 5b^2)$. إذن $a$ زوجي أو $b$ زوجي."
                ],
                "answerAr": r"$\therefore\; a$ is even or $b$ is even.",
                "checkAr": r"يمكن أيضاً كتابة التناقض بصيغة $4(h - M) = 2 \implies 4 \mid 2$، وكلتا الصيغتين مقبولتان وكاملتان."
            },
        ],
        "pitfallsAr": [
            r"نسيان فرض شرط $\gcd(a, b) = 1$ (في أبسط صورة) عند برهان لا نسبية $\sqrt{2}$ — بدونه لا ينشأ أي تناقض!",
            r"التسرّع في برهان $\sqrt{2}$ بالقفز من $a^2$ زوجي إلى $a$ زوجي دون ذكر السبب (بعكس النقيض: لو $a$ فردياً لكان $a^2$ فردياً).",
            r"خطأ شائع في نفي $p \to q$: فرض $\neg p \land \neg q$ بدلاً من $p \land \neg q$.",
            r"عدم التمييز بين $4 \mid (a^2 + 5b^2)$ والباقي: تأكد أن $4M + 2$ لا يقبل القسمة على $4$ لأن الباقي $2$ ليس مضاعفاً لـ $4$."
        ],
    },

    "S2.4": {
        "summaryAr": (
            r"تنبيه مهم حسب خطة 461 الرسمية (`Math 151-New Syllabus-461.pdf`): **القسم 1.8 (البرهان بالحالات والاستقصاء — S2.4) غير داخل في الاختبار النهائي**، ونُقدّمه هنا للاستكمال المرجعي وفهم بعض تمارين الاختبار النصفي الأول وشرائح الجامعة. "
            r"يُستخدم البرهان بالاستقصاء (Exhaustive Proof) عند فحص عدد صغير ومحدود من الحالات الفردية، "
            r"بينما يُستخدم البرهان بالحالات (Proof by Cases) بتقسيم المجال الكامل إلى حالات شاملة لا تترك أي عنصر خارجها — وأحياناً نستخدم عبارة WLOG (دون فقدان للعمومية) لاختصار الحالات المتماثلة."
        ),
        "summaryEn": (
            r"Note: Per Syllabus-461, Rosen Section 1.8 (S2.4) is excluded from the Final Exam and included here for completeness. "
            r"Covers exhaustive proofs over small finite domains and proof by cases (including WLOG symmetry arguments)."
        ),
        "terms": [
            {"ar": "البرهان بالاستقصاء", "en": "Exhaustive Proof", "symbol": r"n \in \{1, 2, 3, 4\}"},
            {"ar": "البرهان بالحالات", "en": "Proof by Cases", "symbol": r"(p_1 \lor \cdots \lor p_n) \to q"},
            {"ar": "دون فقدان للعمومية", "en": "Without Loss of Generality", "symbol": r"\text{WLOG}"},
            {"ar": "القيمة المطلقة", "en": "Absolute Value", "symbol": r"|x|"},
        ],
        "definitions": [
            {
                "kind": "theorem",
                "titleAr": "القاعدة المنطقية للبرهان بالحالات والاستقصاء",
                "titleEn": "Rule of Inference for Proof by Cases (Rosen 1.8)",
                "bodyAr": (
                    r"لإثبات $(p_1 \lor p_2 \lor \cdots \lor p_n) \to q$، يكفي إثبات كل حالة منفردة $p_i \to q$. "
                    r"ويكون **البرهان بالاستقصاء** حالة خاصة عندما تكون كل $p_i$ تفحص مثالاً رقمياً واحداً محدداً."
                ),
                "tex": r"[(p_1 \lor p_2 \lor \cdots \lor p_n) \to q] \equiv [(p_1 \to q) \land (p_2 \to q) \land \cdots \land (p_n \to q)]",
                "noteAr": r"تنبيه منهجي حسب `Math 151-New Syllabus-461.pdf`: **القسم 1.8 (S2.4) محذوف / غير داخل في الاختبار النهائي**، ويُبقى هنا للمرجعية الكاملة فقط!"
            },
            {
                "kind": "definition",
                "titleAr": "شرط شمول الحالات ومبدأ WLOG",
                "titleEn": "Exhaustiveness & Without Loss of Generality (WLOG)",
                "bodyAr": (
                    r"يجب أن تغطي الحالات **جميع** الاحتمالات الممكنة بلا ثغرة (مثلاً للأعداد الصحيحة: $n = 0$ أو $n \ge 1$ أو $n \le -1$، أو زوجي/فردي). "
                    r"ونستخدم WLOG عندما تكون حالتان متماثلتين تماماً بحيث يصح إثبات إحداهما مع الإشارة إلى تبديل دورَي المتغيرين للحالة الأخرى."
                ),
                "noteAr": r"لا تستخدم WLOG إلا إذا كان التماثل حقيقياً 100% بين المتغيرين في الفرض والنتيجة معاً!"
            },
        ],
        "playbookAr": [
            r"حدّد ما إذا كان عدد العناصر صغيراً ومحدوداً (فنستخدم Exhaustive Proof بفحص كل قيمة على حدة).",
            r"إذا كان المجال غير محدود، قسّمه إلى حالات طبيعية شاملة (مثل: صفر/موجب/سالب، أو زوجي/فردي، أو إشارات $x,y$).",
            r"أثبت أن النتيجة $q$ تتحقق في **كل** حالة من الحالات بشكل مستقل.",
            r"تحقّق في النهاية: هل هناك أي قيمة لم تدخل في إحدى الحالات؟ (مثل نسيان $n=0$!)."
        ],
        "workedExamples": [
            {
                "titleAr": "برهان بالاستقصاء: (n+1)³ ≥ 3ⁿ للقيم 1 ≤ n ≤ 4",
                "sourceTag": "شرائح الجامعة (Ex.2.1 — مرجع القسم 1.8)",
                "problem": r"Prove by exhaustion that $(n + 1)^3 \ge 3^n$ if $n$ is a positive integer with $n \le 4$.",
                "ideaAr": (
                    r"بما أن $n$ عدد صحيح موجب $\le 4$، فهناك 4 قيم فقط ($1, 2, 3, 4$). نفحص كل قيمة حسابياً بشكل صريح."
                ),
                "stepsAr": [
                    r"Case $n = 1$: $(1 + 1)^3 = 2^3 = 8$ و $3^1 = 3$. وبما أن $8 \ge 3$ فالمتباينة صائبة.",
                    r"Case $n = 2$: $(2 + 1)^3 = 3^3 = 27$ و $3^2 = 9$. وبما أن $27 \ge 9$ فالمتباينة صائبة.",
                    r"Case $n = 3$: $(3 + 1)^3 = 4^3 = 64$ و $3^3 = 27$. وبما أن $64 \ge 27$ فالمتباينة صائبة.",
                    r"Case $n = 4$: $(4 + 1)^3 = 5^3 = 125$ و $3^4 = 81$. وبما أن $125 \ge 81$ فالمتباينة صائبة.",
                    r"بما أن المتباينة تحققت في جميع الحالات الأربع الممكنة، انتهى البرهان بالاستقصاء."
                ],
                "answerAr": r"$\therefore\; (n+1)^3 \ge 3^n$ for all $n \in \{1, 2, 3, 4\}$.",
                "checkAr": r"لاحظ لماذا توقف السؤال عند $n = 4$: عند $n = 5$ نجد $(5+1)^3 = 216 < 243 = 3^5$!"
            },
            {
                "titleAr": "برهان بالحالات: n² ≥ n لجميع الأعداد الصحيحة",
                "sourceTag": "شرائح الجامعة (Ex.2.3 — مرجع القسم 1.8)",
                "problem": r"Prove that if $n$ is an integer, then $n^2 \ge n$.",
                "ideaAr": (
                    r"الضرب في عدد موجب يحفظ اتجاه المتباينة بينما السالب يعكسها! لذا التقسيم الطبيعي لـ $\mathbb{Z}$ هو ثلاث حالات: $n = 0$، $n \ge 1$، $n \le -1$."
                ),
                "stepsAr": [
                    r"Case (i) $n = 0$: نحصل على $0^2 = 0 \ge 0$، إذن المتباينة صائبة.",
                    r"Case (ii) $n \ge 1$: نضرب طرفي المتباينة $n \ge 1$ في العدد الموجب $n$، فنحصل على $n \cdot n \ge n \cdot 1 \implies n^2 \ge n$.",
                    r"Case (iii) $n \le -1$: نعلم أن $n^2 \ge 0$ لكل عدد صحيح، وبما أن $n < 0 \le n^2$ فإن $n^2 \ge n$.",
                    r"الحالات الثلاث تغطي كل $\mathbb{Z}$ (لا يوجد عدد صحيح خارجها)، إذن النتيجة صائبة لجميع $n \in \mathbb{Z}$."
                ],
                "answerAr": r"$\therefore\; n^2 \ge n$ for every integer $n$."
            },
            {
                "titleAr": "عكس النقيض + WLOG + حالات (مثال تركيبي)",
                "sourceTag": "شرائح الجامعة (Ex.2.5 — مرجع القسم 1.8)",
                "problem": r"Show that if $x$ and $y$ are integers and both $xy$ and $x + y$ are even, then both $x$ and $y$ are even.",
                "ideaAr": (
                    r"نأخذ عكس النقيض: ليس كلاهما زوجياً $\implies$ أحدهما على الأقل فردي. "
                    r"لتماثل $x$ و $y$ في المعادلتين $xy$ و $x+y$، نفترض WLOG أن $x$ فردي، ثم ندرس حالتَي $y$ (زوجي أو فردي)."
                ),
                "stepsAr": [
                    r"Assume $\neg q$: $x$ و $y$ ليسا كليهما زوجيين، أي $x$ فردي أو $y$ فردي.",
                    r"Without loss of generality (WLOG), assume $x$ is odd. إذن $x = 2m + 1$ حيث $m \in \mathbb{Z}$.",
                    r"الهدف ($\neg p$): إثبات أن $x + y$ فردي **أو** $xy$ فردي.",
                    r"Case (i) $y$ is even: $y = 2n$ ($n\in\mathbb{Z}$) $\implies x + y = (2m+1) + 2n = 2(m+n)+1$ عدد فردي.",
                    r"Case (ii) $y$ is odd: $y = 2n+1$ ($n\in\mathbb{Z}$) $\implies xy = (2m+1)(2n+1) = 2(2mn+m+n)+1$ عدد فردي.",
                    r"في كلتا الحالتين يتحقق $\neg p$ (أحدهما على الأقل فردي)، وبما أن تبديل $x$ و $y$ يعطي نفس البرهان، فقد اكتمل الإثبات بعكس النقيض."
                ],
                "answerAr": r"$\therefore$ Both $x$ and $y$ are even."
            },
        ],
        "pitfallsAr": [
            r"التذكير الأول: **القسم 1.8 (S2.4) غير داخل في النهائي** حسب `Math 151-New Syllabus-461.pdf` — لا تضيّع فيه وقت المراجعة النهائية على حساب الاستقراء!",
            r"نسيان حالة فاصلة مثل $n = 0$ عند تقسيم الأعداد إلى موجب وسالب.",
            r"استخدام WLOG في عبارات غير متماثلة (مثل $x - y$ أو $x^2 + y$ حيث يختلف أثر تبديل $x$ و $y$)."
        ],
    },

    "S2.5": {
        "summaryAr": (
            r"الاستقراء الرياضي (المبدأ الأول — 1st Principle of Mathematical Induction) هو أحد أثبت أسئلة الاختبار النهائي في 151 ريض (غالباً 4 درجات كاملة!). "
            r"فكرته تشبه صعود سلّم لا نهائي: (1) خطوة الأساس (**Basis Step**): نُثبت أننا نستطيع الوصول لأول درجة $P(b)$ (عادةً $b=1$ أو $b=0$ أو أول قيمة في المتباينة مثل $b=3$)؛ "
            r"(2) الخطوة الاستقرائية (**Inductive Step**): نفرض أننا وصلنا للدرجة $k$ (فرض الاستقراء **IH (*)**) ونثبت هدفنا (**Our Goal:**) بالوصول للدرجة $k+1$."
        ),
        "summaryEn": (
            r"Prove $\forall n \ge b,\, P(n)$ using the First Principle of Mathematical Induction: "
            r"verify the Basis Step $P(b)$, assume the Inductive Hypothesis $P(k)$ (*), and prove Our Goal $P(k+1)$—covering sums from $n=1$, geometric sums from $n=0$, divisibility, and inequalities."
        ),
        "terms": [
            {"ar": "المسند الاستقرائي", "en": "Inductive Statement", "symbol": r"P(n)"},
            {"ar": "خطوة الأساس", "en": "Basis Step", "symbol": r"P(b)"},
            {"ar": "فرض الاستقراء", "en": "Inductive Hypothesis (IH)", "symbol": r"P(k)"},
            {"ar": "الخطوة الاستقرائية", "en": "Inductive Step", "symbol": r"P(k) \to P(k+1)"},
        ],
        "definitions": [
            {
                "kind": "theorem",
                "titleAr": "مبدأ الاستقراء الرياضي (المبدأ الأول)",
                "titleEn": "First Principle of Mathematical Induction (Rosen 5.1)",
                "bodyAr": (
                    r"لإثبات أن المسند $P(n)$ صائب لكل عدد صحيح $n \ge b$ (حيث $b = 1$ أو $0$ أو عدد بداية مثل $3$ أو $4$)، نُكمل خطوتين إلزاميتين:"
                ),
                "tex": r"\big(P(b) \land \forall k \ge b\,(P(k) \to P(k+1))\big) \to \forall n \ge b,\, P(n)",
                "noteAr": r"الأساس لا يكون دائماً $n = 1$! انتبه لنص السؤال: «nonnegative integers» $\implies P(0)$؛ «for all $n \ge 3$» $\implies P(3)$؛ «positive integers» $\implies P(1)$."
            },
            {
                "kind": "table",
                "titleAr": "خريطة الأنواع الأربعة المضمونة في اختبار الاستقراء",
                "titleEn": "The 4 Exam Archetypes of Mathematical Induction",
                "bodyAr": r"كل سؤال استقراء في 151 ريض ينتمي لأحد هذه الأنواع الأربعة — لكل نوع حركة افتتاحية ثابتة:",
                "table": {
                    "headers": ["النوع", "الشكل النموذجي", "الحركة الافتتاحية في خطوة $k+1$"],
                    "rows": [
                        ["1. مجموع من $n=1$", r"$1+2+\cdots+n = f(n)$", r"أضف الحد رقم $(k+1)$ إلى طرفَي $(*)$ ثم وحّد المقامات/اسحب عاملاً مشتركاً"],
                        ["2. مجموع هندسي من $n=0$", r"$1+r+\cdots+r^n = \dfrac{r^{n+1}-1}{r-1}$", r"ابدأ بـ $P(0)$، ثم أضف $r^{k+1}$ إلى طرفَي $(*)$ وبسّط الأسس"],
                        ["3. قابلية القسمة", r"$d \mid E(n)$", r"اكتب $E(k)=dc$، اعزل الحد الأُسّي إن وجد، وعوّض في $E(k+1)$ لإخراج $d(\dots)$"],
                        ["4. متباينة", r"$A(n) < B(n)$ لـ $n \ge b$", r"ابدأ من $A(k+1)$، أدخل فرض $(*)$ ثم استعمل متباينة مساعدة شرطها $k \ge b$"],
                    ],
                },
            },
        ],
        "playbookAr": [
            r"**1. صياغة $P(n)$:** اكتب $P(n)$: «العبارة الكاملة» بوضوح.",
            r"**2. Basis Step:** عوّض بأول قيمة $n = b$ المسموح بها في السؤال. في المجاميع احسب $\text{LHS}$ و $\text{RHS}$ منفصلين ثم قارنهما. في القسمة أثبت أن $d \mid E(b)$.",
            r"**3. Inductive Hypothesis `(*)`:** اكتب: Let $k \in \mathbb{Z},\; k \ge b$, and assume $P(k)$ is true: [اكتب صيغة $k$] `(*)`.",
            r"**4. `Our Goal:`:** اكتب بوضوح شكل $P(k+1)$ (بتبديل كل $n$ بـ $k+1$) لتعرف إلى أين تتجه.",
            r"**5. Proof of `P(k+1)`:** ابدأ بالطرف الأيسر لـ $P(k+1)$، طبّق الفرض `(*)` (وأشر إليه صراحةً)، بسّط حتى تطابق `Our Goal` تماماً، ثم اختم بـ «So by Mathematical Induction, $P(n)$ is true for all $n \ge b$»."
        ],
        "workedExamples": [
            {
                "titleAr": "النوع 1: مجموع متسلسلة من n = 1",
                "sourceTag": "شرائح د. مالك (3.2 Ex.1) + شرائح الجامعة (Ex.3.1)",
                "problem": r"Use mathematical induction to show that $1 + 2 + \cdots + n = \dfrac{n(n+1)}{2}$ for all integers $n \ge 1$.",
                "ideaAr": (
                    r"الحد رقم $(k+1)$ هو $(k+1)$. نضيفه لطرفَي فرض الاستقراء `(*)` ثم نوحّد المقام على $2$ ونسحب $(k+1)$ عاملاً مشتركاً."
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$1 + 2 + \cdots + n = \dfrac{n(n+1)}{2}$'.",
                    r"**Basis Step:** عند $n = 1$: $\text{LHS} = 1$، و $\text{RHS} = \dfrac{1(1+1)}{2} = 1$. بما أن $\text{LHS} = \text{RHS}$ فإن $P(1)$ صائبة.",
                    r"**Inductive Step:** ليكن $k \ge 1$، ونفرض صحة $P(k)$: $1 + 2 + \cdots + k = \dfrac{k(k+1)}{2}$ … `(*)`.",
                    r"**Our Goal:** إثبات $P(k+1)$: $1 + 2 + \cdots + k + (k+1) = \dfrac{(k+1)(k+2)}{2}$.",
                    r"نضيف $(k+1)$ إلى طرفَي `(*)` (أو نستبدل المجموع الأول من `(*)`): "
                    r"$1 + 2 + \cdots + k + (k+1) \stackrel{(*)}{=} \dfrac{k(k+1)}{2} + (k+1) = \dfrac{k(k+1) + 2(k+1)}{2} = \dfrac{(k+1)(k+2)}{2}$.",
                    r"تحققت `Our Goal`، إذن $P(k+1)$ صائبة. بالاستقراء الرياضي، $P(n)$ صائبة لكل $n \ge 1$."
                ],
                "answerAr": r"$\therefore\; 1 + 2 + \cdots + n = \dfrac{n(n+1)}{2}$ for all $n \ge 1$."
            },
            {
                "titleAr": "النوع 2: مجموع هندسي يبدأ من n = 0",
                "sourceTag": "شرائح د. مالك (3.2 Ex.7) + شرائح الجامعة (Ex.3.3)",
                "problem": r"Use mathematical induction to show that $1 + 2 + 2^2 + \cdots + 2^n = 2^{n+1} - 1$ for all nonnegative integers $n$ ($n \ge 0$).",
                "ideaAr": (
                    r"انتبه لكلمة **nonnegative integers**! أول قيمة هي $n = 0$ وليست $1$. وفي الخطوة الاستقرائية، تذكّر أن $2^{k+1} + 2^{k+1} = 2 \cdot 2^{k+1} = 2^{k+2}$."
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$1 + 2 + 2^2 + \cdots + 2^n = 2^{n+1} - 1$'.",
                    r"**Basis Step:** عند $n = 0$: $\text{LHS} = 2^0 = 1$، و $\text{RHS} = 2^{0+1} - 1 = 2 - 1 = 1$. إذن $P(0)$ صائبة.",
                    r"**Inductive Step:** ليكن $k \ge 0$، ونفرض صحة $P(k)$: $1 + 2 + 2^2 + \cdots + 2^k = 2^{k+1} - 1$ … `(*)`.",
                    r"**Our Goal:** إثبات $P(k+1)$: $1 + 2 + 2^2 + \cdots + 2^k + 2^{k+1} = 2^{(k+1)+1} - 1 = 2^{k+2} - 1$.",
                    r"نضيف الحد رقم $(k+1)$ وهو $2^{k+1}$ إلى طرفَي `(*)`: "
                    r"$1 + 2 + \cdots + 2^k + 2^{k+1} \stackrel{(*)}{=} (2^{k+1} - 1) + 2^{k+1} = 2 \cdot 2^{k+1} - 1 = 2^{k+2} - 1$.",
                    r"إذن $P(k+1)$ صائبة، وبالاستقراء الرياضي $P(n)$ صائبة لجميع $n \ge 0$."
                ],
                "answerAr": r"$\therefore\; 1 + 2 + 2^2 + \cdots + 2^n = 2^{n+1} - 1$ for all $n \ge 0$."
            },
            {
                "titleAr": "النوع 3: قابلية القسمة — 3 | (n³ − n)",
                "sourceTag": "شرائح د. مالك (3.2 Ex.43) / Rosen 5.1",
                "problem": r"Use mathematical induction to prove that $3 \mid (n^3 - n)$ for every positive integer $n \ge 1$.",
                "ideaAr": (
                    r"لا نترك علامة القسمة $\mid$ كما هي! نترجم $P(k)$ إلى معادلة $k^3 - k = 3c$، ثم نفك $(k+1)^3 - (k+1)$ ونعيد تجميع $k^3 - k$ بجانب بعضه لنعوّضه بـ $3c$."
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$3 \mid (n^3 - n)$'.",
                    r"**Basis Step:** عند $n = 1$: $1^3 - 1 = 0 = 3(0)$ وبما أن $0 \in \mathbb{Z}$ فإن $3 \mid 0$. إذن $P(1)$ صائبة.",
                    r"**Inductive Step:** ليكن $k \ge 1$، ونفرض $P(k)$ صائبة، أي $3 \mid (k^3 - k) \implies k^3 - k = 3c$ لعدد $c \in \mathbb{Z}$ … `(*)`.",
                    r"**Our Goal:** إثبات أن $3 \mid [(k+1)^3 - (k+1)]$, أي $(k+1)^3 - (k+1) = 3h$ لعدد صحيح $h$.",
                    r"نفك التعبير: $(k+1)^3 - (k+1) = (k^3 + 3k^2 + 3k + 1) - k - 1 = (k^3 - k) + 3k^2 + 3k$.",
                    r"بالتعويض من `(*)`: $= 3c + 3k^2 + 3k = 3(c + k^2 + k) = 3h$ حيث $h = c + k^2 + k \in \mathbb{Z}$.",
                    r"إذن $3 \mid [(k+1)^3 - (k+1)]$، فـ $P(k+1)$ صائبة. بالاستقراء الرياضي، $3 \mid (n^3 - n)$ لكل $n \ge 1$."
                ],
                "answerAr": r"$\therefore\; 3 \mid (n^3 - n)$ for all $n \ge 1$."
            },
            {
                "titleAr": "النوع 4: متباينة تبدأ من n = 3",
                "sourceTag": "منهج 461 (Rosen 5.1 Ex.6)",
                "problem": r"Use mathematical induction to prove that $2n + 1 < 2^n$ for every integer $n \ge 3$.",
                "ideaAr": (
                    r"هذه المتباينة خاطئة عند $n=1$ ($3 \not< 2$) و $n=2$ ($5 \not< 4$)، وتبدأ بالتحقق عند $n = 3$! "
                    r"في الخطوة الاستقرائية نبدأ من $2(k+1)+1 = (2k+1)+2$ ونستخدم فرض `(*)` ثم نستبدل $2$ بـ $2^k$ لأن $2 < 2^k$ لكل $k \ge 3$."
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$2n + 1 < 2^n$'.",
                    r"**Basis Step:** عند $n = 3$: $\text{LHS} = 2(3) + 1 = 7$، و $\text{RHS} = 2^3 = 8$. بما أن $7 < 8$ فإن $P(3)$ صائبة.",
                    r"**Inductive Step:** ليكن $k \ge 3$، ونفرض $P(k)$ صائبة: $2k + 1 < 2^k$ … `(*)`.",
                    r"**Our Goal:** إثبات $P(k+1)$: $2(k+1) + 1 < 2^{k+1}$ (أي $2k + 3 < 2^{k+1}$).",
                    r"نبدأ بالطرف الأيسر: $2(k+1) + 1 = (2k + 1) + 2$.",
                    r"بتطبيق فرض الاستقراء `(*)` نحصل على: $(2k + 1) + 2 < 2^k + 2$.",
                    r"وبما أن $k \ge 3$ فإن $2^k \ge 8 > 2$، إذن: $2^k + 2 < 2^k + 2^k = 2 \cdot 2^k = 2^{k+1}$.",
                    r"بالجمع: $2(k+1) + 1 < 2^{k+1}$، إذن $P(k+1)$ صائبة. بالاستقراء الرياضي، $P(n)$ صائبة لكل $n \ge 3$."
                ],
                "answerAr": r"$\therefore\; 2n + 1 < 2^n$ for all integers $n \ge 3$.",
                "checkAr": r"جرّب بنفس الطريقة مثال د. مالك Ex.25: $n < 2^n$ لكل $n \ge 1$ ($k+1 < 2^k+1 \le 2^k+2^k = 2^{k+1}$)."
            },
        ],
        "pitfallsAr": [
            r"البدء دائماً بـ $P(1)$ حتى لو قال السؤال «nonnegative integers» ($n \ge 0$) أو «for all $n \ge 3$»!",
            r"كتابة «Assume $P(n)$ is true for all $n$» — هذا استدلال دائري خاطئ؛ يجب فرض $P(k)$ لعدد $k$ كيفي محدّد فقط!",
            r"البدء في خطوة المساواة من علامة $=$ بين طرفَي `Our Goal` معاً ثم التبسيط (الطريقة السليمة: ابدأ بـ LHS وحوّله إلى RHS).",
            r"نسيان تبرير الخطوة الحاسمة في المتباينات (مثل ذكر سبب $2 < 2^k$ لأن $k \ge 3$، أو في القسمة ذكر $h \in \mathbb{Z}$)."
        ],
    },

    "S2.6": {
        "summaryAr": (
            r"الاستقراء القوي (Strong Induction — المبدأ الثاني، القسم 5.2) أُضيف بشكل صريح ومهم في **منهج 461 الرسمي (`Math 151-New Syllabus-461.pdf`)** مع ثلاثة أسئلة نصية على المتتابعات المعرّفة تكرارياً! "
            r"الفرق الجوهري: بدلاً من افتراض صحة $P(k)$ وحدها لإثبات $P(k+1)$، نفترض صحة **جميع** الحالات السابقة $P(b), P(b+1), \dots, P(k)$ معاً. "
            r"وعندما يعتمد الحد $a_{k+1}$ على **حدّين سابقين** ($a_k$ و $a_{k-1}$ مثل فيبوناتشي)، يجب أن نتحقق من **حالتي أساس** ($P(b)$ و $P(b+1)$)!"
        ),
        "summaryEn": (
            r"Strong Induction (2nd Principle, Rosen 5.2 — NEW in Syllabus-461) assumes all prior cases $P(b) \land \cdots \land P(k)$ to prove $P(k+1)$. "
            r"Includes all 3 official Syllabus-461 recurrence questions (Q1–Q3) plus Rosen 5.2 Ex.2 (prime factorization)."
        ),
        "terms": [
            {"ar": "الاستقراء القوي (المبدأ الثاني)", "en": "Strong Induction", "symbol": r"[P(b)\land\cdots\land P(k)] \to P(k+1)"},
            {"ar": "حالات الأساس المتعددة", "en": "Multiple Base Cases", "symbol": r"P(b),\; P(b+1),\;\dots,\;P(b+j)"},
            {"ar": "متتابعة فيبوناتشي", "en": "Fibonacci Sequence", "symbol": r"a_n = a_{n-1} + a_{n-2}"},
            {"ar": "النسبة الذهبية", "en": "Golden Ratio", "symbol": r"\varphi = \frac{1+\sqrt{5}}{2}"},
            {"ar": "التحليل إلى أوليات", "en": "Product of Primes", "symbol": r"k+1 = ab,\; 2 \le a \le b \le k"},
        ],
        "definitions": [
            {
                "kind": "theorem",
                "titleAr": "مبدأ الاستقراء القوي (الصيغة العامة — KSU Slides p.56)",
                "titleEn": "Strong Induction (General Form, Rosen 5.2)",
                "bodyAr": (
                    r"ليكن $b$ عدداً صحيحاً ثابتاً و $j$ عدداً صحيحاً غير سالب. لإثبات أن $P(n)$ صائبة لكل $n \ge b$:"
                ),
                "tex": r"\big(P(b) \land P(b+1) \land \cdots \land P(b+j)\big) \;\land\; \forall k \ge b+j\;\big([P(b) \land \cdots \land P(k)] \to P(k+1)\big) \;\implies\; \forall n \ge b,\, P(n)",
                "noteAr": r"إذا استخدمت علاقة التكرار حدّين سابقين ($a_k$ و $a_{k-1}$) فخذ $j = 1$ أي حالتَي أساس: $P(b)$ و $P(b+1)$، وتبدأ الخطوة الاستقرائية من $k \ge b + 1$!"
            },
            {
                "kind": "table",
                "titleAr": "مقارنة حاسمة: المبدأ الأول مقابل الاستقراء القوي (المبدأ الثاني)",
                "titleEn": "1st Principle vs. 2nd Principle (Strong Induction)",
                "bodyAr": r"تعرّف فوراً متى يفرض عليك السؤال استخدام الاستقراء القوي وحالتَي أساس:",
                "table": {
                    "headers": ["وجه المقارنة", "الاستقراء العادي (5.1)", "الاستقراء القوي (5.2)"],
                    "rows": [
                        ["فرض الاستقراء (IH)", r"$P(k)$ **وحدها**", r"**كل** القيم: $P(b), P(b+1), \dots, P(k)$"],
                        ["عدد حالات الأساس", "حالة واحدة غالباً: $P(b)$", r"حالة واحدة (تحليل الأوليات) أو **حالتان** $P(b), P(b+1)$ (تكرار برتبة 2)"],
                        ["متى يكون ضرورياً؟", r"المجاميع، القسمة على $n$، المتباينات البسيطة", r"المتتابعات مثل $a_n = c_1 a_{n-1} + c_2 a_{n-2}$، والتعميل $k+1 = ab$"],
                        ["الشرط عند أول خطوة $k$", r"$k \ge b$", r"إذا احتاج $P(k+1)$ إلى $P(k-1)$ فابدأ بـ $k \ge b+1$ ليبقى $k-1 \ge b$!"],
                    ],
                },
                "noteAr": r"لماذا لا تكفي حالة أساس واحدة في متتابعة فيبوناتشي؟ لأنك لإثبات $P(3)$ تحتاج $a_3 = a_2 + a_1$، فتحتاج $P(2)$ و $P(1)$ معاً في الأساس!"
            },
        ],
        "playbookAr": [
            r"**1. تحديد عدد حالات الأساس:** انظر إلى أبعد حد سابق في العلاقة التكرارية. إن كان $a_{k+1}$ يعتمد على $a_k$ و $a_{k-1}$ فأنت تحتاج **حالتَي أساس** ($P(b)$ و $P(b+1)$) وتثبت كليهما!",
            r"**2. صياغة فرض الاستقراء القوي:** Let $k \ge b + j$, and assume $P(m)$ holds for **all** integers $b \le m \le k$ `(*)`.",
            r"**3. إثبات $P(k+1)$:** عوّض علاقة التكرار (أو حلّل $k+1 = ab$ في حالة الأعداد الأولية)، ثم طبّق الفرض `(*)` على كل حد سابق بعد التأكد أنه يقع داخل النطاق $[b, k]$.",
            r"**4. الحيلة الجبرية للمتباينات الأسية:** اسحب الأس الأصغر $r^{k-1}$ عاملاً مشتركاً، ثم قارن العدد المتبقي بـ $r^2$ (مثل: في Q1 قارن $6$ مع $(5/2)^2 = 25/4$، وفي Q2 استخدم المتطابقة $\varphi + 1 = \varphi^2$!)."
        ],
        "workedExamples": [
            {
                "titleAr": "منهج 461 — Q.1: متباينة أُسّية لمتتابعة تكرارية",
                "sourceTag": "منهج 461 الرسمي (Math 151-New Syllabus-461, Q.1)",
                "problem": r"Let $\{a_n\}$ be defined inductively as $a_1 = 1$, $a_2 = 2$, and $a_{n+1} = 2a_n + a_{n-1}$ for all $n \ge 2$. Prove that $a_n \le \left(\dfrac{5}{2}\right)^n$ for all $n \ge 2$.",
                "ideaAr": (
                    r"بما أن $a_{k+1}$ يحتاج $a_k$ و $a_{k-1}$، نتحقق من **حالتَي الأساس** $P(1)$ و $P(2)$ (فحص $P(1)$ ضروري حتى نستخدمه عند $k=2$ لإثبات $P(3)$!). "
                    r"وفي الخطوة الاستقرائية نسحب $\left(\frac{5}{2}\right)^{k-1}$ عاملاً مشتركاً فنحصل على المعامل $6$ وهو أصغر من $\left(\frac{5}{2}\right)^2 = \frac{25}{4} = 6.25$!"
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$a_n \le \left(\dfrac{5}{2}\right)^n$'.",
                    r"**Basis Step (حالتان!):** "
                    r"$P(1)$: $a_1 = 1 \le \dfrac{5}{2} = 2.5$ (صائبة). "
                    r"$P(2)$: $a_2 = 2 \le \left(\dfrac{5}{2}\right)^2 = \dfrac{25}{4} = 6.25$ (صائبة).",
                    r"**Inductive Hypothesis `(*)`:** ليكن $k \ge 2$، ونفرض صحة $P(j)$ لجميع $1 \le j \le k$، أي $a_j \le \left(\dfrac{5}{2}\right)^j$ لجميع $1 \le j \le k$.",
                    r"**Our Goal:** إثبات $P(k+1)$: $a_{k+1} \le \left(\dfrac{5}{2}\right)^{k+1}$.",
                    r"من علاقة التكرار (وبما أن $k \ge 2$ فإن $k-1 \ge 1$ و $k \ge 1$ فيصح تطبيق `(*)` عليهما): "
                    r"$a_{k+1} = 2a_k + a_{k-1} \stackrel{(*)}{\le} 2\left(\dfrac{5}{2}\right)^k + \left(\dfrac{5}{2}\right)^{k-1}$.",
                    r"نسحب العامل المشترك $\left(\dfrac{5}{2}\right)^{k-1}$: "
                    r"$= \left(\dfrac{5}{2}\right)^{k-1} \left(2 \cdot \dfrac{5}{2} + 1\right) = \left(\dfrac{5}{2}\right)^{k-1}(5 + 1) = 6\left(\dfrac{5}{2}\right)^{k-1}$.",
                    r"وبما أن $6 = \dfrac{24}{4} < \dfrac{25}{4} = \left(\dfrac{5}{2}\right)^2$ فإن: "
                    r"$a_{k+1} \le \left(\dfrac{5}{2}\right)^2 \left(\dfrac{5}{2}\right)^{k-1} = \left(\dfrac{5}{2}\right)^{k+1}$."
                ],
                "answerAr": r"$\therefore\; P(n)$ is true for all $n \ge 1$, and in particular $a_n \le \left(\dfrac{5}{2}\right)^n$ for all $n \ge 2$.",
                "checkAr": r"تحقّق عند $n=3$: $a_3 = 2(2)+1 = 5$، بينما $(5/2)^3 = 125/8 = 15.625$. فعلاً $5 \le 15.625$!"
            },
            {
                "titleAr": "منهج 461 — Q.2: الحد الأعلى لمتتابعة فيبوناتشي",
                "sourceTag": "منهج 461 الرسمي (Math 151-New Syllabus-461, Q.2)",
                "problem": r"Let $\{a_n\}$ be the Fibonacci sequence defined by $a_1 = 1$, $a_2 = 1$, and $a_n = a_{n-1} + a_{n-2}$ for all $n \ge 3$. Prove that $a_n \le \left(\dfrac{1+\sqrt{5}}{2}\right)^n$ for all $n \ge 1$.",
                "ideaAr": (
                    r"سمِّ النسبة الذهبية $\varphi = \dfrac{1+\sqrt{5}}{2}$ لتختصر الكتابة! "
                    r"احسب $\varphi^2$ قبل البدء: ستجد مفاجأة ذهبية رائعة وهي $\varphi^2 = \varphi + 1$! هذه المتطابقة تُنهي البرهان في سطر واحد."
                ),
                "stepsAr": [
                    r"نضع $\varphi = \dfrac{1+\sqrt{5}}{2}$. نُلاحظ متطابقة أساسية: $\varphi^2 = \dfrac{1 + 2\sqrt{5} + 5}{4} = \dfrac{6 + 2\sqrt{5}}{4} = \dfrac{3 + \sqrt{5}}{2} = \dfrac{1+\sqrt{5}}{2} + 1 = \varphi + 1$.",
                    r"Let $P(n)$: '$a_n \le \varphi^n$'.",
                    r"**Basis Step (حالتان!):** "
                    r"$P(1)$: $a_1 = 1 \le \dfrac{1+\sqrt{5}}{2} = \varphi$ (صائبة لأن $\sqrt{5} > 1 \implies \varphi > 1$). "
                    r"$P(2)$: $a_2 = 1 \le \varphi^2 = \dfrac{3+\sqrt{5}}{2}$ (صائبة لأن $\varphi > 1 \implies \varphi^2 > 1$).",
                    r"**Inductive Hypothesis `(*)`:** ليكن $k \ge 2$، ونفرض $a_j \le \varphi^j$ لجميع $1 \le j \le k$.",
                    r"**Our Goal:** إثبات $P(k+1)$: $a_{k+1} \le \varphi^{k+1}$.",
                    r"بما أن $k + 1 \ge 3$ فإن علاقة التكرار تنطبق، وبما أن $1 \le k - 1 < k$ نطبّق `(*)` على $a_k$ و $a_{k-1}$: "
                    r"$a_{k+1} = a_k + a_{k-1} \stackrel{(*)}{\le} \varphi^k + \varphi^{k-1} = \varphi^{k-1}(\varphi + 1) = \varphi^{k-1} \cdot \varphi^2 = \varphi^{k+1}$."
                ],
                "answerAr": r"$\therefore\; a_n \le \left(\dfrac{1+\sqrt{5}}{2}\right)^n$ for all integers $n \ge 1$.",
                "checkAr": r"معلومة جميلة: نفس المتطابقة $\varphi^2 = \varphi + 1$ تعني أن جذر المعادلة $x^2 - x - 1 = 0$ هو النسبة الذهبية!"
            },
            {
                "titleAr": "منهج 461 — Q.3: إثبات فردية جميع حدود متتابعة تكرارية",
                "sourceTag": "منهج 461 الرسمي (Q.3) + شرائح الجامعة (Ex.3.5 p.56)",
                "problem": r"Let $\{a_n\}$ be defined inductively as $a_0 = 1$, $a_1 = 1$, and $a_n = 2a_{n-1} + a_{n-2}$ for all $n \ge 2$. Prove that $a_n$ is odd for all $n \ge 0$.",
                "ideaAr": (
                    r"انظر إلى علاقة التكرار: $2a_{k}$ زوجي دائماً (لأنه مضروب في $2$ بغض النظر عن شفعية $a_k$!)، بينما $a_{k-1}$ فردي بالفرض القوي! إذن زوجي + فردي = فردي."
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$a_n$ is an odd integer'.",
                    r"**Basis Step (حالتان!):** "
                    r"$P(0)$: $a_0 = 1$ (عدد فردي، صائبة). "
                    r"$P(1)$: $a_1 = 1$ (عدد فردي، صائبة).",
                    r"**Inductive Hypothesis `(*)`:** ليكن $k \ge 1$، ونفرض أن $a_j$ عدد فردي لجميع الأعداد الصحيحة $0 \le j \le k$.",
                    r"**Our Goal:** إثبات $P(k+1)$: $a_{k+1}$ عدد فردي.",
                    r"بما أن $k + 1 \ge 2$ نستخدم علاقة التكرار: $a_{k+1} = 2a_k + a_{k-1}$.",
                    r"بما أن $0 \le k - 1 \le k$، فإن الفرض القوي `(*)` يعطينا أن $a_{k-1}$ فردي، أي $a_{k-1} = 2m + 1$ حيث $m \in \mathbb{Z}$.",
                    r"نعوّض: $a_{k+1} = 2a_k + (2m + 1) = 2(a_k + m) + 1$. وبما أن $a_k, m \in \mathbb{Z}$ فإن $a_k + m \in \mathbb{Z}$, إذن $a_{k+1}$ عدد فردي."
                ],
                "answerAr": r"$\therefore\; a_n$ is odd for all integers $n \ge 0$.",
                "checkAr": r"أول حدود المتتابعة: $a_0=1,\; a_1=1,\; a_2=3,\; a_3=7,\; a_4=17,\; a_5=41$ — كلها فردية!"
            },
            {
                "titleAr": "Rosen 5.2 Ex.2: كل عدد صحيح n ≥ 2 يُكتب كحاصل ضرب أعداد أولية",
                "sourceTag": "منهج 461 (Rosen 5.2 Ex.2) + شرائح الجامعة (Ex.3.4)",
                "problem": r"Show that if $n$ is an integer greater than $1$, then $n$ can be written as the product of primes.",
                "ideaAr": (
                    r"هنا نحتاج الاستقراء القوي رغم وجود **حالة أساس واحدة فقط** ($P(2)$)! لأن العدد المركّب $k+1 = ab$ ينقسم إلى عاملين $a, b$ قد لا يساويان $k$ أبداً، بل يقعان في أي مكان داخل $[2, k]$!"
                ),
                "stepsAr": [
                    r"Let $P(n)$: '$n$ can be written as the product of primes' (either a single prime itself, or a product of two or more primes).",
                    r"**Basis Step:** عند $n = 2$: العدد $2$ أولي، فيُكتب كحاصل ضرب عدد أولي واحد هو نفسه. إذن $P(2)$ صائبة.",
                    r"**Inductive Hypothesis `(*)`:** ليكن $k \ge 2$، ونفرض أن $P(j)$ صائبة **لجميع** الأعداد الصحيحة $j$ بحيث $2 \le j \le k$.",
                    r"**Our Goal:** إثبات $P(k+1)$: يمكن كتابة $k+1$ كحاصل ضرب أعداد أولية.",
                    r"نناقش حالتين لـ $k+1$:",
                    r"• **Case 1:** إذا كان $k+1$ عدداً أولياً، فهو حاصل ضرب عدد أولي واحد (نفسه)، إذن $P(k+1)$ صائبة فوراً.",
                    r"• **Case 2:** إذا كان $k+1$ عدداً مركّباً (composite)، فإنه يُكتب $k+1 = ab$ لعددين صحيحين $a, b$ بحيث $2 \le a \le b < k+1$ (أي $2 \le a \le k$ و $2 \le b \le k$).",
                    r"بفرض الاستقراء القوي `(*)`، كل من $a$ و $b$ يُكتب كحاصل ضرب أعداد أولية. إذن $k+1 = ab$ يُكتب كحاصل ضرب تلك الأعداد الأولية جميعاً."
                ],
                "answerAr": r"$\therefore$ Every integer $n \ge 2$ can be written as the product of primes."
            },
        ],
        "pitfallsAr": [
            r"الاكتفاء بحالة أساس واحدة عند وجود $a_{n-2}$ في علاقة التكرار! (في Q1 و Q2 و Q3 لا بد من إثبات **حالتَي أساس**).",
            r"في Q1 (`461`): نسيان التحقق من $P(1)$ لأن السؤال يطلب «$n \ge 2$»! بدونه لا تستطيع تطبيق فرض الاستقراء على $a_1$ لإثبات $P(3)$.",
            r"تطبيق الفرض القوي `(*)` دون التأكد أن الفهرس $k-1$ (أو العوامل $a, b$) يقع فعلاً داخل الفترة المغطاة $[b, k]$.",
            r"في برهان الأعداد الأولية: نسيان الحالة الأولى ($k+1$ أولي نفسه) والقفز مباشرة إلى تحليله إلى $ab$!"
        ],
    },
}
