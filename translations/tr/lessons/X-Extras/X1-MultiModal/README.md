# Çok Modlu Ağlar

Transformer modellerinin NLP görevlerini çözmedeki başarısının ardından, benzer mimariler bilgisayarlı görüye de uygulandı. Çok modlu modeller; görüntüler ve metin gibi farklı veri türlerini birleştirir. Bu derste, görüntüleri metinle eşleştiren CLIP'i ve ardından metinden görüntü oluşturan üreticileri tanıtıyoruz: DALL·E (artık kullanılmayan, tarihçe amacıyla tutulan bir model) ve onun yerini alan, barındırılan metinden görüntü oluşturma modelleri.

## Karşıtlıkçı Dil-Görüntü Ön Eğitimi (CLIP)

CLIP'in temel fikri, metin istemlerini bir görüntüyle karşılaştırabilmek ve görüntünün istemle ne ölçüde örtüştüğünü belirlemektir.

![CLIP, eşleştirilmiş temsilleri karşılaştırmak için ayrı görüntü ve metin kodlayıcıları kullanır](../../../../../translated_images/tr/clip-arch.b3dbf20b4e8ed8be.webp)

> *Görsel kaynağı: [OpenAI'nin CLIP blog yazısı](https://openai.com/index/clip/)*

Model, İnternet'ten alınan görüntüler ve bunların açıklamalarıyla eğitilir. Her bir toplu iş için N adet (görüntü, metin)çifti alır ve bunları bazı vektör temsillerine dönüştürürüz: I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Ardından bu temsiller eşleştirilir. Kayıp işlevi, bir çifte karşılık gelen vektörler arasındaki kosinüs benzerliğini en üst düzeye çıkaracak şekilde tanımlanır; örneğin (I<sub>i</sub> ve T<sub>i</sub>)arasındaki benzerliği artırır, diğer tüm çiftler arasındaki kosinüs benzerliğini ise azaltır. Bu yaklaşımın adı bu nedenle **karşıtlıkçı**.

CLIP modeli ve kitaplığı şu adreste bulunabilir: [OpenAI'nin GitHub deposu](https://github.com/openai/CLIP). Yaklaşım şu kaynakta açıklanmıştır: [OpenAI'nin CLIP blog yazısı](https://openai.com/index/clip/)ve daha ayrıntılı olarak şu makalede: [Doğal Dil Denetiminden Aktarılabilir Görsel Modeller Öğrenme](https://arxiv.org/pdf/2103.00020.pdf).

Bu model önceden eğitildikten sonra, benzerlik puanları elde etmek için ona görüntüler ve metin istemleri verebiliriz. Puanlara softmax uygulamak, açıklamanın doğru olduğuna dair kalibre edilmiş olasılıklar değil, verilen adaylara göreli değerler üretir. Puanlar ve tahminler, seçilen istemlere ve alternatiflere bağlıdır. CLIP birkaç görevde kullanılabilir:

**Görüntü Sınıflandırma**

Diyelim ki görüntüleri kediler, köpekler ve insanlar arasında sınıflandırmamız gerekiyor. Bu durumda modele bir görüntü ve bir dizi metin istemi verebiliriz:: "*bir kedinin resmi*", "*bir köpeğin resmi*", "*bir insanın resmi*". En yüksek benzerlik puanına sahip istemi seçin; ancak doğru açıklamanın seçenekler arasında bulunmayabileceğini unutmayın.

![Aynı CLIP şeması: Her görüntü, bir tabloda her metin istemine göre puanlanır; sınıflandırmada görüntünün satırındaki en yüksek puan seçilir](../../../../../translated_images/tr/clip-class.3af42ef0b2b19369.webp)

> *Görsel kaynağı: [OpenAI'nin CLIP blog yazısı](https://openai.com/index/clip/)*

**Metin Tabanlı Görüntü Arama**

Tersini de yapabiliriz. Bir görüntü koleksiyonumuz varsa, bu koleksiyonu ve bir metin istemini modele verebiliriz; böylece belirli bir isteme en çok benzeyen görüntüyü elde ederiz.

## ✍️ Örnek: [Görüntü Sınıflandırma ve Görüntü Arama için CLIP Kullanımı](Clip.ipynb)

CLIP'i çalışırken görmek için [Clip.ipynb](Clip.ipynb) not defterini açın.

## VQGAN+CLIP ile Görüntü Oluşturma

CLIP, bir metin isteminden **görüntü oluşturmak** için de kullanılabilir. Bunu yapmak için, bazı vektör girdilerine dayalı olarak görüntü oluşturabilen bir **üretici modele** ihtiyacımız var. Bu tür modellerden birinin adı [VQGAN](https://compvis.github.io/taming-transformers/) (Vektör Kuantizasyonlu GAN).

VQGAN yaklaşımı, evrişimli bir görüntü kodlayıcı ve kod çözücüyü öğrenilmiş bir **kod kitabıyla**, (yeniden kullanılabilir görüntü parçalarından oluşan bir koleksiyon) birleştirir. Eğitim sırasında, yama tabanlı bir **ayırt edici** kod çözücünün gerçekçi ayrıntılar üretmesine yardımcı olur. Ayırt edici, bir görüntünün her bir yamasının gerçek görünüp görünmediğine karar veren bir ağdır. Ardından otoregresif bir transformer, kod kitabı girdilerinin dizilerini tahmin etmeyi öğrenir; özgün çalışmada yeni görüntüler bu şekilde oluşturulur. Ayrı bir CLIP kılavuzlu optimizasyon, bu transformer'dan örnekleme yapmadan kod çözücüyü kullanabilir.

VQGAN hakkında daha fazla bilgi için [Taming Transformers](https://compvis.github.io/taming-transformers/) web sitesini ziyaret edin.

Ne VQGAN ne de geleneksel bir GAN, her girdi için tutarlı bir görüntüyü garanti eder. CLIP kılavuzlaması, sonucun açıklamayla eşleşmesini garanti etmeden, oluşturma sürecini bir metin açıklamasına yönlendirmeye yarar.

![Bir üretici görüntü oluşturur; CLIP bu görüntüyü bir metin istemiyle karşılaştırır ve karşılaştırma optimizasyona yön verir](../../../../../translated_images/tr/vqgan.5027fe05051dfa31.webp)

Bir metin istemine karşılık gelen görüntüyü oluşturmak için, VQGAN'dan geçirilerek bir görüntü elde edilen rastgele bir kodlama vektörüyle başlarız. Ardından CLIP, görüntünün metin istemiyle ne ölçüde örtüştüğünü gösteren bir kayıp işlevi üretir. Sonrasında amaç, geri yayılım kullanarak girdi vektörünün parametrelerini ayarlamak ve bu kaybı en aza indirmektir.

VQGAN+CLIP'i uygulayan bir kitaplığın adı [Pixray](https://github.com/pixray/pixray). Ana dalı 2022'den beri değişmediğinden, başlangıç için bir araç olarak değil, tarihsel bir örnek olarak değerlendirin.

![Pixray tarafından üretilen görsel](../../../../../translated_images/tr/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray tarafından üretilen görsel](../../../../../translated_images/tr/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray tarafından üretilen görsel](../../../../../translated_images/tr/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Şu istemden oluşturulan görsel: *kitaplı genç bir erkek edebiyat öğretmeninin yakın plan sulu boya portresi* | Şu istemden oluşturulan görsel: *bilgisayarlı genç bir kadın bilgisayar bilimi öğretmeninin yakın plan yağlı boya portresi* | Şu istemden oluşturulan görsel: *kara tahta önünde duran yaşlı bir erkek matematik öğretmeninin yakın plan yağlı boya portresi*

> Görsellerin kaynağı: **Artificial Teachers** koleksiyonu; eser sahibi [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (kullanımdan kaldırıldı) ve yerini ne aldı

DALL·E, OpenAI'nin geniş çapta tanınan ilk metinden görüntü oluşturma model ailesiydi. Model **kullanımdan kaldırıldı**, ve bugün çalıştırılamıyor. Yine de tarihsel açıdan bilinmeye değer; çünkü iki sürümde iki farklı fikir kullanıldı.

* **DALL·E 1'in** ([duyurusuna göre](https://openai.com/index/dall-e/)) bu model, 12 milyar parametreli bir GPT-3 sürümüydü. Metni ve görüntüyü tek bir belirteç akışı olarak okuyordu; böylece bir metin istemini görüntü belirteçleriyle devam ettirebiliyordu.
* **DALL·E 2'nin** ([duyurusuna göre](https://openai.com/index/dall-e-2/)) bu model, tek bir belirteç akışı yerine CLIP görüntü gömmeleriyle yönlendirilen bir **difüzyon modeli** kullanıyordu. Difüzyon modeli rastgele gürültüyle başlar ve bu gürültüyü adım adım giderir. Bkz. [yazarların araştırma açıklaması](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI'nin [kullanımdan kaldırma sayfasında](https://developers.openai.com/api/docs/deprecations) (2026-12-11 tarihinde okunduğunda) şunlar listeleniyor: `dall-e-2` ve `dall-e-3` 12 Mayıs 2026 kapanış tarihi belirtiliyor; yerine görüntü oluşturma kılavuzuna yönlendiriyor. Microsoft Learn'in [doğrudan Azure üzerinden satılan modeller listesi](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (2026-12-11 tarihinde okunduğunda) artık hiçbir DALL·E modelini listelemiyor. DALL·E 1'in ne zaman kullanılamaz hâle geldiğini doğrulayamadık.

### Günümüzün metinden görüntü oluşturma modelleri

Microsoft Foundry'de metinden görüntü oluşturma modelleri artık ağırlıklı olarak iki aileden geliyor: OpenAI'nin **gpt-image** modelleri ve Microsoft'un **MAI-Image** modelleri. Yukarıdaki Learn sayfasında gpt-image modelleri listeleniyor; isteğe bağlı [MAI görüntü modelleri laboratuvarı](../../4-ComputerVision/X1-MAIVision/README.md) ise MAI-Image API'sini kullanıyor.

Bu modeller 2021 ve 2022 yaklaşımlarından nasıl farklı? DALL·E 2'nin temelindeki difüzyon, artık görüntü üreticilerinde yaygın olarak kullanılan bir yöntem. Microsoft, kendi [model kartında](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (okuduğumuz PDF Kasım 2026 tarihli)MAI-Image 2.7'yi difüzyon tabanlı olarak tanımlıyor. gpt-image modelleri için benzer bir mimari açıklaması bulamadık; bu nedenle böyle bir iddiada bulunmuyoruz. Uygulamadaki iki farkı doğrulamak daha kolay: Güncel modeller ayrıca verdiğiniz bir görüntüyü **düzenleyebilir** ve modelleri kendiniz çalıştırmak yerine, kendi dağıtımınızla barındırılan bir hizmet olarak çağırırsınız.

Model adları ve tarihler hızla değişir; bu nedenle bu tablo bir anlık görüntüdür, öneri değildir. Herhangi bir modeli kullanmadan önce [Foundry model kullanımdan kaldırma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kontrol edin.

**Aralık 2026 itibarıyla görüntü modelleri** (Microsoft Learn, 2026-12-11 tarihinde okundu)

| Model | Aşama | Kullanımdan kaldırılma tarihi |
|---|---|---|
| gpt-image-1 | Önizleme | 2026-10-28 (zaten kullanımdan kaldırıldı) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 ve 2.6-Flash | Kullanımdan kaldırma takviminde GA, modeller sayfasında Önizleme | 2027-05-01 |
| MAI-Image-2.7 ve 2.7-Flash | Önizleme | listelenmiyor |

OpenAI'nin kendi API'si için tarihler Azure tarihlerinden farklı olabilir. Örneğin OpenAI'nin kullanımdan kaldırma sayfasında `gpt-image-2` 10 Şubat 2027 kapanış tarihi listeleniyor; bu, yukarıdaki Azure tarihinden daha erkendir. Kullanacağınız platformu her zaman kontrol edin. Ayrıca her modelin yeni kullanıcılara açık olup olmadığını veya kayıt gerektirip gerektirmediğini doğrulayamadık. Microsoft'un [sınırlı erişim sayfasında](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) yalnızca sınırlı erişim olarak işaretlenen modeller için kayıt gerektiği belirtiliyor.

### Metinden videoya

Modeller metinden kısa videolar da oluşturabilir. En çok bilinen model OpenAI'nin Sora'sıdır. OpenAI'nin [yardım makalesinde](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (2026-12-11 tarihinde okunduğunda) Sora'nın web ve uygulama deneyimlerinin 26 Nisan 2026'da, Sora API'sinin ise 24 Eylül 2026'da kullanımdan kaldırıldığı belirtiliyor. Aynı kullanımdan kaldırma sayfasında `sora-2` bire bir yerine geçecek bir model olmadan listeleniyor. Buna karşın Microsoft Learn'in modeller sayfasında aynı gün `sora-2` "önizlemede" olarak tanımlanıyordu ve Azure'daki kapanış tarihini doğrulayamadık. Kaynaklar birbiriyle çeliştiğinden bu derste herhangi bir video modeli kullanmıyor veya önermiyoruz.

## 2023'ten Görseller

Bu üç görsel Haziran 2023'te DALL·E 2 ile oluşturuldu; model artık kullanımdan kaldırıldı. Görseller, görüntü üreticilerinin o dönemde neler yapabildiğini gösteriyor. Deneyi tekrarlamak isterseniz güncel bir model kullanın.

![Elinde kitap tutan genç bir erkek edebiyat öğretmeninin yakın plan sulu boya portresi](../../../../../translated_images/tr/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Bilgisayarlı genç bir kadın bilgisayar bilimi öğretmeninin yakın plan yağlı boya portresi](../../../../../translated_images/tr/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Kara tahta önünde duran yaşlı bir erkek matematik öğretmeninin yağlı boya portresi](../../../../../translated_images/tr/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Haziran 2023, DALL·E 2 (kullanımdan kaldırıldı). İstem: *kitaplı genç bir erkek edebiyat öğretmeninin yakın plan sulu boya portresi* | Haziran 2023, DALL·E 2 (kullanımdan kaldırıldı). İstem: *bilgisayarlı genç bir kadın bilgisayar bilimi öğretmeninin yakın plan yağlı boya portresi* | Haziran 2023, DALL·E 2 (kullanımdan kaldırıldı). İstem: *kara tahta önünde yaşlı bir erkek matematik öğretmeninin yakın plan yağlı boya portresi*

Oluşturulan görseller eğitim verilerindeki önyargıları yansıtabilir ya da insanları ve ayrıntıları yanlış gösterebilir. Çıktıları kullanım amacına göre değerlendirin, insanlara bir görselin yapay zekâ tarafından oluşturulduğunu belirtin ve oluşturulan içeriği kanıt olarak görmeyin.

## Barındırılan bir metinden görüntü oluşturma modelini deneme

Güncel ve barındırılan bir modelle görüntü oluşturmak ve düzenlemek istiyorsanız isteğe bağlı [MAI görüntü modelleri laboratuvarına](../../4-ComputerVision/X1-MAIVision/README.md)bakın. Azure hesabı gerektirir, her görüntü için ücret alınır ve 2026-12-11 tarihinde tek bir model üzerinde canlı olarak test edilmiştir.

## Kaynakça

* VQGAN makalesi: [Yüksek Çözünürlüklü Görüntü Sentezi için Transformer'ları Ehlileştirmek](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP makalesi: [Doğal Dil Denetiminden Aktarılabilir Görsel Modeller Öğrenme](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->