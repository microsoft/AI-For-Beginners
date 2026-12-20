# Hollywood Heads Dataset ഉപയോഗിച്ചുള്ള തല കണ്ടെത്തൽ

ഇതിൽ നിന്നുള്ള ലാബ് അസൈൻമെന്റ് [AI for Beginners പാഠ്യപദ്ധതി](https://github.com/microsoft/ai-for-beginners).

## ചുമതല

വീഡിയോ നിരീക്ഷണ ക്യാമറയുടെ സ്ട്രീമിൽ ആളുകളുടെ എണ്ണം കണക്കാക്കുന്നത്, കടകളിലെ സന്ദർശകരുടെ എണ്ണം, റെസ്റ്റോറന്റിലെ തിരക്കേറിയ സമയങ്ങൾ തുടങ്ങിയവ കണക്കാക്കാൻ സഹായിക്കുന്ന ഒരു പ്രധാന ചുമതലയാണ്. ഇത് പരിഹരിക്കാൻ, വ്യത്യസ്ത കോണുകളിൽ നിന്നുള്ള മനുഷ്യത്തലകൾ കണ്ടെത്താൻ നമുക്ക് കഴിയണം. മനുഷ്യത്തലകൾ കണ്ടെത്തുന്നതിനുള്ള ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ മോഡൽ പരിശീലിപ്പിക്കാൻ, നമുക്ക് ഉപയോഗിക്കാവുന്നത് [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ഡാറ്റാസെറ്റ്

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) Hollywood സിനിമകളിൽ നിന്നുള്ള 224,740 സിനിമാ ഫ്രെയിമുകളിലായി അടയാളപ്പെടുത്തിയ 369,846 മനുഷ്യത്തലകൾ ഇതിൽ അടങ്ങിയിരിക്കുന്നു. ഇത് [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ഫോർമാറ്റിലാണ് നൽകിയിരിക്കുന്നത്. ഓരോ ചിത്രത്തിനും ഇങ്ങനെ കാണപ്പെടുന്ന ഒരു XML വിവരണ ഫയലും ഉണ്ട്:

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

ഈ ഡാറ്റാസെറ്റിൽ ഒബ്ജക്റ്റുകളുടെ ഒരേയൊരു ക്ലാസ് മാത്രമേയുള്ളൂ `head`, ഓരോ തലയുടെയും ബൗണ്ടിങ് ബോക്സിന്റെ കോർഡിനേറ്റുകൾ ലഭിക്കും. Python ലൈബ്രറികൾ ഉപയോഗിച്ച് XML പാഴ്സ് ചെയ്യാം, അല്ലെങ്കിൽ [ഈ ലൈബ്രറി](https://pypi.org/project/pascal-voc/) PASCAL VOC ഫോർമാറ്റ് നേരിട്ട് കൈകാര്യം ചെയ്യാൻ ഉപയോഗിക്കാം.

## ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ പരിശീലിപ്പിക്കൽ 

താഴെപ്പറയുന്ന മാർഗങ്ങളിൽ ഒന്ന് ഉപയോഗിച്ച് നിങ്ങൾക്ക് ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ മോഡൽ പരിശീലിപ്പിക്കാം:

* ഉദാഹരണം ഉപയോഗിച്ച് [Keras ട്യൂട്ടോറിയലിൽ നിന്ന്](https://keras.io/examples/vision/retinanet/) RetinaNet മോഡൽ പരിശീലിപ്പിക്കുക.
* ഉപയോഗിച്ച് [torchvision RetinaNet മോഡൽ](https://pytorch.org/vision/stable/models/retinanet.html).
* torchvision-ൽ നിന്നുള്ള മുൻകൂട്ടി പരിശീലിപ്പിച്ച ഡിറ്റക്ടർ ഫൈൻ-ട്യൂൺ ചെയ്യുക; ഇത് വിവരിച്ചിരിക്കുന്നത് [TorchVision Object Detection ഫൈൻ-ട്യൂണിങ് ട്യൂട്ടോറിയലിൽ](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) നോട്ട്ബുക്ക് മുൻകൂട്ടി പരിശീലിപ്പിച്ച ഡിറ്റക്ടർ എങ്ങനെ ലോഡ് ചെയ്ത് പ്രവർത്തിപ്പിക്കാമെന്ന് കാണിക്കുന്നു.

Azure Custom Vision മറ്റൊരു ക്ലൗഡ് ഓപ്ഷനായിരുന്നു, എന്നാൽ 2028 സെപ്റ്റംബർ 25-ന് Microsoft അത് പിൻവലിക്കും. ഇതിനകം ഇത് ഉപയോഗിക്കുന്നുണ്ടെങ്കിൽ കാണുക [മൈഗ്രേഷൻ മാർഗനിർദേശം](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) . മുകളിൽ പറഞ്ഞ പ്രാദേശിക മാർഗങ്ങൾക്ക് ക്ലൗഡ് സബ്‌സ്‌ക്രിപ്ഷൻ ആവശ്യമില്ല.

## പ്രധാന ആശയം

വ്യവസായ മേഖലയിൽ ഒബ്ജക്റ്റ് ഡിറ്റക്ഷൻ പതിവായി ആവശ്യമാണ്. ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നുവെന്ന് മനസ്സിലാക്കുന്നത്, നിങ്ങളുടെ സ്വന്തം ഡാറ്റയ്ക്കായി മോഡലുകൾ വിലയിരുത്താനും പരിശീലിപ്പിക്കാനും സഹായിക്കും.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->