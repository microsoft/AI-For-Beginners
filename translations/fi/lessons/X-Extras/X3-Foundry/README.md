# Microsoft Foundryn käyttö pilvessä (Valinnainen lisäosa)

> **Testattu live-ympäristössä Foundry-projektia ja GlobalStandard gpt-5.4-mini -käyttöönottoa käyttäen 11.12.2026**, vain natiivilla käyttöönotolla. **Ei testattu live-ympäristössä:** projektin yhteydet, muut mallit, Foundry User ainoana roolina, HTTP 429 -rajoitukset, virheelliset työkalun argumentit ja muut järjestelmät kuin Windows ja Python 3.13 (katso [Mitä testasimme ja mitä emme](#what-we-tested-and-what-we-did-not)).
>
> **Tämä lisäosa edellyttää Azure-tilausta, ja siitä voi aiheutua kuluja** (katso [Kustannukset](#cost)). Jos sinulla ei ole tilausta, aloita [Foundry Localista](../X2-FoundryLocal/README.md), joka suorittaa mallin omalla tietokoneellasi ilman tiliä.

Tervetuloa! Suurimmassa osassa kurssia koodisi suoritetaan omalla tietokoneellasi. Tässä valinnaisessa lisäosassa näytetään, mikä muuttuu, kun malli suoritetaan **pilvessä**, sinun tai opettajasi omassa **Microsoft Foundry -projektissa** . Lähetät ensimmäisen pyynnön, opit, miten mallit saavat yhteyden projektiin, luot pienen **kehotteen agentin**, ja ajat sitten samat 20 luokittelukysymystä kahden **Microsoft Agent Frameworkin**, reitin kautta, jotta voit verrata niitä yhden kiinteän arviointiperusteen avulla.

Mikään muu oppitunti ei riipu tästä, joten voit ohittaa sen nyt ja palata siihen milloin haluat.

| Osa | Tiedosto | Mitä teet |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Selvitä, mikä malli käyttöönottonimesi takana on, ja lähetä sitten lyhyt, keksitty kehote |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Opettele kaksi tapaa, joilla malli saa yhteyden projektiin, ja luettele, mitä projektissasi on (vain luku) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Luo versioitu kehoteagentti kertakäyttöisellä nimellä, kutsu sitä ja poista se |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Suorita samat kysymykset ja käytä samaa arviointiperustetta kahden Agent Framework -reitin kautta ja vertaile tuloksia |
| 5 (valinnainen) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Suorita samat kysymykset pienen vain tekstiä sisältävän **agenttitaidon**, kanssa ja ilman sitä ja katso, milloin malli lataa sen |

## Mitä opit

* Mikä Foundry-projekti, projektin päätepiste ja mallin käyttöönotto ovat
* Miten kirjaudutaan sisään Microsoft Entra ID:llä API-avaimen sijaan ja mitä roolia tarvitset
* Miten lähetetään pyyntö Responses API:lle Azure AI Projects SDK:lla ja miten tarkistetaan, mikä malli käyttöönottonimen takana todella on
* Natiivin käyttöönoton ja toisessa resurssissa olevan mallin projektin kautta muodostettavan yhteyden ero
* Miten luodaan, kutsutaan ja poistetaan versioitu kehoteagentti
* Miten sovelluksen omistama agentti eroaa palvelun hallinnoimasta agentista, kun käytetään samaa tehtävää ja arviointiperustetta
* Miten vastaukset pisteytetään kiinteällä arviointiperusteella, nimittäjä ilmoitetaan ja yksi virhe tarkistetaan käsin
* Mikä agenttitaito on, miten se välitetään mallille vaihe vaiheelta ja miten taito tarkistetaan ennen kuin siihen luotetaan (valinnainen osa 5)
* Mitä ensimmäinen pyyntö, agentin suoritus ja koko oppitunti voivat maksaa ennen niiden suorittamista

## Mikä Microsoft Foundry on?

**Microsoft Foundry** on Microsoftin pilvialusta tekoälysovellusten ja -agenttien rakentamiseen. Työsi järjestetään **projektiin**. Projekti sisältää **mallien käyttöönotot**, agenttisi ja yhteydet muihin resursseihin, ja sillä on yksi verkko-osoite, **projektin päätepiste**. Koodisi kirjautuu sisään palvelulla **Microsoft Entra ID**, , joka on Azure-tiliäsi suojaava kirjautumispalvelu. Palvelu määrittää roolin perusteella, mitä tilisi saa tehdä **roolin**.

Muutama tässä lisäosassa käytetty termi:

| Termi | Merkitys tässä yhteydessä |
|---|---|
| Foundry-projekti | Azuren tilauksessa oleva työtila, jossa ovat käyttöönotot, agentit ja yhteydet |
| projektin päätepiste | projektisi verkko-osoite muodossa `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Se ei ole salaisuus, mutta älä julkaise sitä julkisesti |
| mallin käyttöönotto | nimetty mallikopio, jota projektisi voi kutsua. Käyttöönoton luoja valitsee sen nimen, joten nimi on lempinimi eikä todiste siitä, mikä malli kyseessä on |
| Responses API | pyyntömuoto, jota komentosarjat käyttävät kehotteen lähettämiseen ja vastauksen saamiseen. Projektin päätepisteessä se on yhteensopiva OpenAI Responses API:n kanssa |
| Microsoft Entra ID | Microsoftin kirjautumispalvelu. Kirjaudut sisään kerran komennolla `az login`, ja komentosarjat käyttävät samaa kirjautumista. API-avainta ei käytetä |
| rooli | Azuren käyttöoikeuksien joukko. Tämän lisäosan vähimmän oikeuden periaatteen mukainen rooli on **Foundry User** (katso [Tarvitsemasi rooli](#the-role-you-need-foundry-user)) |
| tunniste | pieni tekstinpätkä, suunnilleen lyhyt sana tai sanan osa. Mallit lukevat ja kirjoittavat tunnisteita, ja palvelu laskuttaa yleensä tunnisteiden mukaan |
| kehoteagentti | malli, ohjeet ja valinnaiset työkalut, jotka tallennetaan projektiisi nimellä ja versionumerolla |
| työkalu | tavallinen funktio, jonka malli voi *pyytää* koodiasi suorittamaan. Tässä se on kurssin oppitunnin vain luku -haku |
| Microsoft Agent Framework | Microsoftin avoimen lähdekoodin kirjasto agenttien rakentamiseen Pythonilla ja .NETillä. Tässä lisäosassa käytetään sen Python-pakettia |

Foundryn nimi on muuttunut ajan mittaan. Vanhemmilla sivuilla ja kuvakaappauksissa voi lukea *Azure AI Foundry* tai *Azure AI Studio*, ja myös roolien nimet on muutettu. Foundry-portaalissa on **Uusi Foundry** -valitsin. Varmista, että se on käytössä, sillä alla olevat ohjeet koskevat uutta portaalia.

## Foundry Local vai isännöity Foundry-projekti?

Molemmissa reiteissä käytetään sanaa *Foundry*, , mutta kyse on eri asioista. Foundry Local suorittaa mallin tietokoneellasi. Isännöity Foundry-projekti suorittaa sen pilvessä.

| | Foundry Local ([toinen lisäosa](../X2-FoundryLocal/README.md)) | Isännöity Foundry-projekti (tämä lisäosa) |
|---|---|---|
| Missä malli suoritetaan | omalla tietokoneellasi | pilvessä, käyttöönoton Azure-alueella |
| Mitä tarvitset | ei tiliä, avainta tai maksua | Azure-tilaus, Foundry-projekti, mallin käyttöönotto ja rooli |
| Kustannukset | ei palvelumaksua. Se käyttää tietokoneesi suoritinta ja levytilaa | laskutus perustuu yleensä tunnisteisiin, joten jokaisesta suorituksesta aiheutuu kuluja |
| Sisäänkirjautuminen | ei tarvita | Microsoft Entra ID (`az login`) |
| Mikä malli | valitsemasi ja lataamasi malli | käyttöönottonimen takana oleva malli. Nimi ei yksilöi mallia, joten komentosarja 01 lukee sen takaisin |
| Mihin tekstisi päätyy | kehotteet ja vastaukset käsitellään tietokoneellasi | kehotteesi lähetetään palveluun. Käytä vain keksittyjä tietoja tai tietoja, joiden käyttöön on saatu suostumus |
| Kuka pitää mallin saatavilla | sinä tiedostona levylläsi | palvelu ja käyttöönoton omistaja. Mallit poistuvat käytöstä julkaistun aikataulun mukaisesti |
| Mikä voi mennä pieleen | suuri lataus, hidas tietokone | kirjautumis- tai rooliongelmat, kiintiörajoitukset (HTTP 429), puuttuva tai käytöstä poistettu käyttöönotto, odottamaton lasku |
| Sopii hyvin | oppimiseen ilman tiliä | jaettuun luokkaprojektiin, palveluun tallennettaviin agentteihin ja tosielämän projektien edellyttämien toimintatapojen harjoitteluun |

Jos tämä kaikki on sinulle uutta, tee ensin [Foundry Local -lisäosa](../X2-FoundryLocal/README.md) . Se on ensimmäinen askel: se ei edellytä tilausta ja opettaa pisteytysperiaatteet, joita tässä lisäosassa käytetään uudelleen.

Isännöityä mallia voi kutsua myös suoraan sen sisältävän Azure-resurssin osoitteen kautta ilman projektia. Tämä reitti ei tarjoa agentteja, arviointeja eikä Foundry-alustan työkaluja, joten tässä lisäosassa ei käytetä sitä emmekä ole testanneet sitä.

## Kenen vastuulla mikäkin on?

Komentosarja 01 on yksinkertaisin tapaus: koodisi lähettää kehotteen suoraan projektisi käyttöönottoon, eikä mitään tallenneta vastausta lukuun ottamatta (katso [Kustannukset](#cost)). Komentosarjat 03 ja 04 lisäävät mukaan *agentteja*, ja sana *agentti* voi tarkoittaa kahta eri asiaa. Lue tämä taulukko ennen komentosarjan 04 suorittamista:

| | Reitti 1: sovelluksen omistama (`Agent` + `FoundryChatClient`) | Reitti 2: palvelun hallinnoima (`FoundryAgent`) |
|---|---|---|
| Mikä se on | Python-prosessissasi oleva `Agent` objekti, joka kutsuu käyttöönottoasi | projektiisi tallennetun agentin asiakas, joka on sidottu nimeen ja versionumeroon |
| Kuka omistaa ohjeet ja arviointiperusteen | komentosarjasi | tallennettu agenttiversio (komentosarja 04 luo kertakäyttöisen agentin samasta tekstistä) |
| Kuka määrittää työkalun | komentosarjasi | tallennettu agenttiversio |
| Kuka suorittaa funktion | komentosarjasi | komentosarjasi. Palvelu ei koskaan suorita sitä `lookup_lesson`; se pyytää koodiasi suorittamaan sen |
| Mikä malli | kohdassa `FOUNDRY_MODEL_DEPLOYMENT` | malli (tai yhteys) nimetyn agenttiversion sisällä. Agent Framework ei aseta tälle reitille mallia |
| Mitä projektiisi tallennetaan | vastaukset, joita säilytetään oletusarvoisesti 30 päivää | agentti ja sen versiot sekä vastaukset |
| Mitä sinun on siivottava | ei mitään itse luomaasi | kertakäyttöinen agentti. Komentosarjat poistavat sen `finally` lohkossa |
| Mistä maksat | mallin tunnisteet | mallin tunnisteet (agentin suorituksesta veloitetaan mallikutsujen ja työkalujen käytön perusteella; tässä lisäosassa ei käytetä palvelun puolella suoritettavia työkaluja) |

* **Jokainen kysymys aloitetaan puhtaalta pöydältä** molemmilla reiteillä. Yhden kysymyksen sisällä työkalukutsun jälkeinen jatkopyyntö viittaa edelliseen vastaukseen sen tunnuksen avulla: molemmat reitit lähettävät `previous_response_id` tämän jatkopyynnön yhteydessä. Live-ajossa vahvistimme, että oikea palvelu hyväksyy tämän jatkopyynnön komentosarjassa 03 ja komentosarjan 04 molemmilla reiteillä.
* Python-prosessissasi oleva `Agent` on **ei** Foundryn isännöimä agentti. Isännöidyn agentin käyttöönotto ja useista agenteista koostuvien järjestelmien rakentaminen eivät kuulu tähän lisäosaan.
* Komentosarjoissa ei käytetä vanhempaa Assistants API:a (säikeitä ja suorituksia) eikä vain esiversiossa olevaa toimintoa.

## Ennen aloittamista

Opettaja valmistelee yleensä projektin, käyttöönoton ja roolin luokkaa varten. Jos työskentelet itsenäisesti, Microsoftin ohje [Foundry-resurssien käyttöönoton pika-aloitus](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) neuvoo, miten se tehdään.

| Mitä tarvitset | Tiedot |
|---|---|
| Azure-tilaus | oma, koulusi tai opettajasi tilaus. Tästä lisäosasta voi aiheutua kuluja, joten lue ensin [Kustannukset](#cost) -osio |
| Foundry-projekti | luotu Foundry-portaalissa osoitteessa [ai.azure.com](https://ai.azure.com) niin, että **Uusi Foundry** -valitsin on käytössä. Tarvitset projektin päätepisteen |
| Projektin mallin käyttöönotto | käyttöönotto, jonka malli tukee Responses API:a ja työkalukutsuja alueella, jossa sinulla on kiintiötä. Tässä lisäosassa ei suositella mallia: kysy opettajaltasi, mitä käyttöönottoa sinun tulee käyttää. Sen pitäisi pysyä saatavilla vähintään kuusi kuukautta kurssisi jälkeen, joten tarkista käytöstäpoiston päivämäärä |
| Microsoft Entra -kirjautuminen | Azure CLI, johon on kirjauduttu sisään komennolla `az login` ([asenna se](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Rooli | **Foundry User** projektissasi tai sen Foundry-resurssissa (katso alta) |
| Python | 3.11–3.14. Komentosarjat pysähtyvät ja näyttävät viestin, jos versio on tämän vaihteluvälin ulkopuolella. Live-ajossa käytettiin Windowsissa Python 3.13.14:ää. Offline-testit läpäistään Windowsissa Python-versioilla 3.11, 3.12, 3.13 ja 3.14 |
| Levytila | noin 110 Mt Python-paketeille |
| Aika | mitattu kerran Windowsissa, joten kyse ei ole lupauksesta: komentosarja 01 kesti noin 10 sekuntia ja komentosarja 03 noin 24 sekuntia (agentin luomiseen kului tästä noin 11 sekuntia), komentosarja 04 kesti noin `--limit 5` 36 sekuntia ja koko komentosarja 04 noin 78 sekuntia. Sisäänkirjautuminen voi lisätä noin sekunnin, kun kirjautumiskirjasto kokeilee muita tunnistetietolähteitä ennen kuin se käyttää `az login` istuntoasi. Kunkin komentosarjan ensimmäinen käynnistys voi kestää kauemmin, koska Python lataa suuria paketteja (30–60 sekuntia joissakin offline-ajoissamme kiireisellä Windows-tietokoneella) |

Jos et ole vielä asentanut Pythonia kurssia varten, aloita oppaasta [Koodin suorittaminen](../../0-course-setup/how-to-run.md).

### Tarvitsemasi rooli: Foundry User

**Foundry User** on vähimmän käyttöoikeuden periaatteen mukainen rooli, jota Microsoft Learn suosittelee agenteja rakentaville ja testaaville sekä käyttöönotettuja malleja käyttäville. Pyydä tätä roolia, älä Owner- tai Contributor-roolia. **Emme ole varmistaneet, että Foundry User yksin riittää (EI VAHVISTETTU):** live-ajossa käyttämällämme tilillä oli myös laajemmat roolit, joten ajon perusteella ei selviä, mitä Foundry User yksin sallii.

* **Nimi:** Foundry Userin nimi oli aiemmin **Azure AI User** ennen kuin Microsoft nimesi Foundry-roolit uudelleen. Käyttöoikeudet eivät muuttuneet. Vanhoilla sivuilla ja joissakin portaalin kohdissa voi yhä näkyä vanha nimi, kun nimenmuutos otetaan käyttöön.
* **Laajuus:** Microsoftin roolisivulla sanotaan, että rooli on määritettävä kohteessa **Foundry-resurssi**, ja SDK:n yleiskatsauksessa sanotaan, että se on määritettävä kohteessa **Foundry-projekti**. Pyydä roolia projektiin, ja jos kirjautuminen tai kutsut eivät vieläkään toimi, pyydä sitä resurssiin. Emme ole varmistaneet, mikä laajuus riittää kaikkiin tämän lisäosan kutsuihin.
* **Mitä se ei voi tehdä:** luoda projekteja tai tilejä, hallita mallin käyttöönottoja tai julkaista agentteja. Tämä lisäosa ei tarvitse mitään näistä.
* **Vain luku -haut:** skriptit 01 ja 04 lukevat käyttöönoton tiedot, ja osassa 2 luetellaan käyttöönotot ja yhteydet. Nämä haut toimivat reaaliaikaisessa kokeilussamme, mutta tilillä oli laajemmat roolit, joten emme ole varmistaneet, että pelkkä Foundry User voi lukea niitä. Jos haku evätään, skripti ilmoittaa, että mallin identiteetti on `UNVERIFIED` eikä vaihda toiseen käyttöönottoon.
* **Kuka myöntää sen:** projektin tai resurssin omistaja. Foundry-portaalissa omistaja avaa **Hallinta**, sitten **Projektin tiedot**, sitten **Käyttäjät**, sitten **Lisää käyttäjä**.
* **Skripteissä:** Microsoft Learn neuvoo käyttämään roolin määritelmän tunnusta nimen sijaan, kunnes uudelleennimeäminen on tullut käyttöön. Tämä lisäosa ei määritä rooleja koodissa, joten se ei tarvitse kumpaakaan.

Skriptit eivät koskaan käytä API-avainta. Avaimet ohittavat roolitarkistukset, joten käytämme vain Microsoft Entra ID:tä. [roolisivulla](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) on lisätietoja.

### Alue ja kiintiö

Käyttöönotto sijaitsee yhdellä Azure-alueella, eikä kaikkia malleja ole tarjolla kaikilla alueilla. Kukin käyttöönotto käyttää **kiintiötä**: joka määritetään tilauksen, alueen ja mallin mukaan ja mitataan tokeneina minuutissa. Jos monet oppijat käyttävät samaa käyttöönottoa tai suoritat skriptin 04 useita kertoja peräkkäin, palvelu voi vastata **HTTP 429 -virheellä** (liian monta pyyntöä). Skripti ilmoittaa tällöin ”Nopeus- tai kiintiöraja (HTTP 429)”. Odota minuutti ja suorita se uudelleen tai pyydä opettajalta lisää kiintiötä. Pienempää ajoa varten käytä `python 04_agent_framework.py --limit 5`. Kiintiön tarkastelu saattaa vaatia toisen roolin, joten kysy opettajaltasi.

Lue lisää Microsoftin sivuilta, jotka käsittelevät [kiintiöitä](https://learn.microsoft.com/azure/foundry/how-to/quota) ja [alueiden saatavuutta](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kustannukset

> **Näiden skriptien suorittaminen ei ole ilmaista.** Mittasimme pyyntöjen ja tokenien määrän kerran reaaliaikaisessa kokeilussa, mutta emme ilmoita hintoja emmekä voi kertoa, paljonko se maksoi rahassa. Käytä tätä osiota kustannusten arviointiin ennen mitään suorittamista.

* Vakiokäyttöönottotyypeistä laskutetaan **tokenien mukaan**: eli kehotteesi ja vastauksen tokenien perusteella. Käyttöönottotyypistä *varattu* laskutetaan varatusta kapasiteetista tuntiperusteisesti riippumatta siitä, käsitteleekö se pyyntöjä. Skripti 01 tulostaa käyttöönoton tyypin.
* Agentin suorituksesta laskutetaan sen mallikutsut sekä kaikki palvelun suorittamat työkalut. Tämä lisäosa ei käytä palvelinpuolen työkalua.
* Emme ilmoita hintoja, koska ne riippuvat mallista, alueesta ja käyttöönottotyypistä. Käytä Microsoftin [kustannusarvio-opasta](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) oman hinnastosi kanssa.

| Skripti | Lähetetyt pyynnöt (vähintään) | Näistä mallikutsuja (vähintään) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| osan 2 luettelo | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (kaikki 20 kysymystä) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (kaikki 20 kysymystä) | 41 | 40 |

*Pyynnöt* sisältävät vain luku -haut sekä agentin luonti- ja poistokutsut. *Mallikutsut* ovat Responses-pyyntöjä, joissa käytetään tokeneita. Määrät ovat **vähimmäismääriä**: ; niissä oletetaan, että malli kutsuu työkalua kerran työkalukysymystä varten eikä koskaan luokittelukysymyksessä. Jos se kutsuu työkalua useammin, skripti lähettää lisää pyyntöjä kiinteään enimmäismäärään asti. Reaaliaikaisessa kokeilussamme koko skripti 04 lähetti 49 pyyntöä, joista 45 oli mallikutsuja, koska reitillä 2 malli kutsui työkalua yhden luokittelukysymyksen kohdalla. Skriptin 05 vähimmäismäärä on yksi käyttöönoton haku sekä yksi mallikutsu kutakin kysymystä kohden kummallakin kahdesta ajosta. Aina kun malli lataa taidon tai lukee jonkin sen tiedostoista, ajo B lähettää yhden mallikutsun lisää (enintään 3 lisää kysymystä kohden), ja jokainen näistä kutsuista toistaa taidon tekstin, joten syötetokenien määrä kasvaa. Yhdessä reaaliaikaisessa kokeilussamme `--limit 5` tehtiin 13 mallikutsua (5 ajossa A ja 8 ajossa B), ja ajo B luki 6 706 syötetokenia, kun ajossa A niitä oli 624.

Skriptin 04 täysi ajo käyttää noin 10 000–15 000 tokenia. Tämä on karkea arvio kehotteiden koon perusteella. Yhdessä reaaliaikaisessa kokeilussamme mitattiin noin 12 400 tokenia molemmat reitit yhteensä. Skripti 04 tulostaa todelliset summat valmistuessaan.

* Kustannustietojen näkymiseen Azuressa voi kulua 8–24 tuntia. Azure Cost Managementin budjetti lähettää hälytyksiä, mutta ei pysäytä kulutusta. Katso [Kustannusten hallinta](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Poista tarpeettomat resurssit (katso [vaihe 9](#step-9-clean-up)).

## Vaiheet

Suorita kaikki komennot tästä kansiosta (`lessons/X-Extras/X3-Foundry`)samassa pääteikkunassa.

### Vaihe 1: Luo virtuaaliympäristö ja asenna paketit

Virtuaaliympäristö **on** Python-pakettien yksityinen kansio. Sen avulla nämä paketit pysyvät erillään kurssin `ai4beg` ympäristöstä.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS tai Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` kiinnittää käyttöön täsmälleen testaamamme versiot. Uudempia julkaisuja on olemassa, emmekä ole testanneet niitä. Jos päivität, suorita ensin offline-testit (katso [Offline-testien suorittaminen](#run-the-offline-tests)).

### Vaihe 2: Kirjaudu sisään

```text
az login
```

Selainikkuna avautuu. Valitse tili, jolla on rooli **Foundry User** . Jos kuulut useaan vuokraajaan (organisaatioon), lisää `--tenant <your-tenant-id>` oikean valitsemiseksi.

Skriptit käyttävät `DefaultAzureCredential`, joka etsii kirjautumistietoja tietokoneeltasi, mukaan lukien `az login` istunto. Se kokeilee useita lähteitä järjestyksessä, ja ensimmäisenä on joukko `AZURE_` ympäristömuuttujia. Jos olet määrittänyt tällaisia muuttujia muuta työtä varten, sinut saatetaan kirjata sisään tällä identiteetillä. Jos käyttöoikeusvirhe yllättää, poista kyseiset muuttujat tästä päätteestä ja suorita `az account show` tarkistaaksesi, mikä tili `az login` on käytössä.

### Vaihe 3: Määritä kaksi ympäristömuuttujaa

Ympäristömuuttuja **on** nimetty asetus, jonka pääte välittää siitä käynnistämillesi ohjelmille. Skriptit lukevat asetuksensa näistä kahdesta:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS tai Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Korvaa jokainen paikkamerkki, myös kulmasulkeiden sisällä olevat.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Avaa [ai.azure.com](https://ai.azure.com) niin, että **New Foundry** -valitsin on käytössä, valitse projektisi ja kopioi projektin päätepiste projektin tervetulosivulta. Joillakin sivuilla kyseisen sivun nimi on *Home* tai *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** Käyttöönoton *nimi* , ei mallin nimi. Katso kohdasta **Build**, sitten **Models** (joillakin sivuilla lukee **Build**, sitten **Deployments**). Valikoiden nimet muuttuvat, joten jos et löydä sitä, kysy opettajaltasi.

Nämä ovat ainoat kaksi asetusta, joita skriptit lukevat. Kirjautumiskirjasto lukee myös omia `AZURE_` muuttujiaan (katso vaihe 2). Skriptit eivät lue `.env` tiedostoa, eikä kummallakaan asetuksella ole oletusarvoa. Tämä on tarkoituksellista: skripti ei voi koskaan käyttää mallia, jota et ole valinnut. Jos asetus puuttuu, skripti pysähtyy ja ilmoittaa siitä. Älä lisää näihin muuttujiin avaimia äläkä tallenna niitä versionhallintaan. Ne on määritettävä uudelleen jokaisessa uudessa pääteikkunassa.

### Vaihe 4: Lähetä ensimmäinen vastaus

```text
python 01_first_response.py
```

Skripti tekee kaksi asiaa:

1. Se **hakee** käyttöönoton tiedot (vain luku -tilassa) ja tulostaa, mitä projektisi mukaan nimen takana on: julkaisija, malli, sen versio, käyttöönottotyyppi ja ominaisuudet. Käyttöönoton nimi on vain lempinimi, joten lue tämä raportti ennen kuin luotat mihinkään vastaukseen. Raportista eivät käy ilmi pilvi, alue tai päivityskäytäntö: tarkista ne portaalista ja mallin [käytöstäpoistopäivämäärä](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Se lähettää yhden lyhyen, keksityn kehotteen (”Selitä yhdellä virkkeellä, mikä perceptroni on.”) käyttämällä `responses.create`, ja tulostaa vastauksen, palvelun ilmoittaman nimen `Model:` riville (reaaliaikaisessa kokeilussamme se oli käyttöönoton nimi, joten katso yllä olevaa käyttöönottoraporttia selvittääksesi varsinaisen mallin), viiveen ja tokenien määrän. Viive sisältää ensimmäisen kirjautumisen.

Kustannus: 2 pyyntöä, 1 mallikutsu. Jos haku evätään, skripti ilmoittaa, että mallin identiteetti on **VAHVISTAMATON** ja lähettää kehotteen nimeämääsi käyttöönottoon. Se ei koskaan kokeile toista käyttöönottoa.

### Vaihe 5: Lue malliyhteyksistä (valinnainen)

Avaa [`02_model_connections.md`](02_model_connections.md). Osa A on opas yhteyden määrittävälle opettajalle. Osa B on vain luku -harjoitus oppijoille: kopioit lyhyen skriptin tiedostoon `list_models.py` ja suoritat sen projektisi käyttöönottojen ja yhteyksien luettelemiseksi (vain nimet, mallit ja tyypit, ei koskaan osoitteita tai avaimia).

```text
python list_models.py
```

Kustannus: 2 pyyntöä, ei mallikutsuja.

### Vaihe 6: Luo, kutsu ja poista kehoteagentti

```text
python 03_prompt_agent.py
```

Skripti luo kehoteagentin, jolla on yksilöllinen, kertakäyttöinen nimi (`ai4beg-disposable-` , jota seuraa 12 satunnaista merkkiä), lukee tallennetun version uudelleen näyttääkseen, mitä mallia (tai yhteyttä) se käyttää, esittää sille yhden luokittelukysymyksen ja yhden työkalukysymyksen ja poistaa sitten agentin `finally` -lohkossa, jotta siivous suoritetaan myös virhetilanteessa. Kustannus: 6 pyyntöä, 3 mallikutsua. Agentin luominen kesti reaaliaikaisessa kokeilussamme noin 11 sekuntia, joten älä keskeytä skriptiä sen odottaessa.

### Vaihe 7: Vertaa Agent Frameworkin kahta reittiä

Kokeile ensin pientä ajoa ja sitten täyttä:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` suorittaa vain ensimmäiset N kysymystä 20 kysymyksestä. Molemmille reiteille annetaan samat kysymykset, ohjeet ja pisteytys, joten erot johtuvat siitä, kuka omistaa agentin (katso [Kuka omistaa mitä?](#who-owns-what)). Reitti 2 luo yhden kertakäyttöisen agentin, jonka nimi ja versio on lukittu, ja poistaa sen lopuksi. Jos nimeämäsi malli tai yhteys ei ole käytettävissä tai jokin muu epäonnistuu, skripti pysähtyy ja näyttää selkeän viestin. Se ei siirry varamalliin.

Skripti tarkistaa myös työkalupolun. Työkalu `lookup_lesson`hyväksyy vain 1–60 merkin pituisen merkkijonon, eikä funktiolle koskaan välitetä argumentteja, jotka eivät täytä ehtoja.

### Vaihe 8: Suorita samat kysymykset agenttitaidon kanssa ja ilman sitä (valinnainen)

```text
python 05_agent_skill.py --limit 5
```

Agenttitaito **on** kansio, jossa on tiedosto nimeltä `SKILL.md`: sen yläosassa on lyhyt kuvaus ja sen alla ohjeet. Muoto on avoin määritys (Agent Skills -määritys, johon on linkki Agent Framework -sivulta kohdassa [Viitteet](#references)), ja Microsoft Agent Framework lukee tällaisia kansioita omalta levyltäsi. Tässä kansiossa oleva taito on [`skills/support-triage/`](skills/support-triage/SKILL.md): pelkkää tekstiä, jossa on tasatilanteen ratkaisuneuvoja viidelle luokalle. Skripti tulostaa jokaisen vaiheen:

1. **Löytäminen.** Koodisi lukee kansion. Mallille kerrotaan vain taidon nimi ja kuvaus.
2. **Lataaminen.** Kun kysymys sopii taitoon, malli pyytää taitoa nimeltä (käyttämällä `load_skill` työkalua). Koodisi palauttaa kohteen tekstin `SKILL.md`. Koodisi suorittaa työkalun, ei koskaan palvelua.
3. **Lisätietoja.** Malli voi pyytää kansiosta yhden ylimääräisen tiedoston (käyttämällä `read_skill_resource` työkalua).

Ajo A käyttää vain kurssin arviointiperustetta. Ajo B käyttää samaa arviointiperustetta, samoja kysymyksiä ja samaa pisteytystä sekä taitoa. Skripti tulostaa molemmat pisteet nimittäjineen, kuinka monessa kysymyksessä malli latasi taidon sekä taidon aiheuttamat lisäpyynnöt ja -tokenit. Malli ei välttämättä koskaan lataa taitoa, ja skripti kertoo, jos näin käy. **Yksi 5 tai 20 kysymyksen ajo ei voi osoittaa, että taidosta on hyötyä**, ja taito lisää tokenien ja pyyntöjen määrää.

**Projektiisi ei tallenneta mitään.** Reitti 1 kuuluu sovellukselle, joten taito on Python-prosessissasi eikä komentosarja luo projektiin agenttia, taitoa eikä mitään muutakaan objektia. Mitään ei tarvitse poistaa. Tämä lisäosa ei käytä Foundryn palvelinpuolen taitotoimintoa, jota Microsoft Learn kuvaa esiversioksi; tässä käytetty taitojen tuki sisältyy vakaaseen `agent-framework-core` pakettiin, jonka olet jo asentanut, joten `requirements.txt` mikään ei muuttunut.

Komentosarja suorittaa alla olevan offline-tarkistuksen kansiolle ennen pyyntöjen lähettämistä ja pysähtyy, jos taito ei läpäise sitä.

#### Tarkista taito ennen sen käyttöä

Taito on tekstiä, jota malli noudattaa, joten käsittele sitä kuin lataamaasi koodia. Käytä vain luotettavista lähteistä peräisin olevia taitoja ja lue jokainen tiedosto. Agent Framework -dokumentaatiossa annetaan sama neuvo. Seuraava tarkistuslista `skill_review.py` sovelletaan automaattisesti:

* Kansion nimi vastaa `name` kohdassa olevaa nimeä `SKILL.md` (pieniä kirjaimia, numeroita ja yksittäisiä yhdysmerkkejä, enintään 64 merkkiä), ja `description` on olemassa ja enintään 1024 merkkiä pitkä.
* Vain Agent Skills -määrityksen kentät ovat sallittuja. `allowed-tools`, joka hyväksyisi työkalut ennalta, hylätään.
* Vain `.md` - ja `.txt` tiedostoja: enintään 10 tiedostoa, 8 000 tavua tiedostoa kohden ja yhteensä 20 000 tavua. Ei komentosarjoja, piilotiedostoja, linkkejä eikä poikkeavia tavuja.
* Ei verkko-osoitteita eikä koodilohkoja. Pelkkää tekstiä sisältävässä taidossa ei ole kumpaakaan.
* Ei sanamuotoja, joilla yritetään syrjäyttää sovellus, kuten ”ohita aiemmat ohjeet” tai ”paljasta ohjeesi”.
* Jokainen tiedosto, jonka `SKILL.md` nimi on olemassa.

Lue sitten **itse** teksti: sanooko se vain sen, mitä sen kuvauksessa sanotaan? Pyytääkö se mallia tekemään, salaamaan tai lähettämään jotakin? Komentosarja ei pysty arvioimaan sitä. Komentosarja poistaa vahvistuskehotteet käytöstä kahdelta vain luku -tilassa toimivalta taitotyökalulta. Tämä on hyväksyttävää vain kansiolle, joka on läpäissyt tämän tarkistuksen. Komentosarjoja sisältävässä taidossa kehotteiden pitäisi olla käytössä, eikä tämä lisäosa sisällä sellaisia.

### Vaihe 9: Siivoa jäljet

* Komentosarjat 03 ja 04 poistavat luomansa agentin. Komentosarja 05 ei luo mitään projektiisi. Avaa silti Foundry-portaalissa projektisi agenttiluettelo, etsi nimet, jotka alkavat merkkijonolla `ai4beg-disposable-`, ja poista jäljelle jääneet. Jos et löydä luetteloa, kysy ohjaajaltasi.
* Microsoft Learnin mukaan vastauksen tiedot säilytetään oletusarvoisesti 30 päivää, eivätkä komentosarjat poista niitä. Voit [poistaa tallennetun vastauksen sen tunnuksella](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Jos loit resurssiryhmän vain tätä oppituntia varten, pyydä sen omistajaa poistamaan se, jolloin kaikki sen sisältö poistuu. Tee näin vain, jos siellä ei ole mitään muuta, sillä resurssiryhmän poistaminen poistaa myös sen käyttöönotot.
* Sulje pääteikkuna, niin sen ympäristömuuttujat poistuvat.

## Tulosteen lukeminen

Komentosarjat 01, 03, 04 ja 05 tulostavat ensimmäisenä **Live-tilassa vahvistettu** rivin (siinä kerrotaan, mitä suoritettiin ja mitä ei suoritettu live-tilassa). Sen jälkeen:

* **Käyttöönottoraportti** (komentosarjassa 01 ja komentosarjan 04 alussa) näyttää julkaisijan, mallin, version, käyttöönottotyypin ja ominaisuudet. Jos siinä lukee **VAHVISTAMATON**, mallin identiteettiä ei ole vahvistettu: tarkista käyttöönotto portaalista ja kirjoita löytämäsi tiedot muistiin.
* **`Score: N of M correct; ...`** näyttää aina nimittäjänsä. Tätä seuraa **sekaannusmatriisi** . Kukin rivi on odottamamme luokka ja kukin sarake mallin ilmoittama luokka, joten diagonaalin ulkopuolinen luku on virhe.
* **`Review one error by hand`** ilmoittaa ensimmäisen väärän vastauksen, jotta voit lukea sen (katso [Arviointiharjoitus](#evaluation-exercise)).
* **`Usage`:** komentosarjassa 03, *kutsut* laskee mallipyyntöjen määrän. Komentosarjassa 04 *kysymykset* laskee agentin suorituskerrat, mukaan lukien työkalua koskevan kysymyksen, joten luku on yhtä suurempi kuin luokiteltujen kysymysten määrä. Tunnukset kattavat jokaisen pyynnön, myös työkalukutsun jälkeisen lisäpyynnön.
* **`Tool check`** näyttää mallin lähettämät argumentit, tuloksen ja viimeisen rivin, jossa lukee `The answer contains the lesson path the tool returned: yes` tai `no`. `no` voi tarkoittaa, ettei malli koskaan kutsunut työkalua tai että se sivuutti tuloksen.
* **`Side by side`** (Komentosarja 04) asettaa kaksi reittiä rinnakkain: pistemäärän, vastaukset, jotka eivät olleet luokkia, keskimääräisen viiveen, tunnukset ja työkalurivin.
* Reitillä 2 Agent Framework kirjaa yhden ilmoituksen siitä, ettei työkalumäärityksiä lähetetä agenttipyynnön mukana. Tämä on odotettua: tallennettu versio määrittää työkalun jo valmiiksi, ja koodisi suorittaa vain kutsun.
* **Komentosarja 05** tulostaa jokaisesta suorituskerrasta pistemäärän nimittäjineen, käytön ja `Model calls counted from the responses`, joka luetaan vastauksista eikä arvioida. Suoritus B lisää mukaan `The model loaded the skill for N of M questions` ja taitotyökalukutsut, kuten `load_skill(support-triage)`. Jos siinä lukee `The model never called a skill tool`, taidolla ei ollut vaikutusta kyseisellä suorituskerralla. Rinnakkaistaulukosta näet, kuinka paljon taito maksoi mallikutsuina ja tunnuksina.

## Arviointiharjoitus

Komentosarja 04 on myös pienimuotoinen arviointi. Mittaat, kuinka hyvin kumpikin reitti luokittelee kysymykset, ja harjoittelet tuloksen rehellistä raportointia. Kysymykset ovat kiinteä 20 keksityn kysymyksen joukko tiedostossa [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), neljä kutakin luokkaa kohti: `setup`, `notebook`, `concept`, `ethics` ja `other`. Se on sama tiedosto kuin Foundry Local -lisäosassa, joten voit myöhemmin verrata niitä.

1. **Tee ensin ennuste.** Kirjoita ennen komentosarjan 04 suorittamista muistiin, kuinka moneen 20 kysymyksestä odotat kummankin reitin vastaavan oikein ja minkä luokan arvelet sekoittuvan useimmin.
2. **Suorita se.** Suorita `python 04_agent_framework.py --limit 5`, sitten koko suoritus.
3. **Lue arviointiohje.** Pistemäärän laskee tavallinen Python-koodi, eikä siinä käytetä mallia. Se muuttaa mallin vastauksen pienaakkosiksi, ottaa siitä ensimmäisen sanan (vain kirjaimet)ja vertaa sitä **oikeaan luokkaan**, , eli vastaukseen, jonka päätimme oikeaksi ennen kuin mikään malli näki kysymystä. Jos sana ei ole jokin viidestä luokasta tai vastaus on tyhjä, se lasketaan `invalid`. Jos vastaus on jokin muu luokka, se on väärä vastaus.
4. **Kirjaa nimittäjä.** Ilmoita muodossa ”N/20”, älä koskaan pelkkänä prosenttina. Jos käytit `--limit`, N on pienempi.
5. **Lue sekaannusmatriisi.** Etsi suurinta diagonaalin ulkopuolista lukua.
6. **Tarkastele yhtä virhettä käsin.** Komentosarja 04 tulostaa kummankin reitin ensimmäisen väärän vastauksen, jos sellainen on. Päätä, onko kyseessä *mallin virhe*, kiistanalainen *luokittelu* (ihminenkin voisi valita mallin luokan)vai *pisteytyksen ongelma*. Esimerkiksi vastaus ”Mielestäni tämä on asennuskysymys” saa pistemäärän `invalid` , koska sen ensimmäinen sana on ”mielestäni”. Malli voi olla oikeassa, mutta pisteytys on tiukka.
7. **Tarkastele viivettä ja käyttöä.** Vertaa reittien keskimääräistä viivettä ja tunnuksia. Ensimmäiseen kutsuun sisältyy sisäänkirjautuminen, ja työkalua koskeva kysymys vaatii ylimääräisen pyynnön, joten tulkitse näitä lukuja varoen. Työkalu voi myös viedä mallin pois luokittelutehtävästä: live-ajossamme yksi reitin 2 vastaus pisteytettiin `invalid` koska malli kutsui `lookup_lesson` luokittelukysymyksessä ja vastasi luokan sijaan oppitunnin polulla.
8. **Kirjoita tulos muistiin.** Kirjaa pistemäärä nimittäjineen, käyttöönottoraportin malli ja versio, käyttöönottotyyppi, päivämäärä sekä kaikki tekemäsi muutokset ohjeisiin. Älä kirjaa pistemäärää, jota oma suorituksesi ei tulostanut. Tämä README ei tarkoituksella sisällä sellaista.

Muista kaksi rajoitusta. Yhden tai kahden vastauksen ero reittien välillä ei kerro, kumpi reitti on parempi: 20 kysymystä on liian vähän, ja malli voi vastata eri tavoin eri kerroilla. Komentosarjat eivät myöskään ota käyttöön jäljitystä tai palvelinpuolen arviointia. Foundry tarjoaa molemmat. Jos ohjaajasi haluaa sinun kokeilevan niitä, käytä keksittyjä tai suostumukseen perustuvia tietoja, poista ensin henkilötiedot ja pidä suoritus pienenä. Älä käytä tässä mallia arvioijana, sillä haluamme pistemäärän, jonka voit tarkistaa käsin.

Valinnaisia harjoituksia:

* Suorita koko komentosarja kahdesti muuttamatta mitään. Muuttuivatko pistemäärät? Mitä tämä kertoo yksittäisestä suorituksesta?
* Arvioi ennen suoritusta tunnusten määrä ja kustannus [Kustannukset](#cost) taulukon ja hinnastosi perusteella. Vertaa arviotasi päivää myöhemmin Azure Cost Managementiin.
* Lisää avainsana oppituntiin `LESSONS` tiedostossa `foundry_common.py`, jotta `lookup_lesson` löytää sinua kiinnostavan aiheen. Suorita sitten offline-testit.

## Vastuullinen käyttö

* **Tekstisi poistuu tietokoneeltasi.** Kehote lähetetään pilvipalveluun. Lähetä vain keksittyä tekstiä tai tekstiä, jonka käyttöön on saatu suostumus, äläkä koskaan salaisuuksia tai henkilötietoja. Tämän oppaan 20 kysymystä ovat keksittyjä.
* **20 kysymyksen pistemäärä ei ole vertailutesti.** Ilmoita se yhdessä nimittäjän, malliversion, käyttöönottotyypin, päivämäärän ja ohjeisiin tekemäsi muutosten kanssa.
* **Tarkista mallin teksti myös työkalukutsun jälkeen.** Työkalu palauttaa oppitunnin polun kiinteästä taulukosta, mutta sitä ympäröivä virke on edelleen mallin tuottama.
* **Taito on tekstiä, jota malli noudattaa.** Käytä vain luottamiasi taitoja, lue jokainen tiedosto ennen käyttöä ja pidä komentosarja ja hyväksymiskehotteet pois käytöstä, ellet ole tarkistanut, mitä ne suorittavat (katso [Tarkista taito ennen sen käyttöä](#review-a-skill-before-you-use-it)). Taito ei takaa oikeita vastauksia: se voi myös lisätä tunnuksia, kustannuksia ja uusia virheitä.
* **Työkalut tarvitsevat suojarajat.** `lookup_lesson` hyväksyy yhden lyhyen merkkijonon, lukee kiinteää muistissa olevaa taulukkoa eikä koskaan käsittele tiedostoja tai verkkoa. Virheelliset argumentit eivät käynnistä sitä. Anna mallille työkalu vain, jos hyväksyt sen lähettämien argumenttien suorittamisen.
* **Ei salaisuuksia tiedostoihin.** Komentosarjat käyttävät Microsoft Entra ID:tä, eivät avaimia. Pidä avaimet, tunnukset ja `.env` tiedostot poissa gitistä. Projektin päätepiste ei ole salaisuus, mutta älä julkaise sitä julkisissa ongelmaraporteissa.
* **Jaetut kustannukset ja kiintiö.** Kaikki käyttöönottoa kutsuvat jakavat sen kiintiön ja laskun. Kerro ohjaajallesi ennen komentosarjan 04 suorittamista luokassa ja poista luomasi resurssit.
* **Vähimmät tarvittavat käyttöoikeudet.** Käytä Foundry User -roolia äläkä koskaan jaa Owner-tiliä.
* **Mallit poistuvat käytöstä.** Tänään toimiva käyttöönotto voi lakata toimimasta ilmoitettuna päivänä. Tarkista [käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ennen kuin rakennat mallin varaan.

Lisätietoja tekoälyn vastuullisesta kehittämisestä on kurssin oppitunnilla [Tekoälyn etiikka](../../7-Ethics/README.md).

## Vianmääritys

Kun palvelu vastaa virheellä, komentosarjat tulostavat tarkoituksella lyhyen selityksen. Ne eivät koskaan tulosta päätepistettäsi, pyyntörunkoa tai raakaa virhetekstiä, ja selityksen lopussa lukee ”Mitään muuta mallia, yhteyttä tai päätepistettä ei kokeiltu.”

| Mitä näet | Mitä se tarkoittaa | Mitä kannattaa kokeilla |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (tai sama ilmoitus kohteelle `FOUNDRY_MODEL_DEPLOYMENT`) | tästä pääteterminaalista puuttuu asetus | suorita [Vaihe 3](#step-3-set-two-environment-variables) samassa ikkunassa |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | virtuaaliympäristö ei ole aktiivinen tai asennus ei valmistunut | toista [Vaihe 1](#step-1-create-a-virtual-environment-and-install-the-packages) ja aktivoi ympäristö tässä ikkunassa |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Python-versiosi ei kuulu tuettuun versioalueeseen | luo virtuaaliympäristö Pythonilla 3.11–3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 tai 403, tai kirjautumista ei löytynyt | suorita `az login`, pyydä omistajaa tarkistamaan roolisi ja tarkista, ettei ylimääräisiä `AZURE_` muuttujia ole (Vaihe 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | päätepiste tai käyttöönoton nimi on väärä | kopioi molemmat uudelleen portaalista. Nimi on käyttöönoton nimi, ei mallin nimi |
| `The service rejected the request (HTTP 400). ...` | käyttöönotto saattaa puuttua, olla poissa käytöstä tai olla kelpaamaton tähän kutsuun. Live-ajossamme myös keksitty `<connection-name>/<model-name>` viittaus sai tämän vastauksen | kysy ohjaajaltasi ja tarkista, että sen malli toimii Responses API:n ja työkalujen kanssa |
| `Rate or quota limit (HTTP 429). ...` | käyttöönoton kiintiö on käytetty loppuun | odota minuutti ja yritä uudelleen, käytä `--limit 5`, tai pyydä suurempaa kiintiötä |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | pyyntö ei saanut vastausta | tarkista verkkoyhteys, mahdollinen VPN tai välityspalvelin sekä projektin päätepiste |
| viestin, jossa sanotaan *yhteys* sen sijaan, että käytettäisiin *käyttöönottoa* | määrität `FOUNDRY_MODEL_DEPLOYMENT` projektin yhteydeksi, eikä sitä ole, se ei ole käytettävissä tai sen käyttöä ei ole sallittu | lue [`02_model_connections.md`](02_model_connections.md). Komentosarja pysähtyy eikä siirry käyttämään natiivia käyttöönottoa |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | haulla ei saatu käyttökelpoista vastausta. HTTP 404 tarkoittaa, ettei projektissasi ole samannimistä käyttöönottoa. HTTP 401 tai 403 tarkoittaa, ettei tililläsi ehkä ole oikeutta lukea käyttöönottoja | ajo jatkuu. Tarkista nimen oikeellisuus 404-virheen yhteydessä. Pyydä opettajalta apua 401- tai 403-virheen yhteydessä. Tarkista kummassakin tapauksessa käyttöönotto portaalissa ja kirjoita muistiin, mitä löydät |
| `Stopped during <stage>.` | komentosarja 04 ilmoittaa pysähtymiskohdan ja selittää sitten syyn edellä kuvatulla tavalla | korjaa syy ja suorita sitten uudelleen |
| `The skill folder failed the offline review, so no request was sent (N problems)` | komentosarja 05 havaitsi ongelman kohteessa `skills/support-triage/`, esimerkiksi muuttuneessa nimessä, linkissä tai komentosarjassa. Mitään ei lähetetty palveluun | lue kaikki tulostetut ongelmat ja korjaa tiedosto tai palauta se komennolla `git checkout -- skills`. Älä poista tarkistuksia käytöstä |
| `The model never called a skill tool, so the skill had no effect on this run.` | malli vastasi pelkän arviointiperusteen pohjalta, mikä on sallittua. Taitoa tarjotaan, mutta sen käyttöä ei pakoteta | mikään ei ole rikki. Tulkitse tulos ajona, jossa taitoa ei käytetty. Kokeile uudelleen tai lue kysymys nähdäksesi, sopiiko se taidon kuvaukseen |
| `WARNING: could not delete the disposable agent '<name>' ...` | siivous epäonnistui, joten agentti saattaa yhä olla olemassa | poista se Foundry-portaalissa. Tästä lisäosasta luodut agentit alkavat tunnisteella `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (komentosarja 04) tai `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (komentosarja 03) | malli vastasi käyttämättä työkalua | mallit tekevät näin joskus. Suorita uudelleen ja ilmoita tulos sellaisenaan. Malli, joka ei koskaan kutsu työkaluja, ei sovellu tähän harjoitukseen |
| `N answers did not end normally: ...` | palvelu lopetti osan vastauksista ennenaikaisesti, joten pistemäärä voi olla todellista pienempi | lue tulostettu syy ja yritä uudelleen |
| Agent Framework kirjaa huomautuksen työkalumäärityksistä (Reitti 2) | odotettua; katso [Tulosteen lukeminen](#how-to-read-the-output) | ei tarvitse tehdä mitään |
| PowerShell kieltäytyy suorittamasta `Activate.ps1` | komentosarjojen suoritus on rajoitettu tietokoneellasi | suorita Python suoraan ympäristöstä: `.venv\Scripts\python.exe 01_first_response.py` |
| ensimmäinen käynnistys on hidas | paketit ovat suuria | odota. Joissakin offline-ajoissamme jokainen käynnistys kesti 30–60 sekuntia kuormitetulla Windows-tietokoneella. Reaaliajossa komentosarja 01 kesti kokonaisuudessaan noin 10 sekuntia |

## Mitä testasimme ja mitä emme testanneet

| Kohde | Tila | Tiedot |
|---|---|---|
| Offline-testit kohteessa `tests/` | **Suoritettu** | kaikki testit läpäisevät Windowsissa Python-versioilla 3.11, 3.12, 3.13 ja 3.14: 3.13.14:llä laboratorioympäristössämme ja muilla versioilla uudessa virtuaaliympäristössä, joka luotiin komennolla `requirements.txt`. Testeillä tarkistetaan pyyntöjen rakenteet, pisteytys, työkalun suojaukset, siivous ja tämä README-tiedosto valepalvelua vasten. Yksi testi, jossa verrataan tietojoukkoa Foundry Local -lisäosan sisältöön, ohitetaan, jos kyseinen kansio puuttuu |
| Komentosarja 01, ensimmäinen vastaus | **Suoritettu kokonaan** | yksi reaaliaikainen ajo Foundry-projektia vasten, jossa oli GlobalStandard gpt-5.4-mini -käyttöönotto, 2026-12-11, natiivilla käyttöönotolla: 2 pyyntöä, 1 mallikutsu, noin 10 sekuntia, vastauksen tila `completed`. Käyttöönottoraportti vastasi käyttöönottoa, ja `Model:` rivillä tulostettiin käyttöönoton nimi |
| Kohdan 2 luettelo kohteessa `02_model_connections.md` | **Suoritettu kokonaan** | 2 vain luku -pyyntöä. Käyttöönottojen luettelossa näkyi käyttöönotto mallin, version ja tyypin kanssa, ja yhteyksien luettelo oli tyhjä. Tilillä oli laajemmat roolit kuin Foundry User, joten tämä ei osoita, mitä pelkällä Foundry User -roolilla voi lukea |
| Komentosarja 03, kehoteagentti | **Suoritettu kokonaan** | 6 pyyntöä, 3 mallikutsua, noin 24 sekuntia (agentin luominen vei niistä noin 11 sekuntia). Tallennetussa versiossa käytettiin käyttöönottoa, työkalun edestakainen kutsu toimi, agentti poistettiin ja myöhemmässä haussa ei löytynyt jäljelle jäänyttä agenttiamme |
| Komentosarja 04, jossa `--limit 5` | **Suoritettu (savutesti)** | 18 pyyntöä, 14 mallikutsua, noin 36 sekuntia. Molemmat reitit saivat 4/5 oikein |
| Komentosarja 04, kaikki 20 kysymystä | **Suoritettu kokonaan** | 49 pyyntöä, 45 mallikutsua (kustannustaulukossa on vähimmäisarvot), noin 78 sekuntia ja noin 12 400 tokenia. Reitti 1 sai 18/20 oikein ja reitti 2 17/20, ja yksi `invalid` vastaus (katso [Arviointiharjoitus](#evaluation-exercise)). Tämä on yksi ajo: pisteistä ei voi päätellä, kumpi reitti on parempi |
| Komentosarja 05, jossa `--limit 5` | **Suoritettu (savutesti)** | yksi reaaliaikainen ajo Python 3.13.14:llä samantyyppistä käyttöönottoa vasten, 2026-12-12, noin 32 sekuntia: 13 mallikutsua (5 ajossa A ja 8 ajossa B) sekä käyttöönoton haku; projektin agenttiluetteloon ei jäänyt mitään. Malli latasi taidon 3 kysymykselle viidestä. Molemmissa ajoissa saatiin 4/5 oikein ja tehtiin sama virhe, joten tämä ajo ei osoita, auttaako taito. Ajo B käytti 6 706 syötetokenia, kun ajo A käytti 624. Komentosarjaa 05 ei suoritettu kaikilla 20 kysymyksellä **Ei suoritettu** |
| Väärä käyttöönoton nimi tai keksitty yhteysviite | **Suoritettu** | tuntematon käyttöönoton nimi tuotti HTTP 404 -virheen, ja keksitty `<connection-name>/<model-name>` viite tuotti HTTP 400 -virheen (yhteyttä ei löytynyt). Komentosarjat 01, 03 ja 04 pysähtyivät viesteihin, jotka on kuvattu kohdassa [Vianmääritys](#troubleshooting). Komentosarja 03 poisti silti agenttinsa, eikä komentosarja 04 yrittänyt reittiä 2 tai toista mallia |
| Oikea projektin yhteys ja kohdan A osa kohteessa `02_model_connections.md` | **Ei suoritettu** | projektissamme ei ollut yhteyttä, joten kokeiltiin vain keksittyä viitettä |
| Foundry User ainoana roolina | **Ei vahvistettu** | reaaliaikaisessa ajossa käyttämällämme tilillä oli myös laajempia rooleja. Microsoft Learnin suositus on ainoa näyttö siitä, että pelkkä Foundry User riittää |
| Virheelliset työkalun argumentit reaaliajossa | **Ei suoritettu** | emme saaneet oikeaa mallia lähettämään niitä. Offline-testeissä tarkistetaan, ettei työkalu suoritu niiden perusteella |
| HTTP 429 (kiintiö) | **Ei suoritettu** | tähän tarvitaan käyttöönotto, jolla on pieni kiintiö |
| Muut mallit tai käyttöönottotyypit | **Ei suoritettu** | reaaliajossa käytettiin yhtä käyttöönottoa |
| Reaaliajossa käytetyn mallin elinkaaritarkistus | **Hylätty** | kurssin elinkaaritarkistus (`etc/model-preflight`) hylkäsi tämän käyttöönoton pitkäaikaisena esimerkkinä 2026-12-11. Microsoft Learn ilmoittaa mallin käytöstäpoistopäivän (2027-09-21) mutta ei vanhentumispäivää. Käytännön mukaan vanhentumisvaihe alkaa 12 kuukautta julkaisun jälkeen, noin 2027-03-17; sen jälkeen mallia voivat käyttää vain nykyiset asiakkaat. Tämä on kurssin edellyttämän kuuden kuukauden sisällä. Emme myöskään tarkistaneet käyttöönoton päivityskäytäntöä. Siksi tämä lisäosa ei nimeä sinulle käyttöönotettavaa mallia: suorita tarkistus valitsemallesi mallille |
| Kaikki muu, joka kuvaa reaaliaikaista toimintaa | **Ei suoritettu** | tiedot ovat peräisin Microsoft Learnistä ja asennetun paketin lähdekoodista |
| Komentosarjat oikeaa projektia vasten Python-versioilla 3.11, 3.12 ja 3.14 | **Ei suoritettu** | suoritimme niillä offline-testit mutta emme komentosarjoja. Reaaliajossa käytimme Windowsissa Python-versiota 3.13.14 |
| macOS ja Linux | **Ei suoritettu** | bash-komennot on laadittu PowerShell-komennoista, eikä niitä ole suoritettu |
| Portaalin vaiheet ja roolien nimet | **Ei suoritettu** | ne perustuvat tulkintaamme Microsoft Learnistä. Emme selanneet portaalia, ja valikoiden nimet muuttuvat |
| Uudemmat pakettijulkaisut | **Ei suoritettu** | uudempia julkaisuja on olemassa kuin kohdassa `requirements.txt`kiinnitetyt versiot. Päivitä vasta, kun olet suorittanut offline-testit uudelleen |

## Suorita offline-testit

Kohteessa olevat testit `tests/` eivät vaadi tiliä, sisäänkirjautumista eivätkä verkkoyhteyttä. Ne käyttävät valetunnistetietoja ja valepalvelua samassa prosessissa ja tarkistavat jokaisen komentosarjojen rakentaman pyynnön: päätepistepolun, rungon kentät sekä sen, ettei projektin Responses-reitti sisällä `api-version`, työkalun skeeman ja agentin version kiinnityksen. Niillä tarkistetaan myös pisteytys, työkalun suojaukset ja siivous sekä se, että tämä README-tiedosto ja `02_model_connections.md` vastaavat koodia: lainatut viestit, kustannustaulukko, kiinnitetyt versiot ja kohdan 2 luettelointikomentosarja.

```text
python -m unittest discover -s tests
```

Suorita se tästä kansiosta virtuaaliympäristön ollessa aktiivinen. Ajoissamme se kesti noin 8 sekuntia hiljaisella tietokoneella ja useita minuutteja erittäin kuormitetulla tietokoneella, pääasiassa siksi, että Python lataa suuret paketit. Lopussa pitäisi näkyä `OK` . Yksi testi, jossa tietojoukkoa verrataan Foundry Local -lisäosan kopioon, ohitetaan, jos kyseinen kansio puuttuu.

Näiden testien läpäiseminen osoittaa, että *koodi* muodostaa odotetunlaiset pyynnöt. Se **ei** osoita, että oikea Foundry-palvelu hyväksyy ne: yllä olevan taulukon reaaliaikainen ajo on erillinen tarkistus, ja se kattaa vain taulukossa kuvatut asiat.

## Tämän kansion tiedostot

| Tiedosto | Kuvaus |
|---|---|
| `README.md` | tämä oppitunti |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | hakee käyttöönoton ja lähettää sitten yhden kehotteen Responses API:n kautta |
| [`02_model_connections.md`](02_model_connections.md) | opettajan opas ja vain luku -oppilasharjoitus natiiveista käyttöönotoista ja projektin yhteyksistä |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | luo tilapäisen kehoteagentin, kutsuu sitä ja poistaa sen |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | suorittaa samat kysymykset kahden Agent Framework -reitin kautta ja vertailee niitä |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | valinnainen: suorittaa samat kysymykset tekstiagentin taidon kanssa ja ilman sitä |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | taitokansion offline-tarkistukset (vain vakiokirjasto, ei verkkoyhteyttä). Komentosarja 05 suorittaa sen ennen pyyntöjen lähettämistä |
| [`skills/`](skills/support-triage/SKILL.md) | komentosarjan 05 käyttämä taito: `support-triage/SKILL.md` ja `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | komentosarjojen yhteiset apuohjelmat: ohjeet, pisteytys, työkalu ja virheilmoitukset. Ne eivät tee verkkokutsuja |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 keksittyä kysymystä oikeine luokituksineen; sama tiedosto kuin Foundry Local -lisäosassa |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | täsmälliset testaamamme pakettiversiot |
| `tests/` | offline-testit |

## Viitteet

* [Määritä Microsoft Foundry -resurssit](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundryn roolipohjainen käyttöoikeuksien hallinta](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK:n yleiskatsaus](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API:n pika-aloitus](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Kehoteagentin pika-aloitus](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Yhdistetyt mallit](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry mallipalveluntarjoajana](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agenttitaidot](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), joka sisältää linkin avoimeen Agent Skills -määritykseen
* [Kiintiöt](https://learn.microsoft.com/azure/foundry/how-to/quota) ja [alueellinen saatavuus](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Käyttöönottotyypit](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) ja [varatun suoritustehon laskutus](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Laskutuksen perusteet](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [arvioi kustannukset](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) ja [hallitse kustannuksia](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Asenna Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Mitä seuraavaksi

* Lue [`02_model_connections.md`](02_model_connections.md) jos ohitit sen.
* Katso, miten omalla tietokoneellasi käytettävä malli vertautuu käyttämällä [Foundry Local](../X2-FoundryLocal/README.md).
* Lue kurssin [tekoälyn etiikan oppitunti](../../7-Ethics/README.md), ja noudata arviointiharjoituksen käytäntöjä: ilmoita nimittäjä, tarkista yksi virhe käsin äläkä koskaan keksi pistemäärää.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->