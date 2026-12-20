# Yerel Bir Modelle Gömme Vektörlerini Karşılaştırma

Hoş geldiniz! Bu isteğe bağlı ek içerik, şu dersle birlikte kullanılabilir: [Ders 14, Gömme Vektörleri](../../5-NLP/14-Embeddings/README.md). Bu içerik, **gömme modeli** (bir cümleyi sayı listesine dönüştüren model) modelini Foundry Local kullanarak kendi bilgisayarınızda denemenizi sağlar. Gerekli adımlar için hesap, anahtar veya ödeme gerekmez ve siz onay vermeden hiçbir model indirilmez.

İki cümlenin birbirine ne kadar benzediğini ölçmenin iki yolunu karşılaştıracaksınız. İlki, yalnızca ortak kelimeleri sayan basit bir **kelime torbası** yöntemidir. İkincisi gerçek bir gömme modelidir. Her ikisi de aynı, uydurma 20 kurs destek sorusu üzerinde puanlanır; böylece her yöntemin nerede başarısız olduğunu kendiniz görebilirsiniz.

Diğer derslerin hiçbiri buna bağlı değildir; bu yüzden isterseniz şimdi atlayıp daha sonra geri dönebilirsiniz.

## Neler Öğreneceksiniz

* Yerel bir gömme modeliyle metni vektörlere dönüştürmeyi ve 1024 sayılık bir vektörün nasıl göründüğünü
* İki metnin benzerliğini **kosinüs benzerliğiyle**
* birkaç satır Python koduyla ölçmeyi; böylece gömme modelini karşılaştırabileceğiniz bir kelime torbası temel yöntemi oluşturmayı
* Bir yöntemi **en yakın komşu, birini dışarıda bırakma**, yaklaşımıyla puanlamayı ve bir puanın neden bir *paydasına* (ihtiyaç duyduğunu (yalnızca yüzde değil, “20 üzerinden 15”))
* Yanlış bir yanıtı elle inceleyip hatanın kimde olduğuna karar vermeyi: yöntemde mi, etikette mi, yoksa veride mi

## Birkaç Terim

| Terim | Buradaki anlamı |
|---|---|
| gömme vektörü | bir metnin anlamını temsil eden ve model tarafından oluşturulan sayı listesi |
| vektör | herhangi bir sayı listesi; burada gömme vektörü için 1024 sayı, kelime torbası için 232 kelime sayımı |
| kosinüs benzerliği | iki vektörün aynı yöne ne ölçüde baktığını gösteren -1 ile 1 arasındaki sayı; değer yükseldikçe benzerlik artar |
| kelime torbası | her kelimenin kaç kez geçtiğini sayma ve sıralamayı yok sayma |
| en yakın komşu | en benzer *diğer* öğe |
| birini dışarıda bırakma | her soru, kendisiyle değil, diğer 19 soruyla karşılaştırılır |
| doğru etiket | herhangi bir yöntem soruyu görmeden önce doğru olduğuna karar verdiğimiz yanıt |
| payda | bir puanın üzerinden hesaplandığı toplam; “20 üzerinden 15” ifadesinde payda 20'dir |
| takma ad | Foundry Local kataloğundaki bir modelin kısa adı |

## Başlamadan Önce

| Gerekenler | Ayrıntılar |
|---|---|
| Python | Sabitlenmiş SDK'nın belirttiği aralık: 3.11 ile 3.14 |
| Disk alanı | Python paketleri için yaklaşık 300 MB, model indirmek içinse ek olarak 495 MB (bizim çalıştırmamızda diskte 511 MB yer kapladı) |
| Bellek | betik, bizim çalıştırmamızda en yüksek noktada yaklaşık 1,6 GB kullandı (1556 MB) |
| Süre | birkaç dakika ayırın. Çalıştırmalarımızda 36 cümlenin CPU'da gömülmesi 32-53 saniye, model önceden indirilmişken tüm betiğin çalışması ise 37-58 saniye sürdü |
| Hesap, anahtar veya ödeme | hiçbiri |
| Test edildiği ortam | Modelin CPU'da çalıştığı Windows 11 x64 dizüstü bilgisayar (bkz. Platform Farklılıkları) |

Kurs için Python'ı henüz kurmadıysanız, şu içerikle başlayın: [Kodu çalıştırma](../../0-course-setup/how-to-run.md).

## Kurulum

Bu klasörde bir terminal açın (`lessons/X-Extras/X4-Embeddings`) ve bir **sanal ortam**, paketlerin bulunduğu özel bir klasör

oluşturun. Windows'ta (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

kullanın. macOS veya Linux'ta (yalnızca Windows komutlarını test ettik):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` tek bir satır içerir: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` bilerek tek bir sürümü sabitler: test ettiğimiz sürüm budur ve [Ders X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) daha yeni bir sürümün neden otomatik olarak daha iyi olmadığını açıklar. Bu laboratuvarı SDK 2.5.0 ile denemedik. İşaretleyici `python_version < "3.15"` SDK'nın desteklemediği bir Python sürümünde pip'in çalışmasını engeller ve betik ardından açık bir mesajla durur. Paket `foundry-local-sdk`; `foundry-local` adlı paket ise farklı bir şeydir.

## İndirmeden Önce Göz Atın

Model büyük bir dosyadır; bu nedenle bu laboratuvar, sizden habersiz hiçbir şeyi indirmez. Önce kataloğunuzda neler bulunduğuna bakın: (bu işlem hiçbir şey indirmez):

```powershell
python 01_compare_embeddings.py --list
```

*12.12.2026 tarihinde, Windows 11 x64 dizüstü bilgisayarda, Python 3.13.14 ve SDK 2.4.1 ile örnek çalıştırma:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Daha küçük olanı kullanın. 8b modeli on kattan daha büyüktür ve onu çalıştırmadık. Bilerek varsayılan bir takma ad belirlenmedi: modeli siz seçersiniz.

Ardından takma adı kullanarak betiği çalıştırın. Model yoksa ve indirilmesine onay vermediyseniz, modelle ilgili bilgileri yazdırır, hiçbir şeyin indirilmediğini belirtir ve 2 çıkış koduyla durur:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Onay vermek için bayrağı ekleyin. İndirme bir kez yapılır:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Kursun model denetimi hakkında bir not

Kursta, bir model derste kullanılmadan önce onu denetleyen bir [model ön denetimi](../../../etc/model-preflight/README.md) bulunur. Bu laboratuvar için `qwen3-embedding-0.6b` katalog bilgilerini kabul etti (CPU varyantı, 495 MB, `apache-2.0`, herkese açık kaynak); ancak canlı yoklamaları yalnızca bir sohbet modelini veya araç çağıran bir modeli test edebiliyor. Bir gömme modelini yoklayamadı ve hiçbir zaman indirme yapmıyor. Dolayısıyla bu laboratuvarın canlı denetimi laboratuvarın kendisidir: bu betik, görevi `embeddings` olmayan veya lisansı `apache-2.0` ya da `mit`olmayan bir modeli reddeder ve biz de gerçek modeli kullanarak bir kez çalıştırdık (bkz. Test Ettiklerimiz).

## 1. Adım: Önce Tahmin Edin

Dosyayı açın `support_questions.json`. İçinde, her birine doğru etiket atanmış 20 uydurma soru var: `setup`, `notebook`, `concept`, `ethics` veya `other`. Örneğin, “Aşırı uyum ile yetersiz uyum arasındaki fark nedir?” sorusunun etiketi `concept`.

Herhangi bir şeyi çalıştırmadan önce bir tahmin yazın: Kelime torbası ve gömme modeli için, 20 sorudan kaçının en yakın komşusu *aynı* etikete sahip olacak? Ardından laboratuvarı çalıştırıp karşılaştırın.

## 2. Adım: Çalıştırın

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Betik, şu sırayla beş işlem yapar:

1. model bilgilerini yazdırır ve bunları denetler;
2. 20 soruyu ve şu dosyadaki 16 cümleyi gömer `pairs.json` ; tek bir istekte, ardından şekli ve süreyi yazdırır;
3. aynı metinler için kelime torbası vektörü oluşturur ((232 kelimelik bir söz varlığı));
4. her soru için her yöntemle en benzer *diğer* soruyu bulur ve doğru etiketleri denetler;
5. her yöntemin puanını, çiftler tablosunu ve incelenecek soruları yazdırır.

Yararlı seçenekler: `--limit 10` yalnızca ilk 10 soruyu kullanır (bu durumda puan 10 üzerinden hesaplanır)ve `--results-json out.json` vektörler olmadan puanları ve süreleri kaydeder.

*Örnek çalıştırma (alıntısı), Windows 11 x64 dizüstü bilgisayar, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Aynı bilgisayarda yapılan dört çalıştırmada iki puan da aynıydı (20 üzerinden 7 ve 20 üzerinden 15); yalnızca süreler değişti. Bu, **tek** küçük bir deneydir: bkz. Dürüst Sınırlamalar.

## 3. Adım: Aynı Anlam mı, Aynı Kelimeler mi?

`pairs.json` 8 uydurma cümle çifti içerir. Dört çiftin anlamı aynı, kelimeleri ise az ortaktır (`same_meaning`); dört çiftin kelimeleri ortaktır ama anlamları farklıdır (`shared_words`). Betik, her çiftin her iki yöntemle hesaplanan kosinüs benzerliğini yazdırır:

| Çift | Tür | Kelime torbası | Gömme vektörü |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Dört `same_meaning` çiftin her birinde gömme modeli, kelime torbasından daha yüksek bir değer verdi. p05 ve p06'da anlamlar farklı olmasına rağmen kelime torbası daha yüksek bir değer verdi. p07 ve p08'e dikkatlice bakın: gömme modeli, “anlamı” *paylaşmayan* diye etiketlediğimiz bir çift olan p07'ye 0,964 puan verdi; bu yüksek bir değer. Bu, saklamak yerine incelenmesi gereken bir sonuçtur: dosyayı açın `pairs.json` ve çiftin mi, bizim etiketimizin mi, yoksa modelin mi hatalı olduğuna karar verin. Ayrıca farklı modellerin kosinüs değerlerinin farklı ölçeklerde olduğunu unutmayın; dolayısıyla bir modeldeki 0,6, diğerindeki 0,6 ile aynı anlama gelmez.

## 4. Adım: Bir Hatayı Elle İnceleyin

Çalıştırmamızda gömme yönteminin 5 hatası vardı: q03↔q04, q06, q08 ve q10. Örneğin q03 (“Aşırı uyum ile yetersiz uyum arasındaki fark nedir?”, doğru etiket `concept`) için en yakın komşu olarak q04'ü buldu (“Bazı grupları yeterince temsil etmeyen bir eğitim kümesi nasıl adaletsiz sonuçlara yol açabilir?”, doğru etiket `ethics`) ; kosinüs değeri 0,581'di ve q04 de q03'ü en yakın komşusu olarak gösterdi. Her iki soru da bir modelin verilerden nasıl öğrendiğiyle ilgili, dolayısıyla bir okur etiketler konusunda farklı bir görüş ileri sürebilir.

Kendinize ait bir hatayı seçip şu üç soruyu sorun: *model* mi hatalı, *etiket* tartışmaya açık mı, yoksa *veri* yöntemin daha iyi bir komşu bulamayacağı kadar mı küçük? Her biri için bir cümle yazın. Yalnızca ilk durum bir model hatasıdır.

## Çıktıyı Okuma

* **Bir puan, paydası belirtilen bir sayımdır.** “20 üzerinden 15”, 20 sorudan 15'inin aynı etikete sahip bir en yakın komşusu olduğu anlamına gelir.
* **Her `ERR` satır** soruyu, en yakın komşusunu ve kosinüs değerini gösterir. Komşunun doğru etiketini kontrol edin.
* **Betik bilerek bir uyarıyla sona erer:** bu, küçük bir veri kümesinde yapılan tek bir çalıştırmadır ve hangi yöntemin daha iyi olduğunu göstermez.

## Alıştırmalar

1. **Söz varlığını değiştirin.** Dosyada `embedding_tools.py`öğesini bulun `tokenize` ve şu kelimeleri yok saymasını sağlayın `the`, `a`, `is`, `how` ve `i`. Çevrimdışı testleri, ardından laboratuvarı çalıştırın. Kelime torbası puanı değişti mi? Paydasını da belirterek bildirin.
2. **Yeni bir çift yazın.** şu dosyaya dokuzuncu bir çift ekleyin `pairs.json` ve kelime torbasının yanlış, gömme modelinin ise doğru yanıt vereceğini düşündüğünüz bir çift olsun. Laboratuvarı çalıştırın. Tahmininiz doğru muydu?
3. **Etiketi bozun.** Dosyayı kopyalayın `support_questions.json` yeni bir dosyaya, tartışmaya açık olduğunu düşündüğünüz bir doğru etiketi değiştirin ve şu seçeneği kullanarak çalıştırın `--questions your-file.json`. Puan nasıl değişti ve 20 öğelik bir kümedeki puan hakkında bu size ne anlatıyor?
4. **Şunu kullanın `--limit`.** şununla çalıştırın `--limit 10`. 10 üzerinden alınan bir puan neden 20 üzerinden alınan bir puanla karşılaştırılamaz?
5. **Diğer modeli deneyin.** 5773 MB disk alanınız varsa şunu çalıştırın `--list` ve ardından 8b takma adını şu seçeneği kullanarak çalıştırın `--consent-download`. Hata *türlerini* karşılaştırın. Bir modelin vektörünü asla başka bir modelin vektörüyle karşılaştırmayın.

## Dürüst Sınırlamalar

* **20 soru, bir kıyaslama testi için çok azdır.** Bir doğru yanıt fazla ya da eksik olması, puanı 5 yüzde puanı değiştirir. Soruları, etiketleri belirleyen yazarlar yazdı.
* **Tek bir çalıştırma, hangi yöntemin daha iyi olduğu konusunda hiçbir şeyi kanıtlamaz.** Sonuç bu model, bu veri ve bu bilgisayar için geçerlidir.
* **Buradaki kelime torbası, mümkün olan en basit temel yöntemdir.** Daha iyi bir temel yöntem (örneğin, nadir kelimelere ağırlık veren bir yöntem) daha iyi sonuç verebilir; biz böyle bir yöntemi test etmedik.
* **Farklı modellerin vektörleri birbirleriyle** karşılaştırılamaz; çünkü sayılar farklı şeyleri ifade eder.
* **Yalnızca uydurma veriler.** Gerçek öğrencilerin mesajlarını veya gizli herhangi bir şeyi, hakkınız yoksa bir modele yapıştırmayın. Betik metni gömmek için ağ çağrısı kullanmadığından istemler bilgisayarınızda kalır. Modeli indirmek ağ bağlantısı gerektirir ve SDK kendi bileşenleri için yine de ağa bağlanabilir. Ağ trafiğini incelemedik.
* **Lisansı kontrol edin.** Laboratuvar yalnızca meta verilerinde `apache-2.0` veya `mit`. Meta veriler yayıncının beyanıdır.

## Maliyet ve Güvenlik

| Öğe | Beklentiler |
|---|---|
| Maliyet | yok. Hesap, anahtar veya barındırılan hizmet gerekmez |
| İndirme | bir kez, yaklaşık 495 MB `qwen3-embedding-0.6b` (bizim çalıştırmamızda diskte yaklaşık 511 MB) |
| Bellek | bizim çalıştırmamızda en yüksek kullanım yaklaşık 1,6 GB |
| CPU süresi | dört çalıştırmamızda 36 cümleyi gömmek 32 ila 53 saniye sürdü |
| Modelin saklandığı yer | laboratuvarın adını taşıyan bir önbellek klasöründe: `.ai-for-beginners-x4` belirtmediğinizde kullanıcı klasörünüzde `--cache-dir` |
| Silme | onu kullanan programları kapatın, ardından bu klasörü silin. Windows'ta (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. macOS veya Linux'ta: `rm -rf ~/.ai-for-beginners-x4`. Önce yolu kontrol edin; silme işlemi geri alınamaz |

## Sorun Giderme

| Gördüğünüz durum | Nedeni | Yapılması gereken |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ya da pip şu çıktıyı verir `Ignoring foundry-local-sdk: markers ...` | Python sürümünüz, SDK'nın desteklediğinden daha yeni | Python 3.11 ile bir sanal ortam oluşturup yeniden yükleyin |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Betiği çalıştıran ortamda SDK yok | Gereksinimleri bu ortama yükleyin |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Takma ad yanlış yazılmış veya kataloğunuzda listelenmiyor | Çalıştırın `--list` ve katalogdan bir takma ad kopyalayın. Hiçbir şey indirilmedi |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Bu bir onay adımıdır, hata değildir | Şunu kabul edin: `--consent-download` |
| `cached: False` modeli zaten indirmiş olsanız bile | SDK farklı bir klasörde arama yaptı | Ekleyin `--cache-dir <folder with your downloaded models>` |
| Çalıştırma bir dakika veya daha uzun sürüyor | CPU'da gömme işlemi yavaştır; bilgisayar yoğun kullanılıyorsa daha da yavaşlar | Bekleyin ve ihtiyacınız olmayan programları kapatın |
| Puanlarınız örneklerden farklı | Farklı bir SDK sürümü, model dosyaları veya donanım | Sayıları *paydalarıyla* ve hata türleriyle karşılaştırın |

## Platform Farklılıkları

Microsoft'un belgelerine göre Foundry Local Windows, macOS (Apple silicon) ve Linux'u destekler. **Bu laboratuvarı modeli CPU'da çalıştırarak Windows 11 x64 dizüstü bilgisayarda yürüttük.** macOS veya Linux'ta çalıştırmadık; GPU ya da NPU varyantlarını da kullanmadık. Laboratuvar özellikle CPU varyantını ister; böylece her öğrenci aynı türde bir çalıştırma yapar.

Microsoft Learn'deki "Generate text embeddings with Foundry Local" sayfasında, gömmeyi okumak için daha yeni görünen bir yöntem gösteriliyor (bir `embedding.dimensions` özelliği). Bu özellik sabitlenmiş SDK 2.4.1'de bulunmadığından, bu laboratuvar ham sayıları kendisi çözümler: `01_compare_embeddings.py`. Daha yeni bir SDK'ya geçerseniz çevrimdışı testleri ve laboratuvarı yeniden çalıştırın.

## Test Ettiklerimiz ve Etmediklerimiz

| Ne | Nasıl | Durum |
|---|---|---|
| Matematik, sözcük torbası, en yakın komşu, puanlama, biçimlendirme, sahte SDK ile SDK bağdaştırıcısı, onay akışı, belgeler | Çevrimdışı testler; SDK ve model olmadan: `python -W error -m unittest discover -s tests`, Windows 11 x64'te | Çalıştırıldı: Python 3.11.18, 3.12.16, 3.13.14 ve 3.14.10'da 70 test başarılı oldu |
| Gerçek model | Betik; Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: dört çalıştırma; ilkinde indirme yapıldı | Çalıştırıldı |
| `--list`, bilinmeyen takma ad ve onay dalı (boş önbellek klasörü; hiçbir şey indirilmedi) | Python 3.13.14 | Çalıştırıldı |
| 8b modeli | | **Çalıştırılmadı** |
| macOS, Linux, GPU ve NPU | | **Çalıştırılmadı** |
| SDK 2.5.0 | | **Çalıştırılmadı** |
| Bu README'deki bash komutları | | **Çalıştırılmadı** |
| Kursun bu modeldeki ön kontrol yoklamaları | Katalog kontrolleri başarılı oldu; canlı yoklamalar bir gömme modeli için geçerli değil (yukarıdaki nota bakın) | Kısmen çalıştırıldı |

## Çevrimdışı Testleri Çalıştırın

```powershell
python -W error -m unittest discover -s tests
```

Bunlar SDK veya model gerektirmez ve bir saniyeden kısa sürer.

## Sonraki Adımlar

Bunun yerine barındırılan bir modeli denemek isterseniz şuraya bakın: [Microsoft Foundry ek çalışması](../X3-Foundry/README.md). Bu yol bir Azure aboneliği gerektirir ve ücretli olabilir; bu laboratuvar buna bağlı değildir. Küçük bir sohbet modelini yerel olarak çalıştırmak için şuraya bakın: [Foundry Local ek çalışması](../X2-FoundryLocal/README.md).

## Bu Klasördeki Dosyalar

| Dosya | Açıklama |
|---|---|
| `README.md` | Bu laboratuvar |
| `01_compare_embeddings.py` | Komut satırı betiği ve Foundry Local bağdaştırıcısı |
| `embedding_tools.py` | Yardımcı kod: kosinüs, sözcük torbası, en yakın komşu, puanlama, biçimlendirme |
| `support_questions.json` | Altın etiketleriyle birlikte 20 uydurma soru (X2'dekiyle aynı dosya) |
| `pairs.json` | 8 uydurma cümle çifti |
| `requirements.txt` | Sabitlenmiş SDK |
| `tests/test_tools.py` | Yardımcı kod ve veriler için çevrimdışı testler |
| `tests/test_lab.py` | Sahte SDK ile betiğin çevrimdışı testleri |
| `tests/test_docs.py` | Bu README ile kodun eşzamanlı kalmasını sağlayan çevrimdışı testler |

## Kaynaklar

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Ders 14: Gömme](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->