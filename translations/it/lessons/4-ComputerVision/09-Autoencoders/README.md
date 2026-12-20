# Autoencoder

Quando si addestrano le CNN, uno dei problemi è che servono molti dati etichettati. Nel caso della classificazione delle immagini, dobbiamo suddividerle in classi diverse, un lavoro manuale.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Tuttavia, potremmo voler usare dati grezzi (non etichettati) per addestrare gli estrattori di caratteristiche delle CNN: questo approccio si chiama **apprendimento autosupervisionato**. Invece delle etichette, useremo le immagini di training sia come input sia come output della rete. L'idea principale dell' **autoencoder** è che avremo una **rete encoder** che converte l'immagine di input in uno **spazio latente** (normalmente, è semplicemente un vettore di dimensioni ridotte), quindi la **rete decoder**, avrà l'obiettivo di ricostruire l'immagine originale.

> ✅ Un [autoencoder](https://wikipedia.org/wiki/Autoencoder) è «un tipo di rete neurale artificiale usata per apprendere codifiche efficienti di dati non etichettati».

Poiché addestriamo un autoencoder per acquisire quante più informazioni possibili dall'immagine originale e ricostruirla accuratamente, la rete cerca di trovare il miglior **embedding** delle immagini di input per coglierne il significato.

![Diagramma di un autoencoder](../../../../../translated_images/it/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Immagine tratta dal [blog di Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scenari di utilizzo degli autoencoder

Anche se ricostruire le immagini originali non sembra utile di per sé, ci sono alcuni scenari in cui gli autoencoder sono particolarmente utili:

* **Riduzione della dimensionalità delle immagini per visualizzarle** oppure per **addestrare embedding delle immagini**. Di solito gli autoencoder danno risultati migliori della PCA, perché tengono conto della natura spaziale delle immagini e delle caratteristiche gerarchiche.
* **Rimozione del rumore**, ovvero, eliminazione del rumore dall'immagine. Poiché il rumore contiene molte informazioni inutili, l'autoencoder non riesce a rappresentarlo tutto in uno spazio latente relativamente piccolo e quindi acquisisce solo la parte importante dell'immagine. Per addestrare i modelli di denoising, partiamo dalle immagini originali e usiamo come input dell'autoencoder immagini a cui è stato aggiunto artificialmente del rumore.
* **Super-risoluzione**, aumento della risoluzione delle immagini. Partiamo da immagini ad alta risoluzione e usiamo come input dell'autoencoder le stesse immagini a risoluzione inferiore.
* **Modelli generativi**. Dopo aver addestrato l'autoencoder, la parte decoder può essere usata per creare nuovi oggetti a partire da vettori latenti casuali.

## Autoencoder variazionali (VAE)

Gli autoencoder tradizionali riducono in qualche modo la dimensionalità dei dati di input, individuando le caratteristiche importanti delle immagini. Tuttavia, spesso i vettori latenti non hanno molto senso. In altre parole, prendendo come esempio il dataset MNIST, non è facile capire quali cifre corrispondano a vettori latenti diversi, perché vettori latenti vicini non corrispondono necessariamente alle stesse cifre.

D'altra parte, per addestrare *generativi* modelli è meglio avere una certa comprensione dello spazio latente. Questa idea ci porta agli **autoencoder variazionali** (VAE).

Il VAE è un autoencoder che impara a prevedere una *distribuzione statistica* dei parametri latenti, la cosiddetta **distribuzione latente**. Ad esempio, potremmo volere che i vettori latenti abbiano una distribuzione normale con una media z<sub>media</sub> e una deviazione standard z<sub>sigma</sub> (sia la media sia la deviazione standard sono vettori di dimensione d). L'encoder del VAE impara a prevedere questi parametri, poi il decoder estrae un vettore casuale da questa distribuzione per ricostruire l'oggetto.

In sintesi:

 * Dal vettore di input, prevediamo `z_mean` e `z_log_sigma` (invece di prevedere direttamente la deviazione standard, ne prevediamo il logaritmo)
 * Estraiamo un vettore `sample` dalla distribuzione N(z<sub>media</sub>,exp(z<sub>log\_sigma</sub>))
 * Il decoder cerca di decodificare l'immagine originale usando `sample` come vettore di input

 <img src="../../../../../translated_images/it/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Immagine tratta da [questo articolo del blog](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) di Isaak Dykeman

Gli autoencoder variazionali usano una funzione di perdita complessa composta da due parti:

* **Perdita di ricostruzione** è la funzione di perdita che indica quanto un'immagine ricostruita sia vicina all'immagine target (può essere l'errore quadratico medio, o MSE). È la stessa funzione di perdita usata negli autoencoder normali.
* **Perdita KL**, che garantisce che le distribuzioni delle variabili latenti restino vicine alla distribuzione normale. Si basa sul concetto di [divergenza di Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) : una misura per stimare quanto siano simili due distribuzioni statistiche.

Un importante vantaggio dei VAE è che permettono di generare nuove immagini con relativa facilità, perché sappiamo da quale distribuzione estrarre i vettori latenti. Ad esempio, se addestriamo un VAE con un vettore latente 2D su MNIST, possiamo poi variare le componenti del vettore latente per ottenere cifre diverse:

<img alt="vaemnist" src="../../../../../translated_images/it/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

Osserva come le immagini si fondono tra loro quando iniziamo a estrarre vettori latenti da diverse porzioni dello spazio dei parametri latenti. Possiamo anche visualizzare questo spazio in 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/it/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Esercizi: autoencoder

Approfondisci gli autoencoder con questi notebook:

* [Autoencoder in TensorFlow](AutoencodersTF.ipynb)
* [Autoencoder in PyTorch](AutoEncodersPyTorch.ipynb)

La sezione VAE del notebook TensorFlow usa API legacy in modalità grafo e non è compatibile con Keras 3. Per un'implementazione aggiornata, usa l'esempio [di VAE in Keras](https://keras.io/examples/generative/vae/).

## Proprietà degli autoencoder

* **Specifici per i dati** : funzionano bene solo con il tipo di immagini su cui sono stati addestrati. Ad esempio, se addestriamo una rete di super-risoluzione sui fiori, non funzionerà bene sui ritratti. Questo perché la rete può aumentare la risoluzione di un'immagine ricavando i dettagli più fini dalle caratteristiche apprese dal dataset di training.
* **Con perdita** : l'immagine ricostruita non è uguale a quella originale. La natura della perdita è definita dalla *funzione di perdita* usata durante l'addestramento
* Funzionano con dati **non etichettati**

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusione

In questa lezione hai scoperto i vari tipi di autoencoder a disposizione di chi lavora nel campo dell'IA. Hai imparato a costruirli e a usarli per ricostruire immagini. Hai anche imparato a conoscere i VAE e a usarli per generare nuove immagini.

## 🚀 Sfida

In questa lezione hai imparato a usare gli autoencoder per le immagini. Ma possono essere usati anche per la musica! Scopri il progetto Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) , che usa gli autoencoder per imparare a ricostruire la musica. Fai alcuni [esperimenti](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) con questa libreria per vedere cosa riesci a creare.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ripasso e studio autonomo

Per approfondire, leggi altre informazioni sugli autoencoder in queste risorse:

* [Creare autoencoder in Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Articolo del blog di NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Spiegazione degli autoencoder variazionali](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencoder variazionali condizionali](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Compito

Alla fine di [questo notebook con TensorFlow](AutoencodersTF.ipynb)troverai un «task»: usalo come compito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->