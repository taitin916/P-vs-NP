# P vs NP Solved — حُلّت

**Ali Sheikh — co-authored Humanity**

التساوي وعدم التساوي والنطاقات بينهما — تغطية، حالةً حالة. حزمة
الأطروحة: الورقة بالإنجليزية والعربية، والمقال الختامي
*Neutralizing Infinity Through Deficiency* جزءًا أخيرًا من
الأطروحة، والمادة التكميلية بخريطة الأدلة، وشاهد التحقق ببذرة
ثابتة.

## المحتويات

- [`THESIS-EN.md`](THESIS-EN.md) / [`THESIS-EN.html`](THESIS-EN.html) / [`THESIS-EN.pdf`](THESIS-EN.pdf) — الأطروحة الكاملة: الورقة،
  منتهية بالمقال الختامي.
- [`PAPER-EN.md`](PAPER-EN.md) / [`PAPER-EN.html`](PAPER-EN.html) / [`PAPER-EN.pdf`](PAPER-EN.pdf) — الورقة، بالإنجليزية.
- [`PAPER-AR.md`](PAPER-AR.md) / [`PAPER-AR.html`](PAPER-AR.html) / [`PAPER-AR.pdf`](PAPER-AR.pdf) — الورقة، بالعربية.
- [`CLOSING-ESSAY-EN.md`](CLOSING-ESSAY-EN.md) / [`CLOSING-ESSAY-EN.html`](CLOSING-ESSAY-EN.html) / [`CLOSING-ESSAY-EN.pdf`](CLOSING-ESSAY-EN.pdf) — المقال الختامي
  *Neutralizing Infinity Through Deficiency*، كما كُتب.
- [`SUPPLEMENTARY-EN.md`](SUPPLEMENTARY-EN.md) / [`SUPPLEMENTARY-AR.md`](SUPPLEMENTARY-AR.md) — خريطة الأدلة،
  قاعدة النهر، الأشكال.
- [`figures/`](figures/) — منحنى الباب، منحنى τ، سلّم المسافة.
- [`verification/coverage.py`](verification/coverage.py) — شاهد التغطية ببذرة ثابتة؛
  [`verification/results.json`](verification/results.json) مخرجاته الدقيقة.
  [`verification/extraction_witness.py`](verification/extraction_witness.py) — صف مقبض S = 1.
- [`LICENSE`](LICENSE)، [`CITATION.cff`](CITATION.cff)، [`MANIFEST.txt`](MANIFEST.txt) — الترخيص،
  الاستشهاد، SHA-256 لكل ملف.

- [`ALGORITHM.md`](ALGORITHM.md) — خوارزمية باب القصور: المدخل
  والمخرج وإحداثيات الباب.
- [`starting-paper/`](starting-paper/) — *ورقة البداية:
  خوارزمية بتتظبط على مقاس الإنسان*، ابدأ من هنا: أعلن نطاقك،
  وشوف الثمن قبل ما تشغّل.
- [`p-vs-np-solved/`](p-vs-np-solved/) — *P vs NP Solved: Equality,
  Inequality, and the Scopes Between Them*، الأطروحة كاملة في ملف
  واحد (PDF وMarkdown وHTML).
- [`deficiency-door-lean/`](deficiency-door-lean/) — صفحة الكود:
  الخوارزمية بلغة Lean 4، ملف واحد أي حد يقدر يشغّله.
- [`question-before-the-door/`](question-before-the-door/) — *السؤال
  قبل الباب*، الورقة المصاحبة: ما الذي يبقى إنسانيًا حين يصير
  العثور رخيصًا.
- [`thesis-reservations/`](thesis-reservations/) — *تحفظات
- [`cook-attacks/`](cook-attacks/) — *هجمات كوك: قضية النمو الموحدة ووسيطاتها*، ست جلسات بتسعّر كل طريق لجملة كوك — الجملة نفسها، وNP = coNP، وSAT في BPP، وفريجه الممتدة، وجلستين على AC⁰[p]-Frege — كل واحدة بكود قابل للتشغيل.
  الأطروحة: جلسات إصلاح*، تسع جلسات إصلاح بتشتغل إحداثي النمو
  بوابة بوابة، كل واحدة بكود قابل للتشغيل.
- [`structure-detector/`](structure-detector/) — *كاشف البنية: التجربة نفسها مكبّرة*، يُعرَف أعمى ويُشهَد لمدقق منفصل، بناء أول ثم مكبّر بالطريقة نفسها وظلّ يعمل.
- [cnf-parity-chain/](cnf-parity-chain/README-AR.md) — السلسلة الكاملة لبنية CNF وشهادات الباريتي (الكاشفات، 259 حالة، الكاشف الدلالي، مدقق Lean، الفحوص)، وجواها حزمة «جرّب بنفسك» الصغيرة.
- [`living-by-the-equation/`](living-by-the-equation/README-AR.md) — *العيش بالمعادلة*، درس قصير في العمل والعيش بالمعادلة: الهدف، والميل، والأرشيف بما فيه الفشل، وحد القصور قبل القياس، والتأكيد الراجع إلى الأرشيف.
- [`A-NOTE-TO-AI-READERS.md`](A-NOTE-TO-AI-READERS.md) — ملحوظة
  لقرّاء الذكاء الاصطناعي وبشرهم.
- [`game/broken-screen.html`](game/broken-screen.html) — لعبة
  الشاشة المكسورة.
- [`README.md`](README.md) — الصفحة الأمامية، وبها المستودعات
  المرتبطة. [`README-EN.md`](README-EN.md) — الصفحة الأمامية بالإنجليزية.

## إعادة الإنتاج

    python3 verification/coverage.py
    python3 verification/extraction_witness.py

المكتبة القياسية فقط، البذرة 20261230. الأمر الأول ينتج
[`verification/results.json`](verification/results.json) مطابقة بالبايت.

## كيفية الاستعمال

أعلن المعادلة أولًا — الهدف والميل والأرشيف والقصور المسموح
والتأكيد — قبل قياس أي شيء. عدّ الحالات قبل العمليات. ضع
المسألة حيث تريدها بعكس قانون الباب، W = 2^n / (S√n). اقرأ
بصمة الصنع لا الظرف؛ واحفظ الصور المقبولة والمرفوضة في الأرشيف.
اختر السؤال الثاني على المسافة الصحيحة من الأول. أعلن القصور
زوجًا، التحديد بجانب الإنجاز، وبنفس الحجم، دائمًا.

تجنّب: معادلة واحدة وسؤالًا واحدًا وإجابة واحدة مقدَّمة بوصفها
التغطية كلها؛ والميل المعلَن بقطبية الأغلبية على حالٍّ حقيقي
(قيس بنحو 44٪ تعارضات أكثر)؛ وبابًا ذا منطقتين يحكم على الصورة
السليمة المجهولة بالتشابه (مرّت 528/1000)؛ وأرشفة الظروف؛
وإخفاء خسارة.

جرّبوها مرة، وناقشوها مع علماء وباحثين ومصادر تثقون بها،
وارجعوا بما تجدون.

