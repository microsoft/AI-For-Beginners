# Peade tuvastamine Hollywood Heads Dataseti abil

Laboriülesanne [AI algajatele õppekavast](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Inimeste arvu loendamine videovalvekaamera voos on oluline ülesanne, mis võimaldab hinnata näiteks kaupluse külastajate arvu ja restorani tipptunde. Selle ülesande lahendamiseks peame suutma tuvastada eri nurkade alt inimeste päid. Peade tuvastamiseks objektituvastusmudeli treenimiseks saame kasutada [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Andmestik

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) sisaldab Hollywoodi filmidest pärit 224 740 filmikaadris märgendatud 369 846 inimpead. Andmestik on esitatud [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) vormingus, kus iga pildi kohta on ka XML-kirjeldusfail, mis näeb välja selline:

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

Selles andmestikus on ainult üks objektiklass `head`, ning iga pea kohta on esitatud piirdekasti koordinaadid. XML-i saab parsida Pythoni teekide abil või kasutada [seda teeki](https://pypi.org/project/pascal-voc/) PASCAL VOC-vorminguga otse töötamiseks.

## Objektituvastuse treenimine 

Objektituvastusmudelit saab treenida ühel järgmistest viisidest:

* Kasutades [Azure Custom Visioni](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ja selle Pythoni API-t mudeli programmiliseks pilves treenimiseks. Custom Vision ei võimalda mudeli treenimiseks kasutada rohkem kui mõnisada pilti, seega võib olla vaja andmestikku piirata.
* Kasutades näidet [Kerase õpetusest](https://keras.io/examples/vision/retinanet/) RetinaNeti mudeli treenimiseks.
* Kasutades [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvisioni sisseehitatud moodulit.
* torchvisioni eeltreenitud detektori peenhäälestamine, nagu on kirjeldatud [TorchVisioni objektituvastuse peenhäälestuse õpetuses](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). See on kiireim viis saada andmestiku väikesel alamhulgal hea tulemus; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) märkmik näitab, kuidas sellist detektorit laadida ja käivitada.

## Kokkuvõte

Objektituvastus on ülesanne, mida tööstuses sageli vaja läheb. Kuigi objektituvastuseks saab kasutada mitmesuguseid teenuseid ((näiteks [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))), on oluline mõista, kuidas objektituvastus toimib, ning osata ise mudeleid treenida.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->