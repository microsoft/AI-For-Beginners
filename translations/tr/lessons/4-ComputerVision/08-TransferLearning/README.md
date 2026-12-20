# Önceden Eğitilmiş Ağlar ve Aktarım Öğrenmesi

CNN’leri eğitmek çok zaman alabilir ve bu görev için çok miktarda veri gerekir. Ancak bu sürenin büyük kısmı, ağın görüntülerden örüntüler çıkarmak için kullanabileceği en iyi düşük seviyeli filtreleri öğrenmeye harcanır. Şu doğal soru akla geliyor: Bir veri kümesi üzerinde eğitilmiş bir sinir ağını kullanıp tam bir eğitim sürecine gerek kalmadan farklı görüntüleri sınıflandıracak şekilde uyarlayabilir miyiz?

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Bu yaklaşım **aktarım öğrenmesi**, olarak adlandırılır; çünkü bilgiyi bir sinir ağı modelinden diğerine aktarırız. Aktarım öğrenmesinde genellikle, **ImageNet**. gibi büyük bir görüntü veri kümesi üzerinde eğitilmiş, önceden eğitilmiş bir modelle işe başlarız. Bu modeller, genel görüntülerden farklı özellikler çıkarmada zaten başarılıdır ve çoğu durumda, çıkarılan bu özelliklerin üzerine yalnızca bir sınıflandırıcı eklemek iyi sonuçlar verebilir.

> ✅ Aktarım öğrenmesi, Eğitim gibi başka akademik alanlarda da karşılaşabileceğiniz bir terimdir. Bir alandaki bilgiyi alıp başka bir alana uygulama sürecini ifade eder.

## Özellik Çıkarıcı Olarak Önceden Eğitilmiş Modeller

Önceki bölümde ele aldığımız evrişimli ağlar, her biri görüntüden bazı özellikler çıkarması beklenen bir dizi katman içeriyordu. Bu özellikler, düşük seviyeli piksel birleşimlerinden başlayarak (yatay/dikey çizgi veya vuruş gibi)alevdeki bir göz gibi şeylere karşılık gelen daha üst düzey özellik birleşimlerine kadar uzanır. CNN’i yeterince büyük, genel ve çeşitli görüntülerden oluşan bir veri kümesiyle eğitirsek ağ bu ortak özellikleri çıkarmayı öğrenmelidir.

Hem Keras hem de PyTorch, çoğu ImageNet görüntüleri üzerinde eğitilmiş bazı yaygın mimariler için önceden eğitilmiş sinir ağı ağırlıklarını kolayca yüklemeye yarayan işlevler içerir. En sık kullanılanlar önceki dersteki [CNN Mimarileri](../07-ConvNets/CNN_Architectures.md) sayfasında açıklanmıştır. Özellikle aşağıdakilerden birini kullanmayı düşünebilirsiniz:

* **VGG-16/VGG-19** nispeten basit modellerdir ve yine de iyi doğruluk sağlarlar; bu nedenle aktarım öğrenmesinin nasıl çalıştığını görmek için iyi bir ilk denemedirler. Ancak boyutları büyüktür (VGG-16 ağırlıkları yaklaşık 500 MB’tır); bu nedenle gerçek projelerde, ResNet gibi daha yeni modellerle genellikle daha küçük boyutta daha iyi doğruluk elde edebilirsiniz.
* **ResNet** Microsoft Research tarafından 2015’te önerilen bir model ailesidir. VGG’den daha fazla katmana sahiptirler; ancak genellikle daha doğrudurlar ve daha az parametre gerektirirler.
* **MobileNet** mobil cihazlara uygun, boyutu küçültülmüş bir model ailesidir. Kaynaklarınız kısıtlıysa ve doğruluktan biraz ödün verebiliyorsanız bunları kullanın.

VGG-16 ağı tarafından bir kedi görüntüsünden çıkarılan örnek özellikler:

![VGG-16 tarafından çıkarılan özellikler](../../../../../translated_images/tr/features.6291f9c7ba3a0b95.webp)

## Kediler ve Köpekler Veri Kümesi

Bu örnekte, gerçek hayattaki görüntü sınıflandırma senaryosuna oldukça yakın olan [Kediler ve Köpekler](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste)veri kümesini kullanacağız.

## ✍️ Alıştırma: Aktarım Öğrenmesi

İlgili not defterlerinde aktarım öğrenmesinin işleyişine bakalım:

* [Aktarım Öğrenmesi - PyTorch](TransferLearningPyTorch.ipynb)
* [Aktarım Öğrenmesi - TensorFlow](TransferLearningTF.ipynb)

## Düşmanca Bir Kediyi Görselleştirme

Önceden eğitilmiş sinir ağı, kendi *beyninde*, şunlara ilişkin kavramlar da dahil olmak üzere farklı örüntüler barındırır: **ideal kedi** (ideal köpek, ideal zebra vb.). Bunları bir şekilde **görselleştirmek**. ilginç olurdu. Ancak bu kolay değildir; çünkü örüntüler ağın ağırlıklarına dağılmıştır ve ayrıca hiyerarşik bir yapıda düzenlenmiştir.

Başvurabileceğimiz bir yaklaşım, rastgele bir görüntüyle başlayıp ardından bu görüntüyü ağın kedi olduğunu düşünmesini sağlayacak biçimde ayarlamak için **gradyan inişi optimizasyonu** tekniğini kullanmaya çalışmaktır. 

![Görüntü Optimizasyonu Döngüsü](../../../../../translated_images/tr/ideal-cat-loop.999fbb8ff306e044.webp)

Ancak bunu yaparsak, rastgele gürültüye çok benzeyen bir sonuç elde ederiz. Bunun nedeni, *ağın girdiyi kedi sanmasını sağlamanın pek çok yolu olmasıdır*, ve bunların arasında görsel olarak anlam ifade etmeyen yollar da bulunur. Bu görüntüler kediye özgü pek çok örüntü içerse de görsel açıdan ayırt edici olmalarını sağlayacak hiçbir kısıtlama yoktur.

Sonucu iyileştirmek için kayıp fonksiyonuna **varyasyon kaybı**. adı verilen başka bir terim ekleyebiliriz. Bu, görüntüdeki komşu piksellerin ne kadar benzer olduğunu gösteren bir ölçüttür. Varyasyon kaybını en aza indirmek görüntüyü yumuşatır ve gürültüyü ortadan kaldırır; böylece görsel açıdan daha çekici örüntüler ortaya çıkar. İşte yüksek olasılıkla kedi ve zebra olarak sınıflandırılan bu tür “ideal” görüntülere bir örnek:

![İdeal Kedi](../../../../../translated_images/tr/ideal-cat.203dd4597643d6b0.webp) | ![İdeal Zebra](../../../../../translated_images/tr/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *İdeal Kedi* | *İdeal Zebra*

Benzer bir yaklaşım, bir sinir ağına karşı sözde **düşmanca saldırılar** gerçekleştirmek için kullanılabilir. Bir sinir ağını kandırıp köpeği kedi gibi göstermesini istediğimizi varsayalım. Ağın köpek olarak tanıdığı bir köpek görüntüsünü alıp gradyan inişi optimizasyonunu kullanarak biraz değiştirebilir, ağ görüntüyü kedi olarak sınıflandırmaya başlayana kadar bu işlemi sürdürebiliriz:

![Bir Köpek Görüntüsü](../../../../../translated_images/tr/original-dog.8f68a67d2fe0911f.webp) | ![Kedi Olarak Sınıflandırılan Bir Köpek Görüntüsü](../../../../../translated_images/tr/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Bir köpeğin özgün görüntüsü* | *Kedi olarak sınıflandırılan bir köpeğin görüntüsü*

Yukarıdaki sonuçları yeniden üretmek için kodu şu not defterinde görebilirsiniz:

* [İdeal ve Düşmanca Kedi - TensorFlow](AdversarialCat_TF.ipynb)
## Sonuç

Aktarım öğrenmesini kullanarak özel bir nesne sınıflandırma görevi için hızla bir sınıflandırıcı oluşturabilir ve yüksek doğruluk elde edebilirsiniz. Şu anda çözdüğümüz daha karmaşık görevlerin daha yüksek hesaplama gücü gerektirdiğini ve CPU’da kolayca çözülemediğini görebilirsiniz. Bir sonraki ünitede, daha hafif bir uygulama kullanarak aynı modeli daha düşük hesaplama kaynaklarıyla eğitmeyi deneyeceğiz; bu da doğruluğun yalnızca biraz düşmesiyle sonuçlanacak.

## 🚀 Meydan Okuma

Eşlik eden not defterlerinin alt kısmında, aktarım öğrenmesinin eğitim verileri bir ölçüde benzer olduğunda en iyi şekilde çalıştığına ilişkin notlar bulunuyor (örneğin yeni bir hayvan türü). Aktarım öğrenmesi modellerinizin ne kadar iyi ya da kötü performans gösterdiğini görmek için tamamen yeni türlerde görüntülerle bazı denemeler yapın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Gözden Geçirme ve Bireysel Çalışma

Bilginizi başka model eğitim yöntemleriyle derinleştirmek için [TrainingTricks.md](TrainingTricks.md) dosyasını okuyun.

## [Ödev](lab/README.md)

Bu laboratuvarda, gerçek hayattan alınmış [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) kedi ve köpeklerin 37 ırkını içeren evcil hayvanlar veri kümesini kullanacak ve bir aktarım öğrenmesi sınıflandırıcısı oluşturacağız.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->