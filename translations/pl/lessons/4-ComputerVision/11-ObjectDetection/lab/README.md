# Wykrywanie głów przy użyciu zbioru danych Hollywood Heads

Zadanie laboratoryjne z programu nauczania [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Zliczanie osób w strumieniu wideo z kamery monitoringu to ważne zadanie, które pozwala oszacować liczbę odwiedzających sklep, godziny największego ruchu w restauracji itp. Aby je rozwiązać, musimy umieć wykrywać ludzkie głowy pod różnymi kątami. Do trenowania modelu wykrywania obiektów w celu wykrywania ludzkich głów możemy użyć [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Zbiór danych

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) zawiera 369 846 opisanych ludzkich głów na 224 740 kadrach filmów z Hollywood. Jest udostępniany w formacie [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) format, w którym dla każdego obrazu dostępny jest również plik opisu XML, wyglądający tak:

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

W tym zbiorze danych jest tylko jedna klasa obiektów `head`, a dla każdej głowy podane są współrzędne ramki ograniczającej. Pliki XML można przetwarzać za pomocą bibliotek Pythona albo użyć [tej biblioteki](https://pypi.org/project/pascal-voc/) do bezpośredniej obsługi formatu PASCAL VOC.

## Trenowanie modelu wykrywania obiektów 

Model wykrywania obiektów można wytrenować na jeden z następujących sposobów:

* Korzystając z [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) i jego API w Pythonie do programowego trenowania modelu w chmurze. Custom Vision nie obsługuje trenowania modelu na więcej niż kilkuset obrazach, więc może być konieczne ograniczenie zbioru danych.
* Korzystając z przykładu z [samouczka Keras](https://keras.io/examples/vision/retinanet/) do trenowania modelu RetinaNet.
* Korzystając z [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) wbudowanego modułu w torchvision.
* Dostrajając wstępnie wytrenowany detektor z torchvision, zgodnie z opisem w [samouczku dostrajania modeli wykrywania obiektów w TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). To najszybszy sposób na uzyskanie dobrego wyniku na małym podzbiorze zbioru danych; notatnik [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) pokazuje, jak wczytać i uruchomić taki detektor.

## Najważniejsze wnioski

Wykrywanie obiektów to zadanie często wymagane w przemyśle. Choć istnieją usługi, których można użyć do wykrywania obiektów (takie jak [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), ważne jest, aby rozumieć, jak działa wykrywanie obiektów, i umieć trenować własne modele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->