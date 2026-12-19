# NER

ஆய்வகப் பணி: [ஆரம்பநிலையாளர்களுக்கான AI பாடத்திட்டம்](https://github.com/microsoft/ai-for-beginners).

## பணி

இந்த ஆய்வகப் பணியில், மருத்துவச் சொற்களுக்கான பெயரிடப்பட்ட உருப்படி அடையாளங்காணல் (NER) மாதிரியைப் பயிற்றுவிக்க வேண்டும்.

## தரவுத்தொகுப்பு

NER மாதிரியைப் பயிற்றுவிக்க, மருத்துவ உருப்படிகள் சரியாகக் குறியிடப்பட்ட தரவுத்தொகுப்பு நமக்குத் தேவை. [BC5CDR தரவுத்தொகுப்பு](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 1500-க்கும் மேற்பட்ட ஆய்வுக் கட்டுரைகளிலிருந்து நோய்கள் மற்றும் வேதிப்பொருள் உருப்படிகளைக் குறியிட்டுத் தருகிறது. அவர்களின் வலைத்தளத்தில் பதிவு செய்த பிறகு, தரவுத்தொகுப்பைப் பதிவிறக்கலாம்.

BC5CDR தரவுத்தொகுப்பு இவ்வாறு இருக்கும்:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

இந்தத் தரவுத்தொகுப்பில், முதல் இரண்டு வரிகளில் ஆய்வுக் கட்டுரையின் தலைப்பும் சுருக்கமும் உள்ளன; அதன் பிறகு, தலைப்பு மற்றும் சுருக்கம் ஆகியவற்றைக் கொண்ட உரைப் பகுதியில் தொடக்க மற்றும் முடிவு நிலைகளுடன் தனித்தனி உருப்படிகள் உள்ளன. உருப்படியின் வகையுடன், சில மருத்துவக் கலைச்சொல் தொகுப்புகளினுள் அந்த உருப்படிக்கான ontology ID-யும் வழங்கப்பட்டுள்ளது.

இதை BIO குறியீட்டு வடிவத்திற்கு மாற்ற, நீங்கள் சில Python குறியீடுகளை எழுத வேண்டும்.

## நெட்வொர்க்

NER-க்கான முதல் முயற்சியாக, பாடத்தின்போது பார்த்த உதாரணத்தில் உள்ளதைப் போல LSTM நெட்வொர்க்கைப் பயன்படுத்தலாம். இருப்பினும், NLP பணிகளில், [மின்மாற்றி கட்டமைப்பு](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))மேலும் குறிப்பாக, [BERT மொழி மாதிரிகள்](https://en.wikipedia.org/wiki/BERT_(language_model)) மிகச் சிறந்த முடிவுகளைத் தருகின்றன. முன்பே பயிற்றுவிக்கப்பட்ட BERT மாதிரிகள் ஒரு மொழியின் பொதுவான கட்டமைப்பைப் புரிந்துகொள்கின்றன; ஒப்பீட்டளவில் சிறிய தரவுத்தொகுப்புகள் மற்றும் கணக்கீட்டுச் செலவுகளுடன் குறிப்பிட்ட பணிகளுக்காக அவற்றை நுணுக்கமாகப் பயிற்றுவிக்கலாம்.

மருத்துவச் சூழலில் NER-ஐப் பயன்படுத்தத் திட்டமிட்டுள்ளதால், மருத்துவ உரைகளில் பயிற்றுவிக்கப்பட்ட BERT மாதிரியைப் பயன்படுத்துவது பொருத்தமானது. Microsoft Research, முன்பே பயிற்றுவிக்கப்பட்ட [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (முன்பு இதற்கு *PubMedBERT*; என்று பெயரிடப்பட்டிருந்தது; [வெளியீட்டைப்](https://arxiv.org/abs/2007.15779))பார்க்கவும். இது [PubMed](https://pubmed.ncbi.nlm.nih.gov/) களஞ்சியத்திலுள்ள சுருக்கங்களைப் பயன்படுத்தி, தொடக்கத்திலிருந்தே முன்பயிற்சி செய்யப்பட்டது.

மாதிரி *நடைமுறையில் நிலைபெற்ற* மின்மாற்றி மாதிரிகளைப் பயிற்றுவிப்பதற்கான தரநிலை [Hugging Face Transformers](https://huggingface.co/) நூலகமாகும். இதில் BiomedBERT உள்ளிட்ட, சமூகத்தினரால் பராமரிக்கப்படும் முன்பயிற்சி பெற்ற மாதிரிகளின் களஞ்சியமும் உள்ளது. இந்த மாதிரியை ஏற்றி பயன்படுத்த, சில வரிக் குறியீடுகள் மட்டுமே தேவை:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

இதன் மூலம் நமக்குக் கிடைப்பது `model` இதுவே; இது டோக்கன் வகைப்பாட்டுப் பணிக்காக உருவாக்கப்பட்டது, அதற்கு `classes` வகுப்புகளின் எண்ணிக்கையையும், அதோடு `tokenizer` உள்ளீட்டு உரையை டோக்கன்களாகப் பிரிக்கக்கூடிய பொருளையும் பயன்படுத்துகிறது. BiomedBERT-இன் டோக்கனாக்கத்தைக் கருத்தில் கொண்டு, தரவுத்தொகுப்பை BIO வடிவத்திற்கு மாற்ற வேண்டும். இதைப் பயன்படுத்தலாம்: [இந்த Python குறியீட்டுப் பகுதியை](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ஒரு வழிகாட்டியாக.

## முக்கியக் கருத்து

இயற்கை மொழி உரைகளின் பெரும் தொகுதிகளைப் பற்றிய கூடுதல் புரிதலைப் பெற விரும்பினால், நீங்கள் எதிர்கொள்ளக்கூடிய உண்மையான பணிக்கு இந்தப் பணி மிகவும் நெருக்கமானது. நமது பயிற்றுவிக்கப்பட்ட மாதிரியை [கோவிட் தொடர்பான ஆய்வுக் கட்டுரைகளின் தரவுத்தொகுப்பில்](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) பயன்படுத்தி, எத்தகைய புரிதல்களைப் பெற முடியும் என்பதைப் பார்க்கலாம். [இந்த வலைப்பதிவுப் பதிவு](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) மற்றும் [இந்த ஆய்வுக் கட்டுரை](https://www.mdpi.com/2504-2289/6/1/4) NER-ஐப் பயன்படுத்தி, இந்த ஆய்வுக் கட்டுரைகளின் தொகுப்பில் மேற்கொள்ளக்கூடிய ஆராய்ச்சியை விவரிக்கின்றன.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->