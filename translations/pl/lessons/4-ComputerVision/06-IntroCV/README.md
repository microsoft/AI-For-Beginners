# Wprowadzenie do widzenia komputerowego

[Widzenie komputerowe](https://wikipedia.org/wiki/Computer_vision) jest dziedziną, której celem jest umożliwienie komputerom uzyskiwania wysokiego poziomu zrozumienia obrazów cyfrowych. To dość szeroka definicja, ponieważ *rozumienie* może oznaczać wiele różnych rzeczy, w tym znajdowanie obiektu na obrazie (**wykrywanie obiektów**), rozumienie tego, co się dzieje (**wykrywanie zdarzeń**), opisywanie obrazu tekstem lub odtwarzanie sceny w 3D. Istnieją też specjalne zadania związane z obrazami ludzi: szacowanie wieku i emocji, wykrywanie i identyfikacja twarzy oraz szacowanie pozycji 3D, by wymienić tylko kilka.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Jednym z najprostszych zadań widzenia komputerowego jest **klasyfikacja obrazów**.

Widzenie komputerowe jest często uznawane za gałąź sztucznej inteligencji. Obecnie większość zadań z zakresu widzenia komputerowego rozwiązuje się za pomocą sieci neuronowych. Więcej o specjalnym typie sieci neuronowych wykorzystywanych w widzeniu komputerowym dowiemy się [konwolucyjnych sieci neuronowych](../07-ConvNets/README.md), w tej sekcji.

Zanim jednak przekażesz obraz do sieci neuronowej, w wielu przypadkach warto zastosować algorytmiczne metody poprawy obrazu.

Istnieje kilka bibliotek Pythona do przetwarzania obrazów:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** może służyć do odczytu/i zapisu obrazów w różnych formatach. Obsługuje również ffmpeg, przydatne narzędzie do konwertowania klatek wideo na obrazy.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (znana również jako PIL) ma nieco większe możliwości i obsługuje też manipulowanie obrazami, takie jak morfing, dostosowywanie palety i nie tylko.
* **[OpenCV](https://opencv.org/)** to zaawansowana biblioteka do przetwarzania obrazów napisana w C++, która stała się *de facto* standardem przetwarzania obrazów. Ma wygodny interfejs dla Pythona.
* **[dlib](http://dlib.net/)** to biblioteka C++, która implementuje wiele algorytmów uczenia maszynowego, w tym niektóre algorytmy widzenia komputerowego. Ma też interfejs dla Pythona i można jej używać do wymagających zadań, takich jak wykrywanie twarzy i punktów charakterystycznych twarzy.

## OpenCV

[OpenCV](https://opencv.org/) jest uznawane za *de facto* standard przetwarzania obrazów. Zawiera wiele przydatnych algorytmów zaimplementowanych w C++. Możesz również wywoływać OpenCV z poziomu Pythona.

Dobrym miejscem do nauki OpenCV jest [ten kurs Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). W naszym programie nauczania nie chodzi o naukę OpenCV, lecz o pokazanie kilku przykładów jego zastosowania oraz sposobu, w jaki można go używać.

### Wczytywanie obrazów

Obrazy w Pythonie można wygodnie reprezentować za pomocą tablic NumPy. Na przykład obrazy w skali szarości o wymiarach 320 × 200 pikseli byłyby przechowywane w tablicy o wymiarach 200 × 320, a obrazy kolorowe o tych samych wymiarach miałyby kształt 200 × 320 × 3 (dla 3 kanałów kolorów). Aby wczytać obraz, możesz użyć następującego kodu:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradycyjnie OpenCV używa kodowania BGR (Niebieski-Zielony-Czerwony) dla obrazów kolorowych, podczas gdy pozostałe narzędzia Pythona używają bardziej tradycyjnego kodowania RGB (Czerwony-Zielony-Niebieski). Aby obraz wyglądał poprawnie, trzeba przekonwertować go do przestrzeni barw RGB — można zamienić wymiary tablicy NumPy albo wywołać funkcję OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Tej samej `cvtColor` funkcji można użyć do innych przekształceń przestrzeni barw, na przykład do konwersji obrazu do skali szarości lub przestrzeni barw HSV (Odcień-Nasycenie-Wartość) .

Możesz też użyć OpenCV do wczytywania kolejnych klatek wideo — przykład znajdziesz w ćwiczeniu [Notatnik OpenCV](OpenCV.ipynb).

### Przetwarzanie obrazów

Przed przekazaniem obrazu do sieci neuronowej możesz zechcieć wykonać kilka etapów wstępnego przetwarzania. OpenCV umożliwia wiele operacji, między innymi:

* **Zmiana rozmiaru** obrazu za pomocą `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Rozmywanie** obrazu za pomocą `im = cv2.medianBlur(im,3)` lub `im = cv2.GaussianBlur(im, (3,3), 0)`
* Zmianę **jasności i kontrastu** obrazu można wykonać za pomocą operacji na tablicach NumPy, jak opisano [w tym wpisie na Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Stosowanie [progowania](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) przez wywołanie `cv2.threshold`/`cv2.adaptiveThreshold` funkcji, co często jest lepszym rozwiązaniem niż dostosowywanie jasności lub kontrastu.
* Stosowanie różnych [przekształceń](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) obrazu:
    - **[Przekształcenia afiniczne](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** mogą być przydatne, gdy trzeba połączyć obrót, zmianę rozmiaru i pochylenie obrazu, a znane są położenia trzech punktów źródłowych i docelowych na obrazie. Przekształcenia afiniczne zachowują równoległość prostych.
    - **[Przekształcenia perspektywiczne](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** mogą być przydatne, gdy znane są położenia czterech punktów źródłowych i docelowych na obrazie. Na przykład gdy robisz smartfonem zdjęcie prostokątnego dokumentu pod kątem i chcesz uzyskać prostokątny obraz samego dokumentu.
* Rozpoznawanie ruchu na obrazie za pomocą **[przepływu optycznego](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Przykłady zastosowania widzenia komputerowego

W naszym [Notatniku OpenCV](OpenCV.ipynb)pokazujemy przykłady zastosowania widzenia komputerowego do wykonywania konkretnych zadań:

* **Wstępne przetwarzanie zdjęcia książki zapisanej alfabetem Braille’a**. Pokazujemy, jak za pomocą progowania, wykrywania cech, transformacji perspektywicznej i operacji na tablicach NumPy oddzielić poszczególne symbole Braille’a, aby można je było następnie sklasyfikować za pomocą sieci neuronowej.

![Obraz Braille’a](../../../../../translated_images/pl/braille.341962ff76b1bd70.webp) | ![Obraz Braille’a po wstępnym przetworzeniu](../../../../../translated_images/pl/braille-result.46530fea020b03c7.webp) | ![Symbole Braille’a](../../../../../translated_images/pl/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Obraz z [OpenCV.ipynb](OpenCV.ipynb)

* **Wykrywanie ruchu w wideo za pomocą różnicy między klatkami**. Jeśli kamera jest nieruchoma, kolejne klatki z jej obrazu powinny być do siebie dość podobne. Ponieważ klatki są reprezentowane jako tablice, wystarczy odjąć od siebie tablice odpowiadające dwóm kolejnym klatkom, aby uzyskać różnicę wartości pikseli. Powinna być ona niewielka w przypadku nieruchomego obrazu i zwiększyć się, gdy w obrazie pojawi się znaczny ruch.

![Obraz klatek wideo i różnic między klatkami](../../../../../translated_images/pl/frame-difference.706f805491a0883c.webp)

> Obraz z [OpenCV.ipynb](OpenCV.ipynb)

* **Wykrywanie ruchu za pomocą przepływu optycznego**. [Przepływ optyczny](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) pozwala zrozumieć, jak przemieszczają się poszczególne piksele na klatkach wideo. Istnieją dwa rodzaje przepływu optycznego:

   - **Gęsty przepływ optyczny** oblicza pole wektorowe wskazujące, dokąd przemieszcza się każdy piksel
   - **Rzadki przepływ optyczny** opiera się na wybraniu charakterystycznych cech obrazu (np. krawędzi)i śledzeniu ich trajektorii od klatki do klatki.

![Obraz przepływu optycznego](../../../../../translated_images/pl/optical.1f4a94464579a83a.webp)

> Obraz z [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Przykładowe notatniki: OpenCV [wypróbuj OpenCV w praktyce](OpenCV.ipynb)

Poeksperymentujmy z OpenCV, korzystając z [Notatnika OpenCV](OpenCV.ipynb)

## Podsumowanie

Czasami stosunkowo złożone zadania, takie jak wykrywanie ruchu lub opuszków palców, można rozwiązać wyłącznie za pomocą widzenia komputerowego. Dlatego warto znać podstawowe techniki widzenia komputerowego i wiedzieć, co potrafią biblioteki takie jak OpenCV.

## 🚀 Wyzwanie

Obejrzyj [ten film](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) z programu AI Show, aby dowiedzieć się o projekcie Cortic Tigers i o tym, jak jego twórcy zbudowali rozwiązanie oparte na blokach, które dzięki robotowi udostępnia zadania widzenia komputerowego. Poszukaj informacji o innych podobnych projektach, które pomagają nowym osobom rozpocząć naukę w tej dziedzinie.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Powtórka i nauka własna

Przeczytaj więcej o przepływie optycznym [w tym świetnym samouczku](https://learnopencv.com/optical-flow-in-opencv/).

## [Zadanie](lab/README.md)

W tym laboratorium nagrasz wideo z prostymi gestami, a Twoim celem będzie wyodrębnienie ruchów: w górę/w dół/w lewo/w prawo

<img src="../../../../../translated_images/pl/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->