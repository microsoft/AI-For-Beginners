# NER

Laboratorijska naloga iz učnega načrta [Umetna inteligenca za začetnike](https://github.com/microsoft/ai-for-beginners).

## Naloga

V tej laboratorijski nalogi morate naučiti model za prepoznavanje poimenovanih entitet v medicinskih izrazih.

## Nabor podatkov

Za učenje modela NER potrebujemo pravilno označen nabor podatkov z medicinskimi entitetami. [nabor podatkov BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) vsebuje označene entitete bolezni in kemičnih spojin iz več kot 1500 člankov. Nabor podatkov lahko prenesete po registraciji na njihovem spletnem mestu.

Nabor podatkov BC5CDR je videti takole:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

V tem naboru podatkov sta v prvih dveh vrsticah naslov in povzetek članka, nato pa posamezne entitete z začetnimi in končnimi položaji znotraj bloka z naslovom in povzetkom. Poleg vrste entitete dobite tudi ontološki ID te entitete v določeni medicinski ontologiji.

Napisati boste morali nekaj kode Python za pretvorbo v kodiranje BIO.

## Omrežje

Prvi poskus prepoznavanja poimenovanih entitet lahko izvedemo z omrežjem LSTM, kot ste videli v našem primeru med lekcijo. Vendar pa pri nalogah NLP [arhitektura transformerja](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), zlasti [jezikovni modeli BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) dosegajo veliko boljše rezultate. Vnaprej naučeni modeli BERT razumejo splošno strukturo jezika in jih je mogoče prilagoditi za določene naloge z razmeroma majhnimi nabori podatkov in nizkimi računalniškimi stroški.

Ker nameravamo NER uporabiti v medicinskem okolju, je smiselno uporabiti model BERT, naučen na medicinskih besedilih. Microsoft Research je izdal vnaprej naučen model z imenom [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (prej imenovan *PubMedBERT*; glejte [publikacijo](https://arxiv.org/abs/2007.15779)). Vnaprej so ga naučili na povzetkih iz repozitorija [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Uveljavljeni *de facto* standard za učenje modelov transformer je knjižnica [Hugging Face Transformers](https://huggingface.co/) . Vsebuje tudi repozitorij vnaprej naučenih modelov, ki jih vzdržuje skupnost, vključno z modelom BiomedBERT. Za nalaganje in uporabo tega modela potrebujemo le nekaj vrstic kode:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

S tem dobimo `model` , zasnovan za nalogo razvrščanja žetonov z uporabo `classes` , pa tudi `tokenizer` objekt, ki lahko vhodno besedilo razdeli na žetone. Nabor podatkov boste morali pretvoriti v obliko BIO in pri tem upoštevati tokenizacijo BiomedBERT. Kot navdih lahko uporabite [ta del kode Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) .

## Ključna ugotovitev

Ta naloga je zelo podobna dejanski nalogi, s katero se boste verjetno srečali, če želite pridobiti več vpogleda v velike količine besedil v naravnem jeziku. V našem primeru lahko naučeni model uporabimo za [nabor podatkov člankov o COVID-u](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) in preverimo, kakšne vpoglede bomo lahko pridobili. [Ta objava v spletnem dnevniku](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) in [ta članek](https://www.mdpi.com/2504-2289/6/1/4) opisujeta raziskave, ki jih je mogoče izvesti na tem korpusu člankov z uporabo NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->