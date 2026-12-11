# Detectarea capetelor folosind setul de date Hollywood Heads

Temă de laborator din [Programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

Numărarea persoanelor din fluxul video al unei camere de supraveghere este o sarcină importantă, care ne permite să estimăm numărul de vizitatori din magazine, orele aglomerate dintr-un restaurant etc. Pentru a rezolva această sarcină, trebuie să putem detecta capete umane din unghiuri diferite. Pentru a antrena un model de detectare a obiectelor care să detecteze capete umane, putem folosi [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Setul de date

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) conține 369.846 de capete umane adnotate în 224.740 de cadre de film din filme hollywoodiene. Este furnizat în format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , în care pentru fiecare imagine există și un fișier de descriere XML, care arată astfel:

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

În acest set de date există o singură clasă de obiecte `head`, iar pentru fiecare cap obțineți coordonatele casetei de delimitare. Puteți analiza XML folosind biblioteci Python sau puteți folosi [această bibliotecă](https://pypi.org/project/pascal-voc/) pentru a lucra direct cu formatul PASCAL VOC.

## Antrenarea unui model de detectare a obiectelor 

Puteți antrena un model de detectare a obiectelor în unul dintre următoarele moduri:

* Folosind [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) și API-ul său Python pentru a antrena programatic modelul în cloud. Custom Vision nu va putea folosi mai mult de câteva sute de imagini pentru antrenarea modelului, așa că poate fi necesar să limitați setul de date.
* Folosind exemplul din [tutorialul Keras](https://keras.io/examples/vision/retinanet/) pentru a antrena un model RetinaNet.
* Folosind modulul încorporat [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) din torchvision.
* Ajustarea fină a unui detector preantrenat din torchvision, așa cum este descrisă în [tutorialul TorchVision Object Detection Finetuning](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Aceasta este cea mai rapidă cale de a obține un rezultat bun pe un subset mic al setului de date; notebookul [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) arată cum să încărcați și să rulați un astfel de detector.

## Concluzie

Detectarea obiectelor este o sarcină solicitată frecvent în industrie. Deși există servicii care pot fi folosite pentru a efectua detectarea obiectelor (precum [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), este important să înțelegeți cum funcționează detectarea obiectelor și să puteți antrena propriile modele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->