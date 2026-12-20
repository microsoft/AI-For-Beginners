# Doğal Dil İşleme

![Bir karalamada NLP görevlerinin özeti](../../../../translated_images/tr/ai-nlp.b22dcb8ca4707cea.webp)

Bu bölümde, aşağıdakilerle ilgili görevleri ele almak için Sinir Ağlarını kullanmaya odaklanacağız: **Doğal Dil İşleme (NLP)**. Bilgisayarların çözebilmesini istediğimiz pek çok NLP problemi vardır:

* **Metin sınıflandırma** metin dizileriyle ilgili tipik bir sınıflandırma problemidir. Örnek olarak e-posta iletilerini spam veya spam değil diye sınıflandırmak ya da makaleleri spor, iş dünyası, siyaset vb. kategorilere ayırmak verilebilir. Ayrıca sohbet botları geliştirirken çoğu zaman kullanıcının ne söylemek istediğini anlamamız gerekir; bu durumda **niyet sınıflandırması**. ile uğraşırız. Niyet sınıflandırmasında çoğu zaman çok sayıda kategoriyle ilgilenmemiz gerekir.
* **Duygu analizi** bir metnin duygusunu belirler. Bu, bir sınıflandırma görevi olabilir (örneğin olumlu ya da olumsuz) veya bir regresyon görevi olabilir (sürekli bir puan tahmin etme). **Yön temelli duygu analizinde** (ABSA), duyguyu farklı yönlere atarız; örneğin: *Bu restoranda mutfağı beğendim ama ortam berbattı*.
* **Adlandırılmış Varlık Tanıma** (NER) metinden belirli varlıkları çıkarma problemidir. Örneğin, şu ifadede *Yarın Paris'e uçmam gerekiyor* sözcüğünün *yarın* DATE anlamına geldiğini ve *Paris'in* LOCATION olduğunu anlamamız gerekebilir.  
* **Anahtar kelime çıkarımı** NER'a benzer; ancak belirli varlık türleri için önceden eğitim yapmadan, cümlenin anlamı açısından önemli sözcükleri otomatik olarak çıkarmamız gerekir.
* **Metin kümeleme** benzer cümleleri bir araya toplamak istediğimizde yararlı olabilir; örneğin teknik destek görüşmelerindeki benzer istekleri gruplandırmak gibi.
* **Soru yanıtlama** bir modelin belirli bir soruyu yanıtlama becerisidir. Model, girdi olarak bir metin parçası ve bir soru alır; sorunun yanıtının bulunduğu metin bölümünü belirtmesi gerekir (ya da bazen yanıt metnini oluşturması gerekir).
* **Metin Üretimi** bir modelin yeni metin oluşturma becerisidir. Bu, sonraki harfi tahmin eden bir sınıflandırma görevi olarak düşünülebilir/bazı *metin istemlerine*. dayalı olarak sonraki sözcüğü tahmin eder. Büyük dil modelleri olarak bilinen gelişmiş metin üretimi modelleri (GPT ailesi buna örnektir; bkz. [20. ders](./20-LangModels/README.md)), sınıflandırma gibi diğer NLP görevlerini de şu adlı bir teknikle çözebilir: [istem programlama](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) veya [istem mühendisliği](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Metin özetleme** bir bilgisayarın uzun bir metni “okumasını” ve birkaç cümleyle özetlemesini istediğimizde kullandığımız bir tekniktir.
* **Makine çevirisi** bir dilde metni anlama ve başka bir dilde metin üretmenin birleşimi olarak görülebilir.

Başlangıçta NLP görevlerinin çoğu dilbilgisi gibi geleneksel yöntemlerle çözülüyordu. Örneğin makine çevirisinde, ilk cümleyi bir sözdizimi ağacına dönüştürmek için ayrıştırıcılar kullanılıyordu; ardından cümlenin anlamını temsil etmek üzere daha üst düzey anlamsal yapılar çıkarılıyor ve bu anlamla hedef dilin dilbilgisine dayanarak sonuç üretiliyordu. Günümüzde pek çok NLP görevi sinir ağları kullanılarak daha etkili biçimde çözülüyor.

> Klasik NLP yöntemlerinin çoğu şu araçta uygulanmıştır: [Doğal Dil Araç Seti (NLTK)](https://www.nltk.org) adlı Python kitaplığı. Farklı NLP görevlerinin NLTK kullanılarak nasıl çözülebileceğini anlatan, çevrimiçi olarak erişilebilen harika bir kaynak vardır: [NLTK Kitabı](https://www.nltk.org/book/) .

Bu derste çoğunlukla NLP için Sinir Ağlarının kullanımına odaklanacağız ve gerektiğinde NLTK'den yararlanacağız.

Sinir ağlarını tablo verileri ve görüntülerle çalışmak için kullanmayı öğrendik. Bu veri türleri ile metin arasındaki temel fark, metnin değişken uzunlukta bir dizi olmasıdır; görüntülerde ise girdi boyutu önceden bilinir. Evrişimli ağlar girdi verilerindeki örüntüleri çıkarabilirken metindeki örüntüler daha karmaşıktır. Örneğin olumsuzluk, birçok sözcükle ayrılmış olsa bile özneden keyfi bir uzaklıkta bulunabilir (ör. *Portakalları sevmiyorum*, ile *Şu büyük, renkli ve lezzetli portakalları sevmiyorum*)ifadeleri yine de tek bir örüntü olarak yorumlanmalıdır. Bu nedenle dili ele almak için aşağıdakiler gibi yeni sinir ağı türlerini kullanmamız gerekir: *tekrarlayan ağlar* ve *transformer'lar*.

## Kitaplıkları Yükleme

PyTorch gereksinimleri (`requirements-pytorch.txt`) ve TensorFlow gereksinimleri (`requirements-tf.txt`) bu not defterleri için güncellendi. Özellikle:

* PyTorch not defterleri artık şunu kullanmıyor: `torchtext`, çünkü bunun [geliştirilmesi durduruldu](https://docs.pytorch.org/text/stable/). Verileri yüklemek ve sözcük dağarcıklarını oluşturmak için her ders klasöründeki küçük `nlpdata.py` yardımcıyı kullanıyorlar; gömme not defterindeki GloVe vektörleri ise şuradan geliyor: `gensim.downloader`.
* TensorFlow not defterlerinde, sürümleri şu dosyada sabitlenmiş Keras 3 kullanılıyor: [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Dosyada Hugging Face Transformers listelenmiyor: [Transformers v5, TensorFlow arka ucunu kaldırıyor](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), bu nedenle TensorFlow transformer not defteri kendi transformer bloğunu oluşturuyor ve Hugging Face BERT modellerine ince ayar yapmıyor; bunun için PyTorch not defterini kullanın.
* `tensorflow_text` Windows için wheel paketleri bulunmadığından yalnızca Linux ve macOS'ta yüklenir. TensorFlow not defterlerinin hiçbiri buna ihtiyaç duymaz.
* `tensorflow-datasets` içe aktarır `importlib_resources` ancak bunu yalnızca Python 3.9'dan eski sürümler için tanımlar; bu nedenle hem bu dosyada hem de ders gereksinimleri listesinde yer alır. Ayrıca dersin NumPy 1.26 ortamıyla uyumluluğu korumak için PyArrow 25.0.0 sürümünü sabitlerler. Kök requirements dosyası artık aynı TensorFlow 2.21 ailesini kullanıyor; eski TensorFlow 2.17 ortamlarında protobuf çakışması yaşanabilir (bkz. [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow adlandırılmış varlık tanıma not defteri şu dosyayı gerektirir: `ner_dataset.csv` dosyası; bu dosyayı şuradan [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)indirip not defteri klasörüne koymanız gerekir.

Yalıtılmış bir ortam kullanın ve seçtiğiniz not defterinin bağımlılıklarını denetleyin. İki çerçevenin gereksinimleri birbirinden ayrıdır.

**TAM OLARAK ÇALIŞTIRILDI:** Mevcut TensorFlow gereksinimleri, ders ve Binder gereksinimleriyle birlikte Linux Docker'da Python 3.11.18 ve 3.12.16, NumPy 1.26.4 ve SciPy 1.13.1 kullanılarak yüklendi. Depo kök dizininde `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` çevrimdışı sekiz denetimin tümünü (veri kümesi hazırlama, belirteçlere ayırma, eğitim ve model kaydetme dahil) başarıyla tamamladı.

**TEMEL DÜZEYDE ÇALIŞTIRILDI:** Bu gereksinimlerin önceki sürümleri Python 3.13'te yüklendi; TensorFlow Datasets kullanan altı not defteri ve PyTorch kullanan yedi not defteri ilk altı kod hücresini çalıştırdı.

**ÇALIŞTIRILMADI:** NLP not defterleri güncellenmiş yığın üzerinde baştan sona yeniden çalıştırılmadı. Bazıları veri kümelerini veya önceden eğitilmiş modelleri indirir (gömme not defteri yaklaşık 1,7 GB indirir), bu da önemli miktarda disk alanı ve ağ erişimi gerektirebilir.

> TensorFlow ile NLP'yi şu kaynakta deneyebilirsiniz: [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## PyTorch yardımcı kodu hakkında notlar

PyTorch yardımcıları, veri kümesi sözcük dağarcığında 0 dizinini dolgu, 1 dizinini ise bilinmeyen sözcükler için ayırır. Harici bir sözcük dağarcığı kullanırken `<unk>`olmadan `unk` için bir `encode` dizini belirtin ve modelde buna karşılık gelen bir gömme satırı bulunduğundan emin olun. Bildirilen epoch kaybı, skaler toplu iş kayıplarının örnek ağırlıklı ortalamasıdır; toplam indirgemeli kayıplar örnek sayısına bölünür.

## GPU Uyarısı

Bu bölümdeki bazı örneklerde oldukça büyük modeller eğiteceğiz.
* **GPU Destekli Bilgisayar Kullanın**: Büyük modellerle çalışırken bekleme süresini azaltmak için not defterlerinizi GPU destekli bir bilgisayarda çalıştırmanız önerilir.
* **GPU Belleği Sınırlamaları**: GPU'da çalıştırmak, özellikle büyük modelleri eğitirken GPU belleğinin tükenmesine yol açabilir.
* **GPU Belleği Kullanımı**: Eğitim sırasında kullanılan GPU belleği miktarı, mini toplu iş boyutu da dahil olmak üzere çeşitli etkenlere bağlıdır.
* **Mini Toplu İş Boyutunu Küçültün**: GPU belleğiyle ilgili sorun yaşarsanız olası bir çözüm olarak kodunuzdaki mini toplu iş boyutunu azaltmayı düşünebilirsiniz.
* **TensorFlow GPU Belleğini Serbest Bırakma**: TensorFlow'un eski sürümleri, tek bir Python çekirdeğinde birden fazla model eğitirken GPU belleğini doğru biçimde serbest bırakmayabilir. GPU belleği kullanımını etkili biçimde yönetmek için TensorFlow'u GPU belleğini yalnızca gerektiği kadar ayıracak şekilde yapılandırabilirsiniz.
* **Kod Ekleme**: TensorFlow'un GPU belleği ayırmasını yalnızca gerektiğinde artıracak şekilde ayarlamak için not defterlerinize aşağıdaki kodu ekleyin:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

NLP'yi klasik makine öğrenmesi bakış açısıyla öğrenmek istiyorsanız şu kaynağı ziyaret edin: [bu ders dizisi](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Bu Bölümde
Bu bölümde şunları öğreneceğiz:

* [Metni tensörler olarak temsil etme](13-TextRep/README.md)
* [Sözcük Gömüleri](14-Embeddings/README.md)
* [Dil Modellemesi](15-LanguageModeling/README.md)
* [Tekrarlayan Sinir Ağları](16-RNN/README.md)
* [Üretici Ağlar](17-GenerativeNetworks/README.md)
* [Transformer'lar](18-Transformers/README.md)
* [Adlandırılmış Varlık Tanıma](19-NER/README.md)
* [Önceden Eğitilmiş Büyük Dil Modelleri](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->