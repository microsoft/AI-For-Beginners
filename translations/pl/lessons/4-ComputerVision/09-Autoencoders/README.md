# Autoenkodery

Podczas trenowania CNN jednym z problemów jest to, że potrzebujemy wielu oznaczonych danych. W przypadku klasyfikacji obrazów musimy przypisywać obrazy do różnych klas, co wymaga ręcznej pracy.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Możemy jednak chcieć używać surowych (nieoznaczonych) danych do trenowania ekstraktorów cech CNN, co nazywa się **uczeniem samonadzorowanym**. Zamiast etykiet będziemy używać obrazów treningowych zarówno jako wejścia, jak i wyjścia sieci. Główna idea **autoenkodera** polega na tym, że będziemy mieć sieć **enkodera** która przekształca obraz wejściowy w pewną **przestrzeń ukrytą** (zwykle jest to po prostu wektor o mniejszym rozmiarze), a następnie **sieć dekodera**, której celem będzie odtworzenie oryginalnego obrazu.

> ✅ [Autoenkoder](https://wikipedia.org/wiki/Autoencoder) to „rodzaj sztucznej sieci neuronowej używanej do uczenia się wydajnych kodowań nieoznaczonych danych”.

Ponieważ trenujemy autoenkoder tak, aby przechwytywał jak najwięcej informacji z oryginalnego obrazu, by umożliwić jego dokładne odtworzenie, sieć stara się znaleźć najlepsze **osadzenie** obrazów wejściowych, które oddaje ich znaczenie.

![Schemat autoenkodera](../../../../../translated_images/pl/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Obraz z [bloga Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Zastosowania autoenkoderów

Choć odtwarzanie oryginalnych obrazów samo w sobie nie wydaje się przydatne, istnieje kilka zastosowań, w których autoenkodery są szczególnie użyteczne:

* **Zmniejszanie wymiarowości obrazów na potrzeby wizualizacji** lub **trenowania osadzeń obrazów**. Autoenkodery zazwyczaj dają lepsze wyniki niż PCA, ponieważ uwzględniają przestrzenną naturę obrazów i cechy hierarchiczne.
* **Usuwanie szumu**, czyli usuwanie szumu z obrazu. Szum zawiera wiele nieprzydatnych informacji, których autoenkoder nie może w całości odwzorować w stosunkowo małej przestrzeni ukrytej, dlatego przechwytuje tylko ważne elementy obrazu. Podczas trenowania modeli odszumiających zaczynamy od oryginalnych obrazów, a jako dane wejściowe autoenkodera wykorzystujemy obrazy ze sztucznie dodanym szumem.
* **Zwiększanie rozdzielczości**, czyli zwiększanie rozdzielczości obrazu. Zaczynamy od obrazów o wysokiej rozdzielczości, a jako dane wejściowe autoenkodera wykorzystujemy obrazy o niższej rozdzielczości.
* **Modele generatywne**. Po wytrenowaniu autoenkodera jego część dekodera można wykorzystać do tworzenia nowych obiektów na podstawie losowych wektorów przestrzeni ukrytej.

## Wariacyjne autoenkodery (VAE)

Tradycyjne autoenkodery w jakiś sposób zmniejszają wymiarowość danych wejściowych, określając ważne cechy obrazów wejściowych. Wektory przestrzeni ukrytej często jednak nie mają większego sensu. Innymi słowy, jeśli jako przykład weźmiemy zbiór danych MNIST, ustalenie, którym cyfrom odpowiadają poszczególne wektory przestrzeni ukrytej, nie jest łatwe, ponieważ bliskie sobie wektory niekoniecznie odpowiadają tym samym cyfrom.

Z drugiej strony, aby trenować *generatywne* modele, warto rozumieć przestrzeń ukrytą. Ta idea prowadzi nas do **wariacyjnego autoenkodera** (VAE).

VAE to autoenkoder, który uczy się przewidywać *rozkład statystyczny* parametrów przestrzeni ukrytej, tak zwany **rozkład przestrzeni ukrytej**. Na przykład możemy chcieć, aby wektory przestrzeni ukrytej miały rozkład normalny o określonej średniej z<sub>średnia</sub> i odchyleniu standardowym z<sub>sigma</sub> (zarówno średnia, jak i odchylenie standardowe są wektorami o pewnym wymiarze d). Enkoder w VAE uczy się przewidywać te parametry, a następnie dekoder pobiera losowy wektor z tego rozkładu, aby odtworzyć obiekt.

Podsumowując:

 * Na podstawie wektora wejściowego przewidujemy `z_mean` oraz `z_log_sigma` (zamiast przewidywać samo odchylenie standardowe, przewidujemy jego logarytm)
 * Losujemy wektor `sample` z rozkładu N(z<sub>średnia</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekoder próbuje odtworzyć oryginalny obraz, używając `sample` jako wektora wejściowego

 <img src="../../../../../translated_images/pl/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Obraz z [tego wpisu na blogu](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) autorstwa Isaaka Dykemana

Wariacyjne autoenkodery wykorzystują złożoną funkcję straty składającą się z dwóch części:

* **Strata rekonstrukcji** to funkcja straty określająca, jak bardzo odtworzony obraz jest zbliżony do obrazu docelowego (może to być błąd średniokwadratowy, czyli MSE). Jest to ta sama funkcja straty co w zwykłych autoenkoderach.
* **Strata KL**, która sprawia, że rozkłady zmiennych ukrytych pozostają zbliżone do rozkładu normalnego. Opiera się na pojęciu [dywergencji Kullbacka-Leiblera](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — miary służącej do określania podobieństwa dwóch rozkładów statystycznych.

Jedną z ważnych zalet VAE jest to, że pozwalają stosunkowo łatwo generować nowe obrazy, ponieważ wiemy, z jakiego rozkładu losować wektory przestrzeni ukrytej. Na przykład, jeśli wytrenujemy VAE z dwuwymiarowym wektorem przestrzeni ukrytej na zbiorze MNIST, możemy następnie zmieniać składowe wektora, aby uzyskać różne cyfry:

<img alt="vaemnist" src="../../../../../translated_images/pl/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Obraz autorstwa [Dmitrija Soshnikova](http://soshnikov.com)

Zwróć uwagę, jak obrazy płynnie przechodzą jeden w drugi, gdy zaczynamy pobierać wektory przestrzeni ukrytej z różnych obszarów przestrzeni parametrów ukrytych. Możemy też zwizualizować tę przestrzeń w 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/pl/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Obraz autorstwa [Dmitrija Soshnikova](http://soshnikov.com)

## ✍️ Ćwiczenia: autoenkodery

Dowiedz się więcej o autoenkoderach, korzystając z tych notebooków:

* [Autoenkodery w TensorFlow](AutoencodersTF.ipynb)
* [Autoenkodery w PyTorch](AutoEncodersPyTorch.ipynb)

Sekcja VAE w notebooku TensorFlow korzysta ze starszych interfejsów API trybu grafowego i nie jest zgodna z Keras 3. Aktualną implementację znajdziesz w przykładzie [VAE w Keras](https://keras.io/examples/generative/vae/).

## Właściwości autoenkoderów

* **Zależne od danych** — działają dobrze tylko z typami obrazów, na których zostały wytrenowane. Na przykład sieć zwiększająca rozdzielczość, wytrenowana na obrazach kwiatów, nie będzie dobrze działać w przypadku portretów. Dzieje się tak, ponieważ sieć może zwiększyć rozdzielczość obrazu, wykorzystując drobne szczegóły wyuczone na podstawie cech ze zbioru treningowego.
* **Stratne** — odtworzony obraz nie jest taki sam jak oryginalny. Charakter straty określa *funkcja straty* użyta podczas trenowania
* Działają na **nieoznaczonych danych**

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Podsumowanie

Podczas tej lekcji poznano różne rodzaje autoenkoderów dostępne dla specjalistów AI. Pokazano, jak je budować i wykorzystywać do odtwarzania obrazów. Omówiono również VAE i jego zastosowanie do generowania nowych obrazów.

## 🚀 Wyzwanie

Podczas tej lekcji omówiono wykorzystanie autoenkoderów do przetwarzania obrazów. Można ich jednak używać również do muzyki! Zapoznaj się z projektem Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) — projektem wykorzystującym autoenkodery do uczenia się odtwarzania muzyki. Przeprowadź kilka [eksperymentów](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) z tą biblioteką, aby sprawdzić, co możesz stworzyć.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Powtórka i samodzielna nauka

Więcej informacji o autoenkoderach znajdziesz w następujących materiałach:

* [Budowanie autoenkoderów w Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Wpis na blogu NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Wyjaśnienie wariacyjnych autoenkoderów](https://kvfrans.com/variational-autoencoders-explained/)
* [Warunkowe wariacyjne autoenkodery](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Zadanie

Na końcu [tego notebooka korzystającego z TensorFlow](AutoencodersTF.ipynb)znajdziesz „zadanie” — wykorzystaj je jako swoją pracę domową.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->