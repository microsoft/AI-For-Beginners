# Zaznavanje glav v naboru podatkov Hollywood Heads

Laboratorijska naloga iz [učnega načrta AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Naloga

Štetje ljudi v videoposnetku nadzorne kamere je pomembna naloga, ki nam omogoča ocenjevanje števila obiskovalcev v trgovinah, najbolj obremenjenih ur v restavraciji itd. Za rešitev te naloge moramo znati zaznati človeške glave iz različnih kotov. Za učenje modela za zaznavanje objektov, ki zaznava človeške glave, lahko uporabimo [nabor podatkov Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Nabor podatkov

[Nabor podatkov Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) vsebuje 369.846 človeških glav, označenih na 224.740 filmskih sličicah iz hollywoodskih filmov. Na voljo je v obliki [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formata, pri čemer ima vsaka slika tudi opisno datoteko XML, ki je videti takole:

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

V tem naboru podatkov je samo en razred objektov `head`, za vsako glavo pa so podane koordinate omejitvenega okvirja. Datoteke XML lahko razčlenite s knjižnicami Python ali pa uporabite [to knjižnico](https://pypi.org/project/pascal-voc/) za neposredno delo z obliko PASCAL VOC.

## Učenje zaznavanja objektov 

Model za zaznavanje objektov lahko naučite na enega od naslednjih načinov:

* Uporaba [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) in njegovega API-ja za Python za programsko učenje modela v oblaku. Custom Vision za učenje modela ne more uporabiti več kot nekaj sto slik, zato boste morda morali omejiti nabor podatkov.
* Uporaba primera iz [vadnice za Keras](https://keras.io/examples/vision/retinanet/) za učenje modela RetinaNet.
* Uporaba [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) vgrajenega modula v torchvision.
* Fino prilagajanje vnaprej naučenega detektorja iz torchvision, kot je opisano v [vadnici za fino prilagajanje zaznavanja objektov v TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). To je najhitrejši način za doseganje dobrih rezultatov na majhnem podnaboru podatkov; zvezek [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) prikazuje, kako naložiti in zagnati tak detektor.

## Ključna ugotovitev

Zaznavanje objektov je naloga, ki se pogosto pojavlja v industriji. Čeprav obstajajo nekatere storitve za izvajanje zaznavanja objektov (kot je [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), je pomembno razumeti, kako deluje zaznavanje objektov, in znati naučiti lastne modele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->