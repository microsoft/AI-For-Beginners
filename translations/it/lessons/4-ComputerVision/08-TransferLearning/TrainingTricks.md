# Trucchi per l'addestramento del deep learning

Man mano che le reti neurali diventano più profonde, il loro addestramento diventa sempre più difficile. Un problema importante è il cosiddetto [gradiente evanescente](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) oppure [gradiente esplosivo](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Questo post](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) offre una buona introduzione a questi problemi.

Per rendere più efficiente l'addestramento delle reti profonde, è possibile usare alcune tecniche.

## Mantenere i valori entro un intervallo ragionevole

Per rendere più stabili i calcoli numerici, vogliamo assicurarci che tutti i valori all'interno della rete neurale rientrino in una scala ragionevole, in genere [-1..1] oppure [0..1]. Non è un requisito molto rigido, ma la natura dei calcoli in virgola mobile è tale che valori di ordini di grandezza diversi non possono essere manipolati insieme con precisione. Per esempio, se sommiamo 10<sup>-10</sup> e 10<sup>10</sup>, probabilmente otterremo 10<sup>10</sup>, perché il valore più piccolo verrebbe «convertito» allo stesso ordine di grandezza di quello più grande, facendo così perdere la mantissa.

La maggior parte delle funzioni di attivazione presenta non linearità intorno a [-1..1], quindi ha senso scalare tutti i dati di input in modo che rientrino nell'intervallo [-1..1] oppure [0..1] .

## Inizializzazione dei pesi

Idealmente, vogliamo che i valori rimangano nello stesso intervallo dopo aver attraversato i livelli della rete. È quindi importante inizializzare i pesi in modo da preservare la distribuzione dei valori.

La distribuzione normale **N(0,1)** non è una buona idea, perché se abbiamo *n* input, la deviazione standard dell'output sarebbe *&radic;n*, e i valori probabilmente uscirebbero dall'intervallo [0..1] .

Spesso si usano le seguenti inizializzazioni:

 * Distribuzione uniforme -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garantisce che, per input con media zero e deviazione standard pari a 1, la stessa media/e la stessa deviazione standard rimangano
 * **N(0,&radic;2/(n_in+n_out))** -- la cosiddetta **inizializzazione Xavier** (`glorot`), che aiuta a mantenere i segnali nell'intervallo durante sia la propagazione in avanti sia quella all'indietro

## Normalizzazione batch

Anche con un'inizializzazione dei pesi corretta, durante l'addestramento i pesi possono diventare arbitrariamente grandi o piccoli e portare i segnali fuori dall'intervallo appropriato. Possiamo riportare i segnali nell'intervallo usando una delle tecniche di **normalizzazione** . Ce ne sono diverse, tra cui (Weight normalization, Layer Normalization), ma quella usata più spesso è la normalizzazione batch.

L'idea alla base della **normalizzazione batch** è tenere conto di tutti i valori del minibatch ed eseguire la normalizzazione (ossia sottrarre la media e dividere per la deviazione standard) calcolate a partire da questi valori. La tecnica viene implementata come un livello della rete che esegue questa normalizzazione dopo l'applicazione dei pesi, ma prima della funzione di attivazione. Di conseguenza, è probabile ottenere una maggiore accuratezza finale e un addestramento più rapido.

Ecco il [articolo originale](https://arxiv.org/pdf/1502.03167.pdf) sulla normalizzazione batch, la [spiegazione su Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)e [un buon post introduttivo sul blog](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (e quello [in russo](https://habrahabr.ru/post/309302/)).

## Dropout

**Il dropout** è una tecnica interessante che durante l'addestramento rimuove una certa percentuale di neuroni scelti a caso. È implementata anch'essa come un livello con un parametro (la percentuale di neuroni da rimuovere, in genere 10%-50%), e durante l'addestramento azzera elementi casuali del vettore di input prima di passarlo al livello successivo.

Anche se può sembrare un'idea strana, nel [`Dropout.ipynb`](Dropout.ipynb) notebook puoi vedere l'effetto del dropout sull'addestramento di un classificatore di cifre MNIST. Accelera l'addestramento e consente di raggiungere un'accuratezza maggiore in meno epoche.

Questo effetto si può spiegare in diversi modi:

 * Si può considerare un fattore di disturbo casuale per il modello, che fa uscire l'ottimizzazione da un minimo locale
 * Si può considerare come una *media implicita dei modelli*, perché durante il dropout possiamo dire di addestrare un modello leggermente diverso

> *Alcuni sostengono che, quando una persona ubriaca cerca di imparare qualcosa, la mattina dopo la ricorderà meglio rispetto a una persona sobria, perché un cervello con alcuni neuroni malfunzionanti cerca di adattarsi meglio per coglierne il significato. Non abbiamo mai verificato personalmente se sia vero o no*

## Prevenire l'overfitting

Uno degli aspetti molto importanti del deep learning è riuscire a prevenire l' [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Per quanto possa essere allettante usare un modello di rete neurale molto potente, dovremmo sempre bilanciare il numero di parametri del modello con il numero di esempi di addestramento.

> Assicurati di aver compreso il concetto di [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) che abbiamo introdotto in precedenza!

Esistono diversi modi per prevenire l'overfitting:

 * Arresto anticipato -- monitorare continuamente l'errore sul set di validazione e interrompere l'addestramento quando inizia ad aumentare.
 * Decadimento esplicito dei pesi / Regolarizzazione -- aggiungere una penalità supplementare alla funzione di perdita per valori assoluti elevati dei pesi, così da impedire al modello di produrre risultati molto instabili
 * Media dei modelli -- addestrare diversi modelli e poi calcolare la media dei risultati. Questo aiuta a ridurre la varianza.
 * Dropout (Media implicita dei modelli)

## Ottimizzatori / Algoritmi di addestramento

Un altro aspetto importante dell'addestramento è scegliere un buon algoritmo. Sebbene la classica **discesa del gradiente** sia una scelta ragionevole, a volte può essere troppo lenta o causare altri problemi.

Nel deep learning usiamo la **discesa stocastica del gradiente** (SGD), ovvero una discesa del gradiente applicata a minibatch selezionati casualmente dal set di addestramento. I pesi vengono aggiornati usando questa formula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momento

Nella **SGD con momento**, manteniamo una parte del gradiente dei passaggi precedenti. È simile a quando ci spostiamo con una certa inerzia e riceviamo una spinta in una direzione diversa: la nostra traiettoria non cambia subito, ma conserva parte del movimento originale. Introduciamo qui un altro vettore, v, per rappresentare la *velocità*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Qui il parametro &gamma; indica quanto teniamo conto dell'inerzia: &gamma;=0 corrisponde alla SGD classica; &gamma;=1 è un'equazione del moto pura.

### Adam, Adagrad, ecc.

Poiché in ogni livello moltiplichiamo i segnali per una matrice W<sub>i</sub>, a seconda di ||W<sub>i</sub>||, il gradiente può attenuarsi e avvicinarsi a 0 oppure crescere indefinitamente. Questa è l'essenza del problema dei gradienti/esplosivi ed evanescenti.

Una delle soluzioni a questo problema consiste nell'usare nell'equazione solo la direzione del gradiente, ignorandone il valore assoluto, cioè

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), dove ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Questo algoritmo si chiama **Adagrad**. Altri algoritmi che usano la stessa idea sono: **RMSProp**, **Adam**

> **Adam** è considerato un algoritmo molto efficiente per molte applicazioni; quindi, se non sai quale usare, scegli Adam.

### Clipping del gradiente

Il clipping del gradiente è un'estensione dell'idea precedente. Quando ||&nabla;&lagran;|| &le; &theta;, consideriamo il gradiente originale nell'ottimizzazione dei pesi, mentre quando ||&nabla;&lagran;|| > &theta; - dividiamo il gradiente per la sua norma. Qui &theta; è un parametro; nella maggior parte dei casi possiamo impostare &theta;=1 oppure &theta;=10.

### Decadimento del tasso di apprendimento

Il successo dell'addestramento dipende spesso dal parametro del tasso di apprendimento &eta;. È logico supporre che valori più elevati di &eta; permettano un addestramento più rapido, cosa che in genere vogliamo all'inizio dell'addestramento, mentre valori più bassi di &eta; ci consentono di perfezionare la rete. Pertanto, nella maggior parte dei casi vogliamo diminuire &eta; durante l'addestramento.

Questo si può fare moltiplicando &eta; per un numero (ad es. 0.98) dopo ogni epoca di addestramento, oppure usando una **programmazione del tasso di apprendimento**.

## Architetture di rete diverse

Scegliere l'architettura di rete giusta per il proprio problema può essere difficile. In genere, sceglieremmo un'architettura che abbia dimostrato di funzionare per il nostro compito specifico (o per uno simile). Ecco una [buona panoramica](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) delle architetture di reti neurali per la visione artificiale.

> È importante scegliere un'architettura abbastanza potente per il numero di esempi di addestramento disponibili. Scegliere un modello troppo potente può causare [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Un'altra buona soluzione sarebbe usare un'architettura in grado di adattarsi automaticamente alla complessità richiesta. In una certa misura, le architetture **ResNet** e **Inception** si adattano autonomamente. [Altre informazioni sulle architetture per la visione artificiale](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->