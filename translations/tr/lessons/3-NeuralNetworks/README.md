# Sinir Ağlarına Giriş

![Karalama şeklinde Sinir Ağlarına Giriş içeriğinin özeti](../../../../translated_images/tr/ai-neuralnetworks.1c687ae40bc86e83.webp)

Giriş bölümünde ele aldığımız gibi, zekâya ulaşmanın yollarından biri bir **bilgisayar modelini** veya bir **yapay beyni**. eğitmektir. 20. yüzyılın ortalarından itibaren araştırmacılar farklı matematiksel modeller denediler; son yıllarda bu yaklaşımın son derece başarılı olduğu kanıtlandı. Beynin bu tür matematiksel modellerine **sinir ağları**.

> denir. Sinir ağlarına bazen *Yapay Sinir Ağları*, da denir; bununla gerçek nöron ağlarından değil, modellerden söz ettiğimizi belirtiriz.

## Makine Öğrenmesi

Sinir Ağları, daha geniş bir disiplinin parçasıdır ve bu disiplinin adı **Makine Öğrenmesidir**, . Bu disiplinin amacı, sorunları çözebilen bilgisayar modellerini eğitmek için verileri kullanmaktır. Makine Öğrenmesi, Yapay Zekânın büyük bir bölümünü oluşturur; ancak bu müfredatta klasik Makine Öğrenmesini ele almıyoruz.

> Daha fazla bilgi edinmek için ayrı **[Yeni Başlayanlar için Makine Öğrenmesi](http://github.com/microsoft/ml-for-beginners)** müfredatımızı inceleyerek klasik Makine Öğrenmesi hakkında bilgi edinebilirsiniz.

Makine Öğrenmesinde, bazı örneklerden oluşan bir veri kümesine sahip olduğumuzu varsayarız: **X**, ve bunlara karşılık gelen çıktı değerleri **Y**. . Örnekler genellikle şunlardan oluşan N boyutlu vektörlerdir: **özellikler**, ve çıktılara **etiketler**.

En yaygın iki makine öğrenmesi problemini ele alacağız:

* **Sınıflandırma**, ; burada bir girdi nesnesini iki veya daha fazla sınıftan birine sınıflandırmamız gerekir.
* **Regresyon**, ; burada her bir girdi örneği için sayısal bir değer tahmin etmemiz gerekir.

> Girdileri ve çıktıları tensörler olarak gösterdiğimizde, girdi veri kümesi M&times;N boyutlarında bir matristir; burada M örnek sayısı, N ise özellik sayısıdır. Çıktı etiketleri Y, M boyutunda bir vektördür.

Bu müfredatta yalnızca sinir ağı modellerine odaklanacağız.

## Bir Nöron Modeli

Biyolojiden, beynimizin sinir hücrelerinden oluştuğunu biliyoruz; bu hücrelere (nöron)denir ve her birinin birden fazla (dendriti) “girdisi” ve tek bir (aksonu)“çıktısı” vardır. Hem dendritler hem de aksonlar elektrik sinyallerini iletebilir ve aralarındaki sinaps olarak bilinen bağlantıların iletkenliği, nörotransmiterler tarafından düzenlenerek farklılık gösterebilir.

![Nöron modeli](../../../../translated_images/tr/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Nöron modeli](../../../../translated_images/tr/artneuron.1a5daa88d20ebe6f.webp)
----|----
Gerçek nöron *([Görsel](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) Wikipedia'dan)* | Yapay nöron *(Yazarın görseli)*

Dolayısıyla, bir nöronun en basit matematiksel modeli birkaç girdi X<sub>1</sub>, ..., X<sub>N</sub> ve bir çıktı Y ile bir dizi ağırlık W<sub>1</sub>, ..., W<sub>N</sub>içerir. Çıktı şu şekilde hesaplanır:

<img src="../../../../translated_images/tr/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

Burada f, doğrusal olmayan bir **aktivasyon fonksiyonudur**.

> Nöronun ilk modelleri, klasik makalede açıklanmıştır: [Sinirsel etkinliğin özündeki fikirlerin mantıksal bir hesabı](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) (A logical calculus of the ideas immanent in nervous activity), Warren McCullock ve Walter Pitts tarafından 1943'te yazılmıştır. Donald Hebb, “[Davranışın Organizasyonu: Nöropsikolojik Bir Kuram](https://books.google.com/books?id=VNetYrB8EBoC)” adlı kitabında bu ağların nasıl eğitilebileceğini önermiştir.

## Bu Bölümde

Bu bölümde şunları öğreneceğiz:
* [Perceptron](03-Perceptron/README.md), iki sınıflı sınıflandırma için en eski sinir ağı modellerinden biri
* [Çok katmanlı ağlar](04-OwnFramework/README.md) ve eşlik eden bir not defteriyle [kendi çerçevemizi nasıl oluşturacağımızı](04-OwnFramework/OwnFramework.ipynb)
* [Sinir Ağı Çerçeveleri](05-Frameworks/README.md)ve şu not defterleriyle: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ve [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Aşırı öğrenme](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->