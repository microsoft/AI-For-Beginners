# Dikkat Mekanizmaları ve Transformer'lar

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ai/quiz/35)

NLP alanındaki en önemli sorunlardan biri **makine çevirisidir**, Google Translate gibi araçların temelini oluşturan önemli bir görevdir. Bu bölümde makine çevirisine ya da daha genel olarak herhangi bir *diziden diziye* görevine (aynı zamanda **cümle dönüşümü**).

RNN'lerde diziden diziye dönüşüm, biri **kodlayıcı**, bir girdi dizisini gizli bir duruma indirgeyen, diğeri ise **kod çözücü**, bu gizli durumu çevrilmiş bir sonuca açan iki tekrarlayan ağla uygulanır. Bu yaklaşımın birkaç sorunu vardır:

* Kodlayıcı ağın son durumu, bir cümlenin başlangıcını hatırlamakta zorlanır; bu da uzun cümleler için modelin kalitesinin düşmesine neden olur
* Bir dizideki tüm sözcüklerin sonuç üzerindeki etkisi aynıdır. Oysa gerçekte, girdi dizisindeki belirli sözcükler çoğu zaman ardışık çıktıları diğerlerinden daha fazla etkiler.

**Dikkat mekanizmaları** RNN'nin her çıktı tahmininde her girdi vektörünün bağlamsal etkisini ağırlıklandırmaya olanak tanır. Bu, girdi RNN'sinin ve çıktı RNN'sinin ara durumları arasında kestirme bağlantılar oluşturularak uygulanır. Böylece y çıktı sembolü üretilirken<sub>t</sub>, tüm girdi gizli durumları h<sub>i</sub>farklı ağırlık katsayılarıyla dikkate alınır &alpha;<sub>t,i</sub>.

![Kodlayıcıyı gösteren görsel/toplamsal dikkat katmanına sahip kod çözücü modeli](../../../../../translated_images/tr/encoder-decoder-attention.7a726296894fb567.webp)

> Toplamsal dikkat mekanizmasına sahip kodlayıcı-kod çözücü modeli, şu çalışmadan: [Bahdanau ve diğerleri, 2015](https://arxiv.org/pdf/1409.0473.pdf), şu blog yazısından alıntılanmıştır: [bu blog yazısı](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Dikkat matrisi {&alpha;<sub>i,j</sub>} belirli girdi sözcüklerinin, çıktı dizisinde belirli bir sözcüğün üretilmesinde ne ölçüde rol oynadığını gösterir. Aşağıda böyle bir matrise örnek verilmiştir:

![Bahdanau'dan alınan RNNsearch-50'nin bulduğu örnek hizalamayı gösteren görsel - arviz.org](../../../../../translated_images/tr/bahdanau-fig3.09ba2d37f202a6af.webp)

> Şekil [Bahdanau ve diğerleri, 2015](https://arxiv.org/pdf/1409.0473.pdf) (Şekil 3)

Dikkat mekanizmaları, NLP'de günümüzdeki veya günümüze yakın en ileri başarıların büyük bölümünden sorumludur. Ancak dikkat eklemek, model parametrelerinin sayısını büyük ölçüde artırır ve bu da RNN'lerde ölçeklendirme sorunlarına yol açar. RNN'leri ölçeklendirmenin önündeki temel engellerden biri, modellerin tekrarlayan yapısının eğitimi toplu işlemeyle ve paralel hâle getirmeyi zorlaştırmasıdır. Bir RNN'de dizinin her öğesinin sıralı olarak işlenmesi gerekir; bu da işlemin kolayca paralelleştirilemeyeceği anlamına gelir.

![Bir kodlayıcı Çince karakterleri okurken, kod çözücü İngilizce "Knowledge is power" ifadesini üretir.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Şekil kaynağı: [Google'ın Blogu](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Dikkat mekanizmalarının benimsenmesi ve bu kısıt, BERT'ten (2018) GPT ailesi büyük dil modellerine kadar bugün bildiğimiz ve kullandığımız Transformer modellerinin ortaya çıkmasına yol açtı.

## Transformer modelleri

Transformer'ların ardındaki temel fikirlerden biri, RNN'lerin sıralı yapısından kaçınmak ve eğitim sırasında paralelleştirilebilen bir model oluşturmaktır. Bu, iki fikrin uygulanmasıyla sağlanır:

* konumsal kodlama
* RNN'ler yerine örüntüleri yakalamak için öz-dikkat mekanizmasının kullanılması (veya CNN'ler) (bu nedenle Transformer'ları tanıtan makalenin adı *[İhtiyacınız olan tek şey dikkattir](https://arxiv.org/abs/1706.03762)*

### Konumsal Kodlama/Gömme

Konumsal kodlama fikri şöyledir. 
1. RNN'ler kullanılırken belirteçlerin göreli konumu adım sayısıyla temsil edilir ve bu nedenle açıkça belirtilmesi gerekmez. 
2. Ancak dikkate geçtiğimizde, bir dizi içindeki belirteçlerin göreli konumlarını bilmemiz gerekir. 
3. Konumsal kodlama elde etmek için belirteç dizimizi, dizi içindeki belirteç konumlarından oluşan bir diziyle genişletiriz (yani 0, 1, 2, ... sayılarından oluşan bir diziyle; aşağıdaki şekil 1'den başlayarak sayıyor, ancak aynı şekilde çalışıyor).
4. Ardından belirteç konumunu bir belirteç gömme vektörüyle birleştiririz. Konum (tamsayısını) bir vektöre dönüştürmek için farklı yaklaşımlar kullanabiliriz:

* Belirteç gömmeye benzer, eğitilebilir gömme. Burada ele aldığımız yaklaşım budur. Hem belirteçlere hem de konumlarına gömme katmanları uygularız; böylece aynı boyutlarda gömme vektörleri elde eder ve bunları toplarız.
* Özgün makalede önerildiği gibi sabit konum kodlama işlevi.

<img src="../../../../../translated_images/tr/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Görselin sahibi: yazar

Konumsal gömme ile elde ettiğimiz sonuç, hem özgün belirteci hem de onun bir dizi içindeki konumunu temsil eder.

### Çok Başlı Öz-Dikkat

Sonraki adım, dizimizdeki örüntüleri yakalamaktır. Bunu yapmak için Transformer'lar bir **öz-dikkat** mekanizması kullanır; bu, esasen girdi ve çıktının aynı dizi olduğu durumda uygulanan dikkattir. Öz-dikkat uygulamak, cümle içindeki **bağlamı** dikkate almamızı ve hangi sözcüklerin birbiriyle ilişkili olduğunu görmemizi sağlar. Örneğin, *it*, gibi eş gönderim ifadelerinin hangi sözcüklere gönderme yaptığını görmemizi ve ayrıca bağlamı dikkate almamızı sağlar:

!["The animal didn't cross the street because it was too tired" cümlesinde "it" sözcüğüne yönelik dikkat en çok "animal" sözcüğündedir. "tired" sözcüğü "wide" olarak değiştirildiğinde dikkat en çok "street" sözcüğüne yönelir.](../../../../../translated_images/tr/CoreferenceResolution.861924d6d384a7d6.webp)

> Görselin kaynağı: [Google Blogu](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Transformer'larda, ağa **Çok Başlı Dikkat** kullanarak farklı bağımlılık türlerini (ör. uzun ve kısa vadeli sözcük ilişkileri, eş gönderim veya başka ilişkiler) yakalama gücü kazandırırız.

[TensorFlow Not Defteri](TransformersTF.ipynb) Transformer katmanlarının uygulanışı hakkında daha fazla ayrıntı içerir.

### Kodlayıcı-Kod Çözücü Dikkati

Transformer'larda dikkat iki yerde kullanılır:

* Öz-dikkat kullanarak girdi metnindeki örüntüleri yakalamak
* Dizi çevirisi yapmak için; bu, kodlayıcıyla kod çözücü arasındaki dikkat katmanıdır.

Kodlayıcı-kod çözücü dikkati, bu bölümün başında açıklanan RNN'lerde kullanılan dikkat mekanizmasına çok benzer. Bu animasyonlu diyagram, kodlayıcı-kod çözücü dikkatinin rolünü açıklar.

![Transformer modellerinde değerlendirmelerin nasıl yapıldığını gösteren animasyonlu GIF.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Her girdi konumu her çıktı konumuna bağımsız olarak eşlendiğinden Transformer'lar RNN'lerden daha iyi paralelleştirilebilir; bu da çok daha büyük ve ifade gücü daha yüksek dil modellerinin oluşturulmasını sağlar. Her dikkat başlığı, sözcükler arasındaki farklı ilişkileri öğrenmek için kullanılabilir ve bu da sonraki Doğal Dil İşleme görevlerini iyileştirir.

## BERT

**BERT** (Transformer'lardan Çift Yönlü Kodlayıcı Temsilleri) 12 katmanlı, çok büyük ve çok katmanlı bir Transformer ağıdır; *BERT-base*, ve *BERT-large*. için ise 24 katmana sahiptir. Model önce büyük bir metin derlemesi üzerinde (Vikipedi + kitaplar) denetimsiz eğitimle, (bir cümledeki maskelenmiş sözcükleri tahmin ederek)önceden eğitilir. Ön eğitim sırasında model, daha sonra ince ayar yoluyla başka veri kümelerinde kullanılabilecek önemli ölçüde dil anlayışı edinir. Bu sürece **aktararak öğrenme**.

![denir. BERT, maskelenmiş bir sözcük içeren bir cümle alır ve maskelenmiş konumdaki çıktıyı kullanarak sözcüğü tahmin eder.](../../../../../translated_images/tr/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Görsel [kaynağı](http://jalammar.github.io/illustrated-bert/)

## ✍️ Alıştırmalar: Transformer'lar

Öğrenmeye şu not defterlerinde devam edin:

* [PyTorch'ta Transformer'lar](TransformersPyTorch.ipynb)
* [TensorFlow'da Transformer'lar](TransformersTF.ipynb)

## Sonuç

Bu derste, NLP araç kutusunun temel araçları olan Transformer'lar ve Dikkat Mekanizmaları hakkında bilgi edindiniz. BERT, DistilBERT, BigBird, GPT ve daha fazlası gibi ince ayar yapılabilen birçok Transformer mimarisi çeşidi vardır. [HuggingFace paketi](https://github.com/huggingface/) bu mimarilerin birçoğunu PyTorch ile eğitmek için bir depo sunar. Transformers v5 artık TensorFlow'u desteklemediğinden, [TensorFlow not defteri](TransformersTF.ipynb) Keras ile bir Transformer bloğu uygular ve Hugging Face modellerini kullanmaz.

## 🚀 Meydan okuma

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Gözden Geçirme ve Bireysel Çalışma

* [Blog yazısı](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), Transformer'larla ilgili klasik [İhtiyacınız olan tek şey dikkattir](https://arxiv.org/abs/1706.03762) makalesini açıklıyor.
* [Bir dizi blog yazısı](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) Transformer mimarisini ayrıntılı olarak açıklıyor.

## [Ödev](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->