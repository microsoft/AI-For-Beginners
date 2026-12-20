# Rilevamento degli oggetti

I modelli di classificazione delle immagini che abbiamo esaminato finora prendevano un'immagine e producevano un risultato categoriale, come la classe «numero» in un problema MNIST. Tuttavia, in molti casi non vogliamo sapere soltanto che un'immagine raffigura degli oggetti: vogliamo essere in grado di determinarne la posizione esatta. È proprio questo l'obiettivo del **rilevamento degli oggetti**.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Rilevamento degli oggetti](../../../../../translated_images/it/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Immagine da [sito web di YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Un approccio ingenuo al rilevamento degli oggetti

Supponiamo di voler trovare un gatto in un'immagine: un approccio molto ingenuo al rilevamento degli oggetti sarebbe il seguente:

1. Suddividere l'immagine in un certo numero di tasselli
2. Eseguire la classificazione delle immagini su ogni tassello.
3. Si può considerare che i tasselli con un'attivazione sufficientemente elevata contengano l'oggetto in questione.

![Rilevamento ingenuo degli oggetti](../../../../../translated_images/it/naive-detection.e7f1ba220ccd08c6.webp)

> *Immagine da [Notebook degli esercizi](ObjectDetection.ipynb)*

Tuttavia, questo approccio è tutt'altro che ideale, perché consente all'algoritmo di individuare il riquadro di delimitazione dell'oggetto solo in modo molto impreciso. Per localizzarlo con maggiore precisione, dobbiamo eseguire una qualche forma di **regressione** per prevedere le coordinate dei riquadri di delimitazione; a questo scopo servono dataset specifici.

## Regressione per il rilevamento degli oggetti

[Questo articolo del blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) offre un'ottima e semplice introduzione al rilevamento delle forme.

## Dataset per il rilevamento degli oggetti

Per questo compito potresti imbatterti nei seguenti dataset:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classi
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classi, riquadri di delimitazione e maschere di segmentazione

![COCO](../../../../../translated_images/it/coco-examples.71bc60380fa6cceb.webp)

## Metriche di rilevamento degli oggetti

### Intersezione su unione

Mentre per la classificazione delle immagini è facile misurare le prestazioni dell'algoritmo, per il rilevamento degli oggetti dobbiamo misurare sia la correttezza della classe, sia la precisione della posizione stimata del riquadro di delimitazione. Per quest'ultima usiamo la cosiddetta **Intersezione su unione** (IoU), che misura quanto si sovrappongono due riquadri (o due aree qualsiasi) .

![IoU](../../../../../translated_images/it/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 da [questo eccellente articolo del blog sull'IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

L'idea è semplice: dividiamo l'area di intersezione tra due figure per l'area della loro unione. Per due aree identiche, l'IoU sarebbe 1, mentre per aree completamente disgiunte sarebbe 0. Negli altri casi varia da 0 a 1. In genere consideriamo solo i riquadri di delimitazione il cui valore IoU supera una determinata soglia.

### Average Precision

Supponiamo di voler misurare quanto bene viene riconosciuta una determinata classe di oggetti $C$ . Per misurarla usiamo le metriche di **Average Precision** , che si calcola nel modo seguente:

1. Consideriamo la curva Precision-Recall, che mostra la precisione in funzione del valore della soglia di rilevamento (da 0 a 1).
2. A seconda della soglia, verrà rilevato nell'immagine un numero maggiore o minore di oggetti e si otterranno valori diversi di precisione e richiamo.
3. La curva sarà simile a questa:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Immagine da [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

L'Average Precision per una determinata classe $C$ è l'area sotto questa curva. Più precisamente, l'asse del richiamo viene in genere suddiviso in 10 parti e la precisione viene calcolata come media su tutti quei punti:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP e IoU

Considereremo solo i rilevamenti per i quali l'IoU supera una determinata soglia. Per esempio, nel dataset PASCAL VOC si assume in genere che $\mbox{Soglia IoU} = 0.5$ mentre in COCO l'AP viene misurata per diversi valori della $\mbox{soglia IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Immagine da [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision - mAP

La metrica principale per il rilevamento degli oggetti si chiama **Mean Average Precision**, o **mAP**. È il valore dell'Average Precision mediato su tutte le classi di oggetti e talvolta anche su $\mbox{Soglia IoU}$. Più in dettaglio, la procedura per calcolare la **mAP** è descritta
[in questo articolo del blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), e anche [qui, con esempi di codice](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Soppressione dei massimi non locali

I rilevatori di solito prevedono diversi riquadri sovrapposti per lo stesso oggetto. Per mantenerne uno solo per oggetto, quasi tutti i rilevatori terminano con la **soppressione dei massimi non locali** (NMS):

1. Ordina i riquadri in base al punteggio di confidenza e mantieni quello migliore.
2. Scarta tutti i riquadri rimanenti che si sovrappongono a quello mantenuto con un valore IoU superiore a una soglia (per esempio 0,5) : molto probabilmente descrivono lo stesso oggetto.
3. Ripeti l'operazione con i riquadri rimanenti.

Una soglia **di punteggio** separata rimuove i riquadri con bassa confidenza. Insieme, questi due parametri controllano il compromesso tra oggetti mancati e falsi allarmi. Puoi implementare da te IoU, NMS e AP nel [notebook PyTorch](ObjectDetectionPyTorch.ipynb).

## Diversi approcci al rilevamento degli oggetti

Esistono due grandi categorie di algoritmi per il rilevamento degli oggetti:

* **Reti di proposte di regioni** (R-CNN, Fast R-CNN, Faster R-CNN). L'idea principale è generare **regioni di interesse** (ROI) ed eseguire una CNN su di esse, cercando l'attivazione massima. È un approccio simile a quello ingenuo, con la differenza che le ROI vengono generate in modo più intelligente. Uno dei principali svantaggi di questi metodi è la lentezza, perché dobbiamo eseguire molti passaggi del classificatore CNN sull'immagine.
* **A passaggio singolo** (YOLO, SSD, RetinaNet) metodi. In queste architetture progettiamo la rete in modo che preveda classi e ROI in un solo passaggio.

### R-CNN: CNN basata su regioni

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) usa [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) per generare una struttura gerarchica di regioni ROI, che vengono poi passate a estrattori di caratteristiche CNN e classificatori SVM per determinare la classe dell'oggetto, e a una regressione lineare per determinare le coordinate del *riquadro di delimitazione* . [Articolo ufficiale](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/it/rcnn1.cae407020dfb1d1f.webp)

> *Immagine da van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/it/rcnn2.2d9530bb83516484.webp)

> *Immagini da [questo blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Questo approccio è simile a R-CNN, ma le regioni vengono definite dopo l'applicazione dei livelli convoluzionali.

![FRCNN](../../../../../translated_images/it/f-rcnn.3cda6d9bb4188875.webp)

> Immagine da [l'articolo ufficiale](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

L'idea principale di questo approccio è usare una rete neurale per prevedere le ROI: la cosiddetta *Region Proposal Network*. [Articolo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/it/faster-rcnn.8d46c099b87ef30a.webp)

> Immagine da [l'articolo ufficiale](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: rete completamente convoluzionale basata su regioni

Questo algoritmo è ancora più veloce di Faster R-CNN. L'idea principale è la seguente:

1. Estraiamo le caratteristiche usando ResNet-101
1. Le caratteristiche vengono elaborate da una **mappa di punteggi sensibile alla posizione**. Ogni oggetto delle $C$ classi viene suddiviso in $k\per k$ regioni e addestriamo il modello a prevedere le parti degli oggetti.
1. Per ogni parte delle $k\per k$ regioni, tutte le reti votano per le classi degli oggetti e viene selezionata la classe che riceve il maggior numero di voti.

![immagine r-fcn](../../../../../translated_images/it/r-fcn.13eb88158b99a3da.webp)

> Immagine tratta dall' [articolo ufficiale](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO è un algoritmo in tempo reale a passaggio singolo. L'idea principale è la seguente:

 * L'immagine viene suddivisa in $S\per S$ regioni
 * Per ogni regione, la **CNN** prevede $n$ possibili oggetti, le coordinate del *riquadro di delimitazione* e la probabilità di *confidenza*=*dell'* * IoU.

 ![YOLO](../../../../../translated_images/it/yolo.a2648ec82ee8bb4e.webp)

> Immagine tratta dall' [articolo ufficiale](https://arxiv.org/abs/1506.02640)

### Altri algoritmi

* RetinaNet: [articolo ufficiale](https://arxiv.org/abs/1708.02002)
   - [Implementazione PyTorch in Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementazione Keras](https://github.com/fizyr/keras-retinanet) (storica, non aggiornata da marzo 2023)
   - [Rilevamento degli oggetti con RetinaNet](https://keras.io/examples/vision/retinanet/) negli esempi Keras
* SSD (Single Shot Detector): [articolo ufficiale](https://arxiv.org/abs/1512.02325)

### Rilevatori moderni

Il rilevamento degli oggetti è un campo in rapida evoluzione e le architetture descritte sopra sono alla base dei metodi usati oggi:

* La **famiglia YOLO** ha continuato a evolversi ben oltre la versione originale (YOLOv2, v3, ... e i modelli mantenuti [Ultralytics YOLO](https://docs.ultralytics.com/) modelli). Questi modelli sono diffusi nelle applicazioni in tempo reale e sono facili da usare con poche righe di Python.
* **DETR** ([articolo](https://arxiv.org/abs/2005.12872)) usa un transformer per prevedere un *insieme* di riquadri di dimensione fissa direttamente, quindi non ha bisogno di NMS né di proposte di regioni progettate manualmente. I modelli DETR preaddestrati sono disponibili nella libreria [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* I modelli preaddestrati Faster R-CNN, RetinaNet, SSD e altri rilevatori addestrati su COCO sono disponibili direttamente in [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). In pratica, spesso si parte da uno di questi modelli e lo si perfeziona sui propri dati.

## ✍️ Esercizi: rilevamento degli oggetti

Continua ad approfondire con i seguenti notebook:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - l'approccio ingenuo basato sui tasselli e un semplice modello di regressione dei riquadri di delimitazione in Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implementare da zero IoU, soppressione dei massimi non locali e Average Precision, ed eseguire un rilevatore di oggetti preaddestrato `torchvision` su un'immagine reale.

## Conclusione

In questa lezione hai esplorato rapidamente i diversi modi in cui è possibile eseguire il rilevamento degli oggetti!

## 🚀 Sfida

Leggi questi articoli e notebook su YOLO. Sono risorse storiche: trattano YOLO originale e YOLOv2 e usano codice dell'epoca di Keras 2 e TensorFlow 1, che non viene aggiornato dal 2023; leggili quindi per comprenderne le idee, non per eseguirli. Per provare un rilevatore, usa i modelli torchvision preaddestrati in [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) oppure i modelli aggiornati [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Un buon articolo del blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) che descrive YOLO (2018)
 * [Sito ufficiale](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementazione Keras](https://github.com/experiencor/keras-yolo2) (storica, aggiornata l'ultima volta a marzo 2023), [notebook passo passo](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementazione Keras](https://github.com/experiencor/keras-yolo2) (storica), [notebook passo passo](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ripasso e studio autonomo

* [Rilevamento degli oggetti](https://tjmachinelearning.com/lectures/1718/obj/) di Nikhil Sardana
* [Un buon confronto tra algoritmi di rilevamento degli oggetti](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Rassegna degli algoritmi di deep learning per il rilevamento degli oggetti](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Introduzione passo passo agli algoritmi fondamentali per il rilevamento degli oggetti](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementazione di Faster R-CNN in Python per il rilevamento degli oggetti](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Compito: Rilevamento degli oggetti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->