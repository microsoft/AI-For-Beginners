# Çeviriler

AI for Beginners'ın tüm çevirileri otomatik olarak [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) tarafından İngilizce kaynak metinden tamamlanır. Bu depodaki dersleri insanlar elle çevirmiyor.

## Lütfen elle değişiklik yapmayın

Şu konumlarda dosya oluşturmayın, düzenlemeyin, yeniden adlandırmayın, taşımayın veya silmeyin:

- `translations/` ve `translated_images/` depo kökünde.
- adını taşıyan başka herhangi bir klasör `translations`, `etc/quiz-app/src/assets/translations/`. Bu klasörde ayrıca İngilizce için oluşturulan sınav verileri de bulunur.
- adında dil kodu bulunan herhangi bir dosya; örneğin `README.ja.md`.

Çevirmen bu dosyaları İngilizce kaynaktan yeniden oluşturur; bu nedenle elle yapılan bir düzenlemenin üzerine yazılır ve diller arasındaki tutarlılık bozulur. Bu dosyaları değiştiren bir pull request, bu sayfaya yönlendirme yapılarak kapatılır.

## Bunun yerine ne yapmalı?

| Bulduğunuz sorun | Yapmanız gereken |
|---|---|
| İngilizce bir derste, not defterinde, ödevde veya sınav sorusunda hata | İngilizce kaynak metni burada bir pull request ile düzeltin. Çeviriler otomatik olarak güncellenir. Bkz. [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Bir dilde yanlış veya doğal olmayan ifade, bozuk biçimlendirme ya da çevrilmemiş metin | Şurada bir sorun kaydı açın: [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) ve **Çeviri geri bildirimi** formunu kullanın. |
| Yeni bir dil talebi | Azure'da bir sorun kaydı açın/co-op-translator'da ve **Dil desteği talebi** formunu kullanın. Desteklenen [diller](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) orada listelenmiştir. |
| Sınav uygulamasındaki bir sınav yanlış veya güncel değil | İngilizce kaynak metni düzenleyin `etc/quiz-src/questions-en.txt` ve pull request'te bunu belirtin; böylece bir sorumlu sınav verilerini yeniden oluşturabilir. |

## Dersi çeviriler olmadan indirin

Bu depodaki dosyaların çoğu çevirilerden oluşur. Çeviriler olmadan klonlamak için, [README](../README.md).

Her dildeki tüm öğrencilere yardımcı olduğunuz için teşekkürler.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->