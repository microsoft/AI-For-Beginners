# NER

ಇದರಿಂದ ಪ್ರಯೋಗಾಲಯದ ಕಾರ್ಯಯೋಜನೆ [AI for Beginners ಪಠ್ಯಕ್ರಮ](https://github.com/microsoft/ai-for-beginners).

## ಕಾರ್ಯ

ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ, ವೈದ್ಯಕೀಯ ಪದಗಳಿಗಾಗಿ ನಾಮಿತ ಘಟಕ ಗುರುತಿಸುವಿಕೆ ಮಾದರಿಯನ್ನು ನೀವು ತರಬೇತಿಗೊಳಿಸಬೇಕು.

## ಡೇಟಾಸೆಟ್

NER ಮಾದರಿಯನ್ನು ತರಬೇತಿಗೊಳಿಸಲು, ವೈದ್ಯಕೀಯ ಘಟಕಗಳಿರುವ ಸರಿಯಾಗಿ ಲೇಬಲ್ ಮಾಡಿದ ಡೇಟಾಸೆಟ್ ನಮಗೆ ಅಗತ್ಯವಿದೆ. [BC5CDR ಡೇಟಾಸೆಟ್](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 1500ಕ್ಕೂ ಹೆಚ್ಚು ಸಂಶೋಧನಾ ಪ್ರಬಂಧಗಳಿಂದ ಲೇಬಲ್ ಮಾಡಿದ ರೋಗಗಳು ಮತ್ತು ರಾಸಾಯನಿಕ ಘಟಕಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ಅವರ ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ನೋಂದಾಯಿಸಿಕೊಂಡ ನಂತರ ನೀವು ಡೇಟಾಸೆಟ್ ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದು.

BC5CDR ಡೇಟಾಸೆಟ್ ಹೀಗಿದೆ:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

ಈ ಡೇಟಾಸೆಟ್‌ನಲ್ಲಿ, ಮೊದಲ ಎರಡು ಸಾಲುಗಳಲ್ಲಿ ಪ್ರಬಂಧದ ಶೀರ್ಷಿಕೆ ಮತ್ತು ಸಾರಾಂಶವಿರುತ್ತವೆ; ನಂತರ ಶೀರ್ಷಿಕೆ+ಸಾರಾಂಶದ ಭಾಗದೊಳಗೆ ಆರಂಭ ಮತ್ತು ಅಂತ್ಯದ ಸ್ಥಾನಗಳೊಂದಿಗೆ ಪ್ರತ್ಯೇಕ ಘಟಕಗಳಿರುತ್ತವೆ. ಘಟಕದ ಪ್ರಕಾರದ ಜೊತೆಗೆ, ಕೆಲವು ವೈದ್ಯಕೀಯ ಆಂಟಾಲಜಿಯೊಳಗಿನ ಆ ಘಟಕದ ಆಂಟಾಲಜಿ ID ಕೂಡ ನಿಮಗೆ ಸಿಗುತ್ತದೆ.

ಇದನ್ನು BIO ಎನ್‌ಕೋಡಿಂಗ್‌ಗೆ ಪರಿವರ್ತಿಸಲು ನೀವು ಕೆಲವು Python ಕೋಡ್ ಬರೆಯಬೇಕಾಗುತ್ತದೆ.

## ನೆಟ್‌ವರ್ಕ್

NERಗೆ ಮೊದಲ ಪ್ರಯತ್ನವಾಗಿ, ಪಾಠದ ಸಮಯದಲ್ಲಿ ನೀವು ನೋಡಿದ ನಮ್ಮ ಉದಾಹರಣೆಯಲ್ಲಿರುವಂತೆ LSTM ನೆಟ್‌ವರ್ಕ್ ಅನ್ನು ಬಳಸಬಹುದು. ಆದರೆ NLP ಕಾರ್ಯಗಳಲ್ಲಿ, [ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್ ವಾಸ್ತುಶಿಲ್ಪ](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), ಮತ್ತು ನಿರ್ದಿಷ್ಟವಾಗಿ [BERT ಭಾಷಾ ಮಾದರಿಗಳು](https://en.wikipedia.org/wiki/BERT_(language_model)) ಹೆಚ್ಚು ಉತ್ತಮ ಫಲಿತಾಂಶಗಳನ್ನು ನೀಡುತ್ತವೆ. ಪೂರ್ವ-ತರಬೇತಿಗೊಳಿಸಿದ BERT ಮಾದರಿಗಳು ಭಾಷೆಯ ಸಾಮಾನ್ಯ ರಚನೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುತ್ತವೆ ಮತ್ತು ತುಲನಾತ್ಮಕವಾಗಿ ಸಣ್ಣ ಡೇಟಾಸೆಟ್‌ಗಳು ಹಾಗೂ ಕಡಿಮೆ ಗಣನಾ ವೆಚ್ಚದೊಂದಿಗೆ ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯಗಳಿಗಾಗಿ ಸೂಕ್ಷ್ಮ-ಹೊಂದಾಣಿಕೆ ಮಾಡಬಹುದು.

ನಾವು ವೈದ್ಯಕೀಯ ಕ್ಷೇತ್ರದಲ್ಲಿ NER ಅನ್ನು ಅನ್ವಯಿಸಲು ಯೋಜಿಸುತ್ತಿರುವುದರಿಂದ, ವೈದ್ಯಕೀಯ ಪಠ್ಯಗಳ ಮೇಲೆ ತರಬೇತಿಗೊಳಿಸಿದ BERT ಮಾದರಿಯನ್ನು ಬಳಸುವುದು ಸೂಕ್ತ. Microsoft Research, ಎಂಬ ಪೂರ್ವ-ತರಬೇತಿಗೊಳಿಸಿದ ಮಾದರಿಯನ್ನು ಬಿಡುಗಡೆ ಮಾಡಿದೆ; ಅದನ್ನು [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ಇದಕ್ಕೆ ಹಿಂದೆ ಈ ಹೆಸರಿತ್ತು *PubMedBERT*; ನೋಡಿ [ಪ್ರಕಟಣೆ](https://arxiv.org/abs/2007.15779)). ಇದನ್ನು ಮೊದಲಿನಿಂದಲೇ [PubMed](https://pubmed.ncbi.nlm.nih.gov/) ಸಂಗ್ರಹದಲ್ಲಿನ ಸಾರಾಂಶಗಳ ಮೇಲೆ ಪೂರ್ವ-ತರಬೇತಿಗೊಳಿಸಲಾಗಿತ್ತು.

ದಿ *ವಾಸ್ತವಿಕವಾಗಿ ಸ್ಥಾಪಿತವಾದ* ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್ ಮಾದರಿಗಳಿಗೆ ತರಬೇತಿ ನೀಡುವ ಮಾನದಂಡವೆಂದರೆ [Hugging Face Transformers](https://huggingface.co/) ಲೈಬ್ರರಿ. ಇದರಲ್ಲಿ BiomedBERT ಸೇರಿದಂತೆ, ಸಮುದಾಯವು ನಿರ್ವಹಿಸುವ ಪೂರ್ವ-ತರಬೇತಿಗೊಳಿಸಿದ ಮಾದರಿಗಳ ಸಂಗ್ರಹವೂ ಇದೆ. ಈ ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ ಬಳಸಲು, ನಮಗೆ ಕೆಲವೇ ಸಾಲುಗಳ ಕೋಡ್ ಸಾಕು:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

ಇದು ನಮಗೆ `model` ಟೋಕನ್ ವರ್ಗೀಕರಣ ಕಾರ್ಯಕ್ಕಾಗಿ ನಿರ್ಮಿಸಲಾದ ಮಾದರಿಯನ್ನೇ ನೀಡುತ್ತದೆ; ಇದರಲ್ಲಿ `classes` ವರ್ಗಗಳ ಸಂಖ್ಯೆ ಇರುತ್ತದೆ, ಜೊತೆಗೆ `tokenizer` ಇನ್‌ಪುಟ್ ಪಠ್ಯವನ್ನು ಟೋಕನ್‌ಗಳಾಗಿ ವಿಭಜಿಸಬಲ್ಲ ಆಬ್ಜೆಕ್ಟ್ ಕೂಡ ಇರುತ್ತದೆ. BiomedBERT ಟೋಕನೀಕರಣವನ್ನು ಗಮನದಲ್ಲಿಟ್ಟುಕೊಂಡು, ನೀವು ಡೇಟಾಸೆಟ್ ಅನ್ನು BIO ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಬೇಕಾಗುತ್ತದೆ. ನೀವು [ಈ Python ಕೋಡ್ ತುಣುಕನ್ನು](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ಸ್ಫೂರ್ತಿಯಾಗಿ ಬಳಸಬಹುದು.

## ಮುಖ್ಯಾಂಶ

ನೈಸರ್ಗಿಕ ಭಾಷೆಯ ಪಠ್ಯಗಳ ದೊಡ್ಡ ಸಂಗ್ರಹದಿಂದ ಹೆಚ್ಚಿನ ಒಳನೋಟಗಳನ್ನು ಪಡೆಯಲು ನೀವು ಬಯಸಿದರೆ, ಈ ಕಾರ್ಯವು ನೀವು ಎದುರಿಸಬಹುದಾದ ನೈಜ ಕಾರ್ಯಕ್ಕೆ ಬಹಳ ಹತ್ತಿರವಾಗಿದೆ. ನಮ್ಮ ಸಂದರ್ಭದಲ್ಲಿ, ತರಬೇತಿಗೊಳಿಸಿದ ಮಾದರಿಯನ್ನು [COVID-ಸಂಬಂಧಿತ ಪ್ರಬಂಧಗಳ ಡೇಟಾಸೆಟ್‌ಗೆ](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ಅನ್ವಯಿಸಿ, ಯಾವ ಒಳನೋಟಗಳನ್ನು ಪಡೆಯಬಹುದು ಎಂದು ನೋಡಬಹುದು. [ಈ ಬ್ಲಾಗ್ ಪೋಸ್ಟ್](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ಮತ್ತು [ಈ ಪ್ರಬಂಧ](https://www.mdpi.com/2504-2289/6/1/4) NER ಬಳಸಿ ಈ ಪ್ರಬಂಧಗಳ ಸಂಗ್ರಹದ ಮೇಲೆ ನಡೆಸಬಹುದಾದ ಸಂಶೋಧನೆಯನ್ನು ವಿವರಿಸುತ್ತವೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->