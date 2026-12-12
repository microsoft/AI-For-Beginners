# ការរកឃើញក្បាលមនុស្សដោយប្រើសំណុំទិន្នន័យ Hollywood Heads

កិច្ចការមន្ទីរពិសោធន៍ពី [កម្មវិធីសិក្សា AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## កិច្ចការ

ការរាប់ចំនួនមនុស្សនៅក្នុងវីដេអូផ្សាយបន្តផ្ទាល់ពីកាមេរ៉ាឃ្លាំមើល គឺជាកិច្ចការសំខាន់មួយដែលអាចឱ្យយើងប៉ាន់ស្មានចំនួនអ្នកចូលហាង ម៉ោងដែលភោជនីយដ្ឋានមានមនុស្សមមាញឹក ជាដើម។ ដើម្បីដោះស្រាយកិច្ចការនេះ យើងត្រូវអាចរកឃើញក្បាលមនុស្សពីមុំផ្សេងៗ។ ដើម្បីបង្វឹកម៉ូដែលរកឃើញវត្ថុឱ្យរកឃើញក្បាលមនុស្ស យើងអាចប្រើ [សំណុំទិន្នន័យ Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## សំណុំទិន្នន័យ

[សំណុំទិន្នន័យ Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) មានក្បាលមនុស្សចំនួន 369,846 ដែលបានដាក់ស្លាកក្នុងស៊ុមភាពយន្តចំនួន 224,740 ពីភាពយន្តហូលីវូដ។ វាត្រូវបានផ្តល់ជាទម្រង់ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ដែលរូបភាពនីមួយៗមានឯកសារពិពណ៌នា XML មួយផងដែរ ដែលមានទម្រង់ដូចនេះ៖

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

ក្នុងសំណុំទិន្នន័យនេះ មានថ្នាក់វត្ថុតែមួយប៉ុណ្ណោះ `head`, ហើយសម្រាប់ក្បាលនីមួយៗ អ្នកនឹងទទួលបានកូអរដោនេនៃប្រអប់ព្រំដែន។ អ្នកអាចញែក XML ដោយប្រើបណ្ណាល័យ Python ឬប្រើ [បណ្ណាល័យនេះ](https://pypi.org/project/pascal-voc/) ដើម្បីធ្វើការដោយផ្ទាល់ជាមួយទម្រង់ PASCAL VOC។

## ការបង្វឹកម៉ូដែលរកឃើញវត្ថុ 

អ្នកអាចបង្វឹកម៉ូដែលរកឃើញវត្ថុតាមវិធីណាមួយខាងក្រោម៖

* ប្រើ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) និង Python API របស់វា ដើម្បីបង្វឹកម៉ូដែលក្នុងពពកតាមរយៈកម្មវិធី។ Custom Vision មិនអាចប្រើរូបភាពលើសពីពីរបីរយសន្លឹកសម្រាប់បង្វឹកម៉ូដែលបានទេ ដូច្នេះអ្នកប្រហែលជាត្រូវកំណត់ចំនួនទិន្នន័យក្នុងសំណុំទិន្នន័យ។
* ប្រើឧទាហរណ៍ពី [ការបង្រៀន Keras](https://keras.io/examples/vision/retinanet/) ដើម្បីបង្វឹកម៉ូដែល RetinaNet។
* ប្រើ [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) ម៉ូឌុលដែលមានស្រាប់ក្នុង torchvision។
* ការកែសម្រួលបន្តលើម៉ូដែលរកឃើញវត្ថុដែលបានបង្វឹកជាមុនពី torchvision ដូចដែលបានពិពណ៌នាក្នុង [ការបង្រៀនកែសម្រួលបន្តសម្រាប់ការរកឃើញវត្ថុក្នុង TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). នេះជាវិធីលឿនបំផុតដើម្បីទទួលបានលទ្ធផលល្អជាមួយសំណុំរងតូចមួយនៃសំណុំទិន្នន័យ។ សៀវភៅកត់ត្រា [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) បង្ហាញពីរបៀបផ្ទុក និងដំណើរការម៉ូដែលរកឃើញវត្ថុបែបនេះ។

## ចំណុចសំខាន់

ការរកឃើញវត្ថុគឺជាកិច្ចការមួយដែលត្រូវការជាញឹកញាប់ក្នុងវិស័យឧស្សាហកម្ម។ ទោះបីជាមានសេវាកម្មមួយចំនួនដែលអាចប្រើសម្រាប់អនុវត្តការរកឃើញវត្ថុ (ដូចជា [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))ក៏ដោយ ការយល់ដឹងពីរបៀបដែលការរកឃើញវត្ថុដំណើរការ និងសមត្ថភាពបង្វឹកម៉ូដែលដោយខ្លួនឯង គឺមានសារៈសំខាន់។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->