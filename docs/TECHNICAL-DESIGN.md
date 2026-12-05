# تصمیم فنی اجرای یولدا v1

این خط مبنای اجرایی برای ظرفیت فعلی است. پنج هسته، دوازده مرز دامنه‌ای و قواعد CUS/PAY/WRK حفظ می‌شوند.

## استقرار و داده

برای مالک، مدل پیشنهادی و آزمون هر ۲۶ گروه، [ماتریس تطبیق](DATA-TRACEABILITY.md) را بخوان.

- **یک Django ماژولار** با دوازده Django app دامنه‌ای در یک واحد انتشار بک‌اند. فرانت مشتری و همکاران دو خروجی استاتیک مستقل دارند. Reverse proxy فرانت و API هر اپ را هم‌مبدأ منتشر می‌کند. Worker و scheduler در صورت نیاز عملیاتی، از همان کد و نسخه اجرا می‌شوند. CI/PR فعلاً روی GitHub است.
- **یک دیتابیس PostgreSQL برای هر محیط**. Development، Test، Staging در صورت ایجاد، و Production دسترسی و داده جدا دارند. جدول، migration و اختیار نوشتن متعلق به ماژول خود است. تراکنش مشترک در همین دیتابیس با فراخوانی سرویس دامنه مجاز است. نوشتن مستقیم در جدول ماژول دیگر مجاز نیست. طرح ۱۰ دیتابیس برای استقرار مستقل قبلی جای خود را به این خط مبنا می‌دهد.
- صف پایدار v1 با جدول Outbox در PostgreSQL و worker مبتنی بر پردازش Batch است. درج تغییر و Outbox در یک تراکنش انجام می‌شود. رکوردها با قفل ردیف و lease محدود claim شوند. پردازش خارجی خارج از قفل باشد. retry با backoff محدود، مصرف idempotent و وضعیت failure قابل بررسی ثبت شود. Redis، broker جدا یا OpenSearch به نیاز اندازه‌گیری‌شده وابسته‌اند. جست‌وجوی نسخهٔ اول با ایندکس PostgreSQL و نرمال‌سازی فارسی اجرا می‌شود. فایل نسخه از طریق رابط ذخیرهٔ خصوصی و با کنترل مجوز تحویل می‌شود.
- Tracking در Django/Python با دریافت مکان از PWA پیک در زمان مأموریت و نگهداری **آخرین موقعیت** در PostgreSQL شروع می‌شود. پیش‌فرض قابل تنظیم ارسال ۱۰ ثانیه و خواندن ۵ ثانیه است، فقط در جریان فعال و با backoff در خطا. نمونهٔ تکراری یا قدیمی آخرین موقعیت را عقب نمی‌برد. رابط پس از ۳۰ ثانیه آن را قدیمی نشان می‌دهد و پس از پایان مأموریت دسترسی زنده قطع می‌شود. آرشیو مسیر در v1 غیرفعال است. راهکار push یا حافظهٔ موقت پس از اندازه‌گیری بار بررسی شود.
- **Vite + React + TypeScript** با دو build مستقل و بسته‌های مشترک طراحی، کامپوننت و تایپ تولیدشدهٔ API. npm و lockfile در setup اولیه تثبیت شوند. Manifest، Service Worker و نشست هر اپ مستقل است. رفتار و ظاهر فرانت فعلی مبناست. نصب اجباری PWA مشتری طبق سند مربوط است.

## قرارداد REST v1

Customer و Worker در مسیرهای نسخه‌دار جدا هستند. هر اپ از نشست و مجوز سمت سرور استفاده می‌کند. تغییرات حساس به CSRF در نشست مبتنی بر Cookie نیاز دارند. URLهای زیر قرارداد پایه‌اند. query و schema تفصیلی هر عملیات پیش از پیاده‌سازی در OpenAPI همان ماژول ثبت می‌شود.

| دامنه | مسیر پایه و نمونهٔ عملیات |
|---|---|
| Identity | POST /api/v1/{customer,worker}/auth/otp/request و /verify، GET /session، POST /worker/session/active-role با پیشوند /api/v1 |
| Customer | GET/PATCH /api/v1/customer/profile، GET/POST /addresses، ثبت رضایت، نظر و امتیاز در منابع مالک |
| Merchant | GET /api/v1/customer/catalog، GET/PATCH /api/v1/worker/branches/{id}/inventory، بررسی نسخه در API همکار |
| Commerce | GET/PATCH /api/v1/customer/cart، POST /quotes، POST /reservations و /reservations/{id}/confirm در همان پیشوند |
| Order | POST/GET /api/v1/customer/orders، GET /orders/{id} و POST /orders/{id}/cancel تحت همان پیشوند |
| Payment | POST /api/v1/customer/orders/{id}/payment-attempts، GET /api/v1/customer/payment-attempts/{id}، callback جدا در مرز adapter |
| Operations | GET /api/v1/worker/order-queue، POST /api/v1/worker/orders/{id}/actions با نقش و scope |
| Delivery | GET /api/v1/worker/missions، POST /api/v1/worker/missions/{id}/actions |
| Tracking | POST /api/v1/worker/missions/{id}/location، GET /api/v1/customer/orders/{id}/tracking |
| Communication | GET /api/v1/{customer,worker}/notifications و فرمان‌های ارسال داخلی |
| Discovery | GET /api/v1/customer/search و /recommendations با پیشوند مشترک |
| Platform | مسیرهای مجزای /api/v1/worker/technical-config و /api/v1/worker/financial-config برای draft، validate، publish و rollback |

شناسه‌ها opaque، تاریخ در UTC با ISO 8601، مبلغ عدد صحیح با واحد صریح، خطا با code پایدار و correlation ID. برای ایجاد سفارش، پرداخت، رزرو و عملیات مالی کلید Idempotency-Key را در دامنهٔ actor و نوع عملیات ثبت کن. تکرار بدنهٔ یکسان همان نتیجه را می‌دهد. کلید تکراری با بدنهٔ متفاوت 409 می‌دهد. حالت نامشخص و نتیجهٔ قطعی پرداخت قواعد PAY جدا دارند. ورودی nullable، بازهٔ عدد، ترتیب هم‌زمان، scope و خطاهای پایدار در schema و آزمون هر ماژول ثبت شوند.

## رویدادهای داخلی

هر رویداد event_id، name، version، occurred_at، aggregate_id، aggregate_version، correlation_id و payload حداقلی دارد. قرارداد v1 از Workflowهای زیر آغاز می‌شود.

| ناشر | رویداد v1 | مصرف |
|---|---|---|
| Merchant | StockChanged | Discovery و مدل خواندنی کاتالوگ |
| Commerce | ReservationConfirmed | نمایش وضعیت رزرو و Communication |
| Payment | PaymentConfirmed، PaymentFailed، PaymentUncertain، RefundPosted | Order و جریان بررسی مالی |
| Order | OrderReadyForOps، OrderCancelled | Operations، تحویل و آزادسازی‌های وابسته |
| Delivery | MissionAssigned، ParcelDelivered | Order، Tracking و اعلان |
| Platform | TechnicalRulesPublished، FinancialRulesPublished | Commerce، Delivery، Discovery طبق نوع قاعده |

رویداد تغییر مالک داده را دور نمی‌زند. مصرف‌کننده باید رویداد تکراری و خارج از ترتیب را کنترل کند. رویداد پشتیبان جای کنترل وضعیت قطعی سفارش یا دفترکل را نمی‌گیرد.

## اتصال خارجی باقی‌مانده

API داخلی یولدا و قراردادهای تست از ابتدا طراحی می‌شوند. فقط اتصال API بیرونی باقی‌مانده بعد از آماده‌شدن ماژول اضافه می‌شود. نام آن در این تصمیم فرض نشده است. توسعه با interface و fake برای همان مرز انجام شود و fixture حالت موفق، خطا، timeout و نتیجهٔ نامشخص داشته باشد. موفقیت ساختگی در محیط عملیاتی مجاز نیست. برای اتصال واقعی، مستندات provider، آدرس محیط آزمون و دسترسی مجاز لازم‌اند.

## پذیرش

دو build مستقل و OpenAPI سازگار با فرانت، تست migration و PostgreSQL واقعی، تست تکرار عملیات و callback، تست رقابت پرداخت/موجودی، آزمون scope نقش‌ها، آزمون Tracking با موقعیت قدیمی و قطع مأموریت، و سنجش بار نسخهٔ اول پیش از پیشنهاد زیرساخت اضافی.
