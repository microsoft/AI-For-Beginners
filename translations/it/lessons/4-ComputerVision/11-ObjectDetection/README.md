# Rilevamento degli oggetti

I modelli di classificazione delle immagini che abbiamo esaminato finora prendevano un'immagine e producevano un risultato categoriale, come la classe «numero» in un problema MNIST. Tuttavia, in molti casi non vogliamo soltanto sapere che un'immagine ritrae degli oggetti: vogliamo poter determinare la loro posizione esatta. È proprio questo lo scopo del **rilevamento degli oggetti**.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Rilevamento degli oggetti](../../../../../translated_images/it/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Immagine tratta da [sito web di YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Un approccio ingenuo al rilevamento degli oggetti

Supponiamo di voler trovare un gatto in un'immagine. Un approccio molto ingenuo al rilevamento degli oggetti sarebbe il seguente:

1. Suddividere l'immagine in un certo numero di riquadri
2. Eseguire la classificazione delle immagini su ciascun riquadro.
3. Si può considerare che i riquadri che producono un'attivazione sufficientemente elevata contengano l'oggetto in questione.

![Rilevamento ingenuo degli oggetti](../../../../../translated_images/it/naive-detection.e7f1ba220ccd08c6.webp)

> *Immagine tratta da [Notebook dell'esercizio](ObjectDetection.ipynb)*

Tuttavia, questo approccio è tutt'altro che ideale, perché consente all'algoritmo di individuare il riquadro di delimitazione dell'oggetto solo in modo molto impreciso. Per determinare la posizione con maggiore precisione, dobbiamo eseguire una qualche forma di **regressione** per prevedere le coordinate dei riquadri di delimitazione; a tal fine, servono dataset specifici.

## Regressione per il rilevamento degli oggetti

[Questo post del blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) offre un'ottima introduzione semplice al rilevamento delle forme.

## Dataset per il rilevamento degli oggetti

Per questo compito potresti incontrare i seguenti dataset:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classi
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classi, riquadri di delimitazione e maschere di segmentazione

![COCO](../../../../../translated_images/it/coco-examples.71bc60380fa6cceb.webp)

## Metriche per il rilevamento degli oggetti

### Intersezione sull'unione

Per la classificazione delle immagini è facile misurare le prestazioni dell'algoritmo; per il rilevamento degli oggetti, invece, dobbiamo misurare sia la correttezza della classe, sia la precisione della posizione dedotta del riquadro di delimitazione. Per quest'ultima usiamo la cosiddetta **intersezione sull'unione** (IoU), che misura quanto si sovrappongono due riquadri (o due aree qualsiasi) .

![IoU](../../../../../translated_images/it/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 tratta da [questo eccellente post del blog sull'IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

L'idea è semplice: dividiamo l'area di intersezione tra due figure per l'area della loro unione. Per due aree identiche, l'IoU sarebbe 1, mentre per aree completamente disgiunte sarebbe 0. Negli altri casi, varia da 0 a 1. In genere consideriamo solo i riquadri di delimitazione per cui l'IoU supera un determinato valore.

### Precisione media

Supponiamo di voler misurare quanto bene viene riconosciuta una determinata classe di oggetti $C$ . Per misurarla, usiamo le metriche di **Precisione media** , calcolate nel modo seguente:

1. Consideriamo la curva precisione-richiamo, che mostra l'accuratezza in funzione del valore della soglia di rilevamento (da 0 a 1).
2. A seconda della soglia, verrà rilevato un numero maggiore o minore di oggetti nell'immagine e si otterranno valori diversi di precisione e richiamo.
3. La curva sarà simile a questa:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Immagine tratta da [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

La precisione media per una determinata classe $C$ è l'area sotto questa curva. Più precisamente, l'asse del richiamo è in genere suddiviso in 10 parti e la precisione viene calcolata come media in tutti quei punti:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP e IoU

Considereremo solo i rilevamenti per cui l'IoU supera un determinato valore. Ad esempio, nel dataset PASCAL VOC si assume in genere che $\mbox{IoU Threshold} = 0.5$ , mentre in COCO l'AP viene misurata per diversi valori della $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Immagine tratta da [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precisione media media - mAP

La metrica principale per il rilevamento degli oggetti si chiama **Precisione media media**, o **mAP**. È il valore della Precisione media, calcolato come media su tutte le classi di oggetti e, talvolta, anche su $\mbox{IoU Threshold}$. Più precisamente, il processo di calcolo della **mAP** è descritto
[in questo post del blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), e anche [qui con esempi di codice](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Soppressione dei massimi non locali

I rilevatori di solito prevedono diversi riquadri sovrapposti per lo stesso oggetto. Per mantenere un solo riquadro per oggetto, quasi tutti i rilevatori terminano con la **soppressione dei massimi non locali** (NMS):

1. Ordina i riquadri in base al punteggio di confidenza e mantieni quello con il punteggio migliore.
2. Scarta tutti i riquadri rimanenti che si sovrappongono al riquadro mantenuto con un'IoU superiore a una soglia (ad esempio 0.5) : molto probabilmente descrivono lo stesso oggetto.
3. Ripeti l'operazione con i riquadri rimanenti.

Una soglia di **punteggio** separata rimuove i riquadri con bassa confidenza. Insieme, questi due parametri controllano il compromesso tra oggetti mancati e falsi allarmi. Puoi implementare da te IoU, NMS e AP nel [notebook PyTorch](ObjectDetectionPyTorch.ipynb).

## Diversi approcci al rilevamento degli oggetti

Esistono due grandi categorie di algoritmi per il rilevamento degli oggetti:

* **Reti di proposte di regioni** (R-CNN, Fast R-CNN, Faster R-CNN). L'idea principale è generare **regioni di interesse** (ROI) e applicarvi una CNN, cercando l'attivazione massima. È un approccio in parte simile a quello ingenuo, con la differenza che le ROI vengono generate in modo più intelligente. Uno dei principali svantaggi di questi metodi è la lentezza, perché è necessario eseguire molte passate del classificatore CNN sull'immagine.
* **A singolo passaggio** (YOLO, SSD, RetinaNet) . In queste architetture, progettiamo la rete in modo che preveda sia le classi sia le ROI in un unico passaggio.

### R-CNN: CNN basata su regioni

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) utilizza [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) per generare una struttura gerarchica di regioni ROI, che vengono poi elaborate da estrattori di caratteristiche CNN e classificatori SVM per determinare la classe dell'oggetto, e dalla regressione lineare per determinare le *coordinate del riquadro di delimitazione* . [Articolo ufficiale](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/it/rcnn1.cae407020dfb1d1f.webp)

> *Immagine tratta da van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/it/rcnn2.2d9530bb83516484.webp)

> *Immagini tratte da [questo blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Questo approccio è simile a R-CNN, ma le regioni vengono definite dopo l'applicazione dei livelli convoluzionali.

![FRCNN](../../../../../translated_images/it/f-rcnn.3cda6d9bb4188875.webp)

> Immagine tratta da [articolo ufficiale](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

L'idea principale di questo approccio è usare una rete neurale per prevedere le ROI, tramite la cosiddetta *rete di proposte di regioni*. [Articolo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/it/faster-rcnn.8d46c099b87ef30a.webp)

> Immagine tratta da [articolo ufficiale](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: rete completamente convoluzionale basata su regioni

Questo algoritmo è ancora più veloce di Faster R-CNN. L'idea principale è la seguente:

1. Estraiamo le caratteristiche usando ResNet-101
1. Le caratteristiche vengono elaborate dalla **mappa dei punteggi sensibile alla posizione**. Ogni oggetto appartenente alle $C$ classi viene suddiviso in $k\per k$ regioni e addestriamo la rete a prevedere le parti degli oggetti.
1. Per ciascuna parte delle $k\per k$ regioni, tutte le reti votano per le classi degli oggetti e viene selezionata la classe che riceve il maggior numero di voti.

![immagine r-fcn](../../../../../translated_images/it/r-fcn.13eb88158b99a3da.webp)

> Immagine tratta da [articolo ufficiale](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO è un algoritmo in tempo reale a singolo passaggio. L'idea principale è la seguente:

 * L'immagine viene suddivisa in $S\per S$ regioni
 * Per ogni regione, la **CNN** prevede $n$ possibili oggetti, le *coordinate del riquadro di delimitazione* e la *probabilità di*=*confidenza* * IoU.

 ![YOLO](../../../../../translated_images/it/yolo.a2648ec82ee8bb4e.webp)

> Immagine tratta da [articolo ufficiale](https://arxiv.org/abs/1506.02640)

### Altri algoritmi

* RetinaNet: [articolo ufficiale](https://arxiv.org/abs/1708.02002)
   - [Implementazione PyTorch in Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementazione Keras](https://github.com/fizyr/keras-retinanet)
   - [Rilevamento degli oggetti con RetinaNet](https://keras.io/examples/vision/retinanet/) negli esempi Keras
* SSD (Single Shot Detector): [articolo ufficiale](https://arxiv.org/abs/1512.02325)

### Rilevatori moderni

Il rilevamento degli oggetti è un campo in rapida evoluzione e le architetture qui sopra sono alla base dei metodi utilizzati oggi:

* La **famiglia YOLO** ha continuato a evolversi ben oltre la versione originale (YOLOv2, v3, ... e i modelli mantenuti di [Ultralytics YOLO](https://docs.ultralytics.com/) modelli). Questi modelli sono diffusi nelle applicazioni in tempo reale e sono facili da usare con poche righe di Python.
* **DETR** ([articolo](https://arxiv.org/abs/2005.12872)) usa un transformer per prevedere direttamente un *insieme* di riquadri di dimensione fissa, quindi non necessita di NMS né di proposte di regioni progettate manualmente. I modelli DETR preaddestrati sono disponibili nella libreria [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* I rilevatori Faster R-CNN, RetinaNet, SSD e altri, preaddestrati su COCO, sono disponibili pronti all'uso in [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). In pratica, spesso si parte da un modello di questo tipo e lo si perfeziona sui propri dati.

## ✍️ Esercizi: rilevamento degli oggetti

Prosegui il tuo apprendimento con i seguenti notebook:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - l'approccio ingenuo basato su riquadri e un semplice modello di regressione dei riquadri di delimitazione in Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implementa da zero IoU, soppressione dei massimi non locali e Precisione media, ed esegui un rilevatore di oggetti preaddestrato `torchvision` su un'immagine reale.

## Conclusione

In questa lezione hai fatto una rapida panoramica dei vari metodi per eseguire il rilevamento degli oggetti!

## 🚀 Sfida

Leggi questi articoli e notebook su YOLO e prova a usarli

* [Un buon post del blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) che descrive YOLO
 * [Sito ufficiale](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementazione Keras](https://github.com/experiencor/keras-yolo2), [notebook passo dopo passo](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementazione Keras](https://github.com/experiencor/keras-yolo2), [notebook passo dopo passo](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ripasso e studio autonomo

* [Rilevamento degli oggetti](https://tjmachinelearning.com/lectures/1718/obj/) di Nikhil Sardana
* [Un buon confronto tra algoritmi di rilevamento degli oggetti](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Rassegna degli algoritmi di deep learning per il rilevamento degli oggetti](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Introduzione passo dopo passo agli algoritmi di base per il rilevamento degli oggetti](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementazione di Faster R-CNN in Python per il rilevamento degli oggetti](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Compito: rilevamento degli oggetti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->