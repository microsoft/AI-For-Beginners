# ការត្រួតពិនិត្យជាមុនលើម៉ូដែល

ការត្រួតពិនិត្យតូចៗពីរដែលជួយឱ្យអ្នករួមចំណែកបង្ហាញដោយមានភស្តុតាងមានកាលបរិច្ឆេទថា
អាចប្រើម៉ូដែលក្នុងមេរៀនបាន។ ដំណើរការការត្រួតពិនិត្យមួយមុនពេលគំរូដែលពឹងផ្អែកលើម៉ូដែល
ត្រូវបានបញ្ចូល ឬផ្សព្វផ្សាយ ហើយរក្សាទុកលទ្ធផលរបស់វាជាមួយ pull request។

| ឧបករណ៍ | សំណួរដែលវាឆ្លើយ | ឯកសារ |
|---|---|---|
| ការត្រួតពិនិត្យវដ្តជីវិតជាមុន | តើម៉ូដែលលើ cloud នេះ នៅកំណែ តំបន់ និងប្រភេទការដាក់ឱ្យប្រើប្រាស់ជាក់លាក់នេះ នៅតែមានសេវាកម្មដែរឬទេ បន្ទាប់ពីកាលបរិច្ឆេទពិនិត្យចំនួនប្រាំមួយខែតាមប្រតិទិន? | `lifecycle_preflight.py` |
| ការត្រួតពិនិត្យ Foundry Local ជាមុន | តើអាចប្រើឈ្មោះហៅក្រៅ Foundry Local នេះក្នុងមេរៀនលើម៉ាស៊ីនដែលមាន SDK ដែលបានកំណត់ជាក់លាក់ដែរឬទេ? | `foundry_local_preflight.py` |

ឧបករណ៍ទាំងពីរប្រើតែបណ្ណាល័យស្តង់ដារ Python ប៉ុណ្ណោះ។ ឧបករណ៍នីមួយៗជាសំណុំនៃ
អនុគមន៍ធម្មតា ដែលទទួលកាលបរិច្ឆេទយោង និងទិន្នន័យ ហើយផ្ដល់ការសម្រេចចិត្តជាមួយ
មូលហេតុ ព្រមទាំងចំណុចប្រទាក់បន្ទាត់ពាក្យបញ្ជាសាមញ្ញមួយ។ ការត្រួតពិនិត្យវដ្តជីវិតជាមុនអានឯកសារ JSON ពីរ
ដែលអ្នកផ្ដល់ឱ្យ ហើយមិនធ្វើការហៅបណ្តាញទេ។ ការត្រួតពិនិត្យ Foundry Local ជាមុនអាន
ឯកសារកាតាឡុកដែលបានរក្សាទុក; មានតែ `--live` ការសាកល្បងជាជម្រើសប៉ុណ្ណោះដែលប្រើ SDK ដែលបានដំឡើង។
គ្មានឧបករណ៍ណាមួយទាញយកម៉ូដែល ឬចាប់ផ្ដើមសេវាកម្ម Foundry Local ទេ។

| កូដចាកចេញ | ការសម្រេចចិត្ត | អត្ថន័យ |
|---|---|---|
| 0 | បានទទួលយក | ធាតុទាំងអស់បានឆ្លងកាត់គ្រប់ច្បាប់។ |
| 1 | បានបដិសេធ | មានច្បាប់យ៉ាងហោចណាស់មួយបដិសេធធាតុ។ |
| 2 | មិនបានប្រតិបត្តិ | គ្មានអ្វីត្រូវបានបញ្ជាក់៖ គ្មានទិន្នន័យ គ្មានឧបករណ៍ ឬគ្មានការចូលគណនី។ នេះមិនមែនជាការបរាជ័យ ហើយក៏មិនមែនជាការអនុម័តដែរ។ បន្ទាត់ពាក្យបញ្ជាដែលមិនអាចញែកបាន ក៏ចាកចេញដោយលេខ 2 ដែរ។ |

ឧបករណ៍នីមួយៗបង្ហាញលទ្ធផល JSON របស់វានៅលើ stdout និងសេចក្ដីសង្ខេបខ្លីនៅលើ stderr។ ក្នុង
PowerShell អានកូដចាកចេញពី `$LASTEXITCODE`. `--output PATH` ក៏សរសេរ
JSON ទៅក្នុងឯកសារ UTF-8 ផងដែរ។

លទ្ធផលដែលបានទទួលយកគឺជាកំណត់ត្រាមានកាលបរិច្ឆេទ មិនមែនជាការធានាទេ។ អ្នកផ្ដល់សេវាអាចផ្លាស់ប្ដូរ
កាលវិភាគ រួមទាំងការបញ្ឈប់ជាបន្ទាន់ផងដែរ។ ដំណើរការការត្រួតពិនិត្យជាមុនម្ដងទៀត
មុនពេលបញ្ចូល និងមុនពេលផ្សព្វផ្សាយ បន្ទាប់មកធ្វើរៀងរាល់ខែ និងភ្លាមៗ
បន្ទាប់ពីមានសេចក្ដីជូនដំណឹងអំពីវដ្តជីវិត។ ដោយចេតនា គ្មានបញ្ជីម៉ូដែល «សុវត្ថិភាព» ទេ៖
ភស្តុតាងគឺជាការសម្រេចចិត្ត។ ការត្រួតពិនិត្យជាមុនមិនពិនិត្យសិទ្ធិ កូតា
ការតភ្ជាប់ ឬការគាំទ្រឧបករណ៍របស់ការដាក់ឱ្យប្រើប្រាស់លើ cloud ទេ។

## ដំណើរការការធ្វើតេស្ត

ពីថតឫសរបស់ឃ្លាំងកូដ៖

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

ការធ្វើតេស្តមិនត្រូវការបណ្តាញ ការជាវ Azure ឬ Foundry Local ទេ។ វាប្រើ
ឯកសារនៅក្នុង `fixtures/` និងវត្ថុជំនួសសម្រាប់ការធ្វើតេស្ត ហើយវានឹងបរាជ័យ ប្រសិនបើការត្រួតពិនិត្យជាមុនណាមួយបើក
ការតភ្ជាប់បណ្តាញ។ វាដំណើរការបានលើ Python 3.10, 3.11, 3.12, 3.13, 3.14 និង 3.15.2
(ដំណើរការលើ Windows ប៉ុណ្ណោះ នៅថ្ងៃទី 2026-12-12). ការធ្វើតេស្តខ្លះសរសេរ `scratch-*`
ថតបណ្ដោះអាសន្នរយៈពេលខ្លីនៅជាប់ឯកសារធ្វើតេស្ត ហើយលុបវាចេញ; លុបថតណាដែលនៅសល់ បន្ទាប់ពី
ការដំណើរការត្រូវបានផ្អាក។

## ការត្រួតពិនិត្យវដ្តជីវិតជាមុន

### អ្វីដែលវាសម្រេច

សម្រាប់គំរូនីមួយៗដែលបានដាក់ឱ្យប្រើ ការត្រួតពិនិត្យជាមុនយកសំណុំតម្លៃ ម៉ូដែល កំណែជាក់លាក់
ទីតាំង ប្រភេទការដាក់ឱ្យប្រើប្រាស់ និងគោលការណ៍ដំឡើងកំណែ ហើយពិនិត្យវាធៀបនឹងកំណត់ត្រា
វដ្តជីវិត។ ភាពអាស្រ័យដែលលាក់ (ដូចជា អ្នកដាក់ពិន្ទុ ម៉ូដែលឧបករណ៍ និយមន័យភ្នាក់ងារ ឬ
រ៉ោតទ័រ) ត្រូវអនុវត្តតាមច្បាប់ដូចគ្នា ហើយភាពអាស្រ័យដែលមិនឆ្លងកាត់នឹងនាំឱ្យបដិសេធគំរូ។ ឈ្មោះ
ការដាក់ឱ្យប្រើប្រាស់ ឬអថេរបរិស្ថាន មិនមែនជាអត្តសញ្ញាណម៉ូដែលទេ៖ សូមកត់ត្រា
ថាវាត្រូវបានបម្លែងទៅជាអ្វី។

កាលកំណត់គឺកាលបរិច្ឆេទយោងបូកប្រាំមួយខែតាមប្រតិទិន ដោយកំណត់ឱ្យត្រឹមថ្ងៃចុងក្រោយ
នៃខែ៖ 2026-12-11 ផ្ដល់ 2027-06-11 ហើយ 2026-08-31 ផ្ដល់ 2027-02-28។ គំរូ
ត្រូវបានទទួលយក លុះត្រាតែទាំងកាលបរិច្ឆេទលែងណែនាំ និងកាលបរិច្ឆេទបញ្ឈប់
នៅក្រោយកាលកំណត់យ៉ាងតឹងរ៉ឹង។ ចំណុចសំខាន់នៅត្រឹមថ្ងៃកំណត់ត្រូវបានបដិសេធ។ បន្ទាប់ពី
ការបញ្ឈប់ សំណើទៅកាន់ម៉ូដែលនឹងត្រឡប់ `410 Gone`.

ឧបករណ៍ធ្វើការដោយបិទជាមុននៅពេលមានភាពមិនច្បាស់។ ការបដិសេធមានពីរប្រភេទ៖

| ប្រភេទ | នៅពេលណា | អ្វីដែលអ្នករួមចំណែកអាចធ្វើបាន |
|---|---|---|
| មិនអនុញ្ញាត | ភស្តុតាងបញ្ជាក់ថាម៉ូដែលមិនសមស្រប៖ ដំណាក់កាលសាកល្បង មរតក កំពុងលែងណែនាំ លែងណែនាំ ឬត្រូវបានបញ្ឈប់; ចំណុចសំខាន់នៅក្នុងរយៈពេលកំណត់; ឬគោលការណ៍ដំឡើងកំណែ ឬការដាក់ឱ្យប្រើប្រាស់ដែលអាចប្ដូរទៅកំណែផ្សេង។ | ជ្រើសរើសម៉ូដែលផ្សេង។ |
| មិនទាន់បានផ្ទៀងផ្ទាត់ | ភស្តុតាងបាត់បង់ ហួសសម័យ ផ្ទុយគ្នា ឬទាក់ទងនឹងតំបន់ ប្រភេទការដាក់ឱ្យប្រើប្រាស់ ឬកំណែផ្សេង; ឬកាលបរិច្ឆេទគ្រាន់តែជាព្រំដែនក្រោម ដែលមិននៅក្រោយកាលកំណត់។ | កែសម្រួលភស្តុតាង ឬផ្ដល់តែការអនុវត្តនៅមូលដ្ឋានប៉ុណ្ណោះ។ |

### ព្រំដែនក្រោម និងដំណាក់កាល

កំណត់ត្រាអាចសម្គាល់កាលបរិច្ឆេទថាជាព្រំដែនក្រោម ដែលមានន័យថា «មិនមុនជាង»។ ព្រំដែនក្រោម
ដែលនៅក្រោយកាលកំណត់នឹងឆ្លងកាត់; បើស្ថិតនៅថ្ងៃកំណត់ ឬមុននោះ គឺមិនទាន់បានផ្ទៀងផ្ទាត់ ពីព្រោះ
មិនដឹងថាកាលបរិច្ឆេទពិតប្រាកដនៅក្រោយឬអត់ទេ។ ព្រំដែនក្រោមអនុញ្ញាតបានតែពេល
កំណត់ត្រាបញ្ជាក់ថា `cloud` គឺ `public` និង `fine_tuned` គឺ `false`. ថាតើ
អ្នកបោះពុម្ពផ្សាយអនុវត្តតាមវដ្តជីវិតពិសេសឬអត់ គឺជាការសម្រេចរបស់អ្នកពិនិត្យ មិនមែនរបស់
ឧបករណ៍ទេ។

កុំគណនាព្រំដែនក្រោមដោយផ្អែកតែលើការគណនាតាមគោលការណ៍។ កាលបរិច្ឆេទបញ្ឈប់ដែលបានផ្សព្វផ្សាយរបស់
ម៉ូដែល `gpt-5.2` កំណែ `2025-12-11` គឺ 2027-06-08 ពោលគឺបីថ្ងៃមុន
កាលបរិច្ឆេទកំណែបូក 18 ខែ (2027-06-11)ដូច្នេះ កាលបរិច្ឆេទដែលគណនាពី
គោលការណ៍អាចនៅក្រោយកាលបរិច្ឆេទពិត។ កត់ត្រាព្រំដែនក្រោមតែពេលដែលមាន
ឯកសារធានាប៉ុណ្ណោះ ហើយបញ្ជាក់ឈ្មោះឯកសារនោះក្នុងភស្តុតាង។

មានតែ `GenerallyAvailable` (ឬ `GA`) ប៉ុណ្ណោះដែលឆ្លងកាត់។ Models API ក៏អាចរាយការណ៍
`Stable`ផងដែរ ដែលការត្រួតពិនិត្យជាមុនចាត់ទុកថាមិនទាន់បានផ្ទៀងផ្ទាត់៖ បញ្ជាក់ដំណាក់កាលនៅក្នុង
កាលវិភាគបញ្ឈប់ ហើយកត់ត្រា `GenerallyAvailable` ជាមួយភស្តុតាង។

### ទិន្នន័យបញ្ចូល

ឯកសារ JSON ពីរ។ ឯកសារសាកល្បងនៅក្នុង `fixtures/lifecycle/` បង្ហាញគ្រប់វាលទាំងអស់។

បញ្ជីសារពើភណ្ឌគឺជាវត្ថុដែលមាន `samples` បញ្ជី (បញ្ជីធម្មតាក៏អាចប្រើបានដែរ)ដោយមាន
ធាតុមួយសម្រាប់គំរូនីមួយៗដែលបានដាក់ឱ្យប្រើ៖

| វាល | អត្ថន័យ |
|---|---|
| `sample_path` | ឯកសារ notebook ស្គ្រីប ឬមេរៀនដែលប្រើម៉ូដែល។ |
| `publisher` | ជាជម្រើស។ អ្នកបោះពុម្ពផ្សាយម៉ូដែល។ |
| `model` | ឈ្មោះម៉ូដែលតាមរបៀបដែលអ្នកផ្ដល់សេវាបោះពុម្ពផ្សាយ។ |
| `version` | កំណែជាក់លាក់ដែលបានពិនិត្យ។ `latest`, `default`, `auto` និងតម្លៃទទេ ត្រូវបានបដិសេធ។ |
| `location` | តំបន់ Azure នៃការដាក់ឱ្យប្រើប្រាស់។ |
| `deployment_type` | SKU នៃការដាក់ឱ្យប្រើប្រាស់ ឧទាហរណ៍ `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` ក៏អាចទទួលយកបានដែរ). គោលការណ៍ដែលអាចប្ដូរការដាក់ឱ្យប្រើប្រាស់ទៅកំណែផ្សេង ត្រូវបានបដិសេធ។ |
| `resolved_version` | ជាជម្រើស។ កំណែដែលការដាក់ឱ្យប្រើប្រាស់បម្រើនៅពេលនេះ។ តម្លៃដែលខុសពី `version` ត្រូវបានបដិសេធ ព្រោះឈ្មោះហៅក្រៅបានផ្លាស់ប្ដូរ។ |
| `dependencies` | ជាជម្រើស។ ភាពអាស្រ័យដែលលាក់ នីមួយៗមាន `role` និងវាលសំណុំតម្លៃដូចគ្នា ឧទាហរណ៍ ម៉ូដែលអ្នកដាក់ពិន្ទុ។ |

ទិន្នន័យវដ្តជីវិតគឺជាវត្ថុដែលមាន `records` បញ្ជី (បញ្ជីធម្មតាក៏អាចប្រើបានដែរ)
និង `authenticated`:

| វាល | អត្ថន័យ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | សំណុំតម្លៃដែលកំណត់ត្រាពិពណ៌នា។ កំណត់ត្រាសម្រាប់តំបន់ ឬប្រភេទការដាក់ឱ្យប្រើប្រាស់ផ្សេង មិនមែនជាភស្តុតាងសម្រាប់ករណីនេះទេ។ |
| `cloud`, `fine_tuned` | ត្រូវការទាំងពីរ ដើម្បីអនុញ្ញាតឱ្យប្រើព្រំដែនក្រោម៖ `public` និង `false`. |
| `stage` | `GenerallyAvailable` ឬ `GA` ឆ្លងកាត់។ `Preview` និង `Legacy` ត្រូវបានមិនអនុញ្ញាត ដូចគ្នានឹង `Deprecating`, `Deprecated` និង `Retired`. |
| `deprecation_date`, `retirement_date` | កាលបរិច្ឆេទដូចជា `2027-06-08` ឬកាលបរិច្ឆេទ និងម៉ោង។ តម្លៃដែលបាត់ ឬមិនត្រឹមត្រូវ ត្រូវបានចាត់ទុកថាមិនទាន់បានផ្ទៀងផ្ទាត់។ |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` នៅពេលកាលបរិច្ឆេទគ្រាន់តែជាព្រំដែនក្រោម។ |
| `deprecation_evidence`, `retirement_evidence` | អត្ថបទបញ្ជាក់ប្រភពនៃកាលបរិច្ឆេទនីមួយៗ។ ត្រូវតែមាន។ |
| `sources` | ប្រភពយ៉ាងហោចណាស់មួយ៖ តំណឯកសារ ឬពាក្យបញ្ជាដែលបានដំណើរការ។ |
| `checked_utc` | កាលបរិច្ឆេទ UTC ដែលបានអានទិន្នន័យ។ ការពិនិត្យដែលចាស់ជាងកាលបរិច្ឆេទយោងលើសមួយខែតាមប្រតិទិន គឺហួសសម័យ។ |
| `authenticated` | ប្រកាសដោយខ្លួនឯង៖ ការត្រួតពិនិត្យជាមុនមិនអាចផ្ទៀងផ្ទាត់វាបានទេ។ `false` មានន័យថាទិន្នន័យត្រូវបាននាំចេញដោយមិនបានចូលគណនី; វាមិនមែនជាភស្តុតាងទេ ហើយការដំណើរការនឹងមិនត្រូវបានប្រតិបត្តិ។ |

### ដំណើរការវា

បញ្ជូន `--reference-date` ដើម្បីឱ្យលទ្ធផលនៅដដែលរាល់ថ្ងៃ; ទុកវាចោល
ដើម្បីប្រើកាលបរិច្ឆេទថ្ងៃនេះតាម UTC។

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

បញ្ជីសារពើភណ្ឌសម្រាប់តេស្តថយក្រោយមាន `gpt-5.2` កំណែ `2025-12-11`, `gpt-4o-mini`
កំណែ `2024-07-18` និងម៉ូដែល Mistral ដែលមានការលែងណែនាំតែក្នុង
កំណត់សម្គាល់ជើងទំព័រនៃកាលវិភាគប៉ុណ្ណោះ។ ទាំងបីត្រូវបានបដិសេធនៅថ្ងៃនោះ៖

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

ទិន្នន័យដែលបាននាំចេញដោយមិនបានចូលគណនី មិនមែនជាភស្តុតាងទេ។ ការដំណើរការនឹងមិនត្រូវបាន
ប្រតិបត្តិ ហើយមិនធ្វើការហៅបណ្តាញទេ៖

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

ដើម្បីពិនិត្យគំរូផ្ទាល់ខ្លួនរបស់អ្នក សូមបញ្ជូនពាក្យបញ្ជាដូចគ្នាទៅកាន់ឯកសារផ្ទាល់ខ្លួនរបស់អ្នក៖

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

បញ្ជីសារពើភណ្ឌទទេ ឯកសារដែលបាត់ ឬមិនអាចអានបាន និងឯកសារវដ្តជីវិតដែលគ្មាន
កំណត់ត្រា ក៏មិនត្រូវបានប្រតិបត្តិដែរ ព្រោះគ្មានអ្វីត្រូវបានពិនិត្យ។

### អានលទ្ធផល

គំរូនីមួយៗទទួលបានកំណត់ត្រាពិនិត្យមួយក្នុងបញ្ជី JSON `review_records` ។ បិទភ្ជាប់
កំណត់ត្រានោះទៅក្នុង pull request។

| វាលកំណត់ត្រាពិនិត្យ | សោ JSON |
|---|---|
| ផ្លូវគំរូ | `sample_path` |
| ម៉ូដែល និងកំណែ | `model`, `version` និង `resolved_version` |
| ទីតាំង | `location` និង `deployment_type` |
| ដំណាក់កាល | `stage` |
| ភស្តុតាងសម្រាប់ចំណុចសំខាន់ទាំងពីរ | `deprecation.evidence` និង `retirement.evidence`, នីមួយៗមាន `date` និង `basis` (`exact` ឬ `lower_bound`) |
| ប្រភព | `sources` |
| កាលបរិច្ឆេទពិនិត្យ UTC | `checked_utc` |
| អ្នកពិនិត្យ | `reviewer` |
| កាលកំណត់ | `cutoff` |
| ការសម្រេចចិត្ត | `decision`, `rejection_kind` និង `reasons` |
| ការពិនិត្យបន្ទាប់ | `next_review`: មួយខែបន្ទាប់ពីកាលបរិច្ឆេទយោង ឬមុននេះ ប្រសិនបើចំណុចសំខាន់ជិតចូលក្នុងរយៈពេលកំណត់។ មានតែគំរូដែលបានទទួលយកប៉ុណ្ណោះដែលមានវា។ |

សោកម្រិតកំពូល `network_calls` តែងតែជា `0`។ វាជាតម្លៃថេរ មិនមែនជា
ការវាស់វែងទេ៖ តេស្តការពារពិនិត្យថាឧបករណ៍ទាំងពីរមិននាំចូលម៉ូឌុលបណ្តាញ
ហើយការដំណើរការមិនបើក socket ណាមួយទេ។

### ប្រមូលទិន្នន័យដោយអានតែប៉ុណ្ណោះ

ប្រើប្រភពដែលអានតែប៉ុណ្ណោះ ហើយបញ្ជាក់ឈ្មោះវានៅក្នុង `sources`:

- កាលវិភាគបញ្ឈប់ម៉ូដែល និងគោលការណ៍បញ្ឈប់នៅលើ Microsoft Learn៖
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  និង
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- បញ្ជីម៉ូដែលតាមតំបន់ (Models - List, API 2024-10-01), ដែលរាយការណ៍
  `lifecycleStatus` និង `deprecation.inference`, កាលបរិច្ឆេទបញ្ឈប់៖
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  សំណួរ Azure CLI `az cognitiveservices model list --location <region>`
  អានទិន្នន័យមេតាម៉ូដែលតាមតំបន់។ ទម្រង់លទ្ធផលមិនត្រូវបានផ្ទៀងផ្ទាត់សម្រាប់
  ឧបករណ៍នេះទេ ដូច្នេះចម្លងតម្លៃទៅក្នុង JSON ដោយដៃ ហើយបញ្ជាក់ពាក្យបញ្ជាជា
  ប្រភព។

យោងតាមឯកសារយោងសិទ្ធិរបស់ Learn ការរាយបញ្ជីម៉ូដែលត្រូវការ
`Microsoft.CognitiveServices/locations/models/read` ហើយការរាយបញ្ជីការដាក់ឱ្យប្រើប្រាស់
ត្រូវការ `Microsoft.CognitiveServices/accounts/deployments/read`. តួនាទី
Reader ដែលភ្ជាប់មកជាមួយមានសិទ្ធិ `*/read` នៅលើ control plane ដូច្នេះវាគ្របដណ្ដប់លើទាំងពីរ។ ព័ត៌មាននេះបានមក
ពីឯកសារ; មិនបានដំណើរការវាប្រឆាំងនឹងការជាវណាមួយទេ។

កុំដាក់សោ សញ្ញាសម្ងាត់ លេខសម្គាល់ tenant ឬ subscription ឬ endpoint ក្នុងឯកសារទាំងនេះ។
ការធ្វើតេស្តស្កេនឯកសារនៅក្នុងថតនេះ ដើម្បីរក GUID ផ្លូវធនធាន Azure និង
ឈ្មោះម៉ាស៊ីន endpoint សញ្ញាសម្ងាត់ bearer ខ្សែអក្សរដែលមើលទៅដូចសោ និងផ្លូវទម្រង់អ្នកប្រើប្រាស់
ប៉ុន្តែវាមិនអាចស្កេនឯកសារផ្ទាល់ខ្លួនរបស់អ្នកបានទេ។

### ផ្ទៀងផ្ទាត់ការដាក់ឱ្យប្រើប្រាស់រួម (អ្នកបង្រៀន)

ការដាក់ឱ្យប្រើប្រាស់រួម គឺជាការដាក់ឱ្យប្រើប្រាស់ដែលថ្នាក់រៀនចូលប្រើតាមរយៈការតភ្ជាប់គម្រោង ឬ
ច្រកផ្លូវ។ ជំហានទាំងនេះអានតែទិន្នន័យមេតាប៉ុណ្ណោះ៖

1. អានឈ្មោះម៉ូដែល កំណែ និងអ្នកបោះពុម្ពផ្សាយរបស់ deployment (`properties.model`),
   SKU របស់វា (`sku.name`) និងជម្រើស upgrade របស់វា (`properties.versionUpgradeOption`).
   ឯកសារយោង Deployments - List (API 2024-10-01) ពិពណ៌នាអំពីវា៖
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   ពាក្យបញ្ជា Azure CLI សម្រាប់រាយបញ្ជី deployment មិនត្រូវបានផ្ទៀងផ្ទាត់នៅទីនេះទេ។
2. សរសេរធាតុសារពើភណ្ឌមួយ។ `deployment_type` គឺជាឈ្មោះ SKU។ ដាក់
   កំណែដែលអ្នកបានពិនិត្យនៅក្នុង `version` និងកំណែដែល deployment កំពុងបម្រើឥឡូវនេះ
   នៅក្នុង `resolved_version`; ភាពមិនត្រូវគ្នានឹងត្រូវបានបដិសេធ។ គោលការណ៍ upgrade ត្រូវតែជា
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ហើយ
   `OnceCurrentVersionExpired` អាចប្ដូរ deployment ទៅកំណែផ្សេងបាន ហើយ
   deployment ដែលគ្មានកំណែច្បាស់លាស់ នឹងទទួលបានតម្លៃលំនាំដើមដែលអាចផ្លាស់ប្ដូរបាន។
3. រាយបញ្ជីភាពអាស្រ័យដែលលាក់ (grader, ម៉ូដែល tool, និយមន័យ agent,
   router) ជា `dependencies`.
4. នៅពេល project connection ឬ gateway ស្ថិតនៅពីមុខម៉ូដែល សូមពិនិត្យ
   ចុងទាំងពីរ និងកំណែ backend ពិតប្រាកដ។ ការតភ្ជាប់ដែលដំណើរការបាន មិនមែនជាការអនុម័តម៉ូដែលទេ
   ។
5. ដំណើរការ preflight ម្ដងទៀតបន្ទាប់ពីការផ្លាស់ប្ដូរកំណែ តំបន់ ឬ SKU ណាមួយ បន្ទាប់ពី
   មានការជូនដំណឹងពីអ្នកផ្ដល់សេវា និងរៀងរាល់ខែ។

## ការត្រួតពិនិត្យជាមុនរបស់ Foundry Local

### អ្វីដែលវាត្រួតពិនិត្យ

ការត្រួតពិនិត្យដំណើរការតាមលំដាប់នេះ។ Python និង SDK មកពីបរិស្ថាន, ការត្រួតពិនិត្យកាតាឡុកមកពីឯកសារកាតាឡុកដែលបានរក្សាទុកពីរ ហើយការសាកល្បងមកពីការដំណើរការផ្ទាល់៖
ការត្រួតពិនិត្យកាតាឡុកមកពីឯកសារកាតាឡុកដែលបានរក្សាទុកពីរ ហើយការសាកល្បងមកពីការដំណើរការផ្ទាល់៖

1. Python គឺចាប់ពី 3.11 ដល់ 3.14 ដែលជាជួររបស់ SDK ដែលបានកំណត់ជំនាន់។
2. ដែលបានដំឡើង `foundry-local-sdk` គឺត្រូវគ្នានឹងជំនាន់ដែលបានកំណត់ជំនាន់យ៉ាងពិតប្រាកដ។
3. ឈ្មោះក្លែងក្លាយមាននៅក្នុងកាតាឡុក។ មិនជំនួសដោយម៉ូដែលផ្សេងទេ។
4. ឈ្មោះក្លែងក្លាយ និងប្រភេទ CPU របស់វាមកពី `Public` ប្រភពដែលមាន
   `apache-2.0` ឬ `MIT` អាជ្ញាបណ្ណ ហើយប្រភេទ CPU បង្ហាញទំហំទាញយក។
   ទំហំត្រូវបានរាយការណ៍ ដើម្បីឱ្យអ្នករៀនអាចមើលឃើញវាមុនពេលទាញយក។
5. មេរៀន agent ត្រូវការឱ្យសញ្ញា tool-calling ក្នុងកាតាឡុកមានតម្លៃ true។ សញ្ញាដែលមានតម្លៃ false
   និងសញ្ញាដែលកាតាឡុកមិនរាយការណ៍ គឺមិនអាចប្រើបានទាំងពីរ។
6. ការសាកល្បងឆ្លងកាត់។ ម៉ូដែលត្រូវបានទទួលយកដោយផ្អែកលើអ្វីដែលវាធ្វើ មិនមែនដោយសញ្ញាទេ៖ ម៉ូដែល
   អាចរាយការណ៍សញ្ញាជា true ហើយនៅតែបរាជ័យក្នុងការផ្លាស់ប្ដូរទិន្នន័យទៅមកជាមួយ tool។ មេរៀន chat
   ត្រូវការចម្លើយខ្លី ហើយមេរៀន agent ត្រូវការការផ្លាស់ប្ដូរទិន្នន័យទៅមកជាមួយ tool។

បើគ្មាន `--live` នោះគ្មានការសាកល្បងទេ ដូច្នេះលទ្ធផលល្អបំផុតគឺ NOT EXECUTED
(`probe_not_run`, ឬ `sdk_not_installed` នៅពេល SDK បាត់)។ មានតែការសាកល្បង
ដែលឆ្លងកាត់ប៉ុណ្ណោះ ទើបជា ACCEPTED។ ការបដិសេធតែងតែមានអាទិភាពលើហេតុផល NOT EXECUTED ហើយទាំងពីរ
ត្រូវបានរាយបញ្ជី។

ឈ្មោះក្លែងក្លាយដែលបាត់ ត្រូវបានបដិសេធនៅទីនេះ។ ក្នុងមេរៀន សូមដោះស្រាយឈ្មោះក្លែងក្លាយក្នុងកូដនៅ
ពេលដំណើរការ ហើយរំលងដោយបង្ហាញសារច្បាស់លាស់; កុំជំនួសដោយម៉ូដែលផ្សេងឡើយ។

### រក្សាទុកកាតាឡុក

ឧបករណ៍អានកាតាឡុកពីឯកសារពីរដែលបានរក្សាទុកពី Foundry Local CLI៖

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

ការដំណើរការលើកដំបូងរបស់ CLI នោះចាប់ផ្ដើមសេវា Foundry Local ហើយអាចទាញយក
អ្នកផ្ដល់សេវាប្រតិបត្តិ។ preflight មិនដែលដំណើរការ CLI ទេ។ Windows PowerShell 5.1
សរសេរជា UTF-16 នៅពេលអ្នកបង្វែរលទ្ធផលដោយប្រើ `>`; ឧបករណ៍អានតែ UTF-8 ហើយរាយការណ៍
`catalog_unreadable` ជំនួសឱ្យការស្មាន។

### ដំណើរការវា

មេរៀន agent ដែលប្រើឈ្មោះក្លែងក្លាយដែលសញ្ញាកាតាឡុករបស់វាមានតម្លៃ false៖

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

កាលបរិច្ឆេទត្រួតពិនិត្យគឺជាកាលបរិច្ឆេទថ្ងៃនេះតាម UTC។ ម៉ាស៊ីននេះមិនមាន Foundry Local ទេ ដូច្នេះ
ការបដិសេធត្រូវបានរាយបញ្ជីនៅជាប់នឹងហេតុផល NOT EXECUTED។ ឈ្មោះក្លែងក្លាយដែលឆ្លងកាត់
ការត្រួតពិនិត្យកាតាឡុកទាំងអស់នៅលើម៉ាស៊ីនដែលគ្មាន Foundry Local គឺ NOT EXECUTED ដែល
មិនមែនជាការបរាជ័យ និងមិនមែនជាការទាញយកឡើយ៖

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python និង SDK

| Python | SDK ដែលបានដំឡើង | លទ្ធផល |
|---|---|---|
| 3.11 ដល់ 3.14 | `foundry-local-sdk` 2.4.1 | បន្តការត្រួតពិនិត្យកាតាឡុក។ |
| 3.11 ដល់ 3.14 | កំណែផ្សេងទៀតណាមួយ | REJECTED, `sdk_outside_pin`. |
| 3.11 ដល់ 3.14 | គ្មាន | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ឬថ្មីជាងនេះ ឬក្រោម 3.11 | អ្វីក៏ដោយ | REJECTED, `python_version_unsupported`. |

កំណត់ជំនាន់ SDK នៅក្នុង requirements របស់មេរៀនដូចនេះ៖

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

កញ្ចប់ wheel 2.4.1 និង 2.5.0 ប្រកាស `Requires-Python: <3.15,>=3.11`. បើគ្មាន
សញ្ញាសម្គាល់នេះទេ pip នៅលើ Python 3.15 នឹងដោះស្រាយទៅកាន់ជួរចាស់ 1.2.x ដោយស្ងាត់ៗ (1.2.4 ត្រូវបាន
ឃើញ) ជំនួសឱ្យការបរាជ័យ។ បើមានវា pip នឹងបរាជ័យយ៉ាងច្បាស់។ កុំដំណើរការ
`pip install foundry-local`៖ ឈ្មោះនោះជាអក្សរជំនួសភាគីទីបីដែលមិនពាក់ព័ន្ធ។
ដំឡើងពីប្រភពកញ្ចប់ដែលអង្គភាពរបស់អ្នកបានអនុម័ត។ preflight មានលក្ខខណ្ឌតឹងរ៉ឹងជាង
លក្ខខណ្ឌរបស់ pip `==`៖ កំណែមុនចេញផ្សាយ ក្រោយចេញផ្សាយ ឬកំណែមូលដ្ឋាន ដូចជា
`2.4.1+cpu` គឺជា `sdk_outside_pin`.

ការធ្វើតេស្ត Smoke ដែលបានកត់ត្រានៅពេលជ្រើសរើសការកំណត់ជំនាន់ បង្ហាញថាលំហូរ tool អាកាសធាតុផ្លូវការ
ឆ្លើយតបបានត្រឹមត្រូវជាមួយ `qwen2.5-0.5b` នៅលើ SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
និង 2.4.1 ហើយ SDK 2.5.0 បដិសេធវា។ ដំណើរការការសាកល្បងផ្ទាល់មុននឹងប្ដូរ
ការកំណត់ជំនាន់។

### ការសាកល្បងផ្ទាល់

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

ជាមួយ `--live` និងគ្មានឯកសារកាតាឡុក បញ្ជីឈ្មោះក្លែងក្លាយ និងប្រភេទមកពី
SDK ដែលបានដំឡើង។ បើមានឯកសារកាតាឡុកទាំងពីរ ឯកសារនឹងផ្ដល់កាតាឡុក ហើយ SDK
ប្រើសម្រាប់តែការសាកល្បងប៉ុណ្ណោះ។ `--cache-dir` កំណត់ឱ្យ SDK ប្រើឃ្លាំងសម្ងាត់ម៉ូដែល។

- ប្រភេទត្រូវតែមាននៅក្នុងឃ្លាំងសម្ងាត់មូលដ្ឋានរួចហើយ។ ប្រភេទដែលមិនទាន់មានក្នុងឃ្លាំងសម្ងាត់នឹងត្រូវ
  រំលង (NOT EXECUTED, `probe_skipped`) ហើយមិនត្រូវទាញយកឡើយ។
- មេរៀន chat ឆ្លងកាត់ដោយចម្លើយចាប់ពី 1 ដល់ 40 ពាក្យ។
- មេរៀន agent ឆ្លងកាត់ការផ្លាស់ប្ដូរទិន្នន័យទៅមកដោយប្រើ tool ដែលមានតែសិទ្ធិអាន,
  `lookup_course_topic`៖ ម៉ូដែលត្រូវតែហៅ tool ប្រើឈ្មោះត្រឹមត្រូវ និង
  អាគុយម៉ង់ត្រឹមត្រូវ ការស្វែងរកត្រូវតែរកប្រធានបទឃើញ ហើយចម្លើយចុងក្រោយត្រូវតែ
  ប្រើលទ្ធផល។
- អត្ថបទកំហុសនៃការសាកល្បងត្រូវបានកាត់ត្រឹម 500 តួអក្សរ។ វាអាចមានផ្លូវឯកសារមូលដ្ឋាន ដូច្នេះ
  សូមអានវាមុនពេលចែករំលែក។
- preflight មិនដែលហៅមុខងារ SDK ដែលទាញយកម៉ូដែល ឬ
  អ្នកផ្ដល់សេវាប្រតិបត្តិ ចុះបញ្ជីម៉ូដែល ឬចាប់ផ្ដើមសេវាបណ្ដាញទេ។ ការធ្វើតេស្តនឹងបរាជ័យ ប្រសិនបើ
  ឈ្មោះណាមួយក្នុងចំណោមឈ្មោះទាំងនោះបង្ហាញក្នុងកូដ។
- ផ្លូវដំណើរការផ្ទាល់មិនទាន់ត្រូវបានដំណើរការជាមួយ SDK ពិតទេ។ សូមមើលចុងបញ្ចប់នៃឯកសារនេះ។

### វដ្តជីវិតម៉ូដែលមូលដ្ឋាន

រកមិនឃើញគោលការណ៍វដ្តជីវិត ឬការចូលនិវត្តន៍របស់ Foundry Local ទេ។ កត់ត្រា "រកមិនឃើញការជូនដំណឹង
ទេ" ជាមួយកាលបរិច្ឆេទ និងប្រភពដែលអ្នកបានពិនិត្យក្នុង pull request ហើយ
ពិនិត្យម្ដងទៀតមុនពេលបោះពុម្ពផ្សាយ និងរៀងរាល់ខែ។ preflight មិនអាចធ្វើរឿងនេះជំនួស
អ្នកបានទេ។ វាអាចត្រឹមតែសម្គាល់ឃើញថាឈ្មោះក្លែងក្លាយមួយបានបាត់ពីកាតាឡុក (`alias_missing`).

ឈ្មោះក្លែងក្លាយ `phi-3` បន្ថែមការព្រមាន `older_family`៖ គួរជ្រើសរើសគ្រួសារថ្មីជាងនេះនៅក្នុង
គំរូ។ នេះជាចំណូលចិត្តអំពីភាពថ្មី មិនមែនជាការជូនដំណឹងអំពីការចូលនិវត្តន៍ទេ ហើយការព្រមាន
មិនដែលផ្លាស់ប្ដូរការសម្រេចចិត្តឡើយ។

## ច្បាប់ និងការធ្វើតេស្តរបស់វា

ច្បាប់ ហេតុផល NOT EXECUTED និងការព្រមាននីមួយៗមានការធ្វើតេស្តឈ្មោះ `test_` បូកនឹង
កូដរបស់វា។ ការធ្វើតេស្ត guard នៅក្នុង `tests/test_guards.py` នឹងបរាជ័យនៅពេលតារាងទាំងនេះ និង
កូដមិនត្រូវគ្នា។

### ច្បាប់វដ្តជីវិត

| ច្បាប់ | ប្រភេទ | អត្ថន័យ | ការធ្វើតេស្ត |
|---|---|---|---|
| `inventory_incomplete` | មិនបានផ្ទៀងផ្ទាត់ | ផ្លូវគំរូ ម៉ូដែល ទីតាំង ឬប្រភេទ deployment បាត់។ | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | មិនបានផ្ទៀងផ្ទាត់ | កំណែទទេ ជា latest, default ឬ auto មិនមែនជាកំណែដែលបានពិនិត្យពិតប្រាកដទេ។ | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | ដកចេញ | កំណែដែល deployment កំណត់បាន ខុសពីកំណែដែលបានពិនិត្យ។ | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | ដកចេញ | គោលការណ៍ upgrade អាចផ្លាស់ទី deployment ទៅកំណែផ្សេងទៀត។ | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | មិនបានផ្ទៀងផ្ទាត់ | មិនបានកត់ត្រាគោលការណ៍ upgrade ទេ។ | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | មិនបានផ្ទៀងផ្ទាត់ | គ្មានកំណត់ត្រាវដ្តជីវិតសម្រាប់ម៉ូដែល និងកំណែនេះទេ។ | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | មិនបានផ្ទៀងផ្ទាត់ | កំណត់ត្រាគ្របដណ្ដប់លើទីតាំងផ្សេង ដូច្នេះមិនមានភស្តុតាងសម្រាប់ទីតាំងនេះទេ។ | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | មិនបានផ្ទៀងផ្ទាត់ | កំណត់ត្រាគ្របដណ្ដប់លើប្រភេទ deployment ផ្សេង ដូច្នេះមិនមានភស្តុតាងសម្រាប់ប្រភេទនេះទេ។ | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | មិនបានផ្ទៀងផ្ទាត់ | កំណត់ត្រាពីរសម្រាប់សំណុំតម្លៃដូចគ្នា មានព័ត៌មានមិនត្រូវគ្នាអំពីដំណាក់កាល ឬកាលបរិច្ឆេទ។ | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | ដកចេញ | ដំណាក់កាលគឺជា preview។ | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | ដកចេញ | ដំណាក់កាលគឺជា legacy។ | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | ដកចេញ | ដំណាក់កាលកំពុងបញ្ចប់ការគាំទ្រ បានបញ្ចប់ការគាំទ្រ ឬចូលនិវត្តន៍។ | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | មិនបានផ្ទៀងផ្ទាត់ | ដំណាក់កាលមិនទាន់អាចប្រើបានជាទូទៅ ហើយមិនមែនជាដំណាក់កាលដែល preflight ស្គាល់ទេ (ឧទាហរណ៍ Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | មិនបានផ្ទៀងផ្ទាត់ | កាលបរិច្ឆេទបញ្ចប់ការគាំទ្របាត់ ឬមិនមែនជាកាលបរិច្ឆេទ។ | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | មិនបានផ្ទៀងផ្ទាត់ | កាលបរិច្ឆេទចូលនិវត្តន៍បាត់ ឬមិនមែនជាកាលបរិច្ឆេទ។ | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | ដកចេញ | ការបញ្ចប់ការគាំទ្រកើតឡើងនៅថ្ងៃកំណត់ ឬមុនថ្ងៃកំណត់ (មិនបានផ្ទៀងផ្ទាត់ នៅពេលកាលបរិច្ឆេទជាព្រំដែនក្រោម). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | ដកចេញ | ការចូលនិវត្តន៍កើតឡើងនៅថ្ងៃកំណត់ ឬមុនថ្ងៃកំណត់ (មិនបានផ្ទៀងផ្ទាត់ នៅពេលកាលបរិច្ឆេទជាព្រំដែនក្រោម). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | មិនបានផ្ទៀងផ្ទាត់ | ព្រំដែនក្រោមមានសុពលភាពតែសម្រាប់ public cloud និងម៉ូដែលដែលមិនបាន fine-tune ប៉ុណ្ណោះ។ | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | មិនបានផ្ទៀងផ្ទាត់ | ចំណុចសំខាន់មួយគ្មានអត្ថបទភស្តុតាងដែលបញ្ជាក់ប្រភពកាលបរិច្ឆេទរបស់វា។ | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | មិនបានផ្ទៀងផ្ទាត់ | កំណត់ត្រាមិនរាយប្រភពណាមួយទេ។ | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | មិនបានផ្ទៀងផ្ទាត់ | កាលបរិច្ឆេទត្រួតពិនិត្យ UTC បាត់ មិនមែនជាកាលបរិច្ឆេទ ឬនៅក្រោយកាលបរិច្ឆេទយោង។ | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | មិនបានផ្ទៀងផ្ទាត់ | ការត្រួតពិនិត្យចាស់ជាងកាលបរិច្ឆេទយោងលើសពីមួយខែតាមប្រតិទិន។ | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | ដកចេញ ឬមិនបានផ្ទៀងផ្ទាត់ នៅពេលភាពអាស្រ័យជា | ភាពអាស្រ័យដែលលាក់ (grader, ម៉ូដែល tool, និយមន័យ agent, router) មិនបានឆ្លងកាត់ច្បាប់ដូចគ្នា។ | `LifecycleRuleTests.test_ineligible_dependency` |

### វដ្តជីវិត៖ NOT EXECUTED

| ហេតុផល | ប្រភេទ | អត្ថន័យ | ការធ្វើតេស្ត |
|---|---|---|---|
| `no_inventory` | មិនបានដំណើរការ | សារពើភណ្ឌមិនរាយបញ្ជីគំរូដែលបានដាក់ឱ្យប្រើទេ ដូច្នេះគ្មានអ្វីត្រូវបានត្រួតពិនិត្យ។ | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | មិនបានដំណើរការ | គ្មានកំណត់ត្រាវដ្តជីវិតទេ ដូច្នេះមិនអាចមានភស្តុតាងអ្វីបានទេ។ | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | មិនបានដំណើរការ | ទិន្នន័យវដ្តជីវិតត្រូវបាននាំចេញដោយមិនចូលគណនី; វាមិនមែនជាភស្តុតាងទេ។ | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | មិនបានដំណើរការ | ឯកសារទិន្នន័យបាត់ មិនមែនជា JSON ដែលមាន UTF-8 ឬមានទម្រង់ខុស។ | `LifecycleNotExecutedTests.test_data_unreadable` |

### ច្បាប់ Foundry Local

| ច្បាប់ | ប្រភេទ | អត្ថន័យ | ការធ្វើតេស្ត |
|---|---|---|---|
| `python_version_unsupported` | ត្រូវបានបដិសេធ | Python ស្ថិតនៅក្រៅជួរ 3.11 ដល់ 3.14 ដែលជាជួររបស់ SDK ដែលបានកំណត់ជំនាន់។ | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ត្រូវបានបដិសេធ | foundry-local-sdk ដែលបានដំឡើង មិនត្រូវគ្នានឹងជំនាន់ដែលបានកំណត់យ៉ាងពិតប្រាកដទេ។ | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ត្រូវបានបដិសេធ | ឈ្មោះក្លែងក្លាយមិនមាននៅក្នុងកាតាឡុក។ មិនជំនួសដោយម៉ូដែលផ្សេងទេ។ | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ត្រូវបានបដិសេធ | កំណត់ត្រាឈ្មោះក្លែងក្លាយ ឬប្រភេទ CPU របស់វាមិនមែនមកពីប្រភព Public ទេ។ | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ត្រូវបានបដិសេធ | អាជ្ញាបណ្ណបាត់ ឬមិនមែនជា apache-2.0 ឬ MIT។ | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ត្រូវបានបដិសេធ | ឈ្មោះក្លែងក្លាយគ្មានប្រភេទ CPU ទេ។ | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ត្រូវបានបដិសេធ | ប្រភេទ CPU មិនបានរាយទំហំទាញយកទេ។ | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ត្រូវបានបដិសេធ | មេរៀន agent ត្រូវការការហៅឧបករណ៍ ហើយទង់ catalog មានតម្លៃ false។ | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ត្រូវបានបដិសេធ | មេរៀន agent ត្រូវការការហៅឧបករណ៍ ហើយ catalog មិនមានទង់នេះទេ។ | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ត្រូវបានបដិសេធ | ការសាកល្បងបានដំណើរការ ហើយម៉ូដែលមិនបានឆ្លងកាត់វាទេ មិនថាទង់នោះមានតម្លៃអ្វីក៏ដោយ។ | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local៖ មិនបានដំណើរការ

| មូលហេតុ | ប្រភេទ | អត្ថន័យ | ការសាកល្បង |
|---|---|---|---|
| `sdk_not_installed` | មិនបានដំណើរការ | មិនបានដំឡើង foundry-local-sdk ដូច្នេះមិនមាន Foundry Local នៅទីនេះទេ។ | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | មិនបានដំណើរការ | មិនបានផ្ដល់ទិន្នន័យ catalog ទេ។ ផ្ដល់ឯកសារ catalog ទាំងពីរ ឬប្រើ --live។ | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | មិនបានដំណើរការ | ឯកសារ catalog បាត់ មិនមែនជា UTF-8 JSON ឬមានទម្រង់មិនត្រឹមត្រូវ។ | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | មិនបានដំណើរការ | មិនបានស្នើសុំការសាកល្បងផ្ទាល់ទេ។ ប្រើ --live ជាមួយ variant ដែលបានទុកក្នុងឃ្លាំងសម្ងាត់។ | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | មិនបានដំណើរការ | variant នេះមិនមាននៅក្នុងឃ្លាំងសម្ងាត់ម៉ូដែលមូលដ្ឋានទេ។ ការត្រួតពិនិត្យជាមុននេះមិនដែលទាញយកអ្វីទេ។ | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | មិនបានដំណើរការ | មិនអាចបើក runtime ផ្ទាល់បានទេ។ | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local៖ ការព្រមាន

| ការព្រមាន | ប្រភេទ | អត្ថន័យ | ការសាកល្បង |
|---|---|---|---|
| `older_family` | ការព្រមាន | គ្រួសារ phi-3 ចាស់ជាងគេហើយ។ គំរូថ្មីៗគួរជ្រើសរើសគ្រួសារថ្មីជាងនេះ។ | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | ការព្រមាន | ការសាកល្បងបានបញ្ចប់ ប៉ុន្តែការបិទ SDK បានបរាជ័យ។ | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## ករណីផ្សេងទៀត និងការសាកល្បងរបស់វា

| ករណី | ការសាកល្បង |
|---|---|
| ទទួលយក tuple ដែលមានភស្តុតាងគ្រប់គ្រាន់ និងអាចមានសិទ្ធិ ដោយមាន milestone ទាំងពីរកើតឡើងនៅពេលក្រោយ | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| បដិសេធ milestone ដែលត្រូវនឹងថ្ងៃកំណត់ | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| ទទួលយកព្រំដែនក្រោមដែលនៅមួយថ្ងៃក្រោយថ្ងៃកំណត់ | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| បដិសេធគំរូ ប្រសិនបើ milestone ណាមួយស្ថិតក្នុងចន្លោះពេល | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| កំណត់ថ្ងៃកំណត់ត្រឹមថ្ងៃចុងក្រោយនៃខែ | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` កំណែ 2025-12-11 ត្រូវលែងប្រើនៅ 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` កំណែ 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| ការប្រកាសលែងប្រើដែលបង្ហាញតែក្នុងកំណត់សម្គាល់ក្រោមទំព័រ | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ករណីសាកល្បងនៃការបដិសេធនីមួយៗបង្កឱ្យច្បាប់របស់វាដំណើរការ | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| បដិសេធគំរូ ប្រសិនបើ grader បានលែងប្រើរួចហើយ | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| ការនាំចេញដោយមិនបានផ្ទៀងផ្ទាត់អត្តសញ្ញាណ មិនបានដំណើរការ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| លទ្ធផល lifecycle គ្រប់ប្រភេទរាយការណ៍ថាមិនមានការហៅបណ្ដាញ | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| ទទួលយកមេរៀន chat លុះត្រាតែការសាកល្បងបានជោគជ័យ | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| ទទួលយកមេរៀន agent លុះត្រាតែការទាក់ទងទៅវិញទៅមកជាមួយឧបករណ៍បានជោគជ័យ | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| ម៉ាស៊ីនដែលគ្មាន Foundry Local មិនបានដំណើរការទេ ហើយមិនមានអ្វីត្រូវបានបើកឡើយ | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| ការដំណើរការផ្ទាល់មិនប៉ះពាល់ដល់ variant ដែលមិនមានក្នុងឃ្លាំងសម្ងាត់ | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## ករណីសាកល្បង

ករណីសាកល្បងទាំងអស់ជាឯកសារ JSON ក្រៅបណ្ដាញដែលមាន `description`។ គ្មានករណីណាមួយផ្ទុក tenant,
subscription, ឈ្មោះ deployment, key ឬ endpoint ឡើយ។

| ករណីសាកល្បង | ខ្លឹមសារ |
|---|---|
| `lifecycle/records.json` | កំណត់ត្រា lifecycle។ ឯកសារ `gpt-5.2`, `gpt-4o-mini` និង `mistral-document-ai-2512` កំណត់ត្រាទាំងនេះមានតម្លៃដែលបានអានពីបញ្ជីម៉ូដែលតាមតំបន់ និងកាលវិភាគលែងប្រើនៅ 2026-12-11 (ដែល `gpt-5.2` ការប្រកាសលែងប្រើគឺជាព្រំដែនក្រោម)។ រាល់ `example-*` កំណត់ត្រាគឺជាទិន្នន័យសំយោគ។ |
| `lifecycle/records_unauthenticated.json` | ការនាំចេញដែលបានព្យាយាមដោយមិនបានចូលគណនី។ |
| `lifecycle/inventory_eligible.json` | គំរូសំយោគដែលត្រូវបានទទួលយកនៅ 2026-12-11។ |
| `lifecycle/inventory_regression.json` | គំរូ regression ទាំងបី ដែលត្រូវបានបដិសេធទាំងអស់នៅ 2026-12-11។ |
| `lifecycle/inventory_rejections.json` | គំរូសំយោគដែលនីមួយៗបង្កឱ្យច្បាប់មួយដំណើរការ។ |
| `lifecycle/inventory_empty.json` | គ្មានគំរូ៖ មិនបានដំណើរការ។ |
| `foundry_local/aliases.json` | ទម្រង់របស់ `foundry model list -o json`៖ កំណត់ត្រាប្រាំបួនចម្លងពីការនាំចេញពិត និងទិន្នន័យសំយោគបី `example-*` កំណត់ត្រាសម្រាប់ច្បាប់ប្រភព អាជ្ញាបណ្ណ និងទំហំ។ |
| `foundry_local/variants.json` | ទម្រង់របស់ `foundry model list --variants -o json`ដែលមានការបែងចែករវាងទិន្នន័យពិត និងទិន្នន័យសំយោគដូចគ្នា។ |
| `foundry_local/environments.json` | បន្សំ Python និង SDK ដែលមានឈ្មោះ រួមទាំង Python 3.15 និង SDK 2.5.0 និង 1.2.4។ ទាំងនេះជាការពិពណ៌នា មិនមែនជា interpreter ពិតទេ។ |
| `foundry_local/probe_results.json` | លទ្ធផលសាកល្បងដែលប្រើជាតម្លៃជំនួសសម្រាប់ការសាកល្បង។ ករណីបរាជ័យទាំងពីរត្រូវបានកត់ត្រាពី SDK 2.5.0។ ទម្រង់ដែលជោគជ័យ និងមិនបានទុកក្នុងឃ្លាំងសម្ងាត់ ត្រូវបានបង្កើតឡើង។ |

ផ្លូវក្នុងបញ្ជីសារពើភណ្ឌគឺជាតម្លៃដាក់ជំនួស មិនមែនជាឯកសារនៅក្នុងឃ្លាំងកូដនេះទេ។
កាលបរិច្ឆេទក្នុងកំណត់ត្រាពិតត្រូវបានអាននៅ 2026-12-11 ហើយនឹងលែងទាន់សម័យ៖ ធ្វើបច្ចុប្បន្នភាព
វាពីប្រភពទាំងនោះ មុនពេលយកវាទៅប្រើសម្រាប់ការសម្រេចចិត្តថ្មី។

## អ្វីដែលមិនបានផ្ទៀងផ្ទាត់

- មិនទាន់បានដំណើរការការសាកល្បង Foundry Local ផ្ទាល់ជាមួយ SDK ពិតទេ។ ការសាកល្បង
  សាកល្បងវាតែតាមរយៈ SDK ក្លែងក្លាយប៉ុណ្ណោះ (`tests/_fake_sdk.py`).
- មិនទាន់បានផ្ទៀងផ្ទាត់ថា ការចាប់ផ្ដើម SDK ឬការរាយបញ្ជី catalog របស់វា បង្កើត
  សំណើបណ្ដាញឬអត់ទេ។ សូមចាត់ទុកថា `--live` អាចប្រើបណ្ដាញ។
- របៀបដែល catalog របស់ SDK ផ្គូផ្គងទៅនឹងប្រភព `Public` មិនទាន់បានផ្ទៀងផ្ទាត់ទេ។ ក្នុងកំណត់ត្រា
  មួយដែលបានកត់ត្រា SDK រាយបញ្ជី alias ចំនួន 52 ខណៈ CLI រាយបញ្ជី 53 ដោយគ្មាន
  `deepseek-r1-1.5b`។ catalog ផ្ទាល់រាយការណ៍ថា alias នោះជា `alias_missing` ហើយការនាំចេញពី
  CLI ជា `no_cpu_variant`។ ទាំងពីរត្រូវបានបដិសេធ។
- ទម្រង់លទ្ធផលរបស់ `az cognitiveservices model list` និងរបស់ពាក្យបញ្ជាដែល
  រាយបញ្ជី deployment មិនទាន់ត្រូវបានផ្ទៀងផ្ទាត់ទេ។
- ករណីបរាជ័យដែលបានកត់ត្រាប្រើ SDK 2.5.0 មិនមែនកំណែ 2.4.1 ដែលបាន pin ទេ។ ការសាកល្បង
  `lookup_course_topic` មិនទាន់បានដំណើរការលើ 2.4.1 ទេ។
- សន្មតថាមាន variant CPU មួយសម្រាប់ alias នីមួយៗ៖ គឺ variant ដំបូងដែលបានរាយបញ្ជី។
- កាលបរិច្ឆេទ និងម៉ោងដែលគ្មាន offset ត្រូវបានអានជាម៉ោង UTC។
- ការសាកល្បង guard គឺជាការជូនដំណឹងដើម្បីចាប់កំហុស មិនមែនជាភស្តុតាងទេ។ វាពិនិត្យ imports និងឈ្មោះ ហើយ
  មិនអាចបង្ហាញថាគ្មានផ្លូវកូដណាមួយចូលដល់បណ្ដាញបានទេ។
- ការសាកល្បងត្រូវបានដំណើរការតែលើ Windows ប៉ុណ្ណោះ លើ Python 3.10 ដល់ 3.15.2។ ករណី Python 3.15
  នៃការត្រួតពិនិត្យជាមុនរបស់ Foundry Local ត្រូវបានពិនិត្យជាមួយបរិស្ថានដែលបានពិពណ៌នា
  មិនមែនជាមួយ SDK លើ interpreter Python 3.15 ពិតទេ ព្រោះ SDK ដែលបាន pin មិន
  គាំទ្រ 3.15 ទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->