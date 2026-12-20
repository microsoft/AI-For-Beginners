# Tekrarlayan Sinir Ağları

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Önceki bölümlerde, metnin zengin anlamsal temsillerini ve gömmelerin üzerine basit bir doğrusal sınıflandırıcı kullandık. Bu mimari, bir cümledeki sözcüklerin birleştirilmiş anlamını yakalar; ancak sözcüklerin **sırasını** dikkate almaz; çünkü gömmelerin üzerindeki birleştirme işlemi bu bilgiyi özgün metinden kaldırmıştır. Bu modeller sözcük sıralamasını modelleyemediğinden, metin oluşturma veya soru yanıtlama gibi daha karmaşık ya da belirsiz görevleri çözemezler.

Metin dizisinin anlamını yakalamak için, **tekrarlayan sinir ağı**, ya da RNN adı verilen başka bir sinir ağı mimarisi kullanmamız gerekir. RNN'de cümlemizi ağa her seferinde bir simge olacak şekilde veririz ve ağ bir **durum**, üretir; ardından bu durumu bir sonraki simgeyle birlikte yeniden ağa veririz.

![RNN](../../../../../translated_images/tr/rnn.27f5c29c53d727b5.webp)

> Görselin sahibi yazar

X belirteçlerinin girdi dizisi verildiğinde<sub>0</sub>,...,X<sub>n</sub>, RNN bir sinir ağı blokları dizisi oluşturur ve geri yayılımı kullanarak bu diziyi uçtan uca eğitir. Her ağ bloğu bir çift alır: (X<sub>i</sub>,S<sub>i</sub>) girdi olarak ve sonuç olarak S<sub>i+1</sub> üretir. Son durum olan S<sub>n</sub> ya da (Y çıktısı<sub>n</sub>) sonucu üretmek üzere doğrusal bir sınıflandırıcıya girer. Tüm ağ blokları aynı ağırlıkları paylaşır ve tek bir geri yayılım geçişi kullanılarak uçtan uca eğitilir.

Durum vektörleri S<sub>0</sub>,...,S<sub>n</sub> ağ boyunca aktarıldığından, sözcükler arasındaki sıralı bağımlılıkları öğrenebilir. Örneğin, *değil* sözcüğü dizinin herhangi bir yerinde geçtiğinde, durum vektöründeki belirli öğeleri olumsuzlayarak olumsuzluk oluşturmayı öğrenebilir.

> ✅ Yukarıdaki görseldeki tüm RNN bloklarının ağırlıkları paylaşıldığından, aynı görsel sağ tarafta yinelemeli geri besleme döngüsüne sahip tek bir blok olarak gösterilebilir (sağda) ; bu döngü, ağın çıktı durumunu yeniden girdiye aktarır.

## Bir RNN Hücresinin Yapısı

Basit bir RNN hücresinin nasıl düzenlendiğine bakalım. Önceki durum S<sub>i-1</sub> ve geçerli simge X<sub>i</sub> girdi olarak alır ve çıktı durumu S<sub>i</sub> (üretmesi gerekir; ayrıca bazen, üretici ağlarda olduğu gibi, başka bir Y çıktısıyla da<sub>i</sub>ilgileniriz.).

Basit bir RNN hücresinde iki ağırlık matrisi bulunur: biri bir girdi simgesini dönüştürür, (buna W)diyelim; diğeri ise bir girdi durumunu dönüştürür, (H). Bu durumda ağın çıktısı şöyle hesaplanır: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b); burada &sigma; aktivasyon fonksiyonudur ve b ek bir yanlılıktır.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/tr/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Görselin sahibi yazar

Çoğu durumda girdi belirteçleri, boyutluluğu azaltmak için RNN'ye girmeden önce gömme katmanından geçirilir. Bu durumda girdi vektörlerinin boyutu *emb_size*, ve durum vektörünün boyutu *hid_size* ise W'nin boyutu *emb_size*&times;*hid_size*, ve H'nin boyutu *hid_size*&times;*hid_size*.

## Uzun Kısa Süreli Bellek (LSTM)

Klasik RNN'lerin başlıca sorunlarından biri, sözde **kaybolan gradyanlar** sorunudur. RNN'ler tek bir geri yayılım geçişiyle uçtan uca eğitildiğinden, hatayı ağın ilk katmanlarına geri yaymakta zorlanır; dolayısıyla ağ, birbirinden uzak belirteçler arasındaki ilişkileri öğrenemez. Bu sorunu önlemenin yollarından biri, **açık durum yönetimi** uygulamak ve sözde **kapıları**. kullanmaktır. Bu türden bilinen iki mimari vardır: **Uzun Kısa Süreli Bellek** (LSTM) ve **Kapılı Geçiş Birimi** (GRU).

![Uzun kısa süreli bellek hücresi örneğini gösteren görsel](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Görsel kaynağı henüz belirlenmedi

LSTM Ağı, RNN'ye benzer biçimde düzenlenmiştir; ancak katmandan katmana aktarılan iki durum vardır: asıl durum C ve gizli vektör H. Her birimde gizli vektör H<sub>i</sub> girdi X ile birleştirilir<sub>i</sub>ve bu ikisi, durum C'de neler olacağını şu öğeler aracılığıyla kontrol eder: **kapılar**. Her kapı, sigmoid aktivasyonu kullanan bir sinir ağıdır (ve çıktısı şu aralıktadır: [0,1]). Durum vektörüyle çarpıldığında bit düzeyinde bir maske gibi düşünülebilir. Aşağıdaki kapılar bulunur (yukarıdaki görselde soldan sağa):

* : **unutma kapısı** gizli bir vektör alır ve C vektörünün hangi bileşenlerini unutmamız, hangilerini ise aktarmamız gerektiğini belirler.
* : **girdi kapısı** girdi ve gizli vektörlerden bazı bilgileri alıp duruma ekler.
* : **çıktı kapısı** durumu, bir *tanh* aktivasyonu içeren doğrusal katman aracılığıyla dönüştürür; ardından yeni bir C durumu üretmek için gizli H vektörünü kullanarak bazı bileşenlerini seçer<sub>i</sub> C durumunu üretmek için<sub>i+1</sub>.

C durumunun bileşenleri, açılıp kapatılabilen bayraklar gibi düşünülebilir. Örneğin, *Alice* adıyla karşılaştığımızda, bunun bir kadın karaktere gönderme yaptığını varsaymak ve cümlede dişil bir isim bulunduğunu belirten durum bayrağını etkinleştirmek isteyebiliriz. Daha sonra şu ifadeyle karşılaştığımızda *ve Tom*, çoğul bir isim bulunduğunu belirten bayrağı etkinleştiririz. Böylece durumu değiştirerek cümlenin bölümlerine ait dilbilgisel özellikleri izleyebiliriz.

> ✅ LSTM'nin iç işleyişini anlamak için harika bir kaynak, şu mükemmel makaledir: [LSTM Ağlarını Anlamak](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopher Olah tarafından.

## Çift Yönlü ve Çok Katmanlı RNN'ler

Bir dizinin başından sonuna doğru tek yönde çalışan tekrarlayan ağları ele aldık. Bu yaklaşım doğal görünür; çünkü konuşmayı okuma ve dinleme biçimimize benzer. Ancak birçok pratik durumda girdi dizisine rastgele erişebildiğimizden, yinelemeli hesaplamayı her iki yönde de yürütmek anlamlı olabilir. Bu tür ağlara **çift yönlü** RNN'ler denir. Çift yönlü bir ağla çalışırken, her yön için bir tane olmak üzere iki gizli durum vektörüne ihtiyaç duyarız.

Tek yönlü veya çift yönlü olsun, tekrarlayan bir ağ bir dizi içindeki belirli örüntüleri yakalar ve bunları bir durum vektöründe saklayabilir ya da çıktıya aktarabilir. Evrişimli ağlarda olduğu gibi, daha üst düzey örüntüleri yakalamak ve ilk katmanın çıkardığı düşük düzeyli örüntülerden ilerlemek için ilk tekrarlayan katmanın üzerine başka bir tekrarlayan katman ekleyebiliriz. Bu da bizi şu kavrama götürür: **çok katmanlı RNN** ; bu yapı, önceki katmanın çıktısının sonraki katmana girdi olarak aktarıldığı iki veya daha fazla tekrarlayan ağdan oluşur.

![Çok katmanlı uzun kısa süreli bellek RNN'sini gösteren görsel](../../../../../translated_images/tr/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Görsel kaynağı: [bu harika yazı](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) Fernando López tarafından*

## ✍️ Alıştırmalar: Gömme Temsilleri

Öğrenmeye şu not defterlerinde devam edin:

* [PyTorch ile RNN'ler](RNNPyTorch.ipynb)
* [TensorFlow ile RNN'ler](RNNTF.ipynb)

## Sonuç

Bu ünitede RNN'lerin dizi sınıflandırması için kullanılabileceğini gördük; ancak aslında metin oluşturma, makine çevirisi ve daha fazlası gibi birçok başka görevi de yerine getirebilirler. Bu görevleri bir sonraki ünitede ele alacağız.

## 🚀 Meydan Okuma

LSTM'lerle ilgili bazı yayınları okuyun ve uygulamalarını değerlendirin:

- [Izgara Uzun Kısa Süreli Bellek](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Göster, Dikkat Et ve Anlat: Sinirsel Görsel Açıklama
Görsel Dikkatle Oluşturma](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Gözden Geçirme ve Bireysel Çalışma

- [LSTM Ağlarını Anlamak](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopher Olah tarafından.

## [Ödev: Not Defterleri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->