# Wstępnie wytrenowane duże modele językowe

We wszystkich naszych dotychczasowych zadaniach trenowaliśmy sieć neuronową do wykonywania określonego zadania, korzystając z oznaczonego zbioru danych. W przypadku dużych modeli Transformer, takich jak BERT, wykorzystujemy modelowanie języka w trybie samonadzorowanym, aby zbudować model językowy, który następnie dostosowujemy do konkretnego zadania docelowego poprzez dalsze trenowanie na danych z danej dziedziny. Wykazano jednak, że duże modele językowe mogą również rozwiązywać wiele zadań bez ŻADNEGO treningu związanego z konkretną dziedziną. Rodzina modeli zdolnych do tego nazywa się **GPT**: Generative Pre-Trained Transformer.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generowanie tekstu i perplexity

Pomysł, że sieć neuronowa może wykonywać ogólne zadania bez dodatkowego trenowania do konkretnych zadań, przedstawiono w artykule [Modele językowe jako uczący się bez nadzoru rozwiązywacze wielu zadań](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Głównym pomysłem jest to, że wiele innych zadań można modelować za pomocą **generowania tekstu**, , ponieważ rozumienie tekstu zasadniczo oznacza umiejętność jego tworzenia. Ponieważ model jest trenowany na ogromnej ilości tekstu obejmującego ludzką wiedzę, zdobywa również wiedzę na temat szerokiego zakresu zagadnień.

> Rozumienie tekstu i umiejętność jego tworzenia wiążą się także z posiadaniem pewnej wiedzy o otaczającym nas świecie. Ludzie również w dużej mierze uczą się przez czytanie, a sieć GPT jest pod tym względem podobna.

Sieci generujące tekst działają, przewidując prawdopodobieństwo następnego słowa $$P(w_N)$$ Jednak bezwarunkowe prawdopodobieństwo następnego słowa jest równe częstości występowania tego słowa w korpusie tekstów. GPT potrafi podać nam **prawdopodobieństwo warunkowe** następnego słowa, biorąc pod uwagę poprzednie słowa: $$P(w_N | w_{n-1}, ..., w_0)$$

> Więcej o prawdopodobieństwie przeczytasz w naszym programie nauczania [Data Science dla początkujących](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Jakość modelu generującego język można określić za pomocą miary **perplexity**. Jest to wewnętrzna miara pozwalająca ocenić jakość modelu bez użycia zbioru danych przeznaczonego do konkretnego zadania. Opiera się na pojęciu *prawdopodobieństwa zdania* — model przypisuje wysokie prawdopodobieństwo zdaniu, które może być prawdziwe ((tzn. model nie jest **zdezorientowany** tym zdaniem), a niskie prawdopodobieństwo zdaniom, które mają mniej sensu (np. *Czy potrafi robić to, co?*). Gdy podamy naszemu modelowi zdania z prawdziwego korpusu tekstów, oczekujemy, że będą miały wysokie prawdopodobieństwo, a niską wartość miary **perplexity**. Matematycznie definiuje się ją jako znormalizowaną odwrotność prawdopodobieństwa zbioru testowego:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Możesz poeksperymentować z generowaniem tekstu za pomocą narzędzia [Write With Transformer — demonstracji Hugging Face działającej na starszych modelach GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. To starsza demonstracja, więc czasami może działać wolno lub być niedostępna. W tym edytorze zacznij pisać tekst, a następnie naciśnij **[TAB]** ; pojawi się kilka propozycji dokończenia. Jeśli są zbyt krótkie lub Ci nie odpowiadają, naciśnij [TAB] ponownie, aby zobaczyć więcej propozycji, w tym dłuższe fragmenty tekstu.

## GPT to rodzina modeli

GPT nie jest pojedynczym modelem, lecz rodziną modeli opracowanych i trenowanych przez firmę [OpenAI](https://openai.com). 

Oto trzy przykłady historyczne. Pokazują, jak rozwijała się ta rodzina modeli; nie są rekomendacjami modelu, którego warto używać obecnie:

| [GPT-2](https://openai.com/index/better-language-models/) (ogłoszony w 2019 r.) | [GPT-3](https://arxiv.org/abs/2005.14165) (opisany w 2020 r.) | [GPT-4](https://arxiv.org/abs/2303.08774) (przedstawiony w 2023 r.) |
| -- | -- | -- |
| Duży model językowy oparty na architekturze Transformer, z 1,5 miliarda parametrów, wytrenowany na zbiorze danych obejmującym 8 milionów stron internetowych. | Autoregresyjny model językowy (przewiduje każde następne słowo na podstawie poprzedzających je słów) z 175 miliardami parametrów. | Model multimodalny, który przyjmuje obrazy i tekst jako dane wejściowe oraz generuje tekst. W jego raporcie technicznym nie podano rozmiaru modelu. |

Dane pochodzą z powiązanego ogłoszenia, artykułu i raportu. Ponieważ raport dotyczący GPT-4 nie podaje rozmiaru modelu, każdą przytaczaną liczbę parametrów GPT-4 należy uznać za niezweryfikowaną.

## Uruchamianie modelu lokalnie lub korzystanie z wdrożonego modelu hostowanego

Z modelem językowym można pracować na dwa sposoby:

* **Model lokalny**: Model działa na Twoim komputerze. Z kolei [przykładowy notebook](GPT-PyTorch.ipynb) w tej lekcji wykorzystuje to podejście: pobiera [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), niewielki model o otwartej licencji (362 miliony parametrów, licencja Apache-2.0) wytrenowany do przewidywania następnego słowa w tekście, i uruchamia go za pomocą biblioteki Hugging Face `transformers` . Pierwotny model GPT firmy OpenAI, („GPT-1”, 2018) stanowi historyczny punkt wyjścia, ale jest zbyt mały, by dobrze radzić sobie z poleceniami z notebooka. Nie potrzebujesz konta, subskrypcji ani klucza API Azure.
* **Model hostowany**: Usługa w chmurze uruchamia model za Ciebie. W Microsoft Foundry tworzysz *wdrożenie* (punkt końcowy modelu o określonej nazwie) w ramach własnej subskrypcji Azure i wywołujesz go po nazwie. To rozwiązanie jest opcjonalne, wymaga subskrypcji Azure i może wiązać się z opłatami. Usługa wycofuje modele zgodnie z [opublikowanym harmonogramem wycofywania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), dlatego model opisany w artykule lub starszym samouczku może już nie być dostępny. Sprawdź, jakiego modelu i wersji używa Twoje wdrożenie oraz kiedy zostanie wycofane.

Opcjonalnie: uruchom niewielki model na swoim komputerze za pomocą [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)lub wypróbuj wdrożony model hostowany w [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Inżynieria promptów

Ponieważ GPT został wytrenowany na ogromnych ilościach danych, aby rozumieć język i kod, generuje odpowiedzi na podstawie danych wejściowych (promptów). Prompty to dane wejściowe lub zapytania kierowane do GPT, zawierające instrukcje dotyczące zadań do wykonania przez model. Aby uzyskać pożądany rezultat, należy stworzyć jak najskuteczniejszy prompt, dobierając odpowiednie słowa, formaty, wyrażenia, a nawet symbole. To podejście nazywa się [inżynierią promptów](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Ta dokumentacja](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) zawiera więcej informacji o inżynierii promptów.

## ✍️ Przykładowy notebook: [Eksperymenty z modelem w stylu GPT](GPT-PyTorch.ipynb)

Kontynuuj naukę, korzystając z następujących notebooków:

* [Generowanie tekstu za pomocą niewielkiego modelu w stylu GPT i biblioteki Hugging Face Transformers](GPT-PyTorch.ipynb)

## Podsumowanie

Nowe, wstępnie wytrenowane modele ogólnego przeznaczenia nie tylko modelują strukturę języka, lecz także zawierają ogromne ilości tekstu w języku naturalnym. Można je zatem skutecznie wykorzystywać do rozwiązywania niektórych zadań NLP w trybie zero-shot lub few-shot.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->