# Model Bağlantıları: Yerel Dağıtım mı, Başka Bir Modele Bağlantı mı?

> **2026-12-11 tarihinde GlobalStandard gpt-5.4-mini dağıtımı içeren bir Foundry projesiyle canlı olarak doğrulandı**, yalnızca B Bölümü için: listeleme betiği gerçekten bir kez çalıştırıldı. **Canlı olarak doğrulanmadı:** A Bölümü (eğitmen kılavuzu ve portal adımları), gerçek bir proje bağlantısı ve tek rol olarak Foundry User. Bkz. [README.md](README.md) ek çalışmanın tamamı için ve doğrulanmamış noktalar için bu kılavuzun sonuna bakın.

Hoş geldiniz! Bu klasördeki her laboratuvar, metni bulutta çalışan bir **modele** gönderir. Kodunuz hiçbir zaman "bu model dosyasını kullan" demez. Foundry projenizde bulunan bir öğeyi adlandırır ve gerisini proje halleder. Bu kılavuz, kullanabileceğiniz iki tür adı açıklar ve sınıf için hangisinin güvenli olduğuna karar vermenize yardımcı olur.

İki bölümden oluşur:

* **A Bölümü** şunlar içindir: *eğitmen*: Foundry projesini hazırlayan ve sınıfın hangi modelleri kullanabileceğine karar veren kişi.
* **B Bölümü** şunlar içindir: *öğrenci*: kısa, **salt okunur** bir alıştırma. İki tür adı ayırt edebilmeniz için projenizin neler içerdiğini listeler. Hiçbir şeyi değiştirmez.

A Bölümünü yapmadan B Bölümünü okuyabilirsiniz ve bu sayfadan yararlanmak için herhangi bir betik çalıştırmanız gerekmez.

## Modele Kodunuzdan Ulaşmanın İki Yolu

Bu kılavuzda kullanılan birkaç sözcük:

| Sözcük | Buradaki anlamı |
|---|---|
| **dağıtım** | projenizin Foundry kaynağında kullanıma hazır olarak adlandırılmış bir model kopyası. Kodunuz dağıtımın *adını*, kullanır; modelin kendi adını değil, bu adı birisi seçmiştir |
| **bağlantı** | projenizde, örneğin başka bir Foundry kaynağında, bir Azure OpenAI kaynağında ya da bir ağ geçidinin arkasında zaten dağıtılmış bir modele giden bağlantı. Proje adresi ve oturum açma bilgilerini saklar; böylece kodunuz |
| **kapsam** | bir bağlantıyı kimlerin kullanabileceği: yalnızca tek bir proje (*proje kapsamı*)ya da aynı kaynaktaki her proje (*kaynak kapsamı*) |
| **arka uç** | bir adın arkasında modeli gerçekten çalıştıran hizmet |
| **ağ geçidi** | bir veya daha fazla arka ucun önünde yer alıp bunlara tek bir adres sağlayan hizmet. Azure API Management buna bir örnektir |
| **takma ad** | bir ağ geçidinin yönlendirdiği modele verdiği ad. Takma adın arkasında hangi arka ucun yanıt vereceğine ağ geçidi karar verir |
| **yönetilen kimlik** | Azure'ın projenize verdiği ve parola veya anahtar olmadan diğer Azure hizmetlerini çağırmasını sağlayan kimlik |
| **salt okunur** | bilgileri okur ve hiçbir şeyi değiştirmez |

Bu ek çalışma, yan yana iki yolu öğretir:

| | Yerel dağıtım | Proje bağlantısı |
|---|---|---|
| Nedir? | projenizin Foundry kaynağında dağıtılmış bir model | başka bir yerde zaten dağıtılmış bir modele giden bağlantı |
| Şurada ayarladığınız `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Bir ağ geçidi için, `<model-name>` bağlantı için seçilen takma addır |
| `01_first_response.py` | dağıtımı arar (salt okunur), modelini, sürümünü ve dağıtım türünü yazdırır, ardından bir soru sorar | bir not yazdırır, aramayı atlar ve yine de soruyu sorar. Hizmet isteği reddederse betik bu yanıtla durur |
| `03_prompt_agent.py` ve `04_agent_framework.py` | adı aracıda saklayıp geri okur: "'...' model dağıtımını kullanıyor" | başvuruyu saklayıp geri okur: "'...' proje bağlantısını kullanıyor" ('...' modeli)" |
| Modelin tüm yaşam döngüsünün sahibi kim? | Foundry kaynağınızın sahibi | hedefin sahibi; bu başka bir kişi ya da ekip olabilir |
| Siz hiçbir şeye dokunmadan neler değişebilir? | kota ve modelin kullanımdan kaldırılma tarihi | bu ikisine ek olarak yenilenmiş bir anahtar, geri alınmış bir izin, silinmiş bir dağıtım veya artık başka bir modele işaret eden bir takma ad |

Learn, ikinci yolu *bağlı model* (önceden şöyle adlandırıyordu: *yönetici tarafından bağlanan model*). Arama hizmetine bağlantı gibi başka bağlantı türleri de vardır ve bunlar bu kılavuzla ilgili değildir.

## A Bölümü: Eğitmen Kılavuzu

Sınıfa bağlantı kullanmasını söylemeden önce bu bölümü okuyun. Yalnızca yerel yolu kullanmak istiyorsanız B Bölümüne geçin.

### A1. Yerel Dağıtımla Başlayın

Başka bir tercih nedeniniz yoksa yerel dağıtım kullanın. İhtiyacınız olan model *zaten* başka bir yerde dağıtılmışsa (örneğin kuruluşunuzun zaten çalıştırdığı bir Azure OpenAI kaynağında veya kuruluşunuzun denetlediği bir ağ geçidinin arkasında) bağlantı kullanmanın ek zahmete değer. Yerel dağıtım daha basittir ve tüm yaşam döngüsünü siz denetlersiniz.

### A2. Bağlantı Oluşturun (Yalnızca Eğitmenler)

**Öğrenci betiği hiçbir zaman bağlantı oluşturmamalı veya değiştirmemelidir**, ve sınıf not defteri hiçbir zaman paylaşılan altyapıyı yapılandırmamalıdır. Bağlantıları proje ve hedefi yöneten kişiler oluşturmalıdır. Foundry portalında bir bağlantı oluşturun (menü adları değişebilir; sizinkiler farklıysa Başvurular bölümündeki Learn sayfasını izleyin):

1. Şu adresten oturum açın: <https://ai.azure.com> ve **New Foundry** geçişinin açık olduğundan emin olun.
2. Projenizi açın ve şunu seçin: **Connections**. (**Models > Connections** model bağlantılarını gösterir.)
3. Şunu seçin: **Add connection**, ardından **Model**.
4. Kaynağı seçin. Sınıf için bu kılavuzun kapsadığı kaynaklar şunlardır: **Microsoft Foundry**, **Azure OpenAI** ve **AI Gateway** . **OpenAI** kaynağı (OpenAI uyumlu bir adres ve bir anahtar) ve **Serverless Model (önizleme)** kaynağı burada varsayılan seçenekler değildir.
5. Şunu seçin: **en düşük kapsamı**. Şunu kullanın: *proje kapsamı*, böylece bağlantıyı yalnızca sınıfın projesi kullanabilir. Bir *kaynak kapsamlı* bağlantı, aynı kaynaktaki her projede kullanılabilir; buna başka sınıflar da dahil olabilir.
6. Şunu seçin: **yalnızca sınıfın ihtiyaç duyduğu modeller veya takma adlar.** Learn, "aracınızın protokolünü ve araçlarını destekleyen en az bir model veya takma ad" ister. Bu ek çalışma için bu, Responses protokolü ve araç (işlevi) çağırma desteği anlamına gelir.
7. Projenizin yönetilen kimliğine hedefe erişim izni verin. Hedefin sahibinden şu rolü isteyin: **yalnızca modeli çağırmaya izin veren en az ayrıcalıklı rol**, asla Owner veya Contributor değil. Learn sayfası bu adım için bir rol adı vermediğinden bu kılavuz da vermez.

Seçme şansınız varsa Microsoft Entra ID'yi tercih edin (projenin yönetilen kimliğini) bir anahtar yerine kullanın. Anahtar, rol denetimlerini atlar ve korunması gereken bir giz daha oluşturur. Bağlantıda anahtar varsa, olduğu yerde bırakın: betiğe, not defterine, bir `.env` dosyaya veya bu depoya kopyalamayın.

### A3. Bağlantıyı Kabul Edip Etmeyeceğinize Karar Verin

Her satırı denetleyin. Denetimlerden biri bile başarısız olursa, **bağlantıyı reddedin**.

| Denetim | Şu durumda reddedin: | Nasıl anlarsınız? |
|---|---|---|
| Kapsam | sınıfın kapsamından genişse (kaynaktaki diğer projelerin kullanabildiği bir kaynak kapsamlı bağlantıysa)ya da öğrencilerin projesinden farklı bir projedeyse | portal kapsamı gösterir. Bağlantıyı öğrencilerin projesinden açın |
| Hedef | proje hedefe erişemiyorsa veya hedefin sahibi yönetilen kimliğe erişim izni vermemişse | A4'teki test istemi oturum açma, izin veya bulunamadı yanıtıyla başarısız olur. Size verilmemiş bir anahtarla bunu "düzeltmeye" çalışmayın |
| Protokol | seçilen model veya takma ad, laboratuvarların kullandığı **Responses** protokolünü ya da araç çağırmayı desteklemiyorsa | Learn'in kendi denetimi: temel bir istem gönderin, ardından araç çağırmayı test edin (A4). Ağ geçidi için temel URL şu şekilde biter: `/openai/v1`, yolda dağıtım adı bulunmaz ve `api-version` |
| Arka uç | arkasındaki gerçek modelin, sürümün ve bölgenin adını veremiyorsanız ya da sahibi sınıftan sonra en az altı ay kullanılabilir kalacağını garanti etmiyorsa | hedefin sahibine yazılı olarak sorun. Bir takma ad veya yenilenen bir anahtar, projenizde hiçbir şey değişmeden hangi modelin yanıt verdiğini değiştirebilir |
| Yönlendirme | ağ geçidi arka ucu sizin yerinize seçiyorsa (belirsiz yönlendirme) ya da biri başarısız olduğunda başka bir modele geçiyorsa | yönlendirme kurallarını isteyin. Kullanılabileceğini kanıtlayamadığınız herhangi bir arka uç varsa bağlantıyı reddedin |
| Değerlendirici | eklediğiniz **model tabanlı bir değerlendirici** (başka bir modelin yanıtlarını puanlayan bir model) değerlendirme alıştırmasının kendisine, bu denetimleri geçemeyen bir bağlantı üzerinden ulaşılıyorsa | bu ek çalışmadaki puanlama basit Python kodudur (birebir eşleşme) ve değerlendirici gerektirmez. Bir değerlendirici eklerseniz, puanladığı modelle aynı altı ay boyunca kullanılabilir kalmalıdır |
| Özellikler | bir laboratuvar adımında aracı belleği, koruma önlemleri, Foundry IQ, aracı iyileştirme, sentetik veri oluşturma, gerçek zamanlı ses veya bir görsel karar modeli gerekiyorsa | Learn, bunların bağlı modellerle desteklenmediğini belirtir. Sınıfa bunları dahil etmeyin |

> **Yalnızca bağlantının çalışıyor olması, modelin onaylandığı anlamına gelmez.** Bağlantı, projenizin bir yere erişebildiğini gösterir. Hangi modelin yanıt verdiğini, bu modelin altı ay sonra hâlâ var olup olmayacağını, ücretini kimin ödediğini veya hangi kotanın geçerli olduğunu göstermez. Bu kılavuz, bağlı bir modelin nasıl ücretlendirildiğini doğrulamadı; bu nedenle hedefin sahibine sorun.

### A4. Önce Bir İstemi, Ardından Aracı Ayrı Ayrı Test Edin

İki ortam değişkenini şu bölümde anlatıldığı gibi ayarlayın: [README.md](README.md), 3. adım; ancak model olarak bağlantı başvurusunu kullanın:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Çıktıya iki ayrı bölüm halinde bakın:

1. **Bir istem.** Şu satır `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` aracının başvurunuzu sakladığını ve projenin bunu geri verdiğini gösterir. Sonraki satırlar etiketli soruyu gösterir; örneğin `The agent answered 'setup', which counts as: setup`. Bu, bağlantı üzerinden yanıtlanan tek bir istemdir.
2. **Araç sözleşmesi.** Şu satırlar `Tool call: lookup_lesson(...)` ve `The answer contains the lesson path the tool returned: yes` modelin işlevi istediğini, kodunuzun bağımsız değişkenleri denetleyip çalıştırdığını ve modelin sonucu kullandığını gösterir. Bir model düz bir istemi yanıtlayabilir ama araç çağrılarında başarısız olabilir; bu nedenle bu ayrı bir denetimdir.

Bu iki bölümden biri bile başarısız olursa bağlantı sınıf için hazır değildir. Betik yaklaşık üç model isteği gönderir. Learn, aynı iki denetim için portalda Agent Playground'u da önerir.

### A5. Bir Şey Başarısız Olursa Durun

Betiğin yazdırdığı kısa bir iletiyle işlem durur. İleti "Başka hiçbir model, bağlantı veya uç nokta denenmedi." ifadesiyle biter. Siz de aynısını yapın: bağlantıyı düzeltin veya onaylanmış başka bir yol seçip öğrencileri bilgilendirin. Şunları asla yapmayın:

* betiği arka ucun kendi adresine yönlendirmek; bu, ağ geçidini ve uyguladığı tüm kuralları devre dışı bırakır;
* hedefteki bir anahtarı betiğe, not defterine veya ortam değişkenine kopyalamak;
* öğrencinin kendi oturum açma belirtecini bağlı bir modele veya ağ geçidine aktarmak (Learn bunu kullanıcı adına işlem yapan araçlar için önermez ve buradaki betiklerin hiçbiri bunu yapmaz);
* bir model başarısız olduğunda kodun sessizce farklı bir modeli denemesine izin vermek.

Silinmiş veya erişilemeyen bir bağlantı için gerçek hizmetin ne yanıt verdiği denetlenmemiştir. Betikler 400, 401, 403, 404 ve 429 kodlarına özel bir ipucuyla; diğer tüm HTTP durumlarına ise "Hizmet HTTP ... yanıtını verdi" ve aynı kapanış cümlesiyle karşılık verir.

### A6. Ağ Geçitleri ve Kendi Modelini Getir: Yalnızca Eğitmenlerin Yapabileceği Eklemeler

Bir ağ geçidi veya **kendi modelini getirme** (başkasının barındırdığı bir modeli kullanma), öğrenci yolunun parçası değildir. Bunlardan birini eklerseniz:

* **Her arka ucu kanıtlayın** ağ geçidinin kullanabileceği her arka uç için modelini, sürümünü, bölgesini, Responses protokolünü konuşup konuşmadığını ve araç çağırmayı destekleyip desteklemediğini doğrulayın. Belirsiz yönlendirmeyi, otomatik geri dönüşü ve adlandırılmış bir arka uçla eşleştiremediğiniz her takma adı reddedin.
* Ağ geçidinin tam çalışma zamanı adresini gönderin; arka ucun adresini asla göndermeyin. Responses için Learn, şu şekilde biten bir temel URL kullanılmasını söyler: `/openai/v1`, yolda dağıtım adı olmadan ve `api-version`.
* Şunları **Serverless Model** önizlemede olan bağlantıları, ekibiniz bu riski kabul etmedikçe sınıfın dışında tutun.
* Laboratuvar adımlarını bağlı modellerin desteklemediği bir özellik üzerine kurmayın (A3'ün son satırına bakın).

### A7. Neleri Kaydetmeli?

Kısa bir kayıt tutun **depo dışında**: tarih, projenin adı (uç noktası değil), bağlantının adı, kaynağı ve kapsamı, hedefin sahibi, arka uç model, sürüm ve bölgesi *sahibinin belirttiği şekilde*, kullanımdan kaldırılma tarihi, test ettiğiniz protokol, `03_prompt_agent.py`çıktısı ve denetlemediğiniz noktalar. Anahtarları, belirteçleri, uç noktaları, kiracı veya abonelik kimliklerini ya da öğrencilerin gerçek iletilerini asla kaydetmeyin.

## B Bölümü: Öğrenci Alıştırması (Salt Okunur)

Bu alıştırmada projenizin neler içerdiğini listeler ve hangi modellerin *yerel* hangi modellerin ise bir *bağlantı*. üzerinden geldiğini belirlersiniz. Şuradaki kuruluma ihtiyacınız var: [README.md](README.md), 1-3. adımlar (paketler, oturum açma ve ortam değişkenleri). Bu betik yalnızca `FOUNDRY_PROJECT_ENDPOINT`okuma yapar; dolayısıyla bir dağıtım seçmeden önce bile çalışır.

### B1. Betiği Kaydedin

Bunu şu adla kaydedin `list_models.py` bu klasörde, şu dosyanın yanında `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Betik basitçe şunu yapar: `DefaultAzureCredential` (sizin `az login` oturumunuzla)oturum açar, projenizi açar ve iki **okuma** isteği gönderir; biri dağıtımlar, diğeri bağlantılar için. Her liste kendi `try`içinde yer alır; böylece listelerden birine erişiminiz olmasa bile diğerini görürsünüz. Bağlantıların adlarını ve türlerini, ayrıca *onlar hakkında başka hiçbir şeyi*: yazdırır. Bir bağlantının adresi, kimlik bilgileri ve meta verileri gizli bilgiler içerebilir; betik hizmetten hiçbir zaman kimlik bilgisi istemez.

Bu betiği gerçek bir projede bir kez çalıştırdık. İki `GET` istek gönderdi ve her iki listeyi de yazdırdı. Çevrimdışı testler de betiği sahte bir hizmette çalıştırıyor ve yalnızca `GET` istek gönderdiğini, hiçbir gizli bilgiyi yazdırmadığını doğruluyor.

### B2. Çalıştırın

```powershell
python list_models.py
```

Aşağıdaki çıktı, `tests/`içindeki çevrimdışı sahte hizmetten alınmıştır. Adlar test için uydurulmuştur ve gerçek bir projeden alınmamıştır. Gerçek çalıştırmamızda gerçek listede aynı sütunlar vardı: modeli, sürümü ve `GlobalStandard` türüyle birlikte bir yerel dağıtım ve boş bir bağlantı listesi.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Çıktıyı Okuyun

* **ad** kodunuzun `FOUNDRY_MODEL_DEPLOYMENT` alanına yazdığı değerdir; yerel bir dağıtım için.
* **model** ve **sürüm** projenizin bu adın arkasında ne olduğunu belirttiğini gösterir. `not reported` projenin bunu belirtmediği anlamına gelir; bu, “hiçbir şey” ile aynı değildir.
* **dağıtım türü** dağıtımın nasıl barındırıldığını ve ücretlendirildiğini belirtir. `Standard` ve `GlobalStandard` örnektir.
* **bağlantı** yerel bir dağıtım için `none (native)` değeridir. Bir ad, dağıtımın bu bağlantı üzerinden geldiği anlamına gelir.
* **Bağlantılar** yalnızca bir ad ve tür gösterir. Liste, bir bağlantının hangi modelleri kullanıma sunduğunu göstermez. Eğitmeninize sorun veya portalda **Modeller > Bağlantılar** bölümünü açın.

İki sonuç geçerlidir ve hata değildir:

* `could not list: Sign-in or permission problem ...` rolünüzün bu listeyi okuma izni olmayabileceği anlamına gelir. Aşağıdaki tabloya “izin verilmiyor” yazıp devam edin. (Gerçek çalıştırmamızda her iki liste de çalıştı, ancak hesabın Foundry User rolünden daha geniş rolleri vardı; bu nedenle hangi rollerin dağıtımları veya bağlantıları listeleyebildiği DOĞRULANMAMIŞTIR.)
* Boş bir bağlantı listesi, projenizin hiçbir bağlantısı olmadığı anlamına gelir.

Bu betiklerin açıkladığı her hizmet hatası şu cümleyle biter: `No other model, connection or endpoint was tried.` Bu iletilerin bazılarında `FOUNDRY_MODEL_DEPLOYMENT`geçer; ancak bu betik bunu kullanmaz. Burada bu kısmı dikkate almayın.

### B4. Tabloyu Doldurun ve Yanıtlayın

Bu tabloyu kopyalayın ve gördüğünüz her dağıtım için bir satır doldurun:

| Ad | Yerel mi, bağlantılı mı? | Şuraya yazacağım değer: `FOUNDRY_MODEL_DEPLOYMENT` | Modelin sahibi kim? |
|---|---|---|---|
| | | | |

Ardından kendi sözcüklerinizle yanıtlayın:

1. Hangi dağıtımlar yereldir ve bunu nasıl anlarsınız?
2. Herhangi bir dağıtım bir bağlantı adı veriyor mu? Bu, modelinin nerede çalıştığı hakkında ne söyler?
3. İki yolun her biri için, `FOUNDRY_MODEL_DEPLOYMENT`alanına hangi tam dizeyi ayarlardınız ve her bir parçayı nereden alırdınız?
4. Bir bağlantının arkasındaki modelin sahibi kimdir? Bu sahibin, sizin tarafınızdan fark edilmeyecek şekilde yapabileceği iki şeyi belirtin.

### B5. Çalıştırmayın, Tahmin Edin

Şunu ayarlarsınız: `FOUNDRY_MODEL_DEPLOYMENT` bir bağlantı başvurusuna ve ardından `01_first_response.py`. Betik, istemi göndermeden önce ne yazdırır? Hangi isteği *önce* istem gönderilmeden önce yazdırır? Hangi isteği **göndermez** ? Hizmet başvuruyu reddederse ne olur? Tahmininizi yazın, ardından yanıt anahtarıyla karşılaştırın.

### Eğitmenler için Yanıt Anahtarı

| Soru | Yanıt |
|---|---|
| B4.1 | Bağlantı sütununda `none (native)` |
| B4.2 | Adı belirtilen bir bağlantı, dağıtımın bu bağlantı üzerinden geldiği anlamına gelir; dolayısıyla model kaynağınızda değil, hedefte çalışır. Boş bir sonuç hiçbir şeyi kanıtlamaz: hizmetin bağlantılı modelleri bu şekilde listelediğini doğrulamadık |
| B4.3 | Yerel: `<your-deployment-name>`. Bağlantı: `<connection-name>/<model-name>`. Model adı veya ağ geçidinin takma adı eğitmenden ya da portalda **Modeller > Bağlantılar** bölümünden alınır; çünkü liste bunu göstermez |
| B4.4 | Hedefin sahibi. Dağıtımı silebilir, bir anahtarı değiştirebilir, projenin erişimini kaldırabilir, bir takma adı başka bir modele yönlendirebilir veya modeli kullanımdan kaldırabilir. Reddedilen bir istek hata olarak görünür; ancak başka bir modele sessizce yönlendirilen bir takma ad görünmez. Bu nedenle A3, arka uç bilgisinin yazılı olarak istenmesini önerir |
| B5 | Şu notu yazdırır: “`FOUNDRY_MODEL_DEPLOYMENT` proje bağlantısına benziyor ('<connection-name>/<model-name>'), dağıtım adı değil; bu nedenle bu betik arama yapmaz ...”. **hiçbir** dağıtım arama isteği göndermez. Ardından başvuruyu model olarak kullanarak istemi gönderir. Hizmet başvuruyu reddederse betik açıklamalı hatayı yazdırır ve durur; başka bir modelin, bağlantının veya uç noktanın denenmediğini belirtir. Gerçek çalıştırmamızda uydurma bir başvuru HTTP 400 ile reddedildi (connection not found). Bu, hizmetin eğik çizgiden önceki kısmı bağlantı adı olarak okuduğunu gösterir. Gerçek bir bağlantı test edilmedi |

## Bu Kılavuzda Doğrulanmayanlar

| Doğrulanmadı | Neden önemli? |
|---|---|
| Proje uç noktasındaki Responses rotasının, gerçek bir `<connection-name>/<model-name>` doğrudan çağrıldığında kabul ettiğini (`01_first_response.py`) | projemizde bağlantı yoktu. Uydurma bir başvuru bağlantı adı olarak okundu ve reddedildi (HTTP 400); hem bu doğrudan rotada hem de bir aracı çağırırken (`03_prompt_agent.py`). `03_prompt_agent.py` ve `04_agent_framework.py` başvuruyu belgelenen kullanım olan bir aracıda saklamanın kabul edildiğini |
| Bağlantı üzerinden gelen bir dağıtımın listede bağlantı adını bildirdiğini | SDK'de bir `connection_name` alanı var; ancak gördüğümüz gerçek listede bağlantılı dağıtım yoktu |
| Silinmiş veya erişilemeyen bir bağlantının gerçek durum kodu | uydurma bir bağlantı HTTP 400 döndürdü. Silinmiş veya erişilemeyen gerçek bir bağlantı için betikler bunu güvenli biçimde ele alır; ancak tam hata ipucu farklı olabilir |
| Dağıtımları ve bağlantıları hangi rollerin listeleyebildiği | B Bölümü şunları gösterebilir: `could not list` |
| Bağlantılı bir modelde kullanımın nasıl ücretlendirildiği ve hangi kotanın geçerli olduğu | hedefin sahibine sorun |
| Hedefin proje yönetilen kimliğine hangi rolü vermesi gerektiği | Learn sayfasında bir rol belirtilmiyor |

## Kaynaklar

* [Aracılar için bağlantılı modeller (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundry için rol tabanlı erişim denetimi (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Model kullanımdan kaldırma takvimi (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Kullanılacak SDK ve uç nokta (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Ek bölümün README dosyasına dön](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->