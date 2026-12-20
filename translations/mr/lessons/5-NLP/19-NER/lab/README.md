# NER

प्रयोगशाळेचे असाइनमेंट — [नवशिक्यांसाठी AI अभ्यासक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

या प्रयोगशाळेत, तुम्हाला वैद्यकीय संज्ञांसाठी नामित घटक ओळखण्याचे (NER) मॉडेल प्रशिक्षित करायचे आहे.

## डेटासेट

NER मॉडेल प्रशिक्षित करण्यासाठी, वैद्यकीय घटक योग्यरीत्या लेबल केलेला डेटासेट आवश्यक आहे. [BC5CDR डेटासेट](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) मध्ये 1500 हून अधिक शोधपत्रांमधील रोग आणि रासायनिक घटक लेबल केलेले आहेत. त्यांच्या वेबसाइटवर नोंदणी केल्यानंतर तुम्ही डेटासेट डाउनलोड करू शकता.

BC5CDR डेटासेट असे दिसते:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

या डेटासेटमध्ये, पहिल्या दोन ओळींमध्ये शोधपत्राचे शीर्षक आणि सारांश आहेत; त्यानंतर शीर्षक+सारांश या मजकूरखंडातील सुरुवातीची आणि शेवटची स्थाने दिलेले स्वतंत्र घटक आहेत. घटकाच्या प्रकाराव्यतिरिक्त, काही वैद्यकीय ऑण्टोलॉजीमधील त्या घटकाचा ऑण्टोलॉजी ID देखील दिलेला आहे.

हे BIO एन्कोडिंगमध्ये रूपांतरित करण्यासाठी तुम्हाला काही Python कोड लिहावा लागेल.

## नेटवर्क

NERचा पहिला प्रयत्न LSTM नेटवर्क वापरून करता येतो, जसे धड्यादरम्यान तुम्ही आमच्या उदाहरणात पाहिले. तथापि, NLP कार्यांमध्ये, [ट्रान्सफॉर्मर आर्किटेक्चर](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))आणि विशेषतः [BERT भाषा मॉडेल्स](https://en.wikipedia.org/wiki/BERT_(language_model)) अधिक चांगले परिणाम देतात. पूर्वप्रशिक्षित BERT मॉडेल्सना भाषेची सर्वसाधारण रचना समजते आणि तुलनेने लहान डेटासेट व कमी संगणकीय खर्च वापरून विशिष्ट कार्यांसाठी त्यांना अधिक प्रशिक्षण देता येते.

NER वैद्यकीय क्षेत्रात वापरण्याचा आमचा विचार असल्याने, वैद्यकीय मजकुरांवर प्रशिक्षित BERT मॉडेल वापरणे योग्य ठरेल. Microsoft Research ने पूर्वप्रशिक्षित मॉडेल प्रसिद्ध केले आहे, त्याचे नाव [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (पूर्वी याचे नाव होते *PubMedBERT*; पहा [प्रकाशन](https://arxiv.org/abs/2007.15779))हे [PubMed](https://pubmed.ncbi.nlm.nih.gov/) भांडारातील सारांशांवर सुरुवातीपासून पूर्वप्रशिक्षित केले गेले होते.

ट्रान्सफॉर्मर मॉडेल्सना प्रशिक्षित करण्यासाठीचे *प्रत्यक्षात प्रस्थापित* मानक म्हणजे [Hugging Face Transformers](https://huggingface.co/) लायब्ररी. यात समुदायाने देखभाल केलेल्या पूर्वप्रशिक्षित मॉडेल्सचे भांडारही आहे, ज्यात BiomedBERT समाविष्ट आहे. हे मॉडेल लोड करून वापरण्यासाठी आपल्याला कोडच्या फक्त दोन ओळींची गरज आहे:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

यामुळे आपल्याला `model` मिळते; ते स्वतः टोकन वर्गीकरणाच्या कार्यासाठी तयार केलेले असून त्यात `classes` वर्गांची संख्या, तसेच `tokenizer` इनपुट मजकूर टोकन्समध्ये विभागू शकणारी ऑब्जेक्ट मिळते. BiomedBERT टोकनायझेशनचा विचार करून तुम्हाला डेटासेटचे BIO स्वरूपात रूपांतर करावे लागेल. तुम्ही [Python कोडचा हा भाग](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) प्रेरणेसाठी वापरू शकता.

## मुख्य निष्कर्ष

मोठ्या प्रमाणातील नैसर्गिक भाषा मजकुरांचा अधिक सखोल अभ्यास करायचा असल्यास, तुम्हाला प्रत्यक्षात करावे लागणाऱ्या कामाच्या हे अगदी जवळचे उदाहरण आहे. आपल्या बाबतीत, आपण प्रशिक्षित केलेले मॉडेल [COVID-संबंधित शोधपत्रांच्या डेटासेटवर](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) लागू करून कोणते निष्कर्ष मिळू शकतात ते पाहू शकतो. [या ब्लॉग पोस्टमध्ये](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) आणि [या शोधपत्रात](https://www.mdpi.com/2504-2289/6/1/4) NER वापरून शोधपत्रांच्या या संग्रहावर कोणते संशोधन करता येईल, याचे वर्णन केले आहे.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->