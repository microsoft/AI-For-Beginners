# Kohteiden tunnistus

Tähän mennessä käsittelemämme kuv luokittelumallit ottivat syötteeksi kuvan ja tuottivat luokittelevan tuloksen, kuten luokan ”numero” MNIST-tehtävässä. Monissa tapauksissa emme kuitenkaan halua vain tietää, että kuvassa on kohteita – haluamme pystyä määrittämään niiden tarkan sijainnin. Juuri tätä varten on **kohteiden tunnistus**.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Kohteiden tunnistus](../../../../../translated_images/fi/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Kuva lähteestä [YOLO v2 -verkkosivusto](https://pjreddie.com/darknet/yolov2/)

## Kohteiden tunnistuksen naiivi lähestymistapa

Jos haluaisimme löytää kuvasta kissan, hyvin naiivi tapa kohteiden tunnistukseen olisi seuraava:

1. Jaa kuva useisiin ruutuihin
2. Suorita kunkin ruudun kuvantunnistus.
3. Ruudut, joiden aktivaatio on riittävän suuri, voidaan katsoa sisältävän kyseisen kohteen.

![Naiivi kohteiden tunnistus](../../../../../translated_images/fi/naive-detection.e7f1ba220ccd08c6.webp)

> *Kuva lähteestä [Harjoituskirja](ObjectDetection.ipynb)*

Tämä lähestymistapa ei kuitenkaan ole läheskään ihanteellinen, sillä sen avulla algoritmi pystyy paikantamaan kohteen rajausruudun vain hyvin epätarkasti. Tarkempaa paikannusta varten meidän on suoritettava jonkinlaista **regressiota** rajausruutujen koordinaattien ennustamiseksi – ja siihen tarvitsemme erityisiä aineistoja.

## Regressio kohteiden tunnistuksessa

[Tässä blogikirjoituksessa](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) esitellään muotojen tunnistaminen selkeästi ja johdattelevasti.

## Kohteiden tunnistuksen aineistot

Tässä tehtävässä voi tulla vastaan seuraavia aineistoja:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 luokkaa
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 luokkaa, rajausruudut ja segmentointimaskit

![COCO](../../../../../translated_images/fi/coco-examples.71bc60380fa6cceb.webp)

## Kohteiden tunnistuksen mittarit

### Leikkaus-unionisuhde

Kuvien luokittelussa algoritmin suorituskykyä on helppo mitata, mutta kohteiden tunnistuksessa meidän on mitattava sekä luokan oikeellisuutta että ennustetun rajausruudun sijainnin tarkkuutta. Jälkimmäistä varten käytämme niin sanottua **leikkaus-unionisuhdetta** (IoU), joka mittaa, kuinka hyvin kaksi ruutua (tai mitkä tahansa kaksi aluetta) menevät päällekkäin.

![IoU](../../../../../translated_images/fi/iou_equation.9a4751d40fff4e11.webp)

> *Kuva 2 lähteestä [tästä erinomaisesta IoU:ta käsittelevästä blogikirjoituksesta](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ajatus on yksinkertainen: jaamme kahden kuvion leikkausalueen pinta-alan niiden yhdisteen pinta-alalla. Kahdelle identtiselle alueelle IoU on 1, kun taas täysin erillisille alueille se on 0. Muulloin arvo vaihtelee välillä 0–1. Yleensä huomioimme vain ne rajausruudut, joiden IoU ylittää tietyn arvon.

### Keskimääräinen tarkkuus

Oletetaan, että haluamme mitata, kuinka hyvin tietyn luokan kohteet $C$ tunnistetaan. Mittaamiseen käytämme **keskimääräisen tarkkuuden** mittaria, joka lasketaan seuraavasti:

1. Tarkkuus-kattavuuskäyrä näyttää tarkkuuden tunnistuskynnyksen arvon mukaan (välillä 0–1).
2. Kynnyksestä riippuen kuvasta tunnistetaan enemmän tai vähemmän kohteita, ja tarkkuuden sekä kattavuuden arvot vaihtelevat.
3. Käyrä näyttää tältä:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Kuva lähteestä [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Luokan $C$ keskimääräinen tarkkuus on tämän käyrän alapuolinen pinta-ala. Tarkemmin sanottuna kattavuusakseli jaetaan yleensä 10 osaan, ja tarkkuus lasketaan näiden pisteiden keskiarvona:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP ja IoU

Huomioimme vain tunnistukset, joiden IoU ylittää tietyn arvon. Esimerkiksi PASCAL VOC -aineistossa käytetään yleensä arvoa $\mbox{IoU-kynnys} = 0.5$ , kun taas COCOssa AP mitataan eri arvoilla $\mbox{IoU-kynnys}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Kuva lähteestä [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Keskimääräisten tarkkuuksien keskiarvo – mAP

Kohteiden tunnistuksen tärkeintä mittaria kutsutaan nimellä **keskimääräisten tarkkuuksien keskiarvo**, eli **mAP**. Se on keskimääräinen tarkkuus kaikkien kohdeluokkien keskiarvona ja toisinaan myös keskiarvona eri arvoilla $\mbox{IoU-kynnys}$. Tarkemmin sanottuna **mAP:n** laskentaprosessi kuvataan
[tässä blogikirjoituksessa](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), ja myös [täällä on koodiesimerkkejä](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ei-maksimien vaimennus

Tunnistimet ennustavat yleensä samalle kohteelle useita päällekkäisiä ruutuja. Jotta kustakin kohteesta jäisi vain yksi ruutu, lähes kaikkien tunnistimien viimeinen vaihe on **ei-maksimien vaimennus** (NMS):

1. Järjestä ruudut luottamusarvon mukaan ja säilytä paras.
2. Hylkää kaikki jäljelle jäävät ruudut, joiden päällekkäisyys säilytetyn ruudun kanssa ylittää IoU-kynnyksen (esimerkiksi 0,5) – ne kuvaavat todennäköisesti samaa kohdetta.
3. Toista jäljellä olevilla ruuduilla.

Erillinen **pistekynnys** poistaa heikon luottamuksen ruudut. Yhdessä nämä kaksi parametria ohjaavat havaitsematta jääneiden kohteiden ja väärien hälytysten välistä kompromissia. Voit toteuttaa IoU:n, NMS:n ja AP:n itse [PyTorch-muistikirjassa](ObjectDetectionPyTorch.ipynb).

## Erilaisia kohteiden tunnistusmenetelmiä

Kohteiden tunnistusalgoritmit jakautuvat kahteen laajaan ryhmään:

* **alue-ehdotusverkot** (R-CNN, Fast R-CNN, Faster R-CNN). Pääajatuksena on muodostaa **kiinnostusalueita** (ROI) ja suorittaa CNN niille suurimman aktivaation löytämiseksi. Tämä muistuttaa hieman naiivia lähestymistapaa, mutta ROI-alueet muodostetaan älykkäämmin. Yksi tällaisten menetelmien suurimmista haitoista on niiden hitaus, sillä CNN-luokittelijaa on suoritettava kuvalle monta kertaa.
* **Yhden läpikäynnin** (YOLO, SSD, RetinaNet) menetelmissä verkko suunnitellaan ennustamaan sekä luokat että ROI-alueet yhdellä läpikäynnillä.

### R-CNN: aluepohjainen CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) käyttää [Selective Search -menetelmää](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI-alueiden hierarkkisen rakenteen muodostamiseen. Alueet syötetään sen jälkeen CNN-ominaisuuksien poimijoihin ja SVM-luokittelijoihin kohdeluokan määrittämiseksi sekä lineaariseen regressioon *rajausruudun* koordinaattien määrittämiseksi. [Virallinen artikkeli](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/fi/rcnn1.cae407020dfb1d1f.webp)

> *Kuva van de Sandelta ym., ICCV’11*

![RCNN-1](../../../../../translated_images/fi/rcnn2.2d9530bb83516484.webp)

> *Kuvat lähteestä [tämä blogi](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Tämä lähestymistapa muistuttaa R-CNN:ää, mutta alueet määritetään konvoluutiokerrosten käsittelyn jälkeen.

![FRCNN](../../../../../translated_images/fi/f-rcnn.3cda6d9bb4188875.webp)

> Kuva lähteestä [virallinen artikkeli](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Tämän lähestymistavan pääajatuksena on käyttää neuroverkkoa ROI-alueiden ennustamiseen – niin sanottua *alue-ehdotusverkkoa*. [Artikkeli](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/fi/faster-rcnn.8d46c099b87ef30a.webp)

> Kuva lähteestä [virallisesta artikkelista](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: aluepohjainen täysin konvolutiivinen verkko

Tämä algoritmi on vielä Faster R-CNN:ääkin nopeampi. Pääajatus on seuraava:

1. Poimimme ominaisuudet ResNet-101:n avulla
1. Ominaisuudet käsitellään **paikkaherkkänä pistematriisina**. Jokainen kohde $C$ luokasta jaetaan $k\kertaa k$ alueeseen, ja verkkoa koulutetaan ennustamaan kohteiden osia.
1. Kunkin osan kohdalla $k\kertaa k$ alueista kaikki verkot äänestävät kohdeluokkia, ja kohteelle valitaan eniten ääniä saanut luokka.

![R-FCN-kuva](../../../../../translated_images/fi/r-fcn.13eb88158b99a3da.webp)

> Kuva lähteestä [virallisesta artikkelista](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO on reaaliaikainen, yhdellä läpikäynnillä toimiva algoritmi. Pääajatus on seuraava:

 * Kuva jaetaan $S\kertaa S$ alueeseen
 * Kullekin alueelle **CNN** ennustaa $n$ mahdollista kohdetta, *rajausruudun* koordinaatit ja *luottamusarvon*=*todennäköisyyden* * IoU:n.

 ![YOLO](../../../../../translated_images/fi/yolo.a2648ec82ee8bb4e.webp)

> Kuva lähteestä [virallisesta artikkelista](https://arxiv.org/abs/1506.02640)

### Muut algoritmit

* RetinaNet: [virallinen artikkeli](https://arxiv.org/abs/1708.02002)
   - [PyTorch-toteutus Torchvisionissa](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-toteutus](https://github.com/fizyr/keras-retinanet) (historiallinen, ei päivitetty maaliskuun 2023 jälkeen)
   - [Kohteiden tunnistus RetinaNetillä](https://keras.io/examples/vision/retinanet/) Keras-esimerkeissä
* SSD (Single Shot Detector): [virallinen artikkeli](https://arxiv.org/abs/1512.02325)

### Nykyaikaiset tunnistimet

Kohteiden tunnistus kehittyy nopeasti, ja edellä esitellyt arkkitehtuurit muodostavat perustan nykyisin käytössä oleville menetelmille:

* YOLO- **YOLO** perhe on kehittynyt alkuperäisestä versiosta huomattavasti pidemmälle (YOLOv2, v3, ... sekä ylläpidetyt [Ultralytics YOLO](https://docs.ultralytics.com/) mallit). Nämä mallit ovat suosittuja reaaliaikaisissa sovelluksissa, ja niitä on helppo käyttää vain muutamalla Python-rivillä.
* **DETR** ([artikkeli](https://arxiv.org/abs/2005.12872)) käyttää muuntajaa kiinteän kokoisen *joukon* ruutuja suoraan ennustamiseen, joten se ei tarvitse NMS:ää eikä käsin suunniteltuja alue-ehdotuksia. Esikoulutettuja DETR-malleja on saatavilla [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) kirjastossa.
* COCO-aineistolla koulutetut Faster R-CNN-, RetinaNet-, SSD- ja muut tunnistimet ovat heti käytettävissä [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Käytännössä aloitat usein tällaisella mallilla ja hienosäädät sitä omalla aineistollasi.

## ✍️ Harjoitukset: kohteiden tunnistus

Jatka oppimistasi seuraavissa muistikirjoissa:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naiivi ruutuihin perustuva lähestymistapa ja yksinkertainen rajausruutujen regressiomalli Kerasilla.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – toteuta IoU, ei-maksimien vaimennus ja keskimääräinen tarkkuus alusta alkaen sekä suorita esikoulutettu kohteiden tunnistin `torchvision` oikealla kuvalla.

## Yhteenveto

Tässä oppitunnissa tutustuit pikaisesti kohteiden tunnistuksen erilaisiin toteutustapoihin!

## 🚀 Haaste

Lue nämä YOLOa käsittelevät artikkelit ja muistikirjat. Ne ovat historiallisia: niissä käsitellään alkuperäistä YOLOa ja YOLOv2:ta ja käytetään Keras 2:n ja TensorFlow 1:n aikakauden koodia, jota ei ole päivitetty vuoden 2023 jälkeen. Lue ne siis ymmärtääksesi ideat äläkä suorittaaksesi koodia. Jos haluat kokeilla tunnistinta itse, käytä esikoulutettuja torchvision-malleja muistikirjassa [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) tai ylläpidettyjä [Ultralytics YOLO](https://docs.ultralytics.com/models/) malleja.

* [Hyvä blogikirjoitus,](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) jossa kuvataan YOLOa (2018)
 * [Virallinen sivusto](https://pjreddie.com/darknet/yolo/)
 * YOLO: [Keras-toteutus](https://github.com/experiencor/keras-yolo2) (historiallinen, päivitetty viimeksi maaliskuussa 2023), [vaiheittainen muistikirja](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [Keras-toteutus](https://github.com/experiencor/keras-yolo2) (historiallinen), [vaiheittainen muistikirja](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Lopputesti](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Kertaus ja itsenäinen opiskelu

* [Kohteiden tunnistus](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardanan laatima
* [Hyvä vertailu kohteiden tunnistusalgoritmeista](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Syväoppimisalgoritmien katsaus kohteiden tunnistukseen](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Johdanto kohteiden tunnistuksen perusalgoritmeihin vaihe vaiheelta](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Faster R-CNN:n toteutus Pythonilla kohteiden tunnistukseen](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tehtävä: kohteiden tunnistus](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->