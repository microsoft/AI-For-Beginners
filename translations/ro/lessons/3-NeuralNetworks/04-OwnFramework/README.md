# Introducere în rețelele neuronale. Perceptron cu mai multe straturi

În secțiunea anterioară, ați învățat despre cel mai simplu model de rețea neuronală — perceptronul cu un singur strat, un model liniar de clasificare în două clase.

În această secțiune vom extinde acest model într-un cadru mai flexibil, care ne va permite să:

* să efectuăm **clasificarea multiclasa** pe lângă clasificarea în două clase
* să rezolvăm **probleme de regresie** pe lângă clasificare
* să separăm clase care nu sunt separabile liniar

De asemenea, ne vom dezvolta propriul cadru modular în Python, care ne va permite să construim diferite arhitecturi de rețele neuronale.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizarea învățării automate

Să începem prin a formaliza problema învățării automate. Să presupunem că avem un set de date de antrenare **X** cu etichetele **Y**, și că trebuie să construim un model *f* care să facă predicții cât mai precise. Calitatea predicțiilor este măsurată cu ajutorul **funcției de pierdere** &lagran;. Se folosesc frecvent următoarele funcții de pierdere:

* Pentru o problemă de regresie, când trebuie să prezicem un număr, putem folosi **eroarea absolută** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, sau **eroarea pătratică** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pentru clasificare, putem măsura **pierderea 0-1**, proporția predicțiilor incorecte. În clasificarea obișnuită cu o singură etichetă, aceasta este egală cu 1 minus acuratețea. Pentru antrenarea prin coborâre de gradient, se folosește de obicei o funcție de pierdere derivabilă, precum **pierderea logistică** .

Pentru perceptronul cu un singur strat, funcția *f* a fost definită ca funcție liniară *f(x)=wx+b* (unde *w* este matricea ponderilor, *x* este vectorul caracteristicilor de intrare, iar *b* este vectorul de bias). Pentru diferite arhitecturi de rețele neuronale, această funcție poate avea o formă mai complexă.

> În cazul clasificării, este adesea de dorit ca ieșirea rețelei să reprezinte probabilitățile claselor corespunzătoare. Pentru a converti numere arbitrare în probabilități (de exemplu, pentru a normaliza ieșirea), folosim adesea funcția **softmax** ; iar funcția &sigma;, iar funcția *f* devine *f(x)=&sigma;(wx+b)*

În definiția lui *f* de mai sus, *w* și *b* se numesc **parametri** &theta;=⟨*w,b*⟩. Având setul de date ⟨**X**,**Y**⟩, putem calcula eroarea totală pentru întregul set de date ca funcție de parametri &theta;.

> ✅ **Scopul antrenării unei rețele neuronale este de a minimiza eroarea prin modificarea parametrilor &theta;**

## Optimizarea prin coborâre de gradient

Există o metodă bine-cunoscută de optimizare a funcțiilor, numită **coborâre de gradient**. Ideea este că putem calcula o derivată (numită, în cazul multidimensional, **gradient**) al funcției de pierdere în raport cu parametrii și putem modifica parametrii astfel încât eroarea să scadă. Acest lucru poate fi formalizat astfel:

* Inițializați parametrii cu valori aleatoare pentru w<sup>(0)</sup>, b<sup>(0)</sup>
* Repetați de multe ori pasul următor:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

În timpul antrenării, pașii de optimizare ar trebui calculați ținând cont de întregul set de date (amintiți-vă că pierderea se calculează ca sumă pentru toate exemplele de antrenare). Totuși, în practică folosim porțiuni mici din setul de date, numite **mini-loturi**, și calculăm gradienții pe baza unui subset de date. Deoarece subsetul este ales aleatoriu de fiecare dată, această metodă se numește **coborâre stocastică de gradient** (SGD).

## Perceptroni cu mai multe straturi și propagarea înapoi

Așa cum am văzut mai sus, o rețea cu un singur strat poate clasifica clase separabile liniar. Pentru a construi un model mai expresiv, putem combina mai multe straturi ale rețelei. Din punct de vedere matematic, aceasta ar însemna că funcția *f* ar avea o formă mai complexă și ar fi calculată în mai mulți pași:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aici, &alpha; este o **funcție de activare neliniară**, &sigma; este o funcție softmax, iar parametrii sunt &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmul de coborâre de gradient ar rămâne același, însă calcularea gradienților ar fi mai dificilă. Folosind regula de derivare a funcțiilor compuse, putem calcula derivatele astfel:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Regula de derivare a funcțiilor compuse este folosită pentru a calcula derivatele funcției de pierdere în raport cu parametrii.

Observați că partea din extrema stângă a tuturor acestor expresii este aceeași; astfel, putem calcula eficient derivatele pornind de la funcția de pierdere și mergând „înapoi” prin graful de calcul. Acest calcul al gradientului se numește **propagare înapoi**, sau „backprop”; apoi, un optimizator precum coborârea de gradient folosește gradienții pentru a actualiza parametrii.

<img alt="compute graph" src="../../../../../translated_images/ro/ComputeGraphGrad.4626252c0de03507.webp"/>

> Imagine realizată de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vom trata propagarea înapoi mult mai detaliat în exemplul din notebook-ul nostru.  

## Concluzie

În această lecție, ne-am construit propria bibliotecă de rețele neuronale și am folosit-o pentru o sarcină simplă de clasificare bidimensională.

## 🚀 Provocare

În notebook-ul aferent, veți implementa propriul cadru pentru construirea și antrenarea perceptronilor cu mai multe straturi. Veți putea vedea în detaliu cum funcționează rețelele neuronale moderne.

Continuați cu notebook-ul [OwnFramework](OwnFramework.ipynb) și parcurgeți-l.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Recapitulare și studiu individual

Propagarea înapoi este un algoritm frecvent folosit în AI și ML, care merită studiat [mai detaliat](https://wikipedia.org/wiki/Backpropagation)

## [Temă](lab/README.md)

În acest laborator, vi se cere să folosiți cadrul pe care l-ați construit în această lecție pentru a rezolva problema clasificării cifrelor scrise de mână din setul MNIST.

* [Instrucțiuni](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->