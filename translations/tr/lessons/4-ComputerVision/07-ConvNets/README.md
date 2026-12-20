# Evrişimli Sinir Ağları

Daha önce sinir ağlarının görüntülerle çalışmada oldukça başarılı olduğunu ve tek katmanlı bir algılayıcının bile MNIST veri kümesindeki el yazısı rakamları makul bir doğrulukla tanıyabildiğini görmüştük. Ancak MNIST veri kümesi oldukça özeldir ve tüm rakamlar görüntünün ortasında yer alır; bu da görevi kolaylaştırır.

## [Ders öncesi sınavı](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Gerçek hayatta, görüntüdeki tam konumlarından bağımsız olarak bir resimdeki nesneleri tanıyabilmek isteriz. Bilgisayarlı görü, genel sınıflandırmadan farklıdır; çünkü resimde belirli bir nesneyi bulmaya çalışırken, belirli bazı **örüntüleri** ve bunların birleşimlerini aramak için görüntüyü tararız. Örneğin, bir kedi ararken önce bıyıklarını oluşturabilecek yatay çizgileri arayabiliriz; ardından bıyıkların belirli bir birleşimi, bunun aslında bir kedi resmi olduğunu gösterebilir. Belirli örüntülerin göreli konumu ve varlığı önemlidir; görüntüdeki tam konumları değil.

Örüntüleri çıkarmak için **evrişim filtreleri**. Bildiğiniz gibi, bir görüntü 2B matris veya renk derinliğine sahip 3B tensör olarak temsil edilir. Bir filtre uygulamak, nispeten küçük bir **filtre çekirdeği** matrisi alıp özgün görüntüdeki her piksel için komşu noktalarla ağırlıklı ortalamayı hesaplamak anlamına gelir. Bunu, görüntünün tamamı üzerinde kayan ve filtre çekirdeği matrisindeki ağırlıklara göre tüm piksellerin ortalamasını alan küçük bir pencere gibi düşünebiliriz.

![Dikey Kenar Filtresi](../../../../../translated_images/tr/filter-vert.b7148390ca0bc356.webp) | ![Yatay Kenar Filtresi](../../../../../translated_images/tr/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Görsel: Dmitry Soshnikov

Örneğin, MNIST rakamlarına 3x3 dikey ve yatay kenar filtreleri uygularsak, özgün görüntümüzde dikey ve yatay kenarların bulunduğu yerleri vurgulayabiliriz (ör. yüksek değerler) Bu nedenle bu iki filtre, kenarları "aramak" için kullanılabilir. Benzer şekilde, diğer düşük seviyeli örüntüleri aramak için farklı filtreler tasarlayabiliriz:

<img src="../../../../../translated_images/tr/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Görsel: [Leung-Malik Filtre Bankası](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Ancak bazı örüntüleri elle çıkarmak için filtreler tasarlayabilsek de, örüntüleri otomatik olarak öğrenecek şekilde ağı da tasarlayabiliriz. CNN'nin ardındaki temel fikirlerden biri budur.

## CNN'nin ardındaki temel fikirler

CNN'lerin çalışma biçimi aşağıdaki önemli fikirlere dayanır:

* Evrişim filtreleri örüntüleri çıkarabilir
* Filtrelerin otomatik olarak eğitileceği şekilde ağı tasarlayabiliriz
* Aynı yaklaşımı, yalnızca özgün görüntüde değil, üst düzey özelliklerdeki örüntüleri bulmak için de kullanabiliriz. Böylece CNN özellik çıkarımı, düşük seviyeli piksel birleşimlerinden başlayıp görüntü parçalarının daha üst düzey birleşimlerine kadar uzanan bir özellik hiyerarşisi üzerinde çalışır.

![Hiyerarşik Özellik Çıkarımı](../../../../../translated_images/tr/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Görsel: [Hislop-Lynch'in bir makalesinden](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), şu araştırmaya dayanmaktadır: [kendi araştırmaları](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Alıştırmalar: Evrişimli Sinir Ağları

İlgili not defterlerinde çalışarak evrişimli sinir ağlarının nasıl işlediğini ve eğitilebilir filtreleri nasıl elde edebileceğimizi incelemeye devam edelim:

* [Evrişimli Sinir Ağları - PyTorch](ConvNetsPyTorch.ipynb)
* [Evrişimli Sinir Ağları - TensorFlow](ConvNetsTF.ipynb)

## Piramit Mimarisi

Görüntü işleme için kullanılan CNN'lerin çoğu, piramit mimarisi olarak adlandırılan yapıyı izler. Özgün görüntülere uygulanan ilk evrişim katmanında genellikle nispeten az sayıda filtre bulunur (8-16), bunlar yatay gibi farklı piksel birleşimlerine karşılık gelir/ve çizgilerin dikey yönlerine. Bir sonraki seviyede ağın uzamsal boyutunu azaltır, basit özelliklerin daha fazla olası birleşimine karşılık gelen filtre sayısını artırırız. Her katmanda son sınıflandırıcıya doğru ilerlerken görüntünün uzamsal boyutları küçülür ve filtre sayısı artar.

Örnek olarak, 2014'te ImageNet'in ilk 5 sınıflandırmasında %92,7 doğruluk elde eden VGG-16 ağının mimarisine bakalım:

![ImageNet Katmanları](../../../../../translated_images/tr/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet Piramidi](../../../../../translated_images/tr/vgg-16-arch.64ff2137f50dd49f.webp)

> Görsel: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## En İyi Bilinen CNN Mimarileri

[En iyi bilinen CNN mimarileri hakkındaki çalışmanıza devam edin](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->