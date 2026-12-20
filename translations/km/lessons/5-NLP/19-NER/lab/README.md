# NER

លំហាត់មន្ទីរពិសោធន៍ពី [កម្មវិធីសិក្សា AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## កិច្ចការ

ក្នុងមន្ទីរពិសោធន៍នេះ អ្នកត្រូវបណ្តុះបណ្តាលម៉ូដែលសម្គាល់អង្គភាពមានឈ្មោះសម្រាប់ពាក្យវេជ្ជសាស្ត្រ។

## សំណុំទិន្នន័យ

ដើម្បីបណ្តុះបណ្តាលម៉ូដែល NER យើងត្រូវការសំណុំទិន្នន័យដែលមានស្លាកអង្គភាពវេជ្ជសាស្ត្រយ៉ាងត្រឹមត្រូវ។ [សំណុំទិន្នន័យ BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) មានទិន្នន័យស្លាកជំងឺ និងសារធាតុគីមីពីឯកសារស្រាវជ្រាវជាង 1500។ អ្នកអាចទាញយកសំណុំទិន្នន័យនេះ បន្ទាប់ពីចុះឈ្មោះនៅគេហទំព័ររបស់ពួកគេ។

សំណុំទិន្នន័យ BC5CDR មានរូបរាងដូចនេះ៖

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

នៅក្នុងសំណុំទិន្នន័យនេះ បន្ទាត់ពីរដំបូងមានចំណងជើង និងអរូបីនៃឯកសារស្រាវជ្រាវ ហើយបន្ទាប់មកមានអង្គភាពនីមួយៗ ដោយមានទីតាំងចាប់ផ្តើម និងបញ្ចប់នៅក្នុងប្លុកចំណងជើង+អរូបី។ បន្ថែមពីលើប្រភេទអង្គភាព អ្នកក៏ទទួលបានលេខសម្គាល់ ontology របស់អង្គភាពនេះនៅក្នុង ontology វេជ្ជសាស្ត្រមួយផងដែរ។

អ្នកនឹងត្រូវសរសេរកូដ Python មួយចំនួន ដើម្បីបម្លែងវាទៅជាការអ៊ិនកូដ BIO។

## បណ្តាញ

ការសាកល្បងដំបូងក្នុងការសម្គាល់អង្គភាពមានឈ្មោះអាចធ្វើបានដោយប្រើបណ្តាញ LSTM ដូចក្នុងឧទាហរណ៍របស់យើងដែលអ្នកបានឃើញក្នុងមេរៀន។ ទោះជាយ៉ាងណា ក្នុងកិច្ចការ NLP, [ស្ថាបត្យកម្ម transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))ហើយជាពិសេស [ម៉ូដែលភាសា BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) ផ្តល់លទ្ធផលប្រសើរជាងច្រើន។ ម៉ូដែល BERT ដែលបានបណ្តុះបណ្តាលជាមុនយល់ពីរចនាសម្ព័ន្ធទូទៅនៃភាសា ហើយអាចកែសម្រួលបន្ថែមសម្រាប់កិច្ចការជាក់លាក់ ដោយប្រើសំណុំទិន្នន័យតូចៗ និងចំណាយធនធានគណនាតិច។

ដោយសារយើងមានគម្រោងអនុវត្ត NER លើវិស័យវេជ្ជសាស្ត្រ ការប្រើម៉ូដែល BERT ដែលបានបណ្តុះបណ្តាលលើអត្ថបទវេជ្ជសាស្ត្រគឺសមហេតុផល។ Microsoft Research បានបញ្ចេញម៉ូដែលដែលបានបណ្តុះបណ្តាលជាមុនមួយឈ្មោះថា [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ពីមុនវាមានឈ្មោះថា *PubMedBERT*; សូមមើល [អត្ថបទបោះពុម្ពផ្សាយ](https://arxiv.org/abs/2007.15779)). វាត្រូវបានបណ្តុះបណ្តាលជាមុនពីដំបូងលើអត្ថបទសង្ខេបពីឃ្លាំង [PubMed](https://pubmed.ncbi.nlm.nih.gov/) ។

ស្តង់ដារ *ជាក់ស្តែង* សម្រាប់ការបណ្តុះបណ្តាលម៉ូដែល transformer គឺ [បណ្ណាល័យ Hugging Face Transformers](https://huggingface.co/) ។ វាក៏មានឃ្លាំងនៃម៉ូដែលដែលបានបណ្តុះបណ្តាលជាមុន និងថែទាំដោយសហគមន៍ រួមទាំង BiomedBERT ផងដែរ។ ដើម្បីផ្ទុក និងប្រើម៉ូដែលនេះ យើងត្រូវការតែកូដពីរបីបន្ទាត់ប៉ុណ្ណោះ៖

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

នេះផ្តល់ឱ្យយើងនូវ `model` ផ្ទាល់ ដែលបង្កើតឡើងសម្រាប់កិច្ចការចាត់ថ្នាក់ថូខិន ដោយប្រើ `classes` ចំនួនថ្នាក់ ព្រមទាំង `tokenizer` វត្ថុដែលអាចបំបែកអត្ថបទបញ្ចូលទៅជាថូខិន។ អ្នកនឹងត្រូវបម្លែងសំណុំទិន្នន័យទៅជាទម្រង់ BIO ដោយគិតគូរពីការបំបែកជាថូខិនរបស់ BiomedBERT។ អ្នកអាចប្រើ [កូដ Python មួយនេះ](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ជាគំរូបំផុសគំនិត។

## ចំណុចសំខាន់

កិច្ចការនេះប្រហាក់ប្រហែលខ្លាំងនឹងកិច្ចការពិតដែលអ្នកទំនងជានឹងជួបប្រទះ ប្រសិនបើអ្នកចង់ស្វែងយល់បន្ថែមពីអត្ថបទភាសាធម្មជាតិដែលមានបរិមាណច្រើន។ ក្នុងករណីរបស់យើង យើងអាចអនុវត្តម៉ូដែលដែលបានបណ្តុះបណ្តាលរបស់យើងលើ [សំណុំទិន្នន័យនៃឯកសារស្រាវជ្រាវពាក់ព័ន្ធនឹង COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ហើយមើលថាតើយើងអាចទទួលបានការយល់ដឹងអ្វីខ្លះ។ [អត្ថបទប្លក់នេះ](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) និង [អត្ថបទស្រាវជ្រាវនេះ](https://www.mdpi.com/2504-2289/6/1/4) ពិពណ៌នាអំពីការស្រាវជ្រាវដែលអាចធ្វើបានលើសំណុំឯកសារស្រាវជ្រាវនេះ ដោយប្រើ NER។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->