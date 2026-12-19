# چک‌لیست جامع و اتمی پژوهش

**قاعده:** وضعیت فقط پس از بررسی شواهد تغییر می‌کند. تیک‌زدن بدون خروجی و لینک مدرک ممنوع است.  
**وضعیت‌ها:** NOT_STARTED / IN_PROGRESS / BLOCKED / NEEDS_REVIEW / DONE / DEFERRED / NOT_APPLICABLE

## PHASE 0 — راه‌اندازی مدیریت پژوهش
- [x] P0-01 ایجاد پوشه مرکزی مدیریت پژوهش. مدرک: همین پوشه.
- [x] P0-02 ایجاد نقشه راه، چک‌لیست و داشبورد اولیه.
- [x] P0-03 تعریف وضعیت‌ها، معیار DONE و قواعد سلامت پژوهش.
- [x] P0-04 پیوند دادن اسناد مدیریتی به README اصلی مخزن. مدرک: بخش Research management در README.md.
- [ ] P0-05 تطبیق اسناد موجود با رجیستر شواهد.
- [ ] P0-06 تعیین مسئول و بازبین برای وظایف اصلی.
- [ ] P0-07 ثبت baseline commit و commit ایجاد نظام مدیریت.
Gate 0: اسناد کنترل قابل دسترسی باشند و مسیر شروع هر جلسه روشن باشد.

## PHASE 1 — ممیزی و تثبیت داده‌ها
### Inventory and provenance
- [x] P1-01 استخراج فهرست کامل فایل‌ها و پوشه‌ها در snapshot تاریخ‌دار. مدرک: research-management/inventory/REPOSITORY-FILE-INVENTORY-2026-12-17.csv و REPOSITORY-DIRECTORY-INVENTORY-2026-12-17.csv؛ snapshot بر مبنای commit 1e02fc5eb1a95487da5a1ea6168130c62412bb06.
- [x] P1-02 شمارش فایل‌ها بر اساس نوع، اندازه و پوشه؛ تفکیک باینری و متنی. مدرک: REPOSITORY-TREE-SNAPSHOT-2026-12-17.md؛ 885 متن، 72 باینری شناخته‌شده و 105 فایل .dat مبهم؛ طبقه‌بندی مبتنی بر پسوند است.
- [ ] P1-03 شناسایی تکراری‌ها با hash و بررسی معنایی duplicate محتوا. سه گروه byte-identical بر اساس Git blob SHA شناسایی و ثبت شدند؛ بازبینی نقش هر مسیر، aliasها و duplicate exportها هنوز باز است؛ هیچ فایل حذف نشده است.
- [ ] P1-04 ثبت تمام datasetها در master dataset register. (IN_PROGRESS؛ پس از ثبت Algiers، رجیستر شامل 18 رکورد/family است؛ 43 پوشه سطح اول datasets شناسایی شده‌اند و پوشش کامل همه آن‌ها هنوز انجام نشده است؛ aliasهای نسخه/مسیر مستقل شمرده نشوند.)
- [ ] P1-05 طبقه‌بندی هر مجموعه: measured / source-reported / transcribed / derived / estimated / simulated / synthetic / aggregate.
- [ ] P1-06 ثبت site, unit, period, sampling interval, variables, rows, units و coverage.
- [ ] P1-07 ثبت DOI/URL، صفحه/جدول، تاریخ دسترسی، licence و محدودیت انتشار.
- [ ] P1-08 بررسی lineage و هم‌پوشانی مطالعات/پالایشگاه‌ها.
- [ ] P1-09 تطبیق DATA-SOURCES، DATA-ACQUISITION-TRACKER، datasets/README و master log.
### Source verification and extraction
- [ ] P1-10 ساخت فهرست منابع اصلی نیازمند بازبینی PDF/Excel.
- [ ] P1-11 بازاستخراج مستقل PINCHCO Case 23 و ثبت مغایرت‌ها.
- [x] P1-12 بازاستخراج مستقل PINCHCO Case 24 از PDF اصلی: Tables 24.1–24.4 و Figure 24.5 استخراج/ثبت شد؛ 13 stream، utilityها، 18 ردیف Table 24.3، 15 ردیف reduced-grid و محاسبات duty/energy/cost با گزارش و CI مستقل اعتبارسنجی شدند. مدرک: `datasets/PINCHCO-Case-24-Crude-Fractionation/validation/PREPROCESSING-AND-BENCHMARK-QA-REPORT.md`؛ CI 50046880287.
- [ ] P1-13 بازاستخراج منابع audit که در گزارش 16 Dec خط‌به‌خط بررسی نشده‌اند.
- [ ] P1-14 تأیید crosswalkهای Case 15/Case 4 و Case 22/Case 20.
- [ ] P1-15 تعیین تکلیف C10 در Case 23؛ تا آن زمان quarantine.
- [ ] P1-16 تعیین تکلیف Zawiya CDU 2022 C-1/C-2 و عدم استقلال Q.
- [ ] P1-17 بررسی برچسب‌های نمونه‌های Esfahan (VBTI/VBTO).
- [ ] P1-18 بررسی واحدها، مبنای سطح، شرایط مرزی و precision چاپی.
### Normalization and QA
- [ ] P1-19 تثبیت schema و data dictionary بدون حذف فیلدهای منبع.
- [ ] P1-20 ساخت source-to-normalized mapping برای هر متغیر.
- [ ] P1-21 استانداردسازی واحدها با حفظ original_value و original_unit.
- [ ] P1-22 تعریف قواعد کنترل دامنه، دما، دبی، CP، duty و nullها.
- [ ] P1-23 اجرای QA غیرمخرب؛ داده خام خودکار اصلاح/حذف نشود.
- [ ] P1-24 بازاجرای energy-balance audit و ثبت استقلال هر ردیف.
- [ ] P1-25 ثبت مغایرت، علت احتمالی، وضعیت حل و اثر بر استفاده.
- [ ] P1-26 ساخت dataset release manifest شامل نسخه، hash و licence.
Gate 1: داده منتخب دارای provenance، واحد، نوع داده، QA، lineage و licence روشن باشد؛ موارد unresolved قرنطینه شوند.

## PHASE 2 — مرور نظام‌مند ادبیات
- [ ] P2-01 تعریف پروتکل جست‌وجو و سؤال‌های مرور.
- [ ] P2-02 تعیین پایگاه‌ها و بازه زمانی.
- [ ] P2-03 ثبت queryهای Pinch/HEN/Fouling/Data Reconciliation/Optimization/Cleaning/Uncertainty.
- [ ] P2-04 اجرای جست‌وجو و ثبت تاریخ و تعداد نتایج.
- [ ] P2-05 deduplication و ثبت DOI.
- [ ] P2-06 غربالگری عنوان/چکیده و دلیل inclusion/exclusion.
- [ ] P2-07 بررسی متن کامل مطالعات منتخب.
- [ ] P2-08 استخراج ساختاریافته روش، داده، فرضیات، مدل، الگوریتم و نتایج.
- [ ] P2-09 ساخت ماتریس مقایسه نزدیک‌ترین مطالعات.
- [ ] P2-10 مستندسازی محدودیت روش‌های موجود.
- [ ] P2-11 تدوین research gap با ارجاع.
- [ ] P2-12 تدوین contributions و آزمایش اثبات‌کننده هر contribution.
- [ ] P2-13 بررسی novelty claims و حذف ادعاهای اثبات‌نشده.
Gate 2: شکاف و نوآوری با مقایسه مستند ادبیات پشتیبانی شوند.

## PHASE 3 — مدل پایه مهندسی و محاسباتی
- [ ] P3-01 تعریف مرز سیستم و قرارداد علامت hot/cold/duty.
- [ ] P3-02 پیاده‌سازی sensible heat با Cp ثابت.
- [ ] P3-03 پیاده‌سازی enthalpy/Cp(T) برای موارد لازم.
- [ ] P3-04 تعریف مدیریت phase change و موارد خارج از مدل.
- [ ] P3-05 پیاده‌سازی energy balance جریان و کل سیستم.
- [ ] P3-06 پیاده‌سازی shifted temperatures و intervals.
- [ ] P3-07 پیاده‌سازی heat cascade و utility targets.
- [ ] P3-08 استخراج pinch temperature.
- [ ] P3-09 رسم Composite Curves و Grand Composite Curve.
- [ ] P3-10 پیاده‌سازی exchanger LMTD و correction factor.
- [ ] P3-11 تعریف مقاومت‌های انتقال حرارت با مبنای سطح روشن.
- [ ] P3-12 پیاده‌سازی baseline HEN representation.
- [ ] P3-13 ساخت unit tests برای معادلات و edge cases.
- [ ] P3-14 ساخت regression tests روی benchmarkهای ثابت.
- [ ] P3-15 ثبت environment، solver، tolerance و runtime.
Gate 3: مدل پایه با تست‌ها و مراجع انتخاب‌شده قابل بازتولید باشد.

## PHASE 4 — مدل Fouling و عملکرد زمانی
- [ ] P4-01 تعیین متغیر هدف و تعریف عملیاتی fouling.
- [ ] P4-02 بررسی داده‌های قابل استفاده و استقلال آن‌ها.
- [ ] P4-03 پیاده‌سازی Rf و رابطه U_clean/U_fouled با مبنای سازگار.
- [ ] P4-04 بررسی مدل‌های linear، asymptotic و physics-informed در صورت توجیه.
- [ ] P4-05 تعیین پارامترها و روش تخمین.
- [ ] P4-06 پیاده‌سازی اثر fouling بر duty و outlet temperatures.
- [ ] P4-07 بررسی pressure-drop model فقط با هندسه/داده کافی.
- [ ] P4-08 مدل‌سازی cleaning/reset و اثر بازیابی.
- [ ] P4-09 مقایسه با baseline ساده.
- [ ] P4-10 اعتبارسنجی زمانی و گزارش خطا.
- [ ] P4-11 تحلیل شرایط گذرا، خوراک متفاوت و cleaning.
- [ ] P4-12 ثبت محدوده اعتبار و عدم‌قطعیت مدل.
Gate 4: مدل فیزیکی/داده‌ای توجیه شده و محدوده اعتبارش روشن باشد.

## PHASE 5 — Data Reconciliation و Uncertainty
- [ ] P5-01 شناسایی متغیرهای اندازه‌گیری‌شده و مشخصات ابزار.
- [ ] P5-02 ثبت bias، precision، covariance و missingness در صورت دسترسی.
- [ ] P5-03 تعریف قیود جرم/انرژی و observability.
- [ ] P5-04 پیاده‌سازی weighted least squares reconciliation.
- [ ] P5-05 طراحی gross-error detection جدا از reconciliation.
- [ ] P5-06 بررسی feasibility و identifiability.
- [ ] P5-07 مقایسه raw و reconciled و حفظ هر دو.
- [ ] P5-08 انتشار عدم‌قطعیت ورودی به خروجی.
- [ ] P5-09 اجرای Monte Carlo و/یا Sobol با دامنه‌های مستند.
- [ ] P5-10 گزارش فرض توزیع و تحلیل حساسیت به فرض‌ها.
Gate 5: اصلاح داده قابل ردیابی و هر عدم‌قطعیت دارای مبنا باشد.

## PHASE 6 — HEN و Cleaning Optimization
- [ ] P6-01 تعریف مرز و نمایش شبکه.
- [ ] P6-02 تعریف binary/continuous decision variables.
- [ ] P6-03 تعریف utility, area, match, operating and feasibility constraints.
- [ ] P6-04 تعریف CAPEX annualization و هزینه‌های OPEX.
- [ ] P6-05 مستندسازی نرخ تنزیل، عمر، انرژی، cleaning و downtime.
- [ ] P6-06 حل baseline design/targeting.
- [ ] P6-07 حل fouling-aware operating optimization.
- [ ] P6-08 تعریف cleaning threshold و scheduling formulation.
- [ ] P6-09 مقایسه fixed, threshold-based و optimized cleaning.
- [ ] P6-10 بررسی MILP/MINLP و انتخاب solver با توجیه.
- [ ] P6-11 اجرای multi-objective/Pareto فقط در صورت ضرورت.
- [ ] P6-12 ثبت infeasible runs، gap، runtime و solver settings.
- [ ] P6-13 کنترل feasibility حرارتی، هیدرولیکی و عملیاتی.
Gate 6: جواب‌ها feasible، اقتصادی با فرضیات شفاف و قابل تکرار باشند.

## PHASE 7 — طراحی آزمایش و اعتبارسنجی
- [ ] P7-01 تعریف benchmark development و held-out test sets.
- [ ] P7-02 بازتولید مستقل Case 24 در سطح HEN synthesis و exchanger matches. (Source re-extraction, stream/aggregate balance and cost accounting تکمیل شده‌اند؛ اما superstructure، match topology، split fractions، terminal constraints و global optimality به‌طور مستقل بازتولید نشده‌اند. این مورد باز می‌ماند.)
- [ ] P7-03 تعیین تکلیف Case 23 و سپس بازتولید.
- [ ] P7-04 انتخاب و cross-check بنچمارک‌های OpenHENS/MUC/MNM/GAMS.
- [ ] P7-05 طراحی سناریوهای fouling با برچسب simulated/published.
- [ ] P7-06 اجرای ΔTmin sensitivity.
- [ ] P7-07 اجرای fouling severity/rate sensitivity.
- [ ] P7-08 اجرای cleaning strategy comparison.
- [ ] P7-09 اجرای uncertainty propagation.
- [ ] P7-10 اجرای ablation M0–M5 یا نسخه توجیه‌شده.
- [ ] P7-11 اجرای repeated runs و ثبت seed.
- [ ] P7-12 جلوگیری از source leakage و temporal leakage.
- [ ] P7-13 اعتبارسنجی خارجی روی exchanger/site دیگر، در صورت داده مستقل.
- [ ] P7-14 اعتبارسنجی صنعتی فقط با داده خام، مجوز و metadata کافی.
- [ ] P7-15 ثبت نتایج منفی، شکست solver و موارد خارج از دامنه.
Gate 7: آزمون‌ها، معیارها و نتایج قابل ممیزی باشند.

## PHASE 8 — تحلیل نتایج و نگارش
- [ ] P8-01 پاسخ به RQ1 تا RQ7 با شواهد.
- [ ] P8-02 تحلیل انرژی و utility.
- [ ] P8-03 تحلیل حرارتی و fouling.
- [ ] P8-04 تحلیل اقتصادی و cleaning.
- [ ] P8-05 تحلیل عدم‌قطعیت و robustness.
- [ ] P8-06 مقایسه با نزدیک‌ترین مطالعات.
- [ ] P8-07 تدوین limitations و threats to validity.
- [ ] P8-08 آماده‌سازی جدول‌ها و شکل‌های مقاله.
- [ ] P8-09 نگارش Introduction و Literature Review.
- [ ] P8-10 نگارش Data and Methods.
- [ ] P8-11 نگارش Results and Discussion.
- [ ] P8-12 نگارش Conclusions and Future Work.
- [ ] P8-13 نگارش Abstract/Keywords پس از تثبیت نتایج.
- [ ] P8-14 کنترل citations، DOIها و source-to-claim links.
- [ ] P8-15 ساخت supplementary/reproducibility package.
Gate 8: هیچ ادعای بدون شاهد باقی نماند و manuscript از خروجی‌های ثابت ساخته شود.

## PHASE 9 — آماده‌سازی ارسال
- [ ] P9-01 انتخاب مجله و تطبیق scope.
- [ ] P9-02 بررسی author guidelines و limits.
- [ ] P9-03 بررسی ethics, authorship, conflicts and funding.
- [ ] P9-04 بررسی data/code availability و licence.
- [ ] P9-05 قالب‌بندی متن، جدول، شکل و مراجع.
- [ ] P9-06 ممیزی علمی مستقل/داخلی.
- [ ] P9-07 اجرای نهایی pipeline از نسخه ثابت.
- [ ] P9-08 تهیه cover letter و submission files.
- [ ] P9-09 ثبت نسخه ارسال‌شده، تاریخ و شناسه submission.
Gate 9: بسته ارسال کامل و قابل دفاع باشد.

## قانون ثبت هر فعالیت
برای هر تغییر وضعیت باید ثبت شود: تاریخ و Task ID، اقدام واقعی، فایل‌های تغییرکرده، منابع و شواهد، روش و پارامترها، نتیجه و آزمون، محدودیت‌ها، وضعیت جدید و commit/PR.


### ثبت پیشرفت ممیزی دیتاست‌ها — 2026-12-16
- اولین مورد در ترتیب مسیرها: `datasets/10SP1/`.
- مستندات و CSV رونویسی‌شده اضافه شده‌اند؛ QA عددی و disposition در `datasets/10SP1/QA-REPORT.md` ثبت شده است.
- این اقدام آغاز P1-04 است و به معنی تکمیل inventory یا master register کل مخزن نیست.
- موارد باز در زمان شروع ممیزی؛ اکنون هر مورد در بخش «رکورد بسته‌شدن دیتاست 10SP1» تعیین تکلیف شده است. این خط صرفاً سابقه وضعیت اولیه است.

## رکورد بسته‌شدن دیتاست 10SP1 — 2026-12-16
- [x] 10SP1-D01 شناسایی منبع، lineage، محل جدول و ساختار 5 hot + 5 cold + 1 cooling utility.
- [x] 10SP1-D02 تطبیق مجدد 44 سلول عددی جدول 17.1 و ثبت گزارش recheck.
- [x] 10SP1-D03 کنترل schema، شناسه‌ها، جهت دما، duty، U·f و mCp مشتق‌شده با اسکریپت استاندارد کتابخانه پایتون.
- [x] 10SP1-D04 کنترل duty تک‌تک جریان‌ها و residual حسابی کل.
- [x] 10SP1-D05 رونویسی شبکه مرجع Figure 17.4 شامل 8 مبدل فرایندی و 2 کولر و بازسازی duty هر stream.
- [x] 10SP1-D06 بازتولید محاسباتی مساحت و هزینه سالانه با لحاظ precision چاپی و ثبت اختلاف‌های گردکردن.
- [x] 10SP1-D07 ایجاد CI اختصاصی path-triggered، اجرای موفق در run 49671330332 و آرشیو لاگ artifact 16940178484.
- [x] 10SP1-D08 ارزیابی مجوز: عدم mirror کردن PDF، ثبت محدودیت انتشار عمومی و نگهداشت attribution.
- [x] 10SP1-D09 تعیین وضعیت بازبینی مستقل: تطبیق دوم‌مرحله‌ای دیداری انجام شد؛ بازبین انسانی دوم در دسترس نبود و این موضوع صریحاً ثبت شد. این محدودیت برای عبور به دیتاست بعدی مانع نیست.
- [x] 10SP1-D10 ثبت پذیرش محدود: قابل استفاده برای HEN benchmark/regression؛ غیرقابل معرفی به‌عنوان داده صنعتی یا اعتبارسنجی fouling.
  
**Gate دیتاست 10SP1: CLOSED FOR BENCHMARK USE.** این رکورد فقط پرونده همین دیتاست را می‌بندد؛ P1-01 تا P1-09 و Gate 1 در سطح کل مخزن همچنان باز و مستقل هستند.

## رکورد ممیزی دیتاست دوم — Aramco-Yanbu-VDU-B1001-2022 — 2026-12-16
- [x] YANBU-D01 شناسایی دو مقاله مکمل و تثبیت اینکه هر دو یک VDU/یک مطالعه هستند.
- [x] YANBU-D02 تفکیک provenance واقعی مطالعه از availability فایل خام: مطالعه بر historian بنا شده، اما historian در مخزن دریافت نشده است.
- [x] YANBU-D03 تکمیل 23 شاخص aggregate با configuration و source type.
- [x] YANBU-D04 استخراج و بایگانی 6 ردیف context واحد از مقاله Part 1.
- [x] YANBU-D05 استخراج 43 مشاهده دمایی روایی از توصیف HEN با حفظ endpointهای منبع و بدون ساخت duty/flow/Cp.
- [x] YANBU-D06 کنترل split گرمایش 35.8 + 21.5 = 57.3 Gcal/h و درصدهای گزارش‌شده.
- [x] YANBU-D07 تفکیک ΔTmin پایه 34، optimum اقتصادی 25 و retrofit انتخابی 22°C و کنترل اختلاف utility targetها.
- [x] YANBU-D08 کنترل جمع MP/LP steam heat برابر 4.6 Gcal/h و جلوگیری از دوباره‌شماری fuel savings.
- [x] YANBU-D09 ثبت missing Table 1، محدودیت licence و آماده‌سازی request draft با وضعیت NOT SENT.
- [x] YANBU-D10 ایجاد validator استاندارد و CI اختصاصی؛ run 49673709574 موفق و artifact 16941403500 ذخیره شد.
- [x] YANBU-D11 ثبت disposition محدود: قابل استفاده در industrial case-study aggregate context، غیرقابل استفاده به‌عنوان stream-level HEN benchmark.
  
**Gate دیتاست Aramco Yanbu: CLOSED FOR AGGREGATE CASE-STUDY USE.** جدول کامل جریان‌های Table 1 و historian در دسترس نیستند؛ این بخش علمی/داده‌ای blocked می‌ماند و نباید با داده تخمینی پر شود. این محدودیت با گزارش و درخواست خارجی ثبت شده و مانع شروع ممیزی پوشه الفبایی بعدی نیست.

## رکورد ممیزی دیتاست سوم — Azzawiya-refinery-CDU-exergy-2026 — 2026-12-16
- [x] AZZ-D01 شناسایی مقاله اصلی، DOI، نویسندگان، تاریخ و منشأ صنعتی ARC.
- [x] AZZ-D02 بررسی ساختار شش مبدل و تفکیک case-basis از مقادیر سناریو؛ حذف تکرار نادرست دمای 223°C برای S2.
- [x] AZZ-D03 حفظ شش بازه دمایی hot/crude و ثبت Qهای محاسبه‌شده از crude CP×ΔT با برچسب derived.
- [x] AZZ-D04 حفظ مقادیر مستقل و صریح E-3/E-4 در متن منبع و مقایسه آن‌ها با محاسبه تا دقت 0.001 MW.
- [x] AZZ-D05 محاسبه مجدد hot-side CP از duty و ΔT با برچسب derived.
- [x] AZZ-D06 پیاده‌سازی مجدد رابطه physical exergy برای هر شش مبدل و مقایسه با Table 4.
- [x] AZZ-D07 کنترل جمع سطرهای Table 4 و انطباق آن با HEN destruction در Table 5 برای هر سه سناریو.
- [x] AZZ-D08 ممیزی component sum جدول 5؛ ثبت مغایرت Base=+0.026 MW و S1=+0.033 MW، بدون اصلاح یا پنهان‌سازی.
- [x] AZZ-D09 محاسبه مقایسه S1/S2، سهم E-1 و سهم سه مبدل اولویت‌دار.
- [x] AZZ-D10 بررسی مجوز CC BY 4.0 و ثبت attribution/محدودیت‌های PDF و third-party materials.
- [x] AZZ-D11 crosswalk با Zawiya CDU 2022 و Zawia naphtha reforming 2026؛ جلوگیری از merge و double-counting.
- [x] AZZ-D12 ساخت validator مستقل و CI؛ run 49675694865 موفق و artifact 16944295645 ذخیره شد؛ CI فایل‌های ممیزی ذخیره‌شده و تمام مقادیر مرجع Table 4/5 را نیز کنترل می‌کند.
- [x] AZZ-D13 ثبت draft درخواست clarification برای E-2/Table 5/full precision؛ وضعیت NOT SENT.
- [x] AZZ-D14 ثبت disposition محدود: قابل استفاده برای case-study/exergy comparison؛ غیرقابل معرفی به‌عنوان raw Historian/fouling data.
  
**Gate دیتاست Azzawiya: CLOSED FOR INDUSTRIAL CASE-STUDY/EXERGY USE WITH DISCLOSED SOURCE RESIDUALS.** مغایرت‌های E-2 و Table 5 حل نشده‌اند و در همه تحلیل‌های بعدی باید حفظ شوند. این پرونده برای پیشروی به دیتاست بعدی بسته است، نه برای ادعای raw-data validation.


## رکورد ممیزی دیتاست چهارم — Canadian-FCC-refinery-2012 — 2026-12-16
- [x] CAN-FCC-D01 شناسایی و بازبینی PDF رسمی Natural Resources Canada / CanmetENERGY و ثبت محدوده منبع و ظرفیت 35,000 BPD.
- [x] CAN-FCC-D02 رونویسی/تطبیق 15 ردیف Table 1 و حفظ classification process/utility.
- [x] CAN-FCC-D03 بررسی correction اختلاط خوراک و حفظ E1A/E1B به‌صورت شاخه‌های جدا.
- [x] CAN-FCC-D04 استخراج Table 2 utility segments، including steam sensible/latent enthalpy and marginal cost rates.
- [x] CAN-FCC-D05 استخراج چهار کلاس typical/selected DeltaTmin از Table 3.
- [x] CAN-FCC-D06 ثبت Table 4 utility targets و target scopes بدون اصلاح مقادیر منبع.
- [x] CAN-FCC-D07 استخراج 15 contribution جدول cross-pinch از Table 5 و حفظ labelهای چاپ‌شده.
- [x] CAN-FCC-D08 ثبت نتایج دو retrofit و aggregate selected design با economics و payback.
- [x] CAN-FCC-D09 محاسبه utility duty aggregates و مقایسه با Table 4.
- [x] CAN-FCC-D10 بازحساب Table 5 pinch row sums و ثبت residualهای گردکردن.
- [x] CAN-FCC-D11 بازحساب annual saving و on-stream-hours و ثبت اختلاف‌های کوچک.
- [x] CAN-FCC-D12 ثبت ناسازگاری E11/E6/Project 2 و scope discrepancy آب خنک‌کن، بدون اصلاح خام.
- [x] CAN-FCC-D13 ثبت availability، provenance، عدم وجود Historian و محدودیت عدم انتشار mCp/flow/Cp.
- [x] CAN-FCC-D14 ثبت copyright review و request 11 در وضعیت DRAFT / NOT SENT.
- [x] CAN-FCC-D15 ایجاد validator قطعی و CI اختصاصی path-triggered؛ run 49678331183 موفق، commit آزموده‌شده 1524373066f5e9de0e7d451c43875927dc08292f و artifact 16944232382 بایگانی شد.

**Gate دیتاست Canadian FCC: CLOSED FOR PUBLISHED CASE-STUDY AND CROSS-PINCH REFERENCE ONLY.** بسته‌شدن این Gate به معنی raw historian validation یا full independent Pinch reproduction نیست.


## رکورد ممیزی دیتاست پنجم — continuous-distillation-miniplant-2025 — 2026-12-16
- [x] MINI-D01 بررسی Zenodo record، DOI، نسخه v1، تاریخ انتشار داده و CC BY 4.0.
- [x] MINI-D02 بررسی مقاله Scientific Data 2026 و تطبیق عنوان/DOI/تاریخ انتشار با Zenodo.
- [x] MINI-D03 استخراج دامنه سه سناریوی آب، n-butanol/water و OME از منبع.
- [x] MINI-D04 مستندسازی شبکه 30 ثانیه، timestamps ساعت‌محور بدون تاریخ، و حذف startup/shutdown.
- [x] MINI-D05 مستندسازی تفاوت سیگنال‌های مستقیم Coriolis، دبی bottoms مشتق‌شده، DP proxy و setpoint/actuator.
- [x] MINI-D06 ثبت semantics برچسب‌های common و advanced anomaly.
- [x] MINI-D07 مستندسازی material-balance losses منبع و عدم اعمال correction عمومی.
- [x] MINI-D08 تعیین محدودیت علمی قطعی: نه refinery HEN، نه long-term fouling، نه industrial Historian.
- [x] MINI-D09 ثبت مجوز CC BY 4.0 و تفکیک MIT software licence.
- [x] MINI-D10 ثبت اختلاف Zenodo 630h و article ~580h و discrepancy فایل 3.6MB در برابر آمار record-level برابر 2.5GB و 263.7MB در snapshotهای جداگانه.
- [x] MINI-D11 ایجاد source metadata, scenario, signal-provenance, anomaly-label و archive manifests.
- [x] MINI-D12 ایجاد metadata validator و path-triggered CI؛ run 49680010797 SUCCESS، tested commit 83862c027e7da722017f6eade10f53fd0009c38c، artifact 16945411359؛ log صریحاً ZIP را NOT_ACQUIRED اعلام کرد.
- [ ] MINI-D13 دریافت فایل رسمی ZIP از Zenodo و ذخیره unchanged در raw/.
- [ ] MINI-D14 تأیید MD5، محاسبه SHA-256، آزمون CRC و ثبت فهرست کامل archive.
- [ ] MINI-D15 استخراج و ممیزی تمام CSV/YAML/feature-overview/concentration files.
- [ ] MINI-D16 محاسبه row counts، experiment durations، timestamps، missingness، duplicates، ranges و label-vs-metadata consistency.
- [ ] MINI-D17 بازحساب sample material balances و تفکیک measured/derived signals.
- [ ] MINI-D18 بستن Gate با CI نهایی روی binary و row-level QA؛ تا قبل از این مرحله وضعیت dataset DONE نیست.

**Gate فعلی: OPEN — METADATA REVIEWED; BINARY NOT ACQUIRED; ROW-LEVEL QA BLOCKED.**


## رکورد ممیزی دیتاست ششم — Crude-preheat-train-6H1C-literature-case — 2026-12-16
- [x] CRUDE-6H1C-D01 بررسی مقاله اصلی Osman & Mirghani (2022)، DOI و محدوده مجوز CC BY 4.0.
- [x] CRUDE-6H1C-D02 بررسی ارجاع [20] به Panjeshahi & Tahouni (2008) و crosswalk با منبع قبلی.
- [x] CRUDE-6H1C-D03 ثبت استفاده همان Case در Ibrahim (2013) بنا بر تصریح مقاله و عدم دسترسی به thesis binary/licence.
- [x] CRUDE-6H1C-D04 ثبت منابع عمیق‌تر 1992/1990 به‌عنوان lineage leads، بدون ادعای تکمیل provenance اولیه.
- [x] CRUDE-6H1C-D05 تطبیق 7 stream base و 6 process match، heater و 5 cooler از Figure1/Table1-2.
- [x] CRUDE-6H1C-D06 تفکیک outlet مبدل فرایندی از cooler outlet temperature.
- [x] CRUDE-6H1C-D07 بازحساب CP×DeltaT برای 6 جریان گرم و ثبت residualها.
- [x] CRUDE-6H1C-D08 بازحساب crude total heat balance و sequential segment endpoints.
- [x] CRUDE-6H1C-D09 استخراج جریان/خواص 2008 و تطبیق CPهای هفت جریان با مقاله 2022.
- [x] CRUDE-6H1C-D10 crosswalk شناسه مبدل‌ها، مساحت و ضرایب HTC با حفظ BPA mismatch.
- [x] CRUDE-6H1C-D11 استخراج 11 مسیر Utility A-K و 5 combined path options از Tables3-4.
- [x] CRUDE-6H1C-D12 آرشیو 80 ردیف process exchanger از Tables A1-A5.
- [x] CRUDE-6H1C-D13 آرشیو 80 ردیف utility از Tables A6-A10.
- [x] CRUDE-6H1C-D14 بازحساب all appendix totals و ثبت +4kW، −100kW و −2kW source residuals.
- [x] CRUDE-6H1C-D15 flag negative utility values در Options2/4 زیر HRAT10°C.
- [x] CRUDE-6H1C-D16 ثبت optimum HRAT و economics با تفکیک exact vs approximate figure read-offs.
- [x] CRUDE-6H1C-D17 ثبت ابهام time basis برای utility cost label و source genealogy issues.
- [x] CRUDE-6H1C-D18 ثبت licence boundaries: 2022 CC BY4.0؛ 2008 author-copy restrictions؛ 2013/1992 binaries and licences not obtained.
- [x] CRUDE-6H1C-D19 ایجاد validator قطعی و path-triggered GitHub Actions workflow.
- [x] CRUDE-6H1C-D20 اجرای CI موفق: run 49879451515، tested commit 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd، artifact 17037643252.

**Gate: CLOSED FOR LITERATURE CASE REPRODUCTION / HRAT AND PATH-COMBINATION REGRESSION ONLY.** This does not mark the dataset as an independent refinery or raw Historian validation source.


## رکورد ممیزی دیتاست هفتم — EPA-2011-Refinery-ICR — 2026-12-17

- [x] EPA-ICR-D01 شناسایی منبع رسمی EPA، ساختار چهار Component و مرز public non-CBI در برابر CBI.
- [x] EPA-ICR-D02 تطبیق 15 باینری عمومی آرشیوشده با manifest، byte size و SHA-256؛ اجرای archive CI با موفقیت.
- [x] EPA-ICR-D03 تطبیق docket crosswalk شامل اسناد 0074، 0076 و 0078–0086 و ثبت فایل‌های همراه دریافت‌نشده.
- [x] EPA-ICR-D04 ثبت و QA رونویسی موجود Component 3: 9 ردیف منتخب از IV-1A/IV-1B و جدول‌های تجمیعی V-1/V-2/V-3؛ دامنه 9 ردیف به‌عنوان استخراج کامل 130 submission معرفی نشد.
- [x] EPA-ICR-D05 ساخت ابزار read-only برای Component 1 ACCDB با Jackcess و Java 17؛ عدم export/sample/print کردن مقادیر رکوردی.
- [x] EPA-ICR-D06 استخراج inventory شامل 209 جدول، 1,010 field definition، هشت نوع داده و صفر خطای جدول.
- [x] EPA-ICR-D07 تطبیق SHA-256 پایگاه Component 1 با acquisition manifest؛ ساخت table/field inventory و summary.
- [x] EPA-ICR-D08 مرور علمی نام فیلدهای throughput، heater, boiler/steam, cooling water و fuel consumption؛ تفکیک زمینه فرایندی از داده stream/HEN.
- [x] EPA-ICR-D09 ثبت محدودیت عدم مشاهده جداول روشن exchanger/hot-cold stream/HEN/time-series در schema؛ عدم ادعای historian یا fouling validation.
- [x] EPA-ICR-D10 ایجاد scientific suitability review و به‌روزرسانی QA report، component register و README.
- [x] EPA-ICR-D11 اجرای CI اختصاصی schema: run 49959125872 SUCCESS؛ archive validator rerun: 49959101862 SUCCESS؛ خروجی metadata در مخزن commit شد.
- [x] EPA-ICR-D12 افزودن EPA ICR به master dataset register و changelog/current status.
- [ ] EPA-ICR-D13 دریافت فایل کامل Component 3 Excel و انجام استخراج/QA همه داده‌های عمومی مجاز؛ در حال حاضر فقط 9 نمونه facility-level transcribed است.
- [ ] EPA-ICR-D14 دریافت و بررسی صفحه‌گسترده‌های همراه Component 4 و تعیین وضعیت دو ACCDB بزرگ Component 2.
- [ ] EPA-ICR-D15 غربالگری جداگانه اسناد facility submissions 0064–0069 از نظر non-CBI و حقوق استفاده؛ هیچ CBI نباید دریافت یا بازسازی شود.
- [ ] EPA-ICR-D16 بررسی کامل data dictionary، واحدها، دوره گزارش‌دهی و missingness فیلدهای Component 1؛ هنوز هیچ مقدار رکوردی تحلیل نشده است.

**Gate:** CLOSED FOR PUBLIC FACILITY / UNIT / ENERGY-CONTEXT AND SCHEMA REVIEW; OPEN FOR EXPANDED SOURCE ACQUISITION. NOT A STREAM-LEVEL HEN DATASET; NOT RAW HISTORIAN; NOT INDEPENDENT INDUSTRIAL VALIDATION.


## رکورد ممیزی دیتاست هشتم — EU28-Industrial-Waste-Heat / EU28-industrial-waste-heat-2020 — 2026-12-17

- [x] EU28-D01 تطبیق پوشه alias بزرگ‌نویسی‌شده با canonical folder؛ جلوگیری از دوباره‌شماری یک workbook به‌عنوان دو دیتاست.
- [x] EU28-D02 تطبیق منبع Mendeley Data Version 1، DOI 10.17632/gyxjmvzbx8.1، تاریخ انتشار و CC BY 4.0.
- [x] EU28-D03 تطبیق workbook اصلی 83,341 بایتی با SHA-256 و manifest بازیابی.
- [x] EU28-D04 inventory هر دو worksheet و ثبت ابعاد، تعداد سلول‌های غیرخالی و 10 فرمول cached.
- [x] EU28-D05 حفظ raw cell-grid هر دو worksheet و ردیف‌های خالی/متن/فرمول؛ عدم تغییر workbook اصلی.
- [x] EU28-D06 استخراج 213 رکورد منبع و 62 گروه process/product با شماره سطر Excel.
- [x] EU28-D07 تفکیک 4 sector؛ ثبت 34 ردیف و 9 گروه refinery از کل 213 ردیف.
- [x] EU28-D08 بازحساب مستقل heat totals در دو دامنه all-temperature و 15–200°C؛ تطبیق پنج خلاصه cached formula و preview عمومی.
- [x] EU28-D09 ثبت missing/dash و بازه‌های دمایی به‌صورت مقادیر source-text؛ عدم ساخت endpoint یا تبدیل missing به صفر.
- [x] EU28-D10 بازبینی scientific scope: refinery/chemical فقط distillation-column reboiler/condenser aggregates؛ EU28 upscaling با production statistics عمدتاً 2016.
- [x] EU28-D11 ثبت disposition: sector-level waste-heat / heat-pump screening؛ عدم پذیرش به‌عنوان plant-specific stream/HEN یا historian data.
- [x] EU28-D12 تأیید CI run 49937681171 SUCCESS و ثبت canonical dataset در master register.
- [x] EU28-D13 ثبت alias navigation-only در README و کنترل ضدتکرار در رجیستر.

**Gate:** CLOSED FOR EU28 SECTOR-LEVEL WASTE-HEAT / INDUSTRIAL HEAT-PUMP SCREENING. REFINERY SUBSET IS NOT PLANT-LEVEL OR STREAM-LEVEL HEN DATA; NOT HISTORIAN; NOT INDEPENDENT INDUSTRIAL VALIDATION.


## رکورد ممیزی دیتاست نهم — IndustryHeat-EU v1.2.0 — 2026-12-17

- [x] IHEU-D01 شناسایی رکورد Zenodo v1.2.0 و تطبیق عنوان، نویسندگان، تاریخ انتشار، سال مرجع و مجوز CC BY 4.0.
- [x] IHEU-D02 تطبیق version DOI برابر 10.5281/zenodo.22728673 و concept DOI برابر 10.5281/zenodo.17414345؛ ثبت خطای citation داخلی 10.5281/zenodo.17414346 مربوط به v1.0.0.
- [x] IHEU-D03 تطبیق ZIP اصلی 79,524 بایتی با MD5 و SHA-256 ناشر؛ حفظ 62 عضو آرشیو.
- [x] IHEU-D04 بررسی 56 CSV، 28 جغرافیا برای هر نوع انرژی، 7 دسته تقاضا، 12 subsector و 313 process mapping rows.
- [x] IHEU-D05 اعتبارسنجی عددی همه مقادیر finite و non-negative؛ بازحساب EU27 total و Chemicals final/useful energy.
- [x] IHEU-D06 تطبیق نتایج v1.2.0 با اصلاح دامنه Chemicals و excluding feedstock طبق changelog نسخه.
- [x] IHEU-D07 ثبت limitation اینکه 100–400°C را نمی‌توان از این منبع به دو بخش زیر/بالای 200°C تقسیم کرد.
- [x] IHEU-D08 ثبت اینکه subsector مستقل petroleum refining وجود ندارد و Chemicals proxy پالایشگاه نیست.
- [x] IHEU-D09 ثبت محدودیت عدم وجود stream, exchanger, HEN, historian و fouling; عدم ورود به core refinery stream population.
- [x] IHEU-D10 حفظ citation-v1.2.0.bib و citation reconciliation؛ original embedded metadata بدون تغییر باقی ماند.
- [x] IHEU-D11 اجرای CI موفق: run 49938852294؛ ثبت canonical source در master dataset register.

**Gate:** CLOSED FOR EU27 MACRO-LEVEL INDUSTRIAL ENERGY CONTEXT; NOT A REFINERY DATASET; NOT STREAM-LEVEL HEN; NOT RAW HISTORIAN.


## رکورد ممیزی دیتاست دهم — Kaduna-refinery-VDU-pinch-2021 — 2026-12-17

- [x] KAD-01 تأیید مقاله ناشر، نویسندگان، شماره مجله، بازه صفحات و مرز فرایندی VDU پالایشگاه Kaduna.
- [x] KAD-02 بررسی PDF اصلی و screenshot صفحات مربوط به Table 1 و نتایج CC/GCC، Utility و TAC.
- [x] KAD-03 تطبیق هشت ردیف Table 1؛ چهار جریان گرم و چهار جریان سرد؛ حفظ عین مقادیر چاپی.
- [x] KAD-04 تأیید انتقال دمایی اولیه ΔTmin=10°C (hot −5°C، cold +5°C).
- [x] KAD-05 بازحساب CP×|ΔT| برای هشت ردیف با endpointهای اصلی و unshifted.
- [x] KAD-06 کنترل اختلاف نسبی هر ردیف؛ maximum=0.334129%.
- [x] KAD-07 تأیید normalized CP و Q به kW/K و kW و signed-duty convention.
- [x] KAD-08 تطبیق مجموع hot/cold stream ΔH با TDE Table 3: 77.62 / 100.82 million kJ/h.
- [x] KAD-09 ایجاد validator پایتون و CI اختصاصی؛ artifact و گزارش machine-readable تولید شد.
- [x] KAD-10 پیاده‌سازی مستقل heat cascade برای ΔTmin=10 و 25°C؛ مقایسه source targetها و ثبت همه residualها.
- [x] KAD-11 اجرای sensitivity با CP = source ΔH/|ΔT| بدون تلقی آن به‌عنوان داده مستقل.
- [x] KAD-12 ثبت عدم تطابق دقیق source cascade/PDM target به‌عنوان rounding/model reproduction review، نه اصلاح خودکار.
- [x] KAD-13 ثبت اختلاف TAC (1.662 vs 1.663 million USD/year) و ناسازگاری تاریخ Received/Accepted.
- [x] KAD-14 ثبت نبود raw historian, timestamp, uncertainty, composition, exchanger-level records و fouling/cleaning data.
- [x] KAD-15 ثبت نبود open-data licence شفاف و نیاز به بررسی حقوق بازنشر.
- [x] KAD-16 افزودن scientific suitability review، خروجی PDM reconciliation، master register row و changelog.
- [x] KAD-17 تکمیل CI stream arithmetic و PDM reconstruction؛ گزارش خروجی در مخزن ثبت شد.

**Gate:** CLOSED FOR PUBLISHED PFD-DERIVED 8-STREAM VDU PINCH CASE QA / ALGORITHM REGRESSION; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION; REUSE RIGHTS REVIEW REQUIRED.


## رکورد ممیزی دیتاست یازدهم — Kuwait-refinery-CDU-preheat-train-2021 — 2026-12-17

- [x] KWT-01 تأیید مقاله رسمی ScienceDirect، DOI 10.1016/j.csite.2021.101030 و مجوز CC BY 4.0.
- [x] KWT-02 بررسی scope پالایشگاه/CDU؛ ثبت دو عبارت ظرفیت >400,000 و حدود170,000 bbl/day با محدوده نامشخص؛ عدم استفاده به‌عنوان throughput قطعی.
- [x] KWT-03 تطبیق 12 ردیف Table A3: هشت hot stream و چهار مرحله متوالی یک crude feed path.
- [x] KWT-04 محاسبه مجدد CP=|ΔH|/|ΔT|؛ اصلاح H8 از0.12810 به0.12795 و C1-HEN1 از0.57921 به0.58020 MW/K؛ حفظ مقادیر قبلی در audit.
- [x] KWT-05 تطبیق 19 رکورد مبدل Table A2 شامل ID، مساحت، terminal temperatures، duty و train؛ 10 رکورد Train1 و 9 Train2.
- [x] KWT-06 استخراج Appendix Table A1 شامل 16 نقطه liquid-volume/TBP؛ حفظ °F و افزودن ستون °C مشتق‌شده.
- [x] KWT-07 تطبیق چهار نقطه Energy Targets در ΔTminهای12.5،20،25،30°C و pinch temperatures 135.8/123.3°C.
- [x] KWT-08 تطبیق summary دو retrofit scenario و baseline furnace؛ limited 4MW و extensive 10.38MW reduction.
- [x] KWT-09 استخراج کامل 9 رکورد Table3 و 15 رکورد Table4 برای area/capital cost؛ حفظ تکرارهای چاپی.
- [x] KWT-10 بازحساب Table3 cost sum=443,763 USD؛ ثبت اختلاف‌های +1m² برای additional area دو ردیف E1/E4.
- [x] KWT-11 بازحساب Table4 row cost sum=1,774,514 USD در برابر متن1,774,598 USD؛ ثبت اختلاف 84 USD بدون تغییر مقادیر.
- [x] KWT-12 ایجاد validatorهای مستقل برای data stream/targets/assay/exchangerها و cost/area؛ CI run 49961913581 SUCCESS.
- [x] KWT-13 تهیه scientific suitability review، QA report، cost reconciliation، README و acquisition log.
- [x] KWT-14 ثبت منبع در master dataset register؛ رجیستر شامل 11 منبع canonical با 20 ستون.

**Gate:** CLOSED FOR PUBLISHED CDU HEN / RETROFIT CASE QA; DERIVED CP CORRECTED; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION; NO LONGITUDINAL FOULING DATA.


## رکورد ممیزی دیتاست دوازدهم — min-matches-benchmarks — 2026-12-17

- [x] MMB-01 تثبیت upstream repository و revision برابر 669fd082c747f886c949aacc427f00e80d0c5291؛ commit dated 2019-02-18 و signature verified.
- [x] MMB-02 ثبت primary citation: Letsios, Kouyialis & Misener (2018), Computers & Chemical Engineering 113, 57–85, DOI 10.1016/j.compchemeng.2018.03.002.
- [x] MMB-03 تطبیق Apache License 2.0 برای upstream repository و تفکیک attribution منبع‌های ادبیات اولیه.
- [x] MMB-04 تأیید inventory: 51 raw MUC، 54 derived MNM، 18 GAMS و 123 فایل SHA-256.
- [x] MMB-05 بررسی 48 core cases + سه MUC snapshot اضافی large-scale؛ تفکیک 6 خروجی MNM large-scale.
- [x] MMB-06 parse و کنترل 1,537 رکورد MUC؛ بررسی 51 same-name raw/MNM crosswalk.
- [x] MMB-07 تطبیق شش crosswalk با حذف utilityهای unused؛ جلوگیری از false positive dimension mismatch.
- [x] MMB-08 بازحساب 1,750 رابطه residual interval؛ صفر شکست و صفر MNM structural error.
- [x] MMB-09 ثبت 10 review flags و صفر critical flag؛ حفظ دو ناهنجاری Furman-Sahinidis بدون اصلاح.
- [x] MMB-10 تطبیق generator lineage برای large_scale4–6؛ ثبت نبود MUC snapshot متناظر.
- [x] MMB-11 ثبت چهار GAMS clock-seeded scripts و تناقض آن با fixed-seed wording در upstream README.
- [x] MMB-12 ثبت عدم صراحت واحدهای MUC؛ هیچ تبدیل یا تفسیر واحدی انجام نشد.
- [x] MMB-13 تصریح اینکه CI solver run نیست؛ GAMS/Pyomo/CPLEX/Gurobi و optimality دوباره اجرا نشده‌اند.
- [x] MMB-14 تهیه scientific-suitability review، اصلاح README/QA report و افزودن ردیف master dataset register.
- [x] MMB-15 طبقه‌بندی فقط algorithmic benchmark و حذف از شمارش داده واقعی پالایشگاه/stream/historian.

**Gate:** CLOSED FOR ALGORITHMIC MUC/MNM BENCHMARK AUDIT; NOT A REFINERY OR HISTORIAN DATASET; NO SOLVER REPRODUCTION CLAIM.


## رکورد ممیزی دیتاست سیزدهم — Nynas-refinery-2011 — 2026-12-17

- [x] NYN-01 تأیید منبع Chalmers، عنوان پایان‌نامه، نویسندگان Gunnarsson/Magnusson و نسخه 2011.
- [x] NYN-02 بازبینی PDF اصلی، Table 5 و Figure 14؛ ثبت source-label/figure conflict برای segment 9.
- [x] NYN-03 کنترل دقیق 22 segment و 22 duty-reconciliation row؛ حفظ 15 Hot / 7 Cold در ستون اصلی.
- [x] NYN-04 تفکیک 16 hot / 6 cold نرمال‌شده و حفظ ردیف 9 با منبع Cold و نقش canonical hot_process.
- [x] NYN-05 ثبت 9 قطعه HYSYS simulation و سه segment تغییر فاز 5B/10B/11B؛ حذف این سه از screen ساده sensible mCpΔT.
- [x] NYN-06 ثبت stream 8 به‌عنوان CP مشتق‌شده از process energy balance و حذف از independent CP screen.
- [x] NYN-07 بازحساب mCpΔT، absolute/relative residual و تطبیق duty reconciliation برای 22 ردیف.
- [x] NYN-08 ثبت 18 eligible row، 9 اختلاف بیش از 1% و 3 اختلاف بیش از 5% به‌عنوان consistency flags نه measurement errors.
- [x] NYN-09 crosswalk یک‌به‌یک 22 ردیف Nynas با canonical stream dataset؛ کنترل 7 فیلد عددی در هر ردیف.
- [x] NYN-10 اصلاح عدد اشتباه README: canonical file دارای 223 data row است نه 190؛ 22 متعلق به Nynas است.
- [x] NYN-11 ثبت ambiguity دوره داده: روش 5 May–August 2010؛ uncertainty discussion یک ماه تابستان/یک mode.
- [x] NYN-12 ایجاد validator و workflow read-only برای source/reconciliation/canonical crosswalk.
- [x] NYN-13 تهیه scientific suitability review و به‌روزرسانی README/QA/index.
- [x] NYN-14 ثبت canonical source در master dataset register؛ رجیستر اکنون 13 ردیف data و 20 ستون دارد.

**Gate:** CLOSED FOR PUBLISHED AVERAGED DISTILLATION-SECTION STREAM CASE QA; NOT RAW HISTORIAN; NOT TIME-SERIES OR FOULING VALIDATION; STREAM 9 CLASSIFICATION REQUIRES SOURCE CLARIFICATION.

## رکورد ممیزی دیتاست چهاردهم — Oilfield-treatment-stabilization-2026 — 2026-12-17

- [x] OPSU-01 تأیید منبع: Kaldybayeva et al. (2026), Energies 19(3), 685؛ DOI 10.3390/en19030685؛ انتشار 28 January 2026.
- [x] OPSU-02 طبقه‌بندی صحیح به‌عنوان upstream oil-field preparation/stabilization؛ خارج از شمارش پالایشگاه‌های نفت.
- [x] OPSU-03 کنترل CC BY در صفحه ناشر و Data Availability: supporting data available upon request.
- [x] OPSU-04 نگهداری 6 جریان Table 1 با source notation و interpretation status مستقل.
- [x] OPSU-05 نگهداری 7 رکورد Table 2 و 5 رکورد Table 3.
- [x] OPSU-06 استخراج Table 5 از متن HTML ناشر و ذخیره دو سناریوی 15% و 21%؛ نیاز به تطبیق PDF/workbook برای NPV قطعی.
- [x] OPSU-07 بازحساب CP و Duty برای 6 جریان؛ حفظ CP گرد شده برای جریان‌های 5 و 6.
- [x] OPSU-08 ثبت ambiguity جریان 4: source duty “15.373”؛ تفسیر 15,373 kW با CP×|ΔT| پشتیبانی می‌شود ولی تأیید workbook باز است.
- [x] OPSU-09 بازحساب 7 area در Table 2؛ حداکثر اختلاف 1.6766% برای T5.
- [x] OPSU-10 بازحساب 5 area در Table 3؛ همه اختلاف‌ها کمتر از 0.01%.
- [x] OPSU-11 ثبت Table 4 factor-of-ten capacity hypothesis بدون تغییر مقادیر اصلی.
- [x] OPSU-12 ثبت اختلاف USD 60 در annual cost arithmetic و اختلاف target hot utility در چهار بخش/برداشت منبع.
- [x] OPSU-13 ثبت اختلاف NPV جدول 5 و متن نتایج: USD 5,019 در 15% و USD 4,054 در 21%.
- [x] OPSU-14 ساخت validator، computed audit، automated QA، scientific suitability review و workflow.
- [x] OPSU-15 اجرای CI واقعی: run 50010848189 و 50010813597 هر دو SUCCESS؛ validator، artifact upload و QA-output commit موفق.
- [x] OPSU-16 افزودن رکورد به master dataset register؛ رجیستر اکنون 14 ردیف داده و 20 ستون دارد.
- [x] OPSU-17 اصلاح dataset index و ثبت محدودیت‌ها و مرز علمی.

**Gate:** CLOSED FOR PUBLISHED-TABLE TRANSCRIPTION AND REPRODUCIBLE ARITHMETIC QA; OPEN FOR AUTHOR WORKBOOK RECONCILIATION OF TABLE 4/5 AND STREAM 4; NOT RAW HISTORIAN; NOT REFINERY; NOT FOULING-TIME-SERIES VALIDATION.

## ممیزی collection acquisition — open-data-2022-plus — 2026-12-17

- [x] ODC-01 inventory دقیق 6 رکورد Zenodo و 26 فایل در manifest.
- [x] ODC-02 تطبیق 26 فایل raw با 26 ردیف manifest و 6 دایرکتوری record ID.
- [x] ODC-03 جمع حجم 47,515,365 بایت؛ صفر path تکراری، فایل گمشده یا size mismatch.
- [x] ODC-04 اصلاح downloader برای مقایسه واقعی Zenodo checksum با محتوای فایل قبل از برچسب verified.
- [x] ODC-05 افزودن validator مستقل برای file existence, byte size, SHA-256, source checksum و status labels.
- [x] ODC-06 اجرای CI 50011691100: PASS؛ 26/26 checksum verified، صفر acquisition issue.
- [x] ODC-07 ثبت تفکیک مجوز: 5 رکورد CC BY 4.0 و 1 رکورد CC BY-NC 4.0.
- [x] ODC-08 اضافه کردن IndustryForge record 23158813 به source table و ثبت ناسازگاری نسخه README/data dictionary.
- [x] ODC-09 تهیه COLLECTION-QA-REPORT و به‌روزرسانی collection README و dataset index.
- [ ] ODC-10 ممیزی علمی و محتوایی هر رکورد به‌صورت مستقل؛ collection-level integrity به‌جای آن پذیرفته نیست.

**Gate:** CLOSED FOR COLLECTION ACQUISITION INTEGRITY; OPEN FOR SIX INDIVIDUAL SCIENTIFIC DATASET REVIEWS.

## ممیزی منبع پانزدهم — Zenodo 18755474 particulate fouling test data — 2026-12-17

- [x] FOU-01 ثبت Zenodo version DOI 10.5281/zenodo.18755474، creators، CC BY 4.0 و collection period.
- [x] FOU-02 تأیید METADATA: mobile testing equipment در Mokrá cement production plant، گاز حاوی ذرات ساینده و پایش فشار/دما.
- [x] FOU-03 inventory هشت فایل خام و 36 sheet؛ raw inputs بدون تغییر باقی ماندند.
- [x] FOU-04 استخراج 50,900 pressure-drop records و 86,454 temperature channel records با حفظ missing values.
- [x] FOU-05 parse تاریخ/زمان Excel serial؛ کنترل 14 pressure و 13 temperature sessions؛ zero duplicate و zero non-monotonic timestamp.
- [x] FOU-06 ثبت 71 missing temperature values و 11 rows بدون timestamp کامل.
- [x] FOU-07 ثبت 70 negative pressure readings؛ حفظ و flag بدون حذف.
- [x] FOU-08 ثبت دو extreme temperature candidate: 32,281.5859°C و 510.3583°C؛ حفظ و flag.
- [x] FOU-09 ثبت دو numeric cell خارج از channelهای نام‌گذاری‌شده؛ جداسازی در unmapped-temperature-cells.csv.
- [x] FOU-10 استخراج 554 sensitivity cells و 27 formula cells؛ ثبت 13 particle radii و 2 model cases.
- [x] FOU-11 تولید pressure-drop-observations.csv، temperature-observations.csv، session-summary.csv و sensitivity-cell-audit.csv.
- [x] FOU-12 اجرای 18 assertion ثابت نسخه: CI 50014998921 SUCCESS.
- [x] FOU-13 ثبت data-quality report و source review؛ اضافه کردن منبع به master register (15 data records, 20 columns).
- [ ] FOU-14 تطبیق دقیق SS/TS، sensor calibration، gas flow، particle loading/size distribution و cleaning history با مقاله/نویسنده.
- [ ] FOU-15 بازتولید مستقل معادلات critical fouling velocity و ارزیابی انتقال‌پذیری به سرویس پالایشگاه.

**Gate:** CLOSED FOR RAW STRUCTURE / TIMESTAMP / NORMALIZATION QA; OPEN FOR PHYSICAL MODEL REPRODUCTION AND REFINERY DOMAIN TRANSFER.


## ممیزی منبع شانزدهم — Zenodo 14258572 variable-capacity heat pump — 2026-12-17

- [x] HP-01 تأیید DOI و مقاله peer-reviewed Ortega et al. (2024), DOI 10.1080/23744731.2024.2312798.
- [x] HP-02 ثبت license CC BY-NC 4.0 و non-commercial restriction.
- [x] HP-03 profile workbook: دو sheet B0W35/B0W45؛ 96 و79 ردیف؛ total175.
- [x] HP-04 reconcile workbook 175 rows with article 175 test conditions؛ ثبت mismatch با Zenodo description=75.
- [x] HP-05 شناسایی 8 refrigerant-charge levels per sheet؛ حفظ raw blanks و تولید normalized matrix با within-sheet forward-fill.
- [x] HP-06 ثبت تمام 175 مقدار missing برای T06 [°C]؛ هیچ ردیف تکراری کامل وجود ندارد.
- [x] HP-07 export B0W35.csv، B0W45.csv و normalized-test-matrix.csv.
- [x] HP-08 تهیه SOURCE-REVIEW و DATA-QUALITY-REPORT؛ CI 50016486954 SUCCESS.
- [ ] HP-09 استخراج Figure1 sensor map و Table2 sensor accuracy به data dictionary.
- [ ] HP-10 بازتولید مستقل heating capacity/COP/SCOP و propagation uncertainty.
- [ ] HP-11 دریافت توضیح نویسنده برای Zenodo 75 vs article/workbook 175 و T06 channel.

**Gate:** CLOSED FOR 175-ROW WORKBOOK STRUCTURE AND CHARGE NORMALIZATION; OPEN FOR SENSOR UNCERTAINTY AND PERFORMANCE-CALCULATION REPRODUCTION; NOT REFINERY/FOULING.


## ممیزی منبع هفدهم — Zenodo 6405324 supercritical CO2 gas cooler — 2026-12-17

- [x] SCO2-01 تأیید Zenodo record 6405324، CC BY 4.0 و مقاله peer-reviewed DOI 10.1016/j.ijheatmasstransfer.2021.121641.
- [x] SCO2-02 تأیید raw workbook size 348,855 bytes و checksum/SHA-256 از acquisition manifest.
- [x] SCO2-03 اصلاح parser برای جدا کردن header، units row و footnote cells؛ 302 data rows و 14 variables.
- [x] SCO2-04 تأیید HX1=105، HX2=92، HX3=105؛ DHW=106، SH=35، DHW+SH=161؛ onepass=216، twopass=86.
- [x] SCO2-05 صفر duplicate full rows.
- [x] SCO2-06 تولید Sheet1.csv و derived-deltas.csv با source row provenance.
- [x] SCO2-07 بازحساب CO2/water pressure drops و temperature differences از inlet/outlet؛ 302 rows و همه non-negative.
- [x] SCO2-08 تهیه SOURCE-REVIEW و DATA-QUALITY-REPORT؛ CI 50018044750 SUCCESS.
- [ ] SCO2-09 استخراج دقیق sensor accuracy و test uncertainty از مقاله.
- [ ] SCO2-10 بازتولید heat-transfer coefficients/Nusselt correlations و pressure-drop correlations.
- [ ] SCO2-11 ارزیابی domain-transfer از sCO2/BPHE به refinery exchangers.

**Gate:** CLOSED FOR STRUCTURAL / GROUP / DERIVED-DELTA QA; OPEN FOR SENSOR UNCERTAINTY AND CORRELATION REPRODUCTION; NOT REFINERY/FOULING.

## تکمیل‌ها و پیگیری‌های مستند — 2026-12-17

- [x] INV-01 ساخت inventory فایل‌ها/پوشه‌ها برای commit ثابت و کامل.
- [x] INV-02 ثبت تعداد/حجم پسوندها و تفکیک text/binary/ambiguous با قاعده محافظه‌کارانه.
- [ ] INV-03 بازبینی معنایی سه گروه exact duplicate و تصمیم درباره نگهداری aliasها؛ حذف خودکار ممنوع.
- [x] LIN-01 ثبت خانواده شواهد Algiers و تفکیک E101 CBA/FED، E102 و E101 CBA 2019.
- [x] LIN-02 مستندسازی مغایرت flow ranges و dimensional unit basis در دو مقاله 2025؛ مقادیر منبع دست‌نخورده باقی ماندند.
- [x] LIT-01 بررسی انتقادی دو systematic review منتشرشده در 2026؛ scope/criteria/counts تفکیک شدند.
- [ ] LIT-02 اجرای independent multi-database search و PRISMA deduplication برای review خود پروژه.
- [ ] LIN-03 دریافت داده خام 2019 E101 CBA و پاسخ مکتوب نویسنده درباره units/flow ranges.
## ماتریس پوشش مستندات پوشه‌های داده — 2026-12-17

- [x] INV-04 ثبت تمام 43 پوشه سطح اول datasets در FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv و گزارش متناظر.
- [ ] INV-05 بازبینی علمی موردبه‌مورد 18 پوشه README-only و 4 پوشه فاقد سند QA/مرور؛ طبقه‌بندی filename-based به‌تنهایی معیار DONE نیست.
- [ ] INV-06 تفکیک container directories، canonical datasets، version aliases و supporting stores پیش از تکمیل master dataset register.

## Case 24 — تفکیک استخراج منبع از بازتولید الگوریتمی

- [x] P1-12: بازاستخراج و QA داده‌های منتشرشده Case 24 تکمیل شد. این تیک فقط source re-extraction و عددی/حسابداری را پوشش می‌دهد.
- [ ] P7-02: بازتولید کامل شبکه HEN و match-level synthesis هنوز باز است؛ CI ترنسکریپشن جایگزین بازتولید شبکه نیست.

## بررسی تناسب علمی منابع عمومی پالایشگاهی — 2026-12-19

- [x] PUB-01 ممیزی تناسب EORC/Esfahan با تفکیک 2013/2015/2017/2018/2019 و مرزبندی E155AB، E155X و نمونه‌های شیمیایی.
- [x] PUB-02 ممیزی Preem LYR Part I/II و ثبت 31 ردیف منتشرشده ICR/MHC به‌عنوان subset، نه دیتاست مستقل.
- [x] PUB-03 ممیزی Swedish refinery 2020 و تفکیک 212 stream reported از جدول aggregate قابل دسترس.
- [x] PUB-04 تعیین نقش EPA ICR به‌عنوان داده زمینه‌ای و نه HEN/Historian.
- [x] PUB-05 طبقه‌بندی Algiers به‌عنوان شاهد fouling مکمل و OIL-019/FCCU به‌عنوان synthetic/test-only.
- [x] PUB-06 ثبت ماتریس تناسب، مجوزها، محدودیت‌ها و مسیرهای موجود در گزارش مقایسه‌ای.
- [ ] PUB-07 بازبینی مستقل CSVهای EORC و 31 ردیف Preem در برابر جدول‌های منبع و ثبت residual/flagها.
- [ ] PUB-08 تکمیل دریافت عمومی EPA Component 1 و شناسایی/دریافت فایل دقیق Component 3؛ بررسی مجوز و schema پیش از commit باینری.
- [ ] PUB-09 تعیین اینکه آیا یک منبع عمومی دیگر با داده چندمبدله و زمان‌مند قابل دریافت است؛ بدون جایگزین‌کردن داده مصنوعی به‌جای داده صنعتی.

**Gate:** SOURCE-FIT REVIEW CLOSED FOR THE LISTED CANDIDATES; RAW HISTORIAN ACQUISITION AND INDEPENDENT INDUSTRIAL VALIDATION REMAIN OPEN.


## MANUSCRIPT DEADLINE SPRINT — 2026-12-19 to 2026-12-22

Target: complete, internally auditable manuscript draft by 1405-10-01 (2026-12-22). This sprint does not imply that any manuscript section or new experiment is already complete.

- [ ] MS-01 Freeze eligible cases, source lineage, exclusions and claim-to-evidence matrix.
- [ ] MS-02 Audit/regenerate all numerical results selected for the paper from committed inputs and scripts.
- [ ] MS-03 Finalize provenance/dependency, baseline-target and source-conflict tables.
- [ ] MS-04 Finalize only defensible sensitivity analyses and their bounds.
- [ ] MS-05 Complete focused literature comparison; novelty remains unconfirmed until screened.
- [ ] MS-06 Draft Methods and Results from verified outputs.
- [ ] MS-07 Draft Introduction, Discussion, limitations and conclusions.
- [ ] MS-08 Prepare figures, captions, references and data/code availability.
- [ ] MS-09 Run claim-to-evidence, units, citation, reproducibility and licence audit.
- [ ] MS-10 Deliver complete manuscript draft and unresolved-issues list by 2026-12-22.

Sprint rule: do not expand scope to raw-Historian modelling, full fouling prediction, cleaning optimization or a full CDU MILP result unless the required data and reproducible evidence already exist. A deadline does not justify unsupported claims.
