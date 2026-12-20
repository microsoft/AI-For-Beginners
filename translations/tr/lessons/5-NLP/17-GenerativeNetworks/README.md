# Üretici ağlar

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Tekrarlayan Sinir Ağları (RNN'ler) ve Uzun Kısa Süreli Bellek Hücreleri gibi kapılı hücre varyantları (LSTM'ler) ve Kapılı Tekrarlayan Birimler (GRU'lar) dil modelleme için bir mekanizma sağladı; çünkü sözcük sıralamasını öğrenebilir ve bir dizideki sonraki sözcük için tahminler üretebilirler. Bu, RNN'leri şu amaçlarla kullanmamızı sağlar: **üretici görevler**, sıradan metin üretimi, makine çevirisi ve hatta görsel açıklaması oluşturma gibi.

> ✅ Yazarken metin tamamlama gibi üretici görevlerden yararlandığınız tüm zamanları düşünün. En sevdiğiniz uygulamaların RNN'lerden yararlanıp yararlanmadığını araştırın.

Önceki ünitede ele aldığımız RNN mimarisinde, her RNN birimi sonraki gizli durumu çıktı olarak üretiyordu. Ancak her tekrarlayan birime ayrıca başka bir çıktı da ekleyebiliriz; bu, çıktı olarak bir **dizi** (özgün diziyle aynı uzunlukta olan). Ayrıca, her adımda girdi almayan RNN birimlerini kullanabilir, yalnızca bir başlangıç durum vektörü alıp ardından bir çıktı dizisi üretebiliriz.

Bu, aşağıdaki görselde gösterilen farklı sinir ağı mimarilerini mümkün kılar:

![Yaygın tekrarlayan sinir ağı örüntülerini gösteren görsel.](../../../../../translated_images/tr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Blog gönderisinden görsel [Tekrarlayan Sinir Ağlarının Akıl Almaz Etkinliği](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) yazan [Andrej Karpaty](http://karpathy.github.io/)

* **Bire bir** bir girdi ve bir çıktısı olan geleneksel bir sinir ağıdır
* **Bire çok** tek bir girdi değerini kabul edip bir çıktı değerleri dizisi üreten üretici bir mimaridir. Örneğin, bir **görsel açıklaması oluşturma** ağı eğitmek istiyorsak, bir görseli girdi olarak verebilir, gizli durumunu elde etmek için CNN'den geçirebilir ve ardından tekrarlayan bir zincirin açıklamayı sözcük sözcük oluşturmasını sağlayabiliriz
* **Çoktan bire** önceki ünitede açıkladığımız metin sınıflandırması gibi RNN mimarilerine karşılık gelir
* **Çoktan çoğa**, veya **diziden diziye** gibi görevlere karşılık gelir **makine çevirisi**, burada ilk RNN, girdi dizisindeki tüm bilgileri gizli durumda toplar ve başka bir RNN zinciri bu durumu açarak çıktı dizisini oluşturur.

Bu ünitede, metin üretmemize yardımcı olan basit üretici modellere odaklanacağız. Basitlik adına karakter düzeyinde belirteçleme kullanacağız.

Bu RNN'yi adım adım metin üretmesi için eğiteceğiz. Her adımda uzunluğu `nchars`olan bir karakter dizisi alacak ve ağdan her girdi karakteri için sonraki çıktı karakterini üretmesini isteyeceğiz:

!['HELLO' sözcüğünün örnek RNN üretimini gösteren görsel.](../../../../../translated_images/tr/rnn-generate.56c54afb52f9781d.webp)

Metin üretirken (çıkarım sırasında), bir **istem**, ile başlarız; bu istem, ara durumunu üretmek için RNN hücrelerinden geçirilir ve ardından üretim bu durumdan başlar. Her seferinde bir karakter üretir ve sonraki karakteri üretmesi için durumu ve üretilen karakteri başka bir RNN hücresine aktarırız; yeterli sayıda karakter üretilene kadar bu işlem sürer.

<img src="../../../../../translated_images/tr/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Yazarın görseli

## ✍️ Alıştırmalar: Üretici Ağlar

Aşağıdaki not defterlerinde öğrenmeye devam edin:

* [PyTorch ile Üretici Ağlar](GenerativePyTorch.ipynb)
* [TensorFlow ile Üretici Ağlar](GenerativeTF.ipynb)

## Yumuşak metin üretimi ve sıcaklık

Her RNN hücresinin çıktısı bir karakter olasılık dağılımıdır. Üretilen metinde sonraki karakter olarak her zaman en yüksek olasılığa sahip karakteri seçersek, metin genellikle bu örnekteki gibi aynı karakter dizileri arasında tekrar tekrar "döngüye" girebilir:

```
today of the second the company and a second the company ...
```

Ancak sonraki karakterin olasılık dağılımına bakarsak, en yüksek birkaç olasılık arasındaki farkın çok büyük olmayabileceğini görürüz; örneğin bir karakterin olasılığı 0,2, diğerininki 0,19 olabilir. Örneğin, dizideki sonraki karakteri ararken '*play*', sonraki karakter aynı olasılıkla boşluk ya da **e** (şu sözcükteki gibi olabilir: *player*).

Bu da, daha yüksek olasılığa sahip karakteri seçmenin her zaman "adil" olmadığı sonucuna varmamızı sağlar; çünkü ikinci en yüksek olasılığa sahip olanı seçmek yine de anlamlı bir metin elde etmemizi sağlayabilir. Daha iyisi, **örneklemektir** ağın çıktısının verdiği olasılık dağılımından karakterleri. Ayrıca bir parametre olan **sıcaklığı**, kullanarak, daha fazla rastgelelik eklemek istersek olasılık dağılımını düzleştirebilir, en yüksek olasılıklı karakterlere daha çok bağlı kalmak istersek dağılımı daha keskin hâle getirebiliriz.

Bu yumuşak metin üretiminin yukarıda bağlantısı verilen not defterlerinde nasıl uygulandığını inceleyin.

## Sonuç

Metin üretimi kendi başına yararlı olsa da, başlıca faydalar bazı başlangıç özellik vektörlerinden RNN'ler kullanarak metin üretme becerisinden kaynaklanır. Örneğin metin üretimi, makine çevirisinin bir parçası olarak kullanılır (diziden diziye; bu durumda durum vektörü *kodlayıcıdan* üretmek veya *kodunu çözmek için* çevrilmiş mesajı)ya da bir görselin metinsel açıklamasını üretmek için kullanılır (bu durumda özellik vektörü CNN çıkarıcısından gelir).

## 🚀 Meydan okuma

Bu konuda Microsoft Learn'deki bazı dersleri tamamlayın

* Metin üretimi: [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Gözden Geçirme ve Bireysel Çalışma

Bilginizi genişletmek için aşağıdaki makalelere göz atın

* Markov Zinciri, LSTM ve GPT-2 ile metin üretimine yönelik farklı yaklaşımlar: [blog gönderisi](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Metin üretimi örneği: [Keras belgeleri](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Ödev](lab/README.md)

Metni karakter karakter üretmeyi gördük. Laboratuvarda sözcük düzeyinde metin üretimini inceleyeceksiniz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->