# মডেল প্রিফ্লাইট

দুটি ছোট পরীক্ষা, যা একজন অবদানকারীকে তারিখসহ প্রমাণ দেখাতে সাহায্য করে যে একটি
মডেল কোনো পাঠে ব্যবহার করা যেতে পারে। মডেলের ওপর নির্ভরশীল কোনো নমুনা
মার্জ বা প্রকাশ করার আগে একটি চালান, এবং এর আউটপুট পুল রিকোয়েস্টের সঙ্গে রাখুন।

| টুল | যে প্রশ্নের উত্তর দেয় | ফাইল |
|---|---|---|
| লাইফসাইকেল প্রিফ্লাইট | এই ক্লাউড মডেলটি কি, ঠিক এই সংস্করণ, অঞ্চল ও ডিপ্লয়মেন্টের ধরনে, পর্যালোচনার তারিখের ছয় ক্যালেন্ডার মাস পরেও পরিবেশিত হচ্ছে? | `lifecycle_preflight.py` |
| Foundry Local প্রিফ্লাইট | পিন করা SDK-সহ মেশিনে কোনো পাঠে এই Foundry Local অ্যালিয়াস ব্যবহার করা যাবে কি? | `foundry_local_preflight.py` |

দুটি টুলই শুধু Python-এর স্ট্যান্ডার্ড লাইব্রেরি ব্যবহার করে। প্রতিটি হলো সাধারণ
ফাংশনের একটি সেট, যা একটি রেফারেন্স তারিখ ও ডেটা নিয়ে কারণসহ একটি সিদ্ধান্ত
ফেরত দেয়, সঙ্গে থাকে একটি সরল কমান্ড-লাইন ইন্টারফেস। লাইফসাইকেল প্রিফ্লাইট আপনার দেওয়া দুটি JSON ফাইল পড়ে
এবং কোনো নেটওয়ার্ক কল করে না। Foundry Local প্রিফ্লাইট
সংরক্ষিত ক্যাটালগ ফাইল পড়ে; শুধু ঐচ্ছিক `--live` প্রোবটি ইনস্টল করা SDK ব্যবহার করে।
কোনো টুলই মডেল ডাউনলোড করে না বা Foundry Local পরিষেবা চালু করে না।

| এক্সিট কোড | সিদ্ধান্ত | অর্থ |
|---|---|---|
| 0 | গৃহীত | প্রতিটি আইটেম প্রতিটি নিয়মে উত্তীর্ণ হয়েছে। |
| 1 | প্রত্যাখ্যাত | অন্তত একটি নিয়ম কোনো আইটেম প্রত্যাখ্যান করেছে। |
| 2 | সম্পাদিত হয়নি | কিছুই প্রমাণিত হয়নি: কোনো ডেটা, টুলিং বা সাইন-ইন ছিল না। এটি ব্যর্থতা নয়, অনুমোদনও নয়। পার্স করা যায় না এমন কমান্ড-লাইনও 2 এক্সিট কোড দেয়। |

প্রতিটি টুল তার JSON ফলাফল stdout-এ এবং একটি সংক্ষিপ্ত সারাংশ stderr-এ প্রিন্ট করে।
PowerShell-এ এক্সিট কোড পড়তে `$LASTEXITCODE`. `--output PATH` এটিও লেখে
JSON-কে UTF-8 ফাইলে।

গৃহীত ফলাফলটি তারিখসহ একটি রেকর্ড, নিশ্চয়তা নয়। প্রদানকারীরা তাদের
সময়সূচি বদলাতে পারে, জরুরি অবসানও ঘটাতে পারে। প্রিফ্লাইট আবার চালান
মার্জের আগে এবং প্রকাশের আগে, এরপর প্রতি মাসে, এবং লাইফসাইকেল নোটিশের
পরপরই। ইচ্ছাকৃতভাবেই “নিরাপদ” মডেলের কোনো তালিকা নেই:
প্রমাণই হলো সিদ্ধান্ত। প্রিফ্লাইটগুলো ক্লাউড ডিপ্লয়মেন্টের অনুমতি, কোটা,
সংযোগ বা টুল-সমর্থন যাচাই করে না।

## পরীক্ষাগুলো চালান

রিপোজিটরির মূল ডিরেক্টরি থেকে:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

পরীক্ষাগুলোর জন্য নেটওয়ার্ক, Azure সাবস্ক্রিপশন বা Foundry Local লাগে না। এগুলো ব্যবহার করে
এর ফাইলগুলো `fixtures/` এবং টেস্ট ডাবল, আর কোনো প্রিফ্লাইট
নেটওয়ার্ক সংযোগ খুললে পরীক্ষা ব্যর্থ হয়। Python 3.10, 3.11, 3.12, 3.13, 3.14 এবং 3.15.2-এ এগুলো পাস করে
(শুধু Windows-এ চালানো হয়েছে, 2026-12-12 তারিখে). কিছু পরীক্ষা অল্প সময়ের জন্য `scratch-*`
পরীক্ষার ফাইলগুলোর পাশে ফোল্ডার লেখে এবং পরে সরিয়ে দেয়; কোনো
বাধাপ্রাপ্ত চালানোর পর ফোল্ডার থেকে গেলে সেগুলো মুছে দিন।

## লাইফসাইকেল প্রিফ্লাইট

### এটি কী সিদ্ধান্ত নেয়

প্রতিটি বিতরণ করা নমুনার জন্য প্রিফ্লাইট মডেল, সঠিক সংস্করণ,
অবস্থান, ডিপ্লয়মেন্টের ধরন ও আপগ্রেড নীতি নিয়ে একটি টিউপল তৈরি করে এবং তা একটি লাইফসাইকেল
রেকর্ডের সঙ্গে মিলিয়ে দেখে। গোপন নির্ভরতা (গ্রেডার, টুল মডেল, এজেন্ট সংজ্ঞা বা
রাউটার) একই নিয়মের আওতায় পড়ে, এবং কোনো নির্ভরতা ব্যর্থ হলে নমুনাটি প্রত্যাখ্যাত হয়। একটি
ডিপ্লয়মেন্টের নাম বা এনভায়রনমেন্ট ভেরিয়েবল মডেলের পরিচয় নয়:
এটি আসলে কোন মডেলে রূপ নেয়, তা লিখে রাখুন।

কাটঅফ হলো রেফারেন্স তারিখের সঙ্গে ছয় ক্যালেন্ডার মাস যোগ করে, মাসের
শেষ দিনে সীমাবদ্ধ করা: 2026-12-11 থেকে 2027-06-11 এবং 2026-08-31 থেকে 2027-02-28। একটি
নমুনা তখনই গৃহীত হয়, যখন অবচয় ও অবসান—দুটিই
কাটঅফের পরে হয়। কাটঅফের দিন কোনো মাইলস্টোন থাকলে তা প্রত্যাখ্যাত হয়।
অবসানের পর মডেলে অনুরোধ করলে ফেরত আসে `410 Gone`.

টুলটি নিরাপত্তার খাতিরে ডিফল্টভাবে বন্ধ থাকে। প্রত্যাখ্যান দুই ধরনের:

| ধরন | যখন | অবদানকারী কী করতে পারেন |
|---|---|---|
| বাদ দেওয়া হয়েছে | প্রমাণ বলছে মডেলটি উপযুক্ত নয়: প্রিভিউ, লিগ্যাসি, অবচয়াধীন, অবচিত বা অবসিত পর্যায়; সময়সীমার মধ্যে কোনো মাইলস্টোন; অথবা এমন আপগ্রেড নীতি বা ডিপ্লয়মেন্ট, যা অন্য সংস্করণে চলে যেতে পারে। | অন্য মডেল বেছে নিন। |
| যাচাই হয়নি | প্রমাণ অনুপস্থিত, পুরোনো, পরস্পরবিরোধী বা অন্য অঞ্চল, ডিপ্লয়মেন্টের ধরন কিংবা সংস্করণ-সম্পর্কিত; অথবা কোনো তারিখ শুধু নিম্নসীমা, যা কাটঅফের পরে নয়। | প্রমাণ ঠিক করুন, অথবা শুধু স্থানীয় অনুশীলনটি দিন। |

### নিম্নসীমা ও পর্যায়

কোনো রেকর্ডে তারিখকে নিম্নসীমা হিসেবে চিহ্নিত করা যেতে পারে, যার অর্থ “এর আগে নয়”। কোনো নিম্নসীমা
কাটঅফের পরে হলে উত্তীর্ণ হয়; কাটঅফের দিন বা তার আগে হলে যাচাই হয়নি, কারণ
প্রকৃত তারিখটি যে পরে, তা জানা নেই। নিম্নসীমা অনুমোদিত হবে শুধু তখনই, যখন
রেকর্ডে বলা আছে `cloud` হলো `public` এবং `fine_tuned` হলো `false`. কোনো
প্রকাশক ব্যতিক্রমী লাইফসাইকেল অনুসরণ করেন কি না, তা পর্যালোচকের সিদ্ধান্ত—
টুলের নয়।

শুধু নীতির হিসাব থেকে নিম্নসীমা নির্ধারণ করবেন না। প্রকাশিত
অবসানের তারিখ `gpt-5.2` সংস্করণটির `2025-12-11` হলো 2027-06-08, সংস্করণের তারিখের 18 মাস পরের তারিখের তিন দিন আগে
সংস্করণের তারিখের 18 মাস পর (2027-06-11), তাই নীতি থেকে হিসাব করা তারিখ
প্রকৃত তারিখের চেয়ে পরে হতে পারে। নিম্নসীমা রেকর্ড করুন শুধু তখনই, যখন কোনো
নথি তা নিশ্চিত করে, এবং প্রমাণে সেই নথির নাম উল্লেখ করুন।

শুধু `GenerallyAvailable` (অথবা `GA`) উত্তীর্ণ হয়। Models API আরও জানাতে পারে
`Stable`, যেটিকে প্রিফ্লাইট যাচাই হয়নি বলে গণ্য করে: অবসান-সময়সূচিতে পর্যায়টি নিশ্চিত করুন এবং রেকর্ড করুন
প্রমাণসহ। `GenerallyAvailable` প্রমাণের সঙ্গে।

### ইনপুট

দুটি JSON ফাইল। `fixtures/lifecycle/` -এর ফিক্সচারগুলোতে প্রতিটি ফিল্ডের উদাহরণ দেখানো হয়েছে।

ইনভেন্টরি হলো একটি অবজেক্ট, যাতে থাকে একটি `samples` তালিকা (সাধারণ তালিকাও কাজ করে), প্রতিটি বিতরণ করা নমুনার জন্য একটি
এন্ট্রি:

| ফিল্ড | অর্থ |
|---|---|
| `sample_path` | যে নোটবুক, স্ক্রিপ্ট বা পাঠ ফাইলটি মডেল ব্যবহার করে। |
| `publisher` | ঐচ্ছিক। মডেল প্রকাশক। |
| `model` | প্রদানকারী যে নামে মডেলটি প্রকাশ করেন। |
| `version` | পর্যালোচনা করা সঠিক সংস্করণ। `latest`, `default`, `auto` এবং ফাঁকা মান প্রত্যাখ্যাত হয়। |
| `location` | ডিপ্লয়মেন্টের Azure অঞ্চল। |
| `deployment_type` | ডিপ্লয়মেন্ট SKU, যেমন `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` এটিও গ্রহণযোগ্য). ডিপ্লয়মেন্টকে অন্য সংস্করণে সরিয়ে নিতে পারে এমন নীতি প্রত্যাখ্যাত হয়। |
| `resolved_version` | ঐচ্ছিক। ডিপ্লয়মেন্টে বর্তমানে পরিবেশিত সংস্করণ। এর মান `version` থেকে আলাদা হলে অ্যালিয়াস সরানো হয়েছে বলে প্রত্যাখ্যাত হয়। |
| `dependencies` | ঐচ্ছিক। গোপন নির্ভরতা, প্রতিটিতে একটি `role` এবং একই টিউপল ফিল্ড থাকবে; যেমন, গ্রেডার মডেল। |

লাইফসাইকেল ডেটা হলো একটি অবজেক্ট, যাতে থাকে একটি `records` তালিকা (সাধারণ তালিকাও কাজ করে)
এবং `authenticated`:

| ফিল্ড | অর্থ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | রেকর্ডে বর্ণিত টিউপল। অন্য অঞ্চল বা ডিপ্লয়মেন্টের ধরনের রেকর্ড এখানে প্রমাণ হিসেবে গণ্য হবে না। |
| `cloud`, `fine_tuned` | নিম্নসীমা অনুমোদনের জন্য দুটিই প্রয়োজন: `public` এবং `false`. |
| `stage` | `GenerallyAvailable` অথবা `GA` উত্তীর্ণ হয়। `Preview` এবং `Legacy` বাদ দেওয়া হয়, একইভাবে `Deprecating`, `Deprecated` এবং `Retired`. |
| `deprecation_date`, `retirement_date` | এমন একটি তারিখ, যেমন `2027-06-08` অথবা তারিখ ও সময়। মান অনুপস্থিত বা অবৈধ হলে যাচাই হয়নি বলে গণ্য হবে। |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` যখন তারিখটি শুধু একটি নিম্নসীমা। |
| `deprecation_evidence`, `retirement_evidence` | প্রতিটি তারিখের উৎস কোথায়, তা লেখা। আবশ্যক। |
| `sources` | অন্তত একটি উৎস: নথির লিংক অথবা চালানো কমান্ড। |
| `checked_utc` | ডেটা পড়ার UTC তারিখ। রেফারেন্স তারিখের তুলনায় এক ক্যালেন্ডার মাসের বেশি পুরোনো হলে যাচাইটি বাসি। |
| `authenticated` | নিজে ঘোষিত: প্রিফ্লাইট এটি যাচাই করতে পারে না। `false` মানে ডেটা সাইন-ইন না করে এক্সপোর্ট করা হয়েছে; এটি প্রমাণ নয় এবং রানটি সম্পাদিত হয়নি। |

### চালান

আউটপুট একই রাখতে `--reference-date` নির্দিষ্ট করুন; প্রতিদিনের তারিখ ব্যবহার করতে এটি বাদ দিন
UTC-তে।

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

রিগ্রেশন ইনভেন্টরিতে রয়েছে `gpt-5.2` সংস্করণ `2025-12-11`, `gpt-4o-mini`
সংস্করণ `2024-07-18` এবং একটি Mistral মডেল, যার অবচয়ের কথা শুধু একটি
সময়সূচির পাদটীকায় বলা হয়েছে। ওই তারিখে তিনটিই প্রত্যাখ্যাত হয়:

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

সাইন-ইন না করে এক্সপোর্ট করা ডেটা প্রমাণ নয়। রানটি সম্পাদিত হয়নি এবং
কোনো নেটওয়ার্ক কল করে না:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

নিজের নমুনাগুলো পর্যালোচনা করতে একই কমান্ড নিজের ফাইলগুলোতে চালান:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

ফাঁকা ইনভেন্টরি, অনুপস্থিত বা অপাঠ্য ফাইল এবং কোনো রেকর্ডবিহীন লাইফসাইকেল ফাইলও
সম্পাদিত হয়নি বলে গণ্য হবে, কারণ কিছুই যাচাই করা হয়নি।

### ফলাফল পড়ুন

প্রতিটি নমুনার জন্য JSON `review_records` তালিকায় একটি পর্যালোচনা রেকর্ড থাকে।
রেকর্ডটি পুল রিকোয়েস্টে পেস্ট করুন।

| পর্যালোচনা-রেকর্ডের ফিল্ড | JSON কী |
|---|---|
| নমুনার পাথ | `sample_path` |
| মডেল ও সংস্করণ | `model`, `version` এবং `resolved_version` |
| অবস্থান | `location` এবং `deployment_type` |
| পর্যায় | `stage` |
| দুটি মাইলস্টোনের প্রমাণ | `deprecation.evidence` এবং `retirement.evidence`, প্রতিটির সঙ্গে তার `date` এবং `basis` (`exact` অথবা `lower_bound`) |
| উৎস | `sources` |
| যাচাইয়ের UTC তারিখ | `checked_utc` |
| পর্যালোচক | `reviewer` |
| কাটঅফ | `cutoff` |
| সিদ্ধান্ত | `decision`, `rejection_kind` এবং `reasons` |
| পরবর্তী পর্যালোচনা | `next_review`: রেফারেন্স তারিখের এক মাস পর, অথবা কোনো মাইলস্টোন সময়সীমায় প্রবেশ করতে চললে তারও আগে। শুধু গৃহীত নমুনার ক্ষেত্রেই এটি থাকে। |

শীর্ষ-স্তরের কী `network_calls` সর্বদা থাকে `0`. এটি একটি ধ্রুবক, কোনো
পরিমাপ নয়: গার্ড পরীক্ষা নিশ্চিত করে যে কোনো টুলই নেটওয়ার্কিং মডিউল ইমপোর্ট করে না
এবং কোনো রান সকেট খোলে না।

### শুধু-পঠন ডেটা সংগ্রহ করুন

শুধু-পঠন উৎস ব্যবহার করুন এবং সেগুলোর নাম উল্লেখ করুন `sources`:

- Microsoft Learn-এ মডেল অবসানের সময়সূচি ও অবসান নীতি:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  এবং
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- আঞ্চলিক মডেল তালিকা (Models - List, API 2024-10-01), যা জানায়
  `lifecycleStatus` এবং `deprecation.inference`, অবসানের তারিখ:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI কোয়েরি `az cognitiveservices model list --location <region>`
  আঞ্চলিক মডেলের মেটাডেটা পড়ে। এই
  টুলের জন্য আউটপুটের কাঠামো যাচাই করা হয়নি, তাই মানগুলো হাতে JSON-এ কপি করুন এবং
  উৎস হিসেবে কমান্ডটির নাম উল্লেখ করুন।

Learn-এর অনুমতি-সংক্রান্ত রেফারেন্স অনুযায়ী, মডেলের তালিকা করতে প্রয়োজন
`Microsoft.CognitiveServices/locations/models/read` এবং ডিপ্লয়মেন্টের তালিকা করতে
প্রয়োজন `Microsoft.CognitiveServices/accounts/deployments/read`. বিল্ট-ইন
Reader ভূমিকার রয়েছে `*/read` কন্ট্রোল প্লেনে, তাই এটি উভয় ক্ষেত্রেই প্রযোজ্য। এই তথ্য
ডকুমেন্টেশন থেকে নেওয়া; কোনো সাবস্ক্রিপশনে চালিয়ে দেখা হয়নি।

এই ফাইলগুলোতে কখনোই কী, টোকেন, টেন্যান্ট বা সাবস্ক্রিপশন আইডি, কিংবা এন্ডপয়েন্ট রাখবেন না।
পরীক্ষাগুলো এই ফোল্ডারের ফাইলগুলোতে GUID, Azure রিসোর্স পাথ এবং
এন্ডপয়েন্টের হোস্টনেম, বেয়ারার টোকেন, কী-এর মতো স্ট্রিং ও ব্যবহারকারী-প্রোফাইলের পাথ খোঁজে,
কিন্তু আপনার নিজের ফাইলগুলো পরীক্ষা করতে পারে না।

### শেয়ার করা ডিপ্লয়মেন্ট যাচাই করুন (প্রশিক্ষকবৃন্দ)

শেয়ার করা ডিপ্লয়মেন্ট হলো এমন একটি ডিপ্লয়মেন্ট, যেখানে কোনো ক্লাস প্রজেক্ট সংযোগ বা
গেটওয়ের মাধ্যমে পৌঁছায়। এই ধাপগুলোতে শুধু মেটাডেটা পড়া হয়:

1. ডিপ্লয়মেন্টের মডেলের নাম, সংস্করণ এবং প্রকাশক পড়ুন (`properties.model`),
   এর SKU (`sku.name`) এবং এর আপগ্রেড বিকল্প (`properties.versionUpgradeOption`).
   Deployments - List রেফারেন্স (API 2024-10-01) এগুলোর বিবরণ দেয়:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   ডিপ্লয়মেন্ট তালিকাভুক্ত করার Azure CLI কমান্ডটি এখানে যাচাই করা হয়নি।
2. একটি ইনভেন্টরি এন্ট্রি লিখুন। `deployment_type` হলো SKU-এর নাম।
   আপনার পর্যালোচনা করা সংস্করণটি `version` এবং ডিপ্লয়মেন্টে এখন যে সংস্করণটি ব্যবহৃত হচ্ছে
   এখানে `resolved_version`লিখুন; অমিল হলে প্রত্যাখ্যান করা হয়। আপগ্রেড নীতি অবশ্যই
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` হতে হবে এবং
   `OnceCurrentVersionExpired` ডিপ্লয়মেন্টকে অন্য সংস্করণে নিতে পারে, আর
   সুস্পষ্ট সংস্করণ নির্দিষ্ট না করা ডিপ্লয়মেন্টে এমন একটি ডিফল্ট সংস্করণ থাকে, যা পরিবর্তিত হতে পারে।
3. লুকানো নির্ভরতাগুলো তালিকাভুক্ত করুন (গ্রেডার, টুল মডেল, এজেন্ট সংজ্ঞা,
   রাউটার) হিসেবে `dependencies`.
4. যখন কোনো প্রজেক্ট সংযোগ বা গেটওয়ে মডেলের সামনে থাকে, তখন পরীক্ষা করুন
   উভয় প্রান্ত এবং প্রকৃত ব্যাকএন্ড সংস্করণ। সংযোগটি সচল থাকলেই মডেলটির
   অনুমোদন নিশ্চিত হয় না।
5. সংস্করণ, অঞ্চল বা SKU পরিবর্তনের পরে, কোনো
   প্রোভাইডারের বিজ্ঞপ্তি পাওয়ার পরে এবং প্রতি মাসে আবার প্রি-ফ্লাইট চালান।

## Foundry Local প্রি-ফ্লাইট

### এটি যা যাচাই করে

যাচাইগুলো এই ক্রমে চলে। Python ও SDK পরিবেশ থেকে আসে,
ক্যাটালগ যাচাইগুলো সংরক্ষিত দুটি ক্যাটালগ ফাইল থেকে, আর প্রোবটি সরাসরি চালানো হয়:

1. Python হলো 3.11 থেকে 3.14-এর মধ্যে, যা পিন করা SDK-এর পরিসর।
2. ইনস্টল করা `foundry-local-sdk` পিন করা রিলিজের সঙ্গে হুবহু মেলে।
3. অ্যালিয়াসটি ক্যাটালগে রয়েছে। অন্য কোনো মডেল তার বদলে ব্যবহার করা হয় না।
4. অ্যালিয়াস ও এর CPU ভ্যারিয়েন্ট এসেছে `Public` উৎস থেকে, যার
   `apache-2.0` অথবা `MIT` লাইসেন্স রয়েছে এবং CPU ভ্যারিয়েন্টে ডাউনলোডের আকার উল্লেখ করা আছে।
   ডাউনলোডের আগে শিক্ষার্থী যাতে আকারটি দেখতে পারে, সে জন্য সেটি জানানো হয়।
5. এজেন্ট পাঠের জন্য ক্যাটালগের টুল-কলিং ফ্ল্যাগটি true হতে হবে। ফ্ল্যাগটি false
   হওয়া এবং ক্যাটালগে ফ্ল্যাগটির তথ্য না থাকলে—দুই ক্ষেত্রেই মডেলটি অনুপযুক্ত।
6. প্রোবটি সফল হয়। কোনো মডেল কী করে তার ভিত্তিতেই সেটিকে অনুমোদন করা হয়, ফ্ল্যাগের ভিত্তিতে নয়: মডেল
   ফ্ল্যাগটি true জানালেও টুলের সঙ্গে রাউন্ড ট্রিপে ব্যর্থ হতে পারে। চ্যাট পাঠের
   জন্য সংক্ষিপ্ত উত্তর দরকার, আর এজেন্ট পাঠের জন্য টুলের সঙ্গে রাউন্ড ট্রিপ দরকার।

যদি `--live` না থাকে, তাহলে প্রোব চালানো যায় না; সেক্ষেত্রে সেরা ফল হলো NOT EXECUTED
(`probe_not_run`, অথবা `sdk_not_installed` যখন SDK অনুপস্থিত)। কেবল সফল
প্রোবই ACCEPTED হয়। প্রত্যাখ্যানের কারণ সব সময় NOT EXECUTED কারণের চেয়ে অগ্রাধিকার পায়, এবং দুটিই
তালিকাভুক্ত করা হয়।

এখানে অনুপস্থিত অ্যালিয়াস প্রত্যাখ্যাত হয়। পাঠে, রানটাইমে কোডের মধ্যে অ্যালিয়াসটি সমাধান করুন
এবং স্পষ্ট বার্তা দিয়ে এড়িয়ে যান; কখনো অন্য মডেল দিয়ে প্রতিস্থাপন করবেন না।

### ক্যাটালগ সংরক্ষণ করুন

টুলটি Foundry Local CLI থেকে সংরক্ষিত দুটি ফাইলের ক্যাটালগ পড়ে:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

এই CLI প্রথমবার চালালে Foundry Local পরিষেবা শুরু হয় এবং এক্সিকিউশন
প্রোভাইডার ডাউনলোড হতে পারে। প্রি-ফ্লাইট কখনো CLI চালায় না। Windows PowerShell 5.1
রিডাইরেক্ট করার সময় UTF-16 লেখে `>`; টুলটি শুধু UTF-8 পড়ে এবং অনুমান না করে
`catalog_unreadable` ত্রুটির কথা জানায়।

### এটি চালান

যে অ্যালিয়াসের ক্যাটালগ ফ্ল্যাগ false, সেটি ব্যবহার করা এজেন্ট পাঠ:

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

যাচাইয়ের তারিখ হলো UTC অনুযায়ী আজকের তারিখ। এই মেশিনে Foundry Local নেই, তাই
প্রত্যাখ্যানটি NOT EXECUTED কারণের পাশে তালিকাভুক্ত করা হয়েছে। কোনো অ্যালিয়াস
যা ক্যাটালগের সব যাচাইয়ে উত্তীর্ণ হয়, কিন্তু Foundry Local-হীন মেশিনে থাকলে তা NOT EXECUTED—যা
কখনোই ব্যর্থতা নয়, এবং কখনোই ডাউনলোডও নয়:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python এবং SDK

| Python | ইনস্টল করা SDK | ফলাফল |
|---|---|---|
| 3.11 থেকে 3.14 | `foundry-local-sdk` 2.4.1 | ক্যাটালগ যাচাই চালিয়ে যান। |
| 3.11 থেকে 3.14 | অন্য যেকোনো সংস্করণ | REJECTED, `sdk_outside_pin`. |
| 3.11 থেকে 3.14 | কোনোটিই নয় | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 বা পরবর্তী সংস্করণ, অথবা 3.11-এর নিচে | যেকোনো কিছু | REJECTED, `python_version_unsupported`. |

পাঠের requirements-এ SDK এভাবে পিন করুন:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 এবং 2.5.0 হুইলগুলোতে ঘোষণা করা আছে `Requires-Python: <3.15,>=3.11`। এটি না থাকলে
Python 3.15-এ pip নীরবে পুরোনো 1.2.x লাইনে সমাধান করে (এর বদলে 1.2.4
পাওয়া গিয়েছিল) এবং ব্যর্থ না হয়ে চলে। এটি থাকলে pip স্পষ্টভাবে ব্যর্থ হয়। কখনো চালাবেন না
`pip install foundry-local`: ওই নামটি সম্পর্কহীন কোনো তৃতীয়-পক্ষের প্লেসহোল্ডার।
আপনার প্রতিষ্ঠানের অনুমোদিত প্যাকেজ উৎস থেকে ইনস্টল করুন। প্রি-ফ্লাইট
pip-এর চেয়ে কঠোর `==`: প্রি-রিলিজ, পোস্ট-রিলিজ বা লোকাল সংস্করণ, যেমন
`2.4.1+cpu` হলো `sdk_outside_pin`.

পিন বেছে নেওয়ার সময় রেকর্ড করা স্মোক টেস্টে দেখা গেছে, অফিসিয়াল weather টুল
ফ্লো সঠিকভাবে উত্তর দিয়েছে `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
এবং 2.4.1-এ, আর SDK 2.5.0 সেটি প্রত্যাখ্যান করেছে। পিন পরিবর্তনের আগে সরাসরি প্রোব চালান
।

### সরাসরি প্রোব

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

যখন `--live` এবং কোনো ক্যাটালগ ফাইল নেই, তখন অ্যালিয়াস ও ভ্যারিয়েন্টের তালিকা আসে
ইনস্টল করা SDK থেকে। উভয় ক্যাটালগ ফাইল থাকলে, ক্যাটালগের তথ্য ফাইলগুলো থেকে আসে এবং SDK
শুধু প্রোবের জন্য ব্যবহৃত হয়। `--cache-dir` SDK-কে একটি মডেল ক্যাশের দিকে নির্দেশ করে।

- ভ্যারিয়েন্টটি আগে থেকেই লোকাল ক্যাশে থাকতে হবে। ক্যাশে নেই এমন ভ্যারিয়েন্ট
  এড়িয়ে যাওয়া হয় (NOT EXECUTED, `probe_skipped`) এবং কখনো ডাউনলোড করা হয় না।
- 1 থেকে 40 শব্দের উত্তর দিলে চ্যাট পাঠ উত্তীর্ণ হয়।
- শুধু-পঠনযোগ্য টুল দিয়ে রাউন্ড ট্রিপ সম্পন্ন হলে এজেন্ট পাঠ উত্তীর্ণ হয়,
  `lookup_course_topic`: মডেলকে টুলটি কল করতে হবে, সঠিক নাম ব্যবহার করতে হবে এবং
  বৈধ আর্গুমেন্ট দিতে হবে, লুকআপে বিষয়টি খুঁজে পেতে হবে এবং চূড়ান্ত উত্তরে
  ফলাফল ব্যবহার করতে হবে।
- প্রোবের ত্রুটির লেখা 500 অক্ষরে ছাঁটা হয়। এতে লোকাল পাথ থাকতে পারে, তাই
  শেয়ার করার আগে সেটি পড়ে নিন।
- প্রি-ফ্লাইট কখনো এমন SDK ফাংশন কল করে না, যা মডেল বা এক্সিকিউশন
  প্রোভাইডার ডাউনলোড করে, মডেল নিবন্ধন করে বা ওয়েব পরিষেবা শুরু করে। কোডে এই নামগুলোর কোনোটি
  থাকলে একটি পরীক্ষা ব্যর্থ হয়।
- প্রকৃত SDK দিয়ে সরাসরি পথটি চালানো হয়নি। এই ফাইলের শেষে দেখুন।

### লোকাল মডেলের জীবনচক্র

Foundry Local-এর জীবনচক্র বা অবসরের কোনো নীতি পাওয়া যায়নি। পুল রিকোয়েস্টে তারিখ ও যাচাই করা উৎসসহ
“কোনো বিজ্ঞপ্তি পাওয়া যায়নি” লিখে রাখুন, এবং
প্রকাশের আগে ও প্রতি মাসে আবার যাচাই করুন। প্রি-ফ্লাইট আপনার হয়ে এটি করতে পারে না।
এটি শুধু বুঝতে পারে যে কোনো অ্যালিয়াস ক্যাটালগ থেকে বাদ পড়েছে (`alias_missing`).

একটি `phi-3` অ্যালিয়াস সতর্কবার্তা যোগ করে `older_family`: নতুন
নমুনায় আরও নতুন পরিবার পছন্দ করুন। এটি নতুনত্ব-সংক্রান্ত পছন্দ, অবসরের বিজ্ঞপ্তি নয়, আর সতর্কবার্তা
কখনো সিদ্ধান্ত পরিবর্তন করে না।

## নিয়ম এবং সেগুলোর পরীক্ষা

প্রতিটি নিয়ম, NOT EXECUTED কারণ এবং সতর্কবার্তার জন্য একটি পরীক্ষা রয়েছে, যার নাম `test_` এবং তার
কোড। এর মধ্যে `tests/test_guards.py` একটি গার্ড পরীক্ষা ব্যর্থ হয়, যদি এই টেবিলগুলো এবং
কোডের মধ্যে অমিল থাকে।

### জীবনচক্রের নিয়ম

| নিয়ম | ধরন | এর অর্থ | পরীক্ষা |
|---|---|---|---|
| `inventory_incomplete` | যাচাই হয়নি | নমুনার পথ, মডেল, অবস্থান বা ডিপ্লয়মেন্টের ধরন অনুপস্থিত। | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | যাচাই হয়নি | সংস্করণটি ফাঁকা, latest, default বা auto—পর্যালোচনা করা নির্দিষ্ট সংস্করণ নয়। | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | বাদ | ডিপ্লয়মেন্টে নির্ধারিত সংস্করণটি পর্যালোচনা করা সংস্করণ থেকে আলাদা। | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | বাদ | আপগ্রেড নীতি ডিপ্লয়মেন্টকে অন্য সংস্করণে নিতে পারে। | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | যাচাই হয়নি | কোনো আপগ্রেড নীতি নথিভুক্ত নেই। | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | যাচাই হয়নি | মডেল ও সংস্করণটির জন্য কোনো জীবনচক্র রেকর্ড নেই। | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | যাচাই হয়নি | রেকর্ডগুলো অন্য অবস্থান সম্পর্কিত, তাই এই অবস্থানের জন্য কোনো প্রমাণ নেই। | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | যাচাই হয়নি | রেকর্ডগুলো অন্য ডিপ্লয়মেন্টের ধরন সম্পর্কিত, তাই এইটির জন্য কোনো প্রমাণ নেই। | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | যাচাই হয়নি | একই টাপলের দুটি রেকর্ডে ধাপ বা তারিখ নিয়ে অমিল রয়েছে। | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | বাদ | ধাপটি প্রিভিউ। | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | বাদ | ধাপটি লেগ্যাসি। | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | বাদ | ধাপটি অবচয়াধীন, অবচিত বা অবসরপ্রাপ্ত। | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | যাচাই হয়নি | ধাপটি সাধারণভাবে উপলভ্য নয়, এবং প্রি-ফ্লাইটের জানা কোনো ধাপও নয় (যেমন Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | যাচাই হয়নি | অবচয়ের তারিখ অনুপস্থিত বা তারিখ নয়। | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | যাচাই হয়নি | অবসরের তারিখ অনুপস্থিত বা তারিখ নয়। | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | বাদ | অবচয়ের তারিখ কাটঅফ তারিখের সমান বা তার আগে (তারিখটি নিম্নসীমা হলে যাচাই হয়নি). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | বাদ | অবসরের তারিখ কাটঅফ তারিখের সমান বা তার আগে (তারিখটি নিম্নসীমা হলে যাচাই হয়নি). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | যাচাই হয়নি | নিম্নসীমা কেবল পাবলিক ক্লাউড এবং ফাইন-টিউন না করা মডেলের জন্য বৈধ। | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | যাচাই হয়নি | কোনো মাইলস্টোনের তারিখ কোথা থেকে এসেছে, সে বিষয়ে প্রমাণের লেখা নেই। | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | যাচাই হয়নি | রেকর্ডে কোনো উৎসের তালিকা নেই। | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | যাচাই হয়নি | UTC যাচাইয়ের তারিখ অনুপস্থিত, তারিখ নয়, অথবা রেফারেন্স তারিখের পরের। | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | যাচাই হয়নি | যাচাইয়ের তারিখ রেফারেন্স তারিখের চেয়ে এক ক্যালেন্ডার মাসেরও বেশি পুরোনো। | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | বাদ, অথবা নির্ভরতা | হলে যাচাই হয়নি (গ্রেডার, টুল মডেল, এজেন্ট সংজ্ঞা, রাউটার) একই নিয়মে ব্যর্থ হয়েছে। | `LifecycleRuleTests.test_ineligible_dependency` |

### জীবনচক্র: NOT EXECUTED

| কারণ | ধরন | এর অর্থ | পরীক্ষা |
|---|---|---|---|
| `no_inventory` | চালানো হয়নি | ইনভেন্টরিতে পাঠানো কোনো নমুনার তালিকা নেই, তাই কিছুই যাচাই করা হয়নি। | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | চালানো হয়নি | কোনো জীবনচক্র রেকর্ড নেই, তাই কোনো কিছুর প্রমাণ দেওয়া যায় না। | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | চালানো হয়নি | সাইন ইন না করেই জীবনচক্রের তথ্য এক্সপোর্ট করা হয়েছে; এটি প্রমাণ নয়। | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | চালানো হয়নি | একটি ডেটা ফাইল অনুপস্থিত, UTF-8 JSON নয়, অথবা এর কাঠামো ভুল। | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local-এর নিয়ম

| নিয়ম | ধরন | এর অর্থ | পরীক্ষা |
|---|---|---|---|
| `python_version_unsupported` | প্রত্যাখ্যাত | Python 3.11 থেকে 3.14-এর বাইরে, যা পিন করা SDK-এর পরিসর। | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | প্রত্যাখ্যাত | ইনস্টল করা foundry-local-sdk পিন করা রিলিজের সঙ্গে হুবহু মেলে না। | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | প্রত্যাখ্যাত | অ্যালিয়াসটি ক্যাটালগে নেই। অন্য কোনো মডেল তার বদলে ব্যবহার করা হয় না। | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | প্রত্যাখ্যাত | অ্যালিয়াস রেকর্ড বা এর CPU ভ্যারিয়েন্ট Public উৎস থেকে আসেনি। | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | প্রত্যাখ্যাত | লাইসেন্স অনুপস্থিত, অথবা apache-2.0 বা MIT নয়। | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | প্রত্যাখ্যাত | অ্যালিয়াসটির কোনো CPU ভ্যারিয়েন্ট নেই। | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | প্রত্যাখ্যাত | CPU ভ্যারিয়েন্টে ডাউনলোডের আকার উল্লেখ করা নেই। | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | প্রত্যাখ্যাত | এজেন্ট-ধরনের পাঠে টুল কল করা প্রয়োজন, কিন্তু ক্যাটালগের ফ্ল্যাগটি false। | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | প্রত্যাখ্যাত | এজেন্ট-ধরনের পাঠে টুল কল করা প্রয়োজন, কিন্তু ক্যাটালগে কোনো ফ্ল্যাগ নেই। | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | প্রত্যাখ্যাত | প্রোবটি চালানো হয়েছে, এবং ফ্ল্যাগে যা-ই বলা থাকুক, মডেলটি তাতে উত্তীর্ণ হয়নি। | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: চালানো হয়নি

| কারণ | ধরন | এর অর্থ | পরীক্ষা |
|---|---|---|---|
| `sdk_not_installed` | চালানো হয়নি | foundry-local-sdk ইনস্টল করা নেই, তাই এখানে Foundry Local নেই। | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | চালানো হয়নি | কোনো ক্যাটালগ ডেটা দেওয়া হয়নি। ক্যাটালগের দুটি ফাইলই দিন, অথবা --live ব্যবহার করুন। | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | চালানো হয়নি | ক্যাটালগ ফাইল অনুপস্থিত, UTF-8 JSON নয়, অথবা এর গঠন ভুল। | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | চালানো হয়নি | লাইভ প্রোবের অনুরোধ করা হয়নি। ক্যাশে থাকা ভ্যারিয়েন্টসহ --live দিন। | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | চালানো হয়নি | ভ্যারিয়েন্টটি স্থানীয় মডেল ক্যাশে নেই; এই প্রিফ্লাইট কখনো ডাউনলোড করে না। | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | চালানো হয়নি | লাইভ রানটাইম খোলা যায়নি। | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: সতর্কতা

| সতর্কতা | ধরন | এর অর্থ | পরীক্ষা |
|---|---|---|---|
| `older_family` | সতর্কতা | phi-3 পরিবারটি পুরোনো; নতুন নমুনায় আরও নতুন কোনো পরিবারকে অগ্রাধিকার দেওয়া উচিত। | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | সতর্কতা | প্রোবটি শেষ হয়েছে, কিন্তু SDK বন্ধ করতে ব্যর্থ হয়েছে। | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## অন্যান্য ঘটনা ও সেগুলোর পরীক্ষা

| ঘটনা | পরীক্ষা |
|---|---|
| উভয় মাইলস্টোন পরবর্তী সময়ের—এমন প্রমাণসহ যোগ্য টিউপল গ্রহণ করা হয় | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| কাটঅফের তারিখে থাকা একটি মাইলস্টোন প্রত্যাখ্যাত হয় | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| কাটঅফের এক দিন পরের একটি নিম্নসীমা গ্রহণ করা হয় | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| উইন্ডোর মধ্যে থাকা যেকোনো একটি মাইলস্টোন নমুনাটিকে প্রত্যাখ্যান করে | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| কাটঅফ মাসের শেষ দিন পর্যন্ত সীমাবদ্ধ থাকে | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` সংস্করণ 2025-12-11, অবসরের তারিখ 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` সংস্করণ 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| এমন অবলোপন, যা শুধু পাদটীকায় দেখানো হয়েছে | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| প্রত্যাখ্যানের প্রতিটি ফিক্সচার নিজস্ব নিয়ম সক্রিয় করে | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| ইতিমধ্যে অবলোপিত গ্রেডার নমুনাটিকে প্রত্যাখ্যান করে | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| প্রমাণীকরণ ছাড়া রপ্তানি চালানো হয় না | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| প্রতিটি জীবনচক্রের ফলাফলে নেটওয়ার্ক কলের সংখ্যা শূন্য দেখানো হয় | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| প্রোব পাস করার পরেই কেবল চ্যাট-ধরনের পাঠ গ্রহণ করা হয় | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| টুলের রাউন্ড ট্রিপ পাস করার পরেই কেবল এজেন্ট-ধরনের পাঠ গ্রহণ করা হয় | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| যে মেশিনে Foundry Local নেই, সেখানে চালানো হয় না এবং কিছুই খোলা হয় না | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| লাইভ রান ক্যাশে নেই এমন ভ্যারিয়েন্টে হাত দেয় না | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## ফিক্সচার

সব ফিক্সচার অফলাইন JSON, যার সঙ্গে একটি `description`। কোনোটিতেই কোনো টেন্যান্ট,
সাবস্ক্রিপশন, ডিপ্লয়মেন্টের নাম, কী বা এন্ডপয়েন্ট নেই।

| ফিক্সচার | বিষয়বস্তু |
|---|---|
| `lifecycle/records.json` | জীবনচক্রের রেকর্ড। `gpt-5.2`, `gpt-4o-mini` এবং `mistral-document-ai-2512` রেকর্ডে 2026-12-11 তারিখে আঞ্চলিক মডেল তালিকা এবং অবসরের সময়সূচি থেকে পড়া মানগুলো রয়েছে (এই `gpt-5.2` অবলোপনের তারিখটি নিম্নসীমা)। প্রতিটি `example-*` রেকর্ডই SYNTHETIC। |
| `lifecycle/records_unauthenticated.json` | সাইন ইন না করেই রপ্তানির চেষ্টা করা হয়েছে। |
| `lifecycle/inventory_eligible.json` | 2026-12-11 তারিখে গ্রহণ করা SYNTHETIC নমুনা। |
| `lifecycle/inventory_regression.json` | তিনটি রিগ্রেশন নমুনা, সবই 2026-12-11 তারিখে প্রত্যাখ্যাত। |
| `lifecycle/inventory_rejections.json` | SYNTHETIC নমুনা, যার প্রতিটি একটি করে নিয়ম সক্রিয় করে। |
| `lifecycle/inventory_empty.json` | কোনো নমুনা নেই: চালানো হয়নি। |
| `foundry_local/aliases.json` | এর গঠন `foundry model list -o json`: বাস্তব রপ্তানি থেকে কপি করা নয়টি রেকর্ড এবং তিনটি SYNTHETIC `example-*` উৎস, লাইসেন্স ও আকারের নিয়মের জন্য রেকর্ড। |
| `foundry_local/variants.json` | এর গঠন `foundry model list --variants -o json`, একই বাস্তব ও SYNTHETIC বিভাজনসহ। |
| `foundry_local/environments.json` | Python ও SDK-এর নামযুক্ত সমন্বয়, যার মধ্যে Python 3.15 এবং 2.5.0 ও 1.2.4 SDK-ও রয়েছে। এগুলো বর্ণনা, বাস্তব ইন্টারপ্রেটার নয়। |
| `foundry_local/probe_results.json` | টেস্ট ডাবল হিসেবে ব্যবহৃত প্রোবের ফলাফল। দুটি ব্যর্থতার রেকর্ড SDK 2.5.0 থেকে নেওয়া; পাস করা ও ক্যাশে-না-থাকা অবস্থার গঠন কৃত্রিমভাবে তৈরি। |

ইনভেন্টরিগুলোর পথগুলো প্লেসহোল্ডার, এই রিপোজিটরির ফাইল নয়।
বাস্তব রেকর্ডের তারিখগুলো 2026-12-11 তারিখে পড়া হয়েছিল এবং এগুলো পুরোনো হয়ে যাবে: নতুন কোনো সিদ্ধান্তে নির্ভর করার আগে
উৎসগুলো থেকে সেগুলো হালনাগাদ করুন।

## যা যাচাই করা হয়নি

- বাস্তব SDK-এর সঙ্গে লাইভ Foundry Local প্রোব চালানো হয়নি। পরীক্ষাগুলো
  এটি শুধু নকল SDK-এর মাধ্যমে পরীক্ষা করে (`tests/_fake_sdk.py`).
- SDK ইনিশিয়ালাইজ করা বা এর ক্যাটালগ তালিকাভুক্ত করলে
  নেটওয়ার্ক অনুরোধ করা হয় কি না, তা যাচাই করা হয়নি। `--live` সম্ভবত নেটওয়ার্ক ব্যবহার করে বলে ধরে নিন।
- SDK ক্যাটালগ কীভাবে `Public` উৎসের সঙ্গে মেলে, তা যাচাই করা হয়নি। একটি
  রেকর্ড করা রান-এ CLI-তে 53টি থাকার বিপরীতে SDK-তে 52টি অ্যালিয়াস তালিকাভুক্ত হয়েছিল, কোনো
  `deepseek-r1-1.5b`ছাড়াই। লাইভ ক্যাটালগে সেই অ্যালিয়াসকে `alias_missing` এবং একটি
  CLI রপ্তানিতে `no_cpu_variant`হিসেবে দেখানো হয়। উভয়ই প্রত্যাখ্যান করে।
- এর আউটপুটের গঠন `az cognitiveservices model list` এবং এমন একটি কমান্ডের গঠন, যা
  ডিপ্লয়মেন্ট তালিকাভুক্ত করে, যাচাই করা হয়নি।
- রেকর্ড করা ব্যর্থতাগুলো SDK 2.5.0-এ ঘটেছে, পিন করা 2.4.1-এ নয়।
  `lookup_course_topic` প্রোবটি 2.4.1-এ চালানো হয়নি।
- প্রতি অ্যালিয়াসের জন্য একটি CPU ভ্যারিয়েন্ট আছে বলে ধরে নেওয়া হয়েছে: তালিকার প্রথমটি।
- অফসেট ছাড়া তারিখ ও সময়কে UTC হিসেবে পড়া হয়।
- গার্ড পরীক্ষাগুলো সতর্কতামূলক সংকেত, প্রমাণ নয়। এগুলো ইমপোর্ট ও নাম পরীক্ষা করে এবং
  কোনো কোড-পথ নেটওয়ার্কে পৌঁছায় না—এটি দেখাতে পারে না।
- পরীক্ষাগুলো শুধু Windows-এ, Python 3.10 থেকে 3.15.2 পর্যন্ত সংস্করণে চালানো হয়েছে। Python 3.15-এ Foundry Local প্রিফ্লাইটের
  ক্ষেত্রটি বর্ণিত পরিবেশ ব্যবহার করে পরীক্ষা করা হয়েছে,
  বাস্তব 3.15 ইন্টারপ্রেটারে SDK দিয়ে নয়, কারণ পিন করা SDK
  3.15 সমর্থন করে না।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->