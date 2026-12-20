# NER

प्रयोगशाला अभ्यास [AI for Beginners पाठ्यक्रमबाट](https://github.com/microsoft/ai-for-beginners).

## कार्य

यस प्रयोगशालामा, तपाईंले चिकित्सा शब्दहरूका लागि नामित इकाइ पहिचान गर्ने मोडेललाई तालिम दिनुपर्छ।

## डेटासेट

NER मोडेललाई तालिम दिन हामीलाई चिकित्सा इकाइहरूलाई उचित रूपमा लेबल गरिएको डेटासेट चाहिन्छ। [BC5CDR डेटासेट](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) मा १५०० भन्दा बढी शोधपत्रहरूबाट लेबल गरिएका रोग र रासायनिक इकाइहरू छन्। तिनीहरूको वेबसाइटमा दर्ता गरेपछि तपाईं डेटासेट डाउनलोड गर्न सक्नुहुन्छ।

BC5CDR डेटासेट यस्तो देखिन्छ:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

यस डेटासेटमा, पहिलो दुई पङ्क्तिमा शोधपत्रको शीर्षक र सारांश छन्, त्यसपछि शीर्षक+सारांश खण्डभित्र सुरु र अन्त्यका स्थानसहितका छुट्टाछुट्टै इकाइहरू छन्। इकाइको प्रकारका अतिरिक्त, केही चिकित्सा ओन्टोलोजीभित्र उक्त इकाइको ओन्टोलोजी ID पनि दिइएको हुन्छ।

यसलाई BIO एन्कोडिङमा रूपान्तरण गर्न तपाईंले केही Python कोड लेख्नुपर्नेछ।

## नेटवर्क

NER को पहिलो प्रयास LSTM नेटवर्क प्रयोग गरेर गर्न सकिन्छ, जस्तै पाठका क्रममा तपाईंले हाम्रो उदाहरणमा देख्नुभएको थियो। तर NLP कार्यहरूमा, [ट्रान्सफर्मर आर्किटेक्चर](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), र विशेष गरी [BERT भाषा मोडेलहरूले](https://en.wikipedia.org/wiki/BERT_(language_model)) धेरै राम्रो नतिजा दिन्छन्। पूर्व-प्रशिक्षित BERT मोडेलहरूले भाषाको सामान्य संरचना बुझ्छन् र तुलनात्मक रूपमा साना डेटासेट तथा कम कम्प्युटेसनल लागतमा विशेष कार्यहरूका लागि फाइन-ट्युन गर्न सकिन्छ।

चिकित्सा परिदृश्यमा NER लागू गर्ने योजना भएकाले, चिकित्सा पाठहरूमा तालिम दिइएको BERT मोडेल प्रयोग गर्नु उपयुक्त हुन्छ। Microsoft Research ले [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (पहिले यसको नाम *PubMedBERT*; थियो [प्रकाशन](https://arxiv.org/abs/2007.15779))हेर्नुहोस्। यसलाई सुरुदेखि नै [PubMed](https://pubmed.ncbi.nlm.nih.gov/) भण्डारका सारांशहरूमा पूर्व-प्रशिक्षित गरिएको थियो।

ट्रान्सफर्मर मोडेलहरू प्रशिक्षण गर्ने *व्यवहारमा स्थापित* मानक भनेको [Hugging Face Transformers](https://huggingface.co/) पुस्तकालय हो। यसमा समुदायले व्यवस्थापन गर्ने पूर्व-प्रशिक्षित मोडेलहरूको भण्डार पनि छ, जसमा BiomedBERT समेत समावेश छ। यो मोडेल लोड गरेर प्रयोग गर्न हामीलाई केही पङ्क्ति कोड मात्र चाहिन्छ:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

यसले हामीलाई `model` आफैँ दिन्छ, जुन `classes` वर्गहरूको सङ्ख्याका लागि टोकन वर्गीकरण कार्यमा तयार पारिएको हुन्छ, साथै `tokenizer` इनपुट पाठलाई टोकनमा विभाजन गर्न सक्ने वस्तु पनि दिन्छ। BiomedBERT टोकनाइजेसनलाई ध्यानमा राख्दै तपाईंले डेटासेटलाई BIO ढाँचामा रूपान्तरण गर्नुपर्नेछ। तपाईंले [यो Python कोडको अंश](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) प्रेरणाका रूपमा प्रयोग गर्न सक्नुहुन्छ।

## मुख्य निष्कर्ष

ठूलो परिमाणमा रहेका प्राकृतिक भाषा पाठहरूबारे थप जानकारी प्राप्त गर्न चाहनुहुन्छ भने, तपाईंले सम्भवतः गर्नुपर्ने वास्तविक कार्यसँग यो कार्य निकै मिल्दोजुल्दो छ। हाम्रो अवस्थामा, हामी आफ्नो तालिमप्राप्त मोडेललाई [COVID-सम्बन्धित शोधपत्रहरूको डेटासेट](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) मा लागू गरेर के-कस्ता जानकारी प्राप्त गर्न सकिन्छ भनेर हेर्न सक्छौँ। [यो ब्लग पोस्ट](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) र [यो शोधपत्रले](https://www.mdpi.com/2504-2289/6/1/4) NER प्रयोग गरेर शोधपत्रहरूको यस सङ्ग्रहमा गर्न सकिने अनुसन्धानको वर्णन गर्छन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->