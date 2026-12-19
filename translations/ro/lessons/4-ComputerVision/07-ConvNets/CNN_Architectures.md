# Arhitecturi CNN bine cunoscute

### VGG-16

VGG-16 este o rețea care a obținut o acuratețe de 92,7% la clasificarea ImageNet top-5 în 2014. Structura straturilor sale este următoarea:

![Straturile ImageNet](../../../../../translated_images/ro/vgg-16-arch1.d901a5583b3a51ba.webp)

După cum puteți vedea, VGG urmează o arhitectură piramidală tradițională, care constă într-o succesiune de straturi de convoluție și pooling.

![Piramida ImageNet](../../../../../translated_images/ro/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagine de la [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet este o familie de modele propusă de Microsoft Research în 2015. Ideea principală din spatele ResNet este utilizarea unor **blocuri reziduale**:

<img src="../../../../../translated_images/ro/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Imagine din [această lucrare](https://arxiv.org/pdf/1512.03385.pdf)

Motivul utilizării unei conexiuni de identitate directe este să facem stratul să prezică **diferența** dintre rezultatul unui strat anterior și ieșirea blocului rezidual — de aici și denumirea de *rezidual*. Aceste blocuri sunt mult mai ușor de antrenat și se pot construi rețele foarte profunde prin stivuirea mai multor astfel de blocuri (cele mai comune variante sunt ResNet-50, ResNet-101 și ResNet-152, unde numărul indică numărul de straturi).

Vă puteți gândi și la această rețea ca la una capabilă să-și ajusteze complexitatea în funcție de setul de date. La început, când începeți să antrenați rețeaua, valorile ponderilor sunt mici, iar cea mai mare parte a semnalului trece prin straturile de identitate cu trecere directă. Pe măsură ce antrenarea avansează și ponderile devin mai mari, importanța parametrilor rețelei crește, iar rețeaua se ajustează pentru a dobândi puterea de reprezentare necesară clasificării corecte a imaginilor de antrenare.

### Google Inception

Arhitectura Google Inception duce această idee mai departe și construiește fiecare strat al rețelei ca o combinație de mai multe căi diferite:

<img src="../../../../../translated_images/ro/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Imagine de la [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Aici trebuie să evidențiem rolul convoluțiilor 1x1, deoarece, la prima vedere, acestea nu par să aibă sens. De ce am vrea să parcurgem imaginea cu un filtru 1x1? Totuși, trebuie să rețineți că filtrele de convoluție funcționează și cu mai multe canale de profunzime (inițial — culorile RGB, iar în straturile ulterioare — canale pentru diferite filtre), iar convoluția 1x1 este utilizată pentru a combina aceste canale de intrare folosind ponderi antrenabile diferite. Poate fi privită și ca o subeșantionare (pooling) de-a lungul dimensiunii canalelor.

Iată [o postare bună pe blog](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) pe această temă și [lucrarea originală](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet este o familie de modele de dimensiuni reduse, potrivite pentru dispozitive mobile. Folosiți-le dacă aveți resurse limitate și puteți sacrifica puțin din acuratețe. Ideea principală din spatele lor este așa-numita **convoluție separabilă în profunzime**, care permite reprezentarea filtrelor de convoluție ca o compoziție de convoluții spațiale și convoluții 1x1 de-a lungul canalelor de profunzime. Aceasta reduce semnificativ numărul de parametri, făcând rețeaua mai mică și, de asemenea, mai ușor de antrenat cu mai puține date.

Iată [o postare bună pe blog despre MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Concluzie

În această unitate, ați învățat conceptul principal din spatele rețelelor neuronale pentru viziune computerizată — rețelele convoluționale. Arhitecturile folosite în aplicații reale pentru clasificarea imaginilor, detectarea obiectelor și chiar generarea de imagini se bazează toate pe CNN-uri, doar că au mai multe straturi și folosesc câteva trucuri suplimentare de antrenare.

## 🚀 Provocare

În caietele însoțitoare, găsiți la final note despre cum puteți obține o acuratețe mai mare. Faceți câteva experimente pentru a vedea dacă puteți obține o acuratețe mai bună.

## [Chestionar de după curs](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Recapitulare și studiu individual

Deși CNN-urile sunt folosite cel mai frecvent pentru sarcini de viziune computerizată, ele sunt în general potrivite pentru extragerea tiparelor de dimensiune fixă. De exemplu, dacă lucrăm cu sunete, am putea dori să folosim CNN-uri pentru a căuta anumite tipare în semnalul audio — caz în care filtrele ar fi unidimensionale (iar acest CNN s-ar numi 1D-CNN). De asemenea, uneori se folosește un 3D-CNN pentru a extrage caracteristici din spații multidimensionale, de exemplu pentru anumite evenimente care au loc într-un videoclip — CNN-ul poate surprinde anumite tipare ale variației caracteristicilor în timp. Recapitulați și studiați individual și alte sarcini care pot fi realizate cu CNN-uri.

## [Temă](lab/README.md)

În acest laborator, sarcina voastră este să clasificați diferite rase de pisici și câini. Aceste imagini sunt mai complexe decât setul de date MNIST și au dimensiuni mai mari, iar numărul claselor este mai mare de 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->