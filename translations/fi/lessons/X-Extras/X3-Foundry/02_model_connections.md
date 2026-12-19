# Malliyhteydet: natiivi käyttöönotto vai yhteys toiseen malliin?

> **Vahvistettu reaaliaikaisesti Foundry-projektissa, jossa on GlobalStandard gpt-5.4-mini-käyttöönotto, 2026-12-11**, vain osan B osalta: luettelointiskripti suoritettiin kerran oikeasti. **Ei vahvistettu reaaliaikaisesti:** Osa A (ohjaajan opas ja portaalin vaiheet), todellinen projektin yhteys ja Foundry User ainoana roolina. Katso [README.md](README.md) koko lisäosasta ja tämän oppaan lopusta, mitä ei ole vahvistettu.

Tervetuloa! Jokainen tämän kansion harjoitus lähettää tekstiä **mallille** joka toimii pilvessä. Koodisi ei koskaan sano ”käytä tätä mallitiedostoa”. Se nimeää jotakin, joka on olemassa Foundry-projektissasi, ja projekti hoitaa loput. Tässä oppaassa selitetään kaksi erilaista nimeä, joita voit käyttää, ja autetaan päättämään, kumpi sopii turvallisesti opetustilanteeseen.

Tässä on kaksi osaa:

* **Osa A** on tarkoitettu *ohjaajalle*: eli henkilölle, joka valmistelee Foundry-projektin ja päättää, mitä malleja kurssilla saa käyttää.
* **Osa B** on tarkoitettu *oppijalle*: lyhyeen, **vain luku -muotoiseen** harjoitukseen. Siinä luetellaan, mitä projektisi sisältää, jotta osaat erottaa nämä kaksi nimityyppiä toisistaan. Se ei muuta mitään.

Voit lukea osan B tekemättä osaa A, eikä sinun tarvitse suorittaa mitään skriptiä oppiaksesi tältä sivulta.

## Kaksi tapaa, joilla malli päätyy koodiisi

Muutamia tässä oppaassa käytettyjä sanoja:

| Sana | Merkitys tässä oppaassa |
|---|---|
| **käyttöönotto** | nimetty, käyttövalmis mallikopio projektisi Foundry-resurssissa. Koodisi käyttää käyttöönoton *nimeä*, jonka joku on valinnut, ei mallin omaa nimeä |
| **yhteys** | projektiisi tallennettu linkki johonkin sen ulkopuoliseen, esimerkiksi malliin, joka on jo otettu käyttöön toisessa Foundry-resurssissa, Azure OpenAI -resurssissa tai yhdyskäytävän takana. Projekti tallentaa osoitteen ja kirjautumistiedot, joten koodisi ei |
| **laajuus** | ketkä voivat käyttää yhteyttä: vain yksi projekti (*projektikohtainen laajuus*)tai jokainen saman resurssin projekti (*resurssikohtainen laajuus*) |
| **taustajärjestelmä** | palvelu, joka todella suorittaa mallin nimityksen takana |
| **yhdyskäytävä** | palvelu, joka on yhden tai useamman taustajärjestelmän edessä ja tarjoaa niille yhden osoitteen. Azure API Management on yksi esimerkki |
| **alias** | nimi, jonka yhdyskäytävä antaa reitittämälleen mallille. Yhdyskäytävä päättää aliaksen takana, mikä taustajärjestelmä vastaa |
| **hallittu identiteetti** | identiteetti, jonka Azure antaa projektillesi, jotta se voi kutsua muita Azure-palveluita ilman salasanaa tai avainta |
| **vain luku** | lukee tietoja eikä muuta mitään |

Tässä lisäosassa esitellään rinnakkain kaksi tapaa:

| | Natiivi käyttöönotto | Projektin yhteys |
|---|---|---|
| Mikä se on | projektisi Foundry-resurssiin käyttöönotettu malli | yhteys muualla jo käyttöönotettuun malliin |
| Mitä määrität kohdassa `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Yhdyskäytävässä `<model-name>` on yhteydelle valittu alias |
| `01_first_response.py` | hakee käyttöönoton tiedot (vain luku), tulostaa sen mallin, version ja käyttöönottotyypin ja esittää sitten yhden kysymyksen | tulostaa huomautuksen, ohittaa haun ja esittää silti kysymyksen. Jos palvelu kieltäytyy, skripti pysähtyy ja näyttää vastauksen |
| `03_prompt_agent.py` ja `04_agent_framework.py` | tallentaa nimen agenttiin ja lukee sen takaisin: ”käyttää mallin käyttöönottoa ’…’” | tallentaa viitteen ja lukee sen takaisin: ”käyttää projektin yhteyttä ’…’” (malli ’…’)" |
| Kuka vastaa mallin koko elinkaaresta | Foundry-resurssisi omistaja | kohteen omistaja, joka voi olla toinen henkilö tai tiimi |
| Mikä voi muuttua ilman, että teet mitään | kiintiö ja mallin käytöstäpoistopäivä | nämä kaksi sekä kierrätetty avain, peruttu käyttöoikeus, poistettu käyttöönotto tai alias, joka osoittaa nyt toiseen malliin |

Learn kutsuu toista tapaa *yhdistetyksi malliksi* (aiemmin käytettiin nimitystä *järjestelmänvalvojan yhdistämä malli*). On olemassa myös muunlaisia yhteyksiä, kuten yhteys hakupalveluun, mutta niillä ei ole mitään tekemistä tämän oppaan kanssa.

## Osa A: Ohjaajan opas

Lue tämä osa ennen kuin pyydät kurssilaisia käyttämään yhteyttä. Jos haluat käyttää vain natiivia tapaa, siirry osaan B.

### A1. Aloita natiivista käyttöönotosta

Käytä natiivia käyttöönottoa, ellei sinulla ole syytä toimia toisin. Yhteyden aiheuttama lisätyö kannattaa, kun tarvitsemasi malli on *jo* käyttöönotettu muualla, esimerkiksi organisaatiosi jo käyttämässä Azure OpenAI -resurssissa tai organisaatiosi hallitseman yhdyskäytävän takana. Natiivi käyttöönotto on yksinkertaisempi, ja hallitset sen koko elinkaarta.

### A2. Luo yhteys (Vain ohjaajille)

**Oppijan skripti ei saa koskaan luoda tai muuttaa yhteyttä**, eikä luokan muistikirja saa koskaan määrittää jaettua infrastruktuuria. Yhteydet kuuluvat projektista ja kohteesta vastaaville henkilöille. Luo yhteys Foundry-portaalissa (valikkojen nimet muuttuvat, joten katso References-osassa olevaa Learn-sivua, jos nimet ovat erilaiset):

1. Kirjaudu sisään osoitteessa <https://ai.azure.com> ja varmista, että **New Foundry** -valinta on käytössä.
2. Avaa projektisi ja valitse **Connections**. (**Models > Connections** näyttää malliyhteydet.)
3. Valitse **Add connection**, ja sitten **Model**.
4. Valitse lähde. Kurssia varten **Microsoft Foundry**, **Azure OpenAI** ja **AI Gateway** ovat tämän oppaan käsittelemät lähteet. Lähde **OpenAI** – (OpenAI-yhteensopiva osoite sekä avain) – ja lähde **Serverless Model (preview)** eivät ole tässä oletusvalintoja.
5. Valitse **pienin tarvittava laajuus**. Käytä *projektikohtaista laajuutta*, jotta vain kurssin projekti voi käyttää yhteyttä. Resurssikohtainen *laajuinen* yhteys on käytettävissä kaikissa kyseisen resurssin projekteissa, joihin voi kuulua muita kursseja.
6. Valitse **vain ne mallit tai aliakset, joita kurssi tarvitsee.** Learn pyytää valitsemaan ”vähintään yhden mallin tai aliaksen, joka tukee agenttisi protokollaa ja työkaluja”. Tässä lisäosassa tämä tarkoittaa Responses-protokollaa ja työkalun (funktion) kutsumista.
7. Anna projektisi hallitulle identiteetille käyttöoikeus kohteeseen. Pyydä kohteen omistajalta **vähimmät oikeudet sisältävää roolia, joka sallii vain mallin kutsumisen**, ei koskaan Owner- tai Contributor-roolia. Learn-sivu ei nimeä tähän vaiheeseen roolia, joten tämä opaskaan ei tee niin.

Jos voit valita, suosi Microsoft Entra ID:tä (projektin hallittua identiteettiä) avaimen sijaan. Avain ohittaa roolitarkistukset ja on yksi suojattava salaisuus lisää. Jos yhteys sisältää avaimen, jätä se paikalleen: älä kopioi sitä skriptiin, muistikirjaan, `.env` tiedostoon tai tähän tietovarastoon.

### A3. Päätä, hyväksytkö yhteyden

Tarkista jokainen rivi. Jos jokin tarkistus epäonnistuu, **hylkää yhteys**.

| Tarkistus | Hylkää yhteys, kun | Miten saat asian selville |
|---|---|---|
| Laajuus | se on kurssia laajempi (resurssikohtaista yhteyttä voivat käyttää muutkin resurssin projektit)tai se on eri projektissa kuin oppijoiden projekti | portaali näyttää laajuuden. Avaa yhteys oppijoiden projektista |
| Kohde | projekti ei saa yhteyttä kohteeseen tai kohteen omistaja ei ole antanut hallitulle identiteetille käyttöoikeutta | A4:n testikehote epäonnistuu kirjautumis-, käyttöoikeus- tai ei löydy -vastaukseen. Älä ”korjaa” ongelmaa avaimella, jota sinulle ei ole annettu |
| Protokolla | valittu malli tai alias ei tue **Responses** -protokollaa, jota harjoituksissa käytetään, tai työkalujen kutsumista | Learnin oma tarkistus: lähetä peruskehote ja testaa sitten työkalujen kutsumista (A4). Yhdyskäytävän perusosoitteen lopussa on `/openai/v1`, eikä polussa ole käyttöönoton nimeä eikä `api-version` |
| Taustajärjestelmä | et pysty nimeämään sen takana olevaa todellista mallia, versiota ja aluetta tai sen omistaja ei lupaa pitää sitä saatavilla vähintään kuusi kuukautta kurssin jälkeen | kysy asiasta kirjallisesti kohteen omistajalta. Alias tai kierrätettävä avain voi muuttaa vastauksen sisältävää mallia ilman, että projektissasi muuttuu mikään |
| Reititys | yhdyskäytävä valitsee taustajärjestelmän puolestasi (läpinäkymätön reititys) tai siirtyy virhetilanteessa toiseen malliin | pyydä reitityssäännöt. Jos jokin taustajärjestelmä, jonka käyttöä et voi sulkea pois, on mahdollinen, hylkää yhteys |
| Arvioija | lisäät **mallipohjaisen arvioijan** (mallin, joka pisteyttää toisen mallin vastauksia) arviointiharjoitukseen, ja siihen pääsee yhteydellä, joka ei läpäise näitä tarkistuksia | tämän lisäosan oma pisteytys on tavallista Python-koodia (tarkka vastaavuus) eikä arvioijaa tarvita. Jos lisäät sellaisen, sen on pysyttävä saatavilla samat kuusi kuukautta kuin arvioitavan mallin |
| Ominaisuudet | harjoituksen vaihe tarvitsee agentin muistia, suojakaiteita, Foundry IQ:ta, agentin optimointia, synteettisen datan luontia, reaaliaikaista ääntä tai näköön perustuvaa päätösmallia | Learn luettelee nämä yhdistettyjen mallien kanssa tukemattomiksi. Älä sisällytä niitä kurssille |

> **Pelkkä onnistunut yhteys ei tarkoita, että malli olisi hyväksytty.** Yhteys osoittaa, että projektisi pystyy tavoittamaan jonkin kohteen. Se ei kerro, mikä malli vastaa, onko kyseinen malli olemassa vielä kuuden kuukauden kuluttua, kuka maksaa sen käytöstä tai mitä kiintiötä sovelletaan. Tässä oppaassa ei tarkistettu, miten yhdistetyn mallin käytöstä veloitetaan, joten kysy asiaa kohteen omistajalta.

### A4. Testaa ensin yksi kehote ja sitten työkalu erikseen

Määritä kaksi ympäristömuuttujaa kohdan [README.md](README.md)vaiheen 3 mukaisesti, mutta käytä mallina yhteyden viitettä:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Tarkastele tulostetta kahdessa erillisessä osassa:

1. **Yksi kehote.** Rivi `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` osoittaa, että agentti tallensi viitteesi ja projekti palautti sen. Seuraavilla riveillä näkyy nimetty kysymys, esimerkiksi `The agent answered 'setup', which counts as: setup`. Tämä on yksi yhteyden kautta saatu vastaus kehotteeseen.
2. **Työkalusopimus.** Rivit `Tool call: lookup_lesson(...)` ja `The answer contains the lesson path the tool returned: yes` osoittavat, että malli pyysi funktiota, koodisi tarkisti argumentit ja suoritti funktion ja malli käytti tulosta. Malli voi vastata tavalliseen kehotteeseen mutta silti epäonnistua työkalukutsuissa, joten tämä on erillinen tarkistus.

Jos jompikumpi osa epäonnistuu, yhteys ei ole valmis kurssia varten. Skripti lähettää noin kolme mallipyyntöä. Learn ehdottaa samoihin kahteen tarkistukseen myös portaalin Agent Playgroundia.

### A5. Jos jokin epäonnistuu, pysähdy

Skriptit tulostavat yhden lyhyen viestin ja pysähtyvät. Viestin lopussa lukee ”Muita malleja, yhteyksiä tai päätepisteitä ei kokeiltu.” Toimi samoin: korjaa yhteys tai valitse toinen hyväksytty tapa ja kerro siitä oppijoille. Älä koskaan:

* ohjaa skriptiä suoraan taustajärjestelmän osoitteeseen, sillä se kiertää yhdyskäytävän ja kaiken sen valvonnan;
* kopioi kohteen avainta skriptiin, muistikirjaan tai ympäristömuuttujaan;
* välitä oppijan omaa kirjautumistunnusta yhdistetylle mallille tai yhdyskäytävälle (Learn varoittaa tästä käyttäjän puolesta toimivien työkalujen kohdalla, eikä mikään tämän oppaan skripteistä tee niin);
* anna koodin hiljaisesti kokeilla toista mallia, jos yksi epäonnistuu.

Ei ole tarkistettu, mitä todellinen palvelu palauttaa poistetusta tai saavuttamattomasta yhteydestä. Skriptit antavat virhekoodeille 400, 401, 403, 404 ja 429 täsmällisen vihjeen, ja kaikille muille HTTP-tilakoodeille viestin ”Palvelu vastasi HTTP-koodilla …” sekä saman lopetuslauseen.

### A6. Yhdyskäytävät ja Bring-Your-Own-Model: vain ohjaajan laajennuksia

Yhdyskäytävä tai **oman mallin tuominen** (eli jonkun muun ylläpitämän mallin käyttäminen), ei kuulu oppijan toimintapolkuun. Jos lisäät sellaisen:

* **Selvitä kaikki mahdolliset taustajärjestelmät** joita yhdyskäytävä voi käyttää: niiden malli, versio ja alue, Responses-protokollan tuki sekä työkalukutsujen tuki. Hylkää läpinäkymätön reititys, automaattinen varajärjestelmään siirtyminen sekä kaikki aliakset, joita et pysty yhdistämään nimettyyn taustajärjestelmään.
* Lähetä yhdyskäytävän koko ajonaikainen osoite, älä koskaan taustajärjestelmän osoitetta. Responses-protokollaa varten Learn kehottaa käyttämään perusosoitetta, jonka lopussa on `/openai/v1`, ilman käyttöönoton nimeä polussa ja ilman `api-version`.
* Pidä **Serverless Model** -yhteydet, jotka ovat esikatselussa, poissa kurssilta, ellei tiimisi ole hyväksynyt kyseistä riskiä.
* Älä rakenna harjoituksia ominaisuuden varaan, jota yhdistetyt mallit eivät tue (katso A3:n viimeinen rivi).

### A7. Kirjattavat tiedot

Pidä lyhyt kirjanpito **tietovaraston ulkopuolella**: päiväys ja projektin nimi (ei sen päätepistettä), yhteyden nimi, lähde ja laajuus, kohteen omistaja, taustajärjestelmän malli, versio ja alue *omistajan ilmoittamassa muodossa*, käytöstäpoistopäivä, testaamasi protokolla, tuloste komennosta `03_prompt_agent.py`sekä se, mitä et tarkistanut. Älä koskaan kirjaa avaimia, tunnuksia, päätepisteitä, vuokraajan tai tilauksen tunnuksia tai oppijoiden oikeita viestejä.

## Osa B: Oppijan harjoitus (Vain luku)

Tässä harjoituksessa luettelet, mitä projektisi sisältää, ja selvität, mitkä mallit ovat *natiiveja* ja mitkä ovat käytettävissä *yhteyden kautta*. Tarvitset kohdan [README.md](README.md)vaiheiden 1–3 mukaiset asetukset (paketit, kirjautumisen ja ympäristömuuttujat). Tämä skripti lukee vain tietoja `FOUNDRY_PROJECT_ENDPOINT`, joten se toimii, vaikka et olisi vielä valinnut käyttöönottoa.

### B1. Tallenna skripti

Tallenna tämä nimellä `list_models.py` tähän kansioon, tiedoston `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Sanoiksi puettuna komentosarja kirjautuu sisään käyttäen `DefaultAzureCredential` (omaa `az login` istuntoasi), avaa projektisi ja tekee kaksi **luku** pyyntöä: yhden käyttöönottoja ja toisen yhteyksiä varten. Kumpikin luettelo on omassa `try`tiedostossaan, joten näet toisen, vaikka toisen lukeminen ei olisi sallittua. Komentosarja tulostaa yhteyksien nimet ja tyypit sekä *ei mitään muuta niistä*: Yhteyden osoite, tunnistetiedot ja metatiedot voivat sisältää salaisuuksia, eikä komentosarja koskaan pyydä palvelulta tunnistetietoja.

Ajoimme tämän komentosarjan kerran oikeaa projektia vasten. Se lähetti kaksi `GET` pyyntöä ja tulosti molemmat luettelot. Offline-testit ajavat sen myös valepalvelua vasten ja tarkistavat, että se lähettää vain `GET` pyyntöä eikä koskaan tulosta salaisuuksia.

### B2. Suorita komentosarja

```powershell
python list_models.py
```

Alla oleva tuloste on peräisin kohteen `tests/`offline-valepalvelusta. Nimet on keksitty testiä varten, eivätkä ne ole oikeasta projektista. Oikeassa ajossa todellisessa luettelossa oli samat sarakkeet: yksi natiivi käyttöönotto, jossa oli sen malli, versio ja `GlobalStandard` tyyppi, sekä tyhjä yhteysluettelo.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Tulosteen lukeminen

* **nimi** on arvo, jonka koodisi asettaa kohteeseen `FOUNDRY_MODEL_DEPLOYMENT` natiivia käyttöönottoa varten.
* **malli** ja **versio** kertovat, mitä projektisi mukaan kyseisen nimen takana on. `not reported` tarkoittaa, ettei projekti ilmoittanut arvoa, mikä ei ole sama asia kuin ”ei mitään”.
* **käyttöönoton tyyppi** kertoo, miten käyttöönotto on isännöity ja miten siitä laskutetaan. `Standard` ja `GlobalStandard` ovat esimerkkejä.
* **yhteys** on `none (native)` natiivin käyttöönoton kohdalla. Nimi tarkoittaa, että käyttöönotto tulee kyseisen yhteyden kautta.
* **Yhteydet** näyttävät vain nimen ja tyypin. Luettelosta ei näe, mitä malleja yhteys tarjoaa. Kysy opettajaltasi tai avaa portaalissa **Mallit > Yhteydet** .

Kaksi tulosta ovat kelvollisia eivätkä virheitä:

* `could not list: Sign-in or permission problem ...` tarkoittaa, ettei roolillasi ehkä ole oikeutta lukea kyseistä luetteloa. Kirjoita alla olevaan taulukkoon ”ei sallittu” ja jatka eteenpäin. (Molemmat luettelot toimivat oikeassa ajossamme, mutta tilillä oli Foundry User -roolia laajemmat oikeudet, joten sitä EI OLE VAHVISTETTU, millä rooleilla käyttöönottoja tai yhteyksiä voi luetella.)
* Tyhjä yhteysluettelo tarkoittaa, ettei projektissasi ole yhteyksiä.

Jokainen palveluvirhe, jonka nämä komentosarjat selittävät, päättyy lauseeseen `No other model, connection or endpoint was tried.` Joissakin näistä viesteistä mainitaan `FOUNDRY_MODEL_DEPLOYMENT`, jota tämä komentosarja ei käytä. Ohita se tässä.

### B4. Täytä taulukko ja vastaa kysymyksiin

Kopioi tämä taulukko ja täytä yksi rivi kutakin näkemääsi käyttöönottoa kohti:

| Nimi | Natiivi vai yhteyden kautta? | Mitä asettaisin kohteeseen `FOUNDRY_MODEL_DEPLOYMENT` | Kuka omistaa mallin? |
|---|---|---|---|
| | | | |

Vastaa sitten omin sanoin:

1. Mitkä käyttöönotot ovat natiiveja, ja mistä sen voi päätellä?
2. Nimeääkö jokin käyttöönotto yhteyden? Mitä se kertoo siitä, missä sen malli suoritetaan?
3. Minkä tarkan merkkijonon asettaisit kummallekin polulle kohteeseen `FOUNDRY_MODEL_DEPLOYMENT`, ja mistä saisit kummankin osan?
4. Kuka omistaa yhteyden takana olevan mallin? Nimeä kaksi asiaa, joita omistaja voi tehdä niin, ettet huomaa niitä omalta puoleltasi.

### B5. Ennusta, älä suorita

Asetat `FOUNDRY_MODEL_DEPLOYMENT` yhteysviitteeksi ja suoritat sitten `01_first_response.py`. Mitä komentosarja tulostaa *ennen* kehotteen lähettämistä? Minkä pyynnön se **ei** lähetä? Mitä tapahtuu, jos palvelu hylkää viitteen? Kirjoita ennusteesi muistiin ja tarkista se sitten vastausavaimesta.

### Vastausavain opettajille

| Kysymys | Vastaus |
|---|---|
| B4.1 | Rivit, joiden yhteyssarakkeessa lukee `none (native)` |
| B4.2 | Nimetty yhteys tarkoittaa, että käyttöönotto tulee kyseisen yhteyden kautta, joten malli suoritetaan kohteessa eikä omassa resurssissasi. Tyhjä tulos ei todista mitään: emme ole varmistaneet, luetteleeko palvelu yhteyden kautta käytettävät mallit tällä tavalla |
| B4.3 | Natiivi: `<your-deployment-name>`. Yhteyden kautta: `<connection-name>/<model-name>`. Mallin nimi tai yhdyskäytävän alias saadaan opettajalta tai portaalin kohdasta **Mallit > Yhteydet** , koska luettelosta ei käy ilmi mallin nimi |
| B4.4 | Kohteen omistaja. Hän voisi poistaa käyttöönoton, vaihtaa avaimen, peruuttaa projektin käyttöoikeuden, ohjata aliaksen toiseen malliin tai poistaa mallin käytöstä. Hylätty pyyntö näkyy virheenä, mutta aliaksen vaihtumista hiljaisesti osoittamaan toiseen malliin ei huomaa. Siksi A3:ssa pyydetään vahvistamaan taustajärjestelmä kirjallisesti |
| B5 | Se tulostaa huomautuksen ”`FOUNDRY_MODEL_DEPLOYMENT` näyttää projektin yhteydeltä ('<connection-name>/<model-name>'), ei käyttöönoton nimeltä, joten komentosarja ei hae sitä ...”. Se lähettää **ei yhtään** käyttöönoton hakupyyntöä. Sen jälkeen se lähettää kehotteen käyttäen viitettä mallina. Jos palvelu hylkää sen, komentosarja tulostaa selitetyn virheen ja pysähtyy sekä ilmoittaa, ettei muita malleja, yhteyksiä tai päätepisteitä kokeiltu. Oikeassa ajossamme keksitty viite hylättiin HTTP 400 -virheellä (yhteyttä ei löydy), mikä osoittaa, että palvelu lukee kauttaviivaa edeltävän osan yhteyden nimeksi. Oikeaa yhteyttä ei testattu |

## Mitä tässä oppaassa ei varmistettu

| Ei varmistettu | Miksi sillä on merkitystä |
|---|---|
| Se, hyväksyykö Responses-reitti projektin päätepisteessä oikean `<connection-name>/<model-name>` kun sitä kutsutaan suoraan (`01_first_response.py`) | Projektissamme ei ollut yhteyttä. Keksitty viite tulkittiin yhteyden nimeksi ja hylättiin virheellä (HTTP 400), sekä tällä suoralla reitillä että agenttia kutsuttaessa (`03_prompt_agent.py`). `03_prompt_agent.py` ja `04_agent_framework.py` viitteen tallentaminen agenttiin, joka on dokumentoitu käyttötapa |
| Se, ilmoittaako yhteyden kautta tuleva käyttöönotto luettelossa yhteytensä nimen | SDK:ssa on `connection_name` kenttä, mutta näkemässämme oikeassa luettelossa ei ollut yhteyden kautta tulevaa käyttöönottoa |
| Poistetun tai saavuttamattoman yhteyden todellinen tilakoodi | Keksitty yhteys aiheutti HTTP 400 -virheen. Komentosarjat käsittelevät turvallisesti tilanteen, jossa oikea yhteys on poistettu tai siihen ei saada yhteyttä, mutta tarkka virheilmoitus voi olla erilainen |
| Millä rooleilla voi luetella käyttöönottoja ja yhteyksiä | Osa B saattaa näyttää `could not list` |
| Miten yhteyden kautta käytettävän mallin käyttö laskutetaan ja mitä kiintiötä sovelletaan | kysy kohteen omistajalta |
| Minkä roolin kohde vaatii projektin hallitulta identiteetiltä | Learn-sivulla ei nimetä roolia |

## Lähteet

* [Yhteyden kautta käytettävät mallit agenteille (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundryn roolipohjainen käyttöoikeuksien hallinta (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Mallien käytöstä poistamisen aikataulu (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Käytettävä SDK ja päätepiste (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Takaisin lisäosan README-tiedostoon](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->