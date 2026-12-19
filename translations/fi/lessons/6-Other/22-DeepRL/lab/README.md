# Mountain Carin kouluttaminen pakoon

Harjoitustehtävä [Tekoälyn perusteet -opetussuunnitelmasta](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Tavoitteesi on kouluttaa RL-agentti ohjaamaan [Mountain Caria](https://gymnasium.farama.org/environments/classic_control/mountain_car/) Gymnasiumissa.

<img alt="Mountain Car" src="../../../../../../translated_images/fi/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Ympäristö

Mountain Carissa auto on loukussa laakson pohjalla. Tavoitteena on päästä oikealla olevalle rinteelle lipun luo. Toiminnot ovat kiihdyttäminen vasemmalle, kiihdyttäminen oikealle ja kiihdyttämättä jättäminen. Havaintoina ovat sijainti ja nopeus. Jokaisesta askeleesta saa palkkion -1; jakso päättyy, kun tavoite saavutetaan, tai katkaistaan aikarajan täyttyessä.

## Aloitusmuistikirja

Aloita harjoitus avaamalla tiedosto [MountainCar.ipynb](MountainCar.ipynb)

## Tehtävä

Muokkaa oppitunnin CartPole-koodia Mountain Caria varten. Gymnasium tarjoaa kaikille ympäristöille saman käyttöliittymän, mutta algoritmisi on silti sovitettava kunkin ympäristön havaintoihin, toimintoihin, palkkioihin ja päättymisehtoihin. Mountain Carissa on kaksi havaintoa (sijainti ja nopeus) ja kolme toimintoa, ja sen palkkiot eroavat CartPolen palkkioista.

Kun olet valmis, testaa koulutettua toimintapolitiikkaasi useissa erillisissä jaksoissa ja vertaa sitä muistikirjan satunnaiseen vertailutasoon. Merkitse muistiin satunnaissiemenet ja asetukset, jotta muut voivat toistaa ajon.

## Yhteenveto

Gymnasium tarjoaa kaikille ympäristöille saman käyttöliittymän, joten RL-algoritmin kokeileminen uudessa ympäristössä on usein suoraviivaista. Sinun on silti tarkistettava, että algoritmi sopii ympäristön havaintoihin, toimintoihin ja palkkioihin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->