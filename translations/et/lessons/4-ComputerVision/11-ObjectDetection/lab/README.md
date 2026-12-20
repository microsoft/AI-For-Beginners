# Peade tuvastamine Hollywood Heads Dataseti abil

Ülesanne kursuselt [AI for Beginnersi õppekava](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Inimeste loendamine videovalvekaamera videovoos on oluline ülesanne, mis võimaldab hinnata näiteks poe külastajate arvu ja restorani tipptunde. Selle ülesande lahendamiseks peame suutma tuvastada eri nurkade alt nähtavaid inimeste päid. Inimeste peade tuvastamiseks mõeldud objektituvastusmudeli treenimiseks saame kasutada [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Andmestik

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) sisaldab Hollywoodi filmide 224 740 kaadris märgendatud 369 846 inimese pead. See on esitatud [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) vormingus, kus iga pildi kohta on ka selline XML-kirjeldusfail:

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

Selles andmestikus on ainult üks objektiklass `head`, ja iga pea kohta saate piirdekasti koordinaadid. XML-i saate parsida Pythoni teekide abil või kasutada [seda teeki](https://pypi.org/project/pascal-voc/) PASCAL VOC-vorminguga otse tegelemiseks.

## Objektituvastuse treenimine 

Objektituvastusmudelit saab treenida ühel järgmistest viisidest:

* Kasutage näidet, mis pärineb [Kerase õpetusest](https://keras.io/examples/vision/retinanet/) RetinaNeti mudeli treenimiseks.
* Kasutage [torchvisioni RetinaNeti mudelit](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvisioni eeltreenitud detektori peenhäälestamine, nagu on kirjeldatud juhendis [TorchVisioni objektituvastuse peenhäälestamise õpetus](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Märkmik [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) näitab, kuidas eeltreenitud detektorit laadida ja käivitada.

Azure Custom Vision oli veel üks pilvepõhine võimalus, kuid Microsoft lõpetab selle kasutamise 25. septembril 2028. Vaadake [migreerimisjuhiseid](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) kui te seda juba kasutate. Eespool kirjeldatud kohalikud lähenemisviisid ei vaja pilvetellimust.

## Kokkuvõte

Objektituvastust läheb tööstuses sageli vaja. Selle toimimise mõistmine aitab teil hinnata ja treenida mudeleid oma andmete jaoks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->