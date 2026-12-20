# Suorita pieni kielimalli omalla tietokoneellasi Foundry Localilla

Tervetuloa! Tässä valinnaisessa lisäosassa näytetään, miten voit suorittaa **kielimallin** (ohjelman, joka lukee tekstiä ja tuottaa tekstiä) kokonaan **omalla tietokoneellasi**. Tämä oppimispolku ei vaadi tiliä, avainta eikä maksua, eikä mallia ladata ennen kuin annat siihen luvan.

Annat mallille kaksi pientä tehtävää. Ensin se lajittelee 20 keksittyä kurssin tukipalvelua koskevaa kysymystä viiteen luokkaan, ja sinä **arvioit** sen vastaukset tavallisilla Python-säännöillä. Toiseksi se vastaa kysymykseen pyytämällä pieneltä, vain lukuun tarkoitetulta hakufunktiolta (eli **työkalulta**) tiedon siitä, mikä oppitunti käsittelee aihetta. Hyvin pieni malli tekee paljon virheitä, ja juuri siitä tässä oppitunnissa on kyse: mittaat virheitä, luet osan niistä itse ja päätät, missä määrin voit luottaa malliin.

Mikään muu oppitunti ei riipu tästä, joten voit ohittaa sen nyt ja palata siihen milloin haluat.

## Mitä opit

* Mikä Foundry Local on ja miten mallia käytetään sen Python SDK:lla
* Miten saat selville mallin tiedot (koko, lisenssi ja laite) *ennen* kuin suostut lataamaan sen
* Miten lähetät yhden chat-viestin ja luet vastauksen, tokenien määrän ja ajoituksen
* Miten arvioit mallia 20 luokitellun kysymyksen avulla ja miksi pisteytyksessä tarvitaan sen *nimittäjä* (”6/20”, ei pelkkää prosenttilukua)
* Miten tarkastelet yhtä väärää vastausta itse ja päätät, onko kyse mallin virheestä, kiistanalaisesta luokituksesta vai arviointiongelmasta
* Miten malli voi kutsua työkalua turvallisesti: tarkista argumentit, suorita vain lukuun tarkoitettu funktio ja lähetä tulos takaisin

## Mikä Foundry Local on?

**Foundry Local** on Microsoftin suoritusympäristö tekoälymallien suorittamiseen omalla laitteellasi. Se tarjoaa Python- **SDK:n** (ohjelmistokehityspaketin: paketin, jonka avulla koodisi voi käyttää sitä), tavallisille tietokoneille valmisteltujen mallien luettelon sekä laitteistosi automaattisen hyödyntämisen; varavaihtoehtona käytetään suoritinta. Jokaisesta mallista voi olla useita *versioita*. Versio on mallin kooste tietynlaista laitteistoa varten: suoritin (CPU)näytönohjain (GPU) tai neuroverkkoprosessori (NPU). Tässä oppitunnissa pyydetään aina CPU-versiota, jotta jokainen oppija saa samanlaisen suoritustuloksen.

SDK:n avulla malli toimii **oman Python-ohjelmasi sisällä**, joten sinun ei tarvitse käynnistää erillistä palvelinta. Foundry Localissa on myös komentorivityökalu (joka on vielä esiversiossa) ja valinnainen paikallinen verkkopalvelin. Tässä oppitunnissa ei käytetä kumpaakaan.

Onko tämä yksityistä? Microsoftin dokumentaation mukaan kehotteet ja vastaukset käsitellään laitteella ja Foundry Local voi silti käyttää verkkoyhteyttä mallien ja komponenttien lataamiseen sekä valinnaiseen diagnostiikkaan. Se ei vaadi Azure-tilausta. Paikallinen suoritus pitää tekstisi tietokoneellasi, mutta se ei tee mallista oikeaa tai vaaratonta, joten lue vastuullista käyttöä käsittelevä osio ennen kuin käytät mallia mihinkään todelliseen.

Muutama tässä oppitunnissa käytetty sana:

| Sana | Mitä se tässä tarkoittaa |
|---|---|
| malli | suuri numerotiedosto, joka muuntaa tekstisi vastaukseksi |
| alias | malliluettelossa käytettävä lyhyt nimi, kuten `qwen2.5-0.5b` (joka `0.5b` tarkoittaa noin puolta miljardia säädettävää lukua; se on mitättömän pieni verrattuna isännöityjen chat-palvelujen taustalla oleviin malleihin) |
| token | pieni tekstinpätkä, suunnilleen lyhyt sana tai sanan osa |
| oikea luokka | vastaus, jonka päätimme oikeaksi *ennen* kuin mikään malli näki kysymyksen |
| nimittäjä | luku, johon asti pisteet lasketaan: luvussa ”6/20” nimittäjä on 20 |
| työkalu | tavallinen funktio, jonka mallin on mahdollista *pyytää* koodiasi suorittamaan |

## Ennen aloittamista

| Tarvitset | Tiedot |
|---|---|
| Python | 3.11–3.14, SDK:n lukitun version ilmoittama vaihteluväli. Suoritimme oppitunnin oikealla mallilla Python 3.13.14:llä ja yksikkötestit vaihteluvälin kaikilla versioilla (katso [Mitä testasimme ja mitä emme](#what-we-tested-and-what-we-did-not)) |
| Levytila | Python-paketteihin noin 300 Mt sekä testattuun malliin 822 Mt sen jälkeen, kun suostut lataamaan sen |
| Muisti | suorituksen muistinkäyttö oli testeissämme enimmillään noin 1,6 Gt |
| Aika | varaa muutama minuutti. Testeissämme SDK:n käynnistyminen kesti 20–36 sekuntia ja koko oppitunti 97 sekuntia (nopeimmassa komentosarjan suorituksessa) ja 213 sekuntia (muistikirjan suoritus) kuormitetulla tietokoneella |
| Tili, avain tai maksu | ei mitään |
| Testattu laitteella | Windows 11 x64 -kannettava, jossa malli suoritettiin suorittimella (katso Alustojen erot) |

Jos et ole vielä ottanut Pythonia käyttöön kurssia varten, aloita tästä: [Koodin suorittaminen](../../0-course-setup/how-to-run.md).

## Asennus

Avaa pääte tässä kansiossa (`lessons/X-Extras/X2-FoundryLocal`) ja luo **virtuaaliympäristö**. Se on pakettien oma kansio, joten tämä oppitunti ei muuta muita Python-ympäristöjäsi.

Windowsissa (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

macOS- tai Linux-käyttöjärjestelmässä (testasimme vain Windows-komentoja):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` tulostaa version väliltä 3.11–3.14. Jos käytät sen sijaan kurssin conda-ympäristöä, suorita `python --version` siellä ensin, sillä tätä SDK:ta ei voi asentaa vanhempiin tai uudempiin versioihin. `pip install -r requirements.txt` asentaa sitten SDK:n ja sen tarvitsemat asiat. Tämä on ainoa asennusvaihe. Foundry Localin komentorivityökalua ei tarvitse asentaa.

Komentosarja ei tarvitse mitään muuta. Jos haluat suorittaa **muistikirjan** uudessa virtuaaliympäristössä, ympäristö tarvitsee myös muistikirjaytimen: suorita `pip install ipykernel` siellä (suoritimme muistikirjan käyttäen versiota `ipykernel` 7.4.0), tai käytä kurssin conda-ympäristöä, johon se sisältyy jo.

### Miksi juuri tämä SDK-versio?

`requirements.txt` sisältää yhden rivin: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** kiinnittää tarkoituksella käyttöön yhden version. Valitsimme uusimman version, joka läpäisi tarkistuksemme, emme olemassa olevista uusinta: 11.12.2026 käyttämämme paketti-indeksin uusin versio oli 2.5.0. Pienessä työkalutestissä, joka ei kuulu tähän kansioon (yksi säätyökalu ja sitä seuraava pyyntö, jossa työkalun tulos lähetetään takaisin), versio 2.4.1 käytti tulosta vastauksessaan, mutta 2.5.0 teki saman työkalukutsun ja vastasi sitten ”Olen pahoillani, mutta en voi auttaa tässä pyynnössä.” Suoritimme testin versioilla 2.4.1 ja 2.5.0 11.12.2026. Aiemmissa versioiden 2.2.1, 2.3.0, 2.3.1 ja 2.4.0 tarkistuksissa saatiin myös oikea vastaus, mutta emme toistaneet niitä. Tavallinen chat toimi versiolla 2.5.0. Testissä käytettiin yhtä hyvin pientä mallia, joten emme voi sanoa, koskeeko ongelma suurempia malleja, emmekä suorittaneet tämän oppitunnin omaa komentosarjaa versiolla 2.5.0. Kiinnitämme käyttöön version 2.4.1. Jos haluat myöhemmin käyttää uudempaa SDK:ta, suorita yksikkötestit ja työkaluvaihe uudelleen ennen kuin luotat siihen.
* **`; python_version < "3.15"`** on *merkintä*. Se käskee pipiä käyttämään tätä riviä vain Pythonin versioissa ennen 3.15:tä, koska SDK:n omien metatietojen mukaan se tukee Python-versioita 3.11–3.14. Python 3.15:ssä pip tulostaa `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` eikä asenna mitään, minkä jälkeen komentosarja pysähtyy selkeään ilmoitukseen (katso Vianmääritys).
* Paketin nimi on **`foundry-local-sdk`**. Paketti nimeltä `foundry-local` (ilman `-sdk`) ei ole tämä SDK, joten älä asenna sitä.

### Tarkista asennus (Malleja ei ladata)

```powershell
python foundry_local_labeller.py --list
```

Tämä käynnistää Foundry Localin, tulostaa luettelon malleista, joita tässä oppitunnissa voi käyttää, eikä lataa yhtäkään mallia. Testeissämme ensimmäinen käynnistys kesti 20–36 sekuntia. Luetteloa on tarkoituksella rajattu: mallin lisenssin on oltava `apache-2.0` tai `mit`, sillä on oltava CPU-versio ja sen on oltava chattailuun tai koodaukseen tarkoitettu tekstimalli.

*Esimerkkiajo 11.12.2026: Windows 11 x64 -kannettava, Python 3.13.14, SDK 2.4.1 (ote: kolme riviä komennon todellisesta tulosteesta `--list` komennon tulosteesta, muut rivit jätetty pois):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Jokaisella rivillä näkyy alias, latauskoko, löysikö SDK mallin etsimästään kansiosta (`downloaded`)ja ilmoittaako luettelo, että malli tukee työkalukutsuja. Viimeinen tieto on julkaisijan väite, ei todiste, joten oppitunnissa testataan sitä oikealla edestakaisella kutsulla osiossa ”Anna mallin kutsua työkalua”. Testasimme vain `qwen2.5-0.5b`. Muut rivit näyttävät, mitä oma luettelosi tarjoaa.

Tässä `downloaded=no` tulostui, vaikka malli oli jo tietokoneella, koska emme olleet kertoneet komentosarjalle, missä mallit sijaitsivat. Osioissa ”Katso ennen lataamista” ja Vianmääritys kerrotaan miksi.

## Katso ennen lataamista

Malli on suuri tiedosto, joten oppitunti ei saa koskaan ladata sitä salaa. Tämä oppitunti ei tee niin. Jos malli puuttuu, komentosarja tulostaa ensin tiedot ja pysähtyy. Se lataa mallin vain, jos lisäät `--consent-download` (muistikirjassa, jos muutat `I_CONSENT_TO_DOWNLOAD` arvoksi `True`).

| Tilanne | Mitä tapahtuu |
|---|---|
| Malli on jo tietokoneellasi | Ladattavaa ei ole, ja oppitunti jatkuu |
| Malli puuttuu, etkä antanut lataamiseen lupaa | Komentosarja tulostaa tiedot, ilmoittaa, ettei mitään ladattu, ja pysähtyy poistumiskoodilla 2 |
| Malli puuttuu ja lisäsit `--consent-download` | Komentosarja lataa sen, tulostaa rivin aina 10 prosentin välein ja jatkaa |

Tiedot ovat alias, tarkka versio, laite, latauskoko, lisenssi ja kansio, johon tiedostot tallennettaisiin. Näin kävi tietokoneella, jolla SDK:n oletuskansio malleille oli tyhjä:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Esimerkkiajo 11.12.2026: Windows 11 x64 -kannettava, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (todellinen tuloste, poistumiskoodi 2, mitään ei ladattu):*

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

Lue nämä tiedot ennen suostumustasi. Varmista, että levytilaa ja sopivaksi katsomaasi verkkoyhteyttä on käytettävissä, ja lue mallin lisenssi. Lueteltu lisenssi on julkaisijan väite, joten lue varsinainen lisenssi ennen kuin rakennat mitään mallin varaan. Suostu näin:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Emme suorittaneet latausta, koska malli oli jo käyttämällämme tietokoneella, joten näytettävissä ei ole todellista lataustulostetta. Päätöslogiikka testataan yksikkötesteissä, joissa käytetään mallin valekappaletta.

Jos olet jo ladannut malleja Foundry Localin komentorivityökalulla, SDK saattaa etsiä niitä eri kansiosta kuin työkalu. Meidän tietokoneellamme näin kävi: SDK ilmoitti `cached: False` kunnes lisäsimme `--cache-dir <folder with your downloaded models>`Komentorivityökalun `foundry cache location` näyttää sen kansion.

## ✍️ Esimerkki: [Kysymysten luokittelu ja työkalun kutsuminen Foundry Localilla](X2-FoundryLocal.ipynb)

Avaa [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) muistikirja ja suorita se solu kerrallaan. Valitse ytimeksi (Python-ympäristö) jossa suoritit `pip install -r requirements.txt`. Muistikirjassa selitetään jokainen vaihe sen edetessä, ja siihen on tallennettu yhden todellisen suorituksen tuloste, jotta voit verrata omia tuloksiasi siihen. Mallia ei ladata, ellet muuta `I_CONSENT_TO_DOWNLOAD`.

Haluatko käyttää mieluummin päätettä? Suorita sama oppitunti komentosarjana tästä kansiosta:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Valinta | Toiminto |
|---|---|
| `--alias` | Käytettävä mallin alias. Pakollinen, eikä sillä ole oletusarvoa. `qwen2.5-0.5b` on alias, jonka *testasimme*, ei suositus |
| `--list` | Luettelee mallit, joita tässä oppitunnissa voi käyttää, ja pysähtyy sitten |
| `--cache-dir` | Ladattujen malliesi kansio. Jätä tämä pois, jos haluat käyttää SDK:n oletuskansiota |
| `--consent-download` | Suostuu lataamaan mallin, jos se puuttuu |
| `--system-prompt-file` | Käyttää sisäänrakennetun kehotteen sijaan omaa tekstiedostosta luettua järjestelmäkehotettasi |
| `--limit N` | Käyttää vain ensimmäisiä N kysymystä. Pisteytyksessä nimittäjänä käytetään tällöin lukua N |
| `--skip-tool` | Ohittaa työkalukutsun edestakaisen vaiheen |
| `--results-json` | Kirjoittaa raakavastaukset, ajoitukset ja pisteet JSON-tiedostoon |
| `--questions` | Käyttää toista nimettyä kysymystiedostoa |

Skripti päättyy koodiin 0, kun se on valmis, koodiin 1, jos jokin meni pieleen, ja koodiin 2, jos se ohitti suorituksen (esimerkiksi aliasta, jota ei ole luettelossa, tai mallia, jota ei ole ladattu eikä lataamiseen ole annettu suostumusta).

`qwen2.5-0.5b` on hyvin pieni malli vanhemmasta malliperheestä. Uudempi pieni malli saattaa toimia paremmin, mutta emme testanneet muita malleja, ja jokainen uusi malli vaatisi oman latauspäätöksensä ja omat tarkistuksensa.

Alla olevat tulokset ovat peräisin skriptin ja muistikirjan suorituksistamme. Ne ovat kaikki aitoja, eikä niitä ole muokattu, paitsi jos lohkossa lukee ”ote”.

> **Esimerkkiajo 2026-12-11, Windows 11 x64 -kannettava (Intel Core Ultra 9 285H, 63 Gt muistia; malli suoritettiin suorittimella; tietokone oli muiden ohjelmien käytössä ja kiireinen), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Malli oli jo tällä tietokoneella, ja osoitimme `--cache-dir` siihen. Aikasi poikkeavat näistä.

## Yksi chat completion

Yksi **chat completion** on yksi kysymys ja yksi vastaus. Skripti lataa mallin muistiin (9,2 sekuntia muistikirja-ajossa) ja pyytää sitä selittämään perceptronin yhdellä virkkeellä. Vastauksen pituus on rajattu 80 tokeniin, jotta hidas tietokone ei joudu odottamaan pitkää esseetä.

*Esimerkkiajo 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptiajo, ote):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Huomioitavaa:

* Vastaus katkeaa virkkeen keskeltä. `finish: length` kertoo, että 80 tokenin rajoituksemme katkaisi vastauksen, ei malli. `finish: stop` tarkoittaisi, että malli lopetti vastauksen itse.
* Pyysimme *yhden* virkkeen, mutta saimme niitä useita. Pienet mallit jättävät usein pituutta koskevat ohjeet huomiotta.
* Sujuva teksti ei välttämättä ole oikeaa. ”Binääriluokittelu” tarkoittaa kahta luokkaa, mutta vastauksessa puhutaan ”kahdesta tai useammasta ryhmästä”. Sujuva teksti voi peittää virheen, minkä vuoksi oppitunnin loppuosassa vastauksille annetaan pisteitä sen sijaan, että luotettaisiin niiden luettavuuteen.
* Lämpötila on 0, mikä tarkoittaa, että malli valitsee aina todennäköisimmän seuraavan tokenin, joten saman kysymyksen pitäisi tuottaa sama vastaus. Näin tulokset ovat *toistettavissa*. Se ei tarkoita, että ne olisivat oikein.

## Kysymysten luokittelu ja vastausten pisteytys

`support_questions.json` sisältää 20 **keksittyä** kysymystä, joita oppija voisi lähettää tälle kurssille; mukana ei ole oikeiden oppijoiden tietoja. Jokaisella on oikea luokka. Luokkia on viisi (`setup`, `notebook`, `concept`, `ethics` ja `other`) ja kutakin luokkaa kohden on neljä kysymystä. Ohjelma, joka arvaisi aina *saman* luokan, saisi 4 oikein 20:stä, ja keskimäärin sama tulos tulisi satunnaisilla arvauksilla (yksi viidestä). Mallin on ylitettävä tämä tulos osoittaakseen, että siitä on hyötyä.

Järjestelmäkehote on **järjestelmäkehote** ohje, jonka malli lukee ennen jokaista kysymystä. Tämä on sisäänrakennettu kehote:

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

Jokainen kysymys lähetetään mallille muodossa `Question: <the question>` ja sen jälkeen `Label:`, uudessa chat-istunnossa, joten yksi kysymys ei koskaan näe toista. Kunkin vastauksen pituus on rajattu 16 tokeniin.

Mallit eivät aina vastaa yhdellä selkeällä sanalla, joten pisteytys on tiukka ja yksinkertainen. `normalise_answer` poistaa välilyönnit molemmista päistä, muuttaa vastauksen pienaakkosiksi ja ottaa siitä **ensimmäisen kirjainjakson**. Niinpä `Setup.` ja `**Setup**` muuttuvat muotoon `setup`, ja `I think this is about ethics` muuttuu muotoon `i`, joka ei ole luokka. Tyhjä vastaus tai vastaus, joka ei ole yksi viidestä luokasta, lasketaan **virheelliseksi**. Se on väärin, mutta lasketaan silti mukaan 20 vastauksen kokonaismäärään. Voit olla tästä säännöstä eri mieltä. Se on sääntö, jonka *me* kirjoitimme, ja toinen sääntö tuottaisi toisen pistemäärän.

`score_labels` vertaa normalisoituja vastauksia oikeisiin luokkiin. Se palauttaa oikeiden vastausten määrän ja kokonaismäärän (nimittäjän), virheellisten vastausten määrän sekä **sekaannusmatriisin**: jossa on yksi rivi kutakin oikeaa luokkaa kohden ja yksi sarake kutakin vastausluokkaa kohden, joten oikeat vastaukset ovat lävistäjällä. Se ei tulosta prosenttiosuutta, koska 20 kysymyksen prosenttiosuus näyttää tarkemmalta kuin se on.

*Esimerkkiajo 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptiajo sisäänrakennetulla kehotteella, ote):*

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

Näin tulosta luetaan:

* Malli sai **6 oikein 20:stä** , kun aina yhden luokan arvaaminen tuottaisi 4 oikein 20:stä. Kaksi kysymystä enemmän oikein ei ole **ei** näyttö hyvästä luokittimesta, ja vain 20 kysymyksen aineistossa yksi tai kaksi vastausta voi muuttaa tulosta.
* Malli ei **koskaan** vastannut `concept` eikä `other`. Se vastasi `notebook` 8 kertaa ja `ethics` 7 kertaa, joten 15:ssä 20 vastauksesta käytettiin vain jompaakumpaa näistä kahdesta sanasta.
* Kolme 20 vastauksesta oli **virheellisiä**: `activation`, `convolutions` ja `language` olivat kysymyksestä kopioituja sanoja, eivät luokkia.
* Vastaukset ovat lyhyitä (kaikissa 20 vastauksessa yhteensä 37 vastaustokenia), mutta ohje ja kysymys lähetetään uudelleen jokaisella kutsulla. Siitä tulevat 2 636 kehotetokenia.
* Ajoitukset ovat kiireiseltä, jaetulta tietokoneelta. Samat 20 kysymystä veivät tässä skriptiajossa 70,21 sekuntia ja muistikirja-ajossa 84,74 sekuntia; myös muistikirja tuotti samat 20 raakavastausta.

### Rehellinen kuvaus yhden kehotteen muutoksesta

Ensimmäisen ajon jälkeen kokeilimme **yhtä** muutosta kehotteeseen: viimeinen rivi, `Reply with the label only: one lowercase word and nothing else.`, muuttui muotoon `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Tässä ovat kaikki tekemämme ajot:

| Ajo (skripti tai muistikirja) | Kehote | Oikein | Virheellisiä | 20 kutsun kesto |
|---|---|---|---|---|
| Skripti | Sisäänrakennettu | 6 oikein 20:stä | 3 virheellistä 20:stä | 70,21 s |
| Muistikirja | Sisäänrakennettu | 6 oikein 20:stä | 3 virheellistä 20:stä | 84,74 s |
| Skripti | Viimeistä riviä muutettu | 7 oikein 20:stä | 4 virheellistä 20:stä | 47,83 s |

* Muutettu rivi muutti **15:tä 20 vastauksesta** (vain 5 pysyi samoina normalisoinnin jälkeen), mutta tulos muuttui yhden kysymyksen verran (6:sta 7:ään oikein 20:stä) ja virheellisten vastausten määrä kasvoi kolmesta neljään. Yhden kysymyksen muutos 20:stä on kohinaa, ei edistystä.
* Mallin katvealue muuttui. Sisäänrakennetulla kehotteella se ei koskaan vastannut `concept` eikä `other`. Muutetulla rivillä se ei koskaan vastannut `setup` eikä `notebook`.
* Muokkasimme kehotetta *sen jälkeen, kun olimme* lukeneet mallin virheet näissä samoissa 20 kysymyksessä, joten tulos 7 oikein 20:stä ei ole **reilu arvio** siitä, miten muutettu kehote toimisi uusilla kysymyksillä. Myös kysymysten ja kehotteen tekijät ovat samat. Käsittele kaikkia näitä lukuja luokkahuoneharjoituksena, älä vertailutestinä.

## Tarkastele yhtä virhettä käsin

Pistemäärä peittää *miksi* vastaus oli väärä, joten skripti päättää luokittelun luetteloon kaikista kysymyksistä, joita se ei laskenut oikein vastatuiksi (14 kysymystä 20:stä yllä olevassa ajossa), sekä niiden raakavastaukset. Sinun tehtäväsi on lukea joitakin niistä itse. Tässä yksi vaiheittainen tarkastelu.

*Esimerkkiajo 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptiajo, ote: 2 luettelon 14 kohdasta):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Esimerkkitarkastelu: q17**

1. **Lue kysymys.** Siinä mainitaan tietty oppitunnin muistikirja ja sen solu. Kehotteen mukaan `notebook` tarkoittaa ”tiettyyn oppitunnin muistikirjaan liittyvää ongelmaa tai kysymystä”, joten oikea luokka määräytyy kehotteen perusteella.
2. **Lue kehotteen muut määritelmät.** `setup` tarkoittaa ”ohjelmistojen, ympäristöjen, ytimien, laitteiston tai pilvityötilojen asentamista tai määrittämistä”. Siinä mainitaan *ytimet*, ja kuvien lataamisen aikana jatkuvasti uudelleenkäynnistyvä ydin voi johtua muistiongelmasta, joka liittyy laitteistoon. Kehote antaa perusteita molempiin suuntiin.
3. **Tee ratkaisu.** Tämä on **kiistanalainen oikea luokka** ja luokkien määritelmät menevät päällekkäin. Kyseessä ei ole selvä mallin virhe: toinen lukija voisi kohtuudella valita `setup`.
4. **Päätä, miten toimit.** Pidä oikea luokka ennallaan. Luokan muuttaminen mallin vastauksen näkemisen jälkeen nostaisi pistemäärää väärästä syystä. Jos haluat muuttaa luokkaa tai määritelmää, tee se *ennen* ajoa ja pisteytä sitten kaikki 20 kysymystä uudelleen.

**Kaikki virheet eivät ole tällaisia.** Lue q03: ”Mitä eroa on ylisovittamisella ja alisovittamisella?”, josta saatiin `ethics`. Kysymyksen millään tulkinnalla ei voi pitää `ethics` oikeana, joten kyseessä on selvä mallin virhe. Virheiden lajittelu tyypin mukaan kertoo enemmän kuin pelkkä pistemäärä. Jos q17:n oikea luokka olisi `setup`, ensimmäisen ajon tulos olisi 7 oikein 20:stä kuuden sijaan: yksi kiistanalainen luokitus voi muuttaa tulosta kokonaisen kysymyksen verran, mikä osoittaa, kuinka vähän 20 kysymystä voi kertoa.

## Anna mallin kutsua työkalua

Työkalu **työkalu** (jota kutsutaan myös *funktiokutsuksi*) on tavallinen Python-funktio, jonka malli voi pyytää koodiasi suorittamaan. Malli ei koskaan suorita mitään itse: se kirjoittaa työkalun nimen ja argumentit, ja **koodisi päättää** suoritetaanko se. Tämän oppitunnin työkalu on `lookup_lesson(topic)`. Se on tarkoituksella pieni ja turvallinen: se lukee vain taulukon, joka on kirjoitettu `foundry_local_labeller.py`sisään, ei avaa tiedostoja eikä käytä verkkoa, ja palauttaa oppitunnin otsikon ja polun tai `error`.

Kierros sisältää neljä vaihetta:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Älä koskaan luota mallilta tuleviin argumentteihin.** Ne saapuvat tekstinä, ja teksti voi olla tyhjää, liian pitkää, väärää tyyppiä tai jopa muuta kuin JSON-muotoista. `run_tool_call` tarkistaa työkalun nimen ja argumentit *ennen* kuin haku suoritetaan: täsmälleen yksi avain, `topic`, jonka arvona on 1–60 merkin pituinen merkkijono. Me keksimme nämä kutsut itse (ne eivät ole mallin tuottamia):

*Esimerkkiajo 2026-12-11, SDK 2.4.1 (muistikirja-ajo; tässä lohkossa ei käytetä mallia):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Nyt varsinainen kierros mallin kanssa. Me *pakotamme* ensimmäisen vaiheen käyttämällä `ToolChoice.REQUIRED`, jotta esimerkissä näkyy aina työkalukutsu.

*Esimerkkiajo 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptiajo):*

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

Huomioitavaa:

* **Kierros onnistui.** Malli kirjoitti `{"topic":"perceptron"}`, koodimme tarkisti sen, suoritti haun ja lähetti tuloksen takaisin. Koska pakotimme ensimmäisen vaiheen, tämä ajo ei kerro, olisiko malli itse päättänyt käyttää työkalua. Emme testanneet sitä.
* **Vertaa lopullista tekstiä työkalun tulokseen.** Ensimmäinen virke vastaa otsikkoa `Perceptron` ja kansiota `lessons/3-NeuralNetworks/03-Perceptron/` (malli jätti tiedostonimen pois `README.md`). Toinen virke ei **ole** peräisin työkalusta, joka palautti vain otsikon ja polun. Malli lisäsi sen itse, eikä siinä ole juuri sisältöä. Työkalun tulos voi tukea osaa vastauksesta tukematta sitä kokonaan.
* **`True` viimeisellä rivillä on heikko tarkistus.** Se kertoo vain, että vastauksessa mainitaan oppitunnin kansio tai polku. Se ei kerro, että kaikki vastauksen väitteet saavat tukea.

## Harjoitukset

Kussakin harjoituksessa käytetään vain muistikirjaa, skriptiä ja tätä kansiota, eikä mitään tarvitse ladata lisää.

1. **Tarkastele yhtä virhettä käsin.** Valitse virheluettelostasi yksi kysymys, joka ei ole *q17* . Kirjoita muistiin kysymys, oikea luokka, raakavastaus ja oma arviosi: *mallin virhe*, *kiistanalainen oikea luokka*, *liian tiukka pisteytys* tai *epäselvä kehote*. Jos valitset ”kiistanalainen oikea luokka”, kerro, minkä luokan antaisit ja miksi. Malli:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Ylitä vertailutaso?** Vertaa mallin pistemäärää tulokseen, jossa arvataan aina yhtä luokkaa: 4 oikein 20:stä. Onko ero näin pienessä, vain 20 kysymyksen aineistossa riittävän suuri merkitäkseen jotain? Mitä sinun pitäisi selvittää?
3. **Muuta kehotetta ja tarkista sitten tulos reilusti.** Kopioi järjestelmäkehote omaan tekstitiedostoosi, muuta sanamuotoa ja suorita komentosarja komennolla `--system-prompt-file`. Pidä kirjaa kaikista kokeilemistasi sanamuodoista. Jos hienosäädät sanamuotoa tarkastellessasi näitä 20 kysymystä, uusi pistemäärä ei enää ole reilu arvio. Kirjoita 5–10 **uutta** kysymystä, joilla on oikeat vastaukset *ennen kuin* suoritat ne, ja ilmoita molemmat pistemäärät nimittäjineen.
4. **Opeta työkalulle uusi sana.** Työkalu ei vielä tunne sanaa ”neuron”, joten se `lookup_lesson("neuron")` palauttaa virheen. Lisää tiedostossa `foundry_local_labeller.py`lisää `"neuron"` Perceptron-merkinnän avainsanoihin `LESSONS` kutsu `lookup_lesson("neuron")` ja tarkista, että se palauttaa nyt Perceptron-oppitunnin. Suorita sitten yksikkötestit tästä kansiosta: `python -m unittest discover -s tests`. Ne eivät tarvitse SDK:ta tai mallia. Muuta lopuksi avainsanasi `"Neuron"` isolla alkukirjaimella ja suorita testit uudelleen. Mikä testi epäonnistuu ja miksi myös haku epäonnistuu? (Vihje: haku muuttaa aiheen pienaakkosiksi ennen vertailua.)

## Vastuullinen käyttö

* **Puolen miljardin parametrin malli ei ole hyvä luokitin.** Yllä oleva pistemäärä on tästä todiste. Se on myös tulos 20 keksitystä kysymyksestä, jotka ovat kirjoittaneet samat henkilöt kuin kehotteenkin, joten käsittele sitä luokkahuoneharjoituksena, älä vertailuarvona. Älä käytä tällaista mallia päättämään mitään todellisista ihmisistä, mukaan lukien oikeiden oppijoiden viesteistä.
* **Tarkista, mitä malli sanoo, myös työkalukutsun jälkeen.** ”Anna mallin kutsua työkalua” -osion lopullinen teksti sisältää väitteen, jota työkalu ei koskaan palauttanut. Vertaa vastausta työkalun tulokseen ennen kuin toistat sen.
* **Käytä keksittyjä tietoja tai tietoja, joiden käyttöön on saatu suostumus.** Älä liitä oikeiden oppijoiden viestejä, henkilötietoja tai luottamuksellisia tietoja malliin, ellet saa tehdä niin ja tiedä, minne teksti päätyy. Paikallinen suoritus pitää *mallin* tietokoneellasi. Oppitunnilla SDK:ta pyydetään olemaan lähettämättä tarpeetonta telemetriaa, mutta emme tarkistaneet verkkoliikennettä, joten emme voi luvata, ettei mitään poistu tietokoneeltasi. Mallin lataaminen käyttää verkkoa.
* **Aseta työkaluille suojakaiteet.** Tarkista mallin lähettämät tiedot, anna näkyviin vain tarvittavat asiat, pidä työkalut vain luku -tilassa, ellei henkilö hyväksy toimintoa, ja kirjaa, mitä suoritettiin. `lookup_lesson` lukee kiinteän taulukon eikä tee mitään muuta.
* **Tarkista lisenssi.** Oppitunnilla hyväksytään vain mallit, joiden metatiedoissa ilmoitetaan `apache-2.0` tai `mit`. Metatiedot ovat julkaisijan väite, joten lue minkä tahansa mallin lisenssi ennen kuin hyödynnät sitä.
* **Kerro, mitä mittasit.** Ilmoita aina pistemäärän yhteydessä nimittäjä, malli, SDK-versio ja kehote, ja kerro, muutitko kehotetta virheiden näkemisen jälkeen.

## Vianmääritys

Kaikki alla oleva on normaalia, kun kokeilet jotain uutta, eikä mikään niistä johdu sinun tekemästäsi virheestä.

| Mitä näet | Miksi näin tapahtuu | Mitä tehdä |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Tai pip tulostaa `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Python-versiosi on uudempi kuin SDK:n tukema versioalue | Luo uusi virtuaaliympäristö Python 3.11–3.14:llä ja asenna uudelleen |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK puuttuu koodia suorittavasta ympäristöstä. Muistikirjassa kyse on ytimen ympäristöstä, ei päätteen ympäristöstä | Asenna vaatimukset kyseiseen ympäristöön ja käynnistä ydin uudelleen |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliaksessa on kirjoitusvirhe tai sitä ei ole luettelossasi | Suorita `--list` ja kopioi siitä alias. Mallia ei ladattu |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Tämä on suostumuksen kysymisvaihe, ei virhe | Hyväksy komennolla `--consent-download`, tai lue seuraava rivi |
| `cached: False` tai `downloaded=no`, mutta olet jo ladannut mallin | SDK etsi eri kansiosta kuin missä malli sijaitsee | Lisää `--cache-dir <folder with your downloaded models>` (muistikirjaan ja aseta `CACHE_DIR`) |
| Muutit `CACHE_DIR` muistikirjassa, eikä mikään muuttunut | SDK on jo käynnissä tässä ytimessä ja säilyttää ensimmäisen asetuksensa | Käynnistä ydin uudelleen ja suorita solut alusta alkaen |
| Ensimmäinen käynnistys kestää pitkään tai koko suoritus vie minuutteja | SDK:n käynnistyminen kesti suorituskerroillamme 20–36 sekuntia, ja kiireinen tietokone on hitaampi | Odota ja sulje ohjelmat, joita et tarvitse. Suoritustemme aikana komentosarja käytti enimmillään noin 1,6 Gt muistia |
| Vastaus katkeaa kesken virkkeen ja näyttää `finish: length` | Token-raja tuli vastaan | Nosta arvoa `max_output_tokens`, tai hyväksy se sellaisenaan, kuten luokitteluvaiheessa tehdään tarkoituksella |
| Tuloksesi poikkeavat tässä esitetyistä esimerkeistä | Toinen SDK-versio, mallin tiedostot, laitteisto tai kehote tuottaa erilaisia vastauksia | Vertaa lukuja *nimittäjineen*, ja vertaa virhetyyppejä, älä tarkkaa pistemäärää |
| Kun päivität SDK:n itse, työkaluvaihe vastaa: ”Olen pahoillani, mutta en voi auttaa tässä pyynnössä.” | Näin kävi SDK-versiolla 2.5.0 pienessä työkalutestissä (katso ”Miksi juuri tämä SDK-versio?”) | Palaa lukittuun versioon tai suorita työkaluvaihe ja yksikkötestit uudelleen ennen kuin luotat uuteen versioon |
| Työkaluvaihe pysähtyy virheeseen, jossa mainitaan `multi-call assistant turn` (komentosarja tulostaa `FAILED: FoundryLocalException: ...`) | Malli pyysi yhdessä vastauksessa kahta työkalukutsua, mutta `ask_with_tool` palauttaa tuloksen vain ensimmäisestä kutsusta, ja SDK odottaa tulosta jokaisesta kutsusta. Emme havainneet tätä oppitunnin kolmella suorituskerroilla (kahdella komentosarjan suorituskerralla ja yhdellä muistikirjan suorituskerralla) | Ohita vaihe komennolla `--skip-tool`, tai muuta `ask_with_tool` vastaamaan jokaiseen kutsuun: yksi `ToolResultItem` kutakin kutsun tunnusta kohti, kaikki samassa jatkopyynnössä |

## Alustojen erot

Foundry Local tukee Microsoftin dokumentaation mukaan Windowsia, macOS:ää (Apple Silicon -laitteita) ja Linuxia. **Suoritimme tämän oppitunnin Windows 11 x64 -kannettavalla, jossa malli toimi suorittimella.** Kannettavassa on myös grafiikkaprosessoreita (GPU:ita) ja neuroprosessori (NPU), mutta emme käyttäneet niitä. Emme suorittaneet oppituntia macOS:ssä tai Linuxissa, joten emme voi sanoa, asentuvatko lukittu SDK-versio niihin tai löytyykö luettelostasi sama alias ja suoritinvariantti. Suorita `--list` nähdäksesi, mitä tietokoneesi tarjoaa. Jos alias puuttuu, komentosarja pysähtyy selkeän viestin kanssa eikä lataa mitään.

Oppitunnilla pyydetään käyttämään mallin **suoritinvarianttia** tarkoituksella, jotta jokainen oppija saa samanlaisen suorituksen. Luettelossa voi olla myös GPU- ja NPU-variantteja. Emme testanneet niitä, ja ne voivat olla nopeampia tai toimia eri tavoin. Virtuaaliympäristön luonti- ja aktivointikomennot ovat erilaisia Windowsissa sekä macOS:ssä tai Linuxissa (katso Asennus), ja ladattujen mallien oletuskansio riippuu järjestelmästäsi, joten lisää `--cache-dir` jos komentosarja ei löydä jo lataamaasi mallia.

## Mitä testasimme ja mitä emme

| Kohde | Miten | Tila |
|---|---|---|
| Pisteytys, hakutyökalu, argumenttien tarkistukset, vastausten normalisointi, suostumukseen liittyvät päätökset | 62 yksikkötestiä valemallilla, ilman SDK:ta ja mallia: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Suoritettu |
| Samat 62 yksikkötestiä muilla versioalueen versioilla | Sama komento Windows 11 x64:ssä Python-versioilla 3.11.18, 3.12.16, 3.14.10 ja 3.15.2 ympäristöissä, joissa ei ollut SDK:ta (testit eivät tarvitse sitä) | Suoritettu |
| SDK:n asentaminen Python 3.14:ään | Uudessa virtuaaliympäristössä Python 3.14.10:llä `pip install -r requirements.txt` asennettiin `foundry-local-sdk` 2.4.1 ja `onnxruntime` 1.31.0, ja molemmat tuotiin onnistuneesti. Myös 62 testiä läpäistiin. Mallia ei ladattu | Suoritettu (savukoe) |
| Keskustelun täydennys, 20 kysymyksen luokittelu ja työkalun edestakainen käyttö oikealla mallilla | Komentosarja, Windows 11 x64, suoritin, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (kaksi suorituskertaa, joista toisessa kehote oli muutettu) | Suoritettu |
| Muistikirja | Suoritettiin kerran alusta loppuun uudessa ytimessä, kun malli oli jo tietokoneella | Suoritettu |
| Suostumushaara | Komentosarja tietokoneella, jonka SDK:n oletuskansiossa ei ollut mallia | Suoritettu |
| Ohitusviestit | Alias, jota ei ole olemassa (Python 3.13.14) ja Python 3.15.2 (pip-kuiva-ajo ja komentosarja ilman SDK:ta) | Suoritettu |
| Itse lataaminen | | **Ei suoritettu** (malli oli jo tietokoneella) |
| Komentosarja oikealla mallilla Python-versioilla 3.11, 3.12 ja 3.14 sekä SDK:n asennus versioilla 3.11 ja 3.12 | | **Ei suoritettu** |
| macOS, Linux sekä GPU- ja NPU-variantit | | **Ei suoritettu** |
| Muut mallit kuin `qwen2.5-0.5b`; mallin annettiin valita työkalu itse | | **Ei suoritettu** |
| Pieni työkalutesti SDK-versioilla 2.4.1 ja 2.5.0, ei osa tätä kansiota | Yksi säätyökalu, sitten toinen pyyntö, jossa tulos lähetetään takaisin: Windows 11 x64, suoritin, Python 3.13.14, `qwen2.5-0.5b` | Suoritettu |
| SDK 2.5.0 tämän oppitunnin omalla komentosarjalla | | **Ei suoritettu** (katso ”Miksi juuri tämä SDK-versio?”) |

## Mitä seuraavaksi

Jos haluat kokeilla sen sijaan isännöityä mallia, katso [Microsoft Foundry -lisäosa](../X3-Foundry/README.md). Tämä vaihtoehto edellyttää Azure-tilausta ja voi maksaa, eikä oppitunti ole siitä riippuvainen. Jos haluat nähdä, miten paikallinen malli muuntaa lauseita vektoreiksi, kokeile [upotusten lisäosaa](../X4-Embeddings/README.md).

## Tämän kansion tiedostot

| Tiedosto | Kuvaus |
|---|---|
| `README.md` | Tämä oppitunti |
| `X2-FoundryLocal.ipynb` | Muistikirja, johon yhden todellisen suorituskerran tuloste on tallennettu |
| `foundry_local_labeller.py` | Aputiedosto ja komentorivikomentosarja: pisteytys, hakutyökalu ja Foundry Local -sovitin |
| `support_questions.json` | 20 keksittyä kysymystä oikeine vastauksineen |
| `requirements.txt` | Lukittu SDK |
| `tests/test_scorer.py` | Offline-yksikkötestit |

## Viitteet

* [Mikä Foundry Local on?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Aloita Foundry Localin käyttö](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK:n viiteopas](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI:n viiteopas](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (komentorivityökalu on esikatseluvaiheessa)
* [Foundry Local GitHubissa](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->