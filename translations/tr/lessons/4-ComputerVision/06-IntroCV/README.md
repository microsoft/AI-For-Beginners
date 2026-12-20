# Bilgisayarlı Görüye Giriş

[Bilgisayarlı Görü](https://wikipedia.org/wiki/Computer_vision) bilgisayarların dijital görüntüler hakkında üst düzey bir anlayış edinmesini sağlamayı amaçlayan bir disiplindir. Bu oldukça geniş bir tanımdır, çünkü *anlama* bir görüntüdeki nesneyi bulmak da dâhil olmak üzere pek çok farklı anlama gelebilir (**nesne algılama**)görüntüde neler olduğunu anlamak (**olay algılama**)görüntüyü metinle açıklamak veya bir sahneyi 3B olarak yeniden oluşturmak gibi. İnsan görüntüleriyle ilgili özel görevler de vardır: yaş ve duygu tahmini, yüz algılama ve tanıma, ayrıca 3B poz tahmini bunlardan yalnızca birkaçıdır.

## [Ders öncesi sınavı](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Bilgisayarlı görünün en basit görevlerinden biri **görüntü sınıflandırmadır**.

Bilgisayarlı görü genellikle yapay zekânın bir dalı olarak kabul edilir. Günümüzde bilgisayarlı görü görevlerinin çoğu sinir ağları kullanılarak çözülür. Bu bölüm boyunca bilgisayarlı görü için kullanılan özel sinir ağı türü olan [evrişimli sinir ağları](../07-ConvNets/README.md)hakkında daha fazla bilgi edineceğiz.

Ancak görüntüyü bir sinir ağına vermeden önce, çoğu durumda görüntüyü iyileştirmek için bazı algoritmik tekniklerden yararlanmak mantıklıdır.

Görüntü işleme için kullanılabilen çeşitli Python kütüphaneleri vardır:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** okumak ve/farklı görüntü biçimlerini yazmak için kullanılabilir. Ayrıca video karelerini görüntülere dönüştürmek için kullanışlı bir araç olan ffmpeg'i de destekler.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (PIL olarak da bilinir) biraz daha güçlüdür ve biçim dönüştürme, palet ayarlamaları ve daha fazlası gibi bazı görüntü işleme özelliklerini de destekler.
* **[OpenCV](https://opencv.org/)** C++ ile yazılmış güçlü bir görüntü işleme kütüphanesidir ve *fiilî* görüntü işleme standardı hâline gelmiştir. Kullanışlı bir Python arayüzü vardır.
* **[dlib](http://dlib.net/)** Bilgisayarlı görü algoritmalarından bazıları da dâhil olmak üzere pek çok makine öğrenmesi algoritmasını uygulayan bir C++ kütüphanesidir. Ayrıca bir Python arayüzü vardır ve yüz ile yüz işaret noktalarının algılanması gibi zorlu görevlerde kullanılabilir.

## OpenCV

[OpenCV](https://opencv.org/) görüntü işleme için *fiilî* standart olarak kabul edilir. C++ ile uygulanmış pek çok kullanışlı algoritma içerir. OpenCV'yi Python'dan da çağırabilirsiniz.

OpenCV'yi öğrenmek için iyi bir kaynak [bu Learn OpenCV kursudur](https://learnopencv.com/getting-started-with-opencv/). Müfredatımızdaki amacımız OpenCV'yi öğretmek değil, hangi durumlarda ve nasıl kullanılabileceğine dair bazı örnekler göstermektir.

### Görüntüleri Yükleme

Python'da görüntüler NumPy dizileriyle kolayca temsil edilebilir. Örneğin, 320x200 piksel boyutundaki gri tonlamalı görüntüler 200x320 boyutunda bir dizide saklanır; aynı boyuttaki renkli görüntüler ise 200x320x3 şeklinde olur (3 renk kanalı için). Bir görüntüyü yüklemek için aşağıdaki kodu kullanabilirsiniz:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Geleneksel olarak OpenCV, renkli görüntüler için BGR (Mavi-Yeşil-Kırmızı) kodlamasını kullanırken, diğer Python araçları daha alışılmış olan RGB (Kırmızı-Yeşil-Mavi)kodlamasını kullanır. Görüntünün doğru görünmesi için NumPy dizisindeki boyutları değiştirerek ya da bir OpenCV işlevini çağırarak onu RGB renk uzayına dönüştürmeniz gerekir:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Aynı `cvtColor` işlev, bir görüntüyü gri tonlamaya veya HSV (Ton-Doygunluk-Değer) renk uzayına dönüştürmek gibi başka renk uzayı dönüşümlerini gerçekleştirmek için de kullanılabilir.

OpenCV'yi videoyu kare kare yüklemek için de kullanabilirsiniz; bunun bir örneği [OpenCV Not Defteri](OpenCV.ipynb).

### Görüntü İşleme

Bir görüntüyü sinir ağına vermeden önce birkaç ön işleme adımı uygulamak isteyebilirsiniz. OpenCV aşağıdakiler de dâhil olmak üzere pek çok işlem yapabilir:

* **Yeniden boyutlandırma** görüntüyü şu yöntemle `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Bulanıklaştırma** görüntüyü şu yöntemle `im = cv2.medianBlur(im,3)` veya `im = cv2.GaussianBlur(im, (3,3), 0)`
* Görüntünün **parlaklığı ve karşıtlığı** NumPy dizisi üzerinde işlemler yapılarak değiştirilebilir; açıklandığı gibi [bu Stackoverflow notunda](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Şu yöntemi kullanma: [eşikleme](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) çağrılarak `cv2.threshold`/`cv2.adaptiveThreshold` işlevleri; bu, çoğu zaman parlaklığı veya karşıtlığı ayarlamaya tercih edilir.
* Farklı [dönüşümlerin](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) görüntüye uygulanması:
    - **[Afin dönüşümler](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** görüntüdeki üç noktanın kaynak ve hedef konumlarını biliyorsanız, döndürme, yeniden boyutlandırma ve eğme işlemlerini birleştirmeniz gerektiğinde kullanışlı olabilir. Afin dönüşümler paralel çizgilerin paralelliğini korur.
    - **[Perspektif dönüşümleri](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** görüntüdeki 4 noktanın kaynak ve hedef konumlarını bildiğinizde kullanışlı olabilir. Örneğin, dikdörtgen biçimindeki bir belgenin fotoğrafını akıllı telefon kamerasıyla belli bir açıdan çektiğinizi ve belgenin kendisinin dikdörtgen bir görüntüsünü oluşturmak istediğinizi düşünün.
* Görüntü içindeki hareketi anlamak için **[optik akış](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Bilgisayarlı Görü Kullanım Örnekleri

bizim [OpenCV Not Defterimizde](OpenCV.ipynb)bilgisayarlı görünün belirli görevleri gerçekleştirmek için kullanılabileceği bazı örnekler sunuyoruz:

* **Braille kitabı fotoğrafının ön işlenmesi**. Tek tek Braille sembollerini bir sinir ağıyla daha sonra sınıflandırmak üzere ayırmak için eşikleme, özellik algılama, perspektif dönüşümü ve NumPy işlemlerini nasıl kullanabileceğimize odaklanıyoruz.

![Braille Görüntüsü](../../../../../translated_images/tr/braille.341962ff76b1bd70.webp) | ![Ön İşlemden Geçirilmiş Braille Görüntüsü](../../../../../translated_images/tr/braille-result.46530fea020b03c7.webp) | ![Braille Sembolleri](../../../../../translated_images/tr/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Görsel kaynağı: [OpenCV.ipynb](OpenCV.ipynb)

* **Kare farkını kullanarak videodaki hareketi algılama**. Kamera sabitse, kameradan gelen görüntü karelerinin birbirine oldukça benzer olması gerekir. Kareler diziler olarak temsil edildiğinden, ardışık iki kareye karşılık gelen dizileri çıkarmak piksel farkını verir. Bu fark, sabit karelerde düşük olmalı ve görüntüde belirgin bir hareket olduğunda artmalıdır.

![Video karelerinin ve kare farklarının görüntüsü](../../../../../translated_images/tr/frame-difference.706f805491a0883c.webp)

> Görsel kaynağı: [OpenCV.ipynb](OpenCV.ipynb)

* **Optik akışı kullanarak hareketi algılama**. [Optik akış](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) videodaki karelerdeki tek tek piksellerin nasıl hareket ettiğini anlamamızı sağlar. İki tür optik akış vardır:

   - **Yoğun Optik Akış** her piksel için hangi yöne hareket ettiğini gösteren vektör alanını hesaplar
   - **Seyrek Optik Akış** görüntüdeki bazı ayırt edici özellikleri temel alır (ör. kenarlar)ve bu özelliklerin kareden kareye izlediği yolu oluşturur.

![Optik Akış Görüntüsü](../../../../../translated_images/tr/optical.1f4a94464579a83a.webp)

> Görsel kaynağı: [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Örnek Not Defterleri: OpenCV [OpenCV'yi uygulamalı olarak deneyin](OpenCV.ipynb)

OpenCV'yi keşfederek bazı deneyler [OpenCV Not Defteri](OpenCV.ipynb)

## Sonuç

Hareket algılama veya parmak ucu algılama gibi görece karmaşık görevler bazen yalnızca bilgisayarlı görüyle çözülebilir. Bu nedenle bilgisayarlı görünün temel tekniklerini ve OpenCV gibi kütüphanelerin neler yapabileceğini bilmek çok faydalıdır.

## 🚀 Meydan Okuma

İzleyerek [bu videoyu](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) AI Show'dan Cortic Tigers projesini ve bilgisayarlı görü görevlerini bir robot aracılığıyla herkesin erişimine açmak için blok tabanlı bir çözümü nasıl geliştirdiklerini öğrenin. Alana yeni başlayanların katılımını kolaylaştıran bu tür başka projeler hakkında araştırma yapın.

## [Ders sonrası sınavı](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Gözden Geçirme ve Bireysel Çalışma

Optik akış hakkında daha fazla bilgi edinin [bu harika öğreticide](https://learnopencv.com/optical-flow-in-opencv/).

## [Ödev](lab/README.md)

Bu laboratuvarda basit hareketler içeren bir video çekeceksiniz; amacınız optik akışı kullanarak/yukarı/sola/sağa hareketleri çıkarmaktır.

<img src="../../../../../translated_images/tr/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->