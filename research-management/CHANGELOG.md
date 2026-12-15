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
