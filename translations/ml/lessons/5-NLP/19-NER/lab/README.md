# നാമിത എന്റിറ്റി തിരിച്ചറിയൽ (NER)

ലാബ് അസൈൻമെന്റ് — [തുടക്കക്കാർക്കായുള്ള AI പാഠ്യപദ്ധതി](https://github.com/microsoft/ai-for-beginners).

## ടാസ്‌ക്

ഈ ലാബിൽ, മെഡിക്കൽ പദങ്ങൾ തിരിച്ചറിയുന്നതിനുള്ള നാമിത എന്റിറ്റി തിരിച്ചറിയൽ മോഡൽ പരിശീലിപ്പിക്കണം.

## ഡാറ്റാസെറ്റ്

NER മോഡൽ പരിശീലിപ്പിക്കാൻ, മെഡിക്കൽ എന്റിറ്റികൾ ശരിയായി ലേബൽ ചെയ്ത ഡാറ്റാസെറ്റ് ആവശ്യമാണ്. [BC5CDR ഡാറ്റാസെറ്റ്](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 1,500-ലധികം ഗവേഷണ പ്രബന്ധങ്ങളിൽ നിന്നുള്ള ലേബൽ ചെയ്ത രോഗങ്ങളുടെയും രാസവസ്തുക്കളുടെയും എന്റിറ്റികൾ ഉൾക്കൊള്ളുന്നു. അവരുടെ വെബ്‌സൈറ്റിൽ രജിസ്റ്റർ ചെയ്ത ശേഷം നിങ്ങൾക്ക് ഡാറ്റാസെറ്റ് ഡൗൺലോഡ് ചെയ്യാം.

BC5CDR ഡാറ്റാസെറ്റ് ഇങ്ങനെയാണ്:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

ഈ ഡാറ്റാസെറ്റിൽ, ആദ്യത്തെ രണ്ട് വരികളിൽ പ്രബന്ധത്തിന്റെ തലക്കെട്ടും സംഗ്രഹവുമുണ്ട്. അതിനുശേഷം, തലക്കെട്ടും സംഗ്രഹവും ചേർന്ന ഭാഗത്തിനുള്ളിലെ ആരംഭ, അവസാന സ്ഥാനങ്ങളോടുകൂടിയ ഓരോ എന്റിറ്റിയും നൽകിയിരിക്കുന്നു. എന്റിറ്റി തരത്തിനൊപ്പം, ഏതെങ്കിലും മെഡിക്കൽ ഓന്റോളജിയിലെ ആ എന്റിറ്റിയുടെ ഓന്റോളജി ഐഡിയും ലഭിക്കും.

ഇതിനെ BIO എൻകോഡിങ്ങിലേക്ക് മാറ്റാൻ കുറച്ച് Python കോഡ് എഴുതേണ്ടതുണ്ട്.

## നെറ്റ്‌വർക്ക്

പാഠത്തിനിടെ കണ്ട നമ്മുടെ ഉദാഹരണത്തിലെന്നപോലെ, LSTM നെറ്റ്‌വർക്ക് ഉപയോഗിച്ച് NER-നുള്ള ആദ്യ ശ്രമം നടത്താം. എന്നാൽ NLP ജോലികളിൽ, [ട്രാൻസ്‌ഫോർമർ ആർക്കിടെക്ചർ](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), പ്രത്യേകിച്ച് [BERT ഭാഷാ മോഡലുകൾ](https://en.wikipedia.org/wiki/BERT_(language_model)) വളരെ മികച്ച ഫലങ്ങൾ നൽകുന്നു. മുൻകൂട്ടി പരിശീലിപ്പിച്ച BERT മോഡലുകൾക്ക് ഒരു ഭാഷയുടെ പൊതുവായ ഘടന മനസ്സിലാകും; താരതമ്യേന ചെറിയ ഡാറ്റാസെറ്റുകളും കുറഞ്ഞ കമ്പ്യൂട്ടേഷണൽ ചെലവും ഉപയോഗിച്ച് അവയെ നിർദ്ദിഷ്ട ജോലികൾക്കായി ഫൈൻ-ട്യൂൺ ചെയ്യാനും കഴിയും.

മെഡിക്കൽ സാഹചര്യങ്ങളിൽ NER പ്രയോഗിക്കാനാണ് ഉദ്ദേശിക്കുന്നത് എന്നതിനാൽ, മെഡിക്കൽ ടെക്സ്റ്റുകളിൽ പരിശീലിപ്പിച്ച BERT മോഡൽ ഉപയോഗിക്കുന്നത് യുക്തിസഹമാണ്. Microsoft Research, മുൻകൂട്ടി പരിശീലിപ്പിച്ച [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (എന്ന മോഡൽ പുറത്തിറക്കിയിട്ടുണ്ട്. മുമ്പ് ഇതിന് *PubMedBERT*; എന്ന് പേരായിരുന്നു [പ്രസിദ്ധീകരണം കാണുക](https://arxiv.org/abs/2007.15779)). ഇത് ആദ്യം മുതൽ [PubMed](https://pubmed.ncbi.nlm.nih.gov/) ശേഖരത്തിലെ സംഗ്രഹങ്ങൾ ഉപയോഗിച്ചാണ് പരിശീലിപ്പിച്ചത്.

ട്രാൻസ്‌ഫോർമർ മോഡലുകൾ പരിശീലിപ്പിക്കുന്നതിനുള്ള *വസ്തുതാപരമായി* മാനദണ്ഡം [Hugging Face Transformers](https://huggingface.co/) ലൈബ്രറിയാണ്. BiomedBERT ഉൾപ്പെടെ, സമൂഹം പരിപാലിക്കുന്ന മുൻകൂട്ടി പരിശീലിപ്പിച്ച മോഡലുകളുടെ ശേഖരവും ഇതിലുണ്ട്. ഈ മോഡൽ ലോഡ് ചെയ്ത് ഉപയോഗിക്കാൻ, ഏതാനും വരി കോഡ് മാത്രം മതി:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

ഇത് നമുക്ക് നൽകുന്നത് `model` തന്നെയാണ്; ടോക്കൺ വർഗ്ഗീകരണ ജോലിക്കായി നിർമ്മിച്ചതും `classes` ക്ലാസുകളുടെ എണ്ണവും സജ്ജീകരിച്ചതും, കൂടാതെ `tokenizer` ഇൻപുട്ട് ടെക്സ്റ്റിനെ ടോക്കണുകളായി വിഭജിക്കാനാകുന്ന ഒബ്ജക്റ്റും ആണ്. BiomedBERT ടോക്കണൈസേഷൻ കണക്കിലെടുത്ത് ഡാറ്റാസെറ്റ് BIO ഫോർമാറ്റിലേക്ക് മാറ്റേണ്ടതുണ്ട്. നിങ്ങൾക്ക് [ഈ Python കോഡ് ഭാഗം](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) മാതൃകയായി ഉപയോഗിക്കാം.

## പ്രധാന കാര്യം

വലിയ അളവിലുള്ള സ്വാഭാവിക ഭാഷാ ടെക്സ്റ്റുകളിൽ നിന്ന് കൂടുതൽ ഉൾക്കാഴ്ചകൾ നേടാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ, നിങ്ങൾക്ക് ചെയ്യേണ്ടിവരാൻ സാധ്യതയുള്ള യഥാർത്ഥ ജോലിയോട് ഈ ടാസ്‌കിന് വളരെ സാമ്യമുണ്ട്. നമ്മുടെ കാര്യത്തിൽ, പരിശീലിപ്പിച്ച മോഡൽ [COVID-യുമായി ബന്ധപ്പെട്ട പ്രബന്ധങ്ങളുടെ ഡാറ്റാസെറ്റിൽ](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) പ്രയോഗിച്ച് എന്തെല്ലാം ഉൾക്കാഴ്ചകൾ നേടാനാകുമെന്ന് നോക്കാം. [ഈ ബ്ലോഗ് പോസ്റ്റും](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ഒപ്പം [ഈ പ്രബന്ധവും](https://www.mdpi.com/2504-2289/6/1/4) NER ഉപയോഗിച്ച് ഈ പ്രബന്ധശേഖരത്തിൽ നടത്താവുന്ന ഗവേഷണത്തെക്കുറിച്ച് വിവരിക്കുന്നു.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->