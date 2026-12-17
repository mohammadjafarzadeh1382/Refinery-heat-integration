# ممیزی سرنخ‌های دانلود داده‌های صنعتی و مبدل حرارتی — 2026-12-17

**نوع بررسی:** بازبینی مستقل خروجی یک سامانه هوش مصنوعی دیگر + بررسی مجدد وب  
**مخزن:** `Japharzadeh/Refinery-heat-integration`، شاخه `main`  
**دامنه:** هشت منبع اولویت‌دار پالایشگاهی، لینک‌های دانلود ادعاشده، و داده‌های جایگزین  
**وضعیت فایل‌ها:** این گزارش و رجیستر همراه، مستندات جست‌وجو هستند؛ هیچ‌یک از فایل‌های داده جدید در این مرحله دانلود یا به مخزن وارد نشده‌اند.

## 1. نتیجه اجرایی

خروجی سامانه خارجی چند سرنخ قابل استفاده دارد، اما **هیچ‌یک از هشت مجموعه اولویت‌دار پالایشگاهی، در این بررسی به‌صورت فایل خام Historian عمومی و قابل دانلود تأیید نشد**. مهم‌ترین مورد جایگزین، RareTechSEA1-60 است: صفحه Kaggle و ارجاع یک مقاله 2026 به آن وجود دارد، اما داده مربوط به مبدل صفحه‌ای (PHE) است، نه مبدل پوسته‌ولوله در قطار پیش‌گرمایش نفت خام؛ همچنین metadata اصلی، مجوز و فایل باینری در این بررسی مستقلاً استخراج/ممیزی نشد.

سه نتیجه باید از یکدیگر جدا بمانند:

1. وجود صفحه مقاله/مخزن، وجود فایل داده را به‌تنهایی اثبات نمی‌کند.
2. وجود فایل CSV/XLSX یا Parquet، واقعی‌بودن اندازه‌گیری‌های صنعتی را به‌تنهایی اثبات نمی‌کند.
3. داده واقعی یک صنعت مجاور (مانند چاه نفت، کمپرسور یا بویلر) جایگزین اعتبارسنجی مستقل مبدل fouling در پالایشگاه نیست.

## 2. طبقه‌بندی شواهد

- **VERIFIED_PUBLIC_DATASET_PAGE:** صفحه منبع و انتشار عمومی داده قابل مشاهده است؛ دریافت و بایگانی محلی فایل هنوز مرحله‌ای جداگانه است.
- **VERIFIED_PUBLIC_REPOSITORY_NOT_RAW_PLANT_DATA:** مخزن عمومی و فایل‌های نتیجه/مدل موجودند، اما محتوای آن‌ها داده خام Historian نیست.
- **SOURCE_CLAIM_NOT_INDEPENDENTLY_VERIFIED:** سامانه خارجی وجود فایل یا مشخصات آن را گزارش کرده، اما این بررسی نتوانسته رکورد یا باینری اصلی را تأیید کند.
- **AUTHOR_REQUEST_ONLY:** منبع اصلی داده را فقط از نویسندگان/مالک داده در دسترس می‌داند یا فایل عمومی ارائه نکرده است.
- **ALREADY_ARCHIVED_OR_AUDITED:** داده/منبع قبلاً در مخزن موجود است؛ دانلود مجدد انجام نشود.
- **NOT_A_REFINERY_HX_DATASET:** داده برای روش‌های سری زمانی/پایش صنعتی ممکن است مفید باشد، اما داده fouling مبدل حرارتی پالایشگاهی نیست.

## 3. هشت مجموعه اولویت‌دار

| مجموعه | نتیجه این بررسی | فایل خام عمومی؟ | تصمیم پژوهشی |
|---|---|---:|---|
| Rijeka 2025 | مقاله، 61,170 مشاهده با فاصله نمونه‌برداری 5 دقیقه و شش متغیر فرایندی را گزارش می‌کند؛ بیانیه دسترسی می‌گوید داده از نویسنده مسئول درخواست شود. | تأیید نشد | قوی‌ترین هدف درخواست مجاز؛ summaryهای منتشرشده را با raw rowها اشتباه نگیریم. |
| REF-X / Imperial | سری 1,240 روزه/22 کاناله در lineage مقالات و پایان‌نامه مطرح است؛ لینک فایل خام عمومی شناسایی نشد. | خیر | صرفاً داده/جدول منتشرشده و گزارش‌های فعلی؛ raw series همچنان blocker. |
| Algiers E101 | در خروجی خارجی عبارت در دسترس‌بودن برای validation ذکر شده، اما URL عمومی فایل یا repository معرفی نشده است. | تأیید نشد | عبارت «available for validation» معادل public download نیست؛ درخواست/اجازه مالک داده لازم است. |
| Preem LYR | صفحه Chalmers و گزارش 2013 وجود stream-data extraction workbook با worksheet جداگانه برای هر واحد را توصیف می‌کند؛ URL عمومی workbook پیدا نشد. | خیر | درخواست workbook از CIT/Preem و مجوز reuse؛ PDF گزارش به‌تنهایی workbook نیست. |
| Swedish refinery 2020 | مقاله 212 جریان (122 hot، 90 cold) را توصیف می‌کند؛ فایل machine-readable کامل 212 ردیفی در این جست‌وجو پیدا نشد. | تأیید نشد | فقط شواهد و aggregateهای قبلاً آرشیوشده؛ هم‌پوشانی احتمالی با Preem باید حفظ شود. |
| Suez ADU 2023 | DOI 10.1016/j.cscee.2023.100490؛ داده واقعی پالایشگاه و HYSYS در مقاله مطرح است، اما S1–S5 یا stream workbook عمومی تأیید نشد. | خیر | Table S1 محرمانه/دریافت‌نشده؛ فقط aggregateهای مقاله با محدودیت‌های قبلی. |
| Petrobras / Soares 2025 | مقاله، CSV با 57,225 ردیف را توصیف می‌کند؛ URL repository/file عمومی در بررسی فعلی پیدا نشد. | تأیید نشد | درخواست نویسنده/مالک؛ داده‌های منتشرشده و metrics را raw CSV ننامیم. |
| EPA ICR | فایل‌های Component 1 و 2 موجود/آرشیوشده در ممیزی قبلی عمدتاً پرسشنامه/انتشار آلاینده‌اند؛ داده time-series مبدل، U، Rf یا stream-level HEN نیستند. | فایل عمومی وجود دارد، اما نوع داده نامرتبط است | دانلود مجدد نکن؛ فقط برای context پالایشگاه/انتشار و metadata مناسب‌اند. |

### 3.1 Rijeka: تأیید جزئی از منبع اولیه

مقاله Ujević Andrijić و Rimac در *Sensors*، مورخ 9 August 2025، بخش روش داده‌ها را به‌صورت یک سال از پایگاه تاریخی پالایشگاه توصیف می‌کند. بخش استفاده‌شده، بعد از تعمیرات/پاک‌سازی، شامل 61,170 نقطه با فاصله 5 دقیقه و شش کانال (چهار دما و دو دبی جرمی) در کمی بیش از هفت ماه کارکرد است. بیانیه دسترسی مقاله صریحاً می‌گوید داده‌ها از نویسندگان مسئول قابل درخواست است؛ مقاله، فایل خام را به‌صورت پیوست عمومی ارائه نکرده است.

منبع: https://www.mdpi.com/1424-8220/25/16/4936  
DOI: https://doi.org/10.3390/s25164936  
شواهد در متن مقاله: بخش Data collection و Data Availability Statement.  
نتیجه: اعداد و نوع متغیرها به‌عنوان اطلاعات منتشرشده قابل ثبت‌اند؛ فایل ردیف‌به‌ردیف، timestamp و tag mapping دریافت نشده‌اند.

### 3.2 Preem: workbook وجود توصیفی دارد، نه لینک دانلود عمومی

صفحه رسمی Chalmers گزارش 2013 می‌گوید stream data برای تمام جریان‌های شناسایی‌شده در PFD استخراج شده و «در یک فایل» مستند شده است؛ هر واحد refinery worksheet جداگانه داشته است. خود صفحه گزارش/PDF این فایل worksheet را به‌عنوان attachment عمومی قابل دانلود نشان نمی‌دهد.

منبع: https://research.chalmers.se/en/publication/193621  
PDF: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf  
نتیجه: فایل مورد اشاره یک سرنخ معتبر برای درخواست از CIT/Preem است، نه یک لینک دانلود عمومی تأییدشده.

## 4. جایگزین‌های جدید و وضعیت راستی‌آزمایی

### 4.1 RareTechSEA1-60 — سرنخ اصلی برای مدل مبدل، اما نه پالایشگاه

- صفحه Kaggle: https://www.kaggle.com/datasets/desmondaubery/raretechsea1-60/data
- مقاله‌ای که استفاده از آن را گزارش می‌کند: *Deep-Boosted Ensemble Learning for Fouling Resistance Prediction in Heat Exchangers: An Industry 4.0 Framework*، صفحه مقاله TechScience: https://www.techscience.com/cmc/v90n1/70049/html
- مقاله ثانویه می‌گوید 2,358 مشاهده از RareTechSEA1_60 برای ارزیابی خارجی روی مبدل صفحه‌ای (PHE) استفاده کرده است؛ در نتیجه این تعداد مشاهده، تعداد کل فایل Kaggle را ثابت نمی‌کند.
- خروجی AI خارجی نام فایل `RareTechSEA1-60.csv`، حجم 10.4 MB و 22 tag را گزارش کرده بود. این سه ویژگی در بررسی فعلی از metadata/باینری مستقل تأیید نشدند و فقط «ادعای خروجی خارجی» محسوب می‌شوند.
- صفحه Kaggle قابل مشاهده بود، اما فایل خام، schema کامل، row count کل، timestamp، provenance اولیه و licence در این بررسی استخراج نشدند.
- برچسب: `PUBLIC_DATASET_PAGE_FOUND; FILE_METADATA_AND_LICENCE_NOT_VERIFIED`.
- کاربرد محدود: پس از دریافت و audit، ممکن است برای بررسی روش‌های fouling/RUL در هندسه PHE مفید باشد؛ نه برای validation پالایشگاه یا crude preheat train.

### 4.2 Figshare / NIH catalog — ادعای مجموعه دیجیتایزشده 11 مبدل

خروجی AI خارجی یک deposit با عنوانی مشابه «Crude oil fouling models for preheat-train heat exchangers: a critical review of parameter identifiability and transferability using industrial data» و یک مجموعه شامل سری‌های Rf دیجیتایزشده برای 11 مبدل را معرفی کرد؛ URL ارائه‌شده query در NLM Dataset Catalog بود: https://datasetcatalog.nlm.nih.gov/dataset?q=0003425610

در بررسی مستقل فعلی، صفحه query قابل دسترسی/تأیید نبود و صفحه مستقیم Figshare، DOI قطعی، filenames، file list، checksum، licence و باینری به دست نیامد. بنابراین:
- ادعای وجود deposit، تاریخ انتشار، 11 exchanger، CSV/ZIP و downloadable status **تأیید نشده** است.
- این مورد نباید اکنون به‌عنوان dataset موجود یا قابل دانلود وارد مدل شود.
- در صورت پیدا شدن رکورد مستقیم، داده باید با برچسب `digitized_from_figure` و همراه با uncertainty دیجیتایزیشن ثبت شود؛ نه raw measured historian.
- وضعیت: `UNVERIFIED_LEAD; DO_NOT_CITE_AS_ACQUIRED`.

### 4.3 GitHub: Heat Exchanger Fouling & Maintenance Optimization

- مخزن: https://github.com/razinchoudhury01/heat-exchanger-fouling-maintenance-optimization
- نمونه CSV گزارش‌شده: https://raw.githubusercontent.com/razinchoudhury01/heat-exchanger-fouling-maintenance-optimization/main/data/base_case_key_strategy_comparison.csv
- README مخزن، مدل shell-and-tube ساده‌شده، افق 180 روزه و سناریوهای بهینه‌سازی را توضیح می‌دهد.
- README به‌صراحت workflow حسگر را `synthetic sensor-estimation` معرفی می‌کند؛ بنابراین نباید خروجی آن به‌عنوان اندازه‌گیری صنعتی واقعی، refinery Historian یا ground truth fouling استفاده شود.
- جدول‌های CSV در پوشه data برای بازتولید خروجی‌ها/سناریوها مفیدند؛ آن‌ها را با raw time-series اشتباه نگیریم.
- وضعیت: `PUBLIC_REPOSITORY_VERIFIED; SIMULATED_OR_CALCULATED_OUTPUTS; NOT_RAW_INDUSTRIAL_DATA`.

### 4.4 GitHub: Heat-Exchanger-Prediction

- URL گزارش‌شده: https://github.com/wutongmengyao/Heat-Exchanger-Prediction
- خروجی AI خارجی ادعا می‌کند `data.xlsx` در مخزن وجود دارد و README آن را data مورد استفاده مقاله stacking model معرفی می‌کند.
- در بررسی مستقل فعلی صفحه مخزن/فایل از طریق ابزارهای موجود قابل بازیابی نشد؛ بنابراین وجود و محتوای باینری، row count، schema، provenance و licence تأیید نشده‌اند.
- وضعیت: `UNVERIFIED_REPOSITORY_FILE_LEAD`; تا زمان بررسی فایل و منبع اصلی، استفاده پژوهشی نکند.

### 4.5 Petrobras 3W Dataset 2.0.0 — داده واقعی نفتی، اما داده چاه نه مبدل

- Figshare: https://doi.org/10.6084/m9.figshare.29205836.v1
- مقاله Scientific Data 2026: https://www.nature.com/articles/s41597-026-07225-z
- رکورد NLM: https://datasetcatalog.nlm.nih.gov/dataset?q=0000631746
- منبع، نسخه 2.0.0 را به‌صورت فایل‌های Parquet در زیرپوشه‌های رخداد و با فایل راهنمای `dataset.ini` معرفی می‌کند. مجوز ذکرشده CC BY 4.0 است.
- این مجموعه مربوط به رویدادهای عملیاتی چاه‌های نفت است؛ نه refinery، نه مبدل حرارتی، و نه fouling.
- README موجود در `datasets/open-industrial-historian/README.md` پیش‌تر این خانواده را ثبت کرده است. این بررسی نباید یک کپی حجیم دیگر از archive به مخزن اضافه کند.
- کاربرد محدود: مطالعه روش‌های سری زمانی، anomaly detection و governance داده صنعتی در حوزه upstream. فقط instanceهای مشخصاً واقعی را از simulated/drawn جدا کنید.
- وضعیت: `PUBLIC_UPSTREAM_DATASET; ALREADY_REGISTERED; NOT_REFINERY_HX`.

### 4.6 EPA Component 2

- لینک snapshot گزارش‌شده در خروجی AI خارجی:
  - ZIP: https://19january2021snapshot.epa.gov/sites/static/files/2016-07/petrefactualemissionshapcapotherthru20140131.zip
  - ACCDB: https://19january2021snapshot.epa.gov/sites/static/files/2016-07/petrefactualemissionshapcapotherthru20140131.accdb
- این‌ها در سوابق ممیزی قبلی EPA به‌عنوان emission inventory ثبت شده‌اند؛ داده دمای/دبی مبدل یا سری زمانی fouling نیستند.
- وضعیت: `ALREADY_AUDITED; DO_NOT_DUPLICATE`. دانلود مجدد یا کپی باینری جدید در این مرحله انجام نشد.

### 4.7 سایر ادعاهای AI خارجی

- `Kaggle Synthetic Shell-and-Tube Heat Exchanger Fouling`: خروجی خارجی آن را synthetic معرفی کرده، اما URL دقیق، metadata و فایل در این بررسی تأیید نشد؛ فقط به‌عنوان سرنخ synthetic/غیرقابل‌اعتبارسنجی نگه داشته شود.
- `OpenPinch crude_preheat_train.json`: در خروجی خارجی به‌عنوان مورد illustrative/simulated ذکر شده، اما لینک مستقیم و فایل در این بررسی تأیید نشد. تا ارائه URL و file listing قابل استناد نیست.
- هر رقم file size، row count، variable count یا licence که فقط در پاسخ AI خارجی آمده، تا زمان بررسی خود فایل/metadata در ستون‌های گزارش به‌عنوان `reported_unverified` باقی می‌ماند.

## 5. EPA: مرز موضوعی

EPA ICR Component 1 و 2 ممکن است برای facility context، questionnaire، emission inventory و بعضی مشخصات عمومی فرایند مفید باشند؛ اما Component 2 emissions ACCDB با 350,743 ردیف/66 فیلد که قبلاً ممیزی شده، داده HEN یا HX Historian نیست. Component 3/4 فایل‌های companion موردنیاز همچنان در ممیزی قبلی مشخص شده‌اند و این جست‌وجو مجوزی برای بازسازی CBI یا استنباط داده محرمانه ایجاد نمی‌کند.

## 6. تصمیم‌های کاربردی برای مقاله

1. **Core refinery cases:** Preem، Swedish 2020، Shiraz، Suez و سایر کیس‌های عددیِ قبلاً ممیزی‌شده به‌عنوان source-table/aggregate evidence باقی بمانند؛ نوع داده و محدودیت هر کدام حفظ شود.
2. **Dynamic fouling evidence:** Rijeka، REF-X، Algiers، Brazil/Soares و Petrobras FoulingTR همچنان author-request/source-restricted هستند؛ هیچ raw rowی از این گزارش به‌عنوان دریافت‌شده ثبت نشود.
3. **Auxiliary ML benchmark:** RareTech فقط پس از دریافت واقعی فایل، بررسی licence، schema و provenance و با عنوان PHE auxiliary benchmark قابل بررسی است.
4. **Method-only resources:** GitHub optimization برای reproduction و regression testing؛ 3W برای روش‌های سری زمانی upstream؛ نه به‌عنوان مبدل پالایشگاهی.
5. **Digitized dataset:** Figshare 11-HX فقط بعد از اثبات رکورد، لینک و licence؛ digitization uncertainty الزامی.
6. **No fabricated validation:** از هیچ‌کدام برای ادعای مستقل refinery-Historian validation استفاده نشود مگر فایل خام، lineage، tags، cadence، timestamp و مجوز آن جداگانه تأیید گردد.

## 7. اقدامات بعدی

| اولویت | اقدام | شرط پذیرش |
|---|---|---|
| P1 | بررسی metadata و دریافت رسمی RareTech از Kaggle | فایل واقعی، licence، schema، تعداد رکورد و provenance |
| P2 | یافتن رکورد مستقیم Figshare برای 11-HX | DOI/record ID، files tab، direct file URL، licence، checksum |
| P3 | بررسی فایل data.xlsx در Heat-Exchanger-Prediction | دسترسی واقعی به فایل، بررسی provenance و licence؛ در غیر این صورت حذف از shortlist |
| P4 | در صورت نیاز، mirror نکردن و فقط pin کردن upstream 3W 2.0 | real/simulated labels تفکیک و citation/licence حفظ شود؛ مخزن فعلی قبلاً این source را مستند کرده است |
| P5 | ادامه پیگیری مجاز و مستند برای Rijeka/Algiers/REF-X/Preem/Soares | اجازه کتبی، data dictionary، timestamp، event logs و reuse terms |

## 8. منابع قابل استناد که در این pass بازبینی شدند

1. Ujević Andrijić, Ž. & Rimac, N. (2025). *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*. Sensors 25(16), 4936. https://doi.org/10.3390/s25164936
2. Chalmers/CIT. (2013). *Pinch analysis at Preem LYR*. https://research.chalmers.se/en/publication/193621
3. TechScience (2026). *Deep-Boosted Ensemble Learning for Fouling Resistance Prediction in Heat Exchangers: An Industry 4.0 Framework*. https://www.techscience.com/cmc/v90n1/70049/html
4. Vargas et al. (2026). *3W Dataset 2.0.0: a realistic and public dataset with rare undesirable real events in oil wells*. Scientific Data. https://doi.org/10.1038/s41597-026-07225-z
5. Petrobras 3W Dataset 2.0.0. Figshare. https://doi.org/10.6084/m9.figshare.29205836.v1
6. GitHub public repository: Heat Exchanger Fouling & Maintenance Optimization. https://github.com/razinchoudhury01/heat-exchanger-fouling-maintenance-optimization
7. Kaggle dataset page: RareTechSEA1-60. https://www.kaggle.com/datasets/desmondaubery/raretechsea1-60/data

## 9. وضعیت نهایی

- گزارش AI خارجی بررسی و به‌صورت source lead ثبت شد.
- RareTech: صفحه عمومی و ارجاع مقاله ثانویه پیدا شد؛ باینری/metadata/licence هنوز ممیزی نشده است.
- Figshare 11-HX: **تأیید نشد**؛ نباید به‌عنوان فایل دانلودی یا دیتاست acquired شمرده شود.
- GitHub optimization: مخزن عمومی تأیید شد؛ محتوای شبیه‌سازی/محاسبات، نه raw historian.
- Heat-Exchanger-Prediction data.xlsx: **تأیید نشد**.
- Petrobras 3W 2.0.0: منبع عمومی و مجوز CC BY 4.0 از مقاله Data Descriptor تأیید شد؛ در مخزن قبلی ثبت شده و دوباره دانلود نشد.
- هیچ باینری داده جدیدی به این مخزن اضافه نشد.
- کمبود raw refinery Historian و independent refinery-HX validation همچنان باز است.
