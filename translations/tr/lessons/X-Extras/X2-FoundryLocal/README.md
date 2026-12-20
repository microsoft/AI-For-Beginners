# Foundry Local ile Kendi Bilgisayarınızda Küçük Bir Dil Modeli Çalıştırın

Hoş geldiniz! Bu isteğe bağlı ek bölüm, bir **dil modelini** (metni okuyup metin yazan bir program) tamamen **kendi bilgisayarınızda**. çalıştırmayı gösterir. Gerekli adımlar için hesap, anahtar veya ödeme gerekmez; siz onay vermeden hiçbir model indirilmez.

Modele iki küçük görev vereceksiniz. İlk olarak, uydurma 20 ders desteği sorusunu beş etikete ayıracak ve siz **puanlayacaksınız** yanıtlarını basit Python kurallarıyla. İkinci olarak, bir soruyu yanıtlarken küçük, salt okunur bir arama işlevine sorarak (bir **araç**) kullanacak: hangi dersin hangi konuyu ele aldığını öğrenecek. Çok küçük bir model bolca hata yapar; bu dersin amacı da budur: hataları ölçecek, bazılarını elle inceleyecek ve modele ne ölçüde güvenebileceğinize karar vereceksiniz.

Diğer derslerin hiçbiri buna bağlı değildir; bu yüzden isterseniz şimdilik atlayıp dilediğiniz zaman geri dönebilirsiniz.

## Neler Öğreneceksiniz

* Foundry Local'ın ne olduğunu ve Python SDK'sıyla bir modelin nasıl çalıştırılacağını
* Bir model hakkındaki bilgilerin nasıl görüleceğini (boyut, lisans, cihaz) *önce* modeli indirmeyi kabul etmeden
* Tek bir sohbet mesajının nasıl gönderileceğini; yanıtın, belirteç sayılarının ve zamanlamanın nasıl okunacağını
* Bir modelin etiketlenmiş 20 soru üzerinde nasıl puanlanacağını ve puanda neden bir *paydanın* (olması gerektiğini: yalnızca yüzde değil, "20 soruda 6 doğru")
* Yanlış bir yanıtın elle nasıl inceleneceğini ve bunun model hatası mı, tartışmaya açık bir etiket mi yoksa puanlayıcı sorunu mu olduğuna nasıl karar verileceğini
* Bir modelin aracı güvenli biçimde nasıl çağırabileceğini: bağımsız değişkenleri denetlemek, salt okunur bir işlevi çalıştırmak ve sonucu geri göndermek

## Foundry Local Nedir?

**Foundry Local** Microsoft'un yapay zekâ modellerini kendi cihazınızda çalıştırmaya yönelik bir çalışma zamanıdır. Bir Python **SDK'sı** (yazılım geliştirme kiti: kodunuzun bunu kullanmasını sağlayan bir paket)ve günlük bilgisayarlar için hazırlanmış modeller kataloğu sunar; CPU'yu yedek seçenek olarak kullanarak donanımınızdan otomatik biçimde yararlanır. Her modelin çeşitli *varyantları*. Varyant, bir modelin belirli bir donanım türü için oluşturulmuş bir sürümüdür: işlemci (CPU)grafik kartı (GPU) veya nöral işlem birimi (NPU). Bu derste her zaman CPU varyantı istenir; böylece tüm öğrenciler aynı türde bir çalıştırma yapar.

SDK ile model **kendi Python programınızın içinde**, çalışır; dolayısıyla ayrı bir sunucu başlatmanız gerekmez. Foundry Local'ın ayrıca bir komut satırı aracı (hâlâ önizleme aşamasında) ve isteğe bağlı bir yerel web sunucusu vardır. Bu derste ikisi de kullanılmaz.

Gizli mi? Microsoft'un belgelerine göre istemler ve yanıtlar cihazda işlenir; Foundry Local modelleri ve bileşenleri indirmek, ayrıca isteğe bağlı tanılama işlemleri için yine de ağı kullanabilir. Azure aboneliği gerekmez. Yerel çalıştırma metninizi bilgisayarınızda tutar; ancak bu, modelin doğru veya zararsız olduğu anlamına gelmez. Bu nedenle modeli gerçek bir şey üzerinde kullanmadan önce Sorumlu Kullanım bölümünü okuyun.

Bu derste kullanılan birkaç terim:

| Terim | Buradaki anlamı |
|---|---|
| model | metninizi yanıta dönüştüren büyük sayı dosyası |
| takma ad | katalogdaki bir modelin kısa adı; örneğin `qwen2.5-0.5b` (şu `0.5b` yaklaşık yarım milyar ayarlanabilir sayı anlamına gelir; barındırılan sohbet hizmetlerinin arkasındaki modellerle karşılaştırıldığında çok küçüktür) |
| belirteç | kabaca kısa bir sözcük ya da sözcüğün bir parçası olan küçük bir metin birimi |
| doğru etiket | doğru olduğuna karar verdiğimiz yanıt *önce* herhangi bir model soruyu görmeden |
| payda | bir puanın üzerinden verildiği toplam sayı: "20 soruda 6 doğru" ifadesinde payda 20'dir |
| araç | modelin kodunuzdan çalıştırmasını *isteyebileceği* normal bir işlev |

## Başlamadan Önce

| Gerekenler | Ayrıntılar |
|---|---|
| Python | sabitlenmiş SDK'nın belirttiği aralık olan 3.11–3.14. Dersi gerçek modelle Python 3.13.14'te, birim testlerini ise aralıktaki tüm sürümlerde çalıştırdık (bkz. [Neleri Test Ettik, Neleri Etmedik](#what-we-tested-and-what-we-did-not)) |
| Disk alanı | Python paketleri için yaklaşık 300 MB; ayrıca indirmeyi kabul ettikten sonra test ettiğimiz model için 822 MB |
| Bellek | çalıştırmalarımızda betik en yüksek noktada yaklaşık 1,6 GB kullandı |
| Süre | birkaç dakika ayırın. Çalıştırmalarımızda SDK'nın başlaması 20–36 saniye, dersin tamamlanması ise 97 saniye sürdü (en hızlı betik çalıştırmamız) ile 213 saniye (not defteri çalıştırması) yoğun bir bilgisayarda |
| Hesap, anahtar veya ödeme | hiçbiri |
| Test edildiği ortam | Modelin CPU'da çalıştığı Windows 11 x64 dizüstü bilgisayar (bkz. Platform Farklılıkları) |

Kurs için Python'ı henüz kurmadıysanız şu yönergeyle başlayın: [Kodu çalıştırma](../../0-course-setup/how-to-run.md).

## Kurulum

Bu klasörde bir terminal açın (`lessons/X-Extras/X2-FoundryLocal`) ve bir **sanal ortam**. oluşturun. Bu, paketlerin bulunduğu özel bir klasördür; böylece bu ders diğer Python ortamlarınızı değiştirmez.

Windows'ta (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

macOS veya Linux'ta (yalnızca Windows komutlarını test ettik):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` 3.11 ile 3.14 arasında bir sürüm yazdırmalıdır. Bunun yerine kursun conda ortamını kullanıyorsanız önce `python --version` komutunu orada çalıştırın; bu SDK daha eski veya daha yeni sürümlere kurulmaz. `pip install -r requirements.txt` ardından SDK'yı ve ihtiyaç duyduğu bileşenleri kurar; gereken tek kurulum adımı budur. Foundry Local komut satırı aracını kurmanız gerekmez.

Betiğin başka bir şeye ihtiyacı yoktur. Yeni bir sanal ortamdan **not defterini** çalıştırmak için bu ortamda bir not defteri çekirdeği de gerekir: `pip install ipykernel` komutunu orada çalıştırın (not defterini şu sürümle çalıştırdık: `ipykernel` 7.4.0); isterseniz bunu zaten içeren kursun conda ortamını da kullanabilirsiniz.

### SDK'nın Bu Belirli Sürümü Neden Kullanılıyor?

`requirements.txt` tek bir satır içerir: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** bilerek tek bir sürümü sabitler. Denetimlerimizden geçen en yeni sürümü seçtik; bu, mevcut en yeni sürüm değildir: 2026-12-11 tarihinde kullandığımız paket dizinindeki en yeni sürüm 2.5.0'dı. Bu klasörün parçası olmayan küçük bir araç testinde (önce bir hava durumu aracı, ardından araç sonucunu geri gönderen ikinci bir istek)için 2.4.1 sonucu yanıtında kullandı; 2.5.0 ise aynı araç çağrısını yapıp ardından "Üzgünüm, bu isteğe yardımcı olamam." yanıtını verdi. Bu testi 2026-12-11 tarihinde hem 2.4.1 hem de 2.5.0 ile çalıştırdık. 2.2.1, 2.3.0, 2.3.1 ve 2.4.0 sürümlerine yönelik önceki denetimlerde de doğru yanıt alınmıştı; bunları yeniden denemedik. 2.5.0'da normal sohbet çalıştı. Testte çok küçük bir model kullanıldığından daha büyük modellerin etkilenip etkilenmediğini söyleyemeyiz; ayrıca bu dersin kendi betiğini 2.5.0'da çalıştırmadık. 2.4.1 sürümünü sabitliyoruz. Daha yeni bir SDK kullanmak isterseniz, ona güvenmeden önce birim testlerini ve araç adımını yeniden çalıştırın.
* **`; python_version < "3.15"`** bir *işaretçidir*. . SDK'nın kendi üst verileri Python 3.11–3.14 desteği belirttiğinden, pip'e bu satırı yalnızca Python 3.15'ten eski sürümlerde kullanmasını söyler. Python 3.15'te pip `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` mesajını yazdırır ve hiçbir şey kurmaz; ardından betik anlaşılır bir iletiyle durur (bkz. Sorun Giderme).
* Paketin adı **`foundry-local-sdk`**. adında bir paket `foundry-local` (ön eki olmadan `-sdk`) bu SDK değildir; bu nedenle onu kurmayın.

### Kurulumu Denetleme (Hiçbir Model İndirilmez)

```powershell
python foundry_local_labeller.py --list
```

Bu işlem Foundry Local'ı başlatır, bu derste kullanılabilecek modelleri yazdırır ve hiçbir model indirmez. Çalıştırmalarımızda ilk başlatma 20–36 saniye sürdü. Liste bilerek sınırlıdır: Bir modelin lisansının `apache-2.0` veya `mit`olduğu belirtilmeli, CPU varyantı bulunmalı ve sohbet ya da kodlama için bir metin modeli olmalıdır.

*2026-12-11 tarihli örnek çalıştırma: Windows 11 x64 dizüstü bilgisayar, Python 3.13.14, SDK 2.4.1 (alıntı: gerçek çıktının üç satırı `--list` komutundan; diğer satırlar çıkarılmıştır):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Her satırda takma ad, indirme boyutu, SDK'nın modeli aradığı klasörde bulup bulmadığı (`downloaded`)ve katalogda modelin araç çağrısını desteklediğinin belirtilip belirtilmediği gösterilir. Son bilgi yayıncının iddiasıdır, kanıt değildir; bu nedenle ders, "Modelin Araç Çağırmasına İzin Verme" bölümünde gerçek bir gidiş-dönüşle bunu sınar. Yalnızca `qwen2.5-0.5b`test ettik. Diğer satırlar, kendi kataloğunuzda neler bulunduğunu görebilmeniz için gösterilmiştir.

Burada `downloaded=no` model zaten bilgisayarda olmasına rağmen bu mesaj yazdırıldı; çünkü betiğe modellerin konumunu söylememiştik. Bunun nedenini "İndirmeden Önce İnceleyin" ve Sorun Giderme bölümleri açıklıyor.

## İndirmeden Önce İnceleyin

Model büyük bir dosyadır; bu nedenle ders onu sizden habersiz asla indirmemelidir. Bu ders bunu hiçbir zaman yapmaz. Model bulunamadığında betik önce bilgileri yazdırıp durur; yalnızca şunu eklerseniz indirir: `--consent-download` (not defterinde; eğer şunu `I_CONSENT_TO_DOWNLOAD` olarak değiştirirseniz `True`).

| Durum | Ne olur |
|---|---|
| Model zaten bilgisayarınızda | İndirilecek bir şey yoktur ve ders devam eder |
| Model bilgisayarınızda yok ve indirmeyi kabul etmediniz | Betik bilgileri yazdırır, hiçbir şeyin indirilmediğini söyler ve 2 çıkış koduyla durur |
| Model bilgisayarınızda yok ve şunu eklediniz `--consent-download` | Betik modeli indirir, her yüzde 10'da bir satır yazdırır ve devam eder |

Bilgiler; takma ad, tam varyant, cihaz, indirme boyutu, lisans ve dosyaların saklanacağı klasördür. SDK'nın varsayılan model klasörünün boş olduğu bir bilgisayarda gördüklerimiz şöyleydi:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*2026-12-11 tarihli örnek çalıştırma: Windows 11 x64 dizüstü bilgisayar, Python 3.13.14, SDK 2.4.1, takma ad qwen2.5-0.5b (gerçek çıktı, çıkış kodu 2, hiçbir şey indirilmedi):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Kabul etmeden önce bu bilgileri okuyun. Yeterli disk alanınız olduğundan ve kullanmayı uygun bulduğunuz bir bağlantınız bulunduğundan emin olun; modelin lisansını okuyun. Listelenen lisans yayıncının iddiasıdır; bu modeli temel alarak herhangi bir şey geliştirmeden önce gerçek lisansı okuyun. Kabul etmek için:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Model zaten kullandığımız bilgisayarda bulunduğundan indirme işlemini çalıştırmadık; dolayısıyla gösterilecek gerçek bir indirme çıktısı yok. Karar mantığı, sahte bir model kullanan birim testlerinde ele alınmıştır.

Foundry Local komut satırı aracıyla modelleri zaten indirdiyseniz SDK, aracın kullandığından farklı bir klasörde arama yapabilir. Bizim bilgisayarımızda öyle oldu: SDK, `cached: False` şunu ekleyene kadar `--cache-dir <folder with your downloaded models>`dedi. Komut satırı aracının `foundry cache location` klasörünü gösterir.

## ✍️ Örnek: [Foundry Local ile Soruları Etiketleme ve Araç Çağırma](X2-FoundryLocal.ipynb)

Şu dosyayı açın: [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) not defterini açıp hücreleri sırayla çalıştırın. Çekirdek olarak (Python ortamını) şunu çalıştırdığınız ortamda seçin: `pip install -r requirements.txt`. Not defteri her adımı ilerledikçe açıklar ve sonuçlarınızı karşılaştırabilmeniz için gerçek bir çalıştırmanın çıktısını içerir. Şunu değiştirmediğiniz sürece model indirilmez: `I_CONSENT_TO_DOWNLOAD`.

Terminali mi tercih ediyorsunuz? Aynı dersi bu klasörden betik olarak çalıştırın:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Seçenek | İşlevi |
|---|---|
| `--alias` | Kullanılacak model takma adı. Zorunludur ve varsayılanı yoktur. `qwen2.5-0.5b` kullandığımız takma ad *test ettiğimiz*, öneri değildir |
| `--list` | Bu derste kullanılabilecek modelleri listeler ve ardından durur |
| `--cache-dir` | İndirdiğiniz modelleri içeren klasör. SDK'nın varsayılan klasörünü kullanmak için bu seçeneği belirtmeyin |
| `--consent-download` | Model bilgisayarınızda yoksa indirilmesini kabul eder |
| `--system-prompt-file` | Yerleşik istem yerine bir metin dosyasından kendi sistem isteminizi kullanır |
| `--limit N` | Yalnızca ilk N soruyu kullanır. Bu durumda puanlamada payda olarak N kullanılır |
| `--skip-tool` | Araçla gidiş-dönüş adımını atlar |
| `--results-json` | Ham yanıtları, süreleri ve puanı bir JSON dosyasına yazar |
| `--questions` | Etiketli başka bir soru dosyası kullanır |

Betik, tamamlandığında 0, bir şey başarısız olduğunda 1 ve atladığında 2 çıkış koduyla sonlanır (örneğin katalogda bulunmayan bir takma ad ya da indirilmemiş bir model ve izin verilmemiş olması).

`qwen2.5-0.5b` eski bir aileye ait çok küçük bir modeldir. Daha yeni, küçük bir model daha iyi sonuç verebilir; ancak başka bir model denemedik ve her yeni model için ayrıca indirme kararı ve kontroller gerekir.

Aşağıdaki çıktılar, betiği ve not defterini çalıştırdığımızda elde edildi. Hepsi gerçek çıktıdır; yalnızca “alıntı” olarak belirtilen bölümler düzenlenmiştir.

> **11.12.2026 tarihli örnek çalıştırma, Windows 11 x64 dizüstü bilgisayar (Intel Core Ultra 9 285H, 63 GB bellek; model CPU üzerinde çalıştı; bilgisayar diğer programlarla paylaşılıyordu ve o sırada yoğundu), Python 3.13.14, `foundry-local-sdk` 2.4.1, takma ad `qwen2.5-0.5b`.** Model bu bilgisayarda zaten vardı ve biz onu `--cache-dir` gösterecek şekilde ayarladık. Sizin süreleriniz farklı olacaktır.

## Tek Bir Sohbet Tamamlama İşlemi

Bir **sohbet tamamlama işlemi** bir soru ve bir yanıttan oluşur. Betik modeli belleğe yükler (not defteri çalıştırmasında 9,2 saniye) ve ondan bir algılayıcıyı tek cümleyle açıklamasını ister; yanıtı da 80 token ile sınırlar, böylece yavaş bir bilgisayar uzun bir deneme için beklemek zorunda kalmaz.

*11.12.2026 tarihli örnek çalıştırma, SDK 2.4.1, takma ad `qwen2.5-0.5b` (betik çalıştırması, alıntı):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Dikkat edilmesi gerekenler:

* Yanıt bir cümlenin ortasında kesiliyor. `finish: length` 80 tokenlık sınırın yanıtı bitirdiğini, modelin bitirmediğini gösterir. `finish: stop` modelin kendi kendine tamamladığı anlamına gelirdi.
* Bir *tek* cümle istedik ama birkaç cümle aldık. Küçük modeller uzunluk yönergelerini sık sık görmezden gelir.
* Akıcı olmak, doğru olmakla aynı şey değildir. “İkili sınıflandırma” iki sınıf anlamına gelirken yanıt “iki veya daha fazla grup” diyor. Akıcı bir metin hatayı gizleyebilir; bu yüzden dersin geri kalanında yanıtları okunuşlarına güvenmek yerine puanlıyoruz.
* Sıcaklık 0; bu, modelin her zaman olasılığı en yüksek sonraki tokenı seçtiği anlamına gelir. Dolayısıyla aynı soru aynı yanıtı vermelidir. Bu da sonuçları *tekrarlanabilir*. kılar; doğru oldukları anlamına gelmez.

## Soruları Etiketleme ve Yanıtları Puanlama

`support_questions.json` 20 tane **uydurulmuş** bir öğrencinin bu derse yöneltebileceği sorudan oluşur; gerçek öğrenci verisi kullanılmamıştır. Her sorunun bir doğru etiketi vardır. Beş etiket bulunur (`setup`, `notebook`, `concept`, `ethics` ve `other`) her etiket için dört soru vardır. Her zaman *aynı* etiketi tahmin eden bir program 20 sorudan 4'ünü doğru bilirdi; rastgele tahmin de ortalama olarak aynı sonucu verirdi (beşte bir). Modelin herhangi bir işe yaradığını göstermek için bu sonucu geçmesi gerekir.

Bu **sistem istemi** modelin her sorudan önce okuduğu yönergedir. Yerleşik istem şöyledir:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Her soru modele şu şekilde gönderilir: `Question: <the question>` ardından `Label:`, yeni bir sohbet oturumunda; böylece hiçbir soru diğerini görmez. Her yanıt en fazla 16 tokenla sınırlıdır.

Modeller her zaman tek ve temiz bir sözcükle yanıt vermez; bu yüzden puanlayıcı katı ve basittir. `normalise_answer` başındaki ve sonundaki boşlukları kaldırır, yanıtı küçük harfe çevirir ve **başındaki kesintisiz harf dizisini**. Böylece `Setup.` ve `**Setup**` şuna dönüşür: `setup`, ayrıca `I think this is about ethics` şuna dönüşür: `i`, ki bu bir etiket değildir. Boş ya da beş etiketten biri olmayan bir yanıt **geçersiz**. sayılır. Yanlıştır ve toplam 20 yanıt içinde yine de sayılır. Bu kurala katılmayabilirsiniz. Bu, bizim *yazdığımız* bir kuraldır; başka bir kural farklı bir puan verirdi.

`score_labels` normalleştirilmiş yanıtları doğru etiketlerle karşılaştırır. Doğru yanıt sayısını ve toplamı (paydayı), geçersiz yanıt sayısını ve bir **karmaşıklık tablosunu**: döndürür. Her doğru etiket için bir satır, her yanıt için bir sütun vardır; doğru yanıtlar köşegende yer alır. Yüzde yazdırmaz, çünkü 20 sorunun yüzdesi olduğundan daha kesin görünür.

*11.12.2026 tarihli örnek çalıştırma, SDK 2.4.1, takma ad `qwen2.5-0.5b` (yerleşik istemle betik çalıştırması, alıntı):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Şöyle okuyabilirsiniz:

* Model **20 sorudan 6'sını** doğru yanıtladı; tek bir etiketi her zaman tahmin etseydi 20 sorudan 4'ünü bilirdi. İki soru daha iyi sonuç almak **iyi bir sınıflandırıcıya dair** kanıt değildir; ayrıca yalnızca 20 soruyla bir ya da iki yanıt sonucu değiştirebilir.
* Model **hiçbir zaman** yanıt olarak `concept` ya da `other`demedi. Şu yanıtları verdi: `notebook` 8 kez ve `ethics` 7 kez; yani 20 yanıtın 15'inde yalnızca bu iki sözcük kullanıldı.
* 20 yanıttan 3'ü **geçersizdi**: `activation`, `convolutions` ve `language` etiket değil, sorudan alınmış sözcüklerdir.
* Yanıtlar kısa (20 yanıtın tamamı için 37 tamamlama tokenı)olsa da yönergeler ve soru her çağrıda yeniden gönderilir. 2636 istem tokenı da buradan gelir.
* Süreler, yoğun ve paylaşılan bir bilgisayarda ölçüldü. Aynı 20 soru bu betik çalıştırmasında 70,21 saniye, not defteri çalıştırmasında 84,74 saniye sürdü; not defteri de aynı 20 ham yanıtı verdi.

### Bir İstem Değişikliğini Dürüstçe Değerlendirme

İlk çalıştırmadan sonra istemde **tek bir** değişiklik denedik: son satır `Reply with the label only: one lowercase word and nothing else.`, şu şekilde değiştirildi: `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Yaptığımız tüm çalıştırmalar şunlar:

| Çalıştırma (betik ya da not defteri) | İstem | Doğru | Geçersiz | 20 çağrının süresi |
|---|---|---|---|---|
| Betik | Yerleşik | 20 sorudan 6'sı | 20 sorudan 3'ü | 70,21 sn |
| Not defteri | Yerleşik | 20 sorudan 6'sı | 20 sorudan 3'ü | 84,74 sn |
| Betik | Son satır değiştirildi | 20 sorudan 7'si | 20 sorudan 4'ü | 47,83 sn |

* Değiştirilen satır **20 yanıttan 15'ini** (değiştirdi; normalleştirme sonrasında yalnızca 5 yanıt aynı kaldı), ancak puan bir soru kadar arttı (20 soruda 6'dan 7'ye) ve geçersiz yanıt sayısı 3'ten 4'e çıktı. 20 soruda puanı bir soru kadar artıran bir değişiklik ilerleme değil, gürültüdür.
* Modelin kör noktası değişti. Yerleşik istemle `concept` ya da `other`yanıtını hiç vermedi. Değiştirilen satırla `setup` ya da `notebook`.
* yanıtını hiç vermedi. *Bu 20 sorudaki model hatalarını* okuduktan sonra **istem metnini düzenledik; dolayısıyla 20 soruda 7 doğru sonucu, değiştirilen istemin yeni sorulardaki performansını** adil biçimde tahmin etmez. Soruların ve istemin yazarları da aynı. Tüm bu sayıları bir kıyaslama testi olarak değil, sınıf içi bir alıştırma olarak değerlendirin.

## Bir Hatayı Elle İnceleme

Bir puan, bir yanıtın *neden* yanlış olduğunu göstermez; bu nedenle betik etiketleme işlemini doğru saymadığı her soruyu ham yanıtıyla birlikte listeleyerek bitirir (yukarıdaki çalıştırmada 20 sorudan 14'ünü). Şimdi birkaçını kendiniz okuyun. Aşağıda adım adım incelenmiş bir örnek var.

*11.12.2026 tarihli örnek çalıştırma, SDK 2.4.1, takma ad `qwen2.5-0.5b` (betik çalıştırması, alıntı: 14 girdiden 2'si):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17'nin adım adım incelemesi**

1. **Soruyu okuyun.** Belirli bir ders not defterini ve içindeki bir hücreyi adlandırıyor. İstem, `notebook` ifadesinin “belirli bir ders not defterini çalıştırmayla ilgili bir sorun ya da soru” anlamına geldiğini söylüyor; bu nedenle doğru etiket istemdeki tanıma uyuyor.
2. **İstemdeki diğer tanımları okuyun.** `setup` ifadesi “yazılım, ortam, çekirdek, donanım veya bulut çalışma alanlarını kurma ya da yapılandırma” demektir. Tanımda *çekirdekler*, yer alıyor; görseller yüklenirken sürekli yeniden başlayan bir çekirdeğin nedeni bellek sorunu, yani donanımla ilgili bir konu olabilir. İstem her iki yönde de işaret ediyor.
3. **Bir sonuca varın.** Bu, **tartışmaya açık bir doğru etiket** ve örtüşen etiket tanımları örneğidir. Açık bir model hatası değildir: başka bir okuyucu makul biçimde `setup`.
4. **seçebilir..** Ne yapacağınıza karar verin *Yazılı olduğu haliyle doğru etiketi koruyun. Modelin yanıtını gördükten sonra etiketi değiştirmek, puanı yanlış bir nedenle artırır. Bir etiketi ya da tanımı değiştirmek istiyorsanız, bunu* çalıştırmadan önce

**yapın ve ardından 20 sorunun tamamını yeniden puanlayın..** Her hata bunun gibi değildir `ethics`yanıtını almış olan q03'ü, “Aşırı öğrenme ile yetersiz öğrenme arasındaki fark nedir?”, okuyun `ethics` . Bu sorunun hiçbir makul yorumu yanıtı doğru yapmaz; dolayısıyla bu, açık bir model hatasıdır. Hataları türlerine göre ayırmak tek başına puandan daha fazla bilgi verir. q17'nin doğru etiketi `setup`olsaydı, ilk çalıştırmanın puanı 6 yerine 20 sorudan 7 olurdu: tartışmaya açık tek bir etiket puanı bir tam soru kadar değiştirebilir; bu da 20 sorunun ne kadar az bilgi verebildiğini gösterir.

## Modele Bir Araç Çağırttırma

Bir **araç** (aynı zamanda bir *işlev çağrısı*) olarak da adlandırılan, modelin kodunuzdan çalıştırmasını isteyebileceği sıradan bir Python işlevidir. Model hiçbir şeyi kendi başına çalıştırmaz: bir araç adı ve bazı bağımsız değişkenler yazar; **çalıştırıp çalıştırmamaya kodunuz karar verir.** Bu dersteki araç `lookup_lesson(topic)`şeklindedir. Bilerek küçük ve güvenli tutulmuştur: yalnızca içine yazılmış bir tabloyu okur `foundry_local_labeller.py`, hiçbir dosyayı açmaz, ağ kullanmaz ve bir dersin başlığını ve yolunu ya da bir hata mesajını döndürür. `error`.

İstek-yanıt döngüsü dört adımdan oluşur:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Modelden gelen bağımsız değişkenlere asla güvenmeyin.** Bunlar metin olarak gelir; metin boş, çok uzun, yanlış türde ya da JSON bile olmayabilir. `run_tool_call` araç adını ve bağımsız değişkenleri *arama çalışmadan önce* denetler: tam olarak bir anahtar, `topic`1 ila 60 karakterden oluşan bir metin değeridir. Bu çağrıları biz uydurduk (model çıktısı değiller):

*11.12.2026 tarihli örnek çalıştırma, SDK 2.4.1 (not defteri çalıştırması; bu blokta model kullanılmıyor):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Şimdi modelle gerçek istek-yanıt döngüsünü görelim. İlk adımı *zorunlu kılıyoruz* ile `ToolChoice.REQUIRED`; böylece demo her zaman bir araç çağrısı gösteriyor.

*11.12.2026 tarihli örnek çalıştırma, SDK 2.4.1, takma ad `qwen2.5-0.5b` (betik çalıştırması):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Dikkat edilmesi gerekenler:

* **İstek-yanıt döngüsü çalıştı.** Model `{"topic":"perceptron"}`yazdı; kodumuz bunu denetledi, aramayı yaptı ve sonucu geri gönderdi. İlk adımı zorunlu kıldığımız için bu çalıştırma, modelin aracı kendi isteğiyle kullanmayı seçip seçmeyeceğini göstermez. Bunu sınamadık.
* **Son metni araç sonucuyla karşılaştırın.** İlk cümle başlıkla eşleşiyor `Perceptron` ve klasörle `lessons/3-NeuralNetworks/03-Perceptron/` (model dosya adını atlamış `README.md`). İkinci cümle **ise** araçtan gelmedi; araç yalnızca bir başlık ve yol döndürdü. Cümleyi model ekledi ve pek bir şey söylemiyor. Bir araç sonucu, yanıtın bir bölümünü destekleyebilir ama tamamını desteklemeyebilir.
* **`True` son satırdaki ifadesi zayıf bir denetimdir.** Yalnızca yanıtın ders klasöründen ya da yolundan söz ettiğini belirtir. Yanıttaki her iddianın desteklendiğini söylemez.

## Alıştırmalar

Her alıştırmada yalnızca not defteri, betik ve bu klasör kullanılır; başka bir şey indirmeniz gerekmez.

1. **Bir hatayı elle inceleyin.** Hata listenizden *q17 olmayan* bir soru seçin. Soruyu, doğru etiketi, ham yanıtı ve kararınızı not edin: *model hatası*, *tartışmaya açık doğru etiket*, *puanlayıcı fazla katı* ya da *istem belirsiz*. “Tartışmaya açık doğru etiket” seçerseniz hangi etiketi vereceğinizi ve nedenini belirtin. Bir şablon:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Temel sonucu geçin?** Modelin puanını “her zaman tek bir etiketi tahmin et” temel sonucu olan 20 soruda 4 doğruyla karşılaştırın. Yalnızca 20 soruyla, fark anlamlı olacak kadar büyük mü? Bunu öğrenmek için neyi bulmanız gerekir?
3. **İstemi değiştirin, sonra adil biçimde kontrol edin.** Sistem istemini kendi metin dosyanıza kopyalayın, ifadeleri değiştirin ve betiği şu değerle çalıştırın `--system-prompt-file`. Denediğiniz her ifadeyi not edin. Bu 20 soruya bakarken ifadeyi ayarlarsanız yeni puan artık adil bir tahmin olmaz. 5 ila 10 **yeni** altın etiketli soru *önce* çalıştırın ve her iki puanı da paydalarıyla birlikte bildirin.
4. **Araca yeni bir kelime öğretin.** Araç henüz "neuron" kelimesini bilmiyor, bu yüzden `lookup_lesson("neuron")` hata döndürüyor. İçinde `foundry_local_labeller.py`şunları ekleyin `"neuron"` tablosundaki Perceptron girdisinin anahtar kelimelerine, `LESSONS` çağrısını yapın `lookup_lesson("neuron")` ve şimdi Perceptron dersini döndürdüğünü kontrol edin. Ardından bu klasörden birim testlerini çalıştırın: `python -m unittest discover -s tests`. Bunlar SDK veya model gerektirmez. Son olarak anahtar kelimenizi büyük harfle başlayacak şekilde değiştirin ve testleri yeniden çalıştırın. Hangi test başarısız oluyor ve arama da neden başarısız oluyor? `"Neuron"` İpucu: arama, karşılaştırmadan önce konuyu küçük harfe dönüştürüyor. (İpucu: arama, karşılaştırmadan önce konuyu küçük harfe dönüştürüyor.)

## Sorumlu Kullanım

* **Yarım milyar parametreli bir model iyi bir sınıflandırıcı değildir.** Yukarıdaki puan bunun kanıtıdır. Ayrıca bu, istemin yazarlarıyla aynı kişiler tarafından yazılmış 20 uydurma sorudan alınmış bir puandır; bu nedenle bunu bir sınıf çalışması olarak değerlendirin, kıyaslama sonucu olarak değil. Gerçek öğrenenlerin mesajları da dahil olmak üzere gerçek kişiler hakkında karar vermek için bunun gibi bir model kullanmayın.
* **Bir araç çağrısından sonra bile modelin söylediklerini kontrol edin.** "Let the Model Call a Tool" bölümündeki son metin, aracın hiç döndürmediği bir iddia içeriyor. Bir yanıtı tekrarlamadan önce onu araç sonucuyla karşılaştırın.
* **Uydurma veya rıza alınmış veriler kullanın.** Hakkınız yoksa veya metnin nereye gittiğini bilmiyorsanız, gerçek öğrenenlerin mesajlarını, kişisel verileri ya da gizli bilgileri bir modele yapıştırmayın. Yerel olarak çalıştırmak *modeli* bilgisayarınızda tutar. Ders, SDK'ya gerekli olmayan telemetriyi göndermemesini söyler; ancak ağ trafiğini incelemedik, dolayısıyla bilgisayarınızdan hiçbir şeyin çıkmadığını garanti edemeyiz. Bir modeli indirmek ağ kullanır.
* **Araçlara güvenlik önlemleri ekleyin.** Modelin gönderdiği verileri doğrulayın, yalnızca gerekli olanları açığa çıkarın, bir kişi onaylamadıkça araçları salt okunur tutun ve çalıştırılan işlemleri kaydedin. `lookup_lesson` sabit bir tabloyu okur ve başka hiçbir şey yapmaz.
* **Lisansı kontrol edin.** Ders yalnızca meta verilerinde `apache-2.0` veya `mit`yazdığı modelleri kabul eder. Meta veriler yayıncının iddiasıdır; bu nedenle bir modeli temel alarak geliştirme yapmadan önce lisansını okuyun.
* **Ölçtüklerinizi belirtin.** Bir puanı daima paydası, model, SDK sürümü ve istemle birlikte bildirin; ayrıca hataları gördükten sonra istemi değiştirip değiştirmediğinizi belirtin.

## Sorun Giderme

Yeni bir şey denerken aşağıdakilerin hepsi normaldir ve bunların hiçbiri sizin hatanız değildir.

| Gördüğünüz şey | Neden oluyor | Ne yapmalı |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ya da pip şunu yazdırır `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Python sürümünüz, SDK'nın desteklediği aralığın dışında | Python 3.11 ile yeni bir sanal ortam oluşturup yeniden yükleyin |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Kodu çalıştıran ortamda SDK yok. Bir not defterinde bu ortam terminalinizinki değil, çekirdeğin ortamıdır | Gereksinimleri o ortama yükleyin ve çekirdeği yeniden başlatın |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Takma ad yanlış yazılmıştır veya kataloğunuzda listelenmiyordur | Çalıştırın `--list` ve listeden bir takma adı kopyalayın. Hiçbir model indirilmedi |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Bu bir izin adımıdır, hata değildir | Şunu kabul edin: `--consent-download`, ya da sonraki satırı okuyun |
| `cached: False` veya `downloaded=no`, ancak modeli zaten indirmişsinizdir | SDK, modelin bulunduğu klasörden farklı bir klasöre baktı | Ekleyin `--cache-dir <folder with your downloaded models>` (not defterine, ayarlayın `CACHE_DIR`) |
| Şunu değiştirdiniz: `CACHE_DIR` not defterinde, ancak hiçbir şey değişmedi | SDK bu çekirdekte zaten çalışıyor ve ilk ayarını kullanmaya devam ediyor | Çekirdeği yeniden başlatın ve hücreleri en baştan yeniden çalıştırın |
| İlk başlatma yavaş veya çalıştırmanın tamamlanması dakikalar sürüyor | Çalıştırmalarımızda SDK'nın başlatılması 20 ila 36 saniye sürdü; yoğun bir bilgisayar daha yavaştır | Bekleyin ve ihtiyacınız olmayan programları kapatın. Çalıştırmalarımızda betik, en yüksek kullanımda yaklaşık 1,6 GB bellek kullandı |
| Bir yanıt cümlenin ortasında kesiliyor ve şunu gösteriyor: `finish: length` | Belirteç sınırına ulaşıldı | Yükseltin `max_output_tokens`, ya da etiketleme adımının bilerek yaptığı gibi yanıtı olduğu haliyle kabul edin |
| Puanlarınız buradaki örneklerden farklı | Başka bir SDK sürümü, model dosyaları, donanım veya istem farklı yanıtlar üretir | Sayıları *paydalarıyla birlikte*, karşılaştırın; tam puanı değil, hata türlerini karşılaştırın |
| SDK'yı kendiniz yükselttikten sonra araç adımı "I'm sorry, but I can't assist with that request." yanıtını veriyor. | Küçük bir araç testinde SDK 2.5.0'da gördüğümüz durum buydu ("Why This Exact Version of the SDK?" bölümüne bakın) | Sabitlenmiş sürüme geri dönün veya yenisine güvenmeden önce araç adımını ve birim testlerini yeniden çalıştırın |
| Araç adımı şu ifadeyi içeren bir hatayla duruyor: `multi-call assistant turn` (betik şunu yazdırıyor `FAILED: FoundryLocalException: ...`) | Model tek bir yanıtta iki araç çağrısı istedi, ancak `ask_with_tool` yalnızca ilk çağrı için sonuç gönderiyor ve SDK her çağrı için bir sonuç bekliyor. Bu dersin üç çalıştırmasında bunu görmedik (iki betik çalıştırması ve bir not defteri çalıştırması) | Adımı şununla atlayın: `--skip-tool`, ya da değiştirin `ask_with_tool` her çağrıya yanıt verecek şekilde: her çağrı kimliği için bir `ToolResultItem` ve hepsini aynı takip isteğinde gönderin |

## Platform Farklılıkları

Microsoft belgelerine göre Foundry Local; Windows, macOS (Apple silicon) ve Linux'u destekler. **Bu dersi Windows 11 x64 işletim sistemli bir dizüstü bilgisayarda, modeli CPU üzerinde çalıştırarak yaptık.** Dizüstü bilgisayarda ayrıca grafik işlemciler (GPU'lar) ve bir sinirsel işlem birimi (NPU)de bulunuyor; ancak bunları kullanmadık. macOS veya Linux'ta çalıştırmadığımız için sabitlenmiş SDK'nın bu sistemlere yüklenip yüklenmediğini ya da aynı takma adın ve CPU varyantının kataloğunuzda bulunup bulunmadığını söyleyemeyiz. Bilgisayarınızın neler sunduğunu görmek için çalıştırın `--list` Bir takma ad yoksa betik net bir mesajla durur ve hiçbir şey indirmez.

Ders özellikle bir modelin **CPU varyantını** ister; böylece her öğrenen aynı türde bir çalıştırma yapar. Bir katalog GPU ve NPU varyantları da sunabilir. Bunları test etmedik; daha hızlı olabilir veya farklı davranabilirler. Sanal ortam oluşturma ve etkinleştirme komutları Windows ile macOS veya Linux arasında farklıdır (Install bölümüne bakın), ayrıca indirilen modellerin varsayılan klasörü sisteminize bağlıdır; bu nedenle betik önceden indirdiğiniz bir modeli bulamazsa şunu ekleyin `--cache-dir` betik önceden indirdiğiniz bir modeli bulamazsa bunu ekleyin.

## Neleri Test Ettik, Neleri Etmedik

| Ne | Nasıl | Durum |
|---|---|---|
| Puanlayıcı, arama aracı, bağımsız değişken denetimleri, yanıt normalleştirme, izin kararları | Sahte modelle, SDK ve model olmadan 62 birim testi: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Çalıştırıldı |
| Diğer aralık sürümlerinde aynı 62 birim testi | SDK'nın olmadığı ortamlarda Windows 11 x64 ve Python 3.11.18, 3.12.16, 3.14.10 ve 3.15.2 ile aynı komut (testler SDK'yı gerektirmez) | Çalıştırıldı |
| SDK'yı Python 3.14'e yükleme | Python 3.14.10 üzerinde yeni bir sanal ortamda, `pip install -r requirements.txt` yükledi `foundry-local-sdk` 2.4.1 ve `onnxruntime` 1.31.0 sürümlerini; ikisi de içe aktarıldı. 62 test orada da geçti. Hiçbir model yüklenmedi | Çalıştırıldı (duman testi) |
| Gerçek modelle sohbet tamamlama, 20 soruluk etiketleme ve araç gidiş-dönüşü | Betik, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (biri değiştirilmiş istemle olmak üzere iki çalıştırma) | Çalıştırıldı |
| Not defteri | Model bilgisayarda zaten yüklüyken, yeni bir çekirdekte baştan sona bir kez çalıştırma | Çalıştırıldı |
| İzin dalı | SDK'nın varsayılan klasöründe model olmayan bir bilgisayardaki betik | Çalıştırıldı |
| Atlama mesajları | Var olmayan bir takma ad (Python 3.13.14) ve Python 3.15.2 (SDK olmadan pip dry run ve betik) | Çalıştırıldı |
| İndirmenin kendisi | | **Çalıştırılmadı** (model zaten bilgisayardaydı) |
| Python 3.11, 3.12 ve 3.14 üzerinde gerçek modelle betik; ayrıca SDK'nın 3.11 ve 3.12'ye yüklenmesi | | **Çalıştırılmadı** |
| macOS, Linux, GPU ve NPU varyantları | | **Çalıştırılmadı** |
| Şu model dışındaki herhangi bir model: `qwen2.5-0.5b`; modelin aracı kendi başına seçmesine izin verme | | **Çalıştırılmadı** |
| SDK 2.4.1 ve 2.5.0 üzerinde, bu klasörün parçası olmayan küçük bir araç testi | Bir hava durumu aracı, ardından sonucu geri gönderen ikinci bir istek: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Çalıştırıldı |
| Bu dersin kendi betiğiyle SDK 2.5.0 | | **Çalıştırılmadı** ("Why This Exact Version of the SDK?" bölümüne bakın) |

## Sonraki Adımlar

Bunun yerine barındırılan bir modeli denemek isterseniz şu bölüme bakın: [Microsoft Foundry ek bölümü](../X3-Foundry/README.md). Bu yol bir Azure aboneliği gerektirir ve ücretli olabilir; bu ders buna bağlı değildir. Yerel bir modelin cümleleri vektörlere nasıl dönüştürdüğünü görmek için şu ek bölümü deneyin: [gömme ek bölümü](../X4-Embeddings/README.md).

## Bu Klasördeki Dosyalar

| Dosya | İçeriği |
|---|---|
| `README.md` | Bu ders |
| `X2-FoundryLocal.ipynb` | Tek bir gerçek çalıştırmanın çıktısının kaydedildiği not defteri |
| `foundry_local_labeller.py` | Yardımcı kod ve komut satırı betiği: puanlayıcı, arama aracı ve Foundry Local bağdaştırıcısı |
| `support_questions.json` | Altın etiketleriyle birlikte 20 uydurma soru |
| `requirements.txt` | Sabitlenmiş SDK |
| `tests/test_scorer.py` | Çevrimdışı birim testleri |

## Kaynaklar

* [Foundry Local nedir?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local ile çalışmaya başlayın](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK başvurusu](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI başvurusu](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (komut satırı aracı önizleme aşamasındadır)
* [GitHub'da Foundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->