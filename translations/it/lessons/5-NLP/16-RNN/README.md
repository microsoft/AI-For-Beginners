# Reti neurali ricorrenti

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Nelle sezioni precedenti abbiamo utilizzato rappresentazioni semantiche ricche del testo e un semplice classificatore lineare applicato agli embedding. Questa architettura cattura il significato complessivo delle parole in una frase, ma non tiene conto dell’ **ordine** delle parole, perché l’operazione di aggregazione applicata agli embedding rimuoveva questa informazione dal testo originale. Poiché questi modelli non sono in grado di modellare l’ordine delle parole, non possono risolvere compiti più complessi o ambigui, come la generazione di testo o la risposta a domande.

Per cogliere il significato di una sequenza di testo, dobbiamo usare un’altra architettura di rete neurale, chiamata **rete neurale ricorrente**, o RNN. Nelle RNN, facciamo passare la frase attraverso la rete un simbolo alla volta, e la rete produce uno **stato**, che poi passiamo nuovamente alla rete insieme al simbolo successivo.

![RNN](../../../../../translated_images/it/rnn.27f5c29c53d727b5.webp)

> Immagine dell’autore

Data la sequenza di token in ingresso X<sub>0</sub>,...,X<sub>n</sub>, la RNN crea una sequenza di blocchi di rete neurale e addestra la sequenza end-to-end usando la backpropagation. Ogni blocco della rete riceve una coppia (X<sub>i</sub>,S<sub>i</sub>) in ingresso e produce S<sub>i+1</sub> come risultato. Lo stato finale S<sub>n</sub> o (l’output Y<sub>n</sub>) viene inviato a un classificatore lineare per produrre il risultato. Tutti i blocchi della rete condividono gli stessi pesi e vengono addestrati end-to-end con un unico passaggio di backpropagation.

Poiché i vettori di stato S<sub>0</sub>,...,S<sub>n</sub> vengono propagati attraverso la rete, questa è in grado di apprendere le dipendenze sequenziali tra le parole. Per esempio, quando la parola *non* compare in un punto qualsiasi della sequenza, la rete può imparare a negare determinati elementi del vettore di stato, ottenendo così una negazione.

> ✅ Poiché i pesi di tutti i blocchi RNN nell’immagine qui sopra sono condivisi, la stessa immagine può essere rappresentata da un unico blocco (a destra) con un ciclo di feedback ricorrente, che riporta lo stato di output della rete al suo input.

## Anatomia di una cella RNN

Vediamo come è organizzata una semplice cella RNN. Accetta lo stato precedente S<sub>i-1</sub> e il simbolo corrente X<sub>i</sub> come input e deve produrre lo stato di output S<sub>i</sub> (e, talvolta, ci interessa anche un altro output Y<sub>i</sub>, come nel caso delle reti generative).

Una semplice cella RNN contiene due matrici dei pesi: una trasforma un simbolo di input (chiamiamola W)e l’altra trasforma uno stato di input (H). In questo caso, l’output della rete si calcola come &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), dove &sigma; è la funzione di attivazione e b è un bias aggiuntivo.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/it/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Immagine dell’autore

In molti casi, i token di input passano attraverso il livello di embedding prima di entrare nella RNN, per ridurne la dimensionalità. In questo caso, se la dimensione dei vettori di input è *emb_size*, e quella del vettore di stato è *hid_size* - la dimensione di W è *emb_size*&times;*hid_size*, e la dimensione di H è *hid_size*&times;*hid_size*.

## Memoria a lungo e breve termine (LSTM)

Uno dei problemi principali delle RNN classiche è il cosiddetto problema dei **gradienti evanescenti** . Poiché le RNN vengono addestrate end-to-end con un unico passaggio di backpropagation, è difficile propagare l’errore fino ai primi livelli della rete e, di conseguenza, la rete non riesce ad apprendere le relazioni tra token distanti. Un modo per evitare questo problema consiste nell’introdurre una **gestione esplicita dello stato** tramite i cosiddetti **gate**. Esistono due architetture ben note di questo tipo: **Memoria a lungo e breve termine** (LSTM) e **Unità di gate ricorrente** (GRU).

![Immagine di esempio di una cella di memoria a lungo e breve termine](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Fonte dell’immagine da definire

La rete LSTM è organizzata in modo simile a una RNN, ma da un livello all’altro vengono propagati due stati: lo stato effettivo C e il vettore nascosto H. In ogni unità, il vettore nascosto H<sub>i</sub> viene concatenato con l’input X<sub>i</sub>e insieme controllano cosa accade allo stato C tramite i **gate**. Ogni gate è una rete neurale con attivazione sigmoide e (output nell’intervallo [0,1]), che può essere considerata una maschera a livello di bit quando viene moltiplicata per il vettore di stato. Nell’immagine qui sopra, da sinistra a destra, sono presenti i seguenti gate (da sinistra a destra nell’immagine qui sopra):

* Il **gate di dimenticanza** riceve un vettore nascosto e determina quali componenti del vettore C dobbiamo dimenticare e quali mantenere.
* Il **gate di input** preleva alcune informazioni dai vettori di input e nascosto e le inserisce nello stato.
* Il **gate di output** trasforma lo stato tramite un livello lineare con attivazione *tanh* , quindi seleziona alcune delle sue componenti usando un vettore nascosto H<sub>i</sub> per produrre un nuovo stato C<sub>i+1</sub>.

Le componenti dello stato C possono essere considerate come flag che si possono attivare e disattivare. Per esempio, quando incontriamo un nome *Alice* nella sequenza, possiamo supporre che si riferisca a un personaggio femminile e attivare nello stato il flag che indica la presenza di un nome femminile nella frase. Quando incontriamo poi espressioni come *e Tom*, attiveremo il flag che indica la presenza di un nome plurale. Manipolando lo stato, possiamo quindi tenere traccia delle proprietà grammaticali delle parti della frase.

> ✅ Un’ottima risorsa per comprendere il funzionamento interno delle LSTM è questo eccellente articolo [Comprendere le reti LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) di Christopher Olah.

## RNN bidirezionali e multilivello

Abbiamo parlato di reti ricorrenti che operano in una sola direzione, dall’inizio alla fine di una sequenza. È naturale, perché ricorda il modo in cui leggiamo e ascoltiamo il parlato. Tuttavia, poiché in molti casi pratici abbiamo accesso casuale alla sequenza di input, può essere utile eseguire il calcolo ricorrente in entrambe le direzioni. Queste reti sono dette **bidirezionali** RNN. Quando si lavora con una rete bidirezionale, servono due vettori di stato nascosto, uno per ciascuna direzione.

Una rete ricorrente, unidirezionale o bidirezionale, cattura determinati schemi all’interno di una sequenza e può memorizzarli in un vettore di stato o passarli all’output. Come nel caso delle reti convoluzionali, possiamo aggiungere un altro livello ricorrente sopra il primo per catturare schemi di livello superiore e costruire a partire dagli schemi di basso livello estratti dal primo livello. Questo ci porta al concetto di **RNN multilivello** composta da due o più reti ricorrenti, in cui l’output del livello precedente viene passato al livello successivo come input.

![Immagine di una RNN LSTM multilivello](../../../../../translated_images/it/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Immagine tratta da [questo splendido articolo](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) di Fernando López*

## ✍️ Esercizi: embedding

Prosegui il tuo apprendimento con i seguenti notebook:

* [RNN con PyTorch](RNNPyTorch.ipynb)
* [RNN con TensorFlow](RNNTF.ipynb)

## Conclusione

In questa unità abbiamo visto che le RNN possono essere utilizzate per classificare sequenze, ma in realtà sono in grado di svolgere molti altri compiti, come la generazione di testo, la traduzione automatica e altro ancora. Esamineremo questi compiti nella prossima unità.

## 🚀 Sfida

Leggi alcuni articoli sulle LSTM e rifletti sulle loro applicazioni:

- [Memoria a lungo e breve termine a griglia](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Mostrare, prestare attenzione e raccontare: didascalie neurali per immagini
con generazione tramite attenzione visiva](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Ripasso e studio autonomo

- [Comprendere le reti LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) di Christopher Olah.

## [Compito: notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->