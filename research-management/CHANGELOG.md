# تغییرات نظام مدیریت پژوهش

## 2026-12-16 — ایجاد نسخه 1.0
- ایجاد پوشه مرکزی research-management.
- ایجاد نقشه راه، چک‌لیست اتمی، داشبورد، رجیستر شواهد، دفتر تصمیم‌ها، رجیستر درخواست داده و رجیستر آزمایش‌ها.
- تعریف وضعیت‌های استاندارد و معیار سخت‌گیرانه DONE.
- ثبت baselineهای شناخته‌شده: 223 ردیف canonical، ممیزی 180 ردیفی و محدودیت دسترسی به Historian.
- ثبت صریح اینکه ممیزی 180 ردیفی بازاجرای محاسباتی روی transcriptionهای آرشیوی است، نه بازاستخراج مستقل تمام منابع.
- وضعیت Phase 0 برابر IN_PROGRESS تا تکمیل پیوندها و تطبیق رجیسترها.

- پیوند پوشه مدیریت به README اصلی مخزن اضافه شد.
- داشبورد وضعیت و چک‌لیست پس از ایجاد اسناد همگام شدند.

## 2026-12-16 — ممیزی اولین دیتاست: 10SP1
- Task scope: آغاز P1-04 و ممیزی پایلوت اولین پوشه دیتاست.
- بررسی منبع اصلی Pho & Lapidus (1973) و تطبیق جدول عددی با PinchCo Case 17, Table 17.1.
- افزودن رونویسی 11 رکورد (5 hot، 5 cold، 1 cooling utility)، گزارش QA، ممیزی موازنه انرژی و اسکریپت کنترل بازتولیدپذیر.
- duty hot = 8028.36 kW؛ duty cold process = 6149.40 kW؛ cooling utility = 1878.96 kW؛ residual = 0.00 kW.
- mCpها مشتق‌شده از Q/|ΔT| هستند؛ به‌عنوان داده مستقل یا اندازه‌گیری‌شده ثبت نشده‌اند.
- ایجاد `research-management/MASTER-DATASET-REGISTER.csv` با یک رکورد آغازین؛ P1-04 هنوز کامل نیست.
- disposition: مناسب unit/regression tests برای Pinch/HEN؛ نامناسب برای historian validation یا fouling time-series.
- موارد باز: اجرای CI، بازبینی مستقل، licence review و reproduction of published HEN result.
- فایل‌ها: `datasets/10SP1/README.md`, `10sp1-source-transcription.csv`, `energy-balance-audit.csv`, `QA-REPORT.md`, `validate_10sp1.py`, `research-management/MASTER-DATASET-REGISTER.csv`.
- آخرین commit زنجیره این ممیزی در لحظه ثبت: پس از ایجاد/اصلاح فایل‌ها در GitHub؛ شناسه نهایی پس از بازبینی tree ثبت خواهد شد.

## قالب ثبت تغییر
### YYYY-MM-DD — عنوان تغییر
- Task IDs:
- تغییرات:
- فایل‌های اضافه/اصلاح‌شده:
- شواهد:
- نتایج QA:
- وضعیت قبل/بعد:
- Commit:
- موارد باز:

## 2026-12-16 — بستن کامل پرونده دیتاست 10SP1
- Task scope: 10SP1 dataset-specific closure; بدون تغییر وضعیت Gate 1 در سطح کل مخزن.
- تطبیق دیداری دوم‌مرحله‌ای جدول 17.1 با PDF صفحه 1: هر 44 سلول عددی و 11 ردیف exact match؛ بازبین انسانی دوم اخذ نشده و این موضوع صریحاً ثبت شد.
- افزودن `reference-case1-exchangers.csv` از 8 exchanger process و 2 cooling exchanger شکل 17.4.
- بازسازی duty تمام جریان‌های گرم و سرد؛ residual هر stream و کل شبکه صفر.
- محاسبه مجدد area و annual cost: 242.25 m² در برابر 242.24 m² چاپی؛ سرمایه 9,269.50، انرژی 34,046.76 و جمع 43,316.25 EUR/y؛ هر اختلاف نسبت به اعداد چاپی کمتر از 1 EUR/y.
- گسترش `validate_10sp1.py` و افزودن CI اختصاصی `.github/workflows/validate-10sp1.yml` با trigger تغییرات پوشه 10SP1 و اجرای دستی؛ اجرای موفق run ID `49671330332` روی commit `79286d8c1ef2dceff76a15e665a9975c4c78d150`؛ artifact ID `16940178484`.
- به‌روزرسانی GitHub Actions به نسخه‌های جاری Node 24 سازگار در تاریخ بررسی.
- افزودن `SOURCE-RECHECK.md`, `BENCHMARK-REPRODUCTION.md`, `REUSE-AND-LICENCE-REVIEW.md` و ثبت تصمیم source PDF non-mirroring.
- به‌روزرسانی README، QA report، master dataset register، evidence register، decision log، checklist و current status.
- وضعیت نهایی دیتاست: CLOSED FOR HEN BENCHMARK / REGRESSION USE؛ not for industrial historian or fouling validation.
- محدودیت‌های باقی‌مانده: human second-person review، عدم mirror به‌دلیل نبود مجوز روشن، عدم بازاجرای solver/اثبات optimality. این موارد مانع عبور به دیتاست بعدی نیستند و به‌عنوان limitation ثبت شده‌اند.

## 2026-12-16 — ممیزی دیتاست دوم: Aramco-Yanbu-VDU-B1001-2022
- تعیین ترتیب الفبایی پوشه‌ها در snapshot شاخه main؛ مورد دوم پس از 10SP1 برابر Aramco-Yanbu-VDU-B1001-2022 است.
- بررسی دو مقاله مکمل Farooq و Almutairi در OGJ (2022-01-03 و 2022-02-07)؛ یک VDU/یک مطالعه، نه دو دیتاست مستقل.
- تکمیل 23 aggregate metrics؛ افزودن 6 unit-context rows و 43 narrative temperature observations به‌صورت source-reported.
- ثبت کنترل‌های داخلی: base heating split 35.8 + 21.5 = 57.3 Gcal/h؛ سهم‌ها 62.478%/37.522%؛ utility target deltaها هرکدام 2.03 Gcal/h؛ MP + LP steam heat = 4.6 Gcal/h.
- افزودن SOURCE-REVIEW.md، QA-REPORT.md، REUSE-AND-LICENCE-REVIEW.md، DATA-AVAILABILITY.txt به‌روزشده و validator `validate_aramco_yanbu.py`.
- افزودن CI اختصاصی `.github/workflows/validate-aramco-yanbu.yml`; run `49673709574` موفق روی commit `daaff2c8d21fc0dd4a3c000047e5aa2bb0670242`؛ artifact `16941403500`.
- آماده‌سازی request draft شماره 08 برای Table 1/stream data؛ وضعیت DRAFT / NOT SENT.
- ثبت disposition: CLOSED_FOR_AGGREGATE_CASE_STUDY_USE؛ Table 1 و historian در دسترس نیستند، بنابراین stream-level Pinch/HEN reproduction مسدود است.
- به‌روزرسانی MASTER-DATASET-REGISTER، EVIDENCE-REGISTER، DATA-REQUEST-REGISTER، DECISION-LOG، MASTER-CHECKLIST و CURRENT-STATUS.
