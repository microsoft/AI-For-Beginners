# Introduzione alle reti neurali. Percettrone multistrato

Nella sezione precedente hai imparato il modello di rete neurale più semplice: il percettrone a un solo strato, un modello lineare di classificazione a due classi.

In questa sezione estenderemo questo modello in un framework più flessibile, che ci consentirà di:

* eseguire **classificazioni multiclasse** oltre alla classificazione a due classi
* risolvere **problemi di regressione** oltre ai problemi di classificazione
* separare classi che non sono separabili linearmente

Svilupperemo inoltre un nostro framework modulare in Python, che ci consentirà di creare diverse architetture di reti neurali.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizzazione del machine learning

Iniziamo formalizzando il problema del machine learning. Supponiamo di avere un dataset di addestramento **X** con etichette **Y**, e di dover costruire un modello *f* che produca le previsioni più accurate possibile. La qualità delle previsioni è misurata dalla **funzione di perdita** &lagran;. Le seguenti funzioni di perdita sono spesso utilizzate:

* Per i problemi di regressione, in cui dobbiamo prevedere un numero, possiamo usare l' **errore assoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, oppure l' **errore quadratico** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Per la classificazione usiamo la **perdita 0-1** (che è essenzialmente equivalente all' **accuratezza** del modello), oppure la **perdita logistica**.

Per il percettrone a un solo strato, la funzione *f* era definita come una funzione lineare *f(x)=wx+b* (dove *w* è la matrice dei pesi, *x* è il vettore delle caratteristiche di input e *b* è il vettore dei bias). Per le diverse architetture di reti neurali, questa funzione può assumere una forma più complessa.

> Nel caso della classificazione, spesso è preferibile ottenere come output della rete le probabilità delle classi corrispondenti. Per convertire numeri arbitrari in probabilità (ad esempio, per normalizzare l'output), spesso usiamo la funzione **softmax** e la funzione &sigma;f *diventa* f *x(wx+b)=&sigma;(Nella definizione di)*

f *qui sopra,* w *e* b *sono chiamati* parametri **w,b** &theta;=⟨*Dato il dataset*⟩. X ⟨**Y**,**possiamo calcolare un errore complessivo sull'intero dataset come funzione dei parametri**⟩, L'obiettivo dell'addestramento di una rete neurale è minimizzare l'errore modificando i parametri &theta;.

> ✅ **L'obiettivo dell'addestramento di una rete neurale è minimizzare l'errore modificando i parametri &theta;**

## Ottimizzazione con discesa del gradiente

Esiste un noto metodo di ottimizzazione delle funzioni chiamato **discesa del gradiente**. L'idea è che possiamo calcolare una derivata (chiamata **gradiente**) nel caso multidimensionale, della funzione di perdita rispetto ai parametri e modificarli in modo tale da ridurre l'errore. Possiamo formalizzare il procedimento come segue:

* Inizializza i parametri con alcuni valori casuali w<sup>(0)</sup>, b<sup>(0)</sup>
* Ripeti molte volte il seguente passaggio:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante l'addestramento, i passaggi di ottimizzazione dovrebbero essere calcolati considerando l'intero dataset (ricorda che la perdita si calcola come somma su tutti i campioni di addestramento). Tuttavia, nella pratica usiamo piccole porzioni del dataset chiamate **minibatch**, e calcoliamo i gradienti in base a un sottoinsieme di dati. Poiché ogni volta il sottoinsieme viene scelto casualmente, questo metodo è chiamato **discesa stocastica del gradiente** (SGD).

## Percettroni multistrato e backpropagation

Come abbiamo visto sopra, una rete a un solo strato è in grado di classificare classi separabili linearmente. Per costruire un modello più articolato, possiamo combinare più strati della rete. Dal punto di vista matematico, ciò significa che la funzione *f* assumerebbe una forma più complessa e verrebbe calcolata in più passaggi:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Qui, &alpha; è una **funzione di attivazione non lineare**, &sigma; è una funzione softmax e i parametri sono &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

L'algoritmo di discesa del gradiente rimarrebbe invariato, ma sarebbe più difficile calcolare i gradienti. Applicando la regola della derivazione a catena, possiamo calcolare le derivate come segue:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ La regola della derivazione a catena viene usata per calcolare le derivate della funzione di perdita rispetto ai parametri.

Nota che la parte più a sinistra di tutte queste espressioni è uguale; possiamo quindi calcolare efficacemente le derivate partendo dalla funzione di perdita e procedendo "a ritroso" lungo il grafo computazionale. Per questo il metodo di addestramento di un percettrone multistrato è chiamato **backpropagation**, o «backprop».

<img alt="compute graph" src="../../../../../translated_images/it/ComputeGraphGrad.4626252c0de03507.webp"/>

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Approfondiremo molto meglio la backprop nel nostro esempio in notebook.  

## Conclusione

In questa lezione abbiamo creato una nostra libreria per reti neurali e l'abbiamo usata per un semplice compito di classificazione bidimensionale.

## 🚀 Sfida

Nel notebook allegato implementerai un tuo framework per creare e addestrare percettroni multistrato. Potrai vedere nel dettaglio come funzionano le moderne reti neurali.

Passa al [OwnFramework](OwnFramework.ipynb) notebook e svolgi gli esercizi.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Ripasso e studio autonomo

La backpropagation è un algoritmo comunemente usato nell'IA e nel ML, che vale la pena studiare [più approfonditamente](https://wikipedia.org/wiki/Backpropagation)

## [Compito](lab/README.md)

In questo laboratorio ti viene chiesto di usare il framework realizzato in questa lezione per risolvere il problema della classificazione delle cifre manoscritte MNIST.

* [Istruzioni](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->