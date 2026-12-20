# Väikese keelemudeli käitamine oma arvutis Foundry Localiga

Tere tulemast! See valikuline lisa näitab, kuidas käitada **keelemudelit** (programmi, mis loeb teksti ja kirjutab teksti) täielikult **oma arvutis**. Põhitee ei nõua kontot, võtit ega makset ning mudelit ei laadita alla enne, kui annad selleks loa.

Annad mudelile kaks väikest ülesannet. Esiteks sorteerib see 20 väljamõeldud kursuse toe küsimust viie sildi alla ning sina **hindad** selle vastuseid lihtsate Pythoni reeglite abil. Teiseks vastab see küsimusele, küsides väikeselt kirjutuskaitstud otsingufunktsioonilt, (milline **tööriist**) käsitleb mingit teemat. Väga väike mudel teeb palju vigu, ja see ongi selle õppetunni mõte: mõõdad vigu, loed osa neist käsitsi läbi ja otsustad, kui palju saad mudelit usaldada.

Ükski teine õppetund sellest ei sõltu, nii et võid selle praegu vahele jätta ja tulla tagasi siis, kui soovid.

## Mida õpid

* Mis on Foundry Local ja kuidas käitada mudelit selle Pythoni SDK-ga
* Kuidas vaadata mudeli kohta käivat teavet (suurus, litsents, seade) *enne* kui nõustud selle alla laadima
* Kuidas saata üks vestlussõnum ning lugeda vastust, tokenite arvu ja ajakulu
* Kuidas hinnata mudelit 20 märgendatud küsimuse põhjal ja miks peab skoori juures olema nimetaja *nimetaja* („6 küsimust 20-st”, mitte ainult protsent)
* Kuidas vaadata üks vale vastus käsitsi üle ja otsustada, kas tegemist on mudeli vea, vaieldava sildi või hindaja probleemiga
* Kuidas saab mudel tööriista turvaliselt kasutada: kontrollida argumente, käivitada kirjutuskaitstud funktsiooni ja saata tulemus tagasi

## Mis on Foundry Local?

**Foundry Local** on Microsofti käituskeskkond tehisintellekti mudelite käitamiseks oma seadmes. See pakub Pythoni **SDK-d** (tarkvaraarenduskomplekt: pakett, mis võimaldab sinu koodil seda kasutada), igapäevastele arvutitele sobivate mudelite kataloogi ja riistvara automaatset kasutamist, varuvariandina protsessor. Iga mudel võib olla saadaval mitme *variandina*. Variant on mudeli üks järk, mis on mõeldud kindlat tüüpi riistvara jaoks: protsessorile (CPU), graafikakaardile (GPU) või närvitöötlusseadmele (NPU). Selles õppetunnis küsitakse alati protsessorivarianti, et kõik õppijad saaksid samasuguse käivituskogemuse.

SDK abil töötab mudel **otse sinu Pythoni programmis**, , nii et eraldi serverit pole vaja käivitada. Foundry Localil on ka käsureatööriist, (mis on veel eelvaates,) ja valikuline kohalik veebiserver. Selles õppetunnis ei kasutata kumbagi.

Kas see on privaatne? Microsofti dokumentatsiooni järgi töödeldakse viipasid ja vastuseid seadmes ning Foundry Local võib endiselt kasutada võrku mudelite ja komponentide allalaadimiseks ning valikulise diagnostika jaoks. Azure’i tellimust pole vaja. Kohalik käitamine hoiab sinu teksti arvutis, kuid ei taga, et mudel oleks õige või ohutu, seega loe enne mudeli kasutamist millekski päris elus vastutustundliku kasutamise jaotist.

Mõned selles õppetunnis kasutatavad mõisted:

| Sõna | Tähendus siin |
|---|---|
| mudel | suur numbritega fail, mis muudab sinu teksti vastuseks |
| alias | mudeli lühinimi kataloogis, näiteks `qwen2.5-0.5b` (tähendab `0.5b` umbes poolt miljardit muudetavat arvu, mis on väga vähe võrreldes majutatud vestlusteenuste taga olevate mudelitega) |
| token | väike tekstiosa, umbes lühike sõna või sõnaosa |
| õige silt | vastus, mille otsustasime õigeks *enne* kui ükski mudel küsimust nägi |
| nimetaja | koguarv, mille põhjal skoor arvutatakse: väljendis „6 küsimust 20-st” on nimetaja 20 |
| tööriist | tavaline funktsioon, mille käivitamist mudel võib *paluda* sinu koodil |

## Enne alustamist

| Vajalikud asjad | Üksikasjad |
|---|---|
| Python | 3.11–3.14, vahemik, mida fikseeritud SDK versioon toetab. Käitasime õppetundi päris mudeliga Python 3.13.14 peal ja ühikteste vahemiku kõigis versioonides (vaata [Mida testisime ja mida mitte](#what-we-tested-and-what-we-did-not)) |
| Kettaruum | umbes 300 MB Pythoni pakettide jaoks ning lisaks 822 MB meie testitud mudeli jaoks, kui oled nõustunud selle alla laadima |
| Mälu | meie käivitustel kasutas skript kõige rohkem umbes 1,6 GB |
| Aeg | varu mõni minut. Meie käivitustel kulus SDK-l käivitumiseks 20–36 sekundit ja kogu õppetund võttis 97 sekundit (meie kiireim skripti käivitamine) kuni 213 sekundini (märkmiku käivitamine) hõivatud arvutis |
| Konto, võti või makse | mitte ühtegi |
| Testitud keskkond | Windows 11 x64 sülearvuti, mudel käivitatud protsessoril (vaata platvormide erinevusi) |

Kui sa pole veel kursuse jaoks Pythonit seadistanud, alusta juhendist [Koodi käivitamine](../../0-course-setup/how-to-run.md).

## Paigaldamine

Ava selles kaustas terminal (`lessons/X-Extras/X2-FoundryLocal`) ja loo **virtuaalkeskkond**. See on privaatne pakettide kaust, nii et see õppetund ei muuda sinu teisi Pythoni keskkondi.

Windowsis (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

macOS-is või Linuxis (testisime ainult Windowsi käske):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` peab väljastama versiooni vahemikus 3.11–3.14. Kui kasutad selle asemel kursuse conda-keskkonda, käivita `python --version` seal kõigepealt, sest seda SDK-d ei saa vanematele ega uuematele versioonidele paigaldada. `pip install -r requirements.txt` seejärel paigaldab SDK ja selle vajalikud komponendid; see on ainus paigaldusetapp. Foundry Locali käsureatööriista pole vaja paigaldada.

Skript ei vaja midagi enamat. Et käivitada **märkmik** uuest virtuaalkeskkonnast, vajab see keskkond ka märkmiku tuuma: käivita `pip install ipykernel` seal (käitasime märkmikku käsuga `ipykernel` 7.4.0), või kasuta kursuse conda-keskkonda, kus see on juba olemas.

### Miks just see SDK versioon?

`requirements.txt` sisaldab üht rida: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fikseerib sihilikult ühe versiooni. Valisime uusima versiooni, mis läbis meie kontrollid, mitte uusima olemasoleva versiooni: 2026-12-11 oli meie kasutatud paketiindeksis uusim versioon 2.5.0. Väikeses tööriistatestis, mis ei kuulu selle kausta juurde, (üks ilmastikutööriist, millele järgnes teine päring, mis saatis tööriista tulemuse tagasi), kasutas versioon 2.4.1 tulemust vastuses, kuid versioon 2.5.0 tegi sama tööriistakutse ja vastas seejärel: „Mul on kahju, aga ma ei saa selle päringuga aidata.” Käitasime selle testi 2026-12-11 versioonidega 2.4.1 ja 2.5.0. Varasemad kontrollid versioonidega 2.2.1, 2.3.0, 2.3.1 ja 2.4.0 andsid samuti õige vastuse ning me ei korranud neid. Tavaline vestlus töötas versiooniga 2.5.0. Testis kasutati üht väga väikest mudelit, seega ei saa öelda, kas see mõjutab suuremaid mudeleid, ning me ei käivitanud selle õppetunni skripti versiooniga 2.5.0. Fikseerime versiooni 2.4.1. Kui soovid hiljem uuemat SDK-d, käivita enne selle usaldamist uuesti ühiktestid ja tööriista etapp.
* **`; python_version < "3.15"`** on *märgis*. See ütleb pipile, et kasutada seda rida ainult Pythonis, mis on vanem kui 3.15, sest SDK enda metaandmete järgi toetab see Pythonit versioonides 3.11–3.14. Python 3.15 peal väljastab pip teate `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` ega paigalda midagi ning skript peatub seejärel selge teatega (vaata tõrkeotsingut).
* Paketi nimi on **`foundry-local-sdk`**. Pakett nimega `foundry-local` (ilma `-sdk`) ei ole see SDK, seega ära seda paigalda.

### Kontrolli paigaldust (Ühtegi mudelit ei laadita alla)

```powershell
python foundry_local_labeller.py --list
```

See käivitab Foundry Locali, kuvab mudelid, mida see õppetund saab kasutada, ega laadi alla ühtegi mudelit. Meie käivitustel kulus esmakordseks käivituseks 20–36 sekundit. Loend on sihilikult piiratud: mudeli litsents peab olema märgitud kui `apache-2.0` või `mit`, sellel peab olema protsessorivariant ning see peab olema vestluse või koodi jaoks mõeldud tekstimudel.

*Näidiskäivitus 2026-12-11: Windows 11 x64 sülearvuti, Python 3.13.14, SDK 2.4.1 (väljavõte: kolm rida käsu tegelikust väljundist `--list` , ülejäänud read on välja jäetud):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Igal real kuvatakse alias, allalaaditava faili suurus, kas SDK leidis mudeli otsitud kaustast (`downloaded`)ja kas kataloogi järgi toetab mudel tööriistakutseid. Viimane on väljaandja väide, mitte tõend, seega kontrollib õppetund seda päris edasi-tagasi vooruga jaotises „Las mudel kutsub tööriista”. Testisime ainult `qwen2.5-0.5b`. Ülejäänud read näitavad, mida sinu enda kataloog pakub.

Siin `downloaded=no` kuvati see teade, kuigi mudel oli juba selles arvutis olemas, sest me polnud skriptile öelnud, kus mudelid asuvad. „Vaata enne allalaadimist” ja tõrkeotsing selgitavad, miks.

## Vaata enne allalaadimist

Mudel on suur fail, seega ei tohiks õppetund seda sinu teadmata alla laadida. See õppetund ei tee seda kunagi. Kui mudel puudub, kuvab skript esmalt teabe ja peatub ning laadib mudeli alla ainult siis, kui lisad `--consent-download` (märkmikus, kui muudad `I_CONSENT_TO_DOWNLOAD` väärtuseks `True`).

| Olukord | Mis juhtub |
|---|---|
| Mudel on juba sinu arvutis | Midagi pole vaja alla laadida ja õppetund jätkub |
| Mudel puudub ja sa pole selle allalaadimisega nõustunud | Skript kuvab teabe, ütleb, et midagi ei laaditud alla, ja peatub väljumiskoodiga 2 |
| Mudel puudub ja lisasid `--consent-download` | Skript laadib selle alla, kuvades iga 10 protsendi kohta ühe rea, ning jätkab |

Teave sisaldab aliast, täpset varianti, seadet, allalaaditava faili suurust, litsentsi ja kausta, kuhu failid salvestataks. Järgmisena on näha, mida nägime arvutis, kus SDK vaikimisi mudelikaust oli tühi:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Näidiskäivitus 2026-12-11: Windows 11 x64 sülearvuti, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (tegelik väljund, väljumiskood 2, midagi ei laaditud alla):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Loe see teave läbi, enne kui nõustud. Kontrolli, kas sul on piisavalt kettaruumi ja sobiv võrguühendus, ning loe mudeli litsentsi. Loetletud litsents on väljaandja väide, seega loe päris litsentsi enne, kui mudeli põhjal midagi lood. Nõustumiseks:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Me ei käivitanud allalaadimist, sest mudel oli juba kasutatud arvutis olemas, nii et näitamiseks pole tegelikku allalaadimisväljundit. Otsustusloogikat kontrollivad ühiktestid, mis kasutavad võltsmudelit.

Kui laadisid mudeleid juba alla Foundry Locali käsureatööriistaga, võib SDK otsida neid teisest kaustast kui see, mida tööriist kasutas. Meie arvutis juhtuski nii: SDK teatas `cached: False` kuni lisasime `--cache-dir <folder with your downloaded models>`. Käsureatööriista `foundry cache location` näitab selle kausta asukohta.

## ✍️ Näide: [Küsimuste märgendamine ja tööriista kasutamine Foundry Localiga](X2-FoundryLocal.ipynb)

Ava [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) märkmik ja käivita lahtrid ükshaaval. Vali tuum (Pythoni keskkond) milles käivitasid `pip install -r requirements.txt`. Märkmik selgitab igat sammu jooksvalt ning sisaldab ühe päris käivituse väljundit, et saaksid oma tulemusi võrrelda. Mudelit ei laadita alla, välja arvatud juhul, kui muudad `I_CONSENT_TO_DOWNLOAD`.

Eelistad terminali? Käivita sama õppetund skriptina sellest kaustast:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Suvand | Mida see teeb |
|---|---|
| `--alias` | Kasutatav mudelialias. See on kohustuslik ja sellel pole vaikeväärtust. `qwen2.5-0.5b` on alias, mida me *testisime*, mitte soovitus |
| `--list` | Loetleb mudelid, mida see õppetund saab kasutada, ja peatub seejärel |
| `--cache-dir` | Kaust, kuhu sinu allalaaditud mudelid salvestatakse. Jäta see välja, et kasutada SDK vaikekausta |
| `--consent-download` | Nõustub mudeli allalaadimisega, kui see puudub |
| `--system-prompt-file` | Kasutab sisseehitatud süsteemiviiba asemel sinu enda tekstifailis olevat süsteemiviipa |
| `--limit N` | Kasutab ainult esimest N küsimust. Seejärel on skoori nimetaja N |
| `--skip-tool` | Jätab tööriista edasi-tagasi vooru vahele |
| `--results-json` | Kirjutab töötlemata vastused, ajad ja skoori JSON-faili |
| `--questions` | Kasutab teist sildistatud küsimuste faili |

Skript väljub koodiga 0, kui see lõpetas, 1, kui midagi ebaõnnestus, ja 2, kui see jättis midagi vahele (näiteks kataloogis puuduv alias või mudel, mida pole alla laaditud ja mille jaoks pole nõusolekut antud).

`qwen2.5-0.5b` on vanemast perekonnast pärit väga väike mudel. Uuem väike mudel võib paremini hakkama saada, kuid me ei katsetanud ühtegi teist mudelit ning iga uue mudeli jaoks oleks vaja eraldi allalaadimisotsust ja kontrolle.

Alltoodud väljundid pärinevad meie skripti ja märkmiku käivitustest. Need kõik on ehtsad ning neid pole muudetud, välja arvatud juhul, kui ploki juures on kirjas „väljavõte“.

> **Näidiskäivitus 11.12.2026, Windows 11 x64 sülearvuti (Intel Core Ultra 9 285H, 63 GB mälu; mudel töötas protsessoril; arvutit jagati teiste programmidega ja see oli sel ajal koormatud), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Mudel oli selles arvutis juba olemas ja me suunasime `--cache-dir` sellele. Teie ajad erinevad.

## Üks vestluse lõpetamine

Üks **vestluse lõpetamine** on üks küsimus ja üks vastus. Skript laadib mudeli mällu (märkmiku käivitamisel 9,2 sekundit) ja palub sellel selgitada ühe lausega pertseptroni; vastuse pikkus on piiratud 80 tokeniga, et aeglane arvuti ei peaks pikka esseed ootama.

*Näidiskäivitus 11.12.2026, SDK 2.4.1, alias `qwen2.5-0.5b` (skripti käivitus, väljavõte):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Mida tähele panna:

* Vastus katkeb lause keskelt. `finish: length` näitab, et selle lõpetas meie 80 tokeni piirang, mitte mudel. `finish: stop` tähendaks, et mudel lõpetas ise.
* Palusime *üht* lauset, kuid saime mitu. Väikesed mudelid eiravad sageli pikkuse juhiseid.
* Ladus tekst ei tähenda tingimata õigsust. „Binaarne klassifitseerimine“ tähendab kaht klassi, kuid vastuses öeldakse „kaks või enam rühma“. Sujuv tekst võib vea varjata, mistõttu hindab ülejäänud õppetund vastuseid selle asemel, et usaldada nende kõla.
* Temperatuur on 0, mis tähendab, et mudel valib alati kõige tõenäolisema järgmise tokeni, nii et sama küsimus peaks andma sama vastuse. See muudab tulemused *korratavaks*. See ei muuda neid õigeks.

## Sildistage küsimused ja hinnake vastuseid

`support_questions.json` sisaldab 20 **väljamõeldud** küsimust, mida õppija võiks sellele kursusele esitada, ilma päris õppijate andmeid kasutamata. Igal küsimusel on kuldsilt. Silte on viis (`setup`, `notebook`, `concept`, `ethics` ning `other`) ja iga sildi kohta on neli küsimust. Programm, mis arvaks alati *sama* silti, saaks 20-st 4 õigesti, nagu ka juhuslik arvamine keskmiselt (üks viiest). Selle tulemuse peab mudel ületama, et näidata, et sellest on üldse kasu.

Süsteemi **viip** on juhis, mida mudel loeb enne iga küsimust. Siin on sisseehitatud viip:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Iga küsimus saadetakse mudelile kujul `Question: <the question>` millele järgneb `Label:`, uues vestlusseansis, nii et üks küsimus ei näe kunagi teist. Iga vastuse pikkus on piiratud 16 tokeniga.

Mudelid ei vasta alati ühe puhta sõnaga, seega on hindaja range ja lihtne. `normalise_answer` eemaldab mõlemast otsast tühikud, teisendab vastuse väiketähtedeks ja säilitab selle **esimese järjestikuse tähejada**. Seega `Setup.` ja `**Setup**` muutuvad `setup`, ning `I think this is about ethics` muutub `i`, mis pole silt. Tühi vastus või vastus, mis pole üks viiest sildist, loetakse **kehtetuks**. See on vale vastus ja läheb siiski 20 vastuse koguarvu sisse. Te võite selle reegliga mitte nõustuda. See on reegel, mille *me* kirjutasime, ning teistsugune reegel annaks teistsuguse skoori.

`score_labels` võrdleb normaliseeritud vastuseid kuldsiltidega. See tagastab õigete vastuste arvu, koguarvu (nimetaja), kehtetute vastuste arvu ja **segadustabeli**: üks rida iga kuldsildi kohta ja üks veerg iga vastuse kohta, nii et õiged vastused paiknevad diagonaalil. Protsenti ei prindita, sest 20 küsimuse põhjal arvutatud protsent jätab tegelikkusest täpsema mulje.

*Näidiskäivitus 11.12.2026, SDK 2.4.1, alias `qwen2.5-0.5b` (skripti käivitus sisseehitatud viibaga, väljavõte):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Kuidas seda lugeda:

* Mudel vastas õigesti **6 küsimusele 20-st** , võrreldes 4 küsimusega 20-st ühe sildi pideva arvamise korral. Kaks küsimust rohkem on **mitte** tõend heast klassifikaatorist ning kõigest 20 küsimuse puhul võib üks või kaks vastust tulemust muuta.
* Mudel ei vastanud **kordagi** sõnadega `concept` ega `other`. Ta vastas sõnadega `notebook` 8 korda ja `ethics` 7 korda, nii et 20 vastusest 15 kasutasid vaid neid kahte sõna.
* 20 vastusest 3 olid **kehtetud**: `activation`, `convolutions` ning `language` on küsimusest kopeeritud sõnad, mitte sildid.
* Vastused on lühikesed (kõigi 20 vastuse peale kokku 37 genereerimistokenit), kuid juhised ja küsimus saadetakse iga päringuga uuesti. Sellest tulevad 2636 viibatokenit.
* Ajad pärinevad koormatud ja jagatud arvutist. Samad 20 küsimust võtsid selles skripti käivituses 70,21 sekundit ja märkmiku käivituses 84,74 sekundit; ka märkmik andis samad 20 töötlemata vastust.

### Ühe viibamuudatuse aus kirjeldus

Pärast esimest käivitust proovisime viiba **üht** muudatust: viimane rida, `Reply with the label only: one lowercase word and nothing else.`, muutus kujule `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Siin on kõik meie käivitused:

| Käivitus (skript või märkmik) | Viip | Õigeid | Kehtetuid | 20 päringu aeg |
|---|---|---|---|---|
| Skript | Sisseehitatud | 6 küsimust 20-st | 3 küsimust 20-st | 70,21 s |
| Märkmik | Sisseehitatud | 6 küsimust 20-st | 3 küsimust 20-st | 84,74 s |
| Skript | Muudetud viimane rida | 7 küsimust 20-st | 4 küsimust 20-st | 47,83 s |

* Muudetud rida muutis **15 vastust 20-st** (pärast normaliseerimist jäi samaks vaid 5), ent skoor muutus ühe küsimuse võrra (6-lt 7-le küsimusele 20-st) ja kehtetute vastuste arv suurenes 3-lt 4-le. Muudatus, mis nihutab 20 küsimusest koosneva valimi skoori ühe küsimuse võrra, on müra, mitte edasiminek.
* Mudelil tekkis pimeala teises kohas. Sisseehitatud viibaga ei vastanud see kordagi `concept` ega `other`. Muudetud reaga ei vastanud see kordagi `setup` ega `notebook`.
* Muutsime viipa *pärast* seda, kui olime lugenud mudeli vigu neis samades 20 küsimuses, mistõttu tulemus 7 küsimust 20-st ei ole **erapooletu hinnang** selle kohta, kuidas muudetud viip uute küsimustega toimiks. Küsimustel ja viibal on ka samad autorid. Käsitlege kõiki neid arve klassiruumi harjutuse, mitte võrdlusuuringuna.

## Vaadake üks viga käsitsi üle

Skoor ei näita, *miks* vastus oli vale, seega lõpetab skript sildistamise kõigi küsimuste loendiga, mida ta õigeks ei lugenud (ülaltoodud käivituses 20-st 14), koos töötlemata vastusega. Teie ülesanne on osa neist ise läbi lugeda. Siin on üks samm-sammult üle vaadatud näide.

*Näidiskäivitus 11.12.2026, SDK 2.4.1, alias `qwen2.5-0.5b` (skripti käivitus, väljavõte: 14 kirjest 2):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17 üksikasjalik ülevaade**

1. **Lugege küsimust.** Selles nimetatakse konkreetset õppetunni märkmikku ja selles olevat lahtrit. Viip ütleb, et `notebook` tähendab „probleemi või küsimust konkreetse õppetunni märkmiku käitamise kohta“, seega vastab kuldsilt viibale.
2. **Lugege viiba teisi määratlusi.** `setup` on „tarkvara, keskkondade, tuumade, riistvara või pilvetööruumide paigaldamine või seadistamine“. Selles loetletakse *tuumad*, ning piltide laadimise ajal pidevalt taaskäivituv tuum võib viidata mäluprobleemile, mis on riistvaraga seotud küsimus. Viip viitab mõlemale võimalusele.
3. **Andke hinnang.** See on **vaieldav kuldsilt** koos kattuvate sildimääratlustega. See pole selge mudeliviga: teine lugeja võiks põhjendatult valida `setup`.
4. **Otsustage, mida teha.** Jätke kuldsilt praegusel kujul alles. Sildi muutmine pärast mudeli vastuse nägemist tõstaks skoori valel põhjusel. Kui soovite silti või määratlust muuta, tehke seda *enne* käivitust ning hinnake seejärel kõik 20 küsimust uuesti.

**Kõik vead pole sellised.** Lugege q03: „Mis vahe on ülesobitamisel ja alasobitamisel?“. Selle vastuseks sai `ethics`. Selle küsimuse ühegi mõistliku tõlgenduse korral pole `ethics` õige, seega on see selge mudeliviga. Vigade liigitamine ütleb teile rohkem kui üksnes skoor. Kui q17 kuldsilt oleks `setup`, saaks esimese käivituse skooriks 6 asemel 7 küsimust 20-st: üks vaieldav silt võib skoori terve küsimuse võrra muuta, mis näitab, kui vähe saab 20 küsimuse põhjal järeldada.

## Laske mudelil tööriista kasutada

Tööriist **on** (ehk *funktsioonikutse*) tavaline Pythoni funktsioon, mille käivitamist võib mudel teie koodilt paluda. Mudel ise ei käivita kunagi midagi: see kirjutab tööriista nime ja mõned argumendid ning **teie kood otsustab** kas see käivitada. Selle õppetunni tööriist on `lookup_lesson(topic)`. See on meelega väike ja ohutu: see loeb ainult tabelit, mis on kirjutatud `foundry_local_labeller.py`sisse, ei ava faile, ei kasuta võrku ning tagastab õppetunni pealkirja ja asukoha või veateate. `error`.

Päringuring koosneb neljast sammust:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Ärge kunagi usaldage mudelilt pärinevaid argumente.** Need saabuvad tekstina ning tekst võib olla tühi, liiga pikk, valet tüüpi või isegi mitte JSON. `run_tool_call` kontrollib tööriista nime ja argumente *enne* kui otsing käivitatakse: täpselt üks võti, `topic`, mille väärtuseks on 1–60 märgist koosnev tekst. Need päringud mõtlesime ise välja (need pole mudeli väljund):

*Näidiskäivitus 11.12.2026, SDK 2.4.1 (märkmiku käivitus; selles plokis mudelit ei kasutata):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Nüüd päringuring päris mudeliga. Me *sunnime* esimese sammu käivituma käsuga `ToolChoice.REQUIRED`, nii et demo näitab alati tööriistakutset.

*Näidiskäivitus 11.12.2026, SDK 2.4.1, alias `qwen2.5-0.5b` (skripti käivitus):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Mida tähele panna:

* **Päringuring toimis.** Mudel kirjutas `{"topic":"perceptron"}`, meie kood kontrollis seda, käivitas otsingu ja saatis tulemuse tagasi. Kuna sundisime esimese sammu käivituma, ei näita see käivitus, kas mudel oleks ise otsustanud tööriista kasutada. Me ei katsetanud seda.
* **Võrrelge lõppteksti tööriista tulemusega.** Esimene lause vastab pealkirjale `Perceptron` ja kaustale `lessons/3-NeuralNetworks/03-Perceptron/` (mudel jättis failinime välja `README.md`). Teine lause aga **ei** pärinenud tööriistast, mis tagastas ainult pealkirja ja asukoha. Mudel lisas selle ise ning see ütleb väga vähe. Tööriista tulemus võib toetada osa vastusest, ilma et see toetaks kogu vastust.
* **`True` viimane rida on nõrk kontroll.** See ütleb vaid, et vastuses mainitakse õppetunni kausta või asukohta. See ei ütle, et vastuse iga väide oleks tõendatud.

## Harjutused

Iga harjutuse jaoks on vaja ainult märkmikku, skripti ja seda kausta; midagi muud alla laadida pole vaja.

1. **Vaadake üks viga käsitsi üle.** Valige oma vigade loendist üks küsimus, mis pole *q17.* Kirjutage üles küsimus, kuldsilt, töötlemata vastus ja oma hinnang: *mudeli viga*, *vaieldav kuldsilt*, *liiga range hindaja* või *ebaselge viip*. Kui valite „vaieldav kuldsilt“, nimetage, millise sildi teie annaksite ja miks. Näidisvorm:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Ületage baastase?** Võrrelge mudeli skoori tulemusega „arva alati üht silti“ ehk 4 küsimusega 20-st. Kas erinevus on vaid 20 küsimuse põhjal piisavalt suur, et midagi tähendada? Mida peaksite välja selgitama?
3. **Muuda viipa ja kontrolli seejärel õiglaselt.** Kopeeri süsteemiviip oma tekstifaili, muuda sõnastust ja käivita skript käsuga `--system-prompt-file`. Pane kirja kõik proovitud sõnastused. Kui häälestad sõnastust neid 20 küsimust vaadates, ei ole uus skoor enam õiglane hinnang. Koosta enne nende käivitamist 5–10 **uut** kuldse vastusega küsimust *enne* nende käivitamist ning esita mõlemad skoorid koos nimetajatega.
4. **Õpeta tööriistale uus sõna.** Tööriist ei tunne veel sõna „neuron”, seega `lookup_lesson("neuron")` annab veateate. Failis `foundry_local_labeller.py`lisa `"neuron"` Perceptroni kirje märksõnade hulka `LESSONS` käivita `lookup_lesson("neuron")` ning kontrolli, et see tagastab nüüd Perceptroni õppetunni. Seejärel käivita sellest kaustast ühiktestid: `python -m unittest discover -s tests`. Need ei vaja SDK-d ega mudelit. Lõpuks muuda märksõna nii, et see algab suure tähega, ja käivita testid uuesti. Milline test nurjub ja miks ka otsing ebaõnnestub? `"Neuron"` Vihje: otsing muudab teema enne võrdlemist väiketähtedeks. (Vihje: otsing muudab teema enne võrdlemist väiketähtedeks.)

## Vastutustundlik kasutamine

* **Poole miljardi parameetriga mudel ei ole hea klassifikaator.** Ülaltoodud skoor on selle kohta tõend. Samuti on see skoor 20 väljamõeldud küsimuse põhjal, mille kirjutasid viibaga samad autorid, seega käsitle seda klassiruumi harjutuse, mitte võrdlustestina. Ära kasuta sellist mudelit päris inimeste, sealhulgas päris õppijate sõnumite põhjal otsuste tegemiseks.
* **Kontrolli mudeli vastust ka pärast tööriista käivitamist.** Lõplik tekst jaotises „Lase mudelil tööriista käivitada” sisaldab väidet, mida tööriist ei tagastanud. Enne vastuse kordamist võrdle seda tööriista tulemusega.
* **Kasuta väljamõeldud või nõusoleku alusel saadud andmeid.** Ära kleebi mudelisse päris õppijate sõnumeid, isikuandmeid ega konfidentsiaalset teavet, kui sul pole selleks õigust ja sa ei tea, kuhu tekst saadetakse. Kohalik käitamine hoiab *mudeli* sinu arvutis. Õppetund juhendab SDK-d mitte saatma mittevajalikku telemeetriat, kuid me ei kontrollinud võrguliiklust, seega ei saa lubada, et midagi sinu arvutist välja ei lähe. Mudeli allalaadimiseks kasutatakse võrku.
* **Piira tööriistade võimalusi.** Valideeri mudeli saadetav, ava ainult vajalikud võimalused, jäta tööriistad kirjutuskaitstuks, kui inimene pole toimingut heaks kiitnud, ja logi käivitatud tegevused. `lookup_lesson` loeb kindla tabeli andmeid ega tee midagi muud.
* **Kontrolli litsentsi.** Õppetund lubab ainult mudeleid, mille metaandmetes on märgitud `apache-2.0` või `mit`. Metaandmed väljendavad avaldaja väidet, seega loe enne mudeli kasutamist selle litsents läbi.
* **Ütle, mida mõõtsid.** Esita skoor alati koos nimetaja, mudeli, SDK versiooni ja viibaga ning ütle, kas muutsid viipa pärast vigade nägemist.

## Tõrkeotsing

Kõik alltoodu on uute asjade proovimisel tavaline ning ükski neist juhtudest pole sinu süü.

| Mida näed | Miks see juhtub | Mida teha |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Või kuvab pip `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Sinu Python on SDK toetatavast versioonivahemikust uuem | Loo Python 3.11–3.14 abil uus virtuaalkeskkond ja installi uuesti |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK puudub keskkonnas, kus kood käivitatakse. Märkmikus tähendab see kerneli, mitte terminali keskkonda | Installi nõuded sellesse keskkonda ja taaskäivita kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias on valesti kirjutatud või seda pole sinu kataloogis | Käivita `--list` ja kopeeri sealt alias. Ühtegi mudelit ei laaditud alla |
| `This model is not downloaded yet ... Nothing has been downloaded.` | See on nõusoleku küsimise etapp, mitte viga | Nõustu tingimustega käsuga `--consent-download`, või loe järgmist rida |
| `cached: False` või `downloaded=no`, kuid oled mudeli juba alla laadinud | SDK otsis teisest kaustast kui see, kus mudel asub | Lisa `--cache-dir <folder with your downloaded models>` (märkmikku, määra `CACHE_DIR`) |
| Muutsid märkmikus väärtust `CACHE_DIR` ja midagi ei muutunud | SDK juba töötab selles kernelis ning kasutab edasi esimest seadet | Taaskäivita kernel ja käivita lahtrid uuesti algusest peale |
| Esimene käivitus on aeglane või kogu käitamine võtab minuteid | Meie käivitustel kulus SDK käivitamiseks 20–36 sekundit ning hõivatud arvuti töötab aeglasemalt | Oota ja sulge programmid, mida sa ei vaja. Meie käivitustel kasutas skript kõige rohkem umbes 1,6 GB mälu |
| Vastus katkeb poole lause pealt ja kuvab `finish: length` | Tokenite limiit sai täis | Suurenda väärtust `max_output_tokens`, või aktsepteeri seda, nagu märgendamisetapp meelega teeb |
| Sinu skoorid erinevad siin toodud näidetest | Teine SDK versioon, mudelifailid, riistvara või viip annab teistsuguseid vastuseid | Võrdle arve *koos nende nimetajatega*, ning võrdle vigade liike, mitte täpset skoori |
| Pärast SDK enda uuendamist vastab tööriistaetapp: „Mul on kahju, aga ma ei saa selle päringuga aidata.” | Seda nägime SDK 2.5.0-ga väikeses tööriistatestis (vaata jaotist „Miks just see SDK versioon?”) | Mine tagasi fikseeritud versiooni juurde või käivita tööriistaetapp ja ühiktestid uuesti, enne kui uut versiooni usaldad |
| Tööriistaetapp peatub veaga, milles mainitakse `multi-call assistant turn` (skript kuvab `FAILED: FoundryLocalException: ...`) | Mudel küsis ühes vastuses kahe tööriistakutse täitmist, kuid `ask_with_tool` tagastab tulemuse ainult esimesele kutsele ning SDK ootab tulemust iga kutse kohta. Me ei näinud seda selle õppetunni kolmel käivitamisel (kahes skripti käivituses ja ühes märkmiku käivituses) | Jäta see etapp vahele käsuga `--skip-tool`, või muuda `ask_with_tool` nii, et vastaksid igale kutsele: üks `ToolResultItem` iga kutse ID kohta, kõik samas järelpäringus |

## Platvormide erinevused

Microsofti dokumentatsiooni kohaselt toetab Foundry Local Windowsit, macOS-i (Apple'i kiibiga arvutites) ja Linuxit. **Käitasime seda õppetundi Windows 11 x64 sülearvutis, kus mudel töötas protsessoril.** Sülearvutil on ka graafikaprotsessorid (GPU-d) ja närviprotsessor (NPU), kuid me neid ei kasutanud. Me ei käitanud seda macOS-is ega Linuxis, seega ei saa öelda, kas fikseeritud SDK sinna installitakse või kas sama alias ja protsessorivariant on sinu kataloogis. Käivita `--list` et näha, mida sinu arvuti pakub. Kui alias puudub, peatub skript selge teatega ega laadi midagi alla.

Õppetunnis kasutatakse meelega mudeli **protsessorivarianti** , et iga õppija käivitaks selle samal viisil. Kataloogis võib olla ka GPU ja NPU variante. Me ei katsetanud neid ning need võivad olla kiiremad või käituda teisiti. Virtuaalkeskkonna loomise ja aktiveerimise käsud erinevad Windowsi ning macOS-i või Linuxi puhul (vaata jaotist Installimine), ning allalaaditud mudelite vaikekaust oleneb sinu süsteemist, seega lisa `--cache-dir` kui skript ei leia juba alla laaditud mudelit.

## Mida testisime ja mida mitte

| Mida | Kuidas | Olek |
|---|---|---|
| Skoori arvutamine, otsingutööriist, argumentide kontroll, vastuste normaliseerimine, nõusolekuvalikud | 62 ühiktesti fiktiivse mudeliga, ilma SDK ja mudelita: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Käivitatud |
| Samad 62 ühiktesti vahemiku teiste versioonidega | Sama käsk Windows 11 x64-s Python 3.11.18, 3.12.16, 3.14.10 ja 3.15.2-ga, keskkondades, kus SDK-d polnud (testid ei vaja seda) | Käivitatud |
| SDK installimine Python 3.14-le | Uues virtuaalkeskkonnas Python 3.14.10-ga `pip install -r requirements.txt` installiti `foundry-local-sdk` 2.4.1 ja `onnxruntime` 1.31.0 ning mõlemad imporditi. Ka seal läbisid testid kõik 62 testi. Ühtegi mudelit ei laaditud | Käivitatud (suitsutest) |
| Vestluse lõpetamine, 20 küsimuse märgendamine ja tööriista edasi-tagasi päring päris mudeliga | Skript, Windows 11 x64, protsessor, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (kaks käivitust, ühes neist muudetud viibaga) | Käivitatud |
| Märkmik | Käivita üks kord algusest lõpuni värskes kernelis, kui mudel on juba arvutis | Käivitatud |
| Nõusolekuharu | Skript arvutis, kus SDK vaikekaustas polnud mudelit | Käivitatud |
| Vahelejätmise teated | Olematu alias (Python 3.13.14) ja Python 3.15.2 (pip-i kuivkäivitus ja skript ilma SDK-ta) | Käivitatud |
| Allalaadimine ise | | **Käivitamata** (mudel oli juba arvutis) |
| Skript päris mudeliga Python 3.11, 3.12 ja 3.14 puhul ning SDK installimine versioonidele 3.11 ja 3.12 | | **Käivitamata** |
| macOS, Linux, GPU ja NPU variandid | | **Käivitamata** |
| Kõik mudelid peale `qwen2.5-0.5b`; tööriista valimine mudeli enda hooleks jätmine | | **Käivitamata** |
| Väike tööriistatest SDK 2.4.1 ja 2.5.0-ga, mis ei kuulu selle kausta juurde | Üks ilmatööriist ja seejärel teine päring, mis saadab tulemuse tagasi: Windows 11 x64, protsessor, Python 3.13.14, `qwen2.5-0.5b` | Käivitatud |
| SDK 2.5.0 selle õppetunni enda skriptiga | | **Käivitamata** (vaata jaotist „Miks just see SDK versioon?”) |

## Kuhu edasi

Kui soovid proovida hoopis majutatud mudelit, vaata [Microsoft Foundry lisamaterjali](../X3-Foundry/README.md). Selleks on vaja Azure'i tellimust ja see võib olla tasuline; õppetund ei sõltu sellest. Et näha, kuidas kohalik mudel teisendab laused vektoriteks, proovi [manuste lisamaterjali](../X4-Embeddings/README.md).

## Selle kausta failid

| Fail | Mis see on |
|---|---|
| `README.md` | See õppetund |
| `X2-FoundryLocal.ipynb` | Märkmik, kuhu on salvestatud ühe päris käivituse väljund |
| `foundry_local_labeller.py` | Abikood ja käsureaskript: skooriarvuti, otsingutööriist ja Foundry Locali adapter |
| `support_questions.json` | 20 väljamõeldud küsimust koos kuldsete vastustega |
| `requirements.txt` | Fikseeritud SDK |
| `tests/test_scorer.py` | Võrguühenduseta ühiktestid |

## Viited

* [Mis on Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Alustamine Foundry Localiga](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Locali SDK viide](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Locali CLI viide](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (käsureatööriist on eelvaates)
* [Foundry Local GitHubis](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->