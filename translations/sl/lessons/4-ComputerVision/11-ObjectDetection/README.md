# Zaznavanje objektov

Modeli za klasifikacijo slik, s katerimi smo se ukvarjali doslej, so kot vhod sprejeli sliko in vrnili kategorični rezultat, na primer razred »število« pri problemu MNIST. Vendar v mnogih primerih ne želimo le vedeti, da so na sliki objekti – želimo določiti njihovo natančno lokacijo. To je prav namen **zaznavanja objektov**.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Zaznavanje objektov](../../../../../translated_images/sl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Slika s spletnega mesta [YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Preprost pristop k zaznavanju objektov

Če bi želeli na sliki poiskati mačko, bi bil zelo preprost pristop k zaznavanju objektov naslednji:

1. Sliko razdelimo na več ploščic
2. Na vsaki ploščici izvedemo klasifikacijo slike.
3. Ploščice z dovolj visoko aktivacijo lahko obravnavamo kot območja, ki vsebujejo zadevni objekt.

![Preprosto zaznavanje objektov](../../../../../translated_images/sl/naive-detection.e7f1ba220ccd08c6.webp)

> *Slika iz [zvezka z vajami](ObjectDetection.ipynb)*

Vendar ta pristop še zdaleč ni idealen, saj algoritmu omogoča le zelo nenatančno določanje omejevalnega okvira objekta. Za natančnejše določanje lokacije moramo uporabiti nekakšno **regresijo** za napoved koordinat omejevalnih okvirjev – za to pa potrebujemo posebne nabore podatkov.

## Regresija za zaznavanje objektov

[Ta objava na blogu](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ponuja odličen uvod v zaznavanje oblik.

## Nabori podatkov za zaznavanje objektov

Pri tej nalogi lahko naletite na naslednje nabore podatkov:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 razredov
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 razredov, omejevalni okvirji in maske segmentacije

![COCO](../../../../../translated_images/sl/coco-examples.71bc60380fa6cceb.webp)

## Metrike zaznavanja objektov

### Presek nad unijo

Pri klasifikaciji slik je uspešnost algoritma preprosto izmeriti, pri zaznavanju objektov pa moramo meriti tako pravilnost razreda kot tudi natančnost določene lokacije omejevalnega okvirja. Za slednje uporabimo tako imenovani **presek nad unijo** (IoU), ki meri, kako dobro se prekrivata dva okvirja (ali poljubni območji) .

![IoU](../../../../../translated_images/sl/iou_equation.9a4751d40fff4e11.webp)

> *Slika 2 iz [te odlične objave na blogu o IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Zamisel je preprosta – površino preseka dveh likov delimo s površino njune unije. Pri dveh enakih območjih je IoU enak 1, pri povsem ločenih območjih pa 0. Sicer zavzame vrednosti med 0 in 1. Običajno upoštevamo le tiste omejevalne okvirje, pri katerih je IoU višji od določene vrednosti.

### Povprečna natančnost

Predpostavimo, da želimo izmeriti, kako dobro je prepoznan določen razred objektov $C$ . Za merjenje uporabimo metriko **povprečna natančnost** , ki se izračuna takole:

1. Oglejmo si krivuljo natančnosti in priklica, ki prikazuje natančnost glede na vrednost praga zaznave (od 0 do 1).
2. Glede na prag bomo na sliki zaznali več ali manj objektov, vrednosti natančnosti in priklica pa bodo različne.
3. Krivulja bo videti takole:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Slika iz [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Povprečna natančnost za dani razred $C$ je površina pod to krivuljo. Natančneje, os priklica je običajno razdeljena na 10 delov, natančnost pa se povpreči čez vse te točke:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP in IoU

Upoštevali bomo le zaznave, pri katerih je IoU nad določeno vrednostjo. V naboru podatkov PASCAL VOC se na primer običajno predpostavlja $\mbox{Prag IoU} = 0.5$ , medtem ko se v COCO AP meri pri različnih vrednostih $\mbox{Prag IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Slika iz [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Srednja povprečna natančnost – mAP

Glavna metrika za zaznavanje objektov se imenuje **srednja povprečna natančnost**, oziroma **mAP**. To je povprečna natančnost, izračunana kot povprečje čez vse razrede objektov, včasih pa tudi čez $\mbox{Prag IoU}$. Podrobnejši opis postopka izračuna **mAP** je na voljo
[v tej objavi na blogu](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)in tudi [tukaj s primeri kode](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Zatiranje nemaksimumov

Detektorji običajno napovejo več prekrivajočih se okvirjev za isti objekt. Da bi za vsak objekt ohranili le en okvir, skoraj vsak detektor zaključi z algoritmom **zatiranja nemaksimumov** (NMS):

1. Okvirje razvrstimo po stopnji zaupanja in obdržimo najboljšega.
2. Zavržemo vse preostale okvirje, ki se z obdržanim prekrivajo za več kot določa prag IoU (npr. 0,5) – najverjetneje opisujejo isti objekt.
3. Postopek ponovimo s preostalimi okvirji.

Ločen **prag zaupanja** odstrani okvirje z nizkim zaupanjem. Ta dva parametra skupaj uravnavata kompromis med spregledanimi objekti in lažnimi alarmi. IoU, NMS in AP lahko sami implementirate v [zvezku PyTorch](ObjectDetectionPyTorch.ipynb).

## Različni pristopi k zaznavanju objektov

Algoritme za zaznavanje objektov lahko razdelimo v dve široki skupini:

* **mreže za predloge regij** (R-CNN, Fast R-CNN, Faster R-CNN). Glavna zamisel je ustvariti **interesna območja** (ROI) in na njih izvesti CNN ter poiskati največjo aktivacijo. To je nekoliko podobno preprostemu pristopu, le da so ROI-ji ustvarjeni na pametnejši način. Ena glavnih pomanjkljivosti teh metod je počasnost, saj moramo klasifikator CNN večkrat pognati na isti sliki.
* **Enoprehodne** (YOLO, SSD, RetinaNet) metode. Pri teh arhitekturah omrežje zasnujemo tako, da v enem prehodu napove tako razrede kot ROI-je.

### R-CNN: konvolucijska nevronska mreža na podlagi regij

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) uporablja [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) za ustvarjanje hierarhične strukture območij ROI, ki se nato posredujejo ekstraktorjem značilk CNN in klasifikatorjem SVM za določitev razreda objekta, linearna regresija pa določi koordinate *omejevalnega okvirja* . [Uradni članek](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/sl/rcnn1.cae407020dfb1d1f.webp)

> *Slika iz članka van de Sande idr., ICCV’11*

![RCNN-1](../../../../../translated_images/sl/rcnn2.2d9530bb83516484.webp)

> *Slike iz [tega bloga](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Ta pristop je podoben R-CNN, vendar so regije določene po uporabi konvolucijskih plasti.

![FRCNN](../../../../../translated_images/sl/f-rcnn.3cda6d9bb4188875.webp)

> Slika iz [uradnega članka](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Glavna zamisel tega pristopa je uporaba nevronske mreže za napoved ROI-jev – tako imenovane *mreže za predloge regij*. [Članek](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/sl/faster-rcnn.8d46c099b87ef30a.webp)

> Slika iz [uradnega članka](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: popolnoma konvolucijska mreža na podlagi regij

Ta algoritem je še hitrejši od Faster R-CNN. Glavna zamisel je naslednja:

1. Značilke pridobimo z uporabo ResNet-101
1. Značilke obdela **na položaj občutljiv zemljevid rezultatov**. Vsak objekt iz $C$ razredov razdelimo na $k\krat k$ regij, nato pa se učimo napovedovati dele objektov.
1. Za vsak del iz $k\krat k$ regij vsa omrežja glasujejo za razrede objektov, izbran pa je razred z največ glasovi.

![Slika r-fcn](../../../../../translated_images/sl/r-fcn.13eb88158b99a3da.webp)

> Slika iz [uradnega članka](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO je enoprehodni algoritem za delovanje v realnem času. Glavna zamisel je naslednja:

 * Sliko razdelimo na $S\krat S$ regij
 * Za vsako regijo **CNN** napove $n$ možnih objektov, *koordinate* omejevalnega okvirja in *verjetnost*=*zaupanja* * IoU.

 ![YOLO](../../../../../translated_images/sl/yolo.a2648ec82ee8bb4e.webp)

> Slika iz [uradnega članka](https://arxiv.org/abs/1506.02640)

### Drugi algoritmi

* RetinaNet: [uradni članek](https://arxiv.org/abs/1708.02002)
   - [implementacija PyTorch v Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [implementacija Keras](https://github.com/fizyr/keras-retinanet) (zgodovinska, od marca 2023 ni bila posodobljena)
   - [zaznavanje objektov z RetinaNet](https://keras.io/examples/vision/retinanet/) v primerih Keras
* SSD (detektor z enim posnetkom): [uradni članek](https://arxiv.org/abs/1512.02325)

### Sodobni detektorji

Zaznavanje objektov je hitro razvijajoče se področje, zgornje arhitekture pa so temelj današnjih pristopov:

* Družina **YOLO** se je še naprej razvijala daleč prek izvirne različice (YOLOv2, v3, ... in vzdrževani modeli [Ultralytics YOLO](https://docs.ultralytics.com/) modeli). Ti modeli so priljubljeni za aplikacije v realnem času in jih je mogoče preprosto uporabljati z le nekaj vrsticami kode Python.
* **DETR** ([članek](https://arxiv.org/abs/2005.12872)) uporablja transformator za neposredno napoved nabora *škatel* , katerih velikost je določena, zato ne potrebuje NMS ali ročno zasnovanih predlogov regij. Vnaprej naučeni modeli DETR so na voljo v knjižnici [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Vnaprej naučeni modeli Faster R-CNN, RetinaNet, SSD in drugi detektorji, naučeni na COCO, so že na voljo v [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). V praksi boste pogosto začeli s takim modelom in ga dodatno naučili na svojih podatkih.

## ✍️ Vaje: Zaznavanje objektov

Učenje nadaljujte v naslednjih zvezkih:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – preprost pristop s ploščicami in model za regresijo omejevalnih okvirjev v Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementirajte IoU, zatiranje nemaksimumov in povprečno natančnost od začetka ter zaženite vnaprej naučen detektor objektov `torchvision` na pravi sliki.

## Zaključek

V tej lekciji ste na hitro spoznali različne načine izvajanja zaznavanja objektov!

## 🚀 Izziv

Preberite te članke in zvezke o YOLO. So zgodovinski: obravnavajo izvirni YOLO in YOLOv2 ter uporabljajo kodo iz obdobja Keras 2 in TensorFlow 1, ki ni bila posodobljena od leta 2023, zato jih preberite, da razumete zamisli, ne pa da bi kodo zagnali. Če želite sami preizkusiti detektor, uporabite vnaprej naučene modele torchvision v [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) ali vzdrževane modele [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Dobra objava na blogu](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) z opisom YOLO (2018)
 * [Uradno spletno mesto](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementacija Keras](https://github.com/experiencor/keras-yolo2) (zgodovinska, nazadnje posodobljena marca 2023), [zvezek z navodili po korakih](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementacija Keras](https://github.com/experiencor/keras-yolo2) (zgodovinska), [zvezek z navodili po korakih](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ponovitev in samostojno učenje

* [Zaznavanje objektov](https://tjmachinelearning.com/lectures/1718/obj/) avtor Nikhil Sardana
* [Dobra primerjava algoritmov za zaznavanje objektov](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Pregled algoritmov globokega učenja za zaznavanje objektov](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uvod v osnovne algoritme za zaznavanje objektov po korakih](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementacija Faster R-CNN v Pythonu za zaznavanje objektov](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Naloga: zaznavanje objektov](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->