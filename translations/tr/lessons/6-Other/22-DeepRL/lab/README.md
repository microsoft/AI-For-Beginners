# Mountain Car'ı Kaçış İçin Eğitme

Şu müfredattan laboratuvar ödevi: [Yeni Başlayanlar için Yapay Zekâ Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Amacınız, bir RL ajanını kontrol etmek üzere eğitmektir: [Mountain Car'ı](https://gymnasium.farama.org/environments/classic_control/mountain_car/) Gymnasium'da.

<img alt="Mountain Car" src="../../../../../../translated_images/tr/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Ortam

Mountain Car, bir vadide mahsur kalmış bir arabadan oluşur. Amaç, sağdaki tepedeki bayrağa ulaşmaktır. Eylemler sola hızlanmak, sağa hızlanmak veya hızlanmamaktır. Gözlemler konum ve hızdır. Her adımın ödülü -1'dir; hedefe ulaşıldığında bölüm sona erer veya süre sınırına ulaşıldığında kesilir.

## Başlangıç Not Defteri

Laboratuvara şunu açarak başlayın: [MountainCar.ipynb](MountainCar.ipynb)

## Yapılacaklar

Dersteki CartPole kodunu Mountain Car'a uyarlayın. Gymnasium her ortama aynı arayüzü sağlar, ancak algoritmanız yine de her ortamın gözlemlerine, eylemlerine, ödüllerine ve bitiş koşullarına uygun olmalıdır. Mountain Car'ın iki gözlemi vardır: (konum ve hız) ve üç eylemi vardır; ödülleri de CartPole'unkilerden farklıdır.

Bitirdiğinizde, eğitilmiş politikanızı birbirinden ayrı birçok bölümde test edin ve not defterindeki rastgele temel performansla karşılaştırın. Başkalarının çalıştırmanızı tekrarlayabilmesi için tohumlarınızı ve ayarlarınızı not edin.

## Özet

Gymnasium her ortama aynı arayüzü sağladığından, yeni bir ortamda bir RL algoritmasını denemek çoğu zaman kolaydır. Yine de algoritmanın ortamın gözlemlerine, eylemlerine ve ödüllerine uygun olup olmadığını kontrol etmeniz gerekir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->