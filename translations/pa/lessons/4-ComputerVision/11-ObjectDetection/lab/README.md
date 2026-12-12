# Hollywood Heads Dataset ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਿਰਾਂ ਦੀ ਪਛਾਣ

ਤੋਂ ਲੈਬ ਅਸਾਈਨਮੈਂਟ [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## ਕੰਮ

ਵੀਡੀਓ ਨਿਗਰਾਨੀ ਕੈਮਰੇ ਦੀ ਸਟ੍ਰੀਮ ਵਿੱਚ ਲੋਕਾਂ ਦੀ ਗਿਣਤੀ ਕਰਨਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਕੰਮ ਹੈ, ਜੋ ਸਾਨੂੰ ਦੁਕਾਨਾਂ ਵਿੱਚ ਆਉਣ ਵਾਲੇ ਲੋਕਾਂ ਦੀ ਗਿਣਤੀ, ਰੈਸਟੋਰੈਂਟ ਦੇ ਰੁਝੇਵੇਂ ਵਾਲੇ ਸਮੇਂ ਆਦਿ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ। ਇਸ ਕੰਮ ਨੂੰ ਹੱਲ ਕਰਨ ਲਈ, ਸਾਨੂੰ ਵੱਖ-ਵੱਖ ਕੋਣਾਂ ਤੋਂ ਮਨੁੱਖੀ ਸਿਰਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਮਨੁੱਖੀ ਸਿਰਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਵਾਲੇ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਮਾਡਲ ਨੂੰ ਟ੍ਰੇਨ ਕਰਨ ਲਈ, ਅਸੀਂ ਵਰਤ ਸਕਦੇ ਹਾਂ [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ਡੇਟਾਸੈੱਟ

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ਵਿੱਚ ਹਾਲੀਵੁੱਡ ਫ਼ਿਲਮਾਂ ਦੇ 224,740 ਫ੍ਰੇਮਾਂ ਵਿੱਚ ਚਿੰਨ੍ਹਿਤ 369,846 ਮਨੁੱਖੀ ਸਿਰ ਸ਼ਾਮਲ ਹਨ। ਇਹ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ਫਾਰਮੈਟ ਵਿੱਚ ਦਿੱਤਾ ਗਿਆ ਹੈ, ਜਿੱਥੇ ਹਰੇਕ ਚਿੱਤਰ ਲਈ ਇੱਕ XML ਵੇਰਵਾ ਫ਼ਾਈਲ ਵੀ ਹੁੰਦੀ ਹੈ, ਜੋ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ:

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

ਇਸ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਵਸਤੂਆਂ ਦੀ ਸਿਰਫ਼ ਇੱਕ ਹੀ ਸ਼੍ਰੇਣੀ ਹੈ `head`, ਅਤੇ ਹਰ ਸਿਰ ਲਈ ਤੁਹਾਨੂੰ ਬਾਊਂਡਿੰਗ ਬਾਕਸ ਦੇ ਕੋਆਰਡੀਨੇਟ ਮਿਲਦੇ ਹਨ। ਤੁਸੀਂ Python ਲਾਇਬ੍ਰੇਰੀਆਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ XML ਪਾਰਸ ਕਰ ਸਕਦੇ ਹੋ, ਜਾਂ ਵਰਤ ਸਕਦੇ ਹੋ [ਇਹ ਲਾਇਬ੍ਰੇਰੀ](https://pypi.org/project/pascal-voc/) PASCAL VOC ਫਾਰਮੈਟ ਨਾਲ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਕੰਮ ਕਰਨ ਲਈ।

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਦੀ ਟ੍ਰੇਨਿੰਗ 

ਤੁਸੀਂ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਮਾਡਲ ਨੂੰ ਟ੍ਰੇਨ ਕਰ ਸਕਦੇ ਹੋ:

* ਦੀ ਵਰਤੋਂ ਕਰਕੇ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ਅਤੇ ਕਲਾਉਡ ਵਿੱਚ ਮਾਡਲ ਨੂੰ ਪ੍ਰੋਗਰਾਮੈਟਿਕ ਢੰਗ ਨਾਲ ਟ੍ਰੇਨ ਕਰਨ ਲਈ ਇਸਦੀ Python API ਦੀ ਵਰਤੋਂ ਕਰਕੇ। Custom Vision ਮਾਡਲ ਨੂੰ ਟ੍ਰੇਨ ਕਰਨ ਲਈ ਕੁਝ ਸੌ ਤੋਂ ਵੱਧ ਚਿੱਤਰਾਂ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕੇਗਾ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਡੇਟਾਸੈੱਟ ਸੀਮਿਤ ਕਰਨਾ ਪੈ ਸਕਦਾ ਹੈ।
* ਦੀ ਉਦਾਹਰਨ ਦੀ ਵਰਤੋਂ ਕਰਕੇ [Keras ਟਿਊਟੋਰਿਅਲ](https://keras.io/examples/vision/retinanet/) RetinaNet ਮਾਡਲ ਨੂੰ ਟ੍ਰੇਨ ਕਰਨ ਲਈ।
* ਦੀ ਵਰਤੋਂ ਕਰਕੇ [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision ਵਿੱਚ ਬਿਲਟ-ਇਨ ਮੋਡੀਊਲ।
* torchvision ਤੋਂ ਪਹਿਲਾਂ-ਟ੍ਰੇਨ ਕੀਤੇ ਡਿਟੈਕਟਰ ਨੂੰ ਫਾਈਨ-ਟਿਊਨ ਕਰਨਾ, ਜਿਵੇਂ ਕਿ [TorchVision Object Detection Finetuning ਟਿਊਟੋਰਿਅਲ](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). ਇਹ ਡੇਟਾਸੈੱਟ ਦੇ ਛੋਟੇ ਉਪਸਮੂਹ 'ਤੇ ਵਧੀਆ ਨਤੀਜਾ ਪ੍ਰਾਪਤ ਕਰਨ ਦਾ ਸਭ ਤੋਂ ਤੇਜ਼ ਤਰੀਕਾ ਹੈ; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ਨੋਟਬੁੱਕ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਅਜਿਹੇ ਡਿਟੈਕਟਰ ਨੂੰ ਕਿਵੇਂ ਲੋਡ ਕਰਨਾ ਅਤੇ ਚਲਾਉਣਾ ਹੈ।

## ਮੁੱਖ ਸਿੱਖਿਆ

ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਇੱਕ ਅਜਿਹਾ ਕੰਮ ਹੈ ਜਿਸਦੀ ਉਦਯੋਗ ਵਿੱਚ ਅਕਸਰ ਲੋੜ ਪੈਂਦੀ ਹੈ। ਹਾਲਾਂਕਿ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਕਰਨ ਲਈ ਕੁਝ ਸੇਵਾਵਾਂ ਵਰਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ (ਜਿਵੇਂ ਕਿ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), ਇਹ ਸਮਝਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਆਪਣੇ ਮਾਡਲਾਂ ਨੂੰ ਟ੍ਰੇਨ ਕਰਨ ਦੇ ਯੋਗ ਹੋਣਾ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->