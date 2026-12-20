# Pagtukoy ng Ulo Gamit ang Hollywood Heads Dataset

Takdang-aralin sa laboratoryo mula sa [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Gawain

Mahalagang gawain ang pagbibilang ng mga tao sa video stream mula sa surveillance camera, na nagbibigay-daan para matantiya natin ang bilang ng mga bisita sa mga tindahan, ang mga oras na matao sa isang restawran, at iba pa. Para malutas ang gawaing ito, kailangan nating matukoy ang mga ulo ng tao mula sa iba’t ibang anggulo. Para sanayin ang isang modelo ng pagtukoy ng object na tumukoy ng mga ulo ng tao, maaari nating gamitin ang [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Ang Dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) naglalaman ng 369,846 na ulo ng tao na nilagyan ng anotasyon sa 224,740 na frame ng pelikula mula sa mga pelikula sa Hollywood. Ibinigay ito sa [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) format, kung saan mayroon ding XML description file para sa bawat larawan na ganito ang hitsura:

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

Sa dataset na ito, iisa lang ang klase ng object `head`, at para sa bawat ulo, makukuha mo ang mga coordinate ng bounding box. Maaari mong i-parse ang XML gamit ang mga library ng Python, o gamitin ang [libraryang ito](https://pypi.org/project/pascal-voc/) para direktang gamitin ang PASCAL VOC format.

## Pagsasanay sa Pagtukoy ng Object 

Maaari kang magsanay ng modelo ng pagtukoy ng object gamit ang isa sa mga sumusunod na paraan:

* Gamitin ang halimbawa mula sa [Keras tutorial](https://keras.io/examples/vision/retinanet/) para sanayin ang modelong RetinaNet.
* Gamitin ang [torchvision RetinaNet model](https://pytorch.org/vision/stable/models/retinanet.html).
* I-fine-tune ang isang detector na paunang sinanay mula sa torchvision, gaya ng inilalarawan sa [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ipinapakita ng notebook na [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) kung paano mag-load at magpatakbo ng detector na paunang sinanay.

Isa pang opsyon sa cloud ang Azure Custom Vision, ngunit ihihinto na ito ng Microsoft sa Setyembre 25, 2028. Tingnan ang [gabay sa paglipat](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) kung ginagamit mo na ito. Hindi nangangailangan ng subscription sa cloud ang mga lokal na paraang nabanggit sa itaas.

## Pangunahing Punto

Madalas kailangan sa industriya ang pagtukoy ng object. Makakatulong sa iyo ang pag-unawa kung paano ito gumagana upang masuri at makapagsanay ng mga modelo para sa sarili mong data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->