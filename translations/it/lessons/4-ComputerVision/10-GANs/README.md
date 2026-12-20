# Reti generative avversarie

Nella sezione precedente abbiamo imparato a conoscere i **modelli generativi**: modelli in grado di generare nuove immagini simili a quelle del dataset di addestramento. VAE era un buon esempio di modello generativo.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Tuttavia, se proviamo a generare qualcosa di davvero significativo, come un dipinto a una risoluzione ragionevole, con VAE, vedremo che l'addestramento non converge bene. Per questo caso d'uso, dovremmo imparare a conoscere un'altra architettura progettata appositamente per i modelli generativi: le **reti generative avversarie**, o GAN.

L'idea principale di una GAN è avere due reti neurali addestrate l'una contro l'altra:

<img src="../../../../../translated_images/it/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Un po' di terminologia:
> * **Generatore** è una rete che prende un vettore casuale e produce un'immagine
> * **Discriminatore** è una rete che prende un'immagine e deve stabilire se si tratta di un'immagine reale (del dataset di addestramento)oppure se è stata generata da un generatore. In sostanza, è un classificatore di immagini.

### Discriminatore

L'architettura del discriminatore non è diversa da quella di una normale rete di classificazione delle immagini. Nel caso più semplice può essere un classificatore completamente connesso, ma molto probabilmente sarà una [rete convoluzionale](../07-ConvNets/README.md).

> ✅ Una GAN basata su reti convoluzionali si chiama [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Un discriminatore CNN è composto dai seguenti strati: diverse convoluzioni e operazioni di pooling (con dimensioni spaziali decrescenti) e uno o più strati completamente connessi per ottenere un «vettore di caratteristiche» e, infine, un classificatore binario.

> ✅ In questo contesto, il «pooling» è una tecnica che riduce le dimensioni dell'immagine. «Gli strati di pooling riducono le dimensioni dei dati combinando le uscite di gruppi di neuroni di uno strato in un singolo neurone dello strato successivo.» - [fonte](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generatore

Un generatore è un po' più complesso. Lo si può considerare un discriminatore al contrario. Partendo da un vettore latente (al posto di un vettore di caratteristiche), ha uno strato completamente connesso che lo converte nella dimensione richiesta/forma, seguito da deconvoluzioni e ingrandimenti. È simile alla parte di *decodificatore* dell' [autoencoder](../09-Autoencoders/README.md).

> ✅ Poiché lo strato convoluzionale è implementato come un filtro lineare che attraversa l'immagine, la deconvoluzione è essenzialmente simile alla convoluzione e può essere implementata usando la stessa logica di strato.

<img src="../../../../../translated_images/it/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

### Addestramento della GAN

Le GAN sono dette **avversarie** perché c'è una competizione costante tra il generatore e il discriminatore. Durante questa competizione, sia il generatore sia il discriminatore migliorano e la rete impara a produrre immagini sempre migliori.

L'addestramento avviene in due fasi:

* **Addestramento del discriminatore**. Questo compito è piuttosto semplice: generiamo un lotto di immagini con il generatore, assegnando loro l'etichetta 0, che indica un'immagine falsa, e prendiamo un lotto di immagini dal dataset di input (con etichetta 1, immagine reale). Otteniamo una *perdita del discriminatore*, ed eseguiamo la backpropagation.
* **Addestramento del generatore**. Questo è un po' più complesso, perché non conosciamo direttamente l'output atteso del generatore. Prendiamo l'intera rete GAN, composta da un generatore seguito da un discriminatore, la alimentiamo con alcuni vettori casuali e ci aspettiamo che il risultato sia 1 (corrispondente alle immagini reali). Quindi blocchiamo i parametri del discriminatore (non vogliamo che venga addestrato in questa fase)ed eseguiamo la backpropagation.

Durante questo processo, le perdite del generatore e del discriminatore non diminuiscono in modo significativo. Nella situazione ideale, dovrebbero oscillare, rispecchiando il miglioramento delle prestazioni di entrambe le reti.

## ✍️ Esercizi: GAN

* [Notebook GAN in TensorFlow/Keras](GANTF.ipynb)
* [Notebook GAN in PyTorch](GANPyTorch.ipynb)

### Problemi nell'addestramento delle GAN

Le GAN sono note per essere particolarmente difficili da addestrare. Ecco alcuni problemi:

* **Collasso delle modalità**. Il generatore produce una varietà limitata di immagini in grado di ingannare il discriminatore, invece di acquisire la diversità dei dati di addestramento.
* **Sensibilità agli iperparametri**. Spesso si può osservare che una GAN non converge affatto e che poi, all'improvviso, una riduzione del tasso di apprendimento porta alla convergenza.
* Mantenere un **equilibrio** tra il generatore e il discriminatore. In molti casi, la perdita del discriminatore può scendere rapidamente a zero, impedendo al generatore di continuare ad addestrarsi. Per ovviare a questo problema, possiamo provare a impostare tassi di apprendimento diversi per il generatore e il discriminatore, oppure saltare l'addestramento del discriminatore se la perdita è già troppo bassa.
* Addestramento ad **alta risoluzione**. Come per gli autoencoder, questo problema è causato dal fatto che ricostruire troppi strati di una rete convoluzionale genera artefatti. In genere, il problema si risolve con la cosiddetta **crescita progressiva**, in cui inizialmente si addestrano alcuni strati su immagini a bassa risoluzione e poi si «sbloccano» o si aggiungono altri strati. Un'altra soluzione consiste nell'aggiungere connessioni tra gli strati e addestrare più risoluzioni contemporaneamente: vedi questo articolo sui [GAN con gradienti multiscala](https://arxiv.org/abs/1903.06048) per maggiori dettagli.

## Trasferimento di stile

Le GAN sono un ottimo modo per generare immagini artistiche. Un'altra tecnica interessante è il cosiddetto **trasferimento di stile**, che prende un' **immagine di contenuto**, e la ridisegna in uno stile diverso, applicando filtri tratti da un' **immagine di stile**. 

Funziona nel modo seguente:
* Si parte da un'immagine di rumore casuale (oppure da un'immagine di contenuto, ma per capirne il funzionamento è più facile partire dal rumore casuale)
* Il nostro obiettivo è creare un'immagine simile sia all'immagine di contenuto sia a quella di stile. Questo si ottiene usando due funzioni di perdita:
   - **Perdita di contenuto** si calcola in base alle caratteristiche estratte dalla CNN a determinati strati, sia dall'immagine corrente sia dall'immagine di contenuto
   - **Perdita di stile** si calcola tra l'immagine corrente e quella di stile in modo ingegnoso, usando le matrici di Gram (maggiori dettagli nel [notebook di esempio](StyleTransfer.ipynb))
* Per rendere l'immagine più uniforme e rimuovere il rumore, introduciamo anche la **perdita di variazione**, che calcola la distanza media tra i pixel adiacenti
* Il ciclo di ottimizzazione principale modifica l'immagine corrente usando la discesa del gradiente (o un altro algoritmo di ottimizzazione) per minimizzare la perdita totale, che è una somma ponderata delle tre perdite. 

## ✍️ Esempio: [Trasferimento di stile](StyleTransfer.ipynb)

## Una soluzione moderna: modelli di immagini ospitati

Oggi molti generatori e strumenti di modifica delle immagini si basano su modelli di diffusione anziché sulle GAN. Un modello di diffusione parte da rumore casuale e lo rimuove gradualmente, guidato da un prompt testuale. Se vuoi provare un modello ospitato di questo tipo, il laboratorio facoltativo [laboratorio sui modelli di immagini MAI](../X1-MAIVision/README.md) mostra come generare e modificare immagini. Richiede un account Azure, ha un costo per immagine ed è stato testato dal vivo su un modello il 2026-12-11. Non sostituisce questa lezione: qui impari come un generatore e un discriminatore si addestrano l'uno contro l'altro.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusione

In questa lezione hai imparato a conoscere le GAN e come addestrarle. Hai anche scoperto le sfide specifiche che questo tipo di rete neurale può presentare e alcune strategie per superarle.

## 🚀 Sfida

Segui il [notebook sul trasferimento di stile](StyleTransfer.ipynb) usando le tue immagini.

## Ripasso e studio individuale

Per approfondire, leggi queste risorse sulle GAN:

* Marco Pasini, [10 lezioni imparate dopo un anno di addestramento delle GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), un'architettura GAN *di fatto* da prendere in considerazione
* [Creare arte generativa usando le GAN su Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Compito

Riprendi uno dei due notebook associati a questa lezione e riaddestra la GAN usando le tue immagini. Cosa riesci a creare?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->