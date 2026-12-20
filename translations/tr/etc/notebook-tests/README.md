# Yeniden üretilebilir notebook çalıştırma

Bu çalıştırıcı, katkıda bulunanların hangi notebook hücrelerinin gerçekten çalıştığını,
hangi kaynak revizyonunun ve Python ortamının kullanıldığını göstermesine yardımcı olur. Çalıştırılmış notebook kopyalarını
ve bir JSON raporunu, kaynak notebook'ların üzerine yazmadan kaydeder.

Başarılı bir çalıştırma, model kalitesinin kanıtı değildir. Öğrenme
hedeflerini, değerlendirme yöntemini ve ölçülen sonuçları da çalıştırma
raporuyla birlikte inceleyin. Çeviri klasörleri her zaman hariç tutulur.

## Yalıtılmış bir ortam hazırlayın

İncelediğiniz dersin desteklediği Python sürümünü kullanın. Sanal
ortam, paketlerini diğer derslerden ve sisteminizdeki
Python'dan ayrı tutar. Önce dersin uyumlu bağımlılıklarını, ardından bu klasördeki
test araçlarını yükleyin.

Örneğin, PowerShell'de deponun kök dizininden:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Yüklemeler için kuruluşunuzun onayladığı paket kaynağını veya yönlendirme aracını kullanın.
Dahili paket kaynağı URL'lerini veya kimlik bilgilerini requirements dosyalarına koymayın.
Çalıştırıcı sizin için paket yüklemez veya PR kodunu indirmez.

Test araçları PyTorch, TensorFlow, veri kümeleri veya model ağırlıkları içermez.
Birbiriyle uyumsuz her bağımlılık yığını için ayrı bir ortam kullanın. Tüm paketleri tek
bir komutla çalıştırmak için TensorFlow ve PyTorch ders ortamlarını
karıştırmayın.

## Bir notebook'u tam olarak çalıştırın

Önce notebook kodunu inceleyin: kodun çalıştırılması veri indirebilir,
ders dizininde dosyalar oluşturabilir ve ortamınıza erişebilir. Çalıştırıcı bir korumalı alan değildir.
Her notebook, kayıtlı çekirdek adı ne olursa olsun, çalıştırıcıyı başlatan
Python yürütülebilir dosyasını kullanan yeni bir çekirdek alır.

Kaynak kök dizini, bu çalışma kopyası veya PR'ın tam revizyonuna ait ayrı bir çalışma
kopyası olabilir. Bu çalışma kopyasının **dışında** yeni bir kanıt dizini seçin:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Birden fazla notebook çalıştırmak için `--notebook` seçeneğini birden fazla kez kullanın. Alternatif olarak,
önceden tanımlanmış bir paket seçin:

| Paket | Kaynak kapsamı | İlgili PR |
|---|---|---|
| `nlp` | GPT dahil yedi NLP PyTorch notebook'u | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning'e giriş | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim gömmeleri | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Bu paketler onaylanmış veya birleştirilmiş uygulamaları değil, yolları belirtir. Seçilen
çalışma kopyasında bulunmayan bir notebook atlanmak yerine açıkça başarısız olur.
Bir eklemeyi test ederken `--root` seçeneğini incelenmiş uygun PR çalışma kopyasına yönlendirin.
Test betiğini bu dalda tutun ve ayrı kaynak üzerinde çalıştırın:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` saniye cinsinden sınırdır **hücre başına**, eğitim/indirme
hücreleri dahil. Bir hata veya zaman aşımı, komutun sıfırdan farklı bir kodla çıkmasına ve
kısmen çalıştırılmış notebook'un korunmasına yol açar. Mevcut kanıt dizinlerinin üzerine asla yazılmaz.
Notebook etiketleri, örneğin `skip-execution` veya `raises-exception` , hataları gizlemez.

## Ön test sonuçlarını dürüstçe kullanın

Ön test, yalnızca boş olmayan ilk birkaç kod hücresini çalıştırır. Bir
içe aktarma veya kurulum hatasını hızla ortaya çıkarabilir, ancak eğitimin,
değerlendirmenin veya sonraki alıştırmaların çalıştığını göstermez.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Raporda şu belirtilir: `smoke_passed`, asla şu değil: `passed`. Notebook ön test sınırından kısa
olsa bile bu geçerlidir. Tam çalıştırma asla şunu kabul etmez: `--max-cells`. Her iki mod da
modelleri sessizce yeniden yazmaz, epoch sayısını azaltmaz veya kullanılamayan varlıkları değiştirmez.

## Kanıtları yorumlayın

Şunu okuyun: `report.json` ve şu konumdaki çalıştırılmış notebook'larla birlikte değerlendirin: `notebooks/`.
Raporlar Git revizyonunu ve değiştirilmiş çalışma kopyası işaretini, kaynak SHA-256 karmalarını, Python
yürütülebilir dosyasını/sürümünü, yüklü paket sürümlerini, istenen rastgelelik başlangıç değerini/cihazı, hücre
sayılarını, geçen süreyi, bağımlılık tutarlılığını ve çalıştırma hatalarını içerir.

Çalıştırıcı, çalıştırmadan önce kaydedilmiş çıktıları temizler ve şunun `pip check` başarılı olmasını gerektirir;
varsayılan olarak CPU'yu esas alan CUDA görünürlük ayarlarını kullanır ve her notebook'tan önce Python ile yüklü
NumPy/PyTorch paketlerinin rastgelelik başlangıç değerlerini ayarlar. Şunu kullanın: `--device auto` ortamınızın
GPU görünürlüğünü korumak için; şunu kullanın: `--seed` ilk rastgelelik başlangıç değerini değiştirmek için. Notebook
kodu bu ayarları geçersiz kılabilir; davranışını belgeleyin. Yalnızca rastgelelik başlangıç değerleri,
farklı donanımlarda, paket sürümlerinde veya veri kümelerinde aynı sonuçları garanti etmez.

Yeniden üretilebilirlik için temiz bir çalışma kopyası kullanın ve sürüm envanterinin
yanı sıra uyumlu ortam belirtimini de saklayın. Değiştirilmiş çalışma kopyası işareti,
commit'in tek başına kaynağı yeniden üretemeyeceğine dair bir uyarıdır: incelenen yamayı da saklayın.
Paket envanterleri özel kayıt defteri URL'leri yerine adları/sürümleri içerir.
Çalıştırma çıktıları ve hata mesajları yine de hassas bilgiler içerebilir;
paylaşmadan önce çıktı dosyalarını inceleyin.

İncelenen katkılar için şu ek kontrolleri kullanın:

| Alan | Başarılı çalıştırmanın ötesinde incelenecek kanıtlar |
|---|---|
| NLP bağımlılıkları | Desteklenen Python sürümü, sorunsuz bağımlılık çözümlemesi, kullanılan gerçek modeller ve atlanan önceden eğitilmiş vektör indirmeleri. Değiştirilmiş veya kısmi bir çalıştırma, değiştirilmemiş tam bir çalıştırma değildir. |
| DQN | Eğitim/değerlendirme ödülleri, bölüm sayısı, rastgelelik başlangıç değeri ve ölçülen CPU çalışma süresi. Hata olmamasından yakınsama sonucu çıkarmayın. |
| NER | Geçersiz/sahipsiz BIO etiketlerinin varlık kod çözücüsü ile değerlendirme arasında tutarlı biçimde ele alınması; açık ve küçük bir örnek ile ayrılmış test verilerindeki varlık düzeyinde puanlar. |
| Lightning | Gerçek eğitim, doğrulama ve test döngüsü çağrıları; günlük kaydedici/grafik çıktısı. `trainer.fit(...)` test döngüsünü çalıştırmaz. |
| Gensim | Yalnızca bilinmeyen sözcükler içeren makaleler, boş gruplama ve her karşılaştırma için bağımsız başlangıç gömmeleri. |

Çalıştırıcı ne olduğunu kaydeder; bu bilimsel kontrolleri otomatik olarak
onaylamaz veya desteklenmeyen paket kombinasyonlarının güvenli olduğunu ilan etmez.

## Test altyapısını sınayın

Çalıştırıcı testleri, geçici Git depolarında oluşturulmuş küçük notebook'ları çalıştırır.
Ek ders mantığı testleri, PyTorch'a giriş
ve genetik algoritmalar notebook'larındaki gerçek tanımları yükler ve gerektiğinde
hafif tensör taklitleri kullanır. Test altyapısı bağımlılıklarına ihtiyaç duyarlar, ancak ML paketlerine,
veri kümelerine veya model indirmelerine ihtiyaç duymazlar.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testler kaynak korumasını, yorumlayıcı/çalışma dizini seçimini,
yeni çekirdekleri, görünür hücre hatalarını ve zaman aşımlarını, eksik notebook'ları, açık
ön test raporlamasını, bağımlılık çakışmalarını ve hariç tutulan yolları kapsar.
Ders kontrolleri parametre/gradyan güncellemelerini, N-vezir geri izleme algoritmasını ve
PyTorch segmentasyon modellerinin çıktısını kapsar. Sonuncusu için
notebook kaynağını okur ve modellerin, kayıp fonksiyonu ile maske eşiğinin
beklediği gibi ham puanlar döndürdüğünü kontrol ederler. Gerçek PyTorch çalıştırmasını veya
eğitimin yakınsamasını doğrulamazlar.

NLP yardımcı işlevi ve NER regresyon testleri ayrıca ders
bağımlılıklarından NumPy'ı gerektirir, ancak PyTorch, TensorFlow, veri kümeleri veya model indirmeleri gerektirmez:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Bunlar gerçek yardımcı işlevleri ve notebook hazırlık/değerlendirme
hücrelerini yükler. Hafif framework taklitleri örnek ağırlıklı kayıpları, bilinmeyen
token'ları, ayrılmış test cümlesi bölümlerini ve dolgu maskelerini kontrol eder; framework'ün tam olarak çalıştırılması
ayrı bir doğrulama adımı olmaya devam eder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->