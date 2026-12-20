# İsteğe bağlı: MAI görüntü modeliyle görüntü oluşturma ve düzenleme

> **Durum: bir modelde canlı olarak test edildi, ancak kısıtlamalar var.** 2026-12-11 tarihinde `generate` ve `edit` işlemleri, Microsoft Entra ID ile oturum açma, boyut denetimleri, görüntü bütçesi ve yanlış dağıtım adı ile çok fazla istek için hata iletileri (429) özel bir MAI görüntü modeli test dağıtımında gerçekleştirildi. API anahtarıyla oturum açma, içerik filtresi hataları, yönlendirmeler, JPEG ve çoklu görüntü düzenlemeleri ile 1.048.576 pikselin üzerindeki boyutlar **canlı** ortamda test edilmedi (yalnızca bazıları yerel bir sahte sunucuda test edildi). Bu test modeli 2027-05-01 tarihinde kullanımdan kaldırılıyor, dolayısıyla bu kursun altı aylık kuralını karşılamıyor; bu laboratuvar herhangi bir varsayılan model belirtmiyor ve bir model önermiyor. Bkz. [Başlamadan önce](#before-you-start).

Bu **isteğe bağlı** barındırılan bir laboratuvardır. Diğer görüntü işleme dersleri kendi bilgisayarınızda çalışır. Bu ders bulutta bulunan bir modeli çağırır; bu nedenle bir Azure hesabı ve dağıtılmış bir model gerekir ve her görüntü için ücret ödenir.

## Neler öğreneceksiniz

- Bir görüntü modelinden metinden bir resim **oluşturmasını** nasıl isteyeceğinizi.
- Modele verdiğiniz bir resmi **düzenlemesini** nasıl isteyeceğinizi.
- Yerleşik görüntü bütçesiyle bir laboratuvarı küçük ve ucuz tutmayı.
- Oluşturulan görüntüleri sorumlu biçimde kullanmayı.

## MAI görüntü modellerinin yapabildikleri ve yapamadıkları

MAI görüntü modellerine **metin ve görüntü girdi olarak verilir, çıktı olarak bir görüntü üretilir**. Resimler oluşturur ve düzenlerler.

Bir resme bakıp içinde ne olduğunu **söylemezler** . 2026-12-11 tarihinde kontrol ettiğimiz Microsoft Learn sayfalarına göre hiçbir MAI modeli görüntü sınıflandırması, nesne algılama veya bölütleme yapmıyor. Bu nedenle bu bölümdeki sınıflandırma, algılama ve bölütleme dersleri olduğu gibi kalıyor. Bu derslerin amacı, bu modellerin nasıl çalıştığını öğrenmektir.

## Başlamadan önce

### Önce modelin yaşam döngüsünü kontrol edin

Model kullanılabilirliği hızla değişiyor. Şu tarihte **2026-12-11** şunları bulduk:

| Model ailesi | Microsoft Learn'de belirtilenler |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Önizleme, **2026-11-24 tarihinde kullanımdan kaldırıldı** |
| MAI-Image-2.6, 2.6-Flash | Genel kullanıma sunulmuş (GA) olarak listeleniyor: [kullanımdan kaldırma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kullanımdan kaldırılma tarihi **2027-05-01**. Ancak [modeller sayfası](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) bunları Önizleme olarak adlandırıyor. Learn bu konuda kendi içinde çelişiyor. |
| MAI-Image-2.7, 2.7-Flash | Önizleme. Henüz kullanımdan kaldırma takviminde yer almıyor. |

Dolayısıyla **bu ders yazılırken hiçbir MAI görüntü modeli hem genel kullanıma açık değildi hem de kullanımdan kaldırılmasına güvenli bir süre vardı** kullanımdan kaldırma takvimini açın, hâlâ kullanılabilir olan bir model seçin ve bu derste `<your-deployment-name>`yazdığı yerde dağıtım adını kullanın. Doğru kaynak bu tablo değil, takvimdir.

### Maliyet

Her görüntü ücretlidir. Güncel fiyatı okuyamadık (Azure fiyatlandırma sayfası fiyatları betiklerle yüklüyor). Başlamadan önce [Azure fiyatlandırma sayfasını](https://azure.microsoft.com/pricing/) kontrol edin. Microsoft'un verdiği bir örnekte, kullanımdan kaldırılmış olan MAI-Image-2.5 için görüntü başına $0,05 ücret belirtilmişti; bu nedenle bu fiyata güvenmeyin.

Not defteri **5 görüntü** kullanır ve bütçe sınırına ulaştığında durur: **10**. Maliyeti anlıyorsanız bütçeyi değiştirin.

### İstek hızı sınırları

Yeni hesaplar düşük sınırlara takılabilir. Learn, 2.6 modelleri için 1. katmanda dakikada 6 istek; 2.5 modelleri için dakikada 2 istek ve 0. katmanda (ücretsiz) sınırı dakikada 0 olarak listeliyor. "Çok fazla istek" hatası alırsanız (HTTP 429, kod `RateLimitReached`)hizmetin `retry-after-ms` başlığında (ileti bunu saniye cinsinden gösterir) belirttiği süre kadar bekleyin ve yeniden deneyin. Kapasitesi çok düşük bir dağıtım, arka arkaya tekil isteklerde bile bu hatayı sık sık döndürür. Kod, bilerek sizin yerinize yeniden denemez; böylece gizli bir yeniden deneme için ücret ödemezsiniz. 429 hatası görüntü üretmediğinden görüntü bütçenizden düşülmez.

Canlı testte görülen diğer iki durum: yanlış bir dağıtım adı, kodu `DeploymentNotFound`olan HTTP 404 hatası verir; düzenleme işlemi de boyutu her zaman girdiyle aynı olmayan bir PNG döndürür (768 x 768 boyutundaki bir girdi, 1024 x 1024 olarak döndürüldü), bu nedenle boyutun aynı kaldığını varsaymak yerine sonucu kontrol edin.

### Gerekenler

- Bir Azure aboneliği ve Microsoft Foundry kaynağı.
- Dağıtılmış bir MAI görüntü modeli. Dağıtım için Cognitive Services Contributor gibi bir rol gerekir.
- Modeli çağırma izni. Entra ID için hangi veri düzlemi rolünün gerektiğini bulamadık; bu nedenle kaynak sahibine sorun.
- Python 3 (çevrimdışı testler 3.13 sürümünde gerçekleştirildi).

## Kurulum

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Bu ortam değişkenlerini ayarlayın. Not defteri bunları okur ve hiçbir zaman yazdırmaz.

| Değişken | Anlamı |
|---|---|
| `MAI_ENDPOINT` | Kaynağınızın adresi; örneğin `https://<resource>.services.ai.azure.com` (sonunda yol bulunmamalı) |
| `MAI_IMAGE_DEPLOYMENT` | Dağıtımınıza verdiğiniz ad. Varsayılan bir ad yoktur. |
| `MAI_API_KEY` | İsteğe bağlı. Ayarlanmazsa kod bunun yerine Microsoft Entra ID ile oturum açar. |

**Entra ID'yi tercih edin.** Kendi oturum açma bilgilerinizi kullanır (örneğin şu işlemin ardından `az login`) ve sızabilecek bir gizli bilgi içermez. Anahtarı yalnızca mecbursanız kullanın, ortam değişkeninde saklayın ve asla bir not defterine yapıştırmayın veya depoya kaydetmeyin.

## Laboratuvarı çalıştırın

Açın [MAIImageFoundry.ipynb dosyasını](MAIImageFoundry.ipynb) ve hücreleri sırayla çalıştırın. Şunları yapacaktır:

1. Bağlanır ve herhangi bir şey göndermeden önce ayarlarınızı denetler.
2. Bir kupa görüntüsü oluşturur.
3. Bu görüntüyü düzenler.
4. Pillow ile kaba bir taslak çizer ve bunu bir resme dönüştürür.
5. Belirsiz bir istemi belirli bir istemle karşılaştırır.
6. Bütçenizin ne kadarının kaldığını gösterir.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) dosyası, okuyabileceğiniz küçük bir istemcidir. Görüntü boyutlarını göndermeden **önce** denetler: her kenar en az 768 piksel ve toplam boyut varsayılan olarak en fazla 1.048.576 pikseldir (belgelenmiş en katı sınır; böylece her yerde çalışır). Bazı modeller daha büyük boyutlara izin verir; MAI Image 2.7 model kartında 4.194.304 değeri belirtilmiştir. Modeliniz izin veriyorsa daha büyük değerleri `Limits` kullanabilirsiniz.

Çevrimdışı testleri çalıştırmak için (Azure gerekmez):

```bash
python -m unittest discover -s tests -v
```

## Görüntüleri sorumlu biçimde kullanın

Microsoft'un güvenlik filtreleri olsa bile görüntü modelleri zararlı veya adaletsiz resimler üretebilir. Learn; şiddet, cinsel içerik, kamuya mal olmuş kişiler ve ticari markaları risk alanları olarak belirtiyor.

- **Gerçek kişilerin rızası olmadan veya birini taklit etmek amacıyla** resimlerini oluşturmayın ya da düzenlemeyin.
- **Çocukların fotoğraflarını** düzenlemeyin. Reşit olmayanların fotogerçekçi düzenlemeleri varsayılan olarak engellenir.
- **İstemlerde veya girdi görüntülerinde hassas kişisel verileri** kullanmayın.
- Oluşturulan kişiler, eğitim verilerindeki önyargıları yansıtabilir. Tek bir görüntüye değil, bütün sete bakın.
- **Paylaştığınızda görüntünün yapay zekâ tarafından oluşturulduğunu** belirtin. Okuduğumuz makalede yerleşik kaynak doğrulama veya filigran meta verilerinden söz edildiğini bulamadık; bu nedenle dosyanın bunu kendi başına belirttiğini varsaymayın.

Bir istek filtre tarafından engellenirse kod `MAIContentFilterError`hatasını verir. Gerçek hata biçimi belgelenmediğinden kod iletiye bakarak bunu algılar. Bunu en iyi tahmin olarak değerlendirin.

## Daha fazla bilgi

- [Microsoft Foundry'de MAI görüntü modellerini dağıtma ve kullanma](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Modelin kullanımdan kaldırılma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI örnekleri](https://github.com/microsoft-foundry/microsoft-ai-samples) (şu `mai-image` klasörleri arayın)
- İlgili dersler: [GAN'ler](../10-GANs/README.md) ve [Çok modlu ağlar](../../X-Extras/X1-MultiModal/README.md)

## Ödev

Şu [ödevi yapın](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->