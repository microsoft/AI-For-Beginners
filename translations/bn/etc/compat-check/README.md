# Python সামঞ্জস্যতা যাচাইকারী

Python সংস্করণ পরিবর্তন করার আগে একটি প্রশ্নের উত্তর পেতে এই ফোল্ডারটি ব্যবহার করুন
কোর্সে: **একটি লেনের প্রতিটি requirements ফাইল কি
সেই Python-এ?**

wheel থেকে ইনস্টল করা যায়
যাচাইকারী pip-এর resolver-কে জিজ্ঞাসা করে। এটি কখনো কোনো প্যাকেজ ইনস্টল করে না, সোর্স থেকে কিছু বিল্ড করে না
এবং notebook-এর কোড চালায় না। তাই একটি Python-সহ ল্যাপটপেও
Windows ও Linux-এ Python 3.11, 3.12, 3.13, 3.14 এবং 3.15 যাচাই করা যায়। লক্ষ্য Python-টি কেবল একটি সংখ্যা, যা pip-কে জানানো হয়।

> **রক্ষণাবেক্ষণকারীর পর্যালোচনার জন্য খসড়া.** এই ফোল্ডারের কিছুই CI-তে চলে না।
> এর workflow `ci-draft/` এর বাইরে `.github/` ইচ্ছাকৃতভাবেই রাখা হয়েছে।

## এই ফোল্ডারে কী আছে

| পথ | উদ্দেশ্য |
|---|---|
| `check_lane.py` | যাচাইকারী। এটি শুধু Python-এর standard library ব্যবহার করে। |
| `lanes.json` | লেনের সংজ্ঞা, requirements সেট, প্ল্যাটফর্ম এবং প্রত্যাশিত-ব্যর্থতার তালিকা। |
| `fixtures/` | রেকর্ড করা resolver চালানোর ফল, যাতে পরীক্ষা এবং `--from-fixtures` অফলাইনেও কাজ করে। |
| `tests/` | অফলাইন unit test। এগুলো কখনো pip চালু করে না। |
| `ci-draft/lane-checks.yml` | খসড়া GitHub Actions workflow, সক্রিয় নয়। |

## একটি লেন চালান

1. রিপোজিটরির মূল ডিরেক্টরি থেকে যাচাইকারীর জন্য একটি ছোট environment তৈরি করুন। ব্যবহার করুন
   Python 3.10 বা নতুন সংস্করণ: unit test 3.10, 3.11, 3.12, 3.13, 3.14
   এবং 3.15-এ পাস করে; এর চেয়ে পুরোনো সংস্করণ পরীক্ষা করা হয়নি। লেনের Python ইনস্টল
   থাকার দরকার নেই।

   ```powershell
   python -m venv .venv-compat
   ```

   Linux বা macOS-এ ব্যবহার করুন `python3 -m venv .venv-compat`এবং চালান
   `./.venv-compat/bin/python` নিচের কমান্ডগুলোতে যেখানে দেখানো হয়েছে
   `.\.venv-compat\Scripts\python.exe`। যাচাইকারীর pip-এর `--report`
   বিকল্পটি দরকার এবং এটি শুধু pip 26.1 ও 26.3 দিয়ে পরীক্ষা করা হয়েছে, তাই pip 26 বা নতুন সংস্করণ ব্যবহার করুন।

2. একটি লেন বা সবগুলো যাচাই করুন:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. প্রতিটি requirements ফাইলের জন্য status লাইনটি পড়ুন (নিচের ছকটি দেখুন)।
   exit code হলো `0` যখন প্রতিটি ফাইল resolve হয় বা প্রত্যাশিত ব্যর্থতা হয়, `1`
   যখন কোনো লেনের যাচাই ব্যর্থ হয়, এবং `2` যখন টুলে কিছু ভুল থাকে,
   index-এ অথবা `lanes.json`। একটি `2` লেন সম্পর্কে প্রমাণ নয়: আবার চালান।

pip প্যাকেজ index পড়ে **আপনার নিজের pip কনফিগারেশন থেকে**. যাচাইকারী
কোনো index বিকল্প গ্রহণ করে না, কখনো index-এর ঠিকানা দেখায় না এবং কখনো সেটি কোনো ফাইলে লেখে না।
এই ফোল্ডারের কোনো ফাইলে index-এর ঠিকানা, token বা credential যোগ করবেন না।
এই ফোল্ডারের কোনো ফাইলে index-এর ঠিকানা, token বা credential যোগ করবেন না।

## ফলাফল পড়ুন

| স্থিতি | অর্থ |
|---|---|
| `RESOLVES` | pip এই Python ও প্ল্যাটফর্মের জন্য প্রতিটি প্যাকেজের একটি wheel পেয়েছে। |
| `NO WHEEL FOR <platform>` | অন্তত একটি requirement-এর জন্য ইনস্টলযোগ্য wheel নেই। বাধা সৃষ্টিকারী লাইনগুলোতে প্যাকেজ, সংস্করণ এবং কারণের নাম আছে (যেমন `Requires-Python`এই tag-এর জন্য কোনো wheel নেই, অথবা শুধু release candidate আছে). |
| `CONFLICT` | প্রতিটি প্যাকেজের wheel আছে, কিন্তু সব pin একসঙ্গে মেলানো যায় না। পরস্পরবিরোধী প্যাকেজগুলোর নাম দেওয়া আছে। |
| `EXPECTED-FAIL` | সেটটি ব্যর্থ হয়েছে, যেমন `lanes.json` বলা আছে, এবং কারণটি দেখানো হয়েছে। |
| `UNEXPECTED-PASS` | প্রত্যাশিত ব্যর্থতা হিসেবে তালিকাভুক্ত একটি সেট এখন resolve হয়। এটিকে সরিয়ে দিন `expected_fail` এবং উদ্‌যাপন করুন। |
| `ERROR` | টুল বা index-এ সমস্যা হয়েছে (টাইমআউট, HTTP ত্রুটি)। আবার চালান। |

প্যাকেজ ছকে প্রতিটি resolve হওয়া প্যাকেজের সংস্করণ ও wheel tag তালিকাভুক্ত আছে।
একটি `*` চিহ্নিত করে যে প্যাকেজটি requirements ফাইলে লেখা আছে। অন্যগুলো
dependency হিসেবে এসেছে।

চিহ্নিত একটি বাধা `(needed by <package>)` এমন dependency, যা pip-এর মাধ্যমে মেটানো হয়েছে
অন্য একটি প্যাকেজ। বাদ দেওয়া release সম্পর্কে pip-এর নোটে কোন প্রকল্পের release তা উল্লেখ করা হয় না
তাই যাচাইকারী এমন বাধার ক্ষেত্রে, কিংবা একাধিক requirement-এর চালানো পরীক্ষায় পাওয়া কোনো বাধার ক্ষেত্রে, ওই নোট ব্যবহার করে না। এটি জানায়
যদি
`no-wheel` না হয়; যদি pip নিজেই বলে যে প্যাকেজটির অন্য একটি Python সংস্করণ দরকার
। যাচাইকারী নোটটি শুধু তখনই ব্যবহার করে, যখন এটি একটি requirement একাই pip-কে দিয়ে পরীক্ষা করে
। সেই কারণেই `--no-diagnose`যা ওই একক-requirement পরীক্ষা চালায় না,
অন্য Python দরকার এমন সর্বশেষ release-সহ একটি প্যাকেজকে `no-wheel`.

হিসেবে দেখায়।

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

একটি Python-এর সম্পূর্ণ চিত্র পেতে সরাসরি একটি requirements ফাইল যাচাই করুন: (কয়েকটি Python ও প্ল্যাটফর্মের matrix পূরণ করতে
`--record` এতে কিছুটা সময় লাগে; `--reuse` প্রতিটি cell সংরক্ষণ করে, আর আগে থেকে সংরক্ষিত cell-গুলো এড়িয়ে যায়):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

ব্যবহার করুন `--list` প্রতিটি requirements সেট, প্ল্যাটফর্ম ও লেন দেখতে।

## এটি কীভাবে কাজ করে

প্রতিটি cell-এর জন্য (একটি requirements সেট, একটি Python, একটি প্ল্যাটফর্ম) যাচাইকারী চালায়

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

এবং pip-এর output থেকে JSON report পড়ে। কিছুই ইনস্টল করা হয় না, আর
report (যাতে ডাউনলোডের ঠিকানা থাকে) মেমরিতে ছাঁটাই করা হয়, তাই ওই
ঠিকানাগুলো কখনো কোনো ফাইলে যায় না।

- **কেন এটি কম খরচে হয়:** index প্যাকেজের metadata সরবরাহ করে, তাই pip-কে
  সেগুলো resolve করতে বড় wheel ডাউনলোড করতে হয় না।
- **কেন `--only-binary=:all:`:** কোর্সের উচিত নয় প্যাকেজ compile করতে
  শিক্ষার্থীর ল্যাপটপে। শুধু source release-সহ কোনো প্যাকেজকে “কোনো wheel নেই” হিসেবে গণ্য করা হয়।
- **Environment marker:** যাচাইকারী pip-কে জানায় কোন `sys_platform`,
  `os_name` এবং অনুরূপ মান লক্ষ্য প্ল্যাটফর্মের ক্ষেত্রে প্রযোজ্য। শুধু
  এ তালিকাভুক্ত marker-গুলো `allowed_marker_overrides` override করা যায়।
- **বাদ পড়া লাইন:** যদি লক্ষ্য Python-এ কোনো লাইনের নিজস্ব marker false হয় (যেমন
  উদাহরণস্বরূপ `foundry-local-sdk>=2.5.0; python_version < "3.15"` 3.15-এ যাচাই করা হয়েছে),
  pip কোনো ত্রুটি ছাড়াই লাইনটি বাদ দেয়। যাচাইকারী প্রতিটি বাদ পড়া লাইনের জন্য একটি `note:` দেখায়, তাই marker-এর কারণে ভুলবশত কোনো wheel না থাকার বিষয়টি আড়াল হতে পারে না।
  কোনো লাইন বাদ পড়লে যাচাইকারী একটি
  দেখায়। pip-কে স্পষ্টভাবে ব্যর্থ হতে বাধ্য করতে, একটি সাধারণ lower bound রাখুন এবং marker ব্যবহার করবেন না।
- **সমস্যার উৎস খুঁজে বের করা:** যখন একটি পুরো ফাইল ব্যর্থ হয়, যাচাইকারী প্রতিটি
  requirement আলাদাভাবে পরীক্ষা করে, ব্যর্থ হওয়াগুলো সরিয়ে দেয় এবং বাকি অংশ আবার resolve করে।
  এভাবেই একটি লেন চালানোতে একাধিক বাধার নাম বলা যায় (এবং প্রকৃত দ্বন্দ্বকে
  wheel না থাকার ঘটনা থেকে আলাদা করা যায়).
- **Release candidate:** যদি শুধু pre-release ইনস্টল করা যায়, status
  হয় `NO WHEEL` যদি না সেটে `pre` চাওয়া থাকে `lanes.json`.

### প্ল্যাটফর্ম

| এর নাম `lanes.json` | যা বোঝায় |
|---|---|
| `win_amd64` | x86-64-এ Windows। |
| `manylinux2014_x86_64` | সবচেয়ে পুরোনো প্রচলিত wheel tag-সহ Linux। |
| `manylinux_2_28_x86_64` | বর্তমান glibc-সহ Linux। Linux লেনের জন্য এটি ব্যবহার করুন: NumPy 2.3 ও পরবর্তী সংস্করণে শুধু `manylinux_2_27` এবং `manylinux_2_28` wheel প্রকাশ করা হয়, তাই `manylinux2014_x86_64` এগুলোর জন্য ভুলভাবে “কোনো wheel নেই” ফল দেখায়। |
| `macosx_14_0_arm64` | Apple silicon-এ macOS। |

## একটি লেন পরিবর্তন করুন

সবকিছু আছে `lanes.json`.

1. একটি requirements সেট যোগ করতে, এর অধীনে একটি entry যোগ করুন `requirement_sets`. সেটিকে নির্দেশ করুন
   একটি ফাইলে (`"file": "requirements.txt"`)একটি conda ফাইলের `pip:` তালিকায়
   (`"file": "environment.yml", "section": "pip"`)অথবা লাইনগুলো সরাসরি তালিকাভুক্ত করুন
   (`"inline": ["numpy>=2"]`).
2. একটি লেনে এটি ব্যবহার করতে, লেনের `sets`এ এর নাম যোগ করুন। ওই সেটগুলো resolve হতেই হবে।
3. পরিচিত সমস্যা নথিবদ্ধ করতে, সেটটিকে সরিয়ে নিন `expected_fail` এ, সঙ্গে
   প্যাকেজ এবং অন্তত একটি বাক্যের কারণ দিন:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. লেনটি আবার চালান। কোনো বাধা দূর হলে আপনি দেখতে পাবেন `UNEXPECTED-PASS`,
   যা `lanes.json` এবং পরিকল্পনা হালনাগাদ করার সংকেত।

## পরীক্ষার জন্য চালানোর ফল রেকর্ড করুন

Fixture হলো resolver-এর উত্তর, যেখানে প্রতিটি ঠিকানা সরিয়ে ফেলা হয়েছে। প্রতিটি pip
চালানোর জন্য একটি fixture-এ থাকে requirements লাইন, exit code, pip-এর ত্রুটির লেখা এবং
একটি ছাঁটাই করা report: প্যাকেজের নাম, সংস্করণ, wheel ফাইলের নাম এবং সেটি
requested, yanked, নাকি সীমাবদ্ধ ছিল `Requires-Python`। এতে কখনো কোনো ডাউনলোডের
ঠিকানা, ফাইলের hash, index-এর ঠিকানা বা স্থানীয় পথ রাখা হয় না। এগুলো আবার রেকর্ড করুন
আপনি পরিবর্তন করার পরে `lanes.json` অথবা কোনো requirements ফাইল:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

pip বা নেটওয়ার্ক ছাড়াই আবার চালান:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

requirements লাইন, Python সংস্করণ,
প্ল্যাটফর্ম বা marker override পরিবর্তিত হলে একটি fixture “stale” হয়। অনুমান করার বদলে
যাচাইকারী তা জানায়।

## পরীক্ষাগুলো চালান

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

পরীক্ষাগুলো অফলাইনে চলে। এগুলো এটিও যাচাই করে যে সরবরাহ করা কোনো ফাইলে URL,
ডাউনলোড লিংক, ফাইলের hash বা স্থানীয় পথ নেই।

## যাচাইকারী যা বলতে পারে না

- **Conda প্যাকেজ.** `pytorch`, `torchvision` এবং `opencv` conda ফাইলের
  pip প্যাকেজ নয়, তাই যাচাই করা হয় না।
  `conda-pins-proxy` সেটটি শুধু একই সংস্করণের pin সম্পর্কে pip-কে জিজ্ঞাসা করে
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` ইত্যাদি)। conda
  বিল্ডগুলো আলাদা, তাই ওই সেটকে প্রমাণ হিসেবে নয়, ইঙ্গিত হিসেবে ধরুন।
- **কোড চলে কি না.** resolve হওয়া একটি সেটও import বা চালানোর
  সময়ে ব্যর্থ হতে পারে। ব্যবহার করুন `etc/notebook-tests` notebook চালানোর জন্য।
- **আপস্ট্রিমের প্রকৃত অবস্থা.** ফলাফলটি আপনার pip যে প্যাকেজ index
  ব্যবহার করার জন্য কনফিগার করা আছে, তার বর্ণনা দেয়। অন্য index-এ আরও নতুন wheel থাকতে পারে, আর কোনো index
  সর্বজনীন registry-র তুলনায় পিছিয়ে থাকতে পারে।
- **সর্বজনীন CI.** GitHub-hosted runner-গুলো সর্বজনীন registry ব্যবহার করে। সেখানে সফল run
  দেখায় যে সর্বজনীন registry কী সরবরাহ করে। এটি প্রমাণ করে না যে আপনার নিজের মেশিনের index
  একই ফাইল সরবরাহ করে।
- **Git থেকে ইনস্টল হওয়া প্যাকেজ.** URL বা path-সহ requirement লাইনগুলো
  ইচ্ছাকৃতভাবেই প্রত্যাখ্যান করা হয়, তাই কোনো requirements ফাইল যাচাইকারীকে অন্য index-এ পাঠাতে পারে না।

কোনো run মাঝপথে থামালে, এটি রেখে যাওয়া `.compat-check-work` ফোল্ডারটি মুছে ফেলুন
অথবা এর জন্য অন্য কোনো স্থান বেছে নিন `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->