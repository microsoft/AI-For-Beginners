# Bilgi Temsili ve Uzman Sistemleri

![Sembolik Yapay Zekâ içeriğinin özeti](../../../../translated_images/tr/ai-symbolic.715a30cb610411a6.webp)

> Çizim: [Tomomi Imura](https://twitter.com/girlie_mac)

Yapay zekâ arayışı, dünyayı insanlarınkine benzer biçimde anlamlandırmak için bilgi arayışına dayanır. Peki bunu nasıl yapabilirsiniz?

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Yapay zekânın ilk dönemlerinde, akıllı sistemler oluşturmaya yönelik yukarıdan aşağıya yaklaşım (önceki derste ele alınan) popülerdi. Buradaki fikir, insanlardaki bilgiyi makine tarafından okunabilir bir biçime aktarmak ve ardından bu bilgiyi sorunları otomatik olarak çözmek için kullanmaktı. Bu yaklaşım iki büyük fikre dayanıyordu:

* Bilgi Temsili
* Akıl Yürütme

## Bilgi Temsili

Sembolik Yapay Zekâdaki önemli kavramlardan biri **bilgidir**. Bilgiyi şunlardan ayırmak önemlidir: *enformasyon* veya *veri*. Örneğin, kitapların bilgi içerdiği söylenebilir; çünkü kitapları inceleyerek uzmanlaşabilirsiniz. Ancak kitapların içerdiği şey aslında *veri*, olarak adlandırılır; kitapları okuyup bu veriyi dünya modelimize entegre ederek veriyi bilgiye dönüştürürüz.

> ✅ **Bilgi** zihnimizde bulunan ve dünyayı nasıl anladığımızı temsil eden bir şeydir. Bilgiyi, aldığımız enformasyon parçalarını dünyaya ilişkin etkin modelimize entegre eden bir **öğrenme** süreciyle etkin biçimde ediniriz.

Çoğunlukla bilgiyi kesin olarak tanımlamayız; ancak onu, aşağıdaki gibi ilişkili başka kavramlarla bağlantılandırırız: [DIKW Piramidi](https://en.wikipedia.org/wiki/DIKW_pyramid). Bu piramit şu kavramları içerir:

* **Veri** yazılı metin veya konuşulan sözcükler gibi fiziksel ortamlarda temsil edilen bir şeydir. Veri insanlardan bağımsız olarak var olur ve insanlar arasında aktarılabilir.
* **Enformasyon** veriyi zihnimizde yorumlama biçimimizdir. Örneğin, şu sözcüğü duyduğumuzda: *bilgisayar*, ne olduğuna dair bir anlayışımız olur.
* **Bilgi** enformasyonun dünya modelimize entegre edilmesidir. Örneğin, bilgisayarın ne olduğunu öğrendiğimizde nasıl çalıştığı, ne kadara mal olduğu ve ne amaçla kullanılabileceği hakkında fikir edinmeye başlarız. Birbiriyle ilişkili bu kavramlar ağı bilgimizi oluşturur.
* **Bilgelik** dünyayı anlama düzeyimizin bir üst basamağıdır ve *üst bilgiyi*, yani bilginin nasıl ve ne zaman kullanılması gerektiğine ilişkin bir kavrayışı temsil eder.

<img src="../../../../translated_images/tr/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Görsel [Wikipedia'dan](https://commons.wikimedia.org/w/index.php?curid=37705247), Longlivetheux tarafından — Özgün çalışma, CC BY-SA 4.0*

Dolayısıyla, **bilgi temsilinin** sorunu, bilgiyi bir bilgisayar içinde veri biçiminde temsil ederek otomatik olarak kullanılmasını sağlayacak etkili bir yol bulmaktır. Bu, bir yelpaze olarak düşünülebilir:

![Bilgi temsili yelpazesi](../../../../translated_images/tr/knowledge-spectrum.b60df631852c0217.webp)

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

* Sol tarafta, bilgisayarlar tarafından etkili biçimde kullanılabilen çok basit bilgi temsili türleri bulunur. En basiti algoritmik temsildir; bu yöntemde bilgi bir bilgisayar programıyla temsil edilir. Ancak bu, bilgiyi temsil etmenin en iyi yolu değildir; çünkü esnek değildir. Zihnimizdeki bilgi çoğu zaman algoritmik değildir.
* Sağ tarafta ise doğal metin gibi temsiller bulunur. Bunlar en güçlü temsillerdir, ancak otomatik akıl yürütmede kullanılamazlar.

> ✅ Zihninizdeki bilgiyi nasıl temsil ettiğinizi ve bunu notlara nasıl dönüştürdüğünüzü düşünmek için bir dakika ayırın. Bilgiyi akılda tutmanıza yardımcı olan belirli bir biçim var mı?

## Bilgisayar Bilgisi Temsillerini Sınıflandırma

Bilgisayar bilgisini temsil etmeye yönelik farklı yöntemleri şu kategorilerde sınıflandırabiliriz:

* **Ağ temsilleri** zihnimizde birbiriyle ilişkili kavramlardan oluşan bir ağ bulunduğu gerçeğine dayanır. Aynı ağları bilgisayarda bir çizge olarak yeniden oluşturmaya çalışabiliriz; buna **anlamsal ağ**.

1. **Nesne-Öznitelik-Değer üçlüleri** veya **öznitelik-değer çiftleri**. Bir çizge bilgisayarda düğüm ve kenar listesi olarak temsil edilebildiğinden, anlamsal ağı nesneleri, öznitelikleri ve değerleri içeren bir üçlüler listesiyle temsil edebiliriz. Örneğin, programlama dilleri hakkında şu üçlüleri oluşturabiliriz:

Nesne | Öznitelik | Değer
-------|-----------|------
Python | türüdür | Dinamik-Tipli-Dil
Python | geliştiren | Guido van Rossum
Python | blok-sözdizimi | girinti
Dinamik-Tipli-Dil | ilişkilendirir | türleri çalışma zamanında değerlerle

> ✅ Üçlülerin başka türde bilgileri temsil etmek için nasıl kullanılabileceğini düşünün.

2. **Hiyerarşik temsiller** zihnimizde çoğunlukla nesneler arasında bir hiyerarşi oluşturduğumuz gerçeğini vurgular. Örneğin, kanaryanın bir kuş olduğunu ve tüm kuşların kanatları bulunduğunu biliriz. Ayrıca kanaryanın genellikle ne renk olduğu ve uçuş hızının ne olduğu hakkında da bir fikrimiz vardır.

   - **Çerçeve temsili** her nesnenin veya nesne sınıfının bir **çerçeve** olarak temsil edilmesine dayanır; bu çerçeve **yuvalar**. içerir. Yuvaların olası varsayılan değerleri, değer kısıtlamaları veya bir yuvanın değerini elde etmek için çağrılabilen saklı yordamları olabilir. Tüm çerçeveler, nesne yönelimli programlama dillerindeki nesne hiyerarşisine benzer bir hiyerarşi oluşturur.
   - **Senaryolar** zaman içinde gelişebilen karmaşık durumları temsil eden özel çerçeve türleridir.

**Python**

Yuva | Değer | Varsayılan değer | Aralık |
-----|-------|---------------|----------|
Ad | Python | | |
Türüdür | Dinamik-Tipli-Dil | | |
Değişken Yazımı | | CamelCase | |
Program Uzunluğu | | | 5-5000 satır |
Blok Sözdizimi | Girinti | | |

3. **Yordamsal temsiller** belirli bir koşul gerçekleştiğinde yürütülebilecek eylemler listesini kullanarak bilgiyi temsil etmeye dayanır.
   - Üretim kuralları, sonuç çıkarmamızı sağlayan eğer-o hâlde ifadeleridir. Örneğin, basit bir kural şöyle diyebilir: **EĞER** bir hayvanın tüyleri varsa **O HÂLDE** onu kuş olarak sınıflandır. Gerçek dünyadaki kuralların genellikle istisnaları vardır; bu nedenle bir sistem bu kurallara dayanmadan önce uzmanların kuralları gözden geçirmesi gerekir.
   - Algoritmalar, yordamsal temsilin başka bir biçimi olarak kabul edilebilir; ancak bilgi tabanlı sistemlerde neredeyse hiçbir zaman doğrudan kullanılmazlar.

4. **Mantık** evrensel insan bilgisini temsil etmenin bir yolu olarak ilk kez Aristoteles tarafından ortaya atılmıştır.
   - Matematiksel bir kuram olarak Yüklem Mantığı hesaplanabilir olamayacak kadar kapsamlıdır; bu nedenle genellikle Prolog'da kullanılan Horn tümceleri gibi bir alt kümesi kullanılır.
   - Betimleme Mantığı, nesne hiyerarşilerini ve aşağıdaki gibi dağıtık bilgi temsillerini temsil etmek ve bunlar hakkında akıl yürütmek için kullanılan mantıksal sistemler ailesidir: *semantik web*.

## Uzman Sistemler

Sembolik yapay zekânın ilk başarılarından biri, sözde **uzman sistemler** - sınırlı bir problem alanında uzman gibi davranmak üzere tasarlanmış bilgisayar sistemleri. Bunlar, bir **bilgi tabanına** dayanıyordu; bu bilgi tabanı bir veya daha fazla insan uzmandan çıkarılmıştı ve bir **çıkarım motoru** bu bilgi tabanı üzerinde akıl yürütme işlemleri gerçekleştiriyordu.

![İnsan Mimarisi](../../../../translated_images/tr/arch-human.5d4d35f1bba3ab1c.webp) | ![Bilgi Tabanlı Sistem](../../../../translated_images/tr/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
İnsan sinir sisteminin basitleştirilmiş yapısı | Bilgi tabanlı bir sistemin mimarisi

Uzman sistemler, ... içeren insan akıl yürütme sistemi gibi kurulur: **kısa süreli bellek** ve **uzun süreli bellek**. Benzer şekilde, bilgi tabanlı sistemlerde şu bileşenleri ayırt ederiz:

* **Problem belleği**: o anda çözümlenmekte olan probleme ilişkin bilgileri içerir; örneğin hastanın sıcaklığı veya kan basıncı, iltihabı olup olmadığı vb. Bu bilgiye ayrıca **statik bilgi**, denir; çünkü problem hakkında şu anda bildiklerimizin, sözde *problem durumu*.
* **Bilgi tabanı**: bir problem alanına ilişkin uzun vadeli bilgiyi temsil eder. İnsan uzmanlardan elle çıkarılır ve danışmadan danışmaya değişmez. Bir problem durumundan diğerine geçmemizi sağladığı için buna ayrıca **dinamik bilgi**.
* **Çıkarım motoru**: problem durumları uzayında arama sürecinin tamamını yönetir ve gerektiğinde kullanıcıya sorular sorar. Ayrıca her durum için uygulanacak doğru kuralları bulmaktan da sorumludur.

Örnek olarak, fiziksel özelliklerine bakarak bir hayvanı belirleyen şu uzman sistemi ele alalım:

![VE-VEYA Ağacı](../../../../translated_images/tr/AND-OR-Tree.5592d2c70187f283.webp)

> Görsel: [Dmitry Soshnikov](http://soshnikov.com)

Bu diyagrama **VE-VEYA ağacı**, denir ve bu, bir dizi üretim kuralının grafiksel gösterimidir. Ağacın çizilmesi, uzmandan bilgi çıkarma sürecinin başlangıcında yararlıdır. Bilgiyi bilgisayarda temsil etmek için kuralları kullanmak daha uygundur:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Kuralın sol tarafındaki her koşulun ve eylemin temelde nesne-öznitelik-değer (OAV) üçlülerinden oluştuğunu fark edebilirsiniz. **Çalışma belleği** o anda çözümlenmekte olan probleme karşılık gelen OAV üçlüleri kümesini içerir. Bir **kural motoru** koşulu sağlanan kuralları arar ve bunları uygulayarak çalışma belleğine yeni bir üçlü ekler.

> ✅ Sevdiğiniz bir konuda kendi VE-VEYA ağacınızı çizin!

### İleri ve Geri Çıkarım

Yukarıda açıklanan sürece **ileri çıkarım**. denir. Çalışma belleğinde probleme ilişkin bazı başlangıç verileriyle başlar ve ardından şu akıl yürütme döngüsünü yürütür:

1. Hedef öznitelik çalışma belleğinde varsa durun ve sonucu verin
2. Koşulu şu anda sağlanan tüm kuralları bulun ve **bir çatışma kümesi** elde edin.
3. Uygulayın **çatışma çözümlemesi** - bu adımda yürütülecek bir kural seçin. Farklı çatışma çözümleme stratejileri olabilir:
   - Bilgi tabanında uygulanabilir ilk kuralı seçin
   - Rastgele bir kural seçin
   - Bir *daha özel* kural seçin; yani “sol tarafındaki” en fazla koşulu karşılayan kuralı (LHS)
4. Seçilen kuralı uygulayın ve problem durumuna yeni bir bilgi parçası ekleyin
5. 1&#46; adımdan tekrarlayın&#46;

Ancak bazı durumlarda, sorun hakkında hiçbir ön bilgiye sahip olmadan başlayıp sonuca ulaşmamıza yardımcı olacak sorular sormak isteyebiliriz&#46; Örneğin tıbbi teşhis koyarken, hastayı teşhis etmeye başlamadan önce genellikle tüm tıbbi analizleri yapmayız&#46; Bunun yerine, bir karar vermemiz gerektiğinde analizler yapmayı tercih ederiz&#46;

Bu süreç **geriye dönük çıkarım**. Süreci yönlendiren **hedef** tir &#45; bulmaya çalıştığımız öznitelik değeri&#58;

1. Hedefin değerini verebilecek tüm kuralları seçin (yani, hedefin RHS&#39;de yer aldığı kurallar (“sağ taraf”)) &#45; bir çatışma kümesi
1. Bu öznitelik için kural yoksa veya değeri kullanıcıya sormamızı söyleyen bir kural varsa, değeri kullanıcıya sorun; aksi takdirde&#58;
1. Bir hipotez olarak kullanacağımız kuralı seçmek için çatışma çözme stratejisini kullanın *hipotez* &#45; bunu kanıtlamaya çalışacağız
1. Kuralın LHS&#39;sindeki tüm öznitelikler için, onları hedef olarak kanıtlamaya çalışarak bu süreci yinelemeli biçimde tekrarlayın
1. Süreç herhangi bir noktada başarısız olursa 3&#46; adımda başka bir kural kullanın&#46;

> ✅ İleriye dönük çıkarım hangi durumlarda daha uygundur? Peki geriye dönük çıkarım?

### Uzman Sistemlerin Uygulanması

Uzman sistemler farklı araçlar kullanılarak uygulanabilir&#58;

* Bunları doğrudan üst düzey bir programlama dilinde programlamak&#46; Bu en iyi fikir değildir; çünkü bilgi tabanlı bir sistemin başlıca avantajı, bilginin çıkarım sürecinden ayrı tutulmasıdır ve potansiyel olarak sorun alanında uzman biri, çıkarım sürecinin ayrıntılarını anlamadan kurallar yazabilmelidir&#46;
* Şunu kullanmak&#58; **uzman sistem kabuğu**, yani, belirli bir bilgi temsil dili kullanılarak bilgiyle doldurulmak üzere özel olarak tasarlanmış bir sistem&#46;

## ✍️ Alıştırma&#58; Hayvan Çıkarımı

Örnek için [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) dosyasına bakın; burada ileriye ve geriye dönük çıkarım kullanan bir uzman sistemin uygulanması gösterilmiştir&#46;

> **Not**: Bu örnek oldukça basittir ve yalnızca bir uzman sistemin nasıl göründüğüne dair fikir verir&#46; Böyle bir sistem oluşturmaya başladığınızda, sistemin biraz *akıllı* davranış sergilediğini ancak belirli sayıda kurala, yaklaşık 200 veya daha fazlasına ulaştığınızda fark edersiniz&#46; Bir noktada kuralların hepsini akılda tutmak için fazla karmaşık hâle geldiğini görür ve sistemin neden belirli kararlar aldığını merak etmeye başlayabilirsiniz&#46; Ancak bilgi tabanlı sistemlerin önemli özelliklerinden biri, bunu her zaman *açıklayabilmenizdir* — yani, kararların herhangi birinin tam olarak nasıl alındığını&#46;

## Ontolojiler ve Anlamsal Web

20&#46; yüzyılın sonunda, İnternet kaynaklarını açıklama bilgileriyle etiketlemek için bilgi temsilinden yararlanma girişimi başlatıldı; böylece çok özel sorgulara karşılık gelen kaynakları bulmak mümkün olacaktı&#46; Bu girişim **Anlamsal Web**, olarak adlandırıldı ve birkaç kavrama dayanıyordu&#58;

- Şuna dayalı özel bir bilgi temsili&#58; **[betimleme mantıkları](https://en.wikipedia.org/wiki/Description_logic)** (DL)&#46; Nesnelerin özellikleriyle birlikte bir hiyerarşisini oluşturduğu için çerçeve tabanlı bilgi temsiline benzer; ancak biçimsel mantıksal anlambilime ve çıkarım özelliklerine sahiptir&#46; İfade gücü ile çıkarımın algoritmik karmaşıklığı arasında denge kuran, geniş bir DL ailesi vardır&#46;
- Tüm kavramların IRI adı verilen genel bir tanımlayıcıyla temsil edildiği dağıtık bilgi temsili; bu sayede İnternet geneline yayılan bilgi hiyerarşileri oluşturmak mümkün olur&#46;
- Bilgi tanımlamaya yönelik standartlar ailesi: RDF (Kaynak Tanımlama Çerçevesi), RDFS (RDF Şeması)ve OWL (Web Ontoloji Dili). RDF, Turtle ve RDF/XML gibi çeşitli metin biçimlerinde yazılabilir; dolayısıyla XML ile sınırlı değildir.

Anlamsal Web'deki temel kavramlardan biri **Ontoloji**. kavramıdır. Bir problem alanının, bazı biçimsel bilgi gösterim yöntemleri kullanılarak açıkça tanımlanmasını ifade eder. En basit ontoloji, bir problem alanındaki nesnelerin hiyerarşisinden ibaret olabilir; daha karmaşık ontolojilerde ise çıkarım yapmak için kullanılabilecek kurallar bulunur.

RDF her olguyu bir **üçlü olarak depolar**: özne, yüklem, nesne. Özneler ve yüklemler genellikle web adreslerine benzeyen IRI'lerle tanımlanır. Nesne bir IRI ya da tarih gibi düz bir değer olabilir. Örneğin, bu açıklayıcı üçlüler oluşturulma tarihini ve oluşturanı verir:

<img src="../../../../translated_images/tr/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ `example.com` tanımlayıcısı örnek amaçlıdır, standartlaştırılmış bir terim değildir. Oluşturanı belirten tanımlayıcı ise Dublin Core söz varlığındaki bir terimdir.

RDF üçlüleri, bu derste daha önce gördüğümüz nesne-nitelik-değer üçlülerine benzer; yalnızca farklı adlar kullanılır. RDF öznesi, önceki nesnenin; yüklem, niteliğin; RDF nesnesi ise değerin rolünü üstlenir.

Daha karmaşık bir örnekte, oluşturanlardan oluşan bir liste tanımlamak istersek RDF'de tanımlanmış bazı veri yapılarından yararlanabiliriz.

<img src="../../../../translated_images/tr/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Yukarıdaki diyagramlar: [Dmitry Soshnikov](http://soshnikov.com)

Arama motorlarının ve metinden yapılandırılmış veriler çıkarmayı sağlayan doğal dil işleme tekniklerinin başarısı, Anlamsal Web'in gelişimini bir ölçüde yavaşlattı. Bununla birlikte, bazı alanlarda ontolojileri ve bilgi tabanlarını korumak için hâlâ önemli çabalar gösteriliyor. Dikkate değer birkaç proje:

* [WikiData](https://wikidata.org/) Wikipedia ile ilişkili, makineler tarafından okunabilir bilgi tabanlarından oluşan bir koleksiyondur. Verilerin çoğu Wikipedia'dan çıkarılır *Bilgi Kutuları*, Wikipedia sayfalarındaki yapılandırılmış içerik parçalarıdır. Wikidata'yı SPARQL adlı özel bir sorgu diliyle [sorgulayabilirsiniz](https://query.wikidata.org/) . İnsanlar arasında en yaygın göz renklerini gösteren örnek bir sorgu şöyledir:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) WikiData'ya benzer başka bir girişimdir.

> ✅ Kendi ontolojilerinizi oluşturmayı ya da mevcut ontolojileri açmayı denemek isterseniz, görsel bir ontoloji düzenleyicisi olan [Protégé](https://protege.stanford.edu/)çok kullanışlıdır. Programı indirin ya da çevrimiçi kullanın.

<img src="../../../../translated_images/tr/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Romanov Ailesi ontolojisi açık olan Web Protégé düzenleyicisi. Ekran görüntüsü: Dmitry Soshnikov*

## ✍️ Alıştırma: Bir Aile Ontolojisi


Aile ilişkileri hakkında akıl yürütmek için Anlamsal Web tekniklerinin kullanımına ilişkin bir örnek için [aile ontolojisi not defterine](FamilyOntology.ipynb) bakın. Yaygın GEDCOM biçiminde gösterilen bir aile ağacını ve aile ilişkileri ontolojisini kullanarak belirli bir kişi kümesi için tüm aile ilişkilerinin grafiğini oluşturacağız.

## Microsoft Concept Graph

Çoğu durumda ontolojiler özenle elle oluşturulur. Ancak yapılandırılmamış verilerden, örneğin doğal dildeki metinlerden ontolojileri **çıkarmak** da mümkündür.

Microsoft Research tarafından böyle bir girişimde bulunuldu ve bunun sonucunda [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probase araştırma projesi).

Bu, varlıkların `is-a` kalıtım ilişkisi kullanılarak gruplandırıldığı büyük bir koleksiyondur. “Microsoft nedir?” gibi soruların yanıtlanmasını sağlar; örneğin “0,87 olasılıkla bir şirket, 0,75 olasılıkla bir marka” yanıtını verebilir.

Özgün proje ayrıca indirilebilir bir varlık çiftleri metin dosyası yayımladı. Aşağıdaki alıştırmada özgün Microsoft Concept Graph API'si yerine ConceptNet kullanılıyor.

## ✍️ Alıştırma: Bir Kavram Grafiği

ConceptNet ilişkilerinin haber makalelerini birkaç kategoriye ayırmaya nasıl yardımcı olabileceğini keşfetmek için [Concept Graph not defterini](MSConceptGraph.ipynb) deneyin.

## Sonuç

Günümüzde yapay zekâ çoğu zaman *Makine Öğrenimi* ya da *Sinir Ağları*. terimlerinin eş anlamlısı olarak kabul edilir. Ancak insanlar açık akıl yürütme de yapar; bu, sinir ağlarının şu anda ele alamadığı bir konudur. Gerçek dünyadaki projelerde açıklama gerektiren ya da sistemin davranışını kontrollü biçimde değiştirebilmeyi gerektiren görevler için açık akıl yürütmeden hâlâ yararlanılır.

## 🚀 Meydan Okuma

Bu dersle ilişkili Aile Ontolojisi not defterinde başka aile ilişkilerini deneme fırsatı bulabilirsiniz. Aile ağacındaki kişiler arasında yeni bağlantılar keşfetmeye çalışın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Gözden Geçirme ve Kendi Kendine Çalışma

İnsanların bilgiyi nicelleştirmeye ve kodlamaya çalıştığı alanları keşfetmek için internette araştırma yapın. Bloom Taksonomisi'ne göz atın ve insanların dünyalarını anlamlandırmak için geçmişte neler yaptığını öğrenmek üzere tarihe dönün. Linnaeus'un organizmalar için bir sınıflandırma sistemi oluşturma çalışmalarını inceleyin ve Dmitri Mendeleev'in kimyasal elementleri tanımlama ve gruplandırma yöntemini nasıl oluşturduğunu gözlemleyin. Başka hangi ilginç örnekleri bulabilirsiniz?

**Ödev**: [Bir Ontoloji Oluşturun](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->