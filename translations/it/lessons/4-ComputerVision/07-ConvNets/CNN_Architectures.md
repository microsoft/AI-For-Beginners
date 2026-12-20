# Architetture CNN famose

### VGG-16

VGG-16 è una rete che nel 2014 ha raggiunto un'accuratezza del 92,7% nella classificazione top-5 di ImageNet. Ha la seguente struttura a livelli:

![Livelli di ImageNet](../../../../../translated_images/it/vgg-16-arch1.d901a5583b3a51ba.webp)

Come si può vedere, VGG segue un'architettura piramidale tradizionale, costituita da una sequenza di livelli di convoluzione e pooling.

![Piramide di ImageNet](../../../../../translated_images/it/vgg-16-arch.64ff2137f50dd49f.webp)

> Immagine da [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet è una famiglia di modelli proposta da Microsoft Research nel 2015. L'idea principale di ResNet è utilizzare **blocchi residui**:

<img src="../../../../../translated_images/it/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Immagine da [questo articolo](https://arxiv.org/pdf/1512.03385.pdf)

Il motivo per cui si utilizza un passaggio diretto tramite identità è fare in modo che il nostro livello predica **la differenza** tra il risultato di un livello precedente e l'output del blocco residuo, da cui deriva il nome *residuo*. Questi blocchi sono molto più facili da addestrare e, impilandone molti, si possono costruire reti molto profonde (le varianti più comuni sono ResNet-50, ResNet-101 e ResNet-152, dove il numero indica il conteggio dei livelli).

Si può anche pensare a questa rete come a una rete in grado di adattare la propria complessità al dataset. All'inizio dell'addestramento, i valori dei pesi sono piccoli e la maggior parte del segnale passa attraverso i livelli di identità diretti. Man mano che l'addestramento procede e i pesi diventano più grandi, aumenta l'importanza dei parametri della rete e la rete si adatta per raggiungere la capacità espressiva necessaria a classificare correttamente le immagini di addestramento.

### Google Inception

L'architettura Google Inception porta questa idea un passo avanti e costruisce ogni livello della rete come combinazione di diversi percorsi:

<img src="../../../../../translated_images/it/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Immagine da [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Qui è importante sottolineare il ruolo delle convoluzioni 1x1, perché inizialmente non hanno molto senso. Perché dovremmo passare sull'immagine un filtro 1x1? Bisogna però ricordare che i filtri convoluzionali operano anche su diversi canali di profondità (inizialmente, i colori RGB; nei livelli successivi, i canali corrispondenti a filtri diversi), e la convoluzione 1x1 viene usata per combinare questi canali di ingresso tramite diversi pesi addestrabili. Può anche essere vista come un sottocampionamento (pooling) lungo la dimensione dei canali.

Ecco [un buon articolo sul blog](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) sull'argomento e [l'articolo originale](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet è una famiglia di modelli di dimensioni ridotte, adatti ai dispositivi mobili. Usali se le risorse a disposizione sono limitate e puoi rinunciare a un po' di accuratezza. L'idea principale alla base di questi modelli è la cosiddetta **convoluzione separabile in profondità**, che consente di rappresentare i filtri convoluzionali come una composizione di convoluzioni spaziali e di convoluzioni 1x1 sui canali di profondità. Questo riduce notevolmente il numero di parametri, rendendo la rete più piccola e anche più facile da addestrare con meno dati.

Ecco [un buon articolo sul blog dedicato a MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusione

In questa unità hai imparato il concetto fondamentale alla base delle reti neurali per la visione artificiale: le reti convoluzionali. Le architetture reali che alimentano i sistemi di classificazione delle immagini, rilevamento degli oggetti e persino generazione di immagini si basano tutte sulle CNN, con più livelli e alcuni accorgimenti aggiuntivi per l'addestramento.

## 🚀 Sfida

Nei notebook allegati, in fondo trovi alcune note su come ottenere un'accuratezza maggiore. Fai qualche esperimento per vedere se riesci a raggiungere un'accuratezza più elevata.

## [Quiz successivo alla lezione](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Ripasso e studio autonomo

Sebbene le CNN siano usate più spesso per attività di visione artificiale, sono generalmente efficaci nell'estrarre schemi di dimensioni fisse. Per esempio, se lavoriamo con i suoni, possiamo usare le CNN anche per cercare schemi specifici nel segnale audio: in questo caso i filtri sarebbero monodimensionali (e questa CNN si chiamerebbe 1D-CNN). Inoltre, a volte si usano le 3D-CNN per estrarre caratteristiche in uno spazio multidimensionale, come nel caso di determinati eventi che si verificano in un video: la CNN può rilevare schemi specifici di variazione delle caratteristiche nel tempo. Fai un po' di ripasso e studia autonomamente altre attività che si possono svolgere con le CNN.

## [Compito](lab/README.md)

In questo laboratorio ti viene chiesto di classificare diverse razze di cani e gatti. Queste immagini sono più complesse e hanno dimensioni maggiori rispetto al dataset MNIST; inoltre, le classi sono più di 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->