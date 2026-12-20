# Detectarea capetelor folosind setul de date Hollywood Heads

Temă de laborator din [Curriculumul AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

Numărarea persoanelor din fluxul video al unei camere de supraveghere este o sarcină importantă, care ne permite să estimăm numărul de vizitatori din magazine, orele aglomerate dintr-un restaurant etc. Pentru a rezolva această sarcină, trebuie să putem detecta capetele oamenilor din unghiuri diferite. Pentru a antrena un model de detectare a obiectelor care să detecteze capete umane, putem folosi [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Setul de date

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) conține 369.846 de capete umane adnotate în 224.740 de cadre din filme de la Hollywood. Este furnizat în format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , în care pentru fiecare imagine există și un fișier XML descriptiv, care arată astfel:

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

În acest set de date există o singură clasă de obiecte `head`, iar pentru fiecare cap sunt furnizate coordonatele casetei de delimitare. Puteți analiza XML-ul folosind biblioteci Python sau puteți folosi [această bibliotecă](https://pypi.org/project/pascal-voc/) pentru a lucra direct cu formatul PASCAL VOC.

## Antrenarea unui model de detectare a obiectelor 

Puteți antrena un model de detectare a obiectelor folosind una dintre următoarele metode:

* Folosind exemplul din [tutorialul Keras](https://keras.io/examples/vision/retinanet/) pentru a antrena modelul RetinaNet.
* Folosind modelul [RetinaNet din torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Ajustând fin un detector preantrenat din torchvision, conform descrierii din [tutorialul TorchVision pentru ajustarea fină a detectării obiectelor](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Caietul [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) arată cum se încarcă și se rulează un detector preantrenat.

Azure Custom Vision era o altă opțiune în cloud, însă Microsoft o va retrage pe 25 septembrie 2028. Consultați [instrucțiunile de migrare](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) dacă o folosiți deja. Metodele locale de mai sus nu necesită un abonament la un serviciu cloud.

## Ideea principală

Detectarea obiectelor este necesară frecvent în industrie. Înțelegerea modului în care funcționează vă ajută să evaluați și să antrenați modele pentru propriile date.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->