# Utambuzi wa Vichwa kwa kutumia Seti ya Data ya Hollywood Heads

Kazi ya Maabara kutoka kwenye [Mtaala wa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Kazi

Kuhesabu idadi ya watu kwenye mtiririko wa video kutoka kamera ya uangalizi ni kazi muhimu inayotuwezesha kukadiria idadi ya wageni madukani, saa zenye shughuli nyingi kwenye mgahawa, n.k. Ili kutekeleza kazi hii, tunahitaji kuweza kutambua vichwa vya watu kutoka pembe mbalimbali. Ili kufundisha modeli ya utambuzi wa vitu itambue vichwa vya watu, tunaweza kutumia [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Seti ya Data

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ina vichwa 369,846 vya watu vilivyowekewa alama katika fremu 224,740 za filamu za Hollywood. Imetolewa katika umbizo la [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ambapo kwa kila picha kuna pia faili ya maelezo ya XML inayoonekana hivi:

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

Katika seti hii ya data, kuna aina moja tu ya vitu `head`, na kwa kila kichwa unapata viwianishi vya kisanduku kinachokizunguka. Unaweza kuchanganua XML kwa kutumia maktaba za Python, au utumie [maktaba hii](https://pypi.org/project/pascal-voc/) ili kushughulikia moja kwa moja umbizo la PASCAL VOC.

## Kufundisha Utambuzi wa Vitu 

Unaweza kufundisha modeli ya utambuzi wa vitu kwa kutumia mojawapo ya njia zifuatazo:

* Kutumia mfano kutoka kwenye [mafunzo ya Keras](https://keras.io/examples/vision/retinanet/) ili kufundisha modeli ya RetinaNet.
* Kutumia modeli ya [RetinaNet ya torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Kurekebisha kigunduzi kilichofundishwa awali kutoka torchvision kwa kutumia data mpya, kama ilivyoelezwa katika [mafunzo ya TorchVision kuhusu Kurekebisha Kigunduzi cha Utambuzi wa Vitu kwa kutumia Data Mpya](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Daftari la [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) linaonyesha jinsi ya kupakia na kuendesha kigunduzi kilichofundishwa awali.

Azure Custom Vision ilikuwa chaguo jingine la huduma ya wingu, lakini Microsoft itaisitisha tarehe 25 Septemba 2028. Tazama [mwongozo wa kuhamia](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ikiwa tayari unaitumia. Mbinu za ndani zilizo hapo juu hazihitaji usajili wa huduma ya wingu.

## Jambo la Kukumbuka

Utambuzi wa vitu huhitajika mara nyingi katika sekta mbalimbali. Kuelewa jinsi unavyofanya kazi hukusaidia kutathmini na kufundisha modeli kwa data yako mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->