# Trucchi per l’addestramento del deep learning

Man mano che le reti neurali diventano più profonde, il loro addestramento diventa sempre più impegnativo. Un problema importante è il cosiddetto [problema dei gradienti evanescenti](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) oppure [problema dei gradienti esplosivi](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Questo articolo](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) offre una buona introduzione a questi problemi.

Per rendere più efficiente l’addestramento delle reti profonde, si possono usare alcune tecniche.

## Mantenere i valori entro un intervallo ragionevole

Per rendere più stabili i calcoli numerici, vogliamo assicurarci che tutti i valori all’interno della rete neurale siano su una scala ragionevole, in genere [-1..1] oppure [0..1]. Non è un requisito molto rigido, ma le operazioni in virgola mobile hanno la particolarità che valori di ordini di grandezza diversi non possono essere manipolati insieme con precisione. Per esempio, se sommiamo 10<sup>-10</sup> e 10<sup>10</sup>, è probabile che otteniamo 10<sup>10</sup>, perché il valore più piccolo verrebbe «convertito» allo stesso ordine di grandezza di quello più grande, perdendo così la mantissa.

La maggior parte delle funzioni di attivazione presenta non linearità intorno a [-1..1], quindi ha senso ridimensionare tutti i dati di input nell’intervallo [-1..1] oppure [0..1] .

## Inizializzazione dei pesi

Idealmente, vogliamo che i valori rimangano nello stesso intervallo dopo il passaggio attraverso i livelli della rete. È quindi importante inizializzare i pesi in modo da preservare la distribuzione dei valori.

Una distribuzione normale **N(0,1)** non è una buona idea, perché se abbiamo *n* input, la deviazione standard dell’output sarebbe *&radic;n*, e i valori potrebbero facilmente uscire dall’intervallo [0..1] .

Si usano spesso le seguenti inizializzazioni:

 * Distribuzione uniforme -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garantisce che, per input con media zero e deviazione standard pari a 1, la stessa media/e la stessa deviazione standard rimangano invariate
 * **N(0,&radic;2/(n_in+n_out))** -- la cosiddetta **inizializzazione Xavier** (`glorot`), che aiuta a mantenere i segnali entro l’intervallo durante la propagazione sia in avanti sia all’indietro

## Batch Normalization

Anche con una corretta inizializzazione dei pesi, durante l’addestramento questi possono diventare arbitrariamente grandi o piccoli e portare i segnali fuori dall’intervallo appropriato. Possiamo riportare i segnali nell’intervallo usando una delle tecniche di **normalizzazione** . Ne esistono diverse (come Weight Normalization e Layer Normalization), ma la più usata è la Batch Normalization.

L’idea alla base della **batch normalization** è prendere in considerazione tutti i valori del minibatch ed eseguire la normalizzazione (ossia sottrarre la media e dividere per la deviazione standard) calcolate su quei valori. È implementata come un livello della rete che esegue questa normalizzazione dopo l’applicazione dei pesi, ma prima della funzione di attivazione. Di conseguenza, è probabile ottenere una maggiore accuratezza finale e un addestramento più rapido.

Ecco il [paper originale](https://arxiv.org/pdf/1502.03167.pdf) sulla batch normalization, la [spiegazione su Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)e [un buon articolo introduttivo sul blog](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (e quello [in russo](https://habrahabr.ru/post/309302/)).

## Dropout

**Il dropout** è una tecnica interessante che rimuove casualmente una certa percentuale di neuroni durante l’addestramento. È implementato come un livello con un parametro (la percentuale di neuroni da rimuovere, in genere dal 10% al 50%), e durante l’addestramento azzera elementi casuali del vettore di input prima di passarlo al livello successivo.

Anche se può sembrare un’idea strana, puoi vedere l’effetto del dropout sull’addestramento di un classificatore di cifre MNIST nel [`Dropout.ipynb`](Dropout.ipynb) notebook. Accelera l’addestramento e ci consente di ottenere una maggiore accuratezza con meno epoche di addestramento.

Questo effetto si può spiegare in diversi modi:

 * Si può considerare un fattore di disturbo casuale per il modello, che aiuta l’ottimizzazione a uscire dai minimi locali
 * Si può considerare una forma di *media implicita dei modelli*, perché durante il dropout possiamo dire di addestrare un modello leggermente diverso

> *Secondo alcuni, quando una persona ubriaca cerca di imparare qualcosa, la mattina dopo lo ricorda meglio rispetto a una persona sobria, perché un cervello con alcuni neuroni malfunzionanti cerca di adattarsi meglio per afferrare il significato. Non abbiamo mai verificato di persona se sia vero o no*

## Prevenire l’overfitting

Uno degli aspetti più importanti del deep learning è riuscire a prevenire l’ [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Anche se può essere allettante usare un modello di rete neurale molto potente, bisogna sempre bilanciare il numero di parametri del modello con il numero di esempi di addestramento.

> Assicurati di aver compreso il concetto di [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) che abbiamo introdotto in precedenza!

Esistono diversi modi per prevenire l’overfitting:

 * Arresto anticipato -- monitorare continuamente l’errore sul set di convalida e interrompere l’addestramento quando l’errore di convalida inizia ad aumentare.
 * Decadimento esplicito dei pesi / Regolarizzazione -- aggiungere una penalità alla funzione di perdita per valori assoluti elevati dei pesi, evitando che il modello produca risultati molto instabili
 * Media dei modelli -- addestrare più modelli e poi calcolare la media dei risultati. Questo aiuta a ridurre la varianza.
 * Dropout (Media implicita dei modelli)

## Ottimizzatori / Algoritmi di addestramento

Un altro aspetto importante dell’addestramento è scegliere un buon algoritmo di addestramento. Sebbene la classica **discesa del gradiente** sia una scelta ragionevole, a volte può essere troppo lenta o causare altri problemi.

Nel deep learning usiamo la **discesa stocastica del gradiente** (SGD), ossia una discesa del gradiente applicata a minibatch selezionati casualmente dal set di addestramento. I pesi vengono aggiornati con questa formula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Con la **SGD con momentum**, manteniamo una parte del gradiente dei passaggi precedenti. È come quando ci stiamo muovendo con una certa inerzia e riceviamo un colpo in una direzione diversa: la nostra traiettoria non cambia immediatamente, ma conserva parte del movimento iniziale. Qui introduciamo un altro vettore v per rappresentare la *velocità*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Qui il parametro &gamma; indica quanto teniamo conto dell’inerzia: &gamma;=0 corrisponde alla SGD classica; &gamma;=1 è un’equazione del moto pura.

### Adam, Adagrad ecc.

Poiché in ogni livello moltiplichiamo i segnali per una matrice W<sub>i</sub>, a seconda di ||W<sub>i</sub>||, il gradiente può attenuarsi fino ad avvicinarsi a 0 oppure crescere senza limiti. Questa è l’essenza del problema dei gradienti esplosivi e dei/gradienti evanescenti.

Una delle soluzioni a questo problema consiste nell’usare nell’equazione solo la direzione del gradiente e ignorarne il valore assoluto, cioè

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), dove ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Questo algoritmo si chiama **Adagrad**. Altri algoritmi che usano la stessa idea sono: **RMSProp**, **Adam**

> **Adam** è considerato un algoritmo molto efficiente per molte applicazioni; quindi, se non sai quale usare, scegli Adam.

### Clipping del gradiente

Il clipping del gradiente estende l’idea descritta sopra. Quando ||&nabla;&lagran;|| &le; &theta;, consideriamo il gradiente originale nell’ottimizzazione dei pesi; quando ||&nabla;&lagran;|| > &theta; - dividiamo il gradiente per la sua norma. Qui &theta; è un parametro; nella maggior parte dei casi possiamo impostare &theta;=1 oppure &theta;=10.

### Decadimento del tasso di apprendimento

Il successo dell’addestramento dipende spesso dal parametro del tasso di apprendimento &eta;. È logico supporre che valori più alti di &eta; consentano un addestramento più rapido, cosa che in genere vogliamo all’inizio; valori più bassi di &eta; ci permettono invece di perfezionare la rete. Perciò, nella maggior parte dei casi, vogliamo ridurre &eta; nel corso dell’addestramento.

Questo si può ottenere moltiplicando &eta; per un numero (ad esempio 0,98) dopo ogni epoca di addestramento, oppure usando una **pianificazione del tasso di apprendimento**.

## Diverse architetture di rete

Scegliere l’architettura di rete giusta per il proprio problema può essere complicato. Di norma, sceglieremmo un’architettura che si è dimostrata efficace per il compito specifico (o per uno simile). Ecco una [buona panoramica](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) delle architetture di reti neurali per la visione artificiale.

> È importante scegliere un’architettura abbastanza potente per il numero di esempi di addestramento disponibili. Scegliere un modello troppo potente può causare [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Un’altra buona soluzione è usare un’architettura che si adatti automaticamente alla complessità richiesta. In una certa misura, le architetture **ResNet** e **Inception** si adattano automaticamente. [Altre informazioni sulle architetture per la visione artificiale](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->