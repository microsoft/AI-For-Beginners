# Dil Modellemesi

Word2Vec ve GloVe gibi anlamsal gömmeler, aslında ... doğru atılan ilk adımdır **dil modellemesi** — bir şekilde ... oluşturmaktır *anlamak* (ya da *temsil etmek*) dilin doğasını.

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Dil modellemesinin temel fikri, modelleri etiketsiz veri kümeleri üzerinde denetimsiz bir şekilde eğitmektir. Bu önemlidir; çünkü elimizde çok büyük miktarda etiketsiz metin bulunurken, etiketli metin miktarı etiketleme için harcayabileceğimiz çabayla her zaman sınırlı olacaktır. Çoğunlukla, metindeki **eksik sözcükleri tahmin edebilen** dil modelleri oluşturabiliriz; çünkü metindeki rastgele bir sözcüğü maskeleyip bunu bir eğitim örneği olarak kullanmak kolaydır.

## Gömme Vektörlerini Eğitme

Önceki örneklerimizde önceden eğitilmiş anlamsal gömme vektörleri kullandık; ancak bu vektörlerin nasıl eğitilebileceğini görmek ilginçtir. Kullanılabilecek birkaç farklı yaklaşım vardır:

* **N-Gram** dil modellemesi; önceki N belirtece bakarak bir belirteci tahmin ettiğimiz yöntem (N-gram)
* **Sürekli Sözcük Torbası** (CBoW), ortadaki belirteci tahmin ettiğimiz yöntem $W_0$ belirteç dizisinde $W_{-N}$, ..., $W_N$.
* **Skip-gram**, komşu belirteçlerden oluşan bir kümeyi tahmin ettiğimiz yöntem {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} ortadaki belirteçten $W_0$.

![sözcükleri vektörlere dönüştürme hakkındaki makaleden görsel](../../../../../translated_images/tr/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Görselin kaynağı: [bu makale](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Örnek Not Defterleri: CBoW Modeli Eğitme

Öğrenmeye aşağıdaki not defterlerinde devam edin:

* [TensorFlow ile CBoW Word2Vec Eğitimi](CBoW-TF.ipynb)
* [PyTorch ile CBoW Word2Vec Eğitimi](CBoW-PyTorch.ipynb)

## Gensim ile Word2Vec ve FastText Eğitimi

Eğitim döngüsünü kendiniz yazdıktan sonra, bu döngüyü sizin yerinize yöneten bir kütüphaneyi deneyin. [Gensim ile Word2Vec ve FastText Eğitimi](Embeddings-Gensim.ipynb), ilk olarak @pravin-python tarafından katkıda bulunulan bu not defteri, AG News üzerinde CBoW, skip-gram ve FastText gömme vektörlerini eğitir. Benzer sözcükleri inceler, vektörleri görselleştirir, kaydedip yeniden yükler ve bir haber sınıflandırıcısında dondurulmuş ve ince ayar yapılmış gömme vektörlerini karşılaştırır.

Python 3.11 veya 3.12'yi Gensim 4.4.0 ile kullanın. Bu not defterinin [gereksinimlerini](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ayrı bir ortamda yükleyin; dosyada NumPy 1.26.4 ve SciPy 1.17.1 birlikte kullanılır. Linux Docker'da dört CPU sınırı ve varsayılan veri ve eğitim ayarlarıyla yapılan tam CPU çalıştırmaları, 2026-12-12 tarihinde Python 3.11.18 ile 143 saniye, Python 3.12.16 ile 151 saniye sürdü. Bunlar ölçüm sonuçlarıdır, süre sınırı değildir; başka makinelerde daha uzun sürebilir. Not defteri, bilinen sözcük içermeyen makalelerin nasıl ele alındığını açıklar.

## Sonuç

Önceki derste sözcük gömme vektörlerinin sihir gibi çalıştığını gördük! Artık sözcük gömme vektörlerini eğitmenin çok karmaşık bir iş olmadığını biliyoruz; gerekirse alana özgü metinler için kendi sözcük gömme vektörlerimizi eğitebiliriz. 

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Gözden Geçirme ve Kendi Kendine Çalışma

* [Dil Modellemesi hakkında resmi PyTorch öğreticisi](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Word2Vec modeli eğitmeye yönelik resmi TensorFlow öğreticisi](https://www.TensorFlow.org/tutorials/text/word2vec).
* Şu [Gensim Word2Vec belgelerine](https://radimrehurek.com/gensim/models/word2vec.html) kütüphanenin eğitim parametreleri için göz atın.

## 🚀 [Ödev: Skip-Gram Modeli Eğitme](lab/README.md)

Laboratuvar çalışmasında, CBoW yerine skip-gram modelini eğitmek için bu dersteki kodu değiştirmenizi istiyoruz. [Ayrıntıları okuyun](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->