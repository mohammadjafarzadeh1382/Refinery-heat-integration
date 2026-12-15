# دفتر ثبت تصمیم‌های پژوهشی

تصمیم جدید، تصمیم قبلی را حذف نمی‌کند؛ در صورت تغییر، رکورد قبلی با وضعیت SUPERSEDED باقی می‌ماند.

## DEC-001 — محور اصلی مقاله
- تاریخ: 2026-12-16
- تصمیم: بهینه‌سازی انرژی HEN پالایشگاه با لحاظ Fouling، Data Reconciliation و Uncertainty.
- دلیل: انسجام بین مطالعات HEN، داده‌های رسوب‌گذاری و کنترل کیفیت داده.
- اثر: دیتاست‌های نامرتبط با پرسش پژوهش اولویت پایین یا خارج از scope خواهند داشت.
- وضعیت: ACTIVE

## DEC-002 — عنوان مقاله موقت
- تصمیم: *An Integrated Data-Reconciled and Fouling-Aware Framework for Energy Optimization of Refinery Heat Exchanger Networks*
- قید: عنوان تا اثبات پیاده‌سازی اجزای روش موقت است.
- وضعیت: ACTIVE / PROVISIONAL

## DEC-003 — تفکیک کلاس‌های داده
- تصمیم: measured, source-reported, transcribed, derived, estimated, simulated, synthetic و aggregate جداگانه برچسب بخورند.
- دلیل: جلوگیری از ادعای نادرست درباره داده خام یا اعتبارسنجی مستقل.
- وضعیت: ACTIVE

## DEC-004 — عدم ادعای اعتبارسنجی صنعتی بدون Historian
- تصمیم: داده benchmark یا جدول منتشرشده به‌تنهایی independent industrial validation نیست.
- وضعیت: ACTIVE

## DEC-005 — ممیزی 180 ردیف
- تصمیم: گزارش بازاجرای 180 ردیف، arithmetic/provenance screening است؛ نه بازاستخراج خط‌به‌خط کل منابع و نه اعتبارسنجی صنعتی.
- وضعیت: ACTIVE

## DEC-006 — قرنطینه Case 23 C10
- تصمیم: مقدار C10 با اختلاف گزارش‌شده حدود 13.0444% تا توضیح معتبر منبع در نتایج تأییدشده استفاده نشود.
- وضعیت: ACTIVE

## DEC-007 — دیتاست‌های فرعی
- تصمیم: داده آزمایشگاهی، synthetic یا غیرمرتبط با پرسش پژوهش به‌عنوان شاهد صنعتی اصلی استفاده نشود.
- وضعیت: ACTIVE

## قالب ثبت تصمیم جدید
### DEC-XXX — عنوان
- تاریخ:
- مسئله/گزینه‌ها:
- تصمیم:
- شواهد:
- دلیل علمی/عملی:
- اثر بر وظایف/داده/مقاله:
- ریسک و محدودیت:
- وضعیت: ACTIVE / SUPERSEDED / REJECTED

## DEC-008 — 10SP1 benchmark disposition and source handling
- تاریخ: 2026-12-16
- تصمیم: دیتاست 10SP1 برای آزمون‌های قطعی Pinch/HEN و regression پذیرفته و بسته شد؛ به‌عنوان داده صنعتی، Historian یا fouling time series استفاده نشود.
- شواهد: جدول 17.1 صفحه 1 و Figure 17.4 صفحه 5 از PinchCo Case 17؛ فایل‌های SOURCE-RECHECK.md و BENCHMARK-REPRODUCTION.md و CI اختصاصی.
- دلیل: تطبیق 44 سلول عددی جدول، بازسازی duty تک‌تک جریان‌ها در شبکه منتشرشده و بازتولید مساحت/هزینه در دقت اعداد چاپی.
- محدودیت: mCp مشتق‌شده است؛ PDF منبع mirror نشده؛ بازبینی انسانی نفر دوم انجام نشده؛ الگوریتم سنتز/اثبات optimality مستقلاً بازاجرا نشده است.
- اثر: پرونده دیتاست برای شروع ممیزی مورد بعدی بسته است؛ محدودیت‌ها باید هنگام استفاده علمی حفظ شوند.
- وضعیت: ACTIVE

## DEC-009 — Aramco Yanbu B-1001 aggregate-only disposition
- تاریخ: 2026-12-16
- تصمیم: پرونده به‌عنوان منبع صنعتی aggregate/narrative برای case-study و مقایسه targetها پذیرفته شود؛ به‌عنوان stream-level HEN benchmark یا historian validation پذیرفته نشود.
- شواهد: دو مقاله مکمل Farooq و Almutairi در OGJ (2022-01-03 و 2022-02-07)، 23 aggregate metrics، 6 unit-context rows و 43 narrative temperature observations؛ گزارش QA و CI اختصاصی.
- دلیل: article-based public evidence permits internal arithmetic and temperature-direction checks, but Table 1 image is not readable at reliable quality and row-level historian data are absent.
- محدودیت: no complete stream IDs/duties/flow/Cp; no independent raw energy-balance validation; publisher redistribution licence not established; author request remains unsent draft.
- اثر: dataset review closes for aggregate case-study use. Reproducible Pinch curves, stream-level targeting and full HEN optimization remain blocked until an authorized readable Table 1/source extract is obtained.
- وضعیت: ACTIVE

## DEC-010 — Azzawiya CDU exergy case disposition and source-residual handling
- تاریخ: 2026-12-16
- تصمیم: دیتاست Azzawiya CDU exergy 2026 برای industrial HEN/exergy case-study comparison و method-level reproduction پذیرفته شود؛ به‌عنوان raw Historian یا fouling time series پذیرفته نشود.
- شواهد: Mahadzir & Maghtuf (2026), DOI 10.61762/pajevol10iss2art002؛ شش exchanger interval؛ Table 4/5؛ validator و CI run 49675070984.
- روش: per-match Q با crude mCp×ΔT؛ hot-side CP با Q/ΔT_hot؛ physical exergy change با فرمول constant-mCp و T0=298.15 K؛ مقایسه با Table 4 و ممیزی جمع componentهای Table 5.
- نتایج: duty derived total 44.82192 MW در برابر 44.823 MW source؛ maximum absolute per-exchanger exergy residual 0.001697 MW (E-2)؛ Table 4 row sums exact؛ Table 5 total-system residual در Base/S1 برابر 0.026/0.033 MW و در S2 صفر.
- محدودیت: mCp crude از steady-state balance back-calculated؛ hot CP و Qهای match-level مشتق‌شده‌اند؛ no raw historian, area, U, DP, fouling or cleaning series؛ PDF binary در این pass mirror نشده؛ PDF page-image visual re-transcription انجام نشده.
- رابطه منابع: احتمال همپوشانی سایت با Zawiya CDU 2022 وجود دارد اما same asset/campaign تأیید نشده؛ دو پرونده merge یا دو site مستقل محسوب نشوند تا crosswalk.
- اثر: پرونده برای case-study بسته است؛ دو residual منبع حل‌نشده حفظ می‌شوند؛ request source clarification در وضعیت draft/not sent می‌ماند.
- وضعیت: ACTIVE
