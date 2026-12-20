# Detekcija glava pomoću skupa podataka Hollywood Heads

Laboratorijski zadatak iz kurikuluma [AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

Brojanje ljudi na videosnimci nadzorne kamere važan je zadatak koji nam omogućuje procijeniti broj posjetitelja u trgovini, razdoblja najveće gužve u restoranu itd. Da bismo riješili taj zadatak, moramo moći detektirati ljudske glave iz različitih kutova. Za treniranje modela za detekciju objekata koji prepoznaje ljudske glave možemo upotrijebiti [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Skup podataka

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) sadrži 369 846 ljudskih glava označenih u 224 740 filmskih kadrova iz holivudskih filmova. Dostavljen je u formatu [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) u kojem za svaku sliku postoji i XML datoteka s opisom koja izgleda ovako:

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

U ovom skupu podataka postoji samo jedna klasa objekata `head`, a za svaku glavu dobivate koordinate graničnog okvira. XML možete analizirati pomoću Pythonovih biblioteka ili upotrijebiti [ovu biblioteku](https://pypi.org/project/pascal-voc/) za izravan rad s formatom PASCAL VOC.

## Treniranje modela za detekciju objekata 

Model za detekciju objekata možete trenirati na jedan od sljedećih načina:

* Upotrebom primjera iz [vodiča za Keras](https://keras.io/examples/vision/retinanet/) za treniranje modela RetinaNet.
* Upotrebom modela [RetinaNet iz torchvisiona](https://pytorch.org/vision/stable/models/retinanet.html).
* Fino ugađanje unaprijed treniranog detektora iz torchvisiona, kako je opisano u [vodiču za fino ugađanje modela za detekciju objekata u TorchVisionu](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Bilježnica [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) prikazuje kako učitati i pokrenuti unaprijed trenirani detektor.

Azure Custom Vision bila je još jedna mogućnost u oblaku, no Microsoft će je ukinuti 25. rujna 2028. Pogledajte [upute za migraciju](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ako je već upotrebljavate. Za gore navedene lokalne pristupe nije potrebna pretplata na oblak.

## Zaključak

Detekcija objekata često je potrebna u industriji. Razumijevanje načina na koji funkcionira pomaže vam procijeniti i trenirati modele za vlastite podatke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->