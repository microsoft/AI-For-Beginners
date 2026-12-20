# NER

Temă de laborator din [Curriculumul AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

În acest laborator, trebuie să antrenezi un model de recunoaștere a entităților numite pentru termeni medicali.

## Setul de date

Pentru a antrena un model NER, avem nevoie de un set de date etichetat corespunzător, cu entități medicale. [setul de date BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) conține entități etichetate de tipul boli și substanțe chimice, extrase din peste 1.500 de lucrări. Poți descărca setul de date după ce te înregistrezi pe site-ul lor.

Setul de date BC5CDR arată astfel:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

În acest set de date, primele două rânduri conțin titlul și rezumatul lucrării, iar apoi sunt enumerate entitățile individuale, cu pozițiile de început și de sfârșit în blocul titlu+rezumat. Pe lângă tipul entității, primești și ID-ul acesteia în cadrul unei ontologii medicale.

Va trebui să scrii cod Python pentru a converti datele în codificare BIO.

## Rețeaua

Prima încercare de a realiza recunoașterea entităților numite poate fi făcută folosind o rețea LSTM, ca în exemplul văzut în timpul lecției. Totuși, în sarcinile NLP, [arhitectura transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), și în special [modelele lingvistice BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) oferă rezultate mult mai bune. Modelele BERT pre-antrenate înțeleg structura generală a unei limbi și pot fi ajustate pentru sarcini specifice cu seturi de date și costuri de calcul relativ mici.

Deoarece plănuim să aplicăm NER într-un context medical, are sens să folosim un model BERT antrenat pe texte medicale. Microsoft Research a lansat un model pre-antrenat numit [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (denumit anterior *PubMedBERT*; vezi [publicația](https://arxiv.org/abs/2007.15779)). A fost pre-antrenat de la zero pe rezumatele din [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

De *facto* standardul de antrenare a modelelor transformer este biblioteca [Hugging Face Transformers](https://huggingface.co/) . Aceasta conține și un depozit de modele pre-antrenate întreținute de comunitate, inclusiv BiomedBERT. Pentru a încărca și utiliza acest model, avem nevoie doar de câteva linii de cod:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Acest lucru ne oferă `model` propriu-zis, construit pentru sarcina de clasificare a tokenurilor folosind `classes` numărul de clase, precum și `tokenizer` obiectul care poate împărți textul de intrare în tokenuri. Va trebui să convertești setul de date în format BIO, ținând cont de tokenizarea BiomedBERT. Poți folosi [acest fragment de cod Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ca sursă de inspirație.

## Concluzie

Această sarcină este foarte apropiată de una pe care probabil o vei întâlni dacă vrei să obții mai multe informații din volume mari de texte în limbaj natural. În cazul nostru, putem aplica modelul antrenat la [setul de date cu lucrări despre COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) și să vedem ce informații putem obține. [Această postare de blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) și [această lucrare](https://www.mdpi.com/2504-2289/6/1/4) descriu cercetările care pot fi realizate cu ajutorul NER pe acest corpus de lucrări.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->