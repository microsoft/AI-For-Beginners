# Sinir Ağlarına Giriş. Çok Katmanlı Algılayıcı

Önceki bölümde en basit sinir ağı modeli olan tek katmanlı algılayıcıyı, doğrusal ve iki sınıflı bir sınıflandırma modelini öğrendiniz.

Bu bölümde bu modeli daha esnek bir çerçeveye genişleterek şunları yapmamızı sağlayacağız:

* gerçekleştirmek **çok sınıflı sınıflandırma** iki sınıflı sınıflandırmaya ek olarak
* çözmek **regresyon problemleri** sınıflandırmaya ek olarak
* doğrusal olarak ayrılamayan sınıfları ayırmak

Ayrıca farklı sinir ağı mimarileri oluşturmamızı sağlayacak kendi modüler Python çerçevemizi geliştireceğiz.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Makine Öğrenmesinin Biçimselleştirilmesi

Makine Öğrenmesi problemini biçimselleştirerek başlayalım. Bir eğitim veri kümesine sahip olduğumuzu varsayalım **X** etiketleriyle **Y**, ve bir model oluşturmamız gerekiyor *f* en doğru tahminleri yapacak. Tahminlerin kalitesi şu ölçütle değerlendirilir: **Kayıp fonksiyonu** &lagran;. Aşağıdaki kayıp fonksiyonları sıklıkla kullanılır:

* Sayı tahmin etmemiz gereken regresyon problemlerinde şunu kullanabiliriz **mutlak hata** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ya da **karesel hata** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Sınıflandırma için şunu ölçebiliriz: **0-1 kaybı**, hatalı tahminlerin oranını. Olağan tek etiketli sınıflandırmada bu, 1 eksi doğruluğa eşittir. Gradyan inişiyle eğitim yapmak için, **lojistik kayıp** genellikle bunun yerine kullanılır.

Tek katmanlı algılayıcıda, fonksiyon *f* doğrusal bir fonksiyon olarak tanımlanmıştı *f(x)=wx+b* (burada *w* ağırlık matrisi, *x* girdi özelliklerinin vektörü ve *b* sapma vektörüdür). Farklı sinir ağı mimarilerinde bu fonksiyon daha karmaşık bir biçim alabilir.

> Sınıflandırma durumunda, ağın çıktısı olarak ilgili sınıfların olasılıklarını elde etmek genellikle istenir. Rastgele sayıları olasılıklara dönüştürmek için (ör. çıktıyı normalleştirmek için)sıklıkla şu fonksiyonu kullanırız: **softmax** fonksiyonunu &sigma;, ve fonksiyon *f* şu hale gelir: *f(x)=&sigma;(wx+b)*

Tanımında *f* yukarıdaki, *w* ve *b* olarak adlandırılır **parametreler** &theta;=⟨*w,b*⟩. Veri kümesi ⟨**X**,**Y**⟩, verildiğinde, parametrelerin bir fonksiyonu olarak tüm veri kümesi üzerindeki toplam hatayı hesaplayabiliriz &theta;.

> ✅ **Sinir ağı eğitimindeki amaç, parametreleri değiştirerek hatayı en aza indirmektir &theta;**

## Gradyan İnişiyle Optimizasyon

Fonksiyon optimizasyonunda, **gradyan inişi**. olarak bilinen yaygın bir yöntem vardır. Bu yöntemde bir türev (çok boyutlu durumda **gradyan**) olarak adlandırılır. Kayıp fonksiyonunun parametrelere göre gradyanını hesaplayıp, hatanın azalacağı şekilde parametreleri değiştirebiliriz. Bu, şu şekilde biçimselleştirilebilir:

* Parametreleri rastgele bazı w değerleriyle başlatın<sup>(0)</sup>, b<sup>(0)</sup>
* Aşağıdaki adımı birçok kez tekrarlayın:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Eğitim sırasında optimizasyon adımlarının tüm veri kümesi dikkate alınarak hesaplanması gerekir (kaybın tüm eğitim örnekleri üzerinden toplam olarak hesaplandığını unutmayın). Ancak gerçek hayatta veri kümesinin **mini yığınlar**, adı verilen küçük parçalarını alır ve gradyanları verilerin bir alt kümesine göre hesaplarız. Alt küme her seferinde rastgele seçildiğinden, bu yönteme **stokastik gradyan inişi** (SGD).

## Çok Katmanlı Algılayıcılar ve Geri Yayılım

Yukarıda gördüğümüz gibi, tek katmanlı bir ağ doğrusal olarak ayrılabilen sınıfları sınıflandırabilir. Daha zengin bir model oluşturmak için ağın birkaç katmanını birleştirebiliriz. Matematiksel olarak bu, fonksiyonun *f* daha karmaşık bir biçime sahip olacağı ve birkaç adımda hesaplanacağı anlamına gelir:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Burada, &alpha; bir **doğrusal olmayan aktivasyon fonksiyonu**, &sigma; bir softmax fonksiyonudur ve parametreler &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradyan inişi algoritması aynı kalır, ancak gradyanları hesaplamak daha zor olacaktır. Zincir kuralına göre türevleri şöyle hesaplayabiliriz:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Zincir kuralı, kayıp fonksiyonunun parametrelere göre türevlerini hesaplamak için kullanılır.

Tüm bu ifadelerin en solundaki kısmın aynı olduğuna dikkat edin; bu nedenle türevleri kayıp fonksiyonundan başlayıp hesaplama grafiğinde "geriye" doğru ilerleyerek verimli biçimde hesaplayabiliriz. Bu gradyan hesaplama yöntemine **geri yayılım**, ya da "backprop" denir; gradyan inişi gibi bir optimizasyon algoritması daha sonra parametreleri güncellemek için gradyanları kullanır.

<img alt="compute graph" src="../../../../../translated_images/tr/ComputeGraphGrad.4626252c0de03507.webp"/>

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Backprop'u not defteri örneğimizde çok daha ayrıntılı ele alacağız.  

## Sonuç

Bu derste kendi sinir ağı kitaplığımızı oluşturduk ve bunu basit, iki boyutlu bir sınıflandırma görevinde kullandık.

## 🚀 Meydan okuma

Eşlik eden not defterinde, çok katmanlı algılayıcılar oluşturup eğitmek için kendi çerçevenizi uygulayacaksınız. Modern sinir ağlarının nasıl çalıştığını ayrıntılı olarak görebileceksiniz.

Şuradaki [OwnFramework](OwnFramework.ipynb) not defterine geçin ve çalışmaları tamamlayın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Gözden Geçirme ve Bireysel Çalışma

Geri yayılım, yapay zekâ ve makine öğrenmesinde kullanılan yaygın bir algoritmadır; [daha ayrıntılı incelenmeye değer](https://wikipedia.org/wiki/Backpropagation)

## [Ödev](lab/README.md)

Bu laboratuvarda, bu derste oluşturduğunuz çerçeveyi kullanarak MNIST el yazısı rakam sınıflandırmasını çözmeniz isteniyor.

* [Yönergeler](lab/README.md)
* [Not defteri](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->