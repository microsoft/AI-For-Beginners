# NER

کی لیب اسائنمنٹ، از [ابتدائی افراد کے لیے AI نصاب](https://github.com/microsoft/ai-for-beginners).

## کام

اس لیب میں، آپ کو طبی اصطلاحات کے لیے نامی ہستیوں کی شناخت (NER) کا ماڈل تربیت دینا ہے۔

## ڈیٹا سیٹ

NER ماڈل کو تربیت دینے کے لیے، ہمیں طبی ہستیوں پر مناسب لیبل لگا ہوا ڈیٹا سیٹ درکار ہے۔ [BC5CDR ڈیٹا سیٹ](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) میں 1500 سے زیادہ تحقیقی مقالوں سے لیبل شدہ بیماریوں اور کیمیائی ہستیوں کا ڈیٹا موجود ہے۔ آپ ان کی ویب سائٹ پر رجسٹریشن کے بعد ڈیٹا سیٹ ڈاؤن لوڈ کر سکتے ہیں۔

BC5CDR ڈیٹا سیٹ کچھ اس طرح دکھائی دیتا ہے:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

اس ڈیٹا سیٹ میں، پہلی دو سطروں میں مقالے کا عنوان اور خلاصہ ہے، اور اس کے بعد انفرادی ہستیاں ہیں، جن کے آغاز اور اختتام کے مقامات عنوان اور خلاصے کے مجموعی حصے کے اندر دیے گئے ہیں۔ ہستی کی قسم کے علاوہ، آپ کو کسی طبی اونٹولوجی میں اس ہستی کی اونٹولوجی ID بھی ملتی ہے۔

آپ کو اسے BIO انکوڈنگ میں تبدیل کرنے کے لیے کچھ Python کوڈ لکھنا ہوگا۔

## نیٹ ورک

NER کی پہلی کوشش LSTM نیٹ ورک استعمال کرکے کی جا سکتی ہے، جیسا کہ آپ نے سبق کے دوران ہماری مثال میں دیکھا تھا۔ تاہم، NLP کے کاموں میں، [ٹرانسفارمر آرکیٹیکچر](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))، اور خاص طور پر [BERT زبان کے ماڈلز](https://en.wikipedia.org/wiki/BERT_(language_model)) کہیں بہتر نتائج دیتے ہیں۔ پہلے سے تربیت یافتہ BERT ماڈلز زبان کی عمومی ساخت کو سمجھتے ہیں، اور نسبتاً چھوٹے ڈیٹا سیٹس اور کم کمپیوٹیشنل اخراجات کے ساتھ مخصوص کاموں کے لیے ان کی مزید تربیت کی جا سکتی ہے۔

چونکہ ہم طبی شعبے میں NER لاگو کرنے کا ارادہ رکھتے ہیں، اس لیے طبی متون پر تربیت یافتہ BERT ماڈل استعمال کرنا مناسب ہے۔ Microsoft Research نے پہلے سے تربیت یافتہ ایک ماڈل جاری کیا ہے جسے [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (کہا جاتا تھا *PubMedBERT*; ملاحظہ کریں [اشاعت](https://arxiv.org/abs/2007.15779))۔ اسے شروع سے [PubMed](https://pubmed.ncbi.nlm.nih.gov/) ریپوزٹری کے خلاصوں پر پہلے سے تربیت دی گئی تھی۔

یہ *عملاً رائج* ٹرانسفارمر ماڈلز کی تربیت کا معیار ہے، یعنی [Hugging Face Transformers](https://huggingface.co/) لائبریری۔ اس میں کمیونٹی کے زیرِ انتظام پہلے سے تربیت یافتہ ماڈلز کی ریپوزٹری بھی شامل ہے، جن میں BiomedBERT بھی ہے۔ اس ماڈل کو لوڈ اور استعمال کرنے کے لیے، ہمیں کوڈ کی صرف چند سطروں کی ضرورت ہے:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

اس سے ہمیں `model` خود ماڈل ملتا ہے، جو `classes` کلاسوں کی تعداد کے ساتھ ٹوکن کی درجہ بندی کے کام کے لیے بنایا گیا ہے، نیز `tokenizer` ایک ایسا آبجیکٹ ملتا ہے جو ان پٹ متن کو ٹوکنز میں تقسیم کر سکتا ہے۔ آپ کو BiomedBERT کی ٹوکنائزیشن کو مدنظر رکھتے ہوئے ڈیٹا سیٹ کو BIO فارمیٹ میں تبدیل کرنا ہوگا۔ آپ [Python کوڈ کے اس حصے](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) کو بطور رہنمائی استعمال کر سکتے ہیں۔

## نتیجہ

یہ کام اس حقیقی کام سے بہت قریب ہے جو آپ کو بڑی مقدار میں قدرتی زبان کے متون کے بارے میں مزید بصیرت حاصل کرنے کے لیے درکار ہو سکتا ہے۔ ہمارے معاملے میں، ہم اپنے تربیت یافتہ ماڈل کو [COVID سے متعلق مقالوں کے ڈیٹا سیٹ](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) پر لاگو کر سکتے ہیں اور دیکھ سکتے ہیں کہ ہمیں کون سی بصیرتیں حاصل ہو سکتی ہیں۔ [یہ بلاگ پوسٹ](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) اور [یہ مقالہ](https://www.mdpi.com/2504-2289/6/1/4) NER کا استعمال کرتے ہوئے مقالوں کے اس ذخیرے پر کی جا سکنے والی تحقیق بیان کرتے ہیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->