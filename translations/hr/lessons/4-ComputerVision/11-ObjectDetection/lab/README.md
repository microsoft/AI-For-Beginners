# Detekcija glava pomoću skupa podataka Hollywood Heads

Laboratorijska vježba iz [kurikuluma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

Brojanje ljudi na videosignalu s nadzorne kamere važan je zadatak koji će nam omogućiti procjenu broja posjetitelja u trgovinama, najprometnijih sati u restoranu itd. Da bismo riješili ovaj zadatak, moramo moći detektirati ljudske glave iz različitih kutova. Za treniranje modela detekcije objekata za detekciju ljudskih glava možemo koristiti [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Skup podataka

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) sadrži 369.846 ljudskih glava označenih u 224.740 filmskih kadrova iz holivudskih filmova. Dostupan je u [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formatu, u kojem za svaku sliku postoji i XML datoteka s opisom koja izgleda ovako:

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

U ovom skupu podataka postoji samo jedna klasa objekata `head`, a za svaku glavu dobivate koordinate graničnog okvira. XML možete parsirati pomoću Python biblioteka ili koristiti [ovu biblioteku](https://pypi.org/project/pascal-voc/) za izravan rad s formatom PASCAL VOC.

## Treniranje modela za detekciju objekata 

Model za detekciju objekata možete trenirati na jedan od sljedećih načina:

* Korištenjem [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) i njegova Python API-ja za programsko treniranje modela u oblaku. Custom Vision neće moći upotrijebiti više od nekoliko stotina slika za treniranje modela pa ćete možda morati ograničiti skup podataka.
* Korištenjem primjera iz [vodiča za Keras](https://keras.io/examples/vision/retinanet/) za treniranje modela RetinaNet.
* Korištenjem [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) ugrađenog modula u torchvisionu.
* Dodatnim treniranjem unaprijed treniranog detektora iz torchvisiona, kako je opisano u [vodiču za fino podešavanje detekcije objekata u TorchVisionu](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ovo je najbrži način za postizanje dobrog rezultata na malom podskupu skupa podataka; bilježnica [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) pokazuje kako učitati i pokrenuti takav detektor.

## Zaključak

Detekcija objekata zadatak je koji se često zahtijeva u industriji. Iako postoje neke usluge koje se mogu koristiti za izvođenje detekcije objekata (kao što je [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), važno je razumjeti kako funkcionira detekcija objekata i moći trenirati vlastite modele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->