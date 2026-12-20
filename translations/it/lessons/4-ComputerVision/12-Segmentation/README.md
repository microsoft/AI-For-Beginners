# Segmentazione

Abbiamo già imparato a conoscere il rilevamento degli oggetti, che ci consente di individuare gli oggetti nell'immagine prevedendo i loro *riquadri di delimitazione*. Tuttavia, per alcune attività non ci servono solo i riquadri di delimitazione, ma anche una localizzazione degli oggetti più precisa. Questa attività si chiama  **segmentazione**.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ai/quiz/23)

La segmentazione può essere vista come una **classificazione dei pixel**, mentre per **ogni** pixel dell'immagine dobbiamo prevederne la classe (*sfondo* che è una delle classi). Esistono due algoritmi principali di segmentazione:

* **Segmentazione semantica** indica solo la classe del pixel e non distingue tra oggetti diversi appartenenti alla stessa classe
* **Segmentazione delle istanze** suddivide le classi in istanze diverse.

Ad esempio, nella segmentazione delle istanze queste pecore sono oggetti diversi, mentre nella segmentazione semantica tutte le pecore sono rappresentate da un'unica classe.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/it/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Immagine tratta da [questo post del blog](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Esistono diverse architetture neurali per la segmentazione, ma hanno tutte la stessa struttura. In un certo senso, è simile all'autoencoder di cui hai imparato in precedenza, ma invece di scomporre l'immagine originale, il nostro obiettivo è scomporre una **maschera**. Di conseguenza, una rete di segmentazione è composta dalle seguenti parti:

* **Encoder** estrae le caratteristiche dall'immagine di input
* **Decoder** trasforma queste caratteristiche nell' **immagine della maschera**, con le stesse dimensioni e un numero di canali corrispondente al numero di classi.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/it/segm.92442f2cb42ff4fa.webp" width="80%">

> Immagine tratta da [questa pubblicazione](https://arxiv.org/pdf/2001.05566.pdf)

Dovremmo menzionare in particolare la funzione di perdita utilizzata per la segmentazione. Quando si usano gli autoencoder classici, dobbiamo misurare la somiglianza tra due immagini e possiamo usare l'errore quadratico medio (MSE) per farlo. Nella segmentazione, ogni pixel dell'immagine della maschera di destinazione rappresenta il numero della classe (codificato one-hot lungo la terza dimensione), quindi dobbiamo usare funzioni di perdita specifiche per la classificazione: la perdita di entropia incrociata, mediata su tutti i pixel. Se la maschera è binaria, si usa la **perdita di entropia incrociata binaria** (BCE) .

> ✅ La codifica one-hot è un modo per codificare l'etichetta di una classe in un vettore la cui lunghezza è pari al numero di classi. Dai un'occhiata a [questo articolo](https://datagy.io/sklearn-one-hot-encode/) su questa tecnica.

## Segmentazione per l'imaging medico

In questa lezione vedremo la segmentazione in azione, addestrando la rete a riconoscere i nevi umani (noti anche come nei) nelle immagini mediche. La fonte delle immagini è il database di immagini dermoscopiche PH², descritto nell'articolo del 2013 di [Mendonça e colleghi](https://doi.org/10.1109/EMBC.2013.6610779). Il precedente link all'archivio non è più disponibile e non sono stati verificati né un download autorizzato aggiornato né le relative condizioni. Prima di procedere, consulta la nota sulla configurazione del dataset in uno dei due notebook. Il dataset contiene 200 immagini di tre classi: nevo tipico, nevo atipico e melanoma. Tutte le immagini includono anche una **maschera** che delinea il nevo.

> ✅ Questa tecnica è particolarmente adatta a questo tipo di imaging medico, ma quali altre applicazioni pratiche ti vengono in mente?

<img alt="navi" src="../../../../../translated_images/it/navi.2f20b727910110ea.webp"/>

> Immagine tratta dal PH<sup>2</sup> Database

Addestreremo un modello per segmentare qualsiasi nevo dallo sfondo.

## ✍️ Esercizi: segmentazione semantica

Apri i notebook qui sotto per saperne di più sulle diverse architetture di segmentazione semantica, fare pratica e vederle in azione.

* [Segmentazione semantica con PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentazione semantica con TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Conclusione

La segmentazione è una tecnica molto potente per la classificazione delle immagini, che va oltre i riquadri di delimitazione e arriva alla classificazione a livello di pixel. È una tecnica utilizzata, tra le altre applicazioni, nell'imaging medico.

## 🚀 Sfida

La segmentazione del corpo è solo una delle attività più comuni che possiamo svolgere con le immagini di persone. Altri compiti importanti includono il **rilevamento dello scheletro** e il **rilevamento della posa**. Prova la libreria [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) per vedere come si può usare il rilevamento della posa.

## Ripasso e studio autonomo

Questo [articolo di Wikipedia](https://wikipedia.org/wiki/Image_segmentation) offre una buona panoramica delle varie applicazioni di questa tecnica. Approfondisci autonomamente i sottodomini della segmentazione delle istanze e della segmentazione panottica in questo ambito di ricerca.

## [Compito](lab/README.md)

In questo laboratorio, prova la **segmentazione del corpo umano** usando [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) disponibile su Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->