# Детекција глава помоћу скупа података Hollywood Heads

Лабораторијски задатак из [наставног програма AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Задатак

Бројање људи у видео-току са надзорне камере важан је задатак који ће нам омогућити да проценимо број посетилаца у продавници, време највеће гужве у ресторану итд. Да бисмо решили овај задатак, треба да можемо да детектујемо људске главе из различитих углова. За обучавање модела за детекцију објеката ради детектовања људских глава можемо да користимо [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Скуп података

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) садржи 369.846 људских глава означених у 224.740 филмских кадрова из холивудских филмова. Доступан је у [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) формату, у коме за сваку слику постоји и XML описна датотека која изгледа овако:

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

У овом скупу података постоји само једна класа објеката `head`, а за сваку главу добијате координате оквира који је ограничава. XML можете да обрадите помоћу Python библиотека или да користите [ову библиотеку](https://pypi.org/project/pascal-voc/) за непосредан рад са форматом PASCAL VOC.

## Обучавање модела за детекцију објеката 

Модел за детекцију објеката можете да обучите на један од следећих начина:

* Коришћењем [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) и његовог Python API-ја за програмско обучавање модела у облаку. Custom Vision неће моћи да користи више од неколико стотина слика за обучавање модела, па ћете можда морати да ограничите скуп података.
* Коришћењем примера из [Keras упутства](https://keras.io/examples/vision/retinanet/) за обучавање модела RetinaNet.
* Коришћењем [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) уграђеног модула у torchvision-у.
* Финим подешавањем унапред обученог детектора из torchvision-а, као што је описано у [упутству за фино подешавање детекције објеката у TorchVision-у](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ово је најбржи начин да добијете добар резултат на малом подскупу података; свеска [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показује како да учитате и покренете такав детектор.

## Закључак

Детекција објеката је задатак који се често захтева у индустрији. Иако постоје неке услуге које могу да се користе за обављање детекције објеката (као што је [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), важно је разумети како функционише детекција објеката и бити у стању да обучите сопствене моделе.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->