# Kohteentunnistus

Tähän asti käsittelemämme kuvien luokittelumallit ottivat kuvan ja tuottivat luokkatuloksen, kuten luokan ”numero” MNIST-tehtävässä. Monissa tapauksissa emme kuitenkaan halua tietää pelkästään, että kuvassa on esineitä, vaan haluamme pystyä määrittämään niiden tarkan sijainnin. Juuri tätä tarkoittaa **kohteentunnistus**.

## [Ennen luentoa tehtävä tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Kohteentunnistus](../../../../../translated_images/fi/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Kuva lähteestä [YOLO v2 -verkkosivusto](https://pjreddie.com/darknet/yolov2/)

## Naiivi lähestymistapa kohteentunnistukseen

Jos haluaisimme löytää kuvasta kissan, hyvin naiivi tapa lähestyä kohteentunnistusta olisi seuraava:

1. Jaa kuva useisiin ruutuihin
2. Suorita kunkin ruudun kuvien luokittelu.
3. Ne ruudut, joiden aktivaatio on riittävän suuri, voidaan tulkita sisältävän kyseisen kohteen.

![Naiivi kohteentunnistus](../../../../../translated_images/fi/naive-detection.e7f1ba220ccd08c6.webp)

> *Kuva lähteestä [Harjoitusmuistio](ObjectDetection.ipynb)*

Tämä lähestymistapa ei kuitenkaan ole läheskään ihanteellinen, sillä sen avulla algoritmi pystyy paikantamaan kohteen rajauslaatikon vain hyvin epätarkasti. Tarkempaa paikannusta varten meidän täytyy käyttää jonkinlaista **regressiota** rajauslaatikoiden koordinaattien ennustamiseen – ja siihen tarvitsemme erityisiä aineistoja.

## Regressio kohteentunnistuksessa

[Tässä blogikirjoituksessa](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) on selkeä ja helppotajuinen johdanto muotojen tunnistamiseen.

## Kohteentunnistuksen aineistot

Tässä tehtävässä voi tulla vastaan seuraavia aineistoja:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 luokkaa
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 luokkaa, rajauslaatikot ja segmentointimaskit

![COCO](../../../../../translated_images/fi/coco-examples.71bc60380fa6cceb.webp)

## Kohteentunnistuksen mittarit

### Leikkaus-union-suhde

Kuvien luokittelussa algoritmin suorituskykyä on helppo mitata, mutta kohteentunnistuksessa on mitattava sekä luokan oikeellisuutta että päätellyn rajauslaatikon sijainnin tarkkuutta. Jälkimmäistä varten käytämme niin sanottua **leikkaus-union-suhdetta** (IoU), joka mittaa, kuinka hyvin kaksi laatikkoa (tai mitkä tahansa kaksi aluetta) limittyvät.

![IoU](../../../../../translated_images/fi/iou_equation.9a4751d40fff4e11.webp)

> *Kuva 2 lähteestä [tästä erinomaisesta IoU:ta käsittelevästä blogikirjoituksesta](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ajatus on yksinkertainen: jaamme kahden kuvion leikkausalueen niiden yhdisteen pinta-alalla. Kahdelle identtiselle alueelle IoU on 1, ja täysin erillisille alueille 0. Muissa tapauksissa arvo on välillä 0–1. Otamme yleensä huomioon vain sellaiset rajauslaatikot, joiden IoU ylittää tietyn arvon.

### Keskimääräinen tarkkuus

Oletetaan, että haluamme mitata, kuinka hyvin tietyn luokan kohteet $C$ tunnistetaan. Mittaamiseen käytämme **keskimääräisen tarkkuuden** mittaria, joka lasketaan seuraavasti:

1. Tarkastellaan Precision-Recall-käyrää, joka näyttää tarkkuuden tunnistuskynnyksen arvon mukaan (välillä 0–1).
2. Kynnyksestä riippuen kuvasta tunnistetaan enemmän tai vähemmän kohteita, ja tarkkuuden sekä saannin arvot vaihtelevat.
3. Käyrä näyttää tältä:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Kuva lähteestä [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Tietyn luokan keskimääräinen tarkkuus $C$ on tämän käyrän alapuolinen pinta-ala. Tarkemmin sanottuna saantiakseli jaetaan yleensä 10 osaan, ja tarkkuus lasketaan näiden kaikkien pisteiden keskiarvona:

$$
AP = {1\välillä 11}\summa_{i=0}^{10}\mbox{tarkkuus}(\mbox{saanti}={i\välillä 10})
$$

### AP ja IoU

Otamme huomioon vain sellaiset tunnistukset, joiden IoU ylittää tietyn arvon. Esimerkiksi PASCAL VOC -aineistossa oletetaan tavallisesti, että $\mbox{IoU-kynnys} = 0.5$ kun taas COCOssa AP mitataan eri $\mbox{IoU-kynnyksen}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Kuva lähteestä [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Keskimääräisten tarkkuuksien keskiarvo – mAP

Kohteentunnistuksen tärkein mittari on nimeltään **keskimääräisten tarkkuuksien keskiarvo**, eli **mAP**. Se on kaikkien kohdeluokkien keskimääräinen tarkkuus, ja joskus keskiarvo lasketaan myös eri $\mbox{IoU-kynnysten}$. Tarkemmin **mAP:n** laskentaprosessi kuvataan
[tässä blogikirjoituksessa](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)ja myös [täällä olevien koodiesimerkkien avulla](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ei-maksimaalisen peiton poisto

Tunnistimet ennustavat yleensä samalle kohteelle useita päällekkäisiä laatikoita. Jotta kustakin kohteesta säilyisi vain yksi laatikko, lähes kaikki tunnistimet päättävät toimintansa **ei-maksimaalisen peiton poistoon** (NMS):

1. Järjestä laatikot luottamusarvon mukaan ja säilytä paras.
2. Hylkää kaikki jäljellä olevat laatikot, jotka ovat säilytetyn laatikon kanssa päällekkäin IoU-kynnyksen ylittävästi (esim. 0,5) – ne kuvaavat todennäköisesti samaa kohdetta.
3. Toista käsittely jäljellä oleville laatikoille.

Erillinen **pistekynnys** poistaa heikon luottamusarvon laatikot. Nämä kaksi parametria yhdessä säätelevät sitä, kuinka usein kohteita jää havaitsematta ja kuinka usein syntyy vääriä hälytyksiä. IoU:n, NMS:n ja AP:n voi toteuttaa itse [PyTorch-muistiossa](ObjectDetectionPyTorch.ipynb).

## Erilaisia kohteentunnistuksen menetelmiä

Kohteentunnistusalgoritmit voidaan jakaa kahteen laajaan ryhmään:

* **Alue-ehdotusverkot** (R-CNN, Fast R-CNN, Faster R-CNN). Pääajatuksena on luoda **kiinnostavia alueita** (ROI) ja suorittaa niille CNN, jotta löydetään suurimmat aktivaatiot. Tämä muistuttaa jonkin verran naiivia lähestymistapaa, mutta ROI-alueet luodaan älykkäämmin. Yksi näiden menetelmien suurimmista heikkouksista on hitaus, sillä CNN-luokittelijaa on ajettava kuvan läpi useita kertoja.
* **Yhden läpikäynnin** (YOLO, SSD, RetinaNet) menetelmissä verkko suunnitellaan ennustamaan sekä luokat että ROI-alueet yhdellä läpikäynnillä.

### R-CNN: aluepohjainen CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) käyttää [Selective Search -menetelmää](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI-alueiden hierarkkisen rakenteen luomiseen. Alueet käsitellään sitten CNN:n piirrepohjissa ja SVM-luokittimissa kohdeluokan määrittämiseksi sekä lineaarisessa regressiossa *rajauslaatikon* koordinaattien määrittämiseksi. [Virallinen artikkeli](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/fi/rcnn1.cae407020dfb1d1f.webp)

> *Kuva van de Sande et al., ICCV’11 -julkaisusta*

![RCNN-1](../../../../../translated_images/fi/rcnn2.2d9530bb83516484.webp)

> *Kuvat lähteestä [tämä blogikirjoitus](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Tämä lähestymistapa muistuttaa R-CNN:ää, mutta alueet määritetään konvoluutiokerrosten käsittelyn jälkeen.

![FRCNN](../../../../../translated_images/fi/f-rcnn.3cda6d9bb4188875.webp)

> Kuva lähteestä [virallinen artikkeli](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Lähestymistavan pääajatuksena on käyttää neuroverkkoa ROI-alueiden ennustamiseen. Tätä verkkoa kutsutaan nimellä *alue-ehdotusverkko*. [Artikkeli](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/fi/faster-rcnn.8d46c099b87ef30a.webp)

> Kuva lähteestä [virallinen artikkeli](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: aluepohjainen täysin konvolutiivinen verkko

Tämä algoritmi on vielä Faster R-CNN:ääkin nopeampi. Sen pääajatus on seuraava:

1. Poimimme piirteet ResNet-101:n avulla
1. Piirteet käsitellään **sijaintiherkässä pistekartassa**. Jokainen kohde luokista $C$ jaetaan $k\kertaa k$ alueeseen, ja verkkoa opetetaan ennustamaan kohteiden osia.
1. Jokainen osa $k\kertaa k$ alueissa saa kaikilta verkoilta ääniä kohdeluokille, ja kohdeluokaksi valitaan eniten ääniä saanut luokka.

![R-FCN-kuva](../../../../../translated_images/fi/r-fcn.13eb88158b99a3da.webp)

> Kuva lähteestä [virallinen artikkeli](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO on reaaliaikainen, yhdellä läpikäynnillä toimiva algoritmi. Sen pääajatus on seuraava:

 * Kuva jaetaan $S\kertaa S$ alueeseen
 * Kunkin alueen kohdalla **CNN** ennustaa $n$ mahdollista kohdetta, *rajauslaatikon* koordinaatit ja *luottamusarvon*=*todennäköisyyden* * IoU-arvon.

 ![YOLO](../../../../../translated_images/fi/yolo.a2648ec82ee8bb4e.webp)

> Kuva lähteestä [virallinen artikkeli](https://arxiv.org/abs/1506.02640)

### Muut algoritmit

* RetinaNet: [virallinen artikkeli](https://arxiv.org/abs/1708.02002)
   - [PyTorch-toteutus Torchvisionissa](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-toteutus](https://github.com/fizyr/keras-retinanet)
   - [Kohteentunnistus RetinaNetillä](https://keras.io/examples/vision/retinanet/) Keras-esimerkeissä
* SSD (Single Shot Detector): [virallinen artikkeli](https://arxiv.org/abs/1512.02325)

### Nykyaikaiset tunnistimet

Kohteentunnistus kehittyy nopeasti, ja edellä esitellyt arkkitehtuurit ovat nykyisin käytössä olevien menetelmien perusta:

* YOLO- **perhe** on kehittynyt paljon alkuperäistä versiota pidemmälle (YOLOv2, v3, ... sekä ylläpidetyt [Ultralytics YOLO](https://docs.ultralytics.com/) mallit). Nämä mallit ovat suosittuja reaaliaikaisissa sovelluksissa, ja niitä on helppo käyttää vain muutamalla Python-rivillä.
* **DETR** ([artikkeli](https://arxiv.org/abs/2005.12872)) käyttää muuntajaa ennustamaan kiinteän kokoisen *joukon* rajauslaatikoita suoraan, joten se ei tarvitse NMS:ää eikä käsin suunniteltuja alue-ehdotuksia. Valmiiksi opetettuja DETR-malleja on saatavilla [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) kirjastosta.
* COCO-aineistolla opetettuja Faster R-CNN-, RetinaNet-, SSD- ja muita tunnistimia saa suoraan käyttöön [torchvisionista](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Käytännössä aloitetaan usein tällaisella mallilla ja hienosäädetään sitä omalla aineistolla.

## ✍️ Harjoitukset: kohteentunnistus

Jatka opiskeluasi seuraavien muistioiden parissa:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – ruutuihin perustuva naiivi lähestymistapa ja yksinkertainen rajauslaatikoiden regressiomalli Kerasilla.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – toteuta IoU, ei-maksimaalisen peiton poisto ja keskimääräinen tarkkuus alusta alkaen sekä suorita valmiiksi opetettu kohteentunnistin `torchvision` oikealla kuvalla.

## Yhteenveto

Tässä oppitunnissa tutustuit pikavauhtia kohteentunnistuksen moniin eri toteutustapoihin!

## 🚀 Haaste

Lue nämä YOLOa käsittelevät artikkelit ja muistiot ja kokeile menetelmiä itse

* [Hyvä blogikirjoitus](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLOn kuvaus
 * [Virallinen sivusto](https://pjreddie.com/darknet/yolo/)
 * YOLO: [Keras-toteutus](https://github.com/experiencor/keras-yolo2), [vaiheittainen muistio](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [Keras-toteutus](https://github.com/experiencor/keras-yolo2), [vaiheittainen muistio](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Kertaus ja itsenäinen opiskelu

* [Kohteentunnistus](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardanan kirjoittama
* [Hyvä vertailu kohteentunnistusalgoritmeista](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Kohteentunnistuksen syväoppimisalgoritmien katsaus](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Vaiheittainen johdanto kohteentunnistuksen perusalgoritmeihin](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Faster R-CNN:n toteutus Pythonilla kohteentunnistusta varten](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tehtävä: kohteentunnistus](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->