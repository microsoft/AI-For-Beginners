# Python uyumluluk denetleyicisi

Bu klasörü, kursta Python sürümünü değiştirmeden önce
şu soruyu yanıtlamak için kullanın: **bir kulvardaki her gereksinim dosyası wheel paketlerinden yüklenebilir mi,
söz konusu Python sürümünde?**

Denetleyici pip'in bağımlılık çözümleyicisine danışır. Hiçbir paket yüklemez,
hiçbir şeyi kaynak koddan derlemez ve notebook kodunu çalıştırmaz. Böylece tek bir Python
sürümü olan bir dizüstü bilgisayar, Windows ve Linux'ta Python 3.11, 3.12, 3.13, 3.14 ve 3.15'i
değerlendirebilir. Hedef Python, pip'e bildirilen bir sürüm numarasından ibarettir.

> **Bakım sorumlusunun incelemesi için taslak.** Bu klasördeki hiçbir şey CI'da çalışmaz.
> Şuradaki iş akışı: `ci-draft/` şunun dışında tutulur: `.github/` bu bilinçli bir tercihtir.

## Bu klasörde neler var

| Yol | Amaç |
|---|---|
| `check_lane.py` | Denetleyici. Yalnızca Python standart kütüphanesini kullanır. |
| `lanes.json` | Kulvar tanımları, gereksinim kümeleri, platformlar ve beklenen hata listesi. |
| `fixtures/` | Kaydedilmiş çözümleyici çalıştırmaları; böylece testler ve `--from-fixtures` çevrimdışı çalışır. |
| `tests/` | Çevrimdışı birim testleri. Pip'i asla başlatmazlar. |
| `ci-draft/lane-checks.yml` | Taslak GitHub Actions iş akışı, etkin değil. |

## Bir kulvarı çalıştırma

1. Depo kök dizininde denetleyici için küçük bir ortam oluşturun.
   Python 3.10 veya daha yenisini kullanın: birim testleri 3.10, 3.11, 3.12, 3.13, 3.14
   ve 3.15 sürümlerinde geçer; daha eski sürümler denenmemiştir. Kulvarın Python sürümünün
   yüklü olması gerekmez.

   ```powershell
   python -m venv .venv-compat
   ```

   Linux veya macOS'ta şunu kullanın: `python3 -m venv .venv-compat`ve aşağıdaki komutlarda
   `./.venv-compat/bin/python` gösterilen her yerde şunu çalıştırın:
   `.\.venv-compat\Scripts\python.exe`. Denetleyici pip'in şu seçeneğine ihtiyaç duyar: `--report`
   ve yalnızca pip 26.1 ve 26.3 ile test edilmiştir; bu nedenle pip 26 veya daha yenisini kullanın.

2. Bir kulvarı veya hepsini denetleyin:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Her gereksinim dosyasının durum satırını okuyun (aşağıdaki tabloya bakın).
   Her dosya çözümlendiğinde veya beklenen bir hata olduğunda çıkış kodu `0` bir kulvar denetimi başarısız olduğunda `1`
   ve araçta, `2` indekste veya
   şunda bir sorun olduğunda `lanes.json`olur. Bir `2` kulvar hakkında kanıt değildir: yeniden çalıştırın.

pip paket indeksini şuradan okur: **kendi pip yapılandırmanız**. Denetleyici
bir indeks seçeneği kabul etmez, indeks adresini asla yazdırmaz ve
bir dosyaya kaydetmez. Bu klasördeki hiçbir dosyaya indeks adresi, token veya
kimlik bilgisi eklemeyin.

## Sonucu okuma

| Durum | Anlamı |
|---|---|
| `RESOLVES` | pip bu Python sürümünde ve platformda her paket için bir wheel buldu. |
| `NO WHEEL FOR <platform>` | En az bir gereksinimin yüklenebilir bir wheel paketi yok. Engel satırları paketi, sürümü ve nedeni belirtir (örneğin `Requires-Python`, bu etiket için wheel olmaması veya yalnızca bir sürüm adayının bulunması). |
| `CONFLICT` | Her paketin bir wheel'i var, ancak sabitlenmiş sürümlerin tümü birlikte karşılanamıyor. Çakışan paketler belirtilir. |
| `EXPECTED-FAIL` | Küme, şurada belirtildiği gibi başarısız oluyor: `lanes.json` ve nedeni yazdırılıyor. |
| `UNEXPECTED-PASS` | Beklenen hata olarak listelenen bir küme artık çözümleniyor. Onu şuradan kaldırın: `expected_fail` ve kutlayın. |
| `ERROR` | Araçta veya indekste bir sorun oluştu (zaman aşımı, HTTP hatası). Yeniden çalıştırın. |

Paket tablosu çözümlenen her paketi sürümü ve wheel etiketiyle listeler.
Şu işaret: `*` gereksinim dosyasında yazılı olan bir paketi belirtir. Diğerleri
bağımlılık olarak eklenmiştir.

Şununla işaretlenmiş bir engel: `(needed by <package>)` pip'in
başka bir paket aracılığıyla karşılaştığı bir bağımlılıktır. pip'in atlanan sürümlere ilişkin notu,
her sürümün hangi projeye ait olduğunu belirtmez; bu nedenle denetleyici bu notu böyle bir engel için
veya birden fazla gereksinimin çalıştırılmasında bulduğu herhangi bir engel için kullanmaz. pip'in kendisi
`no-wheel` paketin farklı bir Python gerektirdiğini söylemediği sürece şunu bildirir:
Denetleyici bu notu yalnızca pip'e tek bir gereksinimi
ayrı olarak sorduğunda kullanır. Bu nedenle `--no-diagnose`, tek gereksinimli bu çalıştırmaları atladığından,
en yeni sürümü başka bir Python gerektiren bir paketi şöyle gösterir: `no-wheel`.

Tek bir Python sürümü için tabloyu tam olarak görmek üzere bir gereksinim dosyasını doğrudan denetleyin:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Birden fazla Python sürümü ve platform için bir matris doldurmak üzere (bu işlem biraz sürer;
`--record` her hücreyi kaydeder ve `--reuse` zaten kaydedilmiş hücreleri atlar):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Şunu kullanın: `--list` böylece her gereksinim kümesini, platformu ve kulvarı görebilirsiniz.

## Nasıl çalışır

Her hücre için (bir gereksinim kümesi, bir Python sürümü, bir platform) denetleyici şunu çalıştırır:

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

ve pip'in çıktısından JSON raporunu okur. Hiçbir şey yüklenmez ve
rapor (indirme adreslerini içerir) bellekte ayıklanır; böylece bu
adresler hiçbir zaman bir dosyaya ulaşmaz.

- **Neden düşük maliyetlidir:** indeks paket meta verilerini sunar, bu nedenle pip bunları
  çözümlemek için büyük wheel dosyalarını indirmez.
- **Neden `--only-binary=:all:`:** kurs, paketleri bir öğrencinin
  dizüstü bilgisayarında derlememelidir. Yalnızca kaynak kod sürümü olan bir paket "wheel yok" sayılır.
- **Ortam işaretleyicileri:** denetleyici pip'e hangi `sys_platform`,
  `os_name` ve benzeri değerlerin hedef platform için geçerli olduğunu bildirir. Yalnızca
  şurada listelenen işaretleyiciler `allowed_marker_overrides` geçersiz kılınabilir.
- **Atlanan satırlar:** bir satırın kendi işaretleyicisi hedef Python sürümünde yanlışsa (örneğin
  şunun `foundry-local-sdk>=2.5.0; python_version < "3.15"` 3.15 üzerinde denetlenmesi),
  pip satırı hata vermeden atlar. Denetleyici atlanan her `note:` satır için şunu yazdırır:
  böylece bir işaretleyici eksik bir wheel'i yanlışlıkla gizleyemez. pip'in
  açıkça hata vermesi için düz bir alt sınır kullanın ve işaretleyiciyi kaldırın.
- **Sorumluyu bulma:** bir dosyanın tamamı başarısız olduğunda denetleyici her
  gereksinimi ayrı ayrı test eder, başarısız olanları çıkarır ve kalanları yeniden çözümler.
  Böylece tek bir kulvar çalıştırması birden fazla engeli belirleyebilir (ve gerçek bir çakışma
  eksik bir wheel'den ayırt edilebilir).
- **Sürüm adayları:** yalnızca bir ön sürüm yüklenebiliyorsa durum
  şudur: `NO WHEEL` küme şunu istemediği sürece: `pre` şurada: `lanes.json`.

### Platformlar

| Şuradaki ad: `lanes.json` | Neyi ifade eder |
|---|---|
| `win_amd64` | x86-64 üzerinde Windows. |
| `manylinux2014_x86_64` | En eski yaygın wheel etiketine sahip Linux. |
| `manylinux_2_28_x86_64` | Güncel bir glibc içeren Linux. Linux kulvarları için bunu kullanın: NumPy 2.3 ve sonrası yalnızca `manylinux_2_27` ve `manylinux_2_28` wheel paketleri yayımlar; bu nedenle `manylinux2014_x86_64` bunlar için yanlış "wheel yok" sonuçları gösterir. |
| `macosx_14_0_arm64` | Apple Silicon üzerinde macOS. |

## Bir kulvarı değiştirme

Her şey şurada bulunur: `lanes.json`.

1. Bir gereksinim kümesi eklemek için şunun altına bir girdi ekleyin: `requirement_sets`. Bunu
   bir dosyaya (`"file": "requirements.txt"`), bir conda dosyasının `pip:` listesine yönlendirin
   (`"file": "environment.yml", "section": "pip"`)veya satırları doğrudan listeleyin
   (`"inline": ["numpy>=2"]`).
2. Bunu bir kulvarda kullanmak için adını kulvarın şu listesine ekleyin: `sets`. Bu kümeler çözümlenmelidir.
3. Bilinen bir sorunu kaydetmek için kümeyi şuraya taşıyın: `expected_fail` ve ilgili
   paketleri ve en az bir cümlelik bir nedeni belirtin:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Kulvarı yeniden çalıştırın. Bir engel ortadan kalktığında şunu görürsünüz: `UNEXPECTED-PASS`,
   bu, şunu güncellemeniz gerektiğinin işaretidir: `lanes.json` ve planı.

## Testler için çalıştırmaları kaydetme

Fixture'lar, çözümleyicinin tüm adresleri çıkarılmış yanıtlarıdır. Her pip
çalıştırması için bir fixture, gereksinim satırlarını, çıkış kodunu, pip'in hata metnini ve
ayıklanmış bir raporu saklar: paket adı, sürümü, wheel dosya adı ve paketin
istenip istenmediği, geri çekilip çekilmediği veya şununla sınırlandırılıp sınırlandırılmadığı: `Requires-Python`. Hiçbir zaman indirme
adresi, dosya hash'i, indeks adresi veya yerel yol saklamaz. Şunu
ya da bir gereksinim dosyasını değiştirdikten sonra `lanes.json` bunları yeniden kaydedin:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Pip veya ağ olmadan yeniden oynatın:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Gereksinim satırları, Python sürümü,
platform veya işaretleyici geçersiz kılmaları değiştiğinde bir fixture "güncelliğini yitirmiş" sayılır. Denetleyici tahmin yürütmek yerine
bunu bildirir.

## Testleri çalıştırma

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testler çevrimdışıdır. Ayrıca dağıtılan hiçbir dosyanın URL,
indirme bağlantısı, dosya hash'i veya yerel yol içermediğini denetlerler.

## Denetleyicinin size söyleyemeyecekleri

- **Conda paketleri.** `pytorch`, `torchvision` ve `opencv` conda dosyalarında
  pip paketi değildir ve denetlenmez. Şu
  `conda-pins-proxy` küme pip'e yalnızca aynı sabit sürümleri sorar
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` ve benzerleri). Conda
  derlemeleri ayrıdır; bu nedenle bu kümeyi kanıt olarak değil, bir ipucu olarak değerlendirin.
- **Kodun çalışıp çalışmadığı.** Çözümlenmiş bir küme yine de içe aktarma veya çalıştırma
  sırasında başarısız olabilir. Notebook'ları çalıştırmak için şunu kullanın: `etc/notebook-tests` .
- **Kaynağın gerçek durumu.** Sonuç, pip'inizin kullanacak şekilde yapılandırıldığı paket
  indeksini yansıtır. Başka bir indekste daha yeni bir wheel bulunabilir ve bir indeks
  herkese açık kayıt deposunun gerisinde kalabilir.
- **Herkese açık CI.** GitHub tarafından barındırılan çalıştırıcılar herkese açık kayıt deposunu kullanır. Orada yeşil bir çalıştırma
  görülmesi, herkese açık kayıt deposunun ne sunduğunu gösterir. Kendi makinenizdeki indeksin
  aynı dosyaları sunduğunu kanıtlamaz.
- **Git'ten yüklenen paketler.** URL veya yol içeren gereksinim satırları
  bilinçli olarak reddedilir; böylece bir gereksinim dosyası denetleyiciyi başka bir indekse yönlendiremez.

Bir çalıştırmayı erken durdurursanız geride bıraktığı `.compat-check-work` klasörünü silin
veya şununla başka bir konum seçin: `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->