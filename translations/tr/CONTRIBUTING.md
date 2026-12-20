# Yeni Başlayanlar için Yapay Zekâya Giriş

Yeni öğrenenlere yardımcı olduğunuz için teşekkürler. Bir dersi iyileştirebilir, bir not defterindeki hatayı düzeltebilir, bir bağlantıyı onarabilir veya açıklamayı daha anlaşılır hâle getirebilirsiniz. Bu kılavuz, nasıl değişiklik önereceğinizi ve inceleyenlerin nelere baktığını açıklar. Yapay zekâ kodlama aracıları da şu yönergelere uymalıdır: [AGENTS.md](./AGENTS.md).

## Başlamadan önce

**Katkıda Bulunan Lisans Sözleşmesi (CLA).** Çoğu katkı için, katkınızı kullanma haklarına sahip olduğunuzu ve bu hakları bize verdiğinizi belirten bir CLA gerekir. Ayrıntılar için şu adresi ziyaret edin: <https://cla.opensource.microsoft.com>. Bir pull request açtığınızda, bir bot imzalamanız gerekip gerekmediğini kontrol eder ve ne yapmanız gerektiğini bildirir. Microsoft CLA'sını kullanan tüm depolar için bir kez imzalarsınız.

**Davranış Kuralları.** Bu proje şu kurallara uyar: [Microsoft Açık Kaynak Davranış Kuralları](./CODE_OF_CONDUCT.md). Sorularınızı veya endişelerinizi şu adrese iletin: [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Sorular ve yardım.** Şuraya bakın: [SUPPORT.md](./SUPPORT.md). Bir güvenlik açığını, açıklandığı şekilde [SECURITY.md](./SECURITY.md) özel olarak bildirin. Bunun için herkese açık bir sorun kaydı açmayın.

## Çeviriler otomatik olarak oluşturulur

> **Lütfen çevrilmiş dosyaları düzenlemeyin.** Tüm çeviriler otomatik olarak şu araç tarafından tamamlanır: [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) İngilizce kaynak metinden. Çevirilerde elle yapılan değişiklikler kabul edilmez ve çevirmen bunların üzerine yazar.

- Şu konumda hiçbir şeyi eklemeyin, düzenlemeyin, yeniden adlandırmayın veya silmeyin: `translations/`, `translated_images/` ya da şu adla anılan başka bir klasörde: `translations`.
- Her dilde görünen bir hatayı düzeltmek için bu depodaki İngilizce dosyayı düzeltin. Çeviriler otomatik olarak güncellenir.
- Yanlış ifade, biçimlendirme bozukluğu veya çevrilmemiş metin gibi tek bir dildeki bir sorunu bildirmek ya da yeni bir dil istemek için şu adreste bir sorun kaydı açın: [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Çevrilmiş dosyaları değiştiren bir pull request, bu bölüme yönlendirilerek kapatılır.

Daha fazla ayrıntı için şu belgeye bakın: [vb./TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Neye katkıda bulunabilirsiniz?

Yararlı katkılar:

- Yazım ve dil bilgisi hatalarını, bozuk veya yeri değişmiş bağlantıları düzeltin.
- Bir kitaplık değiştiği, model kullanımdan kaldırıldığı veya veri kümesi taşındığı için artık çalışmayan kodu onarın.
- Bir kavramı daha açık anlatın veya alternatif metin, açıklayıcı bağlantı metni ve altyazı ekleyin.
- Şu listedeki "Katkı bekleyenler" konularından birini üstlenin: [vb./CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Yeni bir ders veya proje, yeni bir bağımlılık ya da araç, site, derleme veya CI değişikliği ya da birkaç dersi kapsayan bir yeniden yazım üzerinde çalışmaya başlamadan önce lütfen bir sorun kaydı açın ve bir bakım sorumlusunun yanıt vermesini bekleyin.

## Yönergeler

### Değişikliği küçük tutun ve nedenini açıklayın

Her pull request'te tek bir mantıksal değişiklik yapın. Nelerin değiştiğini ve nedenini belirtin: ("bağlantı 404 hatası verdi", "not defteri güncel Keras sürümünde çalışmadı"). İnceleyenler önce açıklamayı okur. İlgili olduğu sorun kaydına bağlantı verin.

### Kodun çalışmasını sağlayın

Değiştirdiğiniz her not defterini veya betiği temiz bir ortamda baştan sona çalıştırın ve pull request'te ne çalıştırdığınızı belirtin. Python 3.11 veya 3.12 kullanın ((bkz. [troubleshoot.md](./troubleshoot.md))). Her kontrolü şu şekilde etiketleyin: `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` veya `NOT RUN`, komutu ve ortamı belirtin; kısa bir denemeyi tam çalıştırma gibi göstermeyin. [AGENTS.md](./AGENTS.md) etiketleri tanımlar ve [vb./notebook-tests](./etc/notebook-tests/README.md) bir not defterini çalıştırıp kanıtları kaydedebilir.

### Güncel ve desteklenen modelleri kullanın

Bir örnekte, alıştırmada veya laboratuvar çalışmasında öğrenciden kullanması istenen hiçbir model kullanımdan kaldırılmış, emekliye ayrılmış, eski veya önizleme aşamasında olmamalıdır. İdeal olarak, yayımlanmış kullanılabilirlik süresinin bitmesine en az altı ay kalmış olmalıdır.

Kullanımdan kaldırılmış bir model bulursanız onu değiştirin. Ardından bu modeli kullanan her kod örneğini ve alıştırmayı yeniden çalıştırıp düzeltin; modelden söz eden metinleri, çıktıları, ekran görüntülerini ve sınav sorularını güncelleyin. [model preflight](./etc/model-preflight/README.md) komutunu çalıştırın ve kaydını pull request'e ekleyin. "GPT-3 2020'de ortaya çıktı" gibi tarihsel ifadelerde model adlarını değiştirmeyin. Kuralların tamamı şu belgede yer alır: [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Bağımlılık sürümlerini sabitleyin ve eşitleyin

Paketleri herkese açık kayıt defterlerindeki tam sürümlere sabitleyin: (PyPI ve npm)Dosyaları `requirements.txt` ve `.devcontainer/requirements.txt` aynı tutun. Binder'ın kendine ait bir `binder/requirements.txt`dosyası vardır. Yeni bağımlılıkları pull request'te açıklayın; kimlik bilgilerini veya özel paket kaynağı URL'lerini asla commit etmeyin.

### Sınavlar

İngilizce sınav kaynağını düzenleyin: `etc/quiz-src/questions-en.txt`. Oluşturulan JSON dosyasını şu konumda düzenlemeyin: `etc/quiz-app/src/assets/translations/`. Sınav kaynağının değiştiğini pull request'te belirtin; böylece bir bakım sorumlusu JSON dosyasını yeniden oluşturabilir. Sınav uygulamasını değiştirmeden önce şunu çalıştırın: `npm run lint` şu konumda: `etc/quiz-app`.

### Bağlantılar, görseller ve erişilebilirlik

Depo içinde göreli bağlantılar ve açıklayıcı bağlantı metinleri kullanın. Eklediğiniz veya koruduğunuz her bağlantının hâlâ çalıştığını kontrol edin. Her görsele, ne gösterdiğini anlatan alternatif metin ekleyin.

### Gizli bilgi veya kişisel veri eklemeyin

Anahtarları, belirteçleri, uç noktaları, kişisel verileri veya özel paket kaynağı URL'lerini commit etmeyin; not defteri çıktılarında da bunların bulunmadığını kontrol edin.

## Pull request kontrol listesi

Şu [pull request şablonunda](./.github/PULL_REQUEST_TEMPLATE.md) aynı liste yer alır.

- [ ] Tek bir mantıksal değişiklik yaptım ve açıklamada nedenini belirttim.
- [ ] Yalnızca İngilizce dosyalar. Şu konumda değişiklik yok: `translations/`, `translated_images/` ya da şu adla anılan başka bir klasörde: `translations`.
- [ ] Değiştirdiğim her not defterini veya betiği çalıştırdım; nelerin çalıştığını ve nelerin çalışmadığını belirttim.
- [ ] Değiştirilmiş örneklerdeki tüm modeller güncel. Bir modeli değiştirdiğimde, onu kullanan her şeyi yeniden çalıştırdım ve ön kontrol kaydını ekledim.
- [ ] Bağlantılar çalışıyor ve görsellerde alternatif metin var.
- [ ] Bağımlılık sürümleri sabitlendi ve iki gereksinim dosyası eşleşiyor.
- [ ] Gizli bilgi, uç nokta veya kişisel veri yok.
- [ ] Şu dosyaya bir satır ekledim: [changelog.md](./changelog.md) değişikliği öğrenenler fark edecekse.

## Yayın kapsamı ve üçüncü taraf ürünler

Bu kurs ürünleri değil, fikirleri öğretir. Bir ders, bir kavramı anlamalarına veya bir alıştırmayı tamamlamalarına yardımcı olduğunda bir araçtan, kitaplıktan, modelden ya da hizmetten söz eder ve resmî belgelere bağlantı verir. Bakım sorumlusu önceden bir sorun kaydında kabul etmedikçe, dersin ihtiyaç duymadığı bir ürünü, hizmeti, kursu, bülteni veya kişisel projeyi tanıtan pull request'ler kapsam dışıdır. Bağlı kuruluş bağlantıları veya izleme bağlantıları eklemeyin.

## İnceleme ve otomatik kontroller

Şu konumdaki değişiklikler: `.github/`, ayrıca şu konumlardaki değişiklikler: `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` ve `CODE_OF_CONDUCT.md`için her zaman bir bakım sorumlusunun incelemesi gerekir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->