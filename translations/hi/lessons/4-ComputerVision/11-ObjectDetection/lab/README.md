# Hollywood Heads Dataset का उपयोग करके हेड डिटेक्शन

का लैब असाइनमेंट [शुरुआती लोगों के लिए AI पाठ्यक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

वीडियो निगरानी कैमरे की फ़ीड में लोगों की संख्या गिनना एक महत्वपूर्ण कार्य है, जिससे हम दुकानों में आने वाले लोगों की संख्या, रेस्तराँ के व्यस्त समय आदि का अनुमान लगा सकते हैं। इस कार्य को हल करने के लिए, हमें अलग-अलग कोणों से मानव सिरों का पता लगाने में सक्षम होना होगा। मानव सिरों का पता लगाने वाला ऑब्जेक्ट डिटेक्शन मॉडल प्रशिक्षित करने के लिए, हम इसका उपयोग कर सकते हैं [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## डेटासेट

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) में हॉलीवुड फ़िल्मों के 224,740 फ़्रेमों में चिह्नित 369,846 मानव सिर शामिल हैं। इसे [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) फ़ॉर्मैट में उपलब्ध कराया गया है, जहाँ प्रत्येक छवि के लिए एक XML विवरण फ़ाइल भी होती है, जो इस तरह दिखती है:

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

इस डेटासेट में वस्तुओं का केवल एक वर्ग है `head`, और प्रत्येक सिर के लिए आपको बाउंडिंग बॉक्स के निर्देशांक मिलते हैं। आप Python लाइब्रेरी का उपयोग करके XML को पार्स कर सकते हैं, या सीधे PASCAL VOC फ़ॉर्मैट के साथ काम करने के लिए इसका उपयोग कर सकते हैं [यह लाइब्रेरी](https://pypi.org/project/pascal-voc/) ।

## ऑब्जेक्ट डिटेक्शन का प्रशिक्षण 

आप निम्नलिखित में से किसी एक तरीके से ऑब्जेक्ट डिटेक्शन मॉडल को प्रशिक्षित कर सकते हैं:

* का उपयोग करके [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) और इसके Python API से क्लाउड में मॉडल को प्रोग्रामेटिक रूप से प्रशिक्षित करके। Custom Vision मॉडल को प्रशिक्षित करने के लिए कुछ सौ से अधिक छवियों का उपयोग नहीं कर पाएगा, इसलिए आपको डेटासेट को सीमित करना पड़ सकता है।
* से उदाहरण का उपयोग करके [Keras ट्यूटोरियल](https://keras.io/examples/vision/retinanet/) से RetinaNet मॉडल को प्रशिक्षित करने के लिए।
* का उपयोग करके [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision में अंतर्निर्मित मॉड्यूल।
* torchvision से पहले से प्रशिक्षित डिटेक्टर को फ़ाइन-ट्यून करके, जैसा कि इसमें बताया गया है [TorchVision ऑब्जेक्ट डिटेक्शन फ़ाइन-ट्यूनिंग ट्यूटोरियल](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). डेटासेट के छोटे उपसमूह पर अच्छा परिणाम पाने का यह सबसे तेज़ तरीका है; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) नोटबुक दिखाती है कि ऐसे डिटेक्टर को कैसे लोड और चलाया जाए।

## मुख्य निष्कर्ष

उद्योग में अक्सर ऑब्जेक्ट डिटेक्शन की आवश्यकता होती है। हालाँकि ऑब्जेक्ट डिटेक्शन करने के लिए कुछ सेवाएँ उपलब्ध हैं (जैसे कि [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), फिर भी यह समझना महत्वपूर्ण है कि ऑब्जेक्ट डिटेक्शन कैसे काम करता है और अपने मॉडल को स्वयं प्रशिक्षित करने में सक्षम होना भी।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->