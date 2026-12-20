# NER

से प्रयोगशाला असाइनमेंट [शुरुआती लोगों के लिए AI पाठ्यक्रम](https://github.com/microsoft/ai-for-beginners).

## कार्य

इस प्रयोगशाला कार्य में, आपको चिकित्सा शब्दों के लिए नामित इकाई पहचान मॉडल को प्रशिक्षित करना है।

## डेटासेट

NER मॉडल को प्रशिक्षित करने के लिए, हमें चिकित्सा इकाइयों के उचित रूप से लेबल किए गए डेटासेट की आवश्यकता है। [BC5CDR डेटासेट](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) में 1500 से अधिक शोधपत्रों से लेबल किए गए रोगों और रासायनिक इकाइयों का डेटा शामिल है। आप उनकी वेबसाइट पर पंजीकरण करने के बाद डेटासेट डाउनलोड कर सकते हैं।

BC5CDR डेटासेट कुछ इस तरह दिखता है:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

इस डेटासेट में, पहली दो पंक्तियों में शोधपत्र का शीर्षक और सारांश है, और फिर अलग-अलग इकाइयाँ हैं, जिनकी शीर्षक+सारांश खंड में शुरुआत और अंत की स्थितियाँ दी गई हैं। इकाई के प्रकार के अलावा, आपको किसी चिकित्सा ओन्टोलॉजी में इस इकाई की ओन्टोलॉजी ID भी मिलती है।

इसे BIO एन्कोडिंग में बदलने के लिए आपको कुछ Python कोड लिखना होगा।

## नेटवर्क

NER के लिए पहला प्रयास LSTM नेटवर्क का उपयोग करके किया जा सकता है, जैसा कि आपने पाठ के दौरान हमारे उदाहरण में देखा था। हालाँकि, NLP कार्यों में, [ट्रांसफ़ॉर्मर आर्किटेक्चर](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))और विशेष रूप से [BERT भाषा मॉडल](https://en.wikipedia.org/wiki/BERT_(language_model)) काफी बेहतर परिणाम देते हैं। पहले से प्रशिक्षित BERT मॉडल किसी भाषा की सामान्य संरचना को समझते हैं, और अपेक्षाकृत छोटे डेटासेट तथा कम गणनात्मक लागत के साथ विशिष्ट कार्यों के लिए इन्हें फ़ाइन-ट्यून किया जा सकता है।

चूँकि हम चिकित्सा परिदृश्य में NER लागू करने की योजना बना रहे हैं, इसलिए चिकित्सा पाठों पर प्रशिक्षित BERT मॉडल का उपयोग करना उचित है। Microsoft Research ने पहले से प्रशिक्षित एक मॉडल जारी किया है, जिसका नाम है [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (जिसका पहले नाम था *PubMedBERT*; देखें [प्रकाशन](https://arxiv.org/abs/2007.15779))। इसे शुरू से ही [PubMed](https://pubmed.ncbi.nlm.nih.gov/) रिपॉज़िटरी के सारांशों पर प्रशिक्षित किया गया था।

यह *व्यवहार में स्थापित* ट्रांसफ़ॉर्मर मॉडल को प्रशिक्षित करने का मानक है [Hugging Face Transformers](https://huggingface.co/) लाइब्रेरी। इसमें समुदाय द्वारा अनुरक्षित पहले से प्रशिक्षित मॉडलों की रिपॉज़िटरी भी शामिल है, जिसमें BiomedBERT भी है। इस मॉडल को लोड करने और उपयोग करने के लिए, हमें बस कोड की कुछ पंक्तियों की आवश्यकता है:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

इससे हमें `model` स्वयं मिलता है, जिसे टोकन वर्गीकरण कार्य के लिए बनाया गया है और इसमें उपयोग किया गया है `classes` कक्षाओं की संख्या, साथ ही `tokenizer` ऑब्जेक्ट, जो इनपुट टेक्स्ट को टोकन में बाँट सकता है। आपको BiomedBERT टोकनाइज़ेशन को ध्यान में रखते हुए डेटासेट को BIO फ़ॉर्मैट में बदलना होगा। आप उपयोग कर सकते हैं [Python कोड का यह छोटा अंश](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) प्रेरणा के रूप में।

## मुख्य निष्कर्ष

यह कार्य उस वास्तविक कार्य से बहुत मिलता-जुलता है, जो आपको प्राकृतिक भाषा के बड़े पाठ-समूहों से अधिक जानकारी प्राप्त करने के लिए करना पड़ सकता है। हमारे मामले में, हम अपने प्रशिक्षित मॉडल को [COVID-संबंधित शोधपत्रों के डेटासेट](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) पर लागू कर सकते हैं और देख सकते हैं कि हमें कौन-सी जानकारियाँ मिल सकती हैं। [यह ब्लॉग पोस्ट](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) और [यह शोधपत्र](https://www.mdpi.com/2504-2289/6/1/4) NER का उपयोग करके शोधपत्रों के इस संग्रह पर किए जा सकने वाले शोध का वर्णन करते हैं।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->