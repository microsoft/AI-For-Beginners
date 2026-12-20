# Introduzione alle reti neurali. Percettrone multistrato

Nella sezione precedente hai imparato a conoscere il modello di rete neurale più semplice: il percettrone a un solo strato, un modello lineare di classificazione a due classi.

In questa sezione estenderemo questo modello in un framework più flessibile, che ci consentirà di:

* eseguire **classificazione multiclasse** oltre alla classificazione a due classi
* risolvere **problemi di regressione** oltre alla classificazione
* separare classi che non sono linearmente separabili

Svilupperemo inoltre un nostro framework modulare in Python che ci consentirà di costruire diverse architetture di reti neurali.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizzazione dell'apprendimento automatico

Iniziamo formalizzando il problema dell'apprendimento automatico. Supponiamo di avere un dataset di addestramento **X** con etichette **Y**, e di dover costruire un modello *f* che effettui previsioni il più accurate possibile. La qualità delle previsioni viene misurata dalla **funzione di perdita** &lagran;. Le seguenti funzioni di perdita sono spesso utilizzate:

* Per un problema di regressione, in cui dobbiamo prevedere un numero, possiamo usare l' **errore assoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, oppure l' **errore quadratico** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Per la classificazione, possiamo misurare la **perdita 0-1**, frazione di previsioni errate. Nella classificazione ordinaria a etichetta singola, equivale a uno meno l'accuratezza. Per l'addestramento con la discesa del gradiente, si usa comunemente una funzione di perdita differenziabile, come la **perdita logistica** al suo posto.

Per il percettrone a un solo strato, la funzione *f* era definita come una funzione lineare *f(x)=wx+b* (dove *w* è la matrice dei pesi, *x* è il vettore delle caratteristiche di input e *b* è il vettore dei bias). Per architetture di reti neurali diverse, questa funzione può avere una forma più complessa.

> Nel caso della classificazione, spesso è auspicabile ottenere in uscita dalla rete le probabilità delle classi corrispondenti. Per convertire numeri arbitrari in probabilità ((ad esempio, per normalizzare l'output)), spesso utilizziamo la funzione **softmax** , e la funzione &sigma;f *diventa* f *x(wx+b)=&sigma;(Nella definizione di)*

f *qui sopra,* w *e* b *sono chiamati* parametri **w,b** &theta;=⟨*Dato il dataset*⟩. X ⟨**Y**,**possiamo calcolare l'errore complessivo sull'intero dataset in funzione dei parametri**⟩, L'obiettivo dell'addestramento di una rete neurale è minimizzare l'errore modificando i parametri &theta;.

> ✅ **Ottimizzazione con discesa del gradiente &theta;**

## Esiste un noto metodo di ottimizzazione delle funzioni chiamato

discesa del gradiente **L'idea è che possiamo calcolare una derivata**. detta, nel caso multidimensionale, (gradiente **della funzione di perdita rispetto ai parametri e modificarli in modo da ridurre l'errore. Possiamo formalizzare il procedimento come segue:**) Inizializzare i parametri con alcuni valori casuali w

* , b<sup>(0)</sup>Ripetere più volte il passaggio seguente:<sup>(0)</sup>
* w
    - i+1<sup>(= w)</sup> i<sup>(w)</sup>-&eta;&part;&lagran;/&part;b
    - i+1<sup>(= b)</sup> i<sup>(b)</sup>-&eta;&part;&lagran;/&part;Durante l'addestramento, si suppone che i passaggi di ottimizzazione vengano calcolati considerando l'intero dataset

(ricorda che la perdita è calcolata come somma su tutti i campioni di addestramento) (. Tuttavia, nella pratica prendiamo piccole porzioni del dataset chiamate)minibatch **e calcoliamo i gradienti sulla base di un sottoinsieme dei dati. Poiché ogni volta il sottoinsieme viene selezionato casualmente, questo metodo è chiamato**, discesa stocastica del gradiente **SGD** (Percettroni multistrato e backpropagation).

## Una rete a un solo strato, come abbiamo visto sopra, è in grado di classificare classi linearmente separabili. Per costruire un modello più ricco, possiamo combinare più strati della rete. Matematicamente, ciò significherebbe che la funzione

f *avrebbe una forma più complessa e verrebbe calcolata in più passaggi:* z
* =w<sub>1</sub>x+b<sub>1</sub>z<sub>1</sub>
* =w<sub>2</sub>z<sub>2</sub>&alpha;(+b<sub>1</sub>)f =<sub>2</sub>
* z &sigma;(Qui,<sub>2</sub>)

è una &alpha; funzione di attivazione non lineare **è una funzione softmax e i parametri**, &sigma; w &theta;=<*,b<sub>1</sub>,w<sub>1</sub>,b<sub>2</sub>L'algoritmo di discesa del gradiente rimarrebbe lo stesso, ma sarebbe più difficile calcolare i gradienti. Data la regola della derivazione delle funzioni composte, possiamo calcolare le derivate come segue:<sub>2</sub>*>.

w

* &part;&lagran;/&part;z<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;w<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;z<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;w<sub>1</sub>/&part;✅ La regola della derivazione delle funzioni composte viene utilizzata per calcolare le derivate della funzione di perdita rispetto ai parametri.<sub>1</sub>)

> Si noti che la parte più a sinistra di tutte queste espressioni è la stessa e quindi possiamo calcolare efficacemente le derivate partendo dalla funzione di perdita e procedendo "all'indietro" nel grafo computazionale. Questo calcolo del gradiente è chiamato

retropropagazione **o "backprop"; un ottimizzatore come la discesa del gradiente utilizza quindi i gradienti per aggiornare i parametri.**, Immagine di

<img alt="compute graph" src="../../../../../translated_images/it/ComputeGraphGrad.4626252c0de03507.webp"/>

> Dmitry Soshnikov [✅ Approfondiremo la backprop nel nostro esempio nel notebook.](http://soshnikov.com)

> Conclusione  

## In questa lezione abbiamo creato la nostra libreria di reti neurali e l'abbiamo utilizzata per un semplice compito di classificazione bidimensionale.

🚀 Sfida

## Nel notebook allegato implementerai il tuo framework per costruire e addestrare percettroni multistrato. Potrai vedere nel dettaglio come funzionano le moderne reti neurali.

Vai al

OwnFramework [notebook e svolgi gli esercizi.](OwnFramework.ipynb) Quiz post-lezione

## [Ripasso e studio autonomo](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## La backpropagation è un algoritmo comunemente utilizzato nell'IA e nel ML, che vale la pena studiare

più nel dettaglio [Compito](https://wikipedia.org/wiki/Backpropagation)

## [In questo laboratorio ti viene chiesto di utilizzare il framework che hai costruito in questa lezione per risolvere il problema di classificazione delle cifre manoscritte MNIST.](lab/README.md)

Istruzioni

* [Notebook](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->