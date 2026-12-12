# Zaznavanje objektov

Modeli za klasifikacijo slik, ki smo jih obravnavali doslej, so kot vhod prejeli sliko in vrnili kategorični rezultat, na primer razred »število« pri nalogi MNIST. Vendar v številnih primerih ne želimo vedeti zgolj, da so na sliki objekti – želimo določiti tudi njihovo natančno lokacijo. Prav v tem je bistvo **zaznavanja objektov**.

## [Preverjanje znanja pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Zaznavanje objektov](../../../../../translated_images/sl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Slika s strani [spletnega mesta YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Preprost pristop k zaznavanju objektov

Če bi želeli na sliki poiskati mačko, bi bil zelo preprost pristop k zaznavanju objektov naslednji:

1. Sliko razdelimo na več ploščic.
2. Na vsaki ploščici izvedemo klasifikacijo slike.
3. Za ploščice, pri katerih je aktivacija dovolj visoka, lahko sklepamo, da vsebujejo iskani objekt.

![Preprosto zaznavanje objektov](../../../../../translated_images/sl/naive-detection.e7f1ba220ccd08c6.webp)

> *Slika iz [delovnega zvezka z vajami](ObjectDetection.ipynb)*

Vendar ta pristop še zdaleč ni idealen, saj algoritmu omogoča le zelo nenatančno določanje omejevalnega okvirja objekta. Za natančnejše določanje lokacije moramo uporabiti nekakšno **regresijo** za napoved koordinat omejevalnih okvirjev – za to pa potrebujemo posebne podatkovne zbirke.

## Regresija za zaznavanje objektov

[Ta objava na blogu](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) vsebuje odličen, razumljiv uvod v zaznavanje oblik.

## Podatkovne zbirke za zaznavanje objektov

Pri tej nalogi lahko naletite na naslednje podatkovne zbirke:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 razredov
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 razredov, omejevalni okvirji in maske segmentacije

![COCO](../../../../../translated_images/sl/coco-examples.71bc60380fa6cceb.webp)

## Metrike zaznavanja objektov

### Presek čez unijo

Pri klasifikaciji slik je uspešnost algoritma enostavno izmeriti, pri zaznavanju objektov pa moramo meriti tako pravilnost razreda kot natančnost določene lokacije omejevalnega okvirja. Za slednje uporabljamo tako imenovani **presek čez unijo** (IoU), ki meri, koliko se dva okvirja (ali poljubni območji) prekrivata.

![IoU](../../../../../translated_images/sl/iou_equation.9a4751d40fff4e11.webp)

> *Slika 2 iz [te odlične objave na blogu o IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Zamisel je preprosta – ploščino preseka dveh likov delimo s ploščino njune unije. Pri dveh enakih območjih je IoU enak 1, pri povsem ločenih območjih pa 0. Sicer ima vrednost med 0 in 1. Običajno upoštevamo le tiste omejevalne okvirje, pri katerih IoU presega določeno vrednost.

### Povprečna natančnost

Recimo, da želimo izmeriti, kako dobro prepoznamo določen razred objektov $C$ . Za merjenje uporabljamo metriko **povprečne natančnosti** , ki jo izračunamo takole:

1. Upoštevajmo krivuljo natančnosti in priklica, ki prikazuje natančnost glede na vrednost praga zaznave (od 0 do 1).
2. Glede na prag bomo na sliki zaznali več ali manj objektov, vrednosti natančnosti in priklica pa se bodo razlikovale.
3. Krivulja bo videti takole:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Slika s strani [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Povprečna natančnost za dani razred $C$ je ploščina pod to krivuljo. Natančneje, os priklica je običajno razdeljena na 10 delov, natančnost pa se izračuna kot povprečje v vseh teh točkah:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Natančnost}(\mbox{Priklic}={i\over10})
$$

### AP in IoU

Upoštevamo samo tiste zaznave, pri katerih je IoU nad določeno vrednostjo. V podatkovni zbirki PASCAL VOC se običajno predpostavlja vrednost $\mbox{praga IoU} = 0.5$ , medtem ko se pri COCO AP meri pri različnih vrednostih $\mbox{praga IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Slika s strani [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Povprečje povprečnih natančnosti – mAP

Glavna metrika za zaznavanje objektov se imenuje **povprečje povprečnih natančnosti**, oziroma **mAP**. To je povprečje vrednosti povprečne natančnosti po vseh razredih objektov, včasih pa tudi po $\mbox{pragu IoU}$. Podrobnejši opis postopka za izračun **mAP** je na voljo
[v tej objavi na blogu](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), pa tudi [tukaj, s primeri kode](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Zatiranje ne-maksimumov

Detektorji običajno napovejo več prekrivajočih se okvirjev za isti objekt. Da za vsak objekt obdržimo le en okvir, skoraj vsak detektor na koncu uporabi **zatiranje ne-maksimumov** (NMS):

1. Okvirje razvrstimo po stopnji zaupanja in obdržimo najboljšega.
2. Zavržemo vse preostale okvirje, ki se z obdržanim okvirjem prekrivajo bolj, kot določa prag IoU (npr. 0,5) – najverjetneje opisujejo isti objekt.
3. Postopek ponovimo s preostalimi okvirji.

Ločen **prag zaupanja** odstrani okvirje z nizkim zaupanjem. Ta parametra skupaj določata kompromis med spregledanimi objekti in lažnimi alarmi. IoU, NMS in AP lahko implementirate sami v [delovnem zvezku PyTorch](ObjectDetectionPyTorch.ipynb).

## Različni pristopi k zaznavanju objektov

Algoritme za zaznavanje objektov lahko razdelimo v dve širši skupini:

* **omrežja za predlaganje območij** (R-CNN, Fast R-CNN, Faster R-CNN). Glavna zamisel je ustvariti **zanimiva območja** (ROI) in na njih izvesti CNN ter poiskati največjo aktivacijo. To je nekoliko podobno preprostemu pristopu, le da so ROI-ji ustvarjeni na bolj domiseln način. Ena večjih pomanjkljivosti takih metod je njihova počasnost, saj moramo klasifikator CNN večkrat uporabiti na isti sliki.
* **Enoprehodne** (YOLO, SSD, RetinaNet) metode. Pri teh arhitekturah zasnujemo omrežje tako, da v enem prehodu napove razrede in ROI-je.

### R-CNN: CNN na podlagi območij

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) uporablja [selektivno iskanje](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) za ustvarjanje hierarhične strukture območij ROI, ki se nato posredujejo ekstraktorjem značilk CNN in klasifikatorjem SVM za določitev razreda objekta, linearna regresija pa določi koordinate *omejevalnega okvirja* . [Uradni članek](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/sl/rcnn1.cae407020dfb1d1f.webp)

> *Slika iz članka van de Sande in sod., ICCV’11*

![RCNN-1](../../../../../translated_images/sl/rcnn2.2d9530bb83516484.webp)

> *Slike iz [tega bloga](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Ta pristop je podoben R-CNN, vendar so območja določena po uporabi konvolucijskih plasti.

![FRCNN](../../../../../translated_images/sl/f-rcnn.3cda6d9bb4188875.webp)

> Slika iz [uradnega članka](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Glavna zamisel tega pristopa je, da z nevronskim omrežjem napovemo ROI-je – tako imenovano *omrežje za predlaganje območij*. [Članek](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/sl/faster-rcnn.8d46c099b87ef30a.webp)

> Slika iz [uradnega članka](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: popolnoma konvolucijsko omrežje na podlagi območij

Ta algoritem je še hitrejši od Faster R-CNN. Glavna zamisel je naslednja:

1. Značilke izluščimo z uporabo ResNet-101.
1. Značilke obdela **na položaj občutljiv zemljevid rezultatov**. Vsak objekt iz razredov $C$ razdelimo na $k\krat k$ območij, omrežje pa učimo napovedovati dele objektov.
1. Za vsak del iz $k\krat k$ območij vsa omrežja glasujejo za razrede objektov, nato pa izberemo razred objekta z največ glasovi.

![Slika r-fcn](../../../../../translated_images/sl/r-fcn.13eb88158b99a3da.webp)

> Slika iz [uradnega članka](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO je enoprehodni algoritem za delovanje v realnem času. Glavna zamisel je naslednja:

 * Sliko razdelimo na $S\krat S$ območij.
 * Za vsako območje **CNN** napove $n$ možnih objektov, *koordinate* omejevalnega okvirja in *verjetnost*=*zaupanja* * IoU.

 ![YOLO](../../../../../translated_images/sl/yolo.a2648ec82ee8bb4e.webp)

> Slika iz [uradnega članka](https://arxiv.org/abs/1506.02640)

### Drugi algoritmi

* RetinaNet: [uradni članek](https://arxiv.org/abs/1708.02002)
   - [Implementacija PyTorch v Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementacija Keras](https://github.com/fizyr/keras-retinanet)
   - [Zaznavanje objektov z RetinaNet](https://keras.io/examples/vision/retinanet/) v primerih Keras
* SSD (detektor z enim posnetkom): [uradni članek](https://arxiv.org/abs/1512.02325)

### Sodobni detektorji

Zaznavanje objektov je hitro razvijajoče se področje, zgornje arhitekture pa so temelj tega, kar uporabljamo danes:

* Družina **YOLO** se je razvijala še dolgo po izidu prvotne različice (YOLOv2, v3, ... ter vzdrževani modeli [Ultralytics YOLO](https://docs.ultralytics.com/) modeli). Ti modeli so priljubljeni za aplikacije v realnem času in jih je mogoče preprosto uporabljati z le nekaj vrsticami Pythona.
* **DETR** ([članek](https://arxiv.org/abs/2005.12872)) uporablja transformator za neposredno napovedovanje vnaprej določene velikosti *množice* okvirjev, zato ne potrebuje NMS ali ročno zasnovanih predlogov območij. Vnaprej naučeni modeli DETR so na voljo v knjižnici [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Vnaprej naučeni detektorji Faster R-CNN, RetinaNet, SSD in drugi, naučeni na zbirki COCO, so takoj na voljo v [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). V praksi boste pogosto začeli s takim modelom in ga dodatno učili na svojih podatkih.

## ✍️ Vaje: zaznavanje objektov

Nadaljujte z učenjem v naslednjih delovnih zvezkih:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – preprost pristop z razdelitvijo slike na ploščice in preprost model regresije omejevalnih okvirjev v Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementacija IoU, zatiranja ne-maksimumov in povprečne natančnosti od začetka ter zagon vnaprej naučenega detektorja objektov `torchvision` na pravi sliki.

## Zaključek

V tej lekciji ste na hitro spoznali različne načine izvajanja zaznavanja objektov!

## 🚀 Izziv

Preberite te članke in delovne zvezke o YOLO ter jih preizkusite sami

* [Dobra objava na blogu](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) z opisom YOLO
 * [Uradno spletno mesto](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Implementacija Keras](https://github.com/experiencor/keras-yolo2), [delovni zvezek z navodili po korakih](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Implementacija Keras](https://github.com/experiencor/keras-yolo2), [delovni zvezek z navodili po korakih](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Pregled in samostojno učenje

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