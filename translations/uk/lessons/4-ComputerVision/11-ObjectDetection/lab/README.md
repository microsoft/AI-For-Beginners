# Виявлення голів за допомогою набору даних Hollywood Heads

Практичне завдання з курсу [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Завдання

Підрахунок кількості людей на відеопотоці з камери спостереження — важливе завдання, яке дає змогу оцінити кількість відвідувачів у магазині, години пік у ресторані тощо. Щоб розв’язати це завдання, потрібно вміти виявляти людські голови під різними кутами. Для навчання моделі виявлення об’єктів, яка розпізнаватиме людські голови, можна використовувати [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Набір даних

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) містить 369 846 людських голів, позначених на 224 740 кадрах із голлівудських фільмів. Його надано у форматі [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ; для кожного зображення також є файл опису XML, який має такий вигляд:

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

У цьому наборі даних є лише один клас об’єктів `head`, і для кожної голови наведено координати обмежувальної рамки. XML можна обробити за допомогою бібліотек Python або скористатися [цією бібліотекою](https://pypi.org/project/pascal-voc/) для безпосередньої роботи з форматом PASCAL VOC.

## Навчання моделі виявлення об’єктів 

Модель виявлення об’єктів можна навчити одним із наведених нижче способів:

* Використати приклад із [посібника Keras](https://keras.io/examples/vision/retinanet/) для навчання моделі RetinaNet.
* Використати модель [RetinaNet із torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Тонко налаштувати попередньо навчену модель-детектор із torchvision, як описано в [посібнику з тонкого налаштування виявлення об’єктів у TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). У [ноутбуці ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) показано, як завантажити та запустити попередньо навчену модель-детектор.

Azure Custom Vision була ще одним хмарним варіантом, але Microsoft припинить її підтримку 25 вересня 2028 року. Якщо ви вже користуєтеся нею, дивіться [інструкції з міграції](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) . Наведені вище локальні способи не потребують хмарної підписки.

## Підсумок

Виявлення об’єктів часто потрібне в промисловості. Розуміння принципів його роботи допоможе вам оцінювати й навчати моделі на власних даних.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->