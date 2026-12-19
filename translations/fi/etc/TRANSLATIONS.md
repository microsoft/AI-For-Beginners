# Käännökset

Kaikki AI for Beginners -kurssin käännökset käännetään automaattisesti palvelulla [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) englanninkielisestä lähteestä. Ihmiset eivät käännä tämän arkiston oppitunteja käsin.

## Älä tee muutoksia käsin

Älä luo, muokkaa, nimeä uudelleen, siirrä tai poista tiedostoja seuraavista sijainneista:

- `translations/` ja `translated_images/` arkiston juuressa.
- Mikä tahansa muu kansio nimeltä `translations`, myös `etc/quiz-app/src/assets/translations/`. Kansiossa ovat myös englanninkielisen version luodut tietovisan tiedot.
- Tiedosto, jonka nimessä on kielikoodi, esimerkiksi `README.ja.md`.

Kääntäjä luo nämä tiedostot uudelleen englanninkielisestä lähteestä, joten käsin tehty muutos kumoutuu ja kieliversiot erkanevat toisistaan. Niitä muuttava pull request suljetaan ja sen yhteydessä annetaan linkki tälle sivulle.

## Mitä tehdä sen sijaan

| Löysit | Toimi näin |
|---|---|
| Virheen englanninkielisessä oppitunnissa, muistikirjassa, tehtävässä tai tietovisakysymyksessä | Korjaa englanninkielinen lähde täällä pull requestissa. Käännökset seuraavat automaattisesti. Katso [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Väärän tai epäluontevan ilmauksen, rikkinäisen muotoilun tai kääntämätöntä tekstiä yhdellä kielellä | Avaa issue projektissa [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) ja käytä **Käännöspalaute** -lomaketta. |
| Pyyntö uudesta kielestä | Avaa issue Azure-projektissa/co-op-translatorissa ja käytä **Kielituen pyyntö** -lomaketta. Siellä [tuetut kielet](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) on lueteltu. |
| Tietovisasovelluksen tietovisa näyttää virheelliseltä tai vanhentuneelta | Muokkaa englanninkielistä lähdettä `etc/quiz-src/questions-en.txt` ja mainitse asiasta pull requestissa, jotta ylläpitäjä voi luoda tietovisan tiedot uudelleen. |

## Lataa kurssi ilman käännöksiä

Käännökset kattavat suurimman osan tämän arkiston tiedostoista. Jos haluat kloonata arkiston ilman niitä, käytä sparse checkout -toimintoa README-tiedoston osiossa "Monikielinen tuki". [README](../README.md).

Kiitos, että autat kaikkia oppijoita kaikilla kielillä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->