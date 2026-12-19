# Oxford Pets -aineiston luokittelu siirto-oppimisen avulla

Harjoitustehtävä kurssilta [Tekoälyn perusteet -opetussuunnitelma](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Kuvittele, että sinun täytyy kehittää lemmikkien päivähoitopaikalle sovellus kaikkien lemmikkien luettelointiin. Yksi sovelluksen hienoista ominaisuuksista olisi rodun automaattinen tunnistaminen valokuvasta. Tässä tehtävässä käytämme siirto-oppimista todellisten lemmikkikuvien luokitteluun, ja kuvat ovat peräisin [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) -lemmikkiaineistosta.

## Aineisto

Käytämme alkuperäistä [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) -lemmikkiaineistoa, joka sisältää 37 eri koira- ja kissarotua.

Lataa aineisto tämän koodinpätkän avulla:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Aloitusmuistikirja

Aloita harjoitustyö avaamalla [OxfordPets.ipynb](OxfordPets.ipynb)

## Yhteenveto

Siirto-oppimisen ja esikoulutettujen verkkojen avulla voimme ratkaista tosielämän kuvien luokitteluongelmia suhteellisen helposti. Esikoulutetut verkot toimivat kuitenkin hyvin samankaltaisilla kuvilla, ja jos alamme luokitella hyvin erilaisia kuvia ((esim. lääketieteellisiä kuvia)), tulokset ovat todennäköisesti paljon huonompia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->