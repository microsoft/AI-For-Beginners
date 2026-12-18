# ہالی وڈ ہیڈز ڈیٹاسیٹ کے ذریعے سروں کی شناخت

لیب اسائنمنٹ، از [ابتدائی افراد کے لیے AI نصاب](https://github.com/microsoft/ai-for-beginners).

## کام

ویڈیو نگرانی کے کیمرے کی ویڈیو اسٹریم میں لوگوں کی تعداد گننا ایک اہم کام ہے، جس سے ہم دکانوں میں آنے والوں کی تعداد، ریستوران میں مصروف اوقات وغیرہ کا اندازہ لگا سکتے ہیں۔ اس کام کو حل کرنے کے لیے ہمیں مختلف زاویوں سے انسانی سروں کی شناخت کرنے کے قابل ہونا چاہیے۔ انسانی سروں کی شناخت کے لیے آبجیکٹ ڈیٹیکشن ماڈل کی تربیت کے لیے ہم یہ استعمال کر سکتے ہیں [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ڈیٹاسیٹ

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) میں ہالی وڈ فلموں کے 224,740 فریموں میں شناخت کیے گئے 369,846 انسانی سر شامل ہیں۔ یہ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) فارمیٹ میں فراہم کیا گیا ہے، جہاں ہر تصویر کے ساتھ ایک XML وضاحتی فائل بھی ہوتی ہے جو کچھ اس طرح دکھائی دیتی ہے:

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

اس ڈیٹاسیٹ میں آبجیکٹس کی صرف ایک کلاس ہے `head`، اور ہر سر کے لیے آپ کو باؤنڈنگ باکس کے نقاط ملتے ہیں۔ آپ Python لائبریریوں کے ذریعے XML کو پارس کر سکتے ہیں، یا [اس لائبریری](https://pypi.org/project/pascal-voc/) کو براہِ راست PASCAL VOC فارمیٹ سے نمٹنے کے لیے استعمال کر سکتے ہیں۔

## آبجیکٹ ڈیٹیکشن کی تربیت 

آپ درج ذیل میں سے کسی ایک طریقے سے آبجیکٹ ڈیٹیکشن ماڈل کی تربیت کر سکتے ہیں:

* مثال استعمال کرتے ہوئے [Keras ٹیوٹوریل](https://keras.io/examples/vision/retinanet/) سے RetinaNet ماڈل کی تربیت کریں۔
* استعمال کرتے ہوئے [torchvision RetinaNet ماڈل](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvision سے پہلے سے تربیت یافتہ ڈیٹیکٹر کو فائن ٹیون کرنا، جیسا کہ [TorchVision آبجیکٹ ڈیٹیکشن فائن ٹیوننگ ٹیوٹوریل](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)۔ یہ [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) نوٹ بک دکھاتی ہے کہ پہلے سے تربیت یافتہ ڈیٹیکٹر کو کیسے لوڈ اور چلایا جائے۔

Azure Custom Vision بھی کلاؤڈ کا ایک متبادل تھا، لیکن Microsoft اسے 25 ستمبر 2028 کو بند کر دے گا۔ دیکھیں [منتقلی کی رہنمائی](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) اگر آپ پہلے ہی اسے استعمال کر رہے ہیں۔ اوپر دیے گئے مقامی طریقوں کے لیے کلاؤڈ سبسکرپشن کی ضرورت نہیں ہے۔

## خلاصہ

صنعت میں اکثر آبجیکٹ ڈیٹیکشن کی ضرورت پیش آتی ہے۔ یہ سمجھنا کہ یہ کیسے کام کرتا ہے، آپ کو اپنے ڈیٹا کے لیے ماڈلز کا جائزہ لینے اور انہیں تربیت دینے میں مدد دیتا ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->