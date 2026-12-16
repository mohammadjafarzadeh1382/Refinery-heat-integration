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


## DEC-011 — Canadian FCC refinery 2012 dataset disposition
- تاریخ: 2026-12-16
- تصمیم: پرونده برای industrial FCC published case-study comparison و cross-pinch reference پذیرفته شود؛ نه raw Historian، fouling time series یا full independent Pinch benchmark.
- شواهد: Natural Resources Canada / CanmetENERGY, *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit* (2012)، Tables 1-5، 15 equipment rows، utility targets، cross-pinch values و retrofit outcomes؛ فایل‌های QA و CI. CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183 با SUCCESS، commit 1524373066f5e9de0e7d451c43875927dc08292f و artifact 16944232382.
- مبنا: source tables are visually reviewed; Table 1 utility aggregates and Table 5 row sums reproducibly recalculated; E1A/E1B correction preserved; source label conflicts and rounding residuals remain transparent.
- نتایج کلیدی: utility sums steam 18.43 vs 18.4 MW; air 19.99 vs20.0; cooling water27.52 vs27.5; Table5 steam9.22 vs9.2 and air21.36 vs21.3; cooling-water target-scope difference 0.1MW; selected retrofit6.55MW/CAD1.077m/y.
- محدودیت: no mCp, flow, Cp, U, area, pressure, composition, fouling, cleaning, ΔP or historian series; the source does not disclose measurement lineage by row.
- حقوق: Crown copyright; no CC BY/OGL asserted; adapted CSV redistribution not assumed cleared; NRCan permission request is DRAFT / NOT SENT.
- اثر: استفاده در case-study و cross-pinch comparison در چارچوب حقوقی احراز‌شده انجام شود؛ full Pinch reproduction و industrial time-series validation مسدود بماند.
- وضعیت: ACTIVE


## DEC-012 — TUM continuous distillation mini-plant dataset disposition
- تاریخ: 2026-12-16
- تصمیم: این منبع فقط به‌عنوان supplementary laboratory process time-series / anomaly-detection pipeline dataset پذیرفته شود؛ نه refinery، نه HEN، نه fouling evidence و نه industrial Historian validation.
- منبع داده: Muraleedharan et al., Zenodo v1 (2025), DOI 10.5281/zenodo.17628963؛ مقاله مرتبط Scientific Data 13, 1369 (2026), DOI 10.1038/s41597-026-08308-7.
- مبنا: سه سناریوی آزمایشگاهی، 28 experiments و 630h در Zenodo؛ مقاله 2026 approx.580h گزارش می‌کند؛ عدم تطبیق نسخه‌ها باز است. Sampling 30s، steady-operation only، per-run clock-time timestamp و per-run anomaly metadata.
- Data provenance: F-series Coriolis flow measurements; M103/M203 derived bottoms flow; reboiler DP is a level proxy; setpoints/actuator states remain distinct from measurements.
- Scientific exclusion: article explicitly excludes fouling and other slow degradation. Do not treat dataset as fouling benchmark or combine with refinery canonical streams.
- Rights: Zenodo CC BY 4.0; the MIT licence in the paper pertains to related software repositories, not the ZIP.
- Acquisition: ZIP (3.6MB; MD5 9d57e894374486e130ff9885cd741f7e) could not be downloaded from this runtime due DNS failure. 2.5GB and 263.7MB record-statistics snapshots vs 3.6MB file listing unresolved. No binary or row-level QA archived.
- اثر: metadata audit completed; binary acquisition, MD5/SHA256, extraction, file inventory and all row-level QA remain required.
- وضعیت: OPEN / BINARY_NOT_ACQUIRED / ROW_LEVEL_QA_BLOCKED.


### تکمیل شواهد اجرایی DEC-012
- Metadata CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797 با وضعیت SUCCESS؛ tested commit 83862c027e7da722017f6eade10f53fd0009c38c؛ artifact https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797/artifacts/16945411359.
- متن log تأیید کرد metadata/provenance/label schema PASS است، اما archive absent است و checksum، extraction و row-level QA را BLOCKED اعلام کرد.
- وضعیت تصمیم همچنان OPEN است و تا دریافت binary هیچ DONE برای dataset ثبت نمی‌شود.


## DEC-013 — Crude preheat train 6H1C literature case disposition
- تاریخ: 2026-12-16
- تصمیم: مورد برای بازتولید ادبیات، آزمون utility-path combination و HRAT regression پذیرفته شود؛ به‌عنوان پالایشگاه مستقل یا raw Historian/fouling dataset شناخته نشود.
- منبع 2022: Osman & Mirghani, *Processes* 10(12), 2541, DOI 10.3390/pr10122541؛ مقاله مورد را از ادبیات پیشین می‌گیرد و به Ibrahim (2013) نیز به‌عنوان بررسی قبلی همان Case اشاره می‌کند.
- منبع lineage اصلی در ارجاع [20]: Panjeshahi & Tahouni (2008), *Energy* 33(6), 942–951, DOI 10.1016/j.energy.2007.09.013؛ CPهای 2022 با flow×Cp از Table2 منبع 2008 برای 7 جریان مطابقت داده شدند. 2008 نیز منابع 1992/1990 را cite می‌کند؛ binaries و licence آن‌ها دریافت نشده‌اند.
- خروجی: 7 base stream/service records؛ 6 process exchangers؛ 1 heater و 5 cooler؛ 11 utility paths؛ 5 path-combinations؛ 80 process و 80 utility appendix rows.
- نتایج پایه: Q process 111,980kW؛ heater 80,418kW؛ coolers 53,536kW؛ utility sum 133,954kW؛ area6,960m²؛ crude total balance residual −2kW (rounding).
- Source caveats: BPA shell h اختلاف +59.6 W/m²K با 2008؛ A4 residual +4kW در HRAT10/12/14؛ A5 Option5 HRAT12 residual −100kW؛ A6 Option1 HRAT2 residual −2kW؛ negative cooler duty in Options2/4 for HRAT<10°C; $/kW cost time basis ambiguous; economic chart read-offs approximate.
- Licence: 2022 article CC BY4.0; 2008 author-copy restricted; thesis rights not reviewed. No source binary mirrored.
- CI: run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515 SUCCESS; commit 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd; artifact 17037643252.
- وضعیت: CLOSED_FOR_LITERATURE_CASE_REPRODUCTION; NOT_INDEPENDENT_REFINERY; NOT_RAW_HISTORIAN.
