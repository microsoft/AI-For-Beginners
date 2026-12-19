# Предварительные проверки моделей

Две небольшие проверки, которые помогают участнику проекта на основании датированных данных показать, что
модель можно использовать на уроке. Запустите одну из них, прежде чем пример, зависящий от модели,
будет объединён или опубликован, и сохраните результат вместе с pull request.

| Инструмент | На какой вопрос он отвечает | Файл |
|---|---|---|
| Предварительная проверка жизненного цикла | Предоставляется ли эта облачная модель — в этой точной версии, регионе и типе развёртывания — спустя шесть календарных месяцев после даты проверки? | `lifecycle_preflight.py` |
| Предварительная проверка Foundry Local | Можно ли использовать этот псевдоним Foundry Local на уроке на компьютере с зафиксированной версией SDK? | `foundry_local_preflight.py` |

Оба инструмента используют только стандартную библиотеку Python. Каждый представляет собой набор обычных
функций, которые принимают опорную дату и данные и возвращают решение с
обоснованием, а также тонкую обёртку командной строки. Предварительная проверка жизненного цикла читает два JSON-файла,
которые вы ей передаёте, и не выполняет сетевых запросов. Предварительная проверка Foundry Local читает
сохранённые файлы каталога; только необязательная `--live` проверка использует установленный SDK.
Ни один из инструментов не скачивает модель и не запускает службу Foundry Local.

| Код завершения | Решение | Значение |
|---|---|---|
| 0 | ПРИНЯТО | Каждый элемент прошёл все правила. |
| 1 | ОТКЛОНЕНО | Как минимум один элемент не прошёл проверку по одному из правил. |
| 2 | НЕ ВЫПОЛНЕНО | Ничего не подтверждено: отсутствовали данные, инструменты или вход в систему. Это не ошибка и не одобрение. Если командную строку невозможно разобрать, код завершения также равен 2. |

Каждый инструмент выводит результат в формате JSON в stdout, а краткую сводку — в stderr. В
PowerShell прочитайте код завершения из `$LASTEXITCODE`. `--output PATH` также записывает
JSON в файл в кодировке UTF-8.

Принятый результат — это датированная запись, а не гарантия. Поставщики могут изменить
график, в том числе внезапно прекратить поддержку. Запускайте предварительную проверку ещё раз
перед слиянием и публикацией, затем ежемесячно, а также немедленно
после уведомления об изменении жизненного цикла. Списка «безопасных» моделей намеренно нет:
доказательством служит решение. Предварительные проверки не проверяют разрешения, квоты,
подключения или поддержку инструментов в облачном развёртывании.

## Запуск тестов

Из корневого каталога репозитория:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Для тестов не нужны сеть, подписка Azure или Foundry Local. Они используют
файлы в `fixtures/` и тестовые заглушки, а также завершаются ошибкой, если предварительная проверка устанавливает
сетевое соединение. Тесты проходят на Python 3.10, 3.11, 3.12, 3.13, 3.14 и 3.15.2
(запускаются только в Windows, 2026-12-12). Некоторые тесты создают временные `scratch-*`
папки рядом с файлами тестов и удаляют их; удалите оставшиеся папки после
прерванного запуска.

## Предварительная проверка жизненного цикла

### Что она определяет

Для каждого публикуемого примера предварительная проверка берёт кортеж из модели, точной версии,
региона, типа развёртывания и политики обновления и сверяет его с записью о жизненном цикле
Скрытые зависимости (проверяемая модель, модель инструмента, определение агента или
маршрутизатор) проверяются по тем же правилам, а зависимость, не прошедшая проверку, приводит к отклонению примера. Имя
развёртывания или переменная среды не идентифицируют модель: укажите,
какой модели они соответствуют.

Предельная дата — это опорная дата плюс шесть календарных месяцев с переносом на последний
день месяца: для 2026-12-11 это 2027-06-11, а для 2026-08-31 — 2027-02-28. Пример
принимается, только если и устаревание, и прекращение поддержки наступают
строго позже предельной даты. Этап, приходящийся на предельную дату, означает отклонение. После
прекращения поддержки запросы к модели возвращают `410 Gone`.

Инструмент действует по принципу fail-closed. У отклонения есть два типа:

| Тип | Когда возникает | Что может сделать участник проекта |
|---|---|---|
| исключено | Данные показывают, что модель не подходит: предварительная, устаревшая, снятая с поддержки или выведенная из эксплуатации стадия, этап в пределах периода проверки, либо политика обновления или развёртывание, при которых может быть выбрана другая версия. | Выберите другую модель. |
| не подтверждено | Данные отсутствуют, устарели, противоречат друг другу или относятся к другому региону, типу развёртывания либо версии; либо дата указана лишь как нижняя граница, не превышающая предельную дату. | Исправьте данные или предложите только локальное упражнение. |

### Нижние границы и этапы

В записи дата может быть указана как нижняя граница, то есть «не ранее». Нижняя
граница позже предельной даты проходит проверку; если она совпадает с ней или предшествует ей, результат не подтверждён, поскольку
неизвестно, наступит ли фактическая дата позже. Нижние границы допустимы только если
в записи указано, что `cloud` равно `public` и `fine_tuned` равно `false`. Соблюдает ли
издатель исключительный порядок жизненного цикла — решение проверяющего, а не
инструмента.

Не выводите нижнюю границу только из арифметики политики. Опубликованная дата
прекращения поддержки `gpt-5.2` версии `2025-12-11` — 2027-06-08, на три дня раньше, чем
дата версии плюс 18 месяцев (2027-06-11), поэтому дата, вычисленная по
политике, может быть позже фактической. Указывайте нижнюю границу только тогда, когда она
гарантирована документом, и укажите этот документ в подтверждающих данных.

Только `GenerallyAvailable` (или `GA`) проходит проверку. Models API также может возвращать значение
`Stable`, которое предварительная проверка считает неподтверждённым: проверьте этап в графике
прекращения поддержки и сохраните `GenerallyAvailable` вместе с подтверждающими данными.

### Входные данные

Два JSON-файла. В тестовых примерах из `fixtures/lifecycle/` показаны все поля.

Реестр — это объект со списком `samples` элементов (допускается и обычный список), по одной
записи на каждый публикуемый пример:

| Поле | Значение |
|---|---|
| `sample_path` | Файл записной книжки, скрипта или урока, в котором используется модель. |
| `publisher` | Необязательно. Издатель модели. |
| `model` | Название модели, указанное её поставщиком. |
| `version` | Точная проверенная версия. `latest`, `default`, `auto` и пустое значение отклоняются. |
| `location` | Регион Azure, в котором находится развёртывание. |
| `deployment_type` | SKU развёртывания, например `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` также допускается). Политика, позволяющая перевести развёртывание на другую версию, отклоняется. |
| `resolved_version` | Необязательно. Версия, которую развёртывание обслуживает сейчас. Значение, отличающееся от `version` означает, что псевдоним перенаправлен, и отклоняется. |
| `dependencies` | Необязательно. Скрытые зависимости, каждая с полем `role` и теми же полями кортежа, например модель проверяющего. |

Данные о жизненном цикле — это объект со списком `records` элементов (допускается и обычный список)
и полями `authenticated`:

| Поле | Значение |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Кортеж, описываемый записью. Запись для другого региона или типа развёртывания не является подтверждением для этого случая. |
| `cloud`, `fine_tuned` | Чтобы разрешить нижнюю границу, нужны оба значения: `public` и `false`. |
| `stage` | `GenerallyAvailable` или `GA` проходит проверку. `Preview` и `Legacy` исключены; то же относится к `Deprecating`, `Deprecated` и `Retired`. |
| `deprecation_date`, `retirement_date` | Дата, например `2027-06-08` или дата и время. Отсутствующее или недопустимое значение считается неподтверждённым. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` если дата указана только как нижняя граница. |
| `deprecation_evidence`, `retirement_evidence` | Текст с указанием источника каждой даты. Обязательное поле. |
| `sources` | Как минимум один источник: ссылка на документацию или выполненная команда. |
| `checked_utc` | Дата чтения данных в формате UTC. Проверка считается устаревшей, если она старше опорной даты более чем на один календарный месяц. |
| `authenticated` | Указывается самостоятельно: предварительная проверка не может это проверить. `false` означает, что данные экспортированы без входа в систему; это не подтверждение, а результат запуска — НЕ ВЫПОЛНЕНО. |

### Запуск

Укажите `--reference-date` для получения одинакового результата каждый день; не указывайте его,
чтобы использовать сегодняшнюю дату в UTC.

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

В регрессионном реестре есть `gpt-5.2` версия `2025-12-11`, `gpt-4o-mini`
версия `2024-07-18` и модель Mistral, для которой сведения об устаревании указаны только в сноске к
графику. В эту дату все три отклоняются:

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

Данные, экспортированные без входа в систему, не являются подтверждением. Запуск получает статус НЕ
ВЫПОЛНЕНО и не выполняет сетевых запросов:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Чтобы проверить собственные примеры, укажите в той же команде собственные файлы:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Пустой реестр, отсутствующий или нечитаемый файл и файл жизненного цикла без
записей также приводят к статусу НЕ ВЫПОЛНЕНО, поскольку проверка не проводилась.

### Чтение результата

Для каждого примера в JSON создаётся отдельная запись проверки `review_records` списка. Вставьте
эту запись в pull request.

| Поле записи проверки | Ключ JSON |
|---|---|
| Путь к примеру | `sample_path` |
| Модель и версия | `model`, `version` и `resolved_version` |
| Регион | `location` и `deployment_type` |
| Этап | `stage` |
| Подтверждающие данные по обоим этапам | `deprecation.evidence` и `retirement.evidence`, для каждого указано `date` и `basis` (`exact` или `lower_bound`) |
| Источники | `sources` |
| Дата проверки в UTC | `checked_utc` |
| Проверяющий | `reviewer` |
| Предельная дата | `cutoff` |
| Решение | `decision`, `rejection_kind` и `reasons` |
| Следующая проверка | `next_review`: через месяц после опорной даты или раньше, если этап вскоре попадёт в период проверки. Она указывается только для принятого примера. |

Ключ верхнего уровня `network_calls` всегда равен `0`. Это константа, а не
измерение: тесты-защиты проверяют, что ни один из инструментов не импортирует сетевой модуль
и что при запуске не открывается сокет.

### Соберите данные в режиме только для чтения

Используйте источники, доступные только для чтения, и укажите их в `sources`:

- График прекращения поддержки моделей и правила прекращения поддержки в Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  и
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Региональный список моделей (Models - List, API 2024-10-01), который возвращает поля
  `lifecycleStatus` и `deprecation.inference`, дату прекращения поддержки:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Запрос Azure CLI `az cognitiveservices model list --location <region>`
  считывает метаданные моделей для региона. Формат его выходных данных для этого
  инструмента не проверен, поэтому вручную скопируйте значения в JSON и укажите команду в качестве
  источника.

Согласно справочнику разрешений Learn, для вывода списка моделей нужны разрешения
`Microsoft.CognitiveServices/locations/models/read` а для вывода списка развёртываний
нужно разрешение `Microsoft.CognitiveServices/accounts/deployments/read`. Встроенная роль
Reader включает разрешение `*/read` на уровне плоскости управления, поэтому её достаточно для обоих действий. Эти сведения взяты
из документации; проверка в подписке не выполнялась.

Не включайте в эти файлы ключи, токены, идентификаторы арендатора или подписки либо конечные точки.
Тесты проверяют файлы в этой папке на наличие GUID, путей к ресурсам Azure и
имён узлов конечных точек, токенов Bearer, строк, похожих на ключи, и путей к профилям пользователей,
но проверить ваши собственные файлы они не могут.

### Проверка общего развёртывания (преподаватели)

Общее развёртывание — это развёртывание, к которому класс обращается через подключение проекта или
шлюз. Эти шаги только считывают метаданные:

1. Прочитайте имя модели, версию и издателя развертывания (`properties.model`),
   его SKU (`sku.name`) и вариант обновления (`properties.versionUpgradeOption`).
   Справочник Deployments - List (API 2024-10-01) описывает их:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Здесь не проверялась команда Azure CLI для вывода списка развертываний.
2. Создайте одну запись инвентаризации. `deployment_type` — это имя SKU. Укажите
   проверенную вами версию в `version` а версию, которую развертывание обслуживает сейчас,
   в `resolved_version`; несовпадение приводит к отклонению. Политика обновления должна быть
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` и
   `OnceCurrentVersionExpired` может перевести развертывание на другую версию, а
   для развертывания без явно заданной версии выбирается значение по умолчанию, которое может измениться.
3. Перечислите скрытые зависимости (оценщики, модели инструментов, определения агентов,
   маршрутизаторы) как `dependencies`.
4. Если перед моделью находится подключение проекта или шлюз, проверьте
   обе стороны и фактическую версию серверной части. Работающее подключение не означает одобрение
   модели.
5. Повторно выполните предварительную проверку после любого изменения версии, региона или SKU, после
   уведомления поставщика и ежемесячно.

## Предварительная проверка Foundry Local

### Что она проверяет

Проверки выполняются в следующем порядке. Python и SDK берутся из среды,
проверки каталога — из двух сохраненных файлов каталога, а пробный запуск — из активного выполнения:

1. Версия Python — от 3.11 до 3.14, диапазон для закрепленной версии SDK.
2. Установленная версия `foundry-local-sdk` точно совпадает с закрепленной версией.
3. Псевдоним есть в каталоге. Другая модель не подставляется.
4. Псевдоним и его вариант для CPU взяты из `Public` источника с лицензией
   `apache-2.0` или `MIT` и вариантом для CPU, для которого указан размер загрузки. Размер
   сообщается, чтобы учащийся мог увидеть его до загрузки.
5. Для урока с агентом в каталоге должен быть указан флаг поддержки вызова инструментов со значением true. Флаг со значением false
   и отсутствие сведений о флаге в каталоге одинаково означают, что модель не подходит.
6. Пробный запуск проходит успешно. Допуск модели определяется ее поведением, а не флагом: модель
   может сообщать, что флаг имеет значение true, и все же не пройти полный цикл вызова инструмента. Для урока по чату
   нужен короткий ответ, а для урока с агентом — полный цикл вызова инструмента.

Без `--live` пробный запуск невозможен, поэтому наилучший результат — NOT EXECUTED
(`probe_not_run`, или `sdk_not_installed` если SDK отсутствует). Только успешно пройденный
пробный запуск дает результат ACCEPTED. Отклонение всегда имеет приоритет над причиной NOT EXECUTED; указываются оба результата.
и то и другое.

Здесь отсутствие псевдонима считается причиной отклонения. В уроке разрешайте псевдоним в коде
во время выполнения и пропускайте урок с понятным сообщением; никогда не подставляйте другую модель.

### Сохранение каталога

Инструмент считывает каталог из двух файлов, сохраненных с помощью Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

При первом запуске этого CLI запускается служба Foundry Local и могут загружаться
поставщики среды выполнения. Предварительная проверка никогда не запускает CLI. Windows PowerShell 5.1
при перенаправлении вывода записывает данные в UTF-16 с помощью `>`; инструмент читает только UTF-8 и сообщает об ошибке
`catalog_unreadable` вместо того, чтобы пытаться угадать кодировку.

### Запуск

Урок с агентом, использующий псевдоним, для которого флаг в каталоге имеет значение false:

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

Проверенная дата — сегодняшняя дата по UTC. На этом компьютере нет Foundry Local, поэтому
отклонение указано рядом с причиной NOT EXECUTED. Псевдоним, прошедший
все проверки каталога на компьютере без Foundry Local, получает результат NOT EXECUTED, что
никогда не означает ошибку или загрузку:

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

| Python | Установленный SDK | Результат |
|---|---|---|
| от 3.11 до 3.14 | `foundry-local-sdk` 2.4.1 | Продолжите проверки каталога. |
| от 3.11 до 3.14 | Любая другая версия | REJECTED, `sdk_outside_pin`. |
| от 3.11 до 3.14 | Отсутствует | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 или новее либо ниже 3.11 | Любая версия | REJECTED, `python_version_unsupported`. |

Закрепите версию SDK в файле requirements урока, например:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

В wheel-файлах версий 2.4.1 и 2.5.0 объявлена `Requires-Python: <3.15,>=3.11`. Без маркера
pip в Python 3.15 незаметно выбирает старую ветку 1.2.x (Вместо этого была обнаружена
версия) 1.2.4. С маркером pip завершится с явной ошибкой. Никогда не запускайте
`pip install foundry-local`: это имя несвязанного стороннего заполнителя.
Устанавливайте пакет из одобренного источника пакетов вашей организации. Предварительная проверка
строже, чем проверка pip `==`: предварительная, пострелизная или локальная версия, например
`2.4.1+cpu` будет `sdk_outside_pin`.

Дымовые тесты, выполненные при выборе закрепленной версии, показали, что официальный поток
работы погодного инструмента корректно отвечает с `qwen2.5-0.5b` в SDK версий 2.2.1, 2.3.0, 2.3.1 и 2.4.0
и 2.4.1, а SDK 2.5.0 отказывает ему. Выполните пробный запуск перед изменением
закрепленной версии.

### Пробный запуск

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

При наличии `--live` и отсутствии файлов каталога списки псевдонимов и вариантов берутся из
установленного SDK. При наличии обоих файлов каталога данные каталога берутся из файлов, а SDK
используется только для пробного запуска. `--cache-dir` указывает SDK на кэш моделей.

- Вариант уже должен находиться в локальном кэше. Вариант, отсутствующий в кэше,
  пропускается (с результатом NOT EXECUTED `probe_skipped`) и никогда не загружается.
- Для успешного прохождения урока по чату требуется ответ длиной от 1 до 40 слов.
- Урок с агентом успешно проходит полный цикл с доступным только для чтения инструментом:
  `lookup_course_topic`модель должна вызвать инструмент, использовать правильное имя и
  допустимые аргументы; поиск должен найти нужную тему, а в окончательном ответе
  должен использоваться результат.
- Текст ошибки пробного запуска обрезается до 500 символов. В нем могут содержаться локальные пути, поэтому
  прочитайте его, прежде чем делиться им.
- Предварительная проверка никогда не вызывает функции SDK, которые загружают модель или
  поставщиков среды выполнения, регистрируют модель или запускают веб-службу. Тест завершается с ошибкой, если
  одно из этих имен встречается в коде.
- Активный путь не запускался с реальным SDK. См. конец этого файла.

### Жизненный цикл локальных моделей

Политика жизненного цикла или вывода из эксплуатации Foundry Local не найдена. Зафиксируйте запись «уведомлений
не найдено» с датой и проверенными источниками в запросе на включение изменений и
проверяйте снова перед публикацией и ежемесячно. Предварительная проверка не может сделать это
за вас. Она может лишь заметить, что псевдоним исчез из каталога (`alias_missing`).

Псевдоним `phi-3` добавляет предупреждение `older_family`: в новых
примерах предпочтительнее использовать более новое семейство. Это рекомендация по актуальности, а не уведомление о выводе из эксплуатации; предупреждение
никогда не влияет на решение.

## Правила и их тесты

Для каждого правила, причины NOT EXECUTED и предупреждения есть тест с именем `test_` и его
кодом. Защитный тест в `tests/test_guards.py` завершается ошибкой, если эти таблицы и
код не совпадают.

### Правила жизненного цикла

| Правило | Тип | Значение | Тест |
|---|---|---|---|
| `inventory_incomplete` | не подтверждено | Отсутствуют сведения об образце, модели, расположении или типе развертывания. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | не подтверждено | Версия пуста, указана как latest, default или auto, а не как точная проверенная версия. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | исключено | Для развертывания определена версия, отличная от проверенной. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | исключено | Политика обновления может перевести развертывание на другую версию. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | не подтверждено | Политика обновления не указана. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | не подтверждено | Для модели и версии нет записи о жизненном цикле. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | не подтверждено | Записи относятся к другому расположению, поэтому для этого расположения нет подтвержденных сведений. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | не подтверждено | Записи относятся к другому типу развертывания, поэтому для этого типа нет подтвержденных сведений. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | не подтверждено | Две записи для одного набора параметров расходятся по этапу или датам. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | исключено | Этап — предварительная версия. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | исключено | Этап — устаревшая версия. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | исключено | Этап — выводимая из эксплуатации, выведенная из эксплуатации или снятая с поддержки версия. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | не подтверждено | Этап не является общедоступным и не входит в число этапов, распознаваемых предварительной проверкой (например, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | не подтверждено | Дата устаревания отсутствует или указана не в формате даты. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | не подтверждено | Дата вывода из эксплуатации отсутствует или указана не в формате даты. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | исключено | Дата устаревания совпадает с датой отсечения или предшествует ей (не подтверждено, если дата является нижней границей). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | исключено | Дата вывода из эксплуатации совпадает с датой отсечения или предшествует ей (не подтверждено, если дата является нижней границей). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | не подтверждено | Нижняя граница допустима только для общедоступного облака и модели, не прошедшей дообучение. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | не подтверждено | Для этапа нет подтверждающего текста, указывающего источник даты. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | не подтверждено | В записи не указан источник. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | не подтверждено | Дата проверки по UTC отсутствует, указана не в формате даты или позднее даты отсчета. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | не подтверждено | Дата проверки более чем на один календарный месяц старше даты отсчета. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | исключено или не подтверждено, если зависимость | Скрытая зависимость (оценщик, модель инструмента, определение агента, маршрутизатор) не прошла те же проверки. | `LifecycleRuleTests.test_ineligible_dependency` |

### Жизненный цикл: NOT EXECUTED

| Причина | Тип | Значение | Тест |
|---|---|---|---|
| `no_inventory` | не выполнено | В инвентаризации нет выпущенного образца, поэтому проверка не проводилась. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | не выполнено | Нет записей о жизненном цикле, поэтому подтвердить сведения невозможно. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | не выполнено | Данные о жизненном цикле экспортированы без входа в систему; они не являются подтверждением. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | не выполнено | Файл данных отсутствует, не является JSON в кодировке UTF-8 или имеет неверную структуру. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Правила Foundry Local

| Правило | Тип | Значение | Тест |
|---|---|---|---|
| `python_version_unsupported` | отклонено | Версия Python вне диапазона 3.11–3.14, допустимого для закрепленной версии SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | отклонено | Установленная версия foundry-local-sdk не совпадает с закрепленной версией. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | отклонено | Псевдоним отсутствует в каталоге. Другая модель не подставляется. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | отклонено | Запись псевдонима или его вариант для CPU взяты не из источника Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | отклонено | Лицензия отсутствует либо отличается от apache-2.0 или MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | отклонено | У псевдонима нет варианта для CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | отклонено | Для варианта CPU не указан размер загрузки. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | отклонено | Для урока с агентом требуется вызов инструментов, а флаг каталога имеет значение false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | отклонено | Для урока с агентом требуется вызов инструментов, а в каталоге нет флага. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | отклонено | Проверка была выполнена, и модель её не прошла — независимо от значения флага. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: НЕ ВЫПОЛНЕНО

| Причина | Тип | Значение | Проверка |
|---|---|---|---|
| `sdk_not_installed` | не выполнено | Пакет foundry-local-sdk не установлен, поэтому Foundry Local здесь нет. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | не выполнено | Данные каталога не предоставлены. Передайте оба файла каталога или используйте --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | не выполнено | Файл каталога отсутствует, не является JSON в кодировке UTF-8 или имеет неверную структуру. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | не выполнено | Запрос на проверку в реальном окружении не передан. Укажите --live и предварительно кэшированный вариант. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | не выполнено | Варианта нет в локальном кэше моделей; эта предварительная проверка ничего не загружает. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | не выполнено | Не удалось открыть среду выполнения. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: предупреждения

| Предупреждение | Тип | Значение | Проверка |
|---|---|---|---|
| `older_family` | предупреждение | Семейство phi-3 устарело; для новых примеров рекомендуется использовать более новое семейство. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | предупреждение | Проверка завершилась, но закрыть SDK не удалось. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Другие случаи и их проверки

| Случай | Проверка |
|---|---|
| Подтверждённый допустимый кортеж, у которого оба этапа наступают позже, принимается | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Этап, наступающий в день отсечения, отклоняется | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Нижняя граница на день позже даты отсечения принимается | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Пример отклоняется, если любой из этапов попадает в это окно | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Дата отсечения ограничивается последним днём месяца | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` версия 2025-12-11, выводимая из эксплуатации 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` версия 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Устаревание, указанное только в сноске | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Каждый фикстурный пример отклонения активирует своё правило | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Пример отклоняется, если проверяющая система уже устарела | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Экспорт без аутентификации НЕ ВЫПОЛНЕН | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| При любом исходе жизненного цикла сообщается ноль сетевых вызовов | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Урок с чатом принимается только после успешной проверки | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Урок с агентом принимается только после успешного обмена данными с инструментом | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| На компьютере без Foundry Local проверка НЕ ВЫПОЛНЯЕТСЯ, и ничего не открывается | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| При запуске в реальном окружении вариант без кэша не затрагивается | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Фикстурные данные

Все фикстурные данные — автономные JSON-файлы с `description`. Ни в одном из них нет идентификатора клиента,
подписки, имени развертывания, ключа или конечной точки.

| Фикстура | Содержимое |
|---|---|
| `lifecycle/records.json` | Записи жизненного цикла. В `gpt-5.2`, `gpt-4o-mini` и `mistral-document-ai-2512` записях содержатся значения, считанные из регионального списка моделей и графика вывода из эксплуатации 2026-12-11 (а `gpt-5.2` дата устаревания — нижняя граница). Каждая `example-*` запись является СИНТЕТИЧЕСКОЙ. |
| `lifecycle/records_unauthenticated.json` | Экспорт, предпринятый без входа в систему. |
| `lifecycle/inventory_eligible.json` | СИНТЕТИЧЕСКИЕ примеры, принимаемые на 2026-12-11. |
| `lifecycle/inventory_regression.json` | Три регрессионных примера, все отклоняются на 2026-12-11. |
| `lifecycle/inventory_rejections.json` | СИНТЕТИЧЕСКИЕ примеры, каждый из которых активирует одно правило. |
| `lifecycle/inventory_empty.json` | Примеров нет: НЕ ВЫПОЛНЕНО. |
| `foundry_local/aliases.json` | Структура `foundry model list -o json`: девять записей, скопированных из реального экспорта, и три СИНТЕТИЧЕСКИЕ `example-*` записи для правил источника, лицензии и размера. |
| `foundry_local/variants.json` | Структура `foundry model list --variants -o json`, с тем же разделением на реальные и СИНТЕТИЧЕСКИЕ записи. |
| `foundry_local/environments.json` | Именованные сочетания Python и SDK, включая Python 3.15 и SDK версий 2.5.0 и 1.2.4. Это описания, а не реальные интерпретаторы. |
| `foundry_local/probe_results.json` | Результаты проверки, используемые в качестве тестовых двойников. Два сбоя зафиксированы для SDK 2.5.0; успешный и некэшированный варианты созданы искусственно. |

Пути в описях — заполнители, а не файлы в этом репозитории.
Даты в реальных записях считаны 2026-12-11 и со временем устареют: обновите
их по источникам, прежде чем полагаться на них при принятии нового решения.

## Что не было проверено

- Проверка Foundry Local в реальном окружении не запускалась с настоящим SDK. Тесты
  проверяют её только с помощью поддельного SDK (`tests/_fake_sdk.py`).
- Не проверено, отправляют ли инициализация SDK или перечисление его каталога
  сетевые запросы. Считайте, что `--live` может использовать сеть.
- Не проверено, как каталог SDK сопоставляется с `Public` источником. В одном
  зафиксированном запуске SDK показал 52 псевдонима, тогда как CLI — 53, без
  `deepseek-r1-1.5b`. В каталоге в реальном окружении этот псевдоним указан как `alias_missing` а в
  экспорте CLI — как `no_cpu_variant`. Оба варианта отклоняются.
- Форматы вывода `az cognitiveservices model list` и команды, которая
  перечисляет развертывания, не проверены.
- Зафиксированные сбои получены с SDK 2.5.0, а не с закреплённой версией 2.4.1. Проверка
  `lookup_course_topic` не запускалась с версией 2.4.1.
- Предполагается, что для каждого псевдонима есть один вариант для CPU: первый в списке.
- Дата и время без смещения часового пояса интерпретируются как UTC.
- Защитные тесты — это индикаторы срабатывания, а не доказательства. Они проверяют импорты и имена и
  не могут показать, что ни один путь выполнения не обращается к сети.
- Тесты запускались только в Windows, с Python от 3.10 до 3.15.2. Случай Python 3.15
  для предварительной проверки Foundry Local проверен в описанном окружении,
  а не с SDK на настоящем интерпретаторе 3.15, поскольку закреплённый SDK
  не поддерживает версию 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->