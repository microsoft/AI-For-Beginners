# Mudelite eelkontrollid

Kaks väikest kontrolli, mis aitavad kaasautoril kuupäevastatud tõenditega näidata, et
mudelit võib tunnis kasutada. Käivita üks enne mudelist sõltuva näidise
ühendamist või avaldamist ning lisa selle väljund tõmbetaotlusele.

| Tööriist | Küsimus, millele see vastab | Fail |
|---|---|---|
| Elutsükli eelkontroll | Kas seda pilvemudelit selle täpse versiooni, piirkonna ja juurutustüübi korral pakutakse endiselt kuus kalendrikuud pärast ülevaatuse kuupäeva? | `lifecycle_preflight.py` |
| Foundry Locali eelkontroll | Kas seda Foundry Locali aliast võib õppetunnis kasutada masinas, kuhu on paigaldatud fikseeritud SDK? | `foundry_local_preflight.py` |

Mõlemad tööriistad kasutavad ainult Pythoni standardteeki. Kumbki koosneb lihtsatest
funktsioonidest, mis võtavad kuupäeva ja andmed ning tagastavad otsuse koos
põhjendustega, ning õhukesest käsurealiidesest. Elutsükli eelkontroll loeb kahte sinu antud JSON-faili
ega tee ühtegi võrgupäringut. Foundry Locali eelkontroll loeb
salvestatud kataloogifaile; ainult valikuline `--live` kontroll kasutab installitud SDK-d.
Kumbki tööriist ei laadi alla mudelit ega käivita Foundry Locali teenust.

| Väljumiskood | Otsus | Tähendus |
|---|---|---|
| 0 | VASTU VÕETUD | Kõik üksused läbisid kõik reeglid. |
| 1 | TAGASI LÜKATUD | Vähemalt üks reegel lükkas üksuse tagasi. |
| 2 | EI KÄIVITATUD | Midagi ei tõestatud: andmed, tööriistad või sisselogimine puudusid. See pole ei läbikukkumine ega heakskiit. Käsurida, mida ei saa parsida, tagastab samuti koodi 2. |

Kumbki tööriist väljastab JSON-tulemuse standardväljundisse ja lühikokkuvõtte standardveaväljundisse. PowerShellis loe väljumiskoodi käsuga
Loe PowerShellis väljumiskood käsuga `$LASTEXITCODE`. `--output PATH` kirjutab samuti
JSON-i UTF-8-faili.

Vastuvõetud tulemus on kuupäevastatud kirje, mitte garantii. Teenusepakkujad võivad
ajakava muuta, sealhulgas mudeli erakorraliselt kasutuselt kõrvaldada. Käivita eelkontroll uuesti
enne ühendamist ja avaldamist, seejärel kord kuus ning kohe pärast elutsükliteadet.
„Ohutute” mudelite loendit pole tahtlikult olemas:
tõendiks on otsus. Eelkontrollid ei kontrolli pilvejuurutuse õigusi, kvooti,
ühendusi ega tööriistatuge.

## Testide käivitamine

Käivita hoidla juurkataloogist:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testid ei vaja võrguühendust, Azure'i tellimust ega Foundry Locali. Need kasutavad
kaustas olevaid faile `fixtures/` ja testasendusi ning ebaõnnestuvad, kui eelkontroll avab
võrguühenduse. Need läbivad testid Pythoniga 3.10, 3.11, 3.12, 3.13, 3.14 ja 3.15.2
(käivitati ainult Windowsis, 2026-12-12). Mõned testid loovad ajutisi `scratch-*`
kaustu testifailide kõrvale ja kustutavad need; kui mõni jääb katkestatud
käivitamise järel alles, kustuta see.

## Elutsükli eelkontroll

### Mida see otsustab

Iga tarnitava näidise puhul võtab eelkontroll mudeli, täpse versiooni,
asukoha, juurutustüübi ja täiendusreegli ning võrdleb neid elutsüklikirjega.
Peidetud sõltuvuste ((hindaja, tööriistamudel, agendi määratlus või
ruuter)) puhul kehtivad samad reeglid ning nurjunud sõltuvus lükkab näidise tagasi. Juurutuse
nimi ega keskkonnamuutuja ei määra mudeli identiteeti: pane kirja,
milleks see lahendatakse.

Piirkuupäev on võrdluskuupäev pluss kuus kalendrikuud, kusjuures kuupäev kohandatakse kuu lõpule:
2026-12-11 annab 2027-06-11 ja 2026-08-31 annab 2027-02-28. Näidis võetakse vastu ainult siis, kui nii aegumise kui ka kasutuselt kõrvaldamise kuupäev on
piirkuupäevast rangelt hilisem. Piirkuupäevaga samale päevale langev verstapost lükatakse tagasi. Pärast kasutuselt kõrvaldamist tagastavad mudelile tehtud päringud
mudelile
vea. `410 Gone`.

Tööriist keeldub vaikimisi lubamast. Tagasilükkamisel on kaks võimalikku põhjust:

| Tüüp | Millal | Mida kaasautor saab teha |
|---|---|---|
| välistatud | Tõendid näitavad, et mudel ei sobi: eelvaate-, pärand-, aeguv, aegunud või kasutuselt kõrvaldatud etapp, ajavahemikku jääv verstapost või täiendusreegel või juurutus, mis võib viia teise versioonini. | Vali teine mudel. |
| kinnitamata | Tõendid puuduvad, on aegunud, vastuolulised või puudutavad muud piirkonda, juurutustüüpi või versiooni; samuti siis, kui kuupäev on üksnes alampiir, mis ei ole piirkuupäevast hilisem. | Paranda tõendid või paku ainult kohalikku harjutust. |

### Alampiirid ja etapid

Kirjes võib kuupäeva märkida alampiirina, mis tähendab „mitte enne”. Alampiir, mis on piirkuupäevast hilisem, läbib kontrolli;
piirkuupäeval või sellest varem olev alampiir märgitakse kinnitamata, sest pole teada, kas tegelik kuupäev on sellest hilisem.
Alampiirid on lubatud ainult siis, kui kirjes on märgitud, et
on `cloud` ja `public` on `fine_tuned` . Kas `false`avaldaja järgib erakorralist elutsüklit, otsustab ülevaataja, mitte tööriist.
Tööriist seda ei otsusta.
Ära tuleta alampiiri üksnes poliitika arvutustest. Avaldatud

mudeli
versiooni `gpt-5.2` kasutuselt kõrvaldamise kuupäev `2025-12-11` on 2027-06-08, kolm päeva enne
versiooni kuupäevale 18 kuu lisamist (2027-06-11), seega võib poliitika alusel arvutatud kuupäev olla tegelikust hilisem. Märgi alampiir ainult siis, kui dokument seda tagab, ning nimeta tõendites see dokument.
Tõendites nimeta dokument, mis kuupäeva tagab.
Tõendites nimeta see dokument.

Ainult `GenerallyAvailable` (või `GA`) läbib kontrolli. Models API võib tagastada ka väärtuse
`Stable`, mille eelkontroll märgib kinnitamata olekuks: kinnita etapp kasutuselt kõrvaldamise ajakava põhjal ja märgi
see koos tõenditega. `GenerallyAvailable` tõenditesse.

### Sisendid

Kaks JSON-faili. Kaustas olevad näidisandmed `fixtures/lifecycle/` näitavad kõiki välju.

Inventar on objekt, millel on `samples` loend (sobib ka otse loend), ning üks
kirje iga tarnitava näidise kohta:

| Väli | Tähendus |
|---|---|
| `sample_path` | Märkmik, skript või õppetunnifail, mis mudelit kasutab. |
| `publisher` | Valikuline. Mudeli avaldaja. |
| `model` | Mudeli nimi sellisel kujul, nagu teenusepakkuja selle avaldab. |
| `version` | Täpselt üle vaadatud versioon. `latest`, `default`, `auto` ja tühi väärtus lükatakse tagasi. |
| `location` | Juurutuse Azure'i piirkond. |
| `deployment_type` | Juurutuse SKU, näiteks `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` sobib samuti). Reegel, mis võib juurutuse teise versiooni viia, lükatakse tagasi. |
| `resolved_version` | Valikuline. Versioon, mida juurutus praegu pakub. Kui väärtus erineb `version` väärtusest, lükatakse see ümber suunatud aliasena tagasi. |
| `dependencies` | Valikuline. Peidetud sõltuvused, millest igaühel on `role` ja samad tupliväljad, näiteks hindaja mudel. |

Elutsükliandmed on objekt, millel on `records` loend (sobib ka otse loend)
ja `authenticated`:

| Väli | Tähendus |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tuupel, mida kirje kirjeldab. Teise piirkonna või juurutustüübi kirje ei ole selle kohta tõend. |
| `cloud`, `fine_tuned` | Alampiiri lubamiseks peavad mõlemad tingimused olema täidetud: `public` ja `false`. |
| `stage` | `GenerallyAvailable` või `GA` läbib kontrolli. `Preview` ja `Legacy` on välistatud, samuti `Deprecating`, `Deprecated` ja `Retired`. |
| `deprecation_date`, `retirement_date` | Kuupäev, näiteks `2027-06-08` või kuupäev ja kellaaeg. Puuduv või kehtetu väärtus märgitakse kinnitamata olekuks. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` kui kuupäev on üksnes alampiir. |
| `deprecation_evidence`, `retirement_evidence` | Tekst, mis ütleb, kust iga kuupäev pärineb. Kohustuslik. |
| `sources` | Vähemalt üks allikas: dokumentatsiooni link või käivitatud käsk. |
| `checked_utc` | UTC-kuupäev, mil andmed loeti. Kui kontrolli kuupäev on võrdluskuupäevast üle ühe kalendrikuu varasem, on andmed aegunud. |
| `authenticated` | Kasutaja enda kinnitus: eelkontroll ei saa seda kontrollida. `false` tähendab, et andmed eksporditi sisse logimata; see pole tõend ja käivitus märgitakse olekuga EI KÄIVITATUD. |

### Käivita see

Määra `--reference-date` et väljund oleks iga päev sama; jäta see ära,
kui soovid kasutada tänast UTC-kuupäeva.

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

Regressiooninventaris on `gpt-5.2` versioon `2025-12-11`, `gpt-4o-mini`
versioon `2024-07-18` ning Mistrali mudel, mille aegumine on märgitud üksnes ajakava
joonealuses märkuses. Selle kuupäeva seisuga lükatakse kõik kolm tagasi:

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

Sisselogimata eksporditud andmed ei ole tõend. Käivitus märgitakse olekuga EI
KÄIVITATUD ega tee võrgupäringuid:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Oma näidiste ülevaatamiseks suuna sama käsk enda failidele:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Tühi inventar, puuduv või loetamatu fail ning ilma kirjeteta elutsüklifail märgitakse samuti olekuga EI KÄIVITATUD,
sest midagi ei kontrollitud.

### Tulemuse lugemine

Iga näidise kohta luuakse JSON-i `review_records` loendis üks ülevaatuskirje. Kleebi
kirje tõmbetaotlusele.

| Ülevaatuskirje väli | JSON-võti |
|---|---|
| Näidise failitee | `sample_path` |
| Mudel ja versioon | `model`, `version` ja `resolved_version` |
| Asukoht | `location` ja `deployment_type` |
| Etapp | `stage` |
| Tõendid mõlema verstaposti kohta | `deprecation.evidence` ja `retirement.evidence`, kumbki koos oma `date` ja `basis` (`exact` või `lower_bound`) |
| Allikad | `sources` |
| Kontrollimise UTC-kuupäev | `checked_utc` |
| Ülevaataja | `reviewer` |
| Piirkuupäev | `cutoff` |
| Otsus | `decision`, `rejection_kind` ja `reasons` |
| Järgmine ülevaatus | `next_review`: üks kuu pärast võrdluskuupäeva või varem, kui verstapost jõuab peagi ajavahemikku. Ainult vastuvõetud näidisel on järgmine ülevaatus. |

Ülataseme võti `network_calls` on alati `0`. See on konstant, mitte
mõõtmistulemus: kaitsetestid kontrollivad, et kumbki tööriist ei impordiks võrguühenduse moodulit
ning et käivitamisel ei avataks ühtegi soklit.

### Kogu andmeid kirjutuskaitstult

Kasuta kirjutuskaitstud allikaid ja nimeta need väljas `sources`:

- Mudeli kasutuselt kõrvaldamise ajakava ja kasutuselt kõrvaldamise poliitika Microsoft Learnis:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ning
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Piirkondlik mudelite loend (Models - List, API 2024-10-01), mis esitab väärtused
  `lifecycleStatus` ja `deprecation.inference`, kasutuselt kõrvaldamise kuupäeva:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI päring `az cognitiveservices model list --location <region>`
  loeb piirkondlikke mudeli metaandmeid. Selle väljundvormingut pole
  selle tööriista puhul kontrollitud, seega kopeeri väärtused käsitsi JSON-i ja märgi käsk
  allikana.

Learnis oleva õiguste viite järgi on mudelite loetlemiseks vaja õigust
`Microsoft.CognitiveServices/locations/models/read` ja juurutuste loetlemiseks
on vaja õigust `Microsoft.CognitiveServices/accounts/deployments/read`. Sisseehitatud
Readeri roll sisaldab `*/read` juhtimistasandi õigust, nii et see katab mõlemad toimingud. See teave pärineb
dokumentatsioonist; seda ei kontrollitud tellimuse põhjal.

Ära lisa nendesse failidesse võtmeid, tokeneid, rentniku- või tellimuse ID-sid ega lõpp-punkte.
Testid otsivad selles kaustas olevatest failidest GUID-e, Azure'i ressursiteid ja
lõpp-punktide hostinimesid, kandjatokeneid, võtmetaolisi stringe ja kasutajaprofiili failiteid,
kuid sinu enda faile need läbi ei otsi.

### Ühiskasutatava juurutuse valideerimine (juhendajad)

Ühiskasutatav juurutus on selline, millele klass pääseb ligi projektiseose või
lüüsi kaudu. Need sammud loevad ainult metaandmeid:

1. Lugege juurutuse mudeli nimi, versioon ja avaldaja (`properties.model`),
   selle SKU (`sku.name`) ja versiooniuuenduse suvand (`properties.versionUpgradeOption`).
   Dokumentatsioonis Deployments - List (API 2024-10-01) kirjeldatakse neid järgmiselt:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Azure CLI käsku juurutuste loetlemiseks siin ei kontrollitud.
2. Kirjutage üks inventarikirje. `deployment_type` on SKU nimi. Märkige
   ülevaadatud versioon väljale `version` ja juurutuses praegu kasutatav versioon väljale
   ; lahknevus lükatakse tagasi. Uuenduspoliitika peab olema `resolved_version`väljal
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ning
   `OnceCurrentVersionExpired` võib viia juurutuse teisele versioonile ja
   selgesõnalise versioonita juurutus saab vaikeväärtuse, mis võib muutuda.
3. Loetlege peidetud sõltuvused (hindajad, tööriistamudelid, agendimääratlused,
   ruuterid) ka `dependencies`.
4. Kui mudeli ees on projektipõhine ühendus või lüüs, kontrollige
   mõlemat otsa ja tegelikku taustsüsteemi versiooni. Töötav ühendus ei tähenda mudeli
   heakskiitu.
5. Käivitage eelkontroll uuesti pärast iga versiooni, piirkonna või SKU muutmist, pärast
   teenusepakkuja teadet ja kord kuus.

## Foundry Locali eelkontroll

### Mida kontrollitakse

Kontrollid käivitatakse järgmises järjekorras. Python ja SDK pärinevad keskkonnast,
kataloogikontrollid kahest salvestatud kataloogifailist ja proovikontroll reaalajas käivitusest:

1. Python on versioon 3.11–3.14, kinnitatud SDK versioonivahemik.
2. Installitud `foundry-local-sdk` on täpselt kinnitatud väljalase.
3. Alias on kataloogis. Ühtegi muud mudelit ei asendata.
4. Alias ja selle CPU variant pärinevad `Public` allikast, millel on
   `apache-2.0` või `MIT` litsents, ning CPU variandi allalaaditava faili suurus on loetletud. Teatatakse
   suurus, et õppija näeks seda enne allalaadimist.
5. Agendi õppetunni jaoks peab kataloogi tööriistakutse lipp olema tõene. Väär lipp
   ja olukord, kus kataloog lippu ei näita, tähendavad mõlemad, et mudel ei sobi.
6. Proovikontroll õnnestub. Mudeli sobivuse määrab selle käitumine, mitte lipp: mudel
   võib näidata lippu tõesena, kuid tööriistaga edasi-tagasi päring siiski ebaõnnestuda. Vestlusõppetund
   vajab lühikest vastust ja agendi õppetund tööriistaga edasi-tagasi päringut.

Ilma `--live` proovikontrollita pole proovikontrolli tehtud, seega on parim tulemus NOT EXECUTED
(`probe_not_run`, või `sdk_not_installed` kui SDK puudub). Ainult edukalt läbitud
proovikontrolli tulemus on ACCEPTED. Tagasilükkamine kaalub alati üles põhjuse NOT EXECUTED ning mõlemad
loetletakse.

Puuduv alias tähendab siin tagasilükkamist. Õppetunnis lahendage alias koodis
käitusajal ja jätke see selge teatega vahele; ärge kunagi asendage seda teise mudeliga.

### Kataloogi salvestamine

Tööriist loeb kataloogi kahest Foundry Local CLI-st salvestatud failist:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Selle CLI esmakordsel käivitamisel käivitub Foundry Locali teenus ja võidakse alla laadida
täitmise pakkujad. Eelkontroll ei käivita CLI-d. Windows PowerShell 5.1
kirjutab ümbersuunamisel UTF-16-vormingus, kui kasutate `>`; tööriist loeb ainult UTF-8 ja annab teada
`catalog_unreadable` selle asemel, et oletada.

### Käivitamine

Agendi õppetund aliasega, mille kataloogilipp on väär:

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

Kontrollimise kuupäev on tänane kuupäev UTC järgi. Selles arvutis pole Foundry Locali, seega
on tagasilükkamine loetletud põhjuse NOT EXECUTED kõrval. Alias, mis läbib
arvutis kõik kataloogikontrollid, kus Foundry Locali pole, saab oleku NOT EXECUTED, mis
ei tähenda kunagi ebaõnnestumist ega allalaadimist:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python ja SDK

| Python | Installitud SDK | Tulemus |
|---|---|---|
| 3.11–3.14 | `foundry-local-sdk` 2.4.1 | Jätkake kataloogikontrollidega. |
| 3.11–3.14 | Muu versioon | REJECTED, `sdk_outside_pin`. |
| 3.11–3.14 | Puudub | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 või uuem või alla 3.11 | Suvaline | REJECTED, `python_version_unsupported`. |

Kinnitage SDK õppetunni requirements-failis järgmiselt:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Versioonide 2.4.1 ja 2.5.0 rattadeklaratsioonides on kirjas `Requires-Python: <3.15,>=3.11`. Ilma
märgiseta lahendab pip Python 3.15 korral märkamatult vana 1.2.x versioonirea (versiooni 1.2.4 märgati
kasutatuna) selle asemel, et käivitamisel veast teatada. Selle olemasolul annab pip selgelt veast teada. Ärge kunagi käivitage
`pip install foundry-local`: see nimi on kolmanda osapoole mitteseotud kohatäide.
Installige oma organisatsiooni heakskiidetud paketiallikast. Eelkontroll on
rangem kui pipi `==`: eelväljalase, järelväljalase või kohalik versioon, näiteks
`2.4.1+cpu` on `sdk_outside_pin`.

Kinnituse valimisel salvestatud suitsutestid näitasid, et ametlik ilmatööriista
voog vastas õigesti SDK versiooniga `qwen2.5-0.5b` versioonidel 2.2.1, 2.3.0, 2.3.1, 2.4.0
ja 2.4.1 ning SDK 2.5.0 keeldus seda kasutamast. Käivitage enne kinnituse muutmist
reaalajas proovikontroll.

### Reaalajas proovikontroll

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Kui kasutatakse `--live` ja kataloogifailid puuduvad, pärinevad aliase- ja variandiloendid
installitud SDK-st. Kui mõlemad kataloogifailid on olemas, pärinevad kataloogiandmed failidest ja SDK-d
kasutatakse ainult proovikontrolliks. `--cache-dir` suunab SDK mudelite vahemällu.

- Variant peab juba kohalikus vahemälus olema. Vahemälus puuduv variant
  jäetakse vahele (olekuga NOT EXECUTED, `probe_skipped`) ning seda ei laadita kunagi alla.
- Vestlusõppetund läbib kontrolli 1–40 sõna pikkuse vastusega.
- Agendi õppetund läbib edasi-tagasi päringu kirjutuskaitstud tööriistaga,
  `lookup_course_topic`: mudel peab tööriista kutsuma, kasutama õiget nime ja
  kehtivaid argumente, otsing peab teema leidma ning lõppvastus peab
  tulemust kasutama.
- Proovikontrolli veateksti kärbitakse 500 märgini. See võib sisaldada kohalikke failiteid, seega
  lugege see enne jagamist läbi.
- Eelkontroll ei kutsu kunagi SDK funktsioone, mis laadivad alla mudeli või
  täitmispakkujad, registreerivad mudeli või käivitavad veebiteenuse. Test ebaõnnestub, kui
  mõni neist nimedest koodis esineb.
- Reaalajas toimivat rada pole päris SDK-ga käivitatud. Vt selle faili lõppu.

### Kohaliku mudeli elutsükkel

Foundry Locali elutsükli- ega kasutuselt kõrvaldamise poliitikat ei leitud. Märkige tõmbetaotlusse „teadet
ei leitud” koos kuupäeva ja kontrollitud allikatega ning
kontrollige uuesti enne avaldamist ja kord kuus. Eelkontroll ei saa seda
teie eest teha. See saab üksnes märgata, et alias on kataloogist kadunud (`alias_missing`).

A `phi-3` aliase puhul lisatakse hoiatus `older_family`: eelistage uutes
näidetes uuemat mudeliperekonda. See on ajakohasuse eelistus, mitte kasutuselt kõrvaldamise teade, ning hoiatus
ei muuda kunagi otsust.

## Reeglid ja nende testid

Igal reeglil, põhjusel NOT EXECUTED ja hoiatusel on test nimega `test_` ning vastav
kood. Kaitsetest failis `tests/test_guards.py` ebaõnnestub, kui need tabelid ja
kood ei ühti.

### Elutsükli reeglid

| Reegel | Tüüp | Tähendus | Test |
|---|---|---|---|
| `inventory_incomplete` | verifitseerimata | Näidistee, mudel, asukoht või juurutuse tüüp puudub. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | verifitseerimata | Versioon on tühi, latest, default või auto, mitte täpselt ülevaadatud versioon. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | välistatud | Juurutus kasutab ülevaadatud versioonist erinevat versiooni. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | välistatud | Uuenduspoliitika võib juurutuse teisele versioonile üle viia. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | verifitseerimata | Uuenduspoliitikat pole talletatud. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | verifitseerimata | Mudeli ja versiooni kohta puudub elutsükli kirje. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | verifitseerimata | Kirjed hõlmavad teist asukohta, seega selle asukoha kohta tõendeid pole. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | verifitseerimata | Kirjed hõlmavad teist juurutuse tüüpi, seega selle kohta tõendeid pole. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | verifitseerimata | Kaks sama kombinatsiooni kirjet on etapi või kuupäevade osas vastuolus. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | välistatud | Etapp on eelversioon. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | välistatud | Etapp on pärandversioon. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | välistatud | Etapp on kasutuselt kõrvaldamisel, aegunud või kasutuselt kõrvaldatud. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | verifitseerimata | Etapp pole üldiselt saadaval ega üks neist, mida eelkontroll tunneb (näiteks Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | verifitseerimata | Kasutuselt kõrvaldamise kuupäev puudub või pole kuupäevavormingus. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | verifitseerimata | Kasutuselt kõrvaldamise kuupäev puudub või pole kuupäevavormingus. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | välistatud | Kasutuselt kõrvaldamise kuupäev on lõppkuupäeval või sellest varasem (verifitseerimata, kui kuupäev on alampiir). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | välistatud | Kasutuselt kõrvaldamise kuupäev on lõppkuupäeval või sellest varasem (verifitseerimata, kui kuupäev on alampiir). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | verifitseerimata | Alampiir kehtib ainult avalikus pilves ja mudeli puhul, mida pole peenhäälestatud. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | verifitseerimata | Vahe-eesmärgi kuupäeva päritolu kohta puudub tõendav tekst. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | verifitseerimata | Kirjes pole ühtegi allikat loetletud. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | verifitseerimata | UTC kontrollimise kuupäev puudub, pole kuupäevavormingus või on võrdluskuupäevast hilisem. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | verifitseerimata | Kontrollimise kuupäev on võrdluskuupäevast rohkem kui ühe kalendrikuu võrra varasem. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | välistatud või verifitseerimata, kui sõltuvus on | Peidetud sõltuvus (hindaja, tööriistamudel, agendimääratlus, ruuter) ei läbinud samu reegleid. | `LifecycleRuleTests.test_ineligible_dependency` |

### Elutsükkel: NOT EXECUTED

| Põhjus | Tüüp | Tähendus | Test |
|---|---|---|---|
| `no_inventory` | käivitamata | Inventaris pole ühtegi tarnitud näidist loetletud, seega midagi ei kontrollitud. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | käivitamata | Elutsükli kirjed puuduvad, seega pole midagi tõendada. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | käivitamata | Elutsükliandmed eksporditi sisse logimata; need pole tõendusmaterjal. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | käivitamata | Andmefail puudub, pole UTF-8 JSON-vormingus või on vale struktuuriga. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Locali reeglid

| Reegel | Tüüp | Tähendus | Test |
|---|---|---|---|
| `python_version_unsupported` | tagasi lükatud | Python jääb väljapoole vahemikku 3.11–3.14, mis on kinnitatud SDK versioonivahemik. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | tagasi lükatud | Installitud foundry-local-sdk pole täpselt kinnitatud väljalase. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | tagasi lükatud | Alias pole kataloogis. Ühtegi muud mudelit ei asendata. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | tagasi lükatud | Aliase kirje või selle CPU variant ei pärine allikast Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | tagasi lükatud | Litsents puudub või pole apache-2.0 ega MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | tagasi lükatud | Aliasel pole CPU varianti. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | tagasi lükatud | CPU variandi allalaaditava faili suurust pole loetletud. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | tagasi lükatud | Agenditund vajab tööriistakutseid, kuid kataloogi lipp on false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | tagasi lükatud | Agenditund vajab tööriistakutseid, kuid kataloogis pole lippu. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | tagasi lükatud | Proov käivitati, kuid mudel ei läbinud seda, olenemata lipu väärtusest. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: EI KÄIVITATUD

| Põhjus | Tüüp | Mida see tähendab | Test |
|---|---|---|---|
| `sdk_not_installed` | ei käivitatud | foundry-local-sdk pole installitud, seega pole siin Foundry Locali. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ei käivitatud | Kataloogiandmeid ei antud. Edasta mõlemad kataloogifailid või kasuta suvandit --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ei käivitatud | Kataloogifail puudub, pole UTF-8 JSON-vormingus või on vale struktuuriga. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ei käivitatud | Reaalajas proovimist ei taotletud. Edasta --live koos vahemällu salvestatud variandiga. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ei käivitatud | Varianti pole kohalikus mudelite vahemälus; see eelkontroll ei laadi seda kunagi alla. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ei käivitatud | Reaalajas käituskeskkonda ei õnnestunud avada. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: hoiatused

| Hoiatus | Tüüp | Mida see tähendab | Test |
|---|---|---|---|
| `older_family` | hoiatus | Perekond phi-3 on vanem; uutes näidetes tuleks eelistada uuemat perekonda. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | hoiatus | Proovimine lõpetati, kuid SDK sulgemine nurjus. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Muud juhtumid ja nende testid

| Juhtum | Test |
|---|---|
| Tõendatud sobiv korteež, mille mõlema verstaposti kuupäev on hilisem, võetakse vastu | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Lõppkuupäevaga samal päeval olev verstapost lükatakse tagasi | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Lõppkuupäevast üks päev hilisem alampiir võetakse vastu | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Valim lükatakse tagasi, kui kumbki verstapost jääb ajavahemikku | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Lõppkuupäev piiratakse kuu viimase päevaga | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versioon 2025-12-11, kasutuselt kõrvaldamine 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versioon 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Aegumine, mida näitab ainult joonealune märkus | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Iga tagasilükkamise testandmestik käivitab oma reegli | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Valim lükatakse tagasi, kui hindaja on juba aegunud | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Autentimata eksporti EI KÄIVITATA | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Iga elutsükli tulemus näitab võrgukutseid null | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Vestlustund võetakse vastu alles pärast proovimise edukat läbimist | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Agenditund võetakse vastu alles pärast edukat tööriista edasi-tagasi suhtlust | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Masinas, kus Foundry Local puudub, EI KÄIVITATA midagi ega avata | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Reaalajas käitamine jätab vahemällu salvestamata variandi puutumata | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Testandmestikud

Kõik testandmestikud on võrguühenduseta JSON-failid, millel on `description`. Ükski neist ei sisalda rentnikku,
tellimust, juurutuse nime, võtit ega lõpp-punkti.

| Testandmestik | Sisu |
|---|---|
| `lifecycle/records.json` | Elutsükli kirjed. Kirjed `gpt-5.2`, `gpt-4o-mini` ja `mistral-document-ai-2512` sisaldavad väärtusi, mis loeti piirkondlikust mudelite loendist ja kasutuselt kõrvaldamise ajakavast 2026-12-11 (selle `gpt-5.2` aegumise puhul on tegu alampiiriga). Iga `example-*` kirje on SÜNTEETILINE. |
| `lifecycle/records_unauthenticated.json` | Eksport, mida prooviti teha sisse logimata. |
| `lifecycle/inventory_eligible.json` | SÜNTEETILISED valimid, mis võetakse vastu kuupäeval 2026-12-11. |
| `lifecycle/inventory_regression.json` | Kolm regressioonivalimit, mis kõik lükatakse tagasi kuupäeval 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SÜNTEETILISED valimid, millest igaüks käivitab ühe reegli. |
| `lifecycle/inventory_empty.json` | Valimeid pole: EI KÄIVITATA. |
| `foundry_local/aliases.json` | Struktuur: `foundry model list -o json`: üheksa päriseksportist kopeeritud kirjet ja kolm SÜNTEETILIST `example-*` kirjet allika, litsentsi ja suuruse reeglite jaoks. |
| `foundry_local/variants.json` | Struktuur: `foundry model list --variants -o json`, sama päris- ja SÜNTEETILISTE kirjete jaotusega. |
| `foundry_local/environments.json` | Nimega Pythoni ja SDK kombinatsioonid, sealhulgas Python 3.15 ning SDK-d 2.5.0 ja 1.2.4. Need on kirjeldused, mitte päris interpretaatorid. |
| `foundry_local/probe_results.json` | Testtopeltidena kasutatud proovimise tulemused. Kaks nurjumist on talletatud SDK 2.5.0 põhjal; õnnestunud ja vahemällu salvestamata kujud on konstrueeritud. |

Inventarides olevad teed on kohatäited, mitte selle hoidla failid.
Päriskirjete kuupäevad loeti 2026-12-11 ja need aeguvad: värskenda
need allikate põhjal enne, kui kasutad neid uue otsuse tegemisel.

## Mida ei kontrollitud

- Reaalajas Foundry Locali proovimist pole päris SDK-ga käivitatud. Testid
  kasutavad selle kontrollimiseks ainult võlts-SDK-d (`tests/_fake_sdk.py`).
- Pole kontrollitud, kas SDK lähtestamine või selle kataloogi loetlemine tekitab
  võrgupäringuid. Arvesta, et `--live` võib võrku kasutada.
- Pole kontrollitud, kuidas SDK kataloog vastendub `Public` allikaga. Ühel
  talletatud käivitamisel loetles SDK 52 aliast, samas kui CLI loetles 53, ilma
  `deepseek-r1-1.5b`. Reaalajas kataloog kuvab selle aliase kujul `alias_missing` ja
  CLI eksport kujul `no_cpu_variant`. Mõlemad lükkavad selle tagasi.
- Väljundi kujud `az cognitiveservices model list` ja juurutusi loetleva käsu väljundi kujud
  pole kontrollitud.
- Talletatud nurjumised pärinevad SDK 2.5.0-st, mitte lukustatud versioonist 2.4.1. Proovi
  `lookup_course_topic` pole versiooniga 2.4.1 käivitatud.
- Eeldatakse üht CPU varianti aliase kohta: esimesena loetletud variant.
- Ilma ajavööndi nihketa kuupäeva ja kellaaega käsitletakse UTC-na.
- Kaitsetestid on ohusignaalid, mitte tõendid. Need kontrollivad importimisi ja nimesid ning
  ei saa näidata, et ükski kooditee ei jõua võrku.
- Teste käivitati ainult Windowsis, Pythoniga 3.10 kuni 3.15.2. Pythoni 3.15
  korral kontrollitakse Foundry Locali eelkontrolli kirjeldatud keskkonnas,
  mitte SDK-ga päris 3.15 interpretaatoris, sest lukustatud SDK ei
  toeta versiooni 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->