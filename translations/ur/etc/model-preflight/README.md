# ماڈل کی پیشگی جانچ

دو مختصر جانچیں جو معاون کو تاریخ کے ساتھ ثبوت دکھانے میں مدد دیتی ہیں کہ
کسی ماڈل کو سبق میں استعمال کیا جا سکتا ہے۔ ماڈل پر منحصر نمونے کے
ضم یا شائع ہونے سے پہلے ان میں سے ایک چلائیں، اور اس کا نتیجہ پل ریکویسٹ کے ساتھ محفوظ رکھیں۔

| ٹول | یہ کس سوال کا جواب دیتا ہے | فائل |
|---|---|---|
| لائف سائیکل کی پیشگی جانچ | کیا یہ کلاؤڈ ماڈل، عین اسی ورژن، ریجن اور تعیناتی کی قسم میں، جائزے کی تاریخ سے چھ تقویمی ماہ بعد بھی دستیاب ہوگا؟ | `lifecycle_preflight.py` |
| Foundry Local کی پیشگی جانچ | کیا پن کردہ SDK والی مشین پر Foundry Local کے اس عرف کو سبق میں استعمال کیا جا سکتا ہے؟ | `foundry_local_preflight.py` |

دونوں ٹول صرف Python کی معیاری لائبریری استعمال کرتے ہیں۔ ہر ٹول عام
فنکشنز کا مجموعہ ہے جو حوالہ جاتی تاریخ اور ڈیٹا لیتے ہیں اور وجوہات سمیت
فیصلہ واپس کرتے ہیں، نیز ایک سادہ کمانڈ لائن بھی ہے۔ لائف سائیکل کی پیشگی جانچ دو JSON فائلیں پڑھتی ہے
جو آپ اسے دیتے ہیں اور نیٹ ورک سے کوئی رابطہ نہیں کرتی۔ Foundry Local کی پیشگی جانچ
محفوظ کردہ کیٹلاگ فائلیں پڑھتی ہے؛ صرف اختیاری `--live` پروب نصب شدہ SDK استعمال کرتا ہے۔
کوئی بھی ٹول ماڈل ڈاؤن لوڈ نہیں کرتا اور نہ ہی Foundry Local سروس شروع کرتا ہے۔

| ایگزٹ کوڈ | فیصلہ | مطلب |
|---|---|---|
| 0 | ACCEPTED | ہر شے نے ہر اصول پر پورا اترا۔ |
| 1 | REJECTED | کم از کم ایک اصول نے کسی شے کو مسترد کیا۔ |
| 2 | NOT EXECUTED | کچھ بھی ثابت نہیں ہوا: ڈیٹا، ٹولنگ یا سائن اِن موجود نہیں تھا۔ یہ ناکامی بھی نہیں اور منظوری بھی نہیں۔ ایسی کمانڈ لائن جسے پارس نہ کیا جا سکے، وہ بھی 2 کے ساتھ خارج ہوتی ہے۔ |

ہر ٹول اپنا JSON نتیجہ stdout اور مختصر خلاصہ stderr پر چھاپتا ہے۔
PowerShell میں ایگزٹ کوڈ `$LASTEXITCODE`. `--output PATH` JSON کو UTF-8 فائل میں بھی لکھتا ہے۔
اسے

منظور شدہ نتیجہ تاریخ کے ساتھ ایک ریکارڈ ہے، ضمانت نہیں۔ فراہم کنندگان
ہنگامی طور پر ہٹانے سمیت، شیڈول تبدیل کر سکتے ہیں۔ پیشگی جانچ دوبارہ چلائیں
ضم سے پہلے اور اشاعت سے پہلے، اس کے بعد ہر ماہ، اور لائف سائیکل کا نوٹس آتے ہی
فوراً۔ جان بوجھ کر "محفوظ" ماڈلز کی کوئی فہرست نہیں دی گئی:
ثبوت فیصلہ ہے۔ پیشگی جانچیں کلاؤڈ تعیناتی کی اجازتوں، کوٹے،
کنکشنز یا ٹول سپورٹ کی جانچ نہیں کرتیں۔

## ٹیسٹ چلائیں

ریپوزٹری کی جڑ سے:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

ٹیسٹوں کے لیے نیٹ ورک، Azure سبسکرپشن یا Foundry Local درکار نہیں۔ یہ
میں موجود فائلیں `fixtures/` اور ٹیسٹ ڈبلز استعمال کرتے ہیں، اور اگر پیشگی جانچ نیٹ ورک
کنکشن کھولے تو ناکام ہو جاتے ہیں۔ یہ Python 3.10، 3.11، 3.12، 3.13، 3.14 اور 3.15.2 پر کامیاب ہوتے ہیں
((صرف Windows پر، 2026-12-12 کو چلائے گئے)). کچھ ٹیسٹ عارضی `scratch-*`
فولڈرز ٹیسٹ فائلوں کے ساتھ بناتے اور پھر ہٹا دیتے ہیں؛ اگر کوئی فولڈر
درمیان میں عمل رک جانے کے بعد باقی رہ جائے تو اسے حذف کر دیں۔

## لائف سائیکل کی پیشگی جانچ

### یہ کیا فیصلہ کرتی ہے

ہر بھیجے جانے والے نمونے کے لیے پیشگی جانچ ماڈل، عین ورژن،
مقام، تعیناتی کی قسم اور اپ گریڈ پالیسی کا مجموعہ لیتی ہے، اور اسے لائف سائیکل
ریکارڈ سے جانچتی ہے۔ مخفی انحصارات، جیسے (گریڈر، ٹول ماڈل، ایجنٹ کی تعریف یا
روٹر،) پر بھی یہی اصول لاگو ہوتے ہیں، اور ناکام انحصار نمونے کو مسترد کر دیتا ہے۔ کسی
تعیناتی کا نام یا ماحول کا متغیر ماڈل کی شناخت نہیں ہوتا: درج کریں کہ یہ کس چیز میں
حل ہوتا ہے۔

آخری حد حوالہ جاتی تاریخ سے چھ تقویمی ماہ بعد کی تاریخ ہے، جسے مہینے کے اختتام تک محدود کیا جاتا ہے:
2026-12-11 سے 2027-06-11 بنتی ہے اور 2026-08-31 سے 2027-02-28۔ کوئی
نمونہ صرف اسی صورت منظور ہوتا ہے جب تنزلی اور ریٹائرمنٹ، دونوں
آخری حد سے واضح طور پر بعد میں ہوں۔ آخری حد والے دن کا سنگِ میل مسترد ہوتا ہے۔ ریٹائرمنٹ کے بعد
ماڈل کی درخواستیں یہ واپس کرتی ہیں `410 Gone`.

ٹول محفوظ انداز میں ناکام ہوتا ہے۔ مسترد کیے جانے کی دو میں سے ایک قسم ہوتی ہے:

| قسم | کب | معاون کیا کر سکتا ہے |
|---|---|---|
| خارج | ثبوت بتاتا ہے کہ ماڈل موزوں نہیں: پیش نظارہ، لیگیسی، تنزلی پذیر، تنزل شدہ یا ریٹائر شدہ مرحلہ؛ مدت کے اندر آنے والا سنگِ میل؛ یا ایسی اپ گریڈ پالیسی یا تعیناتی جو کسی دوسرے ورژن پر جا سکتی ہو۔ | کوئی دوسرا ماڈل منتخب کریں۔ |
| غیر مصدقہ | ثبوت غائب، پرانا، متضاد، یا کسی دوسرے ریجن، تعیناتی کی قسم یا ورژن سے متعلق ہے؛ یا تاریخ صرف ایک نچلی حد ہے جو آخری حد سے آگے نہیں۔ | ثبوت درست کریں، یا صرف مقامی مشق پیش کریں۔ |

### نچلی حدود اور مراحل

ریکارڈ کسی تاریخ کو نچلی حد قرار دے سکتا ہے، یعنی "اس سے پہلے نہیں"۔ جو نچلی حد
آخری حد سے آگے ہو وہ منظور ہے؛ جو اس دن یا اس سے پہلے ہو وہ غیر مصدقہ ہے، کیونکہ
حقیقی تاریخ کے آخری حد سے آگے ہونے کا علم نہیں۔ نچلی حدود صرف اسی صورت میں قابل قبول ہیں جب
ریکارڈ کہے `cloud` ہے `public` اور `fine_tuned` ہے `false`۔ یہ فیصلہ کہ آیا
اشاعت کنندہ کسی غیر معمولی لائف سائیکل پر عمل کرتا ہے، جائزہ لینے والے کا کام ہے،
ٹول کا نہیں۔

صرف پالیسی کے حساب سے نچلی حد اخذ نہ کریں۔ شائع شدہ
ریٹائرمنٹ `gpt-5.2` ورژن کی `2025-12-11` تاریخ 2027-06-08 ہے، جو
ورژن کی تاریخ جمع 18 ماہ سے تین دن پہلے ہے (2027-06-11)، لہٰذا پالیسی سے
حساب کی گئی تاریخ حقیقی تاریخ سے آگے ہو سکتی ہے۔ نچلی حد صرف اسی وقت درج کریں جب
کوئی دستاویز اس کی ضمانت دیتی ہو، اور ثبوت میں اس دستاویز کا نام دیں۔

صرف `GenerallyAvailable` (یا `GA`) منظور ہوتا ہے۔ Models API یہ بھی بتا سکتا ہے کہ مرحلہ
`Stable`ہے، جسے پیشگی جانچ غیر مصدقہ سمجھتی ہے: ریٹائرمنٹ شیڈول میں مرحلے کی تصدیق کریں اور
ثبوت کے ساتھ `GenerallyAvailable` درج کریں۔

### ان پٹس

دو JSON فائلیں۔ `fixtures/lifecycle/` میں موجود فکسچرز ہر فیلڈ دکھاتے ہیں۔

انوینٹری ایک آبجیکٹ ہے جس میں `samples` فہرست ہوتی ہے (سادہ فہرست بھی قابل قبول ہے)، اور اس میں ہر بھیجے جانے والے نمونے کے لیے ایک
اندراج ہوتا ہے:

| فیلڈ | مطلب |
|---|---|
| `sample_path` | وہ نوٹ بک، اسکرپٹ یا سبق کی فائل جو ماڈل استعمال کرتی ہے۔ |
| `publisher` | اختیاری۔ ماڈل کا ناشر۔ |
| `model` | ماڈل کا نام، جیسا کہ فراہم کنندہ اسے شائع کرتا ہے۔ |
| `version` | جائزہ لیا گیا عین ورژن۔ `latest`, `default`, `auto` اور خالی قدر مسترد کیے جاتے ہیں۔ |
| `location` | تعیناتی کا Azure ریجن۔ |
| `deployment_type` | تعیناتی کا SKU، مثلاً `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` بھی قابل قبول ہے). ایسی پالیسی جو تعیناتی کو کسی دوسرے ورژن پر منتقل کر سکتی ہو، مسترد ہوتی ہے۔ |
| `resolved_version` | اختیاری۔ وہ ورژن جو تعیناتی اس وقت فراہم کرتی ہے۔ اگر قدر `version` سے مختلف ہو تو اسے منتقل شدہ عرف سمجھ کر مسترد کیا جاتا ہے۔ |
| `dependencies` | اختیاری۔ مخفی انحصارات؛ ہر ایک میں `role` اور وہی مجموعی فیلڈز ہوں، مثلاً گریڈر ماڈل۔ |

لائف سائیکل ڈیٹا ایک آبجیکٹ ہے جس میں `records` فہرست ہوتی ہے (سادہ فہرست بھی قابل قبول ہے)
اور `authenticated`:

| فیلڈ | مطلب |
|---|---|
| `model`, `version`, `location`, `deployment_type` | وہ مجموعہ جسے ریکارڈ بیان کرتا ہے۔ کسی دوسرے ریجن یا تعیناتی کی قسم کا ریکارڈ اس کے لیے ثبوت نہیں۔ |
| `cloud`, `fine_tuned` | نچلی حد کی اجازت دینے کے لیے دونوں درکار ہیں: `public` اور `false`. |
| `stage` | `GenerallyAvailable` یا `GA` منظور ہوتا ہے۔ `Preview` اور `Legacy` خارج کیے جاتے ہیں، اسی طرح `Deprecating`, `Deprecated` اور `Retired`. |
| `deprecation_date`, `retirement_date` | ایسی تاریخ جیسے `2027-06-08` یا تاریخ اور وقت۔ غائب یا غلط قدر غیر مصدقہ ہوتی ہے۔ |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` جب تاریخ صرف نچلی حد ہو۔ |
| `deprecation_evidence`, `retirement_evidence` | متن جس میں بتایا جائے کہ ہر تاریخ کہاں سے حاصل ہوئی۔ لازمی۔ |
| `sources` | کم از کم ایک ماخذ: دستاویز کا لنک یا چلائی گئی کمانڈ۔ |
| `checked_utc` | UTC کی وہ تاریخ جب ڈیٹا پڑھا گیا۔ حوالہ جاتی تاریخ سے ایک تقویمی ماہ سے زیادہ پرانی جانچ غیر تازہ شمار ہوتی ہے۔ |
| `authenticated` | خود بیان کردہ: پیشگی جانچ اس کی تصدیق نہیں کر سکتی۔ `false` کا مطلب ہے کہ ڈیٹا سائن اِن کیے بغیر برآمد کیا گیا؛ یہ ثبوت نہیں اور عمل NOT EXECUTED ہوتا ہے۔ |

### اسے چلائیں

آؤٹ پٹ ہر دن یکساں رکھنے کے لیے `--reference-date` استعمال کریں
آج کی UTC تاریخ استعمال کرنے کے لیے اسے چھوڑ دیں۔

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

ریگریشن انوینٹری میں یہ شامل ہیں: `gpt-5.2` ورژن `2025-12-11`, `gpt-4o-mini`
ورژن `2024-07-18` اور ایک Mistral ماڈل جس کی تنزلی کا ذکر صرف ایک
شیڈول کے حاشیے میں ہے۔ اس تاریخ پر تینوں مسترد ہوتے ہیں:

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

سائن اِن کیے بغیر برآمد کیا گیا ڈیٹا ثبوت نہیں ہے۔ یہ عمل NOT
EXECUTED ہوتا ہے اور نیٹ ورک سے کوئی رابطہ نہیں کرتا:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

اپنے نمونوں کا جائزہ لینے کے لیے، اسی کمانڈ کو اپنی فائلوں پر چلائیں:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

خالی انوینٹری، غائب یا ناقابل مطالعہ فائل، اور بغیر ریکارڈ والی لائف سائیکل فائل
بھی NOT EXECUTED ہوتی ہیں، کیونکہ کچھ بھی جانچا نہیں گیا۔

### نتیجہ پڑھیں

ہر نمونے کو JSON میں جائزے کا ایک ریکارڈ ملتا ہے `review_records` فہرست۔
یہ ریکارڈ پل ریکویسٹ میں چسپاں کریں۔

| جائزے کے ریکارڈ کا فیلڈ | JSON کلید |
|---|---|
| نمونے کا راستہ | `sample_path` |
| ماڈل اور ورژن | `model`, `version` اور `resolved_version` |
| مقام | `location` اور `deployment_type` |
| مرحلہ | `stage` |
| دونوں سنگ میلوں کے ثبوت | `deprecation.evidence` اور `retirement.evidence`، ہر ایک کے ساتھ اس کا `date` اور `basis` (`exact` یا `lower_bound`) |
| ذرائع | `sources` |
| جانچ کی UTC تاریخ | `checked_utc` |
| جائزہ لینے والا | `reviewer` |
| آخری حد | `cutoff` |
| فیصلہ | `decision`, `rejection_kind` اور `reasons` |
| اگلا جائزہ | `next_review`: حوالہ جاتی تاریخ سے ایک ماہ بعد، یا اس سے پہلے اگر کوئی سنگِ میل مدت میں داخل ہونے والا ہو۔ صرف منظور شدہ نمونے کے لیے یہ تاریخ ہوتی ہے۔ |

اعلیٰ سطح کی کلید `network_calls` ہمیشہ `0`ہوتی ہے۔ یہ ایک مستقل قدر ہے،
پیمائش نہیں: گارڈ ٹیسٹ جانچتے ہیں کہ کوئی بھی ٹول نیٹ ورکنگ ماڈیول امپورٹ نہ کرے
اور یہ کہ عمل کے دوران کوئی ساکٹ نہ کھلے۔

### صرف پڑھنے کے ذریعے ڈیٹا جمع کریں

صرف مطالعے کے ذرائع استعمال کریں اور ان کے نام `sources`:

- میں درج کریں۔ ماڈل ریٹائرمنٹ شیڈول اور Microsoft Learn پر ریٹائرمنٹ پالیسی:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  اور
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- علاقائی ماڈل فہرست (Models - List، API 2024-10-01)، جو یہ رپورٹ کرتی ہے
  `lifecycleStatus` اور `deprecation.inference`، یعنی ریٹائرمنٹ کی تاریخ:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI کی یہ استفسار `az cognitiveservices model list --location <region>`
  علاقائی ماڈل میٹاڈیٹا پڑھتی ہے۔ اس ٹول کے لیے اس کے آؤٹ پٹ کی ساخت کی
  تصدیق نہیں ہوئی، اس لیے قدریں ہاتھ سے JSON میں نقل کریں اور کمانڈ کو
  ماخذ کے طور پر درج کریں۔

Learn کی اجازتوں کے حوالے کے مطابق، ماڈلز کی فہرست بنانے کے لیے
`Microsoft.CognitiveServices/locations/models/read` اور تعیناتیوں کی فہرست بنانے کے لیے
درکار ہے `Microsoft.CognitiveServices/accounts/deployments/read`. پہلے سے موجود
Reader کردار کے پاس کنٹرول پلین پر `*/read` ہے، اس لیے وہ دونوں کاموں کے لیے کافی ہے۔ یہ معلومات
دستاویزات سے لی گئی ہیں؛ اسے کسی سبسکرپشن پر چلا کر نہیں دیکھا گیا۔

ان فائلوں میں کبھی بھی کلیدیں، ٹوکن، ٹیننٹ یا سبسکرپشن IDs، یا اینڈ پوائنٹس شامل نہ کریں۔
ٹیسٹ اس فولڈر کی فائلوں میں GUIDs، Azure ریسورس راستوں،
اینڈ پوائنٹ کے ہوسٹ ناموں، بیئرر ٹوکنز، کلید جیسی عبارتوں اور صارف کے پروفائل کے راستوں کو تلاش کرتے ہیں،
لیکن وہ آپ کی اپنی فائلیں نہیں دیکھ سکتے۔

### مشترکہ تعیناتی کی توثیق کریں (اساتذہ)

مشترکہ تعیناتی وہ ہوتی ہے جس تک پوری کلاس کسی پروجیکٹ کنکشن یا
گیٹ وے کے ذریعے رسائی حاصل کرتی ہے۔ یہ اقدامات صرف میٹاڈیٹا پڑھتے ہیں:

1. ڈیپلائمنٹ کا ماڈل نام، ورژن اور پبلشر پڑھیں (`properties.model`),
   اس کا SKU (`sku.name`) اور اس کا اپ گریڈ آپشن (`properties.versionUpgradeOption`).
   Deployments - List کا حوالہ (API 2024-10-01) ان کی وضاحت کرتا ہے:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   ڈیپلائمنٹس کی فہرست بنانے والی Azure CLI کمانڈ کی یہاں تصدیق نہیں کی گئی۔
2. ایک انوینٹری اندراج لکھیں۔ `deployment_type` SKU کا نام ہے۔
   جس ورژن کا آپ نے جائزہ لیا اسے `version` اور وہ ورژن جو اب ڈیپلائمنٹ فراہم کرتا ہے
   میں رکھیں `resolved_version`؛ اختلاف مسترد کر دیا جاتا ہے۔ اپ گریڈ پالیسی لازماً یہ ہونی چاہیے
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` اور
   `OnceCurrentVersionExpired` ڈیپلائمنٹ کو کسی دوسرے ورژن پر منتقل کر سکتی ہے، اور
   واضح ورژن کے بغیر ڈیپلائمنٹ کو ڈیفالٹ ورژن ملتا ہے جو تبدیل ہو سکتا ہے۔
3. پوشیدہ انحصارات کی فہرست بنائیں (گریڈرز، ٹول ماڈلز، ایجنٹ کی تعریفیں،
   روٹرز) بطور `dependencies`.
4. جب ماڈل کے سامنے کوئی پروجیکٹ کنکشن یا گیٹ وے ہو تو جانچیں
   دونوں سروں اور اصل بیک اینڈ ورژن کو۔ کام کرنے والا کنکشن ماڈل کی
   منظوری نہیں ہے۔
5. کسی بھی ورژن، ریجن یا SKU کی تبدیلی کے بعد،
   فراہم کنندہ کے نوٹس کے بعد، اور ہر ماہ دوبارہ پری فلائٹ چلائیں۔

## Foundry Local پری فلائٹ

### یہ کیا جانچتا ہے

جانچیں اس ترتیب سے چلتی ہیں۔ Python اور SDK ماحول سے آتے ہیں،
کیٹلاگ کی جانچیں دو محفوظ کردہ کیٹلاگ فائلوں سے، اور پروب براہ راست رن سے آتا ہے:

1. Python 3.11 سے 3.14 تک ہے، جو پن کیے گئے SDK کی حد ہے۔
2. انسٹال شدہ `foundry-local-sdk` بالکل پن شدہ ریلیز ہے۔
3. عرف کیٹلاگ میں موجود ہے۔ اس کی جگہ کوئی دوسرا ماڈل استعمال نہیں ہوتا۔
4. عرف اور اس کا CPU ویرینٹ `Public` ذریعے سے آتے ہیں، جس کے پاس
   `apache-2.0` یا `MIT` لائسنس ہو، اور CPU ویرینٹ میں ڈاؤن لوڈ کا حجم درج ہو۔
   حجم کی اطلاع دی جاتی ہے تاکہ سیکھنے والا کسی بھی ڈاؤن لوڈ سے پہلے اسے دیکھ سکے۔
5. ایجنٹ کے سبق کے لیے ضروری ہے کہ کیٹلاگ کا ٹول کالنگ فلیگ درست ہو۔ غلط فلیگ
   اور کیٹلاگ میں جس فلیگ کی اطلاع نہ ہو، دونوں نااہل ہیں۔
6. پروب کامیاب ہوتا ہے۔ ماڈل کو اس کے عمل سے اہل قرار دیا جاتا ہے، کسی فلیگ سے نہیں: ماڈل
   فلیگ کو درست بتا سکتا ہے لیکن پھر بھی ٹول کا راؤنڈ ٹرپ ناکام ہو سکتا ہے۔ چیٹ کے سبق
   کے لیے مختصر جواب اور ایجنٹ کے سبق کے لیے ٹول کا راؤنڈ ٹرپ درکار ہے۔

بغیر `--live` پروب نہیں ہو سکتا، اس لیے بہترین نتیجہ NOT EXECUTED
(`probe_not_run`، یا `sdk_not_installed` جب SDK موجود نہ ہو)ہے۔ صرف کامیاب
پروب ACCEPTED ہوتا ہے۔ مسترد کیے جانے کی وجہ ہمیشہ NOT EXECUTED کی وجہ پر غالب ہوتی ہے، اور دونوں
درج ہوتی ہیں۔

یہاں غائب عرف مسترد کیا جاتا ہے۔ سبق میں عرف کو رن ٹائم پر کوڈ کے ذریعے حل کریں
اور واضح پیغام کے ساتھ چھوڑ دیں؛ کبھی کسی دوسرے ماڈل کو متبادل کے طور پر استعمال نہ کریں۔

### کیٹلاگ محفوظ کریں

یہ ٹول Foundry Local CLI سے محفوظ کی گئی دو فائلوں سے کیٹلاگ پڑھتا ہے:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

اس CLI کا پہلا رن Foundry Local سروس شروع کرتا ہے اور شاید
ایگزیکیوشن پرووائیڈرز ڈاؤن لوڈ کرے۔ پری فلائٹ کبھی CLI نہیں چلاتی۔ Windows PowerShell 5.1
جب آپ `>`کے ساتھ ری ڈائریکٹ کرتے ہیں تو UTF-16 لکھتا ہے؛ ٹول صرف UTF-8 پڑھتا ہے اور
`catalog_unreadable` اندازہ لگانے کے بجائے اس کی اطلاع دیتا ہے۔

### اسے چلائیں

ایسے عرف پر ایجنٹ کا سبق جس کا کیٹلاگ فلیگ غلط ہو:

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

جانچ کی تاریخ آج کی UTC تاریخ ہے۔ اس مشین پر Foundry Local نہیں ہے، اس لیے
مسترد ہونے کی بات NOT EXECUTED کی وجہ کے ساتھ درج ہے۔ ایسا عرف جو
Foundry Local کے بغیر مشین پر کیٹلاگ کی ہر جانچ میں کامیاب ہو، NOT EXECUTED ہوتا ہے، جو
کبھی ناکامی نہیں ہوتا اور نہ ہی ڈاؤن لوڈ:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python اور SDK

| Python | انسٹال شدہ SDK | نتیجہ |
|---|---|---|
| 3.11 سے 3.14 | `foundry-local-sdk` 2.4.1 | کیٹلاگ کی جانچوں کے ساتھ آگے بڑھیں۔ |
| 3.11 سے 3.14 | کوئی بھی دوسرا ورژن | REJECTED، `sdk_outside_pin`. |
| 3.11 سے 3.14 | کوئی نہیں | NOT EXECUTED، `sdk_not_installed`. |
| 3.15 یا بعد کا، یا 3.11 سے کم | کچھ بھی | REJECTED، `python_version_unsupported`. |

سبق کی requirements میں SDK کو اس طرح پن کریں:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 اور 2.5.0 کے wheels میں `Requires-Python: <3.15,>=3.11`درج ہے۔
مارکر کے بغیر، Python 3.15 پر pip خاموشی سے پرانی 1.2.x لائن منتخب کر لیتا ہے (1.2.4
دیکھا گیا) ناکام ہونے کے بجائے۔ اس کے ساتھ pip واضح طور پر ناکام ہوتا ہے۔ کبھی بھی
`pip install foundry-local`نہ چلائیں: اس نام کا کسی غیر متعلق تیسرے فریق کے پلیس ہولڈر سے تعلق ہے۔
اپنی تنظیم کے منظور شدہ پیکیج ماخذ سے انسٹال کریں۔ پری فلائٹ، pip کے
مقابلے میں زیادہ سخت ہے `==`: پری ریلیز، پوسٹ ریلیز یا مقامی ورژن، مثلاً
`2.4.1+cpu` ہے `sdk_outside_pin`.

پن منتخب کرتے وقت ریکارڈ کیے گئے اسموک ٹیسٹس میں دکھایا گیا کہ آفیشل ویدر ٹول
فلو نے درست جواب دیا `qwen2.5-0.5b` SDK 2.2.1، 2.3.0، 2.3.1، 2.4.0
اور 2.4.1 پر، جبکہ SDK 2.5.0 نے اسے مسترد کر دیا۔ پن تبدیل کرنے سے پہلے
لائیو پروب چلائیں۔

### لائیو پروب

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

کے ساتھ `--live` اور کیٹلاگ فائلوں کے بغیر، عرف اور ویرینٹ کی فہرستیں
انسٹال شدہ SDK سے آتی ہیں۔ دونوں کیٹلاگ فائلیں موجود ہوں تو فائلیں کیٹلاگ فراہم کرتی ہیں اور SDK
صرف پروب کے لیے استعمال ہوتا ہے۔ `--cache-dir` SDK کو ماڈل کیش کی طرف بھیجتا ہے۔

- ویرینٹ پہلے سے مقامی کیش میں ہونا چاہیے۔ کیش میں موجود نہ ہونے والا ویرینٹ
  چھوڑ دیا جاتا ہے (NOT EXECUTED، `probe_skipped`) اور کبھی ڈاؤن لوڈ نہیں ہوتا۔
- چیٹ کا سبق 1 سے 40 الفاظ پر مشتمل جواب کے ساتھ کامیاب ہوتا ہے۔
- ایجنٹ کا سبق صرف پڑھنے والے ٹول کے ساتھ راؤنڈ ٹرپ میں کامیاب ہوتا ہے،
  `lookup_course_topic`: ماڈل کو ٹول کال کرنا، درست نام اور
  درست دلائل استعمال کرنا، تلاش میں موضوع ملنا، اور آخری جواب میں
  نتیجہ استعمال کرنا ضروری ہے۔
- پروب کی خرابی کا متن 500 حروف تک محدود ہے۔ اس میں مقامی راستے ہو سکتے ہیں، اس لیے
  اسے شیئر کرنے سے پہلے پڑھ لیں۔
- پری فلائٹ کبھی بھی SDK کے ایسے فنکشن نہیں چلاتی جو ماڈل یا
  ایگزیکیوشن پرووائیڈرز ڈاؤن لوڈ کریں، ماڈل رجسٹر کریں یا ویب سروس شروع کریں۔ اگر
  ان میں سے کسی نام کا کوڈ میں ذکر ہو تو ٹیسٹ ناکام ہو جاتا ہے۔
- لائیو پاتھ کو حقیقی SDK کے ساتھ نہیں چلایا گیا۔ اس فائل کے آخر میں دیکھیں۔

### مقامی ماڈل لائف سائیکل

Foundry Local کے لائف سائیکل یا ریٹائرمنٹ کی کوئی پالیسی نہیں ملی۔ پل ریکویسٹ میں
تاریخ اور ان ذرائع کے ساتھ "کوئی نوٹس نہیں ملا" درج کریں جنہیں آپ نے دیکھا، اور
اشاعت سے پہلے اور ہر ماہ دوبارہ جانچیں۔ پری فلائٹ یہ کام آپ کے لیے نہیں کر سکتی۔
یہ صرف اس بات کا پتا لگا سکتی ہے کہ کوئی عرف کیٹلاگ سے ہٹ گیا ہے (`alias_missing`).

ایک `phi-3` عرف انتباہ شامل کرتا ہے `older_family`: نئے
نمونوں میں نئے فیملی کو ترجیح دیں۔ یہ تازگی کی ترجیح ہے، ریٹائرمنٹ کا نوٹس نہیں، اور انتباہ
کبھی فیصلے کو تبدیل نہیں کرتا۔

## قواعد اور ان کے ٹیسٹ

ہر قاعدے، NOT EXECUTED کی وجہ اور انتباہ کے لیے ایک ٹیسٹ ہے جس کا نام `test_` اور اس کا
کوڈ ہے۔ `tests/test_guards.py` میں گارڈ ٹیسٹ ناکام ہو جاتا ہے جب یہ جدولیں اور
کوڈ ایک دوسرے سے مطابقت نہیں رکھتے۔

### لائف سائیکل کے قواعد

| قاعدہ | قسم | اس کا مطلب | ٹیسٹ |
|---|---|---|---|
| `inventory_incomplete` | غیر تصدیق شدہ | نمونے کا راستہ، ماڈل، مقام یا ڈیپلائمنٹ کی قسم موجود نہیں۔ | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | غیر تصدیق شدہ | ورژن خالی ہے، latest، default یا auto ہے، یعنی جائزہ لیا گیا عین ورژن نہیں۔ | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | خارج | ڈیپلائمنٹ کا حل شدہ ورژن، جائزہ لیے گئے ورژن سے مختلف ہے۔ | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | خارج | اپ گریڈ پالیسی ڈیپلائمنٹ کو کسی دوسرے ورژن پر منتقل کر سکتی ہے۔ | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | غیر تصدیق شدہ | اپ گریڈ پالیسی درج نہیں ہے۔ | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | غیر تصدیق شدہ | ماڈل اور ورژن کے لیے کوئی لائف سائیکل ریکارڈ نہیں ہے۔ | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | غیر تصدیق شدہ | ریکارڈ کسی دوسرے مقام کا احاطہ کرتے ہیں، اس لیے اس مقام کے لیے کچھ ثابت نہیں ہوتا۔ | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | غیر تصدیق شدہ | ریکارڈ کسی دوسری ڈیپلائمنٹ قسم کا احاطہ کرتے ہیں، اس لیے اس کے لیے کچھ ثابت نہیں ہوتا۔ | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | غیر تصدیق شدہ | ایک ہی ٹپل کے دو ریکارڈ مرحلے یا تاریخوں کے بارے میں متفق نہیں ہیں۔ | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | خارج | مرحلہ پیش نظارہ ہے۔ | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | خارج | مرحلہ لیگیسی ہے۔ | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | خارج | مرحلہ ختم کیا جا رہا ہے، فرسودہ ہے یا ریٹائر ہو چکا ہے۔ | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | غیر تصدیق شدہ | مرحلہ عام دستیابی میں نہیں ہے اور ان مراحل میں سے بھی نہیں جنہیں پری فلائٹ جانتی ہے (مثلاً Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | غیر تصدیق شدہ | فرسودہ ہونے کی تاریخ غائب ہے یا تاریخ نہیں ہے۔ | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | غیر تصدیق شدہ | ریٹائرمنٹ کی تاریخ غائب ہے یا تاریخ نہیں ہے۔ | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | خارج | فرسودہ ہونے کی تاریخ آخری تاریخ کے برابر یا اس سے پہلے ہے (جب تاریخ نچلی حد ہو تو غیر تصدیق شدہ). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | خارج | ریٹائرمنٹ کی تاریخ آخری تاریخ کے برابر یا اس سے پہلے ہے (جب تاریخ نچلی حد ہو تو غیر تصدیق شدہ). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | غیر تصدیق شدہ | نچلی حد صرف عوامی کلاؤڈ اور ایسے ماڈل کے لیے درست ہے جسے فائن ٹیون نہ کیا گیا ہو۔ | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | غیر تصدیق شدہ | کسی سنگ میل کے ساتھ ایسا ثبوتی متن نہیں جو بتائے کہ اس کی تاریخ کہاں سے آئی۔ | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | غیر تصدیق شدہ | ریکارڈ میں کوئی ماخذ درج نہیں۔ | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | غیر تصدیق شدہ | UTC جانچ کی تاریخ غائب ہے، تاریخ نہیں ہے یا حوالہ جاتی تاریخ کے بعد کی ہے۔ | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | غیر تصدیق شدہ | جانچ کی تاریخ حوالہ جاتی تاریخ سے ایک کیلنڈر ماہ سے بھی زیادہ پرانی ہے۔ | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | خارج، یا غیر تصدیق شدہ جب انحصار | پوشیدہ انحصار (گریڈر، ٹول ماڈل، ایجنٹ کی تعریف، روٹر) انہی قواعد پر ناکام ہوا۔ | `LifecycleRuleTests.test_ineligible_dependency` |

### لائف سائیکل: NOT EXECUTED

| وجہ | قسم | اس کا مطلب | ٹیسٹ |
|---|---|---|---|
| `no_inventory` | نہیں چلایا گیا | انوینٹری میں کوئی فراہم کردہ نمونہ درج نہیں، اس لیے کچھ بھی جانچا نہیں گیا۔ | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | نہیں چلایا گیا | کوئی لائف سائیکل ریکارڈ نہیں، اس لیے کچھ بھی ثابت نہیں کیا جا سکتا۔ | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | نہیں چلایا گیا | لائف سائیکل ڈیٹا سائن ان کیے بغیر برآمد کیا گیا؛ یہ ثبوت نہیں ہے۔ | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | نہیں چلایا گیا | ڈیٹا فائل غائب ہے، UTF-8 JSON نہیں ہے یا اس کی ساخت غلط ہے۔ | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local کے قواعد

| قاعدہ | قسم | اس کا مطلب | ٹیسٹ |
|---|---|---|---|
| `python_version_unsupported` | مسترد | Python، پن شدہ SDK کی حد یعنی 3.11 سے 3.14 کے باہر ہے۔ | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | مسترد | انسٹال شدہ foundry-local-sdk پن شدہ ریلیز سے بالکل مطابقت نہیں رکھتا۔ | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | مسترد | عرف کیٹلاگ میں نہیں ہے۔ اس کی جگہ کوئی دوسرا ماڈل استعمال نہیں ہوتا۔ | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | مسترد | عرف کا ریکارڈ یا اس کا CPU ویرینٹ Public ماخذ سے نہیں ہے۔ | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | مسترد | لائسنس غائب ہے یا apache-2.0 یا MIT نہیں ہے۔ | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | مسترد | عرف کا کوئی CPU ویرینٹ نہیں ہے۔ | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | مسترد | CPU ویرینٹ میں ڈاؤن لوڈ کا حجم درج نہیں ہے۔ | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | مسترد | ایجنٹ سبق کے لیے ٹول کالنگ درکار ہے اور کیٹلاگ کا فلیگ false ہے۔ | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | مسترد | ایجنٹ سبق کے لیے ٹول کالنگ درکار ہے اور کیٹلاگ میں کوئی فلیگ نہیں ہے۔ | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | مسترد | پروب چلایا گیا اور ماڈل اس میں کامیاب نہیں ہوا، فلیگ کچھ بھی کہتا ہو۔ | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: چلایا نہیں گیا

| وجہ | قسم | اس کا مطلب | ٹیسٹ |
|---|---|---|---|
| `sdk_not_installed` | چلایا نہیں گیا | foundry-local-sdk انسٹال نہیں ہے، اس لیے یہاں Foundry Local موجود نہیں ہے۔ | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | چلایا نہیں گیا | کیٹلاگ کا کوئی ڈیٹا فراہم نہیں کیا گیا۔ دونوں کیٹلاگ فائلیں دیں یا --live استعمال کریں۔ | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | چلایا نہیں گیا | کیٹلاگ فائل غائب ہے، UTF-8 JSON نہیں ہے یا اس کی ساخت غلط ہے۔ | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | چلایا نہیں گیا | لائیو پروب کی درخواست نہیں کی گئی۔ --live کے ساتھ کیش شدہ ویریئنٹ دیں۔ | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | چلایا نہیں گیا | ویریئنٹ مقامی ماڈل کیش میں نہیں ہے؛ یہ پری فلائٹ کبھی ڈاؤن لوڈ نہیں کرتا۔ | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | چلایا نہیں گیا | لائیو رن ٹائم نہیں کھولا جا سکا۔ | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: انتباہات

| انتباہ | قسم | اس کا مطلب | ٹیسٹ |
|---|---|---|---|
| `older_family` | انتباہ | phi-3 فیملی پرانی ہے؛ نئے نمونوں کے لیے جدید فیملی کو ترجیح دینی چاہیے۔ | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | انتباہ | پروب مکمل ہوا لیکن SDK بند کرنے میں ناکامی ہوئی۔ | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## دیگر صورتیں اور ان کے ٹیسٹ

| صورت | ٹیسٹ |
|---|---|
| دونوں سنگِ میل بعد میں ہونے والا، شواہد سے ثابت شدہ اہل ٹپل قبول کیا جاتا ہے | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| کٹ آف کی تاریخ پر واقع سنگِ میل مسترد کیا جاتا ہے | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| کٹ آف کے ایک دن بعد کی زیریں حد قبول کی جاتی ہے | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| ونڈو کے اندر واقع کسی بھی سنگِ میل سے نمونہ مسترد ہو جاتا ہے | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| کٹ آف مہینے کے آخری دن تک محدود رہتا ہے | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` ورژن 2025-12-11، ریٹائر ہونے کی تاریخ 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` ورژن 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| ایسی فرسودگی جس کا پتا صرف حاشیے سے چلتا ہے | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ہر مستردگی کا فکسچر اپنے الگ اصول کو متحرک کرتا ہے | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| جو گریڈر پہلے ہی فرسودہ ہو، وہ نمونہ مسترد کرتا ہے | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| بغیر تصدیقِ شناخت کے ایکسپورٹ چلایا نہیں گیا | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| لائف سائیکل کے ہر نتیجے میں نیٹ ورک کالز کی تعداد صفر بتائی جاتی ہے | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| چیٹ سبق صرف کامیاب پروب کے بعد قبول کیا جاتا ہے | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| ایجنٹ سبق صرف کامیاب ٹول راؤنڈ ٹرپ کے بعد قبول کیا جاتا ہے | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| جس مشین پر Foundry Local موجود نہ ہو، وہاں اسے چلایا نہیں جاتا اور کچھ بھی نہیں کھولا جاتا | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| لائیو رن غیر کیش شدہ ویریئنٹ کو نہیں چھیڑتا | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## فکسچرز

تمام فکسچرز آف لائن JSON ہیں جن میں `description`ہے۔ کسی میں ٹیننٹ،
سبسکرپشن، ڈیپلائمنٹ کا نام، کلید یا اینڈ پوائنٹ شامل نہیں ہے۔

| فکسچر | مواد |
|---|---|
| `lifecycle/records.json` | لائف سائیکل ریکارڈز۔ `gpt-5.2`, `gpt-4o-mini` اور `mistral-document-ai-2512` ریکارڈز میں علاقائی ماڈل فہرست اور 2026-12-11 کے ریٹائرمنٹ شیڈول سے پڑھی گئی قدریں موجود ہیں (یہ `gpt-5.2` فرسودگی ایک زیریں حد ہے)۔ ہر `example-*` ریکارڈ SYNTHETIC ہے۔ |
| `lifecycle/records_unauthenticated.json` | بغیر سائن اِن کیے ایکسپورٹ کرنے کی کوشش۔ |
| `lifecycle/inventory_eligible.json` | 2026-12-11 کو قبول کیے گئے SYNTHETIC نمونے۔ |
| `lifecycle/inventory_regression.json` | تینوں ریگریشن نمونے، جو 2026-12-11 کو مسترد کیے گئے۔ |
| `lifecycle/inventory_rejections.json` | SYNTHETIC نمونے جن میں سے ہر ایک ایک اصول کو متحرک کرتا ہے۔ |
| `lifecycle/inventory_empty.json` | کوئی نمونے نہیں: چلایا نہیں گیا۔ |
| `foundry_local/aliases.json` | کی ساخت `foundry model list -o json`: حقیقی ایکسپورٹ سے نقل کیے گئے نو ریکارڈ اور تین SYNTHETIC `example-*` ریکارڈ، ماخذ، لائسنس اور سائز کے اصولوں کے لیے۔ |
| `foundry_local/variants.json` | کی ساخت `foundry model list --variants -o json`، حقیقی اور SYNTHETIC نمونوں کی وہی تقسیم۔ |
| `foundry_local/environments.json` | Python اور SDK کے نامزد امتزاج، جن میں Python 3.15 اور SDK کے 2.5.0 اور 1.2.4 ورژن شامل ہیں۔ یہ وضاحتیں ہیں، حقیقی انٹرپریٹرز نہیں۔ |
| `foundry_local/probe_results.json` | ٹیسٹ ڈبلز کے طور پر استعمال کیے گئے پروب نتائج۔ دونوں ناکامیوں کا ریکارڈ SDK 2.5.0 سے لیا گیا ہے؛ کامیاب اور کیش میں نہ ہونے والی صورتیں بنائی گئی ہیں۔ |

فہرستوں میں موجود راستے عارضی جگہ رکھنے والے ہیں، اس ریپوزٹری کی فائلیں نہیں۔
حقیقی ریکارڈز کی تاریخیں 2026-12-11 کو پڑھی گئی تھیں اور اب پرانی ہو جائیں گی: انہیں ماخذ سے
تازہ کریں، اس سے پہلے کہ نئے فیصلے کے لیے ان پر بھروسا کریں۔

## کس چیز کی تصدیق نہیں ہوئی

- حقیقی SDK کے ساتھ لائیو Foundry Local پروب نہیں چلایا گیا۔ ٹیسٹ اسے
  صرف ایک فرضی SDK کے ذریعے آزماتے ہیں (`tests/_fake_sdk.py`).
- اس بات کی تصدیق نہیں ہوئی کہ SDK کو ابتدائی حالت میں لانے یا اس کا کیٹلاگ فہرست کرنے سے
  نیٹ ورک کی درخواستیں ہوتی ہیں یا نہیں۔ `--live` کو ممکنہ طور پر نیٹ ورک استعمال کرنے والا سمجھیں۔
- SDK کا کیٹلاگ کس طرح `Public` ماخذ سے مطابقت رکھتا ہے، اس کی تصدیق نہیں ہوئی۔ ایک
  ریکارڈ شدہ رن میں SDK نے 52 عرفی نام فہرست کیے جبکہ CLI نے 53، اور کوئی
  `deepseek-r1-1.5b`نہیں تھا۔ لائیو کیٹلاگ اس عرفی نام کو `alias_missing` اور
  CLI ایکسپورٹ کو `no_cpu_variant`بتاتا ہے۔ دونوں مسترد کرتے ہیں۔
- کے آؤٹ پٹ کی ساخت `az cognitiveservices model list` اور ایسی کمانڈ کی ساخت جو
  ڈیپلائمنٹس فہرست کرتی ہے، تصدیق شدہ نہیں ہے۔
- ریکارڈ شدہ ناکامیوں میں SDK 2.5.0 استعمال ہوا ہے، پن کیا ہوا 2.4.1 نہیں۔
  `lookup_course_topic` پروب 2.4.1 پر نہیں چلایا گیا۔
- فرض کیا گیا ہے کہ ہر عرفی نام کے لیے ایک CPU ویریئنٹ ہے: فہرست میں پہلا۔
- آف سیٹ کے بغیر تاریخ اور وقت کو UTC سمجھا جاتا ہے۔
- گارڈ ٹیسٹ خطرے کی گھنٹی ہیں، ثبوت نہیں۔ وہ امپورٹس اور ناموں کو دیکھتے ہیں اور
  یہ ثابت نہیں کر سکتے کہ کوڈ کا کوئی راستہ نیٹ ورک تک نہیں پہنچتا۔
- ٹیسٹ صرف Windows پر، Python 3.10 سے 3.15.2 تک چلائے گئے۔ Python 3.15
  کے معاملے میں Foundry Local پری فلائٹ کو بیان کردہ ماحول کے ذریعے جانچا گیا ہے،
  حقیقی 3.15 انٹرپریٹر پر SDK کے ساتھ نہیں، کیونکہ پن کیا ہوا SDK
  3.15 کو سپورٹ نہیں کرتا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->