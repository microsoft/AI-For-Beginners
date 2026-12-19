# پیش‌بررسی‌های مدل

دو بررسی کوچک که به مشارکت‌کننده کمک می‌کنند با شواهد تاریخ‌دار نشان دهد
که می‌توان از یک مدل در درس استفاده کرد. یکی را پیش از ادغام یا انتشار نمونه‌ای
که به مدل وابسته است اجرا کنید و خروجی آن را همراه درخواست pull نگه دارید.

| ابزار | به چه پرسشی پاسخ می‌دهد | فایل |
|---|---|---|
| پیش‌بررسی چرخهٔ عمر | آیا این مدل ابری، با همین نسخه، منطقه و نوع استقرار، شش ماه تقویمی پس از تاریخ بازبینی همچنان ارائه می‌شود؟ | `lifecycle_preflight.py` |
| پیش‌بررسی Foundry Local | آیا می‌توان از این نام مستعار Foundry Local در درسی روی ماشینی با SDK تثبیت‌شده استفاده کرد؟ | `foundry_local_preflight.py` |

هر دو ابزار فقط از کتابخانهٔ استاندارد Python استفاده می‌کنند. هر کدام مجموعه‌ای از
توابع ساده‌اند که تاریخ مرجع و داده‌ها را می‌گیرند و تصمیمی همراه با
دلایل برمی‌گردانند، به‌علاوهٔ یک رابط خط فرمان ساده. پیش‌بررسی چرخهٔ عمر دو فایل JSON را می‌خواند
که شما در اختیارش می‌گذارید و هیچ درخواست شبکه‌ای نمی‌فرستد. پیش‌بررسی Foundry Local فایل‌های کاتالوگ
ذخیره‌شده را می‌خواند؛ فقط بررسی اختیاری `--live` از SDK نصب‌شده استفاده می‌کند.
هیچ‌یک از ابزارها مدلی را بارگیری نمی‌کنند یا سرویس Foundry Local را راه‌اندازی نمی‌کنند.

| کد خروج | تصمیم | معنا |
|---|---|---|
| 0 | پذیرفته‌شده | همهٔ موارد از همهٔ قواعد گذشتند. |
| 1 | ردشده | حداقل یک قاعده، موردی را رد کرد. |
| 2 | اجرا نشد | هیچ‌چیز اثبات نشد: داده، ابزار یا ورود به سیستم وجود نداشت. این نه شکست است و نه تأیید. خط فرمانی که قابل تجزیه نباشد نیز با کد 2 خارج می‌شود. |

هر ابزار نتیجهٔ JSON را در stdout و خلاصه‌ای کوتاه را در stderr چاپ می‌کند. در
PowerShell کد خروج را از `$LASTEXITCODE`. `--output PATH` همچنین JSON را در یک فایل UTF-8 می‌نویسد
می‌خواند.

نتیجهٔ پذیرفته‌شده یک سابقهٔ تاریخ‌دار است، نه تضمین. ارائه‌دهندگان ممکن است
برنامهٔ زمانی را تغییر دهند، حتی با بازنشستگی اضطراری. پیش‌بررسی را دوباره
پیش از ادغام و انتشار، پس از آن هر ماه، و بلافاصله
پس از اعلامیهٔ چرخهٔ عمر اجرا کنید. عمداً هیچ فهرستی از مدل‌های «ایمن» وجود ندارد:
شواهد همان تصمیم است. پیش‌بررسی‌ها مجوزها، سهمیه،
اتصال‌ها یا پشتیبانی ابزار از سوی استقرار ابری را بررسی نمی‌کنند.

## اجرای آزمون‌ها

از ریشهٔ مخزن:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

آزمون‌ها به شبکه، اشتراک Azure یا Foundry Local نیاز ندارند. آن‌ها از
فایل‌های موجود در `fixtures/` و بدل‌های آزمایشی استفاده می‌کنند و اگر پیش‌بررسی اتصال شبکه‌ای باز کند،
شکست می‌خورند. در Python 3.10، 3.11، 3.12، 3.13، 3.14 و 3.15.2 موفق می‌شوند
(فقط در Windows و در 2026-12-12 اجرا شدند). بعضی آزمون‌ها پوشه‌های موقتی کوتاه‌عمر `scratch-*`
در کنار فایل‌های آزمون می‌نویسند و آن‌ها را حذف می‌کنند؛ اگر پس از اجرای
متوقف‌شده‌ای پوشه‌ای باقی ماند، آن را حذف کنید.

## پیش‌بررسی چرخهٔ عمر

### چه تصمیمی می‌گیرد

برای هر نمونهٔ منتشرشده، پیش‌بررسی ترکیب مدل، نسخهٔ دقیق،
مکان، نوع استقرار و سیاست ارتقا را می‌گیرد و با یک رکورد چرخهٔ عمر
مقایسه می‌کند. وابستگی‌های پنهان، (مانند ارزیاب، مدل ابزار، تعریف عامل یا
مسیریاب،) مشمول همین قواعد هستند و وابستگی‌ای که رد شود، نمونه را رد می‌کند. یک
نام استقرار یا متغیر محیطی هویت مدل نیست: مشخص کنید به چه چیزی resolve می‌شود.
بنویسید.

تاریخ برش برابر است با تاریخ مرجع به‌علاوهٔ شش ماه تقویمی، با محدودشدن به پایان
ماه: 2026-12-11 به 2027-06-11 و 2026-08-31 به 2027-02-28 می‌رسد. یک
نمونه فقط وقتی پذیرفته می‌شود که تاریخ‌های منسوخ‌شدن و بازنشستگی هر دو
اکیداً پس از تاریخ برش باشند. نقطهٔ عطفی در تاریخ برش رد می‌شود. پس از
بازنشستگی، درخواست‌ها به مدل برمی‌گردانند `410 Gone`.

این ابزار در صورت تردید رد می‌کند. ردشدن یکی از دو نوع زیر را دارد:

| نوع | زمان | کاری که مشارکت‌کننده می‌تواند انجام دهد |
|---|---|---|
| مستثناشده | شواهد می‌گویند مدل مناسب نیست: مرحلهٔ پیش‌نمایش، قدیمی، در حال منسوخ‌شدن، منسوخ‌شده یا بازنشسته؛ نقطهٔ عطفی در بازه؛ یا سیاست ارتقا یا استقراری که ممکن است به نسخه‌ای دیگر برسد. | مدل دیگری انتخاب کنید. |
| تأییدنشده | شواهد مفقود، قدیمی، متناقض یا مربوط به منطقه، نوع استقرار یا نسخه‌ای دیگر است، یا تاریخ صرفاً یک کران پایین است که پس از تاریخ برش قرار ندارد. | شواهد را اصلاح کنید یا فقط تمرین محلی را ارائه دهید. |

### کران‌های پایین و مراحل

یک رکورد می‌تواند تاریخی را به‌عنوان کران پایین مشخص کند، یعنی «نه زودتر از». کران پایین
که پس از تاریخ برش باشد پذیرفته می‌شود؛ کرانی که در تاریخ برش یا پیش از آن باشد تأییدنشده است، زیرا
معلوم نیست تاریخ واقعی دیرتر باشد. کران‌های پایین فقط زمانی مجازند که رکورد
می‌گوید `cloud` است `public` و `fine_tuned` است `false`باشد. اینکه یک
ناشر از چرخهٔ عمر استثنایی پیروی می‌کند یا نه، تصمیم بازبین است، نه تصمیم
ابزار.

کران پایین را صرفاً از محاسبات سیاست استنتاج نکنید. تاریخ بازنشستگی منتشرشدهٔ
نسخهٔ `gpt-5.2` مدل `2025-12-11` 2027-06-08 است؛ سه روز پیش از
تاریخ نسخه به‌علاوهٔ 18 ماه (2027-06-11)، بنابراین تاریخی که از
سیاست محاسبه شود ممکن است از تاریخ واقعی دیرتر باشد. کران پایین را فقط جایی ثبت کنید که
سندی آن را تضمین کند و نام آن سند را در شواهد بیاورید.

فقط `GenerallyAvailable` (یا `GA`) پذیرفته می‌شود. Models API همچنین ممکن است گزارش کند
`Stable`که پیش‌بررسی آن را تأییدنشده می‌داند: مرحله را در برنامهٔ زمانی
بازنشستگی تأیید و `GenerallyAvailable` آن را همراه شواهد ثبت کنید.

### ورودی‌ها

دو فایل JSON. نمونه‌های موجود در `fixtures/lifecycle/` همهٔ فیلدها را نشان می‌دهند.

موجودی یک شیء است که شامل فهرست `samples` است (فهرست ساده نیز پذیرفته می‌شود)، با یک
ورودی برای هر نمونهٔ منتشرشده:

| فیلد | معنا |
|---|---|
| `sample_path` | فایل دفترچه، اسکریپت یا درس که از مدل استفاده می‌کند. |
| `publisher` | اختیاری. ناشر مدل. |
| `model` | نام مدل، همان‌طور که ناشر ارائه می‌کند. |
| `version` | نسخهٔ دقیق بازبینی‌شده. `latest`, `default`, `auto` و مقدار خالی رد می‌شوند. |
| `location` | منطقهٔ Azure مربوط به استقرار. |
| `deployment_type` | SKU استقرار، برای مثال `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` نیز پذیرفته می‌شود). سیاستی که بتواند استقرار را به نسخه‌ای دیگر منتقل کند رد می‌شود. |
| `resolved_version` | اختیاری. نسخه‌ای که استقرار اکنون ارائه می‌دهد. مقداری متفاوت از `version` به‌عنوان نام مستعار جابه‌جاشده رد می‌شود. |
| `dependencies` | اختیاری. وابستگی‌های پنهان، هرکدام شامل `role` و همان فیلدهای ترکیب، برای مثال مدل ارزیاب. |

داده‌های چرخهٔ عمر شیئی است که شامل فهرست `records` است (فهرست ساده نیز پذیرفته می‌شود)
و `authenticated`:

| فیلد | معنا |
|---|---|
| `model`, `version`, `location`, `deployment_type` | ترکیبی که رکورد توصیف می‌کند. رکوردی برای منطقه یا نوع استقرار دیگر، برای این مورد شواهد محسوب نمی‌شود. |
| `cloud`, `fine_tuned` | برای مجازبودن کران پایین، هر دو مورد لازم‌اند: `public` و `false`. |
| `stage` | `GenerallyAvailable` یا `GA` پذیرفته می‌شود. `Preview` و `Legacy` مستثنا هستند؛ همچنین `Deprecating`, `Deprecated` و `Retired`. |
| `deprecation_date`, `retirement_date` | تاریخی مانند `2027-06-08` یا تاریخ و زمان. مقدار مفقود یا نامعتبر تأییدنشده است. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` وقتی تاریخ فقط یک کران پایین باشد. |
| `deprecation_evidence`, `retirement_evidence` | متنی که می‌گوید هر تاریخ از کجا آمده است. الزامی. |
| `sources` | حداقل یک منبع: پیوند مستندات یا فرمانی که اجرا شده است. |
| `checked_utc` | تاریخ UTC که داده‌ها خوانده شده‌اند. اگر بررسی بیش از یک ماه تقویمی از تاریخ مرجع قدیمی‌تر باشد، کهنه محسوب می‌شود. |
| `authenticated` | اظهارشده از سوی خود: پیش‌بررسی نمی‌تواند آن را بررسی کند. `false` یعنی داده‌ها بدون ورود به سیستم صادر شده‌اند؛ این مدرک نیست و اجرای پیش‌بررسی اجرا نمی‌شود. |

### اجرا

از `--reference-date` برای یکسان‌ماندن خروجی در همهٔ روزها استفاده کنید؛ آن را حذف کنید
تا از تاریخ امروز بر مبنای UTC استفاده شود.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

موجودی رگرسیون شامل `gpt-5.2` نسخهٔ `2025-12-11`, `gpt-4o-mini`
نسخهٔ `2024-07-18` و یک مدل Mistral است که منسوخ‌شدنش فقط در پانوشت
برنامهٔ زمانی آمده است. هر سه در آن تاریخ رد می‌شوند:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

داده‌هایی که بدون ورود به سیستم صادر شده‌اند، مدرک نیستند. اجرا انجام
نمی‌شود و هیچ درخواست شبکه‌ای نمی‌فرستد:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

برای بازبینی نمونه‌های خودتان، همان فرمان را به فایل‌های خودتان بدهید:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

موجودی خالی، فایل مفقود یا ناخوانا و فایل چرخهٔ عمر بدون
رکورد نیز اجرا نمی‌شوند، زیرا چیزی بررسی نشده است.

### خواندن نتیجه

هر نمونه در فهرست JSON، `review_records` یک رکورد بازبینی می‌گیرد. رکورد را در
درخواست pull جای‌گذاری کنید.

| فیلد رکورد بازبینی | کلید JSON |
|---|---|
| مسیر نمونه | `sample_path` |
| مدل و نسخه | `model`, `version` و `resolved_version` |
| مکان | `location` و `deployment_type` |
| مرحله | `stage` |
| شواهد مربوط به هر دو نقطهٔ عطف | `deprecation.evidence` و `retirement.evidence`، هرکدام همراه با `date` و `basis` (`exact` یا `lower_bound`) |
| منابع | `sources` |
| تاریخ بررسی UTC | `checked_utc` |
| بازبین | `reviewer` |
| تاریخ برش | `cutoff` |
| تصمیم | `decision`, `rejection_kind` و `reasons` |
| بازبینی بعدی | `next_review`: یک ماه پس از تاریخ مرجع، یا زودتر اگر نقطهٔ عطفی در آستانهٔ ورود به بازه باشد. فقط نمونهٔ پذیرفته‌شده چنین تاریخی دارد. |

کلید سطح بالا `network_calls` همیشه `0`است. این یک مقدار ثابت است، نه یک
اندازه‌گیری: آزمون‌های محافظتی بررسی می‌کنند که هیچ‌یک از ابزارها ماژول شبکه‌سازی را وارد نکنند
و اینکه اجرا هیچ سوکتی باز نکند.

### گردآوری داده‌ها به‌صورت فقط‌خواندنی

از منابع فقط‌خواندنی استفاده کنید و نامشان را در `sources`:

- برنامهٔ زمانی بازنشستگی مدل و سیاست بازنشستگی در Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  و
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- فهرست منطقه‌ای مدل‌ها (Models - List، API 2024-10-01)، که گزارش می‌کند
  `lifecycleStatus` و `deprecation.inference`، تاریخ بازنشستگی:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  پرس‌وجوی Azure CLI `az cognitiveservices model list --location <region>`
  فرادادهٔ مدل‌های منطقه‌ای را می‌خواند. ساختار خروجی آن برای این
  ابزار تأیید نشده است؛ بنابراین مقادیر را دستی در JSON کپی کنید و فرمان را به‌عنوان
  منبع نام ببرید.

طبق مرجع مجوزهای Learn، فهرست‌کردن مدل‌ها به
`Microsoft.CognitiveServices/locations/models/read` و فهرست‌کردن استقرارها به
نیاز دارد `Microsoft.CognitiveServices/accounts/deployments/read`. نقش داخلی
Reader مجوز `*/read` را در صفحهٔ کنترل دارد، بنابراین هر دو مورد را پوشش می‌دهد. این اطلاعات
از مستندات گرفته شده است؛ روی اشتراکی اجرا نشده است.

هرگز کلید، توکن، شناسهٔ tenant یا اشتراک، یا نقطهٔ پایانی را در این فایل‌ها قرار ندهید.
آزمون‌ها فایل‌های این پوشه را برای GUIDها، مسیرهای منابع Azure و
نام میزبان‌های نقطهٔ پایانی، توکن‌های bearer، رشته‌های شبیه کلید و مسیرهای نمایهٔ کاربر
اسکن می‌کنند، اما نمی‌توانند فایل‌های خودتان را اسکن کنند.

### اعتبارسنجی یک استقرار مشترک (مدرسان)

استقرار مشترک، استقراری است که کلاس از طریق اتصال پروژه یا
دروازه به آن دسترسی دارد. این مراحل فقط فراداده را می‌خوانند:

1. نام مدل، نسخه و ناشر استقرار را بخوانید (`properties.model`),
   SKU آن (`sku.name`) و گزینه ارتقای آن (`properties.versionUpgradeOption`).
   مرجع فهرست استقرارها (API 2024-10-01) آن‌ها را شرح می‌دهد:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   فرمان Azure CLI برای فهرست‌کردن استقرارها در اینجا تأیید نشده است.
2. یک ورودی موجودی بنویسید. `deployment_type` نام SKU است. مقدار
   نسخه‌ای را که بررسی کرده‌اید در `version` و نسخه‌ای را که استقرار اکنون ارائه می‌کند
   در `resolved_version`قرار دهید؛ عدم تطابق رد می‌شود. سیاست ارتقا باید
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` باشد و
   `OnceCurrentVersionExpired` می‌تواند استقرار را به نسخه دیگری منتقل کند، و
   برای استقراری که نسخه صریحی ندارد، یک مقدار پیش‌فرض تعیین می‌شود که ممکن است تغییر کند.
3. وابستگی‌های پنهان را فهرست کنید (ارزیاب‌ها، مدل‌های ابزار، تعریف‌های عامل،
   مسیریاب‌ها) را `dependencies`.
4. اگر اتصال پروژه یا درگاهی در برابر مدل قرار دارد، بررسی کنید
   هر دو سمت و نسخه واقعی پشتیبان را. اتصالِ کارکرده به معنی تأیید مدل
   نیست.
5. پس از هر تغییر نسخه، منطقه یا SKU، پس از دریافت اطلاعیه ارائه‌دهنده و هر ماه، بررسی پیش از اجرا را دوباره انجام دهید.
   اطلاعیه ارائه‌دهنده، و هر ماه.

## بررسی پیش از اجرای Foundry Local

### مواردی که بررسی می‌کند

بررسی‌ها به این ترتیب اجرا می‌شوند. Python و SDK از محیط می‌آیند، بررسی‌های
کاتالوگ از دو فایل کاتالوگ ذخیره‌شده، و آزمون از یک اجرای زنده:

1. نسخه Python از 3.11 تا 3.14 است؛ محدوده SDK تثبیت‌شده.
2. نسخه نصب‌شده `foundry-local-sdk` دقیقاً همان نسخه تثبیت‌شده است.
3. نام مستعار در کاتالوگ وجود دارد. هیچ مدل دیگری جایگزین نمی‌شود.
4. نام مستعار و گونه CPU آن از منبع `Public` با مجوز
   `apache-2.0` یا `MIT` می‌آیند و گونه CPU اندازه دانلود را مشخص می‌کند. اندازه
   گزارش می‌شود تا یادگیرنده بتواند پیش از هر دانلود آن را ببیند.
5. برای درس عامل، پرچم فراخوانی ابزار در کاتالوگ باید درست باشد. پرچم نادرست
   و نیز پرچمی که کاتالوگ گزارش نکرده باشد، هر دو موجب عدم واجدشرایط‌بودن می‌شوند.
6. آزمون موفق می‌شود. پذیرش یک مدل بر اساس عملکرد آن است، نه یک پرچم: ممکن است مدل
   پرچم را درست گزارش کند و بااین‌حال در رفت‌وبرگشت ابزار شکست بخورد. یک درس گفت‌وگو
   به پاسخ کوتاه نیاز دارد و یک درس عامل به رفت‌وبرگشت ابزار.

بدون `--live` آزمونی انجام نمی‌شود؛ بنابراین بهترین نتیجه NOT EXECUTED است
(`probe_not_run`، یا `sdk_not_installed` وقتی SDK نصب نشده باشد). فقط آزمون موفق
به ACCEPTED منجر می‌شود. ردشدن همیشه بر دلیل NOT EXECUTED اولویت دارد و هر دو
فهرست می‌شوند.

در اینجا نام مستعارِ ناموجود موجب رد می‌شود. در یک درس، نام مستعار را هنگام
اجرا در کد پیدا کنید و با پیامی روشن از آن صرف‌نظر کنید؛ هرگز مدل دیگری را جایگزین نکنید.

### ذخیره کاتالوگ

این ابزار کاتالوگ را از دو فایلی می‌خواند که با CLI مربوط به Foundry Local ذخیره شده‌اند:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

اجرای نخست آن CLI سرویس Foundry Local را راه‌اندازی می‌کند و ممکن است ارائه‌دهندگان
اجرا را دانلود کند. بررسی پیش از اجرا هرگز CLI را اجرا نمی‌کند. Windows PowerShell 5.1
هنگام تغییرمسیر خروجی با `>`فایل را با کدگذاری UTF-16 می‌نویسد؛ ابزار فقط UTF-8 را می‌خواند و به‌جای حدس‌زدن،
`catalog_unreadable` گزارش می‌دهد.

### اجرای آن

یک درس عامل با نام مستعاری که پرچم کاتالوگ آن نادرست است:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

تاریخ بررسی، تاریخ امروز به وقت UTC است. این دستگاه Foundry Local ندارد؛ بنابراین
ردشدن در کنار دلیل NOT EXECUTED فهرست می‌شود. نام مستعاری که از
همه بررسی‌های کاتالوگ سربلند بیرون بیاید، اما در دستگاهی بدون Foundry Local باشد، NOT EXECUTED است؛ این
هرگز به معنی شکست یا دانلود نیست:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python و SDK

| Python | SDK نصب‌شده | نتیجه |
|---|---|---|
| 3.11 تا 3.14 | `foundry-local-sdk` 2.4.1 | بررسی‌های کاتالوگ را ادامه دهید. |
| 3.11 تا 3.14 | هر نسخه دیگری | REJECTED، `sdk_outside_pin`. |
| 3.11 تا 3.14 | هیچ‌کدام | NOT EXECUTED، `sdk_not_installed`. |
| 3.15 یا بالاتر، یا کمتر از 3.11 | هر چیزی | REJECTED، `python_version_unsupported`. |

نسخه SDK را در requirements درس به این شکل تثبیت کنید:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

بسته‌های wheel نسخه‌های 2.4.1 و 2.5.0، مقدار `Requires-Python: <3.15,>=3.11`را اعلام می‌کنند. بدون نشانگر
، pip در Python 3.15 بی‌سروصدا به خط نسخه قدیمی 1.2.x می‌رسد (نسخه 1.2.4
مشاهده شد) به‌جای آن‌که خطا بدهد. با وجود این نشانگر، pip با خطای روشن متوقف می‌شود. هرگز
`pip install foundry-local`را اجرا نکنید: این نام یک جای‌نگهدار نامرتبطِ شخص ثالث است.
از منبع بسته تأییدشده سازمان خود نصب کنید. بررسی پیش از اجرا از
pip سخت‌گیرانه‌تر است `==`: نسخه پیش‌انتشار، پس‌انتشار یا محلی مانند
`2.4.1+cpu` ، `sdk_outside_pin`.

آزمون‌های سریع ثبت‌شده هنگام انتخاب نسخه تثبیت‌شده نشان دادند که جریان
ابزار آب‌وهوا با `qwen2.5-0.5b` در SDKهای 2.2.1، 2.3.0، 2.3.1، 2.4.0
و 2.4.1 درست پاسخ می‌دهد و SDK 2.5.0 آن را نمی‌پذیرد. پیش از تغییر نسخه تثبیت‌شده،
آزمون زنده را اجرا کنید.

### آزمون زنده

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

با `--live` و بدون فایل‌های کاتالوگ، فهرست نام‌های مستعار و گونه‌ها از SDK
نصب‌شده می‌آیند. اگر هر دو فایل کاتالوگ موجود باشند، فایل‌ها کاتالوگ را فراهم می‌کنند و SDK
فقط برای آزمون استفاده می‌شود. `--cache-dir` SDK را به حافظه پنهان مدل هدایت می‌کند.

- گونه باید از پیش در حافظه پنهان محلی باشد. از گونه‌ای که در حافظه پنهان نیست
  صرف‌نظر می‌شود (NOT EXECUTED، `probe_skipped`) و هرگز دانلود نمی‌شود.
- درس گفت‌وگو با پاسخی شامل ۱ تا ۴۰ واژه موفق می‌شود.
- درس عامل با یک ابزار فقط‌خواندنی، رفت‌وبرگشتی موفق دارد،
  `lookup_course_topic`: مدل باید ابزار را فراخوانی کند، از نام درست و
  آرگومان‌های معتبر استفاده کند، جست‌وجو باید موضوع را پیدا کند و پاسخ نهایی باید
  از نتیجه استفاده کند.
- متن خطای آزمون به ۵۰۰ نویسه کوتاه می‌شود. ممکن است شامل مسیرهای محلی باشد، بنابراین
  پیش از هم‌رسانی آن را بخوانید.
- بررسی پیش از اجرا هرگز توابع SDK را که مدلی را دانلود می‌کنند یا
  ارائه‌دهندگان اجرا را دریافت می‌کنند، مدل را ثبت می‌کنند یا سرویس وبی را راه‌اندازی می‌کنند، فراخوانی نمی‌کند. اگر
  هر یک از آن نام‌ها در کد دیده شود، آزمون شکست می‌خورد.
- مسیر زنده هنوز با SDK واقعی اجرا نشده است. بخش پایانی این فایل را ببینید.

### چرخه عمر مدل محلی

هیچ سیاستی برای چرخه عمر یا بازنشستگی Foundry Local پیدا نشد. در درخواست ادغام، همراه با تاریخ و منابعی که بررسی کرده‌اید، عبارت «اطلاعیه‌ای
پیدا نشد» را ثبت کنید و پیش از انتشار و هر ماه دوباره بررسی کنید. بررسی پیش از اجرا نمی‌تواند این کار را برای
شما انجام دهد. فقط می‌تواند متوجه شود که یک نام مستعار از کاتالوگ حذف شده است
را. (`alias_missing`).

یک `phi-3` نام مستعار این هشدار را اضافه می‌کند `older_family`: در نمونه‌های جدید، خانواده جدیدتری را ترجیح دهید.
این ترجیحی برای تازه‌بودن است، نه اطلاعیه بازنشستگی؛ هشدار
هرگز تصمیم را تغییر نمی‌دهد.

## قواعد و آزمون‌های آن‌ها

برای هر قاعده، دلیل NOT EXECUTED و هشدار، آزمونی با نام `test_` به‌علاوه
کد آن وجود دارد. آزمون حفاظتی در `tests/test_guards.py` وقتی این جدول‌ها و
کد با هم ناسازگار باشند، شکست می‌خورد.

### قواعد چرخه عمر

| قاعده | نوع | معنای آن | آزمون |
|---|---|---|---|
| `inventory_incomplete` | تأییدنشده | مسیر نمونه، مدل، مکان یا نوع استقرار مشخص نشده است. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | تأییدنشده | نسخه خالی، latest، default یا auto است، نه نسخه دقیق بررسی‌شده. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | مستثناشده | نسخه‌ای که استقرار به آن می‌رسد با نسخه بررسی‌شده متفاوت است. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | مستثناشده | سیاست ارتقا می‌تواند استقرار را به نسخه دیگری منتقل کند. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | تأییدنشده | هیچ سیاست ارتقایی ثبت نشده است. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | تأییدنشده | هیچ سابقه چرخه عمری برای مدل و نسخه وجود ندارد. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | تأییدنشده | سوابق مربوط به مکان دیگری هستند؛ بنابراین برای این مکان هیچ مدرکی وجود ندارد. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | تأییدنشده | سوابق مربوط به نوع استقرار دیگری هستند؛ بنابراین برای این نوع هیچ مدرکی وجود ندارد. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | تأییدنشده | دو سابقه برای یک ترکیب یکسان، درباره مرحله یا تاریخ‌ها اختلاف دارند. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | مستثناشده | مرحله پیش‌نمایش است. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | مستثناشده | مرحله قدیمی و منسوخ است. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | مستثناشده | مرحله در حال منسوخ‌شدن، منسوخ‌شده یا بازنشسته است. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | تأییدنشده | مرحله به‌طور عمومی در دسترس نیست و از مراحلی هم نیست که بررسی پیش از اجرا بشناسد (برای مثال Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | تأییدنشده | تاریخ منسوخ‌شدن وجود ندارد یا تاریخ معتبری نیست. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | تأییدنشده | تاریخ بازنشستگی وجود ندارد یا تاریخ معتبری نیست. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | مستثناشده | تاریخ منسوخ‌شدن در روز برش یا پیش از آن است (اگر تاریخ یک حد پایین باشد، تأییدنشده). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | مستثناشده | تاریخ بازنشستگی در روز برش یا پیش از آن است (اگر تاریخ یک حد پایین باشد، تأییدنشده). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | تأییدنشده | حد پایین فقط برای ابر عمومی و مدلی معتبر است که ریزتنظیم نشده باشد. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | تأییدنشده | برای یک نقطه عطف، مدرکی وجود ندارد که نشان دهد تاریخ آن از کجا آمده است. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | تأییدنشده | در سابقه هیچ منبعی فهرست نشده است. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | تأییدنشده | تاریخ بررسی UTC وجود ندارد، تاریخ معتبری نیست یا از تاریخ مرجع دیرتر است. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | تأییدنشده | تاریخ بررسی بیش از یک ماه تقویمی از تاریخ مرجع قدیمی‌تر است. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | مستثناشده، یا اگر وابستگی | یک وابستگی پنهان (ارزیاب، مدل ابزار، تعریف عامل، مسیریاب) از همان قواعد پیروی نکرده باشد، تأییدنشده | `LifecycleRuleTests.test_ineligible_dependency` |

### چرخه عمر: NOT EXECUTED

| دلیل | نوع | معنای آن | آزمون |
|---|---|---|---|
| `no_inventory` | اجرا نشده | در موجودی هیچ نمونه منتشرشده‌ای فهرست نشده است؛ بنابراین چیزی بررسی نشده است. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | اجرا نشده | هیچ سابقه چرخه عمری وجود ندارد؛ بنابراین مدرکی نمی‌توان ارائه کرد. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | اجرا نشده | داده‌های چرخه عمر بدون ورود به سیستم صادر شده‌اند؛ بنابراین مدرک محسوب نمی‌شوند. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | اجرا نشده | یک فایل داده وجود ندارد، JSON با کدگذاری UTF-8 نیست یا ساختار نادرستی دارد. | `LifecycleNotExecutedTests.test_data_unreadable` |

### قواعد Foundry Local

| قاعده | نوع | معنای آن | آزمون |
|---|---|---|---|
| `python_version_unsupported` | ردشده | نسخه Python خارج از محدوده 3.11 تا 3.14، یعنی محدوده SDK تثبیت‌شده، است. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ردشده | نسخه foundry-local-sdk نصب‌شده دقیقاً همان نسخه تثبیت‌شده نیست. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ردشده | نام مستعار در کاتالوگ وجود ندارد. هیچ مدل دیگری جایگزین نمی‌شود. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ردشده | سابقه نام مستعار یا گونه CPU آن از منبع Public نیست. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ردشده | مجوز وجود ندارد یا apache-2.0 یا MIT نیست. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ردشده | نام مستعار گونه CPU ندارد. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ردشده | گونه CPU اندازه دانلود را مشخص نمی‌کند. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | رد شد | درس عامل به فراخوانی ابزار نیاز دارد و پرچم کاتالوگ false است. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | رد شد | درس عامل به فراخوانی ابزار نیاز دارد و کاتالوگ فاقد پرچم است. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | رد شد | آزمون اجرا شد و مدل از آن سربلند بیرون نیامد، فارغ از مقدار پرچم. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: اجرا نشد

| دلیل | نوع | معنا | آزمون |
|---|---|---|---|
| `sdk_not_installed` | اجرا نشد | foundry-local-sdk نصب نیست، بنابراین Foundry Local در این محیط وجود ندارد. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | اجرا نشد | دادهٔ کاتالوگ ارائه نشده است. هر دو فایل کاتالوگ را بدهید یا از --live استفاده کنید. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | اجرا نشد | یک فایل کاتالوگ وجود ندارد، UTF-8 JSON نیست یا ساختار نادرستی دارد. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | اجرا نشد | آزمون زنده درخواست نشده است. --live را همراه با گونهٔ ذخیره‌شده در حافظهٔ نهان ارائه کنید. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | اجرا نشد | گونه در حافظهٔ نهان مدل محلی نیست؛ این بررسی مقدماتی چیزی دانلود نمی‌کند. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | اجرا نشد | نتوانستیم محیط اجرای زنده را باز کنیم. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: هشدارها

| هشدار | نوع | معنا | آزمون |
|---|---|---|---|
| `older_family` | هشدار | خانوادهٔ phi-3 قدیمی‌تر است؛ نمونه‌های جدید باید خانواده‌ای جدیدتر را ترجیح دهند. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | هشدار | آزمون به پایان رسید، اما بستن SDK با خطا مواجه شد. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## موارد دیگر و آزمون‌هایشان

| مورد | آزمون |
|---|---|
| یک ترکیب واجدشرایط و مستند که هر دو نقطهٔ عطف آن دیرتر باشند، پذیرفته می‌شود | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| نقطهٔ عطفی که در تاریخ برش باشد رد می‌شود | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| حد پایینِ یک روز پس از تاریخ برش پذیرفته می‌شود | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| اگر هر یک از نقطه‌های عطف در بازه باشد، نمونه رد می‌شود | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| تاریخ برش به آخر ماه محدود می‌شود | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` نسخهٔ 2025-12-11 که در 2027-06-08 بازنشسته می‌شود | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` نسخهٔ 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| منسوخ‌شدنی که فقط در پانویس نشان داده شده است | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| هر دادهٔ آزمونِ رد، قاعدهٔ مخصوص به خود را فعال می‌کند | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| اگر یک ارزیاب از قبل منسوخ شده باشد، نمونه را رد می‌کند | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| خروجی‌گیری بدون احراز هویت اجرا نمی‌شود | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| هر نتیجهٔ چرخهٔ عمر، صفر فراخوانی شبکه را گزارش می‌کند | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| درس گفت‌وگویی فقط پس از موفقیت در آزمون پذیرفته می‌شود | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| درس عامل فقط پس از موفقیت در رفت‌وبرگشت ابزار پذیرفته می‌شود | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| در دستگاهی بدون Foundry Local، اجرا نمی‌شود و چیزی باز نمی‌شود | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| اجرای زنده گونه‌ای را که در حافظهٔ نهان نیست دست‌کاری نمی‌کند | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## داده‌های نمونه

همهٔ داده‌های نمونه، JSON آفلاین هستند و یک `description`در بر ندارد. هیچ‌کدام شامل مستأجر،
اشتراک، نام استقرار، کلید یا نقطهٔ پایانی نیستند.

| دادهٔ نمونه | محتوا |
|---|---|
| `lifecycle/records.json` | سوابق چرخهٔ عمر. فایلِ `gpt-5.2`, `gpt-4o-mini` و `mistral-document-ai-2512` سوابق، مقادیری را نگه می‌دارند که از فهرست مدل‌های منطقه‌ای و برنامهٔ بازنشستگی در 2026-12-11 خوانده شده‌اند (این `gpt-5.2` منسوخ‌شدن یک حد پایین است). هر `example-*` رکورد SYNTHETIC است. |
| `lifecycle/records_unauthenticated.json` | تلاش برای خروجی‌گیری بدون ورود به سیستم. |
| `lifecycle/inventory_eligible.json` | نمونه‌های SYNTHETIC که در 2026-12-11 پذیرفته می‌شوند. |
| `lifecycle/inventory_regression.json` | سه نمونهٔ رگرسیون که هر سه در 2026-12-11 رد می‌شوند. |
| `lifecycle/inventory_rejections.json` | نمونه‌های SYNTHETIC که هرکدام یک قاعده را فعال می‌کنند. |
| `lifecycle/inventory_empty.json` | نمونه‌ای وجود ندارد: اجرا نشد. |
| `foundry_local/aliases.json` | ساختارِ `foundry model list -o json`: نه رکورد کپی‌شده از یک خروجی واقعی و سه رکورد SYNTHETIC `example-*` برای قواعد منبع، مجوز و اندازه. |
| `foundry_local/variants.json` | ساختارِ `foundry model list --variants -o json`، با همان تفکیک میان موارد واقعی و SYNTHETIC. |
| `foundry_local/environments.json` | ترکیب‌های مشخص‌شدهٔ Python و SDK، از جمله Python 3.15 و SDKهای نسخهٔ 2.5.0 و 1.2.4. این‌ها توصیف هستند، نه مفسرهای واقعی. |
| `foundry_local/probe_results.json` | نتایج آزمون کاوشگر که به‌عنوان بدل آزمون استفاده شده‌اند. دو شکست از SDK 2.5.0 ثبت شده‌اند؛ ساختارهای موفق و ذخیره‌نشده در حافظهٔ نهان به‌صورت ساختگی ایجاد شده‌اند. |

مسیرهای فهرست‌ها جای‌نگهدار هستند و به فایل‌هایی در این مخزن اشاره نمی‌کنند.
تاریخ‌های رکوردهای واقعی در 2026-12-11 خوانده شده‌اند و به‌مرور کهنه می‌شوند: آن‌ها را
پیش از اتکا به آن‌ها برای تصمیمی تازه، از منابع به‌روزرسانی کنید.

## مواردی که راستی‌آزمایی نشدند

- آزمون زندهٔ Foundry Local روی یک SDK واقعی اجرا نشده است. آزمون‌ها
  آن را فقط از طریق یک SDK ساختگی می‌آزمایند (`tests/_fake_sdk.py`).
- راستی‌آزمایی نشده که مقداردهی اولیهٔ SDK یا فهرست‌کردن کاتالوگ آن باعث ایجاد
  درخواست‌های شبکه می‌شود یا نه. فرض کنید `--live` ممکن است از شبکه استفاده کند.
- چگونگی نگاشت کاتالوگ SDK به منبع `Public` راستی‌آزمایی نشده است. در یک
  اجرای ثبت‌شده، SDK تعداد 52 نام مستعار را فهرست کرد، درحالی‌که CLI تعداد 53 مورد را نشان داد، بدون
  `deepseek-r1-1.5b`. کاتالوگ زنده آن نام مستعار را به‌صورت `alias_missing` و یک خروجی‌گیری از
  CLI به‌صورت `no_cpu_variant`گزارش می‌کند. هر دو رد می‌شوند.
- ساختار خروجیِ `az cognitiveservices model list` و فرمانی که
  استقرارها را فهرست می‌کند، راستی‌آزمایی نشده است.
- شکست‌های ثبت‌شده با SDK 2.5.0 رخ داده‌اند، نه نسخهٔ تثبیت‌شدهٔ 2.4.1. آزمونِ
  `lookup_course_topic` کاوشگر روی نسخهٔ 2.4.1 اجرا نشده است.
- فرض بر این است که برای هر نام مستعار یک گونهٔ CPU وجود دارد: نخستین مورد فهرست‌شده.
- تاریخ و ساعت بدون جابه‌جایی زمانی، به‌عنوان UTC خوانده می‌شود.
- آزمون‌های حفاظتی آژیر خطرند، نه اثبات. آن‌ها واردسازی‌ها و نام‌ها را بررسی می‌کنند و
  نمی‌توانند نشان دهند که هیچ مسیر اجرایی به شبکه نمی‌رسد.
- آزمون‌ها فقط روی Windows و با Python نسخه‌های 3.10 تا 3.15.2 اجرا شدند. مورد Python 3.15 در
  آزمون مقدماتی Foundry Local با محیطی توصیف‌شده بررسی می‌شود،
  نه با SDK روی مفسر واقعی 3.15، زیرا SDK تثبیت‌شده از نسخهٔ 3.15
  پشتیبانی نمی‌کند.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->