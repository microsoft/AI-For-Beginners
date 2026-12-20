# Preverjanje modelov pred uporabo

Dve kratki preverjanji, ki sodelavcu pomagata z datiranimi dokazi pokazati, da je
model mogoče uporabiti pri učni uri. Eno zaženite, preden je vzorec, ki je odvisen od modela, združen ali objavljen,
njegov izhod pa priložite zahtevku za združitev.

| Orodje | Na katero vprašanje odgovarja | Datoteka |
|---|---|---|
| Preverjanje življenjskega cikla | Ali se ta model v oblaku, pri natanko tej različici, regiji in vrsti uvedbe, še vedno zagotovo zagotavlja šest koledarskih mesecev po datumu pregleda? | `lifecycle_preflight.py` |
| Preverjanje Foundry Local | Ali je mogoče ta vzdevek Foundry Local uporabiti pri učni uri na računalniku z zaklenjeno različico SDK-ja? | `foundry_local_preflight.py` |

Obe orodji uporabljata samo standardno knjižnico Python. Vsako sestavlja nabor
preprostih funkcij, ki sprejmejo referenčni datum in podatke ter vrnejo odločitev z
razlogi, poleg tega pa še tanek vmesnik ukazne vrstice. Preverjanje življenjskega cikla prebere dve datoteki JSON,
ki ju posredujete, in ne vzpostavi omrežne povezave. Preverjanje Foundry Local prebere
shranjene datoteke kataloga; samo izbirno `--live` preverjanje uporablja nameščeni SDK.
Nobeno od orodij ne prenese modela ali zažene storitve Foundry Local.

| Izhodna koda | Odločitev | Pomen |
|---|---|---|
| 0 | SPREJETO | Vse postavke so prestale vsa pravila. |
| 1 | ZAVRNJENO | Vsaj eno pravilo je zavrnilo postavko. |
| 2 | NI IZVEDENO | Nič ni bilo dokazano: podatkov, orodij ali prijave ni bilo. To ni neuspeh in ne pomeni odobritve. Če ukazne vrstice ni mogoče razčleniti, se prav tako vrne koda 2. |

Vsako orodje izpiše rezultat JSON na stdout, kratko poročilo pa na stderr. V
PowerShell preberite izhodno kodo iz `$LASTEXITCODE`. `--output PATH` zapiše tudi
JSON v datoteko UTF-8.

Sprejet rezultat je datiran zapis, ne jamstvo. Ponudniki lahko spremenijo
urnik, tudi z izredno ukinitvijo. Preverjanje ponovite
pred združitvijo in pred objavo, nato vsak mesec ter takoj
po obvestilu o življenjskem ciklu. Seznama »varnih« modelov namenoma ni:
dokaz je odločitev. Preverjanja ne preverjajo dovoljenj, kvote,
povezav ali podpore orodij za uvedbo v oblaku.

## Zaženite teste

V korenski mapi repozitorija zaženite:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testi ne potrebujejo omrežja, naročnine Azure ali Foundry Local. Uporabljajo
datoteke v `fixtures/` in nadomestne objekte za testiranje ter ne uspejo, če preverjanje vzpostavi
omrežno povezavo. Uspešno se izvedejo v Pythonu 3.10, 3.11, 3.12, 3.13, 3.14 in 3.15.2
(izvedeni samo v sistemu Windows, dne 2026-12-12). Nekateri testi ustvarijo začasne `scratch-*`
mape poleg testnih datotek in jih odstranijo; če po
prekinjenem zagonu katera ostane, jo izbrišite.

## Preverjanje življenjskega cikla

### Kaj določi

Za vsak objavljeni vzorec preverjanje uporabi nabor modela, natančne različice,
lokacije, vrste uvedbe in pravilnika nadgradnje ter ga primerja z zapisom o življenjskem
ciklu. Skrite odvisnosti (ocenjevalnik, model orodja, definicija agenta ali
usmerjevalnik) so podvržene istim pravilom, neuspešna odvisnost pa pomeni zavrnitev vzorca. Ime
uvedbe ali spremenljivka okolja ne določata identitete modela: zapišite,
na kaj se razrešita.

Mejni datum je referenčni datum plus šest koledarskih mesecev, omejen na zadnji
dan v mesecu: 2026-12-11 da 2027-06-11, 2026-08-31 pa 2027-02-28. Vzorec
je sprejet samo, če sta tako opustitev kot ukinitev
strogo poznejši od mejnega datuma. Mejnik na mejni datum pomeni zavrnitev. Po
ukinitvi se zahteve za model vrnejo `410 Gone`.

Orodje ob nejasnostih odloči v prid zavrnitvi. Zavrnitev je lahko ene od dveh vrst:

| Vrsta | Kdaj | Kaj lahko stori sodelavec |
|---|---|---|
| izključeno | Dokazi kažejo, da model ni primeren: je v predogledu, zastarel, v postopku opuščanja, opuščen ali ukinjen; mejnik je znotraj časovnega okna; ali pa pravilnik nadgradnje oziroma uvedba lahko preide na drugo različico. | Izberite drug model. |
| nepreverjeno | Dokazi manjkajo, so zastareli, si nasprotujejo ali se nanašajo na drugo regijo, vrsto uvedbe oziroma različico; ali pa datum predstavlja le spodnjo mejo, ki ni poznejša od mejnega datuma. | Popravite dokaze ali ponudite samo lokalno vajo. |

### Spodnje meje in faze

Zapis lahko datum označi kot spodnjo mejo, kar pomeni »ne prej kot«. Spodnja
meja, ki je poznejša od mejnega datuma, prestane preverjanje; če je enaka mejnemu datumu ali pred njim, je nepreverjena, ker
ni znano, ali je dejanski datum poznejši. Spodnje meje so dovoljene samo, če
zapis določa `cloud` je `public` in `fine_tuned` je `false`. Ali
založnik upošteva izjemen življenjski cikel, odloči pregledovalec, ne
orodje.

Spodnje meje ne izpeljujte samo iz aritmetike pravilnika. Objavljeni datum
ukinitve za `gpt-5.2` različico `2025-12-11` je 2027-06-08, tri dni pred datumom različice plus 18 mesecev
od datuma različice (2027-06-11), zato je datum, izračunan na podlagi
pravilnika, lahko poznejši od dejanskega. Spodnjo mejo zabeležite samo, kadar jo
zagotavlja dokument, in ta dokument navedite med dokazi.

Samo `GenerallyAvailable` (ali `GA`) presta(t)a preverjanje. API Models lahko poroča tudi o
`Stable`, ki ga preverjanje obravnava kot nepreverjenega: fazo potrdite v urniku
ukinitev in jo zabeležite `GenerallyAvailable` skupaj z dokazi.

### Vhodni podatki

Dve datoteki JSON. Vzorčne datoteke v `fixtures/lifecycle/` prikazujejo vsa polja.

Inventar je objekt z lastnostjo `samples` seznam (deluje tudi neposreden seznam), z enim
vnosom za vsak objavljeni vzorec:

| Polje | Pomen |
|---|---|
| `sample_path` | Datoteka zvezka, skripta ali učne ure, ki uporablja model. |
| `publisher` | Izbirno. Založnik modela. |
| `model` | Ime modela, kot ga objavi ponudnik. |
| `version` | Natančna pregledana različica. `latest`, `default`, `auto` in prazna vrednost sta zavrnjena. |
| `location` | Regija Azure, v kateri je uveden model. |
| `deployment_type` | SKU uvedbe, na primer `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` je sprejeto tudi). Pravilnik, ki lahko uvedbo premakne na drugo različico, je zavrnjen. |
| `resolved_version` | Izbirno. Različica, ki jo uvedba trenutno zagotavlja. Vrednost, ki se razlikuje od `version` pomeni, da je bil vzdevek premaknjen, zato je zavrnjena. |
| `dependencies` | Izbirno. Skrite odvisnosti, vsaka z lastnostjo `role` in istimi polji nabora, na primer model ocenjevalnika. |

Podatki o življenjskem ciklu so objekt z lastnostjo `records` seznam (deluje tudi neposreden seznam)
in `authenticated`:

| Polje | Pomen |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Nabor, ki ga opisuje zapis. Zapis za drugo regijo ali vrsto uvedbe ni dokaz za ta primer. |
| `cloud`, `fine_tuned` | Za dovolitev spodnje meje sta potrebna oba: `public` in `false`. |
| `stage` | `GenerallyAvailable` ali `GA` prestane preverjanje. `Preview` in `Legacy` sta izključena, prav tako `Deprecating`, `Deprecated` in `Retired`. |
| `deprecation_date`, `retirement_date` | Datum, na primer `2027-06-08` ali datum in ura. Manjkajoča ali neveljavna vrednost je nepreverjena. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` kadar je datum samo spodnja meja. |
| `deprecation_evidence`, `retirement_evidence` | Besedilo, ki navaja izvor posameznega datuma. Obvezno. |
| `sources` | Vsaj en vir: povezava do dokumentacije ali izvedeni ukaz. |
| `checked_utc` | Datum UTC, ko so bili podatki prebrani. Preverjanje, starejše od referenčnega datuma za več kot en koledarski mesec, je zastarelo. |
| `authenticated` | Podatek temelji na lastni izjavi: preverjanje ga ne more potrditi. `false` pomeni, da so bili podatki izvoženi brez prijave; to ni dokaz in zagon ima stanje NI IZVEDENO. |

### Zaženite ga

Posredujte `--reference-date` za enak izhod vsak dan; izpustite ga
če želite uporabiti današnji datum UTC.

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

Regresijski inventar vsebuje `gpt-5.2` različico `2025-12-11`, `gpt-4o-mini`
različico `2024-07-18` in model Mistral, pri katerem je opustitev navedena samo v opombi pod črto
urnika. Na ta datum so vsi trije zavrnjeni:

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

Podatki, izvoženi brez prijave, niso dokaz. Zagon ima stanje NI
IZVEDENO in ne vzpostavi omrežne povezave:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Če želite pregledati lastne vzorce, isti ukaz usmerite na svoje datoteke:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Prazen inventar, manjkajoča ali neberljiva datoteka in datoteka življenjskega cikla brez
zapisov prav tako pomenijo stanje NI IZVEDENO, ker ni bilo nič preverjeno.

### Preberite rezultat

Vsak vzorec v seznamu JSON `review_records` dobi svoj zapis pregleda. Zapis prilepite
v zahtevek za združitev.

| Polje zapisa pregleda | Ključ JSON |
|---|---|
| Pot do vzorca | `sample_path` |
| Model in različica | `model`, `version` in `resolved_version` |
| Lokacija | `location` in `deployment_type` |
| Faza | `stage` |
| Dokazi za oba mejnika | `deprecation.evidence` in `retirement.evidence`, vsak s svojim `date` in `basis` (`exact` ali `lower_bound`) |
| Viri | `sources` |
| Datum preverjanja UTC | `checked_utc` |
| Pregledovalec | `reviewer` |
| Mejni datum | `cutoff` |
| Odločitev | `decision`, `rejection_kind` in `reasons` |
| Naslednji pregled | `next_review`: en mesec po referenčnem datumu ali prej, če se mejnik približuje časovnemu oknu. Ta podatek ima samo sprejeti vzorec. |

Ključ najvišje ravni `network_calls` je vedno `0`. Gre za konstanto, ne za
meritev: zaščitni testi preverijo, da nobeno orodje ne uvozi omrežnega modula
in da zagon ne odpre nobene vtičnice.

### Zbiranje podatkov samo za branje

Uporabite vire, ki omogočajo samo branje, in jih navedite v `sources`:

- Urnik ukinitev modelov in pravilnik o ukinitvah v Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  in
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Regionalni seznam modelov (Models - List, API 2024-10-01), ki poroča o
  `lifecycleStatus` in `deprecation.inference`, datumu ukinitve:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Poizvedba Azure CLI `az cognitiveservices model list --location <region>`
  prebere metapodatke modela za posamezno regijo. Oblika izhoda za to
  orodje ni bila preverjena, zato vrednosti ročno kopirajte v JSON in ukaz
  navedite kot vir.

V skladu z referenčnim dokumentom Learn o dovoljenjih je za prikaz modelov potrebno dovoljenje
`Microsoft.CognitiveServices/locations/models/read` za prikaz uvedb pa
je potrebno `Microsoft.CognitiveServices/accounts/deployments/read`. Vgrajena vloga
Reader ima dovoljenje `*/read` na nadzorni ravnini, zato zadostuje za oboje. To izhaja
iz dokumentacije; naročnina ni bila uporabljena.

V te datoteke nikoli ne vnašajte ključev, žetonov, ID-jev najemnika ali naročnine oziroma končnih točk.
Testi preiščejo datoteke v tej mapi in iščejo GUID-e, poti do virov Azure ter
imena gostiteljev končnih točk, žetone nosilca, nize, podobne ključem, in poti do uporabniških profilov,
vendar ne morejo preiskati vaših datotek.

### Preverjanje skupne uvedbe (inštruktorji)

Skupna uvedba je uvedba, do katere razred dostopa prek projektne povezave ali
prehodnega strežnika. Ti koraki samo berejo metapodatke:

1. Preberite ime modela, različico in izdajatelja uvedbe (`properties.model`),
   njeno SKU (`sku.name`) in možnost nadgradnje (`properties.versionUpgradeOption`).
   Referenca »Deployments - List« (API 2024-10-01) jih opisuje:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Ukaz Azure CLI za izpis uvedb tukaj ni bil preverjen.
2. Zapišite en vnos v inventar. `deployment_type` je ime SKU. Vnesite
   različico, ki ste jo pregledali, v `version` in različico, ki jo uvedba trenutno uporablja
   v `resolved_version`; neskladje je zavrnjeno. Politika nadgradnje mora biti
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` in
   `OnceCurrentVersionExpired` lahko uvedbo premakne na drugo različico,
   uvedba brez izrecno določene različice pa dobi privzeto različico, ki se lahko spremeni.
3. Navedite skrite odvisnosti (ocenjevalnike, modelska orodja, definicije agentov,
   usmerjevalnike) kot `dependencies`.
4. Če je pred modelom projektna povezava ali prehod, preverite
   oba konca in dejansko različico zalednega sistema. Delujoča povezava ne pomeni odobritve
   modela.
5. Predhodno preverjanje znova zaženite po vsaki spremembi različice, regije ali SKU-ja, po obvestilu
   ponudnika in vsak mesec.

## Predhodno preverjanje Foundry Local

### Kaj preverja

Preverjanja se izvajajo v tem vrstnem redu. Python in SDK izvirata iz okolja,
preverjanja kataloga iz dveh shranjenih datotek kataloga, sonda pa iz dejanskega izvajanja:

1. Python je različice od 3.11 do 3.14, kar je obseg pripetega SDK-ja.
2. Nameščeni `foundry-local-sdk` je natanko pripeta izdaja.
3. Vzdevek je v katalogu. Noben drug model ni uporabljen namesto njega.
4. Vzdevek in njegova različica za CPU izvirata iz vira `Public` z licenco
   `apache-2.0` ali `MIT` ; različica za CPU navaja velikost prenosa. Sporočena je
   tudi velikost, da jo lahko udeleženec vidi pred prenosom.
5. Za lekcijo o agentih mora biti zastavica kataloga za klicanje orodij nastavljena na true. Če je zastavica nastavljena na false
   ali je katalog sploh ne navaja, model v obeh primerih ni primeren.
6. Sonda uspe. Model je sprejet na podlagi svojega delovanja, ne zastavice: model
   lahko poroča, da je zastavica nastavljena na true, a kljub temu ne uspe izvesti povratnega klica orodja. Za lekcijo o klepetu
   je potreben kratek odgovor, za lekcijo o agentih pa povratni klic orodja.

Brez `--live` sonde ni, zato je najboljši rezultat NOT EXECUTED
(`probe_not_run`, oziroma `sdk_not_installed` če SDK manjka). Sprejeta je samo uspešna
sonda. Zavrnitev ima vedno prednost pred razlogom NOT EXECUTED, navedena pa sta oba
.

Manjkajoči vzdevek je tu razlog za zavrnitev. V lekciji vzdevek razrešite v kodi
med izvajanjem in ob preskoku izpišite jasno sporočilo; nikoli ne uporabite drugega modela namesto njega.

### Shranjevanje kataloga

Orodje bere katalog iz dveh datotek, shranjenih iz CLI-ja Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Ob prvem zagonu tega CLI-ja se zažene storitev Foundry Local, prenesejo pa se lahko tudi
izvajalni ponudniki. Predhodno preverjanje CLI-ja nikoli ne zažene. Windows PowerShell 5.1
pri preusmerjanju zapiše v kodiranju UTF-16 z `>`; orodje bere samo UTF-8 in sporoči napako
`catalog_unreadable` namesto ugibanja.

### Zagon

Lekcija o agentih z vzdevkom, katerega zastavica kataloga je nastavljena na false:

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

Preverjeni datum je današnji datum v UTC. Ta naprava nima nameščenega Foundry Local, zato
je zavrnitev navedena ob razlogu NOT EXECUTED. Vzdevek, ki prestane
vsa preverjanja kataloga v napravi brez Foundry Local, dobi rezultat NOT EXECUTED, kar
nikoli ne pomeni napake ali prenosa:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python in SDK

| Python | Nameščeni SDK | Rezultat |
|---|---|---|
| od 3.11 do 3.14 | `foundry-local-sdk` 2.4.1 | Nadaljujte s preverjanji kataloga. |
| od 3.11 do 3.14 | katera koli druga različica | REJECTED, `sdk_outside_pin`. |
| od 3.11 do 3.14 | Nič | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ali novejša oziroma starejša od 3.11 | Karkoli | REJECTED, `python_version_unsupported`. |

SDK pripnite v datoteki requirements lekcije, kot je prikazano:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Kolesa različic 2.4.1 in 2.5.0 deklarirajo `Requires-Python: <3.15,>=3.11`. Brez oznake
pip v Pythonu 3.15 tiho izbere staro vejo 1.2.x (Namesto napake je bila opažena različica
1.2.4) . Z njo pip jasno sporoči napako. Nikoli ne zaženite
`pip install foundry-local`: to ime je nepovezano nadomestno ime drugega ponudnika.
Namestite iz vira paketov, ki ga je odobrila vaša organizacija. Predhodno preverjanje je
strožje od preverjanja pip `==`: predizdaja, poizdaja ali lokalna različica, kot je
`2.4.1+cpu` , je `sdk_outside_pin`.

Dimni preizkusi, zabeleženi ob izbiri pripete različice, so pokazali, da uradni potek
vremenskega orodja pravilno odgovarja z različico `qwen2.5-0.5b` v SDK-jih 2.2.1, 2.3.0, 2.3.1, 2.4.0
in 2.4.1, SDK 2.5.0 pa ga zavrne. Pred spremembo pripete različice zaženite
sondo v živo.

### Sonda v živo

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Z `--live` in brez datotek kataloga seznami vzdevkov in različic izvirajo iz
nameščenega SDK-ja. Če sta na voljo obe datoteki kataloga, je katalog določen v datotekah, SDK
pa se uporablja samo za sondo. `--cache-dir` SDK usmeri v predpomnilnik modelov.

- Različica mora biti že v lokalnem predpomnilniku. Različica, ki ni v predpomnilniku, je
  preskočena ((NOT EXECUTED) `probe_skipped`) in se nikoli ne prenese.
- Lekcija o klepetu uspe, če je odgovor dolg od 1 do 40 besed.
- Lekcija o agentih uspe, če se izvede povratni klic orodja samo za branje,
  `lookup_course_topic`: model mora poklicati orodje, uporabiti pravilno ime in
  veljavne argumente, poizvedba mora najti temo, končni odgovor pa mora
  uporabiti rezultat.
- Besedilo napake sonde je skrajšano na 500 znakov. Ker lahko vsebuje lokalne poti, ga
  preberite, preden ga delite.
- Predhodno preverjanje nikoli ne kliče funkcij SDK-ja, ki prenašajo model ali
  izvajalne ponudnike, registrirajo model ali zaženejo spletno storitev. Preizkus ne uspe, če se
  eno od teh imen pojavi v kodi.
- Potek v živo še ni bil preizkušen z dejanskim SDK-jem. Glejte konec te datoteke.

### Življenjski cikel lokalnih modelov

Pravilnika o življenjskem ciklu ali umiku Foundry Local nismo našli. V zahtevku za spremembo zabeležite »obvestilo
ni bilo najdeno« z datumom in viri, ki ste jih preverili, ter
preverite znova pred objavo in vsak mesec. Predhodno preverjanje tega ne more storiti namesto vas.
Opazi lahko samo, da je vzdevek izginil iz kataloga (`alias_missing`).

Vzdevek `phi-3` doda opozorilo `older_family`: v novih
primerih raje uporabite novejšo družino. To je priporočilo glede aktualnosti, ne obvestilo o umiku, opozorilo pa
nikoli ne spremeni odločitve.

## Pravila in njihovi preizkusi

Vsako pravilo, razlog NOT EXECUTED in opozorilo ima poimenovan preizkus `test_` ter svojo
kodo. Varovalni preizkus v `tests/test_guards.py` ne uspe, če se te tabele in
koda ne ujemajo.

### Pravila življenjskega cikla

| Pravilo | Vrsta | Pomen | Preizkus |
|---|---|---|---|
| `inventory_incomplete` | nepreverjeno | Manjka vzorčna pot, model, lokacija ali vrsta uvedbe. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | nepreverjeno | Različica je prazna ali nastavljena na latest, default oziroma auto, ne pa na točno pregledano različico. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | izključeno | Uvedba razreši drugo različico od pregledane. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | izključeno | Pravilnik nadgradnje lahko uvedbo premakne na drugo različico. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | nepreverjeno | Pravilnik nadgradnje ni zabeležen. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | nepreverjeno | Za model in različico ni zapisa o življenjskem ciklu. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | nepreverjeno | Zapisi se nanašajo na drugo lokacijo, zato za to lokacijo ni dokazov. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | nepreverjeno | Zapisi se nanašajo na drugo vrsto uvedbe, zato za to vrsto uvedbe ni dokazov. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | nepreverjeno | Dva zapisa za isti nabor vrednosti se ne strinjata glede stopnje ali datumov. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | izključeno | Stopnja je predogledna. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | izključeno | Stopnja je zastarela. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | izključeno | Stopnja je v postopku opuščanja, opuščena ali umaknjena. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | nepreverjeno | Stopnja ni splošno razpoložljiva in je predhodno preverjanje ne pozna (na primer Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | nepreverjeno | Datum opustitve manjka ali ni veljaven datum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | nepreverjeno | Datum umika manjka ali ni veljaven datum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | izključeno | Opustitev je na datum preseka ali pred njim (nepreverjeno, če je datum spodnja meja). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | izključeno | Umik je na datum preseka ali pred njim (nepreverjeno, če je datum spodnja meja). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | nepreverjeno | Spodnja meja velja samo za javni oblak in model, ki ni dodatno učljiv. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | nepreverjeno | Za mejnik ni dokaznega besedila, ki bi pojasnjevalo izvor njegovega datuma. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | nepreverjeno | Zapis ne navaja nobenega vira. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | nepreverjeno | Manjka datum preverjanja v UTC, ni veljaven datum ali je poznejši od referenčnega datuma. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | nepreverjeno | Preverjanje je za več kot en koledarski mesec starejše od referenčnega datuma. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | izključeno ali nepreverjeno, kadar je odvisnost | Skrita odvisnost (ocenjevalnik, modelsko orodje, definicija agenta, usmerjevalnik) ni prestala istih pravil. | `LifecycleRuleTests.test_ineligible_dependency` |

### Življenjski cikel: NOT EXECUTED

| Razlog | Vrsta | Pomen | Preizkus |
|---|---|---|---|
| `no_inventory` | ni izvedeno | V inventarju ni naveden noben objavljen vzorec, zato ni bilo nič preverjeno. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ni izvedeno | Ni zapisov o življenjskem ciklu, zato ničesar ni mogoče podpreti z dokazi. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ni izvedeno | Podatki o življenjskem ciklu so bili izvoženi brez prijave; niso dokaz. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ni izvedeno | Datoteka s podatki manjka, ni v obliki JSON UTF-8 ali je napačne oblike. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Pravila Foundry Local

| Pravilo | Vrsta | Pomen | Preizkus |
|---|---|---|---|
| `python_version_unsupported` | zavrnjeno | Python ni v razponu od 3.11 do 3.14, ki ga podpira pripeti SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | zavrnjeno | Nameščeni foundry-local-sdk ni natanko pripeta izdaja. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | zavrnjeno | Vzdevka ni v katalogu. Noben drug model ni uporabljen namesto njega. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | zavrnjeno | Zapis vzdevka ali njegova različica za CPU ne izvira iz vira Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | zavrnjeno | Licenca manjka ali ni apache-2.0 oziroma MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | zavrnjeno | Vzdevek nima različice za CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | zavrnjeno | Različica za CPU ne navaja velikosti prenosa. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | zavrnjeno | Lekcija za agenta zahteva klicanje orodij, zastavica kataloga pa je false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | zavrnjeno | Lekcija za agenta zahteva klicanje orodij, v katalogu pa zastavice ni. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | zavrnjeno | Preverjanje je bilo izvedeno, vendar ga model ni uspešno opravil, ne glede na vrednost zastavice. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NI IZVEDENO

| Razlog | Vrsta | Pomen | Preizkus |
|---|---|---|---|
| `sdk_not_installed` | ni izvedeno | foundry-local-sdk ni nameščen, zato Foundry Local ni na voljo. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ni izvedeno | Podatki kataloga niso bili podani. Podajte obe datoteki kataloga ali uporabite --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ni izvedeno | Datoteka kataloga manjka, ni v obliki UTF-8 JSON ali ima napačno strukturo. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ni izvedeno | Preverjanje v živo ni bilo zahtevano. Podajte --live z različico, ki je v predpomnilniku. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ni izvedeno | Različice ni v lokalnem predpomnilniku modelov; ta predhodni pregled ne prenaša ničesar. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ni izvedeno | Izvajalnega okolja v živo ni bilo mogoče odpreti. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: opozorila

| Opozorilo | Vrsta | Pomen | Preizkus |
|---|---|---|---|
| `older_family` | opozorilo | Družina phi-3 je starejša; pri novih vzorcih dajte prednost novejši družini. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | opozorilo | Preverjanje se je končalo, vendar pri zapiranju SDK-ja ni uspelo. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Drugi primeri in njihovi preizkusi

| Primer | Preizkus |
|---|---|
| Dokazano ustrezna kombinacija, pri kateri sta oba mejnika pozneje, je sprejeta | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Mejnik na presečnem datumu je zavrnjen | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Spodnja meja, ki je en dan za presečnim datumom, je sprejeta | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Vzorec je zavrnjen, če je kateri koli mejnik znotraj časovnega okna | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Presečni datum se omeji na konec meseca | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` različica 2025-12-11, umik 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` različica 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Opustitev, ki je navedena samo v opombi | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Vsak primer zavrnitve sproži svoje pravilo | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Vzorec je zavrnjen, če je ocenjevalnik že opuščen | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Izvoz brez preverjanja pristnosti NI IZVEDEN | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Pri vsakem izidu življenjskega cikla je zabeleženo nič omrežnih klicev | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Lekcija za klepet je sprejeta samo po uspešno opravljenem preverjanju | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Lekcija za agenta je sprejeta samo po uspešni izmenjavi z orodjem | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Računalnik brez Foundry Local ne izvede preverjanja in ničesar ne odpre | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Izvajanje v živo ne poseže v različico, ki ni v predpomnilniku | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Testni podatki

Vsi testni podatki so datoteke JSON brez povezave in vsebujejo `description`. Noben ne vsebuje najemnika,
naročnine, imena uvedbe, ključa ali končne točke.

| Testni primer | Vsebina |
|---|---|
| `lifecycle/records.json` | Zapisi življenjskega cikla. Datoteki `gpt-5.2`, `gpt-4o-mini` in `mistral-document-ai-2512` vsebujeta vrednosti, prebrane iz regionalnega seznama modelov in urnika umikov 2026-12-11 (pri čemer je `gpt-5.2` datum opustitve spodnja meja). Vsak `example-*` zapis je SINTETIČEN. |
| `lifecycle/records_unauthenticated.json` | Izvoz, pri katerem je bil izveden poskus brez prijave. |
| `lifecycle/inventory_eligible.json` | SINTETIČNI vzorci, ki so sprejeti na dan 2026-12-11. |
| `lifecycle/inventory_regression.json` | Trije regresijski vzorci, vsi zavrnjeni na dan 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SINTETIČNI vzorci, od katerih vsak sproži eno pravilo. |
| `lifecycle/inventory_empty.json` | Ni vzorcev: NI IZVEDENO. |
| `foundry_local/aliases.json` | Struktura datoteke `foundry model list -o json`: devet zapisov, kopiranih iz resničnega izvoza, in trije SINTETIČNI `example-*` zapisi za pravila o viru, licenci in velikosti. |
| `foundry_local/variants.json` | Struktura datoteke `foundry model list --variants -o json`, z enako razdelitvijo na resnične in SINTETIČNE zapise. |
| `foundry_local/environments.json` | Poimenovane kombinacije Pythona in SDK-jev, vključno s Pythonom 3.15 ter SDK-jema 2.5.0 in 1.2.4. To so opisi, ne dejanski tolmači. |
| `foundry_local/probe_results.json` | Rezultati preverjanja, uporabljeni kot nadomestki za preizkus. Dve napaki sta zabeleženi pri SDK-ju 2.5.0; uspešni rezultat in oblika za različico, ki ni v predpomnilniku, sta umetno sestavljena. |

Poti v popisih so nadomestne vrednosti, ne datoteke v tem repozitoriju.
Datumi v resničnih zapisih so bili prebrani 2026-12-11 in bodo zastareli: osvežite
jih iz virov, preden se nanje zanesete pri novi odločitvi.

## Kaj ni bilo preverjeno

- Preverjanje Foundry Local v živo ni bilo izvedeno z resničnim SDK-jem. Preizkusi
  ga izvajajo samo prek ponarejenega SDK-ja (`tests/_fake_sdk.py`).
- Ni preverjeno, ali inicializacija SDK-ja ali izpis njegovega kataloga povzroča
  omrežne zahteve. Predpostavite, da `--live` lahko uporablja omrežje.
- Ni preverjeno, kako se katalog SDK-ja preslika v `Public` izvorni vir. V enem
  zabeleženem izvajanju je SDK izpisal 52 vzdevkov, CLI pa 53, ne da bi navedel
  `deepseek-r1-1.5b`. Katalog v živo za ta vzdevek navaja `alias_missing` in izvoz CLI-ja
  kot `no_cpu_variant`. Oba zavrneta.
- Oblike izhodov ukazov `az cognitiveservices model list` in ukaza, ki
  izpiše uvedbe, niso preverjene.
- Zabeležene napake so bile ugotovljene pri SDK-ju 2.5.0, ne pri pripeti različici 2.4.1. Preverjanje
  `lookup_course_topic` ni bilo izvedeno pri različici 2.4.1.
- Predpostavlja se ena različica CPU za vsak vzdevek: prva na seznamu.
- Datum in ura brez odmika se razumeta kot UTC.
- Preizkusi zaščitnih mehanizmov so opozorilniki, ne dokazi. Pregledujejo uvoze in imena ter
  ne morejo dokazati, da nobena pot izvajanja ne doseže omrežja.
- Preizkusi so bili izvedeni samo v sistemu Windows, s Pythonom od 3.10 do 3.15.2. Primer za Python 3.15 pri predhodnem pregledu Foundry Local
  je preverjen v opisanem okolju,
  ne pa s SDK-jem v resničnem tolmaču 3.15, ker pripeti SDK
  ne podpira različice 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->