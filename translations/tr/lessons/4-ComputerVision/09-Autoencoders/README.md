# Oto kodlayıcılar

CNN'leri eğitirken karşılaştığımız sorunlardan biri, çok miktarda etiketli veriye ihtiyaç duymamızdır. Görüntü sınıflandırmada görüntüleri farklı sınıflara ayırmamız gerekir; bu da elle yapılması gereken bir iştir.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Ancak, ham (etiketlenmemiş) verileri CNN özellik çıkarıcılarını eğitmek için kullanmak isteyebiliriz; buna **öz denetimli öğrenme**. Etiketler yerine, eğitim görüntülerini hem ağ girdisi hem de çıktısı olarak kullanacağız. **Oto kodlayıcıların** temel fikri, bir **kodlayıcı ağına** sahip olmamız ve bu ağın girdi görüntüsünü bir **gizil uzaya** (dönüştürmesidir; bu genellikle daha küçük boyutlu bir vektördür). Ardından, **kod çözücü ağının**, amacı özgün görüntüyü yeniden oluşturmaktır.

> ✅ Bir [oto kodlayıcı](https://wikipedia.org/wiki/Autoencoder) “etiketlenmemiş verilerin verimli kodlamalarını öğrenmek için kullanılan bir yapay sinir ağı türüdür.”

Özgün görüntüden doğru bir yeniden oluşturma sağlayacak kadar çok bilgi yakalamak üzere bir oto kodlayıcı eğittiğimiz için ağ, girdi görüntülerinin anlamını yakalamak üzere en iyi **gömme gösterimini** bulmaya çalışır.

![Oto Kodlayıcı Diyagramı](../../../../../translated_images/tr/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Görsel kaynağı: [Keras blogu](https://blog.keras.io/building-autoencoders-in-keras.html)

## Oto kodlayıcıların kullanım senaryoları

Özgün görüntüleri yeniden oluşturmak tek başına faydalı görünmese de oto kodlayıcıların özellikle yararlı olduğu birkaç senaryo vardır:

* **Görüntüleri görselleştirmek için boyutlarının küçültülmesi** veya **eğitim görüntülerinin gömmelerinin oluşturulması**. Oto kodlayıcılar genellikle PCA'den daha iyi sonuçlar verir; çünkü görüntülerin uzamsal yapısını ve hiyerarşik özelliklerini hesaba katarlar.
* **Gürültü giderme**, yani görüntüden gürültünün kaldırılması. Gürültü çok miktarda işe yaramaz bilgi içerdiğinden oto kodlayıcı bunların tümünü görece küçük bir gizil uzaya sığdıramaz ve bu nedenle görüntünün yalnızca önemli kısmını yakalar. Gürültü giderme modellerini eğitirken özgün görüntülerle başlar, oto kodlayıcıya girdi olarak yapay biçimde gürültü eklenmiş görüntüleri kullanırız.
* **Süper çözünürlük**, yani görüntü çözünürlüğünün artırılması. Yüksek çözünürlüklü görüntülerle başlar ve oto kodlayıcıya girdi olarak daha düşük çözünürlüklü görüntüyü veririz.
* **Üretici modeller**. Oto kodlayıcıyı eğittikten sonra, rastgele gizil vektörlerden başlayarak yeni nesneler oluşturmak için kod çözücü kısmı kullanılabilir.

## Varyasyonel Oto Kodlayıcılar (VAE)

Geleneksel oto kodlayıcılar, girdi görüntülerinin önemli özelliklerini belirleyerek girdi verilerinin boyutunu bir şekilde küçültür. Ancak gizil vektörler çoğu zaman pek anlamlı değildir. Başka bir deyişle, örnek olarak MNIST veri kümesini ele alırsak, farklı gizil vektörlerin hangi rakamlara karşılık geldiğini belirlemek kolay değildir; çünkü birbirine yakın gizil vektörler mutlaka aynı rakamlara karşılık gelmez.

Öte yandan, *üretici* modelleri eğitmek için gizil uzayı bir ölçüde anlamak daha iyidir. Bu fikir bizi **varyasyonel oto kodlayıcıya** ((VAE)).

VAE, *istatistiksel dağılımı* öğrenen oto kodlayıcıdır. Bu dağılıma **gizil dağılım**. denir. Örneğin, gizil vektörlerin belirli bir ortalama z<sub>mean</sub> ve standart sapma z<sub>sigma</sub> (ile normal dağılıma sahip olmasını isteyebiliriz; ortalama ve standart sapma, d boyutlu vektörlerdir). VAE'deki kodlayıcı bu parametreleri tahmin etmeyi öğrenir; ardından kod çözücü, nesneyi yeniden oluşturmak için bu dağılımdan rastgele bir vektör alır.

Özetle:

 * Girdi vektöründen `z_mean` ve `z_log_sigma` (standart sapmanın kendisini tahmin etmek yerine logaritmasını tahmin ederiz)
 * Bir vektör örnekleriz `sample` N dağılımından(z<sub>mean</sub>exp(z<sub>log\_sigma</sub>))
 * Kod çözücü, özgün görüntüyü şu değerle çözmeye çalışır: `sample` girdi vektörü olarak

 <img src="../../../../../translated_images/tr/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Görsel kaynağı: [bu blog yazısı](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) Isaak Dykeman tarafından

Varyasyonel oto kodlayıcılar, iki bölümden oluşan karmaşık bir kayıp işlevi kullanır:

* **Yeniden oluşturma kaybı** yeniden oluşturulan görüntünün hedef görüntüye ne kadar benzediğini gösteren kayıp işlevidir (Ortalama Kare Hata (MSE) olabilir). Normal oto kodlayıcılardakiyle aynı kayıp işlevidir.
* **KL kaybı**, gizil değişken dağılımlarının normal dağılıma yakın kalmasını sağlar. Bu kayıp, [Kullback-Leibler ıraksaması](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) kavramına dayanır; bu, iki istatistiksel dağılımın ne kadar benzer olduğunu tahmin etmeye yarayan bir ölçüttür.

VAE'lerin önemli bir avantajı, gizil vektörleri hangi dağılımdan örnekleyeceğimizi bildiğimiz için yeni görüntüleri görece kolay biçimde oluşturabilmemizdir. Örneğin, MNIST üzerinde 2B gizil vektör kullanan bir VAE eğitirsek farklı rakamlar elde etmek için gizil vektörün bileşenlerini değiştirebiliriz:

<img alt="vaemnist" src="../../../../../translated_images/tr/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

Gizil parametre uzayının farklı bölgelerinden gizil vektörler almaya başladıkça görüntülerin birbirine nasıl dönüştüğünü gözlemleyin. Bu uzayı 2B olarak da görselleştirebiliriz:

<img alt="vaemnist cluster" src="../../../../../translated_images/tr/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Alıştırmalar: Oto kodlayıcılar

Bu ilgili not defterlerinde oto kodlayıcılar hakkında daha fazla bilgi edinin:

* [TensorFlow'da oto kodlayıcılar](AutoencodersTF.ipynb)
* [PyTorch'ta oto kodlayıcılar](AutoEncodersPyTorch.ipynb)

TensorFlow not defterinin VAE bölümü eski grafik modu API'lerini kullanır ve Keras 3 ile uyumlu değildir. Güncel bir uygulama için şu örneği kullanın: [Keras VAE örneği](https://keras.io/examples/generative/vae/).

## Oto kodlayıcıların özellikleri

* **Veriye özgü** — yalnızca eğitildikleri görüntü türlerinde iyi çalışırlar. Örneğin, çiçekler üzerinde bir süper çözünürlük ağı eğitirsek portrelerde iyi sonuç vermez. Bunun nedeni, ağın eğitim veri kümesinden öğrendiği özelliklerdeki ince ayrıntıları kullanarak görüntünün çözünürlüğünü artırabilmesidir.
* **Kayıplı** — yeniden oluşturulan görüntü, özgün görüntüyle aynı değildir. Kaybın niteliğini, eğitim sırasında kullanılan *kayıp işlevi* belirler
* Etiketsiz **veriler üzerinde çalışır**

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Sonuç

Bu derste, yapay zekâ araştırmacılarının kullanabileceği çeşitli oto kodlayıcı türlerini öğrendiniz. Bunları nasıl oluşturacağınızı ve görüntüleri yeniden oluşturmak için nasıl kullanacağınızı gördünüz. Ayrıca VAE'leri ve yeni görüntüler oluşturmak için nasıl kullanılacaklarını öğrendiniz.

## 🚀 Meydan okuma

Bu derste oto kodlayıcıların görüntülerde kullanımını öğrendiniz. Ancak bunlar müzik için de kullanılabilir.! Magenta projesinin [MusicVAE](https://magenta.tensorflow.org/music-vae) projesine göz atın; bu proje müziği yeniden oluşturmayı öğrenmek için oto kodlayıcılar kullanır. Neler oluşturabileceğinizi görmek için bu kitaplıkla bazı [denemeler](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) yapın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Gözden geçirme ve kendi kendine çalışma

Başvuru için oto kodlayıcılar hakkında şu kaynaklardan daha fazla bilgi edinin:

* [Keras'ta Oto Kodlayıcılar Oluşturma](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHive blog yazısı](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Varyasyonel Oto Kodlayıcılar Açıklanıyor](https://kvfrans.com/variational-autoencoders-explained/)
* [Koşullu Varyasyonel Oto Kodlayıcılar](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Ödev

Sonunda [TensorFlow kullanan bu not defterinin](AutoencodersTF.ipynb)bir “görev” bulacaksınız; bunu ödeviniz olarak yapın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->