# Võrdle embeddinguid kohaliku mudeliga

Tere tulemast! See valikuline lisamaterjal täiendab [õppetundi 14 „Embeddingud“](../../5-NLP/14-Embeddings/README.md). See võimaldab sul proovida **embeddingumudelit** (mudelit, mis muudab lause arvude loendiks) oma arvutis, kasutades Foundry Locali. Vajalik lahendus ei nõua kontot, võtit ega makset ning mudelit ei laadita alla enne, kui selleks loa annad.

Võrdled kaht viisi, kuidas mõõta kahe lause sarnasust. Esimene on lihtne **sõnakott** , mis loendab ainult ühiseid sõnu. Teine on päris embeddingumudel. Mõlemat hinnatakse samade 20 väljamõeldud kursuse toe küsimuse põhjal, et saaksid ise näha, kus kumbki eksib.

Ükski teine õppetund sellest ei sõltu, nii et võid selle praegu vahele jätta ja selle juurde tagasi tulla millal tahes.

## Mida õpid

* Kuidas muuta tekst kohaliku embeddingumudeli abil vektoriteks ja milline näeb välja 1024 arvust koosnev vektor
* Kuidas mõõta kahe teksti sarnasust, kasutades **koosinussarnasust**
* Kuidas luua mõne Pythoni reaga sõnakoti lähtevariant, millega embeddingumudelit võrrelda
* Kuidas meetodit hinnata, kasutades **lähimat naabrit, jättes ühe välja**, ja miks peab skooril olema *nimetaja* („15 20-st“, mitte lihtsalt protsent)
* Kuidas üht vale vastust käsitsi uurida ja otsustada, kes eksis: meetod, silt või andmed

## Mõned mõisted

| Sõna | Mida see siin tähendab |
|---|---|
| embedding | arvude loend, mis tähistab teksti tähendust ja mille loob mudel |
| vektor | suvaline arvude loend; siin 1024 arvu embeddingu jaoks ja 232 sõnade loenduse jaoks sõnakotis |
| koosinussarnasus | arv vahemikus -1 kuni 1, mis näitab, kui samas suunas kaks vektorit osutavad; suurem arv tähendab suuremat sarnasust |
| sõnakott | iga sõna esinemiskordade loendamine, sõnade järjekorda arvestamata |
| lähim naaber | kõige sarnasem *muu* üksus |
| jäta üks välja | iga küsimust võrreldakse ülejäänud 19 küsimusega, mitte kunagi iseendaga |
| õige vastuse silt | vastus, mille otsustasime õigeks enne, kui ükski meetod küsimust nägi |
| nimetaja | arv, millest skoor arvutatakse: „15 20-st“ puhul on nimetaja 20 |
| alias | mudeli lühinimi Foundry Locali kataloogis |

## Enne alustamist

| Mida vajad | Üksikasjad |
|---|---|
| Python | 3.11 kuni 3.14, vahemik, mille määrab fikseeritud SDK |
| Kettaruum | umbes 300 MB Pythoni pakettide jaoks ning lisaks 495 MB mudeli allalaadimiseks (meie käivitamisel võttis see kettal 511 MB) |
| Mälu | meie käivitamisel kasutas skript tipphetkel umbes 1,6 GB (1556 MB) |
| Aeg | varu mõni minut. Meie käivitustel kulus 36 lause CPU-le embeddinguteks 32–53 sekundit ja kogu skripti käivitamiseks 37–58 sekundit, kui mudel oli juba alla laaditud |
| Konto, võti või makse | pole vaja |
| Testitud seadmel | Windows 11 x64 sülearvutil, kus mudel töötas CPU-l (vt jaotist „Platvormide erinevused“) |

Kui sa pole veel kursuse jaoks Pythoni keskkonda seadistanud, alusta juhendist [Kuidas koodi käivitada](../../0-course-setup/how-to-run.md).

## Paigaldamine

Ava selles kaustas terminal (`lessons/X-Extras/X4-Embeddings`) ja loo **virtuaalkeskkond**, pakettide privaatne kaust.

Windowsis (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

macOS-is või Linuxis (testisime ainult Windowsi käske):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` sisaldab üht rida: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` fikseerib meelega ühe versiooni: see on versioon, mida testisime, ja [õppetund X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) selgitab, miks uuem versioon pole automaatselt parem. Me ei proovinud seda laborit SDK 2.5.0-ga. Märgis `python_version < "3.15"` peatab pipi, kui Python pole SDK-ga toetatud, ning skript peatub seejärel selge teatega. Pakett on `foundry-local-sdk`; pakett nimega `foundry-local` on midagi muud.

## Enne allalaadimist vaata üle

Mudel on suur fail, seega ei laadi see labor seda kunagi sinu teadmata alla. Kõigepealt vaata, mida sinu kataloog pakub (see ei laadi midagi alla):

```powershell
python 01_compare_embeddings.py --list
```

*Näidiskäivitus: 2026-12-12, Windows 11 x64 sülearvuti, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Kasuta väiksemat mudelit. 8b mudel on rohkem kui kümme korda suurem ja me ei käivitanud seda. Vaikimisi aliast pole meelega: valid mudeli ise.

Seejärel käivita skript aliasega. Kui mudel puudub ja sa pole nõusolekut andnud, kuvab see teabe, ütleb, et midagi alla ei laaditud, ning peatub väljumiskoodiga 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Nõusoleku andmiseks lisa lipp. Allalaadimine toimub ühe korra:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Märkus kursuse mudelikontrolli kohta

Kursusel on [mudeli eelkontroll](../../../etc/model-preflight/README.md) mis kontrollib mudelit enne, kui õppetund seda kasutab. Mudeli puhul `qwen3-embedding-0.6b` aktsepteeris see kataloogi andmeid (CPU-variant, 495 MB, `apache-2.0`, avalik allikas), kuid selle reaalajas kontrollid oskavad testida ainult vestlusmudelit või tööriistu kasutavat mudelit. See ei saanud embeddingumudelit kontrollida ega laadi kunagi midagi alla. Seega on selle labori reaalajas kontroll labor ise: skript keeldub mudelist, mille ülesanne pole `embeddings` või mille litsents pole `apache-2.0` või `mit`, ning käivitasime selle korra päris mudeliga (vt jaotist „Mida testisime“).

## 1. samm: ennusta enne

Ava `support_questions.json`. Selles on 20 väljamõeldud küsimust, millest igaühel on õige vastuse silt: `setup`, `notebook`, `concept`, `ethics` või `other`. Näiteks küsimus „Mis vahe on üleõppimisel ja alaõppimisel?“ on `concept`.

Enne millegi käivitamist pane oma oletus kirja: kui paljudele küsimustele 20-st leiab lähim naaber sama *õige* sildiga vastuse nii sõnakoti kui ka embeddingumudeli puhul? Seejärel käivita labor ja võrdle tulemusi.

## 2. samm: käivita

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skript teeb järgmised viis asja selles järjekorras:

1. kuvab mudeli andmed ja kontrollib neid;
2. loob embeddingud 20 küsimusest ja 16 lausest failist `pairs.json` ühe päringuga ning kuvab kuju ja ajakulu;
3. loob samade tekstide jaoks sõnakoti vektori (232-sõnalise sõnavara);
4. leiab iga küsimuse jaoks kõige sarnasema *teise* küsimuse kummagi meetodi abil ja kontrollib õigeid vastuseid;
5. kuvab kummagi meetodi skoori, paaride tabeli ja ülevaatamist vajavad küsimused.

Kasulikud suvandid: `--limit 10` kasutab ainult esimest 10 küsimust (skoor arvutatakse siis 10 põhjal)ning `--results-json out.json` salvestab skoorid ja ajad, vektoreid salvestamata.

*Näidiskäivituse (katkend), Windows 11 x64 sülearvuti, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Neljast käivitusest samas arvutis olid mõlemad skoorid samad (7 20-st ja 15 20-st); muutusid ainult ajad. See on **üks** väike katse: vt jaotist „Ausad piirangud“.

## 3. samm: sama tähendus või samad sõnad?

`pairs.json` sisaldab 8 väljamõeldud lausepaari. Neljal paaril on sarnane tähendus, kuid vähe ühiseid sõnu (`same_meaning`)ja neljal on ühiseid sõnu, kuid erinev tähendus (`shared_words`). Skript kuvab iga paari koosinussarnasuse mõlema meetodi puhul:

| Paar | Tüüp | Sõnakott | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Nelja `same_meaning` paari puhul andis embedding iga kord suurema väärtuse kui sõnakott. Paaride p05 ja p06 puhul andis sõnakott suurema väärtuse, kuigi tähendused erinevad. Vaata tähelepanelikult paare p07 ja p08: embedding hindas paari p07 väärtusega 0.964, mis on kõrge tulemus paari kohta, mille märkisime selliseks, mis *ei* jaga tähendust. See tulemus väärib uurimist, mitte varjamist: ava `pairs.json` ja otsusta, kas eksib paar, meie silt või mudel. Pane tähele ka seda, et eri mudelite koosinusväärtused on erineval skaalal, seega ei tähenda ühe mudeli 0.6 sama mis teise mudeli 0.6.

## 4. samm: uuri üht viga käsitsi

Meie käivitamisel tegi embeddingumeetod 5 viga: q03↔q04, q06, q08 ja q10. Näiteks küsimusele q03 („Mis vahe on üleõppimisel ja alaõppimisel?“, õige vastuse sildiga `concept`) oli lähim naaber q04 („Kuidas võib mõne rühma alaesindatus treeningandmestikus põhjustada ebaõiglasi tulemusi?“, õige vastuse sildiga `ethics`) koosinusega 0.581; q04 lähim naaber oli omakorda q03. Mõlemad küsimused käsitlevad seda, kuidas mudel andmetest õpib, seega võib lugeja siltide üle vaielda.

Vali üks enda leitud viga ja küsi kolm küsimust: kas *mudel* eksib, kas *silt* on vaieldav või on *andmeid* meetodi jaoks liiga vähe, et leida parem naaber? Kirjuta iga küsimuse kohta üks lause. Ainult esimene neist on mudeli viga.

## Kuidas väljundit lugeda

* **Skoor on loend nimetaja suhtes.** „15 20-st“ tähendab, et 20 küsimusest 15-l oli lähimal naabril sama silt.
* **Iga `ERR` rida** näitab küsimust, selle lähimat naabrit ja koosinust. Kontrolli naabri õige vastuse silti.
* **Skript lõpetab meelega hoiatusega:** see on üks käivitus tillukese andmestikuga ega näita, kumb meetod on parem.

## Harjutused

1. **Muuda sõnavara.** Failis `embedding_tools.py`otsi üles `tokenize` ja pane see sõnu eemaldama `the`, `a`, `is`, `how` ja `i`. Käivita võrguühenduseta testid ja seejärel labor. Kas sõnakoti skoor muutus? Esita see koos nimetajaga.
2. **Kirjuta uus paar.** Lisa failile `pairs.json` üheksas paar, mille puhul arvad, et sõnakott eksib ja embedding saab õigesti aru. Käivita labor. Kas sinu ennustus läks täide?
3. **Muuda silti.** Kopeeri `support_questions.json` uude faili, muuda üht enda arvates vaieldavat õige vastuse silti ja käivita käsuga `--questions your-file.json`. Kuidas skoor muutus ja mida see näitab 20 üksuse põhjal saadud skoori kohta?
4. **Kasuta `--limit`.** Käivita käsuga `--limit 10`. Miks pole 10-põhine skoor võrreldav 20-põhise skooriga?
5. **Proovi teist mudelit.** Kui sul on 5773 MB kettaruumi, käivita `--list` ja seejärel 8b alias käsuga `--consent-download`. Võrdle vigade *tüüpe* . Ära kunagi võrdle ühe mudeli vektorit teise mudeli vektoriga.

## Ausad piirangud

* **20 küsimust on võrdlusuuringu jaoks kaugelt liiga vähe.** Üks vastus rohkem või vähem muudab skoori 5 protsendipunkti võrra. Küsimused kirjutasid samad autorid, kes määrasid ka sildid.
* **Üks käivitus ei tõesta, kumb meetod on parem.** Tulemus kehtib selle mudeli, nende andmete ja selle arvuti kohta.
* **Siinne sõnakott on kõige lihtsam võimalik lähtevariant.** Parem lähtevariant (näiteks selline, mis kaalub haruldasi sõnu) võiks paremini toimida, aga me ei testinud seda.
* **Eri mudelite vektoreid ei saa omavahel võrrelda** sest arvud tähistavad eri asju.
* **Ainult väljamõeldud andmed.** Ära kleebi mudelisse päris õppijate sõnumeid ega midagi konfidentsiaalset, kui sul pole selleks õigust. Päringud jäävad sinu arvutisse, sest skript ei kasuta teksti vektoriseerimiseks võrgupäringut. Mudeli allalaadimiseks kasutatakse võrku ning SDK võib oma komponentide jaoks samuti võrguga ühendust võtta. Me ei kontrollinud võrguliiklust.
* **Kontrolli litsentsi.** Laboritöös saab kasutada ainult mudeleid, mille metaandmetes on kirjas `apache-2.0` või `mit`. Metaandmed on avaldaja väide.

## Kulud ja ohutus

| Üksus | Mida oodata |
|---|---|
| Raha | puudub. Kontot, võtit ega majutatud teenust pole vaja |
| Allalaadimine | üks kord, umbes 495 MB `qwen3-embedding-0.6b` (meie katse käigus umbes 511 MB kettal) |
| Mälu | meie katse käigus tipptasemel umbes 1,6 GB |
| Protsessori kasutusaeg | neljas katses kulus 36 lause vektoriseerimiseks 32–53 sekundit |
| Mudeli salvestuskoht | laboritöö nimega vahemikukaustas: `.ai-for-beginners-x4` sinu kasutajakaustas, kui sa ei anna ette `--cache-dir` |
| Kustutamine | sulge kõik seda kasutavad programmid ja kustuta seejärel kaust. Windowsis (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. macOS-is või Linuxis: `rm -rf ~/.ai-for-beginners-x4`. Kontrolli kõigepealt asukohta, sest kustutamist ei saa tagasi võtta |

## Tõrkeotsing

| Mida näed | Miks see juhtub | Mida teha |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Või kuvab pip `Ignoring foundry-local-sdk: markers ...` | Sinu Pythoni versioon on SDK toetamiseks liiga uus | Loo Pythoniga 3.11–3.14 virtuaalkeskkond ja installi uuesti |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Skript käivitatavas keskkonnas puudub SDK | Installi nõuded sellesse keskkonda |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias on valesti kirjutatud või sinu kataloogis seda pole | Käivita `--list` ja kopeeri sealt alias. Midagi ei laaditud alla |
| `This model is not downloaded yet ... Nothing has been downloaded.` | See on nõusoleku küsimine, mitte viga | Nõustu valikuga `--consent-download` |
| `cached: False` kuigi oled mudeli juba alla laadinud | SDK otsis teisest kaustast | Lisa `--cache-dir <folder with your downloaded models>` |
| Käivitamiseks kulub minut või rohkem | Protsessoril on vektoriseerimine aeglane ja hõivatud arvutis veelgi aeglasem | Oota ja sulge programmid, mida sa ei vaja |
| Sinu skoorid erinevad näidetest | Teine SDK versioon, mudelifailid või riistvara | Võrdle arve *nende nimetajatega* ja vea tüüpidega |

## Platvormide erinevused

Microsofti dokumentatsiooni kohaselt toetab Foundry Local Windowsi, macOS-i (Apple'i kiipe) ja Linuxit. **Tegime laboritöö Windows 11 x64 sülearvutis, kasutades mudelit protsessoril.** Me ei katsetanud seda macOS-is ega Linuxis ning ei kasutanud GPU- ega NPU-variante. Laboritöö valib sihilikult protsessorivariandi, et kõik õppijad saaksid teha samalaadse katse.

Microsoft Learn'i lehel „Teksti vektoriseerimine Foundry Localiga” on näidatud uuema moodusega, kuidas vektorit lugeda (atribuudi `embedding.dimensions` abil). Seda atribuuti SDK versioonis 2.4.1, mis on siin fikseeritud, pole, seega dekodeerib laboritöö töötlemata arvud ise, failis `01_compare_embeddings.py`. Kui lähed üle uuemale SDK-le, käivita võrguühenduseta testid ja laboritöö uuesti.

## Mida testisime ja mida mitte

| Mida | Kuidas | Olek |
|---|---|---|
| Matemaatika, kotitäis sõnu, lähim naaber, skoorimine, vormindamine, SDK-adapter võlts-SDK-ga, nõusolekuvoog, dokumendid | Võrguühenduseta testid, SDK-d ega mudelit pole vaja: `python -W error -m unittest discover -s tests`, Windows 11 x64-s | Käivitatud: 70 testi läbisid Pythoni versioonides 3.11.18, 3.12.16, 3.13.14 ja 3.14.10 |
| Päris mudel | Skript, Windows 11 x64, protsessor, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: neli käivitust, millest esimesega laaditi mudel alla | Käivitatud |
| `--list`, tundmatu alias ja nõusolekuharu (vahemikukaust tühi, midagi ei laaditud alla) | Python 3.13.14 | Käivitatud |
| 8b-mudel | | **Ei käivitatud** |
| macOS, Linux, GPU ja NPU | | **Ei käivitatud** |
| SDK 2.5.0 | | **Ei käivitatud** |
| Selle README bash-käsud | | **Ei käivitatud** |
| Kursuse selle mudeliga seotud eelkontrollid | Kataloogikontrollid läbisid testi; aktiivsed kontrollpäringud ei kehti vektoriseerimismudeli puhul (vaata ülaltoodud märkust) | Osaliselt käivitatud |

## Käivita võrguühenduseta testid

```powershell
python -W error -m unittest discover -s tests
```

Need ei vaja SDK-d ega mudelit ning kestavad alla sekundi.

## Kuidas edasi minna

Kui soovid selle asemel proovida majutatud mudelit, vaata [Microsoft Foundry lisamaterjali](../X3-Foundry/README.md). Selleks on vaja Azure'i tellimust ja see võib maksta, kuid laboritöö ei sõltu sellest. Väikese vestlusmudeli käivitamise kohta kohapeal vaata [Foundry Locali lisamaterjali](../X2-FoundryLocal/README.md).

## Selle kausta failid

| Fail | Mis see on |
|---|---|
| `README.md` | See laboritöö |
| `01_compare_embeddings.py` | Käsureaskript ja Foundry Locali adapter |
| `embedding_tools.py` | Abikood: koosinus, kotitäis sõnu, lähim naaber, skoorimine ja vormindamine |
| `support_questions.json` | 20 väljamõeldud küsimust koos õigete siltidega (sama fail nagu X2-s) |
| `pairs.json` | 8 väljamõeldud lausepaari |
| `requirements.txt` | Fikseeritud SDK |
| `tests/test_tools.py` | Abikoodi ja andmete võrguühenduseta testid |
| `tests/test_lab.py` | Skripti võrguühenduseta testid võlts-SDK-ga |
| `tests/test_docs.py` | Võrguühenduseta testid, mis hoiavad README ja koodi sünkroonis |

## Viited

* [Teksti vektoriseerimine Foundry Localiga](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Mis on Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Locali SDK viitedokumentatsioon](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [14. õppetund: vektorid](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->