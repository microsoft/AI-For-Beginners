# Derin Öğrenme Eğitiminde Püf Noktaları

Sinir ağları derinleştikçe onları eğitme süreci giderek daha zorlu hâle gelir. Başlıca sorunlardan biri sözde [kaybolan gradyanlar](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) veya [patlayan gradyanlar](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Bu yazı](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) bu sorunlara iyi bir giriş sunuyor.

Derin ağların eğitimini daha verimli hâle getirmek için kullanılabilecek birkaç teknik vardır.

## Değerleri makul bir aralıkta tutma

Sayısal hesaplamaları daha kararlı hâle getirmek için, sinir ağımızdaki tüm değerlerin genellikle [-1..1] veya [0..1]aralığında olmasını sağlamamız gerekir. Bu çok katı bir gereklilik değildir, ancak kayan nokta hesaplamalarının doğası gereği farklı büyüklükteki değerler birlikte doğru biçimde işlenemez. Örneğin, 10<sup>-10</sup> ile 10<sup>10</sup>toplarsak, muhtemelen 10<sup>10</sup>elde ederiz; çünkü küçük değer büyük değerle aynı mertebeye “dönüştürülür” ve böylece anlamlı basamakları kaybolur.

Çoğu aktivasyon fonksiyonunun doğrusal olmayan kısımları [-1..1]civarındadır; bu nedenle tüm girdi verilerini [-1..1] veya [0..1] aralığına ölçeklendirmek mantıklıdır.

## Başlangıç Ağırlıklarının Belirlenmesi

İdeal olarak, ağ katmanlarından geçtikten sonra değerlerin aynı aralıkta kalmasını isteriz. Bu nedenle değerlerin dağılımını koruyacak şekilde ağırlıkları başlangıçta belirlemek önemlidir.

Normal dağılım **N(0,1)** iyi bir fikir değildir; çünkü elimizde *n* girdi varsa çıktıların standart sapması *&radic;n*, olur ve değerlerin [0..1] aralığının dışına çıkması muhtemeldir.

Sıklıkla aşağıdaki başlangıç yöntemleri kullanılır:

 * Düzgün dağılım -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** ortalaması sıfır ve standart sapması 1 olan girdiler için aynı ortalamanın korunmasını/garanti eder; standart sapma da aynı kalır
 * **N(0,&radic;2/(n_in+n_out))** -- sözde **Xavier başlatması** (`glorot`), ileri ve geri yayılım sırasında sinyallerin aralık içinde kalmasına yardımcı olur

## Yığın Normalleştirme

Ağırlıklar doğru şekilde başlangıçta belirlenmiş olsa bile eğitim sırasında keyfi derecede büyüyebilir veya küçülebilir ve sinyalleri uygun aralığın dışına çıkarabilir. Sinyalleri aşağıdaki **normalleştirme** tekniklerinden birini kullanarak uygun aralığa döndürebiliriz. Bunlardan birkaç tane vardır (Ağırlık Normalleştirme, Katman Normalleştirme), ancak en sık kullanılanı Yığın Normalleştirmedir.

Bu **yığın normalleştirme** yönteminin fikri, mini yığındaki tüm değerleri hesaba katmak ve bu değerlere (göre normalleştirme yapmaktır; yani ortalamayı çıkarmak ve standart sapmaya bölmek. Bu yöntem, ağırlıklar uygulandıktan sonra ancak aktivasyon fonksiyonundan önce normalleştirme yapan bir ağ katmanı olarak uygulanır. Sonuç olarak daha yüksek bir nihai doğruluk ve daha hızlı bir eğitim elde etmemiz muhtemeldir.) temel alınarak yapılır. Bu yöntem, ağırlıklar uygulandıktan sonra ancak aktivasyon fonksiyonundan önce normalleştirme yapan bir ağ katmanı olarak uygulanır. Sonuç olarak daha yüksek bir nihai doğruluk ve daha hızlı bir eğitim elde etmemiz muhtemeldir.

İşte [özgün makale](https://arxiv.org/pdf/1502.03167.pdf) yığın normalleştirme hakkında, [Vikipedi'deki açıklama](https://en.wikipedia.org/wiki/Batch_normalization)ve [giriş niteliğinde iyi bir blog yazısı](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ve onun [Rusça olanı](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** eğitim sırasında rastgele seçilmiş belirli bir yüzde kadar nöronu devre dışı bırakan ilginç bir tekniktir. Ayrıca tek parametreli bir katman olarak uygulanır: (devre dışı bırakılacak nöronların yüzdesi; genellikle %10-%50); eğitim sırasında giriş vektöründeki rastgele öğeleri sıfırlar ve bir sonraki katmana aktarır.

Bu tuhaf bir fikir gibi görünse de, MNIST rakam sınıflandırıcısının eğitiminde dropout'un etkisini şu [`Dropout.ipynb`](Dropout.ipynb) not defterinde görebilirsiniz. Eğitimi hızlandırır ve daha az eğitim döneminde daha yüksek doğruluk elde etmemizi sağlar.

Bu etki birkaç şekilde açıklanabilir:

 * Modeli yerel minimumdan çıkaran rastgele bir sarsıcı etken olarak görülebilir
 * Şu şekilde de düşünülebilir: *örtük model ortalaması*, çünkü dropout sırasında biraz farklı bir model eğittiğimizi söyleyebiliriz

> *Bazı insanlar, sarhoş bir kişi bir şey öğrenmeye çalıştığında, işlevini tam yerine getiremeyen bazı nöronlara sahip beyin anlamı kavramaya daha iyi uyum sağlamaya çalıştığı için, ertesi sabah bunu ayık bir kişiden daha iyi hatırlayacağını söyler. Bunun doğru olup olmadığını kendimiz hiç denemedik*

## Aşırı öğrenmeyi önleme

Derin öğrenmenin çok önemli yönlerinden biri, [aşırı öğrenmeyi](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)önleyebilmektir. Çok güçlü bir sinir ağı modeli kullanmak cazip gelebilir, ancak model parametrelerinin sayısını her zaman eğitim örneklerinin sayısıyla dengede tutmalıyız.

> Daha önce tanıttığımız [aşırı öğrenme](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) kavramını anladığınızdan emin olun!

Aşırı öğrenmeyi önlemenin birkaç yolu vardır:

 * Erken durdurma -- doğrulama kümesindeki hatayı sürekli izleyin ve doğrulama hatası artmaya başladığında eğitimi durdurun.
 * Açık Ağırlık Azaltma / Düzenlileştirme -- ağırlıkların mutlak değerleri yüksek olduğunda kayıp fonksiyonuna ek bir ceza eklemek; bu, modelin çok kararsız sonuçlar üretmesini önler
 * Model Ortalaması -- birkaç modeli eğitip sonuçlarının ortalamasını almak. Bu, varyansı azaltmaya yardımcı olur.
 * Dropout (Örtük Model Ortalaması)

## Eniyileyiciler / Eğitim Algoritmaları

Eğitimin bir diğer önemli yönü, iyi bir eğitim algoritması seçmektir. Klasik **gradyan inişi** makul bir seçenek olsa da bazen çok yavaş olabilir veya başka sorunlara yol açabilir.

Derin öğrenmede **Stokastik Gradyan İnişi** (SGD)kullanırız. Bu, eğitim kümesinden rastgele seçilen mini yığınlara uygulanan gradyan inişidir. Ağırlıklar şu formül kullanılarak güncellenir:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Momentumlu **SGD'de**, önceki adımlardaki gradyanın bir kısmını koruruz. Bu, bir yere ataletle ilerlerken farklı yönden bir darbe almaya benzer: yörüngemiz hemen değişmez, ilk hareketin bir kısmını sürdürür. Burada hızı temsil etmek için başka bir v vektörü tanımlarız *hız*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Burada parametre &gamma; ataleti ne ölçüde hesaba kattığımızı belirtir: &gamma;=0, klasik SGD'ye karşılık gelir; &gamma;=1 ise saf bir hareket denklemidir.

### Adam, Adagrad vb.

Her katmanda sinyalleri bir W matrisiyle çarptığımızdan<sub>i</sub>, ||W<sub>i</sub>||'ye bağlı olarak gradyan ya azalır ve 0'a yaklaşır ya da sınırsız biçimde büyür. Bu, Patlayan/Kaybolan Gradyanlar sorununun özüdür.

Bu soruna yönelik çözümlerden biri, denklemde gradyanın yalnızca yönünü kullanıp mutlak değerini göz ardı etmektir; yani

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), burada ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Bu algoritmaya **Adagrad**. denir. Aynı fikri kullanan diğer algoritmalar: **RMSProp**, **Adam**

> **Adam** birçok uygulama için oldukça verimli bir algoritma olarak kabul edilir; bu nedenle hangisini kullanacağınızdan emin değilseniz Adam'ı kullanın.

### Gradyan kırpma

Gradyan kırpma, yukarıdaki fikrin bir uzantısıdır. Şu durumda ||&nabla;&lagran;|| &le; &theta;, ağırlık optimizasyonunda özgün gradyanı kullanırız; şu durumda ise ||&nabla;&lagran;|| > &theta; - gradyanı normuna böleriz. Burada &theta; bir parametredir; çoğu durumda &theta;=1 veya &theta;=10.

### Öğrenme oranını azaltma

Eğitimin başarısı çoğu zaman öğrenme oranı parametresine &eta;bağlıdır. Daha büyük &eta; değerlerinin daha hızlı eğitim sağladığını varsaymak mantıklıdır; eğitimin başında genellikle bunu isteriz, daha küçük &eta; değerleri ise ağı ince ayarlamamızı sağlar. Bu nedenle çoğu durumda eğitim sürecinde &eta; 'yi azaltmak isteriz.

Bu, &eta; 'yi bir sayı ((ör. 0.98)) ile çarparak her eğitim döneminden sonra yapılabilir veya daha karmaşık bir **öğrenme oranı çizelgesi**.

## Farklı Ağ Mimarileri

Probleminiz için doğru ağ mimarisini seçmek zor olabilir. Genellikle, belirli görevimizde veya (benzer bir görevde)başarılı olduğu kanıtlanmış bir mimari seçeriz. İşte [iyi bir genel bakış](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) bilgisayarlı görü için sinir ağı mimarileri hakkında.

> Sahip olduğumuz eğitim örneklerinin sayısına yetecek kadar güçlü bir mimari seçmek önemlidir. Gereğinden güçlü bir model seçmek [aşırı öğrenmeye](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

yol açabilir. Bir başka iyi seçenek, gereken karmaşıklığa otomatik olarak uyum sağlayan bir mimari kullanmaktır. Bir ölçüde, **ResNet** mimarisi ve **Inception** kendilerini ayarlar. [Bilgisayarlı görü mimarileri hakkında daha fazla bilgi](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->