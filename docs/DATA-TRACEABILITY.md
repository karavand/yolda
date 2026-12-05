# تطبیق داده‌های دیاگرام مادر با بک‌اند v1

[دیاگرام مادر](sources/MASTER_YOLDA_UNIFIED_SYSTEM_v0.9.mmd) و رجیسترهای CUS/PAY/WRK مبنای جریان‌ها هستند. این جدول ۱۴ گرهٔ بخش ۱۲ و ۱۲ گرهٔ بخش ۲۳ را پوشش می‌دهد. نام مدل‌ها پیشنهاد پیاده‌سازی‌اند. هر محیط یک PostgreSQL دارد. گروه تکرارشده از همان مدل و مالک استفاده می‌کند.

| گره | گروه دیاگرام | مسئولیت | مدل یا ذخیرهٔ پیشنهادی | آزمون پذیرش |
|---|---|---|---|---|
| DC | Customer Identity | Identity | CustomerAccount، OtpChallenge، Session | OTP یک‌بارمصرف و نشست متعلق به حساب باشد. |
| DW | Worker Identity | Identity | WorkerAccount، Session | تعلیق همکار نشست را ابطال کند. |
| DA | Addresses / Snapshots | Customer → Order | Address، OrderAddressSnapshot | ویرایش نشانی سفارش قبلی را تغییر ندهد. |
| DM | Merchants / Catalog / Stock | Merchant | Branch، CatalogItem، Stock | موجودی شعبه مستقل و در رقابت غیرمنفی باشد. |
| DO | Carts / Parent Orders / Suborders | Commerce → Order | Cart، Order، Suborder، OrderLine | تکرار Checkout همان سفارش را بدهد. |
| DR | Prescription / Pharmacy Review | Merchant | Prescription، PharmacyReview، فایل خصوصی | فقط داروخانهٔ مجاز دربارهٔ نسخه تصمیم بگیرد. |
| DB | Table Layout / Hold / Booking | Commerce | TableLayout، TableHold، Reservation | دو رزرو هم‌پوشان قطعی نشوند. |
| DP | Parcel / Recipient / Insurance | Delivery ← Platform | Parcel، RecipientSnapshot، InsuranceSelection و نسخهٔ سیاست | گیرنده ثبت شود و بیمه تا قرارداد عملیاتی غیرفعال بماند. |
| DD | Courier Missions / Tracking | Delivery → Geo & Tracking | Mission، Stop، LatestLocation در PostgreSQL | موقعیت قدیمی آخرین مکان را عقب نبرد و دسترسی بعد از پایان مأموریت قطع شود. |
| DF | Payments / Wallet Ledger / Settlement | Payment | PaymentAttempt، WalletEntry، Settlement | callback تکراری دوبار در دفترکل ثبت نشود. |
| DAI | Recommendation / Preferences / Feedback | Discovery ← Customer | Recommendation، Feedback، PersonalizationConsent | Discovery انصراف ثبت‌شده در Customer را رعایت کند. |
| DL | Points / Ratings / Referrals / VIP | Customer | PointsEntry، Review، Referral، VIP | امتیاز یک‌بار ثبت شود و نظر به خرید معتبر وصل باشد. |
| DCMS | CMS / Rules / Permissions / Versions | Platform + Identity | ConfigVersion، PublishAudit و مجوز در Identity | انتشار نسخه‌دار، با مجوز سمت سرور باشد. |
| DS | Notifications / Support / Audit | Communication + Operations + مالک رخداد | Notification، SupportCase، AuditEvent  | پیام تکراری کنترل شود و اقدام قابل انتساب باشد. |
| WD_ID | Worker Account / Identity Proof / Bank Verification | Identity + Payment | IdentityProof خصوصی، PayoutAccountVerification | مدرک فقط برای نقش مجاز و حساب تسویه هم‌نام باشد. |
| WD_ROLE | Roles / Active Role / Permissions / Scopes | Identity | RoleAssignment، ActiveRole، PermissionScope | منع صریح بر اجازه مقدم باشد. |
| WD_QUEUE | Operator Assignment / Calls / Escalation | Operations + Communication | OrderAssignment، CallOutcome، Escalation، CallDeliveryStatus | صف تکراری ایجاد نشود و دید اپراتور محدود بماند. |
| WD_BRANCH | Merchant Owner / Branch / Catalog / Inventory | Merchant | MerchantOwner، Branch، CatalogItem، Stock | دسترسی و موجودی بین شعبه‌ها جدا باشد. |
| WD_BOOK | 3D/2D Layout / Table / Hold / Check-in | Commerce | Layout2D/3D، TableHold، CheckIn | تغییر رزرو گزینهٔ قبلی را تا قطعیت حفظ کند. |
| WD_RX | Prescription Access / Pharmacy Decision / Audit | Merchant + Identity | Prescription، PharmacyReview، PrescriptionAccessAudit | تصمیم، مشاهده و ثبت دسترسی با مجوز آزموده شود. |
| WD_TASK | Courier Availability / Missions / Stops / Events | Delivery | CourierAvailability، Mission، Stop، MissionEvent | دو مأموریت فعال برای یک پیک ثبت نشود. |
| WD_PAY | POS Self-report / Payment Verification / Ledger | Payment + Delivery | PosReport، PaymentVerification، LedgerEntry | گزارش پیک به‌تنهایی پرداخت را قطعی نکند. |
| WD_RULE | Technical + Financial Rule Versions / Formulas | Platform | TechnicalRuleVersion، FinancialRuleVersion، Formula | سفارش قبلی با انتشار قواعد جدید دوباره قیمت‌گذاری نشود. |
| WD_CMS | CMS Pages / Blocks / Versions / Translations | Platform | CmsPage، Block، Translation، Version | اعتبارسنجی انتشار و بازگردانی نسخه آزموده شود. |
| WD_SETTLE | Payout Schedules / Approvals / Reconciliation | Payment | PayoutSchedule، SettlementApproval، Reconciliation | تسویه و سابقهٔ مغایرت به فروشنده یا پیک درست وصل شوند. |
| WD_LOG | Notifications / Support / Audit / Emergency | Communication + Operations + Platform + مالک رخداد | Notification، SupportCase، EmergencyIncident، EmergencyPolicy، AuditEvent | اختلال مسیر کنترل‌شده و ممیزی داشته باشد. توقف عادی سفارش جدید، سفارش جاری را قطع نکند. |

## مرزهای حساس

- Identity مدرک هویت و دسترسی به آن را مدیریت می‌کند. Payment وضعیت تأیید حساب بانکی و تسویه را ثبت می‌کند. کمینهٔ داده و مجوز اختصاصی اعمال شوند.
- Delivery اسنپ‌شات گیرنده و نسخهٔ انتخاب بیمه را ثبت می‌کند. Platform سیاست بیمه را نسخه‌بندی می‌کند. بیمه تا قرارداد عملیاتی غیرفعال است.
- Operations رخداد اضطراری را ثبت و ارجاع می‌دهد. Platform سیاست را نگه می‌دارد و ماژول مالک اقدام قطعی را انجام می‌دهد. خاموشی اضطراری از توقف عادی سفارش جدید جداست.
- ممیزی حساس append-only و دارای actor، زمان، scope و correlation ID است. هر دامنه مالک رخداد خودش است. دادهٔ حساس نسخه، هویت و بانک در payload لاگ ثبت نشود. دورهٔ نگهداری و حذف به سیاست مصوب وابسته است.
- Tracking آخرین موقعیت را در PostgreSQL نگه می‌دارد. آرشیو مسیر در v1 غیرفعال است. Discovery از ایندکس PostgreSQL استفاده می‌کند.
- پوشش این جدول در طراحی ثبت شده است. پوشش عملی به مدل، migration و نتیجهٔ آزمون هر برش وابسته است.
