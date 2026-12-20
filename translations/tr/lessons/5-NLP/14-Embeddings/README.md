# Gömme Katmanları

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/27)

BoW veya TF/IDF tabanlı sınıflandırıcıları eğitirken, uzunluğu `vocab_size`, olan yüksek boyutlu kelime torbası vektörleriyle çalışıyorduk ve düşük boyutlu konumsal gösterim vektörlerinden seyrek tek-sıcak gösterime açıkça dönüştürme yapıyorduk. Ancak bu tek-sıcak gösterim bellek açısından verimli değildir. Ayrıca her kelime diğerlerinden bağımsız ele alınır; yani tek-sıcak kodlanmış vektörler kelimeler arasındaki anlamsal benzerliği ifade etmez.

Gömme **katmanı** fikri, kelimeleri bir kelimenin anlamsal anlamını bir şekilde yansıtan daha düşük boyutlu, yoğun vektörlerle temsil etmektir. Anlamlı kelime gömmelerinin nasıl oluşturulacağını ileride ele alacağız; ancak şimdilik gömmeleri, kelime vektörünün boyutunu azaltmanın bir yolu olarak düşünelim.

Dolayısıyla gömme katmanı, girdi olarak bir kelime alıp belirtilen boyutta bir çıktı vektörü üretir `embedding_size`. Bir bakıma bu, bir `Linear` katmanına çok benzer; ancak tek-sıcak kodlanmış bir vektör almak yerine girdi olarak bir kelime numarası alabilir ve böylece büyük tek-sıcak kodlanmış vektörler oluşturmaktan kaçınmamızı sağlar.

Sınıflandırıcı ağımızda ilk katman olarak bir gömme katmanı kullanarak, kelime torbası yaklaşımından **gömme torbası** modeline geçebiliriz. Bu modelde önce metnimizdeki her kelimeyi karşılık gelen gömmeye dönüştürür, ardından tüm bu gömmeler üzerinde şu tür bir toplulaştırma işlevi hesaplarız: `sum`, `average` veya `max`.  

![Beş diziliş kelimesi için bir gömme sınıflandırıcısını gösteren görsel.](../../../../../translated_images/tr/embedding-classifier-example.b77f021a7ee67eee.webp)

> Görselin sahibi yazardır

## ✍️ Alıştırmalar: Gömme Katmanları

Öğrenmeye şu not defterlerinde devam edin:
* [PyTorch ile gömme katmanları](EmbeddingsPyTorch.ipynb)
* [TensorFlow ile gömme katmanları](EmbeddingsTF.ipynb)

## Anlamsal Gömme Katmanları: Word2Vec

Gömme katmanı kelimeleri vektör gösterimlerine eşlemeyi öğrense de bu gösterimin mutlaka belirgin bir anlamsal anlamı yoktu. Benzer kelimelerin veya eş anlamlıların, bir tür vektör uzaklığı açısından birbirine yakın vektörlere karşılık geldiği bir vektör gösterimi öğrenmek güzel olurdu ((ör. Öklid uzaklığı)).

Bunu yapmak için, gömme modelimizi belirli bir şekilde büyük bir metin derlemi üzerinde önceden eğitmemiz gerekir. Anlamsal gömmeleri eğitmenin bir yolu [Word2Vec](https://en.wikipedia.org/wiki/Word2vec)olarak adlandırılır. Kelimelerin dağıtık gösterimini üretmek için kullanılan iki temel mimariye dayanır:

 - **Sürekli kelime torbası** (CBoW) — bu mimaride modeli, çevresindeki bağlamdan bir kelimeyi tahmin edecek şekilde eğitiriz. N-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$verildiğinde, modelin amacı $W_0$ kelimesinden $(W_{-2},W_{-1},W_1,W_2)$.
 - **Atla-gram** CBoW görevini tersine çevirir: mevcut kelimeyi kullanarak çevresindeki bağlamda bulunan kelimeleri tahmin eder.

CBoW daha hızlıdır; atla-gram ise daha yavaştır ama seyrek görülen kelimeleri temsil etmede daha başarılıdır.

![Kelimeleri vektörlere dönüştürmek için CBoW ve Skip-Gram algoritmalarını gösteren görsel.](../../../../../translated_images/tr/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Görsel [bu makaleden](https://arxiv.org/pdf/1301.3781.pdf)

Önceden eğitilmiş Word2Vec gömmeleri (ve GloVe gibi benzer diğer modeller de) sinir ağlarında gömme katmanı yerine kullanılabilir. Ancak kelime dağarcıklarıyla başa çıkmamız gerekir; çünkü Word2Vec'i önceden eğitmek için kullanılan kelime dağarcığı/GloVe için metin derlemimizdeki kelime dağarcığından muhtemelen farklıdır. Bu sorunun nasıl çözülebileceğini görmek için yukarıdaki not defterlerine göz atın.

## Bağlamsal Gömme Katmanları

Word2Vec gibi geleneksel, önceden eğitilmiş gömme gösterimlerinin temel sınırlamalarından biri, kelime anlamlarının bağlama göre ayrıştırılması sorunudur. Önceden eğitilmiş gömmeler kelimelerin bağlam içindeki anlamlarından bazılarını yakalayabilse de bir kelimenin olası tüm anlamları aynı gömmeyle kodlanır. Bu durum, sonraki aşama modellerinde sorunlara yol açabilir; çünkü “play” gibi birçok kelime, kullanıldıkları bağlama bağlı olarak farklı anlamlara gelir.

Örneğin, aşağıdaki iki farklı cümlede “play” kelimesi oldukça farklı anlamlara sahiptir:

- Bir **oyun** izlemek için tiyatroya gittim.
- John arkadaşlarıyla **oynamak** istiyor.

Yukarıdaki önceden eğitilmiş gömmeler, “play” kelimesinin bu iki anlamını da aynı gömmeyle temsil eder. Bu sınırlamanın üstesinden gelmek için gömmeleri şu temele dayalı olarak oluşturmamız gerekir: **dil modeli**, büyük bir metin derlemi üzerinde eğitilmiş olan ve *bilen* kelimelerin farklı bağlamlarda nasıl bir araya getirilebileceğini. Bağlamsal gömmeleri ele almak bu öğreticinin kapsamı dışındadır; ancak dersin ilerleyen bölümlerinde dil modellerini işlerken bu konuya geri döneceğiz.

## Sonuç

Bu derste, kelimelerin anlamsal anlamlarını daha iyi yansıtmak için TensorFlow ve PyTorch'ta gömme katmanlarının nasıl oluşturulacağını ve kullanılacağını öğrendiniz.

## 🚀 Meydan Okuma

Word2Vec, şarkı sözü ve şiir üretmek gibi ilginç uygulamalarda kullanılmıştır. Yazarın Word2Vec ile nasıl şiir ürettiğini anlatan [bu makaleye](https://www.politetype.com/blog/word2vec-color-poems) göz atın. Ayrıca [Dan Shiffmann'ın bu videosunu](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) izleyerek bu tekniğin farklı bir açıklamasını da keşfedin. Ardından bu teknikleri, belki Kaggle'dan edindiğiniz kendi metin derleminize uygulamayı deneyin.

## İsteğe Bağlı Ek: Kendi Bilgisayarınızda Gömme Katmanlarını Karşılaştırın

Modern bir gömme modelini sade bir kelime torbası yaklaşımıyla karşılaştırmak isterseniz, isteğe bağlı şu laboratuvarı deneyin: [Gömme Katmanlarını Yerel Bir Model ile Karşılaştırın](../../X-Extras/X4-Embeddings/README.md) . Bu laboratuvar, kendi bilgisayarınızda Foundry Local ile küçük bir model çalıştırır; hesap veya anahtar gerektirmez ve yalnızca onay vermeniz hâlinde yaklaşık 495 MB indirir. Kurstaki başka hiçbir şey buna bağlı değildir.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Gözden Geçirme ve Bireysel Çalışma

Word2Vec hakkındaki şu makaleyi okuyun: [Vektör Uzayında Kelime Gösterimlerinin Verimli Tahmini](https://arxiv.org/pdf/1301.3781.pdf)

## [Ödev: Not Defterleri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->