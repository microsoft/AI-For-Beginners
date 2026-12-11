# Виявлення голів за допомогою набору даних Hollywood Heads

Лабораторне завдання з [навчальної програми AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Завдання

Підрахунок кількості людей у відеопотоці з камери відеоспостереження — важливе завдання, яке дасть змогу оцінити кількість відвідувачів у магазинах, години найбільшого завантаження ресторану тощо. Щоб розв’язати це завдання, потрібно вміти виявляти людські голови під різними кутами. Для навчання моделі виявлення об’єктів розпізнавати людські голови можна використовувати [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Набір даних

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) містить 369,846 позначених людських голів у 224,740 кадрах із голлівудських фільмів. Він надається у форматі [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , де для кожного зображення також є XML-файл опису, який має такий вигляд:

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

У цьому наборі даних є лише один клас об’єктів `head`, а для кожної голови задано координати обмежувальної рамки. XML можна обробляти за допомогою бібліотек Python або скористатися [цією бібліотекою](https://pypi.org/project/pascal-voc/) , щоб працювати безпосередньо з форматом PASCAL VOC.

## Навчання моделі виявлення об’єктів 

Навчити модель виявлення об’єктів можна одним із таких способів:

* Використати [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) та його API для Python, щоб програмно навчати модель у хмарі. Custom Vision не зможе використовувати для навчання моделі більше ніж кілька сотень зображень, тож, можливо, набір даних доведеться обмежити.
* Використати приклад із [навчального посібника Keras](https://keras.io/examples/vision/retinanet/) для навчання моделі RetinaNet.
* Використати [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) — вбудований модуль бібліотеки torchvision.
* Тонке налаштування попередньо навченої моделі детектора з torchvision, як описано в [навчальному посібнику з тонкого налаштування виявлення об’єктів TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Це найшвидший спосіб отримати хороший результат на невеликій підмножині набору даних; [блокнот ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) демонструє, як завантажити й запустити такий детектор.

## Висновок

Виявлення об’єктів — це завдання, яке часто виникає у промисловості. Хоча існують деякі сервіси для виявлення об’єктів (наприклад [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), важливо розуміти, як працює виявлення об’єктів, і вміти навчати власні моделі.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->