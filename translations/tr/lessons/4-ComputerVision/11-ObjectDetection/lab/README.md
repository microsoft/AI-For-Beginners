# Hollywood Heads Veri Kümesini Kullanarak Baş Tespiti

Laboratuvar ödevi: [Yapay Zekâya Yeni Başlayanlar Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Güvenlik kamerası görüntü akışındaki kişi sayısını saymak; bir mağazanın ziyaretçi sayısını, bir restorandaki yoğun saatleri vb. tahmin etmemizi sağlayan önemli bir görevdir. Bu görevi çözmek için farklı açılardan görülen insan başlarını tespit edebilmemiz gerekir. İnsan başlarını tespit edecek bir nesne tespit modeli eğitmek için şunu kullanabiliriz: [Hollywood Heads Veri Kümesi](https://www.di.ens.fr/willow/research/headdetection/).

## Veri Kümesi

[Hollywood Heads Veri Kümesi](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) Hollywood filmlerinden alınan 224.740 film karesinde etiketlenmiş 369.846 insan başı içerir. Veri kümesi şu biçimde sunulur: [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) biçiminde; her görüntü için buna benzer bir XML açıklama dosyası da bulunur:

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

Bu veri kümesinde yalnızca bir nesne sınıfı vardır `head`, her baş için sınırlayıcı kutunun koordinatlarını alırsınız. XML'i Python kütüphanelerini kullanarak ayrıştırabilir veya doğrudan PASCAL VOC biçimiyle çalışmak için şunu kullanabilirsiniz: [bu kütüphane](https://pypi.org/project/pascal-voc/) PASCAL VOC biçimiyle doğrudan çalışmak için.

## Nesne Tespiti Eğitimi 

Aşağıdaki yöntemlerden biriyle bir nesne tespit modeli eğitebilirsiniz:

* Şu hizmeti kullanarak [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ve modelin bulutta programatik olarak eğitilmesini sağlayan Python API'sini kullanabilirsiniz. Custom Vision, modeli eğitmek için birkaç yüz görüntüden fazlasını kullanamaz; bu nedenle veri kümesini sınırlamanız gerekebilir.
* Şuradaki örneği kullanarak: [Keras öğreticisi](https://keras.io/examples/vision/retinanet/) RetinaNet modelini eğitmek için.
* Şunu kullanarak: [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision'daki yerleşik modül.
* Önceden eğitilmiş bir torchvision algılayıcısında ince ayar yaparak; bu yöntem şu kaynakta açıklanmıştır: [TorchVision Nesne Tespiti İnce Ayar Öğreticisi](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Bu, veri kümesinin küçük bir alt kümesinde iyi sonuç almanın en hızlı yoludur; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) not defteri, böyle bir algılayıcının nasıl yüklenip çalıştırılacağını gösterir.

## Çıkarım

Nesne tespiti, endüstride sıkça ihtiyaç duyulan bir görevdir. Nesne tespiti yapmak için kullanılabilecek bazı hizmetler olsa da (örneğin [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), nesne tespitinin nasıl çalıştığını anlamak ve kendi modellerinizi eğitebilmek önemlidir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->