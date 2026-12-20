# Sieci multimodalne

Po sukcesie modeli transformerowych w rozwiązywaniu zadań NLP podobne architektury zaczęto stosować w wizji komputerowej. Modele multimodalne łączą różne rodzaje danych, takie jak obrazy i tekst. W tej lekcji przedstawiamy CLIP, który dopasowuje obrazy do tekstu, a następnie generatory tworzące obrazy na podstawie tekstu: DALL·E (wycofany model, zachowany jako materiał historyczny) oraz hostowane modele przekształcające tekst w obraz, które go zastąpiły.

## Wstępne trenowanie kontrastowe języka i obrazu (CLIP)

Główną ideą CLIP jest porównywanie podpowiedzi tekstowych z obrazem i określanie, jak dobrze obraz odpowiada podpowiedzi.

![CLIP używa osobnych koderów obrazu i tekstu do porównywania sparowanych reprezentacji](../../../../../translated_images/pl/clip-arch.b3dbf20b4e8ed8be.webp)

> *Ilustracja z [wpisu na blogu OpenAI o CLIP](https://openai.com/index/clip/)*

Model jest trenowany na obrazach pobranych z Internetu i ich podpisach. Dla każdej partii bierzemy N par (obraz, tekst), a następnie przekształcamy je w reprezentacje wektorowe I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Następnie dopasowujemy do siebie te reprezentacje. Funkcja straty jest zdefiniowana tak, aby maksymalizować podobieństwo cosinusowe między wektorami odpowiadającymi jednej parze (np. I<sub>i</sub> i T<sub>i</sub>), a minimalizować podobieństwo cosinusowe między wszystkimi pozostałymi parami. Dlatego to podejście nazywa się **kontrastowym**.

Model i biblioteka CLIP są dostępne w [repozytorium GitHub OpenAI](https://github.com/openai/CLIP). To podejście opisano we [wpisie na blogu OpenAI o CLIP](https://openai.com/index/clip/), a bardziej szczegółowo w artykule naukowym [Uczenie przenośnych modeli wizualnych na podstawie nadzoru języka naturalnego](https://arxiv.org/pdf/2103.00020.pdf).

Po wstępnym wytrenowaniu modelu możemy przekazać mu obrazy i podpowiedzi tekstowe, aby uzyskać wyniki podobieństwa. Zastosowanie funkcji softmax do tych wyników daje wartości względne dla podanych możliwości, a nie skalibrowane prawdopodobieństwa prawdziwości opisu. Wyniki i przewidywania zależą od wybranych podpowiedzi i alternatyw. CLIP można wykorzystać do kilku zadań:

**Klasyfikacja obrazów**

Załóżmy, że chcemy sklasyfikować obrazy jako przedstawiające na przykład koty, psy lub ludzi. W takim przypadku możemy przekazać modelowi obraz i serię podpowiedzi tekstowych: "*zdjęcie kota*", "*zdjęcie psa*", "*zdjęcie człowieka*". Wybierz podpowiedź z najwyższym wynikiem podobieństwa, pamiętając, że poprawny opis może nie znajdować się wśród dostępnych opcji.

![Ten sam diagram CLIP: każdy obraz jest oceniany względem każdej podpowiedzi tekstowej w siatce; klasyfikacja wybiera najwyższy wynik w wierszu danego obrazu](../../../../../translated_images/pl/clip-class.3af42ef0b2b19369.webp)

> *Ilustracja z [wpisu na blogu OpenAI o CLIP](https://openai.com/index/clip/)*

**Wyszukiwanie obrazów na podstawie tekstu**

Możemy też postąpić odwrotnie. Jeśli mamy zbiór obrazów, możemy przekazać modelowi ten zbiór oraz podpowiedź tekstową — model wskaże obraz, który najbardziej pasuje do danej podpowiedzi.

## ✍️ Przykład: [Używanie CLIP do klasyfikacji i wyszukiwania obrazów](Clip.ipynb)

Otwórz [Clip.ipynb](Clip.ipynb) notebook, aby zobaczyć CLIP w działaniu.

## Generowanie obrazów za pomocą VQGAN+CLIP

CLIP można również wykorzystać do **generowania obrazów** na podstawie podpowiedzi tekstowej. W tym celu potrzebujemy **modelu generatora** zdolnego generować obrazy na podstawie wektorowego wejścia. Jednym z takich modeli jest [VQGAN](https://compvis.github.io/taming-transformers/) (GAN z kwantyzacją wektorową).

Podejście VQGAN łączy konwolucyjny koder i dekoder obrazu z wyuczonym **zbiorem kodów**, — zbiorem wielokrotnego użytku fragmentów obrazów. Podczas trenowania dyskryminator oparty na fragmentach obrazu **dyskryminator** pomaga dekoderowi tworzyć realistyczne szczegóły. Dyskryminator to sieć, która ocenia, czy poszczególne fragmenty obrazu wyglądają realistycznie. Następnie autoregresyjny transformer uczy się przewidywać sekwencje wpisów ze zbioru kodów — w ten sposób oryginalna praca generuje nowe obrazy. Oddzielna optymalizacja sterowana przez CLIP może korzystać z dekodera bez próbkowania z tego transformera.

Dowiedz się więcej o VQGAN w witrynie [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Ani VQGAN, ani konwencjonalny GAN nie gwarantuje spójnego obrazu dla każdego wejścia. Sterowanie przez CLIP umożliwia ukierunkowanie generowania na opis tekstowy, ale nie gwarantuje, że wynik będzie do niego pasować.

![Generator tworzy obraz, który CLIP porównuje z podpowiedzią tekstową; porównanie służy do kierowania optymalizacją](../../../../../translated_images/pl/vqgan.5027fe05051dfa31.webp)

Aby wygenerować obraz odpowiadający podpowiedzi tekstowej, zaczynamy od losowego wektora kodującego, który przekazujemy do VQGAN, aby utworzyć obraz. Następnie CLIP oblicza funkcję straty wskazującą, jak dobrze obraz odpowiada podpowiedzi tekstowej. Celem jest zminimalizowanie tej straty przez użycie propagacji wstecznej do dostosowania parametrów wektora wejściowego.

Biblioteka implementująca VQGAN+CLIP nosiła nazwę [Pixray](https://github.com/pixray/pixray). Jej główna gałąź nie zmieniła się od 2022 roku, dlatego traktuj ją jako przykład historyczny, a nie narzędzie, od którego warto zacząć.

![Obraz wygenerowany przez Pixray](../../../../../translated_images/pl/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Obraz wygenerowany przez Pixray](../../../../../translated_images/pl/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Obraz wygenerowany przez Pixray](../../../../../translated_images/pl/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Obraz wygenerowany na podstawie podpowiedzi *zbliżenie akwarelowego portretu młodego nauczyciela literatury z książką* | Obraz wygenerowany na podstawie podpowiedzi *zbliżenie olejnego portretu młodej nauczycielki informatyki z komputerem* | Obraz wygenerowany na podstawie podpowiedzi *zbliżenie olejnego portretu starszego nauczyciela matematyki przed tablicą*

> Obrazy z kolekcji **Sztuczni nauczyciele** autorstwa [Dmitrija Soshnikova](http://soshnikov.com)

## DALL·E (wycofany) i jego następcy

DALL·E był pierwszą szeroko znaną rodziną modeli OpenAI przekształcających tekst w obraz. Jest **wycofany**, więc nie można go dziś uruchomić. Warto jednak znać go jako element historii, ponieważ dwie wersje wykorzystywały różne pomysły.

* **DALL·E 1** ([ogłoszenie](https://openai.com/index/dall-e/)) był wersją GPT-3 z 12 miliardami parametrów. Odczytywał tekst i obraz jako jeden strumień tokenów, dzięki czemu mógł kontynuować podpowiedź tekstową tokenami obrazu.
* **DALL·E 2** ([ogłoszenie](https://openai.com/index/dall-e-2/)) wykorzystywał **model dyfuzyjny** kierowany przez osadzenia obrazów CLIP zamiast pojedynczego strumienia tokenów. Model dyfuzyjny zaczyna od losowego szumu i stopniowo go usuwa. Zobacz [opis badań autorów](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

strona OpenAI dotycząca [wycofywania modeli](https://developers.openai.com/api/docs/deprecations) (sprawdzona 2026-12-11) wymienia `dall-e-2` oraz `dall-e-3` z datą wyłączenia 12 maja 2026 r. i wskazuje przewodnik generowania obrazów jako następcę. Strona Microsoft Learn z [listą modeli sprzedawanych bezpośrednio przez Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (sprawdzona 2026-12-11) nie wymienia już żadnego modelu DALL·E. Nie udało nam się potwierdzić, kiedy model DALL·E 1 przestał być dostępny.

### Dzisiejsze modele przekształcające tekst w obraz

W Microsoft Foundry modele przekształcające tekst w obraz pochodzą obecnie głównie z dwóch rodzin: modeli OpenAI **gpt-image** oraz modeli Microsoft **MAI-Image** . Strona Learn, o której mowa wyżej, wymienia modele gpt-image, a opcjonalne laboratorium [Modele obrazów MAI](../../4-ComputerVision/X1-MAIVision/README.md) korzysta z API MAI-Image.

Czym różnią się od rozwiązań z lat 2021 i 2022? Dyfuzja, pomysł stojący za DALL·E 2, jest obecnie powszechną podstawą generatorów obrazów, a Microsoft opisuje MAI-Image 2.7 jako model oparty na dyfuzji w swojej [karcie modelu](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (plik PDF, który sprawdziliśmy, jest datowany na listopad 2026 r.). Nie udało nam się znaleźć porównywalnego opisu architektury modeli gpt-image, dlatego nie wysuwamy takich twierdzeń. Łatwiej zweryfikować dwie praktyczne różnice: obecne modele potrafią również **edytować** dostarczony przez Ciebie obraz, a korzysta się z nich jako z hostowanej usługi z własnym wdrożeniem — nie uruchamiając modelu samodzielnie.

Nazwy modeli i daty szybko się zmieniają, dlatego ta tabela przedstawia stan na dany moment, a nie rekomendację. Przed użyciem dowolnego modelu sprawdź [harmonogram wycofywania modeli Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Modele obrazów — stan na grudzień 2026 r.** (Microsoft Learn, sprawdzono 2026-12-11)

| Model | Etap | Data wycofania |
|---|---|---|
| gpt-image-1 | Wersja zapoznawcza | 2026-10-28 (już wycofany) |
| gpt-image-1-mini | Ogólna dostępność | 2027-04-07 |
| gpt-image-1.5 | Ogólna dostępność | 2027-06-16 |
| gpt-image-2 | Ogólna dostępność | 2027-10-21 |
| gpt-image-2.5-flare | Ogólna dostępność | 2027-09-09 |
| gpt-image-2.5-sunburst | Ogólna dostępność | 2027-09-09 |
| MAI-Image-2.6 i 2.6-Flash | Ogólna dostępność w harmonogramie wycofywania, wersja zapoznawcza na stronie modeli | 2027-05-01 |
| MAI-Image-2.7 i 2.7-Flash | Wersja zapoznawcza | brak na liście |

Daty dotyczące własnego API OpenAI mogą różnić się od dat w Azure. Na przykład strona OpenAI dotycząca wycofywania modeli podaje `gpt-image-2` z datą wyłączenia 10 lutego 2027 r., wcześniejszą niż data Azure podana powyżej. Zawsze sprawdzaj platformę, z której zamierzasz korzystać. Nie udało nam się również potwierdzić, czy każdy model jest dostępny dla nowych użytkowników, czy też wymaga rejestracji; strona Microsoftu dotycząca [ograniczonego dostępu](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) informuje, że rejestracja jest wymagana tylko w przypadku modeli oznaczonych jako objęte ograniczonym dostępem.

### Tekst na wideo

Modele mogą również generować krótkie filmy na podstawie tekstu. Najbardziej znanym z nich jest Sora od OpenAI. Artykuł pomocy OpenAI [artykuł pomocy](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (sprawdzony 2026-12-11) informuje, że korzystanie z Sora w witrynie i aplikacji zakończono 26 kwietnia 2026 r., a z API Sora — 24 września 2026 r. Ta sama strona dotycząca wycofywania modeli wymienia `sora-2` bez bezpośredniego następcy. Mimo to strona modeli Microsoft Learn nadal opisywała `sora-2` jako „w wersji zapoznawczej” tego samego dnia, a my nie mogliśmy zweryfikować daty wyłączenia w Azure. Ponieważ źródła są sprzeczne, w tej lekcji nie używamy ani nie polecamy modelu wideo.

## Obrazy z 2023 roku

Te trzy obrazy powstały w czerwcu 2023 r. za pomocą DALL·E 2, który został już wycofany. Pokazują, co potrafiły wówczas generatory obrazów; jeśli chcesz powtórzyć eksperyment, użyj aktualnego modelu.

![Zbliżenie akwarelowego portretu młodego nauczyciela literatury trzymającego książkę](../../../../../translated_images/pl/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Zbliżenie olejnego portretu młodej nauczycielki informatyki z komputerem](../../../../../translated_images/pl/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Olejny portret starszego nauczyciela matematyki stojącego przed tablicą](../../../../../translated_images/pl/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Czerwiec 2023 r., DALL·E 2 (wycofany). Podpowiedź: *zbliżenie akwarelowego portretu młodego nauczyciela literatury z książką* | Czerwiec 2023 r., DALL·E 2 (wycofany). Podpowiedź: *zbliżenie olejnego portretu młodej nauczycielki informatyki z komputerem* | Czerwiec 2023 r., DALL·E 2 (wycofany). Podpowiedź: *zbliżenie olejnego portretu starszego nauczyciela matematyki przed tablicą*

Wygenerowane obrazy mogą odzwierciedlać uprzedzenia obecne w danych treningowych lub nieprawidłowo przedstawiać ludzi i szczegóły. Oceń, czy wyniki nadają się do zamierzonego zastosowania, poinformuj odbiorców, gdy obraz został wygenerowany przez AI, i nie traktuj wygenerowanych treści jako dowodów.

## Wypróbuj hostowany model przekształcający tekst w obraz

Jeśli chcesz generować i edytować obrazy za pomocą aktualnego hostowanego modelu, zobacz opcjonalne laboratorium [Modele obrazów MAI](../../4-ComputerVision/X1-MAIVision/README.md). Wymaga ono konta Azure, kosztuje za każdy obraz i zostało przetestowane na żywo z jednym modelem 2026-12-11.

## Źródła

* Artykuł o VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Artykuł o CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->