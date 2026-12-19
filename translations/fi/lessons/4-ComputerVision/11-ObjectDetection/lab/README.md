# Pään tunnistus Hollywood Heads -tietojoukon avulla

Laboratoriotehtävä kurssilta [Tekoälyä aloittelijoille -opetussuunnitelma](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Ihmisten määrän laskeminen valvontakameran videovirrasta on tärkeä tehtävä, jonka avulla voimme arvioida esimerkiksi kauppojen kävijämääriä ja ravintoloiden ruuhka-aikoja. Tehtävän ratkaisemiseksi meidän on pystyttävä tunnistamaan ihmisten päät eri kulmista. Ihmisten päiden tunnistamiseen tarkoitetun objektintunnistusmallin kouluttamiseen voimme käyttää [Hollywood Heads -tietojoukkoa](https://www.di.ens.fr/willow/research/headdetection/).

## Tietojoukko

[Hollywood Heads -tietojoukko](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) sisältää 369 846 ihmisen päätä, jotka on merkitty 224 740:een Hollywood-elokuvien ruutuun. Se on saatavilla [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -muodossa, jossa jokaisesta kuvasta on myös tällainen XML-kuvaustiedosto:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

Tässä tietojoukossa on vain yksi objektien luokka `head`, ja kunkin pään rajauslaatikon koordinaatit. Voit jäsentää XML-tiedostoja Python-kirjastojen avulla tai käyttää [tätä kirjastoa](https://pypi.org/project/pascal-voc/) PASCAL VOC -muodon käsittelyyn suoraan.

## Objektintunnistuksen kouluttaminen 

Voit kouluttaa objektintunnistusmallin jollakin seuraavista tavoista:

* Käyttämällä esimerkkiä [Keras-oppaasta](https://keras.io/examples/vision/retinanet/) RetinaNet-mallin kouluttamiseen.
* Käyttämällä [torchvisionin RetinaNet-mallia](https://pytorch.org/vision/stable/models/retinanet.html).
* Hienosäätämällä torchvisionin esikoulutettua tunnistinta, kuten [TorchVisionin objektintunnistuksen hienosäätöoppaassa](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) -muistikirja näyttää, miten esikoulutettu tunnistin ladataan ja käynnistetään.

Azure Custom Vision oli toinen pilvipalveluvaihtoehto, mutta Microsoft poistaa sen käytöstä 25. syyskuuta 2028. Katso [siirtymisohjeet](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) jos käytät sitä jo. Yllä kuvatut paikalliset lähestymistavat eivät vaadi pilvipalvelutilausta.

## Yhteenveto

Objektintunnistusta tarvitaan usein teollisuudessa. Sen toimintaperiaatteen ymmärtäminen auttaa arvioimaan ja kouluttamaan malleja omalle datallesi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->