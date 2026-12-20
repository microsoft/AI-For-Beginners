# Hollywood Heads Dataset वापरून डोक्यांची ओळख

यामधील प्रयोगशाळा असाइनमेंट [नवशिक्यांसाठी AI अभ्यासक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

व्हिडिओ पाळत ठेवणाऱ्या कॅमेऱ्याच्या प्रवाहातील लोकांची संख्या मोजणे हे एक महत्त्वाचे कार्य आहे. यामुळे दुकानातील अभ्यागतांची संख्या, रेस्टॉरंटमधील गर्दीचे तास इत्यादींचा अंदाज घेता येतो. हे कार्य सोडवण्यासाठी, वेगवेगळ्या कोनांतून दिसणारी मानवी डोकी ओळखता येणे आवश्यक आहे. मानवी डोकी ओळखण्यासाठी ऑब्जेक्ट डिटेक्शन मॉडेल प्रशिक्षित करण्याकरिता, आपण वापरू शकतो [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## डेटासेट

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) मध्ये हॉलीवूड चित्रपटांमधील 224,740 चित्रपट फ्रेममध्ये नोंदवलेली 369,846 मानवी डोकी आहेत. हे [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) स्वरूपात उपलब्ध आहे. प्रत्येक प्रतिमेसाठी यासारखी XML वर्णन फाइलही दिलेली असते:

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

या डेटासेटमध्ये वस्तूंचा फक्त एकच वर्ग आहे `head`, आणि प्रत्येक डोक्यासाठी बाउंडिंग बॉक्सचे निर्देशांक मिळतात. XML पार्स करण्यासाठी तुम्ही Python लायब्ररी वापरू शकता किंवा [ही लायब्ररी](https://pypi.org/project/pascal-voc/) PASCAL VOC स्वरूपाशी थेट व्यवहार करण्यासाठी वापरू शकता.

## ऑब्जेक्ट डिटेक्शनचे प्रशिक्षण 

तुम्ही खालीलपैकी एका पद्धतीने ऑब्जेक्ट डिटेक्शन मॉडेल प्रशिक्षित करू शकता:

* यामधील उदाहरण वापरून [Keras ट्यूटोरियल](https://keras.io/examples/vision/retinanet/) RetinaNet मॉडेल प्रशिक्षित करा.
* यामधील [torchvision RetinaNet मॉडेल](https://pytorch.org/vision/stable/models/retinanet.html).
* Torchvision मधील पूर्वप्रशिक्षित डिटेक्टरचे फाइन-ट्यूनिंग करणे, जसे की [TorchVision Object Detection Finetuning ट्यूटोरियल](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)मध्ये वर्णन केले आहे. या [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) नोटबुकमध्ये पूर्वप्रशिक्षित डिटेक्टर कसा लोड करायचा आणि चालवायचा हे दाखवले आहे.

Azure Custom Vision हा आणखी एक क्लाउड पर्याय होता, परंतु Microsoft 25 सप्टेंबर 2028 रोजी तो बंद करेल. तुम्ही तो आधीपासून वापरत असल्यास, [मायग्रेशनविषयक मार्गदर्शन](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) पहा. वरील स्थानिक पद्धतींसाठी क्लाउड सदस्यत्वाची आवश्यकता नाही.

## मुख्य मुद्दा

उद्योगक्षेत्रात ऑब्जेक्ट डिटेक्शनची अनेकदा आवश्यकता असते. ते कसे कार्य करते हे समजून घेतल्याने तुम्हाला स्वतःच्या डेटासाठी मॉडेलचे मूल्यमापन आणि प्रशिक्षण करता येते.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->