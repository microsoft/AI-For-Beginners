# Mallien ennakkotarkistukset

Kaksi pientä tarkistusta, joiden avulla avustaja voi osoittaa päivätyllä näytöllä, että
mallia voidaan käyttää oppitunnilla. Suorita toinen ennen kuin mallista riippuva esimerkki
yhdistetään tai julkaistaan, ja säilytä sen tuloste pull requestin yhteydessä.

| Työkalu | Mihin kysymykseen se vastaa? | Tiedosto |
|---|---|---|
| Elinkaaren ennakkotarkistus | Tarjoillaanko tätä pilvimallia juuri tällä versiolla, alueella ja käyttöönoton tyypillä edelleen kuusi kalenterikuukautta tarkistuspäivän jälkeen? | `lifecycle_preflight.py` |
| Foundry Local -ennakkotarkistus | Voidaanko tätä Foundry Local -aliasta käyttää oppitunnilla koneessa, jossa on kiinnitetty SDK-versio? | `foundry_local_preflight.py` |

Molemmat työkalut käyttävät vain Pythonin vakiokirjastoa. Kumpikin koostuu tavallisista
funktioista, jotka ottavat viitepäivän ja tiedot ja palauttavat päätöksen perusteluineen
sekä ohuen komentorivikäyttöliittymän. Elinkaaren ennakkotarkistus lukee kaksi JSON-tiedostoa,
jotka annat sille, eikä tee verkkopyyntöjä. Foundry Local -ennakkotarkistus lukee
tallennettuja luettelotiedostoja; vain valinnainen `--live` koetesti käyttää asennettua SDK:ta.
Kumpikaan työkalu ei lataa mallia eikä käynnistä Foundry Local -palvelua.

| Palautuskoodi | Päätös | Merkitys |
|---|---|---|
| 0 | HYVÄKSYTTY | Jokainen kohde läpäisi kaikki säännöt. |
| 1 | HYLÄTTY | Vähintään yksi sääntö hylkäsi kohteen. |
| 2 | EI SUORITETTU | Mitään ei todistettu: tietoja, työkaluja tai kirjautumista ei ollut. Tämä ei ole virhe eikä hyväksyntä. Myös komentorivin jäsennysvirhe johtaa koodiin 2. |

Kumpikin työkalu tulostaa JSON-tuloksen vakiotulosteeseen ja lyhyen yhteenvedon vakiovirheeseen. Kun käytät
PowerShelliä, lue palautuskoodi komennolla `$LASTEXITCODE`. `--output PATH` kirjoittaa myös
JSON-tiedoston UTF-8-muodossa.

Hyväksytty tulos on päivätty tallenne, ei takuu. Palveluntarjoajat voivat muuttaa
aikataulua, myös poistaa mallin käytöstä kiireellisesti. Suorita ennakkotarkistus uudelleen
ennen yhdistämistä ja julkaisua, sen jälkeen kuukausittain sekä heti elinkaari-ilmoituksen
jälkeen. Tarkoituksella ei ole luetteloa ”turvallisista” malleista: näyttönä toimii
päätös. Ennakkotarkistukset eivät tarkista pilvikäyttöönoton käyttöoikeuksia, kiintiötä,
yhteyksiä tai työkalutukea.

## Testien suorittaminen

Suorita komento repositorion juuresta:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testit eivät tarvitse verkkoyhteyttä, Azure-tilausta eivätkä Foundry Localia. Ne käyttävät
kohdassa `fixtures/` olevia tiedostoja ja testikaksoiskappaleita, ja epäonnistuvat, jos ennakkotarkistus avaa
verkkoyhteyden. Ne läpäisevät testit Python-versioilla 3.10, 3.11, 3.12, 3.13, 3.14 ja 3.15.2
(suoritettiin vain Windowsissa 2026-12-12). Jotkin testit luovat lyhytaikaisia `scratch-*`
kansioita testitiedostojen viereen ja poistavat ne; poista mahdollisesti jäljelle jääneet kansiot keskeytyneen
suorituksen jälkeen.

## Elinkaaren ennakkotarkistus

### Mitä se ratkaisee

Jokaisesta toimitettavasta esimerkistä ennakkotarkistus ottaa mallin, tarkan version,
sijainnin, käyttöönoton tyypin ja päivityskäytännön muodostaman yhdistelmän ja vertaa sitä elinkaaritietueeseen.
Piilotetut riippuvuudet, kuten (arvioija, työkalumalli, agentin määritelmä tai
reititin,) kuuluvat samojen sääntöjen piiriin, ja hylätty riippuvuus hylkää esimerkin. Käyttöönoton
nimi tai ympäristömuuttuja ei ole mallin yksilöintitieto: kirjaa ylös, mihin se
viittaa.

Katkaisupäivä on viitepäivä plus kuusi kalenterikuukautta; päivä rajataan kuukauden viimeiseen
päivään: 2026-12-11 antaa tulokseksi 2027-06-11 ja 2026-08-31 tulokseksi 2027-02-28. Esimerkki
hyväksytään vain, jos sekä käytöstäpoisto että eläkkeelle siirto ovat
katkaisupäivää myöhempiä. Katkaisupäivälle osuva merkkipäivä johtaa hylkäykseen. Eläkkeelle siirron jälkeen
mallille tehdyt pyynnöt palauttavat `410 Gone`.

Työkalu toimii suljetusti: epäselvässä tilanteessa hyväksyntää ei anneta. Hylkäykselle on kaksi tyyppiä:

| Tyyppi | Milloin | Mitä avustaja voi tehdä |
|---|---|---|
| poissuljettu | Näyttö osoittaa, ettei malli sovi: vaihe on esikatselu, vanha, käytöstä poistuva, poistettu käytöstä tai eläkkeelle siirretty; merkkipäivä osuu tarkastelujaksolle; tai päivityskäytäntö tai käyttöönotto voi vaihtaa toiseen versioon. | Valitse toinen malli. |
| varmentamaton | Näyttö puuttuu, on vanhentunutta tai ristiriitaista, koskee toista aluetta, käyttöönoton tyyppiä tai versiota, tai päivämäärä on vain alaraja, joka ei ole katkaisupäivää myöhempi. | Korjaa näyttö tai tarjoa vain paikallista harjoitusta. |

### Alarajat ja vaiheet

Tietueessa päivämäärä voidaan merkitä alarajaksi, joka tarkoittaa ”ei aikaisemmin kuin”. Alaraja, joka on
katkaisupäivää myöhempi, läpäisee tarkistuksen; katkaisupäivälle tai sitä ennen osuva alaraja on varmentamaton, koska
todellisen päivämäärän ei tiedetä olevan myöhempi. Alarajat ovat sallittuja vain, kun
tietueessa lukee `cloud` on `public` ja `fine_tuned` on `false`. Se,
noudattaako julkaisija poikkeuksellista elinkaarta, on tarkistajan päätös, ei
työkalun.

Älä johda alarajaa pelkästään käytäntöön perustuvalla laskutoimituksella. Julkaistu
käytöstäpoistoajankohta versiolle `gpt-5.2` on `2025-12-11` 2027-06-08 eli kolme päivää ennen
version päivämäärää plus 18 kuukautta (2027-06-11), joten käytännön perusteella laskettu päivämäärä
voi olla todellista päivämäärää myöhempi. Kirjaa alaraja vain, jos jokin
asiakirja takaa sen, ja nimeä kyseinen asiakirja näytössä.

Vain `GenerallyAvailable` (tai `GA`) läpäisee tarkistuksen. Models API voi ilmoittaa myös arvon
`Stable`, jonka ennakkotarkistus tulkitsee varmentamattomaksi: varmista vaihe
käytöstäpoistoaikataulusta ja kirjaa `GenerallyAvailable` se näytön yhteyteen.

### Syötteet

Kaksi JSON-tiedostoa. Kohdassa `fixtures/lifecycle/` olevat esimerkkitiedostot näyttävät kaikki kentät.

Luettelo on objekti, jossa on `samples` luettelo (myös pelkkä luettelo käy), jossa on yksi
tietue kutakin toimitettavaa esimerkkiä kohti:

| Kenttä | Merkitys |
|---|---|
| `sample_path` | Muistikirja-, komentosarja- tai oppituntitiedosto, jossa mallia käytetään. |
| `publisher` | Valinnainen. Mallin julkaisija. |
| `model` | Mallin nimi siinä muodossa, jossa palveluntarjoaja julkaisee sen. |
| `version` | Tarkistettu tarkka versio. `latest`, `default`, `auto` ja tyhjä arvo hylätään. |
| `location` | Käyttöönoton Azure-alue. |
| `deployment_type` | Käyttöönoton SKU, esimerkiksi `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` myös hyväksytään). Käytäntö, joka voi vaihtaa käyttöönoton toiseen versioon, hylätään. |
| `resolved_version` | Valinnainen. Versio, jota käyttöönotto tällä hetkellä palvelee. Arvo, joka poikkeaa arvosta `version` , hylätään muuttuneena aliaksena. |
| `dependencies` | Valinnainen. Piilotetut riippuvuudet, joista jokaisella on `role` sekä samat yhdistelmän kentät, esimerkiksi arvioijamalli. |

Elinkaaritiedot ovat objekti, jossa on `records` luettelo (myös pelkkä luettelo käy)
ja `authenticated`:

| Kenttä | Merkitys |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Yhdistelmä, jota tietue kuvaa. Toista aluetta tai käyttöönoton tyyppiä koskeva tietue ei ole näyttöä tästä yhdistelmästä. |
| `cloud`, `fine_tuned` | Alarajan sallimiseen tarvitaan molemmat: `public` ja `false`. |
| `stage` | `GenerallyAvailable` tai `GA` läpäisee tarkistuksen. `Preview` ja `Legacy` suljetaan pois, samoin kuin `Deprecating`, `Deprecated` ja `Retired`. |
| `deprecation_date`, `retirement_date` | Päivämäärä, kuten `2027-06-08` , tai päivämäärä ja kellonaika. Puuttuva tai virheellinen arvo tulkitaan varmentamattomaksi. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` , kun päivämäärä on vain alaraja. |
| `deprecation_evidence`, `retirement_evidence` | Teksti, joka kertoo, mistä kukin päivämäärä on peräisin. Pakollinen. |
| `sources` | Vähintään yksi lähde: dokumentaatiolinkki tai suoritettu komento. |
| `checked_utc` | UTC-päivämäärä, jolloin tiedot luettiin. Tarkistus on vanhentunut, jos se on yli yhden kalenterikuukauden viitepäivää vanhempi. |
| `authenticated` | Itse ilmoitettu: ennakkotarkistus ei voi varmistaa tätä. `false` tarkoittaa, että tiedot vietiin ulos kirjautumatta; se ei ole näyttöä, ja suoritus on EI SUORITETTU. |

### Suorita tarkistus

Määritä `--reference-date` tulosteen pitämiseksi samana joka päivä; jätä se pois
käyttääksesi tämän päivän UTC-päivämäärää.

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

Regressiotestien luettelo sisältää versiot `gpt-5.2` versio `2025-12-11`, `gpt-4o-mini`
versio `2024-07-18` sekä Mistral-mallin, jonka käytöstäpoisto mainitaan vain
aikataulun alaviitteessä. Kaikki kolme hylätään tuona päivänä:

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

Ilman kirjautumista viedyt tiedot eivät ole näyttöä. Suoritus on EI
SUORITETTU, eikä verkkopyyntöjä tehdä:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Voit tarkistaa omat esimerkkisi osoittamalla saman komennon omiin tiedostoihisi:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Tyhjä luettelo, puuttuva tai lukukelvoton tiedosto sekä elinkaaritiedosto, jossa ei ole
tietueita, johtavat myös tulokseen EI SUORITETTU, koska mitään ei tarkistettu.

### Tuloksen lukeminen

Jokaisesta esimerkistä luodaan JSON-tulokseen yksi tarkistustietue `review_records` luetteloon. Liitä
tietue pull requestiin.

| Tarkistustietueen kenttä | JSON-avain |
|---|---|
| Esimerkin polku | `sample_path` |
| Malli ja versio | `model`, `version` ja `resolved_version` |
| Sijainti | `location` ja `deployment_type` |
| Vaihe | `stage` |
| Näyttö molemmista merkkipäivistä | `deprecation.evidence` ja `retirement.evidence`, kummallakin oma `date` ja `basis` (`exact` tai `lower_bound`) |
| Lähteet | `sources` |
| Tarkistuspäivä UTC-aikana | `checked_utc` |
| Tarkistaja | `reviewer` |
| Katkaisupäivä | `cutoff` |
| Päätös | `decision`, `rejection_kind` ja `reasons` |
| Seuraava tarkistus | `next_review`: kuukausi viitepäivän jälkeen tai aiemmin, jos merkkipäivä on siirtymässä tarkastelujaksolle. Vain hyväksytyllä esimerkillä on seuraava tarkistuspäivä. |

Ylätason avain `network_calls` on aina `0`. Se on vakio, ei mittaustulos:
suojaustestit varmistavat, ettei kumpikaan työkalu tuo verkkoyhteysmoduulia ja ettei suoritus avaa
verkkopistoketta.

### Kerää tiedot vain luku -tilassa

Käytä vain luku -lähteitä ja nimeä ne kohdassa `sources`:

- Mallien käytöstäpoistoaikataulu ja käytöstäpoistokäytäntö Microsoft Learnissa:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ja
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Alueellinen malliluettelo (Models - List, API 2024-10-01), joka ilmoittaa
  `lifecycleStatus` ja `deprecation.inference`, käytöstäpoistopäivämäärän:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI -kysely `az cognitiveservices model list --location <region>`
  lukee alueelliset mallien metatiedot. Tulosteen rakennetta ei ole varmennettu tätä
  työkalua varten, joten kopioi arvot JSON-tiedostoon käsin ja nimeä komento
  lähteeksi.

Learnin käyttöoikeusviitteen mukaan mallien luettelointi edellyttää oikeutta
`Microsoft.CognitiveServices/locations/models/read` ja käyttöönottojen luettelointi
edellyttää oikeutta `Microsoft.CognitiveServices/accounts/deployments/read`. Sisäänrakennetulla
Reader-roolilla on käyttöoikeus `*/read` ohjaustasossa, joten se kattaa molemmat. Tämä tieto on peräisin
dokumentaatiosta; sitä ei testattu tilausta vasten.

Älä koskaan lisää näihin tiedostoihin avaimia, tunnuksia, vuokraajan tai tilauksen tunnuksia äläkä päätepisteitä.
Testit etsivät tämän kansion tiedostoista GUID-tunnuksia, Azure-resurssipolkuja ja
päätepisteiden isäntänimiä, haltijatunnuksia, avaimia muistuttavia merkkijonoja ja käyttäjäprofiilien polkuja,
mutta ne eivät voi tarkistaa omia tiedostojasi.

### Jaetun käyttöönoton validointi (kouluttajat)

Jaettu käyttöönotto on sellainen, jota luokka käyttää projektin yhteyden tai
yhdyskäytävän kautta. Nämä vaiheet lukevat vain metatietoja:

1. Lue käyttöönoton mallin nimi, versio ja julkaisija (`properties.model`),
   sen SKU (`sku.name`) ja sen päivitysvaihtoehto (`properties.versionUpgradeOption`).
   Käyttöönotot – List -viite (API 2024-10-01) kuvaa ne:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Azure CLI -komentoa käyttöönottojen luetteloimiseen ei ole varmennettu tässä.
2. Kirjoita yksi inventaariomerkintä. `deployment_type` on SKU-nimi. Lisää
   tarkistamasi versio kohtaan `version` ja käyttöönoton tällä hetkellä tarjoama versio kohtaan
   kohtaan `resolved_version`; ristiriita hylätään. Päivityskäytännön on oltava
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ja
   `OnceCurrentVersionExpired` voi siirtää käyttöönoton toiseen versioon, ja
   käyttöönotto, jossa ei ole määritettyä versiota, saa oletusarvon, joka voi muuttua.
3. Luettele piilotetut riippuvuudet (arvioijat, työkalumallit, agenttimääritykset,
   reitittimet) kuten `dependencies`.
4. Kun projektin yhteys tai yhdyskäytävä on mallin edessä, tarkista
   molemmat päät ja todellinen taustajärjestelmän versio. Toimiva yhteys ei tarkoita mallin
   hyväksyntää.
5. Suorita ennakkotarkistus uudelleen jokaisen versio-, alue- tai SKU-muutoksen jälkeen, palveluntarjoajan
   ilmoituksen jälkeen sekä kuukausittain.

## Foundry Localin ennakkotarkistus

### Mitä tarkistetaan

Tarkistukset suoritetaan tässä järjestyksessä. Python ja SDK saadaan ympäristöstä,
luettelotarkistukset kahdesta tallennetusta luettelotiedostosta ja koetus suoritetaan reaaliajassa:

1. Python on versio 3.11–3.14, kiinnitetyn SDK:n versioväli.
2. Asennettu `foundry-local-sdk` on täsmälleen kiinnitetty julkaisu.
3. Alias on luettelossa. Mitään muuta mallia ei käytetä sen sijasta.
4. Alias ja sen suoritinvariantti ovat peräisin lähteestä `Public` ja niiden
   `apache-2.0` tai `MIT` lisenssi on käytettävissä; suoritinvariantissa on ilmoitettu latauskoko. Koko
   ilmoitetaan, jotta oppija näkee sen ennen latausta.
5. Agenttioppitunti edellyttää, että luettelon työkalukutsulippu on tosi. Epätosi arvo
   ja tilanne, jossa luettelo ei ilmoita lippua, tarkoittavat molemmat, ettei malli kelpaa.
6. Koetus onnistuu. Mallin kelpoisuus ratkaistaan sen toiminnan, ei lipun perusteella: malli
   voi ilmoittaa lipun arvoksi tosi ja silti epäonnistua työkalun edestakaisessa kutsussa. Keskusteluoppitunti
   edellyttää lyhyttä vastausta ja agenttioppitunti työkalun edestakaista kutsua.

Ilman `--live` koetusta ei suoriteta, joten paras mahdollinen tulos on EI SUORITETTU
(`probe_not_run`, tai `sdk_not_installed` jos SDK puuttuu). Vain läpäisty
koetus hyväksytään. Hylkäys ohittaa aina EI SUORITETTU -syyn, ja molemmat
luetellaan.

Puuttuva alias on tässä hylkäysperuste. Oppitunnissa alias ratkaistaan koodissa
suoritushetkellä ja ohitetaan selkeän viestin kanssa; älä koskaan käytä toista mallia sen sijasta.

### Tallenna luettelo

Työkalu lukee luettelon kahdesta Foundry Localin CLI:llä tallennetusta tiedostosta:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

CLI:n ensimmäinen käynnistyskerta käynnistää Foundry Local -palvelun ja voi ladata
suorituksen tarjoajia. Ennakkotarkistus ei koskaan suorita CLI:tä. Windows PowerShell 5.1
kirjoittaa UTF-16-muodossa, kun tuloste ohjataan merkinnällä `>`; työkalu lukee vain UTF-8-muotoa ja ilmoittaa
`catalog_unreadable` arvaamisen sijaan.

### Suorita se

Agenttioppitunti aliaksella, jonka luettelolippu on epätosi:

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

Tarkistuspäivä on tämän päivän päivämäärä UTC-aikavyöhykkeellä. Tässä koneessa ei ole Foundry Localia, joten
hylkäys luetellaan EI SUORITETTU -syyn rinnalla. Alias, joka läpäisee
kaikki luettelotarkistukset koneessa, jossa ei ole Foundry Localia, saa tuloksen EI SUORITETTU, mikä
ei koskaan tarkoita epäonnistumista eikä latausta:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python ja SDK

| Python | Asennettu SDK | Tulos |
|---|---|---|
| 3.11–3.14 | `foundry-local-sdk` 2.4.1 | Jatka luettelotarkistuksiin. |
| 3.11–3.14 | Mikä tahansa muu versio | HYLÄTTY, `sdk_outside_pin`. |
| 3.11–3.14 | Ei mitään | EI SUORITETTU, `sdk_not_installed`. |
| 3.15 tai uudempi tai alle 3.11 | Mikä tahansa | HYLÄTTY, `python_version_unsupported`. |

Kiinnitä SDK:n versio oppitunnin requirements-tiedostossa näin:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Versioiden 2.4.1 ja 2.5.0 wheel-paketit määrittävät `Requires-Python: <3.15,>=3.11`. Ilman
merkintää pip ratkaisee Python 3.15:ssä hiljaisesti vanhan 1.2.x-version (1.2.4 havaittiin
käytössä) sen sijaan, että asennus epäonnistuisi. Merkinnän kanssa pip ilmoittaa virheestä selvästi. Älä koskaan suorita
`pip install foundry-local`: kyseinen nimi on asiaan liittymätön kolmannen osapuolen paikkamerkki.
Asenna organisaatiosi hyväksymästä pakettivarastosta. Ennakkotarkistus on
pip-tarkistusta tiukempi: `==`esijulkaisu-, jälkijulkaisu- tai paikallinen versio, kuten
`2.4.1+cpu` ei kelpaa. `sdk_outside_pin`.

Kun versiokiinnitys valittiin, tallennetut savutestit osoittivat, että virallinen säätyökulku
vastasi oikein versiolla `qwen2.5-0.5b` SDK:n versioilla 2.2.1, 2.3.0, 2.3.1, 2.4.0
ja 2.4.1, mutta SDK 2.5.0 hylkäsi sen. Suorita reaaliaikainen koetus ennen kuin muutat
versiokiinnitystä.

### Reaaliaikainen koetus

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Kun käytössä on `--live` eikä luettelotiedostoja ole, alias- ja varianttiluettelot saadaan
asennetusta SDK:sta. Kun molemmat luettelotiedostot ovat käytettävissä, tiedostot tarjoavat luettelon ja SDK:ta
käytetään vain koetukseen. `--cache-dir` määrittää SDK:n käyttämään mallivälimuistia.

- Variantin on oltava jo paikallisessa välimuistissa. Välimuistista puuttuva variantti
  ohitetaan (tuloksella EI SUORITETTU, `probe_skipped`) eikä sitä koskaan ladata.
- Keskusteluoppitunti läpäisee tarkistuksen, kun vastaus on 1–40 sanaa pitkä.
- Agenttioppitunti läpäisee työkalun edestakaisen kutsun vain luku -työkalulla,
  `lookup_course_topic`: mallin on kutsuttava työkalua, käytettävä oikeaa nimeä ja
  kelvollisia argumentteja, haun on löydettävä aihe ja lopullisen vastauksen on
  hyödynnettävä tulosta.
- Koetusvirheen teksti lyhennetään 500 merkkiin. Se voi sisältää paikallisia polkuja, joten
  lue se ennen sen jakamista.
- Ennakkotarkistus ei koskaan kutsu SDK:n toimintoja, jotka lataavat mallin tai
  suorituksen tarjoajia, rekisteröivät mallin tai käynnistävät verkkopalvelun. Testi epäonnistuu, jos
  jokin näistä nimistä esiintyy koodissa.
- Reaaliaikaista polkua ei ole vielä suoritettu oikealla SDK:lla. Katso tämän tiedoston loppu.

### Paikallisten mallien elinkaari

Foundry Localin elinkaarta tai käytöstäpoistokäytäntöä ei löytynyt. Kirjaa pull requestiin "ilmoitusta
ei löytynyt" sekä päivämäärä ja tarkistamasi lähteet ja
tarkista asia uudelleen ennen julkaisua ja kuukausittain. Ennakkotarkistus ei voi tehdä tätä
puolestasi. Se voi vain huomata, että alias on poistunut luettelosta (`alias_missing`).

A `phi-3` alias tuo näkyviin varoituksen `older_family`: suosi uutta malliperhettä uusissa
esimerkeissä. Tämä on ajantasaisuuteen liittyvä suositus, ei käytöstäpoistoilmoitus, eikä varoitus
koskaan muuta päätöstä.

## Säännöt ja niiden testit

Jokaisella säännöllä, EI SUORITETTU -syyllä ja varoituksella on testi nimeltä `test_` sekä sen
koodi. Tietoturvatesti tiedostossa `tests/test_guards.py` epäonnistuu, jos nämä taulukot ja
koodi eivät vastaa toisiaan.

### Elinkaarisäännöt

| Sääntö | Tyyppi | Merkitys | Testi |
|---|---|---|---|
| `inventory_incomplete` | ei varmennettu | Esimerkkipolku, malli, sijainti tai käyttöönottotyyppi puuttuu. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | ei varmennettu | Versio on tyhjä, latest, default tai auto eikä täsmälleen tarkistettu versio. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | poissuljettu | Käyttöönotto ratkaisee käyttöön eri version kuin tarkistettu versio. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | poissuljettu | Päivityskäytäntö voi siirtää käyttöönoton toiseen versioon. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | ei varmennettu | Päivityskäytäntöä ei ole kirjattu. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | ei varmennettu | Mallille ja versiolle ei ole elinkaaritietuetta. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | ei varmennettu | Tietueet koskevat toista sijaintia, joten tästä sijainnista ei ole näyttöä. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | ei varmennettu | Tietueet koskevat toista käyttöönottotyyppiä, joten tästä tyypistä ei ole näyttöä. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | ei varmennettu | Kaksi samaa yhdistelmää koskevaa tietuetta on eri mieltä vaiheesta tai päivämääristä. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | poissuljettu | Vaihe on esikatselu. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | poissuljettu | Vaihe on vanhentunut. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | poissuljettu | Vaihe on poistumassa käytöstä, poistettu käytöstä tai eläkkeellä. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | ei varmennettu | Vaihe ei ole yleisesti saatavilla eikä ennakkotarkistuksen tuntema (esimerkiksi Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | ei varmennettu | Käytöstäpoistopäivä puuttuu tai se ei ole päivämäärä. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | ei varmennettu | Eläkkeelle siirtymisen päivämäärä puuttuu tai se ei ole päivämäärä. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | poissuljettu | Käytöstäpoisto tapahtuu katkaisupäivänä tai sitä ennen (ei varmennettu, kun päivämäärä on alaraja). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | poissuljettu | Eläkkeelle siirtyminen tapahtuu katkaisupäivänä tai sitä ennen (ei varmennettu, kun päivämäärä on alaraja). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | ei varmennettu | Alaraja kelpaa vain julkisessa pilvessä käytettävälle mallille, jota ei ole hienosäädetty. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | ei varmennettu | Virstanpylvään päivämäärän lähdettä ei ole osoitettu tekstissä. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | ei varmennettu | Tietueessa ei ole lueteltu lähdettä. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | ei varmennettu | UTC-tarkistuspäivä puuttuu, ei ole päivämäärä tai on viitepäivämäärää myöhempi. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | ei varmennettu | Tarkistuspäivä on yli kalenterikuukauden viitepäivämäärää vanhempi. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | poissuljettu tai ei varmennettu, kun riippuvuus on | Piilotettu riippuvuus (arvioija, työkalumalli, agenttimääritys, reititin) ei läpäissyt samoja sääntöjä. | `LifecycleRuleTests.test_ineligible_dependency` |

### Elinkaari: EI SUORITETTU

| Syy | Tyyppi | Merkitys | Testi |
|---|---|---|---|
| `no_inventory` | ei suoritettu | Inventaario ei sisällä yhtään julkaistua esimerkkiä, joten mitään ei tarkistettu. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ei suoritettu | Elinkaaritietueita ei ole, joten mitään ei voida todentaa. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ei suoritettu | Elinkaaritiedot vietiin ilman sisäänkirjautumista, joten ne eivät ole näyttöä. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ei suoritettu | Datatiedosto puuttuu, ei ole UTF-8-koodattua JSON-muotoa tai sen rakenne on väärä. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Localin säännöt

| Sääntö | Tyyppi | Merkitys | Testi |
|---|---|---|---|
| `python_version_unsupported` | hylätty | Pythonin versio ei ole 3.11–3.14 eli kiinnitetyn SDK:n versiovälin sisällä. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | hylätty | Asennettu foundry-local-sdk ei ole täsmälleen kiinnitetty julkaisu. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | hylätty | Alias ei ole luettelossa. Mitään muuta mallia ei käytetä sen sijasta. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | hylätty | Alias-tietue tai sen suoritinvariantti ei ole peräisin Public-lähteestä. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | hylätty | Lisenssi puuttuu tai se ei ole apache-2.0 tai MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | hylätty | Aliaksella ei ole suoritinvarianttia. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | hylätty | Suoritinvariantissa ei ole ilmoitettu latauskokoa. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | hylätty | Agenttioppitunti edellyttää työkalukutsuja, ja katalogin lippu on false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | hylätty | Agenttioppitunti edellyttää työkalukutsuja, eikä katalogissa ole lippua. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | hylätty | Testi suoritettiin, eikä malli läpäissyt sitä lipun arvosta riippumatta. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: EI SUORITETTU

| Syy | Tyyppi | Merkitys | Testi |
|---|---|---|---|
| `sdk_not_installed` | ei suoritettu | foundry-local-sdk:ta ei ole asennettu, joten Foundry Localia ei ole käytettävissä. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ei suoritettu | Katalogitietoja ei annettu. Anna molemmat katalogitiedostot tai käytä valitsinta --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ei suoritettu | Katalogitiedosto puuttuu, ei ole UTF-8-koodattua JSONia tai sen rakenne on väärä. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ei suoritettu | Reaaliaikaista testiä ei pyydetty. Anna --live ja varmista, että variantti on välimuistissa. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ei suoritettu | Varianttia ei ole paikallisessa mallivälimuistissa; tämä esitarkistus ei lataa sitä. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ei suoritettu | Reaaliaikaista suoritusaikaympäristöä ei voitu avata. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: varoitukset

| Varoitus | Tyyppi | Merkitys | Testi |
|---|---|---|---|
| `older_family` | varoitus | phi-3-perhe on vanhempi; uusissa esimerkeissä kannattaa suosia uudempaa perhettä. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | varoitus | Testi valmistui, mutta SDK:n sulkeminen epäonnistui. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Muut tapaukset ja niiden testit

| Tapaus | Testi |
|---|---|
| Hyväksytään esimerkillinen kelvollinen yhdistelmä, jossa molemmat virstanpylväät ovat myöhempiä | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Katkaisupäivälle osuva virstanpylväs hylätään | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Katkaisupäivää yhden päivän myöhempi alaraja hyväksytään | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Esimerkki hylätään, jos kumpi tahansa virstanpylväs osuu aikavälille | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Katkaisupäivä rajataan kuukauden loppuun | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versio 2025-12-11, poistuu käytöstä 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versio 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Käytöstäpoisto, joka käy ilmi vain alaviitteestä | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Kukin hylkäysesimerkki laukaisee oman sääntönsä | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Jo käytöstä poistettu arvioija hylkää esimerkin | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Todentamaton vienti: EI SUORITETTU | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Kaikki elinkaaritulokset ilmoittavat nolla verkkokutsua | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Keskusteluoppitunti hyväksytään vasta, kun testi on läpäisty | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Agenttioppitunti hyväksytään vasta onnistuneen työkalujen edestakaisen kutsun jälkeen | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Kone, jossa ei ole Foundry Localia: EI SUORITETTU eikä mitään avata | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Reaaliaikainen ajo ei muuta välimuistista puuttuvaa varianttia | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Testiaineistot

Kaikki testiaineistot ovat offline-tilassa käytettäviä JSON-tiedostoja, joihin sisältyy `description`. Yksikään ei sisällä tenanttia,
tilausta, käyttöönoton nimeä, avainta tai päätepistettä.

| Testiaineisto | Sisältö |
|---|---|
| `lifecycle/records.json` | Elinkaaritietueet. Tiedosto `gpt-5.2`, `gpt-4o-mini` ja `mistral-document-ai-2512` tietueet sisältävät arvot, jotka on luettu alueellisesta malliluettelosta ja käytöstäpoistoaikataulusta 2026-12-11 (jonka `gpt-5.2` käytöstäpoisto on alaraja). Jokainen `example-*` tietue on SYNTEETTINEN. |
| `lifecycle/records_unauthenticated.json` | Vientiä yritettiin ilman sisäänkirjautumista. |
| `lifecycle/inventory_eligible.json` | SYNTEETTISET esimerkit, jotka hyväksytään 2026-12-11. |
| `lifecycle/inventory_regression.json` | Kolme regressioesimerkkiä, jotka kaikki hylätään 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTEETTISET esimerkit, joista kukin laukaisee yhden säännön. |
| `lifecycle/inventory_empty.json` | Ei esimerkkejä: EI SUORITETTU. |
| `foundry_local/aliases.json` | Rakenne: `foundry model list -o json`: yhdeksän todellisesta viennistä kopioitua tietuetta ja kolme SYNTEETTISTÄ `example-*` tietuetta lähde-, lisenssi- ja kokosääntöjä varten. |
| `foundry_local/variants.json` | Rakenne: `foundry model list --variants -o json`, jossa on sama todellisten ja SYNTEETTISTEN tietueiden jako. |
| `foundry_local/environments.json` | Nimetyt Pythonin ja SDK:n yhdistelmät, mukaan lukien Python 3.15 sekä SDK-versiot 2.5.0 ja 1.2.4. Nämä ovat kuvauksia, eivät todellisia tulkkeja. |
| `foundry_local/probe_results.json` | Testituplaajina käytetyt testitulokset. Kaksi virhettä on kirjattu SDK-versiosta 2.5.0; läpäisyn ja välimuistista puuttumisen muodot on muodostettu. |

Luetteloiden polut ovat paikkamerkkejä, eivät tämän tietovaraston tiedostoja.
Todellisten tietueiden päivämäärät luettiin 2026-12-11, ja ne vanhenevat: päivitä
ne lähteistä, ennen kuin luotat niihin uudessa päätöksessä.

## Mitä ei varmennettu

- Foundry Localin reaaliaikaista testiä ei ole suoritettu oikealla SDK:lla. Testit
  testaavat sitä vain valheellisen SDK:n avulla (`tests/_fake_sdk.py`).
- Ei ole varmennettu, tekeekö SDK:n alustaminen tai sen katalogin luettelointi
  verkkopyyntöjä. Oleta, että `--live` saattaa käyttää verkkoa.
- SDK-katalogin vastaavuutta `Public` lähteeseen ei ole varmennettu. Yhdessä
  kirjatussa ajossa SDK luetteli 52 aliasta, kun CLI luetteli 53, eikä
  `deepseek-r1-1.5b`. Reaaliaikainen katalogi ilmoittaa aliaksen olevan `alias_missing` ja
  CLI-viennin olevan `no_cpu_variant`. Molemmat hylätään.
- Tulosteen rakenteita komennoille `az cognitiveservices model list` ja komennolle, joka
  luettelee käyttöönotot, ei ole varmennettu.
- Kirjatut virheet käyttävät SDK-versiota 2.5.0, eivät lukittua versiota 2.4.1. Testiä
  `lookup_course_topic` ei ole suoritettu versiolla 2.4.1.
- Oletuksena on yksi CPU-variantti aliasta kohden: ensimmäisenä lueteltu.
- Päivämäärä ja kellonaika ilman aikavyöhykesiirtymää tulkitaan UTC-ajaksi.
- Suojatestit ovat hälyttimiä, eivät todisteita. Ne tarkastelevat tuonteja ja nimiä, eivätkä
  voi osoittaa, ettei mikään koodipolku johda verkkoon.
- Testit suoritettiin vain Windowsissa Python-versioilla 3.10–3.15.2. Python 3.15:n
  Foundry Local -esitarkistustapaus tarkistetaan kuvatulla ympäristöllä,
  ei oikeassa 3.15-tulkissa käytettävällä SDK:lla, koska lukittu SDK ei
  tue versiota 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->