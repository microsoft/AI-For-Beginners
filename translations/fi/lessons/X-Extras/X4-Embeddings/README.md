# Upotusten vertailu paikallisella mallilla

Tervetuloa! Tämä valinnainen lisäosa liittyy aiheeseen [oppitunti 14, upotukset](../../5-NLP/14-Embeddings/README.md). Sen avulla voit kokeilla **upotusmallia** (mallia, joka muuntaa lauseen numeroluetteloksi) omalla tietokoneellasi Foundry Localia käyttäen. Vaadittu tapa ei edellytä tiliä, avainta eikä maksua, eikä mallia ladata ennen kuin annat siihen luvan.

Vertaat kahta tapaa mitata kahden lauseen samankaltaisuutta. Ensimmäinen on yksinkertainen **sanapussi** , joka laskee vain yhteiset sanat. Toinen on varsinainen upotusmalli. Molemmat pisteytetään samoilla 20 keksityllä kurssin tukikysymyksellä, jotta näet itse, missä kumpikin epäonnistuu.

Mikään muu oppitunti ei riipu tästä, joten voit ohittaa sen nyt ja palata siihen milloin haluat.

## Mitä opit

* Miten teksti muunnetaan vektoreiksi paikallisella upotusmallilla ja miltä 1024 luvun vektori näyttää
* Miten kahden tekstin samankaltaisuutta mitataan **kosinisamankaltaisuudella**
* Miten sanapussin vertailutaso rakennetaan muutamalla Python-rivillä, jotta upotusmallia voidaan verrata johonkin
* Miten menetelmä pisteytetään käyttämällä **lähintä naapuria ja yhden pois jättämistä**, ja miksi pistemäärällä on oltava *nimittäjä* (”15/20”, ei pelkkä prosenttiluku)
* Miten yksi väärä vastaus tarkistetaan käsin ja päätetään, kuka teki virheen: menetelmä, luokitus vai data

## Muutama sana

| Sana | Merkitys tässä |
|---|---|
| upotus | mallin tuottama numeroluettelo, joka edustaa tekstin merkitystä |
| vektori | mikä tahansa numeroluettelo; tässä 1024 numeroa upotukselle ja 232 sanamäärää sanapussille |
| kosinisamankaltaisuus | luku väliltä -1–1, joka kertoo, kuinka samansuuntaisia kaksi vektoria ovat; suurempi luku tarkoittaa suurempaa samankaltaisuutta |
| sanapussi | lasketaan, kuinka monta kertaa kukin sana esiintyy, ja jätetään järjestys huomiotta |
| lähin naapuri | samankaltaisin *muu* kohde |
| yhden pois jättäminen | kutakin kysymystä verrataan 19 muuhun, ei koskaan itseensä |
| oikea luokitus | vastaus, jonka päätimme oikeaksi ennen kuin mikään menetelmä näki kysymyksen |
| nimittäjä | pisteytyksen kokonaismäärä: ilmaisussa ”15/20” nimittäjä on 20 |
| alias | Foundry Local -luettelossa olevan mallin lyhyt nimi |

## Ennen aloittamista

| Tarvitset | Tiedot |
|---|---|
| Python | 3.11–3.14, SDK:n lukitussa versiossa ilmoitettu vaihteluväli |
| Levytila | noin 300 Mt Python-paketeille sekä 495 Mt mallin lataamiseen (käytimme ajossamme levyllä 511 Mt) |
| Muisti | komentosarja käytti ajossamme enimmillään noin 1,6 Gt (1556 Mt) |
| Aika | Varaa muutama minuutti. Ajoissamme 36 lauseen upottaminen suorittimella kesti 32–53 sekuntia, ja koko komentosarjan suoritus 37–58 sekuntia, kun malli oli jo ladattu |
| Tili, avain tai maksu | ei mitään |
| Testattu kokoonpanossa | Windows 11 x64 -kannettava, jossa malli suoritettiin suorittimella (katso Alustojen erot) |

Jos et ole vielä asentanut Pythonia kurssia varten, aloita ohjeesta [Koodin suorittaminen](../../0-course-setup/how-to-run.md).

## Asennus

Avaa pääte tässä kansiossa (`lessons/X-Extras/X4-Embeddings`) ja luo **virtuaaliympäristö**, pakettien oma kansio.

Windowsissa (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

macOS- tai Linux-järjestelmässä (testasimme vain Windows-komennot):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` sisältää yhden rivin: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` lukitsee tarkoituksella yhden version: se on testaamamme versio, ja [oppitunti X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) selittää, miksi uudempi versio ei automaattisesti ole parempi. Emme kokeilleet tätä harjoitusta SDK 2.5.0:lla. Tunniste `python_version < "3.15"` estää pipiä asentumasta Python-versioon, jota SDK ei tue, ja komentosarja pysähtyy sitten selkeään virheilmoitukseen. Paketin nimi on `foundry-local-sdk`; paketti nimeltä `foundry-local` on eri asia.

## Tarkista ennen lataamista

Malli on suuri tiedosto, joten tämä harjoitus ei koskaan lataa sitä salaa. Tarkista ensin, mitä luettelostasi löytyy (tämä ei lataa mitään):

```powershell
python 01_compare_embeddings.py --list
```

*Esimerkkiajo 2026-12-12, Windows 11 x64 -kannettava, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Käytä pienempää mallia. 8b-malli on yli kymmenen kertaa suurempi, emmekä suorittaneet sitä. Oletusaliasia ei ole tarkoituksella: valitset mallin itse.

Suorita sitten komentosarja käyttäen aliasta. Jos mallia ei ole ja et ole antanut suostumustasi, se tulostaa tiedot, ilmoittaa, ettei mitään ladattu, ja pysähtyy paluukoodiin 2:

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

Anna suostumus lisäämällä valitsin. Lataus tehdään kerran:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Huomautus kurssin mallin tarkistuksesta

Kurssilla on [mallin esitarkistus](../../../etc/model-preflight/README.md) , joka tarkistaa mallin ennen oppitunnilla käyttämistä. Mallin `qwen3-embedding-0.6b` luettelotiedot hyväksyttiin (suoritinversio, 495 Mt, `apache-2.0`, julkinen lähde), mutta sen reaaliaikaiset testit osaavat tarkistaa vain keskustelumallin tai työkalukutsuja käyttävän mallin. Se ei voinut testata upotusmallia eikä lataa koskaan mitään. Tämän harjoituksen reaaliaikainen tarkistus on siis harjoitus itse: tämä komentosarja hylkää mallin, jonka tehtävä ei ole `embeddings` tai jonka lisenssi ei ole `apache-2.0` tai `mit`, ja suoritimme sen kerran oikealla mallilla (katso Mitä testasimme).

## Vaihe 1: Ennusta ensin

Avaa `support_questions.json`. Siinä on 20 keksittyä kysymystä, joista jokaisella on oikea luokitus: `setup`, `notebook`, `concept`, `ethics` tai `other`. Esimerkiksi kysymys ”Mitä eroa on ylisovittamisella ja alisovittamisella?” on `concept`.

Kirjoita ennen minkään suorittamista arvauksesi: kuinka monella 20 kysymyksestä on lähin naapuri, jolla on *sama* luokitus sanapussilla ja upotusmallilla? Suorita sitten harjoitus ja vertaa tuloksia.

## Vaihe 2: Suorita

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Komentosarja tekee viisi asiaa tässä järjestyksessä:

1. tulostaa mallin tiedot ja tarkistaa ne;
2. upottaa 20 kysymystä ja 16 lausetta tiedostosta `pairs.json` yhdellä pyynnöllä ja tulostaa muodon sekä keston;
3. muodostaa samoista teksteistä sanapussivektorin (sanasto sisältää 232 sanaa);
4. etsii kullekin kysymykselle sen samankaltaisimman *muun* kysymyksen kummallakin menetelmällä ja tarkistaa oikeat luokitukset;
5. tulostaa kummankin menetelmän pistemäärän, paritaulukon ja tarkistettavat kysymykset.

Hyödyllisiä valitsimia: `--limit 10` käyttää vain 10 ensimmäistä kysymystä (pistemäärä lasketaan silloin kymmenestä), ja `--results-json out.json` tallentaa pisteet ja ajoitukset ilman vektoreita.

*Esimerkkiajon (ote), Windows 11 x64 -kannettava, suoritin, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Neljällä ajokerralla samalla tietokoneella molempien menetelmien pistemäärät olivat samat (7/20 ja 15/20); vain ajat vaihtelivat. Tämä on **yksi** pieni kokeilu: katso Rehelliset rajoitukset.

## Vaihe 3: Sama merkitys vai samat sanat?

`pairs.json` sisältää 8 keksittyä lauseparia. Neljässä on sama merkitys ja vain vähän samoja sanoja (`same_meaning`), ja neljässä on samoja sanoja mutta eri merkitys (`shared_words`). Komentosarja tulostaa kummankin menetelmän kosinisamankaltaisuuden jokaiselle parille:

| Pari | Tyyppi | Sanapussi | Upotus |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Neljässä `same_meaning` parissa upotus tuotti joka kerta suuremman arvon kuin sanapussi. Pareissa p05 ja p06 sanapussi tuotti suuremman arvon, vaikka merkitykset eroavat. Tarkastele pareja p07 ja p08 huolellisesti: upotuksen p07:lle antama pistemäärä oli 0.964, mikä on suuri arvo parille, jonka luokittelimme niin, ettei se *jaa* samaa merkitystä. Tulos kannattaa lukea, ei piilotella: avaa `pairs.json` ja päätä, onko vika parissa, luokituksessamme vai mallissa. Huomaa myös, että eri mallien kosiniarvot ovat eri asteikoilla, joten yhden mallin 0,6 ei tarkoita samaa kuin toisen mallin 0,6.

## Vaihe 4: Tutki yksi virhe käsin

Ajoissamme upotusmenetelmä teki 5 virhettä: q03↔q04, q06, q08 ja q10. Esimerkiksi q03 (”Mitä eroa on ylisovittamisella ja alisovittamisella?”, oikea luokitus `concept`) sai lähimmäksi naapurikseen q04:n (”Miten joidenkin ryhmien aliedustus koulutusjoukossa voi johtaa epäoikeudenmukaisiin tuloksiin?”, oikea luokitus `ethics`) kosiniarvolla 0.581, ja q04:n lähin naapuri oli puolestaan q03. Molemmat kysymykset käsittelevät sitä, miten malli oppii datasta, joten lukija voi perustellusti kyseenalaistaa luokitukset.

Valitse itse yksi virhe ja kysy kolme asiaa: onko *malli* väärässä, onko *luokitus* tulkinnanvarainen vai onko *data* liian vähäistä, jotta menetelmä löytäisi paremman naapurin? Kirjoita kustakin yksi virke. Vain ensimmäinen on mallin virhe.

## Tulosteen lukeminen

* **Pistemäärä on lukumäärä nimittäjän suhteen.** ”15/20” tarkoittaa, että 20 kysymyksestä 15:llä oli lähin naapuri, jolla oli sama luokitus.
* **Kukin `ERR` rivi** näyttää kysymyksen, sen lähimmän naapurin ja kosiniarvon. Tarkista naapurin oikea luokitus.
* **Komentosarja päättyy tarkoituksella varoitukseen:** kyseessä on yksi ajo pienellä aineistolla, eikä se osoita, kumpi menetelmä on parempi.

## Harjoitukset

1. **Muuta sanastoa.** Etsi tiedostosta `embedding_tools.py`kohta `tokenize` ja muuta se pudottamaan sanat `the`, `a`, `is`, `how` ja `i`. Suorita offline-testit ja sitten harjoitus. Muuttuiko sanapussin pistemäärä? Ilmoita se nimittäjän kanssa.
2. **Kirjoita uusi pari.** Lisää yhdeksäs pari tiedostoon `pairs.json` , jonka arvelet saavan sanapussin erehtymään ja upotuksen onnistumaan. Suorita harjoitus. Oliko ennusteesi oikea?
3. **Riko luokitus.** Kopioi tiedosto `support_questions.json` uuteen tiedostoon, muuta yhtä oikeaa luokitusta, jota pidät tulkinnanvaraisena, ja suorita komentosarja valitsimella `--questions your-file.json`. Miten pistemäärä muuttui, ja mitä se kertoo 20 kohteen pistemäärästä?
4. **Käytä `--limit`.** Suorita valitsimella `--limit 10`. Miksi kymmenestä laskettua pistemäärää ei voi verrata kahdestakymmenestä laskettuun pistemäärään?
5. **Kokeile toista mallia.** Jos levytilaa on 5773 Mt, suorita `--list` ja sitten 8b-alias valitsimella `--consent-download`. Vertaa virheiden *tyyppejä* . Älä koskaan vertaa yhden mallin vektoria toisen mallin vektoriin.

## Rehelliset rajoitukset

* **20 kysymystä on aivan liian vähän vertailutestiin.** Yksi oikea vastaus enemmän tai vähemmän muuttaa tulosta viidellä prosenttiyksiköllä. Samat tekijät laativat sekä kysymykset että luokitukset.
* **Yksi ajo ei todista, kumpi menetelmä on parempi.** Tulos koskee tätä mallia, tätä dataa ja tätä tietokonetta.
* **Tässä käytetty sanapussi on mahdollisimman yksinkertainen vertailutaso.** Parempi vertailutaso (esimerkiksi sellainen, joka painottaa harvinaisia sanoja,) voisi toimia paremmin, emmekä testanneet sellaista.
* **Eri mallien vektoreita ei voi verrata** keskenään, sillä niiden numerot tarkoittavat eri asioita.
* **Vain keksittyä dataa.** Älä liitä malliin oikeiden oppijoiden viestejä tai mitään luottamuksellista, ellet ole siihen oikeutettu. Kehotteet pysyvät tietokoneellasi, koska skripti ei käytä tekstin upottamiseen verkkoyhteyttä. Mallin lataaminen käyttää verkkoa, ja SDK saattaa silti ottaa yhteyttä verkkoon omia komponenttejaan varten. Emme tarkastaneet verkkoliikennettä.
* **Tarkista lisenssi.** Laboratoriossa hyväksytään vain mallit, joiden metatiedoissa ilmoitetaan `apache-2.0` tai `mit`. Metatiedot ovat julkaisijan ilmoitus.

## Kustannukset ja turvallisuus

| Kohde | Mitä odottaa |
|---|---|
| Kustannukset | ei mitään. Ei tiliä, avainta eikä isännöityä palvelua |
| Lataus | kerran, noin 495 Mt kohteelle `qwen3-embedding-0.6b` (omassa ajossamme noin 511 Mt levyllä) |
| Muisti | huipussaan noin 1,6 Gt omassa ajossamme |
| Suoritinaika | 32–53 sekuntia 36 lauseen upottamiseen neljällä ajokerrallamme |
| Mallin tallennuspaikka | laboratorion mukaan nimetyssä välimuistikansiossa: `.ai-for-beginners-x4` käyttäjäkansiossasi, kun et anna `--cache-dir` |
| Sen poistaminen | sulje kaikki sitä käyttävät ohjelmat ja poista sitten kyseinen kansio. Windowsissa (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. macOS:ssä tai Linuxissa: `rm -rf ~/.ai-for-beginners-x4`. Tarkista polku ensin, sillä poistamista ei voi perua |

## Vianmääritys

| Mitä näet | Miksi näin tapahtuu | Mitä tehdä |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Tai pip tulostaa `Ignoring foundry-local-sdk: markers ...` | Python-versiosi on uudempi kuin SDK:n tukemat versiot | Luo virtuaaliympäristö Python 3.11–3.14:llä ja asenna uudelleen |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK puuttuu skriptiä suorittavasta ympäristöstä | Asenna vaatimukset kyseiseen ympäristöön |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias on kirjoitettu väärin tai luettelossasi ei ole sitä | Suorita `--list` ja kopioi siitä alias. Mitään ei ladattu |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Tämä on suostumusvaihe, ei virhe | Hyväksy `--consent-download` |
| `cached: False` vaikka latasit mallin jo | SDK etsi eri kansiosta | Lisää `--cache-dir <folder with your downloaded models>` |
| Ajo kestää vähintään minuutin | Suorittimella upottaminen on hidasta, ja kiireinen tietokone on vielä hitaampi | Odota ja sulje ohjelmat, joita et tarvitse |
| Pisteesi poikkeavat esimerkeistä | Toinen SDK-versio, mallitiedostot tai laitteisto | Vertaa lukuja *nimittäjiinsä* ja virhetyyppeihin |

## Alustojen erot

Foundry Local tukee Windowsia, macOS:ää (Apple Siliconia) ja Linuxia Microsoftin dokumentaation mukaan. **Suoritimme tämän laboratorion Windows 11 x64 -kannettavalla käyttäen mallia suorittimella.** Emme suorittaneet sitä macOS:llä tai Linuxilla emmekä käyttäneet GPU- tai NPU-versioita. Laboratorio pyytää tarkoituksella CPU-versiota, jotta jokainen oppija saa samanlaisen ajon.

Microsoft Learn -sivulla ”Generate text embeddings with Foundry Local” näytetään uudemmalta vaikuttava tapa lukea upotetta (sen `embedding.dimensions` ominaisuus). Tätä ominaisuutta ei ole kiinnitetyssä SDK 2.4.1:ssä, joten tämä laboratorio purkaa raakaarvot itse, tiedostossa `01_compare_embeddings.py`. Jos siirryt uudempaan SDK:hon, suorita offline-testit ja laboratorio uudelleen.

## Mitä testasimme ja mitä emme

| Mitä | Miten | Tila |
|---|---|---|
| Matematiikka, sanapussi, lähin naapuri, pisteytys, muotoilu, SDK-sovitin valheellisella SDK:lla, suostumusprosessi, dokumentit | Offline-testit ilman SDK:ta ja mallia: `python -W error -m unittest discover -s tests`, Windows 11 x64:ssä | Suoritettu: 70 testiä läpäisi Python 3.11.18-, 3.12.16-, 3.13.14- ja 3.14.10-versioilla |
| Todellinen malli | Skripti, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: neljä ajoa, joista ensimmäiseen sisältyi lataus | Suoritettu |
| `--list`, tuntematon alias ja suostumushaara (tyhjä välimuistikansio, mitään ei ladattu) | Python 3.13.14 | Suoritettu |
| 8b-malli | | **Ei suoritettu** |
| macOS, Linux, GPU ja NPU | | **Ei suoritettu** |
| SDK 2.5.0 | | **Ei suoritettu** |
| Tämän README-tiedoston bash-komennot | | **Ei suoritettu** |
| Kurssin tämän mallin esikartoitustarkistukset | Luettelotarkistukset läpäistiin; reaaliaikaiset tarkistukset eivät sovellu upotusmalliin (katso yllä oleva huomautus) | Suoritettu osittain |

## Suorita offline-testit

```powershell
python -W error -m unittest discover -s tests
```

Ne eivät tarvitse SDK:ta tai mallia, ja ne kestävät alle sekunnin.

## Mihin seuraavaksi

Jos haluat kokeilla sen sijaan isännöityä mallia, katso [Microsoft Foundryn lisäosa](../X3-Foundry/README.md). Tämä vaihtoehto vaatii Azure-tilauksen ja voi maksaa, eikä tämä laboratorio ole siitä riippuvainen. Jos haluat suorittaa pienen keskustelumallin paikallisesti, katso [Foundry Local -lisäosa](../X2-FoundryLocal/README.md).

## Tämän kansion tiedostot

| Tiedosto | Kuvaus |
|---|---|
| `README.md` | Tämä laboratorio |
| `01_compare_embeddings.py` | Komentoriviskripti ja Foundry Local -sovitin |
| `embedding_tools.py` | Apukoodi: kosini, sanapussi, lähin naapuri, pisteytys, muotoilu |
| `support_questions.json` | 20 keksittyä kysymystä ja niiden oikeat luokat (sama tiedosto kuin X2:ssa) |
| `pairs.json` | 8 keksittyä lauseparia |
| `requirements.txt` | Kiinnitetty SDK |
| `tests/test_tools.py` | Apukoodin ja datan offline-testit |
| `tests/test_lab.py` | Skriptin offline-testit valheellisella SDK:lla |
| `tests/test_docs.py` | Offline-testit, jotka pitävät tämän README-tiedoston ja koodin synkronoituina |

## Viitteet

* [Luo tekstin upotuksia Foundry Localilla](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Mikä Foundry Local on?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK:n viite](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Oppitunti 14: upotukset](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->