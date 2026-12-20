# Hollywood Heads Dataset ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਿਰਾਂ ਦੀ ਪਛਾਣ

ਇਸ ਤੋਂ ਲੈਬ ਅਸਾਈਨਮੈਂਟ: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AI ਪਾਠਕ੍ਰਮ](https://github.com/microsoft/ai-for-beginners).

## ਕਾਰਜ

ਵੀਡੀਓ ਨਿਗਰਾਨੀ ਕੈਮਰੇ ਦੀ ਸਟ੍ਰੀਮ ਵਿੱਚ ਲੋਕਾਂ ਦੀ ਗਿਣਤੀ ਕਰਨਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਕੰਮ ਹੈ, ਜਿਸ ਨਾਲ ਅਸੀਂ ਦੁਕਾਨਾਂ ਵਿੱਚ ਆਉਣ ਵਾਲੇ ਲੋਕਾਂ ਦੀ ਗਿਣਤੀ, ਰੈਸਟੋਰੈਂਟ ਦੇ ਰੁਝੇਵੇਂ ਵਾਲੇ ਸਮੇਂ ਆਦਿ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾ ਸਕਦੇ ਹਾਂ। ਇਸ ਕੰਮ ਨੂੰ ਹੱਲ ਕਰਨ ਲਈ, ਸਾਨੂੰ ਵੱਖ-ਵੱਖ ਕੋਣਾਂ ਤੋਂ ਮਨੁੱਖੀ ਸਿਰਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਮਨੁੱਖੀ ਸਿਰਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਮਾਡਲ ਨੂੰ ਸਿਖਲਾਈ ਦੇਣ ਵਾਸਤੇ, ਅਸੀਂ ਇਹ ਵਰਤ ਸਕਦੇ ਹਾਂ [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ਡੇਟਾਸੈੱਟ

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ਵਿੱਚ ਹਾਲੀਵੁੱਡ ਫ਼ਿਲਮਾਂ ਦੇ 224,740 ਫ਼ਿਲਮ ਫਰੇਮਾਂ ਵਿੱਚ 369,846 ਮਨੁੱਖੀ ਸਿਰਾਂ ਨੂੰ ਐਨੋਟੇਟ ਕੀਤਾ ਗਿਆ ਹੈ। ਇਹ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ਫਾਰਮੈਟ ਵਿੱਚ ਦਿੱਤਾ ਗਿਆ ਹੈ, ਜਿਸ ਵਿੱਚ ਹਰ ਚਿੱਤਰ ਲਈ ਇਸ ਤਰ੍ਹਾਂ ਦੀ ਇੱਕ XML ਵਰਣਨ ਫ਼ਾਈਲ ਵੀ ਹੁੰਦੀ ਹੈ:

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

ਇਸ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਵਸਤੂਆਂ ਦੀ ਸਿਰਫ਼ ਇੱਕ ਸ਼੍ਰੇਣੀ ਹੈ `head`, ਅਤੇ ਹਰ ਸਿਰ ਲਈ ਤੁਹਾਨੂੰ ਬਾਊਂਡਿੰਗ ਬਾਕਸ ਦੇ ਕੋਆਰਡੀਨੇਟ ਮਿਲਦੇ ਹਨ। ਤੁਸੀਂ Python ਲਾਇਬ੍ਰੇਰੀਆਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ XML ਪਾਰਸ ਕਰ ਸਕਦੇ ਹੋ, ਜਾਂ [ਇਹ ਲਾਇਬ੍ਰੇਰੀ](https://pypi.org/project/pascal-voc/) PASCAL VOC ਫਾਰਮੈਟ ਨਾਲ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਕੰਮ ਕਰਨ ਲਈ ਵਰਤ ਸਕਦੇ ਹੋ।

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਦੀ ਸਿਖਲਾਈ 

ਤੁਸੀਂ ਹੇਠਾਂ ਦਿੱਤੇ ਕਿਸੇ ਇੱਕ ਤਰੀਕੇ ਨਾਲ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਮਾਡਲ ਨੂੰ ਸਿਖਲਾਈ ਦੇ ਸਕਦੇ ਹੋ:

* ਇਸ ਦੀ ਉਦਾਹਰਨ ਵਰਤ ਕੇ [Keras ਟਿਊਟੋਰਿਅਲ](https://keras.io/examples/vision/retinanet/) RetinaNet ਮਾਡਲ ਨੂੰ ਸਿਖਲਾਈ ਦੇਣ ਲਈ।
* ਦੀ ਵਰਤੋਂ ਕਰਕੇ [torchvision RetinaNet ਮਾਡਲ](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvision ਤੋਂ ਪਹਿਲਾਂ ਤੋਂ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਡਿਟੈਕਟਰ ਨੂੰ ਹੋਰ ਸਿਖਲਾਈ ਦੇਣਾ, ਜਿਵੇਂ ਕਿ ਇਸ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ [TorchVision ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਫਾਈਨ-ਟਿਊਨਿੰਗ ਟਿਊਟੋਰਿਅਲ](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)। [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ਨੋਟਬੁੱਕ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਪਹਿਲਾਂ ਤੋਂ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਡਿਟੈਕਟਰ ਨੂੰ ਕਿਵੇਂ ਲੋਡ ਕਰਨਾ ਅਤੇ ਚਲਾਉਣਾ ਹੈ।

Azure Custom Vision ਇੱਕ ਹੋਰ ਕਲਾਉਡ ਵਿਕਲਪ ਸੀ, ਪਰ Microsoft ਇਸਨੂੰ 25 ਸਤੰਬਰ, 2028 ਨੂੰ ਬੰਦ ਕਰ ਦੇਵੇਗਾ। ਵੇਖੋ [ਮਾਈਗ੍ਰੇਸ਼ਨ ਮਾਰਗਦਰਸ਼ਨ](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ਜੇ ਤੁਸੀਂ ਇਸਨੂੰ ਪਹਿਲਾਂ ਹੀ ਵਰਤ ਰਹੇ ਹੋ। ਉੱਪਰ ਦਿੱਤੇ ਸਥਾਨਕ ਤਰੀਕਿਆਂ ਲਈ ਕਲਾਉਡ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## ਮੁੱਖ ਗੱਲ

ਉਦਯੋਗ ਵਿੱਚ ਅਕਸਰ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਦੀ ਲੋੜ ਪੈਂਦੀ ਹੈ। ਇਹ ਸਮਝਣਾ ਕਿ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ, ਤੁਹਾਨੂੰ ਆਪਣੇ ਡੇਟਾ ਲਈ ਮਾਡਲਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਸਿਖਲਾਈ ਦੇਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->