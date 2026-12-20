# Çalışma Rehberi

Bu rehber, Yapay Zekâya Giriş kursunda ilerleyişinizi planlamanıza yardımcı olur&#46; Nereden başlayacağınızı, her derste ne yapacağınızı, ne kadar zaman ayırmanız gerektiğini ve bir sonraki aşamaya geçmeye hazır olup olmadığınızı nasıl anlayacağınızı gösterir&#46; Derslerin yerini tutmaz&#46; Her ders sayfası ve not defteri asıl başvuru kaynağıdır&#46;

Bağlantı kontrolü&#58; Bu rehberdeki bağlantılar 11 Aralık 2026 tarihinde kontrol edildi&#46;

İlgili sayfalar&#58; [kurs README dosyası](./README.md), [sorun giderme rehberi](./troubleshoot.md)ve [kurulum rehberi](./lessons/0-course-setup/setup.md).

## İçindekiler

- [İzleyeceğiniz yolu seçin](#choose-your-path)
- [Başlamadan önce](#before-you-begin)
- [Öğrenme yolu](#learning-path)
- [Çalışma ipuçları](#study-tips)
- [Öğrenmeye devam edin](#keep-learning)
- [Sık karşılaşılan sorunlar](#common-problems)

## İzleyeceğiniz yolu seçin

Size en uygun görünen satırı seçin&#46; İstediğiniz zaman yolunuzu değiştirebilirsiniz&#46;

| Eğer&#46;&#46;&#46; | Buradan başlayın | Ardından |
| -- | -- | -- |
| Yapay zekâya yeniyseniz | [1&#46; Ders](./lessons/1-Intro/README.md), ardından [Öğrenme yolunu](#learning-path) sırayla izleyin | Her seferinde bir ders yapın&#46; Testleri ve her dersten bir not defterini tamamlayın&#46; |
| Zamanınız kısıtlıysa | Aşağıdaki [hızlandırılmış yolu](#fast-track) izleyin | Atladığınız derslere daha sonra geri dönün&#46; |
| Makine öğrenimine zaten aşinaysanız | [Makine öğrenimini zaten biliyor musunuz?](#already-know-ml) aşağıya bakın | Bildiğiniz dersleri gözden geçirin&#46; Yeni olan not defterlerini yapın&#46; |
| GPU&#39;nuz veya bulut hesabınız yoksa | [GPU yok, bulut hesabı yok](#no-gpu-no-cloud-account) aşağıya bakın | Yerel olarak başlayın&#46; Başlamak için hesaba ihtiyacınız yok&#46; |
| TensorFlow ile PyTorch arasında seçim yaparken | [TensorFlow mu, PyTorch mu?](#tensorflow-or-pytorch) aşağıya bakın | Birini seçin ve onunla devam edin&#46; |
| Barındırılan dil modellerini merak ediyorsanız | [Yerel veya barındırılan modeller](#local-or-hosted-ai-models) aşağıya bakın | Önce temel dersleri tamamlayın&#46; Barındırılan modeller isteğe bağlıdır&#46; |

### Yapay zekâya yeniyseniz

1. Bu rehberin [Başlamadan önce](#before-you-begin) bölümünü okuyun&#46;
2. İsteğe bağlı hazırlık&#58; [başlangıç seviyesine uygun örnekler](./examples/README.md) kısa, bağımsız programlardır&#46; İstenen Python sürümünü o sayfadan kontrol edin&#46; Kurs not defterleri için Python 3&#46;11 veya 3&#46;12 gerekir&#46;
3. 1&#46; Dersten başlayarak [Öğrenme yolunu](#learning-path) izleyin&#46; Kurs, haftada yaklaşık iki ders olacak şekilde 12 haftalık olarak planlanmıştır; ancak daha yavaş ilerleyebilirsiniz&#46;

### Hızlandırılmış yol

Bu sıralama, kurs boyunca tek bir izlek sunar&#58; sinir ağı temelleri, görüntü işleme, metin, dil modelleri ve etik&#46; Sembolik yapay zekâ dersini, kendi çerçevenizi oluşturma dersini ve sonraki görüntü işleme derslerini atlar&#46;

| Sıra | Ders | Hızlandırılmış yolda yer alma nedeni |
| -- | -- | -- |
| 1 | [1&#46; Ders&#58; Yapay Zekâya Giriş ve Tarihçesi](./lessons/1-Intro/README.md) | Diğer her şey için gerekli terimleri öğretir&#46; |
| 2 | [3&#46; Ders&#58; Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Eğitilebilir ilk modeliniz&#46; |
| 3 | [5&#46; Ders&#58; Çerçevelere Giriş ve Aşırı Öğrenme](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Seçtiğiniz çerçeveyi ve aşırı öğrenmeyi tanıtır&#46; |
| 4 | [7&#46; Ders&#58; Evrişimli Sinir Ağları](./lessons/4-ComputerVision/07-ConvNets/README.md) | Modern görüntü modellerinin temelindeki fikir&#46; |
| 5 | [8&#46; Ders&#58; Önceden Eğitilmiş Ağlar ve Transfer Öğrenimi](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Çoğu proje, mevcut modelleri yeniden kullanarak başlar&#46; |
| 6 | [13&#46; Ders&#58; Metin Temsili](./lessons/5-NLP/13-TextRep/README.md) | Metnin sayılara nasıl dönüştüğünü anlatır&#46; |
| 7 | [14&#46; Ders&#58; Gömme Vektörleri](./lessons/5-NLP/14-Embeddings/README.md) | Vektörler olarak kelimeler&#46; |
| 8 | [16&#46; Ders&#58; Yinelemeli Sinir Ağları](./lessons/5-NLP/16-RNN/README.md) | Diziler için modeller&#46; |
| 9 | [18&#46; Ders&#58; Transformer&#39;lar](./lessons/5-NLP/18-Transformers/README.md) | Güncel dil modellerinin arkasındaki mimari&#46; |
| 10 | [20&#46; Ders&#58; Önceden Eğitilmiş Büyük Dil Modelleri](./lessons/5-NLP/20-LangModels/README.md) | Önceden eğitilmiş bir dil modelini kullanma&#46; |
| 11 | [24&#46; Ders&#58; Yapay Zekâ Etiği ve Sorumlu Yapay Zekâ](./lessons/7-Ethics/README.md) | Bunu atlamayın&#46; |

Tüm dizi için tahmini süre&#58; laboratuvar çalışmaları hariç yaklaşık 12 ila 21 saat&#46; Tahminlerin açıklaması [Başlamadan önce](#before-you-begin).

### Makine öğrenimini zaten biliyor musunuz?

Kursa ortasından başlayabilirsiniz&#46; Dersler, III&#46; Bölümdeki fikirlerin üzerine kuruludur&#58; (sinir ağları), bu nedenle önce 3 ila 5&#46; dersleri gözden geçirin&#46; 5&#46; Ders çerçeve not defterlerini gösterir; böylece kursta kullanılan TensorFlow veya PyTorch tarzına hızla uyum sağlayabilirsiniz&#46;

| Hedefiniz | Şuradan başlayın | Notlar |
| -- | -- | -- |
| Bilgisayarlı görü | [7&#46; Ders&#58; Evrişimli Sinir Ağları](./lessons/4-ComputerVision/07-ConvNets/README.md) | 6&#46; Ders OpenCV ile görüntü işlemeyi kapsar&#46; OpenCV kullanmadıysanız bu dersi yapın&#46; |
| Doğal dil işleme | [13&#46; Ders&#58; Metin Temsili](./lessons/5-NLP/13-TextRep/README.md) | Önce [NLP bölümü README dosyasını](./lessons/5-NLP/README.md) okuyun&#46; Kitaplıklarla ilgili uyarıları listeler&#46; |
| Dil modelleri | [18&#46; Ders&#58; Transformer&#39;lar](./lessons/5-NLP/18-Transformers/README.md), ardından [20&#46; Ders](./lessons/5-NLP/20-LangModels/README.md) | 14&#46; ve 16&#46; dersler yararlı bir arka plan sağlar&#46; |
| Pekiştirmeli öğrenme, genetik algoritmalar veya ajanlar | [VI&#46; Bölüm](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Bu dersler büyük ölçüde diğerlerinden bağımsızdır&#46; |

### GPU yok, bulut hesabı yok

Kursun tamamını kendi bilgisayarınızda takip edebilirsiniz&#46; Şu sayfa&#58; [Kodu çalıştırma yöntemi](./lessons/0-course-setup/how-to-run.md) Azure hesabı, aboneliği veya model API anahtarı olmadan da devam edebileceğinizi belirtir&#46;

- İlk derslerle başlayın&#46; Bunlarda küçük örnekler kullanılır&#46;
- İlerleyen görüntü işleme ve NLP derslerinde daha büyük modeller eğitilir&#46; Ders metninde bazı görevlerin &#34;CPU&#39;da kolayca çözülemeyeceği&#34; belirtilir&#58; (8&#46; Ders)&#46; Ayrıca NLP bölümü README dosyası büyük modeller için GPU önerir&#46; Eğitim yavaşsa daha küçük bir seçenek kullanın (bkz&#46; [Çalışma ipuçları](#study-tips)) veya not defterini yeniden çalıştırmak yerine kaydedilmiş çıktısını okuyun&#46;
- Yerel Windows&#39;ta TensorFlow 2&#46;11 ve sonraki sürümler CUDA GPU&#39;larını desteklemez&#46; Kodu çalıştırma rehberi WSL2&#39;yi, Linux&#39;u veya CPU&#39;da çalıştırmayı önerir&#46;
- Binder bazı web erişimlerini engeller; bu nedenle veri kümeleri veya modeller indiren not defterleri burada çalışmayabilir&#46;
- Google Colab gibi ücretsiz GPU seçenekleri vardır, ancak başlamak için bunlara ihtiyacınız yoktur&#46;

### TensorFlow mu, PyTorch mu?

Çoğu derste not defterlerinin her iki sürümü de sunulur&#46; 5&#46; Ders, tercih ettiğiniz çerçeveyi seçip yalnızca ona karşılık gelen not defterlerini izlemenizi söyler&#46; Yine de not defterleri kuramsal bilgiler de içerdiğinden en az bir sürümün tamamını okuyun&#46;

| Ders | Neler var? |
| -- | -- |
| 2, 3, 4, 6, 21 | PyTorch ve TensorFlow sürümleri arasında ayrım yok&#46; Bu not defterleri iki çerçeveden hiçbirini içe aktarmaz&#46; |
| 5 | PyTorch, Keras kullanan TensorFlow (düşük seviyeli)ve Keras (yüksek seviyeli). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Bir PyTorch not defteri ve bir TensorFlow not defteri&#46; |
| 8 | PyTorch ve TensorFlow ile transfer öğrenimi&#46; &#34;Adversarial Cat&#34; not defteri yalnızca TensorFlow kullanır&#46; |
| 11 | Farklı şeyler öğreten iki not defteri&#46; TensorFlow olanı, Keras&#39;ta temel bir döşeme yaklaşımını ve sınırlayıcı kutu regresyonunu kapsar&#46; PyTorch olanı IoU, maksimum olmayan bastırma ve Ortalama Kesinlik hesaplar ve önceden eğitilmiş bir algılayıcı çalıştırır&#46; İkisini de okuyun&#46; |
| 19 | Yalnızca TensorFlow&#46; |
| 20 | Yalnızca PyTorch&#46; |
| 23, 24 | Çerçeve yok&#46; 23&#46; Derste NetLogo kullanılır&#46; 24&#46; Ders okuma dersidir&#46; |

Herhangi bir şey yüklemeden önce ders sayfasını kontrol edin&#46; Örneğin, NLP derslerinde PyTorch not defterleri için bir gereksinim dosyası, TensorFlow not defterleri içinse başka bir dosya vardır&#46; Ayrıca TensorFlow adlandırılmış varlık tanıma not defteri, önce Kaggle&#39;dan indirmeniz gereken bir veri kümesi gerektirir&#46;

### Yerel veya barındırılan yapay zekâ modelleri

Bu, [kurs README dosyasındaki](./README.md).

| | &#34;Rotanızı seçin&#34; bölümüyle eşleşir (buradan başlayın) | Barındırılan rota (isteğe bağlı) |
| -- | -- | -- |
| Modelin çalıştığı yer | Bilgisayarınızda | Kendi Microsoft Foundry projenizde |
| Gerekenler | Azure hesabı, aboneliği veya API anahtarı gerekmez | Azure aboneliği ve Microsoft Entra ID ile oturum açma |
| Maliyet | Kendi donanımınız | Kullanım ücretli olabilir |
| Modeli kim yönetiyor? | Siz | Hizmet&#46; Modelleri, yayımlanmış bir takvime göre kullanım dışı bırakır&#46; |

Temel dersler için barındırılan rotayı izlemeniz gerekmez&#46; 20&#46; Dersin örnek not defteri bir modeli yerel olarak çalıştırır&#46; Barındırılan modellerle ilgili dersler isteğe bağlıdır&#58; [MAI görüntü modeli laboratuvarı](./lessons/4-ComputerVision/X1-MAIVision/README.md) Azure hesabı gerektirir, görüntü başına ücretlidir ve canlı bir hizmette test edilmemiştir&#46; Barındırılan bir modeli deneyecekseniz önce [kullanım dışı bırakma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kontrol edin ve mevcut model için ders sayfasına bakın&#46;

## Başlamadan önce

### Bilmeniz gerekenler

- **Python temelleri.** Kısa betikleri okuyabilmelisiniz&#58; değişkenler, döngüler, işlevler ve listeler&#46; Uzman olmanız gerekmez&#46;
- **Lise düzeyinde matematik.** Ortalamalar, basit olasılık ve grafik kavramı başlamak için yeterlidir&#46; Gradyan inişi de dâhil olmak üzere geri kalanı derslerde anlatılır&#46;
- **Merak.** Kodu değiştirip ne olduğunu göreceksiniz&#46;

Kurs ileri düzey matematik öğretmez&#46; README bu konu için bir ders kitabı önerir&#46;

### Bilgisayarınızı kurun

1. Şunu okuyun&#58; [Bu Müfredata Başlarken](./lessons/0-course-setup/setup.md).
2. Şu yönergeleri izleyin&#58; [Kodu çalıştırma yöntemi](./lessons/0-course-setup/how-to-run.md)&#46; Yerel rotada miniconda ve şu adla oluşturulmuş bir ortam kullanılır&#58; `ai4beg`.
3. Python 3&#46;11 veya 3&#46;12 kullanın&#46; Şu belge&#58; [sorun giderme rehberi](./troubleshoot.md) , sabitlenmiş Keras, TensorFlow ve Gensim sürümlerinin daha eski veya daha yeni Python sürümlerine yüklenmediğini belirtir&#46;
4. Kodu çalıştırma rehberinde önerildiği gibi, uyumsuz ders bağımlılıklarını ayrı ortamlarda tutun&#46;

Henüz herhangi bir şey yüklemek istemiyorsanız dersleri GitHub&#39;da okuyabilir ve not defterlerindeki kaydedilmiş çıktılara bakabilirsiniz&#46;

### Bu rehberdeki seviyeler ne anlama geliyor?

Derslerde seviye etiketi kullanılmaz&#46; Bu rehber, planlamaya yardımcı olması için üç etiket kullanır&#58;

| Etiket | Anlamı |
| -- | -- |
| Başlangıç | Çoğunlukla okuma ve küçük kod değişiklikleri&#46; Bir dizüstü bilgisayarda hızlıca çalışır&#46; |
| Orta | Bir model eğitir veya daha büyük bir veri kümesiyle çalışırsınız&#46; Beklemeniz gerekebilir&#46; |
| İleri | Ek kitaplıklar, büyük indirmeler gerekir veya GPU büyük kolaylık sağlar&#46; |

### Süre tahminleri hakkında

Bu rehberdeki tüm süreler kesin vaatler değil, planlama tahminleridir&#46; Okuma miktarına ve bir derste kaç not defteri olduğuna göre aralıklar verilir&#46; Şu varsayımlara dayanırlar&#58;

- Ders sayfasını okuma ve testleri yapma&#58; 20 ila 40 dakika&#46;
- Bir not defterini tamamlama&#58; 45 ila 90 dakika&#46;
- Laboratuvar çalışmaları&#58; 1 ila 3 saat ekleyin&#46;

Kurulum, veri kümesi ve model indirmeleri ile uzun eğitim çalıştırmaları bu sürelere dâhil değildir&#46; Harcayacağınız süre donanımınıza bağlıdır&#46;

### Testler

Her derste ders öncesi ve ders sonrası bir test bulunur&#46; Bunlar düşük risklidir&#46; İlk test konuya hazırlanmanıza, ikincisi ise öğrendiklerinizi hatırlamanıza yardımcı olur&#46; Tüm testler [çevrimiçi test uygulamasında](https://ff-quizzes.netlify.app/)bulunur ve her ders kendi testine bağlantı verir&#46; Test uygulamasını yerel olarak şu konumdan da çalıştırabilirsiniz&#58; `etc/quiz-app` klasörü; [kurs README dosyasında](./README.md#quizzes) açıklandığı gibi&#46;

### Ücrete yol açabilecekler

- Temel kursu kendi bilgisayarınızda tamamlamak için ücretli bir hizmet gerekmez&#46;
- Barındırılan model rotaları isteğe bağlıdır ve Azure aboneliğinizden ücret alınmasına neden olabilir&#46; MAI görüntü laboratuvarında görüntü başına ücret alınır&#46;
- Bulut GPU makineleri (örneğin Azure sanal makineleri) de ücretlendirilir&#46; Fiyatları kontrol edin ve işiniz bittiğinde makineyi durdurun&#46;

## Öğrenme yolu

Bu yol, kurs bölümlerini izler&#46; Her tabloda &#34;Bunu yapın&#34; sütunu, ders klasöründeki etkinlikleri listeler&#46; Şu etiketle işaretlenen öğeler&#58; **İsteğe bağlı** veya **Ek** atlanabilir&#46;

Her derste, [bireysel çalışma adımlarındaki](./lessons/0-course-setup/setup.md) rutin işe yarar&#58;

1. Ders öncesi kısa sınavı çözün&#46;
2. Ders sayfasını okuyun&#46;
3. Bir not defterini çalıştırın ve içindeki görevi deneyin&#46;
4. Ders sonrası kısa sınavı çözün&#46;
5. Varsa laboratuvar çalışmasını veya ödevi yapın&#46;

### Aşama 1&#58; Temeller (1&#46; ve 2&#46; dersler)

**Amaç:** Yapay zekânın ne olduğunu, nasıl geliştiğini ve sembolik yapay zekânın bilgiyi nasıl temsil ettiğini anlamak&#46;

**Ön koşul:** 1&#46; dersi okumak için kurulum gerekmez&#46; 2&#46; derste not defterleri var; bu nedenle önce [kurulumu](#set-up-your-computer) tamamlayın&#46;

| Sıra | Ders | Yapılacaklar | Çerçeveler | Tahmini süre |
| -- | -- | -- | -- | -- |
| 1 | [Yapay Zekâya Giriş ve Tarihçesi](./lessons/1-Intro/README.md) | Kısa sınavlar, okuma, görev&#46; Ödev (isteğe bağlı): [Game Jam](./lessons/1-Intro/assignment.md), kısa bir deneme&#46; | Yok | 20 ila 40 dk, deneme için yaklaşık 1 saat ek olarak |
| 2 | [Bilgi Gösterimi ve Uzman Sistemler](./lessons/2-Symbolic/README.md) | Kısa sınavlar, okuma&#46; Not defterleri&#58; [Hayvanlar](./lessons/2-Symbolic/Animals.ipynb) (uzman sistemi), [Aile Ontolojisi](./lessons/2-Symbolic/FamilyOntology.ipynb), [Kavram Grafiği](./lessons/2-Symbolic/MSConceptGraph.ipynb)&#46; Ödev (isteğe bağlı): [Bir Ontoloji Oluşturma](./lessons/2-Symbolic/assignment.md). | Yok | Üç not defterinin tamamı için 2 ila 4 saat |

**Kontrol noktası.** Şunları yapabiliyorsanız devam etmeye hazırsınız&#58;

- Zayıf yapay zekâ ile güçlü yapay zekâ arasındaki farkı açıklayın ve Turing Testi&#39;ni tanımlayın&#46;
- Yapay zekâya yukarıdan aşağıya yaklaşımı, aşağıdan yukarıya yaklaşımdan ayırt edin&#46;
- Bir uzman sistemde ileriye ve geriye doğru çıkarım arasındaki farkı açıklayın&#46;
- Ontolojinin ne olduğunu tanımlayın ve küçük bir örnek verin&#46;

### Aşama 2&#58; Sinir ağları (3 ila 5&#46; dersler)

**Amaç:** Önce bir sinir ağını elle oluşturun, ardından çerçevelerin bunu nasıl kolaylaştırdığını görün&#46; Aşırı öğrenmeyi fark etmeyi öğrenin&#46;

**Ön koşul:** Bilgisayarınızda Python ve Jupyter çalışıyor olmalı&#46; Şimdi TensorFlow veya PyTorch&#39;u seçin&#46;

| Sıra | Ders | Yapılacaklar | Çerçeveler | Tahmini süre |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kısa sınavlar, okuma, [Perceptron not defteri](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)&#46; Laboratuvar&#58; [çok sınıflı sınıflandırma](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Tek not defteri | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 4 | [Çok Katmanlı Perceptron ve Kendi Çerçevemizi Oluşturma](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kısa sınavlar, okuma, [OwnFramework not defteri](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)&#46; Laboratuvar&#58; [kendi çerçevenizle MNIST](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Tek not defteri | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 5 | [Çerçevelere Giriş ve Aşırı Öğrenme](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kısa sınavlar, okuma&#46; Şunlardan biri&#58; [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [Keras ile TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), veya [Keras (üst düzey)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)&#46; Laboratuvar&#58; [PyTorch veya TensorFlow ile sınıflandırma](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 ila 3 saat, laboratuvar için &#43;1 ila 3 saat |

Bölümün [genel bakışı](./lessons/3-NeuralNetworks/README.md) bir nöron modelini tanıtır&#46; Hızlı ilerlemek istiyorsanız 5&#46; derste, düşük seviyeli not defterlerini atlayıp doğrudan üst düzey not defterine geçebileceğiniz belirtiliyor&#46;

**Kontrol noktası.** Şunları yapabiliyorsanız devam etmeye hazırsınız&#58;

- Yapay bir nöronu girdiler, ağırlıklar ve bir aktivasyon fonksiyonu olarak tanımlayın&#46;
- Gradyan inişi ve geri yayılımın ne yaptığını kendi sözcüklerinizle açıklayın&#46;
- MNIST rakamları üzerinde bir modeli eğitin ve doğruluğunu bildirin&#46;
- Aşırı öğrenmeyi nasıl tespit edebileceğinizi söyleyin ve bunu azaltmanın bir yolunu belirtin&#46;

### Aşama 3&#58; Bilgisayarlı görü (6 ila 12&#46; dersler ve ekler)

**Amaç:** Görüntülerle çalışmak&#58; onları işlemek, sınıflandırmak, oluşturmak, içlerindeki nesneleri bulmak ve pikselleri etiketlemek&#46;

**Ön koşul:** Aşama 2 kontrol noktasındaki konulara hâkim olun&#46; Buradaki bazı not defterleri veri kümeleri veya önceden eğitilmiş modeller indirir&#46;

| Sıra | Ders | Yapılacaklar | Çerçeveler | Tahmini süre |
| -- | -- | -- | -- | -- |
| 6 | [Bilgisayarlı Görüye Giriş&#46; OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV not defteri](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)&#46; Laboratuvar&#58; [optik akışla hareket algılama](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 7 | [Evrişimli Sinir Ağları](./lessons/4-ComputerVision/07-ConvNets/README.md) | Tek not defteri&#58; [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) veya [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)&#46; Okuma&#58; [CNN mimarileri](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)&#46; Laboratuvar&#58; [evcil hayvan yüzleri](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 8 | [Önceden Eğitilmiş Ağlar ve Aktarım Öğrenmesi](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Tek not defteri&#58; [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) veya [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)&#46; Okuma&#58; [Eğitim İpuçları](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)&#46; Ek&#58; [Düşmanca Kedi](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)&#46; Laboratuvar&#58; [Oxford evcil hayvanları](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 ila 3 saat, laboratuvar için &#43;1 ila 3 saat |
| 9 | [Otomatik Kodlayıcılar ve VAE&#39;ler](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Tek not defteri&#58; [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) veya [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)&#46; Ödev, TensorFlow not defterinin sonundaki görevdir&#46; | PyTorch, TensorFlow | 1 ila 2 saat |
| 10 | [Üretici Çekişmeli Ağlar ve Stil Aktarımı](./lessons/4-ComputerVision/10-GANs/README.md) | Tek not defteri&#58; [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) veya [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)&#46; İsteğe bağlı&#58; [Stil Aktarımı](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 ila 3 saat |
| 11 | [Nesne Algılama](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | İki not defteri farklı şeyler öğretir&#58; [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) ve [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)&#46; Laboratuvar&#58; [baş algılama](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | Her not defteri için 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 12 | [Anlamsal Bölütleme&#46; U&#45;Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Tek not defteri&#58; [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) veya [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)&#46; Laboratuvar&#58; [vücut bölütleme](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), Kaggle&#39;dan elle veri kümesi indirmeniz gerekir&#46; | PyTorch, TensorFlow | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| İsteğe bağlı | [MAI görüntü modeliyle görüntüler oluşturma ve düzenleme](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI not defteri](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)&#46; Barındırılır, Azure hesabı gerektirir, görüntü başına ücretlidir ve canlı olarak doğrulanmamıştır&#46; Güncel model için derse bakın&#46; | Barındırılan model | 1 ila 2 saat, ayrıca Azure kurulumu |
| Ek | [Çok Modlu Ağlar, CLIP ve VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP not defteri](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Derse bakın | 1 ila 2 saat |

Bu aşama için notlar&#58;

- 15&#46; derste ayrıca [Gensim ile Word2Vec ve FastText eğitimi](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)sunuluyor&#46; Kendi vektörlerinizi eğitip bunları bir haber sınıflandırıcısında karşılaştırıyor&#46; Python 3&#46;11 veya 3&#46;12 ile [ayrı gereksinim dosyasını](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) kullanın&#46;
- 9&#46; dersin [README dosyası](./lessons/4-ComputerVision/09-Autoencoders/README.md) , TensorFlow not defterindeki VAE bölümünün Keras 3&#39;ün desteklemediği eski API&#39;leri kullandığını söylüyor ve bunun yerine bir Keras örneğine yönlendiriyor&#46;
- 11&#46; dersin [README dosyası](./lessons/4-ComputerVision/11-ObjectDetection/README.md) , YOLO makalelerinin tarihsel nitelikte olduğunu belirtiyor&#46; Fikirleri öğrenmek için okuyun&#46;
- MAI laboratuvarında görüntüler oluşturulur ve düzenlenir&#46; Sınıflandırma veya algılama yapılmadığından 7 ila 12&#46; derslerin yerini tutmaz&#46;

**Kontrol noktası.** Şunları yapabiliyorsanız devam etmeye hazırsınız&#58;

- OpenCV ile bir görüntü yükleyin ve basit bir filtre veya işlem uygulayın&#46;
- Evrişimli bir ağın filtrelerinin ne yaptığını ve piramit mimarisinin ne olduğunu açıklayın&#46;
- Aktarım öğrenmesini tanımlayın ve önceden eğitilmiş bir ağı özellik çıkarıcı olarak kullanın&#46;
- Bir üreticinin ve bir ayırıcının birbirlerine karşı nasıl eğitildiğini açıklayın&#46;
- IoU ve maksimum olmayan bastırmayı tanımlayın; bölütlemenin algılamaya ne kattığını söyleyin&#46;

### Aşama 4&#58; Doğal dil işleme (13 ila 20&#46; dersler)

**Amaç:** Metni sayılara dönüştürmek, sözcük gömmelerini öğrenmek, ardından yinelemeli ağlardan dönüştürücülere ve dil modellerine geçmek&#46;

**Ön koşul:** Herhangi bir şey yüklemeden önce [NLP bölümü README dosyasını](./lessons/5-NLP/README.md) okuyun&#46; Kütüphanelerle ilgili uyarıları ve GPU belleği ipuçlarını açıklar&#46; Derslerin gereksinim dosyalarının eski olduğunu ve değiştirilmeden yüklenmemesi gerektiğini belirtir&#46;

| Sıra | Ders | Yapılacaklar | Çerçeveler | Tahmini süre |
| -- | -- | -- | -- | -- |
| 13 | [Metin Temsili&#46; BoW ve TF&#45;IDF](./lessons/5-NLP/13-TextRep/README.md) | Tek not defteri&#58; [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) veya [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)&#46; Ödev&#58; [not defterleri](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 ila 2 saat |
| 14 | [Gömme Vektörleri&#46; Word2Vec ve GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Tek not defteri&#58; [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) veya [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)&#46; Ödev&#58; [not defterleri](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 ila 2 saat |
| 15 | [Dil Modellemesi](./lessons/5-NLP/15-LanguageModeling/README.md) | Tek bir CBoW not defteri&#58; [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) veya [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)&#46; Laboratuvar&#58; [bir skip&#45;gram modeli eğitme](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 16 | [Yinelemeli Sinir Ağları](./lessons/5-NLP/16-RNN/README.md) | Tek not defteri&#58; [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) veya [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)&#46; Ödev&#58; [not defterleri](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 ila 2 saat |
| 17 | [Üretici Yinelemeli Ağlar](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Tek not defteri&#58; [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) veya [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)&#46; Laboratuvar&#58; [sözcük düzeyinde metin üretimi](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 18 | [Dönüştürücüler ve BERT](./lessons/5-NLP/18-Transformers/README.md) | Tek not defteri&#58; [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) veya [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)&#46; Ödev&#58; [derse bakın](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 ila 2 saat |
| 19 | [Adlandırılmış Varlık Tanıma](./lessons/5-NLP/19-NER/README.md) | [NER not defteri](./lessons/5-NLP/19-NER/NER-TF.ipynb)&#46; Laboratuvar&#58; [tıbbi varlıklar](./lessons/5-NLP/19-NER/lab/README.md), kayıt olduktan sonra indireceğiniz bir veri kümesi gerekir&#46; | Yalnızca TensorFlow | 1 ila 2 saat, laboratuvar için &#43;1 ila 3 saat |
| 20 | [Önceden Eğitilmiş Büyük Dil Modelleri](./lessons/5-NLP/20-LangModels/README.md) | [GPT not defteri](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)&#46; Bir modeli yerel olarak çalıştırır&#46; Derste anlatılan barındırılan seçenek isteğe bağlıdır&#46; | Yalnızca PyTorch | 1 ila 2 saat |

Bu aşama için notlar&#58;

- 20&#46; derste çeşitli modellerden tarihsel örnekler olarak söz ediliyor&#46; Bunlar, alanın nasıl geliştiğini gösteriyor&#46; Güncel bir barındırılan model için derse ve derste bağlantısı verilen kullanımdan kaldırma takvimine bakın&#46;
- NLP bölümü README dosyası büyük modeller için GPU öneriyor ve GPU belleği sorunlarına yönelik ipuçları veriyor&#46;

**Kontrol noktası.** Şunları yapabildiğinizde devam etmeye hazırsınız&#58;

- Bir cümleyi bag&#45;of&#45;words veya TF&#45;IDF vektörüne dönüştürün ve TF&#45;IDF&#39;nin yaygın sözcüklerin ağırlığını neden azalttığını açıklayın&#46;
- Sözcük gömmesinin &#40;word embedding&#41; ne olduğunu açıklayın ve önceden eğitilmiş gömmeleri kullanın&#46;
- Yinelenen bir hücrenin ve LSTM&#39;nin önceki sözcükleri nasıl hatırladığını açıklayın&#46;
- Öz dikkati &#40;self&#45;attention&#41; genel hatlarıyla açıklayın ve BERT&#39;nin yinelenen bir ağdan nasıl farklı olduğunu söyleyin&#46;
- Perplexity&#39;nin neyi ölçtüğünü ve yerel model ile barındırılan model arasındaki farkı açıklayın&#46;

### Aşama 5&#58; Diğer teknikler (21–23&#46; dersler)

**Amaç:** Sinir ağı yaklaşımının dışında kalan evrim, ödülle öğrenme ve ajan grupları gibi yaklaşımları inceleyin&#46;

**Ön koşullar:** 21&#46; ve 23&#46; dersler önceki aşamalardan çok az bilgi gerektirir&#46; 22&#46; ders, sinir ağı derslerinin üzerine kuruludur&#46;

| Sıra | Ders | Yapılacaklar | Çerçeveler | Tahmini süre |
| -- | -- | -- | -- | -- |
| 21 | [Genetik Algoritmalar](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetik algoritmalar not defteri](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb)&#46; Ödev&#58; [Diofant denklemi](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Tek bir not defteri | 1–2 saat |
| 22 | [Derin Pekiştirmeli Öğrenme](./lessons/6-Other/22-DeepRL/README.md) | Tek bir CartPole not defteri&#58; [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) veya [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)&#46; Uygulama&#58; [Mountain Car&#39;ı eğitme](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 saat; uygulama için ek 1–3 saat |
| 23 | [Çoklu Ajan Sistemleri](./lessons/6-Other/23-MultiagentSystems/README.md) | Okuma ve NetLogo modelleri&#46; Ödev&#58; [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Yok | 1–2 saat |

22&#46; derste Gymnasium kullanılır&#46; Bir politika gradyanı veya aktör&#45;eleştirmen not defterini denedikten sonra bunu şununla karşılaştırın&#58; [PyTorch&#39;ta Derin Q Ağları](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), her eylemin değerini öğrenir&#46; 400 eğitim bölümü için ek süre ayırın&#46; Ortamı ekranda çizmek için ek kitaplıklar ve bir ekran gerekir&#46; Tek bir sabit tohumla yapılan çalışmanın sonuçları, farklı çalıştırmalarda güvenilirliği kanıtlamaz&#46;

**Kontrol noktası.** Şunları yapabildiğinizde devam etmeye hazırsınız&#58;

- Bir genetik algoritmanın adımlarını açıklayın&#58; popülasyon, seçilim, çaprazlama ve mutasyon&#46;
- Pekiştirmeli öğrenmede politika ve ödülün ne olduğunu kendi sözcüklerinizle açıklayın&#46;
- Bir Gymnasium ortamını çalıştırın ve ajanın ne gözlemlediğini ve ne yaptığını açıklayın&#46;
- Bir NetLogo modelinin neyi simüle ettiğini ve sınırlarının neler olduğunu açıklayın&#46;

### Aşama 6&#58; Etik (24&#46; ders)

**Amaç:** Sorumlu yapay zekâ ilkelerini ve bunların geliştirdikleriniz açısından neden önemli olduğunu öğrenin&#46;

**Ön koşullar:** Ders metni, bu noktada kursu neredeyse bitirmiş olacağınızı söylüyor; bu nedenle bu ders en son işlendiğinde en iyi sonucu verir&#46; İsterseniz daha önce de okuyabilirsiniz&#46;

| Sıra | Ders | Yapılacaklar | Çerçeveler | Tahmini süre |
| -- | -- | -- | -- | -- |
| 24 | [Yapay Zekâ Etiği ve Sorumlu Yapay Zekâ](./lessons/7-Ethics/README.md) | Kendi kendine çalışma için testler, okumalar ve bağlantısı verilen Microsoft Learn öğrenme yolu&#46; | Yok | 20–40 dakika |

**Kontrol noktası.** Şunları yapabildiğinizde kursu tamamlamaya hazırsınız&#58;

- Derste belirtilen sorumlu yapay zekânın altı ilkesini sayın ve her biri için bir örnek verin&#46;
- Yalnızca verileri dengelemenin adaleti neden garanti etmediğini açıklayın&#46;
- Responsible AI Toolbox&#39;taki iki aracı sayın&#46;

## Çalışma ipuçları

1. **Yeniden başlatın ve tüm hücreleri çalıştırın.** Bir not defterine güvenmeden önce çekirdeği yeniden başlatın ve tüm hücreleri en baştan çalıştırın&#46; Nasıl çalıştırılır sayfası bunu öneriyor; çünkü önceki çıktılar mevcut kodun çalışıp çalışmadığını göstermez&#46;
2. **Her seferinde tek bir şeyi değiştirin.** Birçok not defterinde kodu değiştirmenizi isteyen alıştırmalar bulunur&#46; Tek bir ayarı değiştirin, çalıştırın ve neyin değiştiğini not edin&#46;
3. **Bir öğrenme günlüğü tutun.** Her dersten sonra üç satır yazın&#58; ne öğrendiniz, ne kafanızı karıştırdı, bir sonraki adımda neyi denemek istiyorsunuz&#46;
4. **Testleri çözün.** İlk test nelere dikkat etmeniz gerektiğini gösterir&#46; İkincisi, öğrendiklerinizden nelerin aklınızda kaldığını gösterir&#46;
5. **Tek bir çerçeve seçin.** Derslerde tek bir çerçeveyi takip edebileceğiniz belirtiliyor&#46; Ortada çerçeve değiştirmek karşılaştırmaları zorlaştırır&#46;
6. **Eğitim yavaşsa daha küçük bir seçenek kullanın.** Sorun giderme kılavuzu örnek verileri kullanmayı, NLP README dosyası ise bellek tükendiğinde daha küçük bir mini yığın boyutu kullanmayı öneriyor&#46; Bekleyemiyorsanız not defterinde kaydedilmiş çıktıları okuyun&#46;
7. **Çalıştırmadan önce okuyun.** Kodu çalıştırmadan önce gözden geçirin; güvenmediğiniz kaynaklardan not defterleri veya model dosyaları yüklemeyin&#46;
8. **Ortamları birbirinden ayrı tutun.** Bir ders farklı bir kitaplık sürümü gerektiriyorsa yeni bir ortam oluşturun&#46; Kurs ortamınızdaki her şeyi yükseltmeyin&#46;

## Öğrenmeye devam edin

### Microsoft Learn

Kurs README dosyasında şu modüllere ve koleksiyonlara bağlantılar bulunuyor&#58;

- [Bu kurs için Microsoft Learn koleksiyonu](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [TensorFlow ile bilgisayarlı görüye giriş](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [TensorFlow ile doğal dil işlemeye giriş](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Sorumlu yapay zekâ ilkelerini ve uygulamalarını benimseyin](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Azure&#39;da yapay zekâ uygulamaları ve ajanları geliştirmeye başlayın](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Microsoft Foundry&#39;de üretken yapay zekâ uygulamaları geliştirin](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Diğer müfredatlar

Kurs README dosyasında aynı ekip tarafından hazırlanan ilgili kurslar listeleniyor&#46; Bunlar sonraki adımlar için iyi seçeneklerdir&#58;

| Şunu öğrenmek istiyorsanız&#46;&#46;&#46; | Şunu deneyin |
| -- | -- |
| Klasik makine öğrenmesi | [Yeni Başlayanlar için Makine Öğrenmesi](https://aka.ms/ml-beginners) |
| Verilerle çalışma | [Yeni Başlayanlar için Veri Bilimi](https://aka.ms/datascience-beginners) |
| Üretken yapay zekâ uygulamaları | [Yeni Başlayanlar için Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners) |
| Ajanlar | [Yeni Başlayanlar için Yapay Zekâ Ajanları](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Bağlam Protokolü | [Yeni Başlayanlar için MCP](https://github.com/microsoft/mcp-for-beginners) |

Listenin tamamı için [kurs README dosyasındaki](./README.md) “Diğer Müfredatlar” bölümüne bakın&#46;

### Topluluk

- Diğer öğrenenlerle tanışmak için [Microsoft Foundry Discord sunucusuna](https://discord.gg/nTYy5BXMWG) katılın&#46;
- Ürünle ilgili sorularınızı [Microsoft Foundry Geliştirici Forumu&#39;nda](https://aka.ms/foundry/forum).
- sorun; bir hata bulursanız [kurs tartışmalarına](https://github.com/microsoft/AI-For-Beginners/discussions) katılın veya [bir sorun kaydı](https://github.com/microsoft/AI-For-Beginners/issues) oluşturun&#46;

## Sık karşılaşılan sorunlar

Bu girdiler [sorun giderme kılavuzunda](./troubleshoot.md)yer alıyor&#46; İzlenecek adımlar için önce oraya bakın&#46;

| Şunu görüyorsanız&#46;&#46;&#46; | Şuraya bakın |
| -- | -- |
| `ModuleNotFoundError` veya içe aktarma hataları ya da yanlış Python sürümü | Python Ortamı Sorunları (2&#46; madde) |
| `jupyter: command not found` | Jupyter Yüklü Değil (3&#46; madde) |
| Sürüm çakışmaları veya uyumsuz paketlerle ilgili uyarılar | Bağımlılık Sürümü Çakışmaları (4&#46; madde) |
| Eksik bir yapılandırma veya `KeyError` bir ayara ilişkin | Ortam Değişkenleri Ayarlanmamış (5&#46; madde) |
| Açılmayan bir not defteri | Not Defteri Açılmıyor veya Çalışmıyor (6&#46; madde) |
| Çekirdek kapanıyor ya da yeniden başlıyor veya belleğiniz tükeniyor | Çekirdek Çöküyor veya Donuyor (7&#46; madde) |
| Yavaş çalışan not defterleri | Not Defterleri Yavaş Çalışıyor (8&#46; madde) |
| Klonlama başarısız oluyor | Depo Düzgün Klonlanmıyor (1&#46; madde) |

Hâlâ takıldıysanız önce [mevcut sorunları](https://github.com/microsoft/AI-For-Beginners/issues) arama yapın; ardından dersin adını ve tam hata mesajını ekleyerek yeni bir sorun kaydı oluşturun&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->