# Detekce hlav pomocí datové sady Hollywood Heads

Laboratorní úloha z [učebních osnov AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Úloha

Počítání lidí v záznamu z kamerového systému je důležitá úloha, která nám umožňuje odhadnout počet návštěvníků v obchodech, vytížené hodiny v restauracích apod. K vyřešení této úlohy potřebujeme umět detekovat lidské hlavy z různých úhlů. K natrénování modelu detekce objektů pro rozpoznávání lidských hlav můžeme použít [datovou sadu Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Datová sada

[Datová sada Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) obsahuje 369 846 lidských hlav označených v 224 740 filmových snímcích z hollywoodských filmů. Je poskytována ve formátu [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ; ke každému obrázku je také soubor XML s popisem, který vypadá takto:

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

V této datové sadě je pouze jedna třída objektů `head`, přičemž u každé hlavy získáte souřadnice ohraničujícího rámečku. XML můžete parsovat pomocí knihoven Pythonu, nebo použít [tuto knihovnu](https://pypi.org/project/pascal-voc/) pro přímou práci s formátem PASCAL VOC.

## Trénování detektoru objektů 

Model detekce objektů můžete natrénovat jedním z následujících způsobů:

* Pomocí [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) a jeho rozhraní API pro Python můžete model programově natrénovat v cloudu. Custom Vision nedokáže k trénování modelu použít více než několik stovek obrázků, takže možná budete muset datovou sadu omezit.
* Použitím příkladu z [kurzu Keras](https://keras.io/examples/vision/retinanet/) k natrénování modelu RetinaNet.
* Použitím [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) vestavěného modulu v torchvision.
* Doladěním předtrénovaného detektoru z torchvision, jak je popsáno v [kurzu TorchVision Object Detection Finetuning](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Jde o nejrychlejší způsob, jak dosáhnout dobrého výsledku na malé podmnožině datové sady; sešit [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ukazuje, jak takový detektor načíst a spustit.

## Závěr

Detekce objektů je úloha, která se v průmyslu často vyžaduje. K provádění detekce objektů lze využít některé služby (například [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), je však důležité porozumět tomu, jak detekce objektů funguje, a umět trénovat vlastní modely.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->