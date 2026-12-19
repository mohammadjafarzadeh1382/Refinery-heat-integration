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

## 2026-12-16 — ممیزی دیتاست سوم: Azzawiya-refinery-CDU-exergy-2026
- انتخاب مورد سوم با ترتیب الفبایی پس از 10SP1 و Aramco Yanbu.
- بررسی منبع Mahadzir & Maghtuf (2026), PAJE 10(2), DOI 10.61762/pajevol10iss2art002؛ مجوز CC BY 4.0 طبق سیاست رسمی PAJE ثبت شد.
- شش match exchanger و case-basis از نتایج سناریو جدا شدند؛ مقادیر سناریو دیگر دمای base-case 223°C را به‌عنوان مقدار ثابت S2 حمل نمی‌کنند.
- Q شش match از crude CP×ΔT بازحساب شد؛ 44.82192 MW در برابر 44.823 MW source (0.00108 MW / 0.00241%).
- hot-side CPها از Q/ΔT_hot مشتق شدند؛ E-3/E-4 source values separately retained.
- رابطه physical exergy ثابت-mCp با T0=298.15K برای شش مبدل پیاده‌سازی شد؛ کل محاسبات 5.152968MW در برابر Table4=5.154MW. E-2 discrepancy -0.001697MW ثبت شد.
- جمع Table4 با Table5 HEN destruction در Base/S1/S2 دقیق است. Table5 total system destruction در Base و S1 با HEN+heater components به‌ترتیب 0.026 و 0.033MW اختلاف دارد؛ هیچ مقدار source اصلاح نشد.
- ایجاد case-basis.csv، exergy-destruction-recalculation.csv، scenario-total-exergy-consistency.csv و scenario-comparison-audit.csv.
- افزودن SOURCE-REVIEW.md، RELATED-CASE-CROSSWALK.md، QA-REPORT.md، DATA-AVAILABILITY.txt، REUSE-AND-LICENCE-REVIEW.md و LICENSE-AND-ATTRIBUTION.txt.
- افزودن validator `validate_azzawiya_exergy.py` و CI `.github/workflows/validate-azzawiya-exergy.yml`; run `49675694865` SUCCESS؛ tested commit `564c839257f184d5a18abab0745d402583e0251b`؛ artifact `16944295645`.
- سخت‌سازی CI نهایی: validator علاوه بر محاسبه مجدد، همه مقادیر مرجع Table 4 و Table 5، هفت ردیف مقایسه سناریو و فایل خروجی exergy recalculation را با محاسبات deterministic تطبیق می‌دهد؛ لاگ صریحاً residualهای حل‌نشده منبع را حفظ می‌کند.
- request draft 09 برای full precision/source clarification آماده شد؛ NOT SENT.
- ثبت anti-duplication crosswalk با Zawiya CDU 2022 و Zawia catalytic reforming 2026.
- همگام‌سازی MASTER-DATASET-REGISTER، EVIDENCE-REGISTER، DECISION-LOG، MASTER-CHECKLIST، DATA-REQUEST-REGISTER، DATA-SOURCES، acquisition tracker، master QA log و CURRENT-STATUS.
- disposition: CLOSED FOR INDUSTRIAL HEN/EXERGY CASE-STUDY WITH DISCLOSED SOURCE RESIDUALS؛ not raw Historian/fouling data.


## 2026-12-16 — ممیزی دیتاست چهارم: Canadian-FCC-refinery-2012
- بررسی تصویری PDF رسمی Natural Resources Canada / CanmetENERGY، گزارش *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit* (2012).
- Table 1: 15 ردیف equipment services با حفظ E1A/E1B به‌عنوان correction اختلاط خوراک؛ Table 2 پنج utility segments؛ Table 3 چهار DeltaTmin class؛ Table 4 target summary و Table 5 پانزده ردیف cross-pinch.
- افزودن selected retrofit outcomes: Project 1=5.64MW/CAD934k/y، Project 2=.91MW/CAD143k/y، total=6.55MW/CAD1.077m/y.
- بازحساب duty مجموع: furnace20.34/20.3؛ steam18.43/18.4؛ air19.99/20.0؛ cooling water27.52/27.5؛ total cold65.94/65.9 MW.
- بازحساب Table 5: process9.20؛ steam9.22 در برابر9.2؛ air21.36 در برابر21.3 MW. اختلاف scope cooling water=0.1MW و residualهای savings ثبت شدند.
- ثبت اختلاف‌های source E11 نام مبدل، E6 cooling side و Project2 E1/E2، بدون overwrite literalهای چاپ‌شده.
- افزودن SOURCE-REVIEW، QA-REPORT، DATA-DERIVATION، DATA-AVAILABILITY، reuse/licence review، attribution و validation CSVها.
- افزودن validator validate_canadian_fcc.py و workflow validate-canadian-fcc.yml با path triggers و log artifact.
- افزودن request 11 برای clarification حقوقی؛ DRAFT / NOT SENT.
- همگام‌سازی master dataset register، evidence, decision, checklist, current status, request register، DATA-SOURCES، acquisition tracker و master QA log.
- disposition: CLOSED_FOR_PUBLISHED_FCC_CASE_STUDY_AND_CROSS_PINCH_REFERENCE; NOT_RAW_HISTORIAN; NOT_FULL_INDEPENDENT_PINCH_REPRODUCTION.


### تکمیل CI دیتاست Canadian FCC
- GitHub Actions run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183 با نتیجه SUCCESS.
- Commit آزموده‌شده 1524373066f5e9de0e7d451c43875927dc08292f؛ artifact گزارش 16944232382.
- پس از شکست‌های اولیه CI، خطای رونویسی E11 در Table 1 با PDF رسمی تطبیق و اصلاح شد؛ نرخ marginal cost مربوط به Furnace نیز از Table 2 بازیابی شد.
- CI نهایی تمام کنترل‌های قطعی را گذراند و residualهای Table 4، Table 5، savings و تعارض‌های label را به شکل REVIEW حفظ کرد.


## 2026-12-16 — ممیزی metadata دیتاست پنجم: continuous-distillation-miniplant-2025
- بازبینی Zenodo v1 (2025) و مقاله Scientific Data (2026)، DOI و CC BY 4.0.
- ثبت سه سناریوی آزمایشگاهی water، n-butanol/water و reactive OME، شبکه 30 ثانیه‌ای و anomaly metadata.
- ایجاد source-metadata.csv، scenario-scope.csv، variable-provenance.csv، anomaly-label-schema.csv و archive-manifest.json.
- مستندسازی F-series Coriolis measurements در برابر M103/M203 derived bottoms flows، reboiler DP proxy، controller setpoints و actuator states.
- ثبت محدودیت علمی: این مجموعه refinery/HEN نیست؛ نویسندگان صریحاً fouling و سایر slow degradation را خارج از پوشش اعلام کرده‌اند.
- ثبت اختلاف duration: Zenodo 630h و 28 experiment؛ متن مقاله 2026 حدود580h؛ همچنین ZIP listing=3.6MB در برابر data-volume statistics snapshots=2.5GB و 263.7MB.
- تلاش دریافت ZIP از endpoint رسمی با DNS failure مواجه شد؛ هیچ binary دریافت یا در GitHub commit نشد؛ MD5/ZIP integrity، extraction و row-level QA مسدود.
- افزودن SOURCE-REVIEW، QA-REPORT، DATA-AVAILABILITY، DATA-DERIVATION، scientific exclusions، licence review، archive manifest، validator و CI metadata-only.
- disposition: METADATA_REVIEWED; BINARY_NOT_ACQUIRED; ROW_LEVEL_QA_BLOCKED.


### اجرای CI metadata-only برای دیتاست پنجم
- Run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797 با نتیجه SUCCESS؛ commit آزموده‌شده 83862c027e7da722017f6eade10f53fd0009c38c؛ artifact https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797/artifacts/16945411359.
- خروجی: source metadata، signal provenance، anomaly-label schema و discrepancy register PASS.
- خروجی هم‌زمان: archive NOT_ACQUIRED؛ checksum، ZIP integrity، extraction و row-level QA صریحاً BLOCKED.
- هیچ وضعیت DONE برای دیتاست ثبت نشد.


## 2026-12-16 — ممیزی و تثبیت دیتاست ششم: Crude-preheat-train-6H1C-literature-case
- تطبیق مقاله Osman & Mirghani (2022) با منبع Panjeshahi & Tahouni (2008)؛ ثبت استفاده همان case در Ibrahim (2013) و منابع عمیق‌تر 1992/1990 به‌عنوان lineage leads.
- اصلاح طبقه‌بندی: literature-reused example، نه پالایشگاه مستقل جدید و نه raw Historian.
- تفکیک process exchanger outlet temperatures از post-cooler outlet temperatures در streams.csv.
- بازحساب CP×DeltaT، crude segment cumulative endpoints و crude heat balance؛ اختلاف −2kW و residualهای کوچک ثبت شدند.
- ایجاد 2008 stream operating basis و numeric source-lineage crosswalk؛ BPA shell-side h اختلاف +59.6 W/m²K با 2008 حفظ شد.
- بایگانی 11 utility paths، پنج combined options، 80 process HRAT rows و 80 utility HRAT rows.
- بازحساب و ثبت discrepancies: A4 +4kW در HRAT10/12/14؛ A5 −100kW در Option5 HRAT12؛ A6 −2kW در Option1 HRAT2؛ negative cooler duties options2/4 HRAT<10°C.
- approximate graph-read economics جدا از مقادیر صریح متن علامت‌گذاری شد؛ utility price time-basis ambiguity ثبت شد.
- افزودن SOURCE-REVIEW، QA-REPORT، DATA-DERIVATION، DATA-AVAILABILITY، licence/attribution review، validator و CI.
- GitHub Actions run 49879451515 SUCCESS؛ tested commit 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd؛ artifact 17037643252.
- disposition: CLOSED_FOR_LITERATURE_CASE_REPRODUCTION; NOT_INDEPENDENT_REFINERY; NOT_RAW_HISTORIAN.


## 2026-12-17 — ممیزی شِمای Component 1 از دیتاست هفتم EPA-2011-Refinery-ICR
- تکمیل archive integrity rerun برای 15 فایل اصلی عمومی EPA؛ run 49959101862 SUCCESS.
- افزودن برنامه Java/Jackcess برای بازکردن ACCDB در حالت read-only؛ هیچ مقدار رکوردی export یا sample نشد.
- inventory پایگاه Component 1: 209 جدول، 1,010 تعریف فیلد، 8 نوع داده و 0 خطای inventory؛ SHA-256 با manifest منطبق.
- شناسایی متغیرهای زمینه‌ای process throughput، steam demand، process heater heat-input/air-preheat، boiler/steam generation، cooling-water flow و facility fuel consumption.
- نتیجه علمی: داده برای facility/unit/energy-context مفید است؛ جدول روشن hot/cold stream، exchanger-level HEN و timestamped historian در schema شناسایی نشد.
- ایجاد `component1-schema/generated/` و `SCIENTIFIC-SUITABILITY-REVIEW.md`.
- CI schema run 49959125872 SUCCESS؛ خروجی inventory با commit 3b2e0c6318211740244cf587f2924b12340de0d8 ثبت شد.
- به‌روزرسانی QA-REPORT، COMPONENT-REGISTER، README، MASTER-DATASET-REGISTER، MASTER-CHECKLIST و CURRENT-STATUS.
- موارد باز: Component 3 full workbook / full non-CBI transcription، Component 4 spreadsheets، دو Component 2 Access database بزرگ، screening اسناد facility submissions؛ no CBI; no raw historian.


## 2026-12-17 — ممیزی و تثبیت دیتاست هشتم: EU28 Industrial Process and Waste Heat
- alias پوشه `EU28-Industrial-Waste-Heat/` با canonical folder `EU28-industrial-waste-heat-2020/` crosswalk شد؛ فقط یک منبع در رجیستر ثبت شد.
- منبع Mendeley Data Version 1 (2020)، DOI 10.17632/gyxjmvzbx8.1 و licence CC BY 4.0 بررسی شد.
- workbook اصلی 83,341 بایتی با SHA-256 ثابت حفظ شد؛ دو worksheet به raw cell-grid export شدند.
- 213 ردیف و 62 گروه process/product؛ refinery subset = 34 ردیف / 9 گروه.
- تمام-temperature و 15–200°C totals مستقل بازحساب شدند؛ پنج summary/cached-formula checks PASS؛ missingها و temperature ranges به‌صورت source text حفظ شدند.
- refinery/chemical subset به‌درستی به distillation reboiler/condenser aggregates طبقه‌بندی شد؛ داده generic/anonymized و EU28-scaled با تولید عمدتاً 2016 است، نه plant-specific stream data.
- CI run 49937681171 SUCCESS؛ source CSVs, workbook inspection, validation summary و QA report از قبل در canonical folder commit شده‌اند.
- alias README اصلاح و master dataset register به‌روزرسانی شد؛ هیچ دیتاست دومی برای alias ساخته نشد.
- disposition: CLOSED_FOR_SECTOR_LEVEL_WASTE_HEAT_AND_HEAT_PUMP_SCREENING; NOT_PLANT_LEVEL_HEN; NOT_RAW_HISTORIAN.


## 2026-12-17 — ممیزی و تثبیت دیتاست نهم: IndustryHeat-EU v1.2.0
- تأیید Zenodo record 22728673، نسخه 1.2.0، DOI نسخه و concept DOI؛ ثبت mismatch شناسه داخلی v1.0.0 در citation metadata اصلی.
- آرشیو 79,524 بایتی با MD5/SHA-256 و 62 عضو کنترل و حفظ شد.
- inventory: 56 CSV، 28 جغرافیا برای هر نوع انرژی، 7 دسته × 12 subsector، 392 category rows، 4,704 numeric values و 313 process mappings.
- بازحساب EU27 final energy = 2,222.588337 TWh و useful energy = 1,266.026254 TWh؛ Chemicals final/useful = 513.096678 / 299.707184 TWh.
- اصلاح دامنه Chemicals نسخه 1.2.0 و حذف Feedstock از useful/final output ثبت شد.
- محدودیت علمی ثبت شد: EU27 macro energy context؛ هیچ subsector مستقل refinery؛ chemicals proxy نیست؛ 100–400°C به 200°C قابل تفکیک نیست؛ HEN / stream / historian / fouling absent.
- CI run 49938852294 SUCCESS؛ archive manifest, extracted files, quality summary و corrected v1.2.0 citation ثبت شدند.
- افزودن canonical row به master register، checklist و dataset index؛ عدم ادغام با EU28-2020 یا refinery stream datasets.
- disposition: CLOSED_FOR_EU27_MACRO_ENERGY_CONTEXT; NOT_REFINERY; NOT_STREAM_HEN; NOT_RAW_HISTORIAN.


## 2026-12-17 — ممیزی و تثبیت دیتاست دهم: Kaduna Refinery VDU Pinch Case
- تأیید منبع ناشر IOSR و بازبینی PDF اصلی، Table 1 و نتایج شکل‌های CC/GCC و TAC.
- هشت جریان PFD-derived (چهار hot / چهار cold) و جداول original/shifted temperatures و CP/ΔH تطبیق شدند.
- validator مستقل: maximum row-level CP×|ΔT| discrepancy = 0.334129%; conversions and signed-duty conventions passed.
- hot/cold stream duty sums = 77.62 / 100.82 million kJ/h, matching the TDE column of Table 3.
- ابزار دوم برای shifted-temperature heat-cascade at ΔTmin=10°C/25°C اضافه شد؛ residualهای نسبت به PDM targets چاپی (0.10–0.49%) شفاف حفظ شدند؛ sensitivity با Q-normalized CP به‌عنوان مستقل تلقی نشد.
- اختلاف TAC (1.662 vs 1.663 million USD/year) و chronology ناسازگار Received/Accepted در front matter ثبت شد؛ هیچ مقدار منبع بی‌صدا اصلاح نشد.
- نبود historian/uncertainty/composition/exchanger/fouling data و نبود open-data licence صریح ثبت شد.
- README، scientific-suitability review، validator scripts، CI، PDM reconciliation outputs، master register و checklist به‌روزرسانی شدند.
- CI stream QA run 49960478279 SUCCESS؛ CI combined heat-cascade run 49960792411 SUCCESS؛ workflow جدید برای artifact-only output به‌روزرسانی شده و run نهایی در صف اجرا است.
- disposition: CLOSED_FOR_PUBLISHED_PFD_DERIVED_VDU_PINCH_CASE_QA; NOT_RAW_HISTORIAN; NOT_INDEPENDENT_MEASURED_DUTY_VALIDATION; RIGHTS_REVIEW_REQUIRED.


## 2026-12-17 — ممیزی و تثبیت دیتاست یازدهم: Kuwait refinery CDU HEN retrofit
- مقاله Alhajri et al. (2021)، DOI 10.1016/j.csite.2021.101030، CC BY 4.0 تأیید شد.
- Table A3: هشت hot process streams و چهار مرحله یک crude-feed path؛ Table A2: 19 exchanger؛ Appendix A1: 16 نقطه crude TBP؛ Table1 و Tables3/4 نیز استخراج و ثبت شدند.
- دو مقدار مشتق‌شده CP با فرمول مستند |ΔH|/|ΔT| سازگار نبودند: H8 از0.12810 به0.12795 و C1-HEN1 از0.57921 به0.58020 MW/K اصلاح شد؛ source temperatures/enthalpy تغییر نکردند و مقادیر قبلی در audit باقی ماند.
- Table3 cost row sum برابر443,763 USD؛ دو additional-area rounding discrepancy یک مترمربعی ثبت شد.
- Table4 row cost sum برابر1,774,514 USD در برابر total متن1,774,598 USD؛ اختلاف84 USD حفظ شد، تکرار rowهای E5/E7/E8/E9 deduplicate نشد.
- hot-side Table A3 sum=236.23 MW و crude-feed-stage sum=253.67 MW، boundaries متفاوت و not a closed balance.
- README، scientific suitability review، crude TBP CSV، Table3/Table4 CSVs، validator code و QA report ثبت شدند.
- CI run 49961913581 SUCCESS؛ هر دو validator (stream/targets/assay/exchangers و retrofit-area/cost) اجرا شدند و artifact QA تولید شد.
- disposition: CLOSED_FOR_PUBLISHED_CDU_HEN_RETROFIT_CASE_QA; DERIVED_CP_CORRECTED; NOT_RAW_HISTORIAN; NOT_INDEPENDENT_MEASURED_DUTY_VALIDATION.


## 2026-12-17 — ممیزی و تثبیت دیتاست دوازدهم: min-matches-benchmarks
- upstream repo و commit ثابت‌شده 669fd082c747f886c949aacc427f00e80d0c5291 (2019-02-18; signature verified) تطبیق شد.
- inventory: 51 MUC inputs، 54 derived MNM، 18 GAMS و 123 فایل hash؛ 1,537 رکورد MUC.
- 51 crosswalk هم‌نام MUC/MNM معتبر؛ 6 مورد حذف utilityهای بلااستفاده در MNM؛ 1,750 residual-recurrence check و صفر failure؛ صفر ساختار معیوب و صفر critical flag.
- provenance صحیح 48 core cases + سه MUC large-scale snapshot و شش large-scale MNM output ثبت شد؛ large_scale4–6 lineage شناخته‌شده دارند ولی MUC snapshot ندارند.
- 10 review flag شامل HU1 direction در 6sp1، دو extra numeric field در 7sp4، سه MUC snapshot gap و چهار GAMS wall-clock seed script حفظ شدند.
- تناقض README upstream درباره fixed seed در مقابل execseed مبتنی بر gmillisec(jnow) ثبت شد؛ واحدهای MUC نامشخص باقی ماندند.
- عدم اجرای solver صریح شد: GAMS compile، legacy Python/Pyomo، CPLEX و Gurobi در این audit اجرا نشدند.
- scientific suitability review، README/QA addendum، master register، checklist، current status و dataset index به‌روزرسانی شدند.
- CI runs 49953005759 و 49953349492 هر دو SUCCESS.
- disposition: CLOSED_FOR_ALGORITHMIC_MUC_MNM_BENCHMARK_AUDIT; EXCLUDE_FROM_REAL_REFINERY_STREAM_COUNTS; NOT_HISTORIAN; NO_SOLVER_REPRODUCTION_CLAIM.


## 2026-12-17 — ممیزی و تثبیت دیتاست سیزدهم: Nynas refinery distillation case
- پایان‌نامه Chalmers (Gunnarsson & Magnusson, 2011) و Table5 / Figure14 بررسی شدند.
- 22 segment حفظ شد؛ Table5: 15 Hot/7 Cold؛ normalized: 16 hot/6 cold؛ تعارض segment9 با label=Cold اما 110→45°C، Q=−83kW و Figure14 red/hot ثبت شد.
- 9 قطعه HYSYS (5A/B/C,10A/B/C,11A/B/C) ثبت؛ 3 phase-change segment (5B/10B/11B) از sensible mCpΔT screen خارج شدند؛ stream8 source-derived CP از مستقل‌سنجی خارج شد.
- 22/22 ردیف به canonical file متصل شدند؛ count واقعی core-streams-canonical-v1.csv برابر223 رکورد است و README اشتباه190 اصلاح شد.
- 18 eligible rows؛ 9 اختلاف بیش از1% و 3 بیش از5% باقی ماندند؛ به‌عنوان consistency flags، نه measurement errors.
- data-period ambiguity بین روش (5 May–August2010) و uncertainty section (یک summer month / one mode) ثبت شد؛ هیچ time series فرض نشد.
- validator پایتون، read-only CI workflow، scientific suitability review، README، master register، checklist، status و dataset index به‌روزرسانی شدند.
- disposition: CLOSED_FOR_PUBLISHED_AVERAGED_DISTILLATION_CASE_QA; MIXED_MEASURED_SIMULATED_DERIVED_PROVENANCE; NOT_RAW_HISTORIAN; NOT_FOULING_TIMESERIES.

## 2026-12-17 — ممیزی و تثبیت دیتاست چهاردهم: Oilfield Treatment & Stabilization OPSU 2026
- منبع Kaldybayeva et al., Energies 19(3), 685، DOI 10.3390/en19030685؛ تاریخ انتشار 28 Jan 2026 و CC BY تأیید شد؛ طبقه‌بندی به‌عنوان upstream oil-field OPSU و نه refinery ثبت شد.
- Tables 1–5 ثبت شدند: 6 stream، 7 exchanger row در Table2، 5 evolved-network row در Table3، دو شاخص انرژی در Table4 و دو سناریوی اقتصادی Table5.
- Table5 از متن HTML ناشر transcribe شد: NPV=9,458,333 (15%) و 6,814,714 (21%)؛ اختلاف با narrative NPV به‌ترتیب 5,019 و 4,054 USD ثبت شد.
- شش stream از نظر CP/Duty بازحساب شدند؛ stream4 notation “15.373” با CP×|ΔT| به 15,373 kW تفسیر شد ولی اصل متن و نیاز به author workbook حفظ شد.
- 7 area جدول2 با حداکثر خطای 1.6766% (T5) و 5 area جدول3 با خطای کمتر از0.01% بازتولید شدند.
- Table4 factor-of-ten hot utility scale hypothesis، اختلاف 60 USD در تفریق annual costs و target values 4074/4076/4076.1/4081.1 kW ثبت شدند؛ source values تغییر نکردند.
- validator، machine-readable audit، automated QA، scientific suitability review، README، index و master register به‌روزرسانی شدند؛ master register اکنون 14 data records دارد.
- CI runs 50010848189 و 50010813597 هر دو SUCCESS؛ Python recalculation، artifact upload و QA output commit موفق.
- Remaining: درخواست author workbook برای full precision stream/HEN، Table5 NPV/IRR/DPP و تأیید تناقض‌های Table4/stream4.
- disposition: CLOSED_FOR_PUBLISHED_TABLE_AND_ARITHMETIC_QA; OPEN_FOR_AUTHOR_SOURCE_RECONCILIATION; NOT_REFINERY; NOT_RAW_HISTORIAN; NOT_FOULING_TIMESERIES.

## 2026-12-17 — open-data-2022-plus collection acquisition audit
- 6 Zenodo records, 26 raw files, total 47,515,365 bytes; raw folder inventory exactly matches manifest.
- Found downloader status overstated integrity: previous code computed SHA-256 and stored Zenodo checksum but did not compare source checksum. Fixed downloader to compare Zenodo digest and re-download same-size mismatches.
- Added independent manifest validator for unique paths, existence, size, SHA-256, source checksum and truthful status. CI run 50011691100 SUCCESS: 26/26 verified, zero failures, zero acquisition issues.
- License separation: five CC BY 4.0, record 14258572 CC BY-NC 4.0. No collection-wide license assumed.
- Added record 23158813 (IndustryForge) to README; flagged README/data-dictionary version directory and facility-count mismatch.
- Added collection QA report, updated index, current status, checklist and README. Individual scientific audits remain separate; first constituent source 18755474 is the direct fouling dataset.


## 2026-12-17 — Zenodo 18755474 particulate-fouling dataset: first-pass data audit
- Workbook metadata confirms mobile test equipment at Mokrá cement production plant, gas containing abrasive particles, pressure before/after equipment and temperatures at multiple locations; CC BY 4.0.
- Eight raw files / 36 sheets profiled. 50,900 pressure-drop records; 86,454 temperature channel records including missing values (86,383 numeric); 554 sensitivity cells with 27 formulas.
- 14 pressure sessions at 1-second median sampling; 13 temperature sessions at 1-second or 10-second sampling; 0 duplicate and 0 non-monotonic timestamps; 11 temperature rows missing complete timestamp.
- 70 negative pressure readings, two extreme temperature candidates (32,281.5859°C; 510.3583°C), 71 missing numeric temperature cells and two unmapped cells preserved with QA flags.
- Normalized pressure/temperature CSVs, per-session summary, sensitivity cell audit and unmapped-cell file generated; raw workbooks unchanged.
- 18 fixed-version assertions pass in CI run 50014998921. Master dataset register now 15 records / 20 columns.
- Disposition: cement-plant industrial test-rig fouling dataset; useful for experimental fouling-model development; not refinery historian; physical model and domain-transfer validation remain open.


## 2026-12-17 — Zenodo 14258572 variable-capacity heat-pump dataset
- Peer-reviewed article Ortega et al. (2024), Science and Technology for the Built Environment 30(6), 611–625; DOI 10.1080/23744731.2024.2312798; Zenodo license CC BY-NC 4.0.
- Workbook profile corrected to actual header row; 2 sheets, B0W35=96 and B0W45=79, total175 rows, matching the article's 175 test conditions. Zenodo description says75; discrepancy recorded.
- Eight refrigerant charge levels per sheet (1.149–1.504 kg); derived within-sheet charge forward-fill added without changing raw data.
- T06 [°C] is '-' in all 175 rows; zero duplicate full rows.
- Per-sheet CSVs and normalized-test-matrix.csv generated; source review and data-quality report added.
- CI run 50016486954 SUCCESS. Master register now 16 data records / 20 columns.
- Remaining: sensor mapping and accuracy table transcription, COP/SCOP reproduction, uncertainty propagation, author clarification for 75-vs-175 and T06.


## 2026-12-17 — Zenodo 6405324 supercritical-CO2 tripartite gas cooler
- Peer-reviewed source paper: Zendehboudi et al. (2021), International Journal of Heat and Mass Transfer 178, 121641; DOI 10.1016/j.ijheatmasstransfer.2021.121641.
- Corrected mixed header/units row and isolated two citation footnotes; workbook contains 302 data rows and 14 named variables.
- HX distribution: HX1 105, HX2 92, HX3 105; operating modes DHW 106, SH 35, DHW+SH 161; pass type one-pass 216 / two-pass 86.
- Zero duplicate full rows. Derived inlet/outlet CO2/water pressure drops and temperature differences generated for all 302 records; all are non-negative.
- Source review, data-quality report, sheet export and derived-delta export committed. CI run 50018044750 SUCCESS.
- Master register now 17 records / 20 columns. Not refinery or fouling data.

## 2026-12-17 — complete repository inventory and Algiers refinery evidence lineage

- Captured a complete, non-truncated Git tree snapshot for source commit 1e02fc5eb1a95487da5a1ea6168130c62412bb06: 1,062 files, 210 directory entries, 511,536,369 bytes (487.84 MiB), including 43 first-level dataset directories.
- Generated file-level inventory, directory inventory, JSON summary and conservative extension-based classification: 885 text, 72 recognized binary, 105 ambiguous .dat files.
- Identified three exact duplicate blob groups (six paths). No file was deleted or merged; semantic path-role review remains open.
- Added a Python inventory consistency validator and path-scoped GitHub Actions workflow.
- Added Algiers refinery source lineage for Harche et al. 2014/2016, Harche & Mouheb 2022, and the two 2025 Kouidri papers. Classified E101 CBA/FED, E102 and E101 CBA 2019 as distinct equipment/time clusters.
- Recorded same 2019 E101 CBA asset and 290-day period across the 2025 papers, but retained uncertainty about exact row-level overlap. Identified different reported mass-flow ranges and an apparent 10^3 reciprocal-U unit-basis issue; no conversion or correction was applied.
- Added two 2026 systematic-review appraisals (43-study and 51-study reviews); their counts are not pooled or treated as unique datasets.
- Added Algiers family to the master dataset register and a data/unit-clarification request draft. Request status remains DRAFT / NOT SENT.
- Raw Algiers historian data were not acquired; no independent industrial validation is claimed.
## 2026-12-17 — first-level dataset-directory documentation coverage

- Scanned all 43 first-level directories under datasets/ at the recorded Git tree snapshot.
- Created a 43-row machine-readable coverage matrix with tracked file/byte counts, data-like file formats, README presence and matching QA/review artifact paths.
- Classified folders by artifact presence only: 21 with at least one QA/review-named file, 18 README-only, and 4 with neither.
- Explicitly documented that containers, aliases and supporting stores are not equivalent to canonical datasets; artifact presence is not scientific completion.
- No source data or existing folder content was modified.

## 2026-12-17 — PINCHCO Case 24 independent source re-extraction and QA

- Transcribed Tables 24.2–24.4 and Figure 24.5; created separate network-results and reduced-grid CSVs.
- Added 23 source-result records, 15 reduced-grid band rows and 13 stream-duty reconciliation rows.
- Verified all 13 process-stream duties using mCp × ΔT (maximum absolute residual 0.05 kW) and overall process/utility balance (−0.02 kW).
- Reproduced Table 24.2 utility cost (2,123.4398), area/investment cost (1,161.9167) and total annual cost (3,285.3565 kUSD/y) within printed rounding.
- Dedicated Case 24 GitHub Actions run 50046880287 completed SUCCESS.
- Updated Case 24 README, dataset index, source/acquisition trackers, master dataset register and evidence register.
- P1-12 source re-extraction closed. P7-02 full independent HEN synthesis remains open; no global-optimality or industrial validation claim.

## 2026-12-19 — public refinery dataset scientific suitability review

- Reviewed primary-source evidence and existing repository QA for EORC/Esfahan (2013, 2015, 2017, 2018 and 2019 publication family), Preem LYR (2013 and 2014), Swedish refinery site-wide study (2020), EPA Refinery ICR, Algiers refinery fouling and synthetic OIL-019/FCCU.
- Added `research-management/PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md` with evidence classes, suitability matrix, source boundaries, existing repository paths and next actions.
- Confirmed EORC's 1,256-day E155AB record is not publicly available as complete timestamped raw rows; 2017 analysis excludes about 9% gross-error measurements and interpolates/reconciles intermittent shell-side measurements.
- Confirmed Preem Part II contains 31 published stream rows (19 ICR 810 + 12 MHC 240), a subset of Part I; full LYR-Data workbook remains unacquired.
- Confirmed Swedish 2020 reports 212 streams and site-level totals but not the complete machine-readable 212-row table; overlap with Preem source rows is unproven.
- EPA ICR is contextual facility/feed/emissions data, not HEN/fouling Historian. Algiers is a secondary narrow industrial fouling case. OIL-019 remains synthetic/test-only.
- No copyrighted publisher PDF was mirrored. Official links, citations, existing source transcriptions and QA records are retained.
- No raw Historian or independent cross-refinery validation is claimed acquired.


## 2026-12-19 — manuscript deadline sprint initiated (target: 1405-10-01 / 2026-12-22)

- Added `research-management/MANUSCRIPT-FAST-TRACK-TO-1405-10-01.md` defining the deliverable, scope freeze, three-day sequence, required manuscript structure, tables/figures and acceptance gates.
- Updated `research-management/CURRENT-STATUS.md` with the live deadline, evidence-based technical status and the narrowed paper scope.
- Core contribution is provisionally framed as a provenance- and consistency-aware evidence-to-decision workflow for published refinery heat-integration cases; novelty remains unconfirmed pending focused literature screening.
- Fouling time-series modelling, full CDU above-pinch MILP solution, cleaning optimization and independent industrial validation are excluded from core claims unless existing evidence passes explicit sufficiency and reproducibility gates.
- Deadline target is a complete, internally auditable manuscript draft by 2026-12-22; journal formatting/submission and external peer review are not implied.
- No manuscript sections, new numerical results or independent validation are claimed completed by this planning commit.


## 2026-12-19 — first evidence-linked manuscript draft created

- Added `research-management/MANUSCRIPT-CLAIM-TO-EVIDENCE-MATRIX-v1.md` mapping proposed claims to exact source, code, output and limitation paths.
- Added `manuscript/MAIN-MANUSCRIPT-DRAFT-v0.1.md` (approximately 3,243 words) with provisional abstract, introduction, methods, results, discussion, limitations, conclusions and working references.
- The draft uses only the seven archived PTA executions from three published refinery case tables and explicitly separates source-table reproduction from independent validation.
- Quantified the Zawia reformer ΔTmin 10→30°C endpoint changes: QHmin +389.242 kW (+9.36%), QCmin +389.242 kW (+10.69%) and maximum heat recovery −389.242 kW (−8.71%).
- Added the Zawiya CDU source-version comparison: 2022 vs 2026 QHmin difference +374.344 kW (+1.60% relative to 2026); QCmin difference −0.014 kW. The 2022 result remains a source-conflict diagnostic.
- Corrected literature reference titles/authors for the 2019 cleaning-schedule uncertainty paper, 2020 closed-loop scheduling-stability paper, 2023 moving-window cleaning paper and 2023 data-driven refinery fouling chapter after DOI/source checks.
- Draft remains WORKING / NOT SUBMISSION-READY. Focused literature screening, source/figure verification, clean reproduction, complete citation audit and independent review remain open.


## 2026-12-19 — modular manuscript assembled into master draft v0.2

- Audited the PR's existing manuscript workspace before continuing; it already contained separate Abstract, Introduction, Methods, Results, Discussion and Conclusions drafts plus seven SVG figure files and a central BibTeX/citation map.
- Consolidated the six modular section drafts into `manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md` (approximately 15,660 words), preserving the existing EXP-12/13/14/15/16/17/18/21 results and the partial CDU lower-pinch HEN allocation.
- Corrected the assembled article's top-level and subsection numbering; resolved the duplicate 5.13 subsection numbering in the Discussion.
- Marked the earlier standalone `MAIN-MANUSCRIPT-DRAFT-v0.1.md` as superseded and updated `manuscript/README.md` and `research-management/CURRENT-STATUS.md` to point to v0.2.
- The assembled draft remains internal and not submission-ready. Outstanding gates include full citation/reference rendering, source-page and figure verification, clean reproduction against the exact final commit, novelty screening, author approval and independent technical review.

## 2026-12-19 — manuscript evidence and figure audit checkpoint

- Verified the assembled master manuscript is present on the active branch at approximately 15,660 words and contains Abstract, Introduction, Methods, Results, Discussion, Conclusions, data/code availability and reference-control sections.
- Confirmed seven SVG figure files are committed. The lineage figure's test-count annotation refers to the original 14-test PTA checkpoint; it is retained as a historical checkpoint rather than relabelled as the later full repository suite.
- Confirmed the central BibTeX library contains 38 records. Record count is not equivalent to full-text review or a finalized reference list.
- Verified the local full-suite report: 73 passed, 1 skipped on synchronized source revision 1a5e374; the skipped test was the optional SCIP toy-backend test because PySCIPOpt was not installed in that environment. This was a manual self-hosted run, not GitHub Actions.
- Separately verified the SCIP toy-network/physical-balance test passed with PySCIPOpt 6.3.0 on commit c4d192f; the full CDU above-pinch run remains NOT_SOLVED at 300 seconds without a primal incumbent.
- Manuscript-only commits did not trigger a new hosted CI run. PR #3 remains Draft, open and unmerged.


## 2026-12-19 — working bibliography rendered into master manuscript

- Rendered the 38-record central BibTeX register into the assembled master draft's working References section.
- Master manuscript v0.2 is now approximately 16,843 words, including the working bibliography.
- The bibliography is not yet final: remove uncited entries, verify all author/title/volume/page/DOI metadata, normalize diacritics and author separators, and apply the selected journal's reference style.
- Updated the manuscript workspace README and live research dashboard to reflect the expanded master draft.

## 2026-12-19 — EXP-21N output committed and manuscript updated

- Downloaded and inspected workflow artifact 17319463024 from run 50508740185; verified the EXP-21N JSON values directly from the artifact.
- Committed the previously artifact-only EXP-21N JSON to `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json`.
- Updated the EXP-21N report: N1 matrix capture and N2 root-LP diagnostic are complete; N3 controlled symmetry/stage sensitivity and N4 any full MILP attempt remain open.
- Added EXP-21N to the experiment register and updated the manuscript Results and Discussion drafts with the 1,830-variable matrix, 2,858/2,873 row counts, 12,132/12,942 nonzeros, 15 cover cuts, 24.000000 lower bound and 84 fractional activation variables.
- Reassembled the master manuscript from the updated modular sections; the current master is approximately 17,016 words and includes EXP-21N without changing its LP-only interpretation.
- Full CDU above-pinch MILP remains NOT_SOLVED; EXP-21N does not prove integer feasibility or infeasibility.

## 2026-12-19 — final manuscript assembly checkpoint for this work session

- Added the verified EXP-21N structural LP JSON to the repository, updated the experiment register, EXP-21N report, claim-to-evidence matrix, Results and Discussion drafts, and reassembled the master manuscript.
- Updated the central bibliography crosswalk audit: 38 BibTeX entries and 38 CSV records; exact key match in both directions. The 38-entry bibliography in the master is still a working list, not a journal-ready final reference list.
- Current assembled master: approximately 16,934 words, with 7 main sections and the working bibliography; it remains an internal draft.
- PR #3 remains Draft/open/unmerged. No code change or new hosted CI run was triggered by the manuscript-only updates.

## 2026-12-19 — follow-up workflow status

- Run 50508740185 completed successfully and its artifact 17319463024 contains the EXP-21N JSON now committed in the repository.
- Follow-up push runs 50519588103 and 50519603606 were both cancelled before checkout; their test and SCIP steps were skipped. They are not CI passes and provide no new execution evidence.
- The source JSON remains supported by the successful 50508740185 artifact and is byte-for-byte the payload archived from that artifact; no new code result is claimed from the cancelled runs.

## 2026-12-19 — citation coverage and figure integrity pass

- Added missing explicit citations for NPTEL and Cornell educational PTA benchmarks, Preem 2013/2014 reports, Swedish 2020 aggregate study, Murcia Mayo 2015 thesis and Hussein et al. 2021 case.
- A preliminary author/year coverage scan now finds a matching in-text citation for all 38 records in the working bibliography; sentence-level source support is still open.
- Rebuilt Figures 1 and 2 with zero-based y-axes using the same five-point ΔTmin output values; this removes the previous truncated-axis presentation.
- Clarified Figure 3's 14-test label as the historical PTA baseline checkpoint; reconciled Figure 4 caption with the actual E103/E104 residual values; added Figure 6/7 descriptions to the figure inventory.
- Corrected historical CI wording in the master manuscript so older runs are not represented as testing the current manuscript revision.
- Master manuscript now approximately 17,011 words including the 38-entry working bibliography; it remains internal-review draft, not submission-ready.

## 2026-12-19 — selected numerical text-to-output audit

- Added `research-management/MANUSCRIPT-NUMERICAL-CROSSCHECK-2026-12-19.md`.
- Compared the master manuscript's selected PTA baseline values, EXP-12 percentile ranges, EXP-13 OAT maxima, EXP-17 pinch/gap values, and EXP-21E/21L/21N statuses against the committed JSON/CSV outputs.
- No discrepancy was found in the selected values at the manuscript's displayed precision. The audit explicitly does not certify every number in the full manuscript and is not an independent second-person review.
- Linked the audit from the master Data and Code Availability section and the manuscript workspace README.

## 2026-12-19 — recent HEN prior-art update

- Added three recent works to the BibTeX and CSV registers: 2023 measurement-aided cleaning scheduling for a 26-exchanger refinery CDU HEN; 2025 real-time refinery HEN leak detection with data on request; and 2023 stream-splitting/mixing-aware super-targeting for an ethylene-oxide process.
- Added citation-map entries, in-text citations, and claim-boundary C-15. The paper explicitly does not claim novelty for fouling monitoring, cleaning scheduling, real-time HEN monitoring or stream-splitting-aware super-targeting.
- Current bibliography and master contain 41 records/references. All 41 have an initial author/year citation-presence match; sentence-level support remains open.
- Assembled master now approximately 17,248 words including working references.

## 2026-12-19 — modular manuscript synchronization and final consistency check

- Synchronized the Introduction and Discussion modular drafts with the three recent prior-art additions.
- Corrected historical CI wording in the Methods and Results modular drafts; removed the stale branch-head claim and synchronized the figure inventory to seven SVGs.
- Updated the Results draft to describe the zero-based Figures 1 and 2 and the verified E103/E104 residuals.
- Reconciled the assembled master, central BibTeX register, CSV register and working reference list at 41 entries each; the initial author/year citation-presence scan matched all 41 records.
- Repaired the master figure inventory line breaks and corrected its bibliography count to 41.
- Final assembled master snapshot for this checkpoint: approximately 17,248 words. PR #3 remains Draft/open/unmerged. These document-only changes did not trigger a new hosted CI run.

## 2026-12-19 — main manuscript compression

- Reduced the assembled main manuscript from approximately 17,248 to 13,209 words (11,852 before references) by moving extended prior-art and case-lineage material into a separate 5,130-word Supplementary Material draft.
- The main Discussion retains the key prior-art boundaries and concise source-lineage summaries with citations; detailed records remain preserved in the supplement.
- Synchronized the modular Discussion draft and updated its claim-control checklist. The supplement and main text are linked from the manuscript workspace README and research dashboard.
- No numerical results were removed or changed in this compression; the selected numerical text-to-output audit remains applicable to the retained Results and HEN discussion claims.

## 2026-12-19 — abstract tightened for journal readiness

- Replaced the 251-word abstract body with a concise **209-word** version that retains the case scope, verification methods, key CDU targets, restricted below-pinch result, above-pinch NOT_SOLVED status and validation boundary.
- Synchronized the modular Abstract draft with the assembled master.
- Main manuscript now approximately **13,209 words** including the 41-entry working bibliography; the body before references is approximately 11,827 words.
- Journal-specific abstract style and overall word limit remain unconfirmed until a target journal is selected.

## 2026-12-19 — editorial structure and terminology pass

- Added numbered captions and scope qualifiers to the three Results tables; verified the master inventory contains all seven figure captions and all relative figure/supplement links resolve in the repository.
- Tightened the abstract to **209 words** and defined MILP and ΔTmin at first use; clarified CP, heat-capacity-flow-rate, and total annualized cost (TAC) terminology, and removed the undefined FCP shorthand from the main text.
- Final structural snapshot: main manuscript **13,209 words** (11,954 before references), 41 references; supplementary lineage review **5,132 words**.
- A preliminary author/year scan matches all 41 bibliography records in the main manuscript. This does not replace sentence-level source verification or full-text review.
- No code or solver implementation was changed in this editorial pass; the manuscript/reference paths are not part of the current PTA workflow triggers, so no new CI run is claimed.

## 2026-12-20 — manuscript synchronization and evidence register

- Added the Xu et al. (2022) Case 1/Case 2 benchmark evidence and the corrected EXP-21D versus EXP-21L candidate-edge scope to the claim-to-evidence matrix.
- Appended a superseding 42-record bibliography/citation audit checkpoint; older 33/38/41 counts are retained as historical snapshots only.
- Updated the live status, manuscript README, assembled manuscript date, abstract date and fast-track plan.
- Marked the existing complete HTML preview as stale because it predates the 20 December benchmark and manuscript revisions.
- Updated PR #3 description to reflect current manuscript size, benchmark/test evidence, limitations and open work. PR remains Draft, open and unmerged.

## 2026-12-20 — seven-figure text and numeric audit

- Checked the embedded SVG text for all seven figures and cross-matched their displayed values with the archived PTA sensitivity, source-version and aligned-composite-curve CSVs.
- Confirmed the Figure 3 evidence-boundary labels and Figure 4 diagnostic-not-measured-error wording; confirmed Figure 5 separate-scale warning.
- No stale FCP shorthand found. Browser/PDF rendering, grayscale, typography and print-size review remain open.

## 2026-12-20 — targeted citation audit

- Added Linnhoff and Hindmarsh (1983) as reference 43 and synchronized BibTeX, CSV, citation map and numbered master references.
- Added adjacent citations for the three primary refinery lineages, published-version lineage examples, standard pinch-design context, REF-X/Lozano observation claims, Rijeka observation/data-access claims, seven-execution case coverage, Shiraz duty difference and primary-source transcription audit.
- Reconciled bibliography to 43 unique keys / 43 CSV records / 43 numbered references; current master word count is 13,631 whitespace-separated tokens including references.
- Exact page/table source-location audit and Supplementary Material semantic citation review remain open.
