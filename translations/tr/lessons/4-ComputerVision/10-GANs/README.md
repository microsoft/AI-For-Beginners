# Üretken Çekişmeli Ağlar

Önceki bölümde, **üretken modelleri**: öğrendik: eğitim veri kümesindekilere benzer yeni görüntüler üretebilen modeller. VAE, üretken modele iyi bir örnekti.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Ancak VAE ile makul çözünürlükte bir resim gibi gerçekten anlamlı bir şey üretmeye çalışırsak, eğitimin iyi yakınsamadığını görürüz. Bu kullanım senaryosu için üretken modellere özel olarak yönelik başka bir mimariyi öğrenmeliyiz: **Üretken Çekişmeli Ağlar**, ya da GAN'lar.

GAN'ın temel fikri, birbirlerine karşı eğitilecek iki sinir ağı kullanmaktır:

<img src="../../../../../translated_images/tr/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Biraz terminoloji:
> * **Üretici** rastgele bir vektör alan ve bunun sonucunda görüntüyü üreten bir ağdır
> * **Ayırt edici** bir görüntü alan ve bunun gerçek bir görüntü olup olmadığını söylemesi gereken bir ağdır (eğitim veri kümesinden)veya bir üretici tarafından üretilip üretilmediğini belirler. Esasen bir görüntü sınıflandırıcısıdır.

### Ayırt edici

Ayırt edici mimarisi, sıradan bir görüntü sınıflandırma ağından farklı değildir. En basit durumda tamamen bağlı bir sınıflandırıcı olabilir, ancak büyük olasılıkla bir [evrişimli ağ](../07-ConvNets/README.md).

> ✅ Evrişimli ağlara dayalı bir GAN'a [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN ayırt edicisi şu katmanlardan oluşur: birkaç evrişim+havuzlama katmanı (uzamsal boyutları giderek küçülen) ve "özellik vektörünü" elde etmek için bir veya daha fazla tamamen bağlı katman ile son bir ikili sınıflandırıcı.

> ✅ Bu bağlamda "havuzlama", görüntünün boyutunu küçülten bir tekniktir. "Havuzlama katmanları, bir katmandaki nöron kümelerinin çıktılarını sonraki katmanda tek bir nöronda birleştirerek verinin boyutlarını azaltır." - [kaynak](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Üretici

Üretici biraz daha karmaşıktır. Onu tersine çevrilmiş bir ayırt edici olarak düşünebilirsiniz. Gizil bir vektörle başlayarak (özellik vektörü yerine)bunu gerekli boyut ve biçime dönüştüren tamamen bağlı bir katmana sahiptir/; ardından ters evrişimler+ölçek büyütme gelir. Bu, *kod çözücü* bölümüne benzer [otomatik kodlayıcının](../09-Autoencoders/README.md).

> ✅ Evrişim katmanı, görüntü boyunca ilerleyen doğrusal bir filtre olarak uygulandığından, ters evrişim özünde evrişime benzer ve aynı katman mantığı kullanılarak uygulanabilir.

<img src="../../../../../translated_images/tr/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

### GAN'ı eğitme

GAN'lara **çekişmeli** denir; çünkü üretici ile ayırt edici arasında sürekli bir rekabet vardır. Bu rekabet sırasında hem üretici hem de ayırt edici gelişir ve böylece ağ giderek daha iyi görüntüler üretmeyi öğrenir.

Eğitim iki aşamada gerçekleşir:

* **Ayırt ediciyi eğitme**. Bu görev oldukça basittir: üreticiyle bir görüntü grubu üretir, bunları sahte görüntüyü belirten 0 olarak etiketler ve giriş veri kümesinden bir görüntü grubu alırız (gerçek görüntüyü belirten 1 etiketiyle). Bir *ayırt edici kaybı*, elde eder ve geri yayılım uygularız.
* **Üreticiyi eğitme**. Bu biraz daha karmaşıktır, çünkü üretici için beklenen çıktıyı doğrudan bilmiyoruz. Bir üreticinin ardından ayırt ediciden oluşan GAN ağının tamamını alır, bazı rastgele vektörlerle besler ve sonucun 1 olmasını bekleriz (gerçek görüntülere karşılık gelen). Ardından ayırt edicinin parametrelerini dondururuz (bu adımda eğitilmesini istemiyoruz)ve geri yayılım uygularız.

Bu süreçte ne üreticinin ne de ayırt edicinin kayıpları belirgin biçimde azalır. İdeal durumda, her iki ağın da performansını geliştirmesine karşılık gelecek şekilde salınım göstermeleri gerekir.

## ✍️ Alıştırmalar: GAN'lar

* [TensorFlow'da GAN not defteri/Keras](GANTF.ipynb)
* [PyTorch'ta GAN not defteri](GANPyTorch.ipynb)

### GAN eğitimindeki sorunlar

GAN'ların eğitilmesinin özellikle zor olduğu bilinir. İşte bazı sorunlar:

* **Mod çökmesi**. Üretici, eğitim verilerinin çeşitliliğini yakalamak yerine ayırt ediciyi kandırabilen dar bir görüntü çeşidi üretir.
* **Hiperparametrelere duyarlılık**. Çoğu zaman GAN'ın hiç yakınsamadığını, ardından öğrenme oranını aniden düşürünce yakınsadığını görebilirsiniz.
* Bir **denge** üretici ile ayırt edici arasında kurmak. Birçok durumda ayırt edici kaybı oldukça hızlı biçimde sıfıra düşebilir ve bu da üreticinin daha fazla eğitilememesine yol açar. Bunu aşmak için üretici ve ayırt edici için farklı öğrenme oranları belirlemeyi veya kayıp zaten çok düşükse ayırt edici eğitimini atlamayı deneyebiliriz.
* Yüksek **çözünürlük için**. Otomatik kodlayıcılardakiyle aynı sorunu yansıtan bu sorun, evrişimli ağın çok fazla katmanının yeniden oluşturulmasının bozulmalara yol açması nedeniyle ortaya çıkar. Bu sorun genellikle sözde **aşamalı büyütme**, yöntemiyle çözülür: önce birkaç katman düşük çözünürlüklü görüntüler üzerinde eğitilir, ardından katmanların "kilidi açılır" veya yeni katmanlar eklenir. Başka bir çözüm de katmanlar arasına ek bağlantılar ekleyip aynı anda birkaç çözünürlükte eğitim yapmaktır; ayrıntılar için şu makaleye bakın: [Çok Ölçekli Gradyan GAN'ları makalesi](https://arxiv.org/abs/1903.06048) ayrıntılar için.

## Stil aktarımı

GAN'lar sanatsal görüntüler üretmek için harika bir yoldur. Bir başka ilginç teknik de **stil aktarımıdır;**, burada bir **içerik görüntüsü**, alınır ve **stil görüntüsündeki**. 

filtreler uygulanarak farklı bir tarzda yeniden çizilir. İşleyişi şöyledir:
* Rastgele gürültü içeren bir görüntüyle başlarız (veya bir içerik görüntüsüyle; ancak konuyu anlamak için rastgele gürültüden başlamak daha kolaydır)
* Amacımız, hem içerik görüntüsüne hem de stil görüntüsüne yakın bir görüntü oluşturmaktır. Bu, iki kayıp işleviyle belirlenir:
   - **İçerik kaybı** geçerli görüntüden ve içerik görüntüsünden bazı katmanlarda CNN tarafından çıkarılan özelliklere göre hesaplanır
   - **Stil kaybı** geçerli görüntü ile stil görüntüsü arasında Gram matrisleri kullanılarak akıllıca hesaplanır (daha fazla ayrıntı için [örnek not defterine bakın](StyleTransfer.ipynb))
* Görüntüyü daha pürüzsüz hâle getirmek ve gürültüyü gidermek için ayrıca **Değişim kaybını**, komşu pikseller arasındaki ortalama uzaklığı hesaplayan
* tanıtırız. Ana optimizasyon döngüsü, gradyan inişini kullanarak geçerli görüntüyü ayarlar (veya başka bir optimizasyon algoritmasını) ve üç kaybın ağırlıklı toplamı olan toplam kaybı en aza indirir. 

## ✍️ Örnek: [Stil aktarımı](StyleTransfer.ipynb)

## Modern bir yaklaşım: barındırılan görüntü modelleri

Günümüzde birçok görüntü oluşturucu ve düzenleyici, GAN'lar yerine difüzyon modelleriyle oluşturuluyor. Difüzyon modeli rastgele gürültüden başlar ve metin isteminin yönlendirmesiyle bunu adım adım giderir. Bu tür barındırılan bir modeli denemek isterseniz, isteğe bağlı [MAI görüntü modelleri laboratuvarı](../X1-MAIVision/README.md) görüntü oluşturma ve düzenleme yöntemini gösterir. Azure hesabı gerektirir, görüntü başına ücretlidir ve 2026-12-11 tarihinde bir model üzerinde canlı olarak test edilmiştir. Bu dersin yerini almaz: burada bir üretici ile ayırt edicinin birbirlerine karşı nasıl eğitildiğini öğrenirsiniz.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Sonuç

Bu derste GAN'lar ve bunların nasıl eğitileceğini öğrendiniz. Ayrıca bu tür sinir ağlarının karşılaşabileceği özel zorlukları ve bunların üstesinden gelmek için bazı stratejileri de öğrendiniz.

## 🚀 Görev

Şunu uygulayın: [Stil Aktarımı not defterini](StyleTransfer.ipynb) kendi görüntülerinizi kullanarak.

## Gözden Geçirme ve Bireysel Çalışma

Başvuru için bu kaynaklarda GAN'lar hakkında daha fazla bilgi edinin:

* Marco Pasini, [Bir Yıl Boyunca GAN Eğitirken Öğrendiğim 10 Ders](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), bir *fiilî* göz önünde bulundurulması gereken GAN mimarisi
* [Azure ML'de GAN'larla Üretken Sanat Oluşturma](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Ödev

Bu dersle ilişkili iki not defterinden birini yeniden inceleyin ve GAN'ı kendi görüntüleriniz üzerinde yeniden eğitin. Neler oluşturabilirsiniz?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->