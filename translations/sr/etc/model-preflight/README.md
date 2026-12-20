# Провере модела пре објављивања

Две кратке провере које помажу сараднику да приложи датован доказ да
модел може да се користи у лекцији. Покрените једну пре него што се узорак који зависи од модела
споји или објави, а њен излаз сачувајте уз захтев за спајање.

| Алатка | На које питање одговара | Датотека |
|---|---|---|
| Провера животног циклуса | Да ли се овај модел у облаку, са тачно овом верзијом, регионом и типом примене, и даље опслужује шест календарских месеци након датума прегледа? | `lifecycle_preflight.py` |
| Провера Foundry Local | Да ли се овај псеудоним за Foundry Local може користити у лекцији на рачунару са фиксираном верзијом SDK-а? | `foundry_local_preflight.py` |

Обе алатке користе само стандардну библиотеку за Python. Свака је скуп обичних
функција које примају референтни датум и податке и враћају одлуку са
разлозима, као и танак интерфејс командне линије. Провера животног циклуса чита две JSON датотеке
које јој проследите и не позива мрежу. Провера Foundry Local чита
сачуване датотеке каталога; само опционална `--live` провера користи инсталирани SDK.
Ниједна алатка не преузима модел нити покреће услугу Foundry Local.

| Излазни код | Одлука | Значење |
|---|---|---|
| 0 | ПРИХВАЋЕНО | Свака ставка је прошла сва правила. |
| 1 | ОДБИЈЕНО | Најмање једно правило је одбило ставку. |
| 2 | НИЈЕ ИЗВРШЕНО | Ништа није доказано: није било података, алатки или пријаве. Ово није ни неуспех ни одобрење. Командна линија која не може да се рашчлани такође враћа излазни код 2. |

Свака алатка исписује свој JSON резултат на стандардни излаз, а кратак резиме на стандардну грешку. У
PowerShell-у прочитајте излазни код из `$LASTEXITCODE`. `--output PATH` такође уписује
JSON у UTF-8 датотеку.

Прихваћени резултат је датовани запис, а не гаранција. Добављачи могу да промене
распоред, укључујући хитно повлачење. Поново покрените проверу пре спајања
и пре објављивања, затим сваког месеца, а одмах након обавештења о животном циклусу.
Намерно не постоји списак „безбедних“ модела: доказ је сама одлука. Провере не утврђују
дозволе, квоту, везе
нити подршку алатки за примену у облаку.

## Покретање тестова

Из корена спремишта:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Тестовима нису потребни мрежа, Azure претплата ни Foundry Local. Користе
датотеке у `fixtures/` и двојнике за тестирање, а падају ако провера отвори
мрежну везу. Пролазе на Python верзијама 3.10, 3.11, 3.12, 3.13, 3.14 и 3.15.2
(покренуто само на Windows-у, 2026-12-12). Неки тестови праве привремене `scratch-*`
директоријуме поред тест датотека и бришу их; избришите све који остану после
прекинутог покретања.

## Провера животног циклуса

### Шта одлучује

За сваки објављени узорак, провера узима уређену петорку: модел, тачну верзију,
локацију, тип примене и смернице за надоградњу, па је проверава према запису о животном циклусу.
Скривене зависности (оцењивач, модел алатке, дефиниција агента или
рутер) подлежу истим правилима, а зависност која не прође провере доводи до одбијања узорка. Назив
примене или променљива окружења није идентитет модела: забележите на шта се разрешава.
Запишите га.

Гранични датум је референтни датум плус шест календарских месеци, ограничен на крај
месеца: 2026-12-11 даје 2027-06-11, а 2026-08-31 даје 2027-02-28. Узорак
се прихвата само ако су и застаревање и повлачење
строго после граничног датума. Прекретница на сам гранични датум доводи до одбијања. Након
повлачења, захтеви упућени моделу враћају `410 Gone`.

Алатка одбија да поступи ако није сигурна. Постоје две врсте одбијања:

| Врста | Када | Шта сарадник може да уради |
|---|---|---|
| искључено | Доказ показује да модел није одговарајући: фаза прегледа, застарели модел, фаза застаревања, застарео или повучен модел, прекретница унутар периода, или смернице за надоградњу или примена која може да пређе на другу верзију. | Изаберите други модел. |
| непроверено | Доказ недостаје, застарео је, противречан је, односи се на други регион, тип примене или верзију, или је датум само доња граница која није после граничног датума. | Исправите доказ или понудите само локалну вежбу. |

### Доње границе и фазе

Запис може да означи датум као доњу границу, што значи „не пре“. Доња
граница која је после граничног датума пролази; она која пада на тај датум или пре њега остаје непроверена, јер
није познато да ли је стварни датум каснији. Доње границе су дозвољене само ако
запис наводи `cloud` као `public` а `fine_tuned` као `false`. Да ли
издавач поступа у складу са изузетним животним циклусом одлучује рецензент, а не
алатка.

Не изводите доњу границу само на основу аритметике смерница. Објављени датум
повлачења за `gpt-5.2` верзију `2025-12-11` је 2027-06-08, три дана пре
датума верзије плус 18 месеци (2027-06-11), па датум израчунат према
смерницама може бити каснији од стварног. Доњу границу забележите само ако је
гарантује неки документ, а тај документ наведите у доказу.

Само `GenerallyAvailable` (или `GA`) пролази. API за моделе може да пријави и
`Stable`, што провера сматра непровереним: потврдите фазу у распореду
повлачења и уз доказ забележите `GenerallyAvailable` .

### Улази

Две JSON датотеке. Примери у `fixtures/lifecycle/` приказују сва поља.

Инвентар је објекат са листом `samples` ставки (прихвата се и обична листа), по један
унос за сваки објављени узорак:

| Поље | Значење |
|---|---|
| `sample_path` | Датотека бележнице, скрипте или лекције која користи модел. |
| `publisher` | Опционално. Издавач модела. |
| `model` | Назив модела који користи његов добављач. |
| `version` | Тачна проверена верзија. `latest`, `default`, `auto` и празна вредност се одбијају. |
| `location` | Azure регион примене. |
| `deployment_type` | SKU примене, на пример `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` такође је прихваћен). Смернице које могу да преместе примену на другу верзију доводе до одбијања. |
| `resolved_version` | Опционално. Верзија коју примена тренутно опслужује. Вредност различита од `version` доводи до одбијања као помереног псеудонима. |
| `dependencies` | Опционално. Скривене зависности, свака са пољем `role` и истим пољима уређене петорке, на пример моделом оцењивача. |

Подаци о животном циклусу су објекат са листом `records` ставки (прихвата се и обична листа)
и `authenticated`:

| Поље | Значење |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Уређена петорка коју запис описује. Запис за други регион или тип примене није доказ за ову. |
| `cloud`, `fine_tuned` | Оба су потребна да би се дозволила доња граница: `public` и `false`. |
| `stage` | `GenerallyAvailable` или `GA` пролази. `Preview` и `Legacy` се искључују, као и `Deprecating`, `Deprecated` и `Retired`. |
| `deprecation_date`, `retirement_date` | Датум попут `2027-06-08` или датум и време. Недостајућа или неисправна вредност остаје непроверена. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` када је датум само доња граница. |
| `deprecation_evidence`, `retirement_evidence` | Текст који наводи порекло сваког датума. Обавезно. |
| `sources` | Најмање један извор: веза до документације или покренута команда. |
| `checked_utc` | UTC датум очитавања података. Провера која је више од једног календарског месеца старија од референтног датума сматра се застарелом. |
| `authenticated` | Самопријављено: провера не може да потврди ово. `false` значи да су подаци извезени без пријављивања; то није доказ, а извршавање има статус НИЈЕ ИЗВРШЕНО. |

### Покретање провере

Проследите `--reference-date` да би излаз био исти сваког дана; изоставите га
да бисте користили данашњи датум у UTC-у.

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

Инвентар за регресионо тестирање садржи `gpt-5.2` верзију `2025-12-11`, `gpt-4o-mini`
верзију `2024-07-18` и Mistral модел чије је застаревање наведено само у фусноти
распореда. Сва три се тог датума одбијају:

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

Подаци извезени без пријављивања нису доказ. Извршавање има статус НИЈЕ
ИЗВРШЕНО и не позива мрежу:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Да бисте прегледали сопствене узорке, усмерите исту команду на сопствене датотеке:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Празан инвентар, недостајућа или нечитљива датотека и датотека животног циклуса без
записа такође имају статус НИЈЕ ИЗВРШЕНО, јер ништа није проверено.

### Читање резултата

Сваки узорак добија један запис о прегледу у JSON `review_records` листи. Налепите
запис у захтев за спајање.

| Поље записа прегледа | JSON кључ |
|---|---|
| Путања до узорка | `sample_path` |
| Модел и верзија | `model`, `version` и `resolved_version` |
| Локација | `location` и `deployment_type` |
| Фаза | `stage` |
| Доказ за обе прекретнице | `deprecation.evidence` и `retirement.evidence`, свака са својим `date` и `basis` (`exact` или `lower_bound`) |
| Извори | `sources` |
| UTC датум провере | `checked_utc` |
| Рецензент | `reviewer` |
| Гранични датум | `cutoff` |
| Одлука | `decision`, `rejection_kind` и `reasons` |
| Следећи преглед | `next_review`: месец дана после референтног датума или раније, ако ће нека прекретница ускоро ући у период. Следећи преглед има само прихваћени узорак. |

Кључ највишег нивоа `network_calls` увек је `0`. То је константа, а не
мерење: заштитни тестови проверавају да ниједна алатка не увози мрежни модул
и да се током извршавања не отвара ниједан сокет.

### Прикупљање података само за читање

Користите изворе доступне само за читање и наведите их у `sources`:

- Распоред повлачења модела и смернице за повлачење на Microsoft Learn-у:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  и
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Регионална листа модела (Models - List, API 2024-10-01), која пријављује
  `lifecycleStatus` и `deprecation.inference`, датум повлачења:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI упит `az cognitiveservices model list --location <region>`
  чита метаподатке регионалних модела. Облик његовог излаза није проверен за ову
  алатку, па ручно копирајте вредности у JSON и наведите команду као
  извор.

Према референци за дозволе на Learn-у, за навођење модела потребна је дозвола
`Microsoft.CognitiveServices/locations/models/read` а за навођење примена
потребна је дозвола `Microsoft.CognitiveServices/accounts/deployments/read`. Уграђена улога
Reader има дозволу `*/read` на контролној равни, па покрива оба случаја. Ово потиче
из документације; није проверено на претплати.

У ове датотеке никада не стављајте кључеве, токене, ID-ове закупца или претплате нити крајње тачке.
Тестови скенирају датотеке у овој фасцикли тражећи GUID-ове, путање Azure ресурса и
називе хостова крајњих тачака, носеће токене, низове налик кључевима и путање до корисничких профила,
али не могу да скенирају ваше сопствене датотеке.

### Провера дељене примене (инструктори)

Дељена примена је она којој разред приступа преко везе пројекта или
гејтвеја. Ови кораци само читају метаподатке:

1. Прочитајте назив модела, верзију и издавача примене (`properties.model`),
   њен SKU (`sku.name`) и опцију надоградње (`properties.versionUpgradeOption`).
   Референца за API захтева Deployments - List (API 2024-10-01) их описује:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Овде није проверена Azure CLI команда за навођење примена.
2. Напишите један унос у инвентар. `deployment_type` је назив SKU-а. Унесите
   верзију коју сте проверили у `version` а верзију коју примена сада користи
   у `resolved_version`; неподударност се одбија. Политика надоградње мора бити
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` и
   `OnceCurrentVersionExpired` може да пребаци примену на другу верзију, а
   примена без изричито наведене верзије добија подразумевану, која може да се промени.
3. Наведите скривене зависности (оцењиваче, моделе алата, дефиниције агената,
   рутери) као `dependencies`.
4. Када се испред модела налази веза са пројектом или мрежни пролаз, проверите
   оба краја и стварну позадинску верзију. То што веза функционише не значи да је модел
   одобрен.
5. Поново покрените претходну проверу после сваке промене верзије, региона или SKU-а, након
   обавештења добављача и једном месечно.

## Почетна провера за Foundry Local

### Шта се проверава

Провере се извршавају овим редоследом. Python и SDK потичу из окружења,
провере каталога из две сачуване датотеке каталога, а проба из покретања уживо:

1. Верзија Python-а је од 3.11 до 3.14, што је опсег закачене верзије SDK-а.
2. Инсталирани `foundry-local-sdk` мора тачно да одговара закаченом издању.
3. Алијас се налази у каталогу. Ниједан други модел се не користи уместо њега.
4. Алијас и његова CPU варијанта потичу из извора `Public` са лиценцом
   `apache-2.0` или `MIT` , а за CPU варијанту наведена је величина преузимања. Та
   величина се приказује како би полазник могао да је види пре преузимања.
5. За лекцију о агентима потребно је да ознака позивања алата у каталогу буде тачна. Нетачна ознака
   и непостојање ознаке у каталогу значе да модел не испуњава услове.
6. Проба је успешна. Прихватљивост модела се одређује на основу његовог понашања, а не ознаке: модел
   може да пријави да је ознака тачна, а да ипак не успе у повратном позиву алата. За лекцију о ћаскању
   потребан је кратак одговор, а за лекцију о агентима повратни позив алата.

Без `--live` нема пробе, па је најбољи могући резултат НИЈЕ ИЗВРШЕНО
(`probe_not_run`, или `sdk_not_installed` ако SDK недостаје). Само успешна
проба добија статус ПРИХВАЋЕНО. Одбијање увек има предност над разлогом НИЈЕ ИЗВРШЕНО, а оба
се наводе.

Алијас који недостаје овде се одбија. У лекцији разрешите алијас у коду у
време извршавања и прескочите га уз јасну поруку; никада га не замените другим моделом.

### Сачувајте каталог

Алат чита каталог из две датотеке сачуване помоћу CLI-ја за Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

При првом покретању тог CLI-ја покреће се услуга Foundry Local, а може доћи и до преузимања
провајдера извршавања. Почетна провера никада не покреће CLI. Windows PowerShell 5.1
при преусмеравању помоћу `>`записује UTF-16; алат чита само UTF-8 и пријављује
`catalog_unreadable` уместо да нагађа.

### Покрените га

Лекција о агентима са алијасом чија је ознака у каталогу нетачна:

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

Проверени датум је данашњи датум по UTC-у. На овој машини нема Foundry Local-а, па
се одбијање наводи поред разлога НИЈЕ ИЗВРШЕНО. Алијас који прође
све провере каталога на машини без Foundry Local-а добија статус НИЈЕ ИЗВРШЕНО, што
никада није неуспех нити преузимање:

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

| Python | Инсталирани SDK | Резултат |
|---|---|---|
| од 3.11 до 3.14 | `foundry-local-sdk` 2.4.1 | Наставите са проверама каталога. |
| од 3.11 до 3.14 | Било која друга верзија | ОДБИЈЕНО, `sdk_outside_pin`. |
| од 3.11 до 3.14 | Ниједан | НИЈЕ ИЗВРШЕНО, `sdk_not_installed`. |
| 3.15 или новија, или старија од 3.11 | Било шта | ОДБИЈЕНО, `python_version_unsupported`. |

Закачите верзију SDK-а у датотеци requirements за лекцију овако:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

За wheel пакете верзија 2.4.1 и 2.5.0 декларисано је `Requires-Python: <3.15,>=3.11`. Без
ознаке, pip на Python-у 3.15 нечујно разрешава зависност на стару линију 1.2.x (уместо тога је виђена верзија 1.2.4
погрешна) . Са њом pip гласно пријављује грешку. Никада не покрећите
`pip install foundry-local`: тај назив је неповезан резервни назив треће стране.
Инсталирајте из одобреног извора пакета своје организације. Почетна провера је
строжа од провере алата pip `==`: издање пре објављивања, после објављивања или локална верзија, попут
`2.4.1+cpu` се `sdk_outside_pin`.

Тестови основних функција забележени при избору закачене верзије показали су да званични ток
временског алата исправно одговара са `qwen2.5-0.5b` на SDK-у 2.2.1, 2.3.0, 2.3.1, 2.4.0
и 2.4.1, док га SDK 2.5.0 одбија. Покрените пробу уживо пре него што промените
закачену верзију.

### Проба уживо

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Са `--live` и без датотека каталога, спискови алијаса и варијанти преузимају се из
инсталираног SDK-а. Ако постоје обе датотеке каталога, оне дају каталог, а SDK
се користи само за пробу. `--cache-dir` усмерава SDK на кеш модела.

- Варијанта већ мора бити у локалном кешу. Варијанта која није кеширана
  се прескаче (НИЈЕ ИЗВРШЕНО, `probe_skipped`) и никада се не преузима.
- Лекција о ћаскању је успешна ако је одговор дугачак од 1 до 40 речи.
- Лекција о агентима је успешна ако се повратни позив изврши помоћу алата само за читање,
  `lookup_course_topic`: модел мора да позове алат, употреби исправан назив и
  важеће аргументе, претрага мора да пронађе тему, а коначни одговор мора да
  употреби резултат.
- Текст грешке пробе скраћује се на 500 знакова. Може да садржи локалне путање, па
  га прочитајте пре него што га поделите.
- Почетна провера никада не позива функције SDK-а за преузимање модела или
  провајдера извршавања, регистровање модела или покретање веб-услуге. Тест пада ако
  се један од тих назива појави у коду.
- Путања уживо још није покренута помоћу стварног SDK-а. Погледајте крај ове датотеке.

### Животни циклус локалних модела

Нису пронађена правила о животном циклусу или повлачењу Foundry Local-а. У захтеву за измену забележите „обавештење није
пронађено“, уз датум и изворе које сте проверили, и
поново проверите пре објављивања и сваког месеца. Почетна провера то не може да уради
уместо вас. Може само да уочи да алијас више није у каталогу (`alias_missing`).

Алијас `phi-3` додаје упозорење `older_family`: у новим примерима предност дајте новијој породици
модела. Ово је препорука за актуелност, а не обавештење о повлачењу, и упозорење
никада не мења одлуку.

## Правила и њихови тестови

Свако правило, разлог за статус НИЈЕ ИЗВРШЕНО и упозорење има тест под називом `test_` и свој
код. Контролни тест у `tests/test_guards.py` пада када се ове табеле не слажу са
кодом.

### Правила животног циклуса

| Правило | Врста | Шта значи | Тест |
|---|---|---|---|
| `inventory_incomplete` | непроверено | Недостају путања примера, модел, локација или тип примене. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | непроверено | Верзија је празна или наведена као latest, default или auto, а не као тачно проверена верзија. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | искључено | Примена разрешава верзију која се разликује од проверене. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | искључено | Политика надоградње може да пребаци примену на другу верзију. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | непроверено | Није забележена политика надоградње. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | непроверено | Не постоји запис о животном циклусу за модел и верзију. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | непроверено | Записи се односе на другу локацију, па за ову нема поткрепљених доказа. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | непроверено | Записи се односе на други тип примене, па за овај нема поткрепљених доказа. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | непроверено | Два записа за исту комбинацију се не слажу о фази или датумима. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | искључено | Фаза је прегледна верзија. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | искључено | Фаза је застарела. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | искључено | Фаза је у поступку застаревања, застарела или повучена. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | непроверено | Фаза није опште доступна и није међу фазама које почетна провера познаје (на пример, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | непроверено | Недостаје датум застаревања или није унет датум. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | непроверено | Недостаје датум повлачења или није унет датум. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | искључено | Застаревање пада на датум пресека или пре њега (непроверено ако је датум доња граница). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | искључено | Повлачење пада на датум пресека или пре њега (непроверено ако је датум доња граница). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | непроверено | Доња граница важи само за јавни облак и модел који није фино подешен. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | непроверено | За прекретницу не постоји текстуални доказ о пореклу њеног датума. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | непроверено | У запису није наведен извор. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | непроверено | Недостаје датум UTC провере, није унет датум или је каснији од референтног датума. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | непроверено | Провера је старија од референтног датума за више од једног календарског месеца. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | искључено или непроверено када је зависност | Скривена зависност (оцењивач, модел алата, дефиниција агента, рутер) није прошла иста правила. | `LifecycleRuleTests.test_ineligible_dependency` |

### Животни циклус: НИЈЕ ИЗВРШЕНО

| Разлог | Врста | Шта значи | Тест |
|---|---|---|---|
| `no_inventory` | није извршено | У инвентару није наведен ниједан објављени пример, па ништа није проверено. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | није извршено | Нема записа о животном циклусу, па се ништа не може поткрепити доказима. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | није извршено | Подаци о животном циклусу извезени су без пријављивања; то није доказ. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | није извршено | Недостаје датотека са подацима, није у питању UTF-8 JSON или је погрешног облика. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Правила за Foundry Local

| Правило | Врста | Шта значи | Тест |
|---|---|---|---|
| `python_version_unsupported` | одбијено | Верзија Python-а је ван опсега 3.11–3.14 закаченог SDK-а. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | одбијено | Инсталирани foundry-local-sdk не одговара тачно закаченом издању. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | одбијено | Алијас није у каталогу. Ниједан други модел се не користи уместо њега. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | одбијено | Запис алијаса или његова CPU варијанта не потичу из извора Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | одбијено | Лиценца недостаје или није apache-2.0 или MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | одбијено | Алијас нема CPU варијанту. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | одбијено | За CPU варијанту није наведена величина преузимања. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | одбијен | Лекција за агента захтева позивање алата, а заставица каталога је false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | одбијен | Лекција за агента захтева позивање алата, а каталог нема заставицу. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | одбијен | Проба је покренута, али модел није прошао, без обзира на вредност заставице. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: НИЈЕ ИЗВРШЕНО

| Разлог | Врста | Шта то значи | Тест |
|---|---|---|---|
| `sdk_not_installed` | није извршено | foundry-local-sdk није инсталиран, па Foundry Local није доступан. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | није извршено | Подаци каталога нису наведени. Проследите обе датотеке каталога или употребите --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | није извршено | Недостаје датотека каталога, није у UTF-8 JSON формату или има погрешну структуру. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | није извршено | Није затражена проба уживо. Проследите --live са варијантом у кешу. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | није извршено | Варијанта није у локалном кешу модела; ова претходна провера не преузима датотеке. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | није извршено | Није било могуће отворити извршно окружење уживо. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: упозорења

| Упозорење | Врста | Шта то значи | Тест |
|---|---|---|---|
| `older_family` | упозорење | Породица phi-3 је старија; за нове примере треба дати предност новијој породици. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | упозорење | Проба је завршена, али затварање SDK-а није успело. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Остали случајеви и њихови тестови

| Случај | Тест |
|---|---|
| Прихвата се поткрепљена подобна комбинација у којој су оба прекретна датума касније | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Прекретни датум који пада на гранични датум се одбија | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Прихвата се доња граница која је дан после граничног датума | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Узорак се одбија ако је било који прекретни датум унутар периода | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Гранични датум се ограничава на крај месеца | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` верзија 2025-12-11 која се повлачи 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` верзија 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Застарелост коју наводи само фуснота | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Сваки пример за одбијање активира сопствено правило | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Узорак се одбија ако је оцењивач већ застарео | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Извоз без аутентификације: НИЈЕ ИЗВРШЕНО | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| За сваки исход животног циклуса пријављује се нула мрежних позива | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Лекција из ћаскања прихвата се тек након успешне пробе | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Лекција за агента прихвата се тек након успешног двосмерног позива алата | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Ако на рачунару нема Foundry Local-а, провера се НЕ ИЗВРШАВА и ништа се не отвара | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Покретање уживо не преузима варијанту која није у кешу | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Примери

Сви примери су офлајн JSON са `description`. Ниједан не садржи закупца,
претплату, назив примене, кључ или крајњу тачку.

| Пример | Садржај |
|---|---|
| `lifecycle/records.json` | Записи животног циклуса. Записи `gpt-5.2`, `gpt-4o-mini` и `mistral-document-ai-2512` садрже вредности преузете са регионалне листе модела и распореда повлачења 2026-12-11 (та `gpt-5.2` застарелост представља доњу границу). Сваки `example-*` запис је СИНТЕТИЧКИ. |
| `lifecycle/records_unauthenticated.json` | Извоз покушан без пријављивања. |
| `lifecycle/inventory_eligible.json` | СИНТЕТИЧКИ узорци који се прихватају 2026-12-11. |
| `lifecycle/inventory_regression.json` | Три регресиона узорка, сви одбијени 2026-12-11. |
| `lifecycle/inventory_rejections.json` | СИНТЕТИЧКИ узорци од којих сваки активира по једно правило. |
| `lifecycle/inventory_empty.json` | Нема узорака: НИЈЕ ИЗВРШЕНО. |
| `foundry_local/aliases.json` | Структура `foundry model list -o json`: девет записа копираних из стварног извоза и три СИНТЕТИЧКА `example-*` записа за правила о извору, лиценци и величини. |
| `foundry_local/variants.json` | Структура `foundry model list --variants -o json`, са истом поделом на стварне и СИНТЕТИЧКЕ податке. |
| `foundry_local/environments.json` | Наведене комбинације верзија Python-а и SDK-а, укључујући Python 3.15 и SDK-ове 2.5.0 и 1.2.4. Ово су описи, а не стварни интерпретатори. |
| `foundry_local/probe_results.json` | Резултати проба коришћени као двојници за тестирање. Два неуспеха су забележена са SDK-ом 2.5.0; облици успешног резултата и варијанте која није у кешу су конструисани. |

Путање у пописима су заменске вредности, а не датотеке у овом репозиторијуму.
Датуми у стварним записима су очитани 2026-12-11 и застареће: освежите
их из изворних података пре него што се ослоните на њих при доношењу нове одлуке.

## Шта није проверено

- Проба уживо за Foundry Local није покренута са стварним SDK-ом. Тестови
  проверавају је само помоћу лажног SDK-а (`tests/_fake_sdk.py`).
- Није проверено да ли покретање SDK-а или листање његовог каталога упућује
  мрежне захтеве. Сматрајте да `--live` може да користи мрежу.
- Није проверено како се каталог SDK-а пресликава на `Public` извор. У једном
  забележеном покретању SDK је навео 52 алијаса, а CLI 53, без
  `deepseek-r1-1.5b`. Каталог уживо наводи тај алијас као `alias_missing` а
  извоз CLI-ја као `no_cpu_variant`. Оба одбијају.
- Излазни облици команде `az cognitiveservices model list` и команде која
  наводи примене нису проверени.
- Забележени неуспеси су добијени са SDK-ом 2.5.0, а не са фиксираном верзијом 2.4.1. Проба
  `lookup_course_topic` није покренута на верзији 2.4.1.
- Претпоставља се једна CPU варијанта по алијасу: прва наведена.
- Датум и време без временског помака тумаче се као UTC.
- Заштитни тестови су сигнализатори, а не докази. Они проверавају увозе и називе и
  не могу да покажу да ниједна путања кода не приступа мрежи.
- Тестови су покренути само на Windows-у, са Python-ом од верзије 3.10 до 3.15.2. Случај за Python 3.15
  у претходној провери за Foundry Local проверава се у описаном окружењу,
  а не помоћу SDK-а на стварном интерпретатору 3.15, јер фиксирани SDK не
  подржава верзију 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->