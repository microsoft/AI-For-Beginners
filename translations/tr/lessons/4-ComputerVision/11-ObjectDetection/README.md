# Nesne Algılama

Şimdiye kadar ele aldığımız görüntü sınıflandırma modelleri bir görüntüyü girdi olarak alıp MNIST problemindeki 'rakam' sınıfı gibi kategorik bir sonuç üretiyordu. Ancak çoğu durumda bir resmin nesneler içerdiğini bilmekle yetinmek istemeyiz; nesnelerin tam konumlarını belirleyebilmek isteriz. İşte tam olarak **nesne algılama**.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Nesne Algılama](../../../../../translated_images/tr/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Görselin kaynağı: [YOLO v2 web sitesi](https://pjreddie.com/darknet/yolov2/)

## Nesne Algılamaya Naif Bir Yaklaşım

Bir resimdeki kediyi bulmak istediğimizi varsayalım. Nesne algılamaya yönelik çok naif bir yaklaşım şöyle olurdu:

1. Resmi birkaç döşemeye bölün
2. Her döşemede görüntü sınıflandırması çalıştırın.
3. Yeterince yüksek aktivasyon üreten döşemelerin söz konusu nesneyi içerdiği düşünülebilir.

![Naif Nesne Algılama](../../../../../translated_images/tr/naive-detection.e7f1ba220ccd08c6.webp)

> *Görselin kaynağı: [Alıştırma Defteri](ObjectDetection.ipynb)*

Ancak bu yaklaşım ideal olmaktan uzaktır; çünkü algoritmanın nesnenin sınırlayıcı kutusunu yalnızca çok kesin olmayan bir şekilde bulmasını sağlar. Daha kesin bir konum için, sınırlayıcı kutuların koordinatlarını tahmin etmek üzere bir tür **regresyon** uygulamamız gerekir; bunun için de belirli veri kümelerine ihtiyacımız vardır.

## Nesne Algılama için Regresyon

[Bu blog yazısı](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) şekilleri algıtmaya yönelik harika ve anlaşılır bir giriş sunuyor.

## Nesne Algılama Veri Kümeleri

Bu görev için aşağıdaki veri kümeleriyle karşılaşabilirsiniz:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 sınıf
* [COCO](http://cocodataset.org/#home) - Bağlam İçindeki Yaygın Nesneler. 80 sınıf, sınırlayıcı kutular ve segmentasyon maskeleri

![COCO](../../../../../translated_images/tr/coco-examples.71bc60380fa6cceb.webp)

## Nesne Algılama Metrikleri

### Kesişim/Birleşim

Görüntü sınıflandırmasında algoritmanın performansını ölçmek kolaydır; ancak nesne algılama için hem sınıfın doğruluğunu hem de çıkarılan sınırlayıcı kutunun konum kesinliğini ölçmemiz gerekir. İkincisi için, adı **Kesişim/Birleşim** (IoU)olan ve iki kutunun (veya iki rastgele alanın) ne ölçüde örtüştüğünü ölçen değeri kullanırız.

![IoU](../../../../../translated_images/tr/iou_equation.9a4751d40fff4e11.webp)

> *Şekil 2, şu kaynaktan: [IoU hakkında bu mükemmel blog yazısı](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Fikir basit: iki şeklin kesişim alanını birleşim alanına böleriz. Birbirinin aynısı iki alan için IoU 1 olurken, hiç örtüşmeyen alanlar için 0 olur. Diğer durumlarda 0 ile 1 arasında değişir. Genellikle yalnızca IoU değeri belirli bir eşiğin üzerinde olan sınırlayıcı kutuları dikkate alırız.

### Ortalama Kesinlik

Belirli bir nesne sınıfının $C$ ne kadar iyi tanındığını ölçmek istediğimizi varsayalım. Bunu ölçmek için **Ortalama Kesinlik** metriklerini kullanırız. Hesaplama şu şekildedir:

1. Kesinlik-Duyarlılık eğrisinin, algılama eşiği değerine bağlı doğruluğu gösterdiğini düşünün (0 ile 1 arasında).
2. Eşiğe bağlı olarak görüntüde daha fazla ya da daha az nesne algılarız ve kesinlik ile duyarlılık değerleri farklı olur.
3. Eğri şöyle görünür:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Görselin kaynağı: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Bir sınıf için Ortalama Kesinlik $C$ bu eğrinin altında kalan alandır. Daha kesin olarak, Duyarlılık ekseni genellikle 10 parçaya bölünür ve Kesinlik bu noktaların tümü üzerinden ortalaması alınarak hesaplanır:

$$
AP = {1\üzerinde11}\toplam_{i=0}^{10}\mbox{Kesinlik}(\mbox{Duyarlılık}={i\üzerinde10})
$$

### AP ve IoU

Yalnızca IoU değeri belirli bir değerin üzerinde olan algılamaları dikkate alacağız. Örneğin, PASCAL VOC veri kümesinde genellikle $\mbox{IoU Eşiği} = 0.5$ varsayılırken, COCO'da AP farklı $\mbox{IoU Eşiği}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Görselin kaynağı: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Ortalama Ortalama Kesinlik - mAP

Nesne Algılama için temel metrik, **Ortalama Ortalama Kesinlik**, veya **mAP**. olarak adlandırılır. Bu, tüm nesne sınıflarındaki Ortalama Kesinlik değerlerinin ortalamasıdır ve bazen $\mbox{IoU Eşiği}$değerlerinin de ortalaması alınır. Daha ayrıntılı olarak, **mAP** hesaplama süreci
[bu blog yazısında](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)ve ayrıca [kod örnekleriyle burada](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Maksimum Olmayan Bastırma

Algılayıcılar genellikle aynı nesne için birbiriyle örtüşen birkaç kutu tahmin eder. Her nesne için yalnızca bir kutu bırakmak üzere neredeyse tüm algılayıcılar işlemi **Maksimum Olmayan Bastırma** (NMS):

1. Kutuları güven puanına göre sıralayın ve en iyisini tutun.
2. Tutulan kutuyla IoU değeri eşikten yüksek olan diğer tüm kutuları atın (ör. 0,5) - büyük olasılıkla aynı nesneyi tanımlarlar.
3. Kalan kutularla tekrarlayın.

Ayrı bir **puan eşiği** düşük güvenli kutuları kaldırır. Bu iki parametre birlikte, gözden kaçırılan nesneler ile yanlış alarmlar arasındaki dengeyi belirler. IoU, NMS ve AP'yi kendiniz şu yerde uygulayabilirsiniz: [PyTorch not defteri](ObjectDetectionPyTorch.ipynb).

## Farklı Nesne Algılama Yaklaşımları

Nesne algılama algoritmaları iki genel sınıfa ayrılır:

* **Bölge Öneri Ağları** (R-CNN, Fast R-CNN, Faster R-CNN). Temel fikir, **İlgi Bölgeleri** (ROI) üretmek ve maksimum aktivasyonu aramak için bunların üzerinde CNN çalıştırmaktır. ROI'lerin daha akıllıca üretilmesi dışında, bu yaklaşım naif yaklaşıma biraz benzer. Bu yöntemlerin başlıca dezavantajlarından biri yavaş olmalarıdır; çünkü CNN sınıflandırıcısını görüntü üzerinde birçok kez çalıştırmamız gerekir.
* **Tek geçişli** (YOLO, SSD, RetinaNet) yöntemlerinde ağı, hem sınıfları hem de ROI'leri tek geçişte tahmin edecek şekilde tasarlarız.

### R-CNN: Bölge Tabanlı CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) şunu kullanır: [Seçici Arama](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI bölgelerinin hiyerarşik yapısını oluşturmak için. Bu bölgeler daha sonra nesne sınıfını belirlemek üzere CNN özellik çıkarıcılarından ve SVM sınıflandırıcılarından geçirilir; *sınırlayıcı kutu* koordinatları ise doğrusal regresyonla belirlenir. [Resmî makale](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/tr/rcnn1.cae407020dfb1d1f.webp)

> *Görsel van de Sande ve diğerleri, ICCV’11'den*

![RCNN-1](../../../../../translated_images/tr/rcnn2.2d9530bb83516484.webp)

> *Görsellerin kaynağı: [bu blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Bu yaklaşım R-CNN'e benzer, ancak bölgeler evrişim katmanları uygulandıktan sonra tanımlanır.

![FRCNN](../../../../../translated_images/tr/f-rcnn.3cda6d9bb4188875.webp)

> Görselin kaynağı: [Resmî makale](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Bu yaklaşımın temel fikri, ROI'leri tahmin etmek için sinir ağı kullanmaktır; buna *Bölge Öneri Ağı*. [Makale](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/tr/faster-rcnn.8d46c099b87ef30a.webp)

> Görselin kaynağı: [resmî makale](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Bölge Tabanlı Tam Evrişimli Ağ

Bu algoritma Faster R-CNN'den bile hızlıdır. Temel fikir şöyledir:

1. ResNet-101 kullanarak özellikleri çıkarırız
1. Özellikler şu yöntemle işlenir: **Konuma Duyarlı Puan Haritası**. C sınıfındaki her nesne $C$ sınıfı $k\çarpı k$ bölgeye ayrılır ve nesnelerin parçalarını tahmin edecek şekilde eğitim yaparız.
1. k $k\çarpı k$ bölgelerindeki her parça için tüm ağlar nesne sınıflarına oy verir ve en çok oy alan nesne sınıfı seçilir.

![r-fcn görseli](../../../../../translated_images/tr/r-fcn.13eb88158b99a3da.webp)

> Görselin kaynağı: [resmî makale](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO, gerçek zamanlı çalışan tek geçişli bir algoritmadır. Temel fikir şöyledir:

 * Görüntü $S\çarpı S$ bölgeye ayrılır
 * Her bölge için **CNN** şunları tahmin eder: $n$ olası nesne, *sınırlayıcı kutu* koordinatları ve *güven*=*olasılığı* * IoU.

 ![YOLO](../../../../../translated_images/tr/yolo.a2648ec82ee8bb4e.webp)

> Görselin kaynağı: [resmî makale](https://arxiv.org/abs/1506.02640)

### Diğer Algoritmalar

* RetinaNet: [resmî makale](https://arxiv.org/abs/1708.02002)
   - [Torchvision'da PyTorch Uygulaması](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras Uygulaması](https://github.com/fizyr/keras-retinanet) (tarihî; Mart 2023'ten beri güncellenmedi)
   - [Keras Samples'ta RetinaNet ile Nesne Algılama](https://keras.io/examples/vision/retinanet/) Keras Samples'ta
* SSD (Tek Aşamalı Algılayıcı): [resmî makale](https://arxiv.org/abs/1512.02325)

### Modern Algılayıcılar

Nesne algılama hızla gelişen bir alandır ve yukarıdaki mimariler günümüzde kullanılan yöntemlerin temelini oluşturur:

* YOLO **YOLO** ailesi, ilk sürümün çok ötesine geçerek gelişmeye devam etti (YOLOv2, v3, ... ve bakımı sürdürülen [Ultralytics YOLO](https://docs.ultralytics.com/) modelleri). Bu modeller gerçek zamanlı uygulamalarda popülerdir ve yalnızca birkaç satır Python koduyla kolayca kullanılabilir.
* **DETR** ([makalesi](https://arxiv.org/abs/2005.12872)) doğrudan sabit boyutlu bir *küme* kutu tahmin etmek için transformer kullanır; bu nedenle NMS'ye veya elle tasarlanmış bölge önerilerine ihtiyaç duymaz. Önceden eğitilmiş DETR modelleri şu [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) kütüphanesinde bulunabilir.
* COCO üzerinde eğitilmiş, önceden eğitilmiş Faster R-CNN, RetinaNet, SSD ve diğer algılayıcılar kutudan çıktığı gibi [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)içinde kullanılabilir. Uygulamada çoğu zaman böyle bir modelle başlar ve kendi verileriniz üzerinde ince ayar yaparsınız.

## ✍️ Alıştırmalar: Nesne Algılama

Öğrenmeye şu not defterlerinde devam edin:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - naif döşeme tabanlı yaklaşım ve Keras'ta basit bir sınırlayıcı kutu regresyon modeli.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, maksimum olmayan bastırma ve Ortalama Kesinlik'i sıfırdan uygulayın ve önceden eğitilmiş bir nesne algılayıcıyı `torchvision` gerçek bir görüntü üzerinde çalıştırın.

## Sonuç

Bu derste nesne algılamanın gerçekleştirilebileceği çeşitli yöntemleri hızlıca gözden geçirdiniz!

## 🚀 Meydan Okuma

YOLO hakkındaki bu makaleleri ve not defterlerini okuyun. Bunlar tarihî kaynaklardır: orijinal YOLO ile YOLOv2'yi ele alır ve 2023'ten beri güncellenmemiş, Keras 2 ve TensorFlow 1 döneminden kalma kodları kullanırlar. Bu nedenle, çalıştırmaya değil, fikirleri anlamaya yönelik okuyun. Bir algılayıcıyı kendiniz denemek için [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) not defterindeki veya bakımı sürdürülen [Ultralytics YOLO](https://docs.ultralytics.com/models/) modellerini kullanın.

* [YOLO'yu açıklayan](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) iyi bir blog yazısı (2018)
 * [Resmî site](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras uygulaması](https://github.com/experiencor/keras-yolo2) (tarihî, son güncelleme Mart 2023), [adım adım not defteri](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras uygulaması](https://github.com/experiencor/keras-yolo2) (tarihî), [adım adım not defteri](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Gözden Geçirme ve Kendi Kendine Çalışma

* [Nesne Algılama](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana tarafından
* [Nesne algılama algoritmalarının iyi bir karşılaştırması](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Nesne Algılama için Derin Öğrenme Algoritmalarının İncelenmesi](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Temel Nesne Algılama Algoritmalarına Adım Adım Giriş](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Python'da Nesne Tespiti için Faster R-CNN Uygulaması](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Ödev: Nesne Tespiti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->