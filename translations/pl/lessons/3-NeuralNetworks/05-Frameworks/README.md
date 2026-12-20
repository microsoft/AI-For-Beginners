# Frameworki sieci neuronowych

Jak już się dowiedzieliśmy, aby móc wydajnie trenować sieci neuronowe, musimy zrobić dwie rzeczy:

* Wykonywać operacje na tensorach, np. mnożyć, dodawać i obliczać wartości funkcji takich jak sigmoid lub softmax
* Obliczać gradienty wszystkich wyrażeń, aby przeprowadzać optymalizację metodą spadku gradientowego

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Chociaż `numpy` biblioteka potrafi wykonać pierwszą część, potrzebujemy mechanizmu do obliczania gradientów. W [naszym frameworku](../04-OwnFramework/OwnFramework.ipynb) opracowanym w poprzedniej sekcji musieliśmy ręcznie zaprogramować wszystkie funkcje pochodnych wewnątrz metody `backward` wykonującej propagację wsteczną. W idealnej sytuacji framework powinien umożliwiać obliczanie gradientów *dowolnego wyrażenia* które potrafimy zdefiniować.

Kolejną ważną kwestią jest możliwość wykonywania obliczeń na GPU lub innych wyspecjalizowanych jednostkach obliczeniowych, takich jak [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Trenowanie głębokich sieci neuronowych wymaga *wielu* obliczeń, a możliwość ich równoległego wykonywania na GPU jest bardzo ważna.

> ✅ **Równoleglenie** obliczeń polega na jednoczesnym wykonywaniu niezależnych ich części, na przykład na wielu jednostkach obliczeniowych w ramach jednego GPU lub na wielu urządzeniach.

Dwa powszechnie używane frameworki sieci neuronowych to [TensorFlow](https://www.tensorflow.org/) i [PyTorch](https://pytorch.org/). Oba oferują operacje na tensorach i automatyczne różniczkowanie. [Keras](https://keras.io/keras_3/) oferuje interfejsy API wyższego poziomu do tworzenia i trenowania modeli; Keras 3 może korzystać z TensorFlow, PyTorch lub JAX jako zaplecza. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) oferuje narzędzia wyższego poziomu do trenowania modeli w PyTorch.

API niskiego poziomu | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API wysokiego poziomu| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 może również działać z PyTorch lub JAX, więc tabela przedstawia typowe połączenia, a nie jedyne możliwe.

**API niskiego poziomu** w obu frameworkach pozwalają tworzyć tak zwane **grafy obliczeniowe**. Ten graf określa sposób obliczania wyniku (zwykle funkcji straty) dla podanych parametrów wejściowych. Można go przekazać do obliczeń na GPU, jeśli jest dostępne. Istnieją funkcje, które różniczkują ten graf obliczeniowy i obliczają gradienty, których można następnie użyć do optymalizacji parametrów modelu.

**API wysokiego poziomu** ułatwiają tworzenie i trenowanie sieci neuronowych. Prosty model może być sekwencją warstw, natomiast bardziej złożone modele mogą mieć rozgałęzienia lub współdzielone warstwy. Keras udostępnia metodę `fit` ; inne biblioteki mogą organizować swoje interfejsy do trenowania w odmienny sposób.

API wysokiego poziomu umożliwia bardzo szybkie tworzenie typowych sieci neuronowych bez martwienia się o wiele szczegółów. Jednocześnie API niskiego poziomu zapewnia znacznie większą kontrolę nad procesem trenowania, dlatego jest często używane w badaniach, gdy pracuje się nad nowymi architekturami sieci neuronowych.

Warto również zrozumieć, że można używać obu API jednocześnie. Można na przykład opracować własną architekturę warstwy sieci, korzystając z API niskiego poziomu, a następnie użyć jej w większej sieci utworzonej i trenowanej za pomocą API wysokiego poziomu. Można też zdefiniować sieć za pomocą API wysokiego poziomu jako sekwencję warstw, a następnie użyć własnej pętli trenowania niskiego poziomu do przeprowadzenia optymalizacji. Oba API opierają się na tych samych podstawowych pojęciach i zaprojektowano je tak, aby dobrze ze sobą współpracowały.

## Nauka

W tym kursie większość materiałów udostępniamy zarówno dla PyTorch, jak i TensorFlow. Możesz wybrać preferowany framework i przerobić tylko odpowiadające mu notatniki. Jeśli nie masz pewności, który framework wybrać, przeczytaj dyskusje w internecie na temat **PyTorch a TensorFlow**. Możesz też przyjrzeć się obu frameworkom, aby lepiej je zrozumieć.

Tam, gdzie to możliwe, dla uproszczenia będziemy korzystać z API wysokiego poziomu. Uważamy jednak, że ważne jest zrozumienie działania sieci neuronowych od podstaw, dlatego na początku będziemy pracować z API niskiego poziomu i tensorami. Jeśli jednak chcesz szybko przejść do działania i nie chcesz poświęcać dużo czasu na poznawanie tych szczegółów, możesz je pominąć i od razu przejść do notatników poświęconych API wysokiego poziomu.

## ✍️ Ćwiczenia: frameworki

Kontynuuj naukę, korzystając z poniższych notatników:

API niskiego poziomu | [Notatnik TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API wysokiego poziomu| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Po opanowaniu frameworków przypomnijmy sobie pojęcie przeuczenia.

# Przeuczenie

Przeuczenie to niezwykle ważne pojęcie w uczeniu maszynowym i bardzo ważne jest, aby dobrze je zrozumieć!

Rozważmy następujący problem aproksymacji 5 punktów (oznaczonych przez `x` na poniższych wykresach):

![liniowy](../../../../../translated_images/pl/overfit1.f24b71c6f652e59e.webp) | ![przeuczony](../../../../../translated_images/pl/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Model liniowy, 2 parametry** | **Model nieliniowy, 7 parametrów**
Błąd na zbiorze treningowym = 5.3 | Błąd na zbiorze treningowym = 0
Błąd walidacyjny = 5.1 | Błąd walidacyjny = 20

* Po lewej stronie widzimy dobre przybliżenie w postaci prostej. Ponieważ liczba parametrów jest odpowiednia, model poprawnie wychwytuje charakter rozkładu punktów.
* Po prawej stronie model jest zbyt złożony. Ponieważ mamy tylko 5 punktów, a model ma 7 parametrów, może dopasować się tak, by przechodzić przez wszystkie punkty, co daje błąd na zbiorze treningowym równy 0. Uniemożliwia to jednak modelowi zrozumienie prawidłowego wzorca w danych, dlatego błąd walidacyjny jest bardzo wysoki.

Bardzo ważne jest znalezienie właściwej równowagi między złożonością modelu (liczbą parametrów) a liczbą próbek treningowych.

## Dlaczego dochodzi do przeuczenia

  * Za mało danych treningowych
  * Zbyt złożony model
  * Za dużo szumu w danych wejściowych

## Jak wykryć przeuczenie

Jak widać na powyższym wykresie, przeuczenie można wykryć na podstawie bardzo małego błędu treningowego i dużego błędu walidacyjnego. Zwykle podczas trenowania zarówno błąd treningowy, jak i walidacyjny zaczynają maleć, a następnie w pewnym momencie błąd walidacyjny może przestać maleć i zacząć rosnąć. Będzie to oznaką przeuczenia i sygnałem, że prawdopodobnie należy w tym momencie przerwać trenowanie (lub przynajmniej zapisać migawkę modelu).

![przeuczenie](../../../../../translated_images/pl/Overfitting.408ad91cd90b4371.webp)

## Jak zapobiegać przeuczeniu

Jeśli zauważysz, że dochodzi do przeuczenia, możesz zrobić jedną z następujących rzeczy:

 * Zwiększyć ilość danych treningowych
 * Zmniejszyć złożoność modelu
 * Zastosować pewną [technikę regularyzacji](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), taką jak [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), którą omówimy później.

## Przeuczenie a kompromis między obciążeniem a wariancją

Przeuczenie jest w rzeczywistości przypadkiem bardziej ogólnego problemu w statystyce, nazywanego [kompromisem między obciążeniem a wariancją](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Jeśli rozważymy możliwe źródła błędu w naszym modelu, możemy wyróżnić dwa rodzaje błędów:

* **Błędy obciążenia** wynikają z tego, że nasz algorytm nie potrafi poprawnie uchwycić zależności w danych treningowych. Mogą być skutkiem tego, że model nie jest wystarczająco złożony (**niedouczenie**).
* **Błędy wariancji**, wynikają z tego, że model dopasowuje się do szumu w danych wejściowych zamiast do istotnych zależności (**przeuczenie**).

W ujęciu obciążenia i wariancji model o dużej wariancji dopasowuje się do szumu w danych treningowych, więc błąd treningowy może nadal maleć, podczas gdy błąd walidacyjny zaczyna rosnąć. **Wczesne zatrzymanie** oznacza zakończenie trenowania, gdy błąd walidacyjny przestaje się poprawiać. Innym sposobem ograniczenia przeuczenia jest regularyzacja. Żadna z tych metod nie gwarantuje, że model będzie dobrze uogólniał.

## Podsumowanie

W tej lekcji poznano różnice między różnymi interfejsami API dwóch najpopularniejszych frameworków AI: TensorFlow i PyTorch. Ponadto omówiono bardzo ważne zagadnienie, jakim jest przeuczenie.

## 🚀 Wyzwanie

W dołączonych notatnikach na końcu znajdziesz „zadania”; przerób notatniki i wykonaj te zadania.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Powtórka i samodzielna nauka

Poszukaj informacji na następujące tematy:

- TensorFlow
- PyTorch
- Przeuczenie

Zadaj sobie następujące pytania:

- Czym różnią się TensorFlow i PyTorch?
- Czym różnią się przeuczenie i niedouczenie?

## [Zadanie](lab/README.md)

W tym ćwiczeniu masz rozwiązać dwa problemy klasyfikacji za pomocą jedno- i wielowarstwowych sieci w pełni połączonych, korzystając z PyTorch lub TensorFlow.

* [Instrukcje](lab/README.md)
* [Notatnik](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->