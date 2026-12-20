# Reti preaddestrate e transfer learning

Addestrare le CNN può richiedere molto tempo e richiede una grande quantità di dati. Tuttavia, gran parte del tempo viene impiegata per apprendere i migliori filtri di basso livello che una rete può usare per estrarre schemi dalle immagini. Sorge spontanea una domanda: possiamo usare una rete neurale addestrata su un dataset e adattarla a classificare immagini diverse senza dover ripetere l'intero processo di addestramento?

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Questo approccio è chiamato **transfer learning**, perché trasferiamo parte delle conoscenze da un modello di rete neurale a un altro. Nel transfer learning, in genere si parte da un modello preaddestrato, addestrato su un grande dataset di immagini, come **ImageNet**. Questi modelli sono già in grado di estrarre caratteristiche diverse dalle immagini generiche con buoni risultati e, in molti casi, basta costruire un classificatore sopra le caratteristiche estratte per ottenere un buon risultato.

> ✅ Il transfer learning è un termine che si trova anche in altri ambiti accademici, come l'istruzione. Si riferisce al processo di acquisizione di conoscenze da un dominio e alla loro applicazione a un altro.

## Modelli preaddestrati come estrattori di caratteristiche

Le reti convoluzionali di cui abbiamo parlato nella sezione precedente contenevano diversi livelli, ciascuno dei quali dovrebbe estrarre alcune caratteristiche dall'immagine, a partire da combinazioni di pixel di basso livello (come una linea orizzontale/o verticale o un tratto), fino a combinazioni di caratteristiche di livello superiore, corrispondenti a elementi come un occhio o una fiamma. Se addestriamo una CNN su un dataset sufficientemente ampio di immagini generiche e diversificate, la rete dovrebbe imparare a estrarre queste caratteristiche comuni.

Sia Keras che PyTorch includono funzioni che consentono di caricare facilmente i pesi preaddestrati delle architetture più comuni, la maggior parte delle quali è stata addestrata su immagini di ImageNet. Le più usate sono descritte nella pagina [Architetture CNN](../07-ConvNets/CNN_Architectures.md) della lezione precedente. In particolare, potresti prendere in considerazione una delle seguenti:

* **VGG-16/VGG-19** sono modelli relativamente semplici che offrono comunque una buona accuratezza, quindi sono un buon primo tentativo per capire come funziona il transfer learning. Sono però di grandi dimensioni (i pesi di VGG-16 occupano circa 500 MB), quindi, per i progetti reali, spesso i modelli più recenti, come ResNet, offrono una maggiore accuratezza a parità di dimensioni.
* **ResNet** è una famiglia di modelli proposta da Microsoft Research nel 2015. Ha più livelli di VGG, ma in genere è più accurata e richiede meno parametri.
* **MobileNet** è una famiglia di modelli di dimensioni ridotte, adatti ai dispositivi mobili. Usali se hai risorse limitate e puoi sacrificare un po' di accuratezza.

Ecco alcune caratteristiche estratte da un'immagine di un gatto dalla rete VGG-16:

![Caratteristiche estratte da VGG-16](../../../../../translated_images/it/features.6291f9c7ba3a0b95.webp)

## Dataset di gatti e cani

In questo esempio useremo un dataset di [gatti e cani](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), molto simile a uno scenario reale di classificazione delle immagini.

## ✍️ Esercizio: transfer learning

Vediamo il transfer learning in azione nei notebook corrispondenti:

* [Transfer Learning - PyTorch](TransferLearningPyTorch.ipynb)
* [Transfer Learning - TensorFlow](TransferLearningTF.ipynb)

## Visualizzare il gatto avversario

La rete neurale preaddestrata contiene al suo interno schemi diversi nel proprio *cervello*, comprese nozioni di **gatto ideale** (così come di cane ideale, zebra ideale, ecc.). Sarebbe interessante in qualche modo **visualizzare questa immagine**. Tuttavia, non è semplice, perché gli schemi sono distribuiti tra i pesi della rete e sono anche organizzati in una struttura gerarchica.

Un approccio consiste nel partire da un'immagine casuale e poi provare a usare la tecnica di **ottimizzazione tramite discesa del gradiente** per modificare quell'immagine in modo tale che la rete inizi a pensare che si tratti di un gatto. 

![Ciclo di ottimizzazione dell'immagine](../../../../../translated_images/it/ideal-cat-loop.999fbb8ff306e044.webp)

Tuttavia, se facciamo così, otterremo qualcosa di molto simile a un rumore casuale. Questo perché *ci sono molti modi per far pensare alla rete che l'immagine in ingresso sia un gatto*, compresi alcuni che non hanno senso visivamente. Sebbene queste immagini contengano molti schemi tipici dei gatti, nulla le vincola a essere visivamente riconoscibili.

Per migliorare il risultato, possiamo aggiungere un altro termine alla funzione di perdita, chiamato **perdita di variazione**. È una metrica che indica quanto sono simili tra loro i pixel adiacenti dell'immagine. Minimizzare la perdita di variazione rende l'immagine più uniforme ed elimina il rumore, rivelando così schemi più gradevoli alla vista. Ecco un esempio di immagini "ideali" classificate con alta probabilità come gatto e zebra:

![Gatto ideale](../../../../../translated_images/it/ideal-cat.203dd4597643d6b0.webp) | ![Zebra ideale](../../../../../translated_images/it/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Gatto ideale* | *Zebra ideale*

Un approccio simile può essere usato per eseguire i cosiddetti **attacchi avversari** su una rete neurale. Supponiamo di voler ingannare una rete neurale e farle vedere un gatto al posto di un cane. Se prendiamo l'immagine di un cane, che la rete riconosce come tale, possiamo modificarla leggermente usando l'ottimizzazione tramite discesa del gradiente, finché la rete non inizia a classificarla come un gatto:

![Immagine di un cane](../../../../../translated_images/it/original-dog.8f68a67d2fe0911f.webp) | ![Immagine di un cane classificata come gatto](../../../../../translated_images/it/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Immagine originale di un cane* | *Immagine di un cane classificata come gatto*

Nel seguente notebook trovi il codice per riprodurre i risultati qui sopra:

* [Gatto ideale e avversario - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusione

Con il transfer learning puoi realizzare rapidamente un classificatore per un'attività di classificazione di oggetti personalizzata e ottenere un'elevata accuratezza. Si può notare che le attività più complesse che stiamo affrontando richiedono maggiore potenza di calcolo e non possono essere risolte facilmente con la CPU. Nell'unità successiva proveremo a usare un'implementazione più leggera per addestrare lo stesso modello con risorse di calcolo inferiori, ottenendo un'accuratezza solo leggermente più bassa.

## 🚀 Sfida

Nei notebook allegati, in fondo trovi alcune note su come il transfer learning funziona meglio con dati di addestramento in qualche modo simili (un nuovo tipo di animale, per esempio). Sperimenta con immagini di tipi completamente nuovi per vedere quanto bene o male funzionano i tuoi modelli basati sul transfer learning.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ripasso e studio autonomo

Leggi [TrainingTricks.md](TrainingTricks.md) per approfondire altri metodi per addestrare i tuoi modelli.

## [Compito](lab/README.md)

In questo laboratorio useremo il dataset reale [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets, con 37 razze di gatti e cani, e realizzeremo un classificatore basato sul transfer learning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->