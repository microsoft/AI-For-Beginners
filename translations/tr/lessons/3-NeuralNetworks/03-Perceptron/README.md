# Sinir Ağlarına Giriş: Perceptron

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Modern bir sinir ağına benzer bir şeyi uygulamaya yönelik ilk girişimlerden biri, 1957'de Cornell Havacılık Laboratuvarı'ndan Frank Rosenblatt tarafından gerçekleştirildi. "Mark-1" adı verilen bu donanım uygulaması; üçgen, kare ve daire gibi temel geometrik şekilleri tanımak üzere tasarlanmıştı.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/tr/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/tr/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Görseller [Vikipedi'den](https://en.wikipedia.org/wiki/Perceptron)

Bir giriş görüntüsü 20x20'lik bir fotosel dizisiyle temsil ediliyordu; dolayısıyla sinir ağının 400 girişi ve bir ikili çıkışı vardı. Basit bir ağda, aynı zamanda bir **eşik mantık birimi**. olarak da adlandırılan tek bir nöron bulunuyordu. Sinir ağı ağırlıkları, eğitim aşamasında elle ayarlama gerektiren potansiyometreler gibi çalışıyordu.

> ✅ Potansiyometre, kullanıcının bir devrenin direncini ayarlamasına olanak tanıyan bir aygıttır.

> The New York Times o dönemde perceptron hakkında şunları yazmıştı: *... yapabileceği umulan elektronik bir bilgisayarın embriyosu [the Navy] yürümek, konuşmak, görmek, yazmak, kendini kopyalamak ve varlığının bilincinde olmak.*

## Perceptron Modeli

Modelimizde N özellik bulunduğunu varsayalım; bu durumda giriş vektörü, boyutu N olan bir vektör olacaktır. Perceptron bir **ikili sınıflandırma** modelidir; yani iki giriş verisi sınıfını birbirinden ayırt edebilir. Her x giriş vektörü için perceptron çıktısının, sınıfa bağlı olarak +1 ya da -1 olacağını varsayacağız. Çıktı şu formülle hesaplanır:

y(x) = f(w<sup>T</sup>x)

burada f, basamak etkinleştirme fonksiyonudur

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/tr/activation-func.b4924007c7ce7764.webp"/>

## Perceptronun Eğitilmesi

Bir perceptronu eğitmek için, değerlerin çoğunu doğru sınıflandıran, başka bir deyişle en küçük **hatayı**. veren bir w ağırlık vektörü bulmamız gerekir. Bu E hatası, **perceptron ölçütü** kullanılarak aşağıdaki şekilde tanımlanır:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

burada:

* toplam, yanlış sınıflandırmayla sonuçlanan i eğitim veri noktaları üzerinden alınır
* x<sub>i</sub> giriş verisidir ve t<sub>i</sub> negatif ve pozitif örnekler için sırasıyla -1 veya +1 değerini alır.

Bu ölçüt, w ağırlıklarının bir fonksiyonu olarak ele alınır ve onu en aza indirmemiz gerekir. Sıklıkla **gradyan inişi** adı verilen bir yöntem kullanılır. Bu yöntemde, başlangıç ağırlıkları olarak bir w<sup>(0)</sup>değeriyle başlarız ve ardından her adımda ağırlıkları şu formüle göre güncelleriz:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Burada &eta; sözde **öğrenme oranıdır**, ve &nabla;E(w) ifadesi, E'nin **gradyanını** belirtir. Gradyanı hesapladıktan sonra elde ettiğimiz ifade şöyledir:

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmanın Python'daki görünümü şöyledir:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Sonuç

Bu derste, ikili sınıflandırma modeli olan perceptronu ve onu bir ağırlık vektörü kullanarak nasıl eğiteceğinizi öğrendiniz.

## 🚀 Meydan okuma

Kendi perceptronunuzu oluşturmayı denemek isterseniz, şu [İki Sınıflı Ortalama Perceptron bileşeni başvurusunu](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) şuradaki [Azure ML tasarım aracında](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Gözden Geçirme ve Bireysel Çalışma

Perceptronu hem basit bir problemi hem de gerçek yaşam problemlerini çözmek için nasıl kullanabileceğimizi görmek ve öğrenmeye devam etmek için şu adrese gidin: [Perceptron](Perceptron.ipynb) not defteri.

Ayrıca şu ilginç [perceptronlar hakkındaki makaleye](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) de göz atabilirsiniz.

## [Ödev](lab/README.md)

Bu derste, ikili sınıflandırma görevi için bir perceptron uyguladık ve onu iki el yazısı rakamı birbirinden ayırmak için kullandık. Bu laboratuvarda sizden rakam sınıflandırma problemini bütünüyle çözmeniz, yani verilen bir görüntünün hangi rakama karşılık gelme olasılığının en yüksek olduğunu belirlemeniz isteniyor.

* [Yönergeler](lab/README.md)
* [Not defteri](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->