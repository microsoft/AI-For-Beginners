# Modelių išankstinės patikros

Dvi nedidelės patikros, padedančios bendradarbiui datuotais įrodymais parodyti, kad
modelį galima naudoti pamokoje. Atlikite patikrą prieš sujungiant ar paskelbiant
nuo modelio priklausantį pavyzdį ir pridėkite jos išvestį prie traukimo užklausos.

| Įrankis | Į kokį klausimą atsako | Failas |
|---|---|---|
| Gyvavimo ciklo išankstinė patikra | Ar šis debesijos modelis, būtent šios versijos, regiono ir diegimo tipo, vis dar bus teikiamas praėjus šešiems kalendoriniams mėnesiams nuo peržiūros datos? | `lifecycle_preflight.py` |
| Foundry Local išankstinė patikra | Ar šį Foundry Local pseudonimą galima naudoti pamokoje kompiuteryje, kuriame įdiegtas nurodytos versijos SDK? | `foundry_local_preflight.py` |

Abu įrankiai naudoja tik standartinę Python biblioteką. Kiekvieną sudaro paprastos
funkcijos, kurios priima atskaitos datą ir duomenis bei grąžina sprendimą su
priežastimis, ir paprasta komandinės eilutės sąsaja. Gyvavimo ciklo išankstinė patikra nuskaito du jūsų pateiktus JSON failus
ir neprisijungia prie tinklo. Foundry Local išankstinė patikra nuskaito
išsaugotus katalogo failus; tik pasirenkamas `--live` zondas naudoja įdiegtą SDK.
Nė vienas įrankis neatsisiunčia modelio ir nepaleidžia Foundry Local paslaugos.

| Išeities kodas | Sprendimas | Reikšmė |
|---|---|---|
| 0 | ACCEPTED | Kiekvienas elementas atitiko visas taisykles. |
| 1 | REJECTED | Bent viena taisyklė atmetė elementą. |
| 2 | NOT EXECUTED | Nieko nepavyko įrodyti: nebuvo duomenų, įrankių arba prisijungimo. Tai nėra nei nesėkmė, nei patvirtinimas. Jei komandinės eilutės negalima išanalizuoti, taip pat grąžinamas kodas 2. |

Kiekvienas įrankis išveda JSON rezultatą į stdout, o trumpą suvestinę – į stderr. Programoje
PowerShell išvesties kodą nuskaitykite iš `$LASTEXITCODE`. `--output PATH` taip pat įrašo
JSON į UTF-8 failą.

Patvirtintas rezultatas yra datuotas įrašas, o ne garantija. Teikėjai gali pakeisti
tvarkaraštį, įskaitant skubų modelio pašalinimą. Iš naujo atlikite išankstinę patikrą
prieš sujungimą ir paskelbimą, vėliau – kas mėnesį, o gavę pranešimą apie gyvavimo ciklą – nedelsdami.
Sąmoningai nėra „saugių“ modelių sąrašo: įrodymas yra sprendimas. Išankstinės patikros netikrina
debesijos diegimo leidimų, kvotos, ryšių
ar įrankių palaikymo.

## Testų vykdymas

Iš saugyklos šakninio katalogo:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testams nereikia tinklo, Azure prenumeratos ar Foundry Local. Jie naudoja
esančius failus `fixtures/` ir bandomuosius objektus; testai nepraeina, jei išankstinė patikra atidaro
tinklo ryšį. Jie veikia su Python 3.10, 3.11, 3.12, 3.13, 3.14 ir 3.15.2
(vykdyti tik Windows sistemoje, 2026-12-12). Kai kurie testai sukuria trumpam naudojamus `scratch-*`
aplankus šalia testų failų ir juos pašalina; jei po pertraukto
vykdymo tokių aplankų lieka, juos ištrinkite.

## Gyvavimo ciklo išankstinė patikra

### Ką ji nusprendžia

Kiekvienam pateiktam pavyzdžiui išankstinė patikra paima modelio, tikslios versijos,
vietos, diegimo tipo ir naujinimo strategijos kortelę ir palygina ją su gyvavimo ciklo
įrašu. Paslėptoms priklausomybėms (– vertinimo modeliui, įrankio modeliui, agento apibrėžčiai ar
maršrutizatoriui) – taikomos tos pačios taisyklės, o jei priklausomybė jų neatitinka, pavyzdys atmetamas. Diegimo
pavadinimas ar aplinkos kintamasis nėra modelio tapatybė: užrašykite,
į ką jis išsprendžiamas.

Ribinė data yra atskaitos data plius šeši kalendoriniai mėnesiai, o jei tokios dienos
mėnesyje nėra, naudojama paskutinė mėnesio diena: 2026-12-11 duoda 2027-06-11, o 2026-08-31 – 2027-02-28. Pavyzdys priimamas tik tada, kai ir nebenaudojimo, ir
pašalinimo datos yra vėlesnės už ribinę datą.
Jei svarbus etapas sutampa su ribine data, pavyzdys atmetamas. Po
pašalinimo užklausos į modelį grąžina `410 Gone`.

Įrankis veikia uždaro atsisakymo principu. Atmetimo priežastis būna vieno iš dviejų tipų:

| Tipas | Kada | Ką gali padaryti bendradarbis |
|---|---|---|
| neįtrauktas | Įrodymai rodo, kad modelis netinka: peržiūros, senstelėjęs, nebenaudojamas, nebenaudojimo paskelbtas arba pašalintas etapas, į laikotarpį patenkantis svarbus etapas, arba naujinimo strategija ar diegimas, dėl kurio gali būti naudojama kita versija. | Pasirinkite kitą modelį. |
| nepatvirtinta | Trūksta įrodymų, jie pasenę, prieštaringi arba susiję su kitu regionu, diegimo tipu ar versija; arba data yra tik apatinė riba, ne vėlesnė už ribinę datą. | Pataisykite įrodymus arba pasiūlykite tik vietinį pratimą. |

### Apatinės ribos ir etapai

Įraše data gali būti nurodyta kaip apatinė riba, reiškianti „ne anksčiau kaip“. Apatinė
riba, vėlesnė už ribinę datą, laikoma tinkama; riba, sutampanti su ja arba ankstesnė už ją, yra nepatvirtinta, nes
nežinoma, ar tikroji data yra vėlesnė. Apatinės ribos leidžiamos tik tada, kai įraše nurodyta, kad
yra `cloud` ir `public` yra `fine_tuned` . Ar `false`leidėjas laikosi išimtinio gyvavimo ciklo, sprendžia peržiūrėtojas, o ne
įrankis.
Neskaičiuokite apatinės ribos vien pagal politikos aritmetiką. Paskelbta

pašalinimo data, skirta
versijai `gpt-5.2` yra 2027-06-08 – trimis dienomis anksčiau nei `2025-12-11` versijos data plius 18 mėnesių
, todėl pagal (2027-06-11)politiką apskaičiuota data gali būti vėlesnė už tikrąją. Apatinę ribą įrašykite tik tada, kai ją
garantuoja dokumentas, ir nurodykite tą dokumentą kaip
įrodymą.

Tik `GenerallyAvailable` (arba `GA`) yra tinkami. Models API taip pat gali pateikti reikšmę
`Stable`, kurią išankstinė patikra laiko nepatvirtinta: patikrinkite etapą pašalinimo
tvarkaraštyje ir įrodymuose nurodykite `GenerallyAvailable` .

### Įvesties duomenys

Du JSON failai. Pavyzdžiai aplanke `fixtures/lifecycle/` parodo visus laukus.

Inventorius yra objektas su `samples` sąrašu (tinka ir paprastas sąrašas), kuriame yra po vieną
įrašą kiekvienam pateiktam pavyzdžiui:

| Laukas | Reikšmė |
|---|---|
| `sample_path` | Užrašinės, scenarijaus ar pamokos failas, kuriame naudojamas modelis. |
| `publisher` | Pasirenkama. Modelio leidėjas. |
| `model` | Modelio pavadinimas, kurį skelbia teikėjas. |
| `version` | Tiksliai peržiūrėta versija. `latest`, `default`, `auto` ir tuščia reikšmė atmetami. |
| `location` | Diegimo Azure regionas. |
| `deployment_type` | Diegimo SKU, pavyzdžiui, `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` taip pat priimama). Atmetama strategija, dėl kurios diegimas gali persijungti į kitą versiją. |
| `resolved_version` | Pasirenkama. Versija, kurią diegimas šiuo metu teikia. Reikšmė, kuri skiriasi nuo `version` , atmetama, nes pseudonimas pakeistas. |
| `dependencies` | Pasirenkama. Paslėptos priklausomybės, kiekviena su `role` ir tais pačiais kortelės laukais, pavyzdžiui, vertinimo modelis. |

Gyvavimo ciklo duomenys yra objektas su `records` sąrašu (tinka ir paprastas sąrašas)
ir `authenticated`:

| lauku | Reikšmė |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Kortelė, kurią aprašo įrašas. Kito regiono ar diegimo tipo įrašas nėra šio atvejo įrodymas. |
| `cloud`, `fine_tuned` | Apatinei ribai leisti reikia abiejų reikšmių: `public` ir `false`. |
| `stage` | `GenerallyAvailable` arba `GA` yra tinkama. `Preview` ir `Legacy` neįtraukiami, kaip ir `Deprecating`, `Deprecated` bei `Retired`. |
| `deprecation_date`, `retirement_date` | Data, pavyzdžiui, `2027-06-08` arba data su laiku. Trūkstama ar netinkama reikšmė laikoma nepatvirtinta. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` kai data yra tik apatinė riba. |
| `deprecation_evidence`, `retirement_evidence` | Tekstas, nurodantis kiekvienos datos šaltinį. Privalomas. |
| `sources` | Bent vienas šaltinis: dokumentacijos nuoroda arba vykdyta komanda. |
| `checked_utc` | UTC data, kurią duomenys buvo nuskaityti. Jei patikra atlikta daugiau nei prieš vieną kalendorinį mėnesį nuo atskaitos datos, duomenys laikomi pasenusiais. |
| `authenticated` | Nurodo pats naudotojas: išankstinė patikra to patikrinti negali. `false` reiškia, kad duomenys eksportuoti neprisijungus; tai nėra įrodymas, o vykdymo būsena yra NOT EXECUTED. |

### Vykdykite patikrą

Nurodykite `--reference-date` , kad išvestis kiekvieną dieną būtų vienoda; praleiskite šį parametrą
jei norite naudoti šiandienos UTC datą.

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

Regresijos inventoriuje yra `gpt-5.2` versija `2025-12-11`, `gpt-4o-mini`
versija `2024-07-18` ir Mistral modelis, kurio nebenaudojimas paminėtas tik
tvarkaraščio išnašoje. Tą dieną visi trys atmetami:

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

Duomenys, eksportuoti neprisijungus, nėra įrodymas. Vykdymo būsena yra NOT
EXECUTED; prie tinklo nesijungiama:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Norėdami peržiūrėti savo pavyzdžius, nurodykite tuos pačius failus tai pačiai komandai:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Tuščias inventorius, trūkstamas arba neperskaitomas failas ir gyvavimo ciklo failas be
įrašų taip pat reiškia NOT EXECUTED, nes niekas nebuvo patikrinta.

### Rezultato peržiūra

Kiekvienas pavyzdys JSON sąraše `review_records` gauna po vieną peržiūros įrašą. Įklijuokite
įrašą į traukimo užklausą.

| Peržiūros įrašo laukas | JSON raktas |
|---|---|
| Pavyzdžio kelias | `sample_path` |
| Modelis ir versija | `model`, `version` ir `resolved_version` |
| Vieta | `location` ir `deployment_type` |
| Etapas | `stage` |
| Abiejų svarbių datų įrodymai | `deprecation.evidence` ir `retirement.evidence`, kiekvienai nurodant jos `date` ir `basis` (`exact` arba `lower_bound`) |
| Šaltiniai | `sources` |
| Patikros UTC data | `checked_utc` |
| Peržiūrėtojas | `reviewer` |
| Ribinė data | `cutoff` |
| Sprendimas | `decision`, `rejection_kind` ir `reasons` |
| Kita peržiūra | `next_review`: po mėnesio nuo atskaitos datos arba anksčiau, jei svarbus etapas netrukus pateks į tikrinamą laikotarpį. Ji nurodoma tik priimtam pavyzdžiui. |

Aukščiausio lygio raktas `network_calls` visada yra `0`. Tai pastovi reikšmė, o ne
matavimas: apsauginiai testai tikrina, kad nė vienas įrankis neimportuoja tinklo modulio
ir kad vykdymo metu neatidaromas joks lizdas.

### Rinkite duomenis tik skaitymo režimu

Naudokite tik skaitymui skirtus šaltinius ir nurodykite juos lauke `sources`:

- Modelio pašalinimo tvarkaraštis ir pašalinimo politika svetainėje Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ir
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Regioninis modelių sąrašas (Models - List, API 2024-10-01), kuriame pateikiama
  `lifecycleStatus` ir `deprecation.inference`, pašalinimo data:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI užklausa `az cognitiveservices model list --location <region>`
  nuskaito regiono modelių metaduomenis. Šiam įrankiui jos išvesties struktūra nebuvo patikrinta,
  todėl reikšmes rankiniu būdu nukopijuokite į JSON ir kaip šaltinį
  nurodykite komandą.

Pagal Learn leidimų nuorodą modelių sąrašui gauti reikia leidimo
`Microsoft.CognitiveServices/locations/models/read` o diegimų sąrašui – leidimo
reikia `Microsoft.CognitiveServices/accounts/deployments/read`. Integruotas
Reader vaidmuo turi `*/read` valdymo plokštumoje, todėl suteikia abu leidimus. Tai paimta
iš dokumentacijos; prenumeratoje tai nebuvo išbandyta.

Į šiuos failus niekada nedėkite raktų, prieigos žetonų, nuomotojo ar prenumeratos ID arba galinių punktų.
Testai šiame aplanke esančiuose failuose ieško GUID, Azure išteklių kelių ir
galinių punktų prieglobos vardų, nešėjo žetonų, į raktus panašių eilučių ir naudotojų profilių kelių,
tačiau jūsų failų jie patikrinti negali.

### Bendro diegimo tikrinimas (instruktoriams)

Bendras diegimas – tai toks diegimas, kurį klasė pasiekia per projekto ryšį arba
tarpininką. Atliekant šiuos veiksmus nuskaitomi tik metaduomenys:

1. Perskaitykite diegimo modelio pavadinimą, versiją ir leidėją (`properties.model`),
   jo SKU (`sku.name`) ir naujinimo parinktį (`properties.versionUpgradeOption`).
   Nuorodoje „Deployments - List“ (API 2024-10-01) jie aprašyti:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Čia nepatikrinta Azure CLI komanda, skirta diegimams išvardyti.
2. Parašykite vieną inventoriaus įrašą. `deployment_type` yra SKU pavadinimas. Įrašykite
   peržiūrėtą versiją į `version` o versiją, kurią dabar naudoja diegimas, į
   ; neatitikimas atmetamas. Naujinimo politika turi būti `resolved_version`; neatitikimas atmetamas. Naujinimo politika turi būti
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ir
   `OnceCurrentVersionExpired` gali perkelti diegimą į kitą versiją, o
   diegimui be aiškiai nurodytos versijos priskiriama numatytoji versija, kuri gali pasikeisti.
3. Išvardykite paslėptas priklausomybes (vertintojus, įrankių modelius, agentų apibrėžtis,
   maršrutizatorius) kaip `dependencies`.
4. Kai prieš modelį yra projekto ryšys arba šliuzas, patikrinkite
   abu galus ir tikrąją vidinės sistemos versiją. Veikiantis ryšys nereiškia, kad modelis yra
   patvirtintas.
5. Dar kartą atlikite išankstinį patikrinimą po bet kokio versijos, regiono ar SKU pakeitimo, gavę
   teikėjo pranešimą ir kas mėnesį.

## Foundry Local išankstinis patikrinimas

### Ką jis tikrina

Patikros atliekamos tokia tvarka. Python ir SDK tikrinami pagal aplinką, katalogas
tikrinamas pagal du išsaugotus katalogo failus, o zondas – atliekant tiesioginį paleidimą:

1. Python versija yra nuo 3.11 iki 3.14 – tai prisegtos SDK versijos palaikomas intervalas.
2. Įdiegta `foundry-local-sdk` versija tiksliai sutampa su prisegta versija.
3. Pseudonimas yra kataloge. Joks kitas modelis nepakeičiamas.
4. Pseudonimas ir jo CPU variantas pateikiami iš `Public` šaltinio su
   `apache-2.0` arba `MIT` licencija, o CPU varianto įraše nurodomas atsisiuntimo dydis. Apie
   dydį pranešama, kad mokinys jį matytų prieš bet kokį atsisiuntimą.
5. Agentų pamokai reikalinga, kad katalogo įrankių iškvietimo požymio reikšmė būtų teigiama. Jei reikšmė neigiama, modelis
   netinkamas; netinkamas ir tada, kai kataloge šis požymis nenurodytas.
6. Zondas sėkmingai įvykdomas. Modelis tinkamas pagal tai, ką jis daro, o ne pagal požymį: modelis
   gali nurodyti teigiamą požymio reikšmę, bet vis tiek nesėkmingai atlikti įrankio ciklą. Pokalbio pamokai
   reikia trumpo atsakymo, o agento pamokai – įrankio ciklo.

Be `--live` zondas neatliekamas, todėl geriausias rezultatas yra NOT EXECUTED
(`probe_not_run`, arba `sdk_not_installed` kai trūksta SDK). Tik sėkmingas
zondas pažymimas ACCEPTED. Atmetimas visada nusveria NOT EXECUTED priežastį, o abi
priežastys išvardijamos.

Jei pseudonimo nėra, čia jis atmetamas. Pamokoje vykdymo metu kode raskite pseudonimą ir, jei jo nėra, praleiskite veiksmą aiškiai apie tai pranešę; niekada nepakeiskite jo kitu modeliu.
Jei pseudonimo nėra, čia jis atmetamas. Pamokoje vykdymo metu kode raskite pseudonimą ir, jei jo nėra, praleiskite veiksmą aiškiai apie tai pranešę; niekada nepakeiskite jo kitu modeliu.

### Išsaugokite katalogą

Įrankis skaito katalogą iš dviejų failų, išsaugotų naudojant Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Pirmą kartą paleidus šią CLI, paleidžiama Foundry Local tarnyba ir gali būti atsisiunčiami vykdymo teikėjai. Išankstinio patikrinimo metu CLI nepaleidžiama. Windows PowerShell 5.1
Pirmą kartą paleidus šią CLI, paleidžiama Foundry Local tarnyba ir gali būti atsisiunčiami vykdymo teikėjai. Išankstinio patikrinimo metu CLI nepaleidžiama. Windows PowerShell 5.1
įrašo UTF-16 koduotę, kai nukreipiate išvestį naudodami `>`; įrankis skaito tik UTF-8 koduotę ir praneša apie
`catalog_unreadable` klaidą, užuot spėliojęs.

### Paleiskite

Agento pamoka su pseudonimu, kurio katalogo požymio reikšmė neigiama:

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

Patikros data yra šiandienos data UTC laiko juostoje. Šiame kompiuteryje nėra Foundry Local, todėl
atmetimas pateikiamas šalia NOT EXECUTED priežasties. Pseudonimas, kuris
kompiuteryje be Foundry Local atitinka visas katalogo patikras, pažymimas NOT EXECUTED – tai
niekada nereiškia klaidos ar atsisiuntimo:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python ir SDK

| Python | Įdiegta SDK | Rezultatas |
|---|---|---|
| 3.11–3.14 | `foundry-local-sdk` 2.4.1 | Tęskite katalogo patikras. |
| 3.11–3.14 | Bet kuri kita versija | REJECTED, `sdk_outside_pin`. |
| 3.11–3.14 | Nėra | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ar naujesnė arba senesnė nei 3.11 | Bet kas | REJECTED, `python_version_unsupported`. |

Pamokos reikalavimuose prisegkite SDK versiją, pavyzdžiui:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 ir 2.5.0 paketų failuose nurodyta `Requires-Python: <3.15,>=3.11`. Jei nėra
žymos, pip Python 3.15 aplinkoje tyliai parenka senąją 1.2.x versijų šaką (vietoj to, kad įvyktų klaida. Naudojant ją, pip pateikia aiškią klaidą. Niekada nevykdykite
vietoj to, kad įvyktų klaida. Naudojant ją, pip pateikia aiškią klaidą. Niekada nevykdykite) vietoj to, kad įvyktų klaida. Naudojant ją, pip pateikia aiškią klaidą. Niekada nevykdykite
`pip install foundry-local`: šis pavadinimas priklauso nesusijusiam trečiosios šalies rezerviniam paketui.
Diekite iš jūsų organizacijos patvirtinto paketų šaltinio. Išankstinis patikrinimas yra
griežtesnis už pip `==`: išankstinė, pom leidimo arba vietinė versija, tokia kaip
`2.4.1+cpu` yra `sdk_outside_pin`.

Pasirinkus prisegtą versiją atlikti bandomieji testai parodė, kad oficialus orų įrankio
srautas veikia tinkamai su `qwen2.5-0.5b` naudojant SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
ir 2.4.1, o SDK 2.5.0 jo nepriima. Prieš keisdami prisegtą versiją, atlikite tiesioginį
zondo patikrinimą.

### Tiesioginis zondas

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Naudojant `--live` ir neturint katalogo failų, pseudonimų ir variantų sąrašai gaunami iš
įdiegtos SDK. Jei yra abu katalogo failai, katalogas imamas iš failų, o SDK
naudojama tik zondui atlikti. `--cache-dir` nurodo SDK modelių podėlį.

- Variantas jau turi būti vietiniame podėlyje. Jei varianto podėlyje nėra, jis
  praleidžiamas (ir pažymimas NOT EXECUTED, `probe_skipped`) jis niekada neatsisiunčiamas.
- Pokalbio pamoka laikoma sėkminga, jei atsakymą sudaro nuo 1 iki 40 žodžių.
- Agento pamoka laikoma sėkminga, jei įrankio ciklas atliekamas naudojant tik skaitymo įrankį,
  `lookup_course_topic`: modelis turi iškviesti įrankį, nurodyti teisingą pavadinimą ir
  tinkamus argumentus, paieška turi rasti temą, o galutiniame atsakyme turi būti
  panaudotas rezultatas.
- Zondo klaidos tekstas sutrumpinamas iki 500 ženklų. Jame gali būti vietinių kelių, todėl
  prieš bendrindami jį perskaitykite.
- Išankstinio patikrinimo metu niekada nekviečiamos SDK funkcijos, kurios atsisiunčia modelį arba
  vykdymo teikėjus, užregistruoja modelį ar paleidžia žiniatinklio tarnybą. Testas nepraeina, jei kode
  pasirodo vienas iš šių pavadinimų.
- Tiesioginis vykdymo kelias nebuvo išbandytas su tikra SDK. Žr. šio failo pabaigą.

### Vietinio modelio gyvavimo ciklas

Nerasta Foundry Local gyvavimo ciklo ar nebenaudojimo politika. Užklausos pakeitime nurodykite „pranešimų nerasta“
kartu su data ir šaltiniais, kuriuos patikrinote, ir
prieš publikavimą bei kas mėnesį patikrinkite dar kartą. Išankstinis patikrinimas negali to padaryti
už jus. Jis gali tik pastebėti, kad pseudonimo kataloge nebėra (`alias_missing`).

A `phi-3` pseudonimas prideda įspėjimą `older_family`: naujuose
pavyzdžiuose verčiau naudoti naujesnę šeimą. Tai naujumo rekomendacija, o ne pranešimas apie modelio nebenaudojimą; įspėjimas
niekada nepakeičia sprendimo.

## Taisyklės ir jų testai

Kiekviena taisyklė, NOT EXECUTED priežastis ir įspėjimas turi testą, pavadintą `test_` kartu su atitinkamu
kodu. Apsauginis testas faile `tests/test_guards.py` nepavyksta, jei šios lentelės ir
kodas nesutampa.

### Gyvavimo ciklo taisyklės

| Taisyklė | Tipas | Reikšmė | Testas |
|---|---|---|---|
| `inventory_incomplete` | nepatvirtinta | Trūksta pavyzdžio kelio, modelio, vietos arba diegimo tipo. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | nepatvirtinta | Versija tuščia arba nurodyta kaip latest, default ar auto, o ne tiksli peržiūrėta versija. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | neįtraukta | Diegimui nustatyta kita versija nei peržiūrėta. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | neįtraukta | Naujinimo politika gali perkelti diegimą į kitą versiją. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | nepatvirtinta | Nenurodyta naujinimo politika. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | nepatvirtinta | Nėra šio modelio ir versijos gyvavimo ciklo įrašo. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | nepatvirtinta | Įrašai skirti kitai vietai, todėl apie šią vietą nėra jokių įrodymų. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | nepatvirtinta | Įrašai skirti kitam diegimo tipui, todėl apie šį tipą nėra jokių įrodymų. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | nepatvirtinta | Du įrašai tam pačiam kortežui nesutampa dėl etapo arba datų. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | neįtraukta | Etapas yra peržiūros versija. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | neįtraukta | Etapas yra pasenęs. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | neįtraukta | Etapas yra nebenaudojamas, paskelbtas nebenaudojamu arba išimtas iš naudojimo. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | nepatvirtinta | Etapas nėra visuotinai prieinamas ir nėra vienas iš išankstiniam patikrinimui žinomų etapų (pavyzdžiui, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | nepatvirtinta | Nenurodyta nebenaudojimo data arba pateikta reikšmė nėra data. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | nepatvirtinta | Nenurodyta išėmimo iš naudojimo data arba pateikta reikšmė nėra data. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | neįtraukta | Nebenaudojimo data yra termino dieną arba ankstesnė už ją (nepatvirtinta, jei data yra apatinė riba). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | neįtraukta | Išėmimo iš naudojimo data yra termino dieną arba ankstesnė už ją (nepatvirtinta, jei data yra apatinė riba). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | nepatvirtinta | Apatinė riba galioja tik viešajame debesyje naudojamam ir tiksliai nesuderintam modeliui. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | nepatvirtinta | Nėra įrodymų teksto, nurodančio, iš kur gauta etapo data. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | nepatvirtinta | Įraše nenurodytas joks šaltinis. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | nepatvirtinta | Nenurodyta UTC patikros data, pateikta reikšmė nėra data arba ji vėlesnė už atskaitos datą. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | nepatvirtinta | Patikra atlikta daugiau nei prieš vieną kalendorinį mėnesį, skaičiuojant nuo atskaitos datos. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | neįtraukta arba nepatvirtinta, jei priklausomybė yra | Paslėpta priklausomybė (vertintojas, įrankio modelis, agento apibrėžtis, maršrutizatorius) neatitiko tų pačių taisyklių. | `LifecycleRuleTests.test_ineligible_dependency` |

### Gyvavimo ciklas: NOT EXECUTED

| Priežastis | Tipas | Reikšmė | Testas |
|---|---|---|---|
| `no_inventory` | neįvykdyta | Inventoriuje nenurodytas joks pateiktas pavyzdys, todėl niekas nepatikrinta. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | neįvykdyta | Nėra gyvavimo ciklo įrašų, todėl nieko negalima pagrįsti įrodymais. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | neįvykdyta | Gyvavimo ciklo duomenys eksportuoti neprisijungus, todėl jie nėra įrodymai. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | neįvykdyta | Trūksta duomenų failo, jis nėra UTF-8 JSON formato arba jo struktūra netinkama. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local taisyklės

| Taisyklė | Tipas | Reikšmė | Testas |
|---|---|---|---|
| `python_version_unsupported` | atmesta | Python versija nepatenka į prisegtai SDK numatytą 3.11–3.14 intervalą. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | atmesta | Įdiegta foundry-local-sdk versija tiksliai nesutampa su prisegta versija. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | atmesta | Pseudonimo kataloge nėra. Joks kitas modelis nepakeičiamas. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | atmesta | Pseudonimo įrašas arba jo CPU variantas gautas ne iš Public šaltinio. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | atmesta | Nenurodyta licencija arba ji nėra apache-2.0 ar MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | atmesta | Pseudonimas neturi CPU varianto. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | atmesta | CPU varianto įraše nenurodytas atsisiuntimo dydis. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | atmesta | Agentų pamokai būtinas įrankių iškvietimas, o katalogo vėliavėlės reikšmė yra false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | atmesta | Agentų pamokai būtinas įrankių iškvietimas, o kataloge vėliavėlės nėra. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | atmesta | Patikra buvo atlikta, bet modelis jos neišlaikė, nepaisant vėliavėlės reikšmės. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NEVYKDYTA

| Priežastis | Tipas | Ką tai reiškia | Testas |
|---|---|---|---|
| `sdk_not_installed` | nevykdyta | foundry-local-sdk neįdiegtas, todėl Foundry Local čia nėra. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nevykdyta | Katalogo duomenys nepateikti. Nurodykite abu katalogo failus arba naudokite --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nevykdyta | Trūksta katalogo failo, jis nėra UTF-8 JSON arba jo struktūra netinkama. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nevykdyta | Tiesioginė patikra neprašyta. Nurodykite --live ir talpykloje esantį variantą. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nevykdyta | Varianto nėra vietinių modelių talpykloje; šis išankstinis patikrinimas nieko neatsisiunčia. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nevykdyta | Nepavyko atidaryti tiesioginės vykdymo aplinkos. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: įspėjimai

| Įspėjimas | Tipas | Ką tai reiškia | Testas |
|---|---|---|---|
| `older_family` | įspėjimas | phi-3 šeima yra senesnė; naujuose pavyzdžiuose reikėtų rinktis naujesnę šeimą. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | įspėjimas | Patikra baigta, tačiau užverti SDK nepavyko. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Kiti atvejai ir jų testai

| Atvejis | Testas |
|---|---|
| Priimamas tinkamas, įrodymais pagrįstas derinys, kurio abu etapai įvyko vėliau | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Etapas, patenkantis į ribinę datą, atmetamas | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Apatinė riba, esanti viena diena po ribinės datos, priimama | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Pavyzdys atmetamas, jei bent vienas etapas patenka į laikotarpį | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Ribinė data perkeliama į mėnesio pabaigą | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versijos 2025-12-11 galiojimo pabaiga 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versija 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Nebenaudojimo pastaba, paminėta tik išnašoje | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Kiekvienas atmetimo atvejis suaktyvina atskirą taisyklę | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Pavyzdys atmetamas, jei vertintojas jau nebenaudojamas | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Neautentifikuotas eksportavimas NEVYKDOMAS | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Kiekvienas gyvavimo ciklo rezultatas nurodo nulį tinklo iškvietimų | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Pokalbio pamoka priimama tik sėkmingai atlikus patikrą | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Agentų pamoka priimama tik sėkmingai atlikus visą įrankio sąveikos ciklą | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Kompiuteryje be Foundry Local NEVYKDOMA, niekas neatidaroma | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Tiesioginio vykdymo metu neliečiamas variantas, kurio nėra talpykloje | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Pavyzdžiai

Visi pavyzdžiai yra neprisijungus naudojami JSON failai su `description`. Juose nėra jokio nuomotojo,
prenumeratos, diegimo pavadinimo, rakto ar galinio punkto.

| Pavyzdys | Turinys |
|---|---|
| `lifecycle/records.json` | Gyvavimo ciklo įrašai. `gpt-5.2`, `gpt-4o-mini` ir `mistral-document-ai-2512` įrašuose pateiktos reikšmės, nuskaitytos iš regioninio modelių sąrašo ir nebenaudojimo tvarkaraščio 2026-12-11 ( (ši `gpt-5.2` nebenaudojimo data yra apatinė riba)). Kiekvienas `example-*` įrašas yra SINTETINIS. |
| `lifecycle/records_unauthenticated.json` | Bandymas eksportuoti neprisijungus. |
| `lifecycle/inventory_eligible.json` | SINTETINIAI pavyzdžiai, kurie priimami 2026-12-11. |
| `lifecycle/inventory_regression.json` | Trys regresijos pavyzdžiai – visi atmesti 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SINTETINIAI pavyzdžiai, kurių kiekvienas suaktyvina vieną taisyklę. |
| `lifecycle/inventory_empty.json` | Pavyzdžių nėra: NEVYKDYTA. |
| `foundry_local/aliases.json` | Struktūra `foundry model list -o json`: devyni įrašai, nukopijuoti iš tikro eksportavimo, ir trys SINTETINIAI `example-*` įrašai, skirti šaltinio, licencijos ir dydžio taisyklėms. |
| `foundry_local/variants.json` | Struktūra `foundry model list --variants -o json`, išlaikant tą patį tikrų ir SINTETINIŲ duomenų santykį. |
| `foundry_local/environments.json` | Nurodyti Python ir SDK deriniai, įskaitant Python 3.15 ir SDK 2.5.0 bei 1.2.4. Tai aprašai, o ne tikri interpretatoriai. |
| `foundry_local/probe_results.json` | Patikros rezultatai, naudojami kaip testų imitacijos. Du nesėkmingi rezultatai užfiksuoti naudojant SDK 2.5.0; sėkmingo patikrinimo ir varianto nebuvimo talpykloje pavyzdžiai sukurti dirbtinai. |

Inventoriuose nurodyti keliai yra vietaženkliai, o ne šios saugyklos failai.
Tikruose įrašuose nurodytos datos buvo nuskaitytos 2026-12-11 ir pasens: prieš priimdami naują sprendimą jas atnaujinkite
pagal šaltinius.

## Kas nebuvo patikrinta

- Tiesioginė Foundry Local patikra nebuvo vykdyta naudojant tikrą SDK. Testai
  ją tikrina naudodami netikrą SDK (`tests/_fake_sdk.py`).
- Nepatikrinta, ar inicializuojant SDK arba pateikiant jo katalogą siunčiamos
  tinklo užklausos. Laikykite, kad `--live` gali naudoti tinklą.
- Nepatikrinta, kaip SDK katalogas susiejamas su `Public` šaltiniu. Vieno
  užfiksuoto vykdymo metu SDK pateikė 52 pseudonimus, o CLI – 53, be
  `deepseek-r1-1.5b`. Tiesioginiame kataloge šis pseudonimas nurodomas kaip `alias_missing` ir CLI eksportavimo faile kaip
  CLI eksportavimo faile – kaip `no_cpu_variant`. Abu atvejai atmetami.
- Nepatikrintos `az cognitiveservices model list` ir diegimų sąrašą pateikiančios komandos išvesties
  struktūros.
- Užfiksuoti nesėkmingi rezultatai gauti naudojant SDK 2.5.0, o ne prisegtą 2.4.1. Patikra
  `lookup_course_topic` nebuvo vykdyta naudojant 2.4.1.
- Daroma prielaida, kad kiekvienas pseudonimas turi vieną CPU variantą – pirmąjį sąraše.
- Data ir laikas be laiko juostos poslinkio laikomi UTC.
- Apsauginiai testai yra įspėjamieji signalai, o ne įrodymai. Jie tikrina importus ir pavadinimus, bet
  negali parodyti, kad joks kodo kelias nepasiekia tinklo.
- Testai vykdyti tik sistemoje Windows, naudojant Python nuo 3.10 iki 3.15.2. Python 3.15
  atvejis, susijęs su Foundry Local išankstiniu patikrinimu, tikrinamas aprašytoje aplinkoje,
  o ne tikroje 3.15 interpretatoriaus aplinkoje su SDK, nes prisegtas SDK
  nepalaiko 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->