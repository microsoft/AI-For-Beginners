# Valinnaista: kuvien luominen ja muokkaaminen MAI-kuvamallilla

> **Tila: testattu käytännössä yhdellä mallilla, rajoituksin.** 11.12.2026 `generate` ja `edit` toimintoja, Microsoft Entra ID -kirjautumista, kokorajoitusten tarkistuksia, kuvabudjettia sekä virheilmoituksia väärästä käyttöönoton nimestä ja liian monista pyynnöistä (429) testattiin yhden MAI-kuvamallin yksityisessä testiympäristössä. API-avaimella kirjautumista, sisältösuodattimen virheitä, uudelleenohjauksia, JPEG-kuvia ja usean kuvan muokkauksia sekä yli 1 048 576 pikselin kokoisia kuvia **ei** testattu käytännössä (vain osa testattiin paikallisella valepalvelimella). Testimallin käyttö päättyy 2027-05-01, joten se ei täytä tämän kurssin kuuden kuukauden sääntöä; tässä harjoituksessa ei nimetä oletusmallia eikä suositella mitään mallia. Katso [Ennen aloittamista](#before-you-start).

Tämä on **valinnainen** pilvipalvelussa suoritettava harjoitus. Muut konenäön oppitunnit suoritetaan omalla tietokoneellasi. Tässä harjoituksessa käytetään pilvessä olevaa mallia, joten tarvitset Azure-tilin ja käyttöön otetun mallin, ja jokainen kuva maksaa.

## Mitä opit

- Miten pyydät kuvamallia **luomaan** kuvan tekstin perusteella.
- Miten pyydät sitä **muokkaamaan** antamaasi kuvaa.
- Miten pidät harjoituksen pienenä ja edullisena sisäänrakennetun kuvabudjetin avulla.
- Miten käytät luotuja kuvia vastuullisesti.

## Mihin MAI-kuvamallit pystyvät ja mihin eivät

MAI-kuvamallit ottavat syötteeksi **tekstiä ja kuvia ja tuottavat tulokseksi kuvan**. Ne luovat ja muokkaavat kuvia.

Ne eivät **kuitenkaan** katso kuvaa ja kerro, mitä siinä on. Tarkistamiemme Microsoft Learn -sivujen perusteella 11.12.2026 yksikään MAI-malli ei tee kuvien luokittelua, kohteiden tunnistusta tai segmentointia. Siksi tämän osion luokittelu-, tunnistus- ja segmentointitunnit pysyvät ennallaan. Näiden mallien toimintaperiaatteiden oppiminen on näiden oppituntien tarkoitus.

## Ennen aloittamista

### Tarkista ensin mallin elinkaari

Mallien saatavuus muuttuu nopeasti. Tarkistimme tilanteen **2026-12-11** 11.12.2026 ja havaitsimme seuraavaa:

| Malliperhe | Microsoft Learnin ilmoittama tila |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Esikatseluversio, **käytöstä poistettu 24.11.2026** |
| MAI-Image-2.6, 2.6-Flash | Merkitty yleisesti saatavilla olevaksi [käytöstäpoistoaikataulussa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ja käyttö päättyy **2027-05-01**. Mallien [sivulla](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) niiden tilaksi ilmoitetaan esikatseluversio. Learnin tiedot ovat tältä osin ristiriitaiset. |
| MAI-Image-2.7, 2.7-Flash | Esikatseluversio. Ei vielä merkintää käytöstäpoistoaikataulussa. |

Näin ollen **yksikään MAI-kuvamalli ei ollut sekä yleisesti saatavilla että riittävän kaukana käytöstä poistamisesta** tätä oppituntia kirjoitettaessa. Avaa käytöstäpoistoaikataulu, valitse yhä saatavilla oleva malli ja käytä sen käyttöönoton nimeä siinä, missä tässä oppitunnissa mainitaan `<your-deployment-name>`. Aikataulu on ensisijainen lähde, ei tämä taulukko.

### Kustannukset

Jokainen kuva maksaa. Emme pystyneet lukemaan ajantasaista hintaa (Azure-hinnoittelusivu lataa hintatiedot komentosarjoilla). Tarkista [Azuren hinnoittelusivu](https://azure.microsoft.com/pricing/) ennen aloittamista. Microsoftin esimerkissä hinnaksi ilmoitettiin $0,05 kuvaa kohden MAI-Image-2.5-mallille, jonka käyttö on päättynyt, joten älä luota tähän hintaan.

Muistikirjassa käytetään **5 kuvaa** ja suoritus pysähtyy, kun tämä määrä on saavutettu. **10**. Muuta budjettia vain, jos ymmärrät kustannukset.

### Käyttörajoitukset

Uusien tilien käyttörajoitukset voivat olla alhaiset. Learnin mukaan tason 1 raja on 6 pyyntöä minuutissa 2.6-malleille ja 2 pyyntöä minuutissa 2.5-malleille. Tason 0 raja on (ilmaiseksi) 0. Jos saat virheen "liian monta pyyntöä" (HTTP 429, koodi `RateLimitReached`), odota palvelun `retry-after-ms` otsakkeessa (ilmoittama aika; virheilmoituksessa se näkyy sekunteina) ja yritä uudelleen. Hyvin pienen kapasiteetin käyttöönotto palauttaa tämän virheen usein, jopa peräkkäisillä yksittäisillä pyynnöillä. Koodi ei yritä uudelleen puolestasi tarkoituksella, jotta piilotetusta uudelleenyrityksestä ei koskaan koidu kustannuksia. 429-virhe ei tuottanut kuvaa, joten sitä ei lasketa kuvabudjettiin.

Käytännön testissä havaittiin myös kaksi muuta asiaa: väärä käyttöönoton nimi antaa HTTP 404 -virheen, jonka koodi on `DeploymentNotFound`, ja muokkauksen tuloksena saatavan PNG-kuvan koko ei aina ole sama kuin syötekuvan koko (768 x 768 -kokoinen syöte palautui 1024 x 1024 -kokoisena), joten tarkista tuloksen koko sen sijaan, että olettaisit sen olevan sama.

### Tarvittavat asiat

- Azure-tilaus ja Microsoft Foundry -resurssi.
- Käyttöönotettu MAI-kuvamalli. Käyttöönotto edellyttää esimerkiksi Cognitive Services Contributor -roolia.
- Oikeus kutsua mallia. Emme löytäneet tietoa siitä, mitä tietotason roolia Entra ID edellyttää, joten kysy resurssin omistajalta.
- Python 3 (offline-testit suoritettiin versiolla 3.13).

## Määritys

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Aseta nämä ympäristömuuttujat. Muistikirja lukee ne eikä koskaan tulosta niiden arvoja.

| Muuttuja | Merkitys |
|---|---|
| `MAI_ENDPOINT` | Resurssisi osoite, esimerkiksi `https://<resource>.services.ai.azure.com` (ei polkua lopussa) |
| `MAI_IMAGE_DEPLOYMENT` | Käyttöönotolle antamasi nimi. Oletusnimeä ei ole. |
| `MAI_API_KEY` | Valinnainen. Jos tätä ei ole asetettu, koodi kirjautuu sen sijaan Microsoft Entra ID:llä. |

**Suosi Entra ID:tä.** Se käyttää omaa kirjautumistasi (esimerkiksi komennon `az login`) jälkeen, eikä silloin ole salaisuutta, joka voisi vuotaa. Käytä avainta vain, jos se on välttämätöntä; säilytä se ympäristömuuttujassa äläkä koskaan liitä sitä muistikirjaan tai vie versionhallintaan.

## Suorita harjoitus

Avaa [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) ja suorita solut yksi kerrallaan. Harjoitus:

1. Muodostaa yhteyden ja tarkistaa asetukset ennen minkään lähettämistä.
2. Luo kuvan mukista.
3. Muokkaa kuvaa.
4. Piirtää karkean luonnoksen Pillowlla ja muuttaa sen kuvaksi.
5. Vertaa epämääräistä kehotetta tarkkaan kehotteeseen.
6. Näyttää, paljonko budjettia on jäljellä.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) on pieni asiakasohjelma, jonka voit lukea. Se tarkistaa kuvien koot **ennen** lähettämistä: kummankin sivun on oltava vähintään 768 pikseliä, ja pikseleitä saa oletusarvoisesti olla yhteensä enintään 1 048 576 (dokumentoiduista rajoista tiukin, joten se toimii kaikkialla). Jotkin mallit sallivat suurempia kuvia; MAI Image 2.7 -mallikortissa rajaksi annetaan 4 194 304. Voit välittää suurempia arvoja `Limits` jos mallisi sallii sen.

Offline-testien suorittamiseen (ei tarvita Azurea):

```bash
python -m unittest discover -s tests -v
```

## Käytä kuvia vastuullisesti

Kuvamallit voivat tuottaa haitallisia tai epäoikeudenmukaisia kuvia Microsoftin turvasuodattimista huolimatta. Learn mainitsee riskeiksi väkivallan, seksuaalisen sisällön, julkisuuden henkilöt ja tavaramerkit.

- **Älä** luo tai muokkaa kuvia oikeista ihmisistä ilman heidän suostumustaan äläkä jäljittele ketään.
- **Älä** muokkaa lasten kuvia. Alaikäisten fotorealistiset muokkaukset estetään oletusarvoisesti.
- **Älä** käytä kehotteissa tai syötekuvissa arkaluonteisia henkilötietoja.
- Luodut ihmiset voivat heijastaa koulutusdatan vinoumia. Tarkastele koko joukkoa, älä vain yhtä kuvaa.
- **Kerro, että kuva on tekoälyn luoma** kun jaat sen. Lukemassamme artikkelissa ei kuvattu sisäänrakennettua alkuperätietoa tai vesileiman metatietoja, joten älä oleta, että tiedosto kertoo siitä itsestään.

Jos suodatin estää pyynnön, koodi nostaa poikkeuksen `MAIContentFilterError`. Todellista virhemuotoa ei ole dokumentoitu, joten koodi tunnistaa sen tutkimalla virheilmoitusta. Tähän kannattaa suhtautua arvauksena.

## Lisälukemista

- [Ota MAI-kuvamalleja käyttöön ja käytä niitä Microsoft Foundryssa](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoftin tekoälyn esimerkit](https://github.com/microsoft-foundry/microsoft-ai-samples) (etsi `mai-image` kansiot)
- Aiheeseen liittyvät oppitunnit: [GAN-verkot](../10-GANs/README.md) ja [Multimodaaliset verkot](../../X-Extras/X1-MultiModal/README.md)

## Tehtävä

Tee [tehtävä](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->