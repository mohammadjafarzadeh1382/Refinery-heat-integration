# نقشه راه اصلی و کنترل‌شده پژوهش

**نسخه:** 1.0 | **تاریخ مبنا:** 2026-12-16  
**موضوع:** یکپارچه‌سازی حرارتی پالایشگاه، طراحی و بهینه‌سازی HEN با لحاظ Fouling، Data Reconciliation و Uncertainty

## 1. هدف و عنوان کاری
توسعه و ارزیابی چارچوبی قابل بازتولید برای تحلیل و بهینه‌سازی شبکه مبدل‌های حرارتی پالایشگاه با لحاظ کیفیت داده، رسوب‌گذاری، محدودیت‌های عملیاتی و هزینه.

عنوان موقت:
*An Integrated Data-Reconciled and Fouling-Aware Framework for Energy Optimization of Refinery Heat Exchanger Networks*

عنوان تا زمان تثبیت دامنه روش و اثبات نوآوری موقت است؛ حضور یک مفهوم در عنوان به معنی پیاده‌سازی یا اعتبارسنجی آن نیست.

## 2. پرسش‌های پژوهش
- RQ1: کیفیت، منشأ و سازگاری داده‌های حرارتی چگونه ارزیابی می‌شود؟
- RQ2: رسوب‌گذاری چه اثری بر انتقال حرارت، افت فشار و عملکرد مبدل دارد؟
- RQ3: افت عملکرد مبدل‌ها چگونه نیاز گرمایشی/سرمایشی و عملکرد HEN را تغییر می‌دهد؟
- RQ4: طراحی بهینه اولیه در شرایط Fouling تا چه اندازه اقتصادی و عملیاتی می‌ماند؟
- RQ5: کدام سیاست Cleaning از نظر هزینه چرخه عمر مناسب‌تر است؟
- RQ6: عدم‌قطعیت داده و پارامترها چه اثری بر تصمیم بهینه دارد؟
- RQ7: چارچوب روی بنچمارک‌ها و مطالعات موردی مستقل تا چه حد قابل بازتولید است؟

هر آزمایش و بخش مقاله باید به یک یا چند RQ متصل باشد.

## 3. معماری روش
1. Data acquisition and provenance.
2. Data quality, unit normalization and source verification.
3. Energy/mass balance and data reconciliation.
4. Pinch analysis and heat-transfer modelling.
5. Fouling and exchanger-performance modelling.
6. HEN synthesis/retrofit and cleaning optimization.
7. Sensitivity, uncertainty and robustness.
8. Numerical, benchmark and, if data permit, independent industrial validation.
9. Manuscript, reproducibility package and submission.

## 4. فازها و دروازه‌های عبور

### Phase 0 — راه‌اندازی مدیریت پژوهش
خروجی: پوشه مدیریت، داشبورد، چک‌لیست، رجیستر شواهد، تصمیم‌ها، درخواست‌ها و آزمایش‌ها.  
Gate 0: اسناد کنترل ایجاد و مسیرهای موجود به آن‌ها پیوند داده شوند.

### Phase 1 — ممیزی و تثبیت داده‌ها
- ممیزی کامل مخزن و ثبت inventory تاریخ‌دار.
- طبقه‌بندی measured / source-reported / transcribed / derived / estimated / simulated / synthetic / aggregate.
- تکمیل source register، data dictionary و provenance.
- بازاستخراج مستقل مقادیر کلیدی از منابع اصلی.
- بازاجرای کنترل انرژی و تعیین تکلیف مغایرت‌ها.
- بررسی lineage و وابستگی مطالعات/پالایشگاه‌ها.
Gate 1: داده منتخب دارای منبع، واحد، مبنا، وضعیت، محدودیت مجوز و QA قابل ردیابی باشد؛ داده حل‌نشده قرنطینه شود.

### Phase 2 — مرور نظام‌مند ادبیات و تثبیت شکاف
- پروتکل جست‌وجو، پایگاه‌ها، رشته‌ها و بازه زمانی.
- غربالگری عنوان/چکیده/متن کامل و ثبت دلایل حذف.
- استخراج ساختاریافته روش، داده، فرضیات، نتایج و محدودیت‌ها.
- مقایسه نزدیک‌ترین مطالعات.
- تدوین gap و contribution با شواهد.
Gate 2: ادعای نوآوری از ماتریس مطالعات پشتیبانی شود؛ ادعای «اولین» بدون مدرک ممنوع.

### Phase 3 — فرمول‌بندی و پیاده‌سازی مدل پایه
- Energy and mass balance.
- Thermophysical properties and enthalpy treatment.
- Pinch targets, Composite Curves and GCC.
- Heat exchanger thermal model and LMTD correction.
- Baseline HEN model.
- Unit, integration and regression tests.
Gate 3: تست‌ها و بنچمارک‌های پایه با معیارهای از پیش تعیین‌شده قبول شوند.

### Phase 4 — Fouling and exchanger dynamics
- انتخاب مدل فیزیکی/تجربی و مستندسازی فرضیات.
- مدل Rf(t)، تغییر U، duty و در صورت امکان pressure drop.
- برازش و مقایسه baselineها.
- ارزیابی تغییر خوراک/دبی/دما و رخدادهای cleaning.
Gate 4: محدوده اعتبار، پارامترها، خطا و محدودیت مدل مشخص باشد؛ بدون سری زمانی خام، ادعا محدود به بازتولید/سناریو شود.

### Phase 5 — Data Reconciliation and uncertainty
- مدل خطای سنسورها و کوواریانس/عدم‌قطعیت.
- قیود موازنه و تشخیص خطای gross.
- حل constrained reconciliation.
- انتشار عدم‌قطعیت ورودی به خروجی.
Gate 5: اصلاح داده قابل ردیابی، بدون تغییر خاموش منبع، و با تشخیص observability/identifiability باشد.

### Phase 6 — Optimization
- HEN synthesis/retrofit formulation.
- Objective(s), constraints and economic assumptions.
- Fouling-aware utility and operating optimization.
- Cleaning scheduling.
- Multi-objective/Pareto or robust optimization if justified.
- Solver settings and feasibility reporting.
Gate 6: جواب feasible، قابل بازتولید و با baseline منصفانه مقایسه شده باشد.

### Phase 7 — Experimental design and validation
- Benchmark reproduction.
- Case study selection and independence checks.
- Sensitivity and uncertainty experiments.
- Ablation study.
- Temporal/external validation for time-series models.
- Industrial validation only if raw, licensed, sufficiently described data are acquired.
Gate 7: پروتکل آزمون تعریف، leakage کنترل، معیارها گزارش و نتایج ناموفق نیز ثبت شوند.

### Phase 8 — Results, discussion and manuscript
- پاسخ‌دهی مستقیم به RQها.
- تحلیل انرژی، اقتصادی، fouling و عدم‌قطعیت.
- محدودیت‌ها و قابلیت تعمیم.
- شکل‌ها، جدول‌ها، منابع و supplementary files.
- بازتولید نهایی از نسخه ثابت داده و کد.
Gate 8: هر ادعای مقاله به نتیجه یا منبع مشخص متصل و نسخه manuscript قابل بازتولید باشد.

### Phase 9 — Submission readiness
- انتخاب مجله با scope مناسب.
- کنترل قالب، اخلاق، مجوز داده و نویسندگی.
- similarity and reference checks.
- archive/version/DOI strategy.
- پاسخ به بازبینی داخلی.
Gate 9: تمام الزامات مجله و چک‌لیست ارسال تکمیل شده باشند.

## 5. ترتیب وابستگی
Phase 0 → Phase 1 و Phase 2 به‌صورت موازی → Phase 3 → Phase 4 و Phase 5 با هم‌پوشانی کنترل‌شده → Phase 6 → Phase 7 → Phase 8 → Phase 9.

دریافت داده بیرونی می‌تواند در تمام مراحل ادامه یابد. عدم دریافت داده خام نباید با داده ساختگی جبران شود. مدل‌سازی بنچمارک و نگارش بخش‌های مستند می‌تواند موازی پیش برود.

## 6. راهبرد مطالعات موردی
- PINCHCO Case 24: گزینه پایه برای بازتولید و تحلیل HEN، مشروط به ممیزی منبع و داده.
- PINCHCO Case 23: فقط با ثبت مغایرت‌ها؛ C10 تا رفع/توضیح منبع از نتایج تأییدشده کنار گذاشته شود.
- OpenHENS/MUC/MNM/GAMS: بنچمارک الگوریتمی با برچسب منشأ و وابستگی؛ نه شاهد صنعتی مستقل.
- Rijeka/REF-X/Preem/Esfahan: مطالعات fouling/industrial evidence با تفکیک داده خام در دسترس از توصیف مقاله و داده درخواست‌شده.
- مطالعات مرتبط با یک پالایشگاه یا منبع مشترک، مستقل شمرده نشوند تا crosswalk تأیید شود.

## 7. اصول روش‌شناختی
- Q=mCpΔT فقط با فرض Cp ثابت و نبود تغییر فاز معتبر است؛ در غیر این صورت از آنتالپی یا انتگرال Cp(T) استفاده شود.
- Q=UAFΔTlm باید با مبنای سطح، ضریب تصحیح، هندسه و مقاومت‌های حرارتی سازگار باشد.
- رابطه Fouling resistance با U باید بر مبنای سطح یکسان تعریف شود.
- افت فشار از روی Rf به‌تنهایی استنتاج نشود.
- TAC شامل CAPEX annualization، utility، cleaning، maintenance و downtime فقط با داده/فرضیات معتبر محاسبه شود.
- معیارهای خطا متناسب با متغیر و precision مرجع انتخاب شوند.
- برای time series از تقسیم زمانی و جلوگیری از leakage استفاده شود.
- synthetic scenarios صرفاً برای آزمون کنترل‌شده‌اند، نه اعتبارسنجی صنعتی.

## 8. اولویت اجرایی فعلی
در تاریخ ایجاد این سند، Phase 0 در حال راه‌اندازی است. سوابق قبلی داده و QA در مخزن موجودند، اما باید در Phase 1 دوباره ممیزی و به رجیسترها منتقل شوند. هیچ فاز بعدی صرفاً بر مبنای گزارش مکالمه DONE اعلام نمی‌شود.
