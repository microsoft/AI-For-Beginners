# Предварителни проверки на моделите

Две кратки проверки, които помагат на сътрудника да покаже с датирани доказателства, че
модел може да се използва в урок. Изпълнете едната, преди пример, който зависи от модел,
да бъде слят или публикуван, и приложете резултата към заявката за изтегляне.

| Инструмент | На какъв въпрос отговаря | Файл |
|---|---|---|
| Предварителна проверка на жизнения цикъл | Предоставя ли се още този облачен модел на точната тази версия, в този регион и тип внедряване, шест календарни месеца след датата на прегледа? | `lifecycle_preflight.py` |
| Предварителна проверка на Foundry Local | Може ли този псевдоним на Foundry Local да се използва в урок на машина с фиксирания SDK? | `foundry_local_preflight.py` |

И двата инструмента използват само стандартната библиотека на Python. Всеки представлява набор от обикновени
функции, които приемат референтна дата и данни и връщат решение с
причини, както и тънък интерфейс за командния ред. Предварителната проверка на жизнения цикъл чете два JSON файла,
които сте ѝ предоставили, и не осъществява мрежови повиквания. Предварителната проверка на Foundry Local чете
записани каталожни файлове; само незадължителната `--live` проверка използва инсталирания SDK.
Нито един от инструментите не изтегля модел или не стартира услугата Foundry Local.

| Код за изход | Решение | Значение |
|---|---|---|
| 0 | ACCEPTED | Всеки елемент премина всички правила. |
| 1 | REJECTED | Поне едно правило отхвърли елемент. |
| 2 | NOT EXECUTED | Нищо не е доказано: няма данни, инструменти или влизане в профила. Това не е нито неуспех, нито одобрение. Команден ред, който не може да бъде анализиран, също завършва с код 2. |

Всеки инструмент извежда резултата си във формат JSON на stdout и кратко резюме на stderr. В
PowerShell прочетете кода за изход от `$LASTEXITCODE`. `--output PATH` също записва
JSON във файл с UTF-8 кодиране.

Приетият резултат е датиран запис, а не гаранция. Доставчиците могат да променят
график, включително да прекратят услуга по спешност. Изпълнявайте предварителната проверка отново
преди сливане и преди публикуване, след това всеки месец, както и незабавно
след известие за жизнения цикъл. Умишлено няма списък с „безопасни“ модели:
доказателство е самото решение. Предварителните проверки не проверяват разрешения, квоти,
връзки или поддръжка на инструменти от облачно внедряване.

## Изпълнение на тестовете

От корена на хранилището:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

За тестовете не са нужни мрежа, абонамент за Azure или Foundry Local. Те използват
файловете в `fixtures/` и тестови заместители и се провалят, ако предварителната проверка отвори
мрежова връзка. Преминават с Python 3.10, 3.11, 3.12, 3.13, 3.14 и 3.15.2
(изпълняват се само в Windows, на 2026-12-12). Някои тестове създават временни `scratch-*`
папки до файловете на тестовете и ги изтриват; изтрийте тези, които са останали след
прекъснато изпълнение.

## Предварителна проверка на жизнения цикъл

### Какво решава тя

За всеки публикуван пример предварителната проверка взема кортежа от модел, точна версия,
местоположение, тип внедряване и политика за надстройване и го съпоставя със запис за жизнения цикъл.
Скритите зависимости (оценяващ модул, модел на инструмент, дефиниция на агент или
маршрутизатор) подлежат на същите правила, а зависимост, която не премине проверката, води до отхвърляне на примера. Име на
внедряване или променлива на средата не идентифицира модел: запишете
до какво води то.

Крайният срок е референтната дата плюс шест календарни месеца, ограничена до края
на месеца: 2026-12-11 дава 2027-06-11, а 2026-08-31 — 2027-02-28. Пример
се приема само ако датите на остаряване и извеждане от употреба са
строго след крайния срок. Етап на самия краен срок води до отхвърляне. След
извеждането от употреба заявките към модела връщат `410 Gone`.

Инструментът отказва при съмнение. Има два вида отхвърляне:

| Вид | Кога | Какво може да направи сътрудникът |
|---|---|---|
| изключен | Доказателствата сочат, че моделът не е подходящ: предварителен преглед, наследен модел, остаряващ, остарял или изведен от употреба етап, етап в рамките на периода, политика за надстройване или внедряване, което може да премине към друга версия. | Изберете друг модел. |
| непотвърден | Доказателствата липсват, остарели са, противоречиви са или се отнасят за друг регион, тип внедряване или версия; или дата е само долна граница, която не е след крайния срок. | Коригирайте доказателствата или предложете само локалното упражнение. |

### Долни граници и етапи

Записът може да означи дата като долна граница, тоест „не по-рано от“. Долна
граница след крайния срок преминава проверката; ако е на или преди него, резултатът е непотвърден, защото
не е известно дали действителната дата е по-късна. Долните граници са разрешени само когато
в записа е посочено, че `cloud` е `public` и `fine_tuned` е `false`. Дали
издателят спазва извънреден жизнен цикъл решава рецензентът, а не
инструментът.

Не извеждайте долна граница само чрез изчисления по политика. Публикуваната дата за
извеждане от употреба на `gpt-5.2` версията `2025-12-11` е 2027-06-08, три дни преди
датата на версията плюс 18 месеца (2027-06-11), затова дата, изчислена според
политиката, може да е по-късна от действителната. Записвайте долна граница само когато
документ я гарантира и посочете този документ в доказателствата.

Само `GenerallyAvailable` (или `GA`) преминават проверката. Models API може също да отчита
`Stable`, което предварителната проверка третира като непотвърдено: потвърдете етапа в графика за
извеждане от употреба и запишете `GenerallyAvailable` заедно с доказателствата.

### Входни данни

Два JSON файла. Примерните данни в `fixtures/lifecycle/` показват всяко поле.

Инвентарът е обект със `samples` списък (допустим е и обикновен списък), по един
елемент за всеки публикуван пример:

| Поле | Значение |
|---|---|
| `sample_path` | Файлът на бележника, скрипта или урока, в който се използва моделът. |
| `publisher` | Незадължително. Издателят на модела. |
| `model` | Името на модела, както го публикува доставчикът. |
| `version` | Точната прегледана версия. `latest`, `default`, `auto` и празна стойност водят до отхвърляне. |
| `location` | Регионът на Azure, в който е внедряването. |
| `deployment_type` | SKU на внедряването, например `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` също се приема). Политика, която може да премести внедряването към друга версия, води до отхвърляне. |
| `resolved_version` | Незадължително. Версията, която внедряването обслужва в момента. Стойност, различна от `version` , води до отхвърляне като преместен псевдоним. |
| `dependencies` | Незадължително. Скритите зависимости, всяка със `role` и същите полета на кортежа, например модел на оценяващ модул. |

Данните за жизнения цикъл са обект със `records` списък (допустим е и обикновен списък)
и `authenticated`:

| Поле | Значение |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Кортежът, който описва записът. Запис за друг регион или тип внедряване не е доказателство за този. |
| `cloud`, `fine_tuned` | И двете са необходими, за да се разреши долна граница: `public` и `false`. |
| `stage` | `GenerallyAvailable` или `GA` преминава проверката. `Preview` и `Legacy` се изключват, както и `Deprecating`, `Deprecated` и `Retired`. |
| `deprecation_date`, `retirement_date` | Дата, например `2027-06-08` или дата и час. Липсваща или невалидна стойност се счита за непотвърдена. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` когато датата е само долна граница. |
| `deprecation_evidence`, `retirement_evidence` | Текст, в който е посочен източникът на всяка дата. Задължително. |
| `sources` | Поне един източник: връзка към документация или изпълнената команда. |
| `checked_utc` | Датата UTC, на която са прочетени данните. Проверка, по-стара от един календарен месец спрямо референтната дата, се счита за остаряла. |
| `authenticated` | Декларира се самостоятелно: предварителната проверка не може да го провери. `false` означава, че данните са експортирани без влизане в профила; това не е доказателство и изпълнението е NOT EXECUTED. |

### Изпълнение

Подайте `--reference-date` за да резултатът е един и същ всеки ден; пропуснете го
за да използвате днешната дата UTC.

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

Регресионният инвентар съдържа `gpt-5.2` версия `2025-12-11`, `gpt-4o-mini`
версия `2024-07-18` и модел на Mistral, чието остаряване е посочено само в бележка под линия към
графика. И трите се отхвърлят на тази дата:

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

Данните, експортирани без влизане в профила, не са доказателство. Изпълнението е NOT
EXECUTED и не осъществява мрежови повиквания:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

За да прегледате собствените си примери, насочете същата команда към собствените си файлове:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Празен инвентар, липсващ или нечетим файл и файл за жизнения цикъл без
записи също водят до NOT EXECUTED, защото нищо не е проверено.

### Прочитане на резултата

За всеки пример се създава един запис за преглед в JSON `review_records` списък. Поставете
записа в заявката за изтегляне.

| Поле в записа за преглед | Ключ в JSON |
|---|---|
| Път до примера | `sample_path` |
| Модел и версия | `model`, `version` и `resolved_version` |
| Местоположение | `location` и `deployment_type` |
| Етап | `stage` |
| Доказателства за двата етапа | `deprecation.evidence` и `retirement.evidence`, всеки със свой `date` и `basis` (`exact` или `lower_bound`) |
| Източници | `sources` |
| Дата на проверката UTC | `checked_utc` |
| Рецензент | `reviewer` |
| Краен срок | `cutoff` |
| Решение | `decision`, `rejection_kind` и `reasons` |
| Следващ преглед | `next_review`: един месец след референтната дата или по-рано, ако етапът наближава влизане в периода. Само приет пример има такъв. |

Ключът от най-горно ниво `network_calls` винаги е `0`. Това е константа, а не
измерване: защитните тестове проверяват, че нито един от инструментите не импортира мрежов модул
и че изпълнението не отваря сокет.

### Събиране на данните в режим само за четене

Използвайте източници само за четене и посочете ги в `sources`:

- Графикът за извеждане на моделите от употреба и политиката за извеждане от употреба в Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  и
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Регионалният списък на моделите (Models - List, API 2024-10-01), който отчита
  `lifecycleStatus` и `deprecation.inference`, датата на извеждане от употреба:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Заявката на Azure CLI `az cognitiveservices model list --location <region>`
  чете метаданните на моделите в региона. Форматът на изхода не е проверен за този
  инструмент, затова копирайте стойностите ръчно в JSON и посочете командата като
  източник.

Според справочника за разрешения в Learn, изброяването на модели изисква
`Microsoft.CognitiveServices/locations/models/read` а изброяването на внедрявания
изисква `Microsoft.CognitiveServices/accounts/deployments/read`. Вградената роля
Reader има `*/read` на равнището на плоскостта за управление, което покрива и двете. Това е посочено
в документацията; не е проверявано спрямо абонамент.

Никога не поставяйте в тези файлове ключове, токени, идентификатори на клиент или абонамент, нито крайни точки.
Тестовете сканират файловете в тази папка за GUID, пътища до ресурси на Azure и
имена на хостове на крайни точки, токени bearer, низове, подобни на ключове, и пътища до потребителски профили,
но не могат да сканират вашите собствени файлове.

### Проверка на споделено внедряване (преподаватели)

Споделено внедряване е внедряване, до което класът достига чрез връзка към проект или
шлюз. Тези стъпки четат само метаданни:

1. Прочетете името, версията и издателя на модела за внедряване (`properties.model`),
   неговия SKU (`sku.name`) и опцията му за надстройване (`properties.versionUpgradeOption`).
   Справката Deployments - List (API 2024-10-01) ги описва:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Командата на Azure CLI за изброяване на внедряванията не е проверена тук.
2. Запишете един запис в инвентара. `deployment_type` е името на SKU. Въведете
   версията, която сте прегледали, в `version` а версията, която внедряването обслужва в момента,
   в `resolved_version`; несъответствието се отхвърля. Правилата за надстройване трябва да бъдат
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` и
   `OnceCurrentVersionExpired` може да премести внедряването към друга версия, а
   внедряване без изрично зададена версия получава стойност по подразбиране, която може да се промени.
3. Изброете скритите зависимости (оценяващи, модели за инструменти, дефиниции на агенти,
   маршрутизатори) като `dependencies`.
4. Когато пред модела има връзка към проект или шлюз, проверете
   и двата края и действителната версия на задния компонент. Работещата връзка не означава, че моделът е
   одобрен.
5. Изпълнете предварителната проверка отново след всяка промяна на версията, региона или SKU, след
   известие от доставчика и ежемесечно.

## Предварителна проверка на Foundry Local

### Какво проверява

Проверките се изпълняват в този ред. Python и SDK идват от средата,
проверките на каталога — от два запазени каталожни файла, а пробата — от изпълнение на живо:

1. Python е от 3.11 до 3.14 — диапазонът на фиксираната версия на SDK.
2. Инсталираният `foundry-local-sdk` е точно фиксираната версия.
3. Псевдонимът е в каталога. Не се замества с друг модел.
4. Псевдонимът и неговият CPU вариант идват от източника `Public` с лиценз
   `apache-2.0` или `MIT` и CPU вариантът посочва размер за изтегляне.
   Размерът се показва, за да може обучаемият да го види преди изтегляне.
5. За урок с агент флагът за извикване на инструменти в каталога трябва да е true. Флаг със стойност false
   и липсващ флаг в данните на каталога означават, че моделът не отговаря на условията.
6. Пробата преминава успешно. Допускането на модел се определя от това, което той прави, а не от флаг: модел
   може да отчита флага като true и въпреки това да не премине двустранната комуникация с инструмента. За урок с чат
   е необходим кратък отговор, а за урок с агент — двустранна комуникация с инструмент.

Без `--live` няма проба, затова най-добрият възможен резултат е NOT EXECUTED
(`probe_not_run`, или `sdk_not_installed` когато SDK липсва). Само успешно преминала
проба получава ACCEPTED. Отхвърлянето винаги има предимство пред причина за NOT EXECUTED и двете
се изброяват.

Липсващ псевдоним се отхвърля тук. В урока разрешете псевдонима в кода по време на
изпълнение и пропуснете го с ясно съобщение; никога не го заменяйте с друг модел.

### Запазване на каталога

Инструментът чете каталога от два файла, запазени от CLI на Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

При първото изпълнение това CLI стартира услугата Foundry Local и може да изтегли
доставчици за изпълнение. Предварителната проверка никога не изпълнява CLI. Windows PowerShell 5.1
записва в UTF-16, когато изходът се пренасочва с `>`; инструментът чете само UTF-8 и съобщава за грешка
`catalog_unreadable` вместо да гадае.

### Изпълнение

Урок с агент за псевдоним, чийто флаг в каталога е false:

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

Проверената дата е днешната дата по UTC. На тази машина няма Foundry Local, затова
отхвърлянето е посочено до причината NOT EXECUTED. Псевдоним, който преминава
всички проверки на каталога на машина без Foundry Local, получава NOT EXECUTED, което
никога не е грешка и никога не води до изтегляне:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python и SDK

| Python | Инсталиран SDK | Резултат |
|---|---|---|
| от 3.11 до 3.14 | `foundry-local-sdk` 2.4.1 | Продължете с проверките на каталога. |
| от 3.11 до 3.14 | Всяка друга версия | REJECTED, `sdk_outside_pin`. |
| от 3.11 до 3.14 | Няма | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 или по-нова, или под 3.11 | Каквото и да е | REJECTED, `python_version_unsupported`. |

Фиксирайте версията на SDK в изискванията на урока по следния начин:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Колелата 2.4.1 и 2.5.0 декларират `Requires-Python: <3.15,>=3.11`. Без маркера
pip на Python 3.15 тихомълком разрешава старата линия 1.2.x (установено е, че
се използва) вместо това да се получи грешка. С маркера pip извежда ясна грешка. Никога не изпълнявайте
`pip install foundry-local`: това име е несвързана заглушка на трета страна.
Инсталирайте от одобрения източник на пакети на вашата организация. Предварителната проверка е
по-строга от правилото на pip за `==`: предварителна, последваща или локална версия, като например
`2.4.1+cpu` се `sdk_outside_pin`.

Тестовете за бърза проверка, записани при избора на фиксираната версия, показаха, че официалният поток на инструмента за времето
отговаря правилно с `qwen2.5-0.5b` при SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
и 2.4.1, а SDK 2.5.0 отказва да го изпълни. Изпълнете пробата на живо, преди да промените
фиксираната версия.

### Проба на живо

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

С `--live` и без каталожни файлове, списъците с псевдоними и варианти идват от
инсталирания SDK. Ако има и двата каталожни файла, каталогът се предоставя от файловете, а SDK
се използва само за пробата. `--cache-dir` насочва SDK към кеш на моделите.

- Вариантът трябва вече да е в локалния кеш. Некеширан вариант се
  пропуска (със статус NOT EXECUTED `probe_skipped`) и никога не се изтегля.
- Урокът с чат преминава с отговор от 1 до 40 думи.
- Урокът с агент преминава двустранната проверка с инструмент само за четене,
  `lookup_course_topic`: моделът трябва да извика инструмента, да използва правилното име и
  валидни аргументи, справката трябва да намери темата, а окончателният отговор трябва да
  използва резултата.
- Текстът на грешката от пробата се съкращава до 500 знака. Той може да съдържа локални пътища, затова
  прегледайте го, преди да го споделите.
- Предварителната проверка никога не извиква функциите на SDK, които изтеглят модел или
  доставчици за изпълнение, регистрират модел или стартират уеб услуга. Тестът е неуспешен, ако
  в кода се появи някое от тези имена.
- Пътят за изпълнение на живо не е тестван с реален SDK. Вижте края на този файл.

### Жизнен цикъл на локалните модели

Не беше намерена политика за жизнения цикъл или извеждане от употреба на Foundry Local. Запишете „няма намерено известие
“ с датата и проверените източници в заявката за сливане, а
проверете отново преди публикуване и ежемесечно. Предварителната проверка не може да направи това
вместо вас. Тя може само да установи, че даден псевдоним е отпаднал от каталога (`alias_missing`).

Псевдоним `phi-3` добавя предупреждението `older_family`: предпочитайте по-нова фамилия в новите
примерни материали. Това е предпочитание за актуалност, а не известие за извеждане от употреба, и предупреждението
никога не променя решението.

## Правила и тестове

Всяко правило, причина за NOT EXECUTED и предупреждение има тест с име `test_` плюс неговия
код. Защитният тест в `tests/test_guards.py` се проваля, когато тези таблици и
кодът не съвпадат.

### Правила за жизнения цикъл

| Правило | Вид | Значение | Тест |
|---|---|---|---|
| `inventory_incomplete` | непотвърдено | Липсва пътят в примерния материал, моделът, местоположението или типът на внедряване. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | непотвърдено | Версията е празна, latest, default или auto, а не точно прегледаната версия. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | изключено | Разрешената версия на внедряването се различава от прегледаната. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | изключено | Правилата за надстройване могат да преместят внедряването към друга версия. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | непотвърдено | Не са записани правила за надстройване. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | непотвърдено | Няма запис за жизнения цикъл на модела и версията. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | непотвърдено | Записите се отнасят за друго местоположение, затова за това местоположение няма доказателства. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | непотвърдено | Записите се отнасят за друг тип внедряване, затова за това внедряване няма доказателства. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | непотвърдено | Два записа за една и съща комбинация не са съгласни относно етапа или датите. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | изключено | Етапът е предварителен. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | изключено | Етапът е наследен. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | изключено | Етапът е в процес на извеждане от употреба, извеждане от употреба или вече е изведен от употреба. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | непотвърдено | Етапът не е общодостъпен и не е сред познатите на предварителната проверка (например Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | непотвърдено | Липсва датата на извеждане от употреба или тя не е валидна дата. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | непотвърдено | Липсва датата на прекратяване или тя не е валидна дата. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | изключено | Извеждането от употреба е на или преди крайната дата (непотвърдено, когато датата е долна граница). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | изключено | Прекратяването е на или преди крайната дата (непотвърдено, когато датата е долна граница). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | непотвърдено | Долна граница е валидна само за публичния облак и модел, който не е фино настроен. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | непотвърдено | За етап липсва доказателствен текст, посочващ откъде идва датата му. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | непотвърдено | В записа не са посочени източници. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | непотвърдено | Липсва датата на проверка по UTC, тя не е валидна дата или е по-късна от референтната дата. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | непотвърдено | Проверката е извършена преди повече от един календарен месец спрямо референтната дата. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | изключено или непотвърдено, когато зависимостта е | Скрита зависимост (оценяващ, модел за инструмент, дефиниция на агент, маршрутизатор) не е преминала същите правила. | `LifecycleRuleTests.test_ineligible_dependency` |

### Жизнен цикъл: NOT EXECUTED

| Причина | Вид | Значение | Тест |
|---|---|---|---|
| `no_inventory` | не е изпълнено | В инвентара няма изброен примерен материал, затова нищо не е проверено. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | не е изпълнено | Няма записи за жизнения цикъл, затова нищо не може да бъде потвърдено. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | не е изпълнено | Данните за жизнения цикъл са експортирани без влизане в системата; те не са доказателство. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | не е изпълнено | Липсва файл с данни, той не е във формат UTF-8 JSON или има неправилна структура. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Правила за Foundry Local

| Правило | Вид | Значение | Тест |
|---|---|---|---|
| `python_version_unsupported` | отхвърлено | Версията на Python е извън диапазона от 3.11 до 3.14 на фиксираната версия на SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | отхвърлено | Инсталираният foundry-local-sdk не е точно фиксираната версия. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | отхвърлено | Псевдонимът не е в каталога. Не се замества с друг модел. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | отхвърлено | Записът на псевдонима или неговият CPU вариант не идва от източника Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | отхвърлено | Лицензът липсва или не е apache-2.0 или MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | отхвърлено | Псевдонимът няма CPU вариант. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | отхвърлено | В CPU варианта не е посочен размер за изтегляне. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | отхвърлено | За урок за агент са необходими извиквания на инструменти, а флагът в каталога е false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | отхвърлено | За урок за агент са необходими извиквания на инструменти, а в каталога няма флаг. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | отхвърлено | Пробата беше изпълнена и моделът не я премина, независимо какво показва флагът. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: НЕ Е ИЗПЪЛНЕНО

| Причина | Тип | Какво означава | Тест |
|---|---|---|---|
| `sdk_not_installed` | не е изпълнено | foundry-local-sdk не е инсталиран, затова Foundry Local не е наличен тук. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | не е изпълнено | Не са предоставени данни за каталога. Подайте и двата файла на каталога или използвайте --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | не е изпълнено | Липсва файл на каталога, той не е UTF-8 JSON или е с неправилна структура. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | не е изпълнено | Не е заявена активна проба. Подайте --live с кеширания вариант. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | не е изпълнено | Вариантът не е в локалния кеш на моделите; тази предварителна проверка не изтегля нищо. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | не е изпълнено | Активната среда за изпълнение не можа да бъде отворена. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: предупреждения

| Предупреждение | Тип | Какво означава | Тест |
|---|---|---|---|
| `older_family` | предупреждение | Семейството phi-3 е по-старо; за нови примери е за предпочитане по-ново семейство. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | предупреждение | Пробата приключи, но затварянето на SDK не бе успешно. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Други случаи и тестовете им

| Случай | Тест |
|---|---|
| Приема се доказан допустим кортеж, при който и двата етапа са по-късно | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Етап на датата на крайния срок се отхвърля | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Приема се долна граница един ден след крайния срок | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Пробата се отхвърля, ако който и да е етап е в рамките на периода | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Крайният срок се ограничава до края на месеца | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` версия от 2025-12-11, извеждане от употреба на 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` версия от 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Остаряване, посочено само в бележка под линия | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Всеки тестов набор за отхвърляне задейства собственото си правило | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Проба се отхвърля, ако оценяващият елемент вече е остарял | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Експорт без удостоверяване НЕ Е ИЗПЪЛНЕНО | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Всеки резултат от жизнения цикъл отчита нула мрежови повиквания | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Урок за чат се приема само след успешно премината проба | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Урок за агент се приема само след успешно изпълнен двупосочен обмен с инструмент | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Ако на машината няма Foundry Local, НЕ Е ИЗПЪЛНЕНО и нищо не се отваря | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Активното изпълнение не засяга некеширан вариант | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Тестови набори

Всички тестови набори са офлайн JSON с `description`. Никой от тях не съдържа клиент,
абонамент, име на внедряване, ключ или крайна точка.

| Тестов набор | Съдържание |
|---|---|
| `lifecycle/records.json` | Записи за жизнения цикъл. Записите `gpt-5.2`, `gpt-4o-mini` и `mistral-document-ai-2512` съдържат стойности, прочетени от регионалния списък с модели и графика за извеждане от употреба на 2026-12-11 (а `gpt-5.2` извеждането от употреба е долна граница). Всеки `example-*` запис е СИНТЕТИЧЕН. |
| `lifecycle/records_unauthenticated.json` | Експорт, направен без влизане в профила. |
| `lifecycle/inventory_eligible.json` | СИНТЕТИЧНИ проби, които се приемат на 2026-12-11. |
| `lifecycle/inventory_regression.json` | Трите регресионни проби, всички отхвърлени на 2026-12-11. |
| `lifecycle/inventory_rejections.json` | СИНТЕТИЧНИ проби, всяка от които задейства по едно правило. |
| `lifecycle/inventory_empty.json` | Няма проби: НЕ Е ИЗПЪЛНЕНО. |
| `foundry_local/aliases.json` | Структурата на `foundry model list -o json`: девет записа, копирани от реален експорт, и три СИНТЕТИЧНИ `example-*` записа за правилата за източник, лиценз и размер. |
| `foundry_local/variants.json` | Структурата на `foundry model list --variants -o json`, със същото съотношение между реални и СИНТЕТИЧНИ записи. |
| `foundry_local/environments.json` | Описани комбинации от Python и SDK, включително Python 3.15 и SDK 2.5.0 и 1.2.4. Това са описания, а не реални интерпретатори. |
| `foundry_local/probe_results.json` | Резултати от проби, използвани като заместители в тестовете. Двата неуспешни резултата са отчетени от SDK 2.5.0; формите за успешен резултат и липса в кеша са конструирани. |

Пътищата в списъците са заместители, а не файлове в това хранилище.
Датите в реалните записи бяха прочетени на 2026-12-11 и ще остареят: обновете
ги от източниците, преди да разчитате на тях за ново решение.

## Какво не беше проверено

- Активната проба с Foundry Local не е изпълнявана с реален SDK. Тестовете
  проверяват я само чрез фалшив SDK (`tests/_fake_sdk.py`).
- Не е проверено дали инициализирането на SDK или извеждането на каталога му прави
  мрежови заявки. Приемайте, че `--live` може да използва мрежата.
- Не е проверено как каталогът на SDK съответства на източника `Public` . В един
  отчетен запуск SDK изведе 52 псевдонима, докато CLI изведе 53, без
  `deepseek-r1-1.5b`. Активният каталог отчита този псевдоним като `alias_missing` а експортът от
  CLI — като `no_cpu_variant`. И двата се отхвърлят.
- Формите на изхода на `az cognitiveservices model list` и на команда, която
  извежда списък с внедрявания, не са проверени.
- Отчетените неуспешни резултати са от SDK 2.5.0, а не от закрепената версия 2.4.1. Пробата
  `lookup_course_topic` не е изпълнявана с версия 2.4.1.
- Предполага се по един CPU вариант за всеки псевдоним: първият в списъка.
- Дата и час без отместване се тълкуват като UTC.
- Проверките-предпазители са предупредителни сигнали, а не доказателства. Те проверяват импортирания и имена и
  не могат да покажат, че никой път в кода не достига до мрежата.
- Тестовете са изпълнени само на Windows, с Python от 3.10 до 3.15.2. Случаят с Python 3.15
  при предварителната проверка на Foundry Local е проверен в описана среда,
  а не със SDK на реален интерпретатор 3.15, тъй като закрепеният SDK не
  поддържа 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->