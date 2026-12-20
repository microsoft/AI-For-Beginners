# Metni Tensörler Olarak Temsil Etme

## [Ders öncesi testi](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Metin Sınıflandırma

Bu bölümün ilk kısmı boyunca **metin sınıflandırma** görevine odaklanacağız. Aşağıdaki gibi haber makaleleri içeren [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Veri Kümesi'ni kullanacağız:

* Kategori: Bilim/Teknoloji
* Başlık: Ky. Şirketi Peptitleri İncelemek İçin Hibe Kazandı (AP)
* Metin: AP - Louisville Üniversitesi'nde bir kimya araştırmacısı tarafından kurulan bir şirket, geliştirmek için hibe kazandı...

Amacımız, haber öğesini metne dayanarak kategorilerden birine sınıflandırmak olacak.

## Metni temsil etme

Doğal Dil İşleme (NLP) görevlerini sinir ağlarıyla çözmek istiyorsak, metni tensörler olarak temsil etmenin bir yoluna ihtiyacımız var. Bilgisayarlar, ASCII veya UTF-8 gibi kodlamaları kullanarak ekrandaki yazı tiplerine karşılık gelen sayılarla metinsel karakterleri zaten temsil eder.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/tr/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Görsel kaynağı](https://www.seobility.net/en/wiki/ASCII)

İnsanlar olarak, her harfin neyi **temsil ettiğini**, ve tüm karakterlerin bir araya gelerek cümle sözcüklerini nasıl oluşturduğunu anlarız. Ancak bilgisayarların kendi başlarına böyle bir anlayışı yoktur ve sinir ağının anlamı eğitim sırasında öğrenmesi gerekir.

Bu nedenle, metni temsil ederken farklı yaklaşımlar kullanabiliriz:

* **Karakter düzeyinde temsil**, metni, her karakteri bir sayı olarak ele alarak temsil ettiğimiz yaklaşım. Metin derlememizde *C* farklı karakter bulunduğunu varsayarsak, *Hello* sözcüğü 5x*C* tensörüyle temsil edilir. Her harf, one-hot kodlamada bir tensör sütununa karşılık gelir.
* **Sözcük düzeyinde temsil**, tüm sözcüklerden oluşan bir **sözlük** oluşturduğumuz ve ardından sözcükleri one-hot kodlamayla temsil ettiğimiz yaklaşım. Her harfin tek başına fazla bir anlamı olmadığından bu yaklaşım bir bakıma daha iyidir; dolayısıyla daha üst düzey anlamsal kavramlar olan sözcükleri kullanarak sinir ağı için görevi basitleştiririz. Ancak sözlük boyutu büyük olduğundan, yüksek boyutlu ve seyrek tensörlerle uğraşmamız gerekir.

Temsilden bağımsız olarak, önce metni bir **belirteç**, dizisine dönüştürmemiz gerekir; her belirteç bir karakter, bir sözcük veya bazen bir sözcüğün bir parçası olabilir. Ardından belirteci, genellikle bir **sözlük**, kullanarak sayıya dönüştürürüz; bu sayı one-hot kodlama kullanılarak bir sinir ağına verilebilir.

## N-Gramlar

Doğal dilde sözcüklerin kesin anlamı ancak bağlam içinde belirlenebilir. Örneğin, *sinir ağı* ve *balıkçılık ağı* ifadelerinin anlamları tamamen farklıdır. Bunu hesaba katmanın yollarından biri, modelimizi sözcük çiftleri üzerine kurmak ve sözcük çiftlerini ayrı sözlük belirteçleri olarak ele almaktır. Bu şekilde, *Balık tutmaya gitmeyi seviyorum* cümlesi aşağıdaki belirteç dizisiyle temsil edilir: *I like*, *like to*, *to go*, *go fishing*. Bu yaklaşımın sorunu, sözlük boyutunun önemli ölçüde büyümesi ve *go fishing* ile *go shopping* gibi birleşimlerin, aynı fiili içermelerine rağmen anlamsal benzerlik taşımayan farklı belirteçlerle temsil edilmesidir.  

Bazı durumlarda, üç sözcüğün birleşimleri olan üçlü gramları da kullanmayı düşünebiliriz. Bu nedenle bu yaklaşım genellikle **n-gramlar**. olarak adlandırılır. Ayrıca, karakter düzeyinde temsille n-gram kullanmak da mantıklıdır; bu durumda n-gramlar kabaca farklı hecelere karşılık gelir.

## Kelime Torbası ve TF/-IDF

Metin sınıflandırma gibi görevleri çözerken, metni son yoğun sınıflandırıcıya girdi olarak vereceğimiz sabit boyutlu tek bir vektörle temsil edebilmemiz gerekir. Bunu yapmanın en basit yollarından biri, tüm sözcük temsillerini, örneğin bunları toplayarak birleştirmektir. Her sözcüğün one-hot kodlamalarını toplarsak, her sözcüğün metinde kaç kez geçtiğini gösteren bir sıklık vektörü elde ederiz. Metnin bu tür temsiline **kelime torbası** (BoW).

<img src="../../../../../translated_images/tr/bow.3811869cff59368d.webp" width="90%"/>

> Görselin sahibi: yazar

BoW, esasen metinde hangi sözcüklerin ve hangi miktarlarda bulunduğunu temsil eder; bu da metnin ne hakkında olduğuna dair gerçekten iyi bir gösterge olabilir. Örneğin, siyasetle ilgili bir haber makalesinde muhtemelen *başkan* ve *ülke*, gibi sözcükler bulunurken, bilimsel bir yayında *çarpıştırıcı*, *keşfedildi*, gibi sözcükler bulunur. Dolayısıyla sözcük sıklıkları çoğu durumda metin içeriğinin iyi bir göstergesi olabilir.

BoW'un sorunu, *ve*, *dir*, gibi bazı yaygın sözcüklerin çoğu metinde bulunması ve en yüksek sıklıklara sahip olarak gerçekten önemli sözcükleri gölgede bırakmasıdır. Sözcüklerin tüm belge koleksiyonunda görülme sıklığını hesaba katarak bu sözcüklerin önemini azaltabiliriz. TF/-IDF yaklaşımının temel fikri budur; bu yaklaşım bu derse ekli not defterlerinde daha ayrıntılı olarak ele alınmıştır.

Ancak bu yaklaşımların hiçbiri metnin **anlambilimini** tam olarak hesaba katamaz. Bunu yapmak için daha güçlü sinir ağı modellerine ihtiyacımız var; bu bölümün ilerleyen kısımlarında bunları ele alacağız.

## ✍️ Alıştırmalar: Metin Temsili

Öğrenmeye aşağıdaki not defterlerinde devam edin:

* [PyTorch ile Metin Temsili](TextRepresentationPyTorch.ipynb)
* [TensorFlow ile Metin Temsili](TextRepresentationTF.ipynb)

## Sonuç

Şimdiye kadar farklı sözcüklere sıklık ağırlığı ekleyebilen teknikleri inceledik. Ancak bu teknikler anlamı veya sıralamayı temsil edemez. Ünlü dilbilimci J. R. Firth'ün 1935'te söylediği gibi: "Bir sözcüğün tam anlamı daima bağlamsaldır ve bağlamdan ayrı bir anlam incelemesi ciddiye alınamaz." Dersin ilerleyen kısımlarında dil modelleme kullanarak metinden bağlamsal bilgilerin nasıl yakalanacağını öğreneceğiz.

## 🚀 Meydan Okuma

Kelime torbası ve farklı veri modellerini kullanarak başka alıştırmalar deneyin. Şu [Kaggle yarışmasından](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Ders sonrası testi](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Gözden Geçirme ve Kendi Kendine Çalışma

Metin gömmeleri ve kelime torbası teknikleriyle becerilerinizi [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Ödev: Not Defterleri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->