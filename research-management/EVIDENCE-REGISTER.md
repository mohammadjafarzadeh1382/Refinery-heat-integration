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
