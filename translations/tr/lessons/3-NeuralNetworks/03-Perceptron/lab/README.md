# Perceptron ile Çok Sınıflı Sınıflandırma

Laboratuvar Ödevi: [Yapay Zekâya Giriş Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Bu derste MNIST el yazısı rakamlarını ikili sınıflandırmak için geliştirdiğimiz kodu kullanarak herhangi bir rakamı tanıyabilen çok sınıflı bir sınıflandırıcı oluşturun. Eğitim ve test veri kümelerindeki sınıflandırma doğruluğunu hesaplayın ve karışıklık matrisini yazdırın.

## İpuçları

1. Her rakam için, “bu rakam ve diğer tüm rakamlar” ikili sınıflandırıcısına yönelik bir veri kümesi oluşturun
1. İkili sınıflandırma için 10 farklı perceptron eğitin (her rakam için bir tane)
1. Bir girdi rakamını sınıflandıracak bir işlev tanımlayın

> **İpucu**: 10 perceptronun ağırlıklarını tek bir matriste birleştirirsek, tek bir matris çarpımıyla 10 perceptronun tamamını girdi rakamlarına uygulayabiliriz. En olası rakam, çıktıya yalnızca `argmax` işlemi uygulanarak bulunabilir.

## Not Defterini Başlatma

Laboratuvara başlamak için şu dosyayı açın: [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->