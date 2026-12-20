# Osallistuminen AI for Beginners -projektiin

Kiitos, että autat uusia oppijoita. Voit parantaa oppituntia, korjata muistikirjan tai linkin tai selkeyttää selitystä. Tässä oppaassa kerrotaan, miten ehdotat muutosta ja mitä arvioijat tarkastelevat. Tekoälyn koodausagenttien tulee myös noudattaa ohjeita tiedostossa [AGENTS.md](./AGENTS.md).

## Ennen aloittamista

**Avustajan lisenssisopimus (CLA).** Useimmat kontribuutiot edellyttävät CLA-sopimusta, jossa vahvistat, että sinulla on oikeus luovuttaa meille kontribuutiosi käyttöoikeudet ja että luovutat ne meille. Lisätietoja saat osoitteesta <https://cla.opensource.microsoft.com>. Kun avaat pull requestin, botti tarkistaa, tarvitseeko sinun allekirjoittaa sopimus, ja kertoo, miten toimia. Allekirjoitus tarvitaan vain kerran kaikissa Microsoftin CLA-sopimusta käyttävissä tietovarastoissa.

**Toimintaohjeet.** Tämä projekti noudattaa [Microsoftin avoimen lähdekoodin toimintaohjeita](./CODE_OF_CONDUCT.md). Lähetä kysymykset tai huolenaiheet osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Kysymykset ja apu.** Katso [SUPPORT.md](./SUPPORT.md). Ilmoita tietoturvahaavoittuvuudesta yksityisesti, kuten tiedostossa [SECURITY.md](./SECURITY.md) kuvataan. Älä avaa siitä julkista issuea.

## Käännökset luodaan automaattisesti

> **Älä muokkaa käännettyjä tiedostoja.** Kaikki käännökset tehdään automaattisesti [Microsoft Co-op Translatorin](https://github.com/Azure/co-op-translator) avulla englanninkielisestä lähteestä. Käännösten manuaalisia muutoksia ei hyväksytä, ja kääntäjä korvaa ne.

- Älä lisää, muokkaa, nimeä uudelleen tai poista mitään tiedostossa `translations/`, `translated_images/` tai missään muussa samannimisessä kansiossa `translations`.
- Jos haluat korjata kaikissa kielissä esiintyvän virheen, korjaa tämän tietovaraston englanninkielinen tiedosto. Käännökset päivittyvät automaattisesti.
- Jos haluat ilmoittaa yhden kielen ongelmasta, kuten virheellisestä sanamuodosta, rikkoutuneesta muotoilusta tai kääntämättömästä tekstistä, tai pyytää uutta kieltä, avaa issue kohteessa [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Käännettyjä tiedostoja muuttava pull request suljetaan, ja sen yhteydessä viitataan tähän osioon.

Lisätietoja on tiedostossa [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Mitä voit tehdä

Hyviä kontribuutioita ovat:

- Kirjoitus- ja kielioppivirheiden sekä rikkoutuneiden tai siirtyneiden linkkien korjaaminen.
- Sellaisen koodin korjaaminen, joka ei enää toimi kirjastomuutoksen, käytöstä poistetun mallin tai siirtyneen aineiston vuoksi.
- Käsitteen selkeämpi selittäminen tai vaihtoehtoisen tekstin, kuvaavien linkkitekstien ja kuvatekstien lisääminen.
- Ota työn alle aihe luettelosta ”Looking for Contributions” tiedostossa [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Avaa issue ja odota ylläpitäjän vastausta ennen kuin aloitat uuden oppitunnin tai projektin, uuden riippuvuuden tai työkalun, sivustoon, koontiin tai CI:hin tehtävän muutoksen tai useita oppitunteja kattavan uudelleenkirjoituksen.

## Ohjeet

### Pidä muutos pienenä ja kerro, miksi teet sen

Tee yhdessä pull requestissa yksi looginen muutos. Kerro, mitä muuttui ja miksi (”linkki palautti 404-virheen”, ”muistikirja ei toiminut nykyisellä Keras-versiolla”). Arvioijat lukevat ensin kuvauksen. Linkitä siihen liittyvään issueen.

### Varmista, että koodi toimii

Suorita jokainen muuttamasi muistikirja tai skripti alusta loppuun puhtaassa ympäristössä ja kerro pull requestissa, mitä suoritit. Käytä Python 3.11- tai 3.12-versiota (katso [troubleshoot.md](./troubleshoot.md)). Merkitse jokainen tarkistus `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` tai `NOT RUN`, ilmoita komento ja ympäristö äläkä esitä pikakoetta täysajona. [AGENTS.md](./AGENTS.md) määrittää merkinnät, ja [etc/notebook-tests](./etc/notebook-tests/README.md) voi suorittaa muistikirjan ja tallentaa todisteet.

### Käytä ajantasaisia ja tuettuja malleja

Mikään malliesimerkissä, harjoituksessa tai laboratoriossa oppijaa käyttämään pyydetty malli ei saa olla vanhentunut, käytöstä poistettu, legacy-tilassa tai esiversiossa. Ihannetapauksessa mallin julkaistua saatavuutta on jäljellä vähintään kuusi kuukautta.

Jos löydät vanhentuneen mallin, korvaa se. Suorita sitten uudelleen ja korjaa kaikki sitä käyttäneet koodiesimerkit ja harjoitukset sekä päivitä siihen viittaavat tekstit, tulosteet, kuvakaappaukset ja tietovisakysymykset. Suorita [mallien esivalmistelu](./etc/model-preflight/README.md) ja liitä sen raportti pull requestiin. Historialliset maininnat, kuten ”GPT-3 ilmestyi vuonna 2020”, säilyttävät alkuperäiset nimet. Täydelliset säännöt ovat tiedostossa [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Lukitse ja synkronoi riippuvuudet

Lukitse paketit julkisissa rekistereissä täsmällisiin versioihin (PyPI ja npm). Pidä tiedostot `requirements.txt` ja `.devcontainer/requirements.txt` samanlaisina. Binderillä on oma `binder/requirements.txt`. Selitä kaikki uudet riippuvuudet pull requestissa äläkä koskaan tallenna tunnistetietoja tai yksityisiä pakettivarastojen URL-osoitteita.

### Tietovisat

Muokkaa englanninkielistä tietovisan lähdetiedostoa, `etc/quiz-src/questions-en.txt`. Älä muokkaa luotua JSON-tiedostoa tiedostossa `etc/quiz-app/src/assets/translations/`. Kerro pull requestissa, että tietovisan lähdetiedosto muuttui, jotta ylläpitäjä voi luoda JSON-tiedoston uudelleen. Ennen kuin muutat tietovis sovellusta, suorita `npm run lint` hakemistossa `etc/quiz-app`.

### Linkit, kuvat ja saavutettavuus

Käytä tietovaraston sisäisiä suhteellisia linkkejä ja kuvaavia linkkitekstejä. Tarkista, että jokainen lisäämäsi tai säilyttämäsi linkki toimii edelleen. Lisää jokaiseen kuvaan vaihtoehtoinen teksti, joka kertoo, mitä kuvassa näkyy.

### Ei salaisuuksia tai henkilötietoja

Älä tallenna avaimia, tunnuksia, päätepisteitä, henkilötietoja tai yksityisiä pakettivarastojen URL-osoitteita. Tarkista myös, etteivät muistikirjojen tulosteet sisällä niitä.

## Pull requestin tarkistuslista

Sama luettelo on [pull request -mallissa](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Yksi looginen muutos, ja kuvauksessa kerrotaan, miksi se tehtiin.
- [ ] Vain englanninkielisiä tiedostoja. Ei muutoksia kansioon `translations/`, `translated_images/` tai mihinkään muuhun samannimiseen kansioon `translations`.
- [ ] Suoritin kaikki muuttamani muistikirjat tai skriptit ja kerroin, mikä suoritettiin ja mikä ei.
- [ ] Kaikki muutetuissa esimerkeissä käytetyt mallit ovat ajantasaisia. Jos korvasin mallin, suoritin uudelleen kaiken, missä sitä käytettiin, ja liitin mukaan esivalmisteluraportin.
- [ ] Linkit toimivat, ja kuvilla on vaihtoehtoiset tekstit.
- [ ] Riippuvuudet on lukittu, ja kaksi requirements-tiedostoa vastaavat toisiaan.
- [ ] Ei salaisuuksia, päätepisteitä tai henkilötietoja.
- [ ] Lisäsin rivin tiedostoon [changelog.md](./changelog.md) jos oppijat huomaavat muutoksen.

## Toimituksellinen rajaus ja kolmansien osapuolten tuotteet

Tällä kurssilla opetetaan käsitteitä, ei tuotteita. Oppitunnilla mainitaan työkalu, kirjasto, malli tai palvelu, kun se auttaa oppijoita ymmärtämään käsitteen tai tekemään harjoituksen, ja siihen linkitetään viralliset ohjeet. Tuotetta, palvelua, kurssia, uutiskirjettä tai henkilökohtaista projektia mainostavat pull requestit eivät kuulu kurssin rajaukseen, jos oppitunti ei niitä tarvitse, ellei ylläpitäjä ole ensin hyväksynyt niitä issuen yhteydessä. Älä lisää kumppanuus- tai seurant linkkejä.

## Arviointi ja automaattiset tarkistukset

Ylläpitäjä arvioi jokaisen pull requestin. Automaattisiin tarkistuksiin kuuluvat CodeQL, muistikirjojen tietoturvatarkistus sekä tietovisasovelluksen tietoturva- ja selain testit. Dependabot ehdottaa riippuvuuksien päivityksiä. Muutokset kohteessa `.github/`, sekä tiedostoihin `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` ja `CODE_OF_CONDUCT.md`, edellyttävät aina ylläpitäjän arviointia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->