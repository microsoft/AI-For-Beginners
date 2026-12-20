# Hollywood Heads Veri Kümesini Kullanarak Baş Tespiti

Şu kaynaktan alınan Laboratuvar Ödevi: [Yeni Başlayanlar için Yapay Zekâ Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Video gözetim kamerası akışında insan sayısını belirlemek; bir mağazadaki ziyaretçi sayısını, bir restorandaki yoğun saatleri vb. tahmin etmemizi sağlayan önemli bir görevdir. Bu görevi çözmek için farklı açılardan insan başlarını tespit edebilmemiz gerekir. İnsan başlarını tespit edecek bir nesne tespit modelini eğitmek için [Hollywood Heads Veri Kümesi](https://www.di.ens.fr/willow/research/headdetection/).

## Veri Kümesi

[Hollywood Heads Veri Kümesi](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) Hollywood filmlerinden alınmış 224.740 film karesinde etiketlenmiş 369.846 insan başı içerir. Veri kümesi, [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) biçiminde sunulur; her görüntü için şöyle görünen bir XML açıklama dosyası da bulunur:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

Bu veri kümesinde yalnızca tek bir nesne sınıfı vardır: `head`, her baş için de sınırlayıcı kutunun koordinatları verilir. XML'i Python kitaplıklarını kullanarak ayrıştırabilir veya PASCAL VOC biçimiyle doğrudan çalışmak için [bu kitaplığı](https://pypi.org/project/pascal-voc/) kullanabilirsiniz.

## Nesne Tespiti Eğitimi 

Aşağıdaki yöntemlerden birini kullanarak bir nesne tespit modelini eğitebilirsiniz:

* Şu örneği kullanarak [Keras öğreticisi](https://keras.io/examples/vision/retinanet/) ile RetinaNet modelini eğitin.
* Şunu kullanarak [torchvision RetinaNet modeli](https://pytorch.org/vision/stable/models/retinanet.html).
* Önceden eğitilmiş bir torchvision algılayıcısına, şu belgede açıklandığı gibi ince ayar uygulayın: [TorchVision Nesne Tespiti için İnce Ayar Öğreticisi](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) not defteri, önceden eğitilmiş bir algılayıcının nasıl yükleneceğini ve çalıştırılacağını gösterir.

Azure Custom Vision da bir bulut seçeneğiydi ancak Microsoft bu hizmeti 25 Eylül 2028'de kullanımdan kaldıracak. Zaten kullanıyorsanız [geçiş kılavuzuna](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) bakın. Yukarıdaki yerel yöntemler bulut aboneliği gerektirmez.

## Özet

Nesne tespiti, endüstride sıkça ihtiyaç duyulan bir işlemdir. Nasıl çalıştığını anlamak, kendi verileriniz için modelleri değerlendirmenize ve eğitmenize yardımcı olur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->