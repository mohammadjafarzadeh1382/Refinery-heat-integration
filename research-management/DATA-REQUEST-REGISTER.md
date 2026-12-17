# رجیستر درخواست داده و مکاتبات

**قاعده:** draft به معنی ارسال‌شده نیست. فقط مدرک ارسال/پاسخ می‌تواند وضعیت را به SENT/RESPONDED تغییر دهد.

| ID | منبع/دارنده | داده مورد درخواست | وضعیت شناخته‌شده در 2026-12-16 | اقدام بعدی |
|---|---|---|---|---|
| REQ-01 | CIT / Preem LYR | workbook کامل Pinch Analysis at LYR، worksheetها، metadata و مجوز | پیش‌نویس موجود؛ ارسال تأیید نشده | بازبینی و ارسال رسمی؛ ثبت رسید |
| REQ-02 | نویسندگان Rijeka 2025 | 61,170 ردیف زمانی، شش کانال، timestamp، data dictionary، cleaning events و terms | پیش‌نویس موجود؛ ارسال تأیید نشده | ارسال به corresponding author و ثبت پاسخ |
| REQ-03 | نویسندگان REF-X | 1,240 روز × 22 کانال و metadata | پیش‌نویس موجود؛ ارسال تأیید نشده | تأیید نویسنده/سایت و دریافت فایل |
| REQ-04 | EPA / docket custodians | فایل‌های public non-CBI و crosswalkهای مفقود | بخشی دریافت؛ برخی endpointها ناموفق/محدود | تکمیل فقط از مسیر رسمی و مجاز |
| REQ-05 | نویسندگان Suez / plant owner | Table S1 تفصیلی و مجوز | محرمانه/دریافت‌نشده؛ پیش‌نویس درخواست گزارش شده | درخواست extract مجاز و anonymized |
| REQ-06 | نویسندگان Swedish refinery | 212 stream rows، mapping واحدها، منشأ و مجوز | جدول کامل machine-readable تأیید نشده | بررسی lineage با Preem و درخواست crosswalk |
| REQ-07 | EORC/Esfahan authors or data owner | داده تکمیلی عملیاتی، نمونه‌ها و mapping شناسه | داده منتشرشده بخشی موجود؛ ارسال مکاتبه تأیید نشده | رفع اختلاف label و درخواست metadata |
| REQ-08 | Preem/US study authors or data owner | historian temperature/flow/pressure و cleaning logs | داده خام دریافت نشده | بررسی دسترسی و مجوز |
| REQ-09 | Farooq/Almutairi or authorized Aramco/Luberef data owner | High-resolution OGJ Table 1 or authorized machine-readable/anonymized B-1001 hot/cold stream data, flows, properties, basis and reuse terms | DRAFT؛ مقاله فقط تصویر غیرقابل‌خواندن با اطمینان در دسترس دارد؛ هیچ درخواستی ارسال نشده | مسیر تماس رسمی و گیرنده را تأیید کن؛ پس از تأیید کاربر ارسال و رسید را ثبت کن |
| REQ-10 | Mahadzir and Maghtuf / authorized ARC data owner | Full-precision Table 1 CP/Q inputs, source calculation workbook, E-2 exergy calculation basis, clarification of Base/S1 Table 5 total-exergy residuals, S2 heater-inlet temperature and reuse terms | DRAFT؛ درخواست source clarification آماده شده؛ هیچ ایمیلی ارسال نشده | گیرنده/مسیر تماس را از منبع معتبر تأیید کن؛ بدون مجوز، داده محرمانه درخواست/منتشر نشود |
| REQ-11 | Natural Resources Canada copyright / permissions administrator | Clarification or written permission for publishing attributed, restructured CSV transcriptions and derived QA based on selected tables of the 2012 Canadian FCC report; non-commercial and commercial reuse boundaries | DRAFT؛ هیچ درخواست یا ایمیلی ارسال نشده؛ مجوز adaptation احراز نشده | شرایط جاری را دوباره بررسی کن؛ درخواست رسمی را ارسال و پاسخ کتبی را ذخیره کن؛ تا آن زمان CC BY/OGL فرض نشود |
| REQ-12 | Kouidri et al. / authorized Algiers refinery data custodian | Anonymized 2019 E101 CBA row-level series, timestamps, sensor/tag mapping, native flow units, Rf/RFC/Rd target derivation, clean/fouled U basis, data split indices, cleaning events and reuse permission | DRAFT؛ درخواست آماده شده؛ هیچ ایمیل یا درخواست بیرونی ارسال نشده؛ raw 290-day historian دریافت نشده | contact را از publisher record تأیید کن؛ پس از مجوز صریح کاربر ارسال و پاسخ/فایل/hash/licence را ثبت کن |

## فیلدهای اجباری برای هر درخواست
تاریخ draft، تاریخ واقعی ارسال، گیرنده، روش ارسال و رسید، تاریخ پاسخ، وضعیت دسترسی، فایل‌های دریافت‌شده و hash، licence/consent، محدودیت انتشار، follow-up date و اقدام بعدی.

## وضعیت‌ها
DRAFT / READY_TO_SEND / SENT / ACKNOWLEDGED / PENDING / PARTIALLY_RECEIVED / RECEIVED / DENIED / CLOSED.

| REQ-13 | Daniel Declercq / PINCHCO — Case 23 source author | Clarification for C4/C8/C10 stream-duty inconsistencies, Figure 23.3 vs Table 23.3 result conflict, per-exchanger area/capital-cost calculation, HEN match/LP model files, data provenance and reuse terms | DRAFT / NOT SENT; no author contact; no data received | Send only with explicit user authorization; store written response, original files, SHA-256 and licence/terms before revising source records |


## ممیزی اداری رجیستر درخواست‌ها — 2026-12-17

- 13 درخواست ثبت‌شده بازبینی شدند؛ هیچ‌یک بدون مدرک ارسال در وضعیت SENT یا ACKNOWLEDGED قرار نگرفت.
- وضعیت همه پیش‌نویس‌های فاقد رسید ارسال، DRAFT / NOT SENT باقی می‌ماند. این وضعیت برای کار اداری رجیستر تعیین تکلیف شده است، اما خود دریافت داده/مجوز همچنان OPEN است.
- ارسال هر درخواست بیرونی نیازمند تأیید صریح کاربر است؛ این گفتگو هیچ ایمیل یا درخواست بیرونی ارسال نکرده است.
- درخواست‌های مربوط به EPA باید به attachmentهای مشخص و non-CBI محدود شوند؛ هیچ CBI نباید درخواست، بازسازی یا منتشر شود.


## به‌روزرسانی بر اساس گزارش کاربر — 2026-12-17

- کاربر گزارش کرده است که درخواست داده/اطلاعات را برای نویسنده ارسال کرده، اما تا زمان این به‌روزرسانی پاسخی دریافت نکرده و احتمال پاسخ را پایین می‌داند.
- چون نام نویسنده، شناسه REQ مربوط، تاریخ ارسال، کانال ارسال و رسید در همین گزارش مشخص نشده‌اند، این مورد به‌صورت **USER-REPORTED SENT — UNVERIFIED / NO RESPONSE REPORTED** ثبت می‌شود و به هیچ‌یک از REQ-01 تا REQ-13 به‌صورت حدسی منتسب نمی‌شود.
- این ثبت، گفته کاربر را حفظ می‌کند؛ اما جایگزین رسید ارسال یا مدرک مستقل مکاتبه نیست. وضعیت داده همچنان NOT RECEIVED و مجوز استفاده همچنان NOT ESTABLISHED است.
- اقدام پیشنهادی: فقط یک پیگیری کوتاه و محترمانه پس از فاصله متعارف 7 تا 14 روز از تاریخ ارسال اولیه؛ اگر پاسخی نیامد، پرونده مکاتبه برای این چرخه به NO RESPONSE / ACQUISITION BLOCKED تغییر کند و مسیر جایگزین علمی اجرا شود. این پیگیری هنوز ارسال نشده است.
- برای اتصال این گزارش به شناسه REQ دقیق، باید نویسنده/منبع و تاریخ ارسال معلوم باشد؛ تا آن زمان رجیستر از ادعای دقیق‌تر خودداری می‌کند.
