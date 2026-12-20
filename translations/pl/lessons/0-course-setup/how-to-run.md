# Jak uruchamiać kod

Ten program nauczania zawiera wiele przykładów i ćwiczeń, które można uruchomić. Aby to zrobić, musisz mieć możliwość wykonywania kodu Python w notatnikach Jupyter udostępnionych w ramach tego programu. Kod możesz uruchamiać na kilka sposobów:

## Uruchamianie lokalnie na komputerze

Aby uruchamiać kod lokalnie na komputerze, potrzebna jest instalacja Pythona. Jednym z zalecanych rozwiązań jest zainstalowanie **[miniconda](https://conda.io/en/latest/miniconda.html)** — jest to dość lekka instalacja, która obsługuje `conda` menedżera pakietów dla różnych środowisk wirtualnych Pythona **środowiska wirtualne**.

Po zainstalowaniu minicondy sklonuj repozytorium i utwórz środowisko wirtualne na potrzeby tego kursu:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurs korzysta z TensorFlow 2.21, NumPy 1.26, SciPy 1.13 i pandas 2.2.2. Plik `environment.yml` ustawia wersję Pythona 3.12, a środowisko Binder korzysta z wersji 3.11. Jeśli zamiast tego tworzysz własne środowisko, użyj Pythona 3.11 lub 3.12, aby można było zainstalować razem cały zestaw przypiętych wersji pakietów.

Niektóre lekcje przygotowano z myślą o innych wersjach TensorFlow lub PyTorch, o czym informują pliki README lub notatniki. Przed zainstalowaniem dodatkowych pakietów przeczytaj takie uwagi. Jeśli lekcja wymaga innych wersji, utwórz dla niej osobne środowisko zamiast aktualizować pakiety w `ai4beg`.

> **Uwaga dla systemu Windows**: Jeśli tworzenie środowiska nie powiedzie się podczas instalowania `gdk-pixbuf` z komunikatem `UnicodeDecodeError` wspominającym o `gbk` kodeku, włącz w terminalu tryb UTF-8 Pythona i ponów próbę. Użyj składni odpowiedniej dla używanego terminala:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Wiersz polecenia (`cmd.exe`) lub Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, w tym Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Jeśli nieudana próba pozostawiła `ai4beg` środowisko, dezaktywuj je i usuń przed ponowną próbą. Użyj polecenia `conda deactivate` najpierw, gdy środowisko jest aktywne:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Korzystanie z Visual Studio Code z rozszerzeniem Python

Otwórz materiały kursu w [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) z [rozszerzeniem Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) oraz [rozszerzeniem Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Otwórz notatnik i użyj opcji **Wybierz jądro** w jego prawym górnym rogu, aby wybrać
swoje `ai4beg` środowisko. Kernel to proces Pythona, który uruchamia komórki notatnika
; wybranie właściwego udostępnia zainstalowane pakiety.
Zapoznaj się z [przewodnikiem po notatnikach w VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) jeśli środowisko się nie pojawia.

> **Uwaga**: Jeśli VS Code zaproponuje ponowne otwarcie repozytorium w kontenerze, odrzuć tę sugestię, aby korzystać z lokalnej instalacji Pythona. 

### Korzystanie z Jupytera w przeglądarce

Możesz też używać Jupyter Notebook lub JupyterLab w przeglądarce na własnym komputerze.
Oba narzędzia zapewniają interaktywne środowisko do edytowania i uruchamiania komórek notatnika.

Aby uruchomić Jupytera lokalnie, aktywuj środowisko poleceniem `conda activate ai4beg`, przejdź do katalogu kursu i uruchom:

```bash
jupyter notebook
```
lub
```bash
jupyter lab
```
Następnie możesz przejść do dowolnego pliku `.ipynb` , otworzyć go i rozpocząć pracę.

Podczas sprawdzania przykładu uruchamiaj komórki od góry do dołu w świeżym jądrze. Stare wyniki nie pokazują, czy bieżący kod działa. Przejrzyj kod przed jego uruchomieniem i nie otwieraj notatników ani pobranych modeli z niezaufanych źródeł.

> **Dla osób współtworzących projekt**: aby przetestować notatniki i zapisać wyniki, zapoznaj się z [przewodnikiem po wykonywaniu notatników](../../etc/notebook-tests/README.md).

### Uruchamianie w kontenerze

Alternatywą dla instalacji Pythona jest uruchomienie kodu w kontenerze. Ponieważ nasze repozytorium zawiera specjalny `.devcontainer` folder z instrukcjami tworzenia kontenera dla tego repozytorium, VS Code umożliwia ponowne otwarcie kodu w kontenerze. Wymaga to instalacji Dockera i jest bardziej złożone, dlatego zalecamy to rozwiązanie bardziej doświadczonym użytkownikom.

## Uruchamianie w chmurze

Jeśli nie chcesz instalować Pythona lokalnie i masz dostęp do zasobów chmurowych, dobrą alternatywą będzie uruchomienie kodu w chmurze. Możesz to zrobić na kilka sposobów:

* Korzystanie z **[GitHub Codespaces](https://github.com/features/codespaces)**, czyli środowiska wirtualnego utworzonego dla Ciebie w GitHubie, dostępnego za pośrednictwem przeglądarkowego interfejsu VS Code. Jeśli masz dostęp do Codespaces, wystarczy kliknąć przycisk **Code** w repozytorium, uruchomić codespace i szybko rozpocząć pracę.
* Korzystanie z **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) oferuje bezpłatne zasoby obliczeniowe w chmurze, dzięki którym możesz testować kod w serwisie GitHub. Na stronie głównej znajduje się przycisk otwierający repozytorium w Binderze — powinien szybko przenieść Cię do serwisu Binder, który automatycznie utworzy kontener i uruchomi interfejs Jupytera w przeglądarce.

> **Uwaga**: Binder blokuje dostęp do niektórych zasobów internetowych, dlatego notatniki pobierające modele lub zbiory danych mogą tam nie działać. Zamiast próbować omijać ograniczenia, użyj zgodnego środowiska lokalnego lub dostępnej dla Ciebie usługi chmurowej. Binder ma też ograniczone zasoby obliczeniowe, więc trenowanie modeli może być powolne w późniejszych lekcjach.

## Uruchamianie w chmurze z GPU

Niektóre późniejsze lekcje tego programu nauczania mogą znacznie skorzystać z obsługi GPU. Na przykład trenowanie modeli może być bez niej bardzo powolne. Istnieje kilka możliwości, zwłaszcza jeśli masz dostęp do chmury za pośrednictwem [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)lub swojej instytucji:

* Utwórz [maszynę wirtualną Data Science](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) i połącz się z nią przez Jupytera. Następnie możesz sklonować repozytorium bezpośrednio na maszynę i rozpocząć naukę. Maszyny wirtualne serii NC obsługują GPU.

> **Uwaga**: Niektóre subskrypcje, w tym Azure for Students, domyślnie nie zapewniają obsługi GPU. Może być konieczne złożenie zgłoszenia do pomocy technicznej z prośbą o dodatkowe rdzenie GPU.

* Utwórz [obszar roboczy Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) i skorzystaj z dostępnej tam funkcji Notatnik. [Ten film](https://azure-for-academics.github.io/quickstart/azureml-papers/) pokazuje, jak sklonować repozytorium do notatnika Azure ML i rozpocząć pracę.

Możesz też użyć Google Colab, który zapewnia pewne bezpłatne zasoby GPU, i przesłać tam notatniki Jupyter, aby uruchamiać je pojedynczo.

**Zanim zaczniesz polegać na GPU**

* Dostępność GPU zależy od sprzętu, limitów usługi i subskrypcji. Sprawdź ceny i wyłącz zasoby obliczeniowe w chmurze po zakończeniu pracy.
* TensorFlow 2.11 i nowsze wersje nie obsługują GPU CUDA w natywnym systemie Windows. Użyj WSL2 lub Linuksa albo uruchamiaj kod na CPU.
* Skorzystaj z [przewodnika instalacji TensorFlow](https://www.tensorflow.org/install/pip) lub [narzędzia do wyboru instalacji PyTorch](https://pytorch.org/get-started/locally/) dla swojej platformy. Nie mieszaj wersji pakietów CUDA.

## Opcjonalne dodatki związane z modelami językowymi

Miejsce uruchamiania Jupytera i miejsce uruchamiania modelu językowego to niezależne wybory. Możesz zrealizować główną część kursu na własnym komputerze, bez konta ani subskrypcji Azure i bez klucza API modelu. Jeśli chcesz wypróbować model językowy w ramach lekcji, dostępne są dwa opcjonalne dodatki: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) uruchamia model na Twoim komputerze, a [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) korzysta z wdrożenia modelu we własnej subskrypcji Azure, co może wiązać się z opłatami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->