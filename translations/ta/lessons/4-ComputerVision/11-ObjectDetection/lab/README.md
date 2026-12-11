# ஹாலிவுட் ஹெட்ஸ் தரவுத்தொகுப்பைப் பயன்படுத்தித் தலைகளைக் கண்டறிதல்

ஆய்வகப் பணி: [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## பணி

கண்காணிப்புக் கேமரா வீடியோவில் உள்ளவர்களின் எண்ணிக்கையைக் கணக்கிடுவது, கடைகளுக்கு வரும் பார்வையாளர்களின் எண்ணிக்கை, உணவகத்தின் நெரிசல் நேரங்கள் போன்றவற்றை மதிப்பிட உதவும் ஒரு முக்கியமான பணியாகும். இந்தப் பணியைத் தீர்க்க, வெவ்வேறு கோணங்களில் இருந்து மனிதத் தலைகளைக் கண்டறிய முடியும் வேண்டும். மனிதத் தலைகளைக் கண்டறியும் பொருள் கண்டறிதல் மாதிரியைப் பயிற்றுவிக்க, நாம் பயன்படுத்தக்கூடியது [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## தரவுத்தொகுப்பு

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ஹாலிவுட் திரைப்படங்களின் 224,740 காட்சிகளில் அடையாளமிடப்பட்ட 369,846 மனிதத் தலைகளைக் கொண்டுள்ளது. இது [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) வடிவத்தில் வழங்கப்பட்டுள்ளது; ஒவ்வொரு படத்திற்கும் இவ்வாறு தோற்றமளிக்கும் ஓர் XML விளக்கக் கோப்பும் உள்ளது:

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

இந்தத் தரவுத்தொகுப்பில், பொருட்களுக்கு ஒரே ஒரு வகை மட்டுமே உள்ளது `head`, மேலும் ஒவ்வொரு தலைக்கும், எல்லைப் பெட்டியின் ஆயத்தொலைவுகள் கிடைக்கும். Python நூலகங்களைப் பயன்படுத்தி XML-ஐப் பாகுபடுத்தலாம், அல்லது [இந்த நூலகத்தைப் பயன்படுத்தி](https://pypi.org/project/pascal-voc/) PASCAL VOC வடிவத்தை நேரடியாகக் கையாளலாம்.

## பொருள் கண்டறிதல் பயிற்சி 

பின்வரும் வழிகளில் ஒன்றைப் பயன்படுத்தி பொருள் கண்டறிதல் மாதிரியைப் பயிற்றுவிக்கலாம்:

* பயன்படுத்தி [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) மற்றும் அதன் Python API-ஐப் பயன்படுத்தி மேகக்கணியில் மாதிரியை நிரல்முறையில் பயிற்றுவித்தல். Custom Vision மூலம் மாதிரியைப் பயிற்றுவிக்க சில நூறு படங்களுக்கு மேல் பயன்படுத்த முடியாது; எனவே தரவுத்தொகுப்பைக் குறைக்க வேண்டியிருக்கலாம்.
* இதிலுள்ள எடுத்துக்காட்டைப் பயன்படுத்தி [Keras பயிற்சிப் பாடம்](https://keras.io/examples/vision/retinanet/) RetinaNet மாதிரியைப் பயிற்றுவித்தல்.
* பயன்படுத்தி [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision-இல் உள்ளமைக்கப்பட்ட தொகுதி.
* Torchvision-இலிருந்து முன்பே பயிற்றுவிக்கப்பட்ட கண்டறிப்பானை நுணுக்கமாகச் சரிசெய்தல்; இது [TorchVision Object Detection Finetuning பயிற்சிப் பாடத்தில்](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)விளக்கப்பட்டுள்ளது. தரவுத்தொகுப்பின் சிறிய துணைத்தொகுப்பில் நல்ல முடிவைப் பெற இதுவே மிக விரைவான வழி; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) குறிப்பேடு, அத்தகைய கண்டறிப்பானை எவ்வாறு ஏற்றி இயக்குவது என்பதைக் காட்டுகிறது.

## முக்கியக் கருத்து

தொழில்துறையில் அடிக்கடி தேவைப்படும் பணியாகப் பொருள் கண்டறிதல் உள்ளது. பொருள் கண்டறிதலைச் செய்யப் பயன்படுத்தக்கூடிய சில சேவைகள் இருந்தாலும் (எடுத்துக்காட்டாக [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), பொருள் கண்டறிதல் எவ்வாறு செயல்படுகிறது என்பதைப் புரிந்துகொள்வதும், உங்கள் சொந்த மாதிரிகளைப் பயிற்றுவிக்க முடிவதும் முக்கியம்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->