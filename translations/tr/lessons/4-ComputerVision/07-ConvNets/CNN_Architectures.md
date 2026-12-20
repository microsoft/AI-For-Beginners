# İyi Bilinen CNN Mimarileri

### VGG-16

VGG-16, 2014 yılında ImageNet ilk 5 sınıflandırmasında %92,7 doğruluk elde etmiş bir ağdır. Katman yapısı şöyledir:

![ImageNet Katmanları](../../../../../translated_images/tr/vgg-16-arch1.d901a5583b3a51ba.webp)

Gördüğünüz gibi VGG, evrişim-havuzlama katmanlarının sıralandığı geleneksel bir piramit mimarisini izler.

![ImageNet Piramidi](../../../../../translated_images/tr/vgg-16-arch.64ff2137f50dd49f.webp)

> Görselin kaynağı: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet, Microsoft Research tarafından 2015'te önerilen bir model ailesidir. ResNet'in temel fikri, **artık bloklar**:

<img src="../../../../../translated_images/tr/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Görselin kaynağı: [bu makale](https://arxiv.org/pdf/1512.03385.pdf)

Kimlik geçişini kullanmanın nedeni, katmanımızın tahmin etmesini sağlamaktır: **farkı** önceki bir katmanın sonucu ile artık bloğun çıktısı arasındaki; dolayısıyla adı *artık*. Bu blokların eğitilmesi çok daha kolaydır ve bu bloklardan çok sayıda yığılarak çok derin ağlar oluşturulabilir ((en yaygın çeşitleri ResNet-50, ResNet-101 ve ResNet-152'dir; sayı katman sayısını belirtir)).

Bu ağı, karmaşıklığını veri kümesine göre ayarlayabilen bir yapı olarak da düşünebilirsiniz. Ağı eğitmeye ilk başladığınızda ağırlık değerleri küçüktür ve sinyalin çoğu kimlik geçiş katmanlarından geçer. Eğitim ilerledikçe ve ağırlıklar büyüdükçe ağ parametrelerinin önemi artar ve ağlar, eğitim görüntülerini doğru sınıflandırmak için gereken ifade gücünü karşılayacak şekilde uyum sağlar.

### Google Inception

Google Inception mimarisi bu fikri bir adım ileri taşır ve her ağ katmanını birkaç farklı yolun birleşimi olarak oluşturur:

<img src="../../../../../translated_images/tr/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Görselin kaynağı: [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Burada 1x1 evrişimlerin rolünü vurgulamamız gerekir; çünkü başlangıçta anlamlı görünmezler. Görüntü üzerinde neden 1x1 filtre uygulayalım? Ancak evrişim filtrelerinin birden fazla derinlik kanalıyla da çalıştığını unutmamalısınız (başlangıçta RGB renk kanalları, sonraki katmanlarda ise farklı filtrelere ait kanallar)ve 1x1 evrişim, farklı eğitilebilir ağırlıklar kullanarak bu giriş kanallarını birbiriyle karıştırmak için kullanılır. Ayrıca aşağı örnekleme olarak da görülebilir: (havuzlama) kanal boyutu boyunca.

İşte [konuyla ilgili güzel bir blog yazısı](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) ve [orijinal makale](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet, mobil cihazlar için uygun, boyutu küçültülmüş modellerden oluşan bir ailedir. Kaynaklarınız kısıtlıysa ve doğruluktan biraz ödün verebiliyorsanız bunları kullanın. Temel fikir, sözde **derinlik ayrılabilir evrişimdir**, ve bu yöntem, evrişim filtrelerinin uzamsal evrişimler ile derinlik kanalları üzerinde uygulanan 1x1 evrişimin birleşimi olarak ifade edilmesini sağlar. Bu, parametre sayısını önemli ölçüde azaltarak ağın boyutunu küçültür ve daha az veriyle eğitilmesini kolaylaştırır.

İşte [MobileNet hakkında güzel bir blog yazısı](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Sonuç

Bu ünitede, bilgisayarlı görü sinir ağlarının temel kavramı olan evrişimli ağları öğrendiniz. Görüntü sınıflandırma, nesne algılama ve hatta görüntü oluşturma ağlarına güç veren gerçek yaşam mimarilerinin tümü, yalnızca daha fazla katman ve bazı ek eğitim yöntemleriyle CNN'lere dayanır.

## 🚀 Meydan okuma

Eşlik eden not defterlerinin sonunda daha yüksek doğruluğa nasıl ulaşılacağına ilişkin notlar bulunuyor. Daha yüksek doğruluk elde edip edemeyeceğinizi görmek için bazı deneyler yapın.

## [Ders sonrası sınavı](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Gözden Geçirme ve Bireysel Çalışma

CNN'ler çoğunlukla bilgisayarlı görü görevlerinde kullanılsa da sabit boyutlu örüntüleri çıkarmakta genellikle başarılıdır. Örneğin seslerle çalışıyorsak, ses sinyalindeki belirli örüntüleri aramak için de CNN'leri kullanmak isteyebiliriz; bu durumda filtreler tek boyutlu olur (ve bu CNN'ye 1D-CNN denir). Ayrıca bazen videoda meydana gelen belirli olaylar gibi çok boyutlu uzaylardaki özellikleri çıkarmak için 3D-CNN kullanılır; CNN, özelliklerin zaman içinde değişmesine ilişkin belirli örüntüleri yakalayabilir. CNN'lerle yapılabilecek diğer görevleri gözden geçirip bireysel olarak inceleyin.

## [Ödev](lab/README.md)

Bu laboratuvarda farklı kedi ve köpek ırklarını sınıflandırmanız isteniyor. Bu görüntüler MNIST veri kümesindekilerden daha karmaşıktır, boyutları daha büyüktür ve 10'dan fazla sınıf vardır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->