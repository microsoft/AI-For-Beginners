# Hollywood Heads डेटासेट प्रयोग गरेर टाउको पत्ता लगाउने

प्रयोगशाला अभ्यास: [शुरुआतीहरूका लागि AI पाठ्यक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

भिडियो निगरानी क्यामेराको स्ट्रिममा मानिसहरूको सङ्ख्या गन्नु एउटा महत्त्वपूर्ण काम हो। यसले पसलमा आउने आगन्तुकहरूको सङ्ख्या, रेस्टुरेन्टका व्यस्त समय आदि अनुमान गर्न मद्दत गर्छ। यो काम गर्न हामीले विभिन्न कोणबाट मानव टाउको पत्ता लगाउन सक्नुपर्छ। मानव टाउको पत्ता लगाउने वस्तु पहिचान मोडेललाई तालिम दिन हामी यो प्रयोग गर्न सक्छौँ [Hollywood Heads डेटासेट](https://www.di.ens.fr/willow/research/headdetection/).

## डेटासेट

[Hollywood Heads डेटासेट](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) यसमा हलिउड चलचित्रका २२४,७४० फ्रेमहरूमा चिन्ह लगाइएका ३६९,८४६ वटा मानव टाउका समावेश छन्। यो [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ढाँचामा उपलब्ध छ, जहाँ प्रत्येक तस्बिरसँग यस्तो देखिने XML विवरण फाइल पनि हुन्छ:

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

यस डेटासेटमा वस्तुको एउटा मात्र वर्ग छ `head`, र प्रत्येक टाउकाका लागि बाउन्डिङ बक्सका निर्देशाङ्कहरू दिइएका छन्। तपाईं Python लाइब्रेरीहरू प्रयोग गरेर XML पार्स गर्न सक्नुहुन्छ, वा सिधै PASCAL VOC ढाँचासँग काम गर्न [यो लाइब्रेरी](https://pypi.org/project/pascal-voc/) प्रयोग गर्न सक्नुहुन्छ।

## वस्तु पहिचानको तालिम 

तपाईं निम्नमध्ये कुनै एउटा तरिकाबाट वस्तु पहिचान मोडेललाई तालिम दिन सक्नुहुन्छ:

* को उदाहरण प्रयोग गरेर [Keras ट्युटोरियल](https://keras.io/examples/vision/retinanet/) RetinaNet मोडेललाई तालिम दिनुहोस्।
* प्रयोग गरेर [torchvision RetinaNet मोडेल](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvision बाट पूर्व-तालिम दिइएको डिटेक्टरलाई फाइन-ट्युन गर्नुहोस्, जसरी यहाँ वर्णन गरिएको छ: [TorchVision वस्तु पहिचान फाइन-ट्युनिङ ट्युटोरियल](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)। [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) नोटबुकले पूर्व-तालिम दिइएको डिटेक्टर कसरी लोड गर्ने र चलाउने भन्ने देखाउँछ।

Azure Custom Vision अर्को क्लाउड विकल्प थियो, तर Microsoft ले यसलाई सेप्टेम्बर २५, २०२८ मा बन्द गर्नेछ। हेर्नुहोस् [स्थानान्तरणसम्बन्धी मार्गदर्शन](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) यदि तपाईंले यसलाई पहिल्यै प्रयोग गरिरहनुभएको छ भने। माथिका स्थानीय विधिहरूका लागि क्लाउड सदस्यता आवश्यक पर्दैन।

## मुख्य कुरा

वस्तु पहिचान उद्योगमा प्रायः आवश्यक हुन्छ। यो कसरी काम गर्छ भन्ने बुझ्दा तपाईंलाई आफ्नै डेटाका लागि मोडेलहरूको मूल्याङ्कन र तालिम गर्न मद्दत मिल्छ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->