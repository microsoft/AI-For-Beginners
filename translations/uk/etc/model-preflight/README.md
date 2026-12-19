# Попередні перевірки моделей

Дві невеликі перевірки, які допомагають учаснику проєкту підтвердити датованими доказами, що
модель можна використовувати на уроці. Запустіть одну з них перед тим, як приклад, що залежить від моделі,
буде об’єднано або опубліковано, і додайте її результат до запиту на злиття.

| Інструмент | На яке запитання відповідає | Файл |
|---|---|---|
| Попередня перевірка життєвого циклу | Чи буде ця хмарна модель саме цієї версії, у цьому регіоні та з цим типом розгортання доступною через шість календарних місяців після дати перевірки? | `lifecycle_preflight.py` |
| Попередня перевірка Foundry Local | Чи можна використовувати цей псевдонім Foundry Local на уроці на комп’ютері із закріпленою версією SDK? | `foundry_local_preflight.py` |

Обидва інструменти використовують лише стандартну бібліотеку Python. Кожен із них складається з простих
функцій, які приймають опорну дату й дані та повертають рішення з
обґрунтуванням, а також тонкої оболонки командного рядка. Попередня перевірка життєвого циклу читає два JSON-файли,
які ви їй надаєте, і не здійснює мережевих викликів. Попередня перевірка Foundry Local читає
збережені файли каталогу; лише необов’язкове `--live` тестове підключення використовує встановлений SDK.
Жоден із інструментів не завантажує модель і не запускає службу Foundry Local.

| Код завершення | Рішення | Значення |
|---|---|---|
| 0 | ПРИЙНЯТО | Кожен елемент пройшов усі правила. |
| 1 | ВІДХИЛЕНО | Принаймні одне правило відхилило елемент. |
| 2 | НЕ ВИКОНАНО | Нічого не підтверджено: не було даних, інструментів або входу в систему. Це не помилка і не схвалення. Якщо командний рядок неможливо розібрати, код завершення також буде 2. |

Кожен інструмент виводить результат JSON у stdout, а короткий підсумок — у stderr. У
PowerShell зчитайте код завершення з `$LASTEXITCODE`. `--output PATH` також записує
JSON у файл UTF-8.

Прийнятий результат — це датований запис, а не гарантія. Постачальники можуть змінити
графік, зокрема терміново вивести модель з експлуатації. Повторно запустіть попередню перевірку
перед злиттям і перед публікацією, а потім щомісяця та негайно
після повідомлення про життєвий цикл. Переліку «безпечних» моделей навмисно немає:
доказом є рішення. Попередні перевірки не перевіряють дозволи, квоти,
підключення чи підтримку інструментів хмарним розгортанням.

## Запуск тестів

З кореневого каталогу репозиторію:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Для тестів не потрібні мережа, підписка Azure або Foundry Local. Вони використовують
файли з `fixtures/` і тестові заглушки та завершуються помилкою, якщо попередня перевірка відкриває
мережеве з’єднання. Тести проходять на Python 3.10, 3.11, 3.12, 3.13, 3.14 і 3.15.2
(виконуються лише у Windows, 2026-12-12). Деякі тести створюють тимчасові `scratch-*`
папки поруч із файлами тестів і видаляють їх; видаліть ті, що залишилися після
перерваного запуску.

## Попередня перевірка життєвого циклу

### Що вона визначає

Для кожного опублікованого прикладу попередня перевірка бере кортеж моделі, точної версії,
розташування, типу розгортання та політики оновлення й зіставляє його із записом про життєвий цикл.
Приховані залежності — (оцінювач, модель інструмента, визначення агента або
маршрутизатор —) перевіряються за тими самими правилами, а залежність, що не проходить перевірку, призводить до відхилення прикладу. Назва
розгортання або змінна середовища не є ідентифікатором моделі: зафіксуйте,
на що саме вона вказує.

Гранична дата — це опорна дата плюс шість календарних місяців, обмежена останнім днем
місяця: для 2026-12-11 це 2027-06-11, а для 2026-08-31 — 2027-02-28. Приклад
приймається лише тоді, коли і припинення підтримки, і виведення з експлуатації настають
строго після граничної дати. Віха на граничну дату призводить до відхилення. Після
виведення з експлуатації запити до моделі повертають `410 Gone`.

Інструмент працює за принципом безпечної відмови. Є два типи відхилення:

| Тип | Коли застосовується | Що може зробити учасник проєкту |
|---|---|---|
| виключено | Докази свідчать, що модель не підходить: попередня версія, застаріла модель, етап припинення підтримки, припинена підтримка або виведення з експлуатації, віха в межах періоду перевірки або політика оновлення чи розгортання, за яких може бути вибрано іншу версію. | Вибрати іншу модель. |
| не підтверджено | Докази відсутні, застарілі, суперечливі або стосуються іншого регіону, типу розгортання чи версії; або дата є лише нижньою межею, яка не пізніша за граничну дату. | Виправити докази або запропонувати лише локальну вправу. |

### Нижні межі та етапи

У записі дата може бути позначена як нижня межа, тобто «не раніше ніж». Нижня
межа, що настає після граничної дати, проходить перевірку; якщо вона припадає на граничну дату або раніше, результат не підтверджено, оскільки
невідомо, чи настає фактична дата пізніше. Нижні межі дозволено використовувати лише тоді, коли в записі зазначено, що
це `cloud` є `public` а `fine_tuned` є `false`. Рішення про те, чи дотримується
видавець виняткового життєвого циклу, ухвалює рецензент, а не
інструмент.

Не виводьте нижню межу лише з арифметики політики. Опублікована дата
виведення з експлуатації `gpt-5.2` версії `2025-12-11` — 2027-06-08, на три дні раніше за
дату версії плюс 18 місяців (2027-06-11), отже дата, обчислена за
політикою, може бути пізнішою за реальну. Фіксуйте нижню межу лише тоді, коли її
гарантує документ, і вказуйте цей документ у доказах.

Лише `GenerallyAvailable` (або `GA`) проходять перевірку. Models API також може повертати
`Stable`, що попередня перевірка трактує як непідтверджений результат: перевірте етап у графіку
виведення з експлуатації та зафіксуйте `GenerallyAvailable` разом із доказами.

### Вхідні дані

Два JSON-файли. У тестових прикладах у `fixtures/lifecycle/` показано всі поля.

Інвентаризація — це об’єкт зі `samples` списком (також підійде звичайний список), по одному
елементу на кожен опублікований приклад:

| Поле | Значення |
|---|---|
| `sample_path` | Файл блокнота, скрипту або уроку, у якому використовується модель. |
| `publisher` | Необов’язково. Видавець моделі. |
| `model` | Назва моделі, яку використовує її постачальник. |
| `version` | Точна перевірена версія. `latest`, `default`, `auto` і порожнє значення відхиляються. |
| `location` | Регіон Azure, у якому розгорнуто модель. |
| `deployment_type` | SKU розгортання, наприклад `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` також приймається). Політика, за якою розгортання може перейти на іншу версію, відхиляється. |
| `resolved_version` | Необов’язково. Версія, яку розгортання обслуговує зараз. Значення, відмінне від `version` , відхиляється як псевдонім, що змінився. |
| `dependencies` | Необов’язково. Приховані залежності, кожна з полем `role` і тими самими полями кортежу, наприклад модель оцінювача. |

Дані про життєвий цикл — це об’єкт зі `records` списком (також підійде звичайний список)
і `authenticated`:

| Поле | Значення |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Кортеж, якого стосується запис. Запис для іншого регіону або типу розгортання не є доказом для цього випадку. |
| `cloud`, `fine_tuned` | Щоб дозволити нижню межу, потрібні обидва поля: `public` і `false`. |
| `stage` | `GenerallyAvailable` або `GA` проходить перевірку. `Preview` і `Legacy` виключаються, так само як і `Deprecating`, `Deprecated` та `Retired`. |
| `deprecation_date`, `retirement_date` | Дата на кшталт `2027-06-08` або дата й час. Відсутнє або недійсне значення означає, що результат не підтверджено. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` коли дата є лише нижньою межею. |
| `deprecation_evidence`, `retirement_evidence` | Текст із зазначенням джерела кожної дати. Обов’язкове поле. |
| `sources` | Принаймні одне джерело: посилання на документацію або виконана команда. |
| `checked_utc` | Дата в UTC, коли було прочитано дані. Перевірка, виконана більш ніж за один календарний місяць до опорної дати, вважається застарілою. |
| `authenticated` | Зазначається самостійно: попередня перевірка не може цього підтвердити. `false` означає, що дані експортовано без входу в систему; це не доказ, і запуск має статус НЕ ВИКОНАНО. |

### Запуск перевірки

Передайте `--reference-date` щоб результат був однаковим щодня; не вказуйте його,
щоб використовувати поточну дату UTC.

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

У регресійній інвентаризації є `gpt-5.2` версія `2025-12-11`, `gpt-4o-mini`
версія `2024-07-18` і модель Mistral, для якої припинення підтримки згадано лише у виносці до
графіка. На цю дату відхиляються всі три:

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

Дані, експортовані без входу в систему, не є доказом. Запуск має статус НЕ
ВИКОНАНО і не здійснює мережевих викликів:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Щоб перевірити власні приклади, вкажіть у тій самій команді власні файли:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Порожня інвентаризація, відсутній або непридатний для читання файл і файл життєвого циклу без
записів також мають статус НЕ ВИКОНАНО, оскільки нічого не було перевірено.

### Читання результату

Для кожного прикладу створюється окремий запис перевірки у списку JSON `review_records` list. Вставте
цей запис у запит на злиття.

| Поле запису перевірки | Ключ JSON |
|---|---|
| Шлях до прикладу | `sample_path` |
| Модель і версія | `model`, `version` та `resolved_version` |
| Розташування | `location` і `deployment_type` |
| Етап | `stage` |
| Докази щодо обох віх | `deprecation.evidence` і `retirement.evidence`, кожна з полями `date` та `basis` (`exact` або `lower_bound`) |
| Джерела | `sources` |
| Дата перевірки в UTC | `checked_utc` |
| Рецензент | `reviewer` |
| Гранична дата | `cutoff` |
| Рішення | `decision`, `rejection_kind` та `reasons` |
| Наступна перевірка | `next_review`: через місяць після опорної дати або раніше, якщо віха незабаром потрапить у період перевірки. Вона вказується лише для прийнятого прикладу. |

Ключ верхнього рівня `network_calls` завжди має значення `0`. Це константа, а не
вимірювання: захисні тести перевіряють, що жоден з інструментів не імпортує модуль для роботи з мережею
і що під час запуску не відкривається жоден сокет.

### Збирання даних лише для читання

Використовуйте джерела лише для читання та вказуйте їх у полі `sources`:

- Графік виведення моделей з експлуатації та політика такого виведення на Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  та
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Регіональний список моделей (Models - List, API 2024-10-01), який повідомляє
  `lifecycleStatus` і `deprecation.inference`, дату виведення з експлуатації:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Запит Azure CLI `az cognitiveservices model list --location <region>`
  зчитує метадані регіональних моделей. Формат його результату для цього
  інструмента не перевірявся, тому вручну скопіюйте значення в JSON і вкажіть команду як
  джерело.

Згідно з довідником дозволів Learn, для перегляду списку моделей потрібен дозвіл
`Microsoft.CognitiveServices/locations/models/read` а для перегляду списку розгортань —
дозвіл `Microsoft.CognitiveServices/accounts/deployments/read`. Вбудована роль
Reader має дозвіл `*/read` на площині керування, тож його достатньо для обох дій. Це взято
з документації; перевірку не виконували для жодної підписки.

Ніколи не додавайте до цих файлів ключі, токени, ідентифікатори клієнта або підписки чи кінцеві точки.
Тести сканують файли в цій папці на наявність GUID, шляхів до ресурсів Azure і
імен вузлів кінцевих точок, токенів bearer, рядків, схожих на ключі, та шляхів до профілів користувачів,
але не можуть сканувати ваші власні файли.

### Перевірка спільного розгортання (викладачів)

Спільне розгортання — це розгортання, до якого клас отримує доступ через підключення проєкту або
шлюз. Ці кроки лише зчитують метадані:

1. Зчитайте назву моделі розгортання, її версію та видавця (`properties.model`),
   її SKU (`sku.name`) і параметр оновлення (`properties.versionUpgradeOption`).
   У довіднику Deployments - List (API 2024-10-01) описано їх:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Команду Azure CLI для перегляду розгортань тут не перевіряли.
2. Створіть один запис інвентаризації. `deployment_type` — це назва SKU. Укажіть
   перевірену вами версію в `version` а версію, яку розгортання обслуговує зараз, —
   у `resolved_version`; невідповідність призведе до відхилення. Політика оновлення має бути
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` і
   `OnceCurrentVersionExpired` може перевести розгортання на іншу версію, а
   для розгортання без явно заданої версії встановлюється значення за замовчуванням, яке може змінитися.
3. Перелічіть приховані залежності (оцінювачі, моделі інструментів, визначення агентів,
   маршрутизатори) як `dependencies`.
4. Якщо перед моделлю розташовано підключення проєкту або шлюз, перевірте
   обидва кінці та фактичну версію серверної частини. Працездатне підключення не означає
   схвалення моделі.
5. Повторно виконайте попередню перевірку після будь-якої зміни версії, регіону або SKU, після
   повідомлення постачальника та щомісяця.

## Попередня перевірка Foundry Local

### Що перевіряється

Перевірки виконуються в такому порядку. Python і SDK беруться з середовища,
каталог перевіряється за двома збереженими файлами каталогу, а пробний запуск виконується наживо:

1. Версія Python — від 3.11 до 3.14, тобто в діапазоні закріпленого SDK.
2. Встановлений пакет `foundry-local-sdk` точно відповідає закріпленому випуску.
3. Псевдонім є в каталозі. Жодна інша модель не підставляється.
4. Псевдонім і його варіант для CPU походять із `Public` джерела з ліцензією
   `apache-2.0` або `MIT` ; для варіанта CPU зазначено розмір завантаження. Відомості про
   розмір показуються, щоб учень міг побачити його до завантаження.
5. Для уроку про агентів прапорець підтримки виклику інструментів у каталозі має бути true. Значення false
   і відсутність цього прапорця в каталозі однаково означають непридатність.
6. Пробний запуск проходить успішно. Допуск моделі визначається її поведінкою, а не прапорцем: модель
   може повідомляти, що прапорець має значення true, і водночас не пройти повний цикл виклику інструмента. Для уроку з чатом
   потрібна коротка відповідь, а для уроку про агента — повний цикл виклику інструмента.

Без `--live` пробного запуску немає, тому найкращий результат — NOT EXECUTED
(`probe_not_run`, або `sdk_not_installed` якщо SDK відсутній). Лише успішний
пробний запуск отримує статус ACCEPTED. Відхилення завжди має пріоритет над причиною NOT EXECUTED, і обидва
статуси зазначаються.

Відсутній псевдонім тут означає відхилення. В уроці визначайте псевдонім у коді під час
виконання та пропускайте урок із чітким повідомленням; ніколи не підставляйте іншу модель.

### Збереження каталогу

Інструмент читає каталог із двох файлів, збережених за допомогою CLI Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Перший запуск цієї CLI запускає службу Foundry Local і може завантажити
постачальників середовища виконання. Попередня перевірка ніколи не запускає CLI. Windows PowerShell 5.1
записує дані в UTF-16 під час перенаправлення виводу за допомогою `>`; інструмент читає лише UTF-8 і повідомляє про помилку
`catalog_unreadable` замість того, щоб робити припущення.

### Запуск

Урок про агента з псевдонімом, у якого прапорець каталогу має значення false:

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

Дата перевірки — сьогоднішня дата за UTC. На цьому комп’ютері немає Foundry Local, тому
відхилення зазначено поряд із причиною NOT EXECUTED. Псевдонім, що проходить
усі перевірки каталогу на комп’ютері без Foundry Local, отримує статус NOT EXECUTED, який
ніколи не означає помилку й ніколи не запускає завантаження:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python і SDK

| Python | Встановлений SDK | Результат |
|---|---|---|
| від 3.11 до 3.14 | `foundry-local-sdk` 2.4.1 | Продовжуйте перевірки каталогу. |
| від 3.11 до 3.14 | Будь-яка інша версія | REJECTED, `sdk_outside_pin`. |
| від 3.11 до 3.14 | Немає | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 або новіша чи нижче 3.11 | Будь-яка | REJECTED, `python_version_unsupported`. |

Зафіксуйте версію SDK у файлі requirements уроку, наприклад так:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Колеса версій 2.4.1 і 2.5.0 оголошують `Requires-Python: <3.15,>=3.11`. Без маркера
pip у Python 3.15 непомітно вибирає стару гілку 1.2.x (було виявлено
версію) замість помилки. З ним pip завершується з помилкою. Ніколи не запускайте
`pip install foundry-local`: ця назва є сторонньою заглушкою, не пов’язаною з цим пакетом.
Установлюйте пакет із затвердженого у вашій організації джерела. Попередня перевірка
суворіша за перевірку pip `==`: попередній, післярелізний або локальний номер версії, наприклад
`2.4.1+cpu` не допускається `sdk_outside_pin`.

Під час димових тестів, проведених під час вибору закріпленої версії, офіційний потік
інструмента погоди коректно відповідав із `qwen2.5-0.5b` на SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
і 2.4.1, тоді як SDK 2.5.0 відмовлявся його виконувати. Перш ніж змінювати
закріплену версію, виконайте пробний запуск наживо.

### Пробний запуск наживо

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

З `--live` і без файлів каталогу списки псевдонімів і варіантів беруться з
встановленого SDK. Якщо є обидва файли каталогу, каталог задається файлами, а SDK
використовується лише для пробного запуску. `--cache-dir` спрямовує SDK до кешу моделей.

- Варіант уже має бути в локальному кеші. Варіант, якого немає в кеші,
  пропускається (зі статусом NOT EXECUTED `probe_skipped`) і ніколи не завантажується.
- Урок із чатом проходить перевірку, якщо відповідь містить від 1 до 40 слів.
- Урок про агента проходить перевірку, якщо повний цикл із доступним лише для читання інструментом
  `lookup_course_topic`: модель має викликати інструмент, використати правильну назву та
  коректні аргументи, запит має знайти потрібну тему, а остаточна відповідь має
  використовувати результат.
- Текст помилки пробного запуску обрізається до 500 символів. Він може містити локальні шляхи, тому
  перегляньте його, перш ніж ділитися ним.
- Попередня перевірка ніколи не викликає функції SDK, які завантажують модель або
  постачальників середовища виконання, реєструють модель або запускають вебслужбу. Тест завершується помилкою, якщо
  у коді зустрічається одна з цих назв.
- Шлях виконання наживо не перевірявся зі справжнім SDK. Див. кінець цього файла.

### Життєвий цикл локальних моделей

Політику життєвого циклу або виведення з експлуатації Foundry Local не знайдено. У запиті на злиття зафіксуйте «повідомлень
не знайдено», зазначте дату та джерела, які ви перевірили, і
перевірте знову перед публікацією та щомісяця. Попередня перевірка не може зробити це
за вас. Вона може лише помітити, що псевдонім зник із каталогу (`alias_missing`).

Псевдонім `phi-3` додає попередження `older_family`: у нових зразках віддавайте перевагу новішому сімейству
моделей. Це рекомендація щодо актуальності, а не повідомлення про виведення з експлуатації; попередження
ніколи не змінює рішення.

## Правила та їхні тести

Для кожного правила, причини NOT EXECUTED і попередження є тест із назвою `test_` та його
кодом. Захисний тест у `tests/test_guards.py` завершується помилкою, якщо ці таблиці та
код не збігаються.

### Правила життєвого циклу

| Правило | Тип | Що це означає | Тест |
|---|---|---|---|
| `inventory_incomplete` | не перевірено | Не вказано зразок, модель, розташування чи тип розгортання. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | не перевірено | Версія порожня, має значення latest, default або auto, а не точну перевірену версію. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | виключено | Розгортання відповідає версії, відмінній від перевіреної. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | виключено | Політика оновлення може перевести розгортання на іншу версію. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | не перевірено | Політику оновлення не зафіксовано. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | не перевірено | Для моделі та версії немає запису про життєвий цикл. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | не перевірено | Записи стосуються іншого розташування, тому для цього розташування немає підтверджень. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | не перевірено | Записи стосуються іншого типу розгортання, тому для цього типу немає підтверджень. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | не перевірено | Два записи для того самого кортежу не збігаються щодо етапу або дат. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | виключено | Етап — попередня версія. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | виключено | Етап — застаріла версія. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | виключено | Етап — виведення з експлуатації, виведено з експлуатації або припинено. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | не перевірено | Етап не є загальнодоступним і не належить до відомих попередній перевірці (наприклад, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | не перевірено | Дата застарівання відсутня або має некоректний формат. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | не перевірено | Дата виведення з експлуатації відсутня або має некоректний формат. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | виключено | Дата застарівання припадає на граничну дату або передує їй (не перевірено, якщо дата є нижньою межею). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | виключено | Дата виведення з експлуатації припадає на граничну дату або передує їй (не перевірено, якщо дата є нижньою межею). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | не перевірено | Нижня межа дійсна лише для загальнодоступної хмари та моделі, яку не було донавчено. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | не перевірено | Для етапу немає текстового підтвердження джерела його дати. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | не перевірено | У записі не зазначено джерела. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | не перевірено | Дата перевірки за UTC відсутня, має некоректний формат або пізніша за контрольну дату. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | не перевірено | Перевірку виконано більш ніж за один календарний місяць до контрольної дати. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | виключено або не перевірено, якщо залежність | Прихована залежність (оцінювач, модель інструмента, визначення агента, маршрутизатор) не пройшла ті самі правила. | `LifecycleRuleTests.test_ineligible_dependency` |

### Життєвий цикл: NOT EXECUTED

| Причина | Тип | Що це означає | Тест |
|---|---|---|---|
| `no_inventory` | не виконано | В інвентаризації немає жодного опублікованого зразка, тому нічого не перевірено. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | не виконано | Записів про життєвий цикл немає, тому нічого не можна підтвердити. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | не виконано | Дані про життєвий цикл експортовано без входу в систему; це не є підтвердженням. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | не виконано | Файл даних відсутній, не є JSON у UTF-8 або має неправильну структуру. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Правила Foundry Local

| Правило | Тип | Що це означає | Тест |
|---|---|---|---|
| `python_version_unsupported` | відхилено | Версія Python поза діапазоном від 3.11 до 3.14, передбаченим для закріпленого SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | відхилено | Встановлений foundry-local-sdk не відповідає точно закріпленому випуску. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | відхилено | Псевдоніма немає в каталозі. Жодна інша модель не підставляється. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | відхилено | Запис псевдоніма або його варіант CPU походить не з джерела Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | відхилено | Ліцензію не вказано, або вона не apache-2.0 чи MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | відхилено | Для псевдоніма немає варіанта CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | відхилено | Для варіанта CPU не зазначено розмір завантаження. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | відхилено | Для уроку з агентом потрібен виклик інструментів, а прапорець у каталозі має значення false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | відхилено | Для уроку з агентом потрібен виклик інструментів, а в каталозі немає прапорця. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | відхилено | Перевірку виконано, і модель її не пройшла — незалежно від значення прапорця. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: НЕ ВИКОНАНО

| Причина | Тип | Що це означає | Тест |
|---|---|---|---|
| `sdk_not_installed` | не виконано | foundry-local-sdk не встановлено, отже Foundry Local тут немає. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | не виконано | Дані каталогу не надано. Передайте обидва файли каталогу або скористайтеся --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | не виконано | Файл каталогу відсутній, не є JSON у кодуванні UTF-8 або має неправильну структуру. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | не виконано | Перевірку в реальному середовищі не запитано. Передайте --live із варіантом у кеші. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | не виконано | Варіанта немає в локальному кеші моделей; ця попередня перевірка нічого не завантажує. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | не виконано | Не вдалося відкрити середовище виконання в реальному режимі. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: попередження

| Попередження | Тип | Що це означає | Тест |
|---|---|---|---|
| `older_family` | попередження | Сімейство phi-3 застаріле; у нових прикладах варто віддавати перевагу новішому сімейству. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | попередження | Перевірку завершено, але закрити SDK не вдалося. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Інші випадки та їхні тести

| Випадок | Тест |
|---|---|
| Обґрунтований допустимий кортеж із пізнішими датами обох етапів приймається | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Етап, що припадає на граничну дату, відхиляється | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Нижня межа, що на один день пізніша за граничну дату, приймається | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Зразок відхиляється, якщо будь-який етап припадає на цей період | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Гранична дата обмежується кінцем місяця | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` версія 2025-12-11, підтримку якої припиняють 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` версія 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Застарілий статус, указаний лише у виносці | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Кожен тестовий випадок відхилення активує власне правило | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Зразок відхиляється, якщо засіб оцінювання вже застарів | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Експорт без автентифікації: НЕ ВИКОНАНО | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Для кожного результату життєвого циклу повідомляється про нуль мережевих викликів | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Урок у форматі чату приймається лише після успішної перевірки | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Урок з агентом приймається лише після успішного обміну даними з інструментом | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| На комп’ютері без Foundry Local перевірка має статус НЕ ВИКОНАНО, і нічого не відкривається | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Під час запуску в реальному режимі варіант, відсутній у кеші, не завантажується | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Тестові дані

Усі тестові дані — це офлайнові файли JSON із `description`. Жоден із них не містить даних орендаря,
підписки, назви розгортання, ключа чи кінцевої точки.

| Тестовий файл | Вміст |
|---|---|
| `lifecycle/records.json` | Записи життєвого циклу. Дані `gpt-5.2`, `gpt-4o-mini` і `mistral-document-ai-2512` записів містять значення, зчитані зі списку моделей регіону та графіка припинення підтримки станом на 2026-12-11 (цей `gpt-5.2` строк припинення підтримки є нижньою межею). Кожен `example-*` запис є СИНТЕТИЧНИМ. |
| `lifecycle/records_unauthenticated.json` | Спроба експорту без входу в систему. |
| `lifecycle/inventory_eligible.json` | СИНТЕТИЧНІ зразки, які приймаються станом на 2026-12-11. |
| `lifecycle/inventory_regression.json` | Три регресійні зразки; усі відхиляються станом на 2026-12-11. |
| `lifecycle/inventory_rejections.json` | СИНТЕТИЧНІ зразки, кожен із яких активує одне правило. |
| `lifecycle/inventory_empty.json` | Зразків немає: НЕ ВИКОНАНО. |
| `foundry_local/aliases.json` | Структура `foundry model list -o json`: дев’ять записів, скопійованих із реального експорту, і три СИНТЕТИЧНІ `example-*` записи для правил щодо джерела, ліцензії та розміру. |
| `foundry_local/variants.json` | Структура `foundry model list --variants -o json`, із таким самим поділом на реальні та СИНТЕТИЧНІ дані. |
| `foundry_local/environments.json` | Названі комбінації Python і SDK, зокрема Python 3.15 та SDK версій 2.5.0 і 1.2.4. Це описи, а не справжні інтерпретатори. |
| `foundry_local/probe_results.json` | Результати перевірок, використані як тестові заглушки. Два невдалі результати зафіксовано для SDK 2.5.0; успішний результат і випадок, коли варіанта немає в кеші, змодельовано. |

Шляхи в переліках — це заповнювачі, а не файли в цьому репозиторії.
Дати в реальних записах зчитано 2026-12-11, і з часом вони застаріють: оновіть
їх за джерелами, перш ніж покладатися на них під час ухвалення нового рішення.

## Що не було перевірено

- Перевірку Foundry Local у реальному режимі не запускали зі справжнім SDK. Тести
  перевіряють її лише за допомогою підробленого SDK (`tests/_fake_sdk.py`).
- Не перевірено, чи ініціалізація SDK або виведення його каталогу спричиняє
  мережеві запити. Вважайте, що `--live` може використовувати мережу.
- Відповідність каталогу SDK `Public` джерелу не перевірено. В одному
  зафіксованому запуску SDK показав 52 псевдоніми, тоді як CLI — 53, без
  `deepseek-r1-1.5b`. У каталозі, отриманому в реальному режимі, цей псевдонім має значення `alias_missing` а в
  експорті CLI — `no_cpu_variant`. Обидва варіанти відхиляються.
- Формати виводу `az cognitiveservices model list` і команди, яка
  виводить перелік розгортань, не перевірено.
- Зафіксовані помилки стосуються SDK 2.5.0, а не закріпленої версії 2.4.1. Перевірку
  `lookup_course_topic` не запускали на версії 2.4.1.
- Передбачається один варіант CPU для кожного псевдоніма: перший у списку.
- Дату й час без часового зсуву трактують як UTC.
- Захисні тести — це сигнальні перевірки, а не докази. Вони перевіряють імпорти та назви й
  не можуть підтвердити, що жоден шлях виконання коду не звертається до мережі.
- Тести запускали лише у Windows на Python версій від 3.10 до 3.15.2. Випадок Python 3.15
  для попередньої перевірки Foundry Local перевірено в описаному середовищі,
  а не зі SDK у справжньому інтерпретаторі 3.15, оскільки закріплений SDK не
  підтримує версію 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->