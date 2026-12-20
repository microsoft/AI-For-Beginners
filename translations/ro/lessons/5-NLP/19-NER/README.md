# Recunoașterea entităților numite

Până acum, ne-am concentrat în principal asupra unei singure sarcini NLP – clasificarea. Totuși, există și alte sarcini NLP care pot fi realizate cu rețele neuronale. Una dintre acestea este **[recunoașterea entităților numite](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), care se ocupă cu recunoașterea unor entități specifice în text, precum locuri, nume de persoane, intervale de dată și oră, formule chimice și așa mai departe.

## [Chestionar înainte de curs](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Exemplu de utilizare a NER

Să presupunem că vrei să dezvolți un chatbot în limbaj natural, asemănător unui asistent vocal precum Amazon Alexa. Modul în care funcționează chatboții inteligenți este să *înțeleagă* ce dorește utilizatorul, efectuând clasificarea textului din propoziția de intrare. Rezultatul acestei clasificări este așa-numita **intenție**, care determină ce ar trebui să facă un chatbot.

<img alt="Bot NER" src="../../../../../translated_images/ro/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Imagine realizată de autor

Totuși, un utilizator poate furniza anumiți parametri ca parte a expresiei. De exemplu, atunci când întreabă despre vreme, poate specifica un loc sau o dată. Un bot ar trebui să poată înțelege aceste entități și să completeze corespunzător sloturile parametrilor înainte de a efectua acțiunea. Tocmai aici intervine NER.

> ✅ Un alt exemplu ar fi [analizarea articolelor științifice medicale](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Unul dintre principalele lucruri pe care trebuie să le căutăm sunt termenii medicali specifici, precum bolile și substanțele medicale. Deși un număr mic de boli poate fi probabil extras prin căutarea subșirurilor, entitățile mai complexe, precum compușii chimici și denumirile medicamentelor, necesită o abordare mai complexă.

## NER ca clasificare a tokenurilor

Modelele NER sunt, în esență, **modele de clasificare a tokenurilor**, deoarece pentru fiecare token de intrare trebuie să decidem dacă acesta aparține unei entități sau nu și, dacă da, cărei clase de entități îi aparține.

Să luăm în considerare următorul titlu de articol:

**Regurgitare a valvei tricuspide** și **carbonat de litiu** **toxicitate** la un nou-născut.

Entitățile sunt:

* Regurgitarea valvei tricuspide este o boală (`DIS`)
* Carbonatul de litiu este o substanță chimică (`CHEM`)
* Toxicitatea este, de asemenea, o boală (`DIS`)

Observați că o entitate se poate întinde pe mai multe tokenuri. Și, ca în acest caz, trebuie să distingem între două entități consecutive. Prin urmare, se folosesc în mod obișnuit două clase pentru fiecare entitate – una care specifică primul token al entității (adesea se folosește `B-` prefixul pentru **b**început), iar alta pentru continuarea unei entități (`I-`, pentru **i**tokenul interior). Folosim și `O` ca o clasă pentru a reprezenta toate **o**celelalte tokenuri. Această etichetare a tokenurilor se numește [etichetare BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (sau IOB). După etichetare, titlul nostru va arăta astfel:

Token | Etichetă
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Citirea și scrierea etichetelor BIO

Prefixul `B-` ne permite să separăm două entități de același tip aflate una lângă alta, deoarece o nouă `B-` etichetă începe întotdeauna o entitate nouă. Să vedem un exemplu de uz general cu entități de tip persoană (`PER`), organizație (`ORG`) și localizare (`LOC`) :

Token | Etichetă | Comentariu
------|-----|--------
Angela | B-PER | aici începe o entitate nouă de tip persoană
Merkel | I-PER | ...și continuă
visited | O | nu face parte din nicio entitate
the | O |
United | B-ORG | aici începe o organizație nouă
Nations | I-ORG | ...și continuă
in | O |
New | B-LOC | aici începe o localizare nouă
York | I-LOC | ...și continuă
. | O |

Trecerea de la etichete înapoi la entități se face printr-o buclă simplă: începeți o entitate nouă pentru fiecare `B-X`, extindeți-o pentru fiecare `I-X` de același tip și închideți-o la `O` (sau la următoarea entitate). Un model poate produce o etichetă orfană `I-X`: o etichetă interioară fără o entitate anterioară de acel tip. La fel ca evaluarea implicită din `seqeval`, o tratăm ca începutul unei entități noi, inclusiv atunci când se schimbă tipul entității:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Apelarea acesteia pentru tabelul de mai sus returnează `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Pentru `["met", "Angela", "Merkel", "."]` cu etichetele `O I-PER I-PER O`, decodorul returnează `[("PER", "Angela Merkel")]`. Compararea cu etichetele de referință `O B-PER I-PER O`, `seqeval` dă F1 = 1.0: entitatea returnată și cea evaluată coincid. Dacă `I-ORG` urmează după `I-PER`, începe o organizație în loc să extindă persoana.

Schema descrisă mai sus este uneori numită IOB2. Este posibil să întâlniți și *IOB1* (unde `B-` este folosit doar pentru a separa două entități adiacente de același tip) și *BIOES* (care adaugă `E-` pentru **e**sfârșitul unei entități și `S-` pentru entitățile **s**formate dintr-un singur token). Ideile sunt aceleași; asigurați-vă doar că folosiți o singură schemă în mod consecvent la antrenare și evaluare.

Deoarece trebuie să stabilim o corespondență unu-la-unu între tokenuri și clase, putem antrena un model de rețea neuronală **many-to-many** de la dreapta la stânga, reprezentat în această imagine:

![Imagine care prezintă tipare comune ale rețelelor neuronale recurente.](../../../../../translated_images/ro/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Imagine din [această postare de blog](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpathy](http://karpathy.github.io/). Modelele de clasificare a tokenurilor NER corespund arhitecturii de rețea din extrema dreaptă a acestei imagini.*

## Antrenarea modelelor NER

Deoarece un model NER este, în esență, un model de clasificare a tokenurilor, putem folosi pentru această sarcină RNN-urile pe care le cunoaștem deja. În acest caz, fiecare bloc al rețelei recurente returnează un ID de etichetă. Caietul [TensorFlow](NER-TF.ipynb) arată cum se antrenează un LSTM pentru clasificarea tokenurilor.

### Ajustarea fină a unui transformator preantrenat

LSTM-urile sunt un bun punct de plecare, dar, în practică, majoritatea sistemelor NER moderne ajustează fin un transformator preantrenat, precum [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (consultați [lecțiile anterioare](../18-Transformers/README.md)). Modelul preantrenat „cunoaște” deja multe lucruri despre limbă, așa că sunt suficiente un set de date etichetate relativ mic și o cantitate modestă de antrenare. Pașii sunt:

1. Alegeți un model preantrenat și adăugați deasupra un strat mic de clasificare pentru **fiecare** vector de ieșire al tokenului (din biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) aceasta este `AutoModelForTokenClassification`). Numărul claselor de ieșire este `2 * (number of entity types) + 1`: o clasă `B-` și câte o clasă `I-` pentru fiecare tip de entitate, plus `O`.
2. Convertiți setul de date în cuvinte cu etichete BIO și tokenizați-l cu tokenizerul modelului preantrenat (mai multe despre acest subiect în secțiunea următoare).
3. Antrenați modelul folosind pierderea obișnuită de entropie încrucișată, calculată pentru fiecare token, cu o rată de învățare mică (în jur de `2e-5` până la `5e-5`) pentru câteva epoci.
4. Evaluați modelul folosind metrici la nivel de entitate (consultați mai jos) pe un set păstrat separat și rulați-l pe propriile propoziții.

### Tokenuri subcuvânt și alinierea etichetelor

Există o complicație practică. Modelele Transformer nu lucrează cu cuvinte întregi, ci cu **tokenuri subcuvânt**: un cuvânt rar este împărțit în mai multe părți, iar în propoziție se adaugă tokenuri speciale, precum `[CLS]` și `[SEP]` . Drept urmare, numărul tokenurilor nu mai corespunde numărului etichetelor la nivel de cuvânt! De exemplu, un tokenizer BERT de uz general împarte cuvântul `Tricuspid` în `Tri`, `##cus` iar `##pid` (prefixul marchează continuarea unui cuvânt `##` , așa că trebuie să decidem ce să facem cu eticheta unică)care aparține acelui cuvânt. `B-DIS` Tokenizerul ne ajută în acest sens: poate indica din ce cuvânt original provine fiecare token

în (`word_ids()` tokenizatoarele Hugging Face). Cea mai obișnuită strategie este:

* atribuim eticheta cuvântului **primului** token subcuvânt;
* atribuim valoarea specială `-100` tuturor celorlalte tokenuri (tokenurilor speciale și fragmentelor de continuare). Aceasta este valoarea pe care funcția de pierdere cu entropie încrucișată din PyTorch o ignoră în mod implicit, astfel încât aceste poziții nu contribuie la pierderea de antrenare și sunt omise în timpul evaluării.

Token | Cuvânt | Etichetă utilizată la antrenare
------|------|------------------------
[CLS] | *(special)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(special)* | -100

O altă opțiune este să etichetăm toate fragmentele cuvântului, schimbând `B-DIS` în `I-DIS` pentru fragmentele de continuare. Indiferent de varianta aleasă, în momentul predicției citiți eticheta primului token subcuvânt ca etichetă a întregului cuvânt. Caietul [cu exemplul](NER-PyTorch.ipynb) arată cum se implementează practic această aliniere.

## Evaluarea modelelor NER

Cum aflăm dacă un model NER este bun? Prima idee este să măsurăm **acuratețea tokenurilor**: , adică procentul tokenurilor cu eticheta corectă. Din păcate, această valoare este foarte înșelătoare, deoarece în majoritatea textelor covârșitoarea majoritate a tokenurilor sunt `O` (în popularul set de date CoNLL-2003, procentul depășește 80%). Un „model” care ar prezice întotdeauna `O` ar obține o acuratețe ridicată fără să găsească vreo entitate!

Ceea ce ne interesează cu adevărat este dacă am găsit entități **întregi**. În **evaluarea** la nivel de entitate, o entitate prezisă este considerată corectă numai dacă atât limitele ei *cât* și tipul ei coincid exact cu o entitate reală de (referință) . Apoi putem număra:

* **Adevărate pozitive (TP)**: entități prezise care coincid exact cu o entitate de referință;
* **False pozitive (FP)**: entități prezise care nu coincid cu nicio entitate de referință;
* **False negative (FN)**: entități de referință pe care modelul nu le-a găsit.

Din acestea calculăm **precizia** = TP / (TP + FP) (câte dintre entitățile găsite sunt corecte), **rata de regăsire** = TP / (TP + FN) (câte dintre entitățile reale au fost găsite), precum și **F1**, , media lor armonică: 2 × * precizie * rata de regăsire / (precizie + rată de regăsire).

Să vedem cum funcționează pe o propoziție scurtă:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Referință | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Prezis | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Modelul etichetează corect 7 din 9 tokenuri (78% acuratețe la nivel de token). Entitățile de referință sunt `Barack Obama` (PER), `Honolulu` (LOC) și `Hawaii` (LOC). Modelul a găsit `Obama` (PER), `Honolulu` și `Hawaii`. Doar ultimele două coincid exact, deci TP = 2, FP = 1 (`Obama`, limită greșită), FN = 1 (`Barack Obama`), iar precizia = rata de regăsire = F1 = 2/3 ≈ 0,67. O limită chiar și puțin greșită este considerată o omisiune completă, motiv pentru care scorurile la nivel de entitate sunt de obicei mai mici decât acuratețea tokenurilor – și mult mai realiste.

Nu trebuie să implementați acest lucru de la zero: biblioteca [`seqeval`](https://github.com/chakki-works/seqeval) calculează precizia, rata de regăsire și F1 la nivel de entitate din liste de etichete BIO, atât pentru fiecare tip de entitate, cât și per total:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Dacă aveți mai multe tipuri de entități, puteți calcula media scorurilor pentru fiecare tip în moduri diferite (*micro* media însumează toate entitățile; *macro* media acordă aceeași pondere fiecărui tip). La care dintre ele v-ați uita dacă un tip rar de entitate ar fi deosebit de important pentru aplicația dumneavoastră?

## ✍️ Caiete cu exemple: NER

Continuați să învățați folosind următoarele caiete:

* [NER cu TensorFlow](NER-TF.ipynb)
* [NER cu PyTorch și Transformers](NER-PyTorch.ipynb) - ajustarea fină a unui transformer preantrenat de dimensiuni mici (DistilBERT) pe un subset din CoNLL-2003

Pentru notebook-ul PyTorch, folosiți Python 3.11 sau 3.12 într-un mediu separat de lecțiile TensorFlow. Din acest dosar, creați un mediu cu `python -m venv .venv` (verificați `python --version` mai întâi). Instalați pachetele lecției folosind comanda corespunzătoare sistemului dvs. de operare:

| Sistem de operare | Comanda de instalare |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS sau Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Deschideți notebook-ul în VS Code sau în instalarea Jupyter pe care o folosiți deja și selectați nucleul acestui `.venv` mediu. Păstrați directorul de lucru al notebook-ului în dosarul acestei lecții. Prima celulă a notebook-ului execută și `%pip install -r requirements.txt`; nu există instalări ascunse, fără versiuni fixate. Este necesară o conexiune la internet pentru descărcarea inițială a pachetelor, setului de date și modelului. Experimentul implicit folosește 2.000 de propoziții pentru antrenare timp de 3 epoci și câte 500 de propoziții pentru validare și testare.

Această lecție fixează împreună versiunile NumPy 2 și PyArrow, deoarece versiunile curente PyArrow necesită NumPy 2. Nu instalați această combinație peste mediul Gensim al cursului, care necesită NumPy 1.

**EXECUTED-FULL, 2026-12-12:** toate cele 17 celule de cod au fost executate cu setările implicite în Linux Docker pe un CPU, folosind Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 și PyArrow 26.0.1. Notebook-ul a durat 630.29 secunde (aproximativ 10,5 minute), cu două fire de calcul și o limită de patru procesoare pentru container. Precizia entităților la validare/rata de regăsire/F1 a fost de 0.860/0.868/0.864; F1 pentru entități la testare a fost de 0.829. Acuratețea tokenurilor la validare a fost de 97,7%, față de 83,6% dacă se prezice întotdeauna `O`. Acestea sunt rezultatele unei singure rulări cu seed fixat, nu scoruri garantate și nici un benchmark hardware. Exemplul cu propoziția personalizată a clasificat în continuare greșit `Eiffel Tower` ca organizație.

Din rădăcina depozitului, executați testele de regresie pentru decodor cu `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** toate cele patru teste au trecut în același mediu, verificând atât fragmentul de cod al acestei lecții, cât și notebook-ul în raport cu `seqeval`. Pentru a repeta execuția completă a notebook-ului și a obține o copie cu rezultatele execuției și un raport JSON, folosiți [instrumentul de testare a notebook-urilor](../../../etc/notebook-tests/README.md); dependențele sale de execuție sunt separate de cerințele acestei lecții. Antrenarea nativă pe Windows, macOS și GPU **NU A FOST RULATĂ**: această verificare a folosit doar Linux Docker pe CPU. Notebook-ul TensorFlow și variantele opționale ale provocării nu au fost modificate sau rulate din nou.

**Verificarea modelului cu ponderi deschise, 2026-12-12.** Atât modelul, cât și tokenizerul se încarcă `distilbert/distilbert-base-cased` la revizia `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, folosind ponderi safetensors. Documentația [fișei modelului fixate de editor](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) și [actuală pentru Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) descrie suportul pentru clasificarea tokenurilor. Editorul nu oferă date de depreciere sau retragere, așadar datele privind ciclul de viață și disponibilitatea timp de șase luni sunt **NEVERIFICATE**. Acesta este un exercițiu local, nu o aprobare a ciclului de viață al unui model găzduit. Setul de date este, de asemenea, fixat la revizia `3a0c0677d3177b6122fceed3239dda7a5de6a514`; consultați [fișa setului de date și licența](https://huggingface.co/datasets/tomaarsen/conll2003) înainte de alte utilizări.

> **Setul de date.** `NER-TF.ipynb` este folosit pentru antrenare din Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Fișierul `ner_dataset.csv` nu se află în acest depozit: descărcați-l de pe Kaggle și plasați-l lângă notebook înainte de a-l rula.

## Concluzie

Un model NER este un **model de clasificare a tokenurilor**, ceea ce înseamnă că poate fi folosit pentru clasificarea tokenurilor. Aceasta este o sarcină foarte frecventă în NLP, care ajută la recunoașterea unor entități specifice din text, precum locuri, nume, date și altele.

## 🚀 Provocare

Rezolvați tema de mai jos pentru a antrena un model de recunoaștere a entităților numite pentru termeni medicali, apoi încercați-l pe un alt set de date.

## [Chestionar de după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Recapitulare și studiu individual

Citiți articolul de pe blog [Eficacitatea remarcabilă a rețelelor neuronale recurente](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) și parcurgeți secțiunea Lecturi suplimentare din articol pentru a vă aprofunda cunoștințele.

## [Temă](lab/README.md)

În tema acestei lecții, va trebui să antrenați un model de recunoaștere a entităților medicale. Puteți începe prin a antrena un model LSTM, așa cum este descris în această lecție, apoi puteți continua cu modelul transformer BERT. Citiți [instrucțiunile](lab/README.md) pentru toate detaliile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->