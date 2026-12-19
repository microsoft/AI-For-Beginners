# Verificări preliminare ale modelelor

Două verificări simple care ajută un contribuitor să demonstreze, cu dovezi datate, că un
model poate fi folosit într-o lecție. Rulați una înainte ca un exemplu care depinde de un model
să fie integrat sau publicat și păstrați rezultatul împreună cu cererea de integrare.

| Instrument | La ce întrebare răspunde | Fișier |
|---|---|---|
| Verificare preliminară a ciclului de viață | Acest model cloud, la această versiune, regiune și tip de implementare exacte, va mai fi furnizat la șase luni calendaristice după data evaluării? | `lifecycle_preflight.py` |
| Verificare preliminară Foundry Local | Poate fi folosit acest alias Foundry Local într-o lecție pe o mașină cu SDK-ul fixat? | `foundry_local_preflight.py` |

Ambele instrumente folosesc doar biblioteca standard Python. Fiecare este un set de
funcții simple care primesc o dată de referință și date și returnează o decizie cu
motive, plus o interfață minimală în linia de comandă. Verificarea preliminară a ciclului de viață citește două fișiere JSON
pe care i le furnizați și nu face nicio solicitare de rețea. Verificarea preliminară Foundry Local citește
fișiere de catalog salvate; numai verificarea opțională `--live` folosește SDK-ul instalat.
Niciunul dintre instrumente nu descarcă un model și nu pornește serviciul Foundry Local.

| Cod de ieșire | Decizie | Semnificație |
|---|---|---|
| 0 | ACCEPTAT | Fiecare element a trecut toate regulile. |
| 1 | RESPINS | Cel puțin o regulă a respins un element. |
| 2 | NEEXECUTAT | Nu s-a demonstrat nimic: nu au existat date, instrumente sau autentificare. Aceasta nu este nici o eroare, nici o aprobare. O linie de comandă care nu poate fi analizată se încheie, de asemenea, cu codul 2. |

Fiecare instrument afișează rezultatul JSON la stdout și un scurt rezumat la stderr. În
PowerShell, citiți codul de ieșire cu `$LASTEXITCODE`. `--output PATH` scrie, de asemenea,
JSON-ul într-un fișier UTF-8.

Un rezultat acceptat este o înregistrare datată, nu o garanție. Furnizorii pot modifica un
calendar, inclusiv prin retragere de urgență. Rulați din nou verificarea preliminară
înainte de integrare și înainte de publicare, apoi lunar și imediat
după o notificare privind ciclul de viață. În mod deliberat, nu există o listă de modele „sigure”:
dovada este decizia. Verificările preliminare nu verifică permisiunile, cotele,
conexiunile sau compatibilitatea implementării cloud cu instrumentele.

## Rularea testelor

Din rădăcina depozitului:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testele nu necesită rețea, abonament Azure sau Foundry Local. Folosesc
fișierele din `fixtures/` și obiecte de simulare și eșuează dacă o verificare preliminară deschide o
conexiune de rețea. Trec cu Python 3.10, 3.11, 3.12, 3.13, 3.14 și 3.15.2
(rulate numai pe Windows, la 2026-12-12). Unele teste creează temporar `scratch-*`
dosare lângă fișierele de test și le șterg; eliminați-le pe cele rămase după o
rulare întreruptă.

## Verificare preliminară a ciclului de viață

### Ce decide

Pentru fiecare exemplu livrat, verificarea preliminară ia tuplul format din model, versiunea exactă,
locație, tipul implementării și politica de upgrade și îl verifică în raport cu o înregistrare
a ciclului de viață. Dependențele ascunse (un model pentru evaluare, un model de instrument, o definiție de agent sau un
router) sunt supuse acelorași reguli, iar o dependență care nu trece respinge exemplul. Un
nume de implementare sau o variabilă de mediu nu identifică un model: notați
la ce se rezolvă.

Data-limită este data de referință plus șase luni calendaristice, ajustată la ultima zi
a lunii: 2026-12-11 dă 2027-06-11, iar 2026-08-31 dă 2027-02-28. Un
exemplu este acceptat numai când atât deprecierea, cât și
retragerea au date strict ulterioare datei-limită. Un reper care coincide cu data-limită este respins. După
retragere, solicitările către model returnează `410 Gone`.

Instrumentul eșuează în mod sigur. Respingerea este de unul dintre două tipuri:

| Tip | Când | Ce poate face contribuitorul |
|---|---|---|
| exclus | Dovezile arată că modelul nu este potrivit: etapă de previzualizare, veche, în curs de depreciere, depreciată sau retrasă, un reper în intervalul analizat ori o politică de upgrade sau o implementare care poate ajunge la altă versiune. | Alegeți alt model. |
| neverificat | Dovezile lipsesc, sunt învechite, contradictorii sau se referă la altă regiune, alt tip de implementare ori altă versiune, sau data este doar o limită inferioară care nu este ulterioară datei-limită. | Corectați dovezile sau propuneți doar exercițiul local. |

### Limite inferioare și etape

O înregistrare poate marca o dată drept limită inferioară, adică „nu mai devreme de”. O limită inferioară
ulterioară datei-limită trece verificarea; una egală cu aceasta sau anterioară este neverificată, deoarece
nu se știe dacă data reală este ulterioară. Limitele inferioare sunt permise numai când
înregistrarea indică `cloud` este `public` și `fine_tuned` este `false`. Dacă
editorul respectă un ciclu de viață excepțional ține de decizia evaluatorului, nu de
instrument.

Nu deduceți o limită inferioară doar din calculele politicii. Data publicată pentru
retragerea `gpt-5.2` versiunii `2025-12-11` este 2027-06-08, cu trei zile înainte de
data versiunii plus 18 luni (2027-06-11), așadar o dată calculată pe baza
politicii poate fi ulterioară datei reale. Înregistrați o limită inferioară numai când un
document o garantează și menționați documentul respectiv în dovezi.

Numai `GenerallyAvailable` (sau `GA`) trece verificarea. API-ul Models poate raporta și
`Stable`, pe care verificarea preliminară îl tratează drept neverificat: confirmați etapa în calendarul de
retragere și înregistrați `GenerallyAvailable` împreună cu dovezile.

### Date de intrare

Două fișiere JSON. Datele de test din `fixtures/lifecycle/` arată toate câmpurile.

Inventarul este un obiect cu o `samples` listă (și este acceptată și o listă simplă), cu câte o
înregistrare pentru fiecare exemplu livrat:

| Câmp | Semnificație |
|---|---|
| `sample_path` | Fișierul notebook, script sau lecție care folosește modelul. |
| `publisher` | Opțional. Editorul modelului. |
| `model` | Numele modelului, așa cum îl publică furnizorul. |
| `version` | Versiunea exactă evaluată. `latest`, `default`, `auto` și o valoare goală sunt respinse. |
| `location` | Regiunea Azure a implementării. |
| `deployment_type` | SKU-ul implementării, de exemplu `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` este acceptat și). O politică ce poate muta implementarea la altă versiune este respinsă. |
| `resolved_version` | Opțional. Versiunea furnizată în prezent de implementare. O valoare diferită de `version` este respinsă ca alias mutat. |
| `dependencies` | Opțional. Dependențe ascunse, fiecare cu un `role` și aceleași câmpuri de tuplu, de exemplu un model pentru evaluare. |

Datele despre ciclul de viață sunt un obiect cu o `records` listă (și este acceptată și o listă simplă)
și `authenticated`:

| Câmp | Semnificație |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tuplul descris de înregistrare. O înregistrare pentru altă regiune sau alt tip de implementare nu este o dovadă pentru aceasta. |
| `cloud`, `fine_tuned` | Ambele sunt necesare pentru a permite o limită inferioară: `public` și `false`. |
| `stage` | `GenerallyAvailable` sau `GA` trece verificarea. `Preview` și `Legacy` sunt excluse, la fel ca `Deprecating`, `Deprecated` și `Retired`. |
| `deprecation_date`, `retirement_date` | O dată precum `2027-06-08` sau o dată și o oră. O valoare lipsă sau nevalidă este neverificată. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` când data este doar o limită inferioară. |
| `deprecation_evidence`, `retirement_evidence` | Text care indică proveniența fiecărei date. Obligatoriu. |
| `sources` | Cel puțin o sursă: un link către documentație sau comanda executată. |
| `checked_utc` | Data UTC la care au fost citite datele. O verificare mai veche cu peste o lună calendaristică decât data de referință este învechită. |
| `authenticated` | Declarat de utilizator: verificarea preliminară nu îl poate verifica. `false` înseamnă că datele au fost exportate fără autentificare; nu sunt dovezi, iar rularea este NEEXECUTATĂ. |

### Rulați verificarea

Transmiteți `--reference-date` pentru a păstra același rezultat în fiecare zi; omiteți-l
pentru a folosi data UTC de astăzi.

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

Inventarul de regresie conține `gpt-5.2` versiunea `2025-12-11`, `gpt-4o-mini`
versiunea `2024-07-18` și un model Mistral a cărui depreciere este menționată doar într-o notă de subsol a
calendarului. Toate trei sunt respinse la acea dată:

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

Datele exportate fără autentificare nu sunt dovezi. Rularea este NE
EXECUTATĂ și nu face nicio solicitare de rețea:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Pentru a evalua propriile exemple, indicați aceleași fișiere în comandă:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Un inventar gol, un fișier lipsă sau ilizibil și un fișier privind ciclul de viață fără
înregistrări sunt, de asemenea, NEEXECUTATE, deoarece nu s-a verificat nimic.

### Interpretarea rezultatului

Fiecare exemplu primește o înregistrare de evaluare în lista JSON `review_records` . Lipiți
înregistrarea în cererea de integrare.

| Câmpul înregistrării de evaluare | Cheie JSON |
|---|---|
| Calea exemplului | `sample_path` |
| Model și versiune | `model`, `version` și `resolved_version` |
| Locație | `location` și `deployment_type` |
| Etapă | `stage` |
| Dovezi pentru ambele repere | `deprecation.evidence` și `retirement.evidence`, fiecare cu propriul `date` și `basis` (`exact` sau `lower_bound`) |
| Surse | `sources` |
| Data verificării UTC | `checked_utc` |
| Evaluator | `reviewer` |
| Data-limită | `cutoff` |
| Decizie | `decision`, `rejection_kind` și `reasons` |
| Următoarea evaluare | `next_review`: la o lună după data de referință sau mai devreme, dacă un reper urmează să intre în interval. Numai un exemplu acceptat are o astfel de dată. |

Cheia de nivel superior `network_calls` este întotdeauna `0`. Este o constantă, nu o
măsurătoare: testele de protecție verifică faptul că niciunul dintre instrumente nu importă un modul de rețea
și că o rulare nu deschide niciun socket.

### Colectarea datelor în mod doar-citire

Folosiți surse doar pentru citire și menționați-le în `sources`:

- Calendarul de retragere a modelelor și politica de retragere din Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  și
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Lista regională de modele (Models - List, API 2024-10-01), care raportează
  `lifecycleStatus` și `deprecation.inference`, data retragerii:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Interogarea Azure CLI `az cognitiveservices model list --location <region>`
  citește metadatele modelelor regionale. Formatul rezultatului nu a fost verificat pentru acest
  instrument, așadar copiați manual valorile în JSON și menționați comanda ca
  sursă.

Conform referinței de permisiuni Learn, listarea modelelor necesită
`Microsoft.CognitiveServices/locations/models/read` iar listarea implementărilor
necesită `Microsoft.CognitiveServices/accounts/deployments/read`. Rolul încorporat
Reader are `*/read` pe planul de control, deci le acoperă pe ambele. Aceste informații provin
din documentație; nu au fost verificate într-un abonament.

Nu includeți niciodată chei, tokenuri, ID-uri de entitate găzduită sau de abonament ori puncte finale în aceste fișiere.
Testele scanează fișierele din acest dosar pentru GUID-uri, căi de resurse Azure și
nume de gazde ale punctelor finale, tokenuri bearer, șiruri care par a fi chei și căi către profiluri de utilizator,
dar nu vă pot scana propriile fișiere.

### Validarea unei implementări partajate (instructori)

O implementare partajată este una la care o clasă se conectează printr-o conexiune de proiect sau
un gateway. Acești pași citesc doar metadatele:

1. Citiți numele modelului, versiunea și editorul implementării (`properties.model`),
   SKU-ul său (`sku.name`) și opțiunea sa de upgrade (`properties.versionUpgradeOption`).
   Referința Deployments - List (API 2024-10-01) le descrie:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Comanda Azure CLI pentru listarea implementărilor nu a fost verificată aici.
2. Scrieți o singură înregistrare de inventar. `deployment_type` este numele SKU-ului. Introduceți
   versiunea verificată în `version` și versiunea pe care implementarea o servește acum
   în `resolved_version`; o neconcordanță este respinsă. Politica de upgrade trebuie să fie
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` iar
   `OnceCurrentVersionExpired` poate muta implementarea la o altă versiune, iar
   o implementare fără o versiune explicită primește o valoare implicită care se poate schimba.
3. Enumerați dependențele ascunse (evaluatoare, modele de instrumente, definiții de agenți,
   routere) ca `dependencies`.
4. Când o conexiune de proiect sau un gateway se află înaintea modelului, verificați
   ambele capete și versiunea reală a backendului. O conexiune funcțională nu înseamnă că modelul este
   aprobat.
5. Rulați din nou verificarea preliminară după orice modificare de versiune, regiune sau SKU, după o
   notificare a furnizorului și lunar.

## Verificare preliminară Foundry Local

### Ce verifică

Verificările se execută în această ordine. Python și SDK-ul provin din mediul de lucru, verificările catalogului din două fișiere de catalog salvate, iar testul de probă dintr-o rulare live:
Verificările catalogului provin din două fișiere de catalog salvate, iar testul de probă dintr-o rulare live:

1. Python este versiunea 3.11–3.14, intervalul SDK-ului fixat.
2. Versiunea instalată a `foundry-local-sdk` este exact versiunea fixată.
3. Aliasul se află în catalog. Nu se substituie niciun alt model.
4. Aliasul și varianta sa CPU provin din sursa `Public` cu licență
   `apache-2.0` sau `MIT` , iar varianta CPU listează o dimensiune de descărcare. Este raportată
   dimensiunea, astfel încât cursantul să o poată vedea înainte de orice descărcare.
5. O lecție despre agenți necesită ca indicatorul de utilizare a instrumentelor din catalog să fie true. Un indicator false
   și un indicator neraportat de catalog sunt ambele neeligibile.
6. Testul de probă trece. Eligibilitatea unui model depinde de ce face, nu de un indicator: un model
   poate raporta indicatorul ca true și totuși să nu treacă testul dus-întors al instrumentului. O lecție de chat
   necesită un răspuns scurt, iar o lecție despre agenți necesită un test dus-întors al instrumentului.

Fără `--live` nu există niciun test de probă, deci cel mai bun rezultat este NOT EXECUTED
(`probe_not_run`, sau `sdk_not_installed` când SDK-ul lipsește). Numai un test de probă
reușit este ACCEPTED. O respingere are întotdeauna prioritate față de un motiv NOT EXECUTED, iar ambele
sunt listate.

Un alias lipsă este respins aici. Într-o lecție, rezolvați aliasul în cod în timpul
rulării și omiteți-l cu un mesaj clar; nu substituiți niciodată un alt model.

### Salvarea catalogului

Instrumentul citește catalogul din două fișiere salvate din Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Prima rulare a acelui CLI pornește serviciul Foundry Local și poate descărca
furnizori de execuție. Verificarea preliminară nu rulează CLI-ul. Windows PowerShell 5.1
scrie în UTF-16 când redirecționați folosind `>`; instrumentul citește numai UTF-8 și raportează
`catalog_unreadable` în loc să ghicească.

### Rularea

O lecție despre agenți care folosește un alias al cărui indicator din catalog este false:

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

Data verificării este data de astăzi în UTC. Această mașină nu are Foundry Local, așa că
respingerea este listată alături de motivul NOT EXECUTED. Un alias care trece
toate verificările catalogului pe o mașină fără Foundry Local are rezultatul NOT EXECUTED, ceea ce
nu este niciodată un eșec și nu declanșează niciodată o descărcare:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python și SDK-ul

| Python | SDK instalat | Rezultat |
|---|---|---|
| 3.11–3.14 | `foundry-local-sdk` 2.4.1 | Continuați cu verificările catalogului. |
| 3.11–3.14 | Orice altă versiune | REJECTED, `sdk_outside_pin`. |
| 3.11–3.14 | Niciunul | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 sau o versiune ulterioară, ori mai mică decât 3.11 | Orice | REJECTED, `python_version_unsupported`. |

Fixați versiunea SDK în cerințele unei lecții astfel:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Pachetele wheel 2.4.1 și 2.5.0 declară `Requires-Python: <3.15,>=3.11`. Fără
marker, pip pe Python 3.15 rezolvă în mod silențios la vechea serie 1.2.x (1.2.4 a fost
detectată) în loc să eșueze. Cu acesta, pip eșuează explicit. Nu rulați niciodată
`pip install foundry-local`: acel nume este un substituent terț fără legătură.
Instalați din sursa de pachete aprobată de organizația dvs. Verificarea preliminară este
mai strictă decât verificarea de versiune a pip: `==`o versiune preliminară, post-versiune sau locală, precum
`2.4.1+cpu` este `sdk_outside_pin`.

Testele rapide înregistrate la alegerea versiunii fixate au arătat că fluxul oficial al instrumentului meteo
răspundea corect cu `qwen2.5-0.5b` pe SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
și 2.4.1, iar SDK 2.5.0 îl refuza. Rulați testul live înainte să modificați
versiunea fixată.

### Test live

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Cu `--live` și fără fișiere de catalog, listele de aliasuri și variante provin din
SDK-ul instalat. Cu ambele fișiere de catalog, fișierele furnizează catalogul, iar SDK-ul
este folosit numai pentru testul de probă. `--cache-dir` direcționează SDK-ul către un cache de modele.

- Varianta trebuie să existe deja în cache-ul local. O variantă care nu este în cache este
  omisă (NOT EXECUTED, `probe_skipped`) și nu este descărcată niciodată.
- O lecție de chat trece dacă răspunsul are între 1 și 40 de cuvinte.
- O lecție despre agenți trece un test dus-întors cu un instrument cu acces doar pentru citire,
  `lookup_course_topic`: modelul trebuie să apeleze instrumentul, să folosească numele corect și
  argumente valide, căutarea trebuie să găsească subiectul, iar răspunsul final trebuie
  să folosească rezultatul.
- Textul erorii testului de probă este trunchiat la 500 de caractere. Poate conține căi locale, așa că
  citiți-l înainte de a-l distribui.
- Verificarea preliminară nu apelează niciodată funcțiile SDK-ului care descarcă un model sau
  furnizori de execuție, înregistrează un model ori pornesc un serviciu web. Un test eșuează dacă
  unul dintre aceste nume apare în cod.
- Fluxul live nu a fost rulat cu un SDK real. Consultați sfârșitul acestui fișier.

### Ciclul de viață al modelelor locale

Nu s-a găsit nicio politică privind ciclul de viață sau retragerea Foundry Local. Înregistrați „nu s-a găsit nicio notificare”
împreună cu data și sursele verificate în cererea pull și
verificați din nou înainte de publicare și lunar. Verificarea preliminară nu poate face asta
în locul dvs. Poate doar să observe că un alias a dispărut din catalog (`alias_missing`).

Un `phi-3` alias adaugă avertismentul `older_family`: preferați o familie mai nouă în exemplele
noi. Aceasta este o preferință privind actualitatea, nu o notificare de retragere, iar un avertisment
nu modifică niciodată decizia.

## Reguli și testele lor

Fiecare regulă, motiv NOT EXECUTED și avertisment are un test numit `test_` plus codul său
. Un test de protecție în `tests/test_guards.py` eșuează dacă aceste tabele și
codul nu corespund.

### Reguli privind ciclul de viață

| Regulă | Tip | Semnificație | Test |
|---|---|---|---|
| `inventory_incomplete` | neverificat | Lipsește calea eșantionului, modelul, locația sau tipul implementării. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | neverificat | Versiunea este goală, latest, default sau auto, nu versiunea exactă verificată. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | exclus | Implementarea se rezolvă la o versiune diferită de cea verificată. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | exclus | Politica de upgrade poate muta implementarea la o altă versiune. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | neverificat | Nu este înregistrată nicio politică de upgrade. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | neverificat | Nu există nicio înregistrare privind ciclul de viață al modelului și versiunii. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | neverificat | Înregistrările se referă la o altă locație, deci nu există dovezi pentru aceasta. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | neverificat | Înregistrările se referă la un alt tip de implementare, deci nu există dovezi pentru acesta. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | neverificat | Două înregistrări pentru același tuplu nu sunt de acord asupra etapei sau datelor. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | exclus | Etapa este de previzualizare. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | exclus | Etapa este veche. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | exclus | Etapa este în curs de depreciere, depreciată sau retrasă. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | neverificat | Etapa nu este disponibilă în general și nu este una cunoscută de verificarea preliminară (de exemplu Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | neverificat | Data de depreciere lipsește sau nu este o dată. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | neverificat | Data retragerii lipsește sau nu este o dată. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | exclus | Data de depreciere este la sau înaintea datei-limită (neverificat când data este o limită inferioară). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | exclus | Data retragerii este la sau înaintea datei-limită (neverificat când data este o limită inferioară). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | neverificat | O limită inferioară este validă numai pentru cloudul public și pentru un model care nu este ajustat fin. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | neverificat | Un reper nu are text justificativ care să indice proveniența datei sale. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | neverificat | Înregistrarea nu listează nicio sursă. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | neverificat | Data verificării UTC lipsește, nu este o dată sau este ulterioară datei de referință. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | neverificat | Verificarea este mai veche cu peste o lună calendaristică decât data de referință. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | exclus sau neverificat când dependența este | O dependență ascunsă (evaluator, model de instrument, definiție de agent, router) nu a trecut aceleași reguli. | `LifecycleRuleTests.test_ineligible_dependency` |

### Ciclul de viață: NOT EXECUTED

| Motiv | Tip | Semnificație | Test |
|---|---|---|---|
| `no_inventory` | neexecutat | Inventarul nu listează niciun exemplu livrat, deci nu s-a verificat nimic. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | neexecutat | Nu există înregistrări privind ciclul de viață, deci nu se poate furniza nicio dovadă. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | neexecutat | Datele despre ciclul de viață au fost exportate fără autentificare; nu constituie dovezi. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | neexecutat | Un fișier de date lipsește, nu este JSON UTF-8 sau are o structură incorectă. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Reguli Foundry Local

| Regulă | Tip | Semnificație | Test |
|---|---|---|---|
| `python_version_unsupported` | respins | Python este în afara intervalului 3.11–3.14, intervalul SDK-ului fixat. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | respins | foundry-local-sdk instalat nu este exact versiunea fixată. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | respins | Aliasul nu se află în catalog. Nu se substituie niciun alt model. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | respins | Înregistrarea aliasului sau varianta sa CPU nu provine din sursa Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | respins | Licența lipsește sau nu este apache-2.0 ori MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | respins | Aliasul nu are nicio variantă CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | respins | Varianta CPU nu listează o dimensiune de descărcare. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | respins | O lecție pentru agenți necesită apelarea instrumentelor, iar indicatorul din catalog este false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | respins | O lecție pentru agenți necesită apelarea instrumentelor, iar catalogul nu conține niciun indicator. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | respins | S-a rulat proba, iar modelul nu a trecut-o, indiferent de valoarea indicatorului. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NU A FOST EXECUTAT

| Motiv | Tip | Semnificație | Test |
|---|---|---|---|
| `sdk_not_installed` | nu a fost executat | foundry-local-sdk nu este instalat, deci Foundry Local nu este disponibil aici. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nu a fost executat | Nu au fost furnizate datele catalogului. Transmite ambele fișiere de catalog sau folosește --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nu a fost executat | Un fișier de catalog lipsește, nu este JSON UTF-8 sau are o structură incorectă. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nu a fost executat | Nu s-a solicitat nicio probă live. Transmite --live cu varianta memorată în cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nu a fost executat | Varianta nu se află în memoria cache locală a modelelor; această verificare preliminară nu descarcă nimic. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nu a fost executat | Nu s-a putut deschide mediul de execuție live. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: avertismente

| Avertisment | Tip | Semnificație | Test |
|---|---|---|---|
| `older_family` | avertisment | Familia phi-3 este mai veche; pentru exemplele noi ar trebui preferată o familie mai recentă. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | avertisment | Proba s-a încheiat, dar închiderea SDK-ului a eșuat. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Alte cazuri și testele lor

| Caz | Test |
|---|---|
| Este acceptat un tuplu eligibil susținut de dovezi, cu ambele repere ulterioare | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Un reper care coincide cu data-limită este respins | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Este acceptată o limită inferioară aflată la o zi după data-limită | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Eșantionul este respins dacă oricare dintre repere se află în interval | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Data-limită este ajustată la ultima zi a lunii | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versiune 2025-12-11, retrasă la 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versiune 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| O depreciere indicată doar într-o notă de subsol | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Fiecare set de date pentru respingere declanșează propria regulă | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Un evaluator care este deja depreciat respinge eșantionul | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Un export fără autentificare NU A FOST EXECUTAT | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Fiecare rezultat al ciclului de viață raportează zero apeluri de rețea | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| O lecție de chat este acceptată numai după trecerea unei probe | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| O lecție pentru agenți este acceptată numai după o interacțiune completă cu instrumentul, trecută cu succes | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Pe o mașină fără Foundry Local, NU SE EXECUTĂ nimic și nu se deschide nimic | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| O rulare live nu descarcă o variantă care nu este memorată în cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Date de test

Toate datele de test sunt fișiere JSON offline, cu un `description`. Niciunul nu conține un tenant,
un abonament, un nume de implementare, o cheie sau un endpoint.

| Date de test | Conținut |
|---|---|
| `lifecycle/records.json` | Înregistrări privind ciclul de viață. Fișierul `gpt-5.2`, `gpt-4o-mini` și `mistral-document-ai-2512` înregistrările conțin valori citite din lista regională de modele și din calendarul retragerilor, la 2026-12-11 (iar `gpt-5.2` deprecierea este o limită inferioară). Fiecare `example-*` înregistrare este SINTETICĂ. |
| `lifecycle/records_unauthenticated.json` | Un export pentru care s-a încercat accesul fără autentificare. |
| `lifecycle/inventory_eligible.json` | Eșantioane SINTETICE acceptate la 2026-12-11. |
| `lifecycle/inventory_regression.json` | Cele trei eșantioane de regresie, toate respinse la 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Eșantioane SINTETICE, fiecare declanșând câte o regulă. |
| `lifecycle/inventory_empty.json` | Niciun eșantion: NU A FOST EXECUTAT. |
| `foundry_local/aliases.json` | Structura lui `foundry model list -o json`: nouă înregistrări copiate dintr-un export real și trei înregistrări SINTETICE `example-*` pentru regulile privind sursa, licența și dimensiunea. |
| `foundry_local/variants.json` | Structura lui `foundry model list --variants -o json`, cu aceeași împărțire între date reale și SINTETICE. |
| `foundry_local/environments.json` | Combinații denumite de Python și SDK, inclusiv Python 3.15 și SDK-urile 2.5.0 și 1.2.4. Acestea sunt descrieri, nu interpretoare reale. |
| `foundry_local/probe_results.json` | Rezultate ale probelor folosite ca obiecte de test. Cele două eșecuri sunt înregistrate din SDK 2.5.0; formele pentru rezultat reușit și variantă nememorată în cache sunt construite. |

Căile din inventare sunt substituenți, nu fișiere din acest depozit.
Datele din înregistrările reale au fost consultate la 2026-12-11 și vor deveni învechite: actualizează
valorile din surse înainte de a te baza pe ele pentru o decizie nouă.

## Ce nu a fost verificat

- Proba live Foundry Local nu a fost rulată cu un SDK real. Testele
  o verifică numai prin intermediul unui SDK fals (`tests/_fake_sdk.py`).
- Nu s-a verificat dacă inițializarea SDK-ului sau listarea catalogului acestuia generează
  solicitări de rețea. Consideră că `--live` ar putea folosi rețeaua.
- Nu s-a verificat cum se mapează catalogul SDK-ului la `Public` sursă. Într-o
  rulare înregistrată, SDK-ul a listat 52 de aliasuri, în timp ce CLI-ul a listat 53, fără
  `deepseek-r1-1.5b`. Un catalog live raportează acel alias ca `alias_missing` iar un export
  CLI ca `no_cpu_variant`. Ambele resping.
- Formele rezultatelor pentru `az cognitiveservices model list` și pentru o comandă care
  listează implementările nu sunt verificate.
- Eșecurile înregistrate folosesc SDK 2.5.0, nu versiunea fixată 2.4.1. Proba
  `lookup_course_topic` nu a fost rulată cu versiunea 2.4.1.
- Se presupune o singură variantă CPU pentru fiecare alias: prima listată.
- O dată și o oră fără decalaj orar sunt interpretate ca UTC.
- Testele de protecție sunt semnale de alarmă, nu dovezi. Ele inspectează importurile și numele și
  nu pot demonstra că nicio cale de execuție nu ajunge la rețea.
- Testele au fost rulate numai pe Windows, cu Python 3.10–3.15.2. Cazul Python 3.15
  pentru verificarea preliminară Foundry Local este testat într-un mediu descris,
  nu cu un SDK într-un interpretor real Python 3.15, deoarece SDK-ul fixat nu
  acceptă versiunea 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->