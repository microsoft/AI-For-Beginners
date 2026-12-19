# Predbežné kontroly modelov

Dve krátke kontroly, ktoré pomáhajú prispievateľovi preukázať datovanými dôkazmi, že
model možno použiť na lekcii. Jednu spustite pred zlúčením alebo publikovaním ukážky, ktorá závisí od modelu,
a jej výstup priložte k žiadosti o stiahnutie.

| Nástroj | Na akú otázku odpovedá | Súbor |
|---|---|---|
| Predbežná kontrola životného cyklu | Je tento cloudový model v tejto presnej verzii, oblasti a type nasadenia stále poskytovaný aj šesť kalendárnych mesiacov po dátume kontroly? | `lifecycle_preflight.py` |
| Predbežná kontrola Foundry Local | Možno tento alias Foundry Local použiť na lekcii v počítači s pripnutou verziou SDK? | `foundry_local_preflight.py` |

Oba nástroje používajú iba štandardnú knižnicu Pythonu. Každý tvorí súbor jednoduchých
funkcií, ktoré prijímajú referenčný dátum a údaje a vracajú rozhodnutie s
dôvodmi, a tiež tenké rozhranie príkazového riadka. Predbežná kontrola životného cyklu číta dva súbory JSON,
ktoré jej poskytnete, a nevykonáva žiadne sieťové volania. Predbežná kontrola Foundry Local číta
uložené súbory katalógu; iba voliteľné `--live` skúšanie používa nainštalované SDK.
Ani jeden nástroj nesťahuje model ani nespúšťa službu Foundry Local.

| Kód ukončenia | Rozhodnutie | Význam |
|---|---|---|
| 0 | PRIJATÉ | Všetky položky splnili všetky pravidlá. |
| 1 | ZAMIETNUTÉ | Aspoň jedno pravidlo položku zamietlo. |
| 2 | NEVYKONANÉ | Nič nebolo preukázané: chýbali údaje, nástroje alebo prihlásenie. Nejde o zlyhanie ani schválenie. Ak sa rozhranie príkazového riadka nedá analyzovať, ukončí sa kódom 2. |

Každý nástroj vypíše výsledok JSON na stdout a krátke zhrnutie na stderr. V
PowerShelli načítajte kód ukončenia pomocou `$LASTEXITCODE`. `--output PATH` zároveň zapíše
JSON do súboru UTF-8.

Prijatý výsledok je záznam s dátumom, nie záruka. Poskytovatelia môžu zmeniť
harmonogram, a to aj v prípade núdzového vyradenia. Pred zlúčením a publikovaním spustite predbežnú kontrolu znova,
potom každý mesiac a okamžite po oznámení o životnom cykle.
Zámerne neexistuje zoznam „bezpečných“ modelov:
dôkazom je rozhodnutie. Predbežné kontroly nekontrolujú povolenia, kvóty,
pripojenia ani podporu nástrojov pre cloudové nasadenie.

## Spustenie testov

V koreňovom adresári úložiska:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testy nevyžadujú sieť, predplatné Azure ani Foundry Local. Používajú
súbory v `fixtures/` a testovacie náhrady; zlyhajú, ak predbežná kontrola otvorí
sieťové pripojenie. Prechádzajú v Pythone 3.10, 3.11, 3.12, 3.13, 3.14 a 3.15.2
(spustenie iba v systéme Windows, 2026-12-12). Niektoré testy vytvárajú krátkodobé `scratch-*`
priečinky vedľa testovacích súborov a odstránia ich; po prerušení spustenia odstráňte všetky, ktoré zostali.
spustenie.

## Predbežná kontrola životného cyklu

### O čom rozhoduje

Pri každej publikovanej ukážke predbežná kontrola prevezme n-ticu modelu, presnej verzie,
umiestnenia, typu nasadenia a politiky aktualizácie a porovná ju so záznamom životného cyklu.
Skryté závislosti (známkovací model, model nástroja, definícia agenta alebo
smerovač) podliehajú rovnakým pravidlám a závislosť, ktorá pravidlo nesplní, spôsobí zamietnutie ukážky. Názov
nasadenia ani premenná prostredia nie sú identifikátorom modelu: zaznamenajte,
na čo sa vyriešia.

Hraničný dátum je referenčný dátum plus šesť kalendárnych mesiacov, upravený na posledný deň
mesiaca: 2026-12-11 dáva 2027-06-11 a 2026-08-31 dáva 2027-02-28. Ukážka
sa prijme iba vtedy, keď dátumy zastarania aj vyradenia sú
neskôr ako hraničný dátum. Míľnik pripadajúci na hraničný dátum sa zamietne. Po
vyradení sa požiadavky na model vracajú `410 Gone`.

Nástroj postupuje pri pochybnostiach zamietavo. Zamietnutie má jeden z dvoch druhov:

| Druh | Kedy | Čo môže prispievateľ urobiť |
|---|---|---|
| vylúčené | Dôkazy ukazujú, že model nie je vhodný: je v štádiu preview, legacy, zastarávajúci, zastaraný alebo vyradený; míľnik nastáva v rámci časového okna; prípadne politika aktualizácie alebo nasadenie môže prejsť na inú verziu. | Vyberte iný model. |
| neoverené | Dôkazy chýbajú, sú neaktuálne, protirečivé alebo sa týkajú inej oblasti, typu nasadenia či verzie, prípadne je dátum iba dolnou hranicou, ktorá nenastáva po hraničnom dátume. | Opravte dôkazy alebo ponúknite iba lokálne cvičenie. |

### Dolné hranice a štádiá

Záznam môže dátum označiť ako dolnú hranicu, čo znamená „nie skôr ako“. Dolná
hranica neskoršia než hraničný dátum vyhovuje; hranica, ktorá pripadá naň alebo je pred ním, sa považuje za neoverenú, pretože
nie je známe, či skutočný dátum nastane neskôr. Dolné hranice sú povolené iba vtedy, keď
záznam uvádza, že `cloud` je `public` a `fine_tuned` je `false`. To, či
vydavateľ dodržiava výnimočný životný cyklus, je rozhodnutím kontrolóra, nie
nástroja.

Dolnú hranicu neodvodzujte iba z výpočtu podľa politiky. Zverejnený dátum
vyradenia verzie `gpt-5.2` je `2025-12-11` 2027-06-08, teda tri dni pred
dátumom verzie plus 18 mesiacov (2027-06-11), preto dátum vypočítaný podľa
politiky môže byť neskorší než skutočný dátum. Dolnú hranicu zaznamenajte iba vtedy, keď ju
zaručuje dokument, a v dôkazoch uveďte jeho názov.

Iba `GenerallyAvailable` (alebo `GA`) vyhovuje. Rozhranie Models API môže uvádzať aj
`Stable`, ktoré predbežná kontrola považuje za neoverené: potvrďte štádium v harmonograme
vyradenia a zaznamenajte `GenerallyAvailable` spolu s dôkazmi.

### Vstupy

Dva súbory JSON. Ukážkové súbory v `fixtures/lifecycle/` zobrazujú všetky polia.

Inventár je objekt so zoznamom `samples` zoznam (funguje aj priamo uvedený zoznam), pričom jedna
položka zodpovedá každej publikovanej ukážke:

| Pole | Význam |
|---|---|
| `sample_path` | Súbor poznámkového bloku, skriptu alebo lekcie, ktorý používa model. |
| `publisher` | Voliteľné. Vydavateľ modelu. |
| `model` | Názov modelu podľa vydavateľa. |
| `version` | Presná skontrolovaná verzia. `latest`, `default`, `auto` a prázdna hodnota sa zamietajú. |
| `location` | Oblasť Azure, v ktorej je nasadenie. |
| `deployment_type` | SKU nasadenia, napríklad `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` sa tiež akceptuje). Politika, ktorá môže presunúť nasadenie na inú verziu, sa zamieta. |
| `resolved_version` | Voliteľné. Verzia, ktorú nasadenie aktuálne poskytuje. Hodnota odlišná od `version` sa zamieta ako presunutý alias. |
| `dependencies` | Voliteľné. Skryté závislosti, každá s poľom `role` a rovnakými poľami n-tice, napríklad známkovací model. |

Údaje o životnom cykle sú objektom so zoznamom `records` zoznam (funguje aj priamo uvedený zoznam)
a `authenticated`:

| Pole | Význam |
|---|---|
| `model`, `version`, `location`, `deployment_type` | N-tica, ktorú záznam opisuje. Záznam pre inú oblasť alebo typ nasadenia nie je dôkazom pre túto n-ticu. |
| `cloud`, `fine_tuned` | Na povolenie dolnej hranice sú potrebné obe hodnoty: `public` a `false`. |
| `stage` | `GenerallyAvailable` alebo `GA` vyhovuje. `Preview` a `Legacy` sa vylučujú, rovnako ako `Deprecating`, `Deprecated` a `Retired`. |
| `deprecation_date`, `retirement_date` | Dátum, napríklad `2027-06-08` alebo dátum s časom. Chýbajúca alebo neplatná hodnota sa považuje za neoverenú. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` keď je dátum iba dolnou hranicou. |
| `deprecation_evidence`, `retirement_evidence` | Text uvádzajúci, odkiaľ pochádza každý dátum. Povinné. |
| `sources` | Aspoň jeden zdroj: odkaz na dokumentáciu alebo spustený príkaz. |
| `checked_utc` | Dátum UTC, kedy boli údaje načítané. Kontrola staršia o viac než jeden kalendárny mesiac vzhľadom na referenčný dátum je neaktuálna. |
| `authenticated` | Vyhlásené samotným používateľom: predbežná kontrola to nedokáže overiť. `false` znamená, že údaje boli exportované bez prihlásenia; nejde o dôkaz a spustenie je NEVYKONANÉ. |

### Spustenie

Zadajte `--reference-date` na zachovanie rovnakého výstupu každý deň; vynechajte ho
ak chcete použiť dnešný dátum v UTC.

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

Regresný inventár obsahuje `gpt-5.2` verziu `2025-12-11`, `gpt-4o-mini`
verziu `2024-07-18` a model Mistral, ktorého zastaranie je uvedené iba v poznámke pod čiarou k
harmonogramu. Všetky tri sa v daný deň zamietnu:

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

Údaje exportované bez prihlásenia nie sú dôkazom. Spustenie je NEVYKONANÉ
a nevykoná žiadne sieťové volanie:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Ak chcete skontrolovať vlastné ukážky, zadajte rovnakému príkazu vlastné súbory:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Prázdny inventár, chýbajúci alebo nečitateľný súbor a súbor životného cyklu bez
záznamov sa tiež považujú za NEVYKONANÉ, pretože sa nič neskontrolovalo.

### Čítanie výsledku

Každá ukážka dostane v zozname JSON `review_records` jeden záznam o kontrole. Vložte
tento záznam do žiadosti o stiahnutie.

| Pole záznamu o kontrole | Kľúč JSON |
|---|---|
| Cesta k ukážke | `sample_path` |
| Model a verzia | `model`, `version` a `resolved_version` |
| Umiestnenie | `location` a `deployment_type` |
| Štádium | `stage` |
| Dôkazy pre oba míľniky | `deprecation.evidence` a `retirement.evidence`, každé s jeho `date` a `basis` (`exact` alebo `lower_bound`) |
| Zdroje | `sources` |
| Dátum kontroly v UTC | `checked_utc` |
| Kontrolór | `reviewer` |
| Hraničný dátum | `cutoff` |
| Rozhodnutie | `decision`, `rejection_kind` a `reasons` |
| Ďalšia kontrola | `next_review`: jeden mesiac po referenčnom dátume alebo skôr, keď sa míľnik blíži k vstupu do časového okna. Ďalší dátum kontroly má iba prijatá ukážka. |

Kľúč najvyššej úrovne `network_calls` má vždy hodnotu `0`. Je to konštanta, nie
meranie: ochranné testy overujú, že ani jeden nástroj neimportuje sieťový modul
a že spustenie neotvorí žiadny soket.

### Zhromažďovanie údajov iba na čítanie

Používajte zdroje iba na čítanie a uveďte ich v `sources`:

- Harmonogram vyradenia modelov a politika vyradenia v Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  a
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Regionálny zoznam modelov (Models - List, API 2024-10-01), ktorý uvádza
  `lifecycleStatus` a `deprecation.inference`, dátum vyradenia:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Dotaz Azure CLI `az cognitiveservices model list --location <region>`
  číta metadáta regionálnych modelov. Tvar jeho výstupu nebol pre tento
  nástroj overený, preto hodnoty skopírujte do súboru JSON ručne a ako zdroj
  uveďte príkaz.

Podľa referenčnej dokumentácie oprávnení Learn si vypísanie modelov vyžaduje
`Microsoft.CognitiveServices/locations/models/read` a vypísanie nasadení
vyžaduje `Microsoft.CognitiveServices/accounts/deployments/read`. Zabudovaná rola
Reader má `*/read` v riadiacej rovine, takže pokrýva oboje. Toto vychádza
z dokumentácie; nebolo to spustené voči predplatnému.

Do týchto súborov nikdy nevkladajte kľúče, tokeny, identifikátory nájomníka ani predplatného či koncové body.
Testy prehľadávajú súbory v tomto priečinku a hľadajú identifikátory GUID, cesty k prostriedkom Azure a
názvy hostiteľov koncových bodov, nosné tokeny, reťazce podobné kľúčom a cesty k používateľským profilom,
no nedokážu prehľadávať vaše vlastné súbory.

### Overenie zdieľaného nasadenia (inštruktori)

Zdieľané nasadenie je také, ku ktorému trieda pristupuje prostredníctvom pripojenia projektu alebo
brány. Tieto kroky iba čítajú metadáta:

1. Prečítajte názov modelu, verziu a vydavateľa nasadenia (`properties.model`),
   jeho SKU (`sku.name`) a možnosť aktualizácie (`properties.versionUpgradeOption`).
   Referencia Deployments - List (API 2024-10-01) ich opisuje:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Príkaz Azure CLI na vypísanie nasadení tu nebol overený.
2. Zapíšte jednu položku inventára. `deployment_type` je názov SKU. Uveďte
   verziu, ktorú ste skontrolovali, v `version` a verziu, ktorú nasadenie aktuálne poskytuje,
   do `resolved_version`; nesúlad sa odmietne. Politika aktualizácie musí byť
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` a
   `OnceCurrentVersionExpired` môže presunúť nasadenie na inú verziu a
   nasadenie bez explicitnej verzie dostane predvolenú hodnotu, ktorá sa môže zmeniť.
3. Vypíšte skryté závislosti (hodnotiace nástroje, modely nástrojov, definície agentov,
   smerovače) ako `dependencies`.
4. Ak pred modelom stojí pripojenie k projektu alebo brána, skontrolujte
   oba konce aj skutočnú verziu backendu. To, že pripojenie funguje, neznamená schválenie
   modelu.
5. Predbežnú kontrolu zopakujte po každej zmene verzie, oblasti alebo SKU, po
   oznámení poskytovateľa a každý mesiac.

## Predbežná kontrola Foundry Local

### Čo kontroluje

Kontroly prebiehajú v tomto poradí. Python a SDK pochádzajú z prostredia,
kontroly katalógu z dvoch uložených súborov katalógu a skúška z priameho spustenia:

1. Python je vo verzii 3.11 až 3.14, čo je rozsah pripnutej verzie SDK.
2. Nainštalovaný `foundry-local-sdk` je presne pripnuté vydanie.
3. Alias je v katalógu. Žiadny iný model sa nepoužije namiesto neho.
4. Alias a jeho variant CPU pochádzajú zo zdroja `Public` s licenciou
   `apache-2.0` alebo `MIT` a variant CPU uvádza veľkosť sťahovania. Táto
   veľkosť sa oznámi, aby ju študent videl ešte pred sťahovaním.
5. Lekcia s agentom vyžaduje, aby príznak volania nástrojov v katalógu mal hodnotu true. Ak má príznak hodnotu false,
   alebo ak ho katalóg neuvádza, model v oboch prípadoch nie je vhodný.
6. Skúška musí prejsť. Model sa prijíma podľa toho, čo dokáže, nie podľa príznaku: model
   môže uvádzať príznak true a napriek tomu zlyhať pri výmene s nástrojom. Lekcia s chatom
   vyžaduje krátku odpoveď a lekcia s agentom výmenu s nástrojom.

Bez `--live` skúška nie je možná, takže najlepší výsledok je NOT EXECUTED
(`probe_not_run`, alebo `sdk_not_installed` ak chýba SDK). Iba úspešne prejdená
skúška má výsledok ACCEPTED. Zamietnutie má vždy prednosť pred dôvodom NOT EXECUTED a zobrazia sa oba
dôvody.

Chýbajúci alias sa tu považuje za zamietnutie. V lekcii vyriešte alias v kóde až
pri spustení a preskočte ho so zrozumiteľnou správou; nikdy ho nenahrádzajte iným modelom.

### Uloženie katalógu

Nástroj načítava katalóg z dvoch súborov uložených z rozhrania Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Pri prvom spustení toto rozhranie CLI spustí službu Foundry Local a môže stiahnuť
poskytovateľov vykonávania. Predbežná kontrola nikdy nespúšťa CLI. Windows PowerShell 5.1
pri presmerovaní výstupu pomocou `>`zapisuje v UTF-16; nástroj číta iba UTF-8 a oznámi
`catalog_unreadable` namiesto hádania.

### Spustenie

Lekcia s agentom pri aliase, ktorého príznak v katalógu má hodnotu false:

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

Dátum kontroly je dnešný dátum v UTC. Na tomto počítači nie je Foundry Local, preto
sa zamietnutie zobrazuje vedľa dôvodu NOT EXECUTED. Alias, ktorý prejde
všetkými kontrolami katalógu na počítači bez Foundry Local, má výsledok NOT EXECUTED, čo
nikdy neznamená zlyhanie ani stiahnutie:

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

| Python | Nainštalované SDK | Výsledok |
|---|---|---|
| 3.11 až 3.14 | `foundry-local-sdk` 2.4.1 | Pokračujte kontrolami katalógu. |
| 3.11 až 3.14 | Ľubovoľná iná verzia | REJECTED, `sdk_outside_pin`. |
| 3.11 až 3.14 | Žiadne | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 alebo novšia verzia, prípadne staršia ako 3.11 | Ľubovoľná | REJECTED, `python_version_unsupported`. |

Vo výučbovej lekcii pripnite SDK v súbore requirements takto:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Kolieska verzií 2.4.1 a 2.5.0 deklarujú `Requires-Python: <3.15,>=3.11`. Bez značky
pip v Pythone 3.15 potichu vyrieši závislosť na starý rad 1.2.x (Namiesto zlyhania sa
použila) verzia 1.2.4. So značkou pip zlyhá s jasnou chybou. Nikdy nespúšťajte
`pip install foundry-local`: tento názov je nesúvisiaci zástupný balík tretej strany.
Inštalujte z balíkového zdroja schváleného vašou organizáciou. Predbežná kontrola je
prísnejšia než pravidlá pip pre `==`: predbežné vydanie, následné vydanie ani lokálna verzia, napríklad
`2.4.1+cpu` , nie je `sdk_outside_pin`.

Pri testoch zaznamenaných pri výbere pripnutej verzie odpovedal oficiálny tok nástroja na počasie správne
pomocou `qwen2.5-0.5b` pri SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
a 2.4.1, zatiaľ čo SDK 2.5.0 ho odmietlo. Pred zmenou pripnutej verzie spustite
živú skúšku.

### Živá skúška

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Ak je k dispozícii `--live` a nie sú k dispozícii súbory katalógu, zoznamy aliasov a variantov pochádzajú z
nainštalovaného SDK. Ak sú k dispozícii oba súbory katalógu, katalóg určujú tieto súbory a SDK
sa používa iba na skúšku. `--cache-dir` nasmeruje SDK na vyrovnávaciu pamäť modelov.

- Variant už musí byť v miestnej vyrovnávacej pamäti. Variant, ktorý v nej nie je, sa
  preskočí (s výsledkom NOT EXECUTED `probe_skipped`) a nikdy sa nestiahne.
- Lekcia s chatom prejde, ak odpoveď obsahuje 1 až 40 slov.
- Lekcia s agentom prejde, ak sa uskutoční výmena s nástrojom iba na čítanie,
  `lookup_course_topic`: model musí zavolať nástroj, použiť správny názov a
  platné argumenty, vyhľadávanie musí nájsť tému a záverečná odpoveď musí
  použiť výsledok.
- Text chyby skúšky sa skráti na 500 znakov. Môže obsahovať miestne cesty, preto
  si ho pred zdieľaním prečítajte.
- Predbežná kontrola nikdy nevolá funkcie SDK, ktoré sťahujú model alebo
  poskytovateľov vykonávania, registrujú model alebo spúšťajú webovú službu. Test zlyhá, ak sa
  v kóde objaví niektorý z týchto názvov.
- Živá cesta nebola spustená so skutočným SDK. Pozrite si koniec tohto súboru.

### Životný cyklus miestnych modelov

Nenašli sa žiadne pravidlá životného cyklu ani ukončovania podpory pre Foundry Local. V žiadosti o začlenenie zmien zaznamenajte „nenašlo sa žiadne oznámenie“
spolu s dátumom a zdrojmi, ktoré ste skontrolovali, a kontrolu zopakujte pred publikovaním a každý mesiac.
Predbežná kontrola to nemôže urobiť za vás.
Dokáže iba zistiť, že alias už v katalógu nie je (`alias_missing`).

Alias `phi-3` pridáva upozornenie `older_family`: v nových
ukážkach uprednostnite novšiu rodinu. Ide o uprednostnenie aktuálnosti, nie o oznámenie ukončenia podpory, a upozornenie
nikdy nemení rozhodnutie.

## Pravidlá a ich testy

Každé pravidlo, dôvod NOT EXECUTED a upozornenie má pomenovaný test `test_` a svoj
kód. Ochranný test v `tests/test_guards.py` zlyhá, ak sa tieto tabuľky nezhodujú s
kódom.

### Pravidlá životného cyklu

| Pravidlo | Typ | Význam | Test |
|---|---|---|---|
| `inventory_incomplete` | neoverené | Chýba ukážková cesta, model, umiestnenie alebo typ nasadenia. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | neoverené | Verzia je prázdna, latest, default alebo auto, nejde teda o presnú skontrolovanú verziu. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | vylúčené | Nasadenie sa vyrieši na inú verziu, než bola skontrolovaná. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | vylúčené | Politika aktualizácie môže presunúť nasadenie na inú verziu. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | neoverené | Politika aktualizácie nie je zaznamenaná. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | neoverené | Pre daný model a verziu neexistuje záznam životného cyklu. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | neoverené | Záznamy sa týkajú iného umiestnenia, takže pre toto umiestnenie nie sú k dispozícii žiadne dôkazy. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | neoverené | Záznamy sa týkajú iného typu nasadenia, takže pre tento typ nie sú k dispozícii žiadne dôkazy. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | neoverené | Dva záznamy s rovnakou kombináciou hodnôt si odporujú v etape alebo dátumoch. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | vylúčené | Etapa je ukážková. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | vylúčené | Etapa je zastaraná. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | vylúčené | Etapa je vo fáze ukončovania podpory, podpora bola ukončená alebo model bol vyradený. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | neoverené | Etapa nie je všeobecne dostupná a nie je jednou z etáp, ktoré predbežná kontrola pozná (napríklad Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | neoverené | Chýba dátum ukončenia podpory alebo nejde o platný dátum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | neoverené | Chýba dátum vyradenia alebo nejde o platný dátum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | vylúčené | Ukončenie podpory nastáva v deň hraničného dátumu alebo pred ním (neoverené, ak je dátum dolnou hranicou). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | vylúčené | Vyradenie nastáva v deň hraničného dátumu alebo pred ním (neoverené, ak je dátum dolnou hranicou). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | neoverené | Dolná hranica je platná iba pre verejný cloud a model, ktorý nie je doladený. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | neoverené | K míľniku nie je pripojený text s dôkazom o pôvode dátumu. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | neoverené | V zázname nie je uvedený žiadny zdroj. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | neoverené | Chýba dátum kontroly v UTC, nejde o platný dátum alebo je neskorší než referenčný dátum. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | neoverené | Kontrola je o viac než jeden kalendárny mesiac staršia než referenčný dátum. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | vylúčené alebo neoverené, ak je závislosť | Skrytá závislosť (hodnotiaci nástroj, model nástroja, definícia agenta, smerovač) neprešla rovnakými pravidlami. | `LifecycleRuleTests.test_ineligible_dependency` |

### Životný cyklus: NOT EXECUTED

| Dôvod | Typ | Význam | Test |
|---|---|---|---|
| `no_inventory` | nevykonané | V inventári nie je uvedená žiadna dodaná ukážka, takže sa nič nekontrolovalo. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | nevykonané | Neexistujú žiadne záznamy životného cyklu, takže nemožno doložiť žiadne skutočnosti. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | nevykonané | Údaje o životnom cykle boli exportované bez prihlásenia; nejde o dôkaz. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | nevykonané | Dátový súbor chýba, nie je vo formáte UTF-8 JSON alebo má nesprávnu štruktúru. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Pravidlá Foundry Local

| Pravidlo | Typ | Význam | Test |
|---|---|---|---|
| `python_version_unsupported` | zamietnuté | Python je mimo rozsahu 3.11 až 3.14, ktorý podporuje pripnutá verzia SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | zamietnuté | Nainštalované foundry-local-sdk nemá presne pripnutú verziu. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | zamietnuté | Alias nie je v katalógu. Žiadny iný model sa nepoužije namiesto neho. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | zamietnuté | Záznam aliasu alebo jeho variant CPU nepochádza z verejného zdroja Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | zamietnuté | Chýba licencia alebo nejde o apache-2.0 či MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | zamietnuté | Alias nemá variant CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | zamietnuté | Variant CPU neuvádza veľkosť sťahovania. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | zamietnuté | Lekcia agenta vyžaduje volanie nástrojov a príznak katalógu je false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | zamietnuté | Lekcia agenta vyžaduje volanie nástrojov a katalóg príznak neobsahuje. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | zamietnuté | Test sa spustil a model ním neprešiel bez ohľadu na hodnotu príznaku. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NESPUSTENÉ

| Dôvod | Typ | Význam | Test |
|---|---|---|---|
| `sdk_not_installed` | nespustené | Balík foundry-local-sdk nie je nainštalovaný, takže Foundry Local tu nie je k dispozícii. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nespustené | Neboli poskytnuté údaje katalógu. Zadajte oba súbory katalógu alebo použite --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nespustené | Chýba súbor katalógu, nejde o UTF-8 JSON alebo má nesprávny tvar. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nespustené | Nebola vyžiadaná živá kontrola. Zadajte --live s variantom uloženým vo vyrovnávacej pamäti. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nespustené | Variant nie je v miestnej vyrovnávacej pamäti modelov; táto predbežná kontrola nič nesťahuje. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nespustené | Nepodarilo sa otvoriť živé runtime prostredie. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: upozornenia

| Upozornenie | Typ | Význam | Test |
|---|---|---|---|
| `older_family` | upozornenie | Rodina phi-3 je staršia; v nových ukážkach by sa mala uprednostniť novšia rodina. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | upozornenie | Test sa dokončil, ale zatvorenie SDK zlyhalo. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Ďalšie prípady a ich testy

| Prípad | Test |
|---|---|
| Prijme sa doložená oprávnená kombinácia, pri ktorej sú oba míľniky neskoršie | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Míľnik pripadajúci na hraničný dátum sa zamietne | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Prijme sa dolná hranica jeden deň po hraničnom dátume | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Vzorku zamietne ktorýkoľvek míľnik v rámci časového okna | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Hraničný dátum sa ohraničí posledným dňom mesiaca | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` verzia 2025-12-11 s ukončením podpory 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` verzia 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Zastaranie uvedené iba v poznámke pod čiarou | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Každý testovací prípad zamietnutia aktivuje vlastné pravidlo | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Vzorka sa zamietne, ak je hodnotiaci nástroj už zastaraný | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Export bez autentifikácie je NESPUSTENÝ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Každý výsledok životného cyklu uvádza nula sieťových volaní | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Lekcia chatu sa prijme až po úspešnom teste | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Lekcia agenta sa prijme až po úspešnom obojstrannom volaní nástroja | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Na počítači bez Foundry Local sa nič NESPUSTÍ ani neotvorí | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Živé spustenie ponechá variant, ktorý nie je vo vyrovnávacej pamäti, bez zmeny | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Testovacie dáta

Všetky testovacie dáta sú offline súbory JSON s `description`. Žiadne z nich neobsahujú tenanta,
predplatné, názov nasadenia, kľúč ani koncový bod.

| Testovací súbor | Obsah |
|---|---|
| `lifecycle/records.json` | Záznamy životného cyklu. Súbor `gpt-5.2`, `gpt-4o-mini` a `mistral-document-ai-2512` obsahujú hodnoty načítané zo zoznamu regionálnych modelov a harmonogramu ukončenia podpory z 2026-12-11 (pričom `gpt-5.2` zastaranie predstavuje dolnú hranicu). Každý `example-*` záznam je SYNTHETIC. |
| `lifecycle/records_unauthenticated.json` | Pokus o export bez prihlásenia. |
| `lifecycle/inventory_eligible.json` | SYNTHETIC vzorky, ktoré sa prijímajú k 2026-12-11. |
| `lifecycle/inventory_regression.json` | Tri regresné vzorky, všetky zamietnuté k 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTHETIC vzorky, z ktorých každá aktivuje jedno pravidlo. |
| `lifecycle/inventory_empty.json` | Žiadne vzorky: NESPUSTENÉ. |
| `foundry_local/aliases.json` | Štruktúra súboru `foundry model list -o json`: deväť záznamov skopírovaných zo skutočného exportu a tri SYNTHETIC `example-*` záznamy pre pravidlá zdroja, licencie a veľkosti. |
| `foundry_local/variants.json` | Štruktúra súboru `foundry model list --variants -o json`, s rovnakým rozdelením na skutočné a SYNTHETIC záznamy. |
| `foundry_local/environments.json` | Pomenované kombinácie Pythonu a SDK vrátane Pythonu 3.15 a SDK verzií 2.5.0 a 1.2.4. Ide o opisy, nie o skutočné interpretre. |
| `foundry_local/probe_results.json` | Výsledky testov slúžiace ako náhrady. Dve zlyhania sú zaznamenané z SDK 2.5.0; úspešné výsledky a prípady, keď variant nie je vo vyrovnávacej pamäti, sú vytvorené. |

Cesty v inventároch sú zástupné a neoznačujú súbory v tomto repozitári.
Dátumy v skutočných záznamoch boli načítané 2026-12-11 a časom zastarajú: obnovte
ich zo zdrojov, skôr než sa na ne spoľahnete pri novom rozhodnutí.

## Čo nebolo overené

- Živá kontrola Foundry Local nebola spustená so skutočným SDK. Testy
  ju vykonávajú iba prostredníctvom falošného SDK (`tests/_fake_sdk.py`).
- Nie je overené, či inicializácia SDK alebo výpis jeho katalógu spôsobuje
  sieťové požiadavky. Predpokladajte, že `--live` môže používať sieť.
- Nie je overené, ako sa katalóg SDK mapuje na `Public` zdroj. V jednom
  zaznamenanom spustení SDK vypísalo 52 aliasov, kým CLI ich vypísalo 53, bez
  `deepseek-r1-1.5b`. Živý katalóg uvádza tento alias ako `alias_missing` a export z
  CLI ako `no_cpu_variant`. Obe možnosti sa zamietajú.
- Výstupné tvary príkazov `az cognitiveservices model list` a príkazu, ktorý
  vypisuje nasadenia, nie sú overené.
- Zaznamenané zlyhania používajú SDK 2.5.0, nie pripnutú verziu 2.4.1. Kontrola
  `lookup_course_topic` nebola spustená vo verzii 2.4.1.
- Predpokladá sa jeden variant CPU na alias: prvý v zozname.
- Dátum a čas bez časového posunu sa interpretuje ako UTC.
- Kontrolné testy sú varovné signály, nie dôkazy. Skúmajú importy a názvy a
  nedokážu preukázať, že žiadna cesta v kóde nevedie k sieti.
- Testy sa spúšťali iba v systéme Windows, v Pythone 3.10 až 3.15.2. Prípad Pythonu 3.15
  pri predbežnej kontrole Foundry Local sa overuje pomocou opísaného prostredia,
  nie pomocou SDK v skutočnom interpretri 3.15, pretože pripnuté SDK
  nepodporuje verziu 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->