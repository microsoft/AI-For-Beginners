# Hollywood Heads Dataset ఉపయోగించి తలలను గుర్తించడం

దీనిలోని ల్యాబ్ అసైన్‌మెంట్ [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## పని

వీడియో నిఘా కెమెరా స్ట్రీమ్‌లో వ్యక్తుల సంఖ్యను లెక్కించడం ఒక ముఖ్యమైన పని. దీనివల్ల దుకాణాల్లోకి వచ్చే సందర్శకుల సంఖ్యను, రెస్టారెంట్‌లో రద్దీగా ఉండే సమయాలను అంచనా వేయవచ్చు. ఈ పనిని పరిష్కరించడానికి, వివిధ కోణాల నుంచి మానవ తలలను గుర్తించగలగాలి. మానవ తలలను గుర్తించే ఆబ్జెక్ట్ డిటెక్షన్ మోడల్‌కు శిక్షణ ఇవ్వడానికి, మనం [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## డేటాసెట్

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) లో హాలీవుడ్ సినిమాలకు చెందిన 224,740 సినిమా ఫ్రేమ్‌లలో గుర్తించబడిన 369,846 మానవ తలలు ఉన్నాయి. ఇది [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ఫార్మాట్‌లో అందించబడుతుంది. ప్రతి చిత్రానికి ఈ విధంగా కనిపించే XML వివరణ ఫైల్ కూడా ఉంటుంది:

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

ఈ డేటాసెట్‌లో వస్తువుల తరగతి ఒక్కటే ఉంది `head`, ప్రతి తలకు బౌండింగ్ బాక్స్ కోఆర్డినేట్‌లు కూడా ఉంటాయి. Python లైబ్రరీలను ఉపయోగించి XMLను పార్స్ చేయవచ్చు లేదా [ఈ లైబ్రరీని](https://pypi.org/project/pascal-voc/) PASCAL VOC ఫార్మాట్‌తో నేరుగా పని చేయడానికి ఉపయోగించవచ్చు.

## ఆబ్జెక్ట్ డిటెక్షన్‌కు శిక్షణ ఇవ్వడం 

కింది మార్గాల్లో ఒకదాన్ని ఉపయోగించి ఆబ్జెక్ట్ డిటెక్షన్ మోడల్‌కు శిక్షణ ఇవ్వవచ్చు:

* ఉదాహరణను ఉపయోగించి [Keras tutorial](https://keras.io/examples/vision/retinanet/) లో RetinaNet మోడల్‌కు శిక్షణ ఇవ్వండి.
* ఉపయోగించి [torchvision RetinaNet model](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvision నుంచి ముందే శిక్షణ పొందిన డిటెక్టర్‌కు ఫైన్-ట్యూనింగ్ చేయడం, ఇది [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). ఆ [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) నోట్‌బుక్‌లో ముందే శిక్షణ పొందిన డిటెక్టర్‌ను ఎలా లోడ్ చేసి అమలు చేయాలో చూపిస్తుంది.

Azure Custom Vision కూడా ఒక క్లౌడ్ ఎంపికగా ఉండేది, అయితే Microsoft దాన్ని సెప్టెంబర్ 25, 2028న నిలిపివేయనుంది. మీరు ఇప్పటికే దాన్ని ఉపయోగిస్తుంటే, [మైగ్రేషన్ మార్గదర్శకాలను](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) చూడండి. పైన పేర్కొన్న స్థానిక పద్ధతులకు క్లౌడ్ సబ్‌స్క్రిప్షన్ అవసరం లేదు.

## ముఖ్యాంశం

పరిశ్రమలో ఆబ్జెక్ట్ డిటెక్షన్ తరచుగా అవసరమవుతుంది. ఇది ఎలా పనిచేస్తుందో అర్థం చేసుకోవడం, మీ స్వంత డేటా కోసం మోడళ్లను మూల్యాంకనం చేసి శిక్షణ ఇవ్వడానికి సహాయపడుతుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->