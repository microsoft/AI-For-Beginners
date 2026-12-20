# Segmentasyon

Daha önce, nesnelerin sınırlayıcı kutularını tahmin ederek görüntüdeki konumlarını belirlememizi sağlayan Nesne Algılama konusunu öğrendik *sınırlayıcı kutularını*. Ancak bazı görevlerde yalnızca sınırlayıcı kutularına değil, nesnelerin daha hassas biçimde konumlandırılmasına da ihtiyaç duyarız. Bu göreve  **segmentasyon**.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentasyon şu şekilde düşünülebilir: **piksel sınıflandırması**, oysa **her bir** görüntü pikselinin sınıfını tahmin etmemiz gerekir (*arka planın* sınıflardan biri olduğu). İki temel segmentasyon algoritması vardır:

* **Anlamsal segmentasyon** yalnızca piksel sınıfını belirtir ve aynı sınıftaki farklı nesneler arasında ayrım yapmaz
* **Örnek segmentasyonu** sınıfları farklı örneklere ayırır.

Örneğin, örnek segmentasyonunda bu koyunlar farklı nesnelerdir; anlamsal segmentasyonda ise tüm koyunlar tek bir sınıfla temsil edilir.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/tr/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Görselin kaynağı: [bu blog yazısı](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Segmentasyon için farklı sinir ağı mimarileri vardır, ancak hepsi aynı yapıya sahiptir. Bir bakıma, daha önce öğrendiğiniz otomatik kodlayıcıya benzer; ancak amacımız özgün görüntüyü parçalarına ayırmak değil, bir **maske**. Bu nedenle bir segmentasyon ağı şu bölümlerden oluşur:

* **Kodlayıcı** giriş görüntüsünden özellikleri çıkarır
* **Kod çözücü** bu özellikleri, **maske görüntüsüne**, dönüştürür; bu görüntü, sınıf sayısına karşılık gelen kanal sayısına ve girişle aynı boyuta sahiptir.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/tr/segm.92442f2cb42ff4fa.webp" width="80%">

> Görselin kaynağı: [bu yayın](https://arxiv.org/pdf/2001.05566.pdf)

Segmentasyonda kullanılan kayıp fonksiyonundan özellikle söz etmeliyiz. Klasik otomatik kodlayıcıları kullanırken iki görüntü arasındaki benzerliği ölçmemiz gerekir; bunun için ortalama kare hatasını (MSE) kullanabiliriz. Segmentasyonda, hedef maske görüntüsündeki her piksel sınıf numarasını temsil eder ve bu numara (üçüncü boyut boyunca one-hot kodlamasıyla gösterilir), bu nedenle sınıflandırmaya özgü kayıp fonksiyonlarını, yani tüm pikseller üzerinden ortalaması alınan çapraz entropi kaybını kullanmamız gerekir. Maske ikiliyse **ikili çapraz entropi kaybı** (BCE) kullanılır.

> ✅ One-hot kodlama, bir sınıf etiketini sınıf sayısına eşit uzunlukta bir vektöre kodlama yöntemidir. Şu yazıya göz atın: [bu makale](https://datagy.io/sklearn-one-hot-encode/) , bu teknik hakkında bilgi veriyor.

## Tıbbi Görüntülemede Segmentasyon

Bu derste, ağı insan benlerini tanıyacak şekilde eğiterek segmentasyonu uygulamalı olarak göreceğiz (nevüs olarak da bilinir) tıbbi görüntülerde. Görüntülerin kaynağı, [Mendonça ve çalışma arkadaşlarının 2013 tarihli makalesinde](https://doi.org/10.1109/EMBC.2013.6610779)açıklanan PH² dermoskopik görüntü veri tabanıdır. Önceki arşiv bağlantısı artık kullanılamıyor; güncel ve yetkili bir indirme bağlantısı ile kullanım koşulları doğrulanmadı. Devam etmeden önce iki not defterindeki veri kümesi kurulum notuna bakın. Bu veri kümesi üç sınıftan 200 görüntü içerir: tipik nevüs, atipik nevüs ve melanom. Tüm görüntülerde ayrıca nevüsü çevreleyen bir **maske** bulunur.

> ✅ Bu teknik, bu tür tıbbi görüntüleme için özellikle uygundur; peki gerçek dünyada başka hangi uygulamalarda kullanılabileceğini düşünüyorsunuz?

<img alt="navi" src="../../../../../translated_images/tr/navi.2f20b727910110ea.webp"/>

> PH görüntüsü<sup>2</sup> veri tabanından

Herhangi bir nevüsü arka planından ayırmak için bir model eğiteceğiz.

## ✍️ Alıştırmalar: Anlamsal Segmentasyon

Farklı anlamsal segmentasyon mimarileri hakkında daha fazla bilgi edinmek, bunlarla çalışmayı denemek ve uygulamadaki hâllerini görmek için aşağıdaki not defterlerini açın.

* [Semantic Segmentation Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantic Segmentation TensorFlow](SemanticSegmentationTF.ipynb)

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Sonuç

Segmentasyon, sınırlayıcı kutuların ötesine geçerek piksel düzeyinde sınıflandırma yapmamızı sağlayan, görüntü sınıflandırması için çok güçlü bir tekniktir. Tıbbi görüntüleme de dâhil olmak üzere birçok uygulamada kullanılır.

## 🚀 Meydan okuma

Vücut segmentasyonu, insan görüntülerinde yapabileceğimiz yaygın görevlerden yalnızca biridir. Diğer önemli görevler arasında **iskelet algılama** ve **poz algılama**. bulunur. Poz algılamanın nasıl kullanılabileceğini görmek için [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) kütüphanesini deneyin.

## Gözden Geçirme ve Bireysel Çalışma

Bu [Wikipedia makalesi](https://wikipedia.org/wiki/Image_segmentation) bu tekniğin çeşitli uygulamalarına dair iyi bir genel bakış sunuyor. Bu araştırma alanındaki Örnek Segmentasyonu ve Panoptik Segmentasyon alt alanları hakkında kendi başınıza daha fazla bilgi edinin.

## [Ödev](lab/README.md)

Bu laboratuvar çalışmasında, **insan vücudu segmentasyonunu** şu veri kümesini kullanarak deneyin: [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) Kaggle'dan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->