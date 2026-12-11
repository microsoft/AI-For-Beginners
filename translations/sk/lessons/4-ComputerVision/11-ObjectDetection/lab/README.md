# Detekcia hláv pomocou súboru údajov Hollywood Heads

Laboratórne zadanie z [kurikula AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Úloha

Počítanie ľudí na videoprenose z monitorovacej kamery je dôležitá úloha, ktorá nám umožňuje odhadnúť počet návštevníkov v obchode, vyťažené hodiny v reštaurácii a podobne. Na vyriešenie tejto úlohy musíme vedieť detegovať ľudské hlavy z rôznych uhlov. Na trénovanie modelu detekcie objektov na rozpoznávanie ľudských hláv môžeme použiť [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Súbor údajov

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) obsahuje 369 846 ľudských hláv označených v 224 740 filmových snímkach z hollywoodskych filmov. Poskytuje sa vo formáte [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formáte, pričom ku každému obrázku patrí aj súbor XML s opisom, ktorý vyzerá takto:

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

V tomto súbore údajov je iba jedna trieda objektov `head`, pričom pri každej hlave získate súradnice ohraničujúceho rámčeka. XML môžete spracovať pomocou knižníc Pythonu alebo použiť [túto knižnicu](https://pypi.org/project/pascal-voc/) na priamu prácu s formátom PASCAL VOC.

## Tréning detekcie objektov 

Model detekcie objektov môžete natrénovať jedným z nasledujúcich spôsobov:

* Pomocou [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) a jeho rozhrania Python API môžete model trénovať programovo v cloude. Custom Vision nedokáže na trénovanie modelu použiť viac než niekoľko stoviek obrázkov, takže možno budete musieť obmedziť súbor údajov.
* Použitím príkladu z [návodu ku Keras](https://keras.io/examples/vision/retinanet/) na natrénovanie modelu RetinaNet.
* Použitím [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) vstavaného modulu v torchvision.
* Doladením predtrénovaného detektora z torchvision, ako je opísané v [návode na doladenie detekcie objektov v TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Toto je najrýchlejší spôsob, ako dosiahnuť dobrý výsledok na malej podmnožine súboru údajov; zápisník [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ukazuje, ako takýto detektor načítať a spustiť.

## Zhrnutie

Detekcia objektov je úloha, ktorá sa v priemysle často vyžaduje. Hoci existujú služby, ktoré možno použiť na vykonávanie detekcie objektov (napríklad [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), je dôležité pochopiť, ako detekcia objektov funguje, a vedieť trénovať vlastné modely.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->