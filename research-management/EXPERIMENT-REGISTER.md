# رجیستر آزمایش‌ها و اعتبارسنجی

هیچ آزمایشی صرفاً با وجود یک فایل خروجی DONE نیست. ورودی، کد، تنظیمات، معیار، نسخه، خروجی و محدودیت باید ثبت شود.

## برنامه آزمایش‌ها
| ID | آزمایش | هدف | داده/مرجع | خروجی لازم | وضعیت |
|---|---|---|---|---|---|
| EXP-01 | Reproduction Case 24 | بازتولید benchmark پایه | PINCHCO Case 24 | targets, pinch, curves, error, run log | NOT_STARTED |
| EXP-02 | Case 23 reproduction | بازتولید پس از تعیین تکلیف منبع | PINCHCO Case 23 | discrepancy log؛ C10 quarantined تا حل | BLOCKED |
| EXP-03 | OpenHENS benchmark suite | ارزیابی الگوریتم | OpenHENS | نتایج هر case و provenance | NOT_STARTED |
| EXP-04 | ΔTmin sensitivity | اثر حداقل اختلاف دما | کیس منتخب ممیزی‌شده | utilities, pinch, area/cost | NOT_STARTED |
| EXP-05 | Fouling severity scenarios | سنجش افت عملکرد | پارامترهای مستند/سناریویی | U, duty, utility impact | NOT_STARTED |
| EXP-06 | Fouling time-series validation | ارزیابی مدل زمانی | Rijeka/REF-X در صورت دریافت | temporal holdout metrics | BLOCKED |
| EXP-07 | Cleaning strategy comparison | مقایسه سیاست‌ها | مدل و هزینه مستند | TAC, cleaning count, downtime | NOT_STARTED |
| EXP-08 | Uncertainty propagation | انتشار عدم‌قطعیت | توزیع‌های مستند | intervals, variance, robustness | NOT_STARTED |
| EXP-09 | Ablation study | سنجش سهم هر جزء | مدل‌های M0–M5 | comparative metrics | NOT_STARTED |
| EXP-10 | External exchanger/site validation | ارزیابی انتقال‌پذیری | داده مستقل با مجوز | external test metrics | BLOCKED |
| EXP-11 | Exergy/environmental extension | ارزیابی تکمیلی | خواص و عوامل انتشار معتبر | exergy/CO2 analysis | DEFERRED pending core model |

## قالب ثبت اجرای آزمایش
- Experiment ID:
- Run ID:
- Date/time:
- Research question and hypothesis:
- Dataset IDs and exact file versions:
- Data split and leakage controls:
- Code commit:
- Environment/dependencies:
- Solver/model and settings:
- Random seed:
- Metrics and acceptance criteria:
- Output paths:
- Results, including failed runs:
- Deviations and limitations:
- Reviewer/status:
