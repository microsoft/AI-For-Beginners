# Hollywood Heads Dataset-ஐப் பயன்படுத்தி தலைகளைக் கண்டறிதல்

இதிலிருந்து ஆய்வகப் பணி [ஆரம்பநிலையாளர்களுக்கான AI பாடத்திட்டம்](https://github.com/microsoft/ai-for-beginners).

## பணி

கண்காணிப்புக் கேமரா வீடியோப் பதிவில் உள்ள நபர்களின் எண்ணிக்கையைக் கணக்கிடுவது, கடைகளுக்கு வரும் பார்வையாளர்களின் எண்ணிக்கை, உணவகங்களில் அதிகப் பரபரப்பான நேரங்கள் போன்றவற்றை மதிப்பிட உதவும் முக்கியமான பணியாகும். இந்தப் பணியைச் செய்ய, வெவ்வேறு கோணங்களில் இருந்து மனிதத் தலைகளைக் கண்டறிய நம்மால் இயல வேண்டும். மனிதத் தலைகளைக் கண்டறிய பொருள் கண்டறிதல் மாதிரியைப் பயிற்றுவிக்க, நாம் பயன்படுத்தக்கூடியது [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## தரவுத்தொகுப்பு

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) Hollywood திரைப்படங்களின் 224,740 காட்சிப் படங்களில் அடையாளமிடப்பட்ட 369,846 மனிதத் தலைகளைக் கொண்டுள்ளது. இது [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) வடிவத்தில் வழங்கப்படுகிறது; ஒவ்வொரு படத்திற்கும் இவ்வாறு தோற்றமளிக்கும் XML விளக்கக் கோப்பும் உள்ளது:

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

இந்தத் தரவுத்தொகுப்பில் பொருட்களின் ஒரே ஒரு வகுப்பு மட்டுமே உள்ளது `head`, மேலும் ஒவ்வொரு தலைக்கும், எல்லைப் பெட்டியின் ஆயத்தொலைவுகளைப் பெறலாம். Python நூலகங்களைப் பயன்படுத்தி XML-ஐப் பாகுபடுத்தலாம் அல்லது [இந்த நூலகத்தை](https://pypi.org/project/pascal-voc/) PASCAL VOC வடிவத்தை நேரடியாகக் கையாளப் பயன்படுத்தலாம்.

## பொருள் கண்டறிதல் பயிற்சி 

பின்வரும் வழிகளில் ஒன்றைப் பயன்படுத்தி பொருள் கண்டறிதல் மாதிரியைப் பயிற்றுவிக்கலாம்:

* இதிலுள்ள எடுத்துக்காட்டைப் பயன்படுத்தி [Keras பயிற்றுவிப்பு](https://keras.io/examples/vision/retinanet/) RetinaNet மாதிரியைப் பயிற்றுவிக்கவும்.
* பின்வருவதைப் பயன்படுத்தி [torchvision RetinaNet மாதிரி](https://pytorch.org/vision/stable/models/retinanet.html).
* இதில் விவரிக்கப்பட்டுள்ளபடி, torchvision-இலிருந்து முன்பயிற்சி பெற்ற கண்டறிப்பானை நுணுக்கமாகச் சரிசெய்யவும் [TorchVision பொருள் கண்டறிதல் நுணுக்கப் பயிற்சி பயிற்றுவிப்பு](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) முன்பயிற்சி பெற்ற கண்டறிப்பானை எவ்வாறு ஏற்றி இயக்குவது என்பதை நோட்புக் காட்டுகிறது.

Azure Custom Vision மற்றொரு மேகக்கணிச் சேவைத் தேர்வாக இருந்தது; ஆனால் Microsoft அதை 2028 செப்டம்பர் 25 அன்று நிறுத்தவுள்ளது. ஏற்கெனவே அதைப் பயன்படுத்தினால், [இடம்பெயர்வு வழிகாட்டியைப்](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) பார்க்கவும். மேலே கூறப்பட்ட உள்ளக அணுகுமுறைகளுக்கு மேகக்கணிச் சந்தா தேவையில்லை.

## முக்கியக் கருத்து

தொழில்துறையில் பொருள் கண்டறிதல் அடிக்கடி தேவைப்படுகிறது. அது எவ்வாறு செயல்படுகிறது என்பதைப் புரிந்துகொள்வது, உங்கள் சொந்தத் தரவுக்கான மாதிரிகளை மதிப்பீடு செய்து பயிற்றுவிக்க உதவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->