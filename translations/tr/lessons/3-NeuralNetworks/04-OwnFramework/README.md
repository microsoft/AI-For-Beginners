# Sinir Ağlarına Giriş. Çok Katmanlı Algılayıcı

Önceki bölümde, en basit sinir ağı modeli olan tek katmanlı algılayıcıyı, doğrusal ve iki sınıflı bir sınıflandırma modelini öğrendiniz.

Bu bölümde, bu modeli daha esnek bir çerçeveye genişleterek şunları yapabileceğiz:

* gerçekleştirmek **çok sınıflı sınıflandırma** iki sınıflı sınıflandırmaya ek olarak
* çözmek **regresyon problemlerini** sınıflandırmaya ek olarak
* doğrusal olarak ayrılmayan sınıfları ayırmak

Ayrıca farklı sinir ağı mimarileri oluşturmamızı sağlayacak kendi modüler çerçevemizi Python'da geliştireceğiz.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Makine Öğrenmesinin Biçimsel Tanımı

Makine Öğrenmesi problemini biçimsel olarak tanımlayarak başlayalım. Bir eğitim veri kümesine sahip olduğumuzu varsayalım: **X** etiketleriyle birlikte **Y**, ve bir model oluşturmamız gerekiyor *f* en doğru tahminleri yapacak. Tahminlerin kalitesi şu ölçütle değerlendirilir: **Kayıp fonksiyonu** &lagran;. Sıklıkla aşağıdaki kayıp fonksiyonları kullanılır:

* Bir sayı tahmin etmemiz gereken regresyon probleminde şunu kullanabiliriz: **mutlak hata** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|veya **karesel hata** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Sınıflandırma için şunu kullanırız: **0-1 kaybı** (özünde şununla aynı olan **doğruluk** modelin)veya **lojistik kayıp**.

Tek katmanlı algılayıcıda, fonksiyon *f* doğrusal bir fonksiyon olarak tanımlanmıştı *f(x)=wx+b* (burada *w* ağırlık matrisi, *x* girdi özelliklerinin vektörü ve *b* yanlılık vektörüdür). Farklı sinir ağı mimarilerinde bu fonksiyon daha karmaşık bir biçim alabilir.

> Sınıflandırma durumunda, ağ çıktısı olarak karşılık gelen sınıfların olasılıklarını elde etmek genellikle istenir. Keyfi sayıları olasılıklara dönüştürmek için (örneğin çıktıyı normalize etmek amacıyla)sıklıkla şu fonksiyonu kullanırız: **softmax** fonksiyonu &sigma;ve *f* şu hâle gelir: *f(x)=&sigma;(wx+b)*

Yukarıdaki *f* tanımında, *w* ve *b* şöyle adlandırılır: **parametreler** &theta;=⟨*w,b*⟩. Veri kümesi verildiğinde ⟨**X**,**Y**⟩, parametrelerin bir fonksiyonu olarak tüm veri kümesindeki toplam hatayı hesaplayabiliriz &theta;.

> ✅ **Sinir ağı eğitimindeki amaç, parametreleri değiştirerek hatayı en aza indirmektir &theta;**

## Gradyan İnişiyle Optimizasyon

Fonksiyon optimizasyonu için iyi bilinen bir yöntem vardır; buna **gradyan inişi**. denir. Temel fikir, bir türev hesaplayabilmemizdir (çok boyutlu durumda buna **gradyan**) denir; bu, kayıp fonksiyonunun parametrelere göre türevidir. Parametreleri, hata azalacak şekilde değiştiririz. Bu işlem biçimsel olarak şöyle ifade edilebilir:

* Parametreleri rastgele değerlerle başlatın: w<sup>(0)</sup>, b<sup>(0)</sup>
* Aşağıdaki adımı birçok kez tekrarlayın:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Eğitim sırasında optimizasyon adımlarının tüm veri kümesi dikkate alınarak hesaplanması gerekir (kayıbın tüm eğitim örneklerinin toplamı olarak hesaplandığını unutmayın). Ancak gerçek hayatta, veri kümesinin adı verilen küçük bölümlerini kullanırız: **mini gruplar**, ve gradyanları bir veri alt kümesine dayanarak hesaplarız. Alt küme her seferinde rastgele seçildiği için bu yönteme **stokastik gradyan inişi** ((SGD)).

## Çok Katmanlı Algılayıcılar ve Geri Yayılım

Yukarıda gördüğümüz gibi, tek katmanlı bir ağ doğrusal olarak ayrılabilen sınıfları sınıflandırabilir. Daha zengin bir model oluşturmak için ağın birkaç katmanını birleştirebiliriz. Matematiksel olarak bu, fonksiyonun *f* daha karmaşık bir biçime sahip olacağı ve birkaç adımda hesaplanacağı anlamına gelir:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Burada, &alpha; bir **doğrusal olmayan aktivasyon fonksiyonudur**, &sigma; bir softmax fonksiyonudur ve parametreler &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradyan inişi algoritması aynı kalır, ancak gradyanları hesaplamak daha zorlaşır. Zincir türev kuralı sayesinde türevleri şöyle hesaplayabiliriz:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Zincir türev kuralı, kayıp fonksiyonunun parametrelere göre türevlerini hesaplamak için kullanılır.

Bu ifadelerin en solundaki kısmın aynı olduğuna dikkat edin; dolayısıyla türevleri, kayıp fonksiyonundan başlayıp hesaplama grafiğinde "geriye doğru" ilerleyerek etkili bir şekilde hesaplayabiliriz. Bu nedenle çok katmanlı bir algılayıcıyı eğitme yöntemine **geri yayılım**, ya da 'backprop' denir.

<img alt="compute graph" src="../../../../../translated_images/tr/ComputeGraphGrad.4626252c0de03507.webp"/>

> Görselin sahibi: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Backprop konusunu not defteri örneğimizde çok daha ayrıntılı ele alacağız.  

## Sonuç

Bu derste kendi sinir ağı kütüphanemizi oluşturduk ve bunu basit bir iki boyutlu sınıflandırma görevinde kullandık.

## 🚀 Görev

Birlikte verilen not defterinde, çok katmanlı algılayıcılar oluşturup eğitmek için kendi çerçevenizi uygulayacaksınız. Modern sinir ağlarının nasıl çalıştığını ayrıntılı olarak görebileceksiniz.

Şuraya geçin: [OwnFramework](OwnFramework.ipynb) not defteri ve içindeki adımları izleyin.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Gözden Geçirme ve Bireysel Çalışma

Geri yayılım, yapay zekâ ve makine öğrenmesinde kullanılan yaygın bir algoritmadır; üzerinde çalışmaya değer [daha ayrıntılı](https://wikipedia.org/wiki/Backpropagation)

## [Ödev](lab/README.md)

Bu laboratuvarda, el yazısı rakamların MNIST sınıflandırmasını çözmek için bu derste oluşturduğunuz çerçeveyi kullanmanız isteniyor.

* [Yönergeler](lab/README.md)
* [Not defteri](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->