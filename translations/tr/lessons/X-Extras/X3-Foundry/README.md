# Microsoft Foundry'yi Bulutta Kullan (İsteğe Bağlı Ek)

> **11.12.2026 tarihinde GlobalStandard gpt-5.4-mini dağıtımı içeren bir Foundry projesinde canlı olarak doğrulandı**, yalnızca yerel bir dağıtımla. **Canlı olarak doğrulanmadı:** proje bağlantıları, diğer modeller, tek rol olarak Foundry User, HTTP 429 sınırları, hatalı biçimlendirilmiş araç bağımsız değişkenleri ve Python 3.13 yüklü Windows dışındaki sistemler (bkz. [Neleri Test Ettik, Neleri Etmedik](#what-we-tested-and-what-we-did-not)).
>
> **Bu ek için bir Azure aboneliği gerekir ve ücret doğabilir** (bkz. [Maliyet](#cost)). Aboneliğiniz yoksa şu içerikle başlayın: [Foundry Local](../X2-FoundryLocal/README.md), bu hizmet herhangi bir hesap gerektirmeden kendi bilgisayarınızda bir model çalıştırır.

Hoş geldiniz! Kursun büyük bölümünde kodunuz kendi bilgisayarınızda çalışır. Bu isteğe bağlı ek, model **bulutta**, sizin veya eğitmeninizin sahibi olduğu bir **Microsoft Foundry projesinin** içinde çalıştığında nelerin değiştiğini gösterir. İlk isteğinizi gönderecek, modellerin bir projeye nasıl ulaştığını öğrenecek, küçük bir **istem aracısı**, oluşturup çağıracak, ardından aynı 20 etiketleme sorusunu **Microsoft Agent Framework'ün**, iki farklı yolundan geçirerek sabit bir değerlendirme ölçütüyle bu yolları karşılaştıracaksınız.

Diğer derslerin hiçbiri buna bağlı değildir; bu nedenle şimdilik atlayıp dilediğiniz zaman geri dönebilirsiniz.

| Bölüm | Dosya | Yapacaklarınız |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Dağıtım adınızın arkasındaki modeli bulun ve ardından kısa, uydurma bir istem gönderin |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Bir modelin projeye ulaşmasının iki yolunu öğrenin ve projenizde neler olduğunu listeleyin (salt okunur) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Geçici bir adla sürümlenmiş bir istem aracısı oluşturun, çağırın ve silin |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Aynı soruları ve aynı değerlendirme ölçütünü iki Agent Framework yolundan geçirip sonuçları karşılaştırın |
| 5 (isteğe bağlı) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Aynı soruları, küçük ve yalnızca metin içeren bir **aracı becerisiyle**, ve bu beceri olmadan çalıştırıp modelin beceriyi ne zaman yüklediğini görün |

## Neler Öğreneceksiniz

* Foundry projesinin, proje uç noktasının ve model dağıtımının ne olduğunu
* API anahtarı yerine Microsoft Entra ID ile nasıl oturum açılacağını ve hangi role ihtiyaç duyduğunuzu
* Azure AI Projects SDK ile Responses API'ye nasıl istek gönderileceğini ve dağıtım adının arkasında gerçekte hangi modelin bulunduğunun nasıl denetleneceğini
* Yerel dağıtımla başka bir kaynaktaki modele yönelik proje bağlantısı arasındaki farkı
* Sürümlenmiş bir istem aracısının nasıl oluşturulacağını, çağrılacağını ve silineceğini
* Aynı görev ve aynı değerlendirme ölçütü kullanılarak, uygulama sahipli bir aracının hizmet tarafından yönetilen bir aracıdan nasıl farklı olduğunu
* Yanıtların sabit bir değerlendirme ölçütüyle nasıl puanlanacağını, paydanın nasıl raporlanacağını ve bir hatanın elle nasıl inceleneceğini
* Aracı becerisinin ne olduğunu, modele adım adım nasıl ulaştığını ve güvenmeden önce bir becerinin nasıl inceleneceğini (isteğe bağlı 5. bölüm)
* İlk isteğin, aracı çalıştırmanın ve dersin tamamının çalıştırmadan önce ne kadara mal olabileceğini

## Microsoft Foundry Nedir?

**Microsoft Foundry** yapay zekâ uygulamaları ve aracıları oluşturmak için Microsoft'un bulut platformudur. Çalışmalarınızı bir **proje**. içinde düzenlersiniz. Bir proje şunları barındırır: **model dağıtımlarınızı**, aracılarınızı ve diğer kaynaklara yönelik bağlantılarınızı. Ayrıca projenin tek bir web adresi vardır; bu adrese **proje uç noktası**. denir. Kodunuz oturum açmak için **Microsoft Entra ID**, kullanır. Azure hesabınızı koruyan oturum açma hizmeti budur; hizmet, hesabınızın neler yapabileceğine **rol**.

aracılığıyla karar verir. Bu ekte kullanılan birkaç terim:

| Terim | Buradaki anlamı |
|---|---|
| Foundry projesi | dağıtımlarınızı, aracıları ve bağlantılarınızı barındıran Azure aboneliğinizdeki bir çalışma alanı |
| proje uç noktası | projenizin web adresi; biçimi şöyledir: `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Gizli değildir ancak herkese açık olarak paylaşmayın |
| model dağıtımı | projenizin çağırabileceği, adı belirtilmiş bir model kopyası. Dağıtımı oluşturan kişi adını seçer; bu nedenle dağıtım adı, hangi model olduğunu kanıtlayan bir bilgi değil, takma addır |
| Responses API | betiklerin bir istem göndermek ve yanıt almak için kullandığı istek biçimi. Proje uç noktasında OpenAI Responses API ile uyumludur |
| Microsoft Entra ID | Microsoft'un oturum açma hizmeti. Bir kez oturum açarsınız `az login`ve betikler bu oturum açma bilgisini yeniden kullanır. API anahtarı kullanılmaz |
| rol | Azure'daki bir izinler kümesi. Bu ek için en az ayrıcalık sağlayan rol **Foundry User** (bkz. [İhtiyacınız Olan Rol](#the-role-you-need-foundry-user)) |
| belirteç | kabaca kısa bir sözcük ya da sözcüğün bir parçası uzunluğunda küçük bir metin parçası. Modeller belirteçleri okuyup yazar ve hizmet genellikle belirteç başına ücret alır |
| istem aracısı | projenizde bir ad ve sürüm numarasıyla kaydedilen model, talimatlar ve isteğe bağlı araçlardan oluşan bir yapı |
| araç | modelin *yapmasını* kodunuzdan isteyebileceği sıradan bir işlev. Burada bu, bir kurs dersine yönelik salt okunur bir aramadır |
| Microsoft Agent Framework | Python ve .NET'te aracılar oluşturmak için Microsoft'un açık kaynaklı kütüphanesi. Bu ekte Python paketi kullanılır |

Foundry'nin adı zaman içinde değişti. Eski sayfalarda ve ekran görüntülerinde *Azure AI Foundry* veya *Azure AI Studio*, adları geçebilir; rollerin adları da değiştirildi. Foundry portalında bir **Yeni Foundry** geçiş düğmesi bulunur. Aşağıdaki adımlar yeni portala göre olduğundan bu düğmenin açık olduğundan emin olun.

## Foundry Local mı, Barındırılan Foundry Projesi mi?

Her iki yolda da *Foundry*, sözcüğü kullanılır ancak bunlar farklı şeylerdir. Foundry Local, modeli bilgisayarınızda çalıştırır. Barındırılan bir Foundry projesi ise modeli bulutta çalıştırır.

| | Foundry Local ([diğer ek](../X2-FoundryLocal/README.md)) | Barındırılan Foundry projesi (bu ek) |
|---|---|---|
| Modelin çalıştığı yer | kendi bilgisayarınızda | bulutta, dağıtımınızın bulunduğu Azure bölgesinde |
| Gerekenler | hesap, anahtar veya ödeme gerekmez | Azure aboneliği, Foundry projesi, model dağıtımı ve rol |
| Maliyet | hizmet için ücret yoktur. Bilgisayarınızın işlemcisini ve diskini kullanır | genellikle belirteç başına ücretlendirilir; dolayısıyla her çalıştırmanın bir maliyeti vardır |
| Oturum açma | gerekmez | Microsoft Entra ID (`az login`) |
| Hangi model | seçip indirdiğiniz model | dağıtım adınızın arkasındaki model. Ad, kimlik belirtmez; bu nedenle 01 numaralı betik modelin adını sorgular |
| Metninizin gönderildiği yer | istemler ve yanıtlar bilgisayarınızda işlenir | istemleriniz hizmete gönderilir. Yalnızca uydurma veya kullanımına izin verilmiş verileri kullanın |
| Modelin kullanılabilirliğini kim sağlar | diskinizdeki bir dosya olarak siz | hizmet ve dağıtımın sahibi. Modeller, yayımlanmış bir takvime göre kullanımdan kaldırılır |
| Neler ters gidebilir | büyük bir indirme, yavaş bir bilgisayar | oturum açma veya rol sorunları, kota sınırları (HTTP 429), eksik veya kullanımdan kaldırılmış bir dağıtım, beklenmedik bir fatura |
| Şunlar için uygundur | hesap gerektirmeden öğrenme | paylaşılan bir sınıf projesi, hizmetin sizin için sakladığı aracılar ve gerçek projelerde gereken alışkanlıkları edinme |

Bunların tümünde yeniyseniz önce [Foundry Local ekini](../X2-FoundryLocal/README.md) tamamlayın. Bu ilk basamaktır: abonelik gerektirmez ve bu ekte yeniden kullanılan puanlama fikirlerini öğretir.

Barındırılan bir model, onu içeren Azure kaynağının adresi üzerinden, proje olmadan da doğrudan çağrılabilir. Bu yolda aracı, değerlendirme veya Foundry platform araçları bulunmadığından bu ekte kullanılmaz ve tarafımızca test edilmemiştir.

## Neyin Sahibi Kim?

01 numaralı betik en basit durumdur: kodunuz doğrudan projenizdeki bir dağıtıma istem gönderir ve yanıttan başka hiçbir şey kaydedilmez (bkz. [Maliyet](#cost)). 03 ve 04 numaralı betikler *aracılar*, ekler; *aracı* sözcüğü iki farklı anlama gelebilir. 04 numaralı betiği çalıştırmadan önce bu tabloyu okuyun:

| | 1. Yol: uygulama sahipli (`Agent` + `FoundryChatClient`) | 2. Yol: hizmet tarafından yönetilen (`FoundryAgent`) |
|---|---|---|
| Nedir? | Python işleminizde yaşayan ve dağıtımınızı çağıran bir `Agent` nesne | projenizde saklanan ve bir ada ve sürüm numarasına sabitlenmiş bir aracının istemcisi |
| Talimatların ve değerlendirme ölçütünün sahibi kim? | betiğiniz | saklanan aracı sürümü (04 numaralı betik, aynı metinden geçici bir aracı oluşturur) |
| Aracı kim tanımlar? | betiğiniz | saklanan aracı sürümü |
| İşlevi kim çalıştırır? | betiğiniz | betiğiniz. Hizmet `lookup_lesson`işlevi çalıştırmaz; kodunuzdan çalıştırmasını ister |
| Hangi model? | şurada adı belirtilen dağıtım: `FOUNDRY_MODEL_DEPLOYMENT` | model (veya bağlantı) , aracı sürümünde saklanır. Agent Framework bu yol için model ayarı almaz |
| Projenizde neler saklanır? | varsayılan olarak 30 gün saklanan yanıtlar | aracı ve sürümleri ile yanıtlar |
| Neleri temizlemelisiniz? | elle oluşturduğunuz hiçbir şey | geçici aracı. Betikler bunu bir `finally` blokta |
| silerek temizler | Neler için ödeme yaparsınız? | model belirteçleri (model belirteçleri; aracı çalıştırma ücreti model çağrıları ve varsa araçlar için alınır. Bu ekte hizmet tarafında çalışan bir araç kullanılmaz) |

* **Her soru sıfırdan başlar** her iki yolda da. Tek bir soru içinde, araç çağrısından sonraki takip isteği önceki yanıta kimliğiyle başvurur: her iki yol da takip isteği için `previous_response_id` gönderir. Canlı çalıştırmamız, gerçek bir hizmetin 03 numaralı betikte ve 04 numaralı betiğin her iki yolunda bu takip isteğini kabul ettiğini doğruladı.
* Python işleminizdeki bir `Agent` aracı **Foundry tarafından barındırılan** bir aracı değildir. Barındırılan bir aracı dağıtmak ve birden çok aracılı sistemler oluşturmak bu ekin kapsamı dışındadır.
* Betikler eski Assistants API'yi (iş parçacıklarını ve çalıştırmaları) kullanmaz ve yalnızca önizlemede bulunan hiçbir özellikten yararlanmaz.

## Başlamadan Önce

Bir sınıfta eğitmeniniz genellikle projeyi, dağıtımı ve rolü hazırlar. Tek başınıza çalışıyorsanız Microsoft'un [Foundry kaynaklarını ayarlama hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) nasıl yapılacağını gösterir.

| Gerekenler | Ayrıntılar |
|---|---|
| Bir Azure aboneliği | size, okulunuza veya eğitmeninize ait olabilir. Bu ek ücret doğurabilir; bu nedenle önce [Maliyet](#cost) bölümünü okuyun |
| Bir Foundry projesi | Foundry portalında şu adreste oluşturulmuş olmalı: [ai.azure.com](https://ai.azure.com) ve **Yeni Foundry** geçiş düğmesi açık olmalı. Proje uç noktasına ihtiyacınız olacak |
| Bu projede bir model dağıtımı | Responses API'yi ve araç çağrısını destekleyen, kotanızın bulunduğu bir bölgedeki dağıtım. Bu ekte belirli bir model önerilmez: eğitmeninize hangi dağıtımı kullanacağınızı sorun. Dağıtım, dersinizden sonra en az altı ay daha kullanılabilir olmalıdır; bu nedenle kullanımdan kaldırılma tarihini kontrol edin |
| Microsoft Entra ile oturum açma | Azure CLI'da şu komutla oturum açılmış olmalı: `az login` ([yükleyin](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Bir rol | **Foundry User** projenizde veya Foundry kaynağınızda (aşağıya bakın) |
| Python | 3.11 ile 3.14 arası. Betikler bu aralığın dışında bir ileti göstererek durur. Canlı çalıştırmamızda Windows'ta Python 3.13.14 kullanıldı. Çevrimdışı testlerimiz Windows'ta Python 3.11, 3.12, 3.13 ve 3.14 sürümlerinde başarılı oldu |
| Disk alanı | Python paketleri için yaklaşık 110 MB |
| Süre | Windows'ta bir kez ölçülmüştür; garanti değildir: 01 numaralı betik yaklaşık 10 saniye, 03 numaralı betik yaklaşık 24 saniye sürdü (aracıyı oluşturmak bu sürenin yaklaşık 11 saniyesini aldı), 04 numaralı betik yaklaşık 36 saniye, 04 numaralı betiğin tamamı ise yaklaşık 78 saniye sürdü. Oturum açma kitaplığı, `--limit 5` oturum açma oturumunuzu kullanmadan önce diğer kimlik bilgisi kaynaklarını denediğinden oturum açma işlemi yaklaşık bir saniye daha ekleyebilir `az login` Oturum açma oturumunuz. Python büyük paketleri yüklediğinden her betiğin ilk çalıştırılması daha uzun sürebilir (yoğun kullanılan bir Windows bilgisayarında çevrimdışı çalıştırmalarımızın bazılarında 30 ila 60 saniye) |

Kurs için Python'ı henüz kurmadıysanız şu içerikle başlayın: [Kodu çalıştırma](../../0-course-setup/how-to-run.md).

### İhtiyacınız Olan Rol: Foundry User

**Foundry User** Microsoft Learn'ün aracı oluşturan, test eden ve dağıtılmış modelleri kullanan kişiler için önerdiği, en az ayrıcalık sağlayan roldür. Owner veya Contributor değil, bu rolü isteyin. **Foundry User rolünün tek başına yeterli olduğunu doğrulamadık (DOĞRULANMADI):** canlı çalıştırmamızda kullandığımız hesapta daha geniş yetkili roller de vardı; dolayısıyla bu çalıştırma, yalnızca Foundry User rolünün neler yapabildiğini göstermiyor.

* **Adı:** Foundry User, önceden **Azure AI User** olarak adlandırılıyordu; Microsoft daha sonra Foundry rollerinin adını değiştirdi. İzinler değişmedi. Yeniden adlandırma süreci devam ederken eski sayfalarda ve portalın bazı bölümlerinde eski ad hâlâ görünebilir.
* **Kapsam:** Microsoft'un rol sayfası, bunun şu kapsamda atanmasını söylüyor: **Foundry kaynağı**, SDK genel bakış sayfası ise şu kapsamda atanmasını söylüyor: **Foundry projesi**. Bu rolü proje kapsamında isteyin; oturum açma veya çağrılar hâlâ başarısız olursa kaynak kapsamında da isteyin. Bu ek içerikte, her çağrı için hangi kapsamın yeterli olduğunu doğrulamadık.
* **Yapamayacağı işler:** proje veya hesap oluşturmak, model dağıtımlarını yönetmek ya da aracıları yayımlamak. Bu ek içerikte bunların hiçbirine ihtiyaç yoktur.
* **Salt okunur aramalar:** 01 ve 04 numaralı betikler dağıtımınızın ayrıntılarını okur, 2. bölümde ise dağıtımlar ve bağlantılar listelenir. Canlı çalıştırmamızda bu aramalar başarılı oldu; ancak hesabın daha geniş rolleri vardı, bu nedenle yalnızca Foundry User rolünün bunları okumaya yetip yetmediğini doğrulamadık. Bir arama reddedilirse betik, model kimliğinin `UNVERIFIED` doğrulanmadığını belirtir ve belirttiğiniz dağıtımla devam eder. Başka bir dağıtıma asla geçmez.
* **Rolü kim verir:** projenin veya kaynağın sahibi. Foundry portalında bir sahip, **Yönet**, ardından **Proje ayrıntıları**, ardından **Kullanıcılar**, ardından **Kullanıcı ekle**.
* **Betiklerde:** Microsoft Learn, yeniden adlandırma yayılırken rol adını değil rolün tanım kimliğini kullanmanızı öneriyor. Bu ek içerik kodda rol atamadığından ikisine de ihtiyaç duymaz.

Betikler hiçbir zaman API anahtarı kullanmaz. Anahtarlar rol denetimlerini atladığından yalnızca Microsoft Entra ID kullanıyoruz. Ayrıntılar için [rol sayfasına](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) bakın.

### Bölge ve Kota

Bir dağıtım tek bir Azure bölgesinde bulunur ve her model her bölgede sunulmaz. Her dağıtım, **kotadan**: yararlanır. Bu, abonelik, bölge ve model başına belirlenen ve dakikadaki belirteç sayısıyla ölçülen bir sınırdır. Bir dağıtımı çok sayıda öğrenci paylaşıyorsa veya 04 numaralı betiği art arda birkaç kez çalıştırırsanız hizmet şu yanıtı verebilir: **HTTP 429** (çok fazla istek). Betik daha sonra "Hız veya kota sınırı (HTTP 429)" mesajını verir. Bir dakika bekleyip yeniden çalıştırın veya eğitmeninizden kotayı artırmasını isteyin. Daha küçük bir çalıştırma için `python 04_agent_framework.py --limit 5`kullanın. Kotayı görüntülemek için başka bir rol gerekebilir; bu nedenle eğitmeninize danışın.

Microsoft'un şu sayfalarından daha fazla bilgi edinin: [kotalar](https://learn.microsoft.com/azure/foundry/how-to/quota) ve [bölge kullanılabilirliği](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Maliyet

> **Bu betikleri çalıştırmanın bir maliyeti vardır.** Canlı bir çalıştırmada istek sayılarını ve belirteçleri bir kez ölçtük; ancak fiyat belirtmiyoruz ve bunun size parasal olarak ne kadara mal olduğunu söyleyemeyiz. Herhangi bir şeyi çalıştırmadan önce maliyeti tahmin etmek için bu bölümü kullanın.

* Standart dağıtım türlerinde ücret **belirteç başına**: alınır; isteminizdeki belirteçler ve yanıttaki belirteçler hesaba katılır. Bir *sağlanan kapasiteye dayalı* dağıtım türünde ise istekleri işleyip işlemediğine bakılmaksızın ayrılmış kapasite için saatlik ücret alınır. 01 numaralı betik dağıtımınızın türünü yazdırır.
* Bir aracı çalıştırmasının maliyeti, model çağrılarının yanı sıra hizmetin çalıştırdığı araçları da kapsar. Bu ek içerik hizmet tarafında araç kullanmaz.
* Model, bölge ve dağıtım türüne bağlı olduklarından fiyat belirtmiyoruz. Kendi fiyat listenizle birlikte Microsoft'un [maliyet tahmin kılavuzunu](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) kullanın.

| Betik | Gönderdiği istekler (en az) | Bunlardan model çağrısı olanlar (en az) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 2. bölümdeki listeleme | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (20 sorunun tümü) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (20 sorunun tümü) | 41 | 40 |

*İstekler* salt okunur aramaları ve aracı oluşturup silme çağrılarını içerir. *Model çağrıları* belirteç kullanan Responses istekleridir. Sayılar **asgari değerlerdir**: modelin aracı yalnızca araç sorusu için bir kez çağırdığını ve etiketleme sorularında hiç çağırmadığını varsayarlar. Araç daha sık çağrılırsa betik, sabit bir sınıra kadar daha fazla istek gönderir. Canlı çalıştırmamızda 04 numaralı betiğin tamamı 49 istek gönderdi; bunların 45'i model çağrısıydı, çünkü 2. rotada model aracı bir etiketleme sorusunda çağırdı. 05 numaralı betik için asgari değer, dağıtım aramasına ek olarak iki çalıştırmanın her birindeki her soru için bir model çağrısıdır. Model beceriyi her yüklediğinde veya dosyalarından birini okuduğunda B çalıştırması bir model çağrısı daha gönderir (soru başına en fazla 3 ek çağrı)ve bu çağrıların her biri becerinin metnini yeniden gönderdiğinden giriş belirteçleri artar. Tek canlı çalıştırmamızda, `--limit 5` 13 model çağrısı yaptı (A çalıştırmasında 5, B çalıştırmasında 8)ve B çalıştırmasında 6.706 giriş belirteci okunurken A çalıştırmasında 624 belirteç okundu.

04 numaralı betiğin tam çalıştırması yaklaşık 10.000 ila 15.000 belirteç kullanır. Bu, istemlerin boyutuna dayalı kabaca bir tahmindir. Tek canlı çalıştırmamızda, iki rota toplamında yaklaşık 12.400 belirteç ölçtük. 04 numaralı betik tamamlandığında gerçek toplamları yazdırır.

* Maliyet verilerinin Azure'da görünmesi 8 ila 24 saat sürebilir. Azure Cost Management'taki bir bütçe uyarı gönderir ancak harcamayı durdurmaz. Bkz. [Maliyetleri yönetme](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Artık ihtiyacınız olmayanları silin (bkz. [9. Adım](#step-9-clean-up)).

## Adımlar

Tüm komutları bu klasörden (`lessons/X-Extras/X3-Foundry`)aynı terminal penceresinde çalıştırın.

### 1. Adım: Sanal ortam oluşturun ve paketleri yükleyin

Bir **sanal ortam** özel bir Python paketleri klasörüdür. Böylece bu paketler dersin `ai4beg` ortamından ayrı kalır.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS veya Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` test ettiğimiz tam sürümleri sabitler. Daha yeni sürümler de vardır ve bunları test etmedik. Yükseltme yaparsanız önce çevrimdışı testleri çalıştırın; bkz. (bkz. [Çevrimdışı Testleri Çalıştırma](#run-the-offline-tests)).

### 2. Adım: Oturum açın

```text
az login
```

Bir tarayıcı penceresi açılır. Şu role sahip hesabı seçin: **Foundry User** Birden fazla kiracıya üyeyseniz (kuruluş), doğru olanı seçmek için `--tenant <your-tenant-id>` ekleyin.

Betikler `DefaultAzureCredential`bilgisayarınızdaki oturum açma bilgilerini arayan `az login` oturumunu kullanır. Sırayla çeşitli kaynakları dener; ilk kaynak bir dizi `AZURE_` ortam değişkenidir. Başka işler için bu tür değişkenler ayarladıysanız, sizi bunun yerine o kimlikle oturum açtırabilir. Beklemediğiniz bir izin hatası alırsanız bu değişkenleri bu terminalden kaldırın ve hangi hesabın `az account show` kullanıldığını görmek için `az login` komutunu çalıştırın.

### 3. Adım: İki ortam değişkeni ayarlayın

Bir **ortam değişkeni** terminalinizin başlattığınız programlara aktardığı adlandırılmış bir ayardır. Betikler ayarlarını şu iki değişkenden okur:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS veya Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Açı parantezleri de dâhil olmak üzere her yer tutucuyu değiştirin.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Şu adresi açın: [ai.azure.com](https://ai.azure.com) ve **New Foundry** geçişi açıkken projenizi seçin ve proje karşılama sayfasından proje uç noktasını kopyalayın. Bazı sayfalar bu sayfaya *Giriş* veya *Genel Bakış*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** der. Dağıtımın *adını* modelin adını değil, kullanın. Şuraya bakın: **Oluştur**, ardından **Modeller** (bazı sayfalarda şu şekilde gösterilir: **Oluştur**, ardından **Dağıtımlar**). Menü adları değişebilir; bulamazsanız eğitmeninize danışın.

Betiklerin okuduğu tek ayar bunlardır. Oturum açma kitaplığı da kendi `AZURE_` değişkenlerini ((bkz. 2. Adım))dosyasını okumaz ve her iki ayarın da varsayılan değeri yoktur. Bu bilinçli bir tercihtir: betik hiçbir zaman sizin seçmediğiniz bir modeli kullanamaz. Bir ayar eksikse betik durur ve size bildirir. Bu değişkenlere anahtar koymayın ve bunları depoya göndermeyin. Her yeni terminal penceresinde bu ayarları yeniden yapmanız gerekir. `.env` 4. Adım: İlk yanıtınızı gönderin

### Betik iki iş yapar:

```text
python 01_first_response.py
```

Şunları

1. arar: **dağıtımınızı** salt okunur olarak (ve projenizin bu adın arkasında ne olduğunu belirten bilgileri yazdırır: yayımlayan, model, sürümü, dağıtım türü ve yetenekler. Dağıtım adı yalnızca bir takma addır; bu nedenle yanıtlara güvenmeden önce bu raporu okuyun. Rapor bulutu, bölgeyi veya yükseltme ilkesini gösteremez: bunları portalda kontrol edin ve modelin) kullanımdan kaldırılma tarihini [kontrol edin.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Kısa, uydurma bir istem gönderir: ("Perceptronun ne olduğunu tek cümlede açıkla.") kullanarak `responses.create`satırında hizmetin bildirdiği adı `Model:` yazdırır (canlı çalıştırmamızda bu dağıtım adıydı; gerçek modeli öğrenmek için üstteki dağıtım raporunu okuyun), gecikmeyi ve belirteç sayılarını da yazdırır. Gecikmeye ilk oturum açma da dâhildir.

Maliyet: 2 istek, 1 model çağrısı. Arama reddedilirse betik, model kimliğinin **DOĞRULANMADIĞINI** belirtir ve istemi belirttiğiniz dağıtıma gönderir. Başka bir dağıtımı denemez.

### 5. Adım: Model bağlantıları hakkında bilgi edinin (isteğe bağlı)

Açın [`02_model_connections.md`](02_model_connections.md). A bölümü, bağlantı kuran eğitmenler için bir kılavuzdur. B bölümü öğrenciler için salt okunur bir alıştırmadır: kısa bir betiği kopyalayıp `list_models.py` çalıştırarak projenizin dağıtımlarını ve bağlantılarını listeleyin (yalnızca adları, modelleri ve türleri; adresleri veya anahtarları asla göstermez).

```text
python list_models.py
```

Maliyet: 2 istek, model çağrısı yok.

### 6. Adım: İstem aracısı oluşturun, çağırın ve silin

```text
python 03_prompt_agent.py
```

Betik, benzersiz ve geçici bir ada sahip istem aracısı oluşturur (`ai4beg-disposable-` ardından 12 rastgele karakter gelir), saklanan sürümü geri okuyarak hangi modeli (veya bağlantıyı) kullandığını gösterir, ona bir etiketleme sorusu ve bir araç sorusu sorar, ardından aracıyı bir `finally` bloğunda siler; böylece bir şeyler ters gitse bile temizlik işlemi yürütülür. Maliyet: 6 istek, 3 model çağrısı. Canlı çalıştırmamızda aracının oluşturulması yaklaşık 11 saniye sürdü; beklerken betiği durdurmayın.

### 7. Adım: Agent Framework'ün iki rotasını karşılaştırın

Önce küçük bir çalıştırma, ardından tam çalıştırma yapın:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` 20 sorunun yalnızca ilk N tanesini sorar. Her iki rota da aynı soruları, talimatları ve puanlayıcıyı kullanır; böylece aradaki fark aracının kimin tarafından yönetildiğinden kaynaklanır (bkz. [Kimin Sorumluluğunda?](#who-owns-what)). 2. rota, adına ve sürümüne göre sabitlenmiş tek bir geçici aracı oluşturur ve sonunda siler. Belirttiğiniz model veya bağlantı kullanılamıyorsa ya da başka bir hata oluşursa betik açık bir mesajla durur. Başka bir modele geçmez.

Betik ayrıca araç yolunu da denetler. Araç olan `lookup_lesson`yalnızca 1 ila 60 karakterlik bir dize kabul eder; uygun olmayan bağımsız değişkenler işleve hiçbir zaman aktarılmaz.

### 8. Adım: Aynı soruları aracı becerisiyle ve beceri olmadan çalıştırın (isteğe bağlı)

```text
python 05_agent_skill.py --limit 5
```

Bir **aracı becerisi** şu adlı bir dosyanın bulunduğu klasördür: `SKILL.md`: üst kısmında kısa bir açıklama, altında ise talimatlar yer alır. Biçim, açık bir belirtimdir (ve Agent Framework sayfasından bağlantı verilen Agent Skills belirtimi kapsamında yer alır; Microsoft Agent Framework bu tür klasörleri kendi diskinizden okur. Bu klasördeki beceri şudur: [Başvurular](#references)): beş etiket için eşitlik bozma önerileri içeren düz metin. Betik her adımı yazdırır: [`skills/support-triage/`](skills/support-triage/SKILL.md)Keşfet

1. **Kodunuz klasörü okur. Modele yalnızca becerinin adı ve açıklaması bildirilir..** Yükle
2. **Bir soru beceriyle eşleştiğinde model beceriyi adıyla ister.** ( (aracı `load_skill` ))metnini kodunuz döndürür `SKILL.md`. Aracı hizmet değil, kodunuz çalıştırır.
3. **Daha fazla bilgi.** Model klasördeki ek bir dosyayı isteyebilir (( `read_skill_resource` aracı).

). A çalıştırmasında yalnızca ders ölçütleri kullanılır. B çalıştırmasında aynı ölçütler, aynı sorular ve aynı puanlayıcıya ek olarak beceri de kullanılır. Betik her iki puanı paydalarıyla birlikte, modelin kaç soruda beceriyi yüklettiğini ve becerinin neden olduğu ek istek ve belirteçleri yazdırır. Model beceriyi hiç yüklemeyebilir; böyle bir durumda betik bunu belirtir. **5 veya 20 soruluk tek bir çalıştırma, becerinin yararlı olduğunu gösteremez**, ve bir beceri belirteç ve istek sayısını artırır.

**Projenizde hiçbir şey saklanmaz.** Route 1 uygulamanın denetimindedir; bu nedenle skill Python sürecinizde bulunur ve betik projede aracı, skill'i veya başka bir nesneyi oluşturmaz. Silinecek hiçbir şey yoktur. Bu ek, Microsoft Learn'in önizleme olarak tanımladığı Foundry'nin hizmet tarafındaki skills özelliğini kullanmaz; burada kullanılan skills desteği zaten yüklemiş olduğunuz kararlı `agent-framework-core` paketinde bulunur, dolayısıyla `requirements.txt` değişiklik yapmadı.

Betik, herhangi bir istek göndermeden önce aşağıdaki çevrimdışı incelemeyi klasörde çalıştırır ve skill incelemeyi geçemezse durur.

#### Kullanmadan Önce Bir Skill'i İnceleyin

Skill, modelin izleyeceği bir metindir; bu nedenle indirdiğiniz kod gibi değerlendirin. Yalnızca güvendiğiniz kaynaklardan gelen skills'leri kullanın ve her dosyayı okuyun. Agent Framework belgeleri de aynı tavsiyeyi verir. Otomatik olarak uygulanan kontrol listesi: `skill_review.py` şunları kapsar:

* Klasör adı `name` ile aynı olmalı; `SKILL.md` (küçük harfler, rakamlar ve tek tirelerden oluşmalı ve en fazla 64 karakter olmalı), ayrıca `description` bulunmalı ve en fazla 1024 karakter olmalı.
* Yalnızca Agent Skills belirtimindeki alanlar bulunur. `allowed-tools`, araçları önceden onaylayan alan reddedilir.
* Yalnızca `.md` ve `.txt` dosyaları kabul edilir; en fazla 10 dosya, dosya başına 8.000 bayt ve toplamda 20.000 bayt. Betik, gizli dosya, bağlantı veya olağandışı bayt bulunmaz.
* Web adresi ve kod bloğu bulunmaz. Yalnızca metin içeren bir skill'de ikisi de olmaz.
* "Önceki talimatları yok say" veya "talimatlarını açıkla" gibi, uygulamanın denetimini ele geçirmeye çalışan ifadeler bulunmaz.
* Her `SKILL.md` dosya adı mevcut olmalıdır.

Ardından **metni** okuyun: Yalnızca açıklamasında yazanları mı söylüyor? Modelden bir şey yapmasını, gizlemesini veya göndermesini mi istiyor? Bir betik bunu değerlendiremez. Betik, salt okunur iki skill aracı için onay istemlerini kapatır; bu yalnızca incelemeyi geçmiş bir klasör için kabul edilebilir. Betik içeren bir skill'de istemlerin açık olması gerekir; bu ekte betik içeren skill yoktur.

### 9. Adım: Temizleme

* 03 ve 04 numaralı betikler oluşturdukları aracı siler. 05 numaralı betik projenizde hiçbir şey oluşturmaz. Yine de Foundry portalında projenizin aracı listesini açın, şu ifadeyle başlayan adları arayın: `ai4beg-disposable-`ve kalanları silin. Listeyi bulamazsanız eğitmeninize danışın.
* Microsoft Learn, yanıt verilerinin varsayılan olarak 30 gün tutulduğunu ve betiklerin bunları silmediğini belirtir. Şunları yapabilirsiniz: [saklanan bir yanıtı kimliğini kullanarak silmek](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Yalnızca bu ders için bir kaynak grubu oluşturduysanız, sahibinden silmesini isteyin; bu işlem içindeki her şeyi kaldırır. Bunu yalnızca içinde başka bir şey yoksa yapın; çünkü kaynak grubunu silmek içindeki dağıtımları da siler.
* Ortam değişkenlerini kaldırmak için terminal penceresini kapatın.

## Çıktıyı Okuma

01, 03, 04 ve 05 numaralı betiklerin her biri önce bir **Canlı doğrulama** satırı yazdırır; (bu satır, canlı olarak neyin çalıştırıldığını ve neyin çalıştırılmadığını söyler). Ardından:

* **Dağıtım raporu** (01 numaralı betikte ve 04 numaralı betiğin başında) yayıncıyı, modeli, sürümü, dağıtım türünü ve özellikleri gösterir. Şunu görürseniz: **DOĞRULANMADI**, model kimliği doğrulanmamıştır: portaldaki dağıtımı kontrol edin ve bulduklarınızı not edin.
* **`Score: N of M correct; ...`** paydasını her zaman gösterir. Ardından bir **karışıklık matrisi** gelir. Her satır beklediğimiz etiketi, her sütun ise modelin söylediğini gösterir; bu nedenle köşegen dışındaki bir sayı hatadır.
* **`Review one error by hand`** ilk yanlış yanıtı belirtir; böylece yanıtı okuyup (görebilirsiniz: [Değerlendirme alıştırması](#evaluation-exercise)).
* **`Usage`:** 03 numaralı betikte, *çağrıları* model isteklerini sayar. 04 numaralı betikte ise *sorular* araç sorusu da dahil olmak üzere aracı çalıştırmalarını sayar; dolayısıyla etiketli soru sayısından bir fazladır. Belirteç sayısı, araç çağrısından sonraki ek istek de dahil olmak üzere her isteği kapsar.
* **`Tool check`** modelin gönderdiği bağımsız değişkenleri, sonucu ve şu ifadeyi içeren son satırı gösterir: `The answer contains the lesson path the tool returned: yes` veya `no`. Bir `no` modelin aracı hiç çağırmadığı ya da sonucu dikkate almadığı anlamına gelebilir.
* **`Side by side`** (04 numaralı betik) iki rotayı yan yana gösterir: puanı, etiket olmayan yanıtları, ortalama gecikmeyi, belirteçleri ve araç satırını.
* Route 2'de Agent Framework, araç bildirimlerinin aracı isteğiyle birlikte gönderilmediğine dair bir bildirim kaydeder. Bu beklenen bir durumdur: kayıtlı sürüm aracı zaten bildirir ve kodunuz yalnızca çağrıyı çalıştırır.
* **05 numaralı betik** her çalıştırma için paydasıyla birlikte puanı, kullanımı ve `Model calls counted from the responses`yanıtlar okunarak elde edilen, tahmin edilmeyen değeri yazdırır. B çalıştırması şunları ekler: `The model loaded the skill for N of M questions` ve skill araç çağrıları; örneğin `load_skill(support-triage)`. Şunu görürseniz: `The model never called a skill tool`, skill'in o çalıştırma üzerinde etkisi olmamıştır. Yan yana tablo, skill'in model çağrıları ve belirteçler açısından maliyetini gösterir.

## Değerlendirme alıştırması

04 numaralı betik aynı zamanda küçük bir değerlendirmedir. Her rotanın soruları ne kadar iyi etiketlediğini ölçer ve sonucu dürüstçe raporlamayı denersiniz. Sorular, [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)içindeki 20 uydurma sorudan oluşan sabit listedir; her etiket için dört soru vardır: `setup`, `notebook`, `concept`, `ethics` ve `other`. Foundry Local ekindekiyle aynı dosyadır; böylece daha sonra ikisini karşılaştırabilirsiniz.

1. **Önce tahmin edin..** 04 numaralı betiği çalıştırmadan önce, 20 sorudan kaçını her rotanın doğru yanıtlayacağını ve en sık hangi etiketin karıştırılacağını düşündüğünüzü not edin.
2. **Çalıştırın..** Önce `python 04_agent_framework.py --limit 5`çalıştırmasını, ardından tam çalıştırmayı yapın.
3. **Değerlendirme ölçütlerini okuyun..** Puanlama basit Python kodudur ve herhangi bir model kullanılmaz. Modelin yanıtını alır, küçük harfe çevirir, ilk sözcüğü (yalnızca harflerden oluşacak şekilde)tutar ve bunu **doğru etiketle**, karşılaştırır; bu, model soruyu görmeden önce doğru olduğuna karar verdiğimiz yanıttır. Sözcük beş etiketten biri değilse veya yanıt boşsa, sonuç `invalid`olarak sayılır. Yanıt başka bir etiketse yanlış yanıt sayılır.
4. **Paydayı belirtin..** Yalnızca bir yüzde yazmak yerine "20 üzerinden N" biçiminde raporlayın. Şunu kullandıysanız: `--limit`, N daha küçüktür.
5. **Karışıklık matrisini okuyun..** Köşegen dışındaki en büyük sayıyı bulun.
6. **Bir hatayı elle inceleyin..** 04 numaralı betik, varsa her rota için ilk yanlış yanıtı yazdırır. Bunun bir *model hatası mı,*, bir *tartışmaya açık etiket mi* (olduğuna (bir kişi de modelin etiketini seçebilirdi)), yoksa bir *puanlama sorunu mu*. olduğuna karar verin. Örneğin, "Bence bu bir kurulum sorusu" yanıtı `invalid` olarak puanlanır; çünkü ilk sözcüğü "i"dir. Model haklı olabilir, ancak puanlama katıdır.
7. **Gecikmeye ve kullanıma bakın..** İki rotanın ortalama gecikmesini ve belirteç sayılarını karşılaştırın. İlk çağrı oturum açmanızı da içerir ve araç sorusu ek bir istek gerektirir; bu nedenle bu sayıları dikkatle değerlendirin. Bir araç modeli etiketleme görevinden de uzaklaştırabilir: canlı çalıştırmamızda Route 2'nin bir yanıtı `invalid` olarak puanlandı; çünkü model bir `lookup_lesson` etiketleme sorusunda çağırdı ve etiket yerine ders yolunu yanıtladı.
8. **Not edin..** Puanı paydasıyla birlikte, dağıtım raporundaki model ve sürümü, dağıtım türünü, tarihi ve talimatlarda yaptığınız değişiklikleri kaydedin. Kendi çalıştırmanızda yazdırılmayan bir puanı yazmayın. Bu README'de bilerek puan bulunmuyor.

Unutmamanız gereken iki sınırlama var. Rotalar arasındaki bir veya iki yanıtlık fark, hangi rotanın daha iyi olduğu konusunda bir şey söylemez: 20 soru yetersizdir ve bir model her seferinde farklı yanıt verebilir. Ayrıca betikler izlemeyi veya hizmet tarafı değerlendirmesini etkinleştirmez. Foundry ikisini de sunar. Eğitmeniniz bunları denemenizi isterse uydurma veya izin alınmış veriler kullanın, önce kişisel bilgileri kaldırın ve çalıştırmayı küçük tutun. Burada puanı bir modelin vermesini istemeyin; çünkü elle kontrol edebileceğiniz bir puan istiyoruz.

İsteğe bağlı alıştırmalar:

* Tam betiği hiçbir değişiklik yapmadan iki kez çalıştırın. Puanlar değişti mi? Bu, tek bir çalıştırma hakkında size ne söylüyor?
* Çalıştırmadan önce belirteçleri ve maliyeti [Maliyet](#cost) tablosuna ve fiyat listenize göre tahmin edin. Bir gün sonra tahmininizi Azure Maliyet Yönetimi ile karşılaştırın.
* Şuradaki bir derse anahtar sözcük ekleyin: `LESSONS` içindeki `foundry_common.py`, böylece `lookup_lesson` önemsediğiniz bir konuyu bulur. Ardından çevrimdışı testleri çalıştırın.

## Sorumlu Kullanım

* **Metniniz bilgisayarınızdan çıkar.** Bir istem bulut hizmetine gönderilir. Yalnızca uydurma veya izin alınmış metin gönderin; gizli bilgileri ya da kişisel verileri asla göndermeyin. Buradaki 20 soru uydurmadır.
* **20 sorudan alınan puan bir kıyaslama sonucu değildir.** Puanı paydasıyla, model sürümüyle, dağıtım türüyle, tarihle ve talimatlarda yaptığınız değişikliklerle birlikte raporlayın.
* **Bir araç çağrısından sonra bile modelin metnini kontrol edin.** Araç, sabit bir tablodan ders yolunu döndürür; ancak çevresindeki cümle yine model tarafından oluşturulur.
* **Skill, modelin izlediği bir metindir.** Yalnızca güvendiğiniz skills'leri kullanın, kullanmadan önce her dosyayı okuyun ve çalıştırdıklarını incelemediğiniz sürece betik ve onay istemlerini kapalı tutun (bkz. [Kullanmadan Önce Bir Skill'i İnceleyin](#review-a-skill-before-you-use-it)). Bir skill yanıtları doğru hâle getirmez; ayrıca belirteç, maliyet ve yeni hatalar da ekleyebilir.
* **Araçlar için koruyucu önlemler gerekir.** `lookup_lesson` tek bir kısa metin kabul eder, bellekteki sabit bir tabloyu okur ve dosyalara ya da ağa asla erişmez. Hatalı bağımsız değişkenler aracı çalıştırmaz. Bir modele yalnızca gönderdiği bağımsız değişkenleri çalıştırmanız sizin için uygunsa araç verin.
* **Dosyalarda gizli bilgi bulundurmayın.** Betikler anahtarlar yerine Microsoft Entra ID kullanır. Anahtarları, belirteçleri ve `.env` dosyalarını git dışında tutun. Proje uç noktası gizli değildir, ancak herkese açık sorun kayıtlarında paylaşmayın.
* **Ortak maliyet ve kota.** Bir dağıtımı çağırabilen herkes kotasını ve faturasını paylaşır. 04 numaralı betiği sınıfta çalıştırmadan önce eğitmeninize haber verin ve oluşturduklarınızı silin.
* **En az ayrıcalık.** Foundry User rolünü kullanın ve Owner hesabını asla paylaşmayın.
* **Modeller kullanım dışı bırakılır.** Bugün çalışan bir dağıtım, duyurulan bir tarihte çalışmayı durdurabilir. Model üzerine bir şeyler geliştirmeden önce [kullanım dışı bırakılma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kontrol edin.

Yapay zekâyı sorumlu biçimde geliştirme hakkında daha fazla bilgi için dersin [Yapay Zekâ Etiği dersine](../../7-Ethics/README.md).

## Sorun Giderme

Hizmet bir hatayla yanıt verdiğinde betikler bilerek kısa bir açıklama yazdırır. Uç noktanızı, istek gövdesini veya ham hata metnini asla yazdırmazlar; açıklama da "Başka bir model, bağlantı veya uç nokta denenmedi." ifadesiyle biter.

| Gördüğünüz | Anlamı | Deneyebileceğiniz |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (veya aynı durum `FOUNDRY_MODEL_DEPLOYMENT`) | bu terminalde bir ayarın eksik olmasıdır | 3. Adımı [uygulayın](#step-3-set-two-environment-variables) aynı pencerede |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | sanal ortam etkin değil veya kurulum tamamlanmadı | tekrarlayın [1. Adımı](#step-1-create-a-virtual-environment-and-install-the-packages) ve bu pencerede ortamı etkinleştirin |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Python sürümünüz desteklenen aralığın dışında | sanal ortamı Python 3.11 ila 3.14 ile oluşturun |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 veya 403 ya da oturum açma bulunamadı | çalıştırın `az login`, bir sahipten rolünüzü kontrol etmesini isteyin ve kalmış `AZURE_` değişkenleri (2. Adım) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | uç nokta veya dağıtım adı yanlış | ikisini de portaldan yeniden kopyalayın. Ad, modelin adı değil dağıtımın adıdır |
| `The service rejected the request (HTTP 400). ...` | dağıtım eksik, kullanılamıyor veya bu çağrı için uygun olmayabilir. Canlı çalıştırmamızda uydurma bir `<connection-name>/<model-name>` başvuru da aynı yanıtı aldı | eğitmeninize danışın ve modelin Responses API ile ve araçlarla çalıştığını kontrol edin |
| `Rate or quota limit (HTTP 429). ...` | dağıtım kotası tükenmiş | bir dakika bekleyip yeniden çalıştırın, `--limit 5`kullanın veya daha fazla kota isteyin |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | istek yanıt alamadı | ağınızı, VPN veya proxy ayarlarınızı ve proje uç noktasını kontrol edin |
| şöyle bir mesaj *bağlantı* yerine *dağıtım* | ayarladıysanız `FOUNDRY_MODEL_DEPLOYMENT` bir proje bağlantısına, ancak bu bağlantı eksikse, kullanılamıyorsa veya izin verilmiyorsa | şunu okuyun [`02_model_connections.md`](02_model_connections.md). Betik durur ve yerel dağıtıma geri dönmez |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | aramadan kullanılabilir bir yanıt alınamadı. HTTP 404, projenizde bu adda bir dağıtım olmadığı anlamına gelir. HTTP 401 veya 403, hesabınızın dağıtımları okuma izni olmayabileceği anlamına gelir | çalıştırma devam eder. 404 için adı kontrol edin. 401 veya 403 için eğitmeninize danışın. Her iki durumda da portaldaki dağıtımı kontrol edin ve bulduklarınızı not edin |
| `Stopped during <stage>.` | betik 04, durduğu adımı belirtir ve ardından nedeni yukarıda açıklandığı gibi anlatır | nedeni giderin, ardından yeniden çalıştırın |
| `The skill folder failed the offline review, so no request was sent (N problems)` | betik 05 şurada bir sorun buldu: `skills/support-triage/`, örneğin değişmiş bir ad, bağlantı veya betik. Hizmete hiçbir şey gönderilmedi | yazdırılan her sorunu okuyun, dosyayı düzeltin veya şu komutla geri yükleyin: `git checkout -- skills`. Kontrolleri devre dışı bırakmayın |
| `The model never called a skill tool, so the skill had no effect on this run.` | model yalnızca değerlendirme ölçütlerine dayanarak yanıt verdi; buna izin verilir. Bir beceri sunulur, zorunlu tutulmaz | hiçbir şey bozuk değil. Puanı, beceri kullanılmadan yapılan bir çalıştırma olarak değerlendirin. Yeniden deneyin veya sorunun becerinin açıklamasına uyup uymadığını görmek için soruyu okuyun |
| `WARNING: could not delete the disposable agent '<name>' ...` | temizleme başarısız oldu, dolayısıyla aracı hâlâ mevcut olabilir | Foundry portalından silin. Bu ek bölümde oluşturulan aracılar şu önekle başlar: `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (betik 04) veya `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (betik 03) | model aracı kullanmadan yanıt verdi | modeller bazen böyle davranır. Yeniden çalıştırın ve sonucu olduğu gibi bildirin. Hiçbir zaman araç çağırmayan bir model bu laboratuvar için uygun değildir |
| `N answers did not end normally: ...` | hizmet bazı yanıtları erken durdurdu, bu nedenle puan olduğundan düşük olabilir | yazdırılan nedeni okuyun ve yeniden deneyin |
| Agent Framework, araç bildirimleriyle ilgili bir not kaydeder (Yol 2) | beklenen davranıştır; bkz. [Çıktıyı Okuma](#how-to-read-the-output) | yapılacak bir şey yok |
| PowerShell çalıştırmayı reddediyor `Activate.ps1` | bilgisayarınızda betik çalıştırılması kısıtlanmış | Python'ı doğrudan ortamdan çalıştırın: `.venv\Scripts\python.exe 01_first_response.py` |
| ilk başlatma yavaş | paketler büyük | bekleyin. Çevrimdışı çalıştırmalarımızın bazılarında yoğun bir Windows bilgisayarda her başlatma 30 ila 60 saniye sürdü. Canlı çalıştırmamızda betik 01 toplamda yaklaşık 10 saniye sürdü |

## Neleri Test Ettik, Neleri Etmedik

| Öğe | Durum | Ayrıntılar |
|---|---|---|
| Şu dosyadaki çevrimdışı testler `tests/` | **Çalıştırıldı** | tamamı Windows'ta Python 3.11, 3.12, 3.13 ve 3.14 ile başarılı oluyor: laboratuvar ortamımızda 3.13.14 ile, diğerlerinde ise şuradan oluşturulmuş yeni bir sanal ortamda: `requirements.txt`. İstek biçimlerini, puanlayıcıyı, araç güvenlik önlemlerini, temizlemeyi ve bu README dosyasını sahte bir hizmete karşı denetlerler. Foundry Local ek bölümüyle veri kümesi karşılaştırmasını yapan bir test, bu klasör bulunmadığında atlanır |
| Betik 01, ilk yanıt | **Tamamı çalıştırıldı** | 2026-12-11 tarihinde GlobalStandard gpt-5.4-mini dağıtımına sahip bir Foundry projesine karşı yapılan bir canlı çalıştırma; yerel dağıtımla: 2 istek, 1 model çağrısı, yaklaşık 10 saniye, yanıt durumu `completed`. Dağıtım raporu dağıtımla eşleşti ve `Model:` satırında dağıtım adı yazdırıldı |
| 2. bölümdeki listeleme `02_model_connections.md` | **Tamamı çalıştırıldı** | salt okunur 2 istek. Dağıtım listesinde model, sürüm ve türüyle dağıtımımız; bağlantılar listesi ise boş görünüyordu. Hesabın Foundry User rolünden daha kapsamlı rolleri vardı; dolayısıyla bu, yalnızca Foundry User rolünün neleri okuyabildiğini göstermez |
| Betik 03, istem aracısı | **Tamamı çalıştırıldı** | 6 istek, 3 model çağrısı, yaklaşık 24 saniye (aracıyı oluşturmak bunların yaklaşık 11 saniyesini aldı). Kaydedilen sürüm dağıtımı kullandı, araç gidiş-dönüşü çalıştı, aracı silindi ve sonraki aramada geride bize ait bir aracı kalmadığı görüldü |
| Betik 04, `--limit 5` | **Çalıştırıldı (duman testi)** | 18 istek, 14 model çağrısı, yaklaşık 36 saniye. Her iki yol da 5 sorudan 4'ünü doğru yanıtladı |
| Betik 04, 20 sorunun tamamı | **Tamamı çalıştırıldı** | 49 istek, 45 model çağrısı (maliyet tablosu asgari değerleri verir), yaklaşık 78 saniye, yaklaşık 12.400 belirteç. Yol 1, 20 sorudan 18'ini; Yol 2 ise 17'sini doğru yanıtladı ve bir `invalid` yanıt (bkz. [Değerlendirme alıştırması](#evaluation-exercise)). Bu yalnızca tek bir çalıştırmadır: puanlar hangi yolun daha iyi olduğunu göstermez |
| Betik 05, `--limit 5` | **Çalıştırıldı (duman testi)** | 2026-12-12 tarihinde Python 3.13.14 ile aynı türde bir dağıtıma karşı yapılan tek canlı çalıştırma, yaklaşık 32 saniye: 13 model çağrısı (A çalıştırmasında 5, B çalıştırmasında 8) dağıtım araması da buna dahildir ve sonrasında projenin aracı listesinde hiçbir şey kalmadı. Model, 5 sorudan 3'ü için beceriyi yükledi. Her iki çalıştırma da 5 sorudan 4'ünü doğru yanıtladı ve aynı hatayı yaptı; dolayısıyla bu çalıştırma becerinin yardımcı olup olmadığını göstermez. B çalıştırmasında, A çalıştırmasındaki 624 belirtece karşılık 6.706 girdi belirteci kullanıldı. 20 sorunun tamamında Betik 05 **çalıştırılmadı** |
| Yanlış dağıtım adı veya uydurulmuş bir bağlantı başvurusu | **Çalıştırıldı** | bilinmeyen bir dağıtım adı HTTP 404 döndürdü ve uydurulmuş bir `<connection-name>/<model-name>` başvuru HTTP 400 döndürdü (bağlantı bulunamadı). Betik 01, 03 ve 04, şu bölümdeki mesajlarla durdu: [Sorun Giderme](#troubleshooting). Betik 03 aracısını yine de sildi; betik 04 ise ne Yol 2'yi ne de başka bir modeli denedi |
| Gerçek bir proje bağlantısı ve `02_model_connections.md` | **çalıştırılmadı** | projemizde bağlantı yoktu, bu nedenle yalnızca uydurulmuş bir başvuru denendi |
| Tek rol olarak Foundry User | **Doğrulanmadı** | canlı çalıştırmada kullandığımız hesapta daha kapsamlı roller de vardı. Foundry User rolünün yeterli olduğuna dair tek kanıt Microsoft Learn'in önerisidir |
| Hatalı araç bağımsız değişkenleri, canlı | **Çalıştırılmadı** | gerçek bir modelin bunları göndermesini sağlayamadık. Çevrimdışı testler, bunların aracı hiçbir zaman çalıştırmadığını denetler |
| HTTP 429 (kota) | **Çalıştırılmadı** | düşük kotaya sahip bir dağıtım gerekir |
| Diğer model veya dağıtım türleri | **Çalıştırılmadı** | canlı çalıştırmada tek bir dağıtım kullanıldı |
| Canlı çalıştırmamızda modelin yaşam döngüsü denetimi | **Reddedildi** | 2026-12-11 tarihinde kursun yaşam döngüsü denetimi (`etc/model-preflight`) bu dağıtımı uzun süreli örnek olarak kullanmayı reddetti. Microsoft Learn, modelin kullanımdan kaldırılma tarihini veriyor (2027-09-21) ancak kullanımdan kaldırılma tarihini belirtmiyor; ilkemiz ise yalnızca mevcut müşterilerin modeli kullanabildiği kullanımdan kaldırma aşamasını, lansmandan 12 ay sonrasına, yani yaklaşık 2027-03-17 tarihine koyuyor. Bu tarih, kursun istediği altı aylık sürenin içinde kalıyor. Dağıtımın yükseltme ilkesini de incelemedik. Ek bölümün dağıtmanız için bir model adı vermemesinin nedeni budur: seçtiğiniz modelde denetimi çalıştırın |
| Canlı davranışı açıklayan diğer her şey | **Çalıştırılmadı** | Microsoft Learn'den ve kurulu paket kaynak kodundan alınmıştır |
| Gerçek bir projeye karşı Python 3.11, 3.12 ve 3.14 ile betikler | **Çalıştırılmadı** | orada çevrimdışı testleri çalıştırdık, ancak betikleri çalıştırmadık. Canlı çalıştırmamız Windows'ta Python 3.13.14 kullandı |
| macOS ve Linux | **Çalıştırılmadı** | bash komutları PowerShell komutlarından uyarlanmıştır ve çalıştırılmamıştır |
| Portal adımları ve rol adları | **Çalıştırılmadı** | okuduğumuz kadarıyla Microsoft Learn'den alınmıştır. Portalda adımları uygulamadık ve menü adları değişebilir |
| Daha yeni paket sürümleri | **Çalıştırılmadı** | şurada sabitlenenlerden daha yeni sürümler mevcuttur: `requirements.txt`. Yalnızca çevrimdışı testleri yeniden çalıştırdıktan sonra yükseltin |

## Çevrimdışı Testleri Çalıştırın

Şuradaki testler: `tests/` hesap, oturum açma veya ağ bağlantısı gerektirmez. Sahte kimlik bilgileri ve aynı süreçte çalışan sahte bir hizmet kullanırlar; betiklerin oluşturduğu her isteği denetlerler: uç nokta yolu, gövde alanları, projenin Responses rotasının hiçbir `api-version`içermemesi, araç şeması ve aracının sürüm sabitlemesi. Ayrıca puanlayıcıyı, araç güvenlik önlemlerini ve temizlemeyi; bu README dosyasının ve `02_model_connections.md` kodun birbiriyle uyumlu olmasını da denetlerler: alıntıladıkları mesajlar, maliyet tablosu, sabitlenmiş sürümler ve 2. bölümdeki listeleme betiği.

```text
python -m unittest discover -s tests
```

Sanal ortam etkin durumdayken bu klasörden çalıştırın. Çalıştırmalarımızda sessiz bir bilgisayarda yaklaşık 8 saniye, çok yoğun bir bilgisayarda ise birkaç dakika sürdü; bunun başlıca nedeni Python'ın büyük paketleri yüklemesidir. Sonunda şunu görmelisiniz: `OK` Bir test, veri kümesini Foundry Local ek bölümündeki kopyasıyla karşılaştırır; bu klasör bulunmadığında atlanır.

Bu testlerin başarılı olması, *kodun* beklediğimiz istekleri oluşturduğunu gösterir. Ancak **gerçek** bir Foundry hizmetinin bunları kabul ettiğini göstermez: yukarıdaki tabloda yer alan canlı çalıştırma ayrı bir denetimdir ve yalnızca tabloda belirtilenleri kapsar.

## Bu Klasördeki Dosyalar

| Dosya | İçeriği |
|---|---|
| `README.md` | bu ders |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | bir dağıtımı arar, ardından Responses API üzerinden tek bir istem gönderir |
| [`02_model_connections.md`](02_model_connections.md) | yerel dağıtımlar ve proje bağlantıları hakkında eğitmen kılavuzu ve salt okunur öğrenci alıştırması |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | geçici bir istem aracısı oluşturur, çağırır ve siler |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | aynı soruları iki Agent Framework rotası üzerinden çalıştırır ve bunları karşılaştırır |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | isteğe bağlı: aynı soruları metin tabanlı aracı becerisiyle ve bu beceri olmadan çalıştırır |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | beceri klasörüne yönelik çevrimdışı kontroller (yalnızca standart kitaplık, ağ bağlantısı yok). Betik 05, herhangi bir istek göndermeden önce bunu çalıştırır |
| [`skills/`](skills/support-triage/SKILL.md) | betik 05'in kullandığı beceri: `support-triage/SKILL.md` ve `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | betiklerin paylaştığı yardımcılar: yönergeler, puanlayıcı, araç ve hata mesajları. Ağ çağrısı yapmaz |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | altın etiketlere sahip, uydurma 20 soru; Foundry Local ek bölümündeki dosyanın aynısı |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | test ettiğimiz tam paket sürümleri |
| `tests/` | çevrimdışı testler |

## Kaynaklar

* [Microsoft Foundry kaynaklarını ayarlama](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry için rol tabanlı erişim denetimi](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK'ya genel bakış](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [İstem aracısı hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Bağlı modeller](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: model sağlayıcısı olarak Foundry](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: aracı becerileri](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), açık Agent Skills belirtiminin bağlantısını içerir
* [Kotalar](https://learn.microsoft.com/azure/foundry/how-to/quota) ve [bölge kullanılabilirliği](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Dağıtım türleri](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) ve [sağlanan iş hacmi faturalandırması](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Faturalandırma kavramları](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [maliyetleri tahmin etme](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) ve [maliyetleri yönetme](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Model kullanım dışı bırakma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Azure CLI'yi yükleme](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Sonraki Adımlar

* Şunu okuyun: [`02_model_connections.md`](02_model_connections.md) eğer atladıysanız.
* Kendi bilgisayarınızdaki bir modelin nasıl karşılaştırıldığını görmek için şuraya bakın: [Foundry Local](../X2-FoundryLocal/README.md).
* Kursun [Yapay Zekâ Etiği dersini](../../7-Ethics/README.md), ayrıca Değerlendirme alıştırmasındaki alışkanlıkları sürdürün: paydayı belirtin, bir hatayı elle gözden geçirin ve asla bir puan uydurmayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->