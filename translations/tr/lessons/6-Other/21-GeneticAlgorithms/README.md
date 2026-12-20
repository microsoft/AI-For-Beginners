# Genetik Algoritmalar

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetik Algoritmalar** (GA) bir ... yaklaşımına dayanır **evrimsel yaklaşım** Yapay zekâya yönelik; bu yaklaşımda aday çözümlerden oluşan bir popülasyon, iyi bir çözüm aramak için evrilir. Genetik algoritmalar optimal bir sonucu garanti etmez. Bu yöntem 1975'te şu kişi tarafından önerilmiştir: [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetik Algoritmalar şu fikirlere dayanır:

* Problemin geçerli çözümleri şu şekilde temsil edilebilir: **genler**
* **Çaprazlama** yeni ve geçerli bir çözüm elde etmek için iki çözümü birleştirmemizi sağlar
* **Seçim** bazı **uygunluk işlevi**
* **Mutasyonlar** optimizasyonu istikrarsızlaştırmak ve yerel minimumdan çıkmamızı sağlamak için uygulanır

Bir Genetik Algoritma uygulamak istiyorsanız şunlara ihtiyacınız var:

 * Problem çözümlerimizi şu yöntemi kullanarak kodlamanın bir yolunu bulmak: **genler** g&in;&Gamma;
 * Genler kümesinde &Gamma; şunu tanımlamamız gerekir: **uygunluk işlevi** fit: &Gamma;&rightarrow;**R**. Daha küçük işlev değerleri daha iyi çözümlere karşılık gelir.
 * Şunu tanımlamak için: **çaprazlama** iki geni birleştirerek yeni ve geçerli bir çözüm elde etme mekanizması çaprazlama: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Şunu tanımlamak için: **mutasyon** mekanizması mutate: &Gamma;&rightarrow;&Gamma;.

Çoğu durumda çaprazlama ve mutasyon, genleri sayısal diziler veya bit vektörleri olarak işleyen oldukça basit algoritmalardır.

Genetik algoritmanın belirli uygulaması duruma göre değişebilir, ancak genel yapı şöyledir:

1. Başlangıç popülasyonu G'yi seç&subset;&Gamma;
2. Bu adımda gerçekleştirilecek işlemlerden birini rastgele seç: çaprazlama veya mutasyon
3. **Çaprazlama**:
  * Rastgele iki gen g<sub>1</sub>, g<sub>2</sub> &in; G
  * Çaprazlama işlemini hesapla g=çaprazlama(g<sub>1</sub>,g<sub>2</sub>)
  * Eğer fit(g)<fit(g<sub>1</sub>) veya fit(g)<fit(g<sub>2</sub>) - popülasyondaki karşılık gelen geni g ile değiştir.
4. **Mutasyon** - rastgele bir g geni seç&in;G ve onu mutate ile değiştir(g)
5. Yeterince küçük bir fit değeri elde edene veya adım sınırına ulaşana kadar 2. adımdan itibaren tekrarlayın.

## Tipik Görevler

Genetik Algoritmalarla genellikle çözülen görevler şunlardır:

1. Çizelge optimizasyonu
1. En uygun paketleme
1. En uygun kesim
1. Kapsamlı aramayı hızlandırma

## ✍️ Alıştırmalar: Genetik Algoritmalar

Öğrenmeye şu not defterlerinde devam edin:

Şuraya gidin: [bu not defteri](Genetic.ipynb) Genetik Algoritmaların kullanımına ilişkin iki örnek görmek için:

1. Hazinenin adil paylaşımı
1. 8 Vezir Problemi

## Sonuç

Genetik Algoritmalar, lojistik ve arama problemleri de dahil olmak üzere birçok problemi çözmek için kullanılır. Bu alan, Psikoloji ve Bilgisayar Bilimi konularını bir araya getiren araştırmalardan esinlenmiştir. 

## 🚀 Meydan Okuma

"Genetik algoritmaları uygulamak kolaydır, ancak davranışlarını anlamak zordur." [kaynak](https://wikipedia.org/wiki/Genetic_algorithm) Sudoku bulmacası çözmek gibi bir genetik algoritma uygulaması bulmak için araştırma yapın ve nasıl çalıştığını bir taslak veya akış şemasıyla açıklayın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Gözden Geçirme ve Bireysel Çalışma

Şunu izleyin: [bu harika video](https://www.youtube.com/watch?v=qv6UVOQ0F44) genetik algoritmalarla eğitilmiş sinir ağlarını kullanarak bilgisayarın Super Mario oynamayı nasıl öğrenebileceğini anlatan. Bilgisayarın bunun gibi oyunları oynamayı öğrenmesi hakkında daha fazlasını öğreneceğiz [sonraki bölümde](../22-DeepRL/README.md).

## [Ödev: Diofant Denklemi](Diophantine.ipynb)

Amacınız sözde şu denklemi çözmek: **Diofant denklemi** - tam sayı kökleri olan bir denklem. Örneğin, a+2b+3c+4d=30 denklemini ele alın. Bu denklemi sağlayan tam sayı köklerini bulmanız gerekiyor.

*Bu ödev şundan esinlenmiştir: [bu gönderi](https://habr.com/post/128704/).*

İpuçları:

1. Köklerin şu aralıkta olduğunu varsayabilirsiniz: [0;30]
1. Gen olarak kök değerlerinin listesini kullanmayı düşünebilirsiniz

Şunu kullanın: [Diophantine.ipynb](Diophantine.ipynb) başlangıç noktası olarak.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->