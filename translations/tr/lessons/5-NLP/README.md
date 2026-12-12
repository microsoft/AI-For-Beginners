# Doğal Dil İşleme

![Karalama çiziminde NLP görevlerinin özeti](../../../../translated_images/tr/ai-nlp.b22dcb8ca4707cea.webp)

Bu bölümde, aşağıdakilerle ilgili görevleri ele almak için Sinir Ağlarını kullanmaya odaklanacağız: **Doğal Dil İşleme (NLP)**. Bilgisayarların çözebilmesini istediğimiz pek çok NLP problemi vardır:

* **Metin sınıflandırma** metin dizileriyle ilgili tipik bir sınıflandırma problemidir. Örnek olarak e-posta iletilerini istenmeyen ve istenmeyen olmayan şeklinde sınıflandırmak veya makaleleri spor, iş dünyası, siyaset vb. kategorilere ayırmak verilebilir. Ayrıca sohbet botları geliştirirken, çoğu zaman kullanıcının ne demek istediğini anlamamız gerekir; bu durumda **niyet sınıflandırması**. ile uğraşırız. Niyet sınıflandırmasında çoğu zaman çok sayıda kategoriyi ele almamız gerekir.
* **Duygu analizi** tipik bir regresyon problemidir; burada bir sayı atamamız gerekir: (bir duygu değeri) bir cümlenin anlamının ne kadar olumlu/olumsuz olduğunu gösteren. Duygu analizinin daha gelişmiş bir biçimi **yön temelli duygu analizi** (ABSA)olarak adlandırılır; burada duygu değerini tüm cümleye değil, cümlenin farklı bölümlerine atarız (yönlere), örneğin *Bu restoranda mutfağı beğendim ama atmosfer berbattı*.
* **Adlandırılmış Varlık Tanıma** (NER) metinden belirli varlıkları çıkarma problemidir. Örneğin, şu ifadede *Yarın Paris'e uçmam gerekiyor* kelimesinin *yarın* DATE'i, *Paris'in* ise LOCATION'ı ifade ettiğini anlamamız gerekebilir.  
* **Anahtar sözcük çıkarma** NER'e benzer; ancak belirli varlık türleri için önceden eğitim yapmadan, cümlenin anlamı açısından önemli sözcükleri otomatik olarak çıkarmamız gerekir.
* **Metin kümeleme** benzer cümleleri bir arada gruplamak istediğimizde yararlı olabilir; örneğin teknik destek görüşmelerindeki benzer talepleri.
* **Soru yanıtlama** bir modelin belirli bir soruyu yanıtlama yeteneğini ifade eder. Model, girdi olarak bir metin parçası ve bir soru alır; ardından sorunun yanıtının bulunduğu yeri metinde belirtmesi (veya bazen yanıt metnini oluşturması).
* **Metin üretimi** bir modelin yeni metin üretme yeteneğidir. Bu, bir sonraki harfi tahmin eden bir sınıflandırma görevi olarak düşünülebilir/ya da kelimeyi bazı *metin istemlerine dayanarak*. GPT-3 gibi gelişmiş metin üretim modelleri, sınıflandırma gibi diğer NLP görevlerini de adı verilen bir teknikle çözebilir: [istem programlama](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) veya [istem mühendisliği](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Metin özetleme** bir bilgisayarın uzun bir metni “okuyup” birkaç cümleyle özetlemesini sağlayan bir tekniktir.
* **Makine çevirisi** bir dildeki metni anlamanın ve başka bir dilde metin üretmenin birleşimi olarak görülebilir.

Başlangıçta, NLP görevlerinin çoğu dilbilgisi kuralları gibi geleneksel yöntemlerle çözülüyordu. Örneğin makine çevirisinde, başlangıçtaki cümleyi bir sözdizimi ağacına dönüştürmek için ayrıştırıcılar kullanılıyor, ardından cümlenin anlamını temsil etmek üzere daha üst düzey anlamsal yapılar çıkarılıyordu. Sonuç da bu anlam ve hedef dilin dilbilgisi temel alınarak oluşturuluyordu. Günümüzde pek çok NLP görevi sinir ağları kullanılarak daha etkili biçimde çözülüyor.

> Birçok klasik NLP yöntemi şu araçta uygulanmıştır: [Doğal Dil İşleme Araç Seti (NLTK)](https://www.nltk.org) Python kütüphanesi. Ayrıca farklı NLP görevlerinin NLTK kullanılarak nasıl çözülebileceğini anlatan harika bir [NLTK Kitabı](https://www.nltk.org/book/) çevrimiçi olarak mevcuttur.

Kursumuzda çoğunlukla NLP için Sinir Ağlarının kullanımına odaklanacağız ve gerektiğinde NLTK kullanacağız.

Sinir ağlarını tablolu veriler ve görüntülerle çalışmak için kullanmayı öğrendik. Bu veri türleriyle metin arasındaki temel fark, metnin değişken uzunlukta bir dizi olması, görüntülerde ise girdi boyutunun önceden bilinmesidir. Evrişimli ağlar girdi verilerindeki örüntüleri çıkarabilirken, metindeki örüntüler daha karmaşıktır. Örneğin olumsuzluk, öznesinden keyfi sayıda sözcükle ayrılmış olabilir (ör. *Portakalları sevmiyorum*, ve *Büyük, renkli, lezzetli portakalları sevmiyorum*)ifadelerinde olduğu gibi; yine de bu, tek bir örüntü olarak yorumlanmalıdır. Dolayısıyla dili ele almak için *tekrarlayan ağlar* ve *dönüştürücüler*.

## Kitaplıkları yükleme

Bu kursu çalıştırmak için yerel Python kurulumunuzu kullanıyorsanız, NLP için gerekli tüm kitaplıkları aşağıdaki komutları kullanarak yüklemeniz gerekebilir:

**PyTorch için**
```bash
pip install -r requirements-pytorch.txt
```
**TensorFlow için**
```bash
pip install -r requirements-tf.txt
```

> TensorFlow ile NLP'yi şu kaynakta deneyebilirsiniz: [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## GPU uyarısı

Bu bölümdeki bazı örneklerde oldukça büyük modeller eğiteceğiz.
* **GPU destekli bir bilgisayar kullanın**: Büyük modellerle çalışırken bekleme sürelerini azaltmak için not defterlerinizi GPU destekli bir bilgisayarda çalıştırmanız önerilir.
* **GPU belleği kısıtlamaları**: GPU'da çalıştırmak, özellikle büyük modelleri eğitirken GPU belleğinin tükenmesine yol açabilir.
* **GPU bellek kullanımı**: Eğitim sırasında kullanılan GPU belleği miktarı, mini yığın boyutu da dahil olmak üzere çeşitli etkenlere bağlıdır.
* **Mini yığın boyutunu küçültün**: GPU belleğiyle ilgili sorun yaşarsanız, olası bir çözüm olarak kodunuzdaki mini yığın boyutunu azaltmayı deneyin.
* **TensorFlow'da GPU belleğini serbest bırakma**: TensorFlow'un eski sürümleri, tek bir Python çekirdeğinde birden fazla model eğitilirken GPU belleğini doğru biçimde serbest bırakmayabilir. GPU belleği kullanımını etkili bir şekilde yönetmek için TensorFlow'u GPU belleğini yalnızca gerektiğinde ayıracak şekilde yapılandırabilirsiniz.
* **Kod ekleme**: TensorFlow'u GPU belleği ayırma miktarını yalnızca gerektiğinde artıracak şekilde ayarlamak için not defterlerinize aşağıdaki kodu ekleyin:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

NLP'yi klasik makine öğrenimi perspektifinden öğrenmekle ilgileniyorsanız şu kaynağa göz atın: [bu dersler dizisi](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Bu bölümde
Bu bölümde şunları öğreneceğiz:

* [Metni tensörler olarak temsil etme](13-TextRep/README.md)
* [Sözcük gömmeleri](14-Embeddings/README.md)
* [Dil modelleme](15-LanguageModeling/README.md)
* [Tekrarlayan sinir ağları](16-RNN/README.md)
* [Üretici ağlar](17-GenerativeNetworks/README.md)
* [Dönüştürücüler](18-Transformers/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->