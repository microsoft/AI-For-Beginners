# Çok Etmenli Sistemler

Zekâya ulaşmanın olası yollarından biri, sözde **ortaya çıkan** (veya **sinerjik**) yaklaşımdır; bu yaklaşım, görece basit birçok etmenin birleşik davranışının genel olarak daha karmaşık (veya akıllı) bir sistem davranışı ortaya çıkarabileceği gerçeğine dayanır. Teorik olarak bu, şu ilkeler üzerine kuruludur: [Kolektif Zekâ](https://en.wikipedia.org/wiki/Collective_intelligence), [Ortaya Çıkışçılık](https://en.wikipedia.org/wiki/Emergentism) ve [Evrimsel Sibernetik](https://en.wikipedia.org/wiki/Global_brain), bu ilkeler, alt düzey sistemlerin uygun biçimde bir araya getirilmesiyle üst düzey sistemlerin bir tür katma değer kazandığını ileri sürer (sözde *metasistem geçişi ilkesi*).

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Yapay zekâdaki **Çok Etmenli Sistemler** yaklaşımı, İnternet'in ve dağıtık sistemlerin yaygınlaşmasına yanıt olarak 1990'larda ortaya çıktı. Klasik yapay zekâ ders kitaplarından biri olan [Yapay Zekâ: Modern Bir Yaklaşım](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), klasik yapay zekâyı çok etmenli sistemler açısından ele alır.

Çok etmenli yaklaşımın merkezinde **Etmen** kavramı yer alır: Bir **ortamda**, yaşayan, bu ortamı algılayabilen ve onun üzerinde eylemde bulunabilen bir varlık. Bu çok geniş bir tanımdır ve etmenlerin pek çok farklı türü ve sınıflandırması olabilir:

* Akıl yürütme yeteneklerine göre:
   - **Tepkisel** etmenler genellikle basit bir istek-yanıt türü davranış sergiler
   - **Müzakereci** etmenler bir tür mantıksal akıl yürütme ve/veya planlama yeteneklerinden yararlanır
* Etmenin kodunu çalıştırdığı yere göre:
   - **Statik** etmenler özel bir ağ düğümünde çalışır
   - **Gezgin** etmenler kodlarını ağ düğümleri arasında taşıyabilir
* Davranışlarına göre:
   - **Pasif etmenler** belirli hedeflere sahip değildir. Bu tür etmenler dış uyaranlara tepki verebilir, ancak kendi başlarına herhangi bir eylem başlatmazlar. 
   - **Aktif etmenler** peşinden gittikleri bazı hedeflere sahiptir
   - **Bilişsel etmenler** karmaşık planlama ve akıl yürütme içerir

Çok etmenli sistemler günümüzde birçok uygulamada kullanılıyor:

* Oyunlarda, oyuncu olmayan birçok karakter bir tür yapay zekâ kullanır ve akıllı etmenler olarak kabul edilebilir
* Video prodüksiyonunda, kalabalıkları içeren karmaşık 3B sahnelerin oluşturulması genellikle çok etmenli simülasyon kullanılarak yapılır
* Sistem modellemede, karmaşık bir modelin davranışını simüle etmek için çok etmenli yaklaşımdan yararlanılır. Örneğin, COVID-19 hastalığının dünya çapında yayılmasını tahmin etmek için çok etmenli yaklaşım başarıyla kullanılmıştır. Benzer bir yaklaşım, kent içi trafiği modellemek ve trafik kurallarındaki değişikliklere nasıl tepki verdiğini görmek için kullanılabilir.
* Karmaşık otomasyon sistemlerinde her cihaz bağımsız bir etmen gibi davranabilir; bu da sistemin bütününü daha az yekpare ve daha dayanıklı hâle getirir.

Çok etmenli sistemleri derinlemesine incelemeye fazla zaman ayırmayacağız; ancak şu örneği ele alalım: **Çok Etmenli Modelleme**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) değiştirilmiş bir sürümüne dayalı çok etmenli modelleme ortamıdır: [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) programlama dili. Bu dil, çocuklara programlama kavramlarını öğretmek için geliştirilmiştir ve turtle adı verilen bir etmeni kontrol etmenize olanak tanır. **turtle**, hareket ederken arkasında bir iz bırakabilir. Böylece karmaşık geometrik şekiller oluşturulabilir; bu da bir etmenin davranışını anlamanın oldukça görsel bir yoludur.

NetLogo'da `create-turtles` komutunu kullanarak çok sayıda turtle oluşturabiliriz. Ardından tüm turtle'lara bazı eylemler yapmalarını söyleyebiliriz (aşağıdaki örnekte her turtle 10 adım ileri gider):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Elbette, tüm turtle'lar aynı şeyi yaptığında bu pek ilgi çekici olmaz; bu nedenle `ask` belirli bir noktanın yakınında bulunanlar gibi turtle grupları oluşturabiliriz. Ayrıca farklı *breeds* komutunu kullanarak farklı türlerde turtle'lar da oluşturabiliriz. Burada `breed [cats cat]` ise `cat` bir breed'in adıdır; farklı komutlarda açıklık sağlamak için farklı biçimler kullanıldığından hem tekil hem de çoğul sözcüğü belirtmemiz gerekir.

> ✅ NetLogo dilini öğrenmeye burada girmeyeceğiz; daha fazlasını öğrenmek isterseniz şu harika kaynağı ziyaret edebilirsiniz: [Başlangıç Seviyesine Yönelik Etkileşimli NetLogo Sözlüğü](https://ccl.northwestern.edu/netlogo/bind/) kaynağından daha fazlasını öğrenebilirsiniz.

NetLogo'yu [indirip](https://ccl.northwestern.edu/netlogo/download.shtml) denemek için yükleyebilirsiniz.

### Modeller Kütüphanesi

NetLogo'nun harika yanlarından biri, deneyebileceğiniz çalışan modellerden oluşan bir kütüphane içermesidir. Şuraya gidin: **File &rightarrow; Models Library**, ve aralarından seçim yapabileceğiniz pek çok model kategorisi göreceksiniz.

<img alt="NetLogo Models Library" src="../../../../../translated_images/tr/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Dmitry Soshnikov'un modeller kütüphanesinden ekran görüntüsü

Örneğin modellerden birini, **Biology &rightarrow; Flocking**.

### Temel İlkeler

Modeli açtıktan sonra NetLogo ana ekranına yönlendirilirsiniz. Aşağıda, sınırlı kaynaklar olan (otlar).

![NetLogo Ana Ekranı](../../../../../translated_images/tr/NetLogo-Main.32653711ec1a01b3.webp)

> Dmitry Soshnikov'un ekran görüntüsü

Bu ekranda şunları görebilirsiniz:

* Arayüz **bölümü** şunları içerir:
  - Tüm etmenlerin bulunduğu ana alan
  - Düğmeler, kaydırıcılar vb. çeşitli kontroller
  - Simülasyon parametrelerini görüntülemek için kullanabileceğiniz grafikler
* Kod **sekmesi** NetLogo programını yazabileceğiniz düzenleyiciyi içerir

Çoğu durumda arayüzde bir **Setup** düğmesi bulunur; bu düğme simülasyon durumunu başlatır. Ayrıca yürütmeyi başlatan bir **Go** düğmesi vardır. Bunlar, kodda şöyle görünen ilgili işleyiciler tarafından yönetilir:

```netlogo
to go
...
end
```

NetLogo dünyası şu nesnelerden oluşur:

* **Etmenler** (turtle'lar) alan boyunca hareket edebilen ve bir şeyler yapabilen etmenlerdir. Etmenlere şu sözdizimini kullanarak komut verirsiniz: `ask turtles [...]` sözdizimi; parantez içindeki kod, *turtle kipindeki*.
* **Yamalar** etmenlerin üzerinde yaşadığı kare biçimli alanlardır. Aynı yama üzerindeki tüm etmenlere başvurabilir veya yama renklerini ve başka bazı özellikleri değiştirebilirsiniz. Ayrıca bir şeyler yapmak için `ask patches` komutunu da kullanabilirsiniz.
* **Gözlemci** dünyayı kontrol eden benzersiz bir etmendir. Tüm düğme işleyicileri *gözlemci kipinde*.

> **Not:** NetLogo'da, `ask` bir gruptaki her etmen için komutları (örneğin tüm turtle'lar gibi) aynı anda değil, rastgele bir sırayla teker teker yürütür. Sıra sonuçları etkileyebilir (bkz. [NetLogo programlama kılavuzu](https://docs.netlogo.org/programming.html#ask)). Buna rağmen, tek tek etmenler için az miktarda kod yazmak bile simülasyonun genelinde karmaşık davranışlar oluşturmak için yeterlidir.

### Sürü hâlinde uçuş

Çok etmenli davranışa örnek olarak **[Sürü hâlinde uçuşu](https://en.wikipedia.org/wiki/Flocking_(behavior))**. ele alalım. Bu, kuş sürülerinin uçuş biçimine çok benzeyen karmaşık bir örüntüdür. Uçuşlarını izlerken bir tür kolektif algoritmayı izlediklerini ya da bir tür *kolektif zekâya*. sahip olduklarını düşünebilirsiniz. Ancak bu karmaşık davranış, her bir etmenin (bu örnekte bir *kuşun*) yalnızca yakınındaki bazı etmenleri gözlemlemesi ve üç basit kuralı izlemesiyle ortaya çıkar:

* **Hizalanma** - komşu etmenlerin ortalama yönüne doğru yönelir
* **Bir araya gelme** - komşularının ortalama konumuna doğru yönelmeye çalışır (*uzun menzilli çekim*)
* **Ayrılma** - diğer kuşlara fazla yaklaştığında onlardan uzaklaşmaya çalışır (*kısa menzilli itme*)

Sürü hâlinde uçuş örneğini çalıştırıp davranışı gözlemleyebilirsiniz. Ayrıca *ayrılma derecesi*, veya *görüş menzili*, gibi parametreleri ayarlayabilirsiniz; bu parametre, her kuşun ne kadar uzağı görebildiğini belirler. Görüş menzilini 0'a düşürürseniz tüm kuşların körleştiğini ve sürü hâlinde uçuşun durduğunu unutmayın. Ayrılmayı 0'a düşürürseniz tüm kuşlar düz bir çizgide toplanır.

> ✅ **Kod** sekmesine geçip sürü hâlinde uçuşun üç kuralının (hizalanma, bir araya gelme ve ayrılmanın) kodda nerede uygulandığını görün. Yalnızca görüş alanındaki etmenlere nasıl başvurduğumuza dikkat edin.

### İncelenecek Diğer Modeller

Deneyebileceğiniz birkaç ilginç model daha var:

* **Sanat &rightarrow; Havai Fişekler** bir havai fişeğin, tek tek ateş akımlarının kolektif davranışı olarak nasıl düşünülebileceğini gösterir
* **Sosyal Bilimler &rightarrow; Temel Trafik** ve **Sosyal Bilimler &rightarrow; Trafik Izgarası** trafik ışıkları olan veya olmayan 1B ve 2B ızgaralardaki kent trafiği modelini gösterir. Simülasyondaki her araba şu kuralları izler:
   - Önündeki alan boşsa hızlanır (belirli bir azami hıza kadar)
   - Önünde engel görürse fren yapar (ve sürücünün ne kadar uzağı görebileceğini ayarlayabilirsiniz)
* **Sosyal Bilimler &rightarrow; Parti** insanların bir kokteyl partisinde nasıl gruplaştığını gösterir. Grubun mutluluğunun en hızlı artmasını sağlayan parametre bileşimini bulabilirsiniz.

Bu örneklerden de görebileceğiniz gibi, çok etmenli simülasyonlar aynı veya benzer mantığı izleyen bireylerden oluşan karmaşık bir sistemin davranışını anlamak için oldukça yararlı olabilir. Ayrıca bilgisayar oyunlarındaki [NPC'ler](https://en.wikipedia.org/wiki/NPC) veya 3B animasyonlu dünyalardaki etmenler gibi sanal etmenleri kontrol etmek için de kullanılabilir.

## Müzakereci Etmenler

Yukarıda açıklanan etmenler oldukça basittir; bir tür algoritma kullanarak ortamdaki değişikliklere tepki verirler. Bu nedenle bunlar **tepkisel etmenlerdir**. Ancak etmenler bazen akıl yürütebilir ve eylemlerini planlayabilir; bu durumda onlara **müzakereci**.

denir. Varsayımsal bir örnek, bir gezi planlaması istenen kişisel bir etmendir. Kullanmasına izin verilen havayolu ve otel etmenleri gibi diğer etmenlerle iletişime geçerek uygun uçuşları ve otel fiyatlarını bulabilir ve iyi bir fiyat için pazarlık etmeye çalışabilir. Herhangi bir rezervasyon veya ödeme yapmadan önce planı sahibine göstermeli ve açık onayını beklemelidir. Erişimi ve eylemleri, görevin gerektirdikleriyle sınırlı olmalıdır.

Bunu yapabilmek için etmenlerin **iletişim kurması**. gerekir. Başarılı bir iletişim için şunlara ihtiyaçları vardır:

* Bilgi alışverişi için bazı **standart diller**, örneğin [Bilgi Değişim Biçimi](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) ve [Bilgi Sorgulama ve İşleme Dili](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Bu diller [Söz Edimi kuramı](https://en.wikipedia.org/wiki/Speech_act).
* temel alınarak tasarlanmıştır. Ayrıca bu dillerde bazı **müzakere protokolleri**, bulunmalı ve bu protokoller farklı **açık artırma türlerine**.
* dayanmalıdır. Ayrıca kullanılacak **ortak bir ontoloji** bulunmalıdır; böylece etmenler, anlamlarını bilerek aynı kavramlara başvurabilir.
* Farklı etmenlerin neler yapabildiğini **keşfetmenin** bir yolu da, yine bir tür ontolojiye dayanmalıdır

Müzakereci etmenler tepkisel etmenlerden çok daha karmaşıktır; çünkü yalnızca ortamdaki değişikliklere tepki vermez, aynı zamanda *eylemler* başlatabilmeleri de gerekir. Müzakereci etmenler için önerilen mimarilerden biri, İnanç-Arzu-Niyet adı verilen (BDI) etmen mimarisidir:

* **İnançlar** etmenin ortamına ilişkin bir bilgi kümesi oluşturur. Bu bilgi, bir bilgi tabanı veya etmenin ortamdaki belirli bir duruma uygulayabileceği kurallar kümesi olarak yapılandırılabilir.
* **Arzular** etmenin ne yapmak istediğini, yani hedeflerini tanımlar. Örneğin, yukarıda sözü edilen kişisel asistan etmeninin hedefi, sahibinin onaylayacağı bir gezi planlamak; otel etmeninin hedefi ise kârı en üst düzeye çıkarmaktır.
* **Niyetler** etmenin hedeflerine ulaşmak için planladığı belirli eylemlerdir. Eylemler genellikle ortamı değiştirir ve diğer etmenlerle iletişim kurulmasına yol açar.

Çok etmenli sistemler oluşturmak için kullanılabilecek bazı platformlar vardır; örneğin [JADE](https://jade.tilab.com/). [Bu makale](https://arxiv.org/pdf/2007.08961) çok etmenli platformları, çok etmenli sistemlerin kısa tarihçesi ve farklı kullanım senaryolarıyla birlikte ele alan bir inceleme sunar.

## Sonuç

Çok etmenli sistemler çok farklı biçimlerde olabilir ve pek çok farklı uygulamada kullanılabilir. 
Bu sistemlerin tümü, genellikle tek bir etmenin daha basit davranışlarına odaklanır ve genel sistemin daha karmaşık davranışını **sinerjik etki**.

## 🚀 Meydan Okuma

Bu dersi gerçek dünyaya taşıyın ve bir problemi çözebilecek çok etmenli bir sistemi kavramsallaştırmaya çalışın. Örneğin, bir okul otobüsü güzergâhını en iyi hâle getirmek için çok etmenli bir sistemin neler yapması gerekir? Bir fırında nasıl çalışabilir?

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Gözden Geçirme ve Bireysel Çalışma

Bu tür sistemlerin sektördeki kullanımını inceleyin. Üretim veya video oyunu sektörü gibi bir alan seçin ve çok etmenli sistemlerin özgün sorunları çözmek için nasıl kullanılabileceğini araştırın.

## [NetLogo Ödevi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->