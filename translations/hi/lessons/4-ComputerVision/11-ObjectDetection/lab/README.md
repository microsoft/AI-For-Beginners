# Hollywood Heads Dataset का उपयोग करके सिर पहचान

इससे लैब असाइनमेंट [शुरुआती लोगों के लिए AI पाठ्यक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

वीडियो निगरानी कैमरे की स्ट्रीम में लोगों की संख्या गिनना एक महत्वपूर्ण कार्य है। इससे हम दुकानों में आने वाले आगंतुकों की संख्या, रेस्तराँ के व्यस्त समय आदि का अनुमान लगा सकते हैं। इस कार्य को हल करने के लिए हमें अलग-अलग कोणों से मानवीय सिरों का पता लगाने में सक्षम होना चाहिए। मानवीय सिरों का पता लगाने वाला ऑब्जेक्ट डिटेक्शन मॉडल प्रशिक्षित करने के लिए हम इसका उपयोग कर सकते हैं [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## डेटासेट

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) में हॉलीवुड फ़िल्मों के 224,740 फ़्रेमों में चिह्नित 369,846 मानवीय सिर शामिल हैं। यह [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) फ़ॉर्मेट में दिया गया है, जिसमें हर छवि के लिए इस तरह की एक XML विवरण फ़ाइल भी होती है:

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

इस डेटासेट में ऑब्जेक्ट की केवल एक श्रेणी `head`है, और प्रत्येक सिर के लिए आपको बाउंडिंग बॉक्स के निर्देशांक मिलते हैं। आप Python लाइब्रेरी का उपयोग करके XML को पार्स कर सकते हैं, या [इस लाइब्रेरी](https://pypi.org/project/pascal-voc/) का उपयोग करके सीधे PASCAL VOC फ़ॉर्मेट से काम कर सकते हैं।

## ऑब्जेक्ट डिटेक्शन का प्रशिक्षण 

आप नीचे दिए गए तरीकों में से किसी एक का उपयोग करके ऑब्जेक्ट डिटेक्शन मॉडल को प्रशिक्षित कर सकते हैं:

* इस उदाहरण का उपयोग करके [Keras ट्यूटोरियल](https://keras.io/examples/vision/retinanet/) से RetinaNet मॉडल को प्रशिक्षित करें।
* इसका उपयोग करके [torchvision RetinaNet मॉडल](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvision से पहले से प्रशिक्षित डिटेक्टर को फ़ाइन-ट्यून करें, जैसा कि इसमें बताया गया है [TorchVision ऑब्जेक्ट डिटेक्शन फ़ाइन-ट्यूनिंग ट्यूटोरियल](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)। [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) नोटबुक में पहले से प्रशिक्षित डिटेक्टर को लोड करने और चलाने का तरीका दिखाया गया है।

Azure Custom Vision भी क्लाउड का एक विकल्प था, लेकिन Microsoft इसे 25 सितंबर, 2028 को बंद कर देगा। यदि आप पहले से इसका उपयोग कर रहे हैं, तो [माइग्रेशन संबंधी मार्गदर्शन](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) देखें। ऊपर दिए गए स्थानीय तरीकों के लिए क्लाउड सदस्यता की आवश्यकता नहीं है।

## मुख्य बात

उद्योग में अक्सर ऑब्जेक्ट डिटेक्शन की आवश्यकता होती है। यह समझने से कि यह कैसे काम करता है, आपको अपने डेटा के लिए मॉडल का मूल्यांकन करने और उन्हें प्रशिक्षित करने में मदद मिलती है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->