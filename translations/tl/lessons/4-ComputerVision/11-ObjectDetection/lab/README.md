# Pagtukoy sa Ulo Gamit ang Hollywood Heads Dataset

Takdang-aralin sa laboratoryo mula sa [Kurikulum ng AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Gawain

Mahalagang gawain ang pagbibilang ng mga tao sa video stream mula sa surveillance camera, dahil nagbibigay-daan ito sa atin na tantiyahin ang dami ng mga bisita sa mga tindahan, mga oras na matao sa isang restawran, at iba pa. Para malutas ang gawaing ito, kailangan nating matukoy ang mga ulo ng tao mula sa iba’t ibang anggulo. Para sanayin ang isang modelo ng object detection na tumukoy ng mga ulo ng tao, maaari nating gamitin ang [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Ang Dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ay naglalaman ng 369,846 na ulo ng tao na nilagyan ng anotasyon sa 224,740 na frame ng pelikula mula sa mga pelikulang Hollywood. Ibinigay ito sa [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) na format, kung saan may kasama ring XML na file ng paglalarawan para sa bawat larawan, na ganito ang hitsura:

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

Sa dataset na ito, iisa lamang ang klase ng mga object `head`, at para sa bawat ulo, makukuha mo ang mga coordinate ng bounding box. Maaari mong i-parse ang XML gamit ang mga library ng Python, o gamitin ang [library na ito](https://pypi.org/project/pascal-voc/) para direktang pangasiwaan ang format na PASCAL VOC.

## Pagsasanay sa Object Detection 

Maaari kang magsanay ng modelo ng object detection sa isa sa mga sumusunod na paraan:

* Gamit ang [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) at ang Python API nito para sanayin ang modelo sa cloud gamit ang programmatic na paraan. Hindi makakagamit ang Custom Vision ng mahigit ilang daang larawan para sanayin ang modelo, kaya maaaring kailanganin mong limitahan ang dataset.
* Gamit ang halimbawa mula sa [tutorial ng Keras](https://keras.io/examples/vision/retinanet/) para sanayin ang modelo ng RetinaNet.
* Gamit ang [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) built-in na module sa torchvision.
* Fine-tune ang isang pretrained na detector mula sa torchvision, gaya ng inilalarawan sa [tutorial sa Fine-tuning ng Object Detection ng TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ito ang pinakamabilis na paraan para makakuha ng magandang resulta gamit ang maliit na subset ng dataset; ipinapakita ng [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notebook kung paano mag-load at magpatakbo ng ganitong detector.

## Pangunahing Punto

Isang gawaing madalas kailanganin sa industriya ang object detection. Bagama’t may ilang serbisyo na magagamit para magsagawa ng object detection (gaya ng [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), mahalagang maunawaan kung paano gumagana ang object detection at kung paano sanayin ang sarili mong mga modelo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->