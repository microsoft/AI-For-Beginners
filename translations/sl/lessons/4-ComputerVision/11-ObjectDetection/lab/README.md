# Zaznavanje glav z naborom podatkov Hollywood Heads Dataset

Laboratorijska naloga iz [učnega načrta AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Naloga

Štetje ljudi v videoposnetku iz nadzorne kamere je pomembna naloga, ki nam omogoča oceno števila obiskovalcev v trgovinah, prometnih ur v restavraciji itd. Za rešitev te naloge moramo znati zaznati človeške glave iz različnih zornih kotov. Za učenje modela za zaznavanje objektov, ki zaznava človeške glave, lahko uporabimo [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Nabor podatkov

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) vsebuje 369.846 človeških glav, označenih v 224.740 filmskih sličicah iz hollywoodskih filmov. Podatki so na voljo v obliki [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ; za vsako sliko je na voljo tudi opisna datoteka XML, ki je videti takole:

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

V tem naboru podatkov je samo en razred objektov `head`, za vsako glavo pa dobite koordinate omejitvenega pravokotnika. XML lahko razčlenite s knjižnicami Python ali uporabite [to knjižnico](https://pypi.org/project/pascal-voc/) za neposredno delo z obliko PASCAL VOC.

## Učenje modela za zaznavanje objektov 

Model za zaznavanje objektov lahko naučite na enega od naslednjih načinov:

* Z uporabo primera iz [vadnice za Keras](https://keras.io/examples/vision/retinanet/) za učenje modela RetinaNet.
* Z uporabo [modela RetinaNet v knjižnici torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Prilagajanje vnaprej naučenega detektorja iz torchvision, kot je opisano v [vadnici TorchVision za fino prilagajanje modela za zaznavanje objektov](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Beležnica [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) prikazuje, kako naložiti in zagnati vnaprej naučen detektor.

Azure Custom Vision je bila še ena možnost v oblaku, vendar jo bo Microsoft ukinil 25. septembra 2028. Če jo že uporabljate, si oglejte [navodila za selitev](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) . Zgoraj opisani lokalni pristopi ne zahtevajo naročnine na storitev v oblaku.

## Ključna ugotovitev

Zaznavanje objektov se pogosto uporablja v industriji. Razumevanje njegovega delovanja vam pomaga oceniti in naučiti modele za lastne podatke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->