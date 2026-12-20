# NER

ప్రయోగశాల అసైన్‌మెంట్ — [ప్రారంభకుల కోసం AI పాఠ్యక్రమం](https://github.com/microsoft/ai-for-beginners).

## పని

ఈ ప్రయోగశాలలో, వైద్య పదాల కోసం నేమ్డ్ ఎంటిటీ రికగ్నిషన్ మోడల్‌కు మీరు శిక్షణ ఇవ్వాలి.

## డేటాసెట్

NER మోడల్‌కు శిక్షణ ఇవ్వడానికి, వైద్య ఎంటిటీలను సరిగ్గా లేబుల్ చేసిన డేటాసెట్ మనకు అవసరం. [BC5CDR డేటాసెట్](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 1500కి పైగా పత్రాల నుంచి లేబుల్ చేసిన వ్యాధులు, రసాయన ఎంటిటీలను కలిగి ఉంది. వారి వెబ్‌సైట్‌లో నమోదు చేసుకున్న తర్వాత మీరు డేటాసెట్‌ను డౌన్‌లోడ్ చేసుకోవచ్చు.

BC5CDR డేటాసెట్ ఇలా ఉంటుంది:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

ఈ డేటాసెట్‌లో, మొదటి రెండు పంక్తుల్లో పత్రం శీర్షిక, సారాంశం ఉంటాయి; ఆ తర్వాత, శీర్షిక+సారాంశం భాగంలో ప్రారంభ, ముగింపు స్థానాలతో వ్యక్తిగత ఎంటిటీలు ఉంటాయి. ఎంటిటీ రకంతో పాటు, ఏదో ఒక వైద్య ఆంటాలజీలో ఆ ఎంటిటీకి సంబంధించిన ఆంటాలజీ ID కూడా మీకు లభిస్తుంది.

దీన్ని BIO ఎన్‌కోడింగ్‌గా మార్చడానికి మీరు కొంత Python కోడ్ రాయాలి.

## నెట్‌వర్క్

NER కోసం మొదటి ప్రయత్నంగా, పాఠంలో మీరు చూసిన మా ఉదాహరణలోని LSTM నెట్‌వర్క్‌ను ఉపయోగించవచ్చు. అయితే, NLP పనుల్లో, [ట్రాన్స్‌ఫార్మర్ ఆర్కిటెక్చర్](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), ప్రత్యేకంగా [BERT భాషా మోడళ్లు](https://en.wikipedia.org/wiki/BERT_(language_model)) చాలా మెరుగైన ఫలితాలను ఇస్తాయి. ముందస్తుగా శిక్షణ పొందిన BERT మోడళ్లు భాష యొక్క సాధారణ నిర్మాణాన్ని అర్థం చేసుకుంటాయి; తక్కువ డేటాసెట్‌లు, గణన వ్యయంతో నిర్దిష్ట పనుల కోసం వాటికి మరింత శిక్షణ ఇవ్వవచ్చు.

వైద్య రంగంలో NERను ఉపయోగించాలని మేము భావిస్తున్నందున, వైద్య పాఠ్యాలపై శిక్షణ పొందిన BERT మోడల్‌ను ఉపయోగించడం సమంజసం. Microsoft Research, ముందస్తుగా శిక్షణ పొందిన [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (దీనికి గతంలో పెట్టిన పేరు *PubMedBERT*; చూడండి [ప్రచురణను](https://arxiv.org/abs/2007.15779)). ఇది మొదటి నుంచి [PubMed](https://pubmed.ncbi.nlm.nih.gov/) రిపాజిటరీలోని సారాంశాలపై శిక్షణ పొందింది.

ట్రాన్స్‌ఫార్మర్ మోడళ్లకు శిక్షణ ఇవ్వడంలో *ఆచరణలో* ప్రామాణిక లైబ్రరీ [Hugging Face Transformers](https://huggingface.co/) లైబ్రరీ. ఇందులో BiomedBERTతో సహా, సమాజం నిర్వహించే ముందస్తు శిక్షణ పొందిన మోడళ్ల రిపాజిటరీ కూడా ఉంది. ఈ మోడల్‌ను లోడ్ చేసి ఉపయోగించడానికి, మనకు కొన్ని కోడ్ పంక్తులు మాత్రమే అవసరం:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

ఇది మనకు `model` టోకెన్ వర్గీకరణ పని కోసం రూపొందించిన మోడల్‌ను ఇస్తుంది; దీనికి `classes` తరగతుల సంఖ్యను ఉపయోగిస్తారు. అలాగే, `tokenizer` ఇన్‌పుట్ పాఠ్యాన్ని టోకెన్‌లుగా విభజించగల ఆబ్జెక్ట్ కూడా లభిస్తుంది. BiomedBERT టోకెనైజేషన్‌ను పరిగణనలోకి తీసుకుంటూ, మీరు డేటాసెట్‌ను BIO ఫార్మాట్‌లోకి మార్చాలి. మీరు [ఈ చిన్న Python కోడ్ భాగాన్ని](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) స్ఫూర్తిగా ఉపయోగించవచ్చు.

## సారాంశం

సహజ భాషా పాఠ్యాల పెద్ద పరిమాణాల నుంచి మరిన్ని విషయాలను తెలుసుకోవాలనుకుంటే, మీరు ఎదుర్కొనే అవకాశం ఉన్న వాస్తవ పనికి ఈ పని చాలా దగ్గరగా ఉంటుంది. మన సందర్భంలో, శిక్షణ పొందిన మోడల్‌ను [COVIDకు సంబంధించిన పత్రాల డేటాసెట్‌పై](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ప్రయోగించి, దాని నుంచి మనం ఎలాంటి అంతర్దృష్టులను పొందగలమో చూడవచ్చు. [ఈ బ్లాగ్ పోస్ట్](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) మరియు [ఈ పత్రం](https://www.mdpi.com/2504-2289/6/1/4) NERను ఉపయోగించి ఈ పత్రాల సమాహారంపై చేయగల పరిశోధనను వివరిస్తాయి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->