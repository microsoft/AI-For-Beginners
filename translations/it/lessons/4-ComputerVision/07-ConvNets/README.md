# Reti neurali convoluzionali

Abbiamo già visto che le reti neurali sono piuttosto efficaci nel gestire le immagini e che persino un percettrone a un solo strato è in grado di riconoscere le cifre scritte a mano del dataset MNIST con una precisione ragionevole. Tuttavia, il dataset MNIST è molto particolare: tutte le cifre sono centrate nell'immagine, il che rende il compito più semplice.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Nella vita reale, vogliamo essere in grado di riconoscere gli oggetti in un'immagine indipendentemente dalla loro posizione esatta. La visione artificiale è diversa dalla classificazione generica, perché quando cerchiamo un determinato oggetto nell'immagine, esploriamo l'immagine alla ricerca di alcuni **schemi** e delle loro combinazioni. Per esempio, quando cerchiamo un gatto, potremmo prima cercare linee orizzontali, che possono formare i baffi; poi una certa combinazione di baffi può indicarci che si tratta proprio dell'immagine di un gatto. La posizione relativa e la presenza di determinati schemi sono importanti, non la loro posizione esatta nell'immagine.

Per estrarre gli schemi, useremo il concetto di **filtri convoluzionali**. Come sapete, un'immagine è rappresentata da una matrice 2D o da un tensore 3D con profondità di colore. Applicare un filtro significa prendere una matrice relativamente piccola, il **kernel del filtro** e calcolare, per ogni pixel dell'immagine originale, la media ponderata con i punti vicini. Possiamo immaginarlo come una piccola finestra che scorre su tutta l'immagine e calcola la media di tutti i pixel in base ai pesi della matrice del kernel del filtro.

![Filtro per i bordi verticali](../../../../../translated_images/it/filter-vert.b7148390ca0bc356.webp) | ![Filtro per i bordi orizzontali](../../../../../translated_images/it/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Immagine di Dmitry Soshnikov

Per esempio, applicando filtri 3x3 per i bordi verticali e orizzontali alle cifre MNIST, possiamo ottenere delle evidenziazioni (ad es. valori elevati) in corrispondenza dei bordi verticali e orizzontali dell'immagine originale. Quindi, questi due filtri possono essere usati per «cercare» i bordi. Analogamente, possiamo progettare filtri diversi per cercare altri schemi di basso livello:

<img src="../../../../../translated_images/it/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Immagine della [banca di filtri Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Tuttavia, anche se possiamo progettare manualmente i filtri per estrarre alcuni schemi, possiamo anche progettare la rete in modo che impari automaticamente gli schemi. Questa è una delle idee principali alla base delle CNN.

## Idee principali alla base delle CNN

Il funzionamento delle CNN si basa sulle seguenti idee importanti:

* I filtri convoluzionali possono estrarre schemi
* Possiamo progettare la rete in modo che i filtri vengano addestrati automaticamente
* Possiamo usare lo stesso approccio per trovare schemi nelle caratteristiche di alto livello, non solo nell'immagine originale. L'estrazione delle caratteristiche nelle CNN opera quindi su una gerarchia di caratteristiche, a partire dalle combinazioni di pixel di basso livello fino ad arrivare a combinazioni di parti dell'immagine di livello superiore.

![Estrazione gerarchica delle caratteristiche](../../../../../translated_images/it/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Immagine tratta da [un articolo di Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), basato sulla [loro ricerca](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Esercizi: reti neurali convoluzionali

Continuiamo a esplorare il funzionamento delle reti neurali convoluzionali e come ottenere filtri addestrabili, svolgendo le attività nei relativi notebook:

* [Reti neurali convoluzionali - PyTorch](ConvNetsPyTorch.ipynb)
* [Reti neurali convoluzionali - TensorFlow](ConvNetsTF.ipynb)

## Architettura a piramide

La maggior parte delle CNN usate per l'elaborazione delle immagini segue la cosiddetta architettura a piramide. Il primo livello convoluzionale applicato alle immagini originali ha in genere un numero relativamente basso di filtri (8-16), che corrispondono a diverse combinazioni di pixel, come linee orizzontali/e verticali dei tratti. Al livello successivo, riduciamo la dimensione spaziale della rete e aumentiamo il numero di filtri, che corrisponde a un maggior numero di possibili combinazioni di caratteristiche semplici. A ogni livello, man mano che ci avviciniamo al classificatore finale, le dimensioni spaziali dell'immagine diminuiscono e il numero di filtri aumenta.

Come esempio, esaminiamo l'architettura di VGG-16, una rete che nel 2014 ha raggiunto una precisione del 92,7% nella classificazione top-5 di ImageNet:

![Livelli di ImageNet](../../../../../translated_images/it/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramide di ImageNet](../../../../../translated_images/it/vgg-16-arch.64ff2137f50dd49f.webp)

> Immagine tratta da [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Architetture CNN più note

[Continua lo studio delle architetture CNN più note](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->