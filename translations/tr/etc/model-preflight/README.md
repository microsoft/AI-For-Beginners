# Model ön kontrolleri

Katkıda bulunanların, bir modelin
bir derste kullanılabileceğini tarihli kanıtlarla göstermesine yardımcı olan iki küçük kontrol. Modele bağlı bir örnek
birleştirilmeden veya yayımlanmadan önce birini çalıştırın ve çıktısını çekme isteğiyle birlikte saklayın.

| Araç | Yanıtladığı soru | Dosya |
|---|---|---|
| Yaşam döngüsü ön kontrolü | Bu bulut modeli, tam olarak bu sürüm, bölge ve dağıtım türünde, inceleme tarihinden altı takvim ayı sonra da sunuluyor mu? | `lifecycle_preflight.py` |
| Foundry Local ön kontrolü | Bu Foundry Local diğer adı, sabitlenmiş SDK'nın bulunduğu bir makinede derste kullanılabilir mi? | `foundry_local_preflight.py` |

Her iki araç da yalnızca Python standart kitaplığını kullanır. Her biri, bir referans tarihi ve verileri alan ve gerekçeleriyle birlikte bir karar döndüren düz
işlevlerden ve ince bir komut satırı arayüzünden oluşur. Yaşam döngüsü ön kontrolü,
sağladığınız iki JSON dosyasını okur ve ağa bağlanmaz. Foundry Local ön kontrolü
kaydedilmiş katalog dosyalarını okur; yalnızca isteğe bağlı
sonda `--live` kurulu SDK'yı kullanır.
Her iki araç da model indirmez veya Foundry Local hizmetini başlatmaz.

| Çıkış kodu | Karar | Anlamı |
|---|---|---|
| 0 | KABUL EDİLDİ | Her öğe tüm kuralları geçti. |
| 1 | REDDEDİLDİ | En az bir kural bir öğeyi reddetti. |
| 2 | ÇALIŞTIRILMADI | Hiçbir şey kanıtlanmadı: veri, araç veya oturum açma yoktu. Bu bir başarısızlık ya da onay değildir. Ayrıştırılamayan bir komut satırı da 2 koduyla çıkar. |

Her araç JSON sonucunu stdout'a, kısa bir özeti de stderr'e yazdırır. PowerShell'de
çıkış kodunu `$LASTEXITCODE`. `--output PATH` üzerinden okuyun; ayrıca
JSON'u UTF-8 kodlu bir dosyaya yazar.

Kabul edilen sonuç, bir garanti değil, tarihli bir kayıttır. Sağlayıcılar, acil kullanımdan kaldırma da dahil olmak üzere bir
takvimi değiştirebilir. Ön kontrolü birleştirmeden ve yayımlamadan önce, sonrasında her ay ve
yaşam döngüsü bildirimi geldiğinde hemen yeniden çalıştırın. Bilerek "güvenli" modellerin
listesi yoktur: kanıt, karardır. Ön kontroller izinleri, kotayı,
bağlantıları veya bir bulut dağıtımının araç desteğini denetlemez.
Model için

## Testleri çalıştırın

Depo kök dizininden:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testler ağ, Azure aboneliği veya Foundry Local gerektirmez. Şu dosyaları kullanırlar:
içindeki `fixtures/` dosyalar ve test ikizleri; ön kontrol bir ağ bağlantısı açarsa başarısız olurlar.
Python 3.10, 3.11, 3.12, 3.13, 3.14 ve 3.15.2'de geçerler.
(yalnızca Windows'ta, 2026-12-12 tarihinde çalıştırıldı). Bazı testler kısa süreli `scratch-*`
klasörleri test dosyalarının yanına yazar ve sonra siler; kesintiye uğrayan bir çalıştırmanın ardından kalanları silin.
çalıştırmanın ardından kalanları.

## Yaşam döngüsü ön kontrolü

### Verdiği karar

Ön kontrol, gönderilen her örnek için model, tam sürüm,
konum, dağıtım türü ve yükseltme politikası birleşimini alır ve bunu bir yaşam döngüsü
kaydıyla karşılaştırır. Gizli bağımlılıklar (bir değerlendirici, araç modeli, aracı tanımı veya
yönlendirici) için de aynı kurallar geçerlidir ve reddedilen herhangi bir bağımlılık örneğin reddedilmesine yol açar. Bir
dağıtım adı veya ortam değişkeni model kimliği değildir: çözümlendiği değeri kaydedin.
değeri kaydedin.

Kesim tarihi, referans tarihine altı takvim ayı eklenerek ve ayın son günü aşılmayacak şekilde belirlenir: 2026-12-11 tarihi 2027-06-11'e, 2026-08-31 tarihi ise 2027-02-28'e karşılık gelir. Bir
örnek yalnızca hem kullanımdan kaldırma hem de emeklilik tarihleri kesim tarihinden
kesin olarak sonraysa kabul edilir. Kesim tarihine denk gelen bir dönüm noktası reddedilir. Emeklilikten sonra
modele yapılan istekler şu yanıtı verir:
Araç, varsayılan olarak reddeder. Reddin iki türü vardır: `410 Gone`.

Reddin iki türü vardır:

| Tür | Ne zaman | Katkıda bulunan ne yapabilir? |
|---|---|---|
| hariç tutuldu | Kanıt, modelin uygun olmadığını gösterir: önizleme, eski, kullanımdan kaldırılmakta olan, kullanımdan kaldırılmış veya emekliye ayrılmış aşama; pencere içindeki bir dönüm noktası ya da başka bir sürüme geçebilecek yükseltme politikası veya dağıtım. | Başka bir model seçin. |
| doğrulanamadı | Kanıt eksik, eski, çelişkili veya başka bir bölge, dağıtım türü ya da sürümle ilgilidir ya da bir tarih, kesim tarihinden sonra olmayan bir alt sınırdan ibarettir. | Kanıtı düzeltin veya yalnızca yerel alıştırmayı sunun. |

### Alt sınırlar ve aşamalar

Bir kayıt, bir tarihi "şundan önce değil" anlamına gelen alt sınır olarak işaretleyebilir. Kesim tarihinden
sonraki bir alt sınır geçer; bu tarihte veya öncesindeki bir alt sınır doğrulanamaz, çünkü
gerçek tarihin daha sonraki bir tarih olduğu bilinmez. Alt sınırlara yalnızca kayıt
şunu belirtiyorsa izin verilir: `cloud` şudur `public` ve `fine_tuned` şudur `false`. Olağan dışı bir yaşam döngüsünde
yayıncının nasıl davranacağına araç değil, incelemeyi yapan kişi karar verir.
araç değil, incelemeyi yapan kişi karar verir.

Yalnızca politika hesaplamalarına dayanarak bir alt sınır çıkarmayın. Yayımlanmış
emeklilik tarihi `gpt-5.2` sürümünün `2025-12-11` 2027-06-08'dir; bu,
sürüm tarihine 18 ay eklenerek bulunan tarihten (2027-06-11)üç gün öncedir; dolayısıyla politikadan
hesaplanan bir tarih gerçek tarihten daha ileri olabilir. Yalnızca bir belgenin garanti ettiği durumlarda alt sınır kaydedin ve
kanıtta bu belgenin adını belirtin.

Yalnızca `GenerallyAvailable` (veya `GA`) geçer. Models API ayrıca
`Stable`bildirebilir; ön kontrol bunu doğrulanamadı olarak değerlendirir: aşamayı
emeklilik takviminde doğrulayın ve `GenerallyAvailable` kanıtla birlikte kaydedin.

### Girdiler

İki JSON dosyası. Şu klasördeki örnekler `fixtures/lifecycle/` her alanı gösterir.

Envanter, bir `samples` listesi içeren bir nesnedir; (yalın bir liste de kullanılabilir)ve her gönderilen örnek için bir
girdi içerir:

| Alan | Anlamı |
|---|---|
| `sample_path` | Modeli kullanan not defteri, betik veya ders dosyası. |
| `publisher` | İsteğe bağlı. Model yayıncısı. |
| `model` | Sağlayıcının yayımladığı model adı. |
| `version` | İncelemesi yapılan tam sürüm. `latest`, `default`, `auto` ve boş bir değer reddedilir. |
| `location` | Dağıtımın Azure bölgesi. |
| `deployment_type` | Dağıtım SKU'su; örneğin `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` de kabul edilir). Dağıtımı başka bir sürüme taşıyabilecek bir politika reddedilir. |
| `resolved_version` | İsteğe bağlı. Dağıtımın şu anda sunduğu sürüm. Şundan farklı bir değer `version` taşınmış bir diğer ad olarak reddedilir. |
| `dependencies` | İsteğe bağlı. Gizli bağımlılıklar; her biri bir `role` ve değerlendirici modeli gibi aynı birleşim alanlarını içerir. |

Yaşam döngüsü verileri, bir `records` listesi içeren bir nesnedir; (yalın bir liste de kullanılabilir)
ve `authenticated`:

| Alan | Anlamı |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Kaydın tanımladığı birleşim. Başka bir bölge veya dağıtım türüne ait kayıt, bunun için kanıt sayılmaz. |
| `cloud`, `fine_tuned` | Alt sınıra izin vermek için her ikisi de gereklidir: `public` ve `false`. |
| `stage` | `GenerallyAvailable` veya `GA` geçer. `Preview` ve `Legacy` ile birlikte `Deprecating`, `Deprecated` de kapsam dışıdır. `Retired`. |
| `deprecation_date`, `retirement_date` | Şu biçimde bir tarih: `2027-06-08` veya bir tarih ve saat. Eksik ya da geçersiz bir değer doğrulanamaz. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` tarih yalnızca bir alt sınır olduğunda. |
| `deprecation_evidence`, `retirement_evidence` | Her tarihin nereden geldiğini belirten metin. Zorunludur. |
| `sources` | En az bir kaynak: belge bağlantısı veya çalıştırılan komut. |
| `checked_utc` | Verilerin okunduğu UTC tarihi. Referans tarihinden bir takvim ayından daha eski bir denetim geçersizdir. |
| `authenticated` | Beyan esaslıdır: ön kontrol bunu doğrulayamaz. `false` verilerin oturum açılmadan dışa aktarıldığı anlamına gelir; bu kanıt değildir ve çalıştırma ÇALIŞTIRILMADI olarak işaretlenir. |

### Çalıştırın

Çıktının her gün aynı kalması için `--reference-date` seçeneğini kullanın;
bugünün UTC tarihini kullanmak için bu seçeneği belirtmeyin.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

Regresyon envanterinde `gpt-5.2` sürümü `2025-12-11`, `gpt-4o-mini`
sürümü `2024-07-18` ve kullanımdan kaldırma tarihi yalnızca bir
takvim dipnotunda belirtilen bir Mistral modeli bulunur. Bu tarihte üçü de reddedilir:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Oturum açılmadan dışa aktarılan veriler kanıt değildir. Çalıştırma
ÇALIŞTIRILMADI olarak işaretlenir ve ağa bağlanmaz:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Kendi örneklerinizi incelemek için aynı komutu kendi dosyalarınıza yönlendirin:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Boş bir envanter, eksik veya okunamayan bir dosya ve kaydı olmayan bir yaşam döngüsü dosyası da ÇALIŞTIRILMADI olarak değerlendirilir, çünkü hiçbir şey denetlenmemiştir.
hiçbir şey denetlenmemiştir.

### Sonucu okuyun

Her örnek için JSON `review_records` listesinde bir inceleme kaydı oluşturulur. Kaydı
çekme isteğine yapıştırın.

| İnceleme kaydı alanı | JSON anahtarı |
|---|---|
| Örnek yolu | `sample_path` |
| Model ve sürüm | `model`, `version` ve `resolved_version` |
| Konum | `location` ve `deployment_type` |
| Aşama | `stage` |
| Her iki dönüm noktası için kanıt | `deprecation.evidence` ve `retirement.evidence`, her biri kendi `date` veya `basis` (`exact` değerine sahip `lower_bound`) |
| Kaynaklar | `sources` |
| UTC denetim tarihi | `checked_utc` |
| İnceleyen | `reviewer` |
| Kesim tarihi | `cutoff` |
| Karar | `decision`, `rejection_kind` ve `reasons` |
| Sonraki inceleme | `next_review`: referans tarihinden bir ay sonra veya bir dönüm noktası pencereye girmek üzereyse daha önce. Yalnızca kabul edilen bir örneğin sonraki inceleme tarihi olur. |

En üst düzey anahtar `network_calls` her zaman `0`değeridir. Bu bir ölçüm değil,
sabit bir değerdir: koruma testleri, iki aracın da ağ modülü içe aktarmadığını
ve çalıştırmanın hiçbir soket açmadığını denetler.

### Verileri salt okunur kaynaklardan toplayın

Salt okunur kaynaklar kullanın ve bunları `sources`:

- içinde belirtin. Microsoft Learn'deki model emeklilik takvimi ve emeklilik politikası:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ve
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Bölgesel model listesi (Models - List, API 2024-10-01), şu bilgileri bildirir:
  `lifecycleStatus` ve `deprecation.inference`, emeklilik tarihi:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI sorgusu `az cognitiveservices model list --location <region>`
  bölgesel model meta verilerini okur. Çıktı biçimi bu araç için doğrulanmadı;
  bu nedenle değerleri JSON'a elle kopyalayın ve kaynak olarak komutu belirtin.
  kaynak olarak komutu belirtin.

Learn izinleri başvuru belgesine göre modelleri listelemek için
`Microsoft.CognitiveServices/locations/models/read` gerekir; dağıtımları listelemek için
gerekir. Yerleşik `Microsoft.CognitiveServices/accounts/deployments/read`Reader rolünün denetim düzleminde
yetkisi vardır, `*/read` dolayısıyla her ikisini de kapsar. Bu bilgi
belgelerden alınmıştır; bir abonelikte çalıştırılarak doğrulanmamıştır.

Bu dosyalara anahtar, belirteç, kiracı veya abonelik kimliği ya da uç nokta koymayın.
Testler bu klasördeki dosyalarda GUID'leri, Azure kaynak yollarını ve
uç nokta ana makine adlarını, bearer belirteçlerini, anahtara benzeyen dizeleri ve kullanıcı profili yollarını tarar,
ancak kendi dosyalarınızı tarayamaz.

### Paylaşılan bir dağıtımı doğrulayın (eğitmenler)

Paylaşılan dağıtım, bir sınıfın proje bağlantısı veya ağ geçidi üzerinden eriştiği dağıtımdır.
Bu adımlar yalnızca meta verileri okur:

1. Dağıtımın model adını, sürümünü ve yayıncısını okuyun (`properties.model`),
   SKU'sunu (`sku.name`) ve yükseltme seçeneğini (`properties.versionUpgradeOption`).
   Deployments - List başvurusu (API 2024-10-01) bunları açıklar:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Dağıtımları listelemeye yönelik Azure CLI komutu burada doğrulanmadı.
2. Bir envanter girdisi yazın. `deployment_type` SKU adıdır. İncelediğiniz
   sürümü `version` ve dağıtımın şu anda sunduğu sürümü
   alanına yazın `resolved_version`; uyuşmazlık reddedilir. Yükseltme ilkesi
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` olmalı ve
   `OnceCurrentVersionExpired` dağıtımı başka bir sürüme taşıyabilir; ayrıca
   açık bir sürümü olmayan dağıtımlara, değişebilen bir varsayılan atanır.
3. Gizli bağımlılıkları listeleyin (değerlendiriciler, araç modelleri, aracı tanımları,
   yönlendiriciler) olarak `dependencies`.
4. Bir proje bağlantısı veya ağ geçidi modelin önünde yer alıyorsa
   her iki ucu ve gerçek arka uç sürümünü kontrol edin. Çalışan bir bağlantı, modelin
   onaylandığı anlamına gelmez.
5. Herhangi bir sürüm, bölge veya SKU değişikliğinden, bir
   sağlayıcı bildiriminden sonra ve her ay ön denetimi yeniden çalıştırın.

## Foundry Local ön denetimi

### Neleri denetler

Denetimler şu sırayla çalışır. Python ve SDK ortamdan, katalog denetimleri
kaydedilmiş iki katalog dosyasından, sorgulama ise canlı bir çalıştırmadan alınır:

1. Python sürümü 3.11 ile 3.14 arasındadır; bu, sabitlenmiş SDK'nın aralığıdır.
2. Yüklü `foundry-local-sdk` sabitlenmiş sürümle tam olarak aynıdır.
3. Takma ad katalogda yer alır. Başka bir model onun yerine kullanılmaz.
4. Takma ad ve CPU varyantı `Public` kaynağından,
   `apache-2.0` veya `MIT` lisansıyla gelir; CPU varyantı bir indirme boyutu belirtir. Bu
   boyut, indirme yapılmadan önce öğrenenin görebilmesi için bildirilir.
5. Bir aracı dersi için katalogdaki araç çağırma işaretinin true olması gerekir. False
   değeri de kataloğun bildirmediği bir işaret de uygun olmadığı anlamına gelir.
6. Sorgulama başarılı olur. Bir model, işaretine göre değil, yaptığı işe göre kabul edilir: bir model
   işareti true olarak bildirse bile araçla gidiş-dönüş işlemini tamamlayamayabilir. Bir sohbet dersi
   kısa bir yanıt, aracı dersi ise araçla gidiş-dönüş işlemi gerektirir.

Olmadan `--live` sorgulama yapılamaz; bu nedenle alınabilecek en iyi sonuç YÜRÜTÜLMEDİ'dir
(`probe_not_run`veya `sdk_not_installed` SDK eksik olduğunda). Yalnızca başarılı bir
sorgulama KABUL EDİLDİ sonucunu verir. Reddedilme her zaman YÜRÜTÜLMEDİ nedeninden önce gelir ve her ikisi de
listelenir.

Eksik bir takma ad burada reddedilir. Bir derste takma adı çalışma zamanında kodda çözümleyin
ve anlaşılır bir iletiyle atlayın; hiçbir zaman başka bir modelle değiştirmeyin.

### Kataloğu kaydedin

Araç, kataloğu Foundry Local CLI ile kaydedilmiş iki dosyadan okur:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Bu CLI'ın ilk çalıştırılması Foundry Local hizmetini başlatır ve yürütme sağlayıcılarını
indirebilir. Ön denetim CLI'ı asla çalıştırmaz. Windows PowerShell 5.1,
ile yönlendirme yaptığınızda `>`UTF-16 yazar; araç yalnızca UTF-8 okur ve tahminde bulunmak yerine
`catalog_unreadable` bildirir.

### Çalıştırın

Katalog işareti false olan bir takma adı kullanan aracı dersi:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Denetim tarihi, UTC'ye göre bugünün tarihidir. Bu makinede Foundry Local olmadığından,
reddedilme YÜRÜTÜLMEDİ nedeninin yanında listelenir. Foundry Local olmayan bir makinede
tüm katalog denetimlerini geçen bir takma ad YÜRÜTÜLMEDİ sonucunu alır; bu sonuç
hiçbir zaman başarısızlık veya indirme anlamına gelmez:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python ve SDK

| Python | Yüklü SDK | Sonuç |
|---|---|---|
| 3.11–3.14 | `foundry-local-sdk` 2.4.1 | Katalog denetimleriyle devam edin. |
| 3.11–3.14 | Başka herhangi bir sürüm | REDDEDİLDİ, `sdk_outside_pin`. |
| 3.11–3.14 | Yok | YÜRÜTÜLMEDİ, `sdk_not_installed`. |
| 3.15 veya üstü ya da 3.11'in altı | Herhangi biri | REDDEDİLDİ, `python_version_unsupported`. |

Dersin requirements dosyasında SDK'yı şu şekilde sabitleyin:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 ve 2.5.0 wheel'leri `Requires-Python: <3.15,>=3.11`bildirir. Bu işaretçi olmadan
Python 3.15'te pip sessizce eski 1.2.x serisini çözümler (1.2.4 sürümü
görüldü) ve hata vermek yerine bu sürüm kullanıldı. İşaretçi olduğunda pip açıkça hata verir. Şunu asla çalıştırmayın:
`pip install foundry-local`: bu ad, ilgisiz bir üçüncü taraf yer tutucusudur.
Kurulumu kuruluşunuzun onaylı paket kaynağından yapın. Ön denetim, pip'in
sürüm denetiminden `==`daha katıdır: aşağıdaki gibi bir ön sürüm, son sürüm veya yerel sürüm
`2.4.1+cpu` kabul edilmez. `sdk_outside_pin`.

Sabitleme seçilirken kaydedilen duman testleri, resmi hava durumu aracı
akışının şu sürümlerle doğru yanıt verdiğini gösterdi: `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
ve 2.4.1; SDK 2.5.0 ise bunu reddetti. Sabitlemeyi değiştirmeden önce canlı
sorgulamayı çalıştırın.

### Canlı sorgulama

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

ile `--live` katalog dosyaları yoksa takma ad ve varyant listeleri
yüklü SDK'dan gelir. Her iki katalog dosyası da varsa kataloğu dosyalar sağlar ve SDK
yalnızca sorgulama için kullanılır. `--cache-dir` SDK'yı bir model önbelleğine yönlendirir.

- Varyant önceden yerel önbellekte bulunmalıdır. Önbelleğe alınmamış bir varyant
  atlanır (YÜRÜTÜLMEDİ sonucunu alır `probe_skipped`) ve hiçbir zaman indirilmez.
- Bir sohbet dersi, 1 ila 40 kelimelik bir yanıtla başarılı olur.
- Bir aracı dersi, salt okunur bir araçla gidiş-dönüş işleminde başarılı olur:
  `lookup_course_topic`model aracı çağırmalı, doğru adı ve
  geçerli bağımsız değişkenleri kullanmalı, arama konusu bulmalı ve son yanıtında
  sonucu kullanmalıdır.
- Sorgulama hata metni 500 karakterle kesilir. Yerel yollar içerebilir; bu nedenle
  paylaşmadan önce okuyun.
- Ön denetim, model veya yürütme sağlayıcılarını indiren, model kaydeden ya da
  web hizmeti başlatan SDK işlevlerini asla çağırmaz. Kodda bu adlardan biri geçerse
  test başarısız olur.
- Canlı yol gerçek bir SDK ile çalıştırılmadı. Bu dosyanın sonuna bakın.

### Yerel model yaşam döngüsü

Foundry Local yaşam döngüsü veya kullanım dışı bırakma ilkesi bulunamadı. Çekme isteğinde, denetlediğiniz kaynakları ve tarihi belirterek
"bildirim bulunamadı" kaydını tutun; yayımlamadan önce ve her ay yeniden
denetleyin. Ön denetim bunu sizin için yapamaz.
Yalnızca bir takma adın katalogdan çıkarıldığını fark edebilir (`alias_missing`).

Bir `phi-3` takma adı uyarı ekler `older_family`: yeni
örneklerde daha yeni bir aileyi tercih edin. Bu, güncellik tercihidir; kullanım dışı bırakma bildirimi değildir ve bir uyarı
kararı hiçbir zaman değiştirmez.

## Kurallar ve testleri

Her kural, YÜRÜTÜLMEDİ nedeni ve uyarı için şu adla bir test vardır: `test_` ve ilgili
kodu. Şuradaki koruma testi, `tests/test_guards.py` bu tablolar ile
kod uyuşmadığında başarısız olur.

### Yaşam döngüsü kuralları

| Kural | Tür | Anlamı | Test |
|---|---|---|---|
| `inventory_incomplete` | doğrulanmadı | Örnek yolu, model, konum veya dağıtım türü eksik. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | doğrulanmadı | Sürüm boş, latest, default veya auto; incelenen tam sürüm değil. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | hariç tutuldu | Dağıtım, incelenen sürümden farklı bir sürüme çözümleniyor. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | hariç tutuldu | Yükseltme ilkesi dağıtımı başka bir sürüme taşıyabilir. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | doğrulanmadı | Yükseltme ilkesi kaydedilmemiş. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | doğrulanmadı | Model ve sürüm için yaşam döngüsü kaydı yok. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | doğrulanmadı | Kayıtlar başka bir konumu kapsıyor; bu konum için kanıt yok. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | doğrulanmadı | Kayıtlar başka bir dağıtım türünü kapsıyor; bu tür için kanıt yok. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | doğrulanmadı | Aynı demet için iki kayıt aşama veya tarihler konusunda çelişiyor. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | hariç tutuldu | Aşama önizleme. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | hariç tutuldu | Aşama eski. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | hariç tutuldu | Aşama kullanımdan kaldırılıyor, kullanımdan kaldırılmış veya emekli edilmiş. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | doğrulanmadı | Aşama genel kullanıma açık değil ve ön denetimin tanıdığı aşamalardan biri değil; (örneğin Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | doğrulanmadı | Kullanımdan kaldırma tarihi eksik veya geçerli bir tarih değil. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | doğrulanmadı | Emekliye ayırma tarihi eksik veya geçerli bir tarih değil. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | hariç tutuldu | Kullanımdan kaldırma tarihi kesme tarihine eşit veya ondan önce (tarih alt sınır olduğunda doğrulanmadı). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | hariç tutuldu | Emekliye ayırma tarihi kesme tarihine eşit veya ondan önce (tarih alt sınır olduğunda doğrulanmadı). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | doğrulanmadı | Alt sınır yalnızca genel bulut ve ince ayar yapılmamış bir model için geçerlidir. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | doğrulanmadı | Bir kilometre taşında, tarihinin nereden geldiğini belirten kanıt metni yok. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | doğrulanmadı | Kayıtta kaynak belirtilmemiş. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | doğrulanmadı | UTC denetim tarihi eksik, geçerli bir tarih değil veya referans tarihinden sonra. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | doğrulanmadı | Denetim tarihi, referans tarihinden bir takvim ayından daha eski. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | bağımlılık şu durumdaysa hariç tutuldu veya doğrulanmadı: | Gizli bir bağımlılık (değerlendirici, araç modeli, aracı tanımı, yönlendirici) aynı kurallarda başarısız oldu. | `LifecycleRuleTests.test_ineligible_dependency` |

### Yaşam döngüsü: YÜRÜTÜLMEDİ

| Neden | Tür | Anlamı | Test |
|---|---|---|---|
| `no_inventory` | yürütülmedi | Envanterde gönderilmiş örnek listelenmiyor; bu nedenle hiçbir şey denetlenmedi. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | yürütülmedi | Yaşam döngüsü kaydı yok; bu nedenle kanıt sunulamıyor. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | yürütülmedi | Yaşam döngüsü verileri oturum açılmadan dışa aktarıldı; kanıt değildir. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | yürütülmedi | Bir veri dosyası eksik, UTF-8 JSON biçiminde değil veya yapısı hatalı. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local kuralları

| Kural | Tür | Anlamı | Test |
|---|---|---|---|
| `python_version_unsupported` | reddedildi | Python, sabitlenmiş SDK'nın aralığı olan 3.11–3.14 dışında. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | reddedildi | Yüklü foundry-local-sdk, sabitlenmiş sürümle tam olarak aynı değil. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | reddedildi | Takma ad katalogda yok. Başka bir model onun yerine kullanılmaz. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | reddedildi | Takma ad kaydı veya CPU varyantı Public kaynağından değil. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | reddedildi | Lisans eksik ya da apache-2.0 veya MIT değil. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | reddedildi | Takma adın CPU varyantı yok. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | reddedildi | CPU varyantı indirme boyutu belirtmiyor. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | reddedildi | Bir aracı kullanan ders için araç çağırma gerekir ve katalog bayrağı false değerindedir. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | reddedildi | Bir aracı kullanan ders için araç çağırma gerekir ve katalogda bayrak yoktur. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | reddedildi | Deneme çalıştırıldı ve bayrak ne derse desin model denemeyi geçemedi. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: ÇALIŞTIRILMADI

| Neden | Tür | Anlamı | Test |
|---|---|---|---|
| `sdk_not_installed` | çalıştırılmadı | foundry-local-sdk yüklü değil; bu nedenle burada Foundry Local yok. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | çalıştırılmadı | Katalog verisi verilmedi. Her iki katalog dosyasını da iletin veya --live kullanın. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | çalıştırılmadı | Bir katalog dosyası eksik, UTF-8 JSON biçiminde değil ya da yanlış yapıda. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | çalıştırılmadı | Canlı deneme istenmedi. --live seçeneğini önbelleğe alınmış varyantla birlikte kullanın. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | çalıştırılmadı | Varyant yerel model önbelleğinde yok; bu ön kontrol indirme yapmaz. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | çalıştırılmadı | Canlı çalışma zamanı açılamadı. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: uyarılar

| Uyarı | Tür | Anlamı | Test |
|---|---|---|---|
| `older_family` | uyarı | phi-3 ailesi daha eskidir; yeni örneklerde daha yeni bir aile tercih edilmelidir. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | uyarı | Deneme tamamlandı ancak SDK kapatılamadı. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Diğer durumlar ve testleri

| Durum | Test |
|---|---|
| Her iki kilometre taşı da daha sonraki tarihlerde olan, kanıtlarla desteklenmiş uygun bir demet kabul edilir | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Kesme tarihindeki bir kilometre taşı reddedilir | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Kesme tarihinden bir gün sonraki alt sınır kabul edilir | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Pencere içindeki iki kilometre taşından herhangi biri örneği reddettirir | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Kesme tarihi ayın sonuna sabitlenir | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 2025-12-11 sürümü, 2027-06-08 tarihinde kullanımdan kaldırılıyor | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 2024-07-18 sürümü | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Yalnızca bir dipnotta görünen kullanımdan kaldırma durumu | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Her ret düzeneği kendi kuralını tetikler | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Zaten kullanımdan kaldırılmış olan bir değerlendirici örneği reddeder | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Kimlik doğrulaması yapılmamış bir dışa aktarma ÇALIŞTIRILMAZ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Her yaşam döngüsü sonucu sıfır ağ çağrısı bildirir | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Bir sohbet dersi ancak başarılı bir denemeden sonra kabul edilir | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Bir aracı kullanan ders ancak başarılı bir araç gidiş dönüşünden sonra kabul edilir | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local bulunmayan bir makinede ÇALIŞTIRILMAZ ve hiçbir şey açılmaz | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Canlı çalıştırma, önbelleğe alınmamış varyanta dokunmaz | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Test düzenekleri

Tüm test düzenekleri, şu öğeyi içeren çevrimdışı JSON dosyalarıdır: `description`içeriklerin hiçbiri bir kiracı,
abonelik, dağıtım adı, anahtar veya uç nokta içermez.

| Test düzeneği | İçerik |
|---|---|
| `lifecycle/records.json` | Yaşam döngüsü kayıtları. `gpt-5.2`, `gpt-4o-mini` ve `mistral-document-ai-2512` kayıtları, 2026-12-11 tarihinde bölgesel model listesinden ve kullanımdan kaldırma takviminden okunan değerleri içerir (bu `gpt-5.2` kullanımdan kaldırma tarihi alt sınırdır). Her `example-*` kayıt SENTETİKTİR. |
| `lifecycle/records_unauthenticated.json` | Oturum açılmadan denenmiş bir dışa aktarma. |
| `lifecycle/inventory_eligible.json` | 2026-12-11 tarihinde kabul edilen SENTETİK örnekler. |
| `lifecycle/inventory_regression.json` | Üç regresyon örneğinin tümü 2026-12-11 tarihinde reddedilir. |
| `lifecycle/inventory_rejections.json` | Her biri tek bir kuralı tetikleyen SENTETİK örnekler. |
| `lifecycle/inventory_empty.json` | Örnek yok: ÇALIŞTIRILMADI. |
| `foundry_local/aliases.json` | Şu öğenin yapısı: `foundry model list -o json`: gerçek bir dışa aktarmadan kopyalanmış dokuz kayıt ve SENTETİK üç `example-*` kaynak, lisans ve boyut kuralları için kayıt. |
| `foundry_local/variants.json` | Şu öğenin yapısı: `foundry model list --variants -o json`, aynı gerçek ve SENTETİK dağılımla. |
| `foundry_local/environments.json` | Python 3.15 ile 2.5.0 ve 1.2.4 SDK'ları dahil olmak üzere adları belirtilen Python ve SDK bileşimleri. Bunlar açıklamalardır, gerçek yorumlayıcılar değildir. |
| `foundry_local/probe_results.json` | Sahte test nesneleri olarak kullanılan deneme sonuçları. İki başarısızlık SDK 2.5.0'dan kaydedilmiştir; başarılı ve önbelleğe alınmamış biçimler oluşturulmuştur. |

Envanterlerdeki yollar yer tutucudur; bu depodaki dosyalar değildir.
Gerçek kayıtlardaki tarihler 2026-12-11 tarihinde okunmuştur ve güncelliğini yitirecektir: şu kaynaklardan yenileyin
yeni bir karar için onlara güvenmeden önce.

## Doğrulanmayanlar

- Canlı Foundry Local denemesi gerçek bir SDK üzerinde çalıştırılmamıştır. Testler
  bunu yalnızca sahte bir SDK aracılığıyla çalıştırır (`tests/_fake_sdk.py`).
- SDK'yı başlatmanın veya kataloğunu listelemenin
  ağ isteklerine yol açıp açmadığı doğrulanmamıştır. Şunu `--live` ağı kullanıyor olabilecekmiş gibi değerlendirin.
- SDK kataloğunun `Public` kaynağıyla nasıl eşleştiği doğrulanmamıştır. Kaydedilmiş bir
  çalıştırmada SDK, CLI'ın listelediği 53 takma ad yerine 52 takma ad listeledi; ancak
  `deepseek-r1-1.5b`olmadan. Canlı bir katalog bu takma adı `alias_missing` olarak, bir
  CLI dışa aktarımını ise `no_cpu_variant`olarak bildirir. Her ikisi de reddedilir.
- Şu komutların çıktı biçimleri `az cognitiveservices model list` ve dağıtımları
  listeleyen bir komutun çıktı biçimi doğrulanmamıştır.
- Kaydedilen başarısızlıklarda sabitlenmiş 2.4.1 yerine SDK 2.5.0 kullanılmıştır.
  `lookup_course_topic` denemesi 2.4.1 üzerinde çalıştırılmamıştır.
- Her takma ad için listelenen ilk CPU varyantının kullanıldığı varsayılır.
- Saat dilimi farkı içermeyen bir tarih ve saat UTC olarak okunur.
- Koruma testleri kanıt değil, hata göstergesidir. İçe aktarmaları ve adları incelerler;
  hiçbir kod yolunun ağa ulaşmadığını gösteremezler.
- Testler yalnızca Windows'ta, Python 3.10 ile 3.15.2 arasında çalıştırıldı. Python 3.15
  için Foundry Local ön kontrolü, açıklanmış bir ortamla denetlenir;
  gerçek bir 3.15 yorumlayıcısındaki SDK ile değil, çünkü sabitlenmiş SDK
  3.15'i desteklemiyor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->