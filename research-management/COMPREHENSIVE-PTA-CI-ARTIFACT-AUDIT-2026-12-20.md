# ممیزی خروجی اجرای جامع PTA — 2026-12-20

## وضعیت اجرای CI

- Workflow run: `50552246499`
- اجرای مستقل PTA: `50552249848` (در گزارش ممیزی قبلی ثبت شده است)
- نتیجه اجرای جامع: **SUCCESS**
- Jobها: `tests=SUCCESS` و `scip_diagnostic=SUCCESS`؛ هیچ step شکست‌خورده‌ای در run ثبت نشده است.
- SHA اجراشده توسط run جامع: `f047269963fe381b77a148c8e4f81ef8e6567c9c`.
- SHA شاخه/PR در زمان این ممیزی: `7019b40f5ade49320ffd0db47a579426d6db49e3`. اجرای جامع روی commit پیشین انجام شده است؛ بنابراین PASS آن به‌تنهایی CI روی HEAD فعلی یا commitهای مستنداتی بعدی را ثابت نمی‌کند. پس از این به‌روزرسانی باید CI روی HEAD جدید نیز بررسی شود.

## Artifact و بازبینی فایل‌ها

Artifact اصلی:
- ID: `17337051826`
- نام: `pta-and-sensitivity-outputs-50552246499`
- اندازه: 48,662 بایت
- SHA-256 ثبت‌شده GitHub: `2c0d2a97bebe687f11261d9eeffb435cb881b1a6f73cdbcd80c0a3077f18d96b`
- 41 فایل در ZIP: PTA case runs، provenance manifest، case summary، NYNAS benchmark، source-precision sensitivity، OAT sensitivity و HEN screening EXP-20A/EXP-21B تا EXP-21N.

Artifact دوم:
- ID: `17336215799`
- نام: `exp21l-scip-cdu-above-pinch-50552246499`
- خروجی تشخیصی SCIP مربوط به EXP-21L.

## نتایج مهم و تفسیر مجاز

1. **EXP-21E، تفکیک ناحیه pinch برای CDU زاویا:** زیرمسئله below-pinch با 3 شاخه و 9 stage، 10 تخصیص مبدل و بازیافت حرارت 17,716.679 kW در superstructure محدودشده feasible شد. زیرمسئله above-pinch در 120 ثانیه به `NOT_SOLVED` رسید. نتیجه، feasibility کل شبکه CDU را ثابت نمی‌کند.
2. **EXP-21G:** مسئله above-pinch با 90 یال کاندید و 9 stage در محدودیت 300 ثانیه `NOT_SOLVED` شد؛ incumbent یا جواب اولیه در دسترس نبود. این نتیجه نه infeasible است و نه جواب بهینه.
3. **EXP-21K:** با 15 cover cut و 14 symmetry-breaking constraint، حل integer در 300 ثانیه همچنان `NOT_SOLVED` بود؛ incumbent موجود نبود. آن را infeasible گزارش نکنید.
4. **EXP-21N:** ممیزی relaxation خطی با cover cutها به optimum برابر 24.0 برای مجموع متغیرهای فعال رسید؛ 84 متغیر دودویی در جواب LP کسری باقی ماندند. این صرفاً lower-bound/ساختار LP است و شبکه integer-feasible تولید نمی‌کند.
5. **EXP-21J:** 15 cover cut معتبر، lower bound جمعی تعداد تخصیص‌ها را از 15.6649 به 24 رساند. این بهبود relaxation است، نه حل MILP.
6. **EXP-21B:** مورد Zawia reformer در superstructure سریِ بدون split با 3 stage feasible شد (4 تخصیص، بازیافت فرایندی 4,177.4669 kW). مورد CDU در همان superstructure محدودشده infeasible شد. این infeasibility فقط به همان ساختار محدود تعلق دارد، نه تمام شبکه‌های ممکن CDU.
7. **EXP-12/13:** حساسیت ناشی از گردکردن ارقام چاپی و OAT اجرا شده است. این perturbationها عدم‌قطعیت اندازه‌گیری، خطای حسگر، CI یا تغییرپذیری واقعی فرایند نیستند.

## تصمیم گزارش‌دهی مقاله

- عبارت «CI جامع موفق» فقط برای run و SHA مشخص‌شده بالا به‌کار رود.
- هیچ‌یک از EXP-21G/21K را infeasible یا حل‌شده معرفی نکنید.
- خروجی EXP-21N/J فقط به‌عنوان LP relaxation و strengthening diagnostic گزارش شود.
- feasibility محدود EXP-21E/B معادل طراحی نهایی، قابلیت اجرا، یا validation صنعتی نیست.
- هیچ raw refinery historian، مدل fouling زمان‌مند یا اعتبارسنجی میدانی مستقل از این artifactها نتیجه نمی‌شود.

## باقی‌مانده‌های اجرایی

- اجرای CI تمیز روی HEAD جدید شاخه و تأیید اینکه همان artifactها از همان SHA تولید می‌شوند.
- بازتولید deterministic خروجی‌ها و مقایسه hashها با manifest.
- بازبینی بصری شکل‌ها و تطبیق اعداد نهایی شکل/جدول با خروجی‌های artifact.
- تکمیل ممیزی معنایی citation-to-source و بازتولید HTML مقاله.
- تأیید قالب/محدودیت‌های رسمی همایش و تأیید نهایی نویسندگان.

**وضعیت PR #3:** Draft / Open / Unmerged؛ هیچ merge یا ارسال مقاله‌ای انجام نشده است.
