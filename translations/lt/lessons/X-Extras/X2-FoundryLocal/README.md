# Paleiskite mažą kalbos modelį savo kompiuteryje naudodami Foundry Local

Sveiki! Šiame pasirenkamame papildomame skyriuje parodoma, kaip paleisti **kalbos modelį** (programą, kuri skaito tekstą ir rašo tekstą) visiškai **savo kompiuteryje**. Šiam privalomam keliui nereikia paskyros, rakto ar mokėjimo, o modelis neatsisiunčiamas, kol nepatvirtinate, kad sutinkate.

Modeliui duosite atlikti dvi nedideles užduotis. Pirmiausia jis suskirstys 20 išgalvotų klausimų apie kursų pagalbą į penkias kategorijas, o jūs **įvertinsite** jo atsakymus pagal paprastas Python taisykles. Antra, jis atsakys į klausimą pasitelkdamas nedidelę tik skaitymui skirtą paieškos funkciją (mažu **įrankiu**) kuris nurodo, kurioje pamokoje aptariama tema. Labai mažas modelis daro daug klaidų, ir tai yra šios pamokos esmė: įvertinsite klaidas, kai kurias iš jų peržiūrėsite rankiniu būdu ir nuspręsite, kiek galite pasitikėti modeliu.

Nė viena kita pamoka nuo šios nepriklauso, todėl galite ją praleisti ir grįžti prie jos kada panorėję.

## Ko išmoksite

* Kas yra Foundry Local ir kaip paleisti modelį naudojant jo Python SDK
* Kaip peržiūrėti informaciją apie modelį (dydį, licenciją, įrenginį) *prieš* sutikdami jį atsisiųsti
* Kaip išsiųsti vieną pokalbio pranešimą ir peržiūrėti atsakymą, žetonų skaičių bei laiką
* Kaip įvertinti modelį pagal 20 paženklintų klausimų ir kodėl balui būtina nurodyti jo *vardiklį* („6 iš 20“, o ne tik procentinę išraišką)
* Kaip rankiniu būdu peržiūrėti vieną neteisingą atsakymą ir nuspręsti, ar tai modelio klaida, ginčytina žyma, ar vertinimo programos problema
* Kaip saugiai leisti modeliui iškviesti įrankį: patikrinti argumentus, paleisti tik skaitymui skirtą funkciją ir grąžinti rezultatą

## Kas yra Foundry Local?

**Foundry Local** yra Microsoft vykdymo aplinka, skirta dirbtinio intelekto modeliams paleisti jūsų įrenginyje. Ji suteikia Python **SDK** (programinės įrangos kūrimo rinkinį: paketą, leidžiantį kodui jį naudoti), modelių, pritaikytų įprastiems kompiuteriams, katalogą ir automatiškai naudoja jūsų aparatinę įrangą, prireikus pereidama prie procesoriaus. Kiekvienas modelis gali būti kelių *variantų*. Variantu vadinama viena modelio versija, sukurta konkretaus tipo aparatinei įrangai: procesoriui (CPU), vaizdo plokštei (GPU) arba neuroniniam procesoriui (NPU). Šioje pamokoje visada pasirenkamas CPU variantas, kad visi mokiniai modelį paleistų vienodai.

Naudojant SDK, modelis veikia **jūsų pačių Python programoje**, todėl nereikia paleisti atskiro serverio. Foundry Local taip pat turi komandinės eilutės įrankį (kuris vis dar bandomas) ir pasirenkamą vietinį žiniatinklio serverį. Šioje pamokoje nenaudojamas nei vienas, nei kitas.

Ar tai privatu? Microsoft dokumentacijoje teigiama, kad raginimai ir atsakymai apdorojami įrenginyje, o Foundry Local vis tiek gali naudoti tinklą modeliams ir komponentams atsisiųsti bei pasirenkamai diagnostikai. Azure prenumerata nereikalinga. Naudojant vietinį modelį, tekstas lieka jūsų kompiuteryje, tačiau tai negarantuoja, kad modelis bus tikslus ar nepavojingas, todėl prieš naudodami modelį kam nors realiame gyvenime perskaitykite skiltį „Atsakingas naudojimas“.

Keletas šioje pamokoje vartojamų sąvokų:

| Sąvoka | Ką ji čia reiškia |
|---|---|
| modelis | didelis skaičių failas, paverčiantis jūsų tekstą atsakymu |
| pseudonimas | trumpas modelio pavadinimas kataloge, pavyzdžiui, `qwen2.5-0.5b` (reiškia, kad `0.5b` yra maždaug pusė milijardo koreguojamų skaičių; tai labai mažai, palyginti su modeliais, kuriais grindžiamos talpinamos pokalbių paslaugos) |
| žetonas | nedidelis teksto vienetas, maždaug trumpas žodis arba žodžio dalis |
| etaloninė žyma | atsakymas, kurį nusprendėme laikyti teisingu *dar* prieš modeliui pamatant klausimą |
| vardiklis | visas skaičius, iš kurio skaičiuojamas balas: „6 iš 20“ atveju vardiklis yra 20 |
| įrankis | įprasta funkcija, kurią modelis gali *paprašyti* paleisti jūsų kode |

## Prieš pradedant

| Ko reikia | Išsami informacija |
|---|---|
| Python | 3.11–3.14 – tokį intervalą nurodo užfiksuota SDK versija. Pamoką išbandėme su tikru modeliu ir Python 3.13.14, o vienetų testus – su kiekviena į šį intervalą patenkančia versija (žr. [Ką išbandėme ir ko neišbandėme](#what-we-tested-and-what-we-did-not)) |
| Disko vieta | apie 300 MB Python paketams ir dar 822 MB mūsų išbandytam modeliui, kai sutiksite jį atsisiųsti |
| Atmintis | mūsų bandymų metu didžiausias scenarijaus atminties naudojimas buvo apie 1,6 GB |
| Laikas | skirkite kelias minutes. Mūsų bandymų metu SDK paleidimas truko nuo 20 iki 36 sekundžių, o visa pamoka – 97 sekundes (greičiausias mūsų scenarijaus paleidimas) iki 213 sekundžių (paleidžiant bloknotą) apkrautame kompiuteryje |
| Paskyra, raktas ar mokėjimas | nereikia |
| Išbandyta | „Windows 11“ x64 nešiojamajame kompiuteryje, modelį paleidžiant CPU (žr. „Platformų skirtumai“) |

Jei dar neparuošėte Python šiam kursui, pradėkite nuo [Kaip paleisti kodą](../../0-course-setup/how-to-run.md).

## Diegimas

Atidarykite terminalą šiame aplanke (`lessons/X-Extras/X2-FoundryLocal`) ir sukurkite **virtualiąją aplinką**. Tai atskiras paketų aplankas, todėl ši pamoka nepakeis kitų jūsų Python aplinkų.

„Windows“ sistemoje (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

„macOS“ arba „Linux“ sistemoje (išbandėme tik „Windows“ komandas):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` turi parodyti versiją nuo 3.11 iki 3.14. Jei vietoj to naudojate kurso conda aplinką, paleiskite `python --version` pirmiausia, nes šis SDK nediegiamas su senesnėmis ar naujesnėmis versijomis. `pip install -r requirements.txt` tada įdiegiamas SDK ir jam reikalingi komponentai – tai vienintelis diegimo veiksmas. Foundry Local komandinės eilutės įrankio diegti nereikia.

Daugiau scenarijui nieko nereikia. Norint paleisti **bloknotą** iš naujos virtualiosios aplinkos, joje taip pat reikia bloknoto branduolio: paleiskite `pip install ipykernel` toje aplinkoje (bloknotą paleidome naudodami `ipykernel` 7.4.0), arba naudokite kurso conda aplinką, kurioje jis jau yra.

### Kodėl pasirinkta būtent ši SDK versija?

`requirements.txt` yra viena eilutė: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** sąmoningai užfiksuojama viena versija. Pasirinkome naujausią versiją, kurią patikrinti pavyko, o ne naujausią egzistuojančią versiją: 2026-12-11 mūsų naudotame paketų indekse naujausia buvo 2.5.0. Atliekant nedidelį įrankio bandymą, kuris nėra šio aplanko dalis, (vieną orų įrankį, o tada antrą užklausą, kuriai grąžinamas įrankio rezultatas), 2.4.1 atsakyme panaudojo rezultatą, bet 2.5.0 iškvietė tą patį įrankį ir tada atsakė „Atsiprašau, bet negaliu padėti įvykdyti šio prašymo.“ Šį bandymą atlikome su 2.4.1 ir 2.5.0 versijomis 2026-12-11. Ankstesniais 2.2.1, 2.3.0, 2.3.1 ir 2.4.0 versijų bandymais taip pat gautas teisingas atsakymas, tačiau jų nekartojome. Įprastas pokalbis veikė su 2.5.0. Bandymui naudotas vienas labai mažas modelis, todėl negalime pasakyti, ar tai turi įtakos didesniems modeliams, be to, šios pamokos scenarijaus su 2.5.0 nevykdėme. Užfiksavome 2.4.1 versiją. Jei vėliau norėsite naujesnio SDK, prieš pasitikėdami juo dar kartą paleiskite vienetų testus ir įrankio veiksmą.
* **`; python_version < "3.15"`** yra *žymeklis*. Jis nurodo pip naudoti šią eilutę tik su senesne nei 3.15 Python versija, nes paties SDK metaduomenyse nurodyta, kad jis palaiko Python 3.11–3.14. Python 3.15 sistemoje pip pateikia pranešimą `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` ir nieko neįdiegia, o tada scenarijus sustoja ir aiškiai nurodo priežastį (žr. „Trikčių šalinimas“).
* Paketas vadinasi **`foundry-local-sdk`**. Paketas, pavadintas `foundry-local` (be `-sdk`) nėra šis SDK, todėl jo nediekite.

### Patikrinkite diegimą (Modelis neatsisiunčiamas)

```powershell
python foundry_local_labeller.py --list
```

Taip paleidžiama Foundry Local, pateikiami šiame pamokoje galimi naudoti modeliai, tačiau nė vienas modelis neatsisiunčiamas. Mūsų bandymų metu pirmasis paleidimas truko nuo 20 iki 36 sekundžių. Sąrašas sąmoningai apribotas: modelio licencija turi būti nurodyta kaip `apache-2.0` arba `mit`, jis turi turėti CPU variantą ir būti pokalbiams arba kodavimui skirtas tekstinis modelis.

*Pavyzdinis paleidimas: 2026-12-11, „Windows 11“ x64 nešiojamasis kompiuteris, Python 3.13.14, SDK 2.4.1 (ištrauka: trys tikrojo rezultato eilutės, gautos paleidus `--list` komandą; kitos eilutės praleistos):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Kiekvienoje eilutėje rodomas pseudonimas, atsisiuntimo dydis, ar SDK rado modelį ieškotame aplanke (`downloaded`)ir ar kataloge nurodyta, kad modelis palaiko įrankių iškvietimą. Pastarasis atsakymas yra leidėjo teiginys, o ne įrodymas, todėl pamokoje tai tikrinama atliekant tikrą visą ciklą skiltyje „Leiskite modeliui iškviesti įrankį“. Išbandėme tik `qwen2.5-0.5b`. Kitos eilutės pateiktos tam, kad galėtumėte pamatyti, ką siūlo jūsų katalogas.

Čia `downloaded=no` buvo parodyta, nors modelis jau buvo tame kompiuteryje, nes nenurodėme scenarijui, kur yra modeliai. Skiltyse „Prieš atsisiunčiant“ ir „Trikčių šalinimas“ paaiškinama, kodėl taip nutiko.

## Prieš atsisiunčiant

Modelis yra didelis failas, todėl pamoka niekada neturėtų jo atsisiųsti jums to nežinant. Ši pamoka to nedaro. Jei modelio nėra, scenarijus pirmiausia pateikia informaciją ir sustoja; modelis atsisiunčiamas tik tada, jei pridedate `--consent-download` (bloknote, jei pakeisite `I_CONSENT_TO_DOWNLOAD` į `True`).

| Situacija | Kas nutinka |
|---|---|
| Modelis jau yra jūsų kompiuteryje | Nėra ko atsisiųsti, todėl pamoka tęsiama |
| Modelio nėra ir nesutikote jo atsisiųsti | Scenarijus pateikia informaciją, praneša, kad nieko neatsisiųsta, ir sustoja su 2 išėjimo kodu |
| Modelio nėra ir pridėjote `--consent-download` | Scenarijus jį atsisiunčia, kas 10 procentų išspausdindamas po vieną eilutę, ir tęsia darbą |

Pateikiama informacija: pseudonimas, tikslus variantas, įrenginys, atsisiuntimo dydis, licencija ir aplankas, kuriame būtų saugomi failai. Štai ką matėme kompiuteryje, kuriame numatytasis SDK modelių aplankas buvo tuščias:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Pavyzdinis paleidimas: 2026-12-11, „Windows 11“ x64 nešiojamasis kompiuteris, Python 3.13.14, SDK 2.4.1, pseudonimas qwen2.5-0.5b (tikrasis rezultatas, 2 išėjimo kodas, nieko neatsisiųsta):*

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

Prieš sutikdami perskaitykite šią informaciją. Patikrinkite, ar turite pakankamai vietos diske ir ar jums tinka naudojamas interneto ryšys, taip pat perskaitykite modelio licenciją. Nurodyta licencija yra leidėjo teiginys, todėl prieš kurdami ką nors, kas būtų grindžiama šiuo modeliu, perskaitykite tikrąją licenciją. Norėdami sutikti:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Pats atsisiuntimo nevykdėme, nes modelis jau buvo naudotame kompiuteryje, todėl negalime pateikti tikro atsisiuntimo rezultato. Sprendimo logika tikrinama vienetų testais, kuriuose naudojamas netikras modelis.

Jei modelius jau atsisiuntėte naudodami Foundry Local komandinės eilutės įrankį, SDK gali ieškoti kitame aplanke nei tas, kurį naudojo įrankis. Mūsų kompiuteryje taip ir nutiko: SDK nurodė `cached: False` kol nepridėjome `--cache-dir <folder with your downloaded models>`. Komandinės eilutės įrankio `foundry cache location` parodo jo aplanką.

## ✍️ Pavyzdys: [Klausimų žymėjimas ir įrankio iškvietimas naudojant Foundry Local](X2-FoundryLocal.ipynb)

Atidarykite [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) bloknotą ir paleiskite jį langelį po langelio. Pasirinkite branduolį (Python aplinką) kurioje paleidote `pip install -r requirements.txt`. Bloknote paeiliui paaiškinamas kiekvienas veiksmas, o jame išsaugotas vieno tikro paleidimo rezultatas, kad galėtumėte palyginti savąjį. Modelis neatsisiunčiamas, nebent pakeičiate `I_CONSENT_TO_DOWNLOAD`.

Norite naudoti terminalą? Paleiskite tą pačią pamoką kaip scenarijų iš šio aplanko:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Parinktis | Ką ji daro |
|---|---|
| `--alias` | Naudotino modelio pseudonimas. Jį būtina nurodyti, numatytosios reikšmės nėra. `qwen2.5-0.5b` yra pseudonimas, kurį *išbandėme*, o ne rekomendacija |
| `--list` | Išvardija modelius, kuriuos galima naudoti šioje pamokoje, ir sustoja |
| `--cache-dir` | Aplankas, kuriame saugomi atsisiųsti modeliai. Jei nenurodysite, bus naudojamas numatytasis SDK aplankas |
| `--consent-download` | Sutinka atsisiųsti modelį, jei jo nėra |
| `--system-prompt-file` | Vietoj įtaisytosios naudoja jūsų sistemos raginimą iš tekstinio failo |
| `--limit N` | Naudoja tik pirmuosius N klausimų. Tuomet skaičiuojant balą vardiklis yra N |
| `--skip-tool` | Praleidžia įrankio visą ciklą |
| `--results-json` | Įrašo neapdorotus atsakymus, laikus ir rezultatą į JSON failą |
| `--questions` | Naudoja kitą klausimų failą su žymomis |

Scenarijus baigiamas kodu 0, jei vykdymas sėkmingas, 1, jei įvyko klaida, ir 2, jei veiksmas praleistas (pavyzdžiui, kataloge nerastas pseudonimas arba modelis neatsisiųstas ir neduotas sutikimas).

`qwen2.5-0.5b` yra labai mažas senesnės šeimos modelis. Naujesnis mažas modelis gali veikti geriau, bet kitų modelių netestavome, o kiekvienam naujam modeliui reikėtų atskiro sprendimo dėl atsisiuntimo ir atskirų patikrų.

Toliau pateikti rezultatai gauti mums paleidus scenarijų ir bloknotą. Visi jie tikri, o redaguoti nebuvo nė vieno, išskyrus atvejus, kai blokas pažymėtas „ištrauka“.

> **Paleidimo pavyzdys, 2026-12-11, „Windows 11 x64“ nešiojamasis kompiuteris („Intel Core Ultra 9 285H“, 63 GB atminties; modelis veikė procesoriuje; kompiuteris buvo bendrinamas su kitomis programomis ir tuo metu apkrautas), „Python 3.13.14“, `foundry-local-sdk` 2.4.1, pseudonimas `qwen2.5-0.5b`.** Modelis jau buvo šiame kompiuteryje, o mes nurodėme `--cache-dir` į jį. Jūsų laikai skirsis.

## Vienas pokalbio užbaigimas

Vienas **pokalbio užbaigimas** yra vienas klausimas ir vienas atsakymas. Scenarijus įkelia modelį į atmintį (9,2 sekundės vykdant bloknotą) ir paprašo vienu sakiniu paaiškinti perceptroną, apribojant atsakymą iki 80 žetonų, kad lėtam kompiuteriui nereikėtų ilgai laukti rašinio.

*Paleidimo pavyzdys, 2026-12-11, SDK 2.4.1, pseudonimas `qwen2.5-0.5b` (scenarijaus vykdymas, ištrauka):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Į ką atkreipti dėmesį:

* Atsakymas nutrūksta sakinio viduryje. `finish: length` rodo, kad jį užbaigė mūsų 80 žetonų riba, o ne pats modelis. `finish: stop` reikštų, kad modelis baigė pats.
* Paprašėme *vieno* sakinio, bet gavome kelis. Maži modeliai dažnai nepaiso ilgio nurodymų.
* Sklandus tekstas nebūtinai yra teisingas. „Dvejetainė klasifikacija“ reiškia dvi klases, tačiau atsakyme sakoma „dvi ar daugiau grupių“. Sklandus tekstas gali slėpti klaidą, todėl likusioje pamokoje atsakymai vertinami, o ne pasitikima tuo, kaip jie skamba.
* Temperatūra yra 0, o tai reiškia, kad modelis visada pasirenka labiausiai tikėtiną kitą žetoną, todėl tas pats klausimas turėtų duoti tą patį atsakymą. Taip rezultatai tampa *pakartojami*. Tačiau tai nereiškia, kad jie teisingi.

## Pažymėkime klausimus ir įvertinkime atsakymus

`support_questions.json` yra 20 **išgalvotų** klausimų, kuriuos besimokantysis galėtų pateikti šiame kurse, be jokių realių besimokančiųjų duomenų. Kiekvienas klausimas turi teisingą žymą. Yra penkios žymos (`setup`, `notebook`, `concept`, `ethics` ir `other`) po keturis klausimus kiekvienai žymai. Programa, kuri visada spėtų *tą pačią* žymą, teisingai atsakytų į 4 iš 20 klausimų; tiek pat vidutiniškai teisingai atsakytų ir atsitiktinai spėjant (vieną iš penkių). Tai riba, kurią modelis turi viršyti, kad parodytų, jog atlieka ką nors naudingo.

Sistemos **raginimas** yra instrukcija, kurią modelis perskaito prieš kiekvieną klausimą. Štai ši įtaisyta instrukcija:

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

Kiekvienas klausimas modeliui pateikiamas kaip `Question: <the question>` po kurio eina `Label:`, naujoje pokalbio sesijoje, todėl nė vienas klausimas nemato kito klausimo. Kiekvieno atsakymo ilgis apribotas iki 16 žetonų.

Modeliai ne visada atsako vienu aiškiu žodžiu, todėl vertinimo programa yra griežta ir paprasta. `normalise_answer` pašalina tarpus iš abiejų galų, paverčia atsakymą mažosiomis raidėmis ir palieka pirmąją **nepertraukiamą raidžių seką**. Taigi `Setup.` ir `**Setup**` virsta `setup`, o `I think this is about ethics` virsta `i`, kuri nėra žyma. Tuščias atsakymas arba atsakymas, kuris nėra viena iš penkių žymų, laikomas **negaliojančiu**. Jis neteisingas ir vis tiek įtraukiamas į bendrą 20 atsakymų skaičių. Galite nesutikti su šia taisykle. Tai taisyklė, kurią *mes* nustatėme, o taikant kitą taisyklę rezultatas būtų kitoks.

`score_labels` palygina normalizuotus atsakymus su teisingomis žymomis. Ji pateikia teisingų atsakymų skaičių, bendrą skaičių (vardiklį), negaliojančių atsakymų skaičių ir **klaidų matricą**: po vieną eilutę kiekvienai teisingai žymai ir po vieną stulpelį kiekvienam atsakymui, todėl teisingi atsakymai yra įstrižainėje. Procentas nerodomas, nes procentinė dalis iš 20 klausimų atrodo tikslesnė, nei yra iš tikrųjų.

*Paleidimo pavyzdys, 2026-12-11, SDK 2.4.1, pseudonimas `qwen2.5-0.5b` (scenarijaus vykdymas su įtaisyta instrukcija, ištrauka):*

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

Kaip tai skaityti:

* Modelis teisingai atsakė į **6 iš 20** klausimų, kai visada spėjant vieną žymą būtų teisingai atsakyta į 4 iš 20. Du papildomi teisingi atsakymai **nėra** gero klasifikatoriaus įrodymas, o turint tik 20 klausimų, vienas ar du atsakymai gali pakeisti rezultatą.
* Modelis **niekada** neatsakė `concept` arba `other`. Jis atsakė `notebook` 8 kartus ir `ethics` 7 kartus, tad 15 iš 20 atsakymų buvo sudaryti tik iš šių dviejų žodžių.
* 3 iš 20 atsakymų buvo **negaliojantys**: `activation`, `convolutions` o `language` yra iš klausimo nukopijuoti žodžiai, o ne žymos.
* Atsakymai trumpi (visiems 20 atsakymų prireikė 37 sugeneruotų žetonų), tačiau instrukcija ir klausimas siunčiami iš naujo su kiekvienu kreipiniu. Taip susidaro 2636 įvesties žetonai.
* Laikai užfiksuoti naudojant apkrautą, bendrinamą kompiuterį. Tie patys 20 klausimų šiame scenarijaus paleidime užtruko 70,21 sekundės, o bloknoto paleidime – 84,74 sekundės; gauti tie patys 20 neapdorotų atsakymų.

### Sąžiningas vieno raginimo pakeitimo įvertinimas

Po pirmojo paleidimo išbandėme **vieną** raginimo pakeitimą: paskutinė eilutė, `Reply with the label only: one lowercase word and nothing else.`, tapo `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Štai visi mūsų atlikti paleidimai:

| Paleidimas (scenarijus ar bloknotas) | Raginimas | Teisingi | Negaliojantys | 20 kreipinių trukmė |
|---|---|---|---|---|
| Scenarijus | Įtaisytasis | 6 iš 20 | 3 iš 20 | 70,21 s |
| Bloknotas | Įtaisytasis | 6 iš 20 | 3 iš 20 | 84,74 s |
| Scenarijus | Pakeista paskutinė eilutė | 7 iš 20 | 4 iš 20 | 47,83 s |

* Pakeista eilutė pakeitė **15 iš 20 atsakymų** (normalizavus nepakito tik 5), tačiau rezultatas pasikeitė vienu klausimu (nuo 6 iki 7 iš 20) o negaliojančių atsakymų skaičius padidėjo nuo 3 iki 4. Vieno klausimo pokytis iš 20 yra triukšmas, o ne pažanga.
* Pasikeitė modelio akloji zona. Naudojant įtaisytąjį raginimą, modelis niekada neatsakė `concept` arba `other`. Pakeitus eilutę, jis niekada neatsakė `setup` arba `notebook`.
* Raginimą redagavome *po to, kai* perskaitėme modelio klaidas tuose pačiuose 20 klausimų, todėl 7 teisingi atsakymai iš 20 nėra **sąžiningas įvertis** to, kaip pakeistas raginimas veiktų su naujais klausimais. Klausimų ir raginimo autoriai taip pat tie patys. Visus šiuos skaičius laikykite klasės pratimu, o ne etalonu.

## Rankiniu būdu peržiūrėkime vieną klaidą

Rezultatas neparodo, *kodėl* atsakymas buvo neteisingas, todėl baigiant žymėjimą scenarijus pateikia visus klausimus, kurie nebuvo įvertinti kaip teisingi (14 iš 20 pirmiau pateiktame paleidime), kartu su neapdorotu atsakymu. Kai kuriuos jų turite perskaityti patys. Štai vieno klausimo peržiūra žingsnis po žingsnio.

*Paleidimo pavyzdys, 2026-12-11, SDK 2.4.1, pseudonimas `qwen2.5-0.5b` (scenarijaus vykdymas, ištrauka: 2 iš 14 įrašų):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Išsami q17 peržiūra**

1. **Perskaitykite klausimą.** Jame nurodomas konkretus pamokos bloknotas ir jame esantis langelis. Raginime sakoma, kad `notebook` reiškia „problema arba klausimas apie konkretaus pamokos bloknoto vykdymą“, todėl teisinga žyma parenkama pagal raginimą.
2. **Perskaitykite kitus raginime pateiktus apibrėžimus.** `setup` reiškia „programinės įrangos, aplinkų, branduolių, aparatinės įrangos ar debesijos darbo sričių diegimą arba konfigūravimą“. Apibrėžime išvardyti *branduoliai*, o nuolat iš naujo pasileidžiantis branduolys, bandant įkelti vaizdus, gali rodyti atminties problemą, taigi ir aparatinės įrangos problemą. Raginimas leidžia interpretuoti abiem būdais.
3. **Pateikite išvadą.** Tai **pagrįstai ginčytina teisinga žyma** ir persidengiantys žymų apibrėžimai. Tai nėra aiški modelio klaida: kitas skaitytojas galėtų pagrįstai pasirinkti `setup`.
4. **Nuspręskite, ką daryti.** Palikite teisingą žymą nepakeistą. Pakeitus žymą pamačius modelio atsakymą, rezultatas pagerėtų dėl netinkamos priežasties. Jei norite pakeisti žymą arba apibrėžimą, padarykite tai *prieš* paleidimą, o tada iš naujo įvertinkite visus 20 klausimų.

**Ne kiekviena klaida tokia kaip ši.** Perskaitykite q03: „Kuo skiriasi persimokymas ir nepakankamas išmokimas?“. Į jį buvo atsakyta `ethics`. Kad ir kaip skaitytumėte šį klausimą, `ethics` teisingai, todėl tai paprasta modelio klaida. Surūšiavę klaidas pagal tipą sužinosite daugiau nei vien iš rezultato. O jei q17 teisinga žyma būtų `setup`, pirmojo paleidimo rezultatas būtų 7 iš 20, o ne 6: viena ginčytina žyma gali pakeisti rezultatą visu klausimu, o tai parodo, kiek mažai galima spręsti iš 20 klausimų.

## Leiskime modeliui iškviesti įrankį

Įrankis **(angl. tool)** (dar vadinamas *funkcijos iškvietimu*) yra įprasta Python funkcija, kurią modelis gali paprašyti jūsų kodo paleisti. Pats modelis nieko nevykdo: jis pateikia įrankio pavadinimą ir argumentus, o **jūsų kodas nusprendžia,** ar jį paleisti. Šioje pamokoje naudojamas įrankis yra `lookup_lesson(topic)`. Jis sąmoningai paprastas ir saugus: skaito tik lentelę, įrašytą `foundry_local_labeller.py`viduje, neatveria failų, nenaudoja tinklo ir grąžina pamokos pavadinimą bei kelią arba `error`.

Šis ciklas susideda iš keturių žingsnių:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Niekada nepasitikėkite iš modelio gautais argumentais.** Jie pateikiami kaip tekstas, o tekstas gali būti tuščias, per ilgas, netinkamo tipo ar net ne JSON formato. `run_tool_call` patikrina įrankio pavadinimą ir argumentus *prieš* atliekant paiešką: turi būti lygiai vienas raktas, `topic`, kurio reikšmė yra nuo 1 iki 60 simbolių ilgio eilutė. Šiuos iškvietimus sugalvojome mes (tai nėra modelio išvestis):

*Paleidimo pavyzdys, 2026-12-11, SDK 2.4.1 (bloknoto paleidimas; šiame bloke modelis nenaudojamas):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

O dabar tikras ciklas su modeliu. Mes *priverstinai nurodome* pirmąjį žingsnį naudodami `ToolChoice.REQUIRED`, kad demonstracijoje visada būtų parodytas įrankio iškvietimas.

*Paleidimo pavyzdys, 2026-12-11, SDK 2.4.1, pseudonimas `qwen2.5-0.5b` (scenarijaus vykdymas):*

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

Į ką atkreipti dėmesį:

* **Ciklas suveikė.** Modelis pateikė `{"topic":"perceptron"}`, mūsų kodas jį patikrino, atliko paiešką ir nusiuntė rezultatą atgal. Kadangi pirmąjį žingsnį privertėme atlikti, šis paleidimas neparodo, ar modelis pats būtų nusprendęs naudoti įrankį. To netestavome.
* **Palyginkite galutinį tekstą su įrankio rezultatu.** Pirmasis sakinys atitinka pavadinimą `Perceptron` ir aplanką `lessons/3-NeuralNetworks/03-Perceptron/` (modelis nenurodė failo pavadinimo `README.md`). Antrasis sakinys **ne** buvo gautas iš įrankio, kuris grąžino tik pavadinimą ir kelią. Jį pridėjo modelis, o jo pateikta informacija menkavertė. Įrankio rezultatas gali pagrįsti dalį atsakymo, bet nebūtinai visą atsakymą.
* **`True` paskutinėje eilutėje yra silpna patikra.** Ji tik parodo, kad atsakyme paminėtas pamokos aplankas arba kelias. Ji neparodo, kad kiekvienas atsakymo teiginys yra pagrįstas.

## Pratimai

Kiekvienam pratimui reikia tik bloknoto, scenarijaus ir šio aplanko; nieko daugiau atsisiųsti nereikia.

1. **Rankiniu būdu peržiūrėkite vieną klaidą.** Iš klaidų sąrašo pasirinkite vieną klausimą, kuris nėra *q17* . Užrašykite klausimą, teisingą žymą, neapdorotą atsakymą ir savo išvadą: *modelio klaida*, *pagrįstai ginčytina teisinga žyma*, *per griežtas vertinimo algoritmas* arba *neaiškus raginimas*. Jei pasirinkote „pagrįstai ginčytina teisinga žyma“, nurodykite, kokią žymą priskirtumėte ir kodėl. Šablonas:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Įveikite bazinį rezultatą?** Palyginkite modelio rezultatą su rezultatu, kai visada spėjama viena žyma: 4 iš 20. Kai klausimų tik 20, ar šis skirtumas pakankamai didelis, kad ką nors reikštų? Ką dar reikėtų išsiaiškinti?
3. **Pakeiskite raginį, tada sąžiningai patikrinkite.** Nukopijuokite sistemos raginį į savo tekstinį failą, pakeiskite formuluotę ir paleiskite scenarijų su `--system-prompt-file`. Užsirašykite kiekvieną išbandytą formuluotę. Jei derinsite formuluotę žiūrėdami į šiuos 20 klausimų, naujas įvertis nebebus sąžiningas įvertinimas. Parašykite 5–10 **naujų** klausimų su teisingomis etiketėmis *prieš* juos paleisdami, ir pateikite abu įverčius kartu su vardikliais.
4. **Išmokykite įrankį naujo žodžio.** Įrankis dar nežino žodžio „neuron“, todėl `lookup_lesson("neuron")` pateikia klaidą. Faile `foundry_local_labeller.py`įtraukite `"neuron"` į „Perceptron“ įrašo raktažodžius `LESSONS` lentelėje, iškvieskite `lookup_lesson("neuron")` ir patikrinkite, ar dabar pateikiama „Perceptron“ pamoka. Tada paleiskite vienetų testus iš šio aplanko: `python -m unittest discover -s tests`. Jiems nereikia nei SDK, nei modelio. Galiausiai pakeiskite raktažodį į `"Neuron"` žodį, prasidedantį didžiąja raide, ir vėl paleiskite testus. Kuris testas nepraeina ir kodėl nepavyksta paieška? (Užuomina: prieš palygindama temą paieška paverčia ją mažosiomis raidėmis.)

## Atsakingas naudojimas

* **Pusės milijardo parametrų modelis nėra geras klasifikatorius.** Tai įrodo pirmiau pateiktas įvertis. Be to, jis apskaičiuotas pagal 20 sugalvotų klausimų, kuriuos parašė tie patys autoriai kaip ir raginį, todėl laikykite tai mokomąja užduotimi, o ne etalonu. Nenaudokite tokio modelio sprendimams apie realius žmones, įskaitant realių mokinių žinutes, priimti.
* **Patikrinkite modelio atsakymą net ir iškvietę įrankį.** Galutiniame tekste „Leiskite modeliui iškviesti įrankį“ pateikiamas teiginys, kurio įrankis niekada negrąžino. Prieš kartodami atsakymą, palyginkite jį su įrankio rezultatu.
* **Naudokite išgalvotus arba gavę sutikimą surinktus duomenis.** Neklijuokite realių mokinių žinučių, asmens duomenų ar jokios konfidencialios informacijos į modelį, nebent turite tam teisę ir žinote, kur nukeliauja tekstas. Paleidus vietoje, *modelis lieka* jūsų kompiuteryje. Pamokoje nurodoma SDK nesiųsti nebūtinos telemetrijos, bet tinklo srauto netikrinome, todėl negalime garantuoti, kad niekas nepalieka jūsų kompiuterio. Atsisiunčiant modelį naudojamas tinklas.
* **Nustatykite įrankiams apsaugos ribas.** Patikrinkite, ką siunčia modelis, atskleiskite tik tai, ko reikia, leiskite įrankiams tik skaityti, nebent žmogus patvirtina kitaip, ir registruokite, kas buvo vykdoma. `lookup_lesson` nuskaito fiksuotą lentelę ir nieko daugiau.
* **Patikrinkite licenciją.** Pamoka priima tik modelius, kurių metaduomenyse nurodyta `apache-2.0` arba `mit`. Metaduomenys yra leidėjo teiginys, todėl prieš naudodami bet kurį modelį patikrinkite jo licenciją.
* **Nurodykite, ką matavote.** Visada pateikite įvertį kartu su vardikliu, modeliu, SDK versija ir raginio tekstu, taip pat nurodykite, ar pakeitėte raginį pamatę klaidas.

## Trikčių šalinimas

Toliau aprašyti atvejai yra įprasti bandant ką nors naujo, ir nė vienas iš jų nėra jūsų klaida.

| Ką matote | Kodėl taip nutinka | Ką daryti |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Arba pip pateikia `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Jūsų Python versija naujesnė už SDK palaikomą versijų intervalą | Sukurkite naują virtualiąją aplinką su Python 3.11–3.14 versija ir įdiekite iš naujo |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK trūksta aplinkoje, kurioje vykdomas kodas. Užrašinėje tai yra branduolio aplinka, o ne jūsų terminalo aplinka | Įdiekite reikalavimus toje aplinkoje ir paleiskite branduolį iš naujo |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Slapyvardis parašytas klaidingai arba jo nėra jūsų kataloge | Paleiskite `--list` ir nukopijuokite iš ten slapyvardį. Modelis nebuvo atsisiųstas |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Tai sutikimo veiksmas, o ne klaida | Sutikite su `--consent-download`, arba perskaitykite kitą eilutę |
| `cached: False` arba `downloaded=no`, bet modelį jau atsisiuntėte | SDK ieškojo kitame aplanke nei tas, kuriame yra modelis | Pridėkite `--cache-dir <folder with your downloaded models>` (užrašinėje, nustatykite `CACHE_DIR`) |
| Pakeitėte `CACHE_DIR` užrašinėje, bet niekas nepasikeitė | SDK jau veikia šiame branduolyje ir išsaugo pirmąjį nustatymą | Paleiskite branduolį iš naujo ir vėl vykdykite langelius nuo pradžių |
| Pirmasis paleidimas lėtas arba visas vykdymas trunka kelias minutes | Mūsų bandymuose SDK paleidimas truko 20–36 sekundes, o apkrautas kompiuteris veikia lėčiau | Palaukite ir uždarykite nereikalingas programas. Mūsų bandymuose scenarijus didžiausio apkrovimo metu naudojo apie 1,6 GB atminties |
| Atsakymas nutrūksta sakinio viduryje ir rodo `finish: length` | Baigėsi žetonų limitas | Padidinkite `max_output_tokens`, arba palikite kaip yra, nes žymėjimo veiksmas taip ir turi elgtis |
| Jūsų įverčiai skiriasi nuo čia pateiktų pavyzdžių | Kita SDK versija, modelio failai, aparatinė įranga arba raginys duoda kitokius atsakymus | Palyginkite skaičius *su jų vardikliais*, ir palyginkite klaidų pobūdį, o ne tikslų įvertį |
| Atnaujinę SDK patys, įrankio veiksme gaunate atsakymą „Atsiprašau, bet negaliu padėti įvykdyti šio prašymo.“ | Tai matėme atlikdami nedidelį įrankio bandymą su SDK 2.5.0 (žr. „Kodėl būtent ši SDK versija?“) | Grįžkite prie konkrečiai nurodytos versijos arba iš naujo paleiskite įrankio veiksmą ir vienetų testus prieš pasitikėdami naująja versija |
| Įrankio veiksmas nutrūksta ir pateikia klaidą, kurioje minima `multi-call assistant turn` (scenarijus išveda `FAILED: FoundryLocalException: ...`) | Modelis viename atsakyme paprašė iškviesti du įrankius, bet `ask_with_tool` grąžina rezultatą tik pirmajam iškvietimui, o SDK reikalauja kiekvieno iškvietimo rezultato. Per tris šios pamokos vykdymus to nepastebėjome (du kartus vykdant scenarijų ir vieną kartą užrašinėje) | Praleiskite veiksmą naudodami `--skip-tool`, arba pakeiskite `ask_with_tool` taip, kad būtų atsakyta į kiekvieną iškvietimą: po vieną `ToolResultItem` kiekvienam iškvietimo ID, visus juos pateikiant tame pačiame tolesniame užklausoje |

## Platformų skirtumai

„Foundry Local“ palaiko „Windows“, „macOS“ (su „Apple“ lustais) ir „Linux“, kaip nurodoma „Microsoft“ dokumentacijoje. **Šią pamoką vykdėme nešiojamajame kompiuteryje su „Windows 11 x64“, modelį naudojant CPU.** Nešiojamasis kompiuteris taip pat turi grafikos procesorius (GPU) ir neuroninį procesorių (NPU), bet jų nenaudojome. Pamokos nevykdėme „macOS“ ar „Linux“ sistemose, todėl negalime pasakyti, ar nurodyta SDK versija ten įdiegiama arba ar jūsų kataloge yra tas pats slapyvardis ir CPU variantas. Paleiskite `--list` ir sužinokite, ką siūlo jūsų kompiuteris. Jei slapyvardžio nėra, scenarijus aiškiai apie tai praneša ir nieko neatsisiunčia.

Pamokoje sąmoningai naudojamas modelio **CPU variantas** , kad visi besimokantieji atliktų tokio paties tipo paleidimą. Kataloge taip pat gali būti GPU ir NPU variantų. Jų netikrinome, jie gali būti greitesni arba veikti kitaip. Virtualiosios aplinkos kūrimo ir aktyvinimo komandos „Windows“ sistemose skiriasi nuo naudojamų „macOS“ ar „Linux“ sistemose (žr. „Įdiegimas“), o numatytasis atsisiųstų modelių aplankas priklauso nuo sistemos, todėl pridėkite `--cache-dir` jei scenarijus neranda jau atsisiųsto modelio.

## Ką išbandėme ir ko neišbandėme

| Kas | Kaip | Būsena |
|---|---|---|
| Įverčio skaičiavimo priemonė, paieškos įrankis, argumentų tikrinimas, atsakymų normalizavimas, sutikimo sprendimai | 62 vienetų testai su netikru modeliu, be SDK ir modelio: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Įvykdyta |
| Tie patys 62 vienetų testai kitose intervalo versijose | Ta pati komanda „Windows 11 x64“ sistemoje su Python 3.11.18, 3.12.16, 3.14.10 ir 3.15.2 versijomis, aplinkose be SDK (testams jo nereikia) | Įvykdyta |
| SDK įdiegimas naudojant Python 3.14 | Naujoje virtualiojoje aplinkoje su Python 3.14.10 versija `pip install -r requirements.txt` įdiegta `foundry-local-sdk` 2.4.1 ir `onnxruntime` 1.31.0, abi bibliotekos buvo importuotos. Ten taip pat sėkmingai praėjo 62 testai. Modelis nebuvo įkeltas | Įvykdyta (dūmų) |
| Pokalbio užbaigimas, 20 klausimų žymėjimas ir įrankio ciklas su tikru modeliu | Scenarijus, „Windows 11 x64“, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (du vykdymai, vienas su pakeistu raginio tekstu) | Įvykdyta |
| Užrašinė | Vieną kartą vykdyta nuo pradžios iki pabaigos, naujame branduolyje, kai modelis jau yra kompiuteryje | Įvykdyta |
| Sutikimo šaka | Scenarijus kompiuteryje, kurio SDK numatytajame aplanke nebuvo modelio | Įvykdyta |
| Praleidimo pranešimai | Nesamas slapyvardis (Python 3.13.14) ir Python 3.15.2 versijos (bandomasis pip diegimas ir scenarijus be SDK) | Įvykdyta |
| Pats atsisiuntimas | | **Nevykdyta** (modelis jau buvo kompiuteryje) |
| Scenarijus su tikru modeliu Python 3.11, 3.12 ir 3.14 versijose bei SDK diegimas 3.11 ir 3.12 versijose | | **Nevykdyta** |
| „macOS“, „Linux“, GPU ir NPU variantai | | **Nevykdyta** |
| Bet kuris kitas modelis, išskyrus `qwen2.5-0.5b`; leidimas modeliui pačiam pasirinkti įrankį | | **Nevykdyta** |
| Nedidelis įrankio bandymas su SDK 2.4.1 ir 2.5.0, nepriklausantis šiam aplankui | Vienas orų įrankis, tada antra užklausa, į kurią grąžinamas rezultatas: „Windows 11 x64“, CPU, Python 3.13.14, `qwen2.5-0.5b` | Įvykdyta |
| SDK 2.5.0 naudojant pačios šios pamokos scenarijų | | **Nevykdyta** (žr. „Kodėl būtent ši SDK versija?“) |

## Kur toliau?

Jei norite išbandyti ne vietoje veikiantį modelį, o prieglobos paslaugos modelį, žr. [„Microsoft Foundry“ papildomą medžiagą](../X3-Foundry/README.md). Tam reikia „Azure“ prenumeratos ir tai gali kainuoti, o ši pamoka nuo jos nepriklauso. Norėdami pamatyti, kaip vietinis modelis sakinius paverčia vektoriais, išbandykite [įterpinių papildomą medžiagą](../X4-Embeddings/README.md).

## Šiame aplanke esantys failai

| Failas | Kas tai |
|---|---|
| `README.md` | Ši pamoka |
| `X2-FoundryLocal.ipynb` | Užrašinė su išsaugota vieno tikro vykdymo išvestimi |
| `foundry_local_labeller.py` | Pagalbinis kodas ir komandų eilutės scenarijus: įverčio skaičiavimo priemonė, paieškos įrankis ir „Foundry Local“ adapteris |
| `support_questions.json` | 20 sugalvotų klausimų su teisingomis etiketėmis |
| `requirements.txt` | Konkrečiai nurodyta SDK versija |
| `tests/test_scorer.py` | Neprisijungus vykdomi vienetų testai |

## Nuorodos

* [Kas yra „Foundry Local“?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Darbo su „Foundry Local“ pradžia](https://learn.microsoft.com/azure/foundry-local/get-started)
* [„Foundry Local“ SDK nuoroda](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [„Foundry Local“ CLI nuoroda](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (komandų eilutės įrankio peržiūros versija)
* [„Foundry Local“ sistemoje „GitHub“](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->