# Předběžné kontroly modelů

Dvě malé kontroly, které přispěvateli pomohou doložit datovanými důkazy, že
lze model použít ve výuce. Jednu spusťte před sloučením nebo zveřejněním ukázky,
která na modelu závisí, a její výstup přiložte k žádosti o začlenění.

| Nástroj | Na jakou otázku odpovídá | Soubor |
|---|---|---|
| Předběžná kontrola životního cyklu | Je tento cloudový model v této přesné verzi, oblasti a typu nasazení stále poskytován i šest kalendářních měsíců po datu kontroly? | `lifecycle_preflight.py` |
| Předběžná kontrola Foundry Local | Lze tento alias Foundry Local použít ve výuce na počítači s připnutou verzí SDK? | `foundry_local_preflight.py` |

Oba nástroje používají pouze standardní knihovnu Pythonu. Každý tvoří sada prostých
funkcí, které přijímají referenční datum a data a vracejí rozhodnutí s
důvody, a také jednoduché rozhraní příkazového řádku. Předběžná kontrola životního cyklu čte dva vámi zadané soubory JSON
a neprovádí žádné síťové požadavky. Předběžná kontrola Foundry Local čte
uložené soubory katalogu; pouze volitelná `--live` sonda používá nainstalované SDK.
Žádný z nástrojů nestahuje model ani nespouští službu Foundry Local.

| Ukončovací kód | Rozhodnutí | Význam |
|---|---|---|
| 0 | PŘIJATO | Všechny položky splnily všechna pravidla. |
| 1 | ZAMÍTNUTO | Alespoň jedno pravidlo položku zamítlo. |
| 2 | NEPROVEDENO | Nic nebylo ověřeno: chyběla data, nástroje nebo přihlášení. Nejde o neúspěch ani o schválení. Pokud nelze příkazový řádek analyzovat, skončí také kódem 2. |

Každý nástroj vypíše výsledek JSON na stdout a stručné shrnutí na stderr. V
PowerShellu načtěte ukončovací kód z `$LASTEXITCODE`. `--output PATH` také zapíše
JSON do souboru v kódování UTF-8.

Přijatý výsledek je datovaný záznam, nikoli záruka. Poskytovatelé mohou změnit
harmonogram, včetně nouzového vyřazení. Před sloučením i zveřejněním spusťte kontrolu znovu,
poté každý měsíc a ihned po oznámení změny životního cyklu. Záměrně neexistuje žádný seznam „bezpečných“ modelů:
důkazem je samotné rozhodnutí. Předběžné kontroly neověřují oprávnění, kvótu,
připojení ani podporu nástrojů v cloudovém nasazení.
Nespouštějí se při nich kontroly oprávnění, kvót, připojení ani podpory nástrojů cloudového nasazení.

## Spuštění testů

V kořenové složce úložiště:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testy nevyžadují síť, předplatné Azure ani Foundry Local. Používají
soubory ve složce `fixtures/` a testovací náhrady; selžou, pokud předběžná kontrola otevře
síťové připojení. Projdou v Pythonu 3.10, 3.11, 3.12, 3.13, 3.14 a 3.15.2
(spuštěny pouze ve Windows, dne 2026-12-12). Některé testy zapisují krátkodobé `scratch-*`
složky vedle testovacích souborů a pak je odstraňují; po přerušeném spuštění smažte všechny, které zůstanou.
zbytky.

## Předběžná kontrola životního cyklu

### O čem rozhoduje

U každé dodávané ukázky předběžná kontrola převezme n-tici modelu, přesné verze,
umístění, typu nasazení a zásad aktualizace a porovná ji se záznamem životního cyklu
Skryté závislosti (hodnotitel, model nástroje, definice agenta nebo
směrovač) podléhají stejným pravidlům a závislost, která nevyhoví, způsobí zamítnutí ukázky. Název
nasazení ani proměnná prostředí neurčují identitu modelu: uveďte, na co se překládají.
zapište, na co odkazují.

Mezní datum je referenční datum plus šest kalendářních měsíců, přičemž se omezí na poslední den měsíce:
2026-12-11 dává 2027-06-11 a 2026-08-31 dává 2027-02-28. Ukázka
je přijata pouze tehdy, když datum ukončení podpory i datum vyřazení nastávají
přísně po mezním datu. Milník připadající na mezní datum znamená zamítnutí. Po
vyřazení vracejí požadavky na model `410 Gone`.

Nástroj postupuje konzervativně a při nejistotě zamítá. Zamítnutí má jeden ze dvou druhů:

| Druh | Kdy | Co může přispěvatel udělat |
|---|---|---|
| vyloučeno | Důkazy ukazují, že model nevyhovuje: jde o verzi Preview, starší, s končící podporou, zastaralou nebo vyřazenou verzi, milník spadá do sledovaného období nebo zásady aktualizace či nasazení mohou přejít na jinou verzi. | Vyberte jiný model. |
| neověřeno | Důkazy chybí, jsou zastaralé či rozporné, týkají se jiné oblasti, typu nasazení nebo verze, případně je datum pouze dolní mezí, která nenastává po mezním datu. | Doplňte důkazy, nebo nabídněte pouze místní cvičení. |

### Dolní meze a fáze

Záznam může označit datum jako dolní mez, tedy „ne dříve než“. Dolní
mez pozdější než mezní datum vyhovuje; datum, které je mu rovno nebo mu předchází, se považuje za neověřené, protože
není známo, zda skutečné datum nastane později. Dolní meze jsou povoleny pouze tehdy, když
záznam uvádí `cloud` jako `public` a `fine_tuned` jako `false`. Zda
se vydavatel řídí výjimečným životním cyklem, je na rozhodnutí kontrolujícího, nikoli
nástroje.

Dolní mez neodvozujte pouze výpočtem podle zásad. Zveřejněné datum
vyřazení `gpt-5.2` verze `2025-12-11` je 2027-06-08, tedy tři dny před
datem verze plus 18 měsíců (2027-06-11), proto může být datum vypočítané podle
zásad pozdější než skutečné datum. Dolní mez zaznamenejte pouze tehdy, když ji
zaručuje dokument, a v důkazech tento dokument uveďte.

Pouze `GenerallyAvailable` (nebo `GA`) vyhoví. Rozhraní Models API může také vrátit
`Stable`, což předběžná kontrola považuje za neověřené: ověřte fázi v harmonogramu
vyřazení a jako důkaz zaznamenejte `GenerallyAvailable` .

### Vstupy

Dva soubory JSON. Ukázkové soubory ve složce `fixtures/lifecycle/` zobrazují všechna pole.

Inventář je objekt se seznamem `samples` položek (lze použít i prostý seznam), přičemž každá položka odpovídá jedné
dodávané ukázce:

| Pole | Význam |
|---|---|
| `sample_path` | Soubor poznámkového bloku, skriptu nebo lekce, který model používá. |
| `publisher` | Volitelné. Vydavatel modelu. |
| `model` | Název modelu podle označení vydavatele. |
| `version` | Přesná kontrolovaná verze. `latest`, `default`, `auto` a prázdná hodnota jsou zamítnuty. |
| `location` | Oblast Azure, ve které je nasazení umístěno. |
| `deployment_type` | Skladová položka nasazení, například `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` je rovněž přijata). Zásady, které mohou přesunout nasazení na jinou verzi, jsou zamítnuty. |
| `resolved_version` | Volitelné. Verze, kterou nasazení právě obsluhuje. Hodnota odlišná od `version` je zamítnuta jako přesunutý alias. |
| `dependencies` | Volitelné. Skryté závislosti, každá s polem `role` a stejnými poli n-tice, například model hodnotitele. |

Data životního cyklu jsou objekt se seznamem `records` položek (lze použít i prostý seznam)
a `authenticated`:

| Pole | Význam |
|---|---|
| `model`, `version`, `location`, `deployment_type` | N-tice popsaná záznamem. Záznam pro jinou oblast nebo typ nasazení není důkazem pro tuto položku. |
| `cloud`, `fine_tuned` | Pro povolení dolní meze jsou potřeba obě hodnoty: `public` a `false`. |
| `stage` | `GenerallyAvailable` nebo `GA` vyhoví. `Preview` a `Legacy` jsou vyloučeny, stejně jako `Deprecating`, `Deprecated` a `Retired`. |
| `deprecation_date`, `retirement_date` | Datum, například `2027-06-08` nebo datum a čas. Chybějící či neplatná hodnota se považuje za neověřenou. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` pokud je datum pouze dolní mezí. |
| `deprecation_evidence`, `retirement_evidence` | Text uvádějící původ každého data. Povinné. |
| `sources` | Alespoň jeden zdroj: odkaz na dokumentaci nebo spuštěný příkaz. |
| `checked_utc` | Datum UTC, kdy byla data načtena. Kontrola starší o více než jeden kalendářní měsíc vůči referenčnímu datu je zastaralá. |
| `authenticated` | Deklaruje se samo: předběžná kontrola to nemůže ověřit. `false` znamená, že data byla exportována bez přihlášení; nejde o důkaz a běh má stav NEPROVEDENO. |

### Spuštění

Zadejte `--reference-date` a výstup bude každý den stejný; vynechte jej
chcete-li použít dnešní datum v UTC.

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

Regresní inventář obsahuje `gpt-5.2` verzi `2025-12-11`, `gpt-4o-mini`
verzi `2024-07-18` a model Mistral, jehož datum ukončení podpory je uvedeno pouze v poznámce pod čarou k
harmonogramu. Všechny tři jsou k tomuto datu zamítnuty:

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

Data exportovaná bez přihlášení nejsou důkazem. Běh má stav NEPROVEDENO
a neprovádí žádné síťové požadavky:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Chcete-li zkontrolovat vlastní ukázky, nasměrujte stejný příkaz na vlastní soubory:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Prázdný inventář, chybějící či nečitelný soubor a soubor životního cyklu bez
záznamů mají také stav NEPROVEDENO, protože nebylo nic zkontrolováno.

### Čtení výsledku

Každá ukázka dostane jeden záznam kontroly v seznamu JSON `review_records` . Zkopírujte
záznam do žádosti o začlenění.

| Pole záznamu kontroly | Klíč JSON |
|---|---|
| Cesta k ukázce | `sample_path` |
| Model a verze | `model`, `version` a `resolved_version` |
| Umístění | `location` a `deployment_type` |
| Fáze | `stage` |
| Důkazy pro oba milníky | `deprecation.evidence` a `retirement.evidence`, každý se svým `date` a `basis` (`exact` nebo `lower_bound`) |
| Zdroje | `sources` |
| Datum kontroly v UTC | `checked_utc` |
| Kontrolující | `reviewer` |
| Mezní datum | `cutoff` |
| Rozhodnutí | `decision`, `rejection_kind` a `reasons` |
| Další kontrola | `next_review`: jeden měsíc po referenčním datu, nebo dříve, pokud se má milník brzy dostat do sledovaného období. Má ji pouze přijatá ukázka. |

Klíč nejvyšší úrovně `network_calls` má vždy hodnotu `0`. Jde o konstantu, nikoli o
měření: testy ochranných mechanismů ověřují, že žádný z nástrojů neimportuje síťový modul
a že běh neotevře žádný socket.

### Shromažďování dat pouze pro čtení

Použijte zdroje pouze pro čtení a uveďte je v poli `sources`:

- Harmonogram vyřazení modelů a zásady vyřazení na webu Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  a
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Regionální seznam modelů (Models - List, API 2024-10-01), který uvádí
  `lifecycleStatus` a `deprecation.inference`, tedy datum vyřazení:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Dotaz Azure CLI `az cognitiveservices model list --location <region>`
  načítá metadata regionálních modelů. Tvar jeho výstupu nebyl pro tento
  nástroj ověřen, proto hodnoty ručně zkopírujte do JSON a jako
  zdroj uveďte příkaz.

Podle referenční příručky oprávnění Learn vyžaduje výpis modelů oprávnění
`Microsoft.CognitiveServices/locations/models/read` a výpis nasazení
vyžaduje `Microsoft.CognitiveServices/accounts/deployments/read`. Předdefinovaná role
Čtenář má v řídicí rovině oprávnění `*/read` , takže pokrývá obojí. Toto vychází
z dokumentace; nebylo to ověřeno proti žádnému předplatnému.

Do těchto souborů nikdy nevkládejte klíče, tokeny, ID tenantů či předplatných ani koncové body.
Testy prohledávají soubory v této složce a hledají identifikátory GUID, cesty prostředků Azure a
názvy hostitelů koncových bodů, tokeny Bearer, řetězce připomínající klíče a cesty k uživatelským profilům,
ale nemohou prohledávat vaše vlastní soubory.

### Ověření sdíleného nasazení (vyučující)

Sdílené nasazení je takové, ke kterému třída přistupuje prostřednictvím připojení projektu nebo
brány. Následující kroky pouze čtou metadata:

1. Přečtěte název, verzi a vydavatele modelu nasazení (`properties.model`),
   jeho SKU (`sku.name`) a možnost upgradu (`properties.versionUpgradeOption`).
   Referenční příručka Deployments - List (API 2024-10-01) je popisuje:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Příkaz Azure CLI pro výpis nasazení zde nebyl ověřen.
2. Zapište jednu položku inventáře. `deployment_type` je název SKU. Do
   zapište verzi, kterou jste ověřili, `version` a do zapište verzi, kterou nasazení aktuálně poskytuje
   do `resolved_version`; neshoda se odmítne. Zásada upgradu musí být
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` a
   `OnceCurrentVersionExpired` může nasazení převést na jinou verzi a
   nasazení bez výslovně zadané verze získá výchozí verzi, která se může změnit.
3. Vypište skryté závislosti (hodnotitele, modely nástrojů, definice agentů,
   směrovače) jako `dependencies`.
4. Pokud je před modelem připojení k projektu nebo brána, ověřte
   oba konce a skutečnou verzi backendu. Funkční připojení neznamená schválení
   modelu.
5. Předběžnou kontrolu spusťte znovu po každé změně verze, oblasti nebo SKU, po oznámení
   poskytovatele a každý měsíc.

## Předběžná kontrola Foundry Local

### Co kontroluje

Kontroly probíhají v tomto pořadí. Python a SDK pocházejí z prostředí, kontroly katalogu ze dvou uložených katalogových souborů a sonda z živého spuštění:
Python a SDK pocházejí z prostředí, kontroly katalogu ze dvou uložených katalogových souborů a sonda z živého spuštění:

1. Python je ve verzi 3.11 až 3.14, což je rozsah připnutého SDK.
2. Nainstalované `foundry-local-sdk` je přesně připnuté vydání.
3. Alias je v katalogu. Žádný jiný model se nepoužije jako náhrada.
4. Alias a jeho varianta pro CPU pocházejí ze zdroje `Public` se stavem
   `apache-2.0` nebo `MIT` licence a u varianty pro CPU je uvedena velikost stažení. Tato
   velikost se vypíše, aby ji účastník viděl ještě před stažením.
5. Lekce s agentem vyžaduje, aby příznak volání nástrojů v katalogu měl hodnotu true. Příznak s hodnotou false
   i případ, kdy katalog příznak neuvádí, znamenají, že model není způsobilý.
6. Sonda proběhne úspěšně. Model se přijímá podle toho, co dělá, ne podle příznaku: model
   může mít příznak nastavený na true, a přesto neuspět při obousměrném volání nástroje. Lekce s chatem
   vyžaduje krátkou odpověď a lekce s agentem obousměrné volání nástroje.

Bez `--live` sondu nelze spustit, takže nejlepším výsledkem je NOT EXECUTED
(`probe_not_run`, neboli `sdk_not_installed` pokud SDK chybí). Pouze úspěšná
sonda vede k výsledku ACCEPTED. Zamítnutí má vždy přednost před důvodem NOT EXECUTED a oba
se vypíší.

Chybějící alias se zde zamítne. V lekci vyřešte alias v kódu při
spuštění a při neúspěchu ji přeskočte s jasnou zprávou; nikdy nenahrazujte jiným modelem.

### Uložení katalogu

Nástroj načítá katalog ze dvou souborů uložených z rozhraní CLI Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

První spuštění tohoto rozhraní CLI spustí službu Foundry Local a může stáhnout poskytovatele
provádění. Předběžná kontrola rozhraní CLI nikdy nespouští. Windows PowerShell 5.1
při přesměrování výstupu pomocí `>`zapisuje v UTF-16; nástroj čte pouze UTF-8 a hlásí
`catalog_unreadable` místo odhadování.

### Spuštění

Lekce s agentem používající alias, jehož příznak v katalogu má hodnotu false:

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

Kontrolované datum je dnešní datum v UTC. Na tomto počítači není Foundry Local, takže
zamítnutí se vypíše vedle důvodu NOT EXECUTED. Alias, který projde
všemi kontrolami katalogu na počítači bez Foundry Local, skončí jako NOT EXECUTED, což
nikdy neznamená neúspěch ani stažení:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python a SDK

| Python | Nainstalované SDK | Výsledek |
|---|---|---|
| 3.11 až 3.14 | `foundry-local-sdk` 2.4.1 | Pokračujte kontrolami katalogu. |
| 3.11 až 3.14 | Jakákoli jiná verze | REJECTED, `sdk_outside_pin`. |
| 3.11 až 3.14 | Žádné | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 nebo novější, případně starší než 3.11 | Cokoli | REJECTED, `python_version_unsupported`. |

Verzi SDK v lekci připněte v souboru requirements například takto:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Kola verzí 2.4.1 a 2.5.0 deklarují `Requires-Python: <3.15,>=3.11`. Bez
tohoto označení pip v Pythonu 3.15 tiše vybere starou řadu 1.2.x (Místo toho byla nalezena verze 1.2.4
nalezeno) namísto chybového ukončení. S tímto označením pip skončí s chybou. Nikdy nespouštějte
`pip install foundry-local`: tento název označuje nesouvisející zástupný balíček třetí strany.
Instalujte z balíčkového zdroje schváleného vaší organizací. Předběžná kontrola je
přísnější než pravidla pipu `==`: předběžné vydání, dodatečné vydání nebo lokální verze, například
`2.4.1+cpu` jsou `sdk_outside_pin`.

Testy ověření funkčnosti zaznamenané při výběru připnuté verze ukázaly, že oficiální tok nástroje pro počasí odpovídá správně s
při `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
a 2.4.1, zatímco SDK 2.5.0 jej odmítá. Před změnou připnuté verze spusťte
živou sondu.

### Živá sonda

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Při použití `--live` bez katalogových souborů se seznamy aliasů a variant načítají z
nainstalovaného SDK. Pokud jsou k dispozici oba katalogové soubory, katalog poskytují tyto soubory a SDK
se používá pouze pro sondu. `--cache-dir` nastaví SDK cestu k mezipaměti modelů.

- Varianta už musí být v místní mezipaměti. Varianta, která v mezipaměti není, se
  přeskočí (ve stavu NOT EXECUTED, `probe_skipped`) a nikdy se nestáhne.
- Lekce s chatem projde, pokud odpověď obsahuje 1 až 40 slov.
- Lekce s agentem projde obousměrným voláním pouze pro čtení,
  `lookup_course_topic`: model musí zavolat nástroj, použít správný název a
  platné argumenty, vyhledávání musí najít téma a závěrečná odpověď musí
  využít výsledek.
- Text chyby sondy se zkrátí na 500 znaků. Může obsahovat místní cesty, proto si
  jej před sdílením přečtěte.
- Předběžná kontrola nikdy nevolá funkce SDK, které stahují model nebo
  poskytovatele provádění, registrují model nebo spouštějí webovou službu. Test selže, pokud se
  některý z těchto názvů objeví v kódu.
- Cesta živého spuštění nebyla ověřena se skutečným SDK. Viz konec tohoto souboru.

### Životní cyklus místních modelů

Nebyly nalezeny žádné zásady životního cyklu ani vyřazování Foundry Local. V žádosti o změnu zaznamenejte „nenalezeno žádné oznámení“ spolu s datem
a zdroji, které jste ověřili, a kontrolu zopakujte před publikováním a každý měsíc.
Předběžná kontrola to za vás udělat nemůže. Může pouze zjistit, že alias opustil katalog
Předběžná kontrola to za vás udělat nemůže. Může pouze zjistit, že alias opustil katalog (`alias_missing`).

Alias `phi-3` přidá upozornění `older_family`: v nových
ukázkách dávejte přednost novější řadě. Jde o preferenci aktuálnosti, nikoli o oznámení vyřazení, a upozornění
nikdy výsledek nemění.

## Pravidla a jejich testy

Každé pravidlo, důvod NOT EXECUTED a upozornění má test pojmenovaný `test_` a jeho
kód. Ochranný test v `tests/test_guards.py` selže, pokud tyto tabulky a
kód nejsou v souladu.

### Pravidla životního cyklu

| Pravidlo | Typ | Význam | Test |
|---|---|---|---|
| `inventory_incomplete` | neověřeno | Chybí cesta ukázky, model, umístění nebo typ nasazení. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | neověřeno | Verze je prázdná nebo je nastavena na latest, default či auto; nejde o přesně ověřenou verzi. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | vyloučeno | Nasazení používá jinou verzi, než byla ověřena. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | vyloučeno | Zásada upgradu může nasazení převést na jinou verzi. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | neověřeno | Není zaznamenána žádná zásada upgradu. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | neověřeno | Pro model a verzi neexistuje záznam o životním cyklu. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | neověřeno | Záznamy se týkají jiného umístění, takže pro toto umístění neexistují žádné doklady. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | neověřeno | Záznamy se týkají jiného typu nasazení, takže pro tento typ nejsou žádné doklady. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | neověřeno | Dva záznamy stejné kombinace se neshodují ve fázi nebo datech. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | vyloučeno | Fáze je preview. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | vyloučeno | Fáze je zastaralá. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | vyloučeno | Fáze je ve vyřazování, vyřazená nebo ukončená. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | neověřeno | Fáze není obecně dostupná a nepatří mezi fáze, které předběžná kontrola zná (například Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | neověřeno | Datum ukončení podpory chybí nebo nejde o datum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | neověřeno | Chybí datum vyřazení nebo nejde o datum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | vyloučeno | Ukončení podpory nastává nejpozději v den mezní lhůty (neověřeno, pokud jde o dolní hranici data). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | vyloučeno | Vyřazení nastává nejpozději v den mezní lhůty (neověřeno, pokud jde o dolní hranici data). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | neověřeno | Dolní hranice platí pouze pro veřejný cloud a model, který není doladěný. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | neověřeno | U milníku chybí text dokládající, odkud pochází jeho datum. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | neověřeno | V záznamu není uveden žádný zdroj. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | neověřeno | Datum kontroly v UTC chybí, není platným datem nebo je pozdější než referenční datum. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | neověřeno | Kontrola je o více než jeden kalendářní měsíc starší než referenční datum. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | vyloučeno, nebo neověřeno, pokud závislost | Skrytá závislost (hodnotitel, model nástroje, definice agenta, směrovač) neprošla stejnými pravidly. | `LifecycleRuleTests.test_ineligible_dependency` |

### Životní cyklus: NOT EXECUTED

| Důvod | Typ | Význam | Test |
|---|---|---|---|
| `no_inventory` | nespuštěno | Inventář neuvádí žádnou dodanou ukázku, takže nebylo nic ověřeno. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | nespuštěno | Neexistují žádné záznamy o životním cyklu, takže nic nelze doložit. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | nespuštěno | Data životního cyklu byla exportována bez přihlášení; nejde o důkaz. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | nespuštěno | Datový soubor chybí, není ve formátu UTF-8 JSON nebo má nesprávný tvar. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Pravidla Foundry Local

| Pravidlo | Typ | Význam | Test |
|---|---|---|---|
| `python_version_unsupported` | zamítnuto | Python je mimo rozsah 3.11 až 3.14, který odpovídá připnutému SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | zamítnuto | Nainstalované foundry-local-sdk nemá přesně připnuté vydání. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | zamítnuto | Alias není v katalogu. Žádný jiný model se nepoužije jako náhrada. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | zamítnuto | Záznam aliasu nebo jeho varianta pro CPU nepochází ze zdroje Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | zamítnuto | Licence chybí nebo není apache-2.0 či MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | zamítnuto | Alias nemá variantu pro CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | zamítnuto | U varianty pro CPU není uvedena velikost stažení. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | zamítnuto | Lekce pro agenta vyžaduje volání nástrojů a příznak v katalogu je false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | zamítnuto | Lekce pro agenta vyžaduje volání nástrojů a katalog příznak neobsahuje. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | zamítnuto | Sonda byla spuštěna a model jí neprošel, bez ohledu na hodnotu příznaku. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NESPUŠTĚNO

| Důvod | Typ | Význam | Test |
|---|---|---|---|
| `sdk_not_installed` | nespuštěno | foundry-local-sdk není nainstalován, takže Foundry Local zde není k dispozici. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nespuštěno | Nebyla předána data katalogu. Předejte oba soubory katalogu nebo použijte --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nespuštěno | Soubor katalogu chybí, není ve formátu UTF-8 JSON nebo má nesprávnou strukturu. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nespuštěno | Nebyla vyžádána živá sonda. Použijte --live s variantou uloženou v mezipaměti. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nespuštěno | Varianta není v místní mezipaměti modelů; tato předběžná kontrola nic nestahuje. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nespuštěno | Nepodařilo se otevřít živé běhové prostředí. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: upozornění

| Upozornění | Typ | Význam | Test |
|---|---|---|---|
| `older_family` | upozornění | Rodina phi-3 je starší; u nových ukázek by se měla upřednostnit novější rodina. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | upozornění | Sonda byla dokončena, ale zavření SDK se nezdařilo. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Ostatní případy a jejich testy

| Případ | Test |
|---|---|
| Podložená způsobilá n-tice s oběma pozdějšími milníky je přijata | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Milník v den rozhodného data je zamítnut | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Dolní mez jeden den po rozhodném datu je přijata | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Ukázka je zamítnuta, pokud do okna spadá kterýkoli z milníků | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Rozhodné datum se posune na konec měsíce | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` verze 2025-12-11 s ukončením podpory 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` verze 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Zastarání, které je uvedeno pouze v poznámce pod čarou | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Každý testovací případ zamítnutí aktivuje vlastní pravidlo | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Ukázka je zamítnuta, pokud je již zastaralý samotný hodnoticí nástroj | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Export bez ověření je NESPUŠTĚN | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Každý výsledek životního cyklu hlásí nula síťových volání | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Lekce chatu je přijata pouze po úspěšném průchodu sondou | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Lekce pro agenta je přijata pouze po úspěšném obousměrném volání nástroje | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Počítač bez Foundry Local hlásí NESPUŠTĚNO a nic se neotevře | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Živé spuštění ponechá variantu, která není v mezipaměti, beze změny | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Testovací data

Všechna testovací data jsou offline JSON se souborem `description`. Žádné neobsahuje tenanta,
předplatné, název nasazení, klíč ani koncový bod.

| Testovací data | Obsah |
|---|---|
| `lifecycle/records.json` | Záznamy životního cyklu. Záznamy `gpt-5.2`, `gpt-4o-mini` a `mistral-document-ai-2512` obsahují hodnoty načtené z regionálního seznamu modelů a plánu ukončení podpory dne 2026-12-11 (přičemž `gpt-5.2` zastarání představuje dolní mez). Každý `example-*` záznam je SYNTETICKÝ. |
| `lifecycle/records_unauthenticated.json` | Pokus o export bez přihlášení. |
| `lifecycle/inventory_eligible.json` | SYNTETICKÉ ukázky, které jsou přijaty k 2026-12-11. |
| `lifecycle/inventory_regression.json` | Tři regresní ukázky, všechny zamítnuté k 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTETICKÉ ukázky, z nichž každá aktivuje jedno pravidlo. |
| `lifecycle/inventory_empty.json` | Žádné ukázky: NESPUŠTĚNO. |
| `foundry_local/aliases.json` | Struktura `foundry model list -o json`: devět záznamů zkopírovaných ze skutečného exportu a tři SYNTETICKÉ `example-*` záznamy pro pravidla týkající se zdroje, licence a velikosti. |
| `foundry_local/variants.json` | Struktura `foundry model list --variants -o json`, se stejným rozdělením na skutečné a SYNTETICKÉ záznamy. |
| `foundry_local/environments.json` | Pojmenované kombinace Pythonu a SDK, včetně Pythonu 3.15 a SDK 2.5.0 a 1.2.4. Jde o popisy, nikoli o skutečné interprety. |
| `foundry_local/probe_results.json` | Výsledky sondy použité jako testovací náhražky. Dvě selhání jsou zaznamenána z SDK 2.5.0; podoby úspěšného výsledku a varianty, která není v mezipaměti, jsou vytvořené. |

Cesty v inventářích jsou zástupné a nejde o soubory v tomto úložišti.
Data ve skutečných záznamech byla načtena 2026-12-11 a zastarají: před použitím pro nové rozhodnutí je
aktualizujte podle zdrojů.

## Co nebylo ověřeno

- Živá sonda Foundry Local nebyla spuštěna se skutečným SDK. Testy
  ji zkoušejí pouze s falešným SDK (`tests/_fake_sdk.py`).
- Není ověřeno, zda inicializace SDK nebo výpis jeho katalogu provádí
  síťové požadavky. Předpokládejte, že `--live` může používat síť.
- Není ověřeno, jak se katalog SDK mapuje na `Public` zdroj. V jednom
  zaznamenaném běhu SDK vypsalo 52 aliasů, zatímco CLI jich uvedlo 53, bez
  `deepseek-r1-1.5b`. Živý katalog uvádí tento alias jako `alias_missing` a export
  CLI jako `no_cpu_variant`. Oba jej zamítají.
- Podoby výstupu příkazů `az cognitiveservices model list` a příkazu, který
  vypisuje nasazení, nejsou ověřeny.
- Zaznamenaná selhání pocházejí z SDK 2.5.0, nikoli z připnuté verze 2.4.1. Sonda
  `lookup_course_topic` nebyla spuštěna ve verzi 2.4.1.
- Předpokládá se jedna varianta CPU na alias: první uvedená.
- Datum a čas bez časového posunu se považují za UTC.
- Kontrolní testy jsou varovné indikátory, nikoli důkazy. Prověřují importy a názvy, ale
  nemohou prokázat, že žádná cesta v kódu nevede k síti.
- Testy byly spuštěny pouze ve Windows, v Pythonu 3.10 až 3.15.2. Případ Pythonu 3.15
  předběžné kontroly Foundry Local se ověřuje pomocí popsaného prostředí,
  nikoli pomocí SDK ve skutečném interpretu 3.15, protože připnuté SDK
  verzi 3.15 nepodporuje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->