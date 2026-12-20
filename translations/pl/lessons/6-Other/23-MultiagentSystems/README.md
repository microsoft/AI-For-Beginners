# Systemy wieloagentowe

Jednym z możliwych sposobów osiągania inteligencji jest tak zwane **emergentne** (lub **synergetyczne**) podejście, które opiera się na założeniu, że łączne zachowanie wielu stosunkowo prostych agentów może prowadzić do ogólnie bardziej złożonego (lub inteligentnego) zachowania całego systemu. Teoretycznie opiera się to na zasadach [inteligencji zbiorowej](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentyzmu](https://en.wikipedia.org/wiki/Emergentism) oraz [cybernetyki ewolucyjnej](https://en.wikipedia.org/wiki/Global_brain), zgodnie z którymi systemy wyższego poziomu zyskują pewną wartość dodaną, gdy zostaną odpowiednio połączone z systemów niższego poziomu (tak zwanej *zasadzie przejścia metasystemowego*).

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Kierunek **systemów wieloagentowych** pojawił się w AI w latach 90. XX wieku jako odpowiedź na rozwój Internetu i systemów rozproszonych. Jeden z klasycznych podręczników AI, [Sztuczna inteligencja. Nowoczesne podejście](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), omawia klasyczną AI z perspektywy systemów wieloagentowych.

Kluczowym pojęciem w podejściu wieloagentowym jest pojęcie **agenta** — jednostki żyjącej w pewnym **środowisku**, , które może postrzegać i na które może oddziaływać. Jest to bardzo szeroka definicja, a agentów można podzielić na wiele typów i sklasyfikować na różne sposoby:

* Ze względu na zdolność rozumowania:
   - **Reaktywne** agenty zwykle zachowują się według prostego schematu żądanie–odpowiedź
   - **Deliberatywne** agenty wykorzystują pewien rodzaj logicznego rozumowania i/lub zdolności planowania
* Ze względu na miejsce wykonywania kodu agenta:
   - **Statyczne** agenty działają na wyznaczonym węźle sieciowym
   - **Mobilne** agenty mogą przenosić swój kod między węzłami sieci
* Ze względu na zachowanie:
   - **Agenty pasywne** nie mają określonych celów. Mogą reagować na bodźce zewnętrzne, ale same nie inicjują żadnych działań. 
   - **Agenty aktywne** mają cele, do których dążą
   - **Agenty kognitywne** wykorzystują złożone planowanie i rozumowanie

Systemy wieloagentowe są obecnie wykorzystywane w wielu zastosowaniach:

* W grach wielu bohaterów niezależnych wykorzystuje pewną formę AI i można ich uznać za inteligentnych agentów
* W produkcji wideo renderowanie złożonych scen 3D z udziałem tłumów odbywa się zazwyczaj za pomocą symulacji wieloagentowej
* W modelowaniu systemów podejście wieloagentowe służy do symulowania zachowania złożonego modelu. Na przykład z powodzeniem wykorzystano je do przewidywania rozprzestrzeniania się COVID-19 na całym świecie. Podobnego podejścia można użyć do modelowania ruchu miejskiego i sprawdzenia, jak zareaguje na zmiany przepisów ruchu drogowego.
* W złożonych systemach automatyki każde urządzenie może działać jako niezależny agent, dzięki czemu cały system jest mniej monolityczny i bardziej niezawodny.

Nie będziemy szczegółowo omawiać systemów wieloagentowych, ale przyjrzymy się jednemu przykładowi **modelowania wieloagentowego**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) to środowisko modelowania wieloagentowego oparte na zmodyfikowanej wersji języka [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Język ten opracowano do nauczania dzieci programowania; umożliwia on sterowanie agentem zwanym **żółwiem**, , który może się poruszać, zostawiając za sobą ślad. Pozwala to tworzyć złożone figury geometryczne, co jest bardzo obrazowym sposobem zrozumienia zachowania agenta.

W NetLogo możemy utworzyć wiele żółwi za pomocą polecenia `create-turtles` . Następnie możemy wydać wszystkim żółwiom polecenie wykonania określonych działań (— w poniższym przykładzie każdy żółw przesuwa się o 10 kroków do przodu):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Oczywiście, gdy wszystkie żółwie robią to samo, nie jest to interesujące, możemy więc `ask` grupować żółwie, np. te znajdujące się w pobliżu określonego punktu. Możemy też tworzyć żółwie różnych *ras* za pomocą polecenia `breed [cats cat]` . Tutaj `cat` to nazwa rasy; musimy podać zarówno formę pojedynczą, jak i mnogą, ponieważ różne polecenia używają różnych form dla zachowania czytelności.

> ✅ Nie będziemy uczyć się samego języka NetLogo — jeśli chcesz dowiedzieć się więcej, zajrzyj do świetnego zasobu [Interaktywny słownik NetLogo dla początkujących](https://ccl.northwestern.edu/netlogo/bind/) .

Możesz [pobrać](https://ccl.northwestern.edu/netlogo/download.shtml) i zainstalować NetLogo, aby go wypróbować.

### Biblioteka modeli

Wspaniałą cechą NetLogo jest biblioteka gotowych modeli, które można wypróbować. Przejdź do **Plik &rightarrow; Biblioteka modeli**, , gdzie znajdziesz wiele kategorii modeli do wyboru.

<img alt="NetLogo Models Library" src="../../../../../translated_images/pl/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Zrzut ekranu biblioteki modeli autorstwa Dmitrija Soshnikova

Możesz otworzyć jeden z modeli, na przykład **Biologia &rightarrow; Lot stadny**.

### Główne zasady

Po otwarciu modelu wyświetli się główny ekran NetLogo. Oto przykładowy model opisujący populację wilków i owiec przy ograniczonych zasobach (trawy).

![Główny ekran NetLogo](../../../../../translated_images/pl/NetLogo-Main.32653711ec1a01b3.webp)

> Zrzut ekranu autorstwa Dmitrija Soshnikova

Na tym ekranie widać:

* sekcję **Interfejs** , która zawiera:
  - Główne pole, w którym żyją wszyscy agenci
  - Różne elementy sterujące: przyciski, suwaki itp.
  - Wykresy, na których można wyświetlać parametry symulacji
* kartę **Kod** , która zawiera edytor, w którym można wpisać program NetLogo

W większości przypadków interfejs zawiera przycisk **Konfiguracja** , który inicjuje stan symulacji, oraz przycisk **Start** , który rozpoczyna wykonywanie programu. Obsługują je odpowiednie procedury w kodzie, które wyglądają tak:

```netlogo
to go
...
end
```

Świat NetLogo składa się z następujących obiektów:

* **Agenci** (żółwie) , które mogą poruszać się po polu i coś robić. Polecenia agentom wydaje się za pomocą składni `ask turtles [...]` , a kod w nawiasach wykonują wszyscy agenci w *trybie żółwia*.
* **Łatki** to kwadratowe obszary pola, na których żyją agenci. Można odwoływać się do wszystkich agentów znajdujących się na tej samej łatce, a także zmieniać jej kolor i inne właściwości. Można też użyć polecenia `ask patches` , aby coś wykonać.
* **Obserwator** to unikatowy agent, który kontroluje świat. Wszystkie procedury obsługi przycisków są wykonywane w *trybie obserwatora*.

> **Uwaga:** W NetLogo polecenie `ask` wydaje polecenia każdemu agentowi z grupy (na przykład wszystkim żółwiom) po kolei, w losowej kolejności, a nie wszystkim jednocześnie. Kolejność może wpływać na wyniki (zobacz [przewodnik programowania w NetLogo](https://docs.netlogo.org/programming.html#ask)). Mimo to napisanie niewielkiej ilości kodu dla poszczególnych agentów wystarczy, aby uzyskać złożone zachowanie całej symulacji.

### Lot stadny

Jako przykład zachowania wieloagentowego rozważmy **[lot stadny](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Jest to złożony wzorzec, bardzo podobny do sposobu, w jaki latają stada ptaków. Obserwując ich lot, można pomyśleć, że kierują się jakimś wspólnym algorytmem albo mają pewną formę *inteligencji zbiorowej*. . To złożone zachowanie powstaje jednak wtedy, gdy każdy indywidualny agent (w tym przypadku *ptak*) obserwuje jedynie inne agenty znajdujące się w niewielkiej odległości i stosuje trzy proste reguły:

* **Wyrównanie kierunku** — kieruje się w stronę średniego kierunku ruchu sąsiednich agentów
* **Spójność** — stara się kierować w stronę średniej pozycji sąsiadów (*przyciąganie dalekiego zasięgu*)
* **Unikanie kolizji** — gdy znajdzie się zbyt blisko innych ptaków, stara się od nich oddalić (*odpychanie bliskiego zasięgu*)

Możesz uruchomić przykład lotu stadnego i obserwować zachowanie. Możesz też zmieniać parametry, takie jak *stopień separacji*, lub *zasięg widzenia*, , który określa, jak daleko widzi każdy ptak. Zauważ, że jeśli zmniejszysz zasięg widzenia do 0, wszystkie ptaki oślepną i lot stadny ustanie. Jeśli zmniejszysz separację do 0, wszystkie ptaki ustawią się w jednej linii.

> ✅ Przejdź do karty **Kod** i sprawdź, gdzie w kodzie zaimplementowano trzy reguły lotu stadnego: (wyrównanie kierunku, spójność i unikanie kolizji) . Zwróć uwagę, że odwołujemy się wyłącznie do agentów znajdujących się w polu widzenia.

### Inne modele do wypróbowania

Możesz poeksperymentować z kilkoma innymi ciekawymi modelami:

* **Sztuka &rightarrow; Fajerwerki** pokazuje, jak fajerwerki można uznać za zbiorowe zachowanie pojedynczych strumieni iskier
* **Nauki społeczne &rightarrow; Ruch drogowy — podstawy** oraz **Nauki społeczne &rightarrow; Ruch drogowy — siatka** przedstawiają modele ruchu miejskiego na siatce 1D i 2D, z sygnalizacją świetlną lub bez niej. Każdy samochód w symulacji stosuje następujące reguły:
   - Jeśli przestrzeń przed nim jest wolna — przyspiesza (do określonej prędkości maksymalnej)
   - Jeśli zauważy przeszkodę przed sobą — hamuje (; można też ustawić odległość, z której kierowca widzi)
* **Nauki społeczne &rightarrow; Przyjęcie** pokazuje, jak ludzie grupują się podczas przyjęcia koktajlowego. Możesz znaleźć kombinację parametrów, która najszybciej zwiększa szczęście grupy.

Jak widać na tych przykładach, symulacje wieloagentowe mogą być bardzo przydatnym sposobem na zrozumienie zachowania złożonego systemu złożonego z jednostek kierujących się taką samą lub podobną logiką. Można ich również używać do sterowania wirtualnymi agentami, takimi jak [postacie niezależne](https://en.wikipedia.org/wiki/NPC) w grach komputerowych lub agenci w animowanych światach 3D.

## Agenty deliberatywne

Opisani powyżej agenci są bardzo prości — reagują na zmiany w środowisku, stosując pewien algorytm. Są to zatem agenty **reaktywne**. . Czasami jednak agenci potrafią rozumować i planować swoje działania; wtedy nazywamy ich agentami **deliberatywnymi**.

Hipotetycznym przykładem jest osobisty agent, któremu zlecono zaplanowanie podróży. Mógłby skontaktować się z innymi agentami, z których usług może korzystać, takimi jak agenci linii lotniczych i hoteli, aby znaleźć dostępne loty i ceny hoteli oraz spróbować wynegocjować korzystną cenę. Zanim cokolwiek zarezerwuje lub opłaci, powinien przedstawić plan właścicielowi i zaczekać na jego wyraźną zgodę. Dostęp agenta i jego działania powinny być ograniczone do tego, czego wymaga zadanie.

Aby to zrobić, agenci muszą **się komunikować**. . Skuteczna komunikacja wymaga:

* pewnych **standardowych języków wymiany wiedzy**, takich jak [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) oraz [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Języki te opracowano w oparciu o [teorię aktów mowy](https://en.wikipedia.org/wiki/Speech_act).
* Języki te powinny również obejmować pewne **protokoły negocjacyjne**, oparte na różnych **typach aukcji**.
* wspólną **ontologię** do wykorzystania, aby agenci odnosili się do tych samych pojęć i znali ich znaczenie
* sposób na **odkrywanie** możliwości różnych agentów, również w oparciu o pewien rodzaj ontologii

Agenty deliberatywne są znacznie bardziej złożone niż reaktywne, ponieważ nie tylko reagują na zmiany w środowisku, lecz powinny także potrafić *inicjować* działania. Jedną z proponowanych architektur agentów deliberatywnych jest tak zwany model przekonań, pragnień i intencji (BDI) agenta:

* **Przekonania** tworzą zbiór wiedzy o środowisku agenta. Można je uporządkować w bazie wiedzy lub zbiorze reguł, które agent może zastosować w konkretnej sytuacji w środowisku.
* **Pragnienia** określają, co agent chce zrobić, czyli jego cele. Na przykład celem opisanego wyżej agenta osobistego jest zaplanowanie podróży, którą zaakceptuje jego właściciel, a celem agenta hotelowego — maksymalizacja zysku.
* **Intencje** to konkretne działania, które agent planuje podjąć, aby osiągnąć swoje cele. Działania zazwyczaj zmieniają środowisko i powodują komunikację z innymi agentami.

Istnieją platformy do tworzenia systemów wieloagentowych, takie jak [JADE](https://jade.tilab.com/). [Ten artykuł](https://arxiv.org/pdf/2007.08961) zawiera przegląd platform wieloagentowych, krótką historię systemów wieloagentowych oraz omówienie ich różnych zastosowań.

## Podsumowanie

Systemy wieloagentowe mogą przyjmować bardzo różne formy i być wykorzystywane w wielu zastosowaniach. 
Wszystkie koncentrują się na prostszym zachowaniu pojedynczego agenta, a bardziej złożone zachowanie całego systemu osiągają dzięki **efektowi synergii**.

## 🚀 Wyzwanie

Przenieś tę lekcję do rzeczywistości i spróbuj opracować koncepcję systemu wieloagentowego, który rozwiąże jakiś problem. Co na przykład musiałby robić taki system, aby zoptymalizować trasę autobusu szkolnego? Jak mógłby działać w piekarni?

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Powtórka i samodzielna nauka

Zapoznaj się z wykorzystaniem tego typu systemów w przemyśle. Wybierz dziedzinę, na przykład produkcję lub branżę gier wideo, i sprawdź, jak systemy wieloagentowe mogą pomóc rozwiązać specyficzne problemy.

## [Zadanie z NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->