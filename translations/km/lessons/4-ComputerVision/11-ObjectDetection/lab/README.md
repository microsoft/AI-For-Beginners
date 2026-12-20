# ការរកឃើញក្បាលមនុស្សដោយប្រើសំណុំទិន្នន័យ Hollywood Heads

កិច្ចការមន្ទីរពិសោធន៍ពី [កម្មវិធីសិក្សា AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## កិច្ចការ

ការរាប់ចំនួនមនុស្សនៅក្នុងវីដេអូពីស្ទ្រីមកាមេរ៉ាឃ្លាំមើល គឺជាកិច្ចការសំខាន់មួយដែលអាចជួយឱ្យយើងប៉ាន់ស្មានចំនួនអ្នកមកហាង ម៉ោងដែលភោជនីយដ្ឋានមានមនុស្សមមាញឹក ជាដើម។ ដើម្បីដោះស្រាយកិច្ចការនេះ យើងត្រូវអាចរកឃើញក្បាលមនុស្សពីមុំផ្សេងៗគ្នា។ ដើម្បីបង្ហាត់ម៉ូដែលរកឃើញវត្ថុឱ្យរកឃើញក្បាលមនុស្ស យើងអាចប្រើ [សំណុំទិន្នន័យ Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## សំណុំទិន្នន័យ

[សំណុំទិន្នន័យ Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) មានក្បាលមនុស្សចំនួន 369,846 ដែលបានដាក់ស្លាកក្នុងស៊ុមភាពយន្តចំនួន 224,740 ពីភាពយន្តហូលីវូដ។ វាត្រូវបានផ្តល់ជូនក្នុងទម្រង់ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ដែលរូបភាពនីមួយៗមានឯកសារពិពណ៌នា XML មួយដូចខាងក្រោម៖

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

ក្នុងសំណុំទិន្នន័យនេះ មានថ្នាក់វត្ថុតែមួយគត់គឺ `head`ហើយសម្រាប់ក្បាលនីមួយៗ អ្នកនឹងទទួលបានកូអរដោនេនៃប្រអប់កំណត់ទីតាំង។ អ្នកអាចញែក XML ដោយប្រើបណ្ណាល័យ Python ឬប្រើ [បណ្ណាល័យនេះ](https://pypi.org/project/pascal-voc/) ដើម្បីដំណើរការទម្រង់ PASCAL VOC ដោយផ្ទាល់។

## ការបង្ហាត់ការរកឃើញវត្ថុ 

អ្នកអាចបង្ហាត់ម៉ូដែលរកឃើញវត្ថុតាមវិធីមួយក្នុងចំណោមវិធីខាងក្រោម៖

* ប្រើឧទាហរណ៍ពី [មេរៀន Keras](https://keras.io/examples/vision/retinanet/) ដើម្បីបង្ហាត់ម៉ូដែល RetinaNet។
* ប្រើម៉ូដែល [RetinaNet របស់ torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* កែសម្រួលម៉ូដែលរកឃើញដែលបានបង្ហាត់ជាមុនពី torchvision ដូចដែលបានពិពណ៌នាក្នុង [មេរៀនបង្រៀនការកែសម្រួលម៉ូដែលរកឃើញវត្ថុរបស់ TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)។ ឯកសារ [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) នេះបង្ហាញពីរបៀបផ្ទុក និងដំណើរការម៉ូដែលរកឃើញដែលបានបង្ហាត់ជាមុន។

Azure Custom Vision ក៏ជាជម្រើសលើ cloud មួយដែរ ប៉ុន្តែ Microsoft នឹងបញ្ឈប់សេវានេះនៅថ្ងៃទី 25 ខែកញ្ញា ឆ្នាំ 2028។ សូមមើល [ការណែនាំអំពីការផ្លាស់ប្តូរ](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ប្រសិនបើអ្នកកំពុងប្រើវារួចហើយ។ វិធីសាស្ត្រដែលដំណើរការក្នុងម៉ាស៊ីនមូលដ្ឋានខាងលើ មិនតម្រូវឱ្យមានការជាវសេវា cloud ទេ។

## ចំណុចសំខាន់

ការរកឃើញវត្ថុត្រូវបានប្រើប្រាស់ជាញឹកញាប់ក្នុងឧស្សាហកម្ម។ ការយល់ដឹងអំពីរបៀបដែលវាដំណើរការ ជួយឱ្យអ្នកវាយតម្លៃ និងបង្ហាត់ម៉ូដែលសម្រាប់ទិន្នន័យផ្ទាល់ខ្លួនរបស់អ្នក។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->