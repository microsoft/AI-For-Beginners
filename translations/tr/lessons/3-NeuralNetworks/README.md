# Sinir Ağlarına Giriş

![Karalama biçiminde sinir ağlarına giriş içeriğinin özeti](../../../../translated_images/tr/ai-neuralnetworks.1c687ae40bc86e83.webp)

Giriş bölümünde ele aldığımız gibi, zekâya ulaşmanın yollarından biri bir **bilgisayar modelini** veya bir **yapay beyni**. eğitmektir. 20. yüzyılın ortalarından itibaren araştırmacılar farklı matematiksel modeller denediler; son yıllarda bu yaklaşımın son derece başarılı olduğu kanıtlandı. Beynin bu tür matematiksel modellerine **sinir ağları**.

> denir. Sinir ağlarına bazen *Yapay Sinir Ağları*, da denir; böylece gerçek nöron ağlarından değil, modellerden söz ettiğimiz belirtilir.

## Makine Öğrenmesi

Sinir Ağları, daha geniş bir disiplin olan **Makine Öğrenmesinin**, bir parçasıdır. Makine Öğrenmesinin amacı, problemleri çözebilen bilgisayar modellerini eğitmek için verileri kullanmaktır. Makine Öğrenmesi, Yapay Zekânın büyük bir bölümünü oluşturur; ancak bu müfredatta klasik makine öğrenmesini ele almıyoruz.

> Klasik Makine Öğrenmesi hakkında daha fazla bilgi edinmek için ayrı **[Yeni Başlayanlar İçin Makine Öğrenmesi](http://github.com/microsoft/ml-for-beginners)** müfredatımızı ziyaret edin.

Makine Öğrenmesinde, bazı örneklerden oluşan bir veri kümesine sahip olduğumuzu varsayarız: **X**, ve bunlara karşılık gelen çıktı değerleri **Y**. Örnekler genellikle şu bileşenlerden oluşan N boyutlu vektörlerdir: **özellikler**, ve çıktılara **etiketler**.

Makine öğrenmesindeki en yaygın iki problemi ele alacağız:

* **Sınıflandırma**, bir giriş nesnesini iki veya daha fazla sınıftan birine sınıflandırmamız gereken problem.
* **Regresyon**, giriş örneklerinin her biri için sayısal bir değer tahmin etmemiz gereken problem.

> Girişleri ve çıktıları tensörler olarak gösterdiğimizde, giriş veri kümesi M boyutunda bir matristir&times;N; burada M örnek sayısı, N ise özellik sayısıdır. Çıktı etiketleri Y, M boyutunda bir vektördür.

Bu müfredatta yalnızca sinir ağı modellerine odaklanacağız.

## Bir Nöron Modeli

Biyolojiden, beynimizin sinir hücrelerinden oluştuğunu biliyoruz: (nöronlardan), her birinin birden fazla “girişi” (dendriti) ve tek bir “çıkışı” (aksonu)vardır. Hem dendritler hem de aksonlar elektrik sinyallerini iletebilir; aralarındaki sinaps olarak bilinen bağlantılar, nörotransmiterler tarafından düzenlenen farklı iletkenlik dereceleri gösterebilir.

![Nöron Modeli](../../../../translated_images/tr/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Nöron Modeli](../../../../translated_images/tr/artneuron.1a5daa88d20ebe6f.webp)
----|----
Gerçek Nöron *([Görsel](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) Wikipedia'dan)* | Yapay Nöron *(Yazarın görseli)*

Dolayısıyla bir nöronun en basit matematiksel modeli, birkaç X girdisi<sub>1</sub>, ..., X<sub>N</sub> ve bir Y çıktısı ile bir dizi W ağırlığı içerir<sub>1</sub>, ..., W<sub>N</sub>. Çıktı şu şekilde hesaplanır:

<img src="../../../../translated_images/tr/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

Burada f, doğrusal olmayan bir **aktivasyon fonksiyonudur**.

> İlk nöron modelleri, klasik makalede açıklanmıştır: [Sinirsel etkinlikte içkin fikirlerin mantıksal hesabı](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warren McCullock ve Walter Pitts tarafından 1943'te yazılmıştır. Donald Hebb, “[Davranışın Organizasyonu: Nöropsikolojik Bir Kuram](https://books.google.com/books?id=VNetYrB8EBoC)” adlı kitabında bu ağların nasıl eğitilebileceğini önermiştir.

## Bu Bölümde

Bu bölümde şunları öğreneceğiz:
* [Perceptron](03-Perceptron/README.md), iki sınıflı sınıflandırma için en eski sinir ağı modellerinden biri
* [Çok katmanlı ağlar](04-OwnFramework/README.md) eşlik eden bir not defteriyle [kendi çatımızı nasıl oluşturacağımız](04-OwnFramework/OwnFramework.ipynb)
* [Sinir Ağı Çatıları](05-Frameworks/README.md), şu not defterleriyle: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ve [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Aşırı öğrenme](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->