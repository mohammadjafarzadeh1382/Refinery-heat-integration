# رجیستر شواهد و محل نگهداری

**هدف:** هر ادعا، داده، کد، آزمایش و گزارش به محل دقیق شواهد متصل شود. مسیرها بر اساس موجودی ثبت‌شده در 2026-12-16 هستند و در Phase 1 دوباره تأیید می‌شوند.

## 1. اسناد مرکزی موجود
| شناسه | موضوع | مسیر |
|---|---|---|
| EV-001 | نقشه داده‌ها | DATA-SOURCES.md |
| EV-002 | پیگیری دریافت داده | DATA-ACQUISITION-TRACKER.md |
| EV-003 | فرهنگ داده | DATA-DICTIONARY.md |
| EV-004 | وضعیت کار و اعتبارسنجی | REMAINING-WORK-AND-VALIDATION-STATUS.md |
| EV-005 | گزارش تجمیعی دریافت داده و QA | datasets/DATA-ACQUISITION-AND-QA-MASTER-LOG-2026-12-16.md |
| EV-006 | جدول canonical | datasets/normalized/core-streams-canonical-v1.csv |
| EV-007 | گزارش بازاجرای ممیزی 180 ردیف | datasets/normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md |
| EV-008 | CSV جزئی ممیزی | datasets/normalized/stream-energy-balance-audit-rerun-2026-12-16.csv |
| EV-009 | خلاصه ممیزی | datasets/normalized/stream-energy-balance-audit-rerun-summary-2026-12-16.csv |
| EV-010 | اسکریپت ممیزی | datasets/normalized/rerun_energy_balance_audit.py |

## 2. منابع داده و مطالعات موردی
| شناسه | مجموعه | مسیر/محل | وضعیت داده |
|---|---|---|---|
| DS-001 | PINCHCO Case 23 Bandar Imam | datasets/PINCHCO-Case-23-Bandar-Imam/ | جدول منتشرشده؛ C10 اختلاف حل‌نشده |
| DS-002 | PINCHCO Case 24 Crude Fractionation | datasets/PINCHCO-Case-24-Crude-Fractionation/ | جدول benchmark منتشرشده، نه historian |
| DS-003 | PINCHCO benchmark cases | datasets/PINCHCO-Benchmarks/ | benchmark و جدول‌های منبع |
| DS-004 | OpenHENS | datasets/OpenHENS-benchmarks/ | benchmark مختلط |
| DS-005 | MUC/MNM/GAMS | datasets/min-matches-benchmarks/ | benchmark و موارد مشتق‌شده/مصنوعی |
| DS-006 | Preem LYR | datasets/Preem-LYR-2013/ و requests/ | workbook کامل دریافت نشده |
| DS-007 | Swedish refinery | datasets/Swedish-refinery-2020/ | aggregate؛ 212 ردیف کامل تأیید نشده |
| DS-008 | Rijeka 2025 fouling | datasets/refinery-fouling-2025/ | آمار/metadata؛ 61,170 مشاهده خام دریافت نشده |
| DS-009 | REF-X fouling | datasets/refinery-preheat-train-2020/ و datasets/refinery-preheat-train-dynamic-model-2022/ | سری 1,240 روز خام دریافت نشده |
| DS-010 | Esfahan/EORC | datasets/industrial-refinery-fouling/EORC-ESFAHAN/ | مسیر نیازمند تأیید مجدد در snapshot |
| DS-011 | Preem/US fouling | datasets/industrial-refinery-fouling/PREEM-US/ | مسیر نیازمند تأیید مجدد در snapshot |
| DS-012 | EPA refinery ICR | datasets/EPA-2011-Refinery-ICR/ | فایل‌های عمومی غیر-CBI؛ نه HEN کامل |
| DS-013 | TUM mini-plant | datasets/continuous-distillation-miniplant-2025/ | آزمایشگاهی؛ نه داده پالایشگاه |

## 3. شواهد مدل و آزمایش
برای هر مدل باید فرمول‌بندی و فرضیات، کد، unit/integration/regression tests، benchmark input/reference output، run configuration/log و گزارش خطا ثبت شود. این بخش در Phase 1 تا 3 تکمیل خواهد شد.

## 4. قالب افزودن رکورد
| Evidence ID | Claim/Question | Source/Input | Exact path/page/table | Transformation/code | Output path | QA/validation | Status | Limitations |
|---|---|---|---|---|---|---|---|---|

## 5. قواعد
- لینک پوشه برای ادعای عددی کافی نیست؛ مسیر فایل و صفحه/جدول منبع لازم است.
- برای فایل بیرونی، DOI/URL و مجوز ثبت شود.
- اگر محل دقیق تأیید نشده، «نیازمند بازبینی مسیر» درج شود.
- مسیرهای نیازمند تأیید تا زمان snapshot قطعی تلقی نمی‌شوند.

## 6. شواهد بسته‌شدن دیتاست 10SP1
| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-011 | جدول منبع و رونویسی 10SP1 | datasets/10SP1/10sp1-source-transcription.csv؛ Declercq, Case 17, Table 17.1, PDF p.1 | 11 رکورد؛ تطبیق 44 سلول عددی |
| EV-012 | بازبینی مجدد منبع | datasets/10SP1/SOURCE-RECHECK.md | تطبیق دوم‌مرحله‌ای دیداری؛ بازبین انسانی دوم اخذ نشده |
| EV-013 | کنترل موازنه حسابی | datasets/10SP1/energy-balance-audit.csv؛ datasets/10SP1/validate_10sp1.py | residual = 0.00 kW؛ کنترل حسابی درون‌منبعی |
| EV-014 | شبکه منتشرشده Case 1 | datasets/10SP1/reference-case1-exchangers.csv؛ Declercq, Figure 17.4, PDF p.5 | 10 واحد؛ بازسازی duty هر stream و هزینه/مساحت |
| EV-015 | گزارش بازتولید شبکه | datasets/10SP1/BENCHMARK-REPRODUCTION.md | area delta 0.01 m²؛ هزینه‌ها با اختلاف کمتر از 1 EUR/y |
| EV-016 | CI بازتولیدپذیر | .github/workflows/validate-10sp1.yml؛ run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49671330332 | موفق؛ لاگ و artifact در اجرای GitHub ثبت شده |
| EV-017 | بررسی حقوق منبع | datasets/10SP1/REUSE-AND-LICENCE-REVIEW.md | PDF mirror نشده؛ محدودیت انتشار عمومی ثبت شده |
| EV-018 | گزارش جامع پذیرش | datasets/10SP1/QA-REPORT.md | پذیرفته برای benchmark HEN؛ غیرقابل استفاده به‌عنوان historian صنعتی |

## 7. شواهد بسته ممیزی Aramco-Yanbu-VDU-B1001-2022
| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-019 | lineage دو مقاله مکمل | datasets/Aramco-Yanbu-VDU-B1001-2022/SOURCE-REVIEW.md؛ OGJ 2022-01-03 و 2022-02-07 | یک سایت/یک مطالعه؛ داده Historian خام در مخزن موجود نیست |
| EV-020 | 23 شاخص تجمیعی | datasets/Aramco-Yanbu-VDU-B1001-2022/processed/aggregate-results.csv | مقادیر baseline، retrofit، بخار و اقتصاد با scope و provenance |
| EV-021 | مشخصات زمینه‌ای واحد | datasets/Aramco-Yanbu-VDU-B1001-2022/processed/unit-context.csv | 6 مقدار گزارش‌شده؛ VDU برابر 40,000 b/d |
| EV-022 | دماهای روایی HEN | datasets/Aramco-Yanbu-VDU-B1001-2022/processed/process-temperature-observations.csv | 43 مشاهده دما؛ فاقد duty/flow/Cp |
| EV-023 | گزارش QA | datasets/Aramco-Yanbu-VDU-B1001-2022/QA-REPORT.md | split گرمایش، utility deltas، MP/LP و جهت دماها کنترل شده |
| EV-024 | validator و CI | datasets/Aramco-Yanbu-VDU-B1001-2022/validate_aramco_yanbu.py؛ .github/workflows/validate-aramco-yanbu.yml؛ run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49673709574 | موفق؛ commit daaff2c8d21fc0dd4a3c000047e5aa2bb0670242؛ artifact 16941403500 |
| EV-025 | missing Table 1 و مسیر درخواست | datasets/Aramco-Yanbu-VDU-B1001-2022/DATA-AVAILABILITY.txt؛ requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md | جدول جریان در تصویر غیرقابل‌خواندن؛ درخواست DRAFT / NOT SENT |

## 8. شواهد بسته ممیزی Azzawiya-CDU-EXERGY-2026
| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-026 | منبع و منشأ صنعتی | datasets/Azzawiya-refinery-CDU-exergy-2026/SOURCE-REVIEW.md؛ Mahadzir & Maghtuf (2026), DOI 10.61762/pajevol10iss2art002 | CDU صنعتی ARC؛ شش مبدل؛ داده steady-state، نه raw historian |
| EV-027 | داده شش match | datasets/Azzawiya-refinery-CDU-exergy-2026/processed/exchanger-streams.csv | شش interval؛ Q از crude CP×ΔT و hot CP مشتق‌شده؛ E-3/E-4 source Q جداگانه |
| EV-028 | نتایج Table 4 و Table 5 | datasets/Azzawiya-refinery-CDU-exergy-2026/processed/exergy-destruction-by-exchanger.csv و processed/scenario-performance.csv | مقادیر source-reported بدون overwrite |
| EV-029 | بازحساب اگزرژی | datasets/Azzawiya-refinery-CDU-exergy-2026/validation/exergy-destruction-recalculation.csv | فرمول physical exergy اجرا شد؛ E-2 residual برابر -0.001697 MW در وضعیت review |
| EV-030 | تراز سناریوها | datasets/Azzawiya-refinery-CDU-exergy-2026/validation/scenario-total-exergy-consistency.csv | مغایرت Table 5 در Base و S1 به‌ترتیب +0.026 و +0.033 MW ثبت شد؛ S2 exact |
| EV-031 | مقایسه سناریو و سهم اگزرژی | datasets/Azzawiya-refinery-CDU-exergy-2026/validation/scenario-comparison-audit.csv | تغییرات S1/S2 و سهم E-1/top-three بازحساب شد |
| EV-032 | CI بازتولیدپذیر | .github/workflows/validate-azzawiya-exergy.yml؛ run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49675694865 | موفق؛ commit 564c839257f184d5a18abab0745d402583e0251b؛ artifact 16944295645 |
| EV-033 | مجوز و انتساب | datasets/Azzawiya-refinery-CDU-exergy-2026/REUSE-AND-LICENCE-REVIEW.md و LICENSE-AND-ATTRIBUTION.txt | CC BY 4.0 طبق سیاست رسمی PAJE؛ انتساب اجباری |
| EV-034 | جلوگیری از دوباره‌شماری | datasets/Azzawiya-refinery-CDU-exergy-2026/RELATED-CASE-CROSSWALK.md | ارتباط احتمالی سایت با Zawiya 2022 مشخص؛ همانی asset/واحد تأیید نشده؛ ادغام ممنوع |
| EV-035 | درخواست شفاف‌سازی منبع | requests/09_AZZAWIYA_CDU_EXERGY_SOURCE_CLARIFICATION.md | پیش‌نویس؛ ارسال نشده |



## 9. شواهد بسته ممیزی Canadian-FCC-REFINERY-2012
| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-036 | منبع اولیه و محدوده مطالعه | datasets/Canadian-FCC-refinery-2012/SOURCE-REVIEW.md؛ گزارش رسمی NRCan/CanmetENERGY (2012) | مطالعه ساده‌شده مبتنی بر واحد FCC موجود؛ نام سایت/اپراتور معلوم نیست |
| EV-037 | 15 ردیف تجهیزات Table 1 | datasets/Canadian-FCC-refinery-2012/processed/exchanger-services.csv | 15 ردیف source-transcribed؛ چهار process/process، یک hot utility و ده process/utility |
| EV-038 | Table 2 و Table 3 | processed/utility-data-summary.csv و processed/deltaTmin-assumptions.csv | پنج سگمنت utility و چهار کلاس DeltaTmin |
| EV-039 | اهداف و cross-pinch | processed/target-summary.csv و processed/cross-pinch-summary.csv | Table 4 اهداف و Table 5 پانزده ردیف contribution |
| EV-040 | retrofit outcomes | processed/retrofit-projects.csv | دو پروژه منتخب و جمع 6.55 MW / CAD 1.077m/y |
| EV-041 | بازبینی duty utility | validation/utility-reconciliation.csv و validation/target-scope-audit.csv | بازحساب و ثبت اختلاف‌های گردکردن و 0.1 MW scope |
| EV-042 | بازبینی cross-pinch و saving | validation/cross-pinch-reconciliation.csv و validation/energy-savings-reproduction.csv | جمع ردیف‌ها و بازتولید اقتصادی؛ residualهای گردکردن محفوظ |
| EV-043 | ناسازگاری‌های نام‌گذاری منبع | validation/source-label-conflicts.csv | E11، E6 و reference پروژه 2 به‌صورت صریح ثبت شدند |
| EV-044 | validator و CI | datasets/Canadian-FCC-refinery-2012/validate_canadian_fcc.py؛ .github/workflows/validate-canadian-fcc.yml؛ https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183 | SUCCESS؛ tested commit 1524373066f5e9de0e7d451c43875927dc08292f؛ artifact 16944232382 |
| EV-045 | حقوق و دسترسی داده | REUSE-AND-LICENCE-REVIEW.md؛ DATA-AVAILABILITY.txt؛ requests/11_NRCan_Canadian_FCC_adapted_data_permission.md | Crown copyright؛ raw historian موجود نیست؛ request حقوقی DRAFT / NOT SENT |


## 10. شواهد ممیزی metadata دیتاست continuous distillation mini-plant
| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-046 | رکورد داده و مجوز | https://zenodo.org/records/17628963؛ datasets/continuous-distillation-miniplant-2025/source-metadata.csv | DOI، v1، 2025-11-17، CC BY 4.0، نام ZIP و MD5 در سطح metadata تأیید شد |
| EV-047 | مقاله peer-reviewed | https://doi.org/10.1038/s41597-026-08308-7؛ SOURCE-REVIEW.md | Scientific Data 13, 1369؛ تاریخ انتشار 2026-10-01؛ مقاله دامنه سناریوها، سنسورها و anomaly labels را توضیح می‌دهد |
| EV-048 | سناریوها و متغیرها | scenario-scope.csv؛ variable-provenance.csv | سه سناریو و تمایز direct vs derived signals مستند شد |
| EV-049 | semantics anomaly labels | anomaly-label-schema.csv | پنج common binary، سه advanced 0–3 و یک natural binary label class ثبت شد |
| EV-050 | محدودیت‌ها و عدم دسترسی binary | SOURCE-VERSION-AND-DISCREPANCY-LOG.md؛ DATA-AVAILABILITY.txt؛ raw/README.md | 630h Zenodo در برابر ~580h article؛ 3.6MB در برابر آمار 2.5GB و 263.7MB در snapshotهای جداگانه؛ binary از محیط فعلی به دلیل DNS دریافت نشد؛ row-level QA انجام نشده |
| EV-051 | validator و CI metadata-only | validate_miniplant.py؛ .github/workflows/validate-continuous-distillation-miniplant.yml؛ https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797 | CI SUCCESS؛ tested commit 83862c027e7da722017f6eade10f53fd0009c38c؛ artifact 16945411359؛ log صریحاً archive را NOT_ACQUIRED / BLOCKED اعلام می‌کند؛ row-level QA انجام نشده |


## 11. شواهد بسته ممیزی Crude preheat train 6H1C literature case
| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-052 | مقاله اصلی و محدوده | Osman & Mirghani (2022), Processes 10(12), 2541, DOI 10.3390/pr10122541؛ SOURCE-REVIEW.md | مثال ادبیات HEN با 6H/1C؛ نه داده‌برداری مستقل جدید |
| EV-053 | lineage 2008/2013 و منابع عمیق‌تر | processed/source-lineage-crosswalk.csv؛ processed/panjeshahi-2008-stream-operating-basis.csv؛ SOURCE-REVIEW.md | CP×flow×Cp crosswalk برای 7 جریان؛ 2013 thesis و منابع 1992/1990 binaries not obtained |
| EV-054 | شبکه پایه و انرژی | processed/streams.csv؛ processed/utilities.csv؛ validation/energy-balance-check.csv | 7 base rows؛ Q process 111,980kW؛ heater80,418kW؛ cooler53,536kW؛ source residual −2kW total |
| EV-055 | دما و مرحله crude heating | processed/crude-feed-heating-segments.csv؛ SOURCE-REVIEW.md | هفت endpoint تجمعی محاسبه‌شده؛ outlet مبدل و cooler از هم تفکیک شدند |
| EV-056 | مسیرها و ترکیبات | processed/utility-paths.csv؛ processed/combined-path-options.csv | 11 مسیر و 5 option؛ Option5 شامل A,F,B,C,D,E است |
| EV-057 | Appendix A1-A5 و A6-A10 | processed/process-exchanger-hrat-results.csv؛ processed/utility-hrat-results.csv | 80 ردیف process و 80 ردیف utility |
| EV-058 | کنترل جمع‌های appendices و source discrepancies | validation/process-hrat-total-reconciliation.csv؛ validation/utility-hrat-total-reconciliation.csv؛ validation/source-discrepancies.csv | اختلاف‌های +4kW، −100kW، −2kW و negative utility options ثبت و نگه داشته شد |
| EV-059 | حقوق و محدوده داده | REUSE-AND-LICENCE-REVIEW.md؛ LICENSE-AND-ATTRIBUTION.txt؛ DATA-AVAILABILITY.txt | 2022 CC BY4.0؛ 2008/2013/1992 restrictions or rights unresolved; no raw Historian |
| EV-060 | validator و CI نهایی | validate_crude_preheat.py؛ .github/workflows/validate-crude-preheat-6h1c.yml؛ https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515 | SUCCESS؛ tested commit 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd؛ artifact 17037643252 |

## 12. شواهد inventory و ممیزی lineage — 2026-12-17

| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-061 | snapshot کامل Git tree | research-management/inventory/REPOSITORY-TREE-SNAPSHOT-2026-12-17.md؛ source commit 1e02fc5eb1a95487da5a1ea6168130c62412bb06 | tree کامل؛ 1,062 فایل، 210 پوشه، 511,536,369 بایت، 43 پوشه سطح اول datasets |
| EV-062 | file-level inventory و duplicate groups | research-management/inventory/REPOSITORY-FILE-INVENTORY-2026-12-17.csv؛ REPOSITORY-DIRECTORY-INVENTORY-2026-12-17.csv؛ REPOSITORY-INVENTORY-SUMMARY-2026-12-17.json | SHA، اندازه، extension، classification و سه گروه exact duplicate ثبت شد؛ هیچ فایلی حذف نشد |
| EV-063 | validator و CI snapshot | scripts/validate_repository_inventory.py؛ .github/workflows/validate-repository-inventory.yml | validator مستقل ایجاد شد؛ وضعیت اجرا پس از push باید از Actions تأیید شود |
| EV-064 | lineage پالایشگاه الجزایر | literature/ALGIERS-REFINERY-FOULING-LINEAGE-AUDIT-2026-12-17.md؛ datasets/industrial-refinery-fouling/ALGIERS-REFINERY/ | پنج انتشار در سه cluster تجهیز/زمان؛ raw historian موجود نیست؛ flow/unit discrepancy باز است |
| EV-065 | مرورهای نظام‌مند اخیر | literature/FRESH-SYSTEMATIC-REVIEW-CROSSWALK-2026-12-17.md | Ichsan et al. 2026: 43 مطالعه؛ Soomro et al. 2026: 51 مطالعه؛ دامنه‌ها متفاوت‌اند و countها جمع نمی‌شوند |
| EV-066 | درخواست داده و clarification | requests/13_ALGIERS_E101_CBA_2019_DATA_AND_UNIT_CLARIFICATION.md؛ research-management/DATA-REQUEST-REGISTER.md | DRAFT / NOT SENT؛ هیچ ایمیل یا درخواست بیرونی ارسال نشد |
## 13. پوشش مستندات پوشه‌های داده — 2026-12-17

| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-067 | ممیزی کامل پوشه‌ها و QA — نسخه نهایی | datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.md؛ datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv | 47 پوشه سطح اول؛ 47 README؛ 62 سند QA در 46 پوشه؛ 16 فایل مستقیم در ریشه datasets/ جدا از 1,090 فایل داخل پوشه‌ها؛ پوشش ساختاری، نه پذیرش علمی |

## 14. شواهد استخراج مستقل و QA بنچمارک PINCHCO Case 24 — 2026-12-17

| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-068 | بازاستخراج Case 24 و QA مستقل جریان/utility | datasets/PINCHCO-Case-24-Crude-Fractionation/validation/PREPROCESSING-AND-BENCHMARK-QA-REPORT.md؛ processed/streams.csv؛ processed/utilities.csv | 13 stream، 11 hot و 2 cold؛ max duty residual 0.05 kW؛ aggregate balance −0.02 kW؛ Table 24.2 cost checks pass |
| EV-069 | نتایج شبکه و reduced-grid | processed/network-results.csv؛ processed/reduced-grid-bands.csv | 23 result records؛ 18 Table 24.3 scenarios؛ 15 rows of Table 24.4; source-reported topology limits documented |
| EV-070 | CI اعتبارسنجی Case 24 | scripts/validate_pinchco_case24.py؛ .github/workflows/validate-pinchco-case24.yml؛ run 50046880287 | SUCCESS؛ validation checks source transcription/accounting; does not re-synthesize HEN |


## 15. ممیزی نهایی رجیستر و بستن موارد مستنداتی — 2026-12-17

| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-071 | ممیزی عمومی EPA و Swedish و تعیین مرز acquisition | literature/EPA-SWEDISH-PRIMARY-SOURCE-AUDIT-CLOSEOUT-2026-12-17.md؛ datasets/EPA-2011-Refinery-ICR/EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md | ممیزی شواهد عمومی موجود بسته شد؛ workbookها، ACCDBها، attachment screening و جدول 212 جریان همچنان دریافت/تکمیل نشده‌اند |
| EV-072 | ممیزی منبع اولیه Preem و REF-X | literature/PREEM-REFX-COMPREHENSIVE-PRIMARY-SOURCE-AUDIT-2026-12-17.md | ممیزی شواهد منتشرشده بسته شد؛ raw historian و crosswalk دقیق ردیف‌ها دریافت نشده‌اند |
| EV-073 | ممیزی Brazil و Petrobras و بازتولید محاسبات | literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md؛ literature/BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv؛ datasets/industrial-refinery-fouling/PETROBRAS-FOULINGTR/source-evidence.csv | ledger پتروبراس 70 ردیف؛ کنترل‌های عددی منتشرشده بازحساب شده؛ raw data و مرز 25/35 HX همچنان باز |
| EV-074 | بستن اداری رجیسترها و اسناد | research-management/REGISTER-AND-DOCUMENTATION-CLOSEOUT-2026-12-17.md | شمارش‌ها و وضعیت P0-05/P0-06/P0-07 تفکیک شد؛ P0-06 و موانع خارجی صریحاً باز باقی ماندند |

## 16. بازاجرای مستقل کنترل‌های ساختاری و QA — 2026-12-17

| شناسه | موضوع | مسیر دقیق / منبع | نتیجه |
|---|---|---|---|
| EV-075 | اصلاح ماتریس پوشه و کنترل پوشش | datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv؛ scripts/validate_dataset_directory_coverage.py | schema ماتریس با validator هماهنگ شد؛ 47/47 پوشه دقیقاً یک‌بار ثبت؛ README، artifact paths و alias کنترل شدند؛ بازاجرای مستقل assertions بدون خطا |
| EV-076 | کنترل رجیستر مرکزی و قرارداد ادغام fouling | research-management/MASTER-DATASET-REGISTER.csv؛ research-management/FOULING-DATASET-INTEGRATION-MATRIX-v1.csv؛ research-management/CANONICAL-DATA-INTEGRATION-CONTRACT-v1.json | 47 رکورد یکتا، 20 ستون، مسیرهای ثبت‌شده موجود؛ 6 خانواده در integration matrix؛ vocabulary و gating با قرارداد سازگار |
| EV-077 | اصلاح provenance در بازاجرای ممیزی 180 ردیف | datasets/normalized/rerun_energy_balance_audit.py؛ datasets/normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md | provenance نوع reported_source_CP_and_enthalpy_change به allowlist محاسبه مستقیم افزوده شد؛ 137 کنترل مستقیم، 42 مشتق‌شده و 1 missing؛ همه 180 خروجی و 19 خلاصه با بازحساب مستقل منطبق |
| EV-078 | کنترل سه لایه انرژی/جریان و aggregate | datasets/normalized/QA-REPORT.md؛ datasets/processed/quality-and-normalization/refinery-stream-energy-balance-audit.csv؛ scripts/validate_refinery_stream_energy_balance_audit.py؛ Suez/Swedish validation CSVs | canonical 223: 130 pass، 2 review، 1 fail، 64 CP غیرمستقل، 23 duty غیرمستقل، 3 phase-change؛ staging 223: 207/10/2/4؛ Suez/Swedish arithmetic checks reproduced |
| EV-079 | بازبینی assertionهای source-evidence ledger | INA-MOL-Rijeka، Japan، Polish CDU، Apio، Brazil Soares، Petrobras، Preem/US، REF-X و TOTAL Normandy source-evidence CSVs و validator scripts | ledger row counts/IDs/source assertions بازبینی شدند؛ نقص unit در PTBR-069 اصلاح شد؛ کنترل‌ها source-level هستند و raw Historian validation نیستند |

**روش اجرا:** کنترل‌های فوق با خواندن مستقیم فایل‌های GitHub و بازاجرای مستقل منطق assertionها روی داده‌های CSV/JSON انجام شد؛ این کار معادل اجرای اسکریپت‌های Python یا موفقیت GitHub Actions نیست. Actions run 50134520351 در attempt دوم نیز بدون step و بدون log قابل دریافت خاتمه یافت؛ وضعیت CI همچنان EXECUTION UNVERIFIED است.
