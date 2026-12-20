# Derin Pekiştirmeli Öğrenme

Pekiştirmeli öğrenme (RL) denetimli ve denetimsiz öğrenmenin yanı sıra temel makine öğrenimi paradigmalarından biri olarak kabul edilir. Denetimli öğrenmede bilinen sonuçlara sahip veri kümesine dayanırken, RL **deneyerek öğrenmeye**. dayanır. Örneğin, bir bilgisayar oyununu ilk kez gördüğümüzde kurallarını bilmesek bile oynamaya başlarız ve çok geçmeden yalnızca oynama ve davranışımızı uyarlama süreciyle becerilerimizi geliştirebiliriz.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/43)

RL gerçekleştirmek için şunlara ihtiyacımız vardır:

* Bir **ortam** veya **simülatör** oyunun kurallarını belirleyen. Simülatörde deneyler yapabilmeli ve sonuçları gözlemleyebilmeliyiz.
* Bir **ödül işlevi**, deneyimizin ne kadar başarılı olduğunu gösteren. Bir bilgisayar oyunu oynamayı öğrenme durumunda ödül, nihai puanımız olur.

Bir ajan, davranışını birçok bölüm boyunca ayarlamak için ödülleri kullanır; ancak tek tek bölümlerin performansının artması gerekmez. Bazı ortamlar her eylemden sonra geri bildirim verirken diğerleri seyrek ya da gecikmeli ödüller sağlar. Tek bir ödül, önceki bir eylemin nihai sonuca ne ölçüde katkıda bulunduğunu her zaman göstermez.

RL sırasında genellikle çok sayıda deney yaparız. Her deneyde, şimdiye kadar öğrendiğimiz en iyi stratejiyi izlemek (**sömürü**) ile olası yeni durumları keşfetmek (**keşif**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) OpenAI Gym'in bakımı sürdürülen devamı niteliğindedir. CartPole ve Mountain Car gibi ortamlar için ortak bir arayüz sağlar; bazı ortamlar ek paketler gerektirir. Kurulum için [temel kullanım kılavuzuna](https://gymnasium.farama.org/introduction/basic_usage/) bakın.

> Aşağıdaki CartPole not defterlerinde Gymnasium kullanılır. Bunlardan biri TensorFlow, ikisi PyTorch kullanır. İsteğe bağlı görselleştirme için `classic-control` ek paket (`pip install "gymnasium[classic-control]"`) ve bir ekran gerekir. Eğitim sonuçları çalıştırmadan çalıştırmaya değişir ve ajanın direği dengede tutabilmesi için daha fazla eğitim gerekebilir.

## CartPole Dengeleme

Muhtemelen hepiniz şu türden modern dengeleyici araçları görmüşsünüzdür: *Segway* veya *Gyroscooter*. Bu araçlar, ivmeölçer ya da jiroskoptan gelen sinyale yanıt olarak tekerleklerini ayarlayıp otomatik olarak dengede kalabilir. Bu bölümde benzer bir problemi, yani bir direği dengelemeyi çözeceğiz. Bu, bir sirk sanatçısının elinde bir direği dengelemesi durumuna benzer; ancak bu problemde direk yalnızca 1 boyutta dengelenir.

Dengeleme probleminin basitleştirilmiş bir sürümü **CartPole** problemi olarak bilinir. CartPole ortamında, sağa veya sola hareket edebilen yatay bir arabamız vardır ve amaç, araba hareket ederken üzerindeki dikey direği dengede tutmaktır.

<img alt="a cartpole" src="../../../../../translated_images/tr/cartpole.f52a67f27e058170.webp" width="200"/>

Bu ortamı oluşturup kullanmak için birkaç satır Python koduna ihtiyacımız var:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Her ortama tamamen aynı şekilde erişilebilir:
* `env.reset()` bir bölümü başlatır. İlk gözlemi ve ek bilgiler içeren bir `info` sözlük döndürür.
* `env.step(action)` bir eylem alır ve beş değer döndürür: sonraki gözlem, ödül, `terminated`, `truncated` ve `info`.
  * `terminated` şu durumda `True` görev bir son duruma ulaştığında. CartPole'da bu, direk çok fazla eğildiğinde veya araba merkezden çok uzaklaştığında gerçekleşir.
  * `truncated` şu durumda gerçekleşir `True` azami adım sayısı gibi bir dış sınır bölümü durdurduğunda.
  * Bunlardan herhangi biri bölümü sona erdirir; bu nedenle şu ana kadar döngüde kalırız: `terminated or truncated`.

Neden iki bayrak var? Bir zaman sınırına ulaşıldığında direk dengede kalmaya devam edebilirdi; bu nedenle bir öğrenme algoritması, hâlâ elde edilebilecek ödül için kendi tahminini kullanabilir. Gerçek ödülleri beklemek yerine gelecekteki ödülü kendi tahmininizden öğrenmeye **önyükleme**. denir. Direk düştükten sonra artık ödül kazanılamaz; dolayısıyla tahmin edilecek bir şey yoktur. Bu fikirle actor-critic not defterlerinde yeniden karşılaşacaksınız.

Bu örnek ekran olmadan çalışır ve rastgele bir politika kullanır; dolayısıyla bir ajanı eğitmez. Görsel bir pencere için ayrı bir ortamı şu seçenekle oluşturun: `render_mode="human"`; görüntüleme için uyumlu bir ekran ve classic-control bağımlılıkları gerekir.

> Eski eğitimlerin çoğu `gym` paketinin önceki sürümleri için yazılmıştır; bu sürümlerde `step()` dört değer döndürür. Şunu görüyorsanız `ValueError: too many values to unpack (expected 4)`, kod dört değer bekliyor demektir; yukarıda gösterildiği gibi Gymnasium beş değer döndürür.

Yukarıdaki örnekte her adımda rastgele bir eylem gerçekleştiriyoruz; bu nedenle deney çok kısa sürüyor:

![dengelemeyen cartpole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Bir RL algoritmasının amacı, verilen bir duruma yanıt olarak eylemi döndürecek bir model, yani **politika** &pi; eğitmektir. Politikayı olasılıksal da düşünebiliriz; örneğin herhangi bir durumda *s* ve eylem *a* için şu olasılığı döndürür: &pi;(*a*|*s*) alınması gereken *a* eyleminin, *s*.

## Politika Gradyanları Algoritması

Politikayı modellemenin en açık yolu, durumları girdi olarak alıp karşılık gelen eylemleri döndüren bir sinir ağı oluşturmaktır (ya da daha doğrusu, tüm eylemlerin olasılıklarını). Bir bakıma bu, normal bir sınıflandırma görevine benzer; temel fark, adımların her birinde hangi eylemleri gerçekleştirmemiz gerektiğini önceden bilmiyor olmamızdır.

Buradaki fikir, bu olasılıkları tahmin etmektir. Her adım için bir **iskontolu getiri**: hesaplarız: o adımdaki ödül ile ardışık kuvvetlerle ağırlıklandırılmış gelecekteki ödüllerin toplamı &gamma; (örneğin 0,99). Böylece gelecekteki ödüller, o adım açısından daha az ağırlık taşır. Politika güncellemesi, daha yüksek getirilerle ilişkili eylemlerin olasılığını artırır.

> Politika Gradyanı algoritması hakkında daha fazla bilgi edinmek ve uygulamada görmek için [örnek not defterine](CartPole-RL-TF.ipynb).

## bakın.

Actor-Critic Algoritması **Actor-Critic**. Politika Gradyanları yaklaşımının geliştirilmiş bir sürümüdür. Temel fikir, sinir ağının iki şeyi döndürecek şekilde eğitilmesidir:

* Hangi eylemin gerçekleştirileceğini belirleyen politika. Bu kısma **actor**
* Bu durumda elde etmeyi beklediğimiz toplam ödülün tahmini; bu kısma **critic**.

denir. Bir [GAN](../../4-ComputerVision/10-GANs/README.md)içindeki karşıt rollerin aksine, actor ve critic iş birliği yapar: critic beklenen getiriyi tahmin eder ve actor'ün eğitilmesine yardımcı olur. Ağın bazı katmanlarını paylaşabilirler.

Deney sırasında hem gerçek birikimli ödülleri hem de critic'in döndürdüğü sonuçları bildiğimiz için aralarındaki farkı en aza indirecek bir kayıp işlevi oluşturmak oldukça kolaydır. Böylece **critic kaybı**. elde edilir. Aynı yaklaşımı kullanarak **actor kaybını** politika gradyanı algoritmasındaki gibi hesaplayabiliriz.

Bu algoritmalardan birini çalıştırdıktan sonra CartPole'un şöyle davranmasını bekleyebiliriz:

![dengeleyen bir cartpole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Değer Tabanlı RL: Derin Q-Ağları (DQN)

Actor-Critic dâhil politika gradyanı yöntemleri, **politikayı** doğrudan öğrenir. RL algoritmalarının başka bir ailesi, her eylemin ne kadar **değerli** olduğunu öğrenir ve ardından bu değerlerden politikayı türetir.

Temel öğe **Q işlevi** (şeklindedir. Q, *kalite*). *Q*(*s*, *a*) eylemini gerçekleştirip ardından olabildiğince iyi oynamaya devam edersek elde etmeyi beklediğimiz toplam iskontolu getiridir; bu eylem *a* durumunda *s*, alınır. Eğer *Q*, değerini bilseydik politika çok basit olurdu: her durumda en yüksek değere sahip eylemi seçerdik:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Actor-Critic bölümünde *critic* bir **durumun** *V*(*s*)değerini tahmin ediyordu. Q işlevi benzerdir, ancak bir **durum-eylem çiftinin**, değerini tahmin eder; böylece ayrı bir actor olmadan eylemler arasında seçim yapabiliriz.

### Bellman denklemi

Q işlevinin güzel bir özyinelemeli özelliği vardır. Bir eylemi gerçekleştirmenin değeri *a* durumunda *s* ödülü, yani *r* hemen elde ettiğimiz ödülü ve sonraki durumdaki en iyi eylemin iskontolu değerini içerir *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Burada &gamma; politika gradyanlarında kullandığımız iskonto faktörünün aynısıdır. Klasik **Q-öğrenme** değerleri *Q* bir tabloda saklar (her durum için bir satır, her eylem için bir sütun) ve her girdiyi bu denklemin sağ tarafındaki değere doğru tekrar tekrar yaklaştırır. Öğrenme oranı &alpha; her güncellemenin büyüklüğünü belirler:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tablo yalnızca az sayıda durum olduğunda işe yarar. CartPole'da durum 4 sürekli sayıdan oluşur; dolayısıyla sonsuz sayıda durum vardır. Buradaki fikir, **Derin Q-Ağının (DQN)** tablonun yerine, bir durumu girdi olarak alıp her eylem için bir Q değeri döndüren bir sinir ağı kullanmasıdır (CartPole için iki sayı: "sola it" ve "sağa it"). Ağı, hedefi Bellman denkleminden gelen bir regresyon modeli gibi eğitiriz:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Not defteri **Huber kaybı** (`smooth_l1_loss` varsayılan eşik değeri 1 ile)kullanır: küçük hatalarda karesel, büyük hatalarda doğrusaldır; bu nedenle ara sıra ortaya çıkan büyük hatalar, karesel hataya kıyasla daha az etkili olur. Yalnızca `terminated` gelecekteki ödülü keser. Zaman sınırı nedeniyle kesilme, bölüm döngüsünü bitirir; ancak son gözlem üzerinden önyükleme yapılmasına izin verir.

### DQN'in çalışmasını sağlayan püf noktaları

Ağın kendi tahminleri üzerinde eğitilmesi kararsızlığa yol açar; çünkü öğrenirken hedef sürekli değişir ve ayrıca bir bölümün ardışık adımları birbiriyle yüksek ölçüde ilişkilidir (normal bir veri kümesindeki karıştırılmış örneklerin aksine). DeepMind'ın Atari oyunlarındaki [başarılarıyla](https://www.nature.com/articles/nature14236)ünlenen DQN algoritması bu sorunu çözmek için üç bileşen kullanır:

* **Deneyim tekrarı tamponu**. Her geçişi saklarız (*s*, *a*, *r*, *s'*, *sonlandırıldı*) büyük bir bellekte tutar ve buradan alınan küçük rastgele gruplarla eğitim yaparız. Bu, bir gruptaki örnekler arasındaki ilişkiyi azaltır ve her deneyimi birçok kez yeniden kullanmamızı sağlar.
* **Hedef ağ**. Hedefleri hesaplamak için kullanılan ve yavaşça güncellediğimiz ikinci bir ağ kopyası tutarız (ağırlıkları ara sıra kopyalar ya da her adımda az miktarda harmanlarız). Hedef bir süre sabit kalır; bu da regresyon problemini çok daha kararlı hâle getirir.
* **&epsilon;-açgözlü keşif**. Olasılıkla &epsilon; rastgele bir eylem gerçekleştiririz; aksi hâlde en yüksek Q değerine sahip eylemi seçeriz. Başlangıçta &epsilon; 1'e yakın (bir değerle başlarız; böylece ağırlıklı olarak **keşif**) yapılır ve bu değeri giderek azaltırız (daha fazla **sömürü**)yönünde ilerleriz. Bu, dersin başında ele aldığımız dengeyle tam olarak aynıdır.

### Değer tabanlı ve politika tabanlı yöntemler

| | **Değer tabanlı** (Q-öğrenme, DQN) | **Politika tabanlı** (Politika Gradyanları, Actor-Critic) |
|---|---|---|
| Ağın öğrendiği | Her eylemin Q değeri | Her eylemin olasılığı (Actor-Critic için ayrıca durum değeri) |
| Eylemi nasıl seçtiğimiz | En yüksek Q değeri (politika *örtüktür*) | Politika ağından örnekleme (politika *açıktır*) |
| Eylem uzayı | Yalnızca ayrık eylemler (eylemler üzerinde maksimum almamız gerekir) | Ayrık veya sürekli |
| Keşif | &epsilon;-açgözlü; elle eklenir | Politikanın kendi rastgeleliğinden kaynaklanır |
| Verilerin yeniden kullanımı | Yüksek: eski deneyimler yararlı olmaya devam eder (tekrar tamponu) | Düşük: genellikle her deneyim tek bir güncelleme için kullanılır |
| Tipik zayıflık | Kararsız olabilir ve hiperparametrelere duyarlıdır | Varyansı yüksek; çok sayıda bölüm gerekir |

**Hangisini seçmelisiniz?** DQN, CartPole arabasını sola veya sağa itmek gibi az sayıda ayrık eylem içeren durumlar için bir seçenektir. Robot ekleminin torku gibi sürekli eylemler için sürekli eylemlere yönelik bir politika gradyanı veya actor-critic yöntemi kullanmayı değerlendirin. Tabloda her yöntemin tüm varyantları değil, bu giriş niteliğindeki uygulamalar açıklanmaktadır.

## ✍️ Alıştırmalar: Politika Gradyanları, Actor-Critic ve DQN

Öğrenmeye şu not defterlerinde devam edin:

* [TensorFlow'da RL](CartPole-RL-TF.ipynb)
* [PyTorch'ta RL](CartPole-RL-PyTorch.ipynb)
* [Derin Q-Ağı (DQN) PyTorch'ta](CartPole-DQN-PyTorch.ipynb)

### DQN çalıştırma kaydı

**TAMAMEN ÇALIŞTIRILDI, 12 Aralık 2026:** 11 kod hücresinin tümü, ağ erişimi olmayan yeni bir Linux Docker kapsayıcısında Python 3.12.16, PyTorch 2.15.0+cu132 ile çalıştırıldı (Yalnızca CPU), Gymnasium 1.4.0, NumPy 1.26.4 ve Matplotlib 3.9.4 kullanıldı. Kapsayıcı iki CPU ile sınırlandırılmıştı; PyTorch tek CPU iş parçacığı kullandı. Eğitim için 0 tohumu kullanılarak 400 bölümün ve 46.301 ortam adımının tümü çalıştırıldı. Eğitim 83,2 saniye, not defterinin tamamı ise 89,688 saniye sürdü.

Seçilen kontrol noktasının en iyi 20 bölümlük eğitim ortalaması 282,4'tü. 10 ayrı değerlendirme bölümünde (10000-10009 tohumları), açgözlü politika ortalama 277,6 ödül, 60,3 standart sapma ve 188-420 aralığı elde etti. 50 bölümlük rastgele temel çizgi (10000-10049 tohumları) ortalama 20,2 ödül, 8,0 standart sapma ve 9-50 aralığı elde etti. Not defteri gerçek çıktıları ve eğitim grafiğini içeriyor. Bu çalıştırma rastgele eylemlerden daha iyi sonuç verdi, ancak **CartPole'u** 500 adımlık sınırında çözmeyi başaramadı.

**ÇALIŞTIRILMADI:** GPU yürütmesi, etkileşimli görüntüleme, diğer işletim sistemleri ve isteğe bağlı meydan okuma deneyleri. Bu sonuçlar tek bir eğitim tohumunu tanımlar; tohumlar arasında güvenilirliği veya başka bir bilgisayarda elde edilecek sonuçları garanti etmez.

## Diğer RL Görevleri

Pekiştirmeli öğrenme günümüzde hızla büyüyen bir araştırma alanıdır. Pekiştirmeli öğrenmenin ilginç örneklerinden bazıları şunlardır:

* Bir bilgisayara şunları oynamayı öğretmek: **Atari Oyunları**. Bir ajan, özellikleri çıkarmak için CNN kullanarak ekran görüntülerini gözlem olarak kullanabilir; ödülü ise ortam sağlar. Atari ortamları için ayrıca şu `ale-py` paket gerekir; bkz. [Arcade Learning Environment kurulum kılavuzu](https://ale.farama.org/getting-started/).
* Bilgisayara Satranç ve Go gibi masa oyunlarını oynamayı öğretmek. 2017'de, **AlphaZero** satranç, shogi ve Go oyunlarını kendi kendine oynayarak sıfırdan öğrendi ve her adımda gelişti.
* Endüstride RL, simülasyondan kontrol sistemleri oluşturmak için kullanılır. Microsoft'un Project Bonsai'si bu amaçla geliştirilmişti, ancak artık kullanılamıyor (ürün sayfası kaldırıldı).

## Sonuç

Ajanları ödüllerden eğitmenin üç yolunu tanıttık: politika gradyanları, aktör-eleştirmen öğrenmesi ve Derin Q-Ağları. Sonuçlar ortama, algoritmaya ve rastgele seçimlere bağlıdır; bu nedenle bir eğitim çalıştırması her zaman başarılı olmaz. Pekiştirmeli öğrenmede bu normaldir; daha fazla eğitim veya farklı ayarlarla yeniden denemek de çalışmanın bir parçasıdır.

Bir ajanı adil biçimde değerlendirmek için:

* Kullandığınız kitaplık sürümlerini, hiperparametreleri, ortamı ve rastgele tohumları kaydedin.
* Eğitilmiş politikayı, eğitimde kullanmadığınız tohumlarla ayrı bölümlerde test edin.
* Rastgele eylemler seçen bir ajanla karşılaştırın.
* Yalnızca en iyi puanınızı değil, birçok bölüm ve birkaç eğitim çalıştırması boyunca getirilerin ortalamasını ve dağılımını raporlayın.

Tohumlar bir çalıştırmayı tekrarlamayı kolaylaştırır, ancak sonuçlar başka donanım veya yazılımlarda yine de farklılık gösterebilir.

Bu, RL yolculuğunuzun yalnızca başlangıcı. Aşağıdaki Meydan Okuma ve Ödev pratik yapmanızı sağlar; daha derine inmek için ayrı bir kurs en iyi seçenektir.

## 🚀 Meydan Okuma

'Diğer RL Görevleri' bölümünde listelenen uygulamaları inceleyin ve bunlardan birini uygulamaya çalışın!

## [Ders sonrası sınavı](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Gözden Geçirme ve Bireysel Çalışma

Klasik pekiştirmeli öğrenme hakkında daha fazla bilgi için [Yeni Başlayanlar İçin Makine Öğrenimi Müfredatımıza göz atın](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Şunu izleyin: [bu harika video](https://www.youtube.com/watch?v=qv6UVOQ0F44) bir bilgisayarın Super Mario oynamayı nasıl öğrenebileceğini anlatıyor.

## Ödev: [Mountain Car'ı Eğitin](lab/README.md)

Bu ödevdeki amacınız, farklı bir Gymnasium ortamında bir ajan eğitmektir: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->