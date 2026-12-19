# Detekcia hláv pomocou datasetu Hollywood Heads

Laboratórna úloha z [učebných osnov AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Úloha

Počítanie počtu ľudí na kamerovom zázname z bezpečnostnej kamery je dôležitá úloha, ktorá nám umožní odhadnúť počet návštevníkov v obchode, vyťažené hodiny v reštaurácii a podobne. Na vyriešenie tejto úlohy musíme vedieť detegovať ľudské hlavy z rôznych uhlov. Na trénovanie modelu detekcie objektov na rozpoznávanie ľudských hláv môžeme použiť [dataset Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Dataset

[Dataset Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) obsahuje 369 846 anotovaných ľudských hláv v 224 740 filmových snímkach z hollywoodskych filmov. Je k dispozícii vo formáte [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , v ktorom má každý obrázok aj súbor s opisom XML, ktorý vyzerá takto:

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

V tomto datasete je iba jedna trieda objektov `head`, pričom pre každú hlavu získate súradnice ohraničujúceho rámčeka. XML môžete spracovať pomocou knižníc Pythonu alebo použiť [túto knižnicu](https://pypi.org/project/pascal-voc/) na priamu prácu s formátom PASCAL VOC.

## Trénovanie detekcie objektov 

Model detekcie objektov môžete trénovať jedným z nasledujúcich spôsobov:

* Použite príklad z [kurzu Keras](https://keras.io/examples/vision/retinanet/) na natrénovanie modelu RetinaNet.
* Použite model [RetinaNet z torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Dolaďte predtrénovaný detektor z torchvision podľa opisu v návode [na dolaďovanie modelu detekcie objektov v TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ukazuje, ako načítať a spustiť predtrénovaný detektor.

Ďalšou cloudovou možnosťou bola služba Azure Custom Vision, jej poskytovanie však Microsoft ukončí 25. septembra 2028. Ak ju už používate, pozrite si [pokyny na migráciu](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) . Lokálne riešenia uvedené vyššie nevyžadujú cloudové predplatné.

## Zhrnutie

Detekcia objektov sa často využíva v priemysle. Keď pochopíte, ako funguje, pomôže vám to vyhodnocovať a trénovať modely pre vlastné dáta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->