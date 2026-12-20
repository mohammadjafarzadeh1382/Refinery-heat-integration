# وضعیت زنده پژوهش — ضرب‌الاجل آماده‌سازی مقاله
## اجرای کارهای باقی‌مانده و ممیزی یکپارچگی — 2026-12-20

### وضعیت بازآزمایی از محیط تمیز

- GitHub Actions run 50552249848، اعتبارسنجی مستقل PTA: **SUCCESS**؛ نصب وابستگی‌ها، کامپایل، آزمون‌های cross-implementation، گزارش اعتبارسنجی و دو گزارش benchmark و بارگذاری خروجی‌ها همگی موفق.
- GitHub Actions run 50552246499، آزمون جامع PTA: در آخرین polling همچنان **IN_PROGRESS** و بدون مرحله شکست‌خورده؛ Job اصلی تا اجرای **EXP-21G CDU above-pinch active-match objective diagnostic** پیش رفته است. Job مستقل SCIP در همین run: **SUCCESS**، شامل toy network تحلیلی، اجرای EXP-21L، کنترل classification و residualها و بارگذاری artifact. تا پایان run جامع، PASS نهایی گزارش نشود.
- شاخه فعال: feature/pta-engine-v0.1؛ HEAD بررسی‌شده: 9f79142aec919b1877b675bf06b9be87c909cbcd. PR #3 همچنان Draft/Open/Unmerged است.

### ممیزی یکپارچگی نسخه فعلی مقاله

- فایل اصلی: manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md؛ شمارش مجدد: **13,850 واژه با جداسازی whitespace**.
- چکیده: **233 واژه**؛ باید با سقف همایش/قالب رسمی تطبیق داده شود.
- ضمیمه: manuscript/SUPPLEMENTARY-MATERIAL-EXTENDED-PRIOR-ART-AND-DATASET-LINEAGE-v0.1.md؛ **6,576 واژه**.
- کتابخانه منابع: **44 کلید BibTeX، 44 ردیف CSV و 44 مرجع شماره‌گذاری‌شده**؛ برای هر 44 مرجع، تطبیق اولیه نام خانوادگی/سال در متن اصلی پیدا شد. این فقط آزمون حضور citation است و جایگزین کنترل معنایی جمله‌به‌منبع نیست.
- هر **7 فایل SVG** در manuscript/figures/ در متن اصلی ارجاع شده است؛ این بررسی وجود ارجاع را تأیید می‌کند، نه صحت بصری/مقیاس چاپ/رنگ خاکستری یا بازتولید کامل داده‌ای.
- فایل HTML موجود هنوز باید از نسخه جاری بازتولید شود؛ قالب رسمی همایش و حدود طول/قواعد ارسال از منبع رسمی قابل دسترسی در این بررسی تأیید نشد.

### موانع باقیمانده و مرز ادعا

1. تکمیل و بررسی artifactها و خروجی‌های run جامع PTA، به‌ویژه EXP-21G تا EXP-21K، EXP-21E، آزمون‌های schema و deterministic regeneration.
2. ممیزی معنایی ادعاهای عددی/روش‌شناختی در برابر صفحه/جدول منبع و ثبت دقیق locators؛ حضور 44 citation به‌تنهایی کافی نیست.
3. بازبینی بصری هفت SVG و بازتولید مستقل جدول‌ها/شکل‌ها از ورودی‌های commit‌شده.
4. بازتولید HTML مستقل و همگام با master و supplement.
5. تأیید نام/ترتیب نویسندگان و مجوز نهایی همه همکاران؛ این مورد نیازمند تأیید انسانی است.
6. قالب و سامانه رسمی همایش: سایت https://www.toilconf.ir/ در دسترسی فعلی قابل واکشی نبود؛ هیچ template یا تمدید مهلت تأییدنشده‌ای فرض نشود.
7. داده خام refinery Historian، تاریخچه تمیزکاری/نگهداری و اعتبارسنجی میدانی مستقل همچنان در اختیار پروژه نیست؛ مدل زمانی fouling و ادعای field validation وارد نتیجه‌گیری نشود.

**تصمیم:** دامنه مقاله همان ارزیابی بازتولیدپذیری و کیفیت شواهد داده‌های منتشرشده PTA باقی می‌ماند. هیچ نتیجه حل‌نشده MILP، مدل fouling زمان‌مند یا اعتبارسنجی صنعتی به‌عنوان نتیجه قطعی ارائه نشود.


## ممیزی محل دقیق منابع و همگام‌سازی کتابخانه — 2026-12-20

- کتابخانه منابع در شاخه فعال: **44 مدخل BibTeX، 44 ردیف CSV و 44 مرجع شماره‌گذاری‌شده**؛ نسخه فعلی مقاله 13,766 واژه/توکن با شمارش whitespace-separated شامل فهرست منابع است. یادداشت‌های قدیمی‌تر 42 منبع و 13,504 را فقط به‌عنوان snapshot تاریخی بخوانید.
- Shiraz 2016: جدول داده جریان‌ها در **Table I، صفحه چاپی 1270**؛ متن منبع تصریح می‌کند داده‌های دما و جریان از داده عملیاتی استخراج و duty هر جریان محاسبه شده است. این داده‌ها اندازه‌گیری مستقل duty نیستند.
- Zawiya CDU 2022: Table 1 در صفحه چاپی 6 و Table 2 در صفحه چاپی 13 کنترل شد. هر 9 مقدار Ts/Tt/CP با نسخه‌های 2024 و 2026 یکسان است؛ اما ΔH دو جریان سرد C-1/C-2 در نسخه 2022 با CP·|ΔT| ناسازگار است. Table 2 نیز total utility=34,340 kW می‌دهد، درحالی‌که QHmin+QCmin=34,714.3 kW است.
- Rashed et al. (2024): Table 1 صفحه چاپی 112؛ هر 9 ردیف و مقادیر Ts/Tt/CP/ΔH با Table 1 مقاله Ali et al. (2026)، صفحات 157–158، یکسان‌اند. مقادیر ΔH نسخه‌های 2024/2026 با CP·|ΔT| سازگارند. این الگو بیشتر با اصلاح ستون enthalpy در انتشارهای بعدی سازگار است؛ مدرکی برای تغییر واقعی شرایط عملیاتی یا کمپین اندازه‌گیری جدید نداریم.
- Zawia reformer 2026: Table 1 صفحه چاپی 28؛ هفت جریان (3 گرم، 4 سرد) و اختلاف PTA با utilityهای گزارش‌شده در حد 0.055 و 0.047 kW است. تعداد تجهیزات نیز با تفکیک 4 مبدل فرایندی + 1 heater + 3 cooler = 8 واحد کل قابل جمع‌بندی است؛ wording مقاله دقیق نیست، اما تناقض عددی قطعی نیست.
- Rijeka Sensors 2025: هندسه مبدل Table 1، صفحه چاپی 9؛ شرح بازه، نرخ نمونه‌برداری 5 دقیقه و 61,170 نقطه و آمار Table 2 در صفحه چاپی 10؛ بیانیه دسترسی داده‌ها می‌گوید داده‌ها با درخواست از نویسندگان قابل دریافت‌اند، نه دانلود عمومی. این یک مبدل در سایت INA/MOL Rijeka است، نه یک مجموعه‌داده عمومی در مخزن.
- REF-X / Imperial hot-end PHT: محل‌های منبع کنترل شد: مقاله 2020، Section 6.1 و Figures 14–15 (شبکه و تاریخچه‌های ورودی اندازه‌گیری‌شده)، Appendix A Tables A2–A3 (مشخصات تجهیزات/پارامترها و هزینه)؛ مقاله 2022، *Heat Transfer Engineering* 43(15–16), pp. 1349–1364، Figure 6، Tables 3–4 و Figure 8. داده‌های ورودی 1,240روزه میانگین روزانه‌اند؛ پاسخ‌های closed-loop با plant-model شبیه‌سازی‌شده و پارامتر رسوب تغییر‌یافته تولید شده‌اند. مقایسه 37 مبدل/8 شبکه نیز مبتنی بر trajectoryهای Model A است. Table 3 CSV مشخصات مدل است، نه داده خام historian. عبارت منبع درباره تعداد ورودی‌ها (پنج stream در برابر crude + پنج recycle) همچنان حل‌نشده است. این دو مقاله یک lineage هستند، نه دو پالایشگاه مستقل.
- Preem Lysekil: گزارش Part I سال 2013، Section 2.1 صفحات چاپی 4–5، روش استخراج از snapshotهای 2010-04-23، برآورد برخی flow/propertyها و محدودیت‌های ابزار دقیق را توضیح می‌دهد؛ workbook کامل Appendix 1 در فایل جداگانه LYR-Data نزد CIT است. گزارش Part II سال 2014: Table 5 صفحه 18 شامل 19 ردیف ICR 810 و Table 6 صفحه 27 شامل 12 ردیف MHC 240 (31 ردیف منتخب). پایان‌نامه 2015: Section 4.1 صفحات 22–23 و Appendix 9.1 Tables 9.1–9.2 صفحات 59–60؛ 19 ردیف HCU و 32 متغیر دما، اما T2/T28/T29/T32 تخمینی‌اند. 19 ردیف Table 9.1 با Table 5 سال 2014 یک lineage ظاهراً مشترک دارند. واحد چاپی FCP در Table 9.1 («MJ/Kg») با رابطه Q=FCP×ΔT و واحد MW ناسازگار است؛ بدون اصلاح خام، به‌عنوان ایراد برچسب واحد ثبت شد. مقاله Svensson et al. (2020)، Section 2.2 صفحات 6–7 و منابع 44–45 صفحه 28، همان سایت Preem LYR را نشان می‌دهد و 212 جریان (122 hot، 90 cold) را گزارش می‌کند؛ بنابراین نباید آن را پالایشگاه مستقل شمرد. اما تاریخ جمع‌آوری 2008 در مقاله با screenshotهای 2010-04-23 و inventory سال 2011 در Part I ناسازگار است؛ هویت سایت قطعی، هم‌پوشانی ردیفی/زمانی 212 جریان نامشخص است. جدول کامل 212 ردیفی هنوز موجود نیست.
- این ممیزی فقط محل‌های بالا را مستقیماً از نسخه PDF/صفحه ناشر کنترل کرده است؛ به معنی ممیزی معنایی تمام جملات مقاله یا Supplement نیست.
- گزارش تطبیق کامل سه نسخه زاویا: `research-management/ZAWIYA-CDU-SOURCE-VERSION-RECONCILIATION-2026-12-20.md`؛ داده‌های خام 2022 حفظ شده و هیچ مقدار منبعی بازنویسی نشده است.
- PR #3 همچنان Draft/Open/Unmerged است؛ این تغییرات مستنداتی مجوز merge نیستند.


## اعتبارسنجی محاسباتی — به‌روزرسانی 2026-12-20

- Cross-implementation check: CI run `50527364220` (تأیید قبلی؛ 3 تست در اجرای مستقل و 7 اجرای موردی روی 3 جدول پالایشگاهی؛ اختلاف بیشینه با موتور تولید صفر کیلووات).
- Literature benchmark Case 1: CI run `50527925587`؛ QHmin=12,410.1 در برابر 12,410 و QCmin=10,323.3 در برابر 10,323؛ اختلاف‌ها 0.1 و 0.3 کیلووات، تلورانس ±1 کیلووات.
- Literature benchmark Case 2 از همان مقاله Xu et al. (2022): CI run `50528173941` موفق؛ QHmin=10,956.8 در برابر 10,958 (اختلاف 1.2 کیلووات)، QCmin=0؛ تلورانس ±2 کیلووات. Artifact ID `17326075870` بررسی شد.
- این دو Benchmark دو مورد از یک مقاله‌اند، نه دو منبع یا پالایشگاه مستقل. ورودی‌ها از مقادیر گرد‌شده جداول مقاله رونویسی شده‌اند.
- منبع دو Benchmark در مقاله ادغام شد: Xu, Qin, Wu & Smith (2022), DOI `10.3390/pr10081459`؛ داده‌های Table 2 و Table 4 و عنوان/نویسندگان با صفحه ناشر تطبیق داده شدند. فهرست BibTeX، CSV و Citation Map اکنون 43 رکورد هم‌خوان دارند؛ متن اصلی، Abstract، Methods، Results و شکل‌های 3 و 4 به‌روزرسانی شدند.
- اختلاف ظاهری 180 در برابر 90 یال HEN رفع شد: EXP-21D شامل هر دو ناحیه pinch (90+90) است؛ EXP-21L فقط ناحیه بالای pinch را مدل می‌کند (90). گزارش ممیزی عددی نیز این تفاوت دامنه را ثبت می‌کند.
- چهار آزمون خاصیت‌محور (permutation، انتقال یکنواخت دما، مقیاس‌پذیری CP و split/merge جریان) پس از اصلاح ارجاع فیلد `stream_id` در Commit `3f328c183cf7848470bed93dad084b9cef4ff2c9` در CI run `50531995317` با موفقیت اجرا شدند. خروجی pytest: **9 passed in 0.06s**؛ شامل چهار آزمون خاصیت‌محور، آزمون‌های cross-implementation و دو benchmark. همه مراحل Job موفق و artifact ID `17327047983` تولید شد.
- هیچ‌یک از موارد بالا اعتبارسنجی با raw Historian، داده حسگر، fouling زمانی یا آزمون میدانی نیست.


**به‌روزرسانی:** 2026-12-20  
**ضرب‌الاجل نسخه کامل مقاله:** 1405-10-01 / 2026-12-22  
**مخزن:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**شاخه:** `feature/pta-engine-v0.1`  
**PR:** [#3 — Draft / Open / Unmerged](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/pull/3)  
**برنامه فشرده:** [MANUSCRIPT-FAST-TRACK-TO-1405-10-01.md](MANUSCRIPT-FAST-TRACK-TO-1405-10-01.md)  
**ماتریس ادعا-شواهد:** [MANUSCRIPT-CLAIM-TO-EVIDENCE-MATRIX-v1.md](MANUSCRIPT-CLAIM-TO-EVIDENCE-MATRIX-v1.md)  
**پیش‌نویس مقاله:** [MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md](../manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md)  
**Commit برنامه:** `50514d375f95671fd308e4f4f6e7c8817b32acf6`

## تصمیم اجرایی جدید

از 2026-12-19 تا 2026-12-22، اولویت اصلی فقط تکمیل نسخه کامل و قابل ممیزی مقاله است. کارهای توسعه‌ای که مستقیماً به نتیجه، روش، جدول، شکل یا اعتبار ادعاهای مقاله کمک نمی‌کنند، متوقف/تعویق می‌شوند.

**دامنه قابل دفاع مقاله:** چارچوب ارزیابی provenance- و consistency-aware برای داده‌های منتشرشده یکپارچه‌سازی حرارتی پالایشگاه و اثر کیفیت/وابستگی داده بر بازتولید اهداف Pinch. مدل fouling فقط در صورت عبور فوری از ممیزی کفایت ورودی و امکان بازتولید وارد هسته مقاله می‌شود؛ در غیر این صورت صرفاً به‌عنوان محدودیت و شکاف داده بحث خواهد شد.

## وضعیت واقعی و موانع اصلی

| بسته | وضعیت زنده در 2026-12-20 | قاعده گزارش |
|---|---|---|
| PTA v0.1 و محاسبات موارد منتشرشده | پیاده‌سازی و CI قبلی تأیید شده؛ نتایج فقط در محدوده ورودی‌ها و فرض‌های ثابت-CP | محاسبات منتشرشده/رونویسی‌شده، نه raw Historian |
| EXP-21N | خروجی ساختاری و JSON اکنون commit شده؛ relaxation بهینه با lower bound برابر 24 و 84 باینری کسری | LP relaxation، نه جواب integer-feasible |
| EXP-21L / CDU above-pinch | NOT_SOLVED در 300s بدون incumbent | نه infeasible، نه optimal، نه شبکه حل‌شده |
| دیتاست‌های پالایشگاهی عمومی | ممیزی suitability و اولویت اکتساب ثبت شده | هیچ raw refinery Historian در اختیار پروژه نیست |
| Fouling زمانی | داده خام REF-X و Rijeka در مخزن موجود نیست | مدل زمانی/ML و temporal validation ادعا نشود |
| مرور نظام‌مند novelty | نقشه اولیه موجود؛ جست‌وجوی چندپایگاهی و غربالگری کامل نشده | novelty فقط plausible/unconfirmed |
| نگارش مقاله | assembled master v0.2 حدود 13,631 واژه/توکن؛ پیش‌نویس کامل اولیه موجود، اما هنوز submission-ready نیست | شامل Abstract تا Conclusions، نتایج PTA، آزمایش‌های EXP-12/13/14/15/16/17/18/21 و ممیزی EXP-21N، به‌همراه تخصیص محدود HEN؛ فهرست کاری 43 منبع از BibTeX درج شده؛ ممیزی معنایی جمله‌به‌منبع، قالب ژورنال، کنترل نهایی شکل‌ها و بازبینی مستقل باز هستند |
| اعتبارسنجی مستقل صنعتی | انجام نشده | محاسبات انرژی و CI جایگزین validation صنعتی نیستند |

## شواهد آماده‌سازی نسخه مقاله

- Master manuscript: manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md — حدود 13,631 واژه/توکن در شمارش فعلی؛ متن اصلی و منابع باید هنگام قالب‌بندی نهایی دوباره شمرده شوند.
- Supplementary Material: `manuscript/SUPPLEMENTARY-MATERIAL-EXTENDED-PRIOR-ART-AND-DATASET-LINEAGE-v0.1.md` — حدود 5,132 کلمه جزئیات prior-art و lineage منتقل‌شده از بحث اصلی.
- Modular section drafts: Abstract, Introduction, Methods, Results, Discussion و Conclusions در manuscript/.
- شکل‌ها: 7 فایل SVG در manuscript/figures/؛ نمودارهای 1 و 2 با محور عمودی صفرمبنا بازطراحی شدند؛ بازبینی نهایی grayscale، ابعاد ژورنال و تطبیق کپشن/داده هنوز باز است.
- کتابخانه منابع: 43 رکورد BibTeX در references/references.bib؛ هر 43 مدخل تطبیق اولیه نویسنده-سال در متن دارند، اما این موضوع به معنی بررسی تمام‌متن همه منابع یا تأیید معنایی تک‌تک استنادها نیست.
- ماتریس ادعا-شواهد: research-management/MANUSCRIPT-CLAIM-TO-EVIDENCE-MATRIX-v1.md.
- Full local suite: 73 passed, 1 skipped روی checkout همگام‌شده با commit 1a5e374؛ یک تست اختیاری SCIP به‌دلیل نصب‌نبودن PySCIPOpt skip شد. این اجرای دستی self-hosted بود، نه GitHub Actions.
- تست جداگانه SCIP toy-network با PySCIPOpt 6.3.0 روی commit c4d192f موفق شد؛ full CDU above-pinch همچنان NOT_SOLVED در 300s است.
- Hosted workflow run 50508740185 completed successfully and produced the artifact containing EXP-21N JSON. Follow-up runs 50519588103 and 50519603606 were cancelled before checkout; no test steps ran in those attempts, so they are not new CI passes.
- ممیزی ارجاع نسخه اصلی: 43 رکورد BibTeX، 43 مدخل در فهرست مقاله و برای هر 43 منبع حداقل یک تطبیق اولیه نویسنده-سال در متن پیدا شد؛ تطبیق معنایی جمله‌به‌منبع هنوز نیازمند بازبینی است.
- ممیزی عددی انتخابی PTA/EXP-12/13/17/21 با خروجی‌های JSON/CSV انجام و در `research-management/MANUSCRIPT-NUMERICAL-CROSSCHECK-2026-12-19.md` ثبت شد؛ این ممیزی هنوز تمام اعداد کل مقاله را پوشش نمی‌دهد.
- شکل‌های 1 و 2 به محور صفرمبنا تغییر کردند؛ Figure 3 اکنون شمار 14 تست را صریحاً به‌عنوان checkpoint پایه PTA معرفی می‌کند.
- PR #3 همچنان Draft/Open/Unmerged است. commitهای مستنداتی بعدی trigger جدیدی نداشتند.

## برنامه روزانه تا ضرب‌الاجل

1. **19 دسامبر:** تثبیت دامنه، انتخاب موارد، claim-to-evidence matrix، ممیزی خروجی‌های عددی و فهرست شکاف‌ها.
2. **20 دسامبر:** بازتولید خروجی‌های منتخب، نهایی‌سازی جدول‌ها/شکل‌ها، نگارش Methods و Results.
3. **21 دسامبر:** مرور هدفمند ادبیات، Introduction، Discussion، Limitations، Conclusions، مراجع و availability.
4. **22 دسامبر:** ممیزی نهایی ادعاها، واحدها، ارجاعات، خروجی‌ها و تحویل نسخه کامل مقاله.

## دروازه‌های تحویل

- هیچ عددی بدون منبع یا خروجی قابل بازتولید وارد متن نشود.
- source-calculated و derived values به‌عنوان اندازه‌گیری مستقل معرفی نشوند.
- lineage زاویا به‌عنوان یک خانواده منبع باقی بماند، نه چند پالایشگاه مستقل.
- نتایج NOT_SOLVED و LP relaxation با طبقه‌بندی دقیق گزارش شوند.
- ادعای raw Historian، real-time prediction، independent industrial validation یا optimized full HEN مطرح نشود.
- اگر داده/نتیجه لازم تا موعد قابل بازتولید نیست، حذف یا صریحاً محدود شود؛ داده ساخته یا تخمین بی‌پشتوانه وارد نشود.

---

# وضعیت تاریخی پژوهش — snapshot مورخ 2026-12-18 (با داشبورد زنده بالاتر جایگزین شده است)

> **این بخش، مرجع وضعیت فعلی است و بر هر یادداشت تاریخی/قدیمی‌تر در ادامه فایل اولویت دارد.** متن‌های تاریخی پایین‌تر برای حفظ ردپای تصمیم‌ها نگهداری شده‌اند و نباید به‌عنوان وضعیت زنده خوانده شوند.

**مخزن:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**شاخه فعال:** `feature/pta-engine-v0.1`  
**Baseline پیش از EXP-21E:** `2ebdd3d8397196a29e4ec288dc56b9dc8ee5fe7c`  
**PR:** [#3 — Draft / Open / Unmerged](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/pull/3)

## وضعیت فعلی بسته‌های کاری

| بسته | وضعیت | تفسیر دقیق |
|---|---|---|
| ممیزی منابع عمومی در دامنه تعریف‌شده | CLOSED_WITH_SCOPE_LIMITS | ممیزی دامنه فعلی بسته است؛ جامعیت مطلق منابع عمومی ادعا نمی‌شود. |
| PTA v0.1 و بازتولید جداول منتشرشده | IMPLEMENTED / CI-VERIFIED | محاسبات ثابت-CP و کنترل‌های عددی اجرا شده‌اند؛ داده‌ها raw Historian نیستند. |
| EXP-19 تا EXP-20A | COMPLETED / CI-VERIFIED | غربالگری و bounds زوجی؛ زوج‌های منفرد به‌معنای شبکه مشترک قابل‌اجرا نیستند. |
| EXP-21 | COMPLETED / CI-VERIFIED | LP موازی؛ Zawia feasible در ساختار محدود، CDU infeasible در همان ساختار محدود. |
| EXP-21B/21C | COMPLETED / CI-VERIFIED | ساختارهای سری/تقسیم ثابت؛ نتایج فقط به سوپرساختارهای اعلام‌شده محدودند. |
| EXP-21D | COMPLETED AS TEST / NOT_SOLVED | حل ۹ مرحله‌ای CDU به محدودیت ۱۲۰ ثانیه رسید و primal solution نداد؛ نه feasible و نه infeasible. |
| EXP-21E | COMPLETED / CI-VERIFIED | پایین pinch FEASIBLE؛ بالا NOT_SOLVED در ۱۲۰ ثانیه؛ اصلاح JSON/CSV و deterministic output در run 50313160437 با موفقیت تأیید شد. |
| EXP-21F | EXECUTED / NOT_SOLVED | حل بالای pinch با همان فرمول‌بندی و ۳۰۰ ثانیه نیز بدون primal solution timeout شد؛ این infeasible نیست. |
| EXP-21G | COMPLETED / CI-EXECUTED / NOT_SOLVED; DETERMINISM RECHECK PENDING | objective کمینه‌سازی matchهای فعال نیز در ۳۰۰ ثانیه primal solution نداد؛ خروجی JSON ثبت شده؛ deterministic check اختصاصی در workflow بعدی اجرا می‌شود. |
| EXP-21H | IMPLEMENTED; CI PENDING | کاهش تقارن branch-permutation با ترتیب شمار matchهای فعال شاخه‌های همسان؛ آزمون حفظ optimum روی نمونه کوچک افزوده شده است. |
| مرور نظام‌مند و تثبیت نوآوری | IN_PROGRESS | نیازمند جست‌وجوی چندپایگاهی، معیارهای ورود/خروج و مقایسه نزدیک‌ترین کارهای پیشین است. |
| مدل Fouling | CONDITIONAL / NOT_STARTED | تا وقتی داده/ورودی‌های کافی و قابل‌ردیابی وجود نداشته باشد، مدل زمانی/ML ادعا نمی‌شود. |
| Data reconciliation و uncertainty جامع | DESIGN / PARTIAL | آزمایش‌های precision محدودند؛ uncertainty تجربی جامع هنوز اجرا نشده است. |
| اعتبارسنجی مستقل صنعتی | NOT_DONE | raw historian مستقل، tag crosswalk و maintenance-event log در اختیار پروژه نیست. |
| نگارش و ارسال مقاله | NOT_STARTED | نتایج و novelty باید تثبیت شوند؛ Q1 یا پذیرش مقاله تضمین‌شده نیست. |

## وضعیت مدل HEN و تصمیم بعدی

- EXP-21D: lower-bound pass count برابر 24 است؛ 30 slot در پنج مرحله و 54 slot در نه مرحله موجود بوده و این شمارش علت infeasibility پنج‌مرحله‌ای را توضیح نمی‌دهد. مدل ۹ مرحله‌ای timeout شد.
- EXP-21E: مدل بالا و پایین pinch را جدا می‌کند. این جداسازی در مدل فعلی معتبر است چون cross-pinch match ممنوع، CP و split ثابت، و متغیر/قید تصمیم مشترک میان دو ناحیه وجود ندارد.
- طبقه‌بندی solver باید بدون تفسیر اضافی حفظ شود: FEASIBLE، INFEASIBLE فقط در صورت اثبات solver، و NOT_SOLVED برای timeout/وضعیت نامشخص.
- اگر هر دو ناحیه feasible شوند، نتیجه فقط برای اجتماع همین دو زیرمسئله و تحت فرض استقلال ساختاری معتبر است؛ نه طراحی نهایی شبکه، نه بهینه‌سازی اقتصادی و نه اعتبارسنجی پالایشگاه.
- اگر یکی از نواحی infeasible شود، تنها همان ساختار zone-specific رد می‌شود؛ امکان وجود HEN در سوپرساختارهای دیگر نفی نمی‌شود.

## کنترل کیفیت و حاکمیت

1. هیچ درصد کلی پروژه گزارش نمی‌شود؛ وزن‌دهی و معیار پذیرش تمام بسته‌ها تعریف نشده است.
2. PR #3 باید Draft و unmerged بماند تا بازبینی فنی، شواهد CI، منابع و ادعاهای مقاله کامل شوند.
3. همه نتایج باید از فایل‌های ورودی نسخه‌دار و workflow قابل‌بازتولید تولید شوند.
4. هر نتیجه منفی، timeout و مورد نامشخص باید ثبت شود؛ timeout هرگز infeasible نام‌گذاری نشود.
5. هیچ‌یک از PTA/HEN computational checks به‌تنهایی independent industrial validation نیست.


### نتیجه به‌روزشده EXP-21E (CI run 50296802908)
- CI کامل موفق؛ همه مراحل شامل Unit Tests، EXP-21E، deterministic regeneration و JSON schema validation موفق.
- CDU پایین pinch: FEASIBLE، 10 stage assignments، بازیافت فرایندی زیرمسئله 17,716.679 kW؛ terminal violation صفر؛ حداکثر residual موازنه شاخه 9.095e-13 kW و موازنه والد 1.819e-12 kW.
- CDU بالای pinch: NOT_SOLVED؛ 120 s timeout و بدون primal solution. این نتیجه نه infeasible است و نه مجوز ادعای بازیافت/utility برای ناحیه بالا.
- فایل‌های نتایج EXP-21E و artifact run 50296802908 در مخزن آرشیو شده‌اند.
- EXP-21F: اجرا و کنترل deterministic اختصاصی موفق؛ حل‌گر در دو اجرای 300 s به NOT_SOLVED رسید. کل workflow run 50299319580 به‌علت اختلاف tracked output آزمایش EXP-21E شکست خورد؛ فایل‌های EXP-21E اصلاح شده و بازاجرای CI لازم است.

## گام‌های بعدی به ترتیب

1. اجرای مجدد CI برای تأیید deterministic output اصلاح‌شده EXP-21E؛ سپس بررسی گزینه‌های بهبود حل بالای pinch.
2. تحلیل اینکه کدام zone FEASIBLE/INFEASIBLE/NOT_SOLVED شده و آیا residualها قابل‌قبول‌اند.
3. اگر هر دو zone feasible باشند، ممیزی اتصال/فرض استقلال و سپس بررسی superstructure توسعه‌یافته با inter-stage mixing یا branch reallocation؛ در غیر این صورت علت solver/status را محدود و دقیق ثبت کن.
4. به‌روزرسانی EXPERIMENT-REGISTER، این داشبورد و PR #3 با نتایج تأییدشده.
5. سپس بازبینی ادبیات و نوآوری پیش از افزودن مدل Fouling یا نگارش نتایج مقاله.

---

## سوابق تاریخی

# وضعیت جاری پژوهش — داشبورد اصلی

**آخرین به‌روزرسانی:** 2026-12-17 — خاتمه ممیزی عمومی منابع شناسایی‌شده و آغاز فاز طراحی روش‌شناسی و شکاف پژوهشی  
**مخزن:** Japharzadeh/Refinery-heat-integration

## وضعیت کلان
- فاز فعال: Phase 2 — طراحی پژوهش، تعریف سؤال‌ها/فرضیه‌ها، تکمیل بررسی شکاف ادبیات و تثبیت پروتکل مدل.
- وضعیت Phase 1: CLOSED FOR THE DEFINED PUBLIC-SOURCE AUDIT؛ منابع عمومی شناسایی‌شده و در دامنه ممیزی پروژه بررسی و طبقه‌بندی شده‌اند. این بسته‌شدن به معنی اثبات نبود هر منبع عمومی دیگر در سراسر اینترنت نیست.
- موارد دسترسی‌محدود یا دریافت‌نشده (از جمله سری‌های خام Historian) به‌عنوان محدودیت و وابستگی بیرونی باقی می‌مانند؛ آن‌ها دیگر مانع شروع طراحی روش‌شناسی نیستند.
- وضعیت Phase 2: IN_PROGRESS؛ منشور طراحی، سؤال‌ها و فرضیه‌ها، رجیستر انتخاب موارد و نقشه مقدماتی نوآوری ایجاد شده‌اند. مرور نظام‌مند چندپایگاهی هنوز باید تکمیل شود.
- Phase 0 همچنان برای بازبین انسانی مستقل و برخی وظایف حاکمیتی باز است؛ این موارد نباید با تکمیل ممیزی عمومی اشتباه گرفته شوند.
- درصد پیشرفت کل محاسبه نمی‌شود؛ وزن‌دهی و معیار تکمیل همه بسته‌های کاری هنوز تثبیت نشده است.
- آخرین baseline و تاریخچه commitها در تاریخچه GitHub نگهداری می‌شوند.

## وضعیت فازها
| فاز | عنوان | وضعیت | توضیح |
|---|---|---|---|
| 0 | نظام مدیریت پژوهش | IN_PROGRESS | بازبین انسانی مستقل هنوز منصوب نشده؛ بعضی وظایف حاکمیتی و مسئولیت‌ها باز هستند |
| 1 | ممیزی منابع عمومی شناسایی‌شده | CLOSED_WITH_SCOPE_LIMITS | ممیزی منابع عمومی در دامنه فعلی بسته شد؛ موارد raw Historian و فایل‌های author-request-only به‌عنوان محدودیت بیرونی ثبت شده‌اند؛ جامعیت مطلق اینترنت ادعا نمی‌شود |
| 2 | طراحی پژوهش و مرور شکاف ادبیات | IN_PROGRESS | منشور طراحی، سؤال‌ها/فرضیه‌ها، case-selection register و novelty map نسخه 1 در GitHub ثبت شده‌اند؛ PRISMA و جست‌وجوی چندپایگاهی هنوز تکمیل نشده |
| 3 | مدل پایه | IN_PROGRESS — PTA v0.1.0 on feature branch; local tests/schema pass; PR #3 open; Actions runs fail before steps/logs | پیاده‌سازی ثابت-CP و شش اجرای اولیه برای Shiraz/Zawia ثبت شده؛ benchmark خارجی مستقل و اجرای CI هنوز باز است |
| 4 | مدل Fouling | CONDITIONAL / INPUT_AUDIT_REQUIRED | REF-X تنها نامزد فعلی مدل‌سازی مشروط است؛ قبل از شبیه‌سازی باید کفایت متغیرهای ورودی تأیید شود |
| 5 | Data Reconciliation و Uncertainty | DESIGN_IN_PROGRESS | پروتکل تفکیک variability، epistemic/source ambiguity و model-parameter uncertainty تعریف اولیه شده؛ پیاده‌سازی نشده |
| 6 | Optimization | DEFERRED_PENDING_NOVELTY | از بازتولید صرف الگوریتم cleaning schedule اجتناب می‌شود؛ دامنه پس از novelty review تعیین می‌شود |
| 7 | آزمایش و اعتبارسنجی | PARTIAL / NO_INDEPENDENT_HISTORIAN_VALIDATION | کنترل‌های حسابی و benchmarkهای محاسباتی موجودند؛ اعتبارسنجی مستقل صنعتی انجام نشده |
| 8 | نتایج و نگارش | NOT_STARTED | پس از عبور از دروازه‌های طراحی، تولید نتایج و نگارش آغاز می‌شود |
| 9 | ارسال مقاله | NOT_STARTED | مجله هدف و بسته ارسال تعیین نشده |

## واقعیت‌های تثبیت‌شده در زمان شروع
1. مخزن شامل داده‌های پالایشگاهی، مطالعات منتشرشده، بنچمارک‌های HEN، داده‌های آزمایشگاهی، داده‌های تجمیعی و داده‌های مشتق‌شده است؛ این‌ها یک نوع داده واحد نیستند.
2. جدول canonical جریان‌ها در مسیر datasets/normalized/core-streams-canonical-v1.csv دارای 223 ردیف گزارش شده است.
3. گزارش ممیزی 180 ردیفی در datasets/normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md موجود است: 137 کنترل مستقیم CP/Q، 42 مورد مشتق‌شده/غیرمستقل و 1 مورد فاقد پیش‌نیاز کافی؛ در کنترل مستقیم 134 pass، دو review و یک major mismatch.
4. Case 23 C10 با اختلاف حدود 13.0444% تا رفع/توضیح منبع قرنطینه بماند.
5. Zawiya CDU 2022 C-1/C-2 دارای مغایرت‌های گزارش‌شده‌اند و محاسبات Q آن‌ها مستقل نیست.
6. داده خام 61,170 مشاهده Rijeka در مخزن حاضر نیست؛ مقاله دسترسی از نویسندگان را اعلام کرده است.
7. سری زمانی 1,240 روزه REF-X در مخزن به‌صورت خام حاضر نیست.
8. داده کامل Preem LYR و جدول ردیفی 212 جریان آن در مخزن تأیید نشده‌اند؛ مطالعه 2020 همان سایت Preem LYR است، نه پالایشگاه مستقل.
9. ممیزی 180 ردیف، بازاجرای محاسباتی روی transcriptionهای آرشیوی است؛ بازاستخراج خط‌به‌خط همه منابع اصلی نیست.
10. هیچ‌یک از این موارد به‌تنهایی اعتبارسنجی مستقل مدل روی Historian محسوب نمی‌شود.

## کارهای بعدی دقیق
1. P0-05: تطبیق اسناد فعلی و انتقال/تأیید مسیرهای کلیدی در EVIDENCE-REGISTER.
2. P0-06: تعیین مسئول و بازبین برای وظایف اصلی.
3. P0-07: ثبت baseline و commitهای ایجاد نظام مدیریت.
4. آغاز P1-01: snapshot کامل درخت مخزن و ثبت inventory تاریخ‌دار.
5. سپس P1-02 تا P1-09؛ پیش از تغییر داده‌ها، inventory و provenance تثبیت شوند.

## موانع و ریسک‌های فعال
| ID | ریسک | اثر | اقدام |
|---|---|---|---|
| R-001 | عدم دسترسی به raw historian برخی پالایشگاه‌ها | محدودیت اعتبارسنجی صنعتی | درخواست رسمی و ثبت وضعیت |
| R-002 | داده مشتق‌شده/جدول ناقص | خطر ادعای استقلال نادرست | provenance و crosswalk |
| R-003 | اختلاف Case 23 C10 | خطر استفاده از مقدار نادرست | quarantine و پیگیری |
| R-004 | نامشخص بودن بخشی از مجوزها | محدودیت mirror/release | licence audit |
| R-005 | مدل یکپارچه نهایی هنوز ممیزی نشده | ریسک دامنه و زمان | ممیزی کد و مدل |

## آخرین جلسه کاری
- تاریخ: 2026-12-16
- اقدام: بستن کامل دیتاست HEN-BENCH-10SP1 با source re-check، reference-network audit، CI و همگام‌سازی رجیسترها.
- خروجی: پوشه `datasets/10SP1/` و شواهد EV-011 تا EV-018.
- وضعیت: دیتاست برای benchmark/regression بسته شد؛ Phase 1 در سطح کل مخزن همچنان IN_PROGRESS است.
- گام بعد: ادامه inventory و ممیزی دیتاست بعدی؛ P0-05 تا P0-07 نیز در نظام مدیریت باید تکمیل شوند.

## آغاز فاز طراحی پژوهش — 2026-12-17

**وضعیت:** PROVISIONAL DESIGN v1 ثبت شد؛ هنوز هیچ مدل جدیدی اجرا نشده و هیچ نتیجه عددی تازه‌ای ادعا نمی‌شود.

### اسناد طراحی ثبت‌شده
- `research-management/RESEARCH-DESIGN-CHARTER-v1.md`
- `research-management/RESEARCH-QUESTIONS-HYPOTHESES-v1.md`
- `research-management/CASE-SELECTION-AND-CLAIM-BOUNDARIES-v1.csv`
- `research-management/PROVISIONAL-NOVELTY-AND-PRIOR-WORK-MAP-v1.md`

### جهت علمی اولیه
- تمرکز: پیوند قابل‌ردیابی میان منشأ/کیفیت داده، کنترل سازگاری و نتایج یکپارچه‌سازی حرارتی.
- fouling: تحلیل مشروط و مبتنی بر داده‌های منبع‌دار؛ نه پیش‌بینی ML از سری زمانی در دسترس‌نبوده.
- چهار مورد فرایندی اولیه: Zawia naphtha reforming، Shiraz distillation، یک نسخه Zawiya CDU و Kaduna VDU با سطح شواهد پایین‌تر.
- مطالعات 2022/2024/2026 زاویا یک lineage هستند، نه سه پالایشگاه مستقل.
- REF-X فقط پس از تکمیل input sufficiency audit برای مدل‌سازی وارد می‌شود.
- Rijeka فقط با آمار توصیفی و هندسه منتشرشده در دسترس است؛ برای آموزش یا اعتبارسنجی زمانی پذیرفته نیست.

### گام‌های بعدی
1. تکمیل مرور نظام‌مند چندپایگاهی و بررسی novelty در برابر نزدیک‌ترین مطالعات.
2. قفل‌کردن معیارهای پذیرش caseها و انتخاب نهایی حداقل سه مورد فرایندی.
3. تکمیل input sufficiency audit برای مدل fouling REF-X.
4. نوشتن specification ریاضی و واحدها برای Pinch targeting، سناریوها و معیارهای robustness.
5. پیاده‌سازی ماژول پایه و آزمون آن با benchmarkهای مستقل از داده‌های صنعتی.

## قانون به‌روزرسانی
هر بار که کار پژوهشی انجام می‌شود، همین فایل باید در همان commit یا commit متوالی به‌روز شود. هیچ پیشرفت جدیدی صرفاً در چت باقی نماند.

 
## ممیزی تفصیلی دیتاست‌ها — شروع 2026-12-16

### اولین پوشه بررسی‌شده: 10SP1
- شناسه: `HEN-BENCH-10SP1`
- مسیر: `datasets/10SP1/`
- طبقه‌بندی: بنچمارک آکادمیک HEN، نه داده واقعی Historian پالایشگاه.
- ساختار: 5 جریان گرم، 5 جریان سرد و 1 رکورد utility سرمایش.
- فایل داده رونویسی‌شده: `datasets/10SP1/10sp1-source-transcription.csv` (11 رکورد).
- QA: `datasets/10SP1/QA-REPORT.md`؛ duty گرم 8028.36 kW، duty سرد فرایندی 6149.40 kW، utility سرمایش 1878.96 kW، باقیمانده حسابی صفر.
- فایل ممیزی ماشین‌خوان: `datasets/10SP1/energy-balance-audit.csv`.
- اسکریپت بازتولید کنترل‌ها: `datasets/10SP1/validate_10sp1.py`.
- رجیستر مرکزی جاری: `research-management/MASTER-DATASET-REGISTER.csv`؛ سه دیتاست ممیزی‌شده ثبت شده‌اند؛ inventory کل پوشه `datasets/` هنوز کامل نیست.
- محدودیت: mCp مشتق‌شده است؛ PDF منبع mirror نشده و مجوز بازتوزیع عمومی احراز نشده؛ بازبین انسانی دوم اخذ نشده است. هر سه مورد در گزارش QA و یادداشت licence/reuse ثبت و برای استفاده benchmark محدود شده‌اند.
- کاربرد مجاز فعلی: unit/regression tests برای Pinch targeting و HEN synthesis؛ نه اعتبارسنجی صنعتی و نه آموزش/اعتبارسنجی مدل Fouling.
- وضعیت پذیرش: قابل استفاده برای آزمون الگوریتمی با محدودیت‌های ثبت‌شده.

### تعیین تکلیف موارد باز اولیه دیتاست 10SP1
1. CI اختصاصی ایجاد و اجرا شد؛ run 49671330332 موفق است.
2. تطبیق دوم‌مرحله‌ای دیداری جدول انجام شد؛ بازبین انسانی دوم اخذ نشد و این محدودیت ثبت شده است.
3. بررسی استفاده/مجوز ثبت شد؛ PDF mirror نشده و انتشار عمومی تا تعیین تکلیف حقوقی محدود است.
4. خروجی شبکه منتشرشده Figure 17.4 از نظر duty، area و annual cost محاسباتی بازتولید شد؛ بازاجرای solver و اثبات optimality انجام نشده است.

## بسته‌شدن دیتاست اول — 10SP1 — 2026-12-16

**وضعیت: DATASET CLOSED.** پرونده `datasets/10SP1/` برای استفاده به‌عنوان benchmark نرم‌افزاری Pinch/HEN تکمیل و بسته شد.

### خروجی‌های تثبیت‌شده
- رونویسی 11 رکورد: 5 جریان گرم، 5 جریان سرد و 1 utility سرمایش.
- تطبیق دوم‌مرحله‌ای 44 سلول عددی جدول 17.1 با PDF صفحه 1؛ نتیجه exact match.
- بازتولید موازنه حسابی: hot = 8028.36 kW؛ cold process = 6149.40 kW؛ cooling = 1878.96 kW؛ residual = 0.00 kW.
- بازسازی شبکه مرجع Case 1، Figure 17.4: 8 مبدل فرایندی + 2 کولر؛ duty هر جریان دقیقاً بازسازی شد.
- محاسبه مجدد area/cost: اختلاف area برابر 0.01 m²؛ اختلاف هر مؤلفه هزینه کمتر از 1 EUR/year، با اعداد چاپی گرد‌شده.
- CI اختصاصی: run `49671330332` موفق؛ commit آزموده‌شده `79286d8c1ef2dceff76a15e665a9975c4c78d150`؛ artifact log ID `16940178484`.
- گزارش جامع: `datasets/10SP1/QA-REPORT.md`.

### محدودیت‌های ثبت‌شده
- این بنچمارک داده Historian یا fouling time series نیست و اعتبارسنجی صنعتی محسوب نمی‌شود.
- mCp مشتق‌شده از Q و ΔT است.
- بازبینی انسانی نفر دوم انجام نشده؛ بازبینی دوم‌مرحله‌ای دیداری توسط همین جریان کاری ثبت شده است.
- PDF منبع mirror نشده؛ مجوز بازتوزیع عمومی احراز نشده است.
- الگوریتم سنتز PinchCo مستقلاً بازاجرا نشده و ادعای اثبات optimality نداریم.

### وضعیت کلی پژوهش
بسته‌شدن 10SP1 به معنی تکمیل Phase 1 یا کل inventory مخزن نیست. Phase 0 همچنان به تطبیق رجیسترها و ثبت baseline/مسئولیت‌ها نیاز دارد و Phase 1 همچنان برای سایر دیتاست‌ها، lineage، normalization و QA باز است. از این تاریخ می‌توان ممیزی دیتاست بعدی را بدون بازگشت به پرونده 10SP1 آغاز کرد.

## بسته‌شدن ممیزی دیتاست دوم — Aramco-Yanbu-VDU-B1001-2022 — 2026-12-16

**وضعیت: CLOSED FOR AGGREGATE CASE-STUDY USE.** این پرونده از نظر منابع عمومی در دسترس، رونویسی، کنترل‌های حسابی و مستندسازی تکمیل شده است؛ اما stream-level HEN benchmark نیست.

### خروجی‌های تثبیت‌شده
- تطبیق دو مقاله مکمل OGJ مورخ 3 January و 7 February 2022 به‌عنوان یک مطالعه/یک VDU.
- 23 شاخص تجمیعی در `datasets/Aramco-Yanbu-VDU-B1001-2022/processed/aggregate-results.csv`.
- 6 شاخص زمینه‌ای واحد در `processed/unit-context.csv`.
- 43 مشاهده دمایی روایی در `processed/process-temperature-observations.csv`.
- گزارش source review، QA، availability و reuse/licence.
- validator: `validate_aramco_yanbu.py`.
- CI: run `49673709574` موفق؛ commit آزموده‌شده `daaff2c8d21fc0dd4a3c000047e5aa2bb0670242`؛ artifact `16941403500`.
- QA: 57.3 = 35.8 + 21.5 Gcal/h؛ سهم‌ها 62.478%/37.522%؛ utility target delta برابر 2.03 Gcal/h برای هر دو سمت؛ MP+LP steam heat برابر 4.6 Gcal/h؛ 21 گروه endpoint دارای جهت دمای سازگار.

### محدودیت حیاتی
Table 1 جریان‌های گرم/سرد در مقاله دوم فقط به‌صورت تصویر تعبیه شده و نسخه قابل دسترسی برای استخراج قابل اعتماد نیست. هیچ historian خام، دبی، duty یا Cp stream-level در مخزن موجود نیست. 43 مشاهده دمایی از روایت مقاله اول جایگزین Table 1 نیستند. درخواست نویسندگان در `requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md` فقط draft است و ارسال نشده.

### نتیجه مدیریتی
از پرونده فعلی می‌توان برای case-study تجمیعی، مقایسه اهداف published و زمینه صنعتی استفاده کرد؛ برای بازتولید composite curves، heat cascade، pinch یا HEN optimization عددی استفاده نشود. دریافت Table 1 در آینده یک مرحله توسعه جدید برای همین dataset ID خواهد بود. این محدودیت external data-access است و مانع شروع ممیزی پوشه الفبایی بعدی نیست.

## بسته‌شدن ممیزی دیتاست سوم — Azzawiya-refinery-CDU-exergy-2026 — 2026-12-16

**وضعیت: CLOSED FOR INDUSTRIAL CDU HEN/EXERGY CASE-STUDY COMPARISON WITH DISCLOSED SOURCE RESIDUALS.**

### خروجی‌های تثبیت‌شده
- منبع: Mahadzir & Maghtuf (2026), PAJE 10(2), Article 2, DOI 10.61762/pajevol10iss2art002؛ مجوز CC BY 4.0 و الزام attribution ثبت شد.
- شش match مبدل E-1 تا E-6 و جدول case-basis از نتایج سناریو جدا شد.
- شش duty از crude CP×ΔT محاسبه شد: مجموع 44.82192 MW در برابر 44.823 MW منبع؛ residual برابر 0.00108 MW (0.00241%).
- hot-side CPها مشتق‌شده و با همین برچسب ذخیره شدند؛ E-3 و E-4 منبع‌گزارش‌شده در text extraction جداگانه حفظ شدند.
- بازحساب physical exergy برای شش مبدل انجام شد؛ جمع محاسباتی 5.152968 MW در برابر 5.154 MW Table 4. اختلاف E-2 برابر -0.001697 MW ثبت شد.
- جمع شش ردیف Table 4 با HEN destruction در هر سه سناریو دقیقاً برابر است.
- مغایرت Table 5: Base و S1 به‌ترتیب +0.026 و +0.033 MW اختلاف بین total system destruction و جمع HEN+heater دارند؛ مقادیر منبع بدون اصلاح حفظ شدند؛ S2 برابر است.
- S1، S2 و سهم E-1 و سه مبدل اولویت‌دار بازحساب شد.
- crosswalk با Zawiya CDU 2022 و Zawia naphtha reforming 2026 ثبت شد؛ هیچ پرونده‌ای ادغام نشد.
- CI اختصاصی: run `49675694865` موفق؛ commit آزموده‌شده `564c839257f184d5a18abab0745d402583e0251b`؛ artifact `16944295645`.
- درخواست clarification شماره 09 در GitHub ذخیره شده ولی ارسال نشده است.

### محدودیت‌ها
- crude CP مقدار balance-derived است، نه مستقل از total heat balance.
- hot CP و Qهای match-level مشتق شده‌اند.
- داده raw Historian، fouling, cleaning, exchanger area, U و pressure drop موجود نیست.
- publisher PDF در این pass دریافت/تصویرخوانی نشد؛ searchable full-text بررسی و این محدودیت ثبت شد.
- Base/S1 Table 5 source arithmetic mismatch حل نشده است؛ E-2 exergy residual نیز به‌عنوان REVIEW باقی است.

### وضعیت کلی و پوشه بعدی
این پرونده برای استفاده case-study اگزرژی بسته شد، نه برای raw-data validation. بر اساس ترتیب الفبایی پوشه‌های مستقیم `datasets/`، دیتاست بعدی `Canadian-FCC-refinery-2012` است. Phase 1 در سطح کل مخزن همچنان IN_PROGRESS می‌ماند.



## بسته‌شدن ممیزی دیتاست چهارم — Canadian-FCC-refinery-2012 — 2026-12-16

**وضعیت: CLOSED FOR PUBLISHED INDUSTRIAL FCC CASE-STUDY AND CROSS-PINCH REFERENCE; NOT RAW HISTORIAN; NOT FULL INDEPENDENT PINCH REPRODUCTION.**

### خروجی‌های تثبیت‌شده
- منبع اصلی: Natural Resources Canada / CanmetENERGY، گزارش Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit (2012)، با واحد FCC موجود و ظرفیت گزارش‌شده 35,000 BPD؛ نام پالایشگاه/اپراتور در منبع مشخص نیست.
- 15 ردیف Table 1 به همراه شناسه تجهیز، دماها، duty، سمت گرم/سرد و طبقه‌بندی فرایندی/Utility حفظ شد.
- Table 2 به‌صورت پنج سگمنت utility شامل دو بخش sensible و latent تولید بخار ثبت شد؛ Table 3 چهار کلاس DeltaTmin؛ Table 4 اهداف و scope؛ Table 5 پانزده ردیف cross-pinch؛ و سه رکورد نتیجه retrofit بایگانی شدند.
- اختلاط Hot Feed و Tank Feed مطابق اصلاح خود منبع به E1A و E1B جدا نگه داشته شد؛ مجموع duty آن‌ها 22.74 MW است.
- Dutyهای تجمیعی Table 1 بازحساب شدند: furnace 20.34 در برابر 20.3 MW؛ steam 18.43 در برابر 18.4؛ air 19.99 در برابر 20.0؛ cooling water 27.52 در برابر 27.5؛ مجموع sinks برابر 65.94 در برابر 65.9 MW.
- Table 5 row sums: process pinch 9.20؛ steam pinch 9.22 در برابر 9.2؛ air pinch 21.36 در برابر 21.3 MW.
- اختلاف scope آب خنک‌کن در Table 4 (21.3 در برابر 27.5-6.3=21.2 MW) و اختلاف‌های گردکردن در cross-pinch و savings حفظ شدند.
- سه ناسازگاری متنی/نام‌گذاری E11، E6 و Project 2 (E1/E2) با حفظ literalهای خود منبع ثبت شدند.
- نتایج retrofit: Project 1 برابر 5.64 MW و CAD 934,000/y؛ Project 2 برابر 0.91 MW و CAD 143,000/y؛ جمع 6.55 MW و CAD 1.077 million/y در برابر هدف تئوریک 9.2 MW.
- validator قطعی و CI اختصاصی path-triggered ایجاد شد؛ پرونده حقوقی Crown copyright و درخواست clarification شماره 11 با وضعیت DRAFT / NOT SENT ثبت شد.

### محدودیت‌ها
- منبع mCp، mass flow، Cp، U، سطح مبدل، فشار، ترکیب، fouling resistance، cleaning history، pressure drop، tag ID یا time series خام منتشر نمی‌کند.
- منبع row-level مشخص نمی‌کند هر یک از اعداد از اندازه‌گیری، تست، شبیه‌سازی یا design آمده‌اند؛ بنابراین آنها را raw measured data برچسب نمی‌زنیم.
- این پرونده برای case-study صنعتی منتشرشده و cross-pinch comparison مناسب است؛ برای composite curve/heat cascade مستقل و validation مبتنی بر Historian کافی نیست.
- وضعیت حقوقی CSVهای بازساخت‌یافته به‌عنوان adaptation به‌طور قطعی روشن نیست؛ مجوز CC BY یا OGL ادعا نشده و درخواست 11 ارسال نشده است.

### وضعیت کلی
این Gate فقط برای این دیتاست بسته می‌شود. Phase 1 در سطح کل مخزن IN_PROGRESS باقی می‌ماند؛ سایر پوشه‌ها و شکاف‌های Historian باید جداگانه ممیزی شوند.


### راستی‌آزمایی نهایی CI دیتاست Canadian FCC
- GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183 — SUCCESS.
- Job: FCC source-table and energy-target QA — completed success.
- Commit آزموده‌شده: 1524373066f5e9de0e7d451c43875927dc08292f.
- Artifact گزارش CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183/artifacts/16944232382 (ID: 16944232382).
- CI تمام 15 ردیف Table 1، داده‌های Table 2/3/4/5، تجمیع utility، split-feed، نتایج retrofit و فایل‌های audit را کنترل کرد. residualهای گردکردن و اختلاف‌های منبع در خروجی REVIEW حفظ شدند.
- پوشه بعدی در ترتیب الفبایی: continuous-distillation-miniplant-2025. Phase 1 کل مخزن همچنان IN_PROGRESS است.


## ممیزی دیتاست پنجم — continuous-distillation-miniplant-2025 — 2026-12-16

**وضعیت: METADATA_REVIEWED; BINARY_NOT_ACQUIRED; ROW_LEVEL_QA_BLOCKED.** این پرونده هنوز بسته نشده است.

### یافته‌های تأییدشده
- Zenodo v1: DOI 10.5281/zenodo.17628963؛ انتشار 17 نوامبر 2025؛ مجوز CC BY 4.0.
- مقاله توصیف‌کننده: Muraleedharan et al., Scientific Data 13, 1369 (2026), DOI 10.1038/s41597-026-08308-7؛ انتشار 1 اکتبر 2026.
- Zenodo: 28 آزمایش و 630 ساعت؛ متن مقاله 2026: حدود 580 ساعت. این اختلاف باز است و با حدس اصلاح نشده.
- سه سناریوی آزمایشگاهی: تقطیر آب، جداسازی هتروآزئوتروپیک n-butanol/water و تقطیر واکنشی OME.
- داده‌ها در شبکه 30 ثانیه‌ای و تحت شرایط عملیاتی ثابت‌اند؛ startup/shutdown حذف شده؛ timestamps فقط HH:MM:SS هستند و تاریخ تقویمی ندارند.
- سیگنال M103/M203 دبی مستقیم نیست، بلکه از موازنه جرم مخازن بافر مشتق شده؛ برخی سیگنال‌های F-series طبق مقاله قرائت Coriolis هستند.
- PDIC101/201 فشار تفاضلی به‌عنوان proxy سطح reboiler است، نه اندازه‌گیری مستقیم سطح. سیگنال‌های setpoint و actuator نیز نباید measurement نامیده شوند.
- نویسندگان صریحاً fouling، coking، corrosion و دیگر خرابی‌های کند را خارج از دامنه اعلام کرده‌اند؛ dataset برای refinery fouling یا HEN validation نیست.
- ماده‌موازنه نمونه‌ای منبع: 7.9% اتلاف در آب و 6.4% در n-butanol/water؛ این اعداد فقط reported sample-run results هستند، نه اصلاح عمومی همه ردیف‌ها.
- Zenodo فایل ZIP را 3.6MB و MD5 را 9d57e894374486e130ff9885cd741f7e می‌زند؛ snapshotهای ایندکس‌شده Zenodo آمار حجم رکورد را 2.5GB و 263.7MB نشان می‌دهند. تفاوت این ارقام با اندازه فایل فهرست‌شده هنوز حل نشده است.

### Acquisition blocker
فایل ZIP رسمی از این محیط قابل دریافت نشد؛ درخواست binary به دلیل DNS resolution برای zenodo.org شکست خورد. بنابراین فایل خام در GitHub موجود نیست و هیچ hash verification، extraction، file inventory، row count، timestamp QA یا label QA انجام نشده است. مستندات و metadata در GitHub ذخیره شده‌اند؛ binary همچنان pending است.

### CI metadata-only
یک validator و workflow ساخته شده‌اند. CI می‌تواند metadata، scenario scope، direct/derived provenance و label schema را بررسی کند و در نبود ZIP صریحاً BLOCKED چاپ کند؛ PASS این workflow به معنی اعتبارسنجی CSVهای خام نیست.

### وضعیت کلی
این مجموعه فقط یک منبع جانبی برای تست pipeline تحلیل سری زمانی و anomaly detection است و به تعداد پالایشگاه‌ها یا دیتاست‌های صنعتی HEN افزوده نمی‌شود. Phase 1 مخزن همچنان IN_PROGRESS است.
- دیتاست بعدی طبق ترتیب الفبایی: Crude-preheat-train-6H1C-literature-case.


### راستی‌آزمایی CI metadata-only دیتاست پنجم
- GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797 — SUCCESS.
- Job: Mini-plant metadata and optional archive gate — completed success.
- Commit آزموده‌شده: 83862c027e7da722017f6eade10f53fd0009c38c.
- QA artifact: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797/artifacts/16945411359 (ID 16945411359).
- CI چهار دسته کنترل metadata، provenance، label domains و discrepancy register را PASS کرد؛ همچنین صریحاً چاپ کرد: BLOCKED — original ZIP absent; checksum, ZIP, extraction and row-level QA not run.
- این نتیجه وضعیت را از METADATA_REVIEWED فراتر نمی‌برد. Gate خام همچنان OPEN است.


## بسته‌شدن ممیزی دیتاست ششم — Crude-preheat-train-6H1C-literature-case — 2026-12-16

**وضعیت: CLOSED_FOR_LITERATURE_CASE_REPRODUCTION; NOT_INDEPENDENT_REFINERY; NOT_RAW_HISTORIAN.**

### خروجی ممیزی و بازتولید
- منبع اصلی: Osman و Mirghani (2022)، *Processes* 10(12), 2541، DOI 10.3390/pr10122541؛ مقاله مورد را مثال ادبیات پیشین معرفی می‌کند، نه داده‌برداری مستقل جدید.
- زنجیره منبع: مرجع [20] مقاله 2022، Panjeshahi و Tahouni (2008) است؛ همان داده‌ها در پایان‌نامه Ibrahim (2013) نیز بنا بر تصریح مقاله استفاده شده‌اند. مقاله 2008 خودش به منابع عمیق‌تر 1992 و 1990 اشاره می‌کند؛ فایل‌ها و حقوق آن‌ها دریافت نشده و منشأ اولیه کامل هنوز بسته نشده است.
- شبکه پایه: 6 جریان گرم، 1 جریان سرد نفت خام، 6 مبدل فرایندی، 1 کوره و 5 کولر؛ HRAT پایه 35°C.
- Duty مبدل‌های فرایندی 111,980 kW؛ Duty کوره 80,418 kW؛ کولرها 53,536 kW؛ مجموع Utility برابر 133,954 kW؛ مجموع مساحت شش مبدل 6,960 m².
- 7 ردیف شبکه پایه، 7 مرحله گرم‌کردن نفت خام، 11 مسیر Utility، 5 ترکیب مسیر و 160 ردیف پیوست HRAT (80 فرایندی + 80 utility) در GitHub ذخیره شد.
- مقایسه منبع 2008 و 2022 نشان داد CP حاصل از دبی×Cp برای هر هفت جریان با Figure 1 مقاله 2022 منطبق است. ضرایب HGO و ATB اختلاف کوچک دارند؛ BPA اختلاف معنادار +59.6 W/m²K دارد و بدون اصلاح خام ثبت شد.
- دماهای خروجی مبدل فرایندی از دمای خروجی کولر تفکیک شد؛ کنترل CP×DeltaT و موازنه کلی نفت خام مجدداً محاسبه شد.
- اختلاف‌های پیوست حفظ شدند: A4 گزینه4 در HRAT 10/12/14 +4kW؛ A5 گزینه5 در HRAT12 −100kW؛ A6 گزینه1 در HRAT2 −2kW. Dutyهای منفی کولر C1 در گزینه‌های2و4 برای HRAT<10°C به‌عنوان نقاط نامعتبر source-flagged شدند.
- economics برگرفته از نمودارها به‌صورت approximate علامت‌گذاری شد؛ برچسب هزینه Table2 با مبنای سالانه هزینه‌ها ابهام دارد.
- فایل‌های source review، QA، data derivation، availability و licence/attribution ثبت شدند؛ هیچ داده Historian یا fouling ساخته/ادعا نشده است.

### CI نهایی
- GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515 — SUCCESS.
- Job: 6H1C base network, lineage and HRAT appendix QA — completed success.
- Commit آزموده‌شده: 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd.
- Artifact گزارش QA: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515/artifacts/17037643252 (ID 17037643252).
- CI همه 7 ردیف پایه، crosswalk، مسیرها، 80+80 ردیف پیوست، جمع‌ها، negative-duty flags و HRATهای بهینه را کنترل کرد؛ residualها به‌صورت REVIEW در گزارش باقی ماندند.

### محدودیت و وضعیت کلی
این Gate فقط برای بازتولید ادبیات و آزمون HRAT/path-combination بسته است. این مورد یک پالایشگاه مستقل جدید نیست؛ داده خام Historian، تاریخچه Fouling/Cleaning، فشارافت متغیر و تأیید اپراتور پالایشگاه در دسترس نیست. Phase 1 کل مخزن همچنان IN_PROGRESS است.
- پوشه بعدی طبق ترتیب الفبایی فهرست واقعی datasets/ برای مرحله بعد: EU28-Industrial-Waste-Heat؛ بررسی شد و فقط alias برای canonical EU28-industrial-waste-heat-2020 بود.


## بسته‌شدن ممیزی دیتاست هفتم — EPA-2011-Refinery-ICR — 2026-12-17

**Disposition: CLOSED FOR PUBLIC FACILITY / UNIT / ENERGY-CONTEXT AND SCHEMA REVIEW; OPEN FOR EXPANDED SOURCE ACQUISITION. NOT STREAM-LEVEL HEN; NOT RAW HISTORIAN.**

### آرشیو و اعتبار فایل‌ها
- 15 فایل اصلی عمومی EPA در repository تأیید شد: یک ACCDB مربوط به Component 1، سه ZIP مربوط به Component 2 و یازده PDF یادداشت‌های docket.
- Archive validator run 49959101862 — SUCCESS؛ SHA-256، اندازه فایل، امضای PDF/ZIP/ACCDB، docket crosswalk و استخراج‌های Component 3 کنترل شدند.

### Component 1 — شِمای پایگاه Access
- فایل 59,506,688 بایت؛ SHA-256 برابر `3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171` و منطبق با manifest.
- Jackcess 5.0.4 و Java 17؛ فقط read-only.
- 209 جدول، 1,010 تعریف فیلد، 8 نوع داده و صفر خطای inventory.
- فیلدهای زمینه‌ای اصلی: process throughput / steam demand؛ process-heater heat input، operating hours و air preheat؛ boiler/steam generation capacity و steam pressure؛ cooling-water flow/make-up؛ facility fuel consumption.
- هیچ جدول روشن stream-level hot/cold، exchanger/HEN-connectivity یا historian time-series در schema شناسایی نشد.
- هیچ مقدار رکوردی، facility ID یا sample row استخراج نشد. بنابراین این بررسی، schema-level است نه row-level validation.

### Component 3 و مرز داده
- رونویسی فعلی شامل 9 ردیف منتخب از IV-1A/IV-1B و جدول‌های تجمیعی V-1/V-2/V-3 است؛ 9 ردیف نمونه معادل کل 130 submission نیست.
- workbook کامل Component 3، companion spreadsheetهای Component 4، دو ACCDB حجیم Component 2 و screening جداگانه submissions 0064–0069 همچنان باز هستند.
- CBI دریافت، بازسازی یا انتشار نشده است.
- داده کامل HEN، exchanger duty/area/U/pressure drop و raw historian/fouling series در این آرشیو وجود ندارد.

### شواهد و فایل‌های ثبت‌شده
- Schema CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872 — SUCCESS.
- Archive CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862 — SUCCESS.
- خروجی‌ها: `datasets/EPA-2011-Refinery-ICR/component1-schema/generated/`.
- تحلیل علمی: `datasets/EPA-2011-Refinery-ICR/component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md`.
- رکورد master dataset register افزوده شد؛ checklist وظایف باز را صریحاً حفظ می‌کند.

### مرحله بعد
طبق ترتیب الفبایی پوشه‌های واقعی، مورد بعدی `EU28-Industrial-Waste-Heat` است. این یک منبع زمینه‌ای انرژی صنعتی است و باید از داده‌های واقعی پالایشگاهی و stream-level HEN جدا طبقه‌بندی شود.


## ممیزی دیتاست هشتم — EU28 Industrial Process and Waste Heat — 2026-12-17

**Canonical folder:** `datasets/EU28-industrial-waste-heat-2020/`  
**Alias:** `datasets/EU28-Industrial-Waste-Heat/` (فقط README / navigation؛ دیتاست دوم نیست).  
**Disposition:** CLOSED FOR SECTOR-LEVEL WASTE-HEAT / INDUSTRIAL HEAT-PUMP SCREENING; NOT PLANT-LEVEL HEN; NOT RAW HISTORIAN.

### منبع و آرشیو
- Marina, Spoelstra, Zondag و Wemmers، Mendeley Data Version 1، منتشرشده 25 نوامبر 2020؛ DOI: 10.17632/gyxjmvzbx8.1؛ مجوز CC BY 4.0.
- workbook اصلی `Dataset_Industrial_Process_and_Waste_Heat.xlsx` در `datasets/recovered-public/` حفظ شده؛ 83,341 بایت؛ SHA-256 `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`.
- دو worksheet به‌صورت raw cell-grid صادر شده‌اند؛ workbook اصلی تغییر نکرده است.

### پوشش و کنترل عددی
- 213 ردیف منبع در چهار بخش: Paper=40، Chemical=90، Refinery=34، Food and Beverage=49؛ 62 گروه process/product.
- بخش refinery دارای 34 ردیف و 9 گروه فرایندی است؛ این‌ها 34 stream از یک پالایشگاه نیستند.
- در refinery، مجموع process heat در همه دماها 668.426400 PJ/a و waste heat برابر 639.036072 PJ/a است.
- در باند 15–200°C، process heat برابر 219.069864 PJ/a و waste heat برابر 464.890905 PJ/a است.
- تمام دماها/باند 15–200°C جدا نگه داشته شدند. missing markerها و بازه‌های دما به‌صورت source text حفظ شدند.
- مجموع‌های مستقل از 213 ردیف با 5 خلاصه cached formula workbook و preview عمومی تطبیق شدند؛ validator PASS.

### تفسیر علمی
- منبع برای screening حرارت اتلافی بخش‌های صنعتی و ارزیابی فرصت heat-pump مناسب است.
- داده شیمیایی/پالایشگاهی مشخصاً از reboiler و condenser ستون‌های تقطیر می‌آید؛ مجموعه‌ای generic/anonymized و upscaled است و تولید EU28 آن عمدتاً بر آمار 2016 تکیه دارد.
- فاقد مشخصات کامل hot/cold stream، mass flow، Cp، enthalpy curve، exchanger tag/area/U/pressure drop، شبکه HEN، historian timestamps و fouling/cleaning data است.
- بنابراین نباید آن را به‌عنوان 34 stream پالایشگاهی مستقل، یک HEN کامل، یا داده اعتبارسنجی صنعتی استفاده کرد.

### CI و ثبت
- GitHub Actions: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171 — SUCCESS.
- خروجی‌ها و گزارش QA در پوشه canonical ثبت هستند؛ alias فقط به آن ارجاع می‌دهد.
- این منبع یک بار و تحت canonical path به master dataset register افزوده شد؛ P1-04 همچنان IN_PROGRESS چون همه پوشه‌های مخزن inventory/register نشده‌اند. تا این تاریخ 11 منبع canonical در رجیستر مرکزی ثبت شده‌اند.

### مرحله بعد
طبق ترتیب پوشه‌های مخزن، مورد بعدی `IndustryHeat-EU-2026` است؛ این منبع ممیزی و ثبت شد و باید از EU28 dataset و از داده‌های واقعی پالایشگاهی جدا نگه داشته شود.


## ممیزی دیتاست نهم — IndustryHeat-EU v1.2.0 — 2026-12-17

**Disposition: CLOSED FOR EU27 MACRO-LEVEL INDUSTRIAL ENERGY CONTEXT; NOT A REFINERY DATASET; NOT STREAM-LEVEL HEN; NOT RAW HISTORIAN.**

### Source and archive
- منبع: Gjorgievski، Cundeva، Markovska و Duić؛ Zenodo record 22728673؛ نسخه 1.2.0؛ انتشار 12 سپتامبر 2026؛ مرجع زمانی JRC-IDEES 2023؛ CC BY 4.0.
- Version DOI: `10.5281/zenodo.22728673`; concept DOI: `10.5281/zenodo.17414345`.
- شناسه DOI موجود در metadata داخلی اصلی `10.5281/zenodo.17414346` به نسخه 1.0.0 اشاره دارد؛ فایل‌های اصلی بدون تغییر حفظ شده‌اند و citation اصلاح‌شده v1.2.0 در processed قرار دارد.
- ZIP اصلی 79,524 بایت است؛ MD5 برابر `cfbd67e25fb59fd0923f93e5f76b6c13` و SHA-256 برابر `e7766bbedf7cd8c43141a2652bb02f6f8f96b454122dfee581d675a4ec907c30`؛ 62 عضو آرشیو حفظ شده‌اند.

### Coverage and independent checks
- 56 جدول CSV شامل EU27 aggregate و 27 کشور عضو؛ برای هر نوع انرژی 28 جغرافیا.
- هر جدول 7 دسته تقاضا × 12 subsector دارد؛ جمعاً 392 category rows و 4,704 مقدار عددی.
- Process-to-category mapping دارای 313 ردیف است؛ دسته Feedstock در خروجی تقاضای انرژی نهایی/مفید حذف شده است.
- EU27 final energy = 2,222.588337 TWh؛ useful energy = 1,266.026254 TWh.
- Chemicals final energy = 513.096678 TWh؛ useful energy = 299.707184 TWh.
- همه مقادیر finite و non-negative؛ validator و CI run 49938852294 موفق.

### Scientific boundary
- این منبع داده macro-level برای انرژی نهایی و مفید EU27 است؛ شامل petroleum refining به‌عنوان subsector مستقل نیست. Chemicals جایگزین refinery نیست.
- دسته 100–400°C را نمی‌توان با داده حاضر در 200°C شکست؛ استخراج subtotal 15–200°C از آن معتبر نیست.
- فاقد جریان‌های hot/cold پالایشگاه، mass flow، Cp، enthalpy، exchanger، HEN connectivity، historian، fouling یا cleaning است.
- فایل‌های JRC-IDEES 2023 که برای بازسازی کامل mapping/script لازم هستند در Zenodo archive قرار ندارند.

### Evidence and registration
- CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49938852294 — SUCCESS.
- QA report: `datasets/IndustryHeat-EU-2026/QA-REPORT.md`.
- Citation reconciliation: `datasets/IndustryHeat-EU-2026/processed/CITATION-RECONCILIATION.md`.
- Source archive, metadata and outputs are preserved under canonical folder; master dataset register now contains this source once.

### Next dataset
طبق ترتیب پوشه‌های واقعی، مورد بعدی طبق ترتیب پوشه‌ها `Kuwait-refinery-CDU-preheat-train-2021` است.


## ممیزی دیتاست دهم — Kaduna Refinery VDU Pinch Case (2021) — 2026-12-17

**Disposition: CLOSED FOR PUBLISHED PFD-DERIVED 8-STREAM VDU PINCH CASE QA AND ALGORITHM REGRESSION; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION; REUSE RIGHTS REVIEW REQUIRED.**

### Source and stream coverage
- مقاله: Bello و Zangeri (2021)، IOSR Journal of Engineering، 11(8)، Series II، صفحات 20–26؛ منبع ناشر: https://www.iosrjen.org/Papers/vol11_issue8/Series-2/D1108022026.pdf.
- دامنه: VDU پالایشگاه Kaduna در نیجریه. منبع می‌گوید داده‌های ترمودینامیکی از PFD استخراج شده‌اند: چهار hot و چهار cold stream.
- هشت ردیف جدول 1 به همراه Ts/Tt، shifted temperatures، CP اصلی، ΔH چاپی و تبدیل kW/kW-K در مخزن نگهداری شده است.
- انتقال دمایی اولیه ΔTmin=10°C با جابه‌جایی 5 درجه برای hot/cold انجام می‌شود.

### QA و بازسازی
- row-level CP×|ΔT| برای هر هشت stream کنترل شد؛ حداکثر residual = 0.334129%.
- مجموع ΔH سمت hot/cold برابر 77.62/100.82 million kJ/h است و با TDE Table 3 تطبیق دارد.
- همه Qها derived/non-independent هستند؛ مقاله خود Q=CP×(Tt−Ts) را تعریف می‌کند.
- بازسازی heat cascade مستقل با CPهای منتشرشده: ΔTmin=10°C به ترتیب hot/cold برابر 41.313/18.169؛ ΔTmin=25°C برابر 49.668/26.524 million kJ/h. منبع به‌ترتیب 41.26/18.08 و 49.62/26.44 گزارش می‌کند؛ اختلاف‌ها 0.10–0.49% ثبت شده‌اند.
- sensitivity با CP=source ΔH/|ΔT| نزدیک‌تر می‌شود، اما همچنان مستقل نیست، زیرا از همان مقادیر مشتق شده است.
- خروجی‌ها: `validation/VALIDATION-REPORT.md`، `validation/validation-summary.json`، `validation/pdm-target-reconstruction.csv` و `validation/PDM-TARGET-RECONCILIATION.md`.

### Literature discrepancies and caveats
- TAC در ΔTmin=25°C در متن trade-off مقدار 1.662 و در abstract / results / Figure 6 مقدار 1.663 million USD/year است؛ هر دو حفظ شدند.
- تاریخ front matter: Received 10 Aug 2021 / Accepted 05 Aug 2021؛ ناسازگاری زمانی به همان شکل چاپ‌شده ثبت شد.
- مجوز بازنشر صریح در مقاله شناسایی نشد؛ برای انتشار عمومی داده‌های رونویسی‌شده، بررسی حقوقی/مجوز لازم است.
- historian tags/timestamps، uncertainty، compositions، exchanger records/connectivity و fouling/cleaning data در این بسته موجود نیست.

### CI and registration
- CI اولیه stream QA: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49960478279 — SUCCESS.
- CI ترکیبی با heat-cascade: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49960792411 — SUCCESS (workflow included the PDM reconstruction; artifact and outputs were archived). 
- A later duplicate output-commit attempt failed due Git rebase conflicts; generated outputs are present in the repository. Workflow was then revised to upload artifacts without a competing auto-commit step; its new run is pending.
- Master dataset register اکنون شامل این مورد به‌عنوان literature/PFD-derived stream case است؛ صنعتی یا historian validation eligible نیست.

### Next dataset
طبق ترتیب پوشه‌های واقعی، مورد بعدی `Kuwait-refinery-CDU-preheat-train-2021` است.


## ممیزی دیتاست یازدهم — Kuwait CDU Preheat Train / HEN Retrofit — 2026-12-17

**Disposition: CLOSED FOR PUBLISHED CDU HEN / RETROFIT CASE QA; DERIVED CP CORRECTED; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION; NO LONGITUDINAL FOULING DATA.**

### Source and coverage
- مقاله Alhajri et al. (2021)، Case Studies in Thermal Engineering 26, 101030، DOI 10.1016/j.csite.2021.101030، CC BY 4.0.
- Table A3: هشت hot stream و چهار stage از یک مسیر feed سرد؛ این چهار سطر چهار cold stream مستقل نیستند.
- Table A2: 19 exchanger record؛ 10 رکورد Train 1 و 9 رکورد Train 2.
- Appendix Table A1: 16 نقطه liquid-volume / TBP؛ Fahrenheit خام حفظ و Celsius مشتق شده.
- Table1: چهار نقطه utility target؛ Tables3/4: جزئیات retrofit area/cost.
- منبع دو عبارت ظرفیت >400,000 و حدود170,000 bbl/day دارد که scope آن‌ها به‌صورت صریح آشتی داده نشده؛ هیچ‌کدام به‌عنوان throughput قطعی رجیستر نشده‌اند.

### Data QA and corrections
- دو CP مشتق‌شده قبلی با |ΔH|/|ΔT| سازگار نبودند: H8 از0.12810 به0.12795 و C1-HEN1 از0.57921 به0.58020 MW/K اصلاح شد؛ source temperatures/enthalpy تغییر نکردند و مقادیر قدیمی در audit نگهداری شدند.
- مجموع enthalpy سمت hot برابر236.23 MW و چهار crude-feed stage برابر253.67 MW است؛ این دو boundary متفاوت‌اند و closed balance نیستند.
- 19 مبدل با شناسه، مساحت، terminal temperature و load تطبیق شدند؛ مجموع area inventory 8,446 m² و load inventory برابر158.61 MW است، نه closed balance.
- Table3 هزینه‌های ردیف‌ها دقیقاً443,763 USD است؛ additional area دو ردیف E1/E4 هر کدام 1 m² با تفاضل مساحت‌های گرد‌شده اختلاف دارد.
- Table4 مجموع ردیف‌ها1,774,514 USD است در برابر متن1,774,598 USD؛ اختلاف −84 USD حفظ شده و rowهای تکراری E5/E7/E8/E9 deduplicate نشدند.
- crude TBP 16 نقطه و دو سناریوی retrofit نیز ثبت شده‌اند.

### CI and evidence
- CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961913581 — SUCCESS.
- CI اجرای بعد از README: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961945078 — SUCCESS.
- QA report: datasets/Kuwait-refinery-CDU-preheat-train-2021/validation/QA-REPORT.md.
- Cost reconciliation: datasets/Kuwait-refinery-CDU-preheat-train-2021/validation/RETROFIT-COST-RECONCILIATION.md.
- Scientific suitability: datasets/Kuwait-refinery-CDU-preheat-train-2021/SCIENTIFIC-SUITABILITY-REVIEW.md.
- Master dataset register اکنون 11 منبع canonical دارد؛ همه ردیف‌ها به‌صورت 20 ستونی نگهداری می‌شوند.

### Next folder
طبق ترتیب پوشه‌های واقعی، `min-matches-benchmarks` ممیزی و فقط به‌عنوان benchmark الگوریتمی ثبت شد. پوشه `normalized` نقش گزارش/خروجی پردازش مرکزی دارد، نه مجموعه داده مستقل؛ بنابراین مورد بعدی `Nynas-refinery-2011` است؛ این پوشه نیز بررسی و در رجیستر ثبت شد.


## ممیزی دیتاست دوازدهم — Minimum-Matches MUC/MNM Benchmarks — 2026-12-17

**Disposition: CLOSED FOR ALGORITHMIC BENCHMARK AUDIT; NOT A REAL REFINERY DATASET; NOT HISTORIAN; NO SOLVER REPRODUCTION CLAIM.**

### Source and archive
- Upstream: https://github.com/cog-imperial/min_matches_heuristics.
- Pinned revision: `669fd082c747f886c949aacc427f00e80d0c5291`; 18 February 2019; GitHub signature verified.
- Requested primary citation: Letsios, Kouyialis and Misener (2018), *Computers & Chemical Engineering* 113, 57–85; DOI 10.1016/j.compchemeng.2018.03.002.
- Upstream Apache License 2.0 retained; primary literature sources for manually digitized cases must also be cited.

### Inventory and audit
- 51 MUC files, 54 derived MNM files and 18 GAMS files; all 123 source files hashed.
- 48 core cases (26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, 12 Grossmann-random) plus three separate large-scale MUC snapshots.
- 1,537 MUC records parsed; 51 same-name MUC/MNM crosswalks valid, of which six omit one or more unused utility nodes in the reduced MNM model.
- 1,750 temperature-interval residual checks passed; zero recurrence failures; zero MIP structural errors; zero critical flags.
- Three large-scale MNM files 4–6 are generated by the known upstream 80H/80C generator but lack their generated MUC snapshots; do not fabricate these inputs.
- Ten review flags: 6sp1 HU1 direction; two extra numeric fields in 7sp4; three large-scale MUC snapshot gaps; four random GAMS parameter scripts with wall-clock seeds.

### Scientific / reproducibility boundary
- MUC stores generic stream and utility parameters; file format does not specify engineering units, so none were inferred or converted.
- MNM is a derived interval transportation network, not new stream measurements.
- Four GAMS scripts use wall-clock seeds, despite upstream README fixed-seed wording.
- QA parsed and checked source files and the interval recurrence only; no GAMS compile, Python 2.7.6/Pyomo 4.4.1 run, CPLEX/Gurobi run, solver objective or heuristic optimality was reproduced.
- This suite is for MUC/MNM parsers, HEN matching heuristics, interval balance and scaling regression only; exclude from refinery / plant / historian observations and industrial validation counts.

### CI and documentation
- Audit CI [49953005759](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953005759) — SUCCESS.
- Updated provenance CI [49953349492](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953349492) — SUCCESS.
- Scientific review: `datasets/min-matches-benchmarks/SCIENTIFIC-SUITABILITY-REVIEW.md`.
- QA report: `datasets/min-matches-benchmarks/validation/QA-REPORT.md`.
- Master register now contains 12 canonical sources; this benchmark is categorised separately from plant datasets.

### Next dataset
The `normalized/` directory is a central reporting/output area, not an independent benchmark or plant dataset. The next dataset folder is `Nynas-refinery-2011`.


## ممیزی دیتاست سیزدهم — Nynas Refinery Distillation Area — 2026-12-17

**Disposition: CLOSED FOR PUBLISHED AVERAGED DISTILLATION-SECTION STREAM CASE QA; NOT RAW HISTORIAN; NOT FOULING TIME SERIES; STREAM 9 CLASSIFICATION REQUIRES SOURCE CLARIFICATION.**

### Source and coverage
- Gunnarsson و Magnusson (2011)، پایان‌نامه کارشناسی ارشد Chalmers University of Technology، Göteborg؛ منبع: https://publications.lib.chalmers.se/records/fulltext/142245.pdf.
- Table 5 چاپ‌شده در صفحه 22 دارای 22 segment است؛ 15 ردیف Hot و 7 ردیف Cold.
- Normalized roleها 16 hot و 6 cold هستند؛ segment 9 مورد تغییر نرمال‌سازی است: Table 5 آن را Cold می‌نامد، ولی دما 110→45°C، Q=−83 kW و Figure14 رنگ قرمز/نقش hot را نشان می‌دهد. برچسب اصلی حفظ و تعارض باز نگه داشته شد.
- 9 segment 5A/B/C، 10A/B/C و 11A/B/C با HYSYS condensing curves مرتبط‌اند؛ 5B،10B،11B تغییر فاز هستند و از mCpΔT sensible screening خارج شدند.
- Stream 8 specific heating value را از process energy balance می‌گیرد؛ مستقل نیست و از CP-duty screen خارج شد.

### Arithmetic and canonical integration
- 22 سطر source و reconciliation crosswalk شدند.
- 18 سطر eligible پس از حذف سه phase-change segment و stream8.
- 9 ردیف بیش از1% اختلاف و 3 ردیف بیش از5% دارند؛ این موارد consistency flags هستند، نه اثبات خطای اندازه‌گیری.
- هر 22 ID در central canonical mapping موجود است؛ 223 data records total (22 Nynas + 201 other dataset records). یادداشت 190 ردیفی README اصلاح شد.
- بازه زمانی روش: متوسط داده‌های 5 May تا August 2010؛ uncertainty section: متوسط یک ماه تابستان و یک mode. این اختلاف متنی بدون حدس حل‌نشده باقی می‌ماند.
- هیچ timestamps، raw chronological historian records، uncertainty bounds، full composition/property package یا fouling/cleaning series در این transcribed table وجود ندارد.

### CI and records
- Validator: `datasets/Nynas-refinery-2011/validate_nynas_streams.py`.
- Workflow: `.github/workflows/validate-nynas-refinery.yml` (read-only; generated QA outputs uploaded as artifact).
- Scientific review: `datasets/Nynas-refinery-2011/SCIENTIFIC-SUITABILITY-REVIEW.md`.
- QA report and recalculation outputs are generated by CI; status must be based on the actual workflow run, not the mere presence of its file.
- Master dataset register contains 17 canonical source records; benchmark, upstream OPSU, cement-plant fouling, heat-pump and sCO2 gas-cooler cases are classified separately from refinery plant cases.

### Next step
The next actual child directory after Nynas, `Oilfield-treatment-stabilization-2026`, has now been audited. The next directory is `open-data-2022-plus`, a collection manifest with six Zenodo source records; audit it as a collection and then process its constituent datasets individually. Administrative folders such as normalized/recovered-public are not independent datasets.

## ممیزی دیتاست چهاردهم — Oilfield Treatment & Stabilization OPSU — 2026-12-17

**Disposition: CLOSED FOR PUBLISHED-TABLE TRANSCRIPTION AND REPRODUCIBLE ARITHMETIC QA; OPEN FOR AUTHOR WORKBOOK RECONCILIATION; NOT REFINERY; NOT RAW HISTORIAN; NOT FOULING TIME SERIES.**

### Source and classification
- Kaldybayeva et al. (2026), Energies 19(3), 685; DOI https://doi.org/10.3390/en19030685; published 28 January 2026.
- Case is an upstream oil-field separator-type oil preparation and stabilization unit (OPSU), nominally ~4 million tonnes/year; not a petroleum refinery.
- Publisher confirms CC BY; Data Availability Statement says supporting data are available upon request.
- Publisher HTML exposes Tables 1–5; Table 5 economic results have now been transcribed.

### Inventory
- Table 1: 6 process streams (3 hot, 3 cold).
- Table 2: 7 exchanger/utility entries.
- Table 3: 5 evolved-network entries.
- Table 4: 2 energy indicators.
- Table 5: 2 economic scenarios (15%, 21%).

### Independent QA
- CP and stream duty recalculated for all 6 streams; stream 5/6 rounded CP flags preserved.
- Table 2 area recalculation: all 7 entries within 2%; maximum discrepancy 1.6766% (T5).
- Table 3 area recalculation: all 5 entries within 0.01%.
- Stream 4 printed duty “15.373” interpreted as 15,373 kW based on CP×|ΔT|=15,373.05 kW; source string preserved and author confirmation remains open.
- Table 4 capacities appear factor 10 above values implied by annual cost and USD 200/kW-year; this is a hypothesis only. Annual-cost subtraction differs from reported saving by USD 60.
- Hot utility target values differ: 4,074 / 4,076 / 4,076.1 / 4,081.1 kW across sections and inferred interpretation.
- Table 5 NPV: USD 9,458,333 at 15%, USD 6,814,714 at 21%. Results narrative gives USD 9,453,314 and USD 6,810,660; differences USD 5,019 and USD 4,054. Both values preserved.

### CI and repository records
- Validator: datasets/Oilfield-treatment-stabilization-2026/validate_opsu_2026.py.
- Machine report: processed/computed-audit.json; human report: processed/AUTOMATED-QA.md and processed/QA-REPORT.md.
- Scientific review: datasets/Oilfield-treatment-stabilization-2026/SCIENTIFIC-SUITABILITY-REVIEW.md.
- CI runs 50010848189 and 50010813597 — SUCCESS; calculation, artifact upload and output commit steps passed.
- Master dataset register now contains 17 records and 20 columns; OPSU, cement-plant fouling, heat-pump and sCO2 benchmarks remain separate from refinery plant cases.

### Remaining acquisition
Request the author's full-precision stream/HEN workbook, Table 5 economic calculation workbook, and confirmation of Table 4 scale, USD 60 discrepancy and stream 4 notation. Public table QA is complete; source-workbook reconciliation is not.

### Next dataset folder
The open-data-2022-plus collection has now passed acquisition-integrity QA; it contains six distinct Zenodo records and is not one homogeneous dataset. Individual content audits remain open.

## ممیزی مجموعه open-data-2022-plus — 2026-12-17

**Collection acquisition gate: CLOSED — 26/26 files verified against Zenodo source checksums and repository SHA-256. Individual scientific dataset gates remain OPEN.**

- شش رکورد Zenodo و 26 فایل در مجموع 47,515,365 بایت ثبت شده‌اند؛ inventory پوشه raw دقیقاً با manifest منطبق است.
- CI run 50011691100 SUCCESS؛ 26/26 فایل موجود، اندازه‌ها منطبق، SHA-256 و Zenodo source checksum همگی منطبق، صفر acquisition issue.
- پنج رکورد CC BY 4.0 و یک رکورد 14258572 دارای CC BY-NC 4.0 است؛ مجوزها در سطح رکورد جدا نگه داشته می‌شوند.
- رکوردهای collection: 18755474 (fouling experimental)، 14258572 (variable-capacity heat pump)، 6405324 (supercritical CO2 gas cooler)، 14059681 (refinery decarbonization context)، 15862451 (DLR CoBra demonstrator)، 23158813 (IndustryForge plant-level industrial energy/emissions).
- 23158813 در README و data dictionary ناسازگاری version directory / plant row count دارد؛ قبل از استخراج داده refinery باید بررسی شود.
- اصلاح downloader: Zenodo checksum واقعاً verify می‌شود؛ پیش از اصلاح، SHA-256 محاسبه و Zenodo checksum ذخیره می‌شد اما مقایسه نمی‌شد. validator مستقل نیز افزوده شد.
- Collection به‌عنوان یک دیتاست واحد به داده‌های پالایشگاهی اضافه نمی‌شود؛ هر رکورد جداگانه ارزیابی می‌شود.

### Next constituent dataset
اولین منبع برای ممیزی محتوایی طبق اولویت کاربرد پژوهش، Zenodo 18755474 است: داده‌های آزمایشگاهی fouling، افت فشار و دما. Collection-level checksum verification به‌معنی scientific validation نیست.


## ممیزی منبع پانزدهم — Zenodo 18755474: Fouling experiment — 2026-12-17

**Disposition: PASS_WITH_REVIEW_FLAGS FOR STRUCTURAL / TIMESTAMP / NORMALIZATION QA; PHYSICAL MODEL VALIDATION PENDING; NOT REFINERY HISTORIAN.**

- محل آزمایش در METADATA workbookها: Mokrá cement production plant؛ mobile test equipment روی جریان گاز دارای ذرات ساینده.
- 8 فایل خام (7 XLSX + model config text)، 36 sheet.
- 50,900 pressure-drop records و 86,454 temperature-channel records شامل 71 missing numeric cell؛ 86,383 مقدار دمایی عددی.
- 14 pressure sessions با sampling میانه 1 s؛ 13 temperature sessions با sampling 1 s در جلسات اولیه و 10 s در جلسات بعدی.
- 0 duplicate timestamp و 0 non-monotonic step؛ 11 ردیف دما timestamp کامل ندارند.
- 70 pressure reading منفی در SS long-term؛ 2 دمای extreme candidate (32,281.5859°C و 510.3583°C)؛ 2 numeric cell بدون channel header. همه حفظ و flag شده‌اند.
- Sensitivity workbook: 554 nonempty cells، 27 formula cells؛ 13 particle radii و 2 gas-temperature model cases.
- خروجی‌های normalized pressure/temperature، session summary، sensitivity cell audit و unmapped cells در validation/18755474 ذخیره شدند؛ raw files تغییر نکردند.
- CI run 50014998921 SUCCESS؛ 18 count/integrity assertions PASS.
- این منبع برای توسعه مدل fouling ذرات مفید است اما داده cement-plant test rig است؛ SS/TS semantics، sensor calibration، flow, particle loading و cleaning history هنوز نیازمند تأییدند.
- رجیستر مرکزی اکنون 15 رکورد و 20 ستون دارد.
- منبع بعدی طبق ترتیب manifest: Zenodo 14258572 (variable-capacity heat-pump experiments).



## ممیزی منبع شانزدهم — Zenodo 14258572 heat-pump experiments — 2026-12-17

**Disposition: PASS_WITH_SOURCE_DESCRIPTION_DISCREPANCY FOR WORKBOOK STRUCTURE AND 175-ROW TRANSCRIPTION; SENSOR-ACCURACY / COP-SCOP REPRODUCTION OPEN; NOT REFINERY OR FOULING.**

- منبع peer-reviewed: Ortega et al. (2024), Science and Technology for the Built Environment 30(6), 611–625; DOI 10.1080/23744731.2024.2312798.
- Zenodo version DOI 10.5281/zenodo.14258572; license CC BY-NC 4.0 (non-commercial only).
- Workbook دو sheet دارد: B0W35=96 و B0W45=79؛ مجموع 175 test points و دقیقاً مطابق 175 conditions در مقاله.
- توضیح Zenodo می‌گوید 75 experiments؛ این اختلاف metadata در برابر مقاله/workbook ثبت شد و نیازمند clarification است.
- هر sheet هشت charge level از 1.149 تا1.504 kg دارد؛ normalized matrix با forward-fill محدود به همان sheet ساخته شد و raw charge cells حفظ شدند.
- T06 [°C] در تمام 175 ردیف با '-' ثبت شده؛ صفر duplicate full rows.
- داده‌ها steady-state هستند، نه time series؛ متغیرها شامل charge، compressor speed، pressure، temperature، mass/volumetric flow، density، power و pressure drop هستند.
- CI run 50016486954 SUCCESS؛ row count، 8 charge levels per sheet، zero duplicates و 175 missing T06 markers تأیید شدند.
- رجیستر مرکزی اکنون 16 رکورد و 20 ستون دارد.
- منبع بعدی طبق ترتیب manifest: Zenodo 6405324 (supercritical CO2 gas-cooler experiments).



## ممیزی منبع هفدهم — Zenodo 6405324 supercritical CO2 gas cooler — 2026-12-17

**Disposition: PASS FOR 302-ROW STRUCTURE, GROUP COUNTS AND DERIVED INLET/OUTLET DELTAS; SENSOR-UNCERTAINTY AND CORRELATION REPRODUCTION OPEN; NOT REFINERY/FOULING.**

- منبع peer-reviewed: Zendehboudi et al. (2021), International Journal of Heat and Mass Transfer 178, 121641; DOI 10.1016/j.ijheatmasstransfer.2021.121641.
- Zenodo 6405324، یک XLSX با 302 steady-state rows و 14 variable.
- HX groups: HX1=105, HX2=92, HX3=105؛ modes: DHW=106, SH=35, DHW+SH=161؛ pass: onepass=216, twopass=86.
- Zero duplicate rows؛ 2 article footnotes از measurement table جدا شدند.
- derived-deltas.csv شامل CO2/water pressure drop و temperature differences است؛ تمام 302 ردیف هر چهار delta non-negative هستند.
- CI run 50018044750 SUCCESS.
- این منبع برای validation روابط heat-transfer و pressure-drop در sCO2/BPHE مناسب است؛ refinery/fouling data نیست.
- رجیستر مرکزی اکنون 17 رکورد و 20 ستون دارد.
- منبع بعدی طبق ترتیب manifest: Zenodo 14059681 (refinery decarbonization context).


## ممیزی منبع هجدهم — خانواده داده‌های کاهش کربن پالایشگاه‌ها (v3/v11 + مدل) — 2026-12-17

**Disposition: PASS FOR SOURCE ACQUISITION, STRUCTURAL COMPLETENESS AND REFINERY-ID CROSSWALK; OPEN FOR COST-OUTLIER / FIGURE-4 VERSION RECONCILIATION; MODEL STATIC AUDIT ONLY; NOT HEN STREAM DATA.**

- مقاله: Ma et al. (2026), *Nature Chemical Engineering*, 3, 298–310; DOI 10.1038/s44286-026-00394-z.
- Zenodo v3: record 14059681؛ v11: record 18142145؛ model archive: record 18142127. فیلد conceptdoi در metadata رکوردهای Zenodo برای هر سه رکورد 10.5281/zenodo.11200961 را نشان می‌دهد. مقدار 10.5281/zenodo.11200978 که در صفحه‌ها زیر related-work/identifier دیده می‌شود، شناسه مرتبط جداگانه است و نباید با concept DOI اشتباه شود.
- نسخه v11 شامل 7 XLSX و 2 CSV است؛ نسخه v3 جداگانه حفظ شده و هیچ فایل خامی بازنویسی نشده است.
- جدول process-unit emissions دارای 1,062 refinery ID یکتا، 10 region و 10 label پیکربندی است؛ در 9 ستون داده هیچ خانه خالی وجود ندارد.
- refinery IDهای جدول process-unit emissions با Figure 4a برای هر 1,062 ردیف دقیقاً منطبق‌اند. 10 label تفصیلی به labelهای Figure 4a crosswalk شدند؛ مقدار منبعی «Mediumn» در 66 ردیف بدون اصلاح خاموش حفظ و flag شد.
- در مقایسه v3/v11، workbook انتشار process-unit صفر تغییر سلول غیرخالی دارد؛ workbook هزینه فناوری 720 سلول تغییر کرده؛ Figure 4a تعداد 962 سلول تغییر کرده و sheetهای 4d/4g/4j/4m تغییر ساختاری بزرگ دارند. دو uncertainty CSV فقط در v11 اضافه شده‌اند.
- جدول هزینه فناوری 51 سال از 2021 تا 2070 را دارد؛ learning-rateهای منفی ثبت شدند؛ مقدار -0.47758 در ستون نهایی US2020/bbl برای 2022 همراه با افزایش 66.46 به 98.2 دیده می‌شود. چون عنوان فناوری این ستون در export مشخص نیست، تا تطبیق با جدول تکمیلی آن را خطا یا outlier قطعی نمی‌نامیم؛ هیچ مقداری اصلاح یا حذف نشد.
- آرشیو مدل 18142127: ZIP با 54 entry، حجم فشرده 33,619,878 بایت، حجم بازشده 236,471,790 بایت و SHA-256 ثبت‌شده. 13 R script و یک MATLAB source فقط به‌صورت متنی بررسی شدند؛ هیچ کدی اجرا نشد.
- ممیزی ایستا: مسیرهای مطلق Windows، چند ورودی ناموجود/نامنطبق با نام فایل‌های تولیدشده، نبود dependency lockfile و نبود set.seed در اسکریپت‌های stochastic شناسایی شدند. اجرای مدل و بازتولید عددی تا رفع این موارد تأیید نشده است.
- گزارش‌ها: `datasets/open-data-2022-plus/validation/18142145/DATA-QA-REPORT.md` و `datasets/open-data-2022-plus/validation/18142127/MODEL-CODE-REVIEW.md`. CI run 50026754709 SUCCESS؛ workbook profile، static code audit و crosswalk ماشینی 1,062 ردیفی تولید شدند؛ 0 شناسه بدون تطبیق.
- رجیستر مرکزی اکنون 18 رکورد و 20 ستون دارد.
- منبع بعدی طبق ترتیب manifest: Zenodo 15862451 (DLR CoBra high-temperature heat-pump demonstrator)؛ سپس 23158813 (IndustryForge).




## ممیزی DLR CoBra — Zenodo 15862451 — 2026-12-17

**Source review and structural/time QA: PASS. Documentation mismatch, sensor mapping and physical balance: OPEN.**

- منبع رسمی: DLR CoBra High Temperature Heat Pump Demonstrator – Experimental Dataset 2024–2025، DOI 10.82481/cobra.2025؛ 23 روز آزمایش با نمونه‌برداری 1 Hz.
- سه ZIP محلی: 20241125، 20250217 و 20250218؛ مجموع 61,994 ردیف و 16,533,388 سلول؛ صفر خانه خالی. 20 روز دیگر از مجموعه 23 روزه در mirror فعلی نیستند.
- timestamp هر 61,994 ردیف parse شد؛ همه سری‌ها strictly increasing هستند؛ median interval برابر 1 ثانیه؛ هیچ duplicate یا interval غیرصعودی وجود ندارد. یک gap دوثانیه‌ای در 20250217 و سه gap دوثانیه‌ای در 20250218 ثبت شد.
- BFB003-[Kg/s] در هر سه CSV وجود دارد. میانگین‌ها: 0.27234، 0.21625 و 0.00113 kg/s؛ هیچ اصلاحی اعمال نشده است.
- فایل Experiment_description_CoBra20250218.pdf داخل ZIP با CSV تطبیق ندارد: شناسه داخلی CoBra20241218 و تاریخ 18.12.2024 دارد، درحالی‌که timestamp CSV مربوط به 2025-02-18 و Zenodo آن را آزمایش Carnot-battery معرفی می‌کند. این PDF برای segment کردن CSV استفاده نمی‌شود؛ تأیید DLR لازم است.
- P&ID نسخه 2024-10-15 در هر سه ZIP مشترک است؛ متن استخراج‌شده BFB003 را نزدیک flow-control/process-heat extraction نشان می‌دهد، اما نگاشت دقیق مدار باید با تصویر P&ID تأیید شود.
- CI profile run 50028911318 SUCCESS؛ CoBra sensor audit workflow run 50030038555 SUCCESS. خروجی‌ها در validation/15862451 ذخیره شدند.
- رجیستر مرکزی 19 رکورد دارد. گزارش‌ها: SOURCE-REVIEW.md، DATA-QA-REPORT.md، COBRA-TIMESERIES-QA.csv، COBRA-SENSOR-INVENTORY.csv، COBRA-BFB003-QA.csv، COBRA-DOCUMENT-EXTRACTS.md و COBRA-DOCUMENT-ISSUES.csv.
- گام بعد: نگاشت نهایی BFB003 به P&ID، دریافت توضیح صحیح برای 20250218 و محاسبه موازنه انرژی/COP بر اساس فازهای تأییدشده؛ سپس ممیزی علمی IndustryForge، Zenodo 23158813.


## به‌روزرسانی پژوهش — 2026-12-17: مرور ادبیات Fouling
- ماتریس مقایسه‌ای 10 مطالعه درباره رسوب‌گذاری مبدل‌های قطار پیش‌گرم پالایشگاه ایجاد شد: `literature/FOULING-LITERATURE-REVIEW-MATRIX-2026-12-17.md`.
- رجیستر ادبیات به ماتریس پیوند داده شد: `literature/README.md`.
- گزارش جلسه و اقدامات بعدی: `research-management/SESSION-LOG-2026-12-17-FOULING-LITERATURE.md`.
- طبقه‌بندی شواهد: مطالعات مبتنی بر داده عملیاتی واقعی از مطالعات شبیه‌سازی/مدل‌محور تفکیک شدند.
- نکته کلیدی: مقاله Sensors 2025، تعداد 61,170 مشاهده با فاصله 5 دقیقه را برای یک مبدل گزارش می‌کند؛ داده خام فقط با درخواست از نویسندگان قابل دریافت است.
- مطالعه Petroleum Science and Technology با انتشار آنلاین 2024 و شماره 2025 احتمالاً در همان خانواده داده Rijeka قرار دارد؛ تا بررسی lineage به‌عنوان دیتاست مستقل شمرده نمی‌شود.
- مقاله JBTH 2025 داده 57,225 رکورد از 25 مبدل را گزارش می‌کند، اما R²های حدود 0.29 تا 0.30 نیازمند بررسی جدی تعریف هدف و طراحی اعتبارسنجی هستند.
- وضعیت مرور نظام‌مند: IN_PROGRESS؛ جست‌وجوی چندپایگاهی، PRISMA، deduplication و استخراج کامل همه متن‌ها هنوز انجام نشده‌اند.
- وضعیت داده خام: سری زمانی خام 61,170 رکورد Rijeka و سری 1,240 روزه REF-X هنوز در مخزن موجود نیستند؛ هیچ داده مصنوعی به‌جای آن‌ها ساخته نشده است.


## به‌روزرسانی پژوهش — 2026-12-17: استخراج عمیق Rijeka 2025 و Tehran 2012
- گزارش فنی تفصیلی در `literature/DEEP-REVIEW-RIJEKA-2025-TEHRAN-2012-2026-12-17.md` ایجاد و ثبت شد.
- مقاله Sensors 2025 به‌صورت متن کامل ناشر بررسی شد؛ مشخصات یک مبدل TEMA AES، 61,170 مشاهده پنج‌دقیقه‌ای، شش کانال عملیاتی، چهار دسته خوراک و شش ویژگی آزمایشگاهی استخراج شدند.
- نکته مهم: مقاله ویژگی‌های آزمایشگاهی را گزارش می‌کند، اما نقش قطعی همه آن‌ها به‌عنوان ورودی واقعی LSTM/XGB از شرح مدل روشن نیست؛ این ابهام در گزارش حفظ شده است.
- تقسیم داده Rijeka: 5,000 نمونه اول برای baseline (4,000 train / 1,000 validation) و 1,000 نمونه بعدی برای مشاهده آغاز انحراف. بخش دوم آزمون متعارف دقت رگرسیون نیست؛ برای مشاهده شروع fouling استفاده شده است.
- شاخص Rf در Rijeka از اختلاف معکوس ضرایب انتقال حرارت تمیز و کثیف محاسبه می‌شود؛ بنابراین برچسب مستقل اندازه‌گیری‌شده نیست، بلکه خروجی مشتق‌شده از مدل دمای خروجی است.
- RMSE تقریبی LSTM: حدود 0.3 K برای خروجی سرد و 0.8 K برای خروجی گرم؛ R² حدود 0.99 گزارش شده است. در استقرار بلندمدت، انحراف hot-side تا حدود 27 K گزارش می‌شود.
- مطالعه Tehran 2012: مبدل صنعتی در CDU پالایشگاه تهران با ظرفیت اعلام‌شده 120,000 بشکه در روز، دو پوسته 6 متری سری، پنج سیگنال اندازه‌گیری‌شده و نمونه‌برداری دوساعته. MRE آموزش 6.61% و پیش‌بینی 8.06%؛ پیش‌بینی نرخ رسوب در افق 50 ساعت با MRE حدود 8%.
- جزئیات کامل تعداد ردیف‌ها و بازه تقویمی Tehran از رکورد ناشر/متن قابل دسترسی تأیید نشد؛ عمداً عددی ساخته نشده است.
- مقایسه روش‌شناختی: Rijeka clean-state virtual sensing را نشان می‌دهد؛ Tehran moving-window adaptive ANN را. برای مهراس این دو به‌صورت دو لایه مکمل پیشنهاد شده‌اند، نه یک مدل واحد.
- وضعیت مرور ادبیات همچنان IN_PROGRESS؛ بررسی متن کامل Tehran، تأیید lineage مطالعه 2024/2025 Rijeka و اخذ داده خام هنوز باز است.


## تکمیل بررسی lineage مطالعات Rijeka — 2026-12-17
- رکورد ناشر مقاله Petroleum Science and Technology با DOI 10.1080/10916466.2024.2399738 بررسی شد.
- این مقاله با Sensors 2025 نویسندگان مشترک، سپاسگزاری از INA/MOL Rijeka، روش پیش‌بینی دمای خروجی تمیز و افت اثربخشی حدود 20% مشترک دارد.
- هم‌پوشانی دقیق ردیف‌ها/تگ‌ها/بازه زمانی هنوز اثبات نشده است؛ بنابراین این دو مقاله فعلاً یک خانواده شواهد صنعتی بالقوه هم‌پوشان شمرده می‌شوند، نه دو دیتاست مستقل.
- مقاله مرتبط دیگری از همین گروه در Heat Transfer Engineering 2022 شناسایی شد: DOI 10.1080/01457632.2021.2016149؛ برای بررسی بعدی در صف قرار گرفت.
- ماتریس ادبیات و گزارش فنی عمیق به‌روزرسانی شدند.


## Rijeka fouling literature lineage update — 2026-12-17

- Added a dedicated review: `literature/DEEP-REVIEW-RIJEKA-2022-2025-LINEAGE-2026-12-17.md`.
- Reviewed the publisher record/abstract for Ujević Andrijić et al. (2022), DOI 10.1080/01457632.2021.2016149. It confirms refinery historian temperatures and flows, NTU, neural-network and NFIR methods, and INA/MOL Rijeka acknowledgement.
- Rechecked the 2025 Sensors full text: one TEMA AES exchanger, 61,170 observations at 5-minute cadence, slightly more than seven months, six process channels, four crude categories and six laboratory properties.
- The 2025 paper cites the 2022 study as its NTU-method source. Shared refinery and authors strongly support one related evidence family; exact row-level reuse by the 2022 and 2024/2025 Petroleum Science papers remains unverified.
- Literature matrix updated with FOU-11 and explicit non-independence caution. Do not count the Rijeka papers as three independent industrial datasets.
- Raw Rijeka historian data remain unavailable in the repository; the 2025 paper says data are available on request. No synthetic replacement has been created.
- Next: obtain 2022 and Petroleum Science full texts, compare asset tags/cycle dates, and request a tag dictionary and anonymized historian extract from the corresponding authors.


## Supplementary Rijeka research chronology — 2026-12-17

- Created `literature/RIJEKA-FOULING-RESEARCH-CHRONOLOGY-2020-2025-2026-12-17.md`.
- Added FOU-12 for the Petroleum Science and Technology article: moving-window NN, continuous process/laboratory data, INA/MOL Rijeka acknowledgement, abstract-level performance metrics. Exact dataset identity remains unresolved.
- Located a 2022 conference abstract on neural soft-sensing of unmeasured inlet temperatures for two serial exchangers E005A/E005B; this multi-exchanger scope must not be conflated with the one-exchanger 2025 Sensors case.
- Located a 2023 conference abstract comparing NTU and NN across CDU preheat-train monitoring, with fouling trend from overhaul to process stop.
- Located metadata for a 69-page 2024 master's thesis on industrial exchanger fouling prediction using machine learning; full text acquisition/review remains open.
- Matrix now includes FOU-12 and explicit scope cautions. Research chronology and links verified in repository after commit.


## 2022 E005A/E005B conference poster extraction — 2026-12-17

- Full abstract and graphical summary were extracted from the official XIV Meeting of Young Chemical Engineers Book of Abstracts (printed page 43).
- The poster explicitly shows two serial crude-oil preheat exchangers E005A/E005B and describes NN estimation of unmeasured hot-stream inlet temperatures using surrounding known variables, exchanger design equations and crude-oil physicochemical properties, followed by fouling-factor trend estimation.
- Graph axis spans approximately 0–60,000 minutes. It is not a verified raw row count, sampling cadence or complete observation period.
- Refinery identity, exact tag mapping, feature list, data period and validation split are not provided. This poster must remain separate from the single-exchanger 61,170-row Sensors 2025 dataset pending lineage proof.
- Added FOU-13 to literature matrix and expanded research chronology. Thesis full text remains unavailable through the public CroRIS record; only 69-page bibliographic metadata and Croatian abstract are verified.


## به‌روزرسانی ممیزی ادبیات و داده صنعتی — 2026-12-17 (Preem / US / E-03)

- مقاله کامل Ishiyama et al. (2017) بررسی شد: دو مطالعه موردی واقعی شامل Preem Göteborg (گروه‌های E45، E5AB، E50ABC با داده‌های دما، دبی و افت فشار) و یک مبدل در پالایشگاه ناشناس آمریکا با سه سال تاریخچه عملکرد و رخدادهای شست‌وشو.
- برای مطالعه Preem، E45 حدود 1500 لوله در هر پوسته و چهار پاس لوله‌ای دارد؛ جزئیات نمونه‌برداری/تعداد ردیف‌ها و فایل خام منتشر نشده است.
- مطالعه آمریکا پنج رویداد تمیزکاری را مستند می‌کند: hydroblasting و gas-oil wash در بازه 2006 تا 2009؛ کاهش اثربخشی شست‌وشوهای متوالی در مقاله تحلیل شده است.
- پرونده تفصیلی: `literature/INDUSTRIAL-FIELD-DATA-AND-E03-AUDIT-2026-12-17.md`.
- پروژه عمومی E-03 از مخزن BITS Pilani بررسی شد. README حدود 64,000 ردیف می‌گوید، اما خروجی نوت‌بوک 6,400 ردیف است؛ CSV خام در مسیرهای بررسی‌شده موجود نیست و LICENSE ندارد.
- ممیزی نوت‌بوک نشان داد HEPR از دبی × Cp × ΔT / design duty محاسبه می‌شود، اما همان متغیرها در ورودی مدل قرار دارند؛ split و KFold نیز shuffle شده‌اند. بنابراین دقت بالای گزارش‌شده شاهد پیش‌بینی آینده رسوب نیست. این پرونده برای اعتبارسنجی supervised fouling رد شد تا داده، مجوز و هدف مستقل ارائه شوند.
- طبقه‌بندی Loyola-Fuentes 2018 و 2019 اصلاح شد: هر دو روش reconciliation/fouling-model را روی داده‌های شبیه‌سازی‌شده آزموده‌اند، نه raw historian مستقل.
- ماتریس ادبیات با شناسه‌های تکمیلی FOU-30 تا FOU-33 و README به‌روز شد.
- هیچ فایل خام پالایشگاهی جدید دریافت نشده است. Phase 1 و Phase 2 همچنان IN_PROGRESS؛ اعتبارسنجی مستقل صنعتی همچنان انجام نشده است.

## جلسه کاری افزوده — 2026-12-17: inventory، مرور نظام‌مند و lineage الجزایر

- snapshot مرجع: commit 1e02fc5eb1a95487da5a1ea6168130c62412bb06؛ tree کامل و بدون truncation.
- inventory: 1,062 فایل، 210 directory entry، 511,536,369 بایت (487.84 MiB) و 43 پوشه سطح اول در datasets.
- طبقه‌بندی محافظه‌کارانه مبتنی بر پسوند: 885 فایل متن، 72 باینری شناخته‌شده و 105 فایل .dat مبهم؛ این تشخیص byte-level همه محتواها نیست.
- سه گروه exact duplicate با Git blob SHA یکسان ثبت شد؛ شش مسیر در مجموع؛ هیچ فایلی حذف یا ادغام نشد.
- validator مستقل و workflow اختصاصی برای صحت داخلی snapshot اضافه شدند؛ اجرای CI باید جداگانه بررسی شود.
- خانواده شواهد Algiers شامل پنج انتشار در سه cluster تجهیز/زمان ثبت شد؛ دو مقاله 2025 همان E101 CBA و دوره 290 روزه را گزارش می‌کنند اما row-level identity هنوز اثبات نشده است.
- مغایرت flow ranges و مبنای واحد RFC با reciprocal-U و kW ثبت شد؛ هیچ تبدیل یا اصلاح حدسی اعمال نشد.
- دو مرور نظام‌مند 2026 از نظر محدوده، query و معیارهای ورود/خروج مقایسه شدند؛ شمارش 43 و 51 مطالعه با هم جمع نشده است.
- درخواست داده و clarification برای E101 CBA آماده شد؛ وضعیت DRAFT / NOT SENT باقی است.
- raw historian الجزایر دریافت نشده و اعتبارسنجی مستقل صنعتی انجام نشده است.

- پوشش مستندات 47 پوشه سطح اول datasets در FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv در snapshot فعلی main ثبت شده است؛ این فقط ممیزی وجود فایل‌های مستندات است، نه تأیید علمی یا بستن همه بررسی‌ها.

## جلسه کاری افزوده — 2026-12-17: PINCHCO Case 24 source re-extraction and benchmark QA

- منبع اصلی 21 صفحه‌ای PINCHCO بازبینی شد؛ Tables 24.1–24.4 و Figure 24.5 بازاستخراج و به CSVهای مستقل تبدیل شدند.
- 13 stream (11 hot/2 cold)، دو utility، 18 ردیف Table 24.3، 15 ردیف reduced-grid و 23 رکورد نتایج شبکه ثبت شدند.
- بیشینه اختلاف (mCp\Delta T-Q) برابر 0.05 kW؛ aggregate process/utility balance برابر −0.02 kW.
- utility cost = 2,123.4398، area/investment = 1,161.9167 و TAC = 3,285.3565 kUSD/y؛ با اعداد Table 24.2 در precision چاپی منطبق‌اند.
- CI Case 24 با run 50046880287 با نتیجه SUCCESS اجرا شد.
- P1-12 بسته شد؛ P7-02 عمداً باز ماند، زیرا بازسنتز مستقل match-level و اثبات global optimality انجام نشده است.
- Case 24 به‌عنوان steady-state HEN benchmark ثبت شد؛ نه historian، نه fouling dataset و نه industrial validation.


## جلسه کاری افزوده — 2026-12-17: ممیزی منبع پنج‌ساله Polish CDU (2018)

- مقاله اصلی Trafczynski, Markowski & Urbaniec (2018)، DOI: 10.3303/CET1870321، از متن کامل ناشر بازبینی شد.
- منبع یک CDU لهستانی با ظرفیت 220 kg/s و خوراک REBCO را توصیف می‌کند؛ سه پیش‌گرم‌کن E25، E09 و E05 بررسی شده‌اند.
- دو پنجره عملیاتی دقیق ثبت شد: 2006-08-15 تا 2009-05-07 و 2009-06-10 تا 2011-10-04؛ مبدل‌های منتخب در فاصله بین دو دوره تمیز شده‌اند.
- 11 رکورد شواهد منبع‌دار در `datasets/Polish-CDU-26-exchanger-fouling-2018/source-evidence.csv` ثبت شد. ارقام دقیق متن، مقادیر تقریبی نمودار و گزاره‌های کیفی برچسب جداگانه دارند؛ هیچ سری زمانی خام یا مصنوعی ساخته نشد.
- یافته‌های کلیدی متن: E25 حداکثر Rf برابر 0.00100 و 0.00075 m²K/W در دو دوره؛ E09 در دوره اول نزدیک 0.0005 و تقریباً تخت؛ E05 در دوره اول تا حدود 0.009 m²K/W افزایش یافته است.
- روش مقاله Rf را از Uf و Uc محاسبه می‌کند؛ دیواره، سرعت و تنش برشی نیز محاسباتی‌اند، نه کانال‌های مستقیم حسگر fouling.
- ارتباط شبکه‌ای با خانواده 26 مبدلی لهستانی قوی است؛ هم‌پوشانی دقیق ردیف/تاریخ با آرشیو سه‌ساله 2021/2023 هنوز معلوم نیست.
- فایل‌های README، QA، CSV و validator اضافه شدند؛ رجیستر مرکزی به‌روز شد و workflow اختصاصی CI ایجاد شد.
- وضعیت پذیرش: شواهد صنعتی منبع‌دار پذیرفته شد؛ raw historian، complete HEN export و independent raw-data validation تأیید نشده‌اند.


## جلسه کاری افزوده — 2026-12-17: ممیزی INA/MOL Rijeka و lineage مطالعات Preem/INA

- ممیزی عمومی 2025 Sensors (DOI 10.3390/s25164936) انجام شد؛ منبع از یک مبدل صنعتی در زمینه CDU preheat train پالایشگاه INA/MOL Rijeka یاد می‌کند.
- مقاله 61,170 رکورد با فاصله نمونه‌برداری 5 دقیقه، شش کانال فرایندی و کمی بیش از هفت ماه کارکرد پس از overhaul گزارش می‌کند؛ 5,000 رکورد آغازین initiation/clean و 1,000 رکورد بعدی blind test هستند.
- چهار نوع نفت خام A تا D و خواص آزمایشگاهی شامل چگالی، BSW، آسفالتین، نیتروژن، نمک و آب گزارش شده‌اند؛ فایل‌های آزمایشگاهی زمان‌مند عمومی نیستند.
- فایل PDF مقاله از قبل در `datasets/raw-public-binaries/Papers/Rijeka-fouling-2025/sensors-25-04936.pdf` موجود است؛ این PDF داده خام Historian نیست.
- داده اصلی طبق Data Availability Statement فقط از نویسندگان متناظر و به درخواست قابل دریافت است؛ هیچ دریافت/تماس نویسنده‌ای در این ممیزی ادعا نشده است.
- مطالعات 2022 و 2025 دیگر که INA/MOL Rijeka را acknowledgements می‌کنند به‌عنوان lineage مرتبط ثبت شدند؛ هم‌پوشانی دقیق asset/time/rows اثبات نشده و به‌عنوان دیتاست مستقل شمرده نمی‌شوند.
- پوشه `datasets/INA-MOL-Rijeka-2025/`، گزارش QA، رجیستر 16 شواهد منبع‌دار و validator اضافه شدند؛ رجیستر مرکزی و گزارش وضعیت دریافت به‌روزرسانی شد.
- نتیجه پذیرش: شواهد صنعتی منبع‌دار پذیرفته؛ داده خام، ردیف‌به‌ردیف، مجوز استفاده از historian و اعتبارسنجی مستقل همچنان باز است.


## ممیزی و ثبت ژاپن — چهار پالایشگاه، ۳۱ مجموعه داده گزارش‌شده — 2026-12-17

- منبع: Kansha et al. (2022), Chemical Engineering Transactions 94, 937–942, DOI 10.3303/CET2294156.
- چهار شرکت صنعتی در مقاله acknowledgement شده‌اند: Cosmo Oil، ENEOS، Idemitsu Kosan و Taiyo Oil؛ چهار سایت A تا D ناشناس‌اند و نگاشت شرکت به سایت منتشر نشده است.
- Table 1 تعداد ۳۱ data set گزارش می‌کند: A=14، B=12، C=3، D=2. این اعداد تعداد ردیف خام، تعداد مبدل یا ۳۱ پالایشگاه مستقل نیستند.
- متغیرهای فرایندی به‌صورت کلی دماهای ورودی/خروجی و دبی‌ها هستند؛ U و Rf مشتق می‌شوند؛ Psum حجم تجمعی نفت خام فرآوری‌شده از آخرین تمیزکاری است.
- دو تعریف Rf (متعارف 1/U−1/U0 و تقریب مقاله 1/U) جدا نگه داشته شدند. مدل Rf=a·Psum+b و آستانه منتشرشده ثبت شد.
- اعتبارسنجی زمان تمیزکاری فقط روی هفت مورد آستانه‌گذر از سایت A انجام شده؛ تعمیم بین‌پالایشگاهی اثبات نشده است.
- بسته مستندات: `datasets/Japan-four-refineries-2022/` شامل README، ledger شواهد ۳۵ ردیفی، QA report و validator؛ workflow اختصاصی CI افزوده شد.
- وضعیت داده خام: فایل CSV، timestamp، cadence، row count هر سری، tag dictionary و cleaning work orders در مقاله منتشر نشده‌اند؛ داده خام دریافت/ذخیره نشده؛ درخواست نویسنده/شرکت ارسال نشده است.
- وضعیت ممیزی: CLOSED_FOR_PUBLISHED_EVIDENCE_AUDIT؛ RAW_DATA_ACQUISITION_OPEN. این پرونده برای بازبینی شواهد مقاله بسته است، نه برای اعتبارسنجی خام یا cross-site.
- گام بعدی: ادامه به پرونده بعدی طبق ترتیب رجیستر؛ raw-data access و مجوز استفاده از داده ژاپن به‌عنوان پیگیری باز باقی می‌ماند.


## ممیزی مجموعه برزیل ۲۰۲۵ — 2026-12-17

- منبع: Soares et al. (2025), JBTH 8(4), 363–369, DOI 10.34178/jbth.v8i4.523.
- مقاله یک پالایشگاه ناشناس در جنوب‌شرق برزیل، ۲۵ مبدل پوسته‌ولوله در ۷ شاخه A–G، بازه 2014-09-01 تا 2021-07-25 و ۵۷٬۲۲۵ رکورد در CSV را گزارش می‌کند. شمار رکوردها فقط ادعای مقاله است و با فایل خام مستقل تأیید نشده است.
- پوشه `datasets/industrial-refinery-fouling/BRAZIL-CDU/` دارای evidence ledger با ۴۵ ردیف، QA report و validator است؛ workflow اختصاصی CI اضافه شد.
- متغیرهای گزارش‌شده: دماهای ورودی/خروجی سیال گرم و سرد، دبی‌های دو طرف، ضرایب کلی انتقال حرارت عملیاتی و Rf. تعریف/واحد دقیق Rf و schema کامل منتشر نشده است.
- ریسک‌های روش‌شناختی ثبت‌شده: scaling پیش از split؛ نبود split زمانی مستند؛ توالی ورودی LSTM/Hybrid با بعد زمانی ۱ در خلاصه مدل؛ احتمال circularity بین U و Rf که هنوز اثبات نشده؛ حذف Rf≤0 بدون شمارش/ردیف‌های حذف‌شده.
- نتایج R² منتشرشده: DNN=0.3049، LSTM=0.29458، Hybrid=0.29720؛ این نتایج اثبات‌کننده تعمیم زمانی یا بین‌مبدلی نیستند.
- داده خام CSV، cadence، row allocation هر مبدل، timestamps/timezone، تگ‌ها، واحدها و cleaning log در دسترس عمومی نیستند؛ هیچ داده خامی دریافت یا تولید نشده است.
- وضعیت: CLOSED_FOR_PUBLISHED_EVIDENCE_AUDIT؛ RAW_DATA_ACQUISITION_OPEN؛ TEMPORAL_VALIDATION_NOT_DEMONSTRATED.


## تکمیل ممیزی‌های باقی‌مانده و اصلاح lineage — 2026-12-17

- برزیل: CI نهایی موفق شد؛ run `50066649220` با conclusion=success. اجرای قبلی `50066594207` به علت assertion نادرست در validator شکست خورد و نسخه اصلاح‌شده در run نهایی موفق شد.
- ژاپن: validator اصلاح شد؛ run نهایی `50066473857` با conclusion=success. run اولیه شکست داشت و به‌عنوان اجرای ناموفق تاریخی باقی می‌ماند.
- اصفهان/EORC: ممیزی lineage 2013/2015/2017/2018/2019 قبلاً در مخزن موجود بود. بازبینی ناشر DOI مقاله 2013 را به‌طور قطعی `10.1016/j.applthermaleng.2012.08.025` تأیید کرد؛ DOI اشتباه در نسخه قبلی گزارش اصلاح شد. مقاله 2015 نیز به مشخصات کامل *Applied Thermal Engineering* 89, 783–794 با DOI `10.1016/j.applthermaleng.2015.06.045` اصلاح شد. در بررسی ناشر، اطلاعیه رسمی retract پیدا نشد؛ برچسب مبهم یک نمایه ثالث مبنای اعلام retraction قرار نگرفت.
- Normandy/Grandpuits: ممیزی دو سایت از قبل وجود داشت. cross-check کتابشناختی اضافه شد: نسخه کنفرانسی 2019 و نسخه ژورنالی Ishiyama et al. (2022), DOI `10.1080/01457632.2021.1963542` دو نسخه از یک خانواده مطالعاتی‌اند، نه دو دیتاست مستقل.
- رجیستر اصلی اکنون رکوردهای صریح EORC/Esfahan و TOTAL Normandy/Grandpuits را نیز دارد؛ هر دو به‌عنوان evidence case ثبت شده‌اند، نه raw historian datasets.
- محدودیت مشترک: هیچ‌یک از این سه خانواده (ژاپن، برزیل، EORC، Normandy/Grandpuits) با صرف انتشار مقاله تبدیل به داده خام قابل آموزش یا اعتبارسنجی مستقل نمی‌شود؛ raw historian و حقوق استفاده همچنان باز هستند.


## آغاز یکپارچه‌سازی canonical و ممیزی سازگاری داده‌ها — 2026-12-17

- درخت مخزن در snapshot بررسی‌شده شامل 1,121 فایل tracked بود؛ اسناد schema و pipeline قبلی پیش از افزودن استاندارد جدید خوانده شدند.
- خروجی موجود `datasets/processed/quality-and-normalization/` شامل 16,705,742 ردیف long-form در 17 shard فشرده است؛ manifest دارای SHA-256 هر shard است. این خروجی staging با حفظ source coordinates است و گزارش موجود صراحتاً آن را physically harmonized engineering dataset نمی‌داند.
- قرارداد canonical نسخه 1.0 در `research-management/CANONICAL-DATA-INTEGRATION-CONTRACT-v1.json` و شرح کامل در `CANONICAL-DATASET-SCHEMA-AND-INTEGRATION-v1.md` ثبت شد.
- ماتریس یکپارچه‌سازی خانواده‌های fouling در `FOULING-DATASET-INTEGRATION-MATRIX-v1.csv` ایجاد شد: INA/Rijeka، Brazil CDU، Japan four refineries، EORC Esfahan، TOTAL Normandy/Grandpuits و REF-X.
- هیچ‌یک از این شش خانواده در وضعیت فعلی واجد شرایط ادغام در یک cohort مشترک fouling time-series نیستند؛ این تصمیم از فقدان raw row-level data، ابهام در تعریف Rf، اختلاف temporal grain یا ترکیب داده measured/derived/reported ناشی می‌شود.
- validator قطعی `scripts/validate_canonical_integration_contract.py` و workflow اختصاصی `.github/workflows/validate-canonical-integration-contract.yml` افزوده شدند.
- جزئیات، محدودیت‌ها و گام‌های بعدی در `research-management/CANONICAL-INTEGRATION-STATUS-2026-12-17.md` ثبت شده است.
- وضعیت: قرارداد metadata/provenance ایجاد شده؛ ادغام ردیفی عمومی انجام نشده؛ CI جدید در انتظار نتیجه نهایی هنگام ثبت این یادداشت است.


## اصلاح اعتبارسنجی canonical، ممیزی shardها و بازبینی انرژی جریان‌ها — 2026-12-17

- علت شکست CI قرارداد canonical مشخص شد: ردیف EORC در CSV به‌علت متن غیرساختاریافته در ستون شمارش تجهیزات، یک ستون اضافی ایجاد کرده بود؛ ردیف اصلاح و اعتبارسنج به کنترل واژگان منشأ و فیلدهای اجباری ارتقا یافت.
- اسکریپت ممیزی کامل ۱۷ shard اضافه شد: بررسی وجود فایل، اندازه فشرده، SHA-256، سلامت gzip، هدر، عرض ردیف، تعداد ردیف و پیوستگی بازه‌های index. فایل ترکیبی 42 MB که در manifest ثبت نشده، به‌عنوان legacy/unmanifested علامت‌گذاری شد و مرجع authoritative محسوب نمی‌شود.
- بازبینی کد نشان داد غربال انرژی قبلی، فازهای تغییر فاز و داده‌های آنتالپی‌محور را بدون توجه به provenance با رابطه ثابت Cp·ΔT می‌سنجید. اکنون Nynas 5B/10B/11B و stream 8 از این آزمون ساده خارج و not_testable می‌شوند.
- Nynas 10C/11A/11C، به‌دلیل Cp مشتق‌شده از قطعات شبیه‌سازی condensing curve، در صورت اختلاف بالا به review می‌روند، نه fail اندازه‌گیری. این با گزارش scientific suitability همان مجموعه سازگار است.
- خروجی انرژی 223 جریان اکنون: 207 pass، 10 review، 2 fail، 4 not_testable. دو fail باقی‌مانده: PINCHCO Case 23 C10 و Zawiya 2022 C-1 که اختلاف منبعی مستند دارند. Zawiya C-2 نیز به‌دلیل اختلاف نسخه 2022 با نسخه‌های 2024/2026 در review می‌ماند.
- فایل توضیح استثناها: `datasets/processed/quality-and-normalization/ENERGY-BALANCE-EXCEPTIONS-REVIEW.md`.
- validator مستقل انرژی: `scripts/validate_refinery_stream_energy_balance_audit.py`.
- وضعیت CI پس از این اصلاحات باید در اجرای جدید بررسی شود؛ نتیجه قبلی CI به‌عنوان شکست تاریخی نگهداری می‌شود.


## تکمیل مستندات لایه staging و گیت‌های یکپارچه‌سازی — 2026-12-17

### وضعیت لایه staging
- مسیر اصلی: `datasets/processed/quality-and-normalization/`.
- خروجی authoritative: 16,705,742 ردیف source-cell در 17 فایل gzip که در `normalized-observations-manifest.json` ثبت شده‌اند. هر ردیف یک سلول غیرخالی منبع است، نه یک مشاهده عملیاتی.
- inventory فعلی: 88 sheet/table در شش کلاس منبع؛ مجموع 185,516 ردیف داده منبع و 1,950 ستون جمع‌شده در سطح sheet/table. این اعداد شمارش inventory هستند و معادل تعداد مشاهدات یکتای فرایندی نیستند.
- پوشش workbook: 84 sheet بررسی شده؛ 21 sheet به‌علت سقف استخراج ناقص‌اند؛ حداقل 201,579 سلول غیرخالی در لایه staging وارد نشده است.
- سقف استخراج: 5,000 سلول غیرخالی برای هر sheet در workbookهای مستقیم و 200 سلول برای هر sheet داخل ZIP؛ CSVها طبق pipeline کامل خوانده می‌شوند.
- فایل `normalized-observations-long.csv.gz` در manifest نیست و legacy/unmanifested باقی می‌ماند؛ 17 shard manifest-backed مرجع authoritative هستند.
- این staging به‌علت واحدهای تأییدنشده، طبقه‌بندی heuristic، دامنه‌های فیزیکی متفاوت و پوشش ناقص، برای آموزش مستقیم مدل تأیید نشده است.

### مستندات اضافه/به‌روزشده
- `datasets/processed/quality-and-normalization/README.md`: راهنمای پوشه و مسیرهای بازتولید.
- `PIPELINE-METHODS-AND-LIMITATIONS.md`: الگوریتم استخراج، دامنه منابع، نمونه‌برداری، خروجی‌ها، محدودیت‌ها و قواعد استفاده.
- `STAGING-DATA-DICTIONARY.md`: تعریف فیلدهای 9گانه و واژگان provenance.
- `REPORT.md`: نتایج و تفسیر علمی/مهندسی به‌روزرسانی شد.
- README اصلی مخزن به مستندات staging و قرارداد canonical پیوند خورد.
- رکورد `REPO-WIDE-SOURCE-CELL-STAGING-2026-12-17` در `MASTER-DATASET-REGISTER.csv` اضافه شد.

### گیت انرژی جریان‌ها
- ممیزی 223 ردیف: 207 pass، 10 review، 2 fail و 4 not_testable.
- pass فقط به معنی سازگاری حسابی Cp·ΔT در تلورانس تعیین‌شده است؛ اعتبارسنجی مستقل تجهیزات یا داده‌های plant نیست.
- دو مغایرت عمده PINCHCO Case 23/C10 و Zawiya 2022/C-1 بدون اصلاح خودکار مقادیر منبع حفظ شده‌اند.
- استثناهای تغییر فاز/تراکم و موارد مشتق‌شده طبق `ENERGY-BALANCE-EXCEPTIONS-REVIEW.md` مدیریت می‌شوند.

### IndustryForge 2023 — refinery context
- نسخه آرشیوی بررسی‌شده: `2023_20261003-1738`، رکورد Zenodo 23158813.
- CI آرشیو و Parquet در run `50074973482` با وضعیت completed/success تأیید شد.
- 30 checksum بررسی شد؛ 23 فایل Parquet پروفایل شد؛ جدول facilities دارای 4,488 ردیف و 4,488 شناسه یکتا است.
- 117 ردیف facility به‌عنوان refinery در sector/route شناسایی شد؛ 24 کشور؛ 93 ردیف دارای source tag مرتبط با Concawe.
- README آرشیو به build `2023_20261003-1738` اشاره می‌کند، اما data dictionary به `2023_20260815-0517` و تعداد متفاوتی از ردیف‌ها ارجاع می‌دهد؛ این ناسازگاری مستند شده و dictionary قدیمی برای این نسخه مرجع محسوب نمی‌شود.
- خروجی تجمیعی فقط در سطح کشور نگهداری شده و نام، شناسه و مختصات تأسیسات refinery را بازتوزیع نمی‌کند. مجوز فیلدهای هویتی مرتبط با Concawe هنوز نیازمند تأیید است.
- این مجموعه برای زمینه سالانه انرژی/تولید/انتشار و screening مناسب است؛ برای دما، دبی، duty مبدل، Rf، cleaning cycle یا transient historian مناسب نیست.

### وضعیت نهایی این مرحله
- مستندات metadata/provenance تکمیل‌تر شده‌اند؛ ادغام ردیفی جهانی انجام نشده و نباید انجام شود تا زمانی که گیت‌های فیزیکی، زمانی، واحدی، asset، target و licence پاس شوند.
- گام بعد: ساخت adapterهای مجزا برای هر منبع قابل دسترس و واجد صلاحیت؛ شروع با sourceهای دارای فایل خام واقعی و تعریف متغیر/واحد روشن. آزمایشگاه، cement-rig، dynamic process، refinery context و refinery streams در cohortهای جدا باقی می‌مانند.
- CI نهایی قرارداد canonical در run `50075442783` با conclusion=success تکمیل شد؛ هر چهار گام قرارداد، shard، پوشش نمونه‌برداری و موازنه انرژی موفق شدند. اجرای تأییدی پس از ثبت مستندات نیز در run `50075816496` با conclusion=success تکمیل شد.


## یکپارچه‌سازی canonical، ممیزی پوشش staging و کنترل انرژی — 2026-12-17

- قرارداد canonical نسخه 1.0، ماتریس شش خانواده Fouling، validator و CI اختصاصی ثبت شدند.
- staging long-form موجود 16,705,742 ردیف در 17 shard دارد؛ معنای هر ردیف یک مقدار سلول منبع است، نه یک مشاهده فرایندی. SHA-256، اندازه فایل، gzip، schema، عرض ردیف، row count و پیوستگی index در CI بررسی شدند.
- ممیزی پوشش استخراج workbook: 84 sheet از نوع XLSX/XLSM؛ 21 sheet از سقف نمونه‌گیری عبور کرده‌اند؛ حداقل 201,579 سلول غیرخالی در لایه staging باقی نمانده‌اند. استخراج workbook به‌صورت row-major محدود به 5,000 سلول در هر sheet (و 200 سلول برای XLSX داخل CoBra ZIP) است؛ CSVها کامل استخراج می‌شوند. این staging را نباید transcription کامل workbook تلقی کرد.
- فایل ترکیبی 42 MB که در manifest 17 shard ثبت نشده، legacy/unmanifested است و مرجع authoritative نیست.
- manifest اصلاح شد تا JSON استاندارد و قابل parse باشد و سیاست نمونه‌گیری را صریحاً ثبت کند.
- ممیزی انرژی 223 جریان: 207 pass، 10 review، 2 fail، 4 not_testable. چهار جریان Nynas با تغییر فاز/مبنای آنتالپی از آزمون ثابت Cp·ΔT خارج شدند؛ سه قطعه شبیه‌سازی‌شده Nynas review باقی ماندند. دو اختلاف منبعی عمده: PINCHCO Case 23 C10 و Zawiya 2022 C-1. CI canonical نهایی: run `50075128236` SUCCESS.
- CI بازسازی staging و پروفایل‌سازی: run `50073660478` SUCCESS.

## Cohort آزمایشی مستقل Fouling — Zenodo 18755474

- پنل کاندید فشار/دما با nearest-timestamp و تطبیق فقط در همان configuration/session ساخته شد؛ بدون interpolation و بدون اتصال بین sessionها.
- خروجی: 275,458 جفت long-form در 6 shard فشرده، 11 session تطبیق‌یافته، 3 session فقط فشار، 2 session فقط دما و 20,571 جفت بدون تطبیق.
- همه ردیف‌ها از نظر آموزش علمی مدل فعلاً false هستند؛ calibration، معنی SS/TS، هندسه، دبی، بار ذرات و تاریخچه رویدادها کامل نیستند.
- این داده مربوط به test rig رسوب ذرات در کارخانه سیمان Mokrá است، نه پالایشگاه؛ فقط برای توسعه روش و تحلیل پاسخ فشار/دما به‌صورت cross-domain نگهداری می‌شود.
- CI پنل: run `50073344529` SUCCESS.

## IndustryForge 2023 — زمینه سالانه پالایشگاه‌ها

- آرشیو Zenodo 23158813، نسخه `2023_20261003-1738`، نسخه نرم‌افزار 0.5.0؛ 30/30 checksum و 23 فایل Parquet تأیید شدند.
- facility master واقعی: 4,488 ردیف و 4,488 شناسه یکتا؛ 117 ردیف refinery در 24 کشور.
- anchor ملی refinery: 546.11 Mt/y در 23 کشور؛ مجموع تولید plant-master برابر 548.14 Mt/y است؛ اختلاف 0.371% صرفاً reconciliation/scope check است، نه validation مستقل.
- مجموع سالانه plant-master: heat demand برابر 328.88 TWh/y، direct electricity برابر 59.20 TWh/y و ETS-verified CO2 برابر 121.93 Mt/y؛ شدت گرمای تجمیعی 0.600 MWh/t یک نسبت screening مشتق‌شده است، نه duty مبدل یا شدت اندازه‌گیری‌شده.
- منشأ داده: 93 ردیف bottom_up:ets_consistent، 9 ردیف top_down:modelled_activity و 18 ردیف با quantity confidence نامنطبق؛ 101 ردیف energy calibration مبتنی بر verified CO2 و 16 ردیف مبتنی بر production intensity.
- Data dictionary همراه آرشیو stale است: build `2023_20260815-0517` با 4,645 ردیف و 82 ستون، در برابر آرشیو واقعی `2023_20261003-1738` با 4,488 ردیف و 83 ستون. Parquet schema نسخه آرشیو مرجع است.
- 93 ردیف refinery دارای حداقل یک Concawe lineage tag هستند؛ شمار مستقیم در id_feed/coord_feed/coord_source برابر 4/4/4 است. هیچ نام، شناسه یا مختصات plant در خروجی aggregate منتشر نشده؛ مجوز هویت‌های مشتق‌شده از Concawe همچنان نیازمند بررسی است.
- این منبع فقط برای انرژی/تولید/انتشار سالانه و غربالگری سطح بالا مناسب است؛ دما، دبی، duty، Rf، cleaning و historian ندارد. Carrier layer با plant master جمع زده نمی‌شود؛ useful heat و hydrogen نباید به‌عنوان سوخت اضافه شوند.
- CI IndustryForge: run `50075562206` SUCCESS.


## ممیزی تکرار شدت انتشار واحدهای فرایندی پالایشگاه — Zenodo 18142145 v11

- crosswalk دارای 1,062 ردیف و 1,062 شناسه یکتای پالایشگاه است.
- شش فیلد شدت انتشار/خروجی واحد فرایندی فقط 52 بردار یکتای شش‌فیلدی دارند؛ 1,052 ردیف (99.06%) در گروه‌هایی با بردار تکراری قرار می‌گیرند؛ بزرگ‌ترین گروه 166 پالایشگاه را شامل می‌شود.
- در هر یک از ده پیکربندی تفصیلی فقط 3 تا 6 بردار شدت یکتا دیده می‌شود. این الگو با شدت‌های model/archetype-derived سازگار است و نباید 1,062 مشاهده مستقل سنسوری تلقی شود.
- مقاله 2026 مبنای انتشار سال 2020 را PRELIM-model-based توصیف می‌کند. این داده برای baseline انتشار و اولویت‌بندی فناوری‌های کاهش مصرف/انتشار مفید است، نه طراحی HEN یا پیش‌بینی fouling.
- پروتکل ارزیابی مدل به‌روزرسانی شد: split گروهی بر اساس hash بردار شدت، leave-one-configuration-out و leave-one-region-out؛ پاک‌سازی بردارهای مشترک از train برای جلوگیری از leakage.
- چهار فناوری کارایی مرتبط با heat integration در PROCESS-UNIT-TECHNOLOGY-MAP.csv نگاشت شدند: بهبود تقطیر، بازیافت گرمای دودکش، بهینه‌سازی آب خنک‌کننده گردشی و بهبود راندمان کوره/بویلر.
- گزارش: `datasets/open-data-2022-plus/validation/18142145/process-unit-intensity-replication/QA-REPORT.md`; CI run `50076438377` SUCCESS.


## بازبینی تطبیقی EPA و EU28 — 2026-12-17
- گزارش ممیزی تطبیقی: `datasets/REPOSITORY-RECONCILIATION-EPA-EU28-2026-12-17.md`.
- EPA ICR: 15 باینری عمومی، موجودی schema کامپوننت 1 و رونویسی‌های جزئی PDF کامپوننت 3 از قبل در مخزن موجود بودند؛ فایل Excel اصلی کامپوننت 3 و صفحات گسترده همراه کامپوننت 4 همچنان دریافت نشده‌اند.
- EU28 Mendeley 2020: فایل XLSX اصلی از قبل در `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` آرشیو شده و SHA-256 آن در README ثبت شده است؛ ادعای قدیمی «فایل منتقل نشده» در DOWNLOAD-STATUS اصلاح شد.
- رجیستر مرکزی برای هر دو دیتاست از قبل رکورد داشت؛ ردیف تکراری اضافه نشد.
- تغییرات GitHub: اصلاح `datasets/DOWNLOAD-STATUS.md` و افزودن گزارش تطبیقی فوق. داده خام جدیدی دریافت یا تغییر داده نشد.
- CI جدید در این اقدام اجرا نشده است؛ تغییرات مستندسازی هستند و نباید به‌عنوان اعتبارسنجی محاسباتی جدید گزارش شوند.
- محدودیت اصلی پژوهش پابرجاست: EPA و EU28 هیچ‌کدام داده مستقل و زمان‌مند Historian برای اعتبارسنجی مدل Fouling/HEN فراهم نمی‌کنند.

 
## ممیزی تکمیلی خانواده‌های Polish CDU و INA/MOL Rijeka — 2026-12-17

### Polish CDU — مطالعه پنج‌ساله 2018
- ممیزی cross-publication انجام شد: مطالعه 2011 شبکه 26 مبدلی با ظرفیت 220 kg/s و تگ‌های E-25/E-05/E-09 را گزارش می‌کند؛ مقاله 2018 همان ظرفیت و سه تگ منتخب را دارد؛ مقالات 2021 و 2023 نیز شبکه 26 مبدلی 220 kg/s را توصیف می‌کنند.
- تصمیم lineage: یک خانواده پالایشگاهی مشترک؛ مقالات/دوره‌ها مستقل شمرده یا به هم متصل نمی‌شوند مگر تطبیق ردیف/زمان تأیید شود.
- 2018: 11 رکورد شواهد، 3 مبدل، دو پنجره جداشده با شست‌وشو؛ raw Historian موجود نیست. گزارش QA و README با محدودیت‌های مدل و lineage به‌روز شدند.

### INA/MOL Rijeka — مطالعه 2025
- رجیستر شواهد 16 رکورد ساختاری دارد؛ منبع اصلی 61,170 مشاهده پنج‌دقیقه‌ای برای یک مبدل را گزارش می‌کند، اما فایل خام در مخزن موجود نیست و فقط «درخواست از نویسندگان» اعلام شده است.
- بازبینی فنی اضافه شد: 5,000 رکورد clean/initiation بر اساس نظر اپراتورها فرض شده؛ 1,000 رکورد بعدی برای مشاهده واگرایی است نه تست مستقل معمول؛ موازنه مستقل QH/QC قابل بازاجرا نیست؛ فرض Cmin=mH·Cp,H باید با داده دو سمت بررسی شود؛ Rf مدل‌مشتق است.
- خروجی‌ها: QA-REPORT، README و audit مرکزی literature به‌روزرسانی شدند. هیچ داده خام یا مقدار ساختگی اضافه نشد.

### کنترل رجیستر
- دو ردیف کاملاً خالی از MASTER-DATASET-REGISTER.csv حذف شدند؛ 29 رکورد معتبر باقی است.
- وضعیت بازبینی INA و تاریخ بررسی Polish در رجیستر به‌روزرسانی شد.
- این 29 رکورد، تعداد خانواده‌ها/ورودی‌های ثبت‌شده است؛ با شمار پوشه‌های سطح اول datasets/ یکی نیست. شمارش قبلی 43 پوشه قدیمی است؛ snapshot فعلی API تعداد 47 پوشه سطح اول نشان می‌دهد و پوشش کامل این پوشه‌ها در رجیستر هنوز انجام نشده است.
- CI اختصاصی Polish و INA پس از تغییرات مستندسازی در فهرست runهای همین commitها ظاهر نشد؛ بنابراین PASS جدید CI اعلام نمی‌شود. تست‌های ساختاری قبلی در اسکریپت‌ها موجودند اما اجرای تازه‌شان در این مرحله تأیید نشده است.


## ممیزی دیتاست Japan four refineries — 2026-12-17
- منبع اصلی Kansha et al. (2022), DOI 10.3303/CET2294156، بازبینی شد.
- چهار شرکت و چهار سایت ناشناس A–D؛ شمار 31 مورد Table 1 برابر 14+12+3+2 است و شمار ردیف‌های خام، تعداد مبدل‌ها یا 31 پالایشگاه نیست.
- مبدل‌های هدف آخرین/داغ‌ترین مبدل‌های shell-and-tube پیش از furnace هستند؛ چهار پالایشگاه فرآیند و خوراک متفاوت دارند و مدل یکسان بدون کالیبراسیون سایت‌محور قابل تعمیم نیست.
- تفاوت تعریف Rf استاندارد (1/U−1/U0) و تقریب مقاله (1/U) حفظ شد؛ IQR حذف پرت ذکر شده ولی ضریب IQR و ردیف‌های حذف‌شده منتشر نشده است.
- 2023 IEEE Sensors Journal با همان گروه نویسندگان به‌عنوان publication family مرتبط ثبت شد؛ اشتراک دقیق داده/سایت/ردیف اثبات نشده و دیتاست مستقل جدید شمرده نشد.
- خروجی‌ها: QA-REPORT، README و audit مرکزی literature به‌روزرسانی شدند؛ رجیستر مرکزی نیز تاریخ و وضعیت را ثبت کرد.
- CI اختصاصی Japan: run 50080789407 و 50080820835 ایجاد شد؛ وضعیت نهایی در زمان ثبت این یادداشت هنوز در حال اجرا بود و نتیجه PASS اعلام نمی‌شود تا پایان run تأیید شود.

## اصلاح وضعیت CI ممیزی‌های قبلی
- پس از تکمیل اجرای GitHub Actions، CI مربوط به Polish CDU 2018 با run 50080110679 موفق شد.
- CI مربوط به INA/MOL Rijeka 2025 با runهای 50080398914 و 50080459485 موفق شد.
- یادداشت قبلی که در لحظه بررسی اولیه «run مشاهده نشد» می‌گفت، با نتایج نهایی فوق جایگزین می‌شود. این CIها فقط ساختار/سازگاری رجیستر شواهد را می‌سنجند؛ نه صحت داده خام یا اعتبار مدل صنعتی.

 
### نتیجه نهایی CI ژاپن — اصلاح وضعیت
- اجرای workflow اختصاصی Japan برای هر دو commit مستندات با runهای 50080789407 و 50080820835 پایان یافت؛ هر دو job با conclusion=success.
- این نتیجه فقط validator رجیستر شواهد 35 ردیفی را اجرا می‌کند و raw-data validation یا reproduction مدل نیست.


## ممیزی Brazil CDU و اصلاح خطای lineage — 2026-12-17
- ممیزی فایل‌ها یک ناسازگاری مهم پیدا کرد: README قدیمی پوشه BRAZIL-CDU به اشتباه مقاله Apio et al. (2023) را معرفی می‌کرد، در حالی که ledger 45 ردیفی، رجیستر مرکزی و audit ادبیات مربوط به Soares et al. (2025)، 25 مبدل و 57,225 رکورد بود.
- README اصلاح و QA-REPORT مستقل برای Soares et al. 2025 ایجاد شد. یافته‌های کلیدی: R² حدود 0.29–0.30؛ split زمانی اثبات نشده؛ scaler پیش از split گزارش شده؛ sequence length در خلاصه مدل 1 است؛ تعریف/واحد Rf و ریسک circularity با Uها نامشخص است؛ raw CSV محرمانه و دریافت‌نشده است.
- Apio et al. (2023) به‌عنوان مطالعه جداگانه constrained-EKF در پوشه APIO-2023 مستند شد: README، QA، ledger ده‌ردیفی و validator مستقل. هیچ مدرکی برای یکی‌بودن پالایشگاه/داده آن با مطالعه 2025 وجود ندارد.
- workflow مشترک Brazil اصلاح شد تا validator هر دو ledger را اجرا کند.
- رجیستر مرکزی یک ردیف مستقل Apio دریافت کرد؛ شمار رکوردهای معتبر رجیستر از 29 به 30 رسید. رکورد Soares 2025 حفظ شد و محدودیت lineage به آن افزوده شد.
- DOWNLOAD-STATUS نیز اصلاح و هر دو وضعیت acquisition جدا ثبت شدند.

 
### نتیجه CI خانواده‌های Brazil
- اجرای workflow مشترک با run 50081440117 موفق شد.
- validator Soares 2025: 45 ردیف شواهد، 25 مبدل، 7 شاخه، 57,225 رکورد گزارش‌شده، بازه تاریخ و متریک‌های مقاله را تأیید کرد.
- validator Apio 2023: ده ردیف شواهد، DOI، روش و محدودیت داده را تأیید کرد.
- هر دو PASS فقط مربوط به ledgerهای منبع هستند؛ raw data و بازتولید مدل تأیید نشده‌اند.


## ممیزی تکمیلی EORC / Esfahan — 2026-12-17
- ممیزی lineage پنج مقاله 2013، 2015، 2017، 2018 و 2019 انجام شد؛ یک خانواده پالایشگاهی EORC با چند دارایی و نوع شواهد است، نه پنج دیتاست مستقل.
- E155AB: مقاله 2017، 1,256 روز داده عملیاتی گزارش می‌کند؛ 2019 fouling-rate paper همان lineage چهار‌ساله را تحلیل می‌کند. فایل خام timestamped در دسترس عمومی نیست.
- E155X: مبدل جداگانه در قطار موازی، همان پالایشگاه/خوراک و دوره عملیاتی چهار‌ساله که با E155AB هم‌پوشانی نسبی دارد. 17 نقطه SEM-EDX در هر یک از چهار موقعیت A–D در نمودار آمده، اما داده عددی قابل دریافت به‌صورت جدول نیست؛ از نمودار copyrighted digitization انجام نشد.
- 2018 Fuel: هفت نمونه رسوب (پنج VGO، دو VB) و سه جدول منتشرشده؛ این‌ها نمونه شیمی رسوب‌اند نه Historian. اختلاف نام VB بین Table 1 و Tables 2–3 حفظ شد.
- دو اصلاح provenance: DOI ردیف‌های E155X به 10.1021/acs.iecr.9b01202 اصلاح شد؛ ردیف‌های مقایسه E155AB به 10.1016/j.apenergy.2017.10.018 برگشت. پنج em-dash asphaltenes در نمونه‌های VGO عین منبع نگهداری شد.
- QA-REPORT، source-evidence ledger 25 ردیفی، validator و workflow CI اختصاصی ایجاد شدند؛ رجیستر مرکزی به‌روزرسانی شد.
- محدودیت حقوقی: مقاله Fuel 2018 با CC BY-NC-ND 4.0 منتشر شده؛ انتشار مشتقات/شکل‌های تغییر‌یافته بدون بررسی حقوقی مجاز فرض نمی‌شود.

 
### نتیجه CI خانواده EORC
- workflow run 50082269176 با conclusion=success پایان یافت.
- تأیید شد: 25 ردیف شواهد؛ هفت نمونه رسوب؛ موازنه سه جزء حلالی برای هفت نمونه؛ مجموع 13 عنصر برای هفت نمونه در محدوده خطای گردکردن؛ DOIهای E155X و E155AB درست.
- این PASS به معنای اعتبارسنجی Historian یا مدل fouling نیست.


## ممیزی TOTAL Normandy و Grandpuits — 2026-12-17
- نقص مسیر رجیستر شناسایی شد: master register به پوشه TOTAL-NORMANDY-GRANDPUITS اشاره می‌کرد که وجود نداشت. پوشه و dossier مستقل ایجاد شد.
- مقاله کنفرانس 2019 و نسخه ژورنالی 2022 با عنوان یکسان به‌عنوان یک publication family ثبت شدند؛ Normandy و Grandpuits دو سایت مستقل باقی ماندند.
- Normandy: 12 shell با tube insert گزارش شده؛ schedule شست‌وشو و ارقام اقتصادی مقاله صریحاً illustrative هستند و برنامه واقعی پالایشگاه نیستند.
- Grandpuits: E31AB و E31CD مقایسه شده‌اند؛ مدل هیدرولیکی در متن منبع preliminary و در حال اعتبارسنجی با پالایشگاه اعلام شده است.
- 22 ردیف شواهد، README، QA-REPORT، validator و workflow CI ساخته شدند. رجیستر اصلی و رجیستر صنعتی fouling هر دو به‌روزرسانی شدند.
- داده خام Historian، timestamps، cadence و tag dictionary در منبع عمومی نیستند؛ نمودارها به‌عنوان raw data استفاده نشدند.

 
### نتیجه CI خانواده TOTAL
- workflow run 50082772112 با conclusion=success پایان یافت.
- 22 ردیف شواهد، تفکیک دو سایت، وضعیت illustrative برنامه Normandy و preliminary بودن مدل هیدرولیکی Grandpuits تأیید شد.
- این PASS فقط validator منبع است و اعتبارسنجی Historian یا مدل نیست.


## ممیزی Petrobras FoulingTR — 2026-12-17
- منبع اصلی: keynote در Proceedings of PSE-BR 2024، صفحه 11.
- واقعیت‌های تأییدشده: برنامه 18 ساله؛ بیش از 20 واحد تقطیر؛ ورودی‌های عملیاتی real-time شامل flow و temperature؛ digital twin دقیق PHT/HX؛ خروجی‌های PHT efficiency، HX efficiency، U تمیز/عملیاتی و Rf.
- مرزبندی داده: U، efficiency و Rf خروجی‌های FoulingTR/digital twin هستند و نباید با تگ‌های اندازه‌گیری مستقیم یکی گرفته شوند.
- هیچ CSV خام، cadence، timestamp، tag dictionary واحدها یا جدول cleaning events در keynote ارائه نشده است؛ «18 سال برنامه» به معنی فایل پیوسته 18 ساله نیست.
- 15 ردیف source-evidence، QA-REPORT، validator و workflow CI ساخته شدند؛ README و دو رجیستر به‌روزرسانی شدند.


## ممیزی Preem Göteborg و پالایشگاه ناشناس آمریکا — 2026-12-17
- مقاله کنفرانس 2017 و نسخه ژورنالی 2019/2020 یک publication family و دو case study مجزا هستند؛ Preem و US نباید ادغام شوند.
- Preem: سه گروه E45/E5AB/E50ABC؛ دو بازه E45 در 2015؛ داده‌های دما/دبی/فشار گیج؛ عدم قطعیت فرضی ±10% در ΔP و حساسیت زبری 43 و 200 میکرومتر. ضخامت رسوب و λf از عملکرد حرارتی/هیدرولیکی استنتاج می‌شوند.
- US: سه سال پایش یک مبدل؛ پنج رویداد شست‌وشو A–E ثبت شده؛ مقاله تصریح می‌کند بخشی از bypassها ثبت نشده‌اند.
- فایل خام Historian، cadence و tag dictionary در منبع عمومی نیست.
- 25 ردیف شواهد، QA-REPORT، validator و CI اختصاصی ساخته شدند؛ رجیستر صنعتی fouling و master register به‌روزرسانی شد. رکورد PREEM-US در master register پیش‌تر غایب بود و اکنون اضافه شد.

 
### نتیجه CI خانواده Preem/US
- workflow run 50083509481 با conclusion=success پایان یافت.
- 25 ردیف شواهد، سه خلاصه گروه مبدل Preem، پنج رویداد شست‌وشوی US و مرزهای دو case تأیید شد.
- CI، raw historian یا صحت محاسبات deposit-aging را تأیید نمی‌کند.


## ممیزی REF-X / Imperial hot-end PHT — 2026-12-17
- ممیزی 2022 و 2019 نشان داد هر دو به یک خانواده شبکه hot-end با شناسه‌های E04/E02AB/E05AB مربوط‌اند؛ پنجره‌های 1,240 و 1,174 روزه احتمال هم‌پوشانی دارند اما تطبیق دقیق ردیف/زمان هنوز اثبات نشده است.
- 2022: پنج مبدل (چهار double-shell) و 1,240 روز daily-average دما/دبی؛ مدل A/B و بهینه‌سازی یک‌ساله؛ اختلاف هزینه 1.4% بین دو مدل، نه با outcome واقعی مستقل پالایشگاه.
- 2019: E04، 1,174 روز daily-average؛ 445 روز estimation و 729 روز forward prediction؛ residual موازنه گرما پس از gross-error filtering در ±10% گزارش شده؛ duty میانگین محاسبات دو سمت است.
- این 729 روز یک temporal validation در همان سایت/مبدل است، نه external validation پالایشگاه دیگر.
- 24 ردیف شواهد، QA-REPORT، validator و CI ساخته شدند؛ README و master/sub-register به‌روزرسانی شدند. Raw Historian عمومی موجود نیست.
- مجوز مقاله 2022 CC BY-NC-ND 4.0 است؛ هیچ نمودار مشتق‌شده یا digitization انجام نشد.


## جمع‌بندی ممیزی و پوشش رجیستر — 2026-12-17

گزارش کامل: `research-management/DATASET-COVERAGE-AUDIT-2026-12-17.md`.

- رجیستر مرکزی از 32 به **46 رکورد معتبر** رسید؛ 14 رکورد/خانواده که در پوشه‌ها مستند بودند اما در master register نبودند، اضافه شدند.
- 0 ردیف خالی و 0 شناسه تکراری.
- 54 مسیر پوشه‌ای ثبت‌شده در رجیستر با Git tree تطبیق داده شد؛ 0 مسیر مفقود.
- از 47 پوشه سطح اول datasets، تعداد 42 پوشه به رکوردهای رجیستر نگاشت شدند؛ 5 مورد باقی‌مانده پوشه‌های پشتیبانی/اداری‌اند: independent-historian-validation، normalized، open-industrial-historian، raw-public-binaries و recovered-public.
- وضعیت 46 رکورد: 41 CLOSED، یک ACCEPTED، یک SOURCE_REVIEW_COMPLETE، یک METADATA_REVIEWED، یک REGISTERED_AS_EVIDENCE_FAMILY و یک STAGING_ONLY.
- بنابراین **43 از 46 (93.5%)** در محدوده مشخص‌شده source/evidence review بسته یا پذیرفته شده‌اند. این به معنی تکمیل acquisition یا اعتبارسنجی مستقل نیست.
- از 46 رکورد، 39 مورد صراحتاً raw time series ندارند؛ تنها رکورد YES کامل مربوط به تست‌ریگ fouling کارخانه سیمان است، نه پالایشگاه. TUM فقط منبع remote دارد و در مخزن محلی نیست؛ CoBra فقط سه روز منتخب دارد؛ OIL-019 مصنوعی است.
- نتیجه کلیدی: **هیچ raw refinery Historian کامل و مستقل در حال حاضر در مخزن آرشیو نشده است.**

### اصلاحات و CIهای نهایی این دور
- Polish CDU 2018: CI run 50080110679 SUCCESS.
- INA/MOL Rijeka 2025: CI run 50080398914 و 50080459485 SUCCESS.
- Japan four refineries 2022: CI run 50080789407 و 50080842932 SUCCESS.
- Brazil Soares 2025 + Apio 2023: CI run 50081440117 SUCCESS؛ هر دو ledger جداگانه validate شدند.
- EORC Esfahan: CI run 50082269176 SUCCESS.
- TOTAL Normandy/Grandpuits: CI run 50082772112 SUCCESS.
- Petrobras FoulingTR: CI run 50083127677 SUCCESS.
- Preem/US deposit-aging: CI run 50083509481 SUCCESS.
- REF-X hot-end: پس از اصلاح دو خطای CSV اولیه، run 50084566484 SUCCESS. Runهای قبلی ناموفق بودند و علتشان خطاهای ساختاری CSV بود؛ نسخه اصلاح‌شده PASS شد.

### وضعیت پژوهش
ممیزی اسناد منتشرشده، lineage، رجیستر و QA ساختاری پیشرفت قابل‌توجهی داشته است. گلوگاه اصلی همچنان دریافت حداقل یک مجموعه خام Historian پالایشگاهی با timestamps، tag dictionary، units، quality flags و cleaning-event log است. تا آن زمان، مقالات 1,240/1,174 روزه، 61,170 رکوردی و 57,225 رکوردی صرفاً شواهد/درخواست داده‌اند، نه داده خام موجود در مخزن.


## اصلاح ممیزی پوشه‌های سطح اول — 2026-12-17

- بازشماری recursive Git tree روی main در commit `52827bdaef92c8988b9b388a969bcdf01b6bc762`: 1,219 فایل، 223 directory entry و 47 پوشه مستقیم زیر `datasets/`.
- فایل coverage قبلی 43 ردیف داشت و چهار پوشه موجود را جا انداخته بود: INA-MOL-Rijeka-2025، Japan-four-refineries-2022، Polish-CDU-26-exchanger-fouling-2018 و open-industrial-historian.
- سه پوشه اول از قبل دارای README، source-evidence، validator و QA report بودند؛ مورد چهارم README و acquisition register دارد.
- مسیر EU28 uppercase فقط alias است و با پوشه canonical سال 2020 یک منبع محسوب می‌شود.
- CSV و گزارش coverage برای هر 47 پوشه از نو ساخته شد؛ دسته‌بندی نهایی: 27 دارای review/QA artifact، 16 README_ONLY، سه مورد بدون root README و artifact هم‌نام، و یک navigation alias.
- اسکریپت `scripts/validate_dataset_directory_coverage.py` و مرحله CI متناظر اضافه شدند.
- گزارش تفصیلی: `research-management/FIRST-LEVEL-DATASET-COVERAGE-RECONCILIATION-2026-12-17.md`.
- محدودیت: این کار فقط پوشش و یکپارچگی inventory را تأیید می‌کند؛ اعتبار علمی 47 پوشه یا دریافت raw Historian را تأیید نمی‌کند.
- گام بعد ممیزی محتوایی: `datasets/independent-historian-validation/`، با بررسی پروتکل و status/schema و پیوند آن با REF-X؛ سپس ادامه پوشه‌های دارای شکاف مستندات به ترتیب الفبا.

 
### نتیجه نهایی پوشش رجیستر و inventory CI
- Master-register integrity run 50086364038: SUCCESS — 46 شناسه یکتا، 54 مسیر پوشه، صفر مسیر مفقود.
- Repository inventory run 50086355871: SUCCESS — 1,062 فایل، 210 پوشه، 511,536,369 بایت، سه گروه duplicate دقیق؛ 47 پوشه سطح اول در coverage CSV دقیقاً یک‌بار ثبت شده‌اند.
- اجرای تکراری master-register run 50086355788 نیز SUCCESS شد.
- شکست قبلی inventory به‌علت چهار پوشه تازه‌افزوده‌شده در coverage CSV بود؛ چهار ردیف تکمیل شد و اجرای مجدد PASS شد.
- گزارش پوشش با شماره CIها به‌روزرسانی شد.


## ممیزی بسته اعتبارسنجی مستقل Historian — 2026-12-17

- پوشه independent-historian-validation از نظر پروتکل، شِمای داده و منشأ فایل ممیزی شد.
- شِمای long-form مشاهده‌ها حفظ شد و پنج شِمای مکمل برای tag dictionary، event log، laboratory assays، thermophysical property basis و file manifest اضافه شد.
- تعداد کانال REF-X روشن شد: 5 flow + 17 temperature = 22 کانال منبع‌گزارش‌شده؛ Figure 15 فقط 10 سری ورودی را رسم می‌کند.
- QA report و validator اختصاصی اضافه شد؛ این کنترل فقط ساختار اسناد و مرزهای شواهد را بررسی می‌کند.
- وضعیت داده خام تغییری نکرد: Rijeka 61,170-row و REF-X 1,240-day panels دریافت نشده‌اند؛ هیچ درخواست ایمیلی ارسال نشده و اعتبارسنجی مستقل اجرا نشده است.
- coverage inventory مجدداً از Git tree بازسازی شد: 1,228 فایل، 224 directory entry، 47 پوشه datasets؛ 28 دارای QA/review، 16 README_ONLY، دو بدون README و QA artifact، و یک alias.
- CI اجرای مستقل package با run 50087568082 با نتیجه SUCCESS ثبت شد؛ خطای اولیه validator درباره 11 ستون Table 3 اصلاح شد و فایل منبع تغییر نکرد.


## نتیجه نهایی CI بسته Historian

- Run: `50087568082` — SUCCESS.
- کنترل تعداد ستون‌های Table 3 ابتدا یک خطای assertion در validator را آشکار کرد؛ validator از 10 به 11 ستون اصلاح شد، زیرا جدول شامل دو ستون مشخصه و نه ستون مبدل است.
- داده خام همچنان موجود نیست؛ این موفقیت فقط ساختار schema/protocol و مرزبندی شواهد را تأیید می‌کند.


## Automated verification
- Repository inventory and first-level dataset coverage CI: run 50087894072 — SUCCESS.
- Master dataset register integrity CI: run 50087894041 — SUCCESS.


## پیگیری ممیزی IndustryForge — 2026-12-17

- دیتاست Zenodo 23158813 در نسخه ثابت `2023_20261003-1738` ممیزی شد: 36 فایل در کل مجموعه open-data، 23 فایل Parquet، 4,488 ردیف facility master و 30 کنترل checksum موفق.
- زیرمجموعه پالایشگاه: 117 ردیف در 24 کشور؛ 93 ردیف دارای هر دو مقدار تولید و حرارت فرایندی.
- یافته مهم: هر 93 ردیف دارای تولید و حرارت، نسبت دقیق `heat_demand_mwh_per_yr / production_t_per_yr = 0.600 MWh/t` دارند. مستندات روش IndustryForge نیز heat demand را حاصل `production × route intensity` معرفی می‌کنند؛ بنابراین این مقدار مدل‌مبنا/مشتق‌شده است، نه اندازه‌گیری مستقل مصرف حرارت پالایشگاه.
- خروجی جدید: `datasets/open-data-2022-plus/validation/23158813/REFINERY-HEAT-INTENSITY-AUDIT.csv`؛ گزارش QA و رجیستر مرکزی نیز به‌روزرسانی شدند.
- CI اجرای ممیزی تکمیلی: run `50097381766` SUCCESS؛ commit تولید خروجی `db54414de2`.
- نتیجه کاربرد: IndustryForge برای زمینه سالانه تولید/انتشار و سناریوهای کلان مناسب است؛ برای استخراج duty مبدل، stream table، fouling یا اعتبارسنجی تجربی heat intensity مناسب نیست.
- موارد باز: اصلاح build ID و schema قدیمی data dictionary؛ اخذ مجوز کتبی برای lineageهای Concawe؛ بررسی کیفیت و مبنای تخمین تولید/حرارت پیش از هر تحلیل حساسیت.


## ممیزی تکمیلی Preem LYR Part II و پیوند Swedish 212 — 2026-12-17

- منبع عمومی جدید بررسی شد: Åsblad et al. (2014), *Pinch analysis at Preem LYR II — Modifications*، گزارش Chalmers.
- دو جدول جریان از PDF استخراج و در `datasets/Preem-LYR-2013/part-ii-2014/` ثبت شدند: ICR 810 Table 5 تعداد 19 ردیف (12 hot، 7 cold) و MHC 240 Table 6 تعداد 12 ردیف (8 hot، 4 cold)؛ مجموع 31 ردیف.
- QA arithmetic: ICR مجموع hot=239.5 MW و cold=178.6 MW، اختلاف +60.9 MW؛ MHC با flue-gas row مجموع hot=138.3 MW و cold=111.6 MW، اختلاف +26.7 MW. این‌ها فقط diagnostics جمع جدول‌اند؛ مرز موازنه کامل معلوم نیست، بنابراین هیچ مقداری اصلاح یا حذف نشده است.
- ردیف flue gas در MHC با 6.1 MW، طبق متن گزارش یک fictional/assumed cooler برای screening است، نه اندازه‌گیری مستقیم. نام `R-1802` در ICR Table 5 نیز عیناً حفظ شده، با اینکه متن گزارش `R-8102` می‌گوید.
- Part II صریحاً بر داده‌های Part I متکی است؛ پس 31 ردیف جدید، subset منتشرشده از همان Preem LYR inventory هستند، نه کمپین مستقل. 2015 HCU thesis transcription نیز جداگانه حفظ می‌شود.
- مقاله Swedish 2020 هر دو گزارش 2013 و 2014 را ارجاع می‌دهد، اما می‌گوید اکثر 212 stream در 2008 گردآوری شده‌اند؛ Part II از screenshotهای Part I در 2010-04-23 صحبت می‌کند. ارتباط منبع/سایت قوی است ولی row-level identity اثبات نشده؛ ادغام و double-counting ممنوع.
- فایل‌های جدید: دو CSV رونویسی، README، QA report و validator. CI اختصاصی `50098457045` SUCCESS.
- محدودیت حقوقی: گزارش 2014 copyright دارد و مجوز بازتوزیع آزاد احراز نشده؛ transcriptions برای traceability پژوهشی داخلی نگهداری می‌شوند، نه انتشار عمومی.
- وضعیت full-site workbook 2013 همچنان NOT RECEIVED؛ درخواست CIT باز است.


### نتیجه جدید crosswalk بین 2014 و 2015 Preem ICR/HCU

- 19 ردیف Table 9.1 پایان‌نامه 2015 با 19 ردیف Table 5 گزارش 2014 به‌صورت یک‌به‌یک تطبیق داده شد.
- 19/19 دمای ورودی و 19/19 دمای هدف پس از گردکردن مقادیر 2015 به دقت صحیح چاپ‌شده در 2014 منطبق‌اند.
- 18/19 بار حرارتی پس از گردکردن به 0.1 MW منطبق است. استثنا: stream 810-5B؛ مقدار 2015 برابر 23.36435 MW و مقدار 2014 برابر 23.3 MW است؛ مقدار 2015 به 23.4 MW گرد می‌شود. اختلاف +0.06435 MW حفظ شده است.
- نتیجه: دو انتشار یک مجموعه 19‌ردیفی ICR/HCU را با دقت عددی بالا بازتاب می‌دهند؛ مستقل نیستند. 32 قرائت دمایی Table 9.2 در پایان‌نامه، مقادیر کمکی با bounds هستند، نه time series.
- فایل crosswalk: `datasets/Preem-LYR-2013/part-ii-2014/ICR-810-2014-vs-HCU-2015-LINEAGE-CROSSWALK.csv`.
- گزارش QA جدید: `datasets/Preem-LYR-HCU-2015-transcription/QA-REPORT.md`.


## ممیزی مهندسی Shiraz refinery distillation HEN (2016) — 2026-12-17

- هفت جریان منتشرشده (5 hot، 2 cold) و شش ردیف schedule مبدل‌ها بررسی شدند.
- FCP×|ΔT| برای هر هفت stream، duty منتشرشده را با حداکثر اختلاف نسبی 0.01683% بازتولید می‌کند. مجموع duty جریان‌های hot/cold برابر 25,813.2/25,813.4 kW و مجموع شش duty مبدل 25,813.2 kW است؛ اختلاف کل 0.2 kW.
- LMTD و area از Q/(U×LMTD) برای هر شش ردیف بازتولید شد؛ حداکثر اختلاف area برابر 0.038 m².
- فرمول هزینه Table II برای E101–E105 بازتولید شد. هزینه E129 فقط وقتی با مقدار چاپی منطبق می‌شود که ردیف 690 m² به سه واحد 230 m² (E129 A/B/C) تقسیم شود؛ این برداشت با Figure 2 و فرمول هزینه پشتیبانی می‌شود، اما همچنان به‌عنوان grouping استنباطی ثبت شده است.
- یافته باز: محاسبه FCP×ΔT در سمت‌های جداگانه مبدل‌ها، با وجود تطبیق totals، تا 1,156.9 kW اختلاف نشان می‌دهد. علت (flow split، مبنای جریان، یا خطای جدول) از منبع قابل تعیین نیست؛ هیچ مقداری اصلاح نشده است.
- خروجی‌ها: QA report، دو CSV تشخیصی، validator و workflow مستقل. CI run `50101113860` SUCCESS.
- محدودیت: داده steady-state منتشرشده است، Q را نویسندگان از operating inputs محاسبه کرده‌اند؛ raw Historian و اندازه‌گیری مستقل duty نیست.


## Aggregate refinery evidence QA update — 2026-12-17

### Suez ADU 2023
- Detailed source/provenance QA: `datasets/Suez-refinery-ADU-2023/QA-REPORT.md`; recalculation: `validation/scenario-recalculation.csv`.
- Mode 1 Table 3 hot saving = 13.49%; cold saving from Table 3 = 11.69%, while narrative cooler sum/target gives 12.40%. Preserve the distinct source bases.
- Mode 2 Table 4 graphical savings = 21.13% hot and 19.68% cold. The prose/conclusion target discrepancies remain open and source-literal.
- Supplementary Table S1 (mode 1) and Table S5 (mode 2) are cited for stream temperatures/duties/flows/Cp; S2–S4 are HYSYS inputs. The UCL repository copy only exposed the main PDF, no S1/S5 workbook was verified as downloaded, and the Data Availability statement on printed p.9 says the data are confidential. This remains aggregate scenario evidence, not acquired stream-level HEN or Historian data.

### Preem LYR site-wide 212-stream study (2020)
- Detailed QA: `datasets/Swedish-refinery-2020/QA-REPORT.md`; arithmetic checks: `validation/aggregate-reconciliation.csv`.
- Aggregate identities reconcile: 1,226−409=817 MW; 650+167=817 MW; 409+25=434 MW. The 146 MW hot/cold inventory difference is not a closed energy-balance residual.
- 212 streams (122 hot, 90 cold) are reported, but individual rows are unavailable. References 44–45 establish the same Preem LYR site lineage; the 2008 vs 2010/2011 date conflict leaves exact snapshot and 212-row overlap unproven.

### Project-level interpretation
- These two source packages improve aggregate refinery evidence and literature lineage documentation; they do not supply raw timestamps, tag dictionaries, fouling resistance trends, cleaning events or pressure-drop histories.
- Independent refinery Historian validation remains blocked. Keep all aggregate, published-table, calculated, digitized, simulated and synthetic evidence classes separate.
- Next source audit: time-resolved industrial deposit-aging/fouling evidence under `industrial-refinery-fouling/PREEM-US`; treat as pending until full source and data boundaries are verified.


### Verification note — aggregate QA workflow

- Both new aggregate CSV files were read back from GitHub and manually checked: Suez has 5 well-formed 9-column rows; Swedish has 5 reconciliation rows with expected PASS/DIAGNOSTIC_ONLY statuses.
- Dedicated GitHub Actions workflow run 50113312117 did not execute its job steps: both attempts ended with runner_id=0, no runner name and no steps. Record as runner-assignment/infrastructure failure, not as CI success and not as a failed arithmetic test. Re-run when a GitHub-hosted runner is available.

## ممیزی تکمیلی روش و اعداد مدل Rijeka 2025 — 2026-12-17

- ممیزی روش‌شناختی تفصیلی در `datasets/INA-MOL-Rijeka-2025/METHODOLOGY-REVIEW-2026-12-17.md` و جدول کنترل اعداد در `model-metric-reconciliation.csv` ثبت شد.
- ناسازگاری‌های داخلی مقاله: Table 9 برای XGB-cold از binها مقدار 98.48% در ±0.3 K می‌دهد، درحالی‌که متن 95.1% می‌گوید؛ Table 10 برای XGB-hot مقدار 89.90% در ±1 K می‌دهد، درحالی‌که متن 83.6% می‌گوید. در Table 8 تعداد 114 residual و در Table 10 تعداد 166 residual در binهای چاپ‌شده پوشش داده نشده‌اند.
- Table 4 طول تاریخچه LSTM را 2–25 ثبت می‌کند، ولی متن روش 2–24 را ذکر می‌کند. مقدار مدل منتخب 12 است.
- جزئیات time-aware CV، جهت پنجره imputation و اتصال زمان‌مند آزمایش‌های نفت خام به historian منتشر نشده است؛ این‌ها ریسک بازتولیدند، نه اثبات leakage.
- Rf خروجی استنباطی مدل است، کانال افت فشار وجود ندارد و تطبیق موازنه hot/cold بدون داده خام و Cp هم‌زمان ممکن نیست. این پرونده همچنان فقط source-evidence QA است، نه اعتبارسنجی مستقل.

### وضعیت اجرای CI برای ممیزی تکمیلی Rijeka

- تغییرات در مخزن ذخیره و بازخوانی شدند. اجرای workflowهای اختصاصی Rijeka و master register برای commitهای این سری آغاز شد، اما jobها با `runner_id=0`، `runner_name=""` و آرایه `steps=[]` خاتمه یافتند.
- این نتیجه خطای تخصیص Runner در GitHub Actions است؛ نه شکست validator و نه موفقیت CI. تا اجرای job واقعی، وضعیت CI این تغییرات را تأییدشده اعلام نمی‌کنیم.

## Cross-publication fouling lineage audit — 2026-12-17

- New report: `literature/RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md`.
- Three Rijeka publications (2022, online 2024/issue 2025, and Sensors 2025) are classified as one linked plant/research publication family. Shared refinery acknowledgement and method lineage are confirmed; exact exchanger tags, time windows and row overlap are not. Do not count three independent datasets.
- The 2025 Sensors paper remains the only source with a detailed public series boundary: one AES exchanger, six channels, 61,170 five-minute records over slightly more than seven months. Raw rows are available on request only.
- The 2020 open-access deposit-ageing visualization article is a generic modelled 22-shell network based on Panchal & Huang-Fu (2000), not another measured refinery time series.
- The 2017 HEFC and journal versions of the Preem/US deposit-aging work describe the same two case studies, not independent datasets.
- New US-case discrepancy: event E is dated 2008-10-28 to 2009-01-02, but Figure 6's x-axis is described as ending around 2008-11-06 and the text notes a shutdown at end-2008. The date remains source-literal; post-clean recovery cannot be assumed from the plotted series.
- Derived Rf, deposit thickness and conductivity in Preem/US are calculated/inferred; the paper states deposit samples were not analyzed. The 2020 model study and the Preem monitoring study are not interchangeable evidence.
- No raw Historian data were acquired, no source values corrected, and no new independent dataset was created.

### CI وضعیت cross-publication audit

- Workflowهای Preem/US و Master Register اجرا شدند اما jobها با runner_id=0، runner_name خالی و steps خالی خاتمه یافتند.
- Runها: 50118280805 (Preem/US evidence QA) و 50118280709 (master register). این‌ها تخصیص‌نیافتن Runner هستند؛ هیچ validator step اجرا نشده و CI موفق اعلام نمی‌شود.

## Algiers and Brazil cross-case fouling audit — 2026-12-17

- New report: `literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`.
- Rechecked the primary publisher records for Algiers Eng 2025, Algiers SAGE 2025, Brazil Apio 2023 and Brazil Soares 2025.
- New internal SAGE discrepancy: Table 2 MFC range 23.50–46.09 kg/s versus Table 3 narrative 23.50–92.72 kg/s; Table 2 MFH 38.98–80.10 kg/s versus Table 3 narrative 23.22–91.42 kg/s. No correction applied.
- SAGE process narrative mentions E102 CBA downstream, but the experimental dataset is identified as E101 CBA. This is now an open measurement-boundary clarification, not evidence that E102 records are included.
- Eng 2025 and SAGE 2025 both identify E101 CBA and 2019-03-14 to 2019-12-17 (290 days); treat as one likely overlapping campaign until raw-row crosswalk.
- Brazil Apio 2023 and Soares 2025 are maintained as separate evidence families. Public sources do not establish same refinery, tags or row overlap. Apio is a constrained-EKF/smoothing case with undisclosed plant boundary; Soares reports 25 exchangers and 57,225 records but raw CSV is not acquired.
- Updated Algiers source-lineage review and README, Brazil QA reports, industrial-fouling README and master register. No raw data were acquired, no records were generated, and no model was rerun.

## EORC and TOTAL thermo-hydraulic data-boundary audit — 2026-12-17

- New report: `literature/EORC-TOTAL-THERMOHYDRAULIC-FOULING-AUDIT-2026-12-17.md`.
- EORC E155AB: the 2017 paper's 1,256-day window is between two major shutdowns. Measured channels include tube-side ΔP, tube inlet/outlet temperatures and flow, shell flow and intermittent shell outlet temperature. About 9% gross-error measurements were removed; shell outlet temperatures were interpolated and shell inlet temperatures heat-balance reconciled. The analysis data are therefore filtered/reconstructed, not an untouched raw Historian export.
- EORC reported duty falls from about 30 MW to 9–10 MW after ~700 days; tube-side ΔP rises from ~1.7 to nearly 4.5 bar. These are source-reported trend values. Apparent deposit thickness/conductivity/composition histories are model-inferred, distinct from measured tags and end-of-run laboratory chemistry.
- EORC source-evidence ledger increased from 25 to 32 records; validator updated to check processing state and model-output provenance. No raw CSV, timestamps or sampling cadence acquired.
- TOTAL: 2019 conference and 2022 journal papers are versions of the same two-site case family, not separate datasets. Normandy cleaning schedule is illustrative; Grandpuits hydraulic model preliminary/under validation.
- TotalEnergies' official sources establish Grandpuits crude refining ceased in March 2021. The repository suffix `2019-2022` is publication lineage, not a proven process-data period. TOTAL source ledger increased from 22 to 24 records and validator updated.
- Master register updated. No raw historian acquired, no synthetic observations created, and no model independently reproduced.

### CI وضعیت EORC / TOTAL audit

- Workflowهای EORC و TOTAL و master register اجرا شدند، اما jobها با `runner_id=0`، نام Runner خالی و `steps=[]` خاتمه یافتند. Runها: EORC `50120264238`, TOTAL `50120355276`, master register `50120264300`, `50120355368`, `50120467914`.
- این وضعیت تخصیص‌نیافتن Runner است؛ هیچ مرحله validator اجرا نشده است. بنابراین CI نه موفق و نه از نظر محتوای validator ناموفق ارزیابی می‌شود. فایل‌ها و CSVها در GitHub بازخوانی و ساختار CSV/تعداد ردیف‌ها با بررسی مستقل محتوا کنترل شدند؛ اجرای واقعی Python validator همچنان نیازمند Runner فعال است.


## ممیزی خط داده‌های تاریخی Petrobras / FoulingTR — 2026-12-17

- گزارش جدید: literature/PETROBRAS-LEGACY-FOULING-LINEAGE-AUDIT-2007-2013-2024-2026-12-17.md.
- 2007: شرح FoulingTR در یک پالایشگاه 360 هزار بشکه/روز با قطار 25 مبدلی.
- 2011: یک مبدل پایین‌دست desalter در CDU با ظرفیت 200 هزار بشکه/روز؛ 378 مشاهده در 604 روز برای تخمین پارامتر و 77 مشاهده در 245 روز پس از shutdown برای پیش‌بینی؛ خطای نسبی متوسط پیش‌بینی 8.9% طبق مقاله و بدون refit پارامترها.
- Rf در مطالعه 2011 خروجی محاسبه‌شده FoulingTR از داده‌های فرایندی PI/Petrox/Xist است، نه یک سنسور مستقیم Rf. داده خام 455 ردیفی دریافت نشده است.
- 2013: شبکه مدل‌شده 35 مبدلی، پنج شاخه، HXهای 28 تا 62؛ داده جریان به Assis et al. (2012) و داده کامل شبکه به Oliveira Filho et al. (2009) ارجاع داده شده است. 65 cleaning action خروجی بهینه‌سازی است، نه سوابق واقعی تعمیرات.
- اختلاف 25 مبدل در منبع 2007 و 35 مبدل در منبع 2013 حل نشده؛ همچنین هم‌پوشانی دقیق tag/row بین مقالات 2009–2013 اثبات نشده است.
- ledger شواهد Petrobras از 15 به 52 ردیف گسترش یافت؛ README، QA و validator به‌روزرسانی شدند. Master Register و dataset-register نیز اصلاح شدند.
- هیچ raw historian، سری زمانی digitized یا داده مصنوعی تولید/ذخیره نشد؛ CI هنوز باید با Runner واقعی اجرا شود.


### کنترل نهایی ساختار و CI — Petrobras audit

- بازخوانی از GitHub: ledger برابر 52 ردیف با 52 شناسه یکتا و 7 ستون؛ Master Register برابر 47 رکورد یکتا و 20 ستون؛ dataset-register برابر 7 رکورد و 10 ستون. همه ردیف‌ها از نظر تعداد ستون با header تطبیق داده شدند.
- در حین کنترل ساختار، یک comma بدون quote در رکورد PTBR-044 و دو ردیف قدیمی Preem در Master Register اصلاح شد؛ داده‌های علمی/مقادیر اصلی تغییر نکردند.
- Workflowهای مرتبط اجرا شدند اما jobها بدون ثبت هیچ step خاتمه یافتند؛ بنابراین هیچ validator اجرا نشده و CI موفق اعلام نمی‌شود. Runها: Petrobras 50121716459، 50121725491، 50121734895، 50122122792؛ Master Register 50121839715، 50122122420، 50122137667.
- وضعیت CI: نیازمند اجرای واقعی روی Runner فعال؛ شکست فعلی به‌عنوان نتیجه validator تفسیر نمی‌شود.


## ماتریس انتخاب دیتاست و طراحی اعتبارسنجی — 2026-12-17

- گزارش جدید: literature/INDUSTRIAL-FOULING-DATASET-SELECTION-AND-VALIDATION-MATRIX-2026-12-17.md.
- اولویت‌های درخواست داده: Rijeka 2025 (61,170 رکورد پنج‌دقیقه‌ای گزارش‌شده)، Algiers E101 CBA 2019 (290 روز)، و Soares Brazil 2025 (25 مبدل و 57,225 رکورد گزارش‌شده). این اولویت به معنی دریافت داده نیست.
- ماتریس نقش‌ها را جدا می‌کند: توسعه مدل، آزمون زمانی قفل‌شده، leave-one-exchanger/branch-out، اعتبارسنجی هیدرولیکی، رخداد پاک‌سازی و اعتبارسنجی مستقل بین پالایشگاه‌ها.
- هیچ مجموعه raw Historian کامل در مخزن دریافت نشده است؛ بنابراین فعلاً هیچ اعتبارسنجی مستقل بین پالایشگاه‌ها قابل ادعا نیست.
- رجیستر صنعتی با دو ردیف مستقل Algiers E101 CBA 2019 و Brazil Soares 2025 تکمیل شد؛ Apio 2023 به‌صورت پرونده مستقل باقی ماند.
- هیچ داده خام، سری زمانی مصنوعی یا ردیف digitized جدید ساخته نشد؛ فقط رجیستر و ماتریس تصمیم به‌روزرسانی شد.


## EPA ICR public-asset audit — 2026-12-17

- ممیزی صفحه رسمی EPA با رجیستر فایل‌های مخزن تطبیق داده شد.
- 15 باینری آرشیوشده همچنان به‌عنوان subset تأییدشده‌اند: یک ACCDB مربوط به Component 1، سه ZIP مربوط به Component 2 و یازده PDF یادداشت داکت.
- یک Workbook مربوط به Component 3 و هشت spreadsheet همراه Component 4 در صفحه رسمی فهرست شده‌اند، اما در مخزن موجود نیستند؛ برای هر هشت spreadsheet ردیف مستقل در crosswalk افزوده شد. وجود PDF متناظر به معنی آرشیو شدن فایل Excel نیست.
- اسناد facility submission در docket items 0064–0069 هنوز به‌صورت attachment-level برای وضعیت non-CBI غربال نشده‌اند. دو ACCDB بزرگ Component 2 نیز mirror نشده‌اند.
- گزارش تفصیلی: `datasets/EPA-2011-Refinery-ICR/EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md`.
- نتیجه علمی: EPA ICR منبع زمینه پالایشگاهی و شیمی خوراک است؛ نه stream-level HEN، نه raw Historian و نه مجموعه اعتبارسنجی مستقل Fouling.
- این ممیزی asset inventory را کامل‌تر می‌کند، اما دریافت فایل‌های باقی‌مانده و بررسی attachmentها همچنان باز است. هیچ فایل جدیدی در این مرحله دانلود یا به مخزن اضافه نشده است.


## EPA + Swedish primary-source audit closeout — 2026-12-17

- New consolidated closeout: literature/EPA-SWEDISH-PRIMARY-SOURCE-AUDIT-CLOSEOUT-2026-12-17.md.
- EPA: review of available archived primary-source evidence is closed. The archive still lacks the Component 3 Excel workbook, eight Component 4 companion spreadsheets, two standalone Component 2 ACCDBs and attachment-level screened facility submissions 0064–0069. Existing 15 binaries remain a verified subset, not a complete EPA asset mirror.
- EPA scientific disposition: Component 1 and 2 schema inventories are contextual facility/unit/emissions data, not stream-level HEN data. Component 3 includes nine selected public facility-average transcriptions and aggregate tables, not the complete five-tab workbook/130 submissions; preserve BDL/DLL/ADL and EPA's non-final QA warning. Component 4 memo PDFs are archived; paired spreadsheets remain missing.
- Swedish: full 2020 article/PDF and repository transcriptions re-reviewed. 90 cold + 122 hot = 212 streams; most exchanger temperatures/loads collected in 2008. Aggregate arithmetic and 28 Table 1 scenario rows are reconciled. The 146 MW hot/cold inventory difference is diagnostic-only, not a closed-network residual.
- The 2020 Swedish 212-stream paper cites Preem LYR Part I/II, establishing the same site lineage; 2008 versus 2010/2011 source dates and missing row IDs mean exact overlap is unproven. Keep aggregate and row-level records separate.
- Closeout boundary: available-source review closed for both; EPA attachment acquisition and Swedish 212-row stream-table acquisition remain open. No raw Historian, complete 212-row table, new data rows or independent cross-refinery validation is claimed.
- No new CI run is claimed for this documentation-only closeout.


## Preem and REF-X primary-source audit closeout — 2026-12-17

- Consolidated report: literature/PREEM-REFX-COMPREHENSIVE-PRIMARY-SOURCE-AUDIT-2026-12-17.md.
- Preem: available-source review closed. 2017 conference and journal article versions are one case family; Preem Göteborg and unnamed US refinery remain separate sites. E45/E5AB/E50ABC operating ranges and E45 selected windows reconciled; US five cleaning events preserved. Rf, deposit thickness, conductivity and deposit age are inferred/fitted; ±10% pressure-drop uncertainty and 43/200 μm roughness are assumptions/sensitivity bounds. Event E plot boundary and unrecorded bypasses remain limitations. Raw Historian not acquired.
- REF-X: available-source review closed. 1,240-day network case = 22 channels (5 flow +17 temperature), 27,280 channel-time values; Figure 15 shows only 10 inlet channels. The thesis days 250–450 fit subset (200 days) is separate from the 2019 E04 paper's 445-day estimation +729-day prediction (1,174 days). E04 balance residual is within ±10%, duty uses average of both-side calculations, and shell-side deposit states are model outputs. Direct plant pressure-drop validation unavailable.
- REF-X 2022 five-exchanger network is four double-shell + one single-shell represented as nine model sections; 37 exchanger/8 HEN comparisons are model cases, not independent historian datasets. 1.4% cost difference is Model B vs Model A simulation, not observed plant economic validation.
- Table 3 is a transcription from publisher-rendered table; publisher CSV export not verified. Table 4 is separate; 2020 Appendix A2/A3 are model inputs, not time series.
- Updated PREEM-US and REFX-HOTEND README/QA reports and industrial dataset register. No raw files were acquired; exact 1240/1174 row overlap remains unverified. No new CI run is claimed.


## تکمیل ممیزی Brazil و Petrobras — 2026-12-17

- گزارش جامع: `literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md`.
- دفتر محاسبات: `literature/BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv`.
- Soares 2025: سه کنترل RMSE=√MSE با اعداد منتشرشده سازگار با گردکردن؛ تفاوت رتبه مدل‌ها بر حسب metric روشن شد؛ raw CSV همچنان در دسترس نیست.
- Apio 2023 از Soares 2025 و از خانواده Petrobras جدا باقی ماند؛ هیچ اشتراک refinery/tag/row اثبات نشده است.
- Petrobras: ممیزی یک مطالعه هیدرولیکی 2011 جدید به پرونده اضافه شد (شاخه 7 مبدلی، دو pressure indicator، داده‌های flow/branch-ΔP در 2007-02 تا 2008-03، ضخامت مؤثر مدل‌شده 0.12–0.54 mm).
- رابطه استوانه‌ای Rf با Di=14.85 mm و kf فرضی 0.5 W/(m K) بازحساب شد: 0.0002419605 و 0.0011212872 m²K/W؛ اختلاف با نقاط انتهایی منتشرشده به‌ترتیب حدود -2.44% و +0.29% است و فقط یک کنترل تقریبی است.
- مطالعه 2011 سه پالایشگاه ناشناس نیز جدا ثبت شد: throughputهای 190k/105k/308k bpd، افق‌های 2076/1250/1574 روز و افت متوسط heat absorbed برابر 10.5/16.2/6.9%.
- رجیستر Petrobras از 52 به 70 ردیف شواهد افزایش یافت؛ validator برای ساختار و فرمول Rf توسعه داده شد.
- محدودیت‌ها: raw Historian/CSV، cadence، timestamp، tag dictionary، cleaning logs و مجوز بازتوزیع دریافت نشده‌اند؛ 25 در برابر 35 مبدل همچنان حل‌نشده است؛ هیچ اعتبارسنجی مستقل بین پالایشگاه‌ها انجام نشده است.
- وضعیت CI این تغییرات: سه workflow مربوط به Petrobras، Brazil و master register با conclusion=failure خاتمه یافتند، اما jobها runner_id=0 و steps=[] داشتند؛ اسکریپت‌های QA اصلاً اجرا نشده‌اند. این شکست زیرساختی/عدم تخصیص runner است، نه شکست assertionهای validator. موفقیت CI ادعا نمی‌شود.
- گام بعد: بازخوانی فایل‌های تغییرکرده و commit نهایی، سپس بررسی وضعیت واقعی Actions.


## بستن موارد باز رجیستر و مستندات — 2026-12-17

- گزارش تعیین تکلیف: `research-management/REGISTER-AND-DOCUMENTATION-CLOSEOUT-2026-12-17.md`.
- رجیستر مرکزی: 47 رکورد داده؛ رجیستر صنعتی fouling: 9 خانواده شواهد؛ پوشه‌های سطح اول datasets: 47. این شمارش‌ها واحدهای متفاوت‌اند.
- P0-05 (تطبیق مسیرهای شواهد برای پرونده‌های ممیزی‌شده): CLOSED در محدوده اسناد بررسی‌شده؛ این به معنی ممیزی علمی مجدد تمام فایل‌های تاریخی نیست.
- P0-07 (ثبت baseline): CLOSED برای baseline بررسی‌شده `26835e8a75427cc11a88317c4d3bcd9b8c02e043`؛ تغییرات بعدی با commitهای Git دنبال می‌شوند.
- P0-06 (تعیین بازبین مستقل): OPEN / BLOCKED؛ نام و پذیرش بازبین انسانی دوم ثبت نشده است.
- رجیستر fouling اصلاح شد: Petrobras از 52 به 70 ردیف evidence ledger همگام شد.
- وضعیت EPA در Master Register به «ممیزی منابع عمومی موجود بسته؛ acquisition و attachment screening باز» تفکیک شد.
- رجیستر درخواست‌ها از نظر اداری بازبینی شد؛ 13 درخواست فاقد رسید همچنان DRAFT / NOT SENT هستند. هیچ مکاتبه بیرونی ارسال نشده است.
- موانع اصلی باقی‌مانده: raw historian، فایل‌های EPA، جدول کامل 212 جریان Swedish، workbook کامل Preem، داده Rijeka و REF-X و Soares، مجوزهای حقوقی، اختلاف‌های source-level و اجرای واقعی CI روی runner فعال.
- سه run اخیر Brazil/Petrobras/master به علت `runner_id=0` و `steps=[]` اجرا نشده‌اند؛ PASS یا شکست validator اعلام نمی‌شود.
- هیچ raw data، پاسخ نویسنده، مجوز جدید، بازبینی مستقل یا اعتبارسنجی بین پالایشگاه‌ها در این مرحله ادعا نمی‌شود.


### پیگیری CI پس از اصلاح رجیسترها — 2026-12-17

- run رجیستر مرکزی: `50132554247`؛ run رجیستر fouling: `50132544242`؛ هر دو conclusion=failure.
- jobها `steps=null` برگرداندند و دریافت log با `BlobNotFound` ناموفق بود؛ بنابراین اجرای validator قابل اثبات نیست. این رخداد شکست assertion داده‌ها محسوب نمی‌شود و PASS هم نیست.
- کنترل ساختاری مستقل متن CSV: رجیستر مرکزی 47 رکورد با 20 ستون؛ رجیستر fouling 9 رکورد با 10 ستون. این کنترل جایگزین اجرای CI نیست.


## ممیزی سراسری تمام پوشه‌های دیتاست و اسناد QA — 2026-12-17

- گزارش کامل: datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.md.
- ماتریس ماشینی: datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv.
- درخت GitHub در پایان این مرحله: 47 پوشه سطح اول و 1,106 فایل زیر datasets/؛ README سطح اول برای هر 47 پوشه موجود است.
- 47 سند QA موجود پیش از این ممیزی بازخوانی شدند؛ 15 سند QA استاندارد/تعیین‌تکلیف alias افزوده شد؛ مجموع فعلی 62 سند QA در 46 پوشه است. industrial-case-studies تنها پوشه بدون QA مستقل است و نقش container دارد؛ دو پرونده فرزند آن README اختصاصی دارند و داده stream machine-readable ندارند.
- پوشه‌های بدون QA استاندارد قبلی که بررسی/مستندسازی شدند شامل normalized، Kaduna، Zawia، دو نسخه Zawiya، Rijeka published-summary، REF-X/2020، آرشیو binary، recovered-public و open-industrial-historian بودند.
- یافته مهم normalized: 223 ردیف؛ 207 pass، 10 review، 2 fail و 4 not testable. Case 23 C10 همچنان اختلاف عمده دارد.
- Zawiya 2022 C-1/C-2 اختلاف منبعی دارند؛ نسخه‌های 2024/2026 برای همان پالایشگاه و همان خانواده داده‌اند، نه سایت‌های مستقل.
- Rijeka 61,170 و REF-X 1,240 روز صرفاً اعداد گزارش‌شده در منبع‌اند؛ ردیف‌های خام در مخزن موجود نیستند.
- raw-public-binaries manifest: 25 تلاش، 22 دانلود موفق، 3 ناموفق، جمع حجم manifest برای دانلودهای موفق 163,089,034 بایت؛ در این ممیزی hash تازه باینری‌ها انجام نشد.
- این ممیزی ساختاری و مستنداتی تکمیل شد؛ اعتبارسنجی فیزیکی همه منابع، دریافت داده خام و اعتبارسنجی مستقل بین پالایشگاه‌ها تکمیل نشده‌اند.


## بازبینی علمی تکمیلی و وضعیت قطعی پوشش QA — 2026-12-17

- گزارش تفصیلی: `research-management/SCIENTIFIC-DATASET-QA-FOLLOW-UP-AND-CLOSURE-2026-12-17.md`.
- 47 پوشه سطح اول و 1,106 فایل زیر `datasets/`؛ از این تعداد 1,090 فایل داخل پوشه‌ها و 16 فایل مستقیماً در ریشه `datasets/` قرار دارند.
- 47 README سطح اول و 62 سند QA در 46 پوشه؛ پوشه `industrial-case-studies` یک container کیفی است و دو زیرپرونده آن مستندند.
- ماتریس CSV قبلی با schema مورد انتظار `validate_dataset_directory_coverage.py` تطبیق داده شد. بازاجرای مستقل assertions، 47 پوشه، README flags، artifact paths، alias و count fields را بدون خطا تأیید کرد.
- رجیستر مرکزی 47 رکورد یکتا و 20 ستون دارد؛ تمام مسیرهای ثبت‌شده resolve می‌شوند. پنج container/derived folder عمداً به‌عنوان دیتاست مستقل در رجیستر اصلی نیامده‌اند و در ماتریس پوشه‌ها ثبت‌اند.
- در ممیزی 180 ردیف، allowlist provenance در `rerun_energy_balance_audit.py` اصلاح شد تا 9 ردیف Zawiya 2026 با CP و enthalpy change گزارش‌شده نیز واقعاً بازحساب شوند؛ 180 خروجی و 19 خلاصه با بازاجرای مستقل منطبق‌اند.
- سه لایه داده جدا هستند: canonical 223 ردیف (130 pass، 2 review، 1 fail، 64 CP غیرمستقل، 23 duty غیرمستقل، 3 phase-change)؛ ممیزی 180 ردیفی (137 direct، 42 derived، 1 missing)؛ staging audit 223 ردیفی (207 pass، 10 review، 2 fail، 4 not_testable).
- 260 رکورد source-evidence در 9 خانواده بررسی شدند؛ نقص unit در PTBR-069 اصلاح شد. این رکوردها observation خام نیستند.
- شناسه‌های تکراری EV در رجیستر شواهد رفع و EV-068 تا EV-079 یکتا شدند.
- اجرای Actions run `50134520351` در attempt دوم نیز بدون step و بدون log قابل دریافت شکست خورد؛ Python validators اجرا نشده‌اند و CI PASS نیست.
- موانع باقیمانده: raw historian، مجوزها، بازبین مستقل، اختلاف‌های منبعی، اعتبارسنجی بین‌پالایشگاهی و اجرای موفق CI.


## بستن موانع دسترسی داده و بازبینی مستقل — 2026-12-17

- برنامه اولویت‌بندی دسترسی داده در `research-management/DATA-ACCESS-BLOCKER-RESOLUTION-PLAN-2026-12-17.md` ثبت شد؛ REQ-02 Rijeka، REQ-03 REF-X و REQ-12 Algiers در اولویت P0 قرار گرفتند.
- بسته بازبینی مستقل و فرم گزارش داور در `research-management/INDEPENDENT-SCIENTIFIC-REVIEW-PACKAGE-2026-12-17.md` ایجاد شد.
- وضعیت 13 درخواست قبلی همچنان مطابق شواهد DRAFT / NOT SENT است؛ هیچ ایمیل، درخواست داده یا مجوز بیرونی در این مرحله ارسال/دریافت نشده است.
- بازبین مستقل انسانی هنوز نامزد/تعیین نشده؛ دعوت‌نامه ارسال نشده و گزارش مستقل دریافت نشده است. P0-06 همچنان OPEN / BLOCKED است.
- raw Historian پالایشگاهی با timestamps و tag dictionary هنوز در مخزن موجود نیست؛ cross-refinery validation همچنان NOT PERFORMED است.
- مسیر fallback برای منابع ردشده/غیرقابل‌دسترس تعریف شد: استفاده محدود از داده‌های منتشرشده و محاسبات بازتولیدپذیر با حفظ برچسب provenance؛ بدون تبدیل داده نموداری، شبیه‌سازی یا synthetic به historian.
- معیار پذیرش داده خام، مجوز استفاده، metadata، زمان‌بندی، واحدها، رویدادهای cleaning، split زمانی و hash در برنامه دسترسی داده ثبت شد.
- نتیجه: موانع قابل‌حل درون مخزن مستند و برای پیگیری اولویت‌بندی شدند؛ موانع بیرونی به‌دروغ بسته اعلام نمی‌شوند.


## عدم پاسخ نویسنده و تغییر مسیر — 2026-12-17

- کاربر اعلام کرده درخواست خود را برای نویسنده ارسال کرده اما پاسخی نگرفته و احتمال پاسخ پایین است.
- به علت نامشخص بودن شناسه درخواست، نام گیرنده، تاریخ و رسید، این گزارش در رجیستر به‌صورت USER-REPORTED SENT — UNVERIFIED / NO RESPONSE REPORTED ثبت شده؛ به هیچ REQ خاصی حدساً نسبت داده نشده است.
- یک پیگیری نهایی پس از 7–14 روز از ارسال اولیه فقط در صورت تمایل کاربر پیشنهاد می‌شود؛ در صورت تداوم سکوت، NO RESPONSE / ACQUISITION BLOCKED و ادامه با داده‌های عمومی دارای مجوز.
- هیچ مجوز ضمنی از سکوت نویسنده استنباط نمی‌شود. داده خام هنوز دریافت نشده است.
- سیاست عدم پاسخ و مسیر جایگزین در research-management/DATA-ACCESS-BLOCKER-RESOLUTION-PLAN-2026-12-17.md ثبت شده است.


## بررسی سرنخ‌های دانلود از هوش مصنوعی خارجی — 2026-12-17

**گزارش تفصیلی:** `literature/EXTERNAL-AI-DATASET-LEADS-AND-DOWNLOAD-LINKS-AUDIT-2026-12-17.md`  
**رجیستر ماشین‌خوان:** `literature/EXTERNAL-AI-DATASET-LEADS-AND-DOWNLOAD-LINKS-REGISTER-2026-12-17.csv`

- هشت مجموعه اولویت‌دار (Rijeka، REF-X، Algiers E101، Preem، Swedish 212-stream، Suez ADU، Brazil/Soares و EPA) از این جست‌وجو raw refinery Historian عمومیِ قابل دانلود به دست ندادند.
- RareTechSEA1-60: صفحه Kaggle و استفاده آن در مقاله ثانویه 2026 تأیید شد؛ مقاله 2,358 مشاهده بیرونی از PHE گزارش می‌کند. فایل اصلی، تعداد کل ردیف‌ها، schema، provenance و licence مستقلأ هنوز ممیزی نشده‌اند. این داده پالایشگاه/قطار پیش‌گرمایش نفت خام نیست.
- Figshare ادعایی 11 مبدل: رکورد مستقیم، DOI، فایل‌ها و licence تأیید نشدند؛ صرفاً سرنخ نامعتبر/باز برای جست‌وجوست و به‌عنوان دیتاست acquired ثبت نمی‌شود.
- GitHub Heat Exchanger Fouling & Maintenance Optimization: مخزن عمومی و README بررسی شد؛ خروجی‌ها مدل‌شده/محاسباتی و workflow حسگر synthetic است، نه raw plant Historian.
- Heat-Exchanger-Prediction/data.xlsx: ادعای خروجی خارجی در این pass مستقلاً قابل تأیید نبود.
- Petrobras 3W Dataset 2.0.0: انتشار Scientific Data 2026، Figshare، فایل‌های Parquet و CC BY 4.0 را تأیید می‌کند؛ داده چاه نفت upstream است، نه مبدل/پالایشگاه. این منبع قبلاً در `datasets/open-industrial-historian/README.md` ثبت شده و دانلود مجدد/تکثیر نشد.
- EPA Component 2: لینک‌های ارائه‌شده در خروجی خارجی مربوط به emission inventory هستند؛ در ممیزی قبلی ثبت شده‌اند و داده fouling/HEN نیستند. هیچ باینری EPA تکراری دانلود نشد.
- سایر ادعاهای Kaggle synthetic shell-and-tube و OpenPinch crude_preheat_train.json تا دریافت URL و فایل/metadata رسمی تأیید نشده‌اند.
- **تغییر در شمار datasetهای اصلی:** هیچ موردی به‌عنوان raw refinery dataset جدید به master register افزوده نشد؛ این مرحله فقط source-lead screening است. هیچ فایل داده جدیدی دانلود یا به مخزن اضافه نشده است.
- **نتیجه کلیدی:** شکاف raw refinery Historian و independent refinery-HX validation همچنان باز است. برچسب‌های raw/measured، digitized، calculated، simulated و synthetic نباید مخلوط شوند.


### تکمیل طراحی محاسباتی مقدماتی — 2026-12-17
- سند روش محاسباتی: `research-management/COMPUTATIONAL-METHOD-SPECIFICATION-v1.md`؛ تعریف داده canonical، الگوریتم PTA، طبقه‌بندی استقلال داده، سناریوهای عدم‌قطعیت، فرمول fouling و آزمون‌های نرم‌افزاری.
- ممیزی کفایت ورودی REF-X: `research-management/REFX-MODEL-INPUT-SUFFICIENCY-AUDIT-2026-12-17.md`؛ جدول 4 مقاله 2022 ورودی‌های اسمی/خواص پنج جریان را گزارش می‌کند، اما سری خام 1,240روزه منتشر نشده است.
- رأی فعلی REF-X: بازتولید دینامیکی 1,240روزه و اعتبارسنجی مستقل غیرقابل انجام با داده‌های فعلی؛ اجرای سناریوی اسمی فقط پس از تکمیل RX-01 تا RX-06 مجاز است.
- هیچ PTA یا شبیه‌ساز جدیدی در این مرحله اجرا نشده و هیچ نتیجه عددی تازه تولید نشده است.


## تکمیل پروتکل اجرایی پژوهش — 2026-12-17

- سند `research-management/EXECUTABLE-STUDY-PROTOCOL-v1.1.md` ثبت شد.
- سند، سؤال و estimandهای اصلی، دروازه‌های پذیرش هر case، توالی تحلیل، تفکیک سناریوهای منبع، قواعد حساسیت و robustness، شرط مشروط تحلیل fouling، برنامه شکل‌ها/جدول‌ها و معیارهای توقف/ادامه را مشخص می‌کند.
- این سند پیش‌ثبت روش است؛ اجرای PTA، تأیید نوآوری، نهایی‌شدن caseها یا عبور از آزمون‌ها را ادعا نمی‌کند.
- وضعیت Phase 2 همچنان IN_PROGRESS است.
- اقدام بعدی: تکمیل case eligibility worksheet و ممیزی کفایت ورودی‌ها، سپس پیاده‌سازی و آزمون واحد PTA با benchmarkهای مستقل از caseهای صنعتی.


## غربالگری اولیه صلاحیت مطالعات — G2 — 2026-12-17

- سند `research-management/CASE-ELIGIBILITY-WORKSHEET-G2-2026-12-17.md` بر اساس رجیستر انتخاب مطالعات و گزارش‌های QA موجود ایجاد شد.
- نتیجه موقت: سه مورد Zawia naphtha reformer، Shiraz distillation و یک نسخه از lineage زاویا CDU برای پیاده‌سازی PTA حالت پایا نامزد هستند؛ Kaduna فقط benchmark ثانویه بازتولید الگوریتم است.
- این سه مورد، سه مجموعه Historian مستقل نیستند و هیچ‌کدام اعتبارسنجی مستقل حسگر/داده خام را فراهم نمی‌کنند.
- G2 فقط برای شروع پیاده‌سازی PTA به‌صورت PROVISIONAL GO است؛ بازبینی مستقل رونویسی‌ها، مرزبندی جریان‌ها، مجوزها و checklist سند هنوز لازم است.
- Fouling و temporal validation همچنان از این تصمیم عبور نکرده‌اند.


## اجرای اولیه الگوریتم Pinch — 2026-12-18

**وضعیت:** PTA v0.1.0 روی شاخه \`feature/pta-engine-v0.1\` ایجاد شده و Pull Request برای بازبینی آماده‌سازی می‌شود؛ هنوز به \`main\` ادغام نشده است.

### خروجی‌های ثبت‌شده
- ماژول \`pta.py\` با الگوریتم heat-cascade برای جریان‌های sensible با CP ثابت.
- 12 آزمون واحد محلی موفق؛ آزمون‌های تحلیلی دستی، edge case، invariance ترتیب جریان، split-stream، scaling، و ورودی ناقص.
- schema خروجی JSON و اسکریپت بازتولید با کنترل SHA-1 فایل منبع.
- شش اجرای اولیه: یک اجرای Shiraz با ΔTmin منبع 22.3°C و پنج اجرای حساسیت Zawia در 10، 15، 20، 25 و 30°C.
- خلاصه نتایج و manifest provenance ثبت شده‌اند.
- اجرای محلی compileall و اعتبارسنجی schema برای شش خروجی موفق بوده‌اند؛ این‌ها هنوز نتیجه GitHub Actions نیستند.

### محدودیت‌های قطعی
- Shiraz و Zawia فقط رونویسی جداول steady-state هستند؛ raw Historian، سری زمانی fouling و اعتبارسنجی مستقل سنسوری محسوب نمی‌شوند.
- QHmin بسیار کوچک Shiraz (0.273 kW در مبنای CP×ΔT) با دقت/مبنای اعداد چاپ‌شده پایدار نیست؛ sign عدم‌توازن میان مبنای duty چاپ‌شده و CP×ΔT تغییر می‌کند.
- مقایسه عددی با benchmark آکادمیک مستقل هنوز تکمیل نشده است؛ CP خالی 10SP1 از Q/ΔT استنتاج نشده است.
- اجرای Zawiya CDU به انتخاب نسخه و تأیید مسیر/ورودی دقیق نیاز دارد.
- GitHub Actions هنوز باید اجرا و logهای آن بررسی شوند؛ نتیجه CI تا زمان مشاهده run ثبت نمی‌شود.
- بازبین مستقل انسانی منصوب نشده و اعتبارسنجی صنعتی مستقل همچنان باز است.

### وضعیت مرحله‌ای
- PTA core + local tests: COMPLETED FOR v0.1.0 (local).
- Source-hash-guarded case runner + six initial runs: COMPLETED locally.
- GitHub publication: branch created; draft PR #3 open and not merged; two Actions runs failed without step/log payload; CI infrastructure/runner cause unresolved.
- External literature benchmark, third refinery case, independent review: PENDING.


### ثبت داده‌ها و ارجاعات کامل PTA — 2026-12-18

دو سند مرجع به شاخه پژوهش افزوده شد:
- \`research-management/PTA-DATA-PACK-AND-FULL-REFERENCES-2026-12-18.md\`: ارجاعات کامل، لینک مقاله و PDF، محل دقیق جدول/صفحه، داده‌های ورودی، مبنای duty، نتایج شش اجرا، محدودیت مجوز، hashها و محدودیت ادعاها.
- \`research-management/PTA-SOURCE-REGISTER-2026-12-18.csv\`: رجیستر ساختاریافته منابع و provenance.

فایل‌های ورودی اصلی بدون جایگزینی حفظ شده‌اند:
- \`datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv\`
- \`datasets/Zawia-refinery-2026/processed/streams.csv\`

محدودیت‌ها: داده‌ها رونویسی جداول منتشرشده‌اند، نه raw Historian. مجوز بازنشر مقاله Shiraz مشخص نیست و برای Zawia مجوز CC BY-NC 4.0 درج شده است. اختلاف صفحه‌بندی منبع Shiraz و اختلاف جزئی targetهای Zawia ثبت شده‌اند. PR #3 باز و ادغام‌نشده است.


## PTA case expansion — Zawiya CDU 2026 — 2026-12-18

- Added Ali et al. (2026) Zawiya CDU Unit 10 as the third steady-state PTA case; canonical nine-stream input already existed at `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv` and was not duplicated.
- Verified source locations: Table 1, printed pp.157–158; Table 2/Section 4.1, printed p.163; journal landing identifies CC BY-NC 4.0.
- Independent constant-CP heat-cascade calculation at ΔTmin=20 °C reproduces QHmin=23,457.156 kW, QCmin=10,882.814 kW, heat recovery=47,800.391 kW and pinch 126/106 °C.
- Source duty QA: cold CP×ΔT exceeds source ΔH sum by 0.014 kW due to displayed CP rounding; hot rows match to printed precision. This is not independent sensor validation.
- 2022 hot-utility target remains 23,831.5 kW, about 374.4 kW higher; the 2026 article attributes this to stream-data/net-balance differences. 2022 remains a separate source version; 2024 and 2026 are treated as one matching data lineage.
- Added case QA, source-version audit, and a source-hash-guarded run entry to `scripts/run_pta_reference_cases.py`.
- The summary CSV and provenance manifest have not yet been regenerated after the runner update. GitHub Actions remains unresolved; latest run 50156132392 failed with both Python matrix jobs returning `steps=null` and no logs URL. Previous job-log requests returned 404. Do not claim CI pass.
- Raw Historian/time-series/fouling data and independent refinery validation remain unavailable.


## Zawiya CDU source-version crosswalk — 2026-12-18

- Directly compared Rahouma et al. (2022) Table 1 p.6/Figure 5 p.11, Rashed et al. (2024) Table 1 pp.112–113 and Ali et al. (2026) Table 1 pp.157–158.
- 2024 and 2026 stream tables match at displayed precision for all nine streams and are treated as one data lineage.
- 2022 repeats the same Ts/Tt/CP values but its cold ΔH entries do not match CP×|ΔT|: C-1 residual +2,011.296 kW; C-2 residual −2,385.592 kW; C-3 residual +0.043 kW. Figure 5 also shows C-2 53,951.2 kW vs Table 1 53,915.2 kW.
- 2022 Table 1 ΔH net deficit = 12,948.3 kW; CP×|ΔT| net deficit = 12,574.342 kW. 2022 reported QHmin−QCmin = 12,948.7 kW. The 2022 QHmin cannot be reproduced from the published CP/T inputs with standard PTA.
- The 2024/2026 tables yield net duty 12,574.328 kW and target difference 12,574.342 kW. No source values were altered or combined.
- Full calculation: `research-management/ZAWIYA-CDU-2022-2026-SOURCE-VERSION-CROSSWALK-2026-12-18.md`.
- Status: 2024/2026 selected for reproducible PTA; 2022 retained as a conflicting source record pending original HINT input or author clarification. This is not independent plant validation.
- PTA CI path filters now include the Zawiya CDU 2026 CSV for both push and pull_request events. Latest workflow run 50157358447 still failed with both jobs returning steps=null and logs_url=null; root cause remains undetermined.


## PTA v0.1 next-step checkpoint — 2026-12-18

- The source-hash-guarded runner contains seven declared executions: Shiraz (1), Zawia reformer sensitivity (5), and Zawiya CDU (1). All three CSV source files were fetched from the branch and their current Git blob SHA-1 values match the runner guards.
- `PTA-ENGINE-README.md` was corrected from six to seven cases and verified after commit `8b94351508f02eb0a8880c2b66dee84611b23e36`.
- GitHub Actions run `50157847677` was retried (attempt 2) and failed again. Both matrix jobs expose empty step lists; job-log retrieval returns 404/BlobNotFound. The failure stage and cause remain unknown; do not classify it as a code/test failure or a pass.
- The current summary CSV is still the six-row version; the provenance manifest is still the old two-source version. The seven-run JSON batch and regenerated summary/manifest have not been verified or committed. No seven-run result is asserted here.
- PR #3 remains open, draft and unmerged. Merge is blocked pending verified seven-run regeneration, diagnosable/passing CI, and independent review.
- Next action: execute the exact repository runner in a working Python environment, validate all seven JSON outputs against Draft 2020-12 schema, rerun pytest and compileall, then update and verify the batch JSON, summary CSV and manifest. If execution remains unavailable, preserve the blocker explicitly rather than inserting expected values as if generated output.


## External PTA numerical benchmark checkpoint — 2026-12-18

- Added two literature-derived regression cases in `tests/test_pta_literature_benchmarks.py`: NPTEL Tutorial-02 Problem 1 (7 streams, ΔTmin=10 °C) and Cornell Process Design's Towler–Sinnott example (4 streams, ΔTmin=20 °C).
- Independent interval-cascade calculations reproduce NPTEL QHmin=3,025 kW, QCmin=3,575 kW, shifted pinch 35 °C (actual hot/cold 40/30 °C), and Cornell QHmin=2,900 kW, QCmin=600 kW, shifted pinch 90 °C (actual hot/cold 100/80 °C).
- Full input tables, sources, calculations and claim limits are recorded in `research-management/PTA-INDEPENDENT-NUMERICAL-BENCHMARK-2026-12-18.md`.
- These are academic teaching benchmarks, not refinery/experimental validation. The regression tests are committed but GitHub Actions execution remains unverified: run 50163022471 failed with empty step payloads and no logs URL.
- The seven-row summary CSV and three-source manifest have been updated. The full batch JSON remains uncommitted pending a diagnosable exact runner execution and artifact verification.
- CI workflow now attempts to upload the three PTA result files as a run artifact, allowing the generated batch and provenance files to be retained when the runner reaches those steps.


## PTA seven-case reproduction completed locally — 2026-12-18

- Normalized the runner's result input paths to repository-relative paths for portable, deterministic output. Updated runner Git blob SHA-1: `5884a547500a3e63a29b7bab962c819cbd08cdcd`.
- Executed the exact branch runner locally using exact fetched branch copies of the PTA engine, runner, original tests, schema and three source CSVs. Runner exit code 0; all seven cases completed.
- All three source hash guards passed. All 7 result objects passed Draft 2020-12 schema validation (0 errors). Full pytest suite: **14 passed**. `compileall`: passed.
- Maximum absolute energy identity residual: 3.637978807091713e-12 kW.
- Seven-row summary CSV is committed and its Git blob SHA-1 matches local runner output exactly: `25805765bca5a3954d3bc0a4bf39cbab10a5d7c7`.
- Provenance manifest is committed and its Git blob SHA-1 matches local runner output exactly: `07ee254c759d9e6e4cc15de9393905bd297da4a2`.
- Full interval-level JSON batch was generated locally and its SHA-256/Git blob hash are recorded in the manifest, but the 67 KB JSON batch file is not yet committed. The workflow includes an artifact upload step to retain it when CI can run.
- Latest GitHub Actions run `50163111462` still failed with empty job-step payloads, no log URLs and no artifacts. Local validation is complete; GitHub-hosted CI remains unverified and the infrastructure cause is unresolved.
- PR #3 remains open, draft and unmerged. Next gates: obtain a diagnosable/passing GitHub Actions run, commit the full batch JSON (or retrieve it from the workflow artifact), and complete independent review.


## Latest CI observation — 2026-12-18

- Latest Actions run `50164063231` failed for both Python matrix jobs. Both jobs expose no steps or log URLs, and the run produced no artifacts; the configured artifact-upload step was not reached.
- The GitHub-hosted CI failure remains an observability/runner blocker with unknown cause. Do not infer a code failure from the empty job payload.
- Local seven-case runner execution, 14 pytest tests, compileall and 7/7 schema validation are complete and recorded above. The full interval-level JSON batch remains generated locally but not committed.

## EXP-19 update — 2026-12-18

- The active computational branch is feature/pta-engine-v0.1; draft PR #3 remains the canonical PTA implementation line.
- EXP-15 to EXP-18 are already documented on that branch. A separate duplicate PTA implementation/PR was closed after this fuller implementation was discovered; do not merge the duplicate branch.
- EXP-19 generated a pinch-zone stream-pair compatibility graph from the committed EXP-18 segmentation: 29 candidate pairs across Zawia reformer (1 above, 9 below) and Zawiya CDU (9 above, 10 below).
- Script: scripts/screen_hen_match_candidates.py; test: tests/test_hen_match_candidates.py; output: results/hen-screening/EXP-19-MATCH-COMPATIBILITY-CANDIDATES-2026-12-18.csv; report: research-management/EXP-19-PINCH-ZONE-MATCH-COMPATIBILITY-SCREEN-2026-12-18.md.
- The new script and test were added to PTA CI path filters. GitHub Actions runs were queued at the time of this update; no passing status is claimed yet.
- EXP-19 is only a necessary-condition compatibility screen. No exchanger duty allocation, match topology, exchanger sizing, hydraulics, economics or field validation is established.
- Next: formulate a constrained above-/below-pinch duty-allocation model with explicit segment energy conservation, temperature feasibility, stream splitting and no cross-pinch transfer. Treat infeasibility as a valid outcome; do not force a network.

## EXP-20 formulation gate — 2026-12-18

- سند `research-management/EXP-20-HEAT-MATCH-FEASIBILITY-FORMULATION-AND-SCOPE-GATE-2026-12-18.md` ثبت شد.
- این مرحله فقط specification است؛ هیچ duty allocation، solver run یا feasible HEN ادعا نمی‌شود.
- اصلاح تفسیر EXP-19: 29 زوج ثبت‌شده فقط زوج‌های دارای هم‌پوشانی بازه دمایی shifted هستند؛ این فهرست برای تمام matchهای ممکن کامل نیست و حذف یک زوج از CSV اثبات عدم امکان تبادل حرارت نیست.
- مدل بعدی باید برای هر مبدل دو terminal approach، موازنه duty، تقسیم CP، recombination enthalpy، جداسازی pinch-zone و رفتار صریح infeasibility را کنترل کند.
- گام بعد: انتخاب و آزمون یک superstructure محدود و شفاف؛ سپس پیاده‌سازی، نه افزودن شتاب‌زده LP ساده.
- CI اصلاح serialization خروجی EXP-19 در run `50272645873` در حال اجراست؛ تا پایان موفق workflow، PASS ثبت نمی‌شود.


## به‌روزرسانی EXP-20A — 2026-12-18

- CI اصلاح‌شده EXP-19 در Push run شماره `50272932327` با موفقیت کامل شد؛ تمام ۱۵ تست و بازتولید خروجی‌ها و آزمایش‌ها از جمله CSV EXP-19 موفق بودند.
- EXP-20A به‌عنوان گام محدود و مستقل پیاده‌سازی شد: محاسبه کران بالای duty برای یک مبدل counter-current منفرد بین هر جفت segment گرم/سرد در یک ناحیه pinch.
- رابطه محاسبه، چهار محدودیت duty (دو محدودیت موجودی انرژی segment و دو محدودیت terminal approach در مختصات shifted)، فرضیات و مرز ادعا در سند EXP-20A ثبت شد.
- برخلاف EXP-19، در EXP-20A هم‌پوشانی بازه‌های shifted شرط اجباری نیست؛ زوج‌هایی با overlap صفر نیز بررسی می‌شوند، مشروط بر مثبت بودن headroom ترمینال.
- اسکریپت: `scripts/evaluate_single_exchanger_bounds.py`
- آزمون‌ها: `tests/test_single_exchanger_bounds.py`
- خروجی مورد انتظار: `results/hen-screening/EXP-20A-PAIRWISE-SINGLE-EXCHANGER-BOUNDS-2026-12-18.csv`
- این مقادیر مستقل و pairwise هستند و به علت استفاده تکراری از یک stream در چند ردیف قابل جمع‌زدن نیستند؛ هنوز stream duty allocation، stream splitting، network topology یا HEN feasibility اثبات نشده است.
- GitHub Actions run `50273732306` روی commit `64179f9e225a3332f695807c4ccb2c8a148c7c64` با موفقیت کامل شد؛ هر ۱۵ مرحله از جمله تست‌ها، بازتولید EXP-19/EXP-20A، EXP-12/13 و schema validation موفق بودند.
- بررسی artifact نشان داد خروجی EXP-20A در فهرست artifact قبلی قرار نگرفته بود و به‌علت untracked بودن، کنترل `git diff` به‌تنهایی وجود آن را اثبات نمی‌کرد. CSV شامل ۳۰ ردیف pairwise با commit `0d326274760b6fb7c0acf114b241f7645314bfa2` به شاخه اضافه شد؛ workflow اصلاح شد تا در اجراهای بعدی آن را در artifact نیز بایگانی کند.
- EXP-20A از نظر بازتولید CI تأیید شده است؛ اجرای مجدد CI روی commitهای اصلاحی برای تأیید artifact نهایی همچنان لازم است.
- گام بعد: طراحی joint stream-duty allocation با موازنه parent stream، جلوگیری از دوباره‌شماری duty، تقسیم و recombination جریان‌ها و محدودیت‌های دو سر مبدل.

## EXP-21 — Joint heat-duty allocation (2026-12-18)

- Implemented a continuous LP using SciPy/HiGHS for a declared parallel-branch superstructure with one exchanger per active branch.
- Added branch split fractions, parent CP conservation, joint duty allocation, both counter-current terminal-approach constraints, enthalpy-weighted recombination, same-pinch-zone match eligibility and utility-side equalities.
- Added post-solve checks for split fractions, parent energy balances and terminal approach violations; infeasible cases are recorded as infeasible for this restricted superstructure, not interpreted as proof that no HEN exists.
- Added nine unit tests and deterministic outputs for case summary, active matches, parent stream balances and JSON metadata.
- Script: `scripts/solve_joint_heat_duty_allocation.py`; protocol: `research-management/EXP-21-JOINT-HEAT-DUTY-ALLOCATION-SUPERSTRUCTURE-2026-12-18.md`.
- First hosted run produced a feasible restricted-superstructure allocation for Zawia Reformer (4 active matches; 4,177.4669 kW process recovery; QH=4,450.035 kW; QC=3,932.7767 kW; max parent energy residual 4.55e-13 kW) and an infeasibility result for Zawiya CDU with local full-span sink-capacity deficits on H-1/H-2/H-4. This is not a claim that no CDU HEN exists.
- The first CI model/test run passed, but automated output commit conflicted with concurrent generated-file updates. Workflow was changed to deterministic diff verification and artifact upload without concurrent pushes. Follow-up CI run `50276006300` passed: all 31 tests, EXP-19/20A/21 rebuilds, EXP-12/13, PTA schema validation, deterministic EXP-21 output diff and artifact upload succeeded.
- Scope excludes discrete topology selection, series exchanger trains, area/UA, pressure drop, hydraulics, fouling, economics and plant validation.


## EXP-21B — ساختار ترتیبی چندمرحله‌ای بدون تقسیم جریان (2026-12-18)

- مدل MILP با SciPy milp / HiGHS برای سه مرحله ساخته شد؛ هر segment در هر مرحله حداکثر در یک مبدل شرکت می‌کند، اما می‌تواند در مراحل متوالی مبدل‌های متفاوتی داشته باشد.
- تقسیم جریان، bypass، اختلاط میانی و recombination در این مدل وجود ندارد؛ CP هر segment ثابت است. محدودیت‌های دو سر counter-current در مختصات shifted اعمال شده و dutyهای اجباری pinch در انتهای مرحله سوم کنترل می‌شوند.
- خروجی‌ها و کد در شاخه feature/pta-engine-v0.1 ثبت شدند: اسکریپت solve_staged_heat_duty_allocation.py، چهار آزمون و چهار فایل خروجی CSV/JSON؛ گزارش کامل در EXP-21B-SERIAL-STAGED-EXCHANGER-SUPERSTRUCTURE-2026-12-18.md.
- نتیجه: Zawia Reformer با ۱۰ یال کاندید و ۴ تخصیص مرحله‌ای feasible است؛ بازیافت فرایندی 4,177.4669 kW و بیشینه نقض terminal gap و باقیمانده duty اجباری هر دو صفر است. این اعداد با EXP-21 سازگارند و اعتبارسنجی مستقل نیستند.
- Zawiya CDU با ۲۰ یال کاندید در ساختار سه‌مرحله‌ای بدون split همچنان infeasible است. این نتیجه فقط به همین ساختار محدود است و اثبات ناممکن‌بودن HEN واقعی نیست.
- اجرای محلی اولیه EXP-21B: ۴ تست و compileall موفق؛ سپس PR workflow شماره 50281700183 با موفقیت کامل شد (۳۵ تست و کنترل‌های deterministic). مرحله بعدی به EXP-21C fixed equal-split-and-stage ارتقا یافت تا از حاصل‌ضرب متغیر split fraction و duty اجتناب شود.


## EXP-21B CI serialization correction — 2026-12-18

- نخستین اجرای hosted روی EXP-21B، پس از موفقیت compile، unit tests، EXP-19، EXP-20A، EXP-21 و خود مدل EXP-21B، در مرحله مقایسه deterministic متوقف شد.
- علت مشخص‌شده صرفاً نبود newline انتهایی در چهار فایل خروجی CSV/JSON ثبت‌شده بود؛ اسکریپت خروجی را با newline تولید می‌کند. هر چهار فایل با newline نهایی اصلاح و commit شدند.
- اجرای مجدد Push/PR برای commitهای اصلاحی در صف/حال اجراست؛ تا پایان موفق مقایسه deterministic و سایر مراحل، CI را PASS تلقی نکنید.


## EXP-21B CI نهایی — 2026-12-18

- اجرای PR workflow شماره 50281700183 روی HEAD شاخه `7aea642c3cca076cdaee0ef663234bc1e6e4387d` با موفقیت کامل شد.
- هر ۳۵ تست، compileall، بازتولید PTA، EXP-19، EXP-20A، EXP-21، اجرای EXP-21B، کنترل deterministic هر دو EXP-21 و EXP-21B، آزمایش‌های EXP-12/13، اعتبارسنجی JSON Schema و بارگذاری artifact موفق شدند.
- کنترل deterministic EXP-21B پس از افزودن newline نهایی به هر چهار فایل خروجی موفق شد؛ اختلاف serialization رفع شده است.
- Artifact ID: `17220516749`؛ SHA-256: `8c145b6ae37d08f8a9902817a3280b709c280f86bb7ad0cbbe7b86555b2ce623`.
- CI این revision را تأیید می‌کند؛ نتیجه علمی CDU همچنان فقط infeasible در superstructure سه‌مرحله‌ای بدون split است. PR #3 همچنان Draft و unmerged باقی می‌ماند.


## EXP-21C — تقسیم مساوی ثابت و مبدل‌های ترتیبی (2026-12-18)

- مدل MILP با تقسیم هر pinch-zone segment به سه شاخه هم‌ظرفیت (CP/3) و پنج مرحله ترتیبی طراحی و به شاخه `feature/pta-engine-v0.1` افزوده شد.
- سهم شاخه‌ها پارامتر ثابت است، نه متغیر تصمیم؛ بنابراین duty در split fraction ضرب نمی‌شود و قیود stage-wise انرژی خطی باقی می‌مانند.
- هر شاخه در هر مرحله حداکثر یک مبدل دارد؛ امکان عبور متوالی از مراحل، same-pinch-zone matching، دو terminal gap در shifted-temperature coordinates و الزام رسیدن تمام شاخه‌های mandatory به انتهای pinch اعمال شده‌اند.
- موازنه انرژی branch و parent پس از recombination نهایی کنترل می‌شود؛ هیچ اختلاط بین‌مرحله‌ای وجود ندارد.
- کد: `scripts/solve_fixed_split_staged_heat_duty_allocation.py`؛ پنج تست اختصاصی؛ خروجی‌های summary/matches/branch balances/parent balances و JSON؛ گزارش `research-management/EXP-21C-FIXED-SPLIT-STAGED-SUPERSTRUCTURE-2026-12-18.md`.
- نتیجه عددی از artifact اجرای CI استخراج و در بخش‌های بعدی همین فایل ثبت شد: Zawia Reformer feasible و Zawiya CDU در ساختار ثابت سه‌شاخه/پنج‌مرحله‌ای infeasible است. CI نهایی PR شماره 50289137429 نیز موفق شد؛ جزئیات و hash artifact در بخش «بستن کنترل deterministic در CI» آمده است.
- محدودیت: فقط ساختار سه‌شاخه مساوی و پنج‌مرحله‌ای بررسی می‌شود؛ این مدل نه split optimization پیوسته است، نه global HEN synthesis و نه اعتبارسنجی صنعتی.


## EXP-21C — نتایج عددی و CI اولیه (2026-12-18)

- مدل با سه شاخه مساوی و پنج مرحله روی Zawia Reformer با ۹۰ یال شاخه‌ای feasible شد: ۱۷ تخصیص مبدل‌ـ‌مرحله، بازیافت فرایندی 4,177.4669 kW، QH=4,450.035 kW و QC=3,932.7767 kW.
- حداکثر terminal-gap violation برابر صفر؛ باقیمانده انرژی شاخه‌ها 8.53e-13 kW؛ باقیمانده آنتالپی parent برابر 1.14e-12 kW؛ mandatory-branch residual صفر.
- Zawiya CDU با ۱۸۰ یال کاندید در همین superstructure سه‌شاخه/پنج‌مرحله‌ای infeasible شد؛ این نتیجه اثبات عدم وجود HEN برای CDU نیست.
- اجرای PR workflow شماره 50288105221 موفق شد؛ ۴۰ تست، compileall، اجرای EXP-19/20A/21/21B/21C، بازتولید EXP-12/13 و schema validation موفق بودند. Artifact ID 17223700239؛ SHA-256 e0665c5900fe850750c025e42b9c6565ec2e9edf8c953db4749bac88454025a6.
- یک خطای audit در محاسبه branch residual به‌علت تجمیع branchهای هم‌شماره در دو سوی pinch شناسایی و اصلاح شد؛ معیار residual اکنون segment_id و شماره شاخه را با هم تطبیق می‌دهد.
- چهار خروجی CSV و JSON EXP-21C به‌صورت tracked files ثبت شدند و اجرای PR workflow شماره 50289137429 روی HEAD برابر 10d8a8c0cb0823063e649e4a1b0f16312f075102 موفق شد؛ ۴۰ تست، بازتولید همه آزمایش‌ها، کنترل deterministic فایل‌های EXP-21C و EXP-21 و schema validation موفق بودند. Artifact ID: 17221608853؛ SHA-256: 6ef7d5208357c00a174683b119eebe11941e250b0b6c69363cdabe52d7692cbf.


## EXP-21C — بستن کنترل deterministic در CI (2026-12-18)

- PR workflow شماره 50289137429 روی HEAD `10d8a8c0cb0823063e649e4a1b0f16312f075102` با وضعیت success تکمیل شد.
- ۴۰ تست موفق؛ compileall، بازتولید PTA و EXP-19/20A/21/21B/21C، کنترل byte-for-byte deterministic برای فایل‌های tracked مربوط به EXP-21C و EXP-21، EXP-12/13 و JSON Schema validation موفق شدند.
- Artifact ID: `17221608853`؛ SHA-256: `6ef7d5208357c00a174683b119eebe11941e250b0b6c69363cdabe52d7692cbf`.
- EXP-21C از نظر اجرای مدل، آرشیو خروجی‌ها، تست‌ها و CI بسته شد؛ نتیجه CDU فقط برای fixed equal 3-way split / 5-stage superstructure infeasible است.


## EXP-21D — آزمون عمق مرحله‌ای CDU (2026-12-18)

- ممیزی اصلاح‌شده هر دو sink سرد بالای pinch یعنی C-1 و C-2 را در نظر می‌گیرد؛ در مجموع شش شاخه سرد بالای pinch وجود دارد.
- حداقل عبورهای مبدل برای هر شاخه گرم: H-1=2، H-2=2، H-3=1، H-4=2 و H-5=1. با سه شاخه مساوی، مجموع حد پایین ۲۴ عبور است.
- در پنج مرحله، شش شاخه سرد ۳۰ slot دارند؛ بنابراین شمارش slot به‌تنهایی infeasibility مدل پنج‌مرحله‌ای EXP-21C را توضیح نمی‌دهد. نه مرحله صرفاً یک آزمون عمق بیشتر برای بررسی انعطاف ترتیبی است، نه حد آستانه‌ای که از این شمارش استخراج شده باشد.
- کد و دو تست lower-bound به مخزن اضافه شدند. اجرای MILP نه‌مرحله‌ای CDU و خروجی‌های ماشین‌خوان در انتظار CI هستند؛ در صورت timeout نتیجه NOT_SOLVED ثبت خواهد شد، نه infeasible.


## EXP-21D — نتیجه حل نه‌مرحله‌ای (2026-12-18)

- مدل CDU با ۳ شاخه مساوی، ۹ مرحله و ۱۸۰ یال کاندید اجرا شد؛ محدودیت زمانی HiGHS برابر ۱۲۰ ثانیه بود.
- نتیجه solver: NOT_SOLVED؛ time limit reached و primal solution موجود نبود. این نتیجه نه feasible است و نه infeasible؛ هیچ match schedule یا بازیافت حرارت ادعا نمی‌شود.
- lower bound اصلاح‌شده: ۲۴ عبور اجباری برای ۱۵ شاخه hot؛ شش شاخه cold بالای pinch (C-1 و C-2) وجود دارد. ظرفیت slot در پنج مرحله ۳۰ و در نه مرحله ۵۴ است؛ این شمارش علت infeasibility پنج‌مرحله‌ای را توضیح نمی‌دهد.
- CI PR شماره 50290557951 موفق شد؛ ۴۲ تست، compileall، اجرای EXP-21D و سایر بازتولیدها موفق بودند. Artifact ID 17223753309؛ SHA-256 b1d8ef67548336557446135abf9b3ffc8a73219960410ea56844adcd1dcd94bd.
- شش خروجی CSV/JSON EXP-21D اکنون tracked هستند؛ کنترل deterministic نهایی در اجرای بعدی باید آن‌ها را با خروجی بازتولیدشده مقایسه کند.


## EXP-21F — نتیجه حل extended-time و اصلاح deterministic (18 دسامبر 2026)

- Run [50299319580](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50299319580): اجرای EXP-21F و کنترل deterministic اختصاصی آن هر دو موفق شدند؛ اما کل workflow در مرحله جداگانه deterministic EXP-21E شکست خورد.
- حل بالای pinch با ۳ شاخه مساوی، ۹ مرحله، ۹۰ یال و محدودیت ۳۰۰ ثانیه، دو بار NOT_SOLVED شد؛ HiGHS به time limit رسید و primal solution نداشت. افزایش زمان از ۱۲۰ به ۳۰۰ ثانیه کافی نبود.
- هیچ schedule، بازیافت حرارت یا residual برای ناحیه بالا گزارش نمی‌شود. نتیجه نه infeasible است و نه feasible.
- Artifact ID 17229281140; archive SHA-256 46fc33abcc9f85f0da855a3e08acd385708710c1545d42bd2e98c2df6299a477.
- اختلاف deterministic EXP-21E فقط در JSON اصلی و CSV summary بود؛ فایل‌های tracked با خروجی generator همسان‌سازی شده‌اند. تأیید نهایی نیازمند اجرای مجدد CI است.
- گام بعدی: EXP-21G به‌عنوان آزمون جداگانه با objective کمینه‌سازی تعداد matchهای فعال، در کنار baseline صفر، برای بررسی رفتار solver. این تغییر نباید به‌عنوان symmetry reduction یا تغییر بی‌اثر مدل معرفی شود؛ هم‌ارزی مجموعه شدنی باید با مقایسه قیود/تست‌ها مستند شود.


## EXP-21G — نتیجه CI و حل‌گر (18 دسامبر 2026)

- Run [50313160437](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50313160437) با موفقیت کامل شد؛ تست‌ها و اجرای EXP-21E/21F/21G موفق بودند و کنترل‌های deterministic آزمایش‌های قبلی نیز پاس شدند.
- EXP-21G برای مدل بالای pinch CDU با ۷ parent segment، ۲۱ branch segment، ۹۰ یال کاندید، ۳ شاخه مساوی و ۹ مرحله، پس از ۳۰۰ ثانیه به NOT_SOLVED رسید. HiGHS هیچ primal solution نداشت.
- objective کمینه‌سازی تعداد matchهای فعال در این زمان جواب اولیه ایجاد نکرد؛ بنابراین objective value، match schedule، heat recovery، utility و residual برای این آزمایش قابل گزارش نیست.
- خروجی JSON در `results/hen-screening/EXP-21G-CDU-ABOVE-PINCH-MIN-MATCHES-2026-12-18.json` ثبت شد. Artifact ID: 17236905258.
- کنترل deterministic اختصاصی EXP-21G در commit بعدی به workflow افزوده شده است؛ تا اجرای مجدد آن، بازتولید byte-for-byte این فایل را تأییدشده اعلام نمی‌کنیم.
- نتیجه NOT_SOLVED است، نه INFEASIBLE. تغییر objective در این superstructure محدودشده مشکل پیدا کردن primal solution را در ۳۰۰ ثانیه حل نکرد.

## وضعیت بعدی

گام بعدی باید تحلیل ساختار MILP باشد: بررسی ضرایب Big-M، قیود stage ordering، کران‌های متغیرها، mandatory endpoints و relaxationهای LP؛ سپس طراحی کاهش ابعاد/تقویت formulation با اثبات حفظ مجموعه شدنی و تست مستقل. زمان حل بیشتر یا تغییر objective بدون تشخیص ساختاری، فعلاً توجیه ندارد.


## EXP-21G و تحلیل ساختاری مدل MILP (18 دسامبر 2026)

- Run [50313160437](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50313160437) موفق شد: تست‌ها، اجرای EXP-21G و deterministic checks آزمایش‌های قبلی پاس شدند.
- EXP-21G با objective کمینه‌سازی تعداد متغیرهای فعال نیز در ۳۰۰ ثانیه NOT_SOLVED شد؛ HiGHS مقدار primal نداشت. خروجی JSON ثبت شده است. این نتیجه infeasibility نیست.
- بازبینی فرمول‌بندی نشان داد Big-M فعلی برای دو قید terminal approach از کران‌های دمایی همان دو شاخه محاسبه می‌شود: M = max(0, Tcold,high − Thot,low). با توجه به کران‌های متغیرها، این مقدار برای خاموش‌بودن binary حداقل relaxation لازم را می‌دهد؛ پس کاهش ساده و سراسری Big-M فعلاً توجیه ندارد.
- مدل دارای تقارن جایگشت شاخه‌هاست: شاخه‌های تقسیم‌شده از یک parent segment، CP، بازه دما، دمای ورودی و مجموعه یال‌های کاندید یکسان دارند و برچسب B1/B2/B3 معنای فیزیکی ندارد.
- EXP-21H این تقارن را با قید مرتب‌سازی غیرصعودی تعداد assignmentهای فعال هر شاخه در هر parent segment می‌شکند. چون جایگشت شاخه‌های همسان، مدل را invariant نگه می‌دارد، دست‌کم یک نماینده از هر orbit فیزیکی این ترتیب را ارضا می‌کند. آزمون کوچک، optimum و feasibility مدل پایه و مدل symmetry-reduced را مقایسه می‌کند.
- EXP-21H هنوز نتیجه محاسباتی ندارد؛ منتظر CI و بررسی artifact هستیم. این روش symmetry-breaking است، نه تغییر فیزیکی شبکه یا اثبات امکان‌پذیری CDU.

## بررسی تناسب علمی منابع عمومی پالایشگاهی — ۱۹ دسامبر ۲۰۲۶

- گزارش مقایسه‌ای منابع و تصمیم استفاده در مقاله ثبت شد: `PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md`.
- EORC/Esfahan: برای شواهد صنعتی رسوب و مقایسه روندهای منتشرشده مناسب است؛ فایل خام timestamped برای ۱٬۲۵۶ روز دریافت نشده است.
- Preem: ۳۱ ردیف منتشرشده Part II برای بازتولید محدود HEN قابل استفاده است؛ workbook کامل Part I موجود نیست.
- Swedish 2020: فقط برای هدف‌گذاری انرژی در سطح aggregate مناسب است؛ جدول کامل ۲۱۲ جریان در دسترس نیست.
- EPA ICR: داده زمینه‌ای facility/feed/emissions است، نه Historian مبدل‌ها.
- Algiers: شاهد صنعتی مکمل؛ OIL-019/FCCU مصنوعی و صرفاً برای تست نرم‌افزار.
- PDFهای دارای حق نشر به مخزن کپی نشدند؛ لینک رسمی و سوابق استخراج/QA حفظ شدند.
- **محدودیت باز:** هیچ مجموعه خام Historian پالایشگاهی یا اعتبارسنجی مستقل بین‌پالایشگاهی هنوز دریافت نشده است.

## کنترل همگامی مستندات — 2026-12-20

- ماتریس ادعا–شواهد با موارد Xu et al. (2022) Case 1/Case 2، cross-implementation و چهار آزمون خاصیت‌محور به‌روزرسانی شد. بخش‌های تاریخی ماتریس با یک addendum صریحاً supersede شده‌اند.
- گزارش citation audit یک addendum جدید دارد که شمارش 42 رکورد BibTeX/CSV/working references را به‌عنوان وضعیت فعلی ثبت می‌کند؛ شمارش‌های 33/38/41 در بخش‌های قدیمی گزارش صرفاً snapshot تاریخی هستند.
- **HTML هنوز stale است** و شامل Abstract/Benchmark/اصلاح دامنه یال‌های نسخه 2026-12-20 نیست؛ تا بازتولید کامل نباید به‌عنوان نسخه فعلی مقاله ارسال شود.
- آخرین CI کدنویسی تأییدشده همچنان run `50531995317` روی commit `3f328c183cf7848470bed93dad084b9cef4ff2c9` است. commit `6666ca2290da31776e58d071600a3b393fab71a5` اصلاح مستندات/شکل بوده و CI مجزایی برای آن ثبت نشده است.
- موارد باز: ممیزی جمله‌به‌جمله ارجاعات، رفع metadata صفحه‌بندی Shiraz، بازبینی نهایی هفت SVG، اجرای clean-checkout و تولید HTML همگام.

### Figure audit update — 2026-12-20

- Completed an SVG text-label and numeric cross-check for all seven figures against the archived PTA sensitivity, source-version and composite-curve CSVs and the numerical cross-check report. Figures 1/2, 5, 6/7 match at displayed precision; Figure 4 residual labels and diagnostic caveat match the audit; Figure 3 lineage/test wording is consistent.
- No stale FCP shorthand was found in the SVG text payloads. This is not a visual-render, grayscale, typography or print-size review; those remain open.

## وضعیت ارجاعات — بازبینی ۲۰ دسامبر ۲۰۲۶

- یک دور ممیزی هدفمند ارجاعات در مقدمه و روش‌ها انجام شد: برای مثال‌های lineage پالایشگاه‌ها، سه مورد اصلی مطالعه، روش pinch/PTA، سری داده REF-X و داده Rijeka ارجاعات مجاور اضافه شد.
- مرجع روش‌شناختی Linnhoff & Hindmarsh (1983), DOI `10.1016/0009-2509(83)80185-7` به BibTeX، CSV، Citation Map و انتهای فهرست منابع اضافه شد.
- وضعیت فعلی ثبت منابع: **۴۳ BibTeX، ۴۳ ردیف CSV و ۴۳ مرجع شماره‌گذاری‌شده**. شمارش ۴۲ در addendum قبلی snapshot پیشین است.
- شمارش تقریبی مقاله اصلی اکنون ۱۳٬۵۹۱ توکن جداشده با فاصله است (شامل منابع؛ نه شمارش رسمی واژه ژورنال).
- اسکن نویسنده/سال برای هر ۴۳ رکورد تطابق متنی پیدا کرد؛ این فقط کنترل حضور ارجاع است و تأیید معنایی تک‌تک ادعاها یا محل دقیق صفحه/جدول نیست.
- هنوز باید برای تمام اعداد و ادعاهای برگرفته از منبع، locator دقیق صفحه/جدول ثبت و با PDF/HTML ناشر تطبیق داده شود؛ ممیزی تکمیلی Supplementary Material نیز باز است.
- این تغییرات فقط مستندات/متن مقاله‌اند؛ CI کدنویسی جدیدی برای آن‌ها اجرا نشده است.

### شمارش نهایی پس از تکمیل ارجاعات مجاور — ۲۰۲۶-۱۲-۲۰

- سه ارجاع مجاور دیگر به خلاصه هفت اجرا/سه lineage، اختلاف duty شیر‌از و ممیزی چهار جدول منبع اولیه اضافه شد.
- شمارش دقیق فعلی نسخه اصلی: **۱۳٬۶۳۱ توکن جداشده با فاصله** (شامل منابع).
- ثبت منابع همچنان **۴۳/۴۳/۴۳** است و شماره‌گذاری منابع از ۱ تا ۴۳ پیوسته است.

## ممیزی تکمیلی Delayed Coker مصر — 2026-12-20

- نسخه Springer chapter نیز پیدا شد: Shahin et al. (2024), صفحات 837–849، DOI: 10.1007/978-3-031-46491-1_53. چکیده آن همان مقیاس 29 مبدل و 36 جریان را گزارش می‌کند؛ بنابراین با مقاله Alazmi et al. (2024) یک lineage محتمل است، نه پالایشگاه مستقل.
- چکیده فصل نرخ محصولات را گزارش می‌کند: LPG=6.6، Naphtha=12.1، LGO=35.6، HGO=48.9 و Coke=44.1 تن بر ساعت. این‌ها نرخ محصولات هستند و جایگزین جدول 36 جریان شبکه مبدل نیستند.
- اختلاف نسخه‌ها ثبت شد: فصل Springer، صرفه‌جویی حرارتی 4.8 MW، هزینه سالانه 3,128,854 دلار و کاهش CO2 برابر 13,426 تن/سال گزارش می‌کند؛ مقاله ژورنالی 4.72 MW، برق معادل 4.83 MW، هزینه 3,390,388 دلار/سال، سرمایه 321,819 دلار و کاهش CO2 برابر 32,184 تن/سال دارد. SSRN preprint با مقاله ژورنالی در هزینه/سرمایه/CO2 هم‌راستاست و فقط ارقام انرژی را گرد می‌کند. علت اختلاف فصل و مقاله مشخص نیست؛ ارقام به‌صورت نسخه‌محور نگهداری شده‌اند.
- فایل مقایسه ارقام: `datasets/Alazmi-Egypt-delayed-coker-2024/publication-version-outcomes.csv`.
- گزارش ممیزی، README دیتاست، Citation Map، BibTeX، CSV مراجع، متن اصلی و Supplement به‌روزرسانی شدند. فهرست مراجع مرکزی اکنون 44 مدخل دارد؛ فهرست working bibliography متن اصلی نیز 44 رکورد اعلام و فصل Springer به آن افزوده شد.
- هنوز جدول کامل stream-level، CP، duty، دماها، ΔTmin، utility targets یا داده Historian از نسخه‌های قابل‌دسترسی استخراج نشده است. مورد در صف استخراج باقی می‌ماند و وارد normalized PTA dataset نشده است.
- Commit ثبت داده‌ها و مراجع: `a1a68db495df1bea8ca4c932e1bc6901900793d5`. CI run 217 (`50548740305`) با نتیجه **SUCCESS**؛ job مربوط به اعتبارسنجی شناسه‌ها، فیلدهای الزامی و مسیر پوشه‌ها موفق شد. پس از آن فقط اصلاحات مستنداتی/وضعیت تا HEAD فعلی `68f5b637f11b43327ff8377e961dc5a30c8632dc` ثبت شده‌اند.
- PR #3 همچنان Open/Draft/Unmerged؛ هیچ ادغامی انجام نشده است.


### بستن دور دسترسی عمومی Delayed Coker مصر — ۲۰۲۶-۱۲-۲۰

- یک گزارش مستقل برای ثبت مسیرهای دسترسی و نتیجه استخراج ایجاد شد: `research-management/DELAYED-COKER-EGYPT-ALAZMI-2024-ACCESS-AND-EXTRACTION-CLOSEOUT-2026-12-20.md`.
- صفحه پیش‌نمایش ScienceDirect شامل چکیده، مقدمه قابل مشاهده و snippetهای منتخب است؛ متن کامل از مسیر سازمانی/خرید ارائه می‌شود. در مقدمه روش گرافیکی بدون نیاز به شبیه‌ساز تجاری توصیف شده، اما snippet روش تحقیق به استفاده از یک commercial simulation package اشاره می‌کند؛ نقش دقیق آن از متن قابل‌دسترسی روشن نیست.
- endpoint فایل ۲۶ صفحه‌ای SSRN برای دریافت مستقیم آزمایش شد اما بازیابی PDF موفق نبود؛ فقط رکورد/چکیده قابل استناد باقی ماند.
- نسخه‌ای از proceedings در Scribd پیدا شد، اما استخراج متنی آن آلوده و درهم‌آمیخته با محتوای نامرتبط است و به‌عنوان منبع معتبر برای رونویسی جدول پذیرفته نشد. هیچ محتوای دارای حق نشر از آن وارد مخزن نشده است.
- برای فصل Springer، بازه صفحات 837–849 و صفحه شروع 837 از فهرست مطالب قابل تأیید است؛ اما جدول قابل انتساب 36 جریان یا جدول خدمات مبدل‌ها با locator دقیق بازیابی نشد.
- **نتیجه نهایی این دور: extraction gate پاس نشده است.** هیچ stream CSV، CP، duty، دمای جریان، ΔTmin، pinch target یا بازتولید PTA برای این مطالعه ساخته نشده؛ داده محصول به‌جای داده جریان شبکه استفاده نشده است.
- برای بستن این مورد، نسخه کامل و خوانای مقاله/فصل از دسترسی قانونی ناشر/دانشگاه یا جدول‌های ارسالی نویسندگان لازم است. مورد همچنان صرفاً مثال صنعتی steady-state در ادبیات است و وارد normalized PTA dataset نمی‌شود.
- این به‌روزرسانی مستنداتی است؛ اجرای CI جدید برای آن ادعا نشده است.

### بررسی artifact و ساختار ایستا — 2026-12-20

- Artifact اعتبارسنجی مستقل PTA با شناسه 17335422098 دانلود و بررسی شد: 3 case و 7 اجرای cross-implementation، در همه اجراها اختلاف بیشینه با موتور اصلی 0.0 kW.
- Benchmark اول Xu et al. (2022): اختلاف QHmin=0.1 و QCmin=0.3 kW، تلورانس 1.0 kW؛ PASS. Benchmark دوم: اختلاف QHmin=1.2 و QCmin=0.0 kW، تلورانس 2.0 kW؛ PASS. هر دو متعلق به یک مقاله‌اند و اعتبارسنجی صنعتی نیستند.
- بررسی ساختاری SVGها: هفت فایل دارای ریشه/پایان SVG و متن هستند و script، foreignObject یا href خارجی ندارند؛ بررسی بصری چاپ و grayscale همچنان باز است.


## نتیجه نهایی اجرای جامع PTA و ممیزی Artifact — 2026-12-20

- اجرای جامع `50552246499` اکنون **SUCCESS** است؛ هر دو Job یعنی `tests` و `scip_diagnostic` موفق و بدون step شکست‌خورده‌اند.
- Artifact اصلی `17337051826` دریافت و 41 فایل آن بررسی شد؛ گزارش جزئیات: [COMPREHENSIVE-PTA-CI-ARTIFACT-AUDIT-2026-12-20.md](COMPREHENSIVE-PTA-CI-ARTIFACT-AUDIT-2026-12-20.md).
- محدودیت علمی مهم: اجرای run روی SHA `f047269963fe381b77a148c8e4f81ef8e6567c9c` بوده، نه HEAD فعلی شاخه. بنابراین موفقیت این run را به HEAD فعلی تعمیم ندهید؛ این commit صرفاً گزارش و ممیزی مستنداتی را ثبت می‌کند.
- EXP-21G و EXP-21K هر دو `NOT_SOLVED` و بدون incumbent هستند؛ EXP-21N فقط LP relaxation با lower bound=24 و 84 باینری کسری است. EXP-21E برای below-pinch feasible و برای above-pinch NOT_SOLVED است. این موارد جواب کامل HEN نیستند.
- EXP-21B فقط در superstructure محدودشده بدون split برای reformer feasible و برای CDU infeasible شده است؛ این نتیجه به همه ساختارهای ممکن تعمیم‌پذیر نیست.
- PR #3 همچنان Draft/Open/Unmerged است. اجرای CI روی HEAD جدید و بازتولید deterministic خروجی‌ها همچنان باز است.


## HEAD validation update — 2026-12-20

- HEAD `d975ceb6a0759e34d2cde41ba90eabb44174bfd1`: main PTA workflow 50611325605 **SUCCESS** (tests 41/41 steps; SCIP diagnostic 12/12 steps); independent validation workflow 50611325609 **SUCCESS**.
- Independent cross-check: 3 case lineages, 7 executions, maximum implementation difference 0.0 kW. Xu et al. (2022) Cases 1 and 2 reproduced within declared 1.0 and 2.0 kW tolerances, respectively; this is literature benchmark reproduction, not field validation.
- Fresh main artifact 17362185671: 41 files; 17 JSON parsed; 24 CSVs had consistent row widths; 7 archived PTA executions; maximum energy identity residual 3.64e-12 kW.
- Prior `pta.py` provenance discrepancy is resolved in the regenerated manifest: declared Git blob SHA `ff14a45d834947342eee2df22341faef9169e5d7` matches the file blob at HEAD.
- Limits remain: no raw refinery Historian dataset or independent field validation; EXP-21G/21K remain NOT_SOLVED; EXP-21N is an LP relaxation, not an integer-feasible network; EXP-21E above-pinch remains NOT_SOLVED. Do not claim complete CDU HEN feasibility or global infeasibility.
- PR #3 remains Draft/Open/Unmerged.


## Manuscript editorial closeout — 2026-12-20

The assembled master Section 3.6 now reports the clean validation target `d975ceb6a0759e34d2cde41ba90eabb44174bfd1` and successful runs 50611325605 / 50611325609. The code-validation result is not attributed to the later documentation-only branch head. The central bibliography remains 44/44/44 across BibTeX, CSV and numbered references; this confirms register alignment and initial in-text presence, not semantic source support for every claim. The HEN-2 attribution in the supplement now cites Patil et al. (2023) as the inspected secondary source, with the original 2002 paper explicitly marked not independently inspected. Supplementary numbering now ends at S13.

The remaining hard gates are venue-specific formatting (no target venue selected), rendered figure proofing at publication size/grayscale, independent human technical review, author/co-author approvals and acquisition/validation of raw refinery Historian records. The manuscript remains an internal review draft, not submission-ready.


## HTML and manuscript count finalization — 2026-12-20

- Main manuscript: 13,908 whitespace-separated words including references; abstract 233 words.
- Supplementary material: 6,624 whitespace-separated words.
- HTML preview `manuscript/ARTICLE-COMPLETE-HTML-FA.html` rebuilt from these current sources; all seven SVGs are included as repository-relative image paths. No CDN or runtime script is loaded.
- PR #3 description and closeout report are synchronized to the final editorial state: Draft/Open/Unmerged.
- Print-size/grayscale visual proof, venue-specific template, independent human review, author approval and raw refinery Historian validation remain open.
