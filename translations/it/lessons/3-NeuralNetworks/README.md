# Introduzione alle reti neurali

![Riepilogo dei contenuti introduttivi sulle reti neurali in un disegno](../../../../translated_images/it/ai-neuralnetworks.1c687ae40bc86e83.webp)

Come abbiamo discusso nell'introduzione, uno dei modi per raggiungere l'intelligenza consiste nell'addestrare un **modello informatico** o un **cervello artificiale**. Dalla metà del XX secolo, i ricercatori hanno sperimentato diversi modelli matematici, finché negli ultimi anni questo approccio si è dimostrato estremamente efficace. Questi modelli matematici del cervello sono chiamati **reti neurali**.

> A volte le reti neurali sono chiamate *reti neurali artificiali*, ANN, per indicare che stiamo parlando di modelli e non di reti reali di neuroni.

## Apprendimento automatico

Le reti neurali fanno parte di una disciplina più ampia chiamata **apprendimento automatico**, il cui obiettivo è utilizzare i dati per addestrare modelli informatici in grado di risolvere problemi. L'apprendimento automatico costituisce gran parte dell'intelligenza artificiale; tuttavia, in questo programma non tratteremo l'apprendimento automatico classico.

> Visita il nostro programma dedicato **[Apprendimento automatico per principianti](http://github.com/microsoft/ml-for-beginners)** per saperne di più sull'apprendimento automatico classico.

Nell'apprendimento automatico, supponiamo di avere un insieme di dati di esempi **X**, e i corrispondenti valori di output **Y**. Gli esempi sono spesso vettori N-dimensionali composti da **caratteristiche**, e gli output sono chiamati **etichette**.

Prenderemo in esame i due problemi di apprendimento automatico più comuni:

* **Classificazione**, in cui dobbiamo classificare un oggetto di input in una o più classi.
* **Regressione**, in cui dobbiamo prevedere un valore numerico per ciascun campione di input.

> Rappresentando gli input e gli output come tensori, l'insieme di dati di input è una matrice di dimensioni M&times;N, dove M è il numero di campioni e N il numero di caratteristiche. Le etichette di output Y formano un vettore di dimensioni M.

In questo programma ci concentreremo soltanto sui modelli di reti neurali.

## Un modello di neurone

Dalla biologia sappiamo che il nostro cervello è composto da cellule nervose (neuroni), ognuna delle quali ha diversi «input» (dendriti) e un singolo «output» (assone). Sia i dendriti sia gli assoni possono condurre segnali elettrici e le connessioni tra loro, note come sinapsi, possono presentare diversi gradi di conducibilità, regolati dai neurotrasmettitori.

![Modello di un neurone](../../../../translated_images/it/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modello di un neurone](../../../../translated_images/it/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neurone reale *([Immagine](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) da Wikipedia)* | Neurone artificiale *(Immagine dell'autore)*

Pertanto, il modello matematico più semplice di un neurone contiene diversi input X<sub>1</sub>, ..., X<sub>N</sub> e un output Y, oltre a una serie di pesi W<sub>1</sub>, ..., W<sub>N</sub>. L'output si calcola come segue:

<img src="../../../../translated_images/it/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

dove f è una funzione non lineare di **attivazione**.

> I primi modelli di neurone furono descritti nel celebre articolo [Un calcolo logico delle idee immanenti nell'attività nervosa](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) di Warren McCullock e Walter Pitts del 1943. Donald Hebb, nel suo libro «[L'organizzazione del comportamento: una teoria neuropsicologica](https://books.google.com/books?id=VNetYrB8EBoC)», propose un metodo per addestrare queste reti.

## In questa sezione

In questa sezione impareremo a conoscere:
* [Percettrone](03-Perceptron/README.md), uno dei primi modelli di rete neurale per la classificazione in due classi
* [Reti multistrato](04-OwnFramework/README.md) con un notebook correlato [come creare il nostro framework](04-OwnFramework/OwnFramework.ipynb)
* [Framework per reti neurali](05-Frameworks/README.md), con questi notebook: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) e [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Overfitting](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->