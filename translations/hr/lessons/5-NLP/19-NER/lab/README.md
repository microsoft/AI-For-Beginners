# NER

Laboratorijska vježba iz [kurikuluma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

U ovoj laboratorijskoj vježbi trebate trenirati model za prepoznavanje imenovanih entiteta za medicinske pojmove.

## Skup podataka

Za treniranje NER modela potreban nam je pravilno označen skup podataka s medicinskim entitetima. [skup podataka BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) sadrži označene entitete bolesti i kemijskih spojeva iz više od 1500 radova. Skup podataka možete preuzeti nakon što se registrirate na njihovoj web-stranici.

Skup podataka BC5CDR izgleda ovako:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

U ovom skupu podataka prva su dva retka naslov i sažetak rada, a zatim slijede pojedinačni entiteti s početnim i završnim pozicijama unutar bloka naslova i sažetka. Uz vrstu entiteta dobivate i ID tog entiteta u nekoj medicinskoj ontologiji.

Morat ćete napisati Python kod za pretvorbu ovoga u BIO kodiranje.

## Mreža

Prvi se pokušaj prepoznavanja imenovanih entiteta može izvesti pomoću LSTM mreže, kao u našem primjeru koji ste vidjeli tijekom lekcije. Međutim, u zadacima obrade prirodnog jezika [arhitektura transformatora](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), a posebno [jezični modeli BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) postižu mnogo bolje rezultate. Unaprijed trenirani modeli BERT razumiju opću strukturu jezika i mogu se dodatno prilagoditi određenim zadacima uz relativno male skupove podataka i male računalne troškove.

Budući da NER planiramo primijeniti u medicinskom području, ima smisla upotrijebiti model BERT treniran na medicinskim tekstovima. Microsoft Research objavio je unaprijed trenirani model pod nazivom [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (prethodno se zvao *PubMedBERT*; pogledajte [publikaciju](https://arxiv.org/abs/2007.15779)). Prettreniran je od nule na sažecima iz repozitorija [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Uobičajeni *de facto* standard za treniranje modela transformatora jest biblioteka [Hugging Face Transformers](https://huggingface.co/) . Ona sadrži i repozitorij unaprijed treniranih modela koje održava zajednica, uključujući BiomedBERT. Za učitavanje i upotrebu ovog modela potrebno nam je samo nekoliko redaka koda:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

To nam daje `model` sam model, izrađen za zadatak klasifikacije tokena pomoću `classes` broja klasa, kao i `tokenizer` objekt koji može podijeliti ulazni tekst na tokene. Morat ćete pretvoriti skup podataka u BIO format, uzimajući u obzir tokenizaciju BiomedBERT-a. Možete upotrijebiti [ovaj dio Python koda](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) kao nadahnuće.

## Zaključak

Ovaj je zadatak vrlo sličan stvarnom zadatku s kojim ćete se vjerojatno susresti ako želite steći bolji uvid u velike količine tekstova na prirodnom jeziku. U našem slučaju možemo primijeniti naš trenirani model na [skup podataka radova povezanih s bolešću COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) i vidjeti kakve ćemo uvide uspjeti dobiti. [Ova objava na blogu](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) i [ovaj rad](https://www.mdpi.com/2504-2289/6/1/4) opisuju istraživanje koje se pomoću NER-a može provesti na ovom korpusu radova.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->