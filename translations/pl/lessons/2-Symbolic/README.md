# Reprezentacja wiedzy i systemy ekspertowe

![Podsumowanie treści dotyczących symbolicznej AI](../../../../translated_images/pl/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote autorstwa [Tomomi Imury](https://twitter.com/girlie_mac)

Poszukiwanie sztucznej inteligencji opiera się na dążeniu do zdobycia wiedzy, aby rozumieć świat podobnie jak ludzie. Jak jednak można to osiągnąć?

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/3)

We wczesnych latach rozwoju AI popularne było podejście odgórne do tworzenia inteligentnych systemów (omówione w poprzedniej lekcji) Polegało ono na wydobyciu wiedzy od ludzi i zapisaniu jej w formie czytelnej maszynowo, a następnie wykorzystaniu jej do automatycznego rozwiązywania problemów. Podejście to opierało się na dwóch głównych założeniach:

* Reprezentacja wiedzy
* Wnioskowanie

## Reprezentacja wiedzy

Jednym z ważnych pojęć w symbolicznej AI jest **wiedza**. Ważne jest odróżnienie wiedzy od *informacji* lub *danych*. Można na przykład powiedzieć, że książki zawierają wiedzę, ponieważ można je studiować i zostać ekspertem. Jednak to, co zawierają książki, nazywa się w rzeczywistości *danymi*, a czytając książki i włączając te dane do naszego modelu świata, przekształcamy je w wiedzę.

> ✅ **Wiedza** to coś, co znajduje się w naszych głowach i odzwierciedla nasze rozumienie świata. Jest zdobywana w aktywnym procesie **uczenia się** , który włącza otrzymywane przez nas informacje do naszego aktywnego modelu świata.

Najczęściej nie definiujemy ściśle wiedzy, lecz łączymy ją z innymi pokrewnymi pojęciami za pomocą [piramidy DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Obejmuje ona następujące pojęcia:

* **Dane** to coś, co jest reprezentowane na nośnikach fizycznych, na przykład jako tekst pisany lub słowa mówione. Dane istnieją niezależnie od ludzi i mogą być przekazywane między nimi.
* **Informacja** to sposób, w jaki interpretujemy dane w naszych głowach. Na przykład, gdy słyszymy słowo *komputer*, , wiemy mniej więcej, co ono oznacza.
* **Wiedza** to informacje włączone do naszego modelu świata. Na przykład, gdy dowiemy się, czym jest komputer, zaczynamy mieć pewne wyobrażenie o tym, jak działa, ile kosztuje i do czego można go używać. Ta sieć powiązanych ze sobą pojęć tworzy naszą wiedzę.
* **Mądrość** to kolejny poziom naszego rozumienia świata, który odzwierciedla *metawiedzę*, , np. pewne pojęcie o tym, jak i kiedy należy wykorzystywać wiedzę.

<img src="../../../../translated_images/pl/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Obraz [z Wikipedii](https://commons.wikimedia.org/w/index.php?curid=37705247), autor: Longlivetheux – praca własna, CC BY-SA 4.0*

Zatem problem **reprezentacji wiedzy** polega na znalezieniu skutecznego sposobu przedstawienia wiedzy w komputerze w postaci danych, tak aby można ją było automatycznie wykorzystać. Można to przedstawić jako kontinuum:

![Kontinuum reprezentacji wiedzy](../../../../translated_images/pl/knowledge-spectrum.b60df631852c0217.webp)

> Obraz autorstwa [Dmitrija Soshnikova](http://soshnikov.com)

* Po lewej stronie znajdują się bardzo proste typy reprezentacji wiedzy, które komputery mogą skutecznie wykorzystywać. Najprostszą z nich jest reprezentacja algorytmiczna, w której wiedza jest zapisana jako program komputerowy. Nie jest to jednak najlepszy sposób reprezentowania wiedzy, ponieważ jest mało elastyczny. Wiedza w naszych głowach często nie ma postaci algorytmicznej.
* Po prawej stronie znajdują się reprezentacje takie jak tekst w języku naturalnym. Są one najpotężniejsze, ale nie można ich używać do automatycznego wnioskowania.

> ✅ Zastanów się przez chwilę, jak reprezentujesz wiedzę w swojej głowie i przekształcasz ją w notatki. Czy istnieje jakiś format, który pomaga ci ją zapamiętywać?

## Klasyfikacja komputerowych reprezentacji wiedzy

Różne metody komputerowej reprezentacji wiedzy możemy podzielić na następujące kategorie:

* **Reprezentacje sieciowe** opierają się na fakcie, że w naszych głowach istnieje sieć powiązanych ze sobą pojęć. Możemy spróbować odtworzyć takie sieci w komputerze w postaci grafu, czyli tak zwanej **sieci semantycznej**.

1. **trójki obiekt–atrybut–wartość** lub **pary atrybut–wartość**. Ponieważ graf można przedstawić w komputerze jako listę węzłów i krawędzi, sieć semantyczną możemy zapisać jako listę trójek zawierających obiekty, atrybuty i wartości. Na przykład utwórzmy następujące trójki dotyczące języków programowania:

Obiekt | Atrybut | Wartość
-------|-----------|------
Python | jest | językiem o typowaniu dynamicznym
Python | został stworzony przez | Guido van Rossuma
Python | składnia bloków | wcięcia
język o typowaniu dynamicznym | wiąże | typy z wartościami w czasie wykonywania

> ✅ Zastanów się, jak można wykorzystać trójki do reprezentowania innych rodzajów wiedzy.

2. **Reprezentacje hierarchiczne** podkreślają fakt, że często tworzymy w głowach hierarchię obiektów. Na przykład wiemy, że kanarek jest ptakiem, a wszystkie ptaki mają skrzydła. Mamy też pewne wyobrażenie o tym, jakiego koloru zwykle jest kanarek i z jaką prędkością lata.

   - **Reprezentacja ramowa** opiera się na przedstawieniu każdego obiektu lub klasy obiektów jako **ramy** zawierającej **pola**. Pola mogą mieć możliwe wartości domyślne, ograniczenia wartości lub zapisane procedury, które można wywołać, aby uzyskać wartość pola. Wszystkie ramy tworzą hierarchię podobną do hierarchii obiektów w językach programowania obiektowego.
   - **Scenariusze** to szczególny rodzaj ram reprezentujących złożone sytuacje, które mogą rozwijać się w czasie.

**Python**

Pole | Wartość | Wartość domyślna | Zakres |
-----|-------|---------------|----------|
Nazwa | Python | | |
Jest rodzajem | języka o typowaniu dynamicznym | | |
Wielkość liter w nazwach zmiennych | | CamelCase | |
Długość programu | | | 5–5000 wierszy |
Składnia bloków | Wcięcia | | |

3. **Reprezentacje proceduralne** opierają się na przedstawieniu wiedzy jako listy działań, które można wykonać po wystąpieniu określonego warunku.
   - Reguły produkcyjne to instrukcje „jeśli–to”, które pozwalają nam wyciągać wnioski. Przykładowa reguła mogłaby brzmieć: **JEŚLI** zwierzę ma pióra **TO** zaklasyfikuj je jako ptaka. Reguły stosowane w rzeczywistych sytuacjach mają zwykle wyjątki, dlatego eksperci muszą je sprawdzić, zanim system zacznie na nich polegać.
   - Algorytmy można uznać za inną formę reprezentacji proceduralnej, choć w systemach opartych na wiedzy prawie nigdy nie są używane bezpośrednio.

4. **Logika** została pierwotnie zaproponowana przez Arystotelesa jako sposób reprezentowania uniwersalnej wiedzy ludzkiej.
   - Logika predykatów jako teoria matematyczna jest zbyt bogata, by można ją było obliczeniowo wykorzystać, dlatego zwykle stosuje się jej podzbiór, na przykład klauzule Horna używane w Prologu.
   - Logika opisowa to rodzina systemów logicznych służących do reprezentowania i wnioskowania o hierarchiach obiektów oraz rozproszonych reprezentacjach wiedzy, takich jak *semantyczna sieć WWW*.

## Systemy ekspertowe

Jednym z wczesnych sukcesów symbolicznej AI były tak zwane **systemy ekspertowe** – systemy komputerowe zaprojektowane tak, aby działać jak ekspert w ograniczonej dziedzinie problemowej. Opierały się na **bazie wiedzy** pozyskanej od jednego lub większej liczby ekspertów, i zawierały **silnik wnioskowania** który przeprowadzał na jej podstawie wnioskowanie.

![Architektura człowieka](../../../../translated_images/pl/arch-human.5d4d35f1bba3ab1c.webp) | ![System oparty na wiedzy](../../../../translated_images/pl/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Uproszczona struktura ludzkiego układu nerwowego | Architektura systemu opartego na wiedzy

Systemy ekspertowe są zbudowane na wzór ludzkiego systemu rozumowania, który obejmuje **pamięć krótkotrwałą** oraz **pamięć długotrwałą**. Podobnie w systemach opartych na wiedzy wyróżniamy następujące składniki:

* **Pamięć problemu**: zawiera wiedzę o aktualnie rozwiązywanym problemie, np. temperaturę lub ciśnienie krwi pacjenta, informację o tym, czy ma stan zapalny itd. Wiedzę tę nazywa się również **wiedzą statyczną**, ponieważ zawiera migawkę tego, co obecnie wiemy o problemie, czyli tak zwany *stan problemu*.
* **Baza wiedzy**: reprezentuje długoterminową wiedzę o danej dziedzinie problemowej. Jest ona ręcznie pozyskiwana od ekspertów i nie zmienia się między konsultacjami. Ponieważ pozwala przechodzić z jednego stanu problemu do drugiego, nazywa się ją również **wiedzą dynamiczną**.
* **Silnik wnioskowania**: koordynuje cały proces przeszukiwania przestrzeni stanów problemu, zadając w razie potrzeby pytania użytkownikowi. Odpowiada również za znajdowanie reguł właściwych dla każdego stanu.

Jako przykład rozważmy następujący system ekspertowy, który określa zwierzę na podstawie jego cech fizycznych:

![Drzewo AND-OR](../../../../translated_images/pl/AND-OR-Tree.5592d2c70187f283.webp)

> Obraz autorstwa [Dmitrija Soshnikova](http://soshnikov.com)

Ten diagram nazywa się **drzewem AND-OR**, i stanowi graficzną reprezentację zbioru reguł produkcyjnych. Narysowanie drzewa jest przydatne na początku pozyskiwania wiedzy od eksperta. Do przedstawienia wiedzy w komputerze wygodniej jest użyć reguł:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Można zauważyć, że każdy warunek po lewej stronie reguły i działanie to w istocie trójki obiekt–atrybut–wartość (OAV) . **Pamięć robocza** zawiera zbiór trójek OAV odpowiadających aktualnie rozwiązywanemu problemowi. Silnik **reguł** wyszukuje reguły, których warunek jest spełniony, i stosuje je, dodając kolejną trójkę do pamięci roboczej.

> ✅ Narysuj własne drzewo AND-OR na wybrany temat!

### Wnioskowanie w przód i wstecz

Opisany powyżej proces nazywa się **wnioskowaniem w przód**. . Rozpoczyna się od danych początkowych dotyczących problemu, dostępnych w pamięci roboczej, a następnie wykonuje następującą pętlę wnioskowania:

1. Jeśli atrybut docelowy znajduje się w pamięci roboczej, zakończ i podaj wynik
2. Znajdź wszystkie reguły, których warunek jest obecnie spełniony – utwórz **zbiór konfliktowy** reguł.
3. Przeprowadź **rozstrzyganie konfliktów** – wybierz jedną regułę, która zostanie wykonana w tym kroku. Istnieją różne strategie rozstrzygania konfliktów:
   - Wybierz pierwszą pasującą regułę z bazy wiedzy
   - Wybierz losową regułę
   - Wybierz regułę *bardziej szczegółową* , czyli taką, która spełnia najwięcej warunków po „lewej stronie” (LHS)
4. Zastosuj wybraną regułę i dodaj nowy fragment wiedzy do stanu problemu
5. Powtórz od kroku 1.

Czasami jednak możemy chcieć rozpocząć bez żadnej wiedzy o problemie i zadawać pytania, które pomogą nam dojść do wniosku. Na przykład podczas diagnozy medycznej zwykle nie wykonujemy wszystkich badań z wyprzedzeniem, zanim zaczniemy diagnozować pacjenta. Wolimy raczej przeprowadzać badania wtedy, gdy trzeba podjąć decyzję.

Proces ten można zamodelować za pomocą **wnioskowania wstecz**. Jest ono kierowane przez **cel** – wartość atrybutu, którą chcemy znaleźć:

1. Wybierz wszystkie reguły, które mogą dostarczyć wartość celu (czyli takie, w których cel znajduje się po stronie RHS („po prawej stronie”)) – to zbiór konfliktowy
1. Jeśli dla tego atrybutu nie ma żadnych reguł albo istnieje reguła mówiąca, że należy zapytać użytkownika o wartość, zadaj mu pytanie; w przeciwnym razie:
1. Użyj strategii rozstrzygania konfliktów, aby wybrać regułę, którą wykorzystamy jako *hipotezę* – spróbujemy ją udowodnić
1. Powtarzaj ten proces dla wszystkich atrybutów po stronie LHS reguły, próbując udowodnić je jako cele
1. Jeśli proces nie powiedzie się w którymkolwiek momencie, użyj innej reguły z kroku 3.

> ✅ W jakich sytuacjach wnioskowanie w przód jest bardziej odpowiednie? A w jakich wnioskowanie wstecz?

### Implementacja systemów ekspertowych

Systemy ekspertowe można zaimplementować przy użyciu różnych narzędzi:

* Programując je bezpośrednio w języku programowania wysokiego poziomu. Nie jest to najlepszy pomysł, ponieważ główną zaletą systemu opartego na wiedzy jest oddzielenie wiedzy od wnioskowania, a ekspert z danej dziedziny powinien potencjalnie móc zapisywać reguły bez rozumienia szczegółów procesu wnioskowania
* Używając **szkieletu systemu ekspertowego**, , czyli systemu zaprojektowanego specjalnie do uzupełniania wiedzą za pomocą języka reprezentacji wiedzy.

## ✍️ Ćwiczenie: wnioskowanie o zwierzętach

Zobacz [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) , aby poznać przykład implementacji systemu ekspertowego wykorzystującego wnioskowanie w przód i wstecz.

> **Uwaga**: Ten przykład jest dość prosty i ma jedynie pokazać, jak wygląda system ekspertowy. Gdy zaczniesz tworzyć taki system, zauważysz jego *inteligentne* zachowanie dopiero po osiągnięciu pewnej liczby reguł, około 200 lub więcej. W pewnym momencie reguły stają się zbyt złożone, by pamiętać je wszystkie, i wtedy możesz zacząć się zastanawiać, dlaczego system podejmuje określone decyzje. Ważną cechą systemów opartych na wiedzy jest jednak to, że zawsze możesz *wyjaśnić* dokładnie, w jaki sposób podjęto każdą z tych decyzji.

## Ontologie i semantyczna sieć WWW

Pod koniec XX wieku pojawiła się inicjatywa wykorzystania reprezentacji wiedzy do opisywania zasobów internetowych, tak aby można było znajdować zasoby odpowiadające bardzo szczegółowym zapytaniom. Inicjatywę tę nazwano **semantyczną siecią WWW**, i oparto na kilku koncepcjach:

- Specjalna reprezentacja wiedzy oparta na **[logikach opisowych](https://en.wikipedia.org/wiki/Description_logic)** (DL). Jest podobna do reprezentacji ramowej, ponieważ tworzy hierarchię obiektów z właściwościami, ale ma formalną semantykę logiczną i umożliwia wnioskowanie. Istnieje cała rodzina logik opisowych, które zapewniają równowagę między ekspresywnością a złożonością obliczeniową wnioskowania.
- Rozproszona reprezentacja wiedzy, w której wszystkie pojęcia są przedstawione za pomocą globalnego identyfikatora zwanego IRI, co umożliwia tworzenie hierarchii wiedzy obejmujących cały Internet.
- Rodzina standardów opisu wiedzy: RDF (Ramy opisu zasobów), RDFS (Schemat RDF), oraz OWL (Język ontologii sieciowych). RDF można zapisywać w kilku formatach tekstowych, takich jak Turtle i RDF/XML, więc nie jest ograniczony do XML.

Podstawowym pojęciem w sieci semantycznej jest pojęcie **ontologii**. Oznacza ono jawny opis dziedziny problemowej za pomocą formalnej reprezentacji wiedzy. Najprostsza ontologia może być po prostu hierarchią obiektów z danej dziedziny problemowej, natomiast bardziej złożone ontologie obejmują reguły, których można używać do wnioskowania.

RDF przechowuje każdy fakt jako **trójkę**: podmiot, predykat, obiekt. Podmioty i predykaty są zwykle identyfikowane za pomocą IRI, które przypominają adresy internetowe. Obiekt może być IRI lub zwykłą wartością, na przykład datą. Oto przykładowe trójki określające datę utworzenia i twórcę:

<img src="../../../../translated_images/pl/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identyfikator `example.com` daty utworzenia ma charakter przykładowy, a nie jest terminem standaryzowanym. Identyfikator twórcy to termin ze słownika Dublin Core.

Trójki RDF przypominają omawiane wcześniej w tej lekcji trójki obiekt-atrybut-wartość, ale mają inne nazwy. Podmiot RDF pełni rolę wcześniejszego obiektu, predykat — atrybutu, a obiekt RDF — wartości.

W bardziej złożonym przypadku, jeśli chcemy zdefiniować listę twórców, możemy użyć struktur danych zdefiniowanych w RDF.

<img src="../../../../translated_images/pl/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Powyższe diagramy: [Dmitry Soshnikov](http://soshnikov.com)

Postęp w budowie sieci semantycznej został w pewnym stopniu spowolniony przez sukces wyszukiwarek i technik przetwarzania języka naturalnego, które pozwalają wydobywać dane strukturalne z tekstu. Mimo to w niektórych obszarach nadal podejmuje się znaczące wysiłki na rzecz utrzymywania ontologii i baz wiedzy. Warto wspomnieć o kilku projektach:

* [WikiData](https://wikidata.org/) to zbiór baz wiedzy czytelnych maszynowo, powiązanych z Wikipedią. Większość danych pozyskuje się z Wikipedii *infoboksy*, — fragmenty uporządkowanej treści na stronach Wikipedii. Możesz [odpytywać](https://query.wikidata.org/) Wikidane w języku SPARQL, specjalnym języku zapytań dla sieci semantycznej. Oto przykładowe zapytanie wyświetlające najpopularniejsze kolory oczu wśród ludzi:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) to kolejna inicjatywa podobna do WikiData.

> ✅ Jeśli chcesz poeksperymentować z tworzeniem własnych ontologii lub otwieraniem istniejących, dostępny jest świetny, wizualny edytor ontologii o nazwie [Protégé](https://protege.stanford.edu/). Pobierz go lub użyj w przeglądarce.

<img src="../../../../translated_images/pl/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Edytor Web Protégé z otwartą ontologią rodziny Romanowów. Zrzut ekranu: Dmitry Soshnikov*

## ✍️ Ćwiczenie: ontologia rodziny


Zobacz [notatnik z ontologią rodziny](FamilyOntology.ipynb) zawierający przykład wykorzystania technik sieci semantycznej do wnioskowania o relacjach rodzinnych. Weźmiemy drzewo genealogiczne zapisane w popularnym formacie GEDCOM oraz ontologię relacji rodzinnych i zbudujemy graf wszystkich relacji rodzinnych dla podanego zbioru osób.

## Graf pojęć Microsoftu

W większości przypadków ontologie są starannie tworzone ręcznie. Można je jednak również **wydobywać** z nieustrukturyzowanych danych, na przykład z tekstów w języku naturalnym.

Jedną z takich prób podjęła firma Microsoft Research, czego wynikiem był [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (projekt badawczy Probase).

To duży zbiór jednostek pogrupowanych z wykorzystaniem relacji `is-a` dziedziczenia. Pozwala odpowiadać na pytania takie jak „Czym jest Microsoft?” — na przykład: „firmą z prawdopodobieństwem 0,87 i marką z prawdopodobieństwem 0,75”.

W ramach pierwotnego projektu udostępniono również plik tekstowy z parami jednostek do pobrania. W poniższym ćwiczeniu użyjemy ConceptNet zamiast pierwotnego API Microsoft Concept Graph.

## ✍️ Ćwiczenie: graf pojęć

Wypróbuj [notatnik z grafem pojęć](MSConceptGraph.ipynb) i sprawdź, jak relacje ConceptNet mogą pomóc w grupowaniu artykułów prasowych w kilka kategorii.

## Podsumowanie

Obecnie AI często uważa się za synonim *uczenia maszynowego* lub *sieci neuronowych*. Jednak człowiek potrafi również jawnie wnioskować, a sieci neuronowe obecnie sobie z tym nie radzą. W rzeczywistych projektach jawne wnioskowanie nadal stosuje się do zadań wymagających wyjaśnień lub możliwości kontrolowanej modyfikacji działania systemu.

## 🚀 Wyzwanie

W notatniku Ontologia rodziny, powiązanym z tą lekcją, możesz poeksperymentować z innymi relacjami rodzinnymi. Spróbuj odkryć nowe powiązania między osobami z drzewa genealogicznego.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Powtórka i samodzielna nauka

Poszukaj w internecie dziedzin, w których ludzie próbowali kwantyfikować i kodyfikować wiedzę. Przyjrzyj się taksonomii Blooma, a następnie cofnij się w historii, by poznać próby zrozumienia świata przez ludzi. Zapoznaj się z pracami Linneusza nad stworzeniem taksonomii organizmów oraz zobacz, jak Dmitrij Mendelejew opracował sposób opisywania i grupowania pierwiastków chemicznych. Jakie inne ciekawe przykłady możesz znaleźć?

**Zadanie**: [Zbuduj ontologię](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->