# Framework per reti neurali

Come abbiamo già imparato, per poter addestrare in modo efficiente le reti neurali dobbiamo fare due cose:

* Operare sui tensori, ad esempio moltiplicarli, sommarli e calcolare alcune funzioni come sigmoid o softmax
* Calcolare i gradienti di tutte le espressioni, per eseguire l’ottimizzazione tramite discesa del gradiente

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Sebbene la `numpy` libreria possa occuparsi della prima parte, ci serve un meccanismo per calcolare i gradienti. Nel [nostro framework](../04-OwnFramework/OwnFramework.ipynb) che abbiamo sviluppato nella sezione precedente, dovevamo programmare manualmente tutte le funzioni derivate all’interno del `backward` metodo, che esegue la retropropagazione. Idealmente, un framework dovrebbe permetterci di calcolare i gradienti di *qualsiasi espressione* che possiamo definire.

Un altro aspetto importante è poter eseguire calcoli su GPU o su altre unità di calcolo specializzate, come le [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). L’addestramento delle reti neurali profonde richiede *molti* calcoli, ed è molto importante poterli parallelizzare sulle GPU.

> ✅ **Parallelizzare** un calcolo significa eseguire contemporaneamente parti indipendenti, ad esempio su molte unità di elaborazione all’interno di una GPU o su più dispositivi.

Due framework per reti neurali ampiamente utilizzati sono [TensorFlow](https://www.tensorflow.org/) e [PyTorch](https://pytorch.org/). Entrambi offrono operazioni sui tensori e differenziazione automatica. [Keras](https://keras.io/keras_3/) offre API di livello superiore per la creazione e l’addestramento dei modelli; Keras 3 può usare TensorFlow, PyTorch o JAX come backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) offre strumenti di addestramento di livello superiore per PyTorch.

API di basso livello | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API di alto livello| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 può funzionare anche con PyTorch o JAX, quindi questa tabella mostra l’abbinamento usuale, non l’unico possibile.

**Le API di basso livello** di entrambi i framework consentono di creare i cosiddetti **grafi computazionali**. Questo grafo definisce come calcolare l’output (solitamente la funzione di perdita) a partire dai parametri di input specificati, e può essere eseguito su GPU, se disponibile. Esistono funzioni per differenziare questo grafo computazionale e calcolare i gradienti, che possono poi essere usati per ottimizzare i parametri del modello.

**Le API di alto livello** semplificano la creazione e l’addestramento delle reti neurali. Un modello semplice può essere una sequenza di livelli, mentre i modelli più complessi possono avere diramazioni o livelli condivisi. Keras fornisce un `fit` metodo; altre librerie possono organizzare le proprie interfacce di addestramento in modo diverso.

L’API di alto livello consente di creare rapidamente reti neurali tipiche senza preoccuparsi di molti dettagli. Al tempo stesso, l’API di basso livello offre molto più controllo sul processo di addestramento e perciò viene usata spesso nella ricerca, quando si lavora con nuove architetture di reti neurali.

È inoltre importante capire che è possibile usare entrambe le API insieme: ad esempio, si può sviluppare l’architettura di un livello di rete personalizzato con l’API di basso livello e poi usarlo all’interno di una rete più ampia, creata e addestrata con l’API di alto livello. Oppure si può definire una rete con l’API di alto livello come sequenza di livelli e poi usare un ciclo di addestramento personalizzato di basso livello per eseguire l’ottimizzazione. Entrambe le API si basano sugli stessi concetti fondamentali e sono progettate per funzionare bene insieme.

## Apprendimento

In questo corso, offriamo la maggior parte dei contenuti sia per PyTorch sia per TensorFlow. Puoi scegliere il framework che preferisci e seguire solo i notebook corrispondenti. Se non sai quale framework scegliere, leggi alcune discussioni online sul **confronto tra PyTorch e TensorFlow**. Puoi anche dare un’occhiata a entrambi i framework per capirli meglio.

Quando possibile, useremo le API di alto livello per semplicità. Tuttavia, riteniamo importante capire come funzionano le reti neurali dalle basi, quindi all’inizio lavoreremo con l’API di basso livello e con i tensori. Se invece vuoi iniziare subito e non vuoi dedicare molto tempo all’apprendimento di questi dettagli, puoi saltare queste parti e passare direttamente ai notebook sull’API di alto livello.

## ✍️ Esercizi: framework

Prosegui il tuo apprendimento con i seguenti notebook:

API di basso livello | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API di alto livello| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Dopo aver acquisito familiarità con i framework, ripassiamo il concetto di overfitting.

# Sovradattamento

Il sovradattamento è un concetto estremamente importante nell’apprendimento automatico ed è fondamentale comprenderlo correttamente!

Consideriamo il seguente problema: approssimare 5 punti (rappresentati da `x` nei grafici sottostanti):

![lineare](../../../../../translated_images/it/overfit1.f24b71c6f652e59e.webp) | ![sovradattato](../../../../../translated_images/it/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Modello lineare, 2 parametri** | **Modello non lineare, 7 parametri**
Errore di addestramento = 5.3 | Errore di addestramento = 0
Errore di validazione = 5.1 | Errore di validazione = 20

* A sinistra vediamo una buona approssimazione con una retta. Poiché il numero di parametri è adeguato, il modello coglie correttamente la distribuzione dei punti.
* A destra, il modello è troppo potente. Poiché abbiamo solo 5 punti e il modello ha 7 parametri, può adattarsi in modo da passare per tutti i punti, portando l’errore di addestramento a 0. Tuttavia, questo impedisce al modello di cogliere lo schema corretto dei dati, perciò l’errore di validazione è molto alto.

È molto importante trovare il giusto equilibrio tra la complessità del modello (numero di parametri) e il numero di campioni di addestramento.

## Perché si verifica il sovradattamento

  * Dati di addestramento insufficienti
  * Modello troppo potente
  * Troppo rumore nei dati di input

## Come rilevare il sovradattamento

Come si vede dal grafico qui sopra, il sovradattamento si può rilevare quando l’errore di addestramento è molto basso e quello di validazione è alto. Normalmente, durante l’addestramento, vedremo diminuire sia l’errore di addestramento sia quello di validazione; a un certo punto, però, l’errore di validazione potrebbe smettere di diminuire e iniziare ad aumentare. Questo sarà un segnale di sovradattamento e un’indicazione che probabilmente dovremmo interrompere l’addestramento a quel punto (o almeno salvare uno snapshot del modello).

![sovradattamento](../../../../../translated_images/it/Overfitting.408ad91cd90b4371.webp)

## Come prevenire il sovradattamento

Se noti che si sta verificando un sovradattamento, puoi fare una delle seguenti cose:

 * Aumentare la quantità di dati di addestramento
 * Ridurre la complessità del modello
 * Usare una [tecnica di regolarizzazione](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), come [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), che vedremo più avanti.

## Sovradattamento e compromesso bias-varianza

Il sovradattamento è in realtà un caso di un problema statistico più generale chiamato [compromesso bias-varianza](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Se consideriamo le possibili fonti di errore nel nostro modello, possiamo distinguere due tipi di errore:

* **Gli errori di bias** sono causati dall’incapacità del nostro algoritmo di cogliere correttamente la relazione tra i dati di addestramento. Possono dipendere dal fatto che il nostro modello non è abbastanza potente (**sottoadattamento**).
* **Gli errori di varianza**, sono causati dal modello che approssima il rumore nei dati di input anziché una relazione significativa (**sovradattamento**).

In termini di bias-varianza, un modello con varianza elevata si adatta al rumore nei dati di addestramento: così l’errore di addestramento può continuare a diminuire mentre l’errore di validazione inizia ad aumentare. **L’arresto anticipato** consiste nel terminare l’addestramento quando l’errore di validazione smette di migliorare. La regolarizzazione è un altro modo per ridurre il sovradattamento. Nessuno dei due garantisce che il modello generalizzi bene.

## Conclusione

In questa lezione hai imparato le differenze tra le varie API dei due framework di IA più diffusi, TensorFlow e PyTorch. Inoltre, hai approfondito un tema molto importante: il sovradattamento.

## 🚀 Sfida

Nei notebook allegati troverai delle «attività» in fondo; svolgi i notebook e completa le attività.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Ripasso e studio individuale

Fai qualche ricerca sui seguenti argomenti:

- TensorFlow
- PyTorch
- Sovradattamento

Poniti le seguenti domande:

- Qual è la differenza tra TensorFlow e PyTorch?
- Qual è la differenza tra sovradattamento e sottoadattamento?

## [Compito](lab/README.md)

In questo laboratorio ti viene chiesto di risolvere due problemi di classificazione usando reti completamente connesse a uno o più livelli, con PyTorch o TensorFlow.

* [Istruzioni](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->