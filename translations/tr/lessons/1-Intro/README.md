# Yapay Z zekâya Giriş

![Karalama çiziminde yapay zekâya giriş içeriğinin özeti](../../../../translated_images/tr/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote: [Tomomi Imura](https://twitter.com/girlie_mac)

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Yapay zekâ** (kısaca YZ) bilgisayarların akıllı davranışlar sergilemesini, örneğin insanların iyi yaptığı şeyleri yapmasını nasıl sağlayabileceğimizi inceleyen heyecan verici bir bilim dalıdır.

Bilgisayarlar başlangıçta [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) tarafından, sayılar üzerinde iyi tanımlanmış bir prosedürü, yani bir algoritmayı izleyerek işlem yapmak üzere icat edildi. Modern bilgisayarlar, 19. yüzyılda önerilen ilk modelden önemli ölçüde daha gelişmiş olsalar da hâlâ aynı kontrollü hesaplama fikrini izler. Bu nedenle, hedefe ulaşmak için izlememiz gereken adımların tam sırasını biliyorsak bir bilgisayarı bir işi yapacak şekilde programlamak mümkündür.

![Bir kişinin fotoğrafı](../../../../translated_images/tr/dsh_age.d212a30d4e54fb5f.webp)

> Fotoğraf: [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Bir kişinin fotoğrafından yaşını tahmin etmeyi, açık kurallardan oluşan eksiksiz bir küme olarak ifade etmek zordur. Tahmin yanlış veya önyargılı olabilir; bu nedenle kişinin doğrulanmış yaşı olarak değerlendirilmemelidir.

---

Ancak eksiksiz kurallar yazmanın zor olduğu bazı görevler vardır. Bir kişinin fotoğrafından yaşını tahmin etmeyi düşünün. Elle yazılmış kurallar yerine bilgisayar, doğru yaş bilgileriyle birlikte sunulan çok sayıda fotoğraftan öğrenebilir. Bu yaklaşıma **makine öğrenmesi**, denir ve bu dersin ilerleyen bölümlerinde bu konuyla karşılaşacaksınız. Tahminleri yine de hatalı olabilir.

✅ Yapay zekâdan yararlanarak bilgisayara devredebileceğiniz bazı görevleri düşünün. Finans, tıp ve sanat alanlarını ele alın: Bu alanlar bugün yapay zekâdan nasıl yararlanıyor?

## Dar Yapay Zekâ ve Genel Yapay Zekâ

Dar Yapay Zekâ | Genel Yapay Zekâ
---------------------------------------|-------------------------------------
Dar Yapay Zekâ, belirli bir görev veya dar bir görev kümesi için tasarlanmış ve eğitilmiş yapay zekâ sistemlerini ifade eder.|Genel Yapay Zekâ veya Yapay Genel Zekâ (YGZ), insan düzeyinde zekâ ve anlama becerisine sahip yapay zekâ sistemlerini ifade eder.
Bu yapay zekâ sistemleri, tasarlandıkları veya eğitildikleri görevleri, çoğu zaman çok iyi bir şekilde yerine getirebilir; ancak bu tek başına insan düzeyinde genel zekâya sahip olduklarını göstermez.|Tanımlar değişkenlik gösterse de YGZ genellikle çok çeşitli zihinsel görevleri öğrenme ve yerine getirme becerisini ifade eder. Bilinç, üzerinde uzlaşılmış bir gereklilik değil, ayrı ve tartışmalı bir konudur.
Dar yapay zekâ örnekleri arasında Siri veya Alexa gibi sanal asistanlar, yayın hizmetlerinin kullandığı öneri algoritmaları ve belirli müşteri hizmetleri görevleri için tasarlanmış sohbet botları bulunur.|Genel Yapay Zekâya ulaşmak, yapay zekâ araştırmalarının uzun vadeli bir hedefidir ve çok çeşitli görev ve bağlamlarda akıl yürütebilen, öğrenebilen, anlayabilen ve uyum sağlayabilen yapay zekâ sistemlerinin geliştirilmesini gerektirir.
Dar Yapay Zekâ son derece uzmanlaşmıştır ve kendi dar alanının ötesinde insana benzer bilişsel yeteneklere veya genel problem çözme becerilerine sahip değildir.|Genel Yapay Zekâ şu anda kuramsal bir kavramdır ve henüz hiçbir yapay zekâ sistemi bu genel zekâ düzeyine ulaşmamıştır.

Daha fazla bilgi için bkz. **[Yapay Genel Zekâ](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (YGZ).
## Zekânın Tanımı ve Turing Testi

terimiyle ilgili sorunlardan biri **[zekâ](https://en.wikipedia.org/wiki/Intelligence)** bu terimin net bir tanımının olmamasıdır. Zekânın **soyut düşünme**, veya **öz farkındalık**, ile bağlantılı olduğu ileri sürülebilir; ancak bunu doğru biçimde tanımlayamıyoruz.

![Bir kedinin fotoğrafı](../../../../translated_images/tr/photo-cat.8c8e8fb760ffe457.webp)

> [Fotoğraf](https://unsplash.com/photos/75715CVEJhI) : [Amber Kipp](https://unsplash.com/@sadmax) Unsplash'tan

bir terimin belirsizliğini görmek için *zekâ*, şu soruyu yanıtlamayı deneyin: "Bir kedi zeki midir?". Bu soruya farklı kişiler genellikle farklı yanıtlar verir; çünkü iddianın doğru olup olmadığını kanıtlayacak evrensel olarak kabul görmüş bir test yoktur. Eğer böyle bir test olduğunu düşünüyorsanız, kedinize bir IQ testi uygulamayı deneyin...

✅ Bir dakika durup zekâyı nasıl tanımladığınızı düşünün. Bir labirenti çözüp yiyeceğe ulaşabilen bir karga zeki midir? Bir çocuk zeki midir?

---

Araştırmacılar, YGZ'yi tartışırken bir sistemin yeteneklerini nasıl değerlendireceklerini ele alırlar. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) daha sonra yaygın olarak **[Turing Testi](https://en.wikipedia.org/wiki/Turing_test)**. adıyla anılan bir taklit oyunu önerdi. Oyunun bir türünde insan bir değerlendirici, bilgisayarı bir insandan ayırt etmeye çalışmak için metin üzerinden sohbet eder. Sonuç, sistemin bu koşullardaki performansını ölçer; tek başına genel zekâyı veya bilinci kanıtlamaz.

> adlı bir sohbet botu [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), 2014'te, zekice tasarlanmış bir kişilik numarasıyla Turing Testi'ni geçmeye yaklaştı. Bilgi eksikliğini ve metindeki bazı tutarsızlıkları açıklayacak şekilde, baştan 13 yaşında Ukraynalı bir erkek çocuk olduğunu belirtti. Bot, 5 dakikalık bir diyalogun ardından değerlendiricilerin %30'unu insan olduğuna ikna etti; bu, Turing'in bir makinenin 2000 yılına kadar ulaşabileceğini düşündüğü bir ölçüttü. Ancak bunun zeki bir sistem yarattığımızı veya bir bilgisayar sisteminin insan sorgulayıcıyı kandırdığını göstermediğini anlamak gerekir: Sistemin kandırdığı insanlar değil, botu yaratanlardı.!

✅ Bir sohbet botu, bir insanla konuştuğunuzu düşünmenize hiç neden oldu mu? Sizi buna nasıl ikna etti?

## Yapay Zekâya Farklı Yaklaşımlar

Bir bilgisayarın insan gibi davranmasını istiyorsak, düşünme biçimimizi bir şekilde bilgisayarda modellememiz gerekir. Bunun için de bir insanı zeki yapan şeyin ne olduğunu anlamaya çalışmalıyız.

> Bir makineye zekâ programlayabilmek için kendi karar verme süreçlerimizin nasıl işlediğini anlamamız gerekir. Biraz iç gözlem yaparsanız, bazı süreçlerin bilinçaltında gerçekleştiğini fark edersiniz; örneğin bir kediyi bir köpekten düşünmeden ayırt edebiliriz. Bazı süreçler ise akıl yürütmeyi içerir.

Bu soruna iki olası yaklaşım vardır:

Yukarıdan Aşağıya Yaklaşım (Sembolik Akıl Yürütme) | Aşağıdan Yukarıya Yaklaşım (Sinir Ağları)
---------------------------------------|-------------------------------------
Yukarıdan aşağıya yaklaşım, bir kişinin bir sorunu çözmek için nasıl akıl yürüttüğünü modeller. Bir insandan **bilgi** alınmasını ve bunun bilgisayar tarafından okunabilir bir biçimde temsil edilmesini içerir. Ayrıca bilgisayar içinde **akıl yürütmeyi** modellemenin bir yolunu geliştirmemiz gerekir. | Aşağıdan yukarıya yaklaşım, çok sayıda basit birimden, yani **nöronlardan**. oluşan insan beyninin yapısını modeller. Her nöron, girdilerinin ağırlıklı ortalaması gibi davranır ve bir nöron ağını **eğitim verileri**.

sağlayarak yararlı problemleri çözmesi için eğitebiliriz. Zekâya yönelik başka olası yaklaşımlar da vardır:

* Bir **Ortaya Çıkan**, **Sinerjik** veya **çoklu ajan yaklaşımı** karmaşık ve akıllı davranışların çok sayıda basit ajanın etkileşimiyle ortaya çıkabileceği gerçeğine dayanır. Buna göre [evrimsel sibernetik](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)zekânın, daha basit ve tepkisel davranışlardan *ortaya çıkabileceğini* savunur. Bu süreç *meta sistem geçişi*.

* olarak adlandırılır. Bir **Evrimsel yaklaşım**, veya **genetik algoritma** ise evrim ilkelerine dayanan bir optimizasyon sürecidir.

Bu yaklaşımları dersin ilerleyen bölümlerinde ele alacağız; ancak şimdilik iki ana yöne, yukarıdan aşağıya ve aşağıdan yukarıya yaklaşımlara odaklanacağız.

### Yukarıdan Aşağıya Yaklaşım

Bir **yukarıdan aşağıya yaklaşımda**, akıl yürütmemizi modellemeye çalışırız. Akıl yürütürken düşüncelerimizi takip edebildiğimiz için bu süreci biçimselleştirmeyi ve bilgisayarda programlamayı deneyebiliriz. Buna **sembolik akıl yürütme**.

denir. İnsanlar karar verme süreçlerine yön veren bazı kuralları zihinlerinde tutma eğilimindedir. Örneğin bir doktor, hastaya tanı koyarken kişinin ateşi olduğunu ve dolayısıyla vücudunda bir iltihap bulunabileceğini fark edebilir. Bir doktor, belirli bir probleme geniş bir kural kümesi uygulayarak nihai tanıya ulaşabilir.

Bu yaklaşım büyük ölçüde **bilgi gösterimine** ve **akıl yürütmeye**. dayanır. Bir insan uzmandan bilgi çıkarmak zor olabilir; çünkü insanlar bir kararın her adımını her zaman açıklayamaz. Fotoğraftan yaş tahmini gibi görevlerde, eksiksiz ve güvenilir bir kurallar kümesi yazmak özellikle zorlayıcı olabilir.

### Aşağıdan Yukarıya Yaklaşım

Bunun yerine beynimizdeki en basit öğeleri, yani bir nöronu modellemeye çalışabiliriz. Bilgisayar içinde sözde bir **yapay sinir ağı** kurabilir, ardından örnekler vererek ona problem çözmeyi öğretmeye çalışabiliriz. Bu süreç, yeni doğmuş bir çocuğun gözlem yaparak çevresini öğrenmesine benzer.

✅ Bebeklerin nasıl öğrendiğini biraz araştırın. Bir bebeğin beyninin temel öğeleri nelerdir?

> | Peki ya makine öğrenmesi?         |      |
> |--------------|-----------|
> | Bir problemi bazı verilere dayanarak çözmek için bilgisayarın öğrenmesini temel alan yapay zekâ dalına **Makine Öğrenmesi**. denir. Bu derste klasik makine öğrenmesini ele almayacağız; sizi ayrı bir [Yeni Başlayanlar İçin Makine Öğrenmesi](http://aka.ms/ml-beginners) müfredatına yönlendiriyoruz. |   ![Yeni Başlayanlar İçin Makine Öğrenmesi](../../../../translated_images/tr/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Yapay Zekânın Kısa Tarihi

Yapay zekâ, yirminci yüzyılın ortalarında bir alan olarak ortaya çıktı. Başlangıçta baskın yaklaşım sembolik akıl yürütmeydi ve bu yaklaşım, bazı sınırlı problem alanlarında uzman gibi davranabilen bilgisayar programları olan uzman sistemler gibi önemli başarılara yol açtı. Ancak kısa süre içinde bu yaklaşımın ölçeklenebilir olmadığı anlaşıldı. Bir uzmandan bilgi çıkarmak, bu bilgiyi bilgisayarda temsil etmek ve bilgi tabanının doğruluğunu korumak çok karmaşık ve çoğu durumda pratik olamayacak kadar maliyetliydi. Bu durum, 1970'lerde sözde [Yapay Zekâ Kışı](https://en.wikipedia.org/wiki/AI_winter) dönemine yol açtı.

<img alt="Brief History of AI" src="../../../../translated_images/tr/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

Zamanla bilgi işlem kaynakları ucuzladı ve daha fazla veri erişilebilir hâle geldi; böylece sinir ağı yaklaşımları bilgisayarla görme ve konuşmayı anlama gibi birçok alanda insanlarla rekabet edecek kadar yüksek performans göstermeye başladı. Son on yılda Yapay Zekâ terimi çoğunlukla Sinir Ağlarının eş anlamlısı olarak kullanıldı; çünkü duyduğumuz yapay zekâ başarılarının çoğu bu ağlara dayanıyor.

Örneğin satranç oynayan bir bilgisayar programının geliştirilmesinde yaklaşımların nasıl değiştiğini gözlemleyebiliriz:

* İlk satranç programları aramaya dayanıyordu: Program, rakibin belirli sayıda sonraki hamlede yapabileceği olası hamleleri açıkça tahmin etmeye çalışıyor ve birkaç hamlede ulaşılabilecek en iyi konuma göre en uygun hamleyi seçiyordu. Bu yaklaşım, sözde [alfa-beta budama](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) arama algoritmasının geliştirilmesine yol açtı.
* Arama stratejileri, olası hamle sayısının az olduğu oyunun sonlarına doğru iyi sonuç verir. Ancak oyunun başında arama alanı çok büyüktür ve algoritma, insan oyuncular arasındaki mevcut maçlardan öğrenerek geliştirilebilir. Sonraki deneylerde sözde [örnek tabanlı akıl yürütme](https://en.wikipedia.org/wiki/Case-based_reasoning)kullanıldı; bu yöntemde program, bilgi tabanında oyundaki mevcut konuma çok benzeyen örnekleri arıyordu.
* İnsan oyuncuları yenen modern programlar, sinir ağlarına ve [pekiştirmeli öğrenmeye](https://en.wikipedia.org/wiki/Reinforcement_learning)dayanır. Bu programlar, tıpkı satranç oynamayı öğrenen insanlar gibi, uzun süre kendi kendilerine oynayarak ve hatalarından öğrenerek oyunu öğrenir. Ancak bir bilgisayar programı çok daha kısa sürede çok daha fazla oyun oynayabilir ve böylece çok daha hızlı öğrenebilir.

✅ Yapay zekânın oynadığı diğer oyunlar hakkında biraz araştırma yapın.

Benzer şekilde, “konuşan programlar” oluşturma yaklaşımının (Turing Testi'ni geçebilecek) şekilde nasıl değiştiğini görebiliriz:

* Bu türden ilk programlar, örneğin [Eliza](https://en.wikipedia.org/wiki/ELIZA), çok basit dilbilgisi kurallarına ve girilen cümleyi bir soruya dönüştürmeye dayanıyordu.
* Siri veya Alexa gibi sesli asistanlar hibrit sistemlerdir. Konuşmayı metne dönüştürmek ve niyetimizi tanımak için sinir ağları kullanır, ardından gerekli işlemleri gerçekleştirmek üzere bazı akıl yürütme yöntemlerinden veya açık algoritmalardan yararlanırlar. Bu alandaki ürünler hızla değişiyor: Microsoft, Cortana'yı 2023 ve 2024'te kullanımdan kaldırdı; Google ise Eylül 2026'da telefonlarda Google Assistant'ı Gemini ile değiştirmeye başladı.
* Modern büyük dil modelleri pek çok konuda diyalog üretebilir. Uygulamalar bunları araçlarla veya diğer bileşenlerle birleştirebilir; ancak akıcı yanıtları yine de yanlış olabilir.

<img alt="the Turing test's evolution" src="../../../../translated_images/tr/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Görsel: Dmitry Soshnikov, [fotoğraf:](https://unsplash.com/photos/r8LmVbUKgns) Marina Abrosimova [adlı kişinin](https://unsplash.com/@abrosimova_marina_foto)Unsplash'taki fotoğrafı

## Güncel Yapay Zekâ Araştırmaları

Sinir ağı araştırmalarındaki büyük ve yakın tarihli büyüme, büyük ve herkese açık veri kümelerinin erişilebilir olmaya başladığı 2010 civarında başladı. Yaklaşık 14 milyon açıklamalı görsel içeren ve [ImageNet](https://en.wikipedia.org/wiki/ImageNet)adlı devasa görsel koleksiyonu, [ImageNet Büyük Ölçekli Görsel Tanıma Yarışması'nın](https://image-net.org/challenges/LSVRC/).

![ILSVRC Doğruluğu](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

2012'de, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) derin [evrişimli sinir ağlarının](../4-ComputerVision/07-ConvNets/README.md) ImageNet sınıflandırmasındaki etkinliğini gösterdi. CNN'ler 2012'den önce de görüntü sınıflandırmasında kullanılıyordu. 2015'te ResNet mimarisi, ImageNet sınıflandırma ölçütünde daha da iyi sonuçlar elde etti ([ResNet makalesi](https://doi.org/10.1109/CVPR.2016.90)).

O zamandan beri sinir ağları birçok görevde çok başarılı sonuçlar verdi:

---

Yıl | İnsanlarla bildirilen kıyaslama sonuçları
-----|--------
2015 | [Görüntü Sınıflandırma](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Konuşma Tanıma](https://arxiv.org/abs/1610.05256)
2018 | [Otomatik Makine Çevirisi](https://arxiv.org/abs/1803.05567) (Çinceden İngilizceye)
2020 | [Görüntü Altyazısı Oluşturma](https://arxiv.org/abs/2009.13682)

Bu karşılaştırmalar belirli veri kümeleri, değerlendirme yöntemleri ve görevler için geçerlidir; bir sistemin her koşulda insan becerisiyle eşleştiği anlamına gelmez.

BERT ve GPT gibi büyük dil modelleri, geniş metin koleksiyonları üzerinde eğitilir ve daha özel görevlere uyarlanabilir. Özellikle hataların zarara yol açabileceği durumlarda, çıktılarının değerlendirilmesi gerekir. Bu konuda daha fazlasını [Doğal Dil İşleme](../5-NLP/README.md) bu dersin ilerleyen bölümlerinde öğreneceğiz.

## 🚀 Meydan Okuma

Yapay zekânın sizce en etkili şekilde nerede kullanıldığını belirlemek için internette bir araştırma yapın. Bir harita uygulamasında mı, konuşmayı metne dönüştüren bir hizmette mi, yoksa bir video oyununda mı? Sistemin nasıl oluşturulduğunu araştırın.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Gözden Geçirme ve Bireysel Çalışma

Yapay zekâ ve makine öğreniminin tarihini gözden geçirmek için [bu dersi](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML)okuyun. Bu dersin ya da yukarıdaki dersin başındaki çizimli notlardan bir öğe seçin ve gelişimini şekillendiren kültürel bağlamı anlamak için bu öğeyi daha ayrıntılı araştırın.

**Ödev**: [Oyun Maratonu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->