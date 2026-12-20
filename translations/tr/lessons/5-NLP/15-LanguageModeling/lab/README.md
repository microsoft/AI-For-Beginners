# Skip-Gram Modelini Eğitme

Şu programdan laboratuvar ödevi: [Yapay Zekâya Giriş Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Bu laboratuvarda, Skip-Gram tekniğini kullanarak bir Word2Vec modeli eğitmeniz isteniyor. N genişliğindeki Skip-Gram penceresinde komşu sözcükleri tahmin etmek üzere gömme katmanına sahip bir ağı eğitin $N$-token genişliğindeki Skip-Gram penceresinde. Bu dersteki [kodu](../CBoW-TF.ipynb)kullanabilir ve biraz değiştirebilirsiniz.

## Veri Kümesi

İstediğiniz herhangi bir kitabı kullanabilirsiniz. Ücretsiz birçok metni şu adreste bulabilirsiniz: [Project Gutenberg](https://www.gutenberg.org/); örneğin, doğrudan şu bağlantıdan [Alice Harikalar Diyarında](https://www.gutenberg.org/files/11/11-0.txt)) kitabına ulaşabilirsiniz; eser Lewis Carroll'a aittir. Alternatif olarak, aşağıdaki kodu kullanarak edinebileceğiniz Shakespeare oyunlarını da kullanabilirsiniz:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Keşfedin!

Vaktiniz varsa ve konuya daha derinlemesine girmek istiyorsanız, birkaç şeyi keşfetmeye çalışın:

* Gömme boyutu sonuçları nasıl etkiler?
* Farklı metin tarzları sonucu nasıl etkiler?
* Birbirinden çok farklı birkaç sözcük türü ve bunların eş anlamlılarını seçin, vektör temsillerini elde edin, boyutları 2'ye indirmek için PCA uygulayın ve bunları 2 boyutlu uzayda görselleştirin. Herhangi bir örüntü görüyor musunuz?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->