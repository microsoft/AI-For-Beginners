# Wykrywanie głów na zbiorze danych Hollywood Heads

Ćwiczenie laboratoryjne z programu [AI dla początkujących](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Zliczanie osób na nagraniach ze strumienia z kamery monitoringu to ważne zadanie, które pozwala oszacować liczbę odwiedzających sklep, godziny największego ruchu w restauracji itp. Aby je rozwiązać, musimy umieć wykrywać ludzkie głowy pod różnymi kątami. Do wytrenowania modelu wykrywania obiektów, który wykrywa ludzkie głowy, możemy użyć [zbioru danych Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Zbiór danych

[Zbiór danych Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) zawiera 369 846 głów ludzkich oznaczonych na 224 740 kadrach filmów z Hollywood. Jest udostępniony w formacie [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , w którym dla każdego obrazu dostępny jest również plik XML z opisem, który wygląda tak:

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

W tym zbiorze danych występuje tylko jedna klasa obiektów `head`, a dla każdej głowy podane są współrzędne prostokąta ograniczającego. XML można przetwarzać za pomocą bibliotek Pythona lub użyć [tej biblioteki](https://pypi.org/project/pascal-voc/) , aby bezpośrednio obsługiwać format PASCAL VOC.

## Trenowanie modelu wykrywania obiektów 

Model wykrywania obiektów można wytrenować na jeden z następujących sposobów:

* Użyj przykładu z [samouczka Keras](https://keras.io/examples/vision/retinanet/) do wytrenowania modelu RetinaNet.
* Użyj modelu [RetinaNet z torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Dostrajanie wstępnie wytrenowanego detektora z torchvision, zgodnie z opisem w [samouczku dostrajania modelu wykrywania obiektów w TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Notatnik [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) pokazuje, jak wczytać i uruchomić wstępnie wytrenowany detektor.

Azure Custom Vision było kolejną opcją w chmurze, ale Microsoft wycofa tę usługę 25 września 2028 r. Zobacz [wskazówki dotyczące migracji](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) , jeśli już z niej korzystasz. Opisane powyżej rozwiązania lokalne nie wymagają subskrypcji usługi w chmurze.

## Wnioski

Wykrywanie obiektów jest często potrzebne w przemyśle. Zrozumienie jego działania pomaga oceniać i trenować modele na własnych danych.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->