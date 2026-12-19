# Python-yhteensopivuuden tarkistin

Tämän kansion avulla voit vastata yhteen kysymykseen ennen kuin vaihdat
kurssin Python-versiota: **voidaanko ajolinjan jokainen vaatimustiedosto asentaa wheel-paketeista
kyseisellä Python-versiolla?**

Tarkistin käyttää pipin riippuvuuksien ratkaisijaa. Se ei koskaan asenna paketteja,
käännä mitään lähdekoodista eikä suorita muistikirjojen koodia. Kannettavalla, jolla on yksi Python-versio,
voi siis arvioida Python-versioita 3.11, 3.12, 3.13, 3.14 ja 3.15 Windowsissa ja
Linuxissa. Kohde-Python on vain versionumero, joka ilmoitetaan pipille.

> **Luonnos ylläpitäjän tarkastettavaksi.** Mitään tässä kansiossa olevaa ei suoriteta CI:ssä.
> Työnkulku tiedostossa `ci-draft/` on jätetty hakemiston `.github/` ulkopuolelle tarkoituksella.

## Kansion sisältö

| Polku | Tarkoitus |
|---|---|
| `check_lane.py` | Tarkistin. Se käyttää vain Pythonin vakiokirjastoa. |
| `lanes.json` | Ajolinjojen määritelmät, vaatimusjoukot, alustat ja odotettujen epäonnistumisten luettelo. |
| `fixtures/` | Tallennetut riippuvuuksien ratkaisuajot, jotta testit ja `--from-fixtures` toimivat ilman verkkoyhteyttä. |
| `tests/` | Yksikkötestit, jotka eivät tarvitse verkkoyhteyttä. Ne eivät koskaan käynnistä pipiä. |
| `ci-draft/lane-checks.yml` | GitHub Actions -työnkulun luonnos, ei aktiivinen. |

## Suorita ajolinja

1. Luo repositorion juurihakemistossa pieni ympäristö tarkistinta varten. Käytä
   Python-versiota 3.10 tai uudempaa: yksikkötestit läpäistään versioilla 3.10, 3.11, 3.12, 3.13, 3.14
   ja 3.15, eikä vanhempia versioita ole kokeiltu. Ajolinjan Python-versiota ei tarvitse
   asentaa.

   ```powershell
   python -m venv .venv-compat
   ```

   Käytä Linuxissa tai macOS:ssä komentoa `python3 -m venv .venv-compat`ja suorita
   `./.venv-compat/bin/python` kaikkialla, missä alla olevissa komennoissa näkyy
   `.\.venv-compat\Scripts\python.exe`. Tarkistin tarvitsee pipin valitsimen `--report`
   ja sitä on testattu vain pip-versioilla 26.1 ja 26.3, joten käytä pipin versiota 26 tai uudempaa.

2. Tarkista yksi tai kaikki ajolinjat:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Lue kunkin vaatimustiedoston tilarivi (katso alla oleva taulukko).
   Paluukoodi on `0` kun kaikkien tiedostojen riippuvuudet ratkeavat tai epäonnistuminen on odotettu, `1`
   kun ajolinjan tarkistus epäonnistui, ja `2` kun työkalussa,
   pakettihakemistossa tai seuraavassa on ongelma: `lanes.json`. Tila `2` ei kerro ajolinjan tilasta: suorita tarkistus uudelleen.

pip lukee pakettihakemiston osoitteen **omista pip-asetuksistasi**. Tarkistin
ei hyväksy pakettihakemistovalitsinta, ei koskaan tulosta pakettihakemiston osoitetta eikä
kirjoita sitä tiedostoon. Älä lisää pakettihakemiston osoitetta, tokenia tai tunnistetietoa
mihinkään tämän kansion tiedostoon.

## Tuloksen tulkinta

| Tila | Merkitys |
|---|---|
| `RESOLVES` | pip löysi jokaiselle paketille wheel-paketin tällä Python-versiolla ja alustalla. |
| `NO WHEEL FOR <platform>` | Ainakin yhdelle vaatimukselle ei ole asennettavaa wheel-pakettia. Esteriveillä ilmoitetaan paketti, versio ja syy (esimerkiksi `Requires-Python`, tälle tunnisteelle ei ole wheel-pakettia tai saatavilla on vain julkaisuehdokas). |
| `CONFLICT` | Jokaiselle paketille on wheel-paketti, mutta kaikkia versiokiinnityksiä ei voi täyttää samanaikaisesti. Ristiriitaiset paketit nimetään. |
| `EXPECTED-FAIL` | Joukko epäonnistuu, kuten `lanes.json` määrittääkin, ja syy tulostetaan. |
| `UNEXPECTED-PASS` | Odotetuksi epäonnistumiseksi merkitty joukko ratkeaa nyt. Poista se luettelosta `expected_fail` ja juhli. |
| `ERROR` | Työkalussa tai pakettihakemistossa oli ongelma (aikakatkaisu, HTTP-virhe). Suorita uudelleen. |

Pakettitaulukossa luetellaan jokainen ratkaistu paketti sekä sen versio ja wheel-tunniste.
Merkki `*` osoittaa paketin, joka on mainittu vaatimustiedostossa. Muut on
tuotu mukaan riippuvuuksina.

Este, jonka merkintä on `(needed by <package>)` on riippuvuus, johon pip törmäsi
toisen paketin kautta. Pipin huomautus ohitetuista julkaisuista ei kerro, mihin projektiin
kukin julkaisu kuuluu, joten tarkistin ei käytä huomautusta tällaisen esteen yhteydessä
eikä sellaisten esteiden yhteydessä, jotka se löytää usean vaatimuksen ajossa. Se ilmoittaa tilan
`no-wheel` ellei pip itse ilmoita, että paketti tarvitsee toisen
Python-version. Tarkistin käyttää huomautusta vain silloin, kun se kysyy pipiltä yhtä vaatimusta
kerrallaan. Siksi `--no-diagnose`, joka ohittaa nämä yksittäisten vaatimusten ajot,
näyttää paketin, jonka uusin julkaisu tarvitsee toisen Python-version, tilassa `no-wheel`.

Saat kokonaiskuvan yhdestä Python-versiosta tarkistamalla vaatimustiedoston suoraan:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Voit täyttää useiden Python-versioiden ja alustojen matriisin (tämä kestää jonkin aikaa;
`--record` tallentaa jokaisen solun ja `--reuse` ohittaa jo tallennetut solut):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Käytä komentoa `--list` nähdäksesi kaikki vaatimusjoukot, alustat ja ajolinjat.

## Toimintaperiaate

Jokaista solua kohti (yksi vaatimusjoukko, yksi Python-versio, yksi alusta) tarkistin suorittaa komennon

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

ja lukee JSON-raportin pipin tulosteesta. Mitään ei asenneta, ja
raportti (joka sisältää latausosoitteita) karsitaan muistissa, joten nämä
osoitteet eivät koskaan päädy tiedostoon.

- **Miksi se on kevyt:** pakettihakemisto tarjoaa pakettien metatiedot, joten pipin ei tarvitse
  ladata suuria wheel-paketteja riippuvuuksien ratkaisemiseksi.
- **Miksi `--only-binary=:all:`:** kurssin ei pidä kääntää paketteja
  opiskelijan kannettavalla. Paketti, josta on vain lähdekoodijulkaisu, tulkitaan wheel-pakettia vailla olevaksi.
- **Ympäristöehdot:** tarkistin kertoo pipille, mitkä arvot muuttujille `sys_platform`,
  `os_name` ja vastaaville pätevät kohdealustalla. Vain seuraavassa luetellut
  ehdot voidaan `allowed_marker_overrides` ohittaa.
- **Ohitetut rivit:** jos rivin oma ehto on epätosi kohde-Pythonilla (esimerkiksi
  ehto `foundry-local-sdk>=2.5.0; python_version < "3.15"` tarkistettuna versiolla 3.15),
  pip ohittaa rivin ilman virhettä. Tarkistin tulostaa merkinnän `note:` jokaisesta
  ohitetusta rivistä, jotta ehto ei voi vahingossa piilottaa puuttuvaa wheel-pakettia. Jotta
  pip ilmoittaa virheestä selvästi, säilytä tavallinen alaraja ja jätä ehto pois.
- **Syyn selvittäminen:** kun koko tiedosto epäonnistuu, tarkistin testaa jokaisen
  vaatimuksen erikseen, poistaa epäonnistuneet ja ratkaisee loput uudelleen.
  Näin yksi ajolinjan ajo voi nimetä useita esteitä (ja näin todellinen ristiriita
  erotetaan puuttuvasta wheel-paketista).
- **Julkaisuehdokkaat:** jos vain esijulkaisu voidaan asentaa, tila
  on `NO WHEEL` ellei joukko pyydä arvoa `pre` kohdassa `lanes.json`.

### Alustat

| Nimi kohdassa `lanes.json` | Mitä tarkoittaa |
|---|---|
| `win_amd64` | Windows x86-64-arkkitehtuurilla. |
| `manylinux2014_x86_64` | Linux, jolla on vanhin yleinen wheel-tunniste. |
| `manylinux_2_28_x86_64` | Linux, jossa on nykyinen glibc. Käytä tätä Linux-ajolinjoissa: NumPy 2.3 ja uudemmat julkaisevat vain `manylinux_2_27` ja `manylinux_2_28` wheel-paketteja, joten `manylinux2014_x86_64` näyttää niille virheellisiä puuttuvan wheel-paketin tuloksia. |
| `macosx_14_0_arm64` | macOS Apple Silicon -arkkitehtuurilla. |

## Muokkaa ajolinjaa

Kaikki sijaitsee tiedostossa `lanes.json`.

1. Lisää vaatimusjoukko lisäämällä merkintä kohdan `requirement_sets`alle. Ohjaa se
   tiedostoon (`"file": "requirements.txt"`), conda-tiedoston `pip:` luetteloon
   (`"file": "environment.yml", "section": "pip"`)tai luettele rivit suoraan
   (`"inline": ["numpy>=2"]`).
2. Voit käyttää joukkoa ajolinjassa lisäämällä sen nimen ajolinjan kohtaan `sets`. Näiden joukkojen riippuvuuksien on ratkettava.
3. Voit kirjata tunnetun ongelman siirtämällä joukon kohtaan `expected_fail` ja ilmoittamalla
   paketit sekä vähintään lauseen mittaisen syyn:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Suorita ajolinja uudelleen. Kun este poistuu, näet tilan `UNEXPECTED-PASS`,
   joka on merkki siitä, että seuraava on päivitettävä: `lanes.json` ja suunnitelma.

## Tallenna ajot testejä varten

Testiaineistot ovat riippuvuuksien ratkaisijan vastauksia, joista kaikki osoitteet on poistettu. Jokaisesta pipin
ajosta testiaineisto säilyttää vaatimuslistan rivit, paluukoodin, pipin virhetekstin ja
karsitun raportin: paketin nimen, version, wheel-tiedoston nimen sekä tiedon siitä, oliko se
pyydetty, vedetty pois tai seuraavan rajoittama: `Requires-Python`. Se ei koskaan säilytä latausosoitetta,
tiedoston tiivistettä, pakettihakemiston osoitetta tai paikallista polkua. Tallenna aineistot uudelleen,
kun muutat seuraavaa: `lanes.json` tai vaatimustiedostoa:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Toista ilman pipiä tai verkkoyhteyttä:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Testiaineisto on vanhentunut, kun vaatimuslistan rivit, Python-versio,
alusta tai ympäristöehtojen ohitukset ovat muuttuneet. Tarkistin ilmoittaa tästä
arvaamisen sijaan.

## Suorita testit

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testit eivät tarvitse verkkoyhteyttä. Ne myös tarkistavat, ettei mikään mukana toimitettu tiedosto sisällä URL-osoitetta,
latauslinkkiä, tiedoston tiivistettä tai paikallista polkua.

## Mitä tarkistin ei voi kertoa

- **Conda-paketit.** `pytorch`, `torchvision` ja `opencv` conda-tiedostoissa
  eivät ole pip-paketteja eikä niitä tarkisteta. Joukko
  `conda-pins-proxy` kysyy pipiltä vain samoista versiokiinnityksistä
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` ja niin edelleen). Conda-
  koosteet ovat erillisiä, joten pidä tätä joukkoa vihjeenä, älä todisteena.
- **Toimiiko koodi.** Joukko, jonka riippuvuudet ratkeavat, voi silti epäonnistua tuonti- tai
  suoritusaikana. Käytä komentoa `etc/notebook-tests` muistikirjojen suorittamiseen.
- **Pakettien todellinen saatavuus.** Tulos kuvaa pakettihakemistoa, jota pip on
  määritetty käyttämään. Toisessa pakettihakemistossa voi olla uudempi wheel-paketti, ja pakettihakemisto
  voi olla julkista rekisteriä jäljessä.
- **Julkinen CI.** GitHubin ylläpitämät ajurit käyttävät julkista rekisteriä. Onnistunut ajo
  siellä osoittaa, mitä julkinen rekisteri tarjoaa. Se ei todista, että oman koneesi
  pakettihakemisto tarjoaa samat tiedostot.
- **Gitistä asennettavat paketit.** URL-osoitteita tai polkuja sisältävät vaatimuslistan rivit
  hylätään tarkoituksella, jotta vaatimustiedosto ei voi ohjata tarkistinta toiseen pakettihakemistoon.

Jos keskeytät ajon, poista sen jälkeensä jättämä `.compat-check-work` -kansio
tai valitse toinen sijainti valitsimella `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->