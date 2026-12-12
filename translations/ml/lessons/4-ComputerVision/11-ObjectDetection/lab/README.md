# Hollywood Heads Dataset ഉപയോഗിച്ചുള്ള തല കണ്ടെത്തൽ

ഇതിൽ നിന്നുള്ള ലാബ് അസൈൻമെന്റ് [AI for Beginners പാഠ്യപദ്ധതി](https://github.com/microsoft/ai-for-beginners).

## ചുമതല

വീഡിയോ നിരീക്ഷണ ക്യാമറയുടെ സ്ട്രീമിൽ ആളുകളുടെ എണ്ണം കണക്കാക്കുന്നത്, കടകളിലെ സന്ദർശകരുടെ എണ്ണം, റെസ്റ്റോറന്റിലെ തിരക്കേറിയ സമയം തുടങ്ങിയവ കണക്കാക്കാൻ സഹായിക്കുന്ന ഒരു പ്രധാന ചുമതലയാണ്. ഈ ചുമതല പരിഹരിക്കാൻ, വ്യത്യസ്ത കോണുകളിൽ നിന്നുള്ള മനുഷ്യരുടെ തലകൾ കണ്ടെത്താൻ നമുക്ക് കഴിയണം. മനുഷ്യരുടെ തലകൾ കണ്ടെത്താൻ ഒരു ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ മോഡലിനെ പരിശീലിപ്പിക്കുന്നതിന്, നമുക്ക് ഉപയോഗിക്കാവുന്നത് [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ഡാറ്റാസെറ്റ്

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ഹോളിവുഡ് സിനിമകളിലെ 224,740 ഫ്രെയിമുകളിലായി അടയാളപ്പെടുത്തിയ 369,846 മനുഷ്യത്തലകൾ ഉൾക്കൊള്ളുന്നു. ഇത് [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ഫോർമാറ്റിലാണ് നൽകിയിരിക്കുന്നത്; ഓരോ ചിത്രത്തിനും ഇതുപോലുള്ള ഒരു XML വിവരണ ഫയലും ഉണ്ടായിരിക്കും:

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

ഈ ഡാറ്റാസെറ്റിൽ ഒബ്ജക്റ്റുകൾക്ക് ഒരേയൊരു ക്ലാസ് മാത്രമേയുള്ളൂ `head`, ഓരോ തലയുടെയും ബൗണ്ടിംഗ് ബോക്സിന്റെ കോർഡിനേറ്റുകൾ ലഭിക്കും. Python ലൈബ്രറികൾ ഉപയോഗിച്ച് XML പാഴ്സ് ചെയ്യാം, അല്ലെങ്കിൽ [ഈ ലൈബ്രറി](https://pypi.org/project/pascal-voc/) ഉപയോഗിച്ച് PASCAL VOC ഫോർമാറ്റിൽ നേരിട്ട് പ്രവർത്തിക്കാം.

## ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ പരിശീലിപ്പിക്കൽ 

താഴെ പറയുന്ന വഴികളിലൊന്ന് ഉപയോഗിച്ച് ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ മോഡലിനെ പരിശീലിപ്പിക്കാം:

* ഉപയോഗിച്ച് [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ഉം അതിന്റെ Python API-യും ഉപയോഗിച്ച് ക്ലൗഡിൽ മോഡലിനെ പ്രോഗ്രാമാറ്റിക്കായി പരിശീലിപ്പിക്കാം. മോഡലിനെ പരിശീലിപ്പിക്കാൻ Custom Vision-ന് ഏതാനും നൂറ് ചിത്രങ്ങളിൽ കൂടുതൽ ഉപയോഗിക്കാനാവില്ല; അതിനാൽ ഡാറ്റാസെറ്റിന്റെ വലുപ്പം പരിമിതപ്പെടുത്തേണ്ടിവന്നേക്കാം.
* ഇതിലെ ഉദാഹരണം ഉപയോഗിച്ച് [Keras ട്യൂട്ടോറിയൽ](https://keras.io/examples/vision/retinanet/) RetinaNet മോഡലിനെ പരിശീലിപ്പിക്കാൻ.
* ഉപയോഗിച്ച് [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision-ലെ അന്തർനിർമ്മിത മൊഡ്യൂൾ.
* വിവരിച്ചിരിക്കുന്നതുപോലെ, torchvision-ൽ നിന്നുള്ള മുൻകൂട്ടി പരിശീലിപ്പിച്ച ഡിറ്റക്ടറിനെ ഫൈൻ-ട്യൂൺ ചെയ്യുക [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). ഡാറ്റാസെറ്റിന്റെ ചെറിയൊരു ഉപവിഭാഗത്തിൽ നല്ല ഫലം നേടാനുള്ള ഏറ്റവും വേഗമേറിയ മാർഗമാണിത്; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) എന്ന നോട്ട്ബുക്ക് അത്തരമൊരു ഡിറ്റക്ടറിനെ എങ്ങനെ ലോഡ് ചെയ്ത് പ്രവർത്തിപ്പിക്കാമെന്ന് കാണിക്കുന്നു.

## പ്രധാന കാര്യം

വ്യവസായത്തിൽ പതിവായി ആവശ്യമായ ഒരു ചുമതലയാണ് ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ. ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ നടത്താൻ ഉപയോഗിക്കാവുന്ന ചില സേവനങ്ങൾ ഉണ്ടെങ്കിലും (ഉദാഹരണത്തിന് [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ എങ്ങനെ പ്രവർത്തിക്കുന്നുവെന്ന് മനസ്സിലാക്കുകയും സ്വന്തം മോഡലുകൾ പരിശീലിപ്പിക്കാൻ കഴിയുകയും ചെയ്യുന്നത് പ്രധാനമാണ്.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->