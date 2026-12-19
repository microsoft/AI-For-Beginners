# Lemmikkien kasvojen luokittelu

Harjoitustehtävä kurssilta [Tekoälyä aloittelijoille -opetussuunnitelma](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Kuvittele, että sinun pitäisi kehittää lemmikkien päivähoitolaan sovellus, jolla kaikki lemmikit voidaan luetteloida. Yksi tällaisen sovelluksen hienoista ominaisuuksista olisi rodun automaattinen tunnistaminen valokuvasta. Tämä onnistuu hyvin neuroverkkojen avulla.

Sinun on opetettava konvoluutioneuroverkko luokittelemaan kissojen ja koirien eri rodut käyttäen **Pet Faces** -aineistoa.

## Aineisto

Käytämme [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)-aineistoa, joka sisältää kuvia 37 eri koira- ja kissarodusta.

![Käytettävä aineisto](../../../../../../translated_images/fi/data.50b2a9d5484bdbf0.webp)

Lataa aineisto tällä koodinpätkällä:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Huomautus:** Oxford-IIIT Pet Dataset -aineiston kuvat on järjestetty tiedostonimen mukaan (esim. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Muistikirjassa on koodia, joka järjestää nämä kuvat rotukohtaisiin alihakemistoihin luokittelun helpottamiseksi.

## Aloitusmuistikirja

Aloita harjoitustehtävä avaamalla [PetFaces.ipynb](PetFaces.ipynb)

## Yhteenveto

Olet ratkaissut alusta alkaen melko monimutkaisen kuvien luokitteluongelman! Luokkia oli melko paljon, mutta onnistuit silti saavuttamaan kohtuullisen tarkkuuden! Myös top-k-tarkkuutta kannattaa mitata, sillä joitakin luokkia on helppo sekoittaa keskenään, vaikka ihmisetkään eivät erota niitä selvästi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->