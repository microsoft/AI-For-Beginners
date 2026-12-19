# Detekce hlav pomocí datové sady Hollywood Heads

Laboratorní úloha z kurikula [AI pro začátečníky](https://github.com/microsoft/ai-for-beginners).

## Úkol

Počítání počtu lidí na záznamu z bezpečnostní kamery je důležitý úkol, který nám umožní odhadnout počet návštěvníků v obchodech, vytížené hodiny v restauraci apod. K vyřešení tohoto úkolu musíme umět detekovat lidské hlavy z různých úhlů. K natrénování modelu detekce objektů na rozpoznávání lidských hlav můžeme použít [datovou sadu Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Datová sada

[Datová sada Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) obsahuje 369 846 lidských hlav anotovaných ve 224 740 filmových snímcích z hollywoodských filmů. Je poskytována ve formátu [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , kde má každý obrázek také soubor s popisem ve formátu XML, který vypadá takto:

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

V této datové sadě je pouze jedna třída objektů `head`, a pro každou hlavu získáte souřadnice ohraničujícího rámečku. XML můžete zpracovat pomocí knihoven Pythonu nebo použít [tuto knihovnu](https://pypi.org/project/pascal-voc/) pro přímou práci s formátem PASCAL VOC.

## Trénování detekce objektů 

Model detekce objektů můžete natrénovat jedním z následujících způsobů:

* Použití příkladu z [kurzu Keras](https://keras.io/examples/vision/retinanet/) k natrénování modelu RetinaNet.
* Použití modelu [RetinaNet z torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Doladění předtrénovaného detektoru z torchvision, jak je popsáno v [kurzu TorchVision Object Detection Finetuning](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Sešit [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ukazuje, jak načíst a spustit předtrénovaný detektor.

Azure Custom Vision byla další cloudovou možností, ale Microsoft ji 25. září 2028 vyřadí z provozu. Pokud ji už používáte, podívejte se na [pokyny k migraci](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) . Výše uvedené lokální přístupy nevyžadují cloudové předplatné.

## Shrnutí

Detekce objektů je v průmyslu často potřebná. Porozumění jejímu fungování vám pomůže vyhodnocovat a trénovat modely pro vlastní data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->