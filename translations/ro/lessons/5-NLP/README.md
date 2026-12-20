# Procesarea limbajului natural

![Rezumatul sarcinilor NLP într-o schiță](../../../../translated_images/ro/ai-nlp.b22dcb8ca4707cea.webp)

În această secțiune, ne vom concentra asupra utilizării rețelelor neuronale pentru a aborda sarcini legate de **Procesarea limbajului natural (NLP)**. Există multe probleme NLP pe care dorim ca computerele să le poată rezolva:

* **Clasificarea textului** este o problemă tipică de clasificare a secvențelor de text. Exemplele includ clasificarea mesajelor de e-mail ca spam sau non-spam ori clasificarea articolelor în categorii precum sport, afaceri, politică etc. De asemenea, când dezvoltăm chatboți, trebuie adesea să înțelegem ce a vrut să spună un utilizator -- în acest caz avem de-a face cu **clasificarea intenției**. Adesea, în clasificarea intenției trebuie să gestionăm numeroase categorii.
* **Analiza sentimentelor** identifică sentimentul unui text. Poate fi o sarcină de clasificare (de exemplu, pozitiv sau negativ) sau o sarcină de regresie (care prezice un scor continuu). În **analiza sentimentelor bazată pe aspecte** (ABSA), atribuim sentimente diferitelor aspecte, de exemplu: *La acest restaurant, mi-a plăcut bucătăria, dar atmosfera a fost groaznică*.
* **Recunoașterea entităților numite** (NER) se referă la problema extragerii anumitor entități din text. De exemplu, ar putea fi necesar să înțelegem că în expresia *Trebuie să zbor la Paris mâine* cuvântul *mâine* se referă la DATE, iar *Paris* este o LOCAȚIE.  
* **Extragerea cuvintelor-cheie** este similară cu NER, dar trebuie să extragem automat cuvintele importante pentru sensul propoziției, fără preantrenare pentru tipuri specifice de entități.
* **Gruparea textelor** poate fi utilă când vrem să grupăm propoziții similare, de exemplu solicitări similare din conversațiile de asistență tehnică.
* **Răspunsul la întrebări** se referă la capacitatea unui model de a răspunde la o întrebare specifică. Modelul primește ca intrări un fragment de text și o întrebare și trebuie să indice locul din text care conține răspunsul la întrebare (sau, uneori, să genereze textul răspunsului).
* **Generarea textului** este capacitatea unui model de a genera text nou. Poate fi considerată o sarcină de clasificare care prezice următoarea literă/sau cuvânt pe baza unui *prompt text*. Modelele avansate de generare a textului, cunoscute drept modele lingvistice mari (familia GPT este un exemplu, vezi [lecția 20](./20-LangModels/README.md)), pot rezolva și alte sarcini NLP, precum clasificarea, folosind o tehnică numită [programarea prompturilor](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) sau [ingineria prompturilor](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Rezumarea textului** este o tehnică prin care vrem ca un computer să „citească” un text lung și să-l rezume în câteva propoziții.
* **Traducerea automată** poate fi privită ca o combinație între înțelegerea textului într-o limbă și generarea textului în alta.

Inițial, majoritatea sarcinilor NLP erau rezolvate folosind metode tradiționale, precum gramaticile. De exemplu, în traducerea automată se foloseau parsere pentru a transforma propoziția inițială într-un arbore sintactic, apoi se extrăgeau structuri semantice de nivel superior pentru a reprezenta sensul propoziției, iar pe baza acestui sens și a gramaticii limbii țintă se genera rezultatul. În prezent, multe sarcini NLP sunt rezolvate mai eficient cu ajutorul rețelelor neuronale.

> Multe metode clasice de NLP sunt implementate în [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) , o bibliotecă Python. Există o [Carte NLTK](https://www.nltk.org/book/) disponibilă online, care prezintă modul în care pot fi rezolvate diferite sarcini NLP folosind NLTK.

În cursul nostru, ne vom concentra în principal asupra utilizării rețelelor neuronale pentru NLP și vom folosi NLTK acolo unde este necesar.

Am învățat deja despre utilizarea rețelelor neuronale pentru prelucrarea datelor tabelare și a imaginilor. Principala diferență dintre aceste tipuri de date și text este că textul este o secvență de lungime variabilă, în timp ce dimensiunea intrării pentru imagini este cunoscută dinainte. În timp ce rețelele convoluționale pot extrage tipare din datele de intrare, tiparele din text sunt mai complexe. De exemplu, negația poate fi separată de subiect printr-un număr arbitrar de cuvinte (de ex. *Nu-mi plac portocalele*, față de *Nu-mi plac acele portocale mari, colorate și gustoase*), iar acest lucru ar trebui totuși interpretat ca un singur tipar. Așadar, pentru a procesa limbajul, trebuie să introducem noi tipuri de rețele neuronale, precum *rețelele recurente* și *transformerele.*.

## Instalarea bibliotecilor

Cerințele PyTorch (`requirements-pytorch.txt`) și cerințele TensorFlow (`requirements-tf.txt`) au fost actualizate pentru notebookurile curente. În special:

* Notebookurile PyTorch nu mai folosesc `torchtext`, a cărui [dezvoltare a fost întreruptă](https://docs.pytorch.org/text/stable/). Acestea încarcă datele și construiesc vocabulare cu ajutorul utilitarului simplu `nlpdata.py` din dosarul fiecărei lecții, iar vectorii GloVe din notebookul despre încorporări provin din `gensim.downloader`.
* Notebookurile TensorFlow folosesc Keras 3, cu versiunile fixate în [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Fișierul nu listează Hugging Face Transformers: [Transformers v5 elimină backendul TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), așa că notebookul TensorFlow despre transformere își construiește propriul bloc transformer și nu ajustează fin modelele BERT de la Hugging Face; pentru asta, folosiți notebookul PyTorch.
* `tensorflow_text` nu are pachete wheel pentru Windows, așa că se instalează numai pe Linux și macOS. Niciunul dintre notebookurile TensorFlow nu are nevoie de acesta.
* `tensorflow-datasets` importă `importlib_resources` , dar îl declară numai pentru Python sub 3.9, așa că atât acest fișier, cât și cerințele cursului îl listează. De asemenea, fixează PyArrow la 25.0.0 pentru a păstra compatibilitatea cu mediul NumPy 1.26 al cursului. Cerințele din rădăcina depozitului folosesc acum aceeași familie TensorFlow 2.21; mediile TensorFlow 2.17 mai vechi pot avea un conflict cu protobuf (consultați [troubleshoot.md](../../troubleshoot.md)).
* Notebookul TensorFlow pentru recunoașterea entităților numite are nevoie de `ner_dataset.csv` fișierul din [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), pe care trebuie să-l descărcați în dosarul notebookului.

Folosiți un mediu izolat și verificați dependențele notebookului ales. Cele două frameworkuri au cerințe separate.

**EXECUTED-FULL:** Cerințele TensorFlow curente au fost instalate împreună cu cerințele cursului și Binder în Docker Linux, cu Python 3.11.18 și 3.12.16, NumPy 1.26.4 și SciPy 1.13.1. Din rădăcina depozitului, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` a trecut toate cele opt verificări offline, inclusiv pregătirea setului de date, tokenizarea, antrenarea și salvarea modelului.

**EXECUTED-SMOKE:** Versiunile anterioare ale acestor cerințe au fost instalate pe Python 3.13, unde cele șase notebookuri TensorFlow Datasets și cele șapte notebookuri PyTorch au rulat până la primele șase celule de cod.

**NOT RUN:** Notebookurile NLP nu au fost rulate din nou integral pe stiva actualizată. Unele descarcă seturi de date sau modele preantrenate (notebookul despre încorporări descarcă aproximativ 1,7 GB), ceea ce poate necesita mult spațiu pe disc și acces la rețea.

> Puteți încerca NLP cu TensorFlow pe [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Note despre codul utilitar PyTorch

Utilitarele PyTorch rezervă indexul 0 pentru padding și indexul 1 pentru cuvintele necunoscute în vocabularul setului de date. Când utilizați un vocabular extern fără `<unk>`, furnizați un `unk` index pentru `encode` și asigurați-vă că modelul are un rând de încorporare corespunzător. Pierderea raportată pentru fiecare epocă este media pierderilor scalare pe lot, ponderată după numărul de exemple; pierderile cu reducerea la sumă se împart la numărul de exemple.

## Avertisment GPU

În această secțiune, în unele exemple vom antrena modele destul de mari.
* **Folosiți un computer cu GPU**: Este recomandabil să rulați notebookurile pe un computer cu GPU, pentru a reduce timpii de așteptare când lucrați cu modele mari.
* **Limitele memoriei GPU**: Rularea pe un GPU poate duce la epuizarea memoriei GPU, mai ales la antrenarea modelelor mari.
* **Consumul de memorie GPU**: Cantitatea de memorie GPU consumată în timpul antrenării depinde de diverși factori, inclusiv de dimensiunea minibatchului.
* **Minimizați dimensiunea minibatchului**: Dacă întâmpinați probleme cu memoria GPU, luați în considerare reducerea dimensiunii minibatchului din cod, ca posibilă soluție.
* **Eliberarea memoriei GPU în TensorFlow**: Este posibil ca versiunile mai vechi de TensorFlow să nu elibereze corect memoria GPU atunci când antrenați mai multe modele într-un singur nucleu Python. Pentru a gestiona eficient utilizarea memoriei GPU, puteți configura TensorFlow să aloce memoria GPU numai când este necesar.
* **Includerea codului**: Pentru a configura TensorFlow să mărească alocarea memoriei GPU numai atunci când este necesar, includeți următorul cod în notebookuri:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Dacă vă interesează să învățați NLP din perspectiva ML clasice, consultați [această serie de lecții](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## În această secțiune
În această secțiune vom învăța despre:

* [Reprezentarea textului ca tensori](13-TextRep/README.md)
* [Încorporări de cuvinte](14-Embeddings/README.md)
* [Modelarea limbajului](15-LanguageModeling/README.md)
* [Rețele neuronale recurente](16-RNN/README.md)
* [Rețele generative](17-GenerativeNetworks/README.md)
* [Transformere](18-Transformers/README.md)
* [Recunoașterea entităților numite](19-NER/README.md)
* [Modele lingvistice mari preantrenate](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->