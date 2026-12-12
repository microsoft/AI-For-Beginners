# Päiden tunnistus Hollywood Heads -aineiston avulla

Laboratoriotehtävä kurssilta [AI for Beginners -opetussuunnitelma](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Ihmisten määrän laskeminen valvontakameran videovirrasta on tärkeä tehtävä, jonka avulla voimme arvioida esimerkiksi kauppojen kävijämäärää ja ravintolan ruuhka-aikoja. Tehtävän ratkaisemiseksi meidän on pystyttävä tunnistamaan ihmisten päät eri kulmista. Ihmisten päiden tunnistamiseen tarkoitetun kohteentunnistusmallin kouluttamiseen voimme käyttää aineistoa [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Aineisto

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) sisältää 369 846 ihmisten päätä, jotka on merkitty 224 740 Hollywood-elokuvien ruutuun. Aineisto toimitetaan [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -muodossa, jossa kullekin kuvalle on myös tällainen XML-kuvaustiedosto:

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

Tässä aineistossa on vain yksi objektien luokka `head`, ja kunkin pään rajauslaatikon koordinaatit ovat saatavilla. Voit jäsentää XML-tiedostot Python-kirjastoilla tai käyttää [tätä kirjastoa](https://pypi.org/project/pascal-voc/) PASCAL VOC -muodon käsittelyyn suoraan.

## Kohteentunnistuksen kouluttaminen 

Voit kouluttaa kohteentunnistusmallin jollakin seuraavista tavoista:

* Käyttämällä [Azure Custom Visionia](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ja sen Python-rajapintaa mallin ohjelmalliseen kouluttamiseen pilvessä. Custom Visionilla ei voi käyttää mallin koulutukseen kuin muutamaa sataa kuvaa, joten aineiston rajaaminen voi olla tarpeen.
* Käyttämällä esimerkkiä, joka on peräisin [Keras-opetusohjelmasta](https://keras.io/examples/vision/retinanet/) RetinaNet-mallin kouluttamiseen.
* Käyttämällä [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvisionin sisäänrakennettua moduulia.
* Hienosäätämällä valmiiksi koulutettua torchvision-tunnistinta, kuten ohjeessa [TorchVisionin kohteentunnistuksen hienosäätöopetusohjelma](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)kuvataan. Tämä on nopein tapa saada hyvä tulos pienellä aineiston osajoukolla; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) -muistikirjassa näytetään, miten tällainen tunnistin ladataan ja suoritetaan.

## Yhteenveto

Kohteentunnistus on tehtävä, jota tarvitaan usein teollisuudessa. Kohteentunnistukseen voi käyttää joitakin palveluita, (kuten [Azure Custom Visionia](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), mutta on tärkeää ymmärtää, miten kohteentunnistus toimii, ja pystyä kouluttamaan omia malleja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->