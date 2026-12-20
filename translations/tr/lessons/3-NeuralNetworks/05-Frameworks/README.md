# Sinir Ağı Çerçeveleri

Daha önce öğrendiğimiz gibi, sinir ağlarını verimli bir şekilde eğitebilmek için iki şey yapmamız gerekir:

* Tensörler üzerinde işlem yapmak; örneğin çarpma, toplama ve sigmoid veya softmax gibi bazı işlevleri hesaplamak
* Gradyan inişi optimizasyonunu gerçekleştirmek için tüm ifadelerin gradyanlarını hesaplamak

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Her ne kadar `numpy` kütüphanesi ilk kısmı yapabilse de, gradyanları hesaplamak için bir mekanizmaya ihtiyacımız var. Önceki bölümde geliştirdiğimiz [çerçevemizde](../04-OwnFramework/OwnFramework.ipynb) geri yayılımı gerçekleştiren yöntemin içinde tüm türev işlevlerini elle programlamamız gerekiyordu. İdeal olarak bir çerçeve, tanımlayabildiğimiz `backward` herhangi bir ifadenin gradyanlarını hesaplama olanağı sunmalıdır; *herhangi bir ifadeyi* tanımlayabiliriz.

Bir diğer önemli nokta, GPU'da veya [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)gibi diğer özel hesaplama birimlerinde hesaplama yapabilmektir. Derin sinir ağlarının eğitimi *çok sayıda* hesaplama gerektirir ve bu hesaplamaları GPU'larda paralelleştirebilmek çok önemlidir.

> ✅ Bir hesaplamayı **paralelleştirmek,** bağımsız bölümlerini aynı anda gerçekleştirmek demektir; örneğin bir GPU içindeki birçok işlem biriminde veya birden fazla cihazda.

Yaygın olarak kullanılan iki sinir ağı çerçevesi [TensorFlow](https://www.tensorflow.org/) ve [PyTorch](https://pytorch.org/)'tur. Her ikisi de tensör işlemleri ve otomatik türev alma olanağı sunar. [Keras](https://keras.io/keras_3/) daha üst düzey model oluşturma ve eğitim API'leri sunar; Keras 3, arka uç olarak TensorFlow, PyTorch veya JAX kullanabilir. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) PyTorch için daha üst düzey eğitim araçları sunar.

Düşük Düzeyli API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Üst Düzey API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3, PyTorch veya JAX üzerinde de çalışabilir; dolayısıyla bu tablo tek seçenekleri değil, yaygın eşleşmeleri gösterir.

**Her iki çerçevenin düşük düzeyli API'leri** sözde **hesaplama grafikleri**. Bu grafik, çıktının nasıl hesaplanacağını tanımlar; (genellikle kayıp işlevini) verilen giriş parametreleriyle hesaplar ve kullanılabilir olması durumunda GPU'da hesaplanmak üzere gönderilebilir. Bu hesaplama grafiğinin türevini alıp gradyanları hesaplayan işlevler vardır; bu gradyanlar daha sonra model parametrelerini optimize etmek için kullanılabilir.

**Üst düzey API'ler** sinir ağlarını oluşturmayı ve eğitmeyi kolaylaştırır. Basit bir model, katmanlardan oluşan bir dizi olabilirken daha karmaşık modeller dallara veya paylaşılan katmanlara sahip olabilir. Keras bir `fit` yöntem sunar; diğer kütüphaneler eğitim arayüzlerini farklı şekilde düzenleyebilir.

Üst düzey API, çok sayıda ayrıntıyla uğraşmadan tipik sinir ağlarını çok hızlı oluşturmanızı sağlar. Aynı zamanda düşük düzeyli API, eğitim süreci üzerinde çok daha fazla kontrol sunar ve bu nedenle yeni sinir ağı mimarileriyle çalışırken araştırmalarda sıkça kullanılır.

Her iki API'yi birlikte kullanabileceğinizi anlamak da önemlidir. Örneğin, düşük düzeyli API'yi kullanarak kendi ağ katmanı mimarinizi geliştirebilir, ardından bunu üst düzey API ile oluşturulup eğitilen daha büyük bir ağ içinde kullanabilirsiniz. Ya da üst düzey API'yi kullanarak katmanlar dizisi biçiminde bir ağ tanımlayabilir ve optimizasyonu gerçekleştirmek için kendi düşük düzeyli eğitim döngünüzü kullanabilirsiniz. Her iki API de aynı temel kavramları kullanır ve birlikte iyi çalışacak şekilde tasarlanmıştır.

## Öğrenme

Bu kursta içeriğin çoğunu hem PyTorch hem de TensorFlow için sunuyoruz. Tercih ettiğiniz çerçeveyi seçip yalnızca ilgili not defterlerini inceleyebilirsiniz. Hangi çerçeveyi seçeceğinizden emin değilseniz, internette şu konudaki tartışmaları okuyun: **PyTorch ve TensorFlow karşılaştırması**. Daha iyi anlamak için her iki çerçeveyi de inceleyebilirsiniz.

Mümkün olduğunda basitlik adına Üst Düzey API'leri kullanacağız. Bununla birlikte, sinir ağlarının nasıl çalıştığını temelden anlamanın önemli olduğuna inanıyoruz; bu nedenle başlangıçta düşük düzeyli API ve tensörlerle çalışmaya başlıyoruz. Ancak hızlıca ilerlemek istiyorsanız ve bu ayrıntıları öğrenmeye çok zaman ayırmak istemiyorsanız, bu bölümleri atlayıp doğrudan üst düzey API not defterlerine geçebilirsiniz.

## ✍️ Alıştırmalar: Çerçeveler

Öğrenmeye aşağıdaki not defterlerinde devam edin:

Düşük Düzeyli API | [TensorFlow+Keras Not Defteri](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Üst Düzey API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Çerçevelere hâkim olduktan sonra, aşırı öğrenme kavramını gözden geçirelim.

# Aşırı öğrenme

Aşırı öğrenme, makine öğrenmesinde son derece önemli bir kavramdır ve doğru anlaşılması çok önemlidir!

Aşağıdaki grafiklerde gösterilen (ile temsil edilen `x` 5 noktayı yaklaşık olarak belirleme problemini ele alalım:):

![doğrusal](../../../../../translated_images/tr/overfit1.f24b71c6f652e59e.webp) | ![aşırı uyumlu](../../../../../translated_images/tr/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Doğrusal model, 2 parametre** | **Doğrusal olmayan model, 7 parametre**
Eğitim hatası = 5.3 | Eğitim hatası = 0
Doğrulama hatası = 5.1 | Doğrulama hatası = 20

* Solda iyi bir düz çizgi yaklaşımı görüyoruz. Parametre sayısı uygun olduğundan model, noktaların dağılımının ardındaki fikri doğru biçimde yakalar.
* Sağda model fazla güçlüdür. Yalnızca 5 noktamız, modelde ise 7 parametre olduğundan model, tüm noktalardan geçecek şekilde ayarlanabilir ve böylece eğitim hatası 0 olur. Ancak bu, modelin verilerin ardındaki doğru örüntüyü anlamasını engeller; bu nedenle doğrulama hatası çok yüksektir.

Modelin karmaşıklığı ((parametre sayısı)) ile eğitim örneklerinin sayısı arasında doğru dengeyi kurmak çok önemlidir.

## Aşırı öğrenme neden ortaya çıkar?

  * Yeterli eğitim verisi olmaması
  * Fazla güçlü model
  * Giriş verilerinde çok fazla gürültü olması

## Aşırı öğrenme nasıl tespit edilir?

Yukarıdaki grafikten de görebileceğiniz gibi aşırı öğrenme, eğitim hatasının çok düşük, doğrulama hatasının ise yüksek olmasıyla tespit edilebilir. Normalde eğitim sırasında hem eğitim hem de doğrulama hatalarının azalmaya başladığını görürüz; ardından bir noktada doğrulama hatası azalmayı bırakıp yükselmeye başlayabilir. Bu, aşırı öğrenmenin işaretidir ve muhtemelen eğitimi bu noktada durdurmamız gerektiğini gösterir (ya da en azından modelin bir anlık görüntüsünü kaydetmeliyiz.).

![aşırı öğrenme](../../../../../translated_images/tr/Overfitting.408ad91cd90b4371.webp)

## Aşırı öğrenme nasıl önlenir?

Aşırı öğrenmenin meydana geldiğini görürseniz şunlardan birini yapabilirsiniz:

 * Eğitim verisi miktarını artırın
 * Modelin karmaşıklığını azaltın
 * Bir tür [düzenlileştirme tekniği](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)kullanın; örneğin [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout)(Bırakma); bunu daha sonra ele alacağız.

## Aşırı Öğrenme ve Yanlılık-Varyans Dengesi

Aşırı öğrenme, istatistikte daha genel bir sorun olan [Yanlılık-Varyans Dengesi](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)kavramının bir örneğidir. Modelimizdeki olası hata kaynaklarını ele alırsak iki tür hata görebiliriz:

* **Yanlılık hataları** algoritmamızın eğitim verileri arasındaki ilişkiyi doğru biçimde yakalayamamasından kaynaklanır. Bunun nedeni modelimizin yeterince güçlü olmaması (**(eksik öğrenme)**).
* **Varyans hataları**, ise modelin anlamlı ilişkiler yerine giriş verilerindeki gürültüyü yaklaşık olarak öğrenmesinden kaynaklanır (**(aşırı öğrenme).**).

Yanlılık-varyans açısından, varyansı yüksek bir model eğitim verilerindeki gürültüye uyum sağlar; bu nedenle doğrulama hatası yükselmeye başlarken eğitim hatası düşmeye devam edebilir. **Erken durdurma** doğrulama hatası iyileşmeyi bıraktığında eğitimi sona erdirmek demektir. Düzenlileştirme, aşırı öğrenmeyi azaltmanın bir başka yoludur. Bunların hiçbiri modelin iyi genelleme yapacağını garanti etmez.

## Sonuç

Bu derste, en popüler iki yapay zekâ çerçevesi olan TensorFlow ve PyTorch'un çeşitli API'leri arasındaki farkları öğrendiniz. Ayrıca çok önemli bir konu olan aşırı öğrenmeyi de öğrendiniz.

## 🚀 Görev

Eşlik eden not defterlerinin sonunda 'görevler' bulacaksınız; not defterlerini inceleyip görevleri tamamlayın.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Gözden Geçirme ve Bireysel Çalışma

Aşağıdaki konularda araştırma yapın:

- TensorFlow
- PyTorch
- Aşırı öğrenme

Kendinize şu soruları sorun:

- TensorFlow ile PyTorch arasındaki fark nedir?
- Aşırı öğrenme ile eksik öğrenme arasındaki fark nedir?

## [Ödev](lab/README.md)

Bu laboratuvar çalışmasında PyTorch veya TensorFlow kullanarak tek katmanlı ve çok katmanlı, tam bağlantılı ağlarla iki sınıflandırma problemini çözmeniz isteniyor.

* [Yönergeler](lab/README.md)
* [Not defteri](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->