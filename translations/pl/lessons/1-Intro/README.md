# Wprowadzenie do sztucznej inteligencji

![Podsumowanie treści dotyczących wprowadzenia do sztucznej inteligencji w formie rysunkowej notatki](../../../../translated_images/pl/ai-intro.bf28d1ac4235881c.webp)

> Notatka graficzna autorstwa [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Sztuczna inteligencja** (w skrócie AI) to fascynująca dziedzina nauki, która bada, jak sprawić, by komputery wykazywały inteligentne zachowania, np. wykonywały zadania, w których ludzie są dobrzy.

Pierwotnie komputery zostały wynalezione przez [Charles Babbage’a](https://en.wikipedia.org/wiki/Charles_Babbage) do wykonywania obliczeń na liczbach według ściśle określonej procedury — algorytmu. Współczesne komputery, choć znacznie bardziej zaawansowane niż pierwotny model zaproponowany w XIX wieku, nadal działają według tej samej zasady kontrolowanych obliczeń. Można więc zaprogramować komputer do wykonania zadania, jeśli znamy dokładną sekwencję kroków potrzebnych do osiągnięcia celu.

![Zdjęcie osoby](../../../../translated_images/pl/dsh_age.d212a30d4e54fb5f.webp)

> Zdjęcie autorstwa [Vickie Soshnikovej](http://twitter.com/vickievalerie)

> ✅ Oszacowanie wieku osoby na podstawie fotografii trudno opisać jako kompletny zbiór jawnych reguł. Szacunek może być błędny lub stronniczy, dlatego nie należy traktować go jako potwierdzonego wieku tej osoby.

---

Istnieją jednak zadania, dla których trudno jest napisać kompletny zestaw reguł. Rozważmy oszacowanie wieku osoby na podstawie fotografii. Zamiast ręcznie zapisywać reguły, komputer może uczyć się na podstawie wielu zdjęć, do których dołączono prawidłowy wiek. Takie podejście nazywa się **uczeniem maszynowym**, i poznasz je później w tej lekcji. Jego szacunki nadal mogą być niedokładne.

✅ Pomyśl o zadaniach, które można powierzyć komputerowi i w których przydałaby się sztuczna inteligencja. Zastanów się nad finansami, medycyną i sztuką — w jaki sposób te dziedziny korzystają dziś ze sztucznej inteligencji?

## Słaba i silna sztuczna inteligencja

Słaba AI | Silna AI
---------------------------------------|-------------------------------------
Słaba AI odnosi się do systemów sztucznej inteligencji zaprojektowanych i wytrenowanych do wykonywania określonego zadania lub wąskiego zestawu zadań.|Silna AI, czyli sztuczna inteligencja ogólna (AGI), odnosi się do systemów sztucznej inteligencji o inteligencji i zdolności rozumienia na ludzkim poziomie.
Takie systemy AI potrafią wykonywać zadania, do których zostały stworzone lub wytrenowane, często bardzo dobrze, ale samo to nie dowodzi posiadania ogólnej inteligencji na ludzkim poziomie.|Definicje są różne, ale AGI zwykle oznacza zdolność uczenia się i wykonywania szerokiego zakresu zadań intelektualnych. Świadomość to odrębna, dyskutowana kwestia, a nie powszechnie uznawany wymóg.
Przykłady słabej AI to wirtualni asystenci, tacy jak Siri lub Alexa, algorytmy rekomendacji wykorzystywane przez serwisy streamingowe oraz chatboty zaprojektowane do konkretnych zadań z zakresu obsługi klienta.|Osiągnięcie silnej AI jest długoterminowym celem badań nad sztuczną inteligencją i wymagałoby stworzenia systemów AI, które potrafią rozumować, uczyć się, rozumieć i dostosowywać do szerokiego zakresu zadań i kontekstów.
Słaba AI jest wysoce wyspecjalizowana i nie ma zdolności poznawczych przypominających ludzkie ani ogólnych zdolności rozwiązywania problemów wykraczających poza jej wąską dziedzinę.|Silna AI jest obecnie koncepcją teoretyczną i żaden system AI nie osiągnął tego poziomu ogólnej inteligencji.

Więcej informacji znajdziesz w **[Sztuczna inteligencja ogólna](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Definicja inteligencji i test Turinga

Jednym z problemów związanych z terminem **[inteligencja](https://en.wikipedia.org/wiki/Intelligence)** jest brak jego jasnej definicji. Można argumentować, że inteligencja wiąże się z **myśleniem abstrakcyjnym**, lub **samoświadomością**, ale nie potrafimy jej właściwie zdefiniować.

![Zdjęcie kota](../../../../translated_images/pl/photo-cat.8c8e8fb760ffe457.webp)

> [Zdjęcie](https://unsplash.com/photos/75715CVEJhI) autorstwa [Amber Kipp](https://unsplash.com/@sadmax) z Unsplash

Aby dostrzec niejednoznaczność terminu *inteligencja*, spróbuj odpowiedzieć na pytanie: „Czy kot jest inteligentny?”. Różne osoby zwykle odpowiadają na nie inaczej, ponieważ nie ma powszechnie akceptowanego testu, który potwierdzałby prawdziwość takiego stwierdzenia. A jeśli uważasz, że taki test istnieje — spróbuj przeprowadzić test IQ na swoim kocie...

✅ Zastanów się przez chwilę, jak definiujesz inteligencję. Czy wrona, która potrafi rozwiązać labirynt i zdobyć pożywienie, jest inteligentna? A czy inteligentne jest dziecko?

---

Rozważając AGI, badacze zastanawiają się, jak oceniać zdolności systemu. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) zaproponował grę w naśladownictwo, nazywaną obecnie powszechnie **[testem Turinga](https://en.wikipedia.org/wiki/Turing_test)**. W jednej z jego wersji człowiek oceniający prowadzi rozmowę tekstową i próbuje odróżnić komputer od człowieka. Wynik mierzy skuteczność w tej konkretnej sytuacji; sam w sobie nie dowodzi ogólnej inteligencji ani świadomości.

> Chatbot o nazwie [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), opracowany w Petersburgu, w 2014 roku był bliski zdania testu Turinga dzięki sprytnemu zabiegowi związanym z odgrywaną osobowością. Z góry informował, że jest 13-letnim ukraińskim chłopcem, co miało wyjaśniać jego niewiedzę i pewne niespójności w tekście. Po pięciominutowej rozmowie bot przekonał 30% oceniających, że jest człowiekiem — był to wynik, który według Turinga maszyna mogłaby osiągnąć do 2000 roku. Należy jednak pamiętać, że nie oznacza to, iż stworzyliśmy inteligentny system ani że system komputerowy przechytrzył ludzkiego rozmówcę — ludzi nie oszukał system, lecz jego twórcy!

✅ Czy zdarzyło Ci się dać się zwieść chatbotowi i pomyśleć, że rozmawiasz z człowiekiem? Jak Cię przekonał?

## Różne podejścia do AI

Jeśli chcemy, by komputer zachowywał się jak człowiek, musimy jakoś zamodelować w nim nasz sposób myślenia. W związku z tym musimy spróbować zrozumieć, co sprawia, że człowiek jest inteligentny.

> Aby zaprogramować inteligencję w maszynie, musimy zrozumieć, jak przebiegają nasze własne procesy podejmowania decyzji. Jeśli poświęcisz chwilę na autorefleksję, zauważysz, że niektóre procesy zachodzą podświadomie — na przykład potrafimy odróżnić kota od psa bez zastanawiania się — podczas gdy inne wymagają rozumowania.

Istnieją dwa możliwe podejścia do tego problemu:

Podejście odgórne (Rozumowanie symboliczne) | Podejście oddolne (Sieci neuronowe)
---------------------------------------|-------------------------------------
Podejście odgórne modeluje sposób, w jaki człowiek rozumuje, aby rozwiązać problem. Polega na wydobyciu **wiedzy** od człowieka i przedstawieniu jej w formie czytelnej dla komputera. Musimy też opracować sposób modelowania **rozumowania** w komputerze. | Podejście oddolne modeluje strukturę ludzkiego mózgu, złożonego z ogromnej liczby prostych jednostek nazywanych **neuronami**. Każdy neuron działa jak średnia ważona swoich sygnałów wejściowych, a sieć neuronów można wytrenować do rozwiązywania użytecznych problemów, dostarczając jej **danych treningowych**.

Istnieją również inne możliwe podejścia do inteligencji:

* Podejście **emergentne**, **synergetyczne** lub **wieloagentowe** opiera się na założeniu, że złożone inteligentne zachowanie można uzyskać dzięki interakcji dużej liczby prostych agentów. Zgodnie z [cybernetyką ewolucyjną](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)inteligencja może *wyłonić się* z prostszego, reaktywnego zachowania w procesie *przejścia metasystemowego*.

* Podejście **ewolucyjne**, lub **algorytm genetyczny** to proces optymalizacji oparty na zasadach ewolucji.

Przyjrzymy się tym podejściom w dalszej części kursu, ale na razie skupimy się na dwóch głównych kierunkach: odgórnym i oddolnym.

### Podejście odgórne

W **podejściu odgórnym**, próbujemy modelować nasze rozumowanie. Ponieważ podczas rozumowania możemy śledzić tok własnych myśli, możemy spróbować sformalizować ten proces i zaprogramować go w komputerze. Nazywa się to **rozumowaniem symbolicznym**.

Ludzie mają w głowie pewne reguły, które kierują procesami podejmowania decyzji. Na przykład podczas diagnozowania pacjenta lekarz może stwierdzić, że pacjent ma gorączkę, a zatem w jego organizmie może toczyć się jakiś stan zapalny. Stosując duży zestaw reguł do konkretnego problemu, lekarz może postawić ostateczną diagnozę.

To podejście w dużej mierze opiera się na **reprezentacji wiedzy** i **rozumowaniu**. Wydobywanie wiedzy od eksperta może być trudne, ponieważ ludzie nie zawsze potrafią wyjaśnić każdy etap podejmowania decyzji. W przypadku zadań takich jak szacowanie wieku na podstawie fotografii napisanie kompletnego i wiarygodnego zestawu reguł może być szczególnie trudne.

### Podejście oddolne

Możemy też spróbować zamodelować najprostsze elementy naszego mózgu — neuron. Możemy zbudować w komputerze tak zwaną **sztuczną sieć neuronową** a następnie spróbować nauczyć ją rozwiązywania problemów, dostarczając jej przykładów. Proces ten przypomina sposób, w jaki nowo narodzone dziecko poznaje swoje otoczenie, obserwując je.

✅ Poszukaj informacji o tym, jak uczą się niemowlęta. Jakie są podstawowe elementy mózgu dziecka?

> | A co z ML?         |      |
> |--------------|-----------|
> | Część sztucznej inteligencji, która polega na uczeniu komputera rozwiązywania problemów na podstawie danych, nazywa się **uczeniem maszynowym**. W tym kursie nie będziemy omawiać klasycznego uczenia maszynowego — odsyłamy do osobnego programu nauczania [Uczenie maszynowe dla początkujących](http://aka.ms/ml-beginners) . |   ![Uczenie maszynowe dla początkujących](../../../../translated_images/pl/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Krótka historia AI

Sztuczna inteligencja jako dziedzina nauki powstała w połowie XX wieku. Początkowo dominowało podejście oparte na rozumowaniu symbolicznym, które przyniosło kilka ważnych sukcesów, takich jak systemy eksperckie — programy komputerowe potrafiące działać jak ekspert w niektórych ograniczonych dziedzinach. Wkrótce okazało się jednak, że takie podejście trudno skalować. Wydobycie wiedzy od eksperta, przedstawienie jej w komputerze i utrzymywanie aktualnej bazy wiedzy okazały się bardzo złożonymi zadaniami, a w wielu przypadkach także zbyt kosztownymi, by były praktyczne. Doprowadziło to do tak zwanej [zimy AI](https://en.wikipedia.org/wiki/AI_winter) w latach 70.

<img alt="Brief History of AI" src="../../../../translated_images/pl/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Ilustracja autorstwa [Dmitry’ego Soshnikova](http://soshnikov.com)

Z czasem zasoby obliczeniowe stawały się tańsze, a dostępnych danych przybywało, dzięki czemu podejścia oparte na sieciach neuronowych zaczęły osiągać świetne wyniki w rywalizacji z ludźmi w wielu dziedzinach, takich jak widzenie komputerowe czy rozumienie mowy. W ostatniej dekadzie terminu sztuczna inteligencja używano najczęściej jako synonimu sieci neuronowych, ponieważ większość sukcesów AI, o których słyszymy, opiera się właśnie na nich.

Możemy zaobserwować, jak zmieniały się podejścia, na przykład w tworzeniu komputerowego programu do gry w szachy:

* Wczesne programy szachowe opierały się na przeszukiwaniu — program jawnie próbował oszacować możliwe ruchy przeciwnika w kolejnych kilku turach i wybierał optymalny ruch na podstawie najlepszej pozycji, którą można było uzyskać w ciągu kilku posunięć. Doprowadziło to do opracowania tak zwanego algorytmu przeszukiwania [z przycinaniem alfa-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) .
* Strategie przeszukiwania sprawdzają się pod koniec partii, gdy przestrzeń przeszukiwania jest ograniczona przez niewielką liczbę możliwych ruchów. Na początku gry przestrzeń ta jest jednak ogromna, a algorytm można udoskonalić, ucząc go na podstawie rozegranych wcześniej partii między ludźmi. W kolejnych eksperymentach zastosowano tak zwane [rozumowanie oparte na przypadkach](https://en.wikipedia.org/wiki/Case-based_reasoning), w którym program wyszukiwał w bazie wiedzy przypadki bardzo podobne do aktualnej pozycji w grze.
* Współczesne programy pokonujące ludzkich graczy opierają się na sieciach neuronowych i [uczeniu ze wzmocnieniem](https://en.wikipedia.org/wiki/Reinforcement_learning), w którym programy uczą się grać wyłącznie poprzez długotrwałą grę przeciwko sobie i uczenie się na własnych błędach — podobnie jak ludzie uczący się gry w szachy. Komputer może jednak rozegrać znacznie więcej partii w dużo krótszym czasie, a zatem uczyć się znacznie szybciej.

✅ Poszukaj informacji o innych grach, w których rywalizowała sztuczna inteligencja.

Podobnie możemy zaobserwować, jak zmieniało się podejście do tworzenia „programów rozmawiających”, (które mogłyby zdać test Turinga) :

* Wczesne programy tego rodzaju, takie jak [Eliza](https://en.wikipedia.org/wiki/ELIZA), opierały się na bardzo prostych regułach gramatycznych i przekształcaniu zdania wejściowego w pytanie.
* Asystenci głosowi, tacy jak Siri lub Alexa, to systemy hybrydowe. Wykorzystują sieci neuronowe do zamiany mowy na tekst i rozpoznawania naszych intencji, a następnie stosują rozumowanie lub jawne algorytmy, by wykonać wymagane działania. Produkty z tej dziedziny szybko się zmieniają: Microsoft wycofał Cortanę w latach 2023 i 2024, a Google we wrześniu 2026 roku rozpoczął zastępowanie Asystenta Google usługą Gemini na telefonach.
* Współczesne duże modele językowe potrafią generować dialogi na wiele tematów. Aplikacje mogą łączyć je z narzędziami lub innymi komponentami, a ich płynne odpowiedzi nadal mogą być błędne.

<img alt="the Turing test's evolution" src="../../../../translated_images/pl/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Ilustracja autorstwa Dmitry’ego Soshnikova, [zdjęcie](https://unsplash.com/photos/r8LmVbUKgns) autorstwa [Mariny Abrosimovej](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Najnowsze badania nad AI

Gwałtowny rozwój badań nad sieciami neuronowymi rozpoczął się około 2010 roku, kiedy udostępniono duże publiczne zbiory danych. Ogromny zbiór obrazów o nazwie [ImageNet](https://en.wikipedia.org/wiki/ImageNet), zawierający około 14 milionów opisanych obrazów, dał początek [wyzwaniu ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![dokładność w ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Grafika autorstwa [Dmitry’ego Soshnikova](http://soshnikov.com)

W 2012 roku [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) wykazał skuteczność głębokich [konwolucyjnych sieci neuronowych](../4-ComputerVision/07-ConvNets/README.md) w klasyfikacji ImageNet. Sieci CNN były wykorzystywane do klasyfikacji obrazów jeszcze przed 2012 rokiem. W 2015 roku architektura ResNet przyniosła dalszą poprawę wyników w teście porównawczym klasyfikacji ImageNet ([artykuł o ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Od tego czasu sieci neuronowe osiągały bardzo dobre wyniki w wielu zadaniach:

---

Rok | Opublikowane porównania wyników z ludźmi
-----|--------
2015 | [Klasyfikacja obrazów](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Rozpoznawanie mowy w rozmowach](https://arxiv.org/abs/1610.05256)
2018 | [Automatyczne tłumaczenie maszynowe](https://arxiv.org/abs/1803.05567) (z chińskiego na angielski)
2020 | [Tworzenie opisów obrazów](https://arxiv.org/abs/2009.13682)

Porównania te dotyczą konkretnych zbiorów danych, metod ewaluacji i zadań; nie oznaczają, że system dorównuje ludziom w każdej sytuacji.

Duże modele językowe, takie jak BERT i GPT, są trenowane na obszernych zbiorach tekstów i można je dostosować do bardziej konkretnych zadań. Ich wyniki wymagają oceny, zwłaszcza gdy błędy mogą wyrządzić szkodę. Więcej dowiemy się o [przetwarzaniu języka naturalnego](../5-NLP/README.md) w dalszej części tego kursu.

## 🚀 Wyzwanie

Wybierz się na wycieczkę po internecie, aby ustalić, gdzie, twoim zdaniem, sztuczna inteligencja jest wykorzystywana najskuteczniej. Czy jest to aplikacja mapowa, usługa zamiany mowy na tekst czy gra wideo? Sprawdź, jak zbudowano ten system.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Powtórka i samodzielna nauka

Powtórz historię AI i ML, czytając [tę lekcję](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Wybierz jeden element z notatki wizualnej na początku tamtej lekcji lub tej i zbadaj go dokładniej, aby zrozumieć kontekst kulturowy, który wpłynął na jego rozwój.

**Zadanie**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->