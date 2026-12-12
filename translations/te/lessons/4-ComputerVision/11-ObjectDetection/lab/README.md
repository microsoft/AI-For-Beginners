# హాలీవుడ్ హెడ్స్ డేటాసెట్‌ను ఉపయోగించి తలలను గుర్తించడం

దీనిలోని ల్యాబ్ అసైన్‌మెంట్ [AI for Beginners పాఠ్యప్రణాళిక](https://github.com/microsoft/ai-for-beginners).

## పని

వీడియో నిఘా కెమెరా ప్రసారంలో వ్యక్తుల సంఖ్యను లెక్కించడం ఒక ముఖ్యమైన పని. దీని ద్వారా దుకాణానికి వచ్చిన సందర్శకుల సంఖ్య, రెస్టారెంట్‌లో రద్దీగా ఉండే సమయాలు మొదలైనవాటిని అంచనా వేయవచ్చు. ఈ పనిని పరిష్కరించడానికి, మనం వివిధ కోణాల నుంచి మానవ తలలను గుర్తించగలగాలి. మానవ తలలను గుర్తించే ఆబ్జెక్ట్ డిటెక్షన్ మోడల్‌కు శిక్షణ ఇవ్వడానికి, మనం [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## డేటాసెట్

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) లోని హాలీవుడ్ సినిమాల 224,740 ఫ్రేమ్‌లలో 369,846 మానవ తలలకు గుర్తులు ఉన్నాయి. ఇది [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ఫార్మాట్‌లో అందించబడుతుంది. ఈ ఫార్మాట్‌లో, ప్రతి చిత్రానికి ఇలా కనిపించే XML వివరణ ఫైల్ కూడా ఉంటుంది:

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

ఈ డేటాసెట్‌లో వస్తువుల తరగతి ఒక్కటే `head`గా ఉంది. ప్రతి తలకు బౌండింగ్ బాక్స్ కోఆర్డినేట్లు ఉంటాయి. XMLను పార్స్ చేయడానికి Python లైబ్రరీలను ఉపయోగించవచ్చు లేదా PASCAL VOC ఫార్మాట్‌తో నేరుగా పని చేయడానికి [ఈ లైబ్రరీని](https://pypi.org/project/pascal-voc/) ఉపయోగించవచ్చు.

## ఆబ్జెక్ట్ డిటెక్షన్‌కు శిక్షణ 

కింది మార్గాల్లో ఒకదాన్ని ఉపయోగించి ఆబ్జెక్ట్ డిటెక్షన్ మోడల్‌కు శిక్షణ ఇవ్వవచ్చు:

* ను ఉపయోగించి [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) మరియు దాని Python API ద్వారా క్లౌడ్‌లో మోడల్‌కు ప్రోగ్రామాటిక్‌గా శిక్షణ ఇవ్వడం. Custom Vision మోడల్‌కు శిక్షణ ఇవ్వడానికి కొన్ని వందల కంటే ఎక్కువ చిత్రాలను ఉపయోగించలేకపోవచ్చు, కాబట్టి మీరు డేటాసెట్ పరిమాణాన్ని తగ్గించాల్సి రావచ్చు.
* దీనిలోని ఉదాహరణను ఉపయోగించి [Keras ట్యుటోరియల్](https://keras.io/examples/vision/retinanet/) ను ఉపయోగించి RetinaNet మోడల్‌కు శిక్షణ ఇవ్వడం.
* ను ఉపయోగించి [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvisionలోని అంతర్నిర్మిత మాడ్యూల్.
* లో వివరించిన విధంగా, torchvision నుంచి ముందే శిక్షణ పొందిన డిటెక్టర్‌ను [TorchVision ఆబ్జెక్ట్ డిటెక్షన్ ఫైన్‌ట్యూనింగ్ ట్యుటోరియల్](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)లో ఉన్న సూచనలతో ఫైన్‌ట్యూనింగ్ చేయడం. డేటాసెట్‌లోని చిన్న ఉపసమితిపై మంచి ఫలితాన్ని పొందడానికి ఇది అత్యంత వేగవంతమైన మార్గం; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) నోట్‌బుక్ అటువంటి డిటెక్టర్‌ను ఎలా లోడ్ చేసి అమలు చేయాలో చూపిస్తుంది.

## ముఖ్యాంశం

పరిశ్రమలో తరచుగా అవసరమయ్యే పని ఆబ్జెక్ట్ డిటెక్షన్. ఆబ్జెక్ట్ డిటెక్షన్ నిర్వహించడానికి ఉపయోగించగల కొన్ని సేవలు ఉన్నప్పటికీ (ఉదాహరణకు [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))వంటి సేవలు, ఆబ్జెక్ట్ డిటెక్షన్ ఎలా పనిచేస్తుందో అర్థం చేసుకోవడం, అలాగే మీ స్వంత మోడళ్లకు శిక్షణ ఇవ్వగలగడం ముఖ్యం.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->