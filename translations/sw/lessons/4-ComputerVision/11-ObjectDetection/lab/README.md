# Utambuzi wa Vichwa kwa Kutumia Seti ya Data ya Hollywood Heads

Zoezi la maabara kutoka kwenye [Mtaala wa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Kazi

Kuhesabu idadi ya watu kwenye mtiririko wa video kutoka kwa kamera ya ufuatiliaji ni kazi muhimu inayotuwezesha kukadiria idadi ya wageni madukani, saa zenye shughuli nyingi kwenye mgahawa, n.k. Ili kutatua kazi hii, tunahitaji kuweza kutambua vichwa vya watu kutoka pembe tofauti. Ili kufunza modeli ya utambuzi wa vitu itambue vichwa vya watu, tunaweza kutumia [Seti ya Data ya Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Seti ya Data

[Seti ya Data ya Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ina vichwa vya watu 369,846 vilivyowekewa maelezo katika fremu 224,740 za filamu za Hollywood. Imetolewa katika umbizo la [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ambapo kwa kila picha pia kuna faili ya maelezo ya XML inayoonekana hivi:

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

Katika seti hii ya data, kuna aina moja tu ya vitu `head`, na kwa kila kichwa, unapata viwianishi vya kisanduku cha kukizungushia. Unaweza kuchanganua XML kwa kutumia maktaba za Python, au kutumia [maktaba hii](https://pypi.org/project/pascal-voc/) ili kushughulikia umbizo la PASCAL VOC moja kwa moja.

## Kufunza Utambuzi wa Vitu 

Unaweza kufunza modeli ya utambuzi wa vitu kwa kutumia mojawapo ya njia zifuatazo:

* Kutumia [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) na API yake ya Python ili kufunza modeli kwa utaratibu kwenye wingu. Custom Vision haiwezi kutumia zaidi ya picha mia chache kufunza modeli, kwa hivyo huenda ukahitaji kupunguza ukubwa wa seti ya data.
* Kutumia mfano kutoka kwenye [Mafunzo ya Keras](https://keras.io/examples/vision/retinanet/) ili kufunza modeli ya RetinaNet.
* Kutumia [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) moduli iliyojengewa ndani katika torchvision.
* Kurekebisha kigunduzi kilichofunzwa awali kutoka torchvision, kama ilivyoelezwa kwenye [Mafunzo ya Kurekebisha Vizuri ya Utambuzi wa Vitu ya TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Hii ndiyo njia ya haraka zaidi ya kupata matokeo mazuri kwa kutumia sehemu ndogo ya seti ya data; daftari la [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) linaonyesha jinsi ya kupakia na kutumia kigunduzi kama hicho.

## Jambo la Kukumbuka

Utambuzi wa vitu ni kazi inayohitajika mara kwa mara katika sekta. Ingawa kuna baadhi ya huduma zinazoweza kutumika kufanya utambuzi wa vitu (kama vile [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), ni muhimu kuelewa jinsi utambuzi wa vitu unavyofanya kazi na kuweza kufunza modeli zako mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->