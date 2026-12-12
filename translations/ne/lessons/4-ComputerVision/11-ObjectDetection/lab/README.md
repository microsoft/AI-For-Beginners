# Hollywood Heads Dataset प्रयोग गरेर टाउको पत्ता लगाउने

यसबाट प्रयोगशाला असाइनमेन्ट: [शुरुआतीहरूका लागि एआई पाठ्यक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

भिडियो निगरानी क्यामेराको स्ट्रिममा मानिसहरूको सङ्ख्या गन्नु एउटा महत्त्वपूर्ण काम हो, जसले हामीलाई पसलमा आउने आगन्तुकहरूको सङ्ख्या, रेस्टुरेन्टका व्यस्त समयहरू आदि अनुमान गर्न मद्दत गर्छ। यो काम गर्न हामीले विभिन्न कोणबाट मानव टाउको पत्ता लगाउन सक्नुपर्छ। मानव टाउको पत्ता लगाउने वस्तु पत्ता लगाउने मोडेललाई तालिम दिन हामी यो प्रयोग गर्न सक्छौँ [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## डेटासेट

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) मा हलिउडका चलचित्रका २२४,७४० फ्रेममा चिन्ह लगाइएका ३६९,८४६ मानव टाउको छन्। यो [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ढाँचामा उपलब्ध गराइएको छ, जहाँ प्रत्येक छविसँग यस प्रकारको XML विवरण फाइल पनि हुन्छ:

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

यस डेटासेटमा वस्तुहरूको एउटा मात्र वर्ग `head`छ, र प्रत्येक टाउकोका लागि तपाईंले बाउन्डिङ बक्सका निर्देशाङ्कहरू पाउनुहुन्छ। तपाईं Python पुस्तकालयहरू प्रयोग गरेर XML पार्स गर्न सक्नुहुन्छ, वा PASCAL VOC ढाँचासँग सिधै काम गर्न [यो पुस्तकालय](https://pypi.org/project/pascal-voc/) प्रयोग गर्न सक्नुहुन्छ।

## वस्तु पत्ता लगाउने मोडेललाई तालिम दिने 

तपाईं निम्नमध्ये कुनै एउटा तरिका प्रयोग गरेर वस्तु पत्ता लगाउने मोडेललाई तालिम दिन सक्नुहुन्छ:

* प्रयोग गरेर [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) र यसको Python API प्रयोग गरी क्लाउडमा प्रोग्रामद्वारा मोडेललाई तालिम दिने। Custom Vision ले मोडेललाई तालिम दिन केही सयभन्दा बढी छविहरू प्रयोग गर्न सक्दैन, त्यसैले तपाईंले डेटासेट सीमित गर्नुपर्ने हुन सक्छ।
* को उदाहरण प्रयोग गरेर [Keras ट्युटोरियल](https://keras.io/examples/vision/retinanet/) RetinaNet मोडेललाई तालिम दिन।
* प्रयोग गरेर [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision मा निर्मित मोड्युल।
* TorchVision Object Detection Finetuning ट्युटोरियलमा वर्णन गरिएअनुसार, torchvision बाट पूर्वतालिमप्राप्त डिटेक्टरलाई फाइन-ट्युन गर्ने [TorchVision Object Detection Finetuning ट्युटोरियल](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)। डेटासेटको सानो उपसमूहमा राम्रो नतिजा प्राप्त गर्ने यो सबैभन्दा छिटो तरिका हो; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) नोटबुकमा यस्तो डिटेक्टर कसरी लोड गर्ने र चलाउने भनेर देखाइएको छ।

## मुख्य कुरा

उद्योगमा वस्तु पत्ता लगाउने कामको प्रायः आवश्यकता पर्छ। वस्तु पत्ता लगाउन प्रयोग गर्न सकिने केही सेवाहरू भए तापनि (जस्तै [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))वस्तु पत्ता लगाउने प्रक्रिया कसरी काम गर्छ भन्ने कुरा बुझ्नु र आफ्नै मोडेलहरूलाई तालिम दिन सक्नु महत्त्वपूर्ण छ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->