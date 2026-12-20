# Derin Öğrenme Eğitim İpuçları

Sinir ağları derinleştikçe, onları eğitme süreci giderek daha zor hale gelir. Başlıca sorunlardan biri sözde [kaybolan gradyanlar](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) veya [patlayan gradyanlardır](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Bu yazı](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) bu sorunlara iyi bir giriş sunuyor.

Derin ağları daha verimli eğitmek için kullanılabilecek birkaç teknik vardır.

## Değerleri makul bir aralıkta tutma

Sayısal hesaplamaları daha kararlı hale getirmek için, sinir ağımızdaki tüm değerlerin genellikle [-1..1] veya [0..1]. Bu çok katı bir gereklilik değildir, ancak kayan nokta hesaplamalarının doğası gereği, farklı büyüklükteki değerler birlikte doğru bir şekilde işlenemez. Örneğin, 10<sup>-10</sup> ve 10<sup>10</sup>toplarsak, muhtemelen 10<sup>10</sup>elde ederiz; çünkü küçük değer büyük değerle aynı mertebeye "dönüştürülür" ve böylece anlamlı basamaklar kaybolur.

Çoğu aktivasyon fonksiyonunun doğrusal olmayan bölgeleri [-1..1]çevresindedir; bu nedenle tüm girdi verilerini [-1..1] veya [0..1] aralığına ölçeklendirmek mantıklıdır.

## Başlangıç Ağırlıklarının Belirlenmesi

İdeal olarak, ağ katmanlarından geçtikten sonra değerlerin aynı aralıkta kalmasını isteriz. Bu nedenle ağırlıkları, değerlerin dağılımını koruyacak şekilde başlatmak önemlidir.

Normal dağılım **N(0,1)** iyi bir fikir değildir; çünkü eğer *n* girdimiz varsa, çıktının standart sapması *&radic;n*, olur ve değerlerin [0..1] aralığının dışına çıkması olasıdır.

Aşağıdaki başlangıç yöntemleri sıklıkla kullanılır:

 * Tekdüze dağılım -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** ortalaması sıfır ve standart sapması 1 olan girdiler için aynı ortalamanın/ve standart sapmanın korunmasını sağlar
 * **N(0,&radic;2/(n_in+n_out))** -- sözde **Xavier başlatması** (`glorot`), ileri ve geri yayılım sırasında sinyallerin aralık içinde kalmasına yardımcı olur

## Yığın Normalizasyonu

Ağırlıklar doğru şekilde başlatılsa bile, eğitim sırasında keyfi olarak çok büyüyebilir veya küçülebilir ve sinyallerin uygun aralığın dışına çıkmasına neden olabilirler. Sinyalleri aşağıdaki **normalizasyon** tekniklerinden birini kullanarak yeniden uygun aralığa getirebiliriz. Bunlardan birkaç tane vardır (Ağırlık Normalizasyonu, Katman Normalizasyonu); en sık kullanılanı ise Yığın Normalizasyonu'dur.

Fikir **yığın normalizasyonu** küçük yığın boyunca tüm değerleri dikkate almak ve normalizasyon işlemini gerçekleştirmektir (yani ortalamayı çıkarıp standart sapmaya bölmektir) bu değerlere dayanarak. Bu işlem, ağırlıklar uygulandıktan sonra ancak aktivasyon fonksiyonundan önce normalizasyon yapan bir ağ katmanı olarak uygulanır. Sonuç olarak daha yüksek nihai doğruluk ve daha hızlı eğitim elde etmemiz olasıdır.

İşte [özgün makale](https://arxiv.org/pdf/1502.03167.pdf) yığın normalizasyonu hakkında, [Wikipedia'daki açıklama](https://en.wikipedia.org/wiki/Batch_normalization)ve [güzel bir tanıtım blog yazısı](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ve onun [Rusça olanı](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** eğitim sırasında rastgele seçilen nöronların belirli bir yüzdesini devre dışı bırakan ilginç bir tekniktir. Bu da, tek parametreli bir katman olarak uygulanır: (devre dışı bırakılacak nöronların yüzdesi; genellikle %10-%50)ve eğitim sırasında, girdi vektörünün rastgele elemanlarını sonraki katmana aktarmadan önce sıfırlar.

Bu tuhaf bir fikir gibi görünse de, dropout'un MNIST rakam sınıflandırıcısının eğitimine etkisini [`Dropout.ipynb`](Dropout.ipynb) not defterinde görebilirsiniz. Eğitimi hızlandırır ve daha az eğitim döneminde daha yüksek doğruluk elde etmemizi sağlar.

Bu etki birkaç şekilde açıklanabilir:

 * Model üzerinde, optimizasyonu yerel minimumdan çıkaran rastgele bir sarsıcı etken olarak düşünülebilir
 * Şu şekilde de düşünülebilir: *örtük model ortalaması*, çünkü dropout sırasında biraz farklı bir modeli eğittiğimizi söyleyebiliriz

> *Bazı kişiler, sarhoş bir kişi bir şey öğrenmeye çalıştığında, beynindeki bazı nöronlar düzgün çalışmadığı için anlamı kavramaya daha iyi uyum sağlamaya çalışacağından, ertesi sabah bunu ayık bir kişiye kıyasla daha iyi hatırlayacağını söyler. Bunun doğru olup olmadığını hiç kendimiz sınamadık*

## Aşırı öğrenmeyi önleme

Derin öğrenmenin çok önemli yönlerinden biri, [aşırı öğrenmeyi](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)önleyebilmektir. Çok güçlü bir sinir ağı modeli kullanmak cazip gelebilir, ancak model parametrelerinin sayısını her zaman eğitim örneklerinin sayısıyla dengede tutmalıyız.

> Daha önce tanıttığımız [aşırı öğrenme](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) kavramını anladığınızdan emin olun!

Aşırı öğrenmeyi önlemenin birkaç yolu vardır:

 * Erken durdurma -- doğrulama kümesindeki hatayı sürekli izleyin ve doğrulama hatası artmaya başladığında eğitimi durdurun.
 * Açık ağırlık azalması / Düzenlileştirme -- ağırlıkların mutlak değerleri yüksek olduğunda kayıp fonksiyonuna ek bir ceza eklenmesi; bu, modelin çok kararsız sonuçlar vermesini önler
 * Model ortalaması -- birkaç modeli eğitip ardından sonuçlarının ortalamasını almak. Bu, varyansı en aza indirmeye yardımcı olur.
 * Dropout (Örtük model ortalaması)

## Eniyileyiciler / Eğitim Algoritmaları

Eğitimin bir diğer önemli yönü, iyi bir eğitim algoritması seçmektir. Klasik **gradyan inişi** makul bir tercih olsa da bazen fazla yavaş olabilir veya başka sorunlara yol açabilir.

Derin öğrenmede **Stokastik Gradyan İnişi** (SGD)kullanırız; bu, eğitim kümesinden rastgele seçilen küçük yığınlara uygulanan gradyan inişidir. Ağırlıklar şu formül kullanılarak ayarlanır:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Momentumlu **SGD'de**, önceki adımlardan gelen gradyanın bir kısmını koruruz. Bu, bir yere eylemsizlikle ilerlerken farklı bir yönden darbe almaya benzer: yörüngemiz hemen değişmez, ilk hareketin bir kısmı sürer. Burada hızı temsil etmesi için başka bir vektör tanımlıyoruz *hız*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Burada parametre &gamma; eylemsizliği ne ölçüde dikkate aldığımızı belirtir: &gamma;=0 klasik SGD'ye karşılık gelir; &gamma;=1 ise saf bir hareket denklemidir.

### Adam, Adagrad vb.

Her katmanda sinyalleri bir W matrisiyle çarptığımızdan<sub>i</sub>, ||W<sub>i</sub>||'ye bağlı olarak gradyan ya küçülüp 0'a yaklaşabilir ya da sınırsızca büyüyebilir. Patlayan/ve Kaybolan Gradyanlar sorununun özü budur.

Bu sorunun çözümlerinden biri, denklemde gradyanın yalnızca yönünü kullanıp mutlak değerini göz ardı etmektir; yani

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), burada ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Bu algoritmaya **Adagrad**. denir. Aynı fikri kullanan diğer algoritmalar: **RMSProp**, **Adam**

> **Adam** pek çok uygulamada çok verimli bir algoritma olarak kabul edilir; bu nedenle hangisini kullanacağınızdan emin değilseniz Adam'ı kullanın.

### Gradyan kırpma

Gradyan kırpma, yukarıdaki fikrin bir uzantısıdır. Şu durumda ||&nabla;&lagran;|| &le; &theta;, ağırlık optimizasyonunda özgün gradyanı kullanırız; şu durumda ise ||&nabla;&lagran;|| > &theta; gradyanı normuna böleriz. Burada &theta; bir parametredir; çoğu durumda &theta;=1 veya &theta;=10.

### Öğrenme oranı azaltma

Eğitim başarısı çoğu zaman öğrenme oranı parametresine &eta;bağlıdır. Daha büyük &eta; değerlerinin daha hızlı eğitim sağladığını varsaymak mantıklıdır; genellikle eğitimin başında istediğimiz şey budur. Daha küçük bir &eta; değeri ise ağı ince ayarlamamızı sağlar. Bu nedenle çoğu durumda eğitim sürecinde &eta; 'yi azaltmak isteriz.

Bu, &eta; 'yi bir sayı ((ör. 0.98)) ile çarparak her eğitim döneminden sonra yapılabilir veya daha karmaşık bir **öğrenme oranı çizelgesi**.

## Farklı Ağ Mimarileri

Probleminiz için doğru ağ mimarisini seçmek zor olabilir. Genellikle, belirli görevimizde işe yaradığı kanıtlanmış bir mimariyi (ya da benzer bir görevde kullanılanı)seçeriz. İşte bilgisayarlı görü için sinir ağı mimarilerine dair [iyi bir genel bakış](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) sunuluyor.

> Sahip olduğumuz eğitim örneklerinin sayısına yetecek kadar güçlü bir mimari seçmek önemlidir. Fazla güçlü bir model seçmek [aşırı öğrenmeye](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

yol açabilir. Bir başka iyi seçenek de gereken karmaşıklığa otomatik olarak uyum sağlayacak bir mimari kullanmaktır. Bir ölçüde, **ResNet** mimarisi ve **Inception** kendilerini ayarlayabilir. [Bilgisayarlı görü mimarileri hakkında daha fazla bilgi](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->