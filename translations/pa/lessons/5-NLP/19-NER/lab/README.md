# NER

ਲੈਬ ਅਸਾਈਨਮੈਂਟ [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AI ਪਾਠਕ੍ਰਮ](https://github.com/microsoft/ai-for-beginners).

## ਕੰਮ

ਇਸ ਲੈਬ ਵਿੱਚ, ਤੁਹਾਨੂੰ ਡਾਕਟਰੀ ਸ਼ਬਦਾਂ ਲਈ ਨਾਮਿਤ ਇਕਾਈ ਪਛਾਣ ਮਾਡਲ ਨੂੰ ਸਿਖਲਾਈ ਦੇਣੀ ਹੈ।

## ਡਾਟਾਸੈੱਟ

NER ਮਾਡਲ ਨੂੰ ਸਿਖਲਾਈ ਦੇਣ ਲਈ, ਸਾਨੂੰ ਡਾਕਟਰੀ ਇਕਾਈਆਂ ਵਾਲੇ ਢੰਗ ਨਾਲ ਲੇਬਲ ਕੀਤੇ ਡਾਟਾਸੈੱਟ ਦੀ ਲੋੜ ਹੈ। [BC5CDR ਡਾਟਾਸੈੱਟ](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) ਵਿੱਚ 1500 ਤੋਂ ਵੱਧ ਖੋਜ-ਪੱਤਰਾਂ ਵਿੱਚੋਂ ਲੇਬਲ ਕੀਤੀਆਂ ਬਿਮਾਰੀਆਂ ਅਤੇ ਰਸਾਇਣਕ ਇਕਾਈਆਂ ਸ਼ਾਮਲ ਹਨ। ਤੁਸੀਂ ਉਨ੍ਹਾਂ ਦੀ ਵੈੱਬਸਾਈਟ 'ਤੇ ਰਜਿਸਟਰ ਕਰਨ ਤੋਂ ਬਾਅਦ ਡਾਟਾਸੈੱਟ ਡਾਊਨਲੋਡ ਕਰ ਸਕਦੇ ਹੋ।

BC5CDR ਡਾਟਾਸੈੱਟ ਇਸ ਤਰ੍ਹਾਂ ਦਿਸਦਾ ਹੈ:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

ਇਸ ਡਾਟਾਸੈੱਟ ਵਿੱਚ, ਪਹਿਲੀਆਂ ਦੋ ਲਾਈਨਾਂ ਵਿੱਚ ਖੋਜ-ਪੱਤਰ ਦਾ ਸਿਰਲੇਖ ਅਤੇ ਸੰਖੇਪ ਹੈ, ਅਤੇ ਫਿਰ ਇਕੱਲੀਆਂ ਇਕਾਈਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੀ ਸਿਰਲੇਖ+ਸੰਖੇਪ ਵਾਲੇ ਬਲਾਕ ਦੇ ਅੰਦਰ ਸ਼ੁਰੂਆਤੀ ਅਤੇ ਅੰਤ ਵਾਲੀਆਂ ਸਥਿਤੀਆਂ ਦਿੱਤੀਆਂ ਗਈਆਂ ਹਨ। ਇਕਾਈ ਦੀ ਕਿਸਮ ਤੋਂ ਇਲਾਵਾ, ਤੁਹਾਨੂੰ ਕਿਸੇ ਡਾਕਟਰੀ ਓਂਟੋਲੋਜੀ ਵਿੱਚ ਇਸ ਇਕਾਈ ਦੀ ਓਂਟੋਲੋਜੀ ID ਵੀ ਮਿਲਦੀ ਹੈ।

ਤੁਹਾਨੂੰ ਇਸਨੂੰ BIO ਐਨਕੋਡਿੰਗ ਵਿੱਚ ਬਦਲਣ ਲਈ ਕੁਝ Python ਕੋਡ ਲਿਖਣ ਦੀ ਲੋੜ ਹੋਵੇਗੀ।

## ਨੈੱਟਵਰਕ

NER ਦੀ ਪਹਿਲੀ ਕੋਸ਼ਿਸ਼ LSTM ਨੈੱਟਵਰਕ ਵਰਤ ਕੇ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ, ਜਿਵੇਂ ਤੁਸੀਂ ਪਾਠ ਦੌਰਾਨ ਸਾਡੀ ਉਦਾਹਰਨ ਵਿੱਚ ਵੇਖਿਆ ਸੀ। ਹਾਲਾਂਕਿ, NLP ਕੰਮਾਂ ਵਿੱਚ, [ਟਰਾਂਸਫਾਰਮਰ ਆਰਕੀਟੈਕਚਰ](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), ਅਤੇ ਖ਼ਾਸ ਤੌਰ 'ਤੇ [BERT ਭਾਸ਼ਾ ਮਾਡਲ](https://en.wikipedia.org/wiki/BERT_(language_model)) ਕਾਫ਼ੀ ਵਧੀਆ ਨਤੀਜੇ ਦਿੰਦੇ ਹਨ। ਪਹਿਲਾਂ ਤੋਂ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ BERT ਮਾਡਲ ਭਾਸ਼ਾ ਦੀ ਆਮ ਬਣਤਰ ਨੂੰ ਸਮਝਦੇ ਹਨ, ਅਤੇ ਮੁਕਾਬਲਤਨ ਛੋਟੇ ਡਾਟਾਸੈੱਟਾਂ ਅਤੇ ਘੱਟ ਕੰਪਿਊਟੇਸ਼ਨਲ ਲਾਗਤ ਨਾਲ ਖ਼ਾਸ ਕੰਮਾਂ ਲਈ ਫਾਈਨ-ਟਿਊਨ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ।

ਕਿਉਂਕਿ ਅਸੀਂ ਡਾਕਟਰੀ ਸੰਦਰਭ ਵਿੱਚ NER ਲਾਗੂ ਕਰਨ ਦੀ ਯੋਜਨਾ ਬਣਾ ਰਹੇ ਹਾਂ, ਇਸ ਲਈ ਡਾਕਟਰੀ ਲਿਖਤਾਂ 'ਤੇ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ BERT ਮਾਡਲ ਵਰਤਣਾ ਢੁੱਕਵਾਂ ਹੈ। Microsoft Research ਨੇ ਪਹਿਲਾਂ ਤੋਂ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਇੱਕ ਮਾਡਲ ਜਾਰੀ ਕੀਤਾ ਹੈ, ਜਿਸਨੂੰ [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ਪਹਿਲਾਂ ਕਿਹਾ ਜਾਂਦਾ ਸੀ *PubMedBERT*; ਵੇਖੋ [ਪ੍ਰਕਾਸ਼ਨ](https://arxiv.org/abs/2007.15779)). ਇਸਨੂੰ ਸ਼ੁਰੂ ਤੋਂ [PubMed](https://pubmed.ncbi.nlm.nih.gov/) ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਸੰਖੇਪਾਂ 'ਤੇ ਪਹਿਲਾਂ ਤੋਂ ਸਿਖਲਾਈ ਦਿੱਤੀ ਗਈ ਸੀ।

ਇਹ *ਅਸਲ ਵਿੱਚ ਮੰਨਿਆ ਗਿਆ* ਟਰਾਂਸਫਾਰਮਰ ਮਾਡਲਾਂ ਨੂੰ ਸਿਖਲਾਈ ਦੇਣ ਦਾ ਮਿਆਰ [Hugging Face Transformers](https://huggingface.co/) ਲਾਇਬ੍ਰੇਰੀ ਹੈ। ਇਸ ਵਿੱਚ ਭਾਈਚਾਰੇ ਵੱਲੋਂ ਸੰਭਾਲੇ ਜਾਂਦੇ ਪਹਿਲਾਂ ਤੋਂ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਮਾਡਲਾਂ ਦੀ ਰਿਪੋਜ਼ਟਰੀ ਵੀ ਹੈ, ਜਿਸ ਵਿੱਚ BiomedBERT ਵੀ ਸ਼ਾਮਲ ਹੈ। ਇਸ ਮਾਡਲ ਨੂੰ ਲੋਡ ਕਰਨ ਅਤੇ ਵਰਤਣ ਲਈ, ਸਾਨੂੰ ਕੋਡ ਦੀਆਂ ਸਿਰਫ਼ ਕੁਝ ਲਾਈਨਾਂ ਦੀ ਲੋੜ ਹੈ:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

ਇਸ ਨਾਲ ਸਾਨੂੰ `model` ਮਾਡਲ ਖ਼ੁਦ ਮਿਲਦਾ ਹੈ, ਜੋ `classes` ਕਲਾਸਾਂ ਦੀ ਗਿਣਤੀ ਵਰਤ ਕੇ ਟੋਕਨ ਵਰਗੀਕਰਨ ਕੰਮ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ, ਨਾਲ ਹੀ `tokenizer` ਉਹ ਆਬਜੈਕਟ ਵੀ ਮਿਲਦਾ ਹੈ ਜੋ ਇਨਪੁੱਟ ਲਿਖਤ ਨੂੰ ਟੋਕਨਾਂ ਵਿੱਚ ਵੰਡ ਸਕਦਾ ਹੈ। ਤੁਹਾਨੂੰ BiomedBERT ਟੋਕਨਾਈਜ਼ੇਸ਼ਨ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦੇ ਹੋਏ ਡਾਟਾਸੈੱਟ ਨੂੰ BIO ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲਣਾ ਪਵੇਗਾ। ਤੁਸੀਂ [Python ਕੋਡ ਦਾ ਇਹ ਹਿੱਸਾ](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ਪ੍ਰੇਰਣਾ ਵਜੋਂ ਵਰਤ ਸਕਦੇ ਹੋ।

## ਮੁੱਖ ਨੁਕਤਾ

ਇਹ ਕੰਮ ਉਸ ਅਸਲ ਕੰਮ ਨਾਲ ਬਹੁਤ ਮਿਲਦਾ-ਜੁਲਦਾ ਹੈ, ਜੋ ਤੁਹਾਨੂੰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੀਆਂ ਲਿਖਤਾਂ ਦੇ ਵੱਡੇ ਭੰਡਾਰਾਂ ਤੋਂ ਹੋਰ ਜਾਣਕਾਰੀ ਹਾਸਲ ਕਰਨ ਲਈ ਕਰਨਾ ਪੈ ਸਕਦਾ ਹੈ। ਸਾਡੇ ਮਾਮਲੇ ਵਿੱਚ, ਅਸੀਂ ਆਪਣੇ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਮਾਡਲ ਨੂੰ [COVID-ਸਬੰਧੀ ਖੋਜ-ਪੱਤਰਾਂ ਦੇ ਡਾਟਾਸੈੱਟ](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) 'ਤੇ ਲਾਗੂ ਕਰ ਸਕਦੇ ਹਾਂ ਅਤੇ ਦੇਖ ਸਕਦੇ ਹਾਂ ਕਿ ਸਾਨੂੰ ਕਿਹੜੀਆਂ ਜਾਣਕਾਰੀਆਂ ਮਿਲਦੀਆਂ ਹਨ। [ਇਹ ਬਲੌਗ ਪੋਸਟ](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ਅਤੇ [ਇਹ ਖੋਜ-ਪੱਤਰ](https://www.mdpi.com/2504-2289/6/1/4) NER ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਖੋਜ-ਪੱਤਰਾਂ ਦੇ ਇਸ ਸੰਗ੍ਰਹਿ 'ਤੇ ਕੀਤੀ ਜਾ ਸਕਣ ਵਾਲੀ ਖੋਜ ਦਾ ਵਰਣਨ ਕਰਦੇ ਹਨ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->