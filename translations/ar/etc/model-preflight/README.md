# الفحوصات المسبقة للنماذج

فحصان بسيطان يساعدان المساهم على إثبات، بأدلة مؤرخة، أن
النموذج صالح للاستخدام في درس. شغّل أحدهما قبل دمج عينة تعتمد على نموذج
أو نشرها، واحتفظ بمخرجاته مع طلب السحب.

| الأداة | السؤال الذي تجيب عنه | الملف |
|---|---|---|
| الفحص المسبق لدورة الحياة | هل ما زال هذا النموذج السحابي، بهذا الإصدار والمنطقة ونوع النشر المحدد، متاحًا بعد ستة أشهر تقويمية من تاريخ المراجعة؟ | `lifecycle_preflight.py` |
| الفحص المسبق لـ Foundry Local | هل يجوز استخدام هذا الاسم المستعار لـ Foundry Local في درس على جهاز يستخدم SDK المثبّت المحدد؟ | `foundry_local_preflight.py` |

تستخدم الأداتان مكتبة Python القياسية فقط. وتتكون كل منهما من مجموعة من
الدوال العادية التي تأخذ تاريخًا مرجعيًا وبيانات، وتعيد قرارًا مع
الأسباب، بالإضافة إلى واجهة سطر أوامر بسيطة. يقرأ الفحص المسبق لدورة الحياة ملفي JSON
تقدمهما إليه ولا يجري أي اتصال بالشبكة. ويقرأ الفحص المسبق لـ Foundry Local
ملفات كتالوج محفوظة؛ أما الاختبار الاختياري فقط `--live` فيستخدم SDK المثبّت.
لا تنزّل أي من الأداتين نموذجًا أو تبدأ خدمة Foundry Local.

| رمز الخروج | القرار | المعنى |
|---|---|---|
| 0 | ACCEPTED | اجتاز كل عنصر جميع القواعد. |
| 1 | REJECTED | رفضت قاعدة واحدة على الأقل عنصرًا. |
| 2 | NOT EXECUTED | لم يُثبت أي شيء: لم تتوفر بيانات أو أدوات أو تسجيل دخول. وهذا ليس إخفاقًا ولا موافقة. كما أن سطر الأوامر الذي يتعذر تحليله ينتهي بالرمز 2. |

تطبع كل أداة نتيجة JSON إلى stdout وملخصًا موجزًا إلى stderr. في
PowerShell، اقرأ رمز الخروج من `$LASTEXITCODE`. `--output PATH` ويكتب أيضًا
ملف JSON بترميز UTF-8.

النتيجة المقبولة سجل مؤرخ، وليست ضمانًا. يمكن لمقدمي الخدمة تغيير
الجدول الزمني، بما في ذلك التقاعد الطارئ. أعد تشغيل الفحص المسبق
قبل الدمج وقبل النشر، ثم شهريًا بعد ذلك، وفورًا
بعد إشعار بشأن دورة الحياة. لا توجد عمدًا قائمة بالنماذج «الآمنة»:
فالدليل هو القرار. ولا تتحقق الفحوصات المسبقة من الأذونات أو الحصة أو
الاتصالات أو دعم الأدوات لنشر سحابي.

## تشغيل الاختبارات

من جذر المستودع:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

لا تحتاج الاختبارات إلى شبكة أو اشتراك Azure أو Foundry Local. فهي تستخدم
الملفات الموجودة في `fixtures/` والكائنات البديلة للاختبار، وتفشل إذا فتح أحد الفحوص المسبقة
اتصالًا بالشبكة. وهي تنجح على Python 3.10 و3.11 و3.12 و3.13 و3.14 و3.15.2
(تُشغّل على Windows فقط، بتاريخ 2026-12-12). تكتب بعض الاختبارات `scratch-*`
مجلدات مؤقتة بجوار ملفات الاختبار وتحذفها؛ احذف أي مجلدات متبقية بعد
مقاطعة التشغيل.

## الفحص المسبق لدورة الحياة

### ما الذي يقرره

لكل عينة منشورة، يأخذ الفحص المسبق مجموعة النموذج والإصدار المحدد
والموقع ونوع النشر وسياسة الترقية، ويتحقق منها مقابل سجل
دورة الحياة. وتخضع التبعيات المخفية (مثل أداة تقييم أو نموذج أداة أو تعريف وكيل أو
موجّه) للقواعد نفسها، وترفض العينة إذا أخفقت إحدى التبعيات. إن
اسم النشر أو متغير البيئة ليس هويةً للنموذج: دوّن ما يشير إليه.
حدد إلى ماذا يُحلّ.

الموعد النهائي هو التاريخ المرجعي مضافًا إليه ستة أشهر تقويمية، مع حصره
بنهاية الشهر: يعطي 2026-12-11 التاريخ 2027-06-11، ويعطي 2026-08-31 التاريخ 2027-02-28. ولا تُقبل
العينة إلا إذا كان كل من تاريخ الإيقاف وتاريخ التقاعد
لاحقًا تمامًا للموعد النهائي. ويؤدي وقوع معلم زمني في الموعد النهائي إلى الرفض. بعد
التقاعد، تُرجع الطلبات إلى النموذج `410 Gone`.

تتعامل الأداة مع الحالات غير المؤكدة بالرفض. وللرفض نوعان:

| النوع | الحالة | ما يمكن للمساهم فعله |
|---|---|---|
| مستبعد | تشير الأدلة إلى أن النموذج غير ملائم: مرحلة معاينة أو قديمة أو قيد الإيقاف أو متوقفة أو متقاعد، أو معلم زمني يقع ضمن الفترة، أو سياسة ترقية أو نشر قد ينتهي به الأمر إلى إصدار آخر. | اختر نموذجًا آخر. |
| غير متحقق منه | الأدلة مفقودة أو قديمة أو متناقضة أو تخص منطقة أو نوع نشر أو إصدارًا آخر، أو أن التاريخ حد أدنى لا يتجاوز الموعد النهائي. | صحّح الأدلة، أو اعرض التمرين المحلي فقط. |

### الحدود الدنيا والمراحل

قد يحدد السجل تاريخًا بوصفه حدًا أدنى، أي «ليس قبل». ينجح الحد
الأدنى إذا كان لاحقًا للموعد النهائي؛ أما إذا وافقه أو سبقه، فتكون الحالة غير متحقق منها لأن
التاريخ الفعلي غير معلوم أنه لاحق. ولا يُسمح بالحدود الدنيا إلا عندما
يذكر السجل أن `cloud` هو `public` وأن `fine_tuned` هو `false`. أما ما إذا كان
الناشر يتبع دورة حياة استثنائية، فهذا قرار المراجع وليس
الأداة.

لا تستنتج حدًا أدنى من حسابات السياسة وحدها. فتاريخ التقاعد المنشور
للإصدار `gpt-5.2` هو `2025-12-11` 2027-06-08، أي قبل
تاريخ الإصدار مضافًا إليه 18 شهرًا بثلاثة أيام (2027-06-11)؛ لذا قد يكون التاريخ المحسوب استنادًا إلى
السياسة لاحقًا من التاريخ الفعلي. لا تسجل حدًا أدنى إلا إذا كان هناك
مستند يضمنه، واذكر ذلك المستند ضمن الأدلة.

لا ينجح إلا `GenerallyAvailable` (أو `GA`) . ويمكن أن تعرض Models API أيضًا
`Stable`، وهو ما يعامله الفحص المسبق على أنه غير متحقق منه: تحقق من المرحلة في
جدول التقاعد وسجّل `GenerallyAvailable` مع الأدلة.

### المدخلات

ملفا JSON. تعرض بيانات الاختبار في `fixtures/lifecycle/` كل الحقول.

المخزون عبارة عن كائن يتضمن قائمة `samples` قائمة (وتعمل القائمة المجردة أيضًا)مدخل
لكل عينة منشورة:

| الحقل | المعنى |
|---|---|
| `sample_path` | ملف الدفتر أو البرنامج النصي أو الدرس الذي يستخدم النموذج. |
| `publisher` | اختياري. ناشر النموذج. |
| `model` | اسم النموذج كما ينشره موفر الخدمة. |
| `version` | الإصدار المحدد الذي تمت مراجعته. `latest`, `default`, `auto` تُرفض القيمة الفارغة وكذلك |
| `location` | منطقة Azure التي يجري فيها النشر. |
| `deployment_type` | SKU النشر، مثل `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` مقبول أيضًا). تُرفض السياسة التي يمكنها نقل النشر إلى إصدار آخر. |
| `resolved_version` | اختياري. الإصدار الذي يقدمه النشر حاليًا. وتُرفض القيمة المختلفة عن `version` باعتبارها اسمًا مستعارًا تغيّر هدفه. |
| `dependencies` | اختياري. التبعيات المخفية، ولكل منها `role` وحقول المجموعة نفسها، مثل نموذج أداة التقييم. |

بيانات دورة الحياة عبارة عن كائن يتضمن قائمة `records` قائمة (وتعمل القائمة المجردة أيضًا)
و `authenticated`:

| الحقل | المعنى |
|---|---|
| `model`, `version`, `location`, `deployment_type` | المجموعة التي يصفها السجل. فالسجل الخاص بمنطقة أو نوع نشر آخر لا يُعد دليلًا لهذه الحالة. |
| `cloud`, `fine_tuned` | يلزم وجود كليهما للسماح بحد أدنى: `public` و `false`. |
| `stage` | `GenerallyAvailable` أو `GA` ينجح. `Preview` أما `Legacy` فيُستبعدان، وكذلك `Deprecating`, `Deprecated` و `Retired`. |
| `deprecation_date`, `retirement_date` | تاريخ مثل `2027-06-08` أو تاريخ ووقت. وتُعد القيمة المفقودة أو غير الصالحة غير متحقق منها. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` عندما يكون التاريخ حدًا أدنى فقط. |
| `deprecation_evidence`, `retirement_evidence` | نص يوضح مصدر كل تاريخ. مطلوب. |
| `sources` | مصدر واحد على الأقل: رابط إلى الوثائق أو الأمر الذي نُفّذ. |
| `checked_utc` | تاريخ UTC الذي قُرئت فيه البيانات. يُعد الفحص قديمًا إذا كان أقدم من التاريخ المرجعي بأكثر من شهر تقويمي واحد. |
| `authenticated` | مُقرّ به ذاتيًا: لا يستطيع الفحص المسبق التحقق منه. `false` يعني أن البيانات صُدّرت دون تسجيل الدخول؛ وهذا ليس دليلًا وتكون نتيجة التشغيل NOT EXECUTED. |

### تشغيله

مرّر `--reference-date` للحصول على المخرجات نفسها في كل يوم؛ واتركه
لاستخدام تاريخ اليوم بتوقيت UTC.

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

يتضمن مخزون اختبارات الانحدار `gpt-5.2` الإصدار `2025-12-11`, `gpt-4o-mini`
الإصدار `2024-07-18` ونموذج Mistral لم يُذكر تاريخ إيقافه إلا في حاشية من
الجدول. رُفضت النماذج الثلاثة كلها في ذلك التاريخ:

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

البيانات المصدرة دون تسجيل الدخول ليست دليلًا. وتكون نتيجة التشغيل NOT
EXECUTED ولا يُجرى أي اتصال بالشبكة:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

لمراجعة عيناتك، وجّه الأمر نفسه إلى ملفاتك:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

كذلك تُعد NOT EXECUTED حالة المخزون الفارغ، والملف المفقود أو غير المقروء، وملف دورة الحياة الذي لا
يتضمن سجلات، لأنه لم يتم التحقق من أي شيء.

### قراءة النتيجة

تحصل كل عينة على سجل مراجعة واحد في قائمة JSON `review_records` قائمة. ألصق
السجل في طلب السحب.

| حقل سجل المراجعة | مفتاح JSON |
|---|---|
| مسار العينة | `sample_path` |
| النموذج والإصدار | `model`, `version` و `resolved_version` |
| الموقع | `location` و `deployment_type` |
| المرحلة | `stage` |
| الأدلة على كلا المعلمين الزمنيين | `deprecation.evidence` و `retirement.evidence`، ولكل منهما `date` و `basis` (`exact` أو `lower_bound`) |
| المصادر | `sources` |
| تاريخ التحقق بتوقيت UTC | `checked_utc` |
| المراجع | `reviewer` |
| الموعد النهائي | `cutoff` |
| القرار | `decision`, `rejection_kind` و `reasons` |
| المراجعة التالية | `next_review`: بعد شهر من التاريخ المرجعي، أو قبل ذلك إذا أوشك معلم زمني على دخول الفترة. ولا يُحدد موعد مراجعة إلا للعينة المقبولة. |

المفتاح الأعلى مستوى `network_calls` دائمًا هو `0`. وهو ثابت وليس
قياسًا: تتحقق اختبارات الحماية من أن أيًا من الأداتين لا يستورد وحدة للشبكات،
وأن التشغيل لا يفتح أي مقبس.

### جمع البيانات للقراءة فقط

استخدم مصادر للقراءة فقط واذكرها في `sources`:

- جدول تقاعد النماذج وسياسة التقاعد على Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  و
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- قائمة النماذج الإقليمية (Models - List، API 2024-10-01)، الذي يعرض
  `lifecycleStatus` و `deprecation.inference`، تاريخ التقاعد:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  يقرأ استعلام Azure CLI `az cognitiveservices model list --location <region>`
  بيانات النماذج الوصفية الإقليمية. ولم يُتحقق من تنسيق مخرجاته لهذه
  الأداة؛ لذا انسخ القيم يدويًا إلى JSON واذكر الأمر باعتباره
  المصدر.

وفقًا لمرجع الأذونات في Learn، يتطلب إدراج النماذج الإذن
`Microsoft.CognitiveServices/locations/models/read` ويتطلب إدراج عمليات النشر
الإذن `Microsoft.CognitiveServices/accounts/deployments/read`. ولدى دور
Reader المضمّن الإذن `*/read` على مستوى مستوى التحكم، لذا فهو يغطي الأمرين. هذه المعلومة مأخوذة
من الوثائق؛ ولم يُنفذ ذلك على اشتراك.

لا تضع مطلقًا مفاتيح أو رموزًا مميزة أو معرّفات مستأجر أو اشتراك أو نقاط نهاية في هذه الملفات.
تفحص الاختبارات الملفات في هذا المجلد بحثًا عن معرّفات GUID ومسارات موارد Azure وأسماء مضيفي
نقاط النهاية والرموز المميزة لحاملها والنصوص الشبيهة بالمفاتيح ومسارات ملفات تعريف المستخدم،
لكنها لا تستطيع فحص ملفاتك الخاصة.

### التحقق من صحة نشر مشترك (المدرّسون)

النشر المشترك هو نشر تصل إليه الصفوف عبر اتصال مشروع أو
بوابة. لا تقرأ هذه الخطوات إلا البيانات الوصفية:

1. اقرأ اسم النموذج وإصداره والناشر الخاصين بعملية النشر (`properties.model`),
   ووحدة SKU الخاصة به (`sku.name`) وخيار الترقية الخاص به (`properties.versionUpgradeOption`).
   مرجع Deployments - List (API 2024-10-01) يصفها:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   لم يتم التحقق هنا من أمر Azure CLI لسرد عمليات النشر.
2. اكتب إدخالًا واحدًا في قائمة الجرد. `deployment_type` هو اسم SKU. ضَع
   الإصدار الذي راجعته في `version` والإصدار الذي تقدّمه عملية النشر حاليًا
   في `resolved_version`؛ ويُرفض عدم التطابق. يجب أن تكون سياسة الترقية
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` و
   `OnceCurrentVersionExpired` قد تنقل عملية النشر إلى إصدار آخر، كما أن
   عملية النشر التي لا يتحدد لها إصدار صراحةً تحصل على إصدار افتراضي قد يتغير.
3. أدرج التبعيات المخفية (وأدوات التقييم ونماذج الأدوات وتعريفات الوكلاء
   وأجهزة التوجيه) على أنها `dependencies`.
4. عندما يسبق النموذجَ اتصالٌ بمشروع أو بوابة، فتحقق من
   الطرفين ومن إصدار الواجهة الخلفية الفعلي. الاتصال العامل لا يعني الموافقة على
   النموذج.
5. أعد تشغيل الفحص المسبق بعد أي تغيير في الإصدار أو المنطقة أو SKU، وبعد أي
   إشعار من الموفّر، وشهريًا.

## الفحص المسبق لـ Foundry Local

### ما الذي يفحصه

تُجرى الفحوصات بهذا الترتيب. يأتي Python وSDK من البيئة، وتأتي فحوصات
الكتالوج من ملفي كتالوج محفوظين، ويأتي الاختبار الاستكشافي من تشغيل مباشر:

1. إصدار Python بين 3.11 و3.14، وهو النطاق الذي يدعمه إصدار SDK المثبّت.
2. الإصدار المثبّت من `foundry-local-sdk` هو الإصدار المثبّت المحدد تمامًا.
3. الاسم المستعار موجود في الكتالوج. لا يُستعاض عنه بأي نموذج آخر.
4. يأتي الاسم المستعار ومتغير CPU الخاص به من `Public` مصدر يتضمن ترخيصًا
   `apache-2.0` من نوع `MIT` أو
   ويُدرج متغير CPU حجم التنزيل. يُعرض الحجم ليتسنى للمتعلم الاطلاع عليه قبل أي تنزيل.
5. يتطلب درس الوكيل أن تكون علامة استدعاء الأدوات في الكتالوج صحيحة. كل من العلامة
   الخاطئة وعدم إبلاغ الكتالوج عن العلامة يعنيان أن النموذج غير مؤهل.
6. يجتاز الاختبار الاستكشافي. يُقبل النموذج بناءً على سلوكه، لا على علامة: فقد
   يُبلغ النموذج عن صحة العلامة ومع ذلك يفشل في دورة استدعاء الأداة والعودة. يحتاج درس
   المحادثة إلى رد قصير، ويحتاج درس الوكيل إلى دورة استدعاء أداة والعودة.

من دون `--live` لا يوجد اختبار استكشافي، لذا فإن أفضل نتيجة هي NOT EXECUTED
(`probe_not_run`، أو `sdk_not_installed` عندما يكون SDK غير مثبت). لا يُقبل إلا
الاختبار الاستكشافي الناجح. يتغلب الرفض دائمًا على سبب NOT EXECUTED، ويُدرجان كلاهما.
ويُدرجان كلاهما.

الاسم المستعار غير الموجود سببٌ للرفض هنا. في الدرس، عيّن الاسم المستعار في الشيفرة وقت
التشغيل، وتخطَّ التنفيذ برسالة واضحة؛ ولا تستبدله مطلقًا بنموذج آخر.

### حفظ الكتالوج

تقرأ الأداة الكتالوج من ملفين محفوظين من واجهة سطر الأوامر لـ Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

يبدأ التشغيل الأول لواجهة سطر الأوامر تلك خدمة Foundry Local وقد ينزّل
موفّرات التنفيذ. لا يشغّل الفحص المسبق واجهة سطر الأوامر. يكتب Windows PowerShell 5.1
بترميز UTF-16 عند إعادة توجيه المخرجات باستخدام `>`؛ ولا تقرأ الأداة إلا UTF-8 وتُبلغ عن
`catalog_unreadable` بدلًا من التخمين.

### تشغيله

درس وكيل يستخدم اسمًا مستعارًا تشير علامة الكتالوج له إلى خطأ:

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

تاريخ الفحص هو تاريخ اليوم بتوقيت UTC. لا يتوفر Foundry Local على هذا الجهاز، لذا
يُدرج الرفض بجانب سبب NOT EXECUTED. الاسم المستعار الذي يجتاز
جميع فحوصات الكتالوج على جهاز لا يتوفر عليه Foundry Local تكون نتيجته NOT EXECUTED، وهذا
لا يعني مطلقًا الفشل ولا التنزيل:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python وSDK

| Python | SDK المثبّت | النتيجة |
|---|---|---|
| من 3.11 إلى 3.14 | `foundry-local-sdk` 2.4.1 | تابع فحوصات الكتالوج. |
| من 3.11 إلى 3.14 | أي إصدار آخر | مرفوض، `sdk_outside_pin`. |
| من 3.11 إلى 3.14 | لا شيء | NOT EXECUTED، `sdk_not_installed`. |
| 3.15 أو أحدث، أو أقل من 3.11 | أي شيء | مرفوض، `python_version_unsupported`. |

ثبّت إصدار SDK في متطلبات الدرس على النحو التالي:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

تعلن الحزم ذات الإصدارين 2.4.1 و2.5.0 عن `Requires-Python: <3.15,>=3.11`. من دون علامة
يحل pip على Python 3.15 بصمت إلى سلسلة الإصدارات القديمة 1.2.x (وقد شوهد الإصدار 1.2.4
بدلًا منه) دون أن يفشل. ومع العلامة، يفشل pip بوضوح. لا تشغّل مطلقًا
`pip install foundry-local`؛ فهذا الاسم عنصر نائب غير ذي صلة تابع لجهة خارجية.
ثبّت من مصدر الحزم المعتمد لدى مؤسستك. الفحص المسبق أكثر
صرامةً من قاعدة pip `==`؛ فإصدار ما قبل الإصدار أو ما بعده، أو إصدار محلي مثل
`2.4.1+cpu` هو `sdk_outside_pin`.

أظهرت اختبارات الدخان المسجلة عند اختيار الإصدار المثبّت أن تدفق
أداة الطقس الرسمية أجاب بشكل صحيح باستخدام `qwen2.5-0.5b` على إصدارات SDK 2.2.1 و2.3.0 و2.3.1 و2.4.0
و2.4.1، بينما رفضه SDK 2.5.0. شغّل الاختبار الاستكشافي المباشر قبل تغيير
الإصدار المثبّت.

### الاختبار الاستكشافي المباشر

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

مع `--live` وفي غياب ملفات الكتالوج، تأتي قوائم الأسماء المستعارة والمتغيرات من
SDK المثبّت. وعند وجود ملفي الكتالوج، يتولى الملفان توفير الكتالوج ويُستخدم SDK
للاختبار الاستكشافي فقط. `--cache-dir` يوجّه SDK إلى ذاكرة تخزين مؤقت للنماذج.

- يجب أن يكون المتغير موجودًا مسبقًا في ذاكرة التخزين المؤقت المحلية. أما المتغير غير المخزّن مؤقتًا فيُ
  تخطّيه (مع نتيجة NOT EXECUTED، `probe_skipped`) ولا يُنزّل مطلقًا.
- يجتاز درس المحادثة برد يتراوح بين كلمة واحدة و40 كلمة.
- يجتاز درس الوكيل دورة استدعاء أداة والعودة باستخدام أداة للقراءة فقط،
  `lookup_course_topic`: يجب أن يستدعي النموذج الأداة، وأن يستخدم الاسم الصحيح و
  وسيطات صالحة، وأن يعثر البحث على الموضوع، وأن
  تستخدم الإجابة النهائية النتيجة.
- يُقتطع نص خطأ الاختبار الاستكشافي عند 500 حرف. قد يتضمن مسارات محلية، لذا
  اقرأه قبل مشاركته.
- لا يستدعي الفحص المسبق مطلقًا دوال SDK التي تنزّل نموذجًا أو
  موفّرات التنفيذ، أو تسجّل نموذجًا أو تبدأ خدمة ويب. يفشل الاختبار إذا
  ظهر أحد هذه الأسماء في الشيفرة.
- لم يُشغّل المسار المباشر على SDK حقيقي. راجع نهاية هذا الملف.

### دورة حياة النماذج المحلية

لم يُعثر على سياسة لدورة حياة Foundry Local أو لإيقافه. سجّل عبارة «لم
يُعثر على إشعار» مع التاريخ والمصادر التي تحققت منها في طلب السحب، ثم
تحقق مجددًا قبل النشر وشهريًا. لا يستطيع الفحص المسبق القيام بذلك
نيابةً عنك. يمكنه فقط ملاحظة مغادرة اسم مستعار للكتالوج (`alias_missing`).

يضيف اسم مستعار من نوع `phi-3` التحذير `older_family`: يُفضّل استخدام عائلة أحدث في
العينات. هذا تفضيل للحداثة وليس إشعارًا بالإيقاف، والتحذير
لا يغيّر القرار مطلقًا.

## القواعد واختباراتها

لكل قاعدة وسبب NOT EXECUTED وتحذير اختبار يحمل الاسم `test_` بالإضافة إلى
رمزها. يفشل اختبار الحماية في `tests/test_guards.py` عندما لا تتطابق هذه الجداول مع
الشيفرة.

### قواعد دورة الحياة

| القاعدة | النوع | المقصود | الاختبار |
|---|---|---|---|
| `inventory_incomplete` | غير متحقق منه | مسار العينة أو النموذج أو الموقع أو نوع النشر غير محدد. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | غير متحقق منه | الإصدار فارغ أو latest أو default أو auto، وليس الإصدار المحدد الذي تمت مراجعته. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | مستبعد | تُحلّ عملية النشر إلى إصدار مختلف عن الإصدار الذي تمت مراجعته. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | مستبعد | يمكن لسياسة الترقية نقل عملية النشر إلى إصدار آخر. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | غير متحقق منه | لم تُسجل سياسة ترقية. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | غير متحقق منه | لا يوجد سجل لدورة حياة النموذج والإصدار. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | غير متحقق منه | تغطي السجلات موقعًا آخر، لذا لا يوجد ما يثبت شيئًا لهذا الموقع. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | غير متحقق منه | تغطي السجلات نوع نشر آخر، لذا لا يوجد ما يثبت شيئًا لهذا النوع. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | غير متحقق منه | يتعارض سجلان للتركيبة نفسها بشأن المرحلة أو التواريخ. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | مستبعد | المرحلة هي معاينة. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | مستبعد | المرحلة قديمة. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | مستبعد | المرحلة في طور الإهمال أو مهملة أو متقاعد عنها. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | غير متحقق منه | المرحلة ليست متاحة عمومًا، وليست من المراحل التي يعرفها الفحص المسبق (مثل Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | غير متحقق منه | تاريخ الإهمال مفقود أو ليس تاريخًا. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | غير متحقق منه | تاريخ التقاعد مفقود أو ليس تاريخًا. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | مستبعد | تاريخ الإهمال يوافق تاريخ الحد الفاصل أو يسبقه (غير متحقق منه عندما يكون التاريخ حدًا أدنى). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | مستبعد | تاريخ التقاعد يوافق تاريخ الحد الفاصل أو يسبقه (غير متحقق منه عندما يكون التاريخ حدًا أدنى). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | غير متحقق منه | لا يصح الحد الأدنى إلا للسحابة العامة ولنموذج لم يخضع للضبط الدقيق. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | غير متحقق منه | لا يتضمن الإنجاز النصي دليلًا يوضح مصدر تاريخه. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | غير متحقق منه | لا يسرد السجل أي مصدر. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | غير متحقق منه | تاريخ الفحص بتوقيت UTC مفقود أو ليس تاريخًا أو يتجاوز التاريخ المرجعي. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | غير متحقق منه | تاريخ الفحص أقدم من التاريخ المرجعي بأكثر من شهر تقويمي واحد. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | مستبعد، أو غير متحقق منه عندما تكون التبعية | تبعية مخفية (أداة تقييم أو نموذج أداة أو تعريف وكيل أو جهاز توجيه) قد أخفقت في القواعد نفسها. | `LifecycleRuleTests.test_ineligible_dependency` |

### دورة الحياة: NOT EXECUTED

| السبب | النوع | المقصود | الاختبار |
|---|---|---|---|
| `no_inventory` | لم يُنفذ | لا تتضمن قائمة الجرد أي عينة مشحونة، لذا لم يُفحص شيء. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | لم يُنفذ | لا توجد سجلات لدورة الحياة، لذا لا يمكن إثبات أي شيء. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | لم يُنفذ | صُدّرت بيانات دورة الحياة دون تسجيل الدخول؛ لذا فهي ليست دليلًا. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | لم يُنفذ | ملف بيانات مفقود، أو ليس JSON بترميز UTF-8، أو له بنية غير صحيحة. | `LifecycleNotExecutedTests.test_data_unreadable` |

### قواعد Foundry Local

| القاعدة | النوع | المقصود | الاختبار |
|---|---|---|---|
| `python_version_unsupported` | مرفوض | إصدار Python خارج النطاق من 3.11 إلى 3.14 الذي يدعمه SDK المثبّت. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | مرفوض | إصدار foundry-local-sdk المثبّت ليس هو الإصدار المثبّت المحدد تمامًا. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | مرفوض | الاسم المستعار غير موجود في الكتالوج. لا يُستعاض عنه بأي نموذج آخر. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | مرفوض | سجل الاسم المستعار أو متغير CPU الخاص به ليس من مصدر Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | مرفوض | الترخيص مفقود أو ليس apache-2.0 أو MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | مرفوض | ليس للاسم المستعار متغير CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | مرفوض | لا يدرج متغير CPU حجم التنزيل. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | مرفوض | يتطلب درس الوكيل استدعاء الأدوات، وعلامة الكتالوج غير مفعّلة. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | مرفوض | يتطلب درس الوكيل استدعاء الأدوات، ولا يحتوي الكتالوج على علامة. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | مرفوض | أُجري الاختبار الاستطلاعي ولم يجتزْه النموذج، بصرف النظر عما تقوله العلامة. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: لم يُنفذ

| السبب | النوع | ما يعنيه | الاختبار |
|---|---|---|---|
| `sdk_not_installed` | لم يُنفذ | حزمة foundry-local-sdk غير مثبتة، لذا لا توجد بيئة Foundry Local هنا. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | لم يُنفذ | لم تُقدَّم بيانات الكتالوج. مرّر كلا ملفي الكتالوج أو استخدم --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | لم يُنفذ | أحد ملفات الكتالوج مفقود، أو ليس بتنسيق JSON بترميز UTF-8، أو بنيته غير صحيحة. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | لم يُنفذ | لم يُطلب اختبار استطلاعي مباشر. مرّر --live مع نسخة المتغير المخزنة مؤقتًا. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | لم يُنفذ | المتغير غير موجود في ذاكرة التخزين المؤقت للنماذج المحلية؛ فهذه الفحوصات الأولية لا تُنزّل شيئًا. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | لم يُنفذ | تعذّر فتح بيئة التشغيل المباشرة. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: تحذيرات

| تحذير | النوع | ما يعنيه | الاختبار |
|---|---|---|---|
| `older_family` | تحذير | عائلة phi-3 أقدم؛ لذا يُفضّل استخدام عائلة أحدث في العينات الجديدة. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | تحذير | اكتمل الاختبار الاستطلاعي، لكن تعذّر إغلاق SDK. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## حالات أخرى واختباراتها

| الحالة | الاختبار |
|---|---|
| تُقبل مجموعة مؤهلة ومدعومة بأدلة إذا كان تاريخا الإنجاز الرئيسيان لاحقين | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| يُرفض تاريخ إنجاز رئيسي يوافق تاريخ الحد الفاصل | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| يُقبل حد أدنى يقع بعد تاريخ الحد الفاصل بيوم واحد | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| يُرفض النموذج إذا وقع أي من تاريخي الإنجاز الرئيسيين ضمن النافذة | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| يُحدَّد تاريخ الحد الفاصل عند نهاية الشهر | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` الإصدار 2025-12-11 مع تاريخ إيقاف 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` الإصدار 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| حالة إيقاف لا تظهر إلا في حاشية | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| كل عيّنة رفض تفعّل قاعدتها الخاصة | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| يُرفض النموذج إذا كان المُقيِّم متوقفًا بالفعل | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| تصدير دون مصادقة: لم يُنفذ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| تُسجّل صفر مكالمات شبكة لكل نتيجة من نتائج دورة الحياة | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| لا يُقبل درس المحادثة إلا بعد اجتياز اختبار استطلاعي | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| لا يُقبل درس الوكيل إلا بعد جولة ذهاب وإياب ناجحة للأدوات | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| جهاز لا يحتوي على Foundry Local: لم يُنفذ، ولم يُفتح أي شيء | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| لا تمسّ عملية التشغيل المباشرة متغيرًا غير مخزّن مؤقتًا | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## البيانات التجريبية

جميع البيانات التجريبية ملفات JSON تعمل دون اتصال، وتتضمن `description`. ولا يحتوي أي منها على مستأجر، أو
اشتراك، أو اسم نشر، أو مفتاح، أو نقطة نهاية.

| البيانات التجريبية | المحتوى |
|---|---|
| `lifecycle/records.json` | سجلات دورة الحياة. يحتوي كل من `gpt-5.2`, `gpt-4o-mini` و `mistral-document-ai-2512` على قيم مقروءة من قائمة النماذج الإقليمية وجدول الإيقاف بتاريخ 2026-12-11 (إن `gpt-5.2` الإيقاف هو حد أدنى). كل `example-*` سجل اصطناعي. |
| `lifecycle/records_unauthenticated.json` | محاولة تصدير دون تسجيل الدخول. |
| `lifecycle/inventory_eligible.json` | عينات اصطناعية تُقبل بتاريخ 2026-12-11. |
| `lifecycle/inventory_regression.json` | عينات الانحدار الثلاث، وكلها مرفوضة بتاريخ 2026-12-11. |
| `lifecycle/inventory_rejections.json` | عينات اصطناعية، تفعّل كل منها قاعدة واحدة. |
| `lifecycle/inventory_empty.json` | لا توجد عينات: لم يُنفذ. |
| `foundry_local/aliases.json` | بنية `foundry model list -o json`: تسعة سجلات منسوخة من تصدير حقيقي وثلاثة سجلات اصطناعية `example-*` لقواعد المصدر والترخيص والحجم. |
| `foundry_local/variants.json` | بنية `foundry model list --variants -o json`، مع التقسيم نفسه بين البيانات الحقيقية والاصطناعية. |
| `foundry_local/environments.json` | توليفات مسماة من Python وSDK، تشمل Python 3.15 وSDK بإصداري 2.5.0 و1.2.4. هذه أوصاف وليست مفسرات حقيقية. |
| `foundry_local/probe_results.json` | نتائج اختبارات استطلاعية مستخدمة كبدائل للاختبار. سُجل الإخفاقان من SDK 2.5.0؛ أما الأشكال الناجحة وغير المخزنة مؤقتًا فهي مُنشأة. |

المسارات في قوائم الجرد هي عناصر نائبة، وليست ملفات في هذا المستودع.
قُرئت تواريخ السجلات الحقيقية في 2026-12-11 وستصبح قديمة: حدّث
بياناتها من المصادر قبل الاعتماد عليها لاتخاذ قرار جديد.

## ما لم يتم التحقق منه

- لم يُجرَ الاختبار الاستطلاعي المباشر لـFoundry Local باستخدام SDK حقيقي. ولا تختبره الاختبارات
  إلا عبر SDK وهمي (`tests/_fake_sdk.py`).
- لم يتم التحقق مما إذا كانت تهيئة SDK أو إدراج كتالوجه يُجري
  طلبات شبكة. تعامل مع `--live` على أنه قد يستخدم الشبكة.
- لم يتم التحقق من كيفية ربط كتالوج SDK بـ `Public` المصدر. في إحدى
  الجولات المسجلة، أدرج SDK عدد 52 اسمًا مستعارًا، بينما أدرج CLI عدد 53، دون
  `deepseek-r1-1.5b`. يُظهر الكتالوج المباشر ذلك الاسم المستعار على أنه `alias_missing` ويُظهر تصدير
  CLI على أنه `no_cpu_variant`. كلاهما يرفضان.
- لم يتم التحقق من أشكال مخرجات `az cognitiveservices model list` ولا من مخرجات أمر
  يسرد عمليات النشر.
- تستخدم الإخفاقات المسجلة SDK 2.5.0، وليس الإصدار المثبت 2.4.1. ولم يُجرَ
  `lookup_course_topic` الاختبار الاستطلاعي على الإصدار 2.4.1.
- يُفترض وجود متغير CPU واحد لكل اسم مستعار: أول متغير في القائمة.
- تُقرأ التواريخ والأوقات التي لا تتضمن إزاحة زمنية على أنها بتوقيت UTC.
- اختبارات الحماية هي وسائل إنذار، وليست إثباتات. فهي تفحص عمليات الاستيراد والأسماء، ولا
  يمكنها إثبات عدم وجود مسار برمجي يصل إلى الشبكة.
- أُجريت الاختبارات على Windows فقط، باستخدام Python من الإصدار 3.10 إلى 3.15.2. أما
  حالة Python 3.15 للفحوصات الأولية لـFoundry Local، فتُفحص باستخدام بيئة موصوفة،
  وليس باستخدام SDK على مفسر 3.15 حقيقي، لأن SDK المثبت لا
  يدعم الإصدار 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->