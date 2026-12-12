# ہالی وڈ ہیڈز ڈیٹاسیٹ استعمال کرتے ہوئے سروں کی شناخت

سے لیب اسائنمنٹ [اے آئی فار بیگنرز کا نصاب](https://github.com/microsoft/ai-for-beginners).

## کام

ویڈیو نگرانی کے کیمرے کی ویڈیو اسٹریم میں لوگوں کی تعداد گننا ایک اہم کام ہے، جس سے ہم دکانوں میں آنے والوں کی تعداد، ریستوران میں مصروف اوقات وغیرہ کا اندازہ لگا سکتے ہیں۔ اس کام کو حل کرنے کے لیے ہمیں مختلف زاویوں سے انسانی سروں کی شناخت کرنے کے قابل ہونا ہوگا۔ انسانی سروں کی شناخت کے لیے آبجیکٹ ڈیٹیکشن ماڈل کو تربیت دینے کے لیے ہم استعمال کر سکتے ہیں [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ڈیٹاسیٹ

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) میں ہالی وڈ فلموں کے 224,740 فریموں میں نشان زدہ 369,846 انسانی سر شامل ہیں۔ یہ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) فارمیٹ میں فراہم کیا گیا ہے، جہاں ہر تصویر کے ساتھ ایک XML تفصیلی فائل بھی ہوتی ہے جو اس طرح نظر آتی ہے:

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

اس ڈیٹاسیٹ میں آبجیکٹس کی صرف ایک کلاس ہے `head`، اور ہر سر کے لیے آپ کو باؤنڈنگ باکس کے نقاط ملتے ہیں۔ آپ Python لائبریریوں کا استعمال کرکے XML کو پارس کر سکتے ہیں، یا [یہ لائبریری](https://pypi.org/project/pascal-voc/) PASCAL VOC فارمیٹ سے براہِ راست نمٹنے کے لیے استعمال کر سکتے ہیں۔

## آبجیکٹ ڈیٹیکشن کی تربیت 

آپ درج ذیل طریقوں میں سے کسی ایک کا استعمال کرکے آبجیکٹ ڈیٹیکشن ماڈل کو تربیت دے سکتے ہیں:

* استعمال کرتے ہوئے [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) اور اس کی Python API کے ذریعے کلاؤڈ میں ماڈل کو پروگرام کے ذریعے تربیت دیں۔ Custom Vision ماڈل کی تربیت کے لیے چند سو سے زیادہ تصاویر استعمال نہیں کر سکے گا، اس لیے آپ کو ڈیٹاسیٹ محدود کرنا پڑ سکتا ہے۔
* مثال استعمال کرتے ہوئے، جو [Keras ٹیوٹوریل](https://keras.io/examples/vision/retinanet/) میں RetinaNet ماڈل کو تربیت دینے کے لیے دی گئی ہے۔
* استعمال کرتے ہوئے [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision میں شامل بلٹ اِن ماڈیول۔
* torchvision سے پہلے سے تربیت یافتہ ڈیٹیکٹر کو فائن ٹیون کرنا، جیسا کہ [TorchVision آبجیکٹ ڈیٹیکشن فائن ٹیوننگ ٹیوٹوریل](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)میں بیان کیا گیا ہے۔ ڈیٹاسیٹ کے ایک چھوٹے ذیلی حصے پر اچھا نتیجہ حاصل کرنے کا یہ تیز ترین طریقہ ہے؛ [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) نوٹ بک دکھاتی ہے کہ ایسے ڈیٹیکٹر کو کیسے لوڈ اور چلایا جائے۔

## خلاصہ

آبجیکٹ ڈیٹیکشن ایک ایسا کام ہے جس کی صنعت میں اکثر ضرورت پڑتی ہے۔ اگرچہ آبجیکٹ ڈیٹیکشن کے لیے کچھ خدمات استعمال کی جا سکتی ہیں (مثلاً [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))، تاہم یہ سمجھنا اہم ہے کہ آبجیکٹ ڈیٹیکشن کیسے کام کرتا ہے اور اپنے ماڈلز کو خود تربیت دینے کے قابل ہونا بھی ضروری ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->