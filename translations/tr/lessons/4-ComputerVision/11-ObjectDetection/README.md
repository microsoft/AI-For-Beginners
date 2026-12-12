# Nesne Algılama

Şimdiye kadar ele aldığımız görüntü sınıflandırma modelleri bir görüntü alıp MNIST problemindeki 'rakam' sınıfı gibi kategorik bir sonuç üretiyordu. Ancak çoğu durumda bir resmin nesneler içerdiğini bilmekle yetinmek istemeyiz; nesnelerin tam konumunu belirleyebilmek isteriz. İşte tam olarak bu noktada **nesne algılama**.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Nesne Algılama](../../../../../translated_images/tr/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Görselin kaynağı: [YOLO v2 web sitesi](https://pjreddie.com/darknet/yolov2/)

## Nesne Algılamaya Naif Bir Yaklaşım

Bir resimdeki kediyi bulmak istediğimizi varsayalım. Nesne algılamaya yönelik çok naif bir yaklaşım şöyle olabilir:

1. Resmi birkaç döşemeye bölün
2. Her döşeme üzerinde görüntü sınıflandırması çalıştırın.
3. Yeterince yüksek etkinleşme sonucu veren döşemelerin söz konusu nesneyi içerdiği düşünülebilir.

![Naif Nesne Algılama](../../../../../translated_images/tr/naive-detection.e7f1ba220ccd08c6.webp)

> *Görselin kaynağı: [Alıştırma Defteri](ObjectDetection.ipynb)*

Ancak bu yaklaşım ideal olmaktan uzaktır; çünkü algoritmanın nesnenin sınırlayıcı kutusunu yalnızca çok yaklaşık biçimde bulmasına olanak tanır. Konumu daha hassas belirlemek için sınırlayıcı kutuların koordinatlarını tahmin edecek bir tür **regresyon** çalıştırmamız gerekir; bunun için de özel veri kümelerine ihtiyacımız vardır.

## Nesne Algılama için Regresyon

[Bu blog yazısı](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) şekilleri algıtmaya yönelik anlaşılır bir giriş sunuyor.

## Nesne Algılama için Veri Kümeleri

Bu görev için aşağıdaki veri kümeleriyle karşılaşabilirsiniz:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 sınıf
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 sınıf, sınırlayıcı kutular ve bölütleme maskeleri

![COCO](../../../../../translated_images/tr/coco-examples.71bc60380fa6cceb.webp)

## Nesne Algılama Ölçütleri

### Kesişim / Birleşim

Görüntü sınıflandırmasında algoritmanın ne kadar iyi performans gösterdiğini ölçmek kolaydır; ancak nesne algılamada hem sınıfın doğruluğunu hem de tahmin edilen sınırlayıcı kutunun konum hassasiyetini ölçmemiz gerekir. İkincisi için, adı **Kesişim / Birleşim** (IoU)olarak bilinen ve iki kutunun (veya iki rastgele alanın) ne ölçüde örtüştüğünü ölçen değeri kullanırız.

![IoU](../../../../../translated_images/tr/iou_equation.9a4751d40fff4e11.webp)

> *2. görselin kaynağı: [IoU hakkındaki bu harika blog yazısı](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Fikir basit: iki şeklin kesişim alanını birleşim alanına böleriz. Birbirinin aynısı olan iki alan için IoU 1 olurken, hiç örtüşmeyen alanlar için 0 olur. Diğer durumlarda 0 ile 1 arasında bir değer alır. Genellikle yalnızca IoU değeri belirli bir değerin üzerinde olan sınırlayıcı kutuları dikkate alırız.

### Ortalama Kesinlik

Belirli bir nesne sınıfının ne kadar iyi $C$ tanındığını ölçmek istediğimizi varsayalım. Bunu ölçmek için **Ortalama Kesinlik** ölçütlerini kullanırız; hesaplama şu şekilde yapılır:

1. Kesinlik-Duyarlılık eğrisinin algılama eşiği değerine göre doğruluğu gösterdiğini düşünün (0 ile 1 arasında).
2. Eşiğe bağlı olarak görüntüde daha fazla ya da daha az nesne algılarız ve kesinlik ile duyarlılık değerleri farklılaşır.
3. Eğri şöyle görünür:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Görselin kaynağı: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Belirli bir sınıf için ortalama Kesinlik $C$ bu eğrinin altında kalan alandır. Daha kesin olarak, Duyarlılık ekseni genellikle 10 parçaya bölünür ve Kesinlik bu noktaların tümü üzerinden ortalanır:

$$
AP = {1\üzerinde11}\toplam_{i=0}^{10}\mbox{Kesinlik}(\mbox{Duyarlılık}={i\üzerinde10})
$$

### AP ve IoU

Yalnızca IoU değeri belirli bir değerin üzerinde olan algılamaları dikkate alacağız. Örneğin PASCAL VOC veri kümesinde genellikle $\mbox{IoU Eşiği} = 0.5$ kabul edilirken, COCO'da AP farklı $\mbox{IoU Eşiği}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *değerleri için ölçülür. [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Ortalama Ortalama Kesinlik - mAP

Nesne Algılama için temel ölçüt **Ortalama Ortalama Kesinlik**, veya **mAP**. olarak adlandırılır. Bu, tüm nesne sınıfları genelinde ve bazen de $\mbox{IoU Eşiği}$değerleri genelinde ortalanmış Ortalama Kesinlik değeridir. Daha ayrıntılı olarak, **mAP** hesaplama süreci
[bu blog yazısında](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)ve ayrıca [burada kod örnekleriyle](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Maksimum Olmayanların Bastırılması

Algılayıcılar genellikle aynı nesne için örtüşen birkaç kutu tahmin eder. Her nesne için yalnızca bir kutu bırakmak amacıyla neredeyse her algılayıcı işlemi **Maksimum Olmayanların Bastırılması** (NMS):

1. Kutuları güven puanına göre sıralayın ve en iyisini tutun.
2. Tutulan kutuyla IoU değeri eşik değerinin üzerinde olacak şekilde örtüşen diğer tüm kutuları atın (ör. 0.5) - bunlar büyük olasılıkla aynı nesneyi tanımlar.
3. Kalan kutularla işlemi tekrarlayın.

Ayrı bir **puan eşiği** güven düzeyi düşük kutuları kaldırır. Bu iki parametre birlikte, kaçırılan nesneler ile yanlış alarmlar arasındaki dengeyi belirler. IoU, NMS ve AP'yi kendiniz şu kaynakta uygulayabilirsiniz: [PyTorch not defteri](ObjectDetectionPyTorch.ipynb).

## Farklı Nesne Algılama Yaklaşımları

Nesne algılama algoritmaları genel olarak iki ana sınıfa ayrılır:

* **Bölge Öneri Ağları** (R-CNN, Fast R-CNN, Faster R-CNN). Temel fikir **İlgi Bölgeleri** ((ROI)) üretmek ve en yüksek etkinleşmeyi bulmak için bu bölgeler üzerinde CNN çalıştırmaktır. ROI'lerin daha akıllı bir yöntemle üretilmesi dışında, bu yaklaşım naif yaklaşıma biraz benzer. Bu yöntemlerin başlıca dezavantajlarından biri yavaş olmalarıdır; çünkü görüntü üzerinde CNN sınıflandırıcısını birçok kez çalıştırmamız gerekir.
* **Tek geçişli** (YOLO, SSD, RetinaNet) yöntemlerinde ağ, hem sınıfları hem de ROI'leri tek geçişte tahmin edecek şekilde tasarlanır.

### R-CNN: Bölge Tabanlı CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) kullanarak [Seçici Arama](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI bölgelerinin hiyerarşik yapısını oluşturur. Bu bölgeler daha sonra nesne sınıfını belirlemek için CNN özellik çıkarıcılardan ve SVM sınıflandırıcılardan geçirilir; *sınırlayıcı kutu* koordinatlarını belirlemek içinse doğrusal regresyon kullanılır. [Resmî Makale](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/tr/rcnn1.cae407020dfb1d1f.webp)

> *Görsel: van de Sande ve diğerleri, ICCV’11*

![RCNN-1](../../../../../translated_images/tr/rcnn2.2d9530bb83516484.webp)

> *Görsellerin kaynağı: [bu blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Bu yaklaşım R-CNN'e benzer, ancak bölgeler evrişim katmanları uygulandıktan sonra tanımlanır.

![FRCNN](../../../../../translated_images/tr/f-rcnn.3cda6d9bb4188875.webp)

> Görselin kaynağı: [Resmî Makale](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Bu yaklaşımın temel fikri, ROI'leri tahmin etmek için sinir ağı kullanmaktır; bu ağa *Bölge Öneri Ağı*. [denir. Makale](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/tr/faster-rcnn.8d46c099b87ef30a.webp)

> Görselin kaynağı: [resmî makale](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Bölge Tabanlı Tam Evrişimli Ağ

Bu algoritma Faster R-CNN'den bile hızlıdır. Temel fikir şöyledir:

1. ResNet-101 kullanarak özellikleri çıkarırız
1. Özellikler **Konuma Duyarlı Puan Haritası**. ile işlenir. Her nesne $C$ sınıfı $k\çarpı k$ bölgeye ayrılır ve nesnelerin parçalarını tahmin etmek üzere eğitim yapılır.
1. k $çarpı k\bölgedeki her parça için$ tüm ağlar nesne sınıflarına oy verir ve en çok oyu alan nesne sınıfı seçilir.

![r-fcn görseli](../../../../../translated_images/tr/r-fcn.13eb88158b99a3da.webp)

> Görselin kaynağı: [resmî makale](https://arxiv.org/abs/1605.06409)

### YOLO - Yalnızca Bir Kez Bakarsınız

YOLO, gerçek zamanlı çalışan tek geçişli bir algoritmadır. Temel fikir şöyledir:

 * Görüntü $S\çarpı S$ bölgeye ayrılır
 * Her bölge için **CNN** şunları tahmin eder: $n$ olası nesne, *sınırlayıcı kutu* koordinatları ve *güven*=*olasılığı* * IoU.

 ![YOLO](../../../../../translated_images/tr/yolo.a2648ec82ee8bb4e.webp)

> Görselin kaynağı: [resmî makale](https://arxiv.org/abs/1506.02640)

### Diğer Algoritmalar

* RetinaNet: [resmî makale](https://arxiv.org/abs/1708.02002)
   - [Torchvision'da PyTorch uygulaması](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras uygulaması](https://github.com/fizyr/keras-retinanet)
   - [RetinaNet ile Nesne Algılama](https://keras.io/examples/vision/retinanet/) Keras Örnekleri'nde
* SSD (Tek Çekimli Algılayıcı): [resmî makale](https://arxiv.org/abs/1512.02325)

### Modern Algılayıcılar

Nesne algılama hızla gelişen bir alandır ve yukarıdaki mimariler günümüzde kullanılan yöntemlerin temelini oluşturur:

* YOLO **ailesi** ilk sürümün çok ötesine geçerek gelişmeye devam etti (YOLOv2, v3, ... ve sürdürülen [Ultralytics YOLO](https://docs.ultralytics.com/) modelleri). Bu modeller gerçek zamanlı uygulamalarda popülerdir ve yalnızca birkaç satır Python koduyla kolayca kullanılabilir.
* **DETR** ([makalesi](https://arxiv.org/abs/2005.12872)) doğrudan sabit boyutlu bir *küme* kutu tahmin etmek için transformer kullanır; böylece NMS'ye veya elle tasarlanmış bölge önerilerine ihtiyaç duymaz. Önceden eğitilmiş DETR modelleri [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) kütüphanesinde mevcuttur.
* COCO üzerinde eğitilmiş önceden eğitilmiş Faster R-CNN, RetinaNet, SSD ve diğer algılayıcılar, kutudan çıktığı gibi [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)içinde kullanılabilir. Uygulamada genellikle böyle bir modelle başlayıp kendi verileriniz üzerinde ince ayar yaparsınız.

## ✍️ Alıştırmalar: Nesne Algılama

Aşağıdaki not defterleriyle öğrenmeye devam edin:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - Keras'ta döşeme tabanlı naif yaklaşım ve basit bir sınırlayıcı kutu regresyon modeli.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, maksimum olmayanların bastırılması ve Ortalama Kesinlik'i sıfırdan uygulayın ve önceden eğitilmiş bir nesne algılayıcıyı `torchvision` gerçek bir görüntü üzerinde çalıştırın.

## Sonuç

Bu derste, nesne algılamanın gerçekleştirilebileceği çeşitli yöntemlere hızlıca göz attınız!

## 🚀 Meydan Okuma

YOLO hakkındaki bu makaleleri ve not defterlerini okuyun ve kendiniz deneyin

* [İyi bir blog yazısı](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLO'yu açıklayan
 * [Resmî site](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras uygulaması](https://github.com/experiencor/keras-yolo2), [adım adım not defteri](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras uygulaması](https://github.com/experiencor/keras-yolo2), [adım adım not defteri](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Gözden Geçirme ve Bireysel Çalışma

* [Nesne Algılama](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana tarafından
* [Nesne algılama algoritmalarının iyi bir karşılaştırması](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Nesne Algılama için Derin Öğrenme Algoritmalarına Genel Bakış](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Temel Nesne Algılama Algoritmalarına Adım Adım Giriş](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Nesne Algılama için Faster R-CNN'in Python'da Uygulanması](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Ödev: Nesne Algılama](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->