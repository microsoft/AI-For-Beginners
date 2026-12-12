# Hollywood Heads डेटासेट वापरून डोक्यांची ओळख

यांच्याकडून प्रयोगशाळा असाइनमेंट [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## कार्य

व्हिडिओ निगराणी कॅमेऱ्याच्या प्रवाहात दिसणाऱ्या लोकांची संख्या मोजणे हे एक महत्त्वाचे काम आहे. यामुळे दुकानातील अभ्यागतांची संख्या, रेस्टॉरंटमधील गर्दीचे तास इत्यादींचा अंदाज घेता येतो. हे काम सोडवण्यासाठी, आपल्याला वेगवेगळ्या कोनांतून मानवी डोकी ओळखता आली पाहिजेत. मानवी डोकी ओळखण्यासाठी ऑब्जेक्ट डिटेक्शन मॉडेल प्रशिक्षित करण्याकरिता आपण वापरू शकतो [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## डेटासेट

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) मध्ये हॉलीवूड चित्रपटांतील 224,740 चित्रफ्रेममध्ये नोंदवलेली 369,846 मानवी डोकी आहेत. हे [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) स्वरूपात दिलेले आहे. प्रत्येक प्रतिमेसाठी खालीलप्रमाणे XML वर्णन फाइलदेखील असते:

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

या डेटासेटमध्ये वस्तूंचा केवळ एक वर्ग आहे `head`, आणि प्रत्येक डोक्यासाठी तुम्हाला बाउंडिंग बॉक्सचे निर्देशांक मिळतात. XML चे विश्लेषण करण्यासाठी तुम्ही Python लायब्ररी वापरू शकता किंवा [ही लायब्ररी](https://pypi.org/project/pascal-voc/) PASCAL VOC स्वरूपाशी थेट व्यवहार करण्यासाठी वापरू शकता.

## ऑब्जेक्ट डिटेक्शनचे प्रशिक्षण 

तुम्ही खालीलपैकी एका मार्गाने ऑब्जेक्ट डिटेक्शन मॉडेल प्रशिक्षित करू शकता:

* वापरून [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) आणि क्लाउडमध्ये मॉडेल प्रोग्रामॅटिक पद्धतीने प्रशिक्षित करण्यासाठी त्याचा Python API. Custom Vision मॉडेल प्रशिक्षित करताना काहीशेहून अधिक प्रतिमा वापरू शकणार नाही, त्यामुळे तुम्हाला डेटासेट मर्यादित ठेवावा लागू शकतो.
* येथील उदाहरण वापरून [Keras tutorial](https://keras.io/examples/vision/retinanet/) RetinaNet मॉडेल प्रशिक्षित करण्यासाठी.
* वापरून [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision मधील अंगभूत मॉड्यूल.
* TorchVision मधील पूर्वप्रशिक्षित डिटेक्टरचे फाइन-ट्यूनिंग करणे, जसे की [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). डेटासेटच्या छोट्या उपसंचावर चांगला परिणाम मिळवण्याचा हा सर्वात जलद मार्ग आहे; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) या नोटबुकमध्ये असा डिटेक्टर कसा लोड करायचा आणि चालवायचा हे दाखवले आहे.

## मुख्य मुद्दा

ऑब्जेक्ट डिटेक्शन हे उद्योगक्षेत्रात वारंवार आवश्यक असणारे काम आहे. ऑब्जेक्ट डिटेक्शन करण्यासाठी काही सेवा वापरता येतात (उदाहरणार्थ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), तरीही ऑब्जेक्ट डिटेक्शन कसे कार्य करते हे समजून घेणे आणि स्वतःची मॉडेल्स प्रशिक्षित करता येणे महत्त्वाचे आहे.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->