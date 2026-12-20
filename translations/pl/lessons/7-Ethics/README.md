# Etyczna i odpowiedzialna sztuczna inteligencja

Prawie ukończyłeś ten kurs i mam nadzieję, że teraz dobrze rozumiesz, iż sztuczna inteligencja opiera się na szeregu formalnych metod matematycznych, które pozwalają nam znajdować zależności w danych i trenować modele tak, by odtwarzały niektóre aspekty ludzkiego zachowania. Obecnie uważamy AI za bardzo potężne narzędzie do wydobywania wzorców z danych i wykorzystywania ich do rozwiązywania nowych problemów.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Jednak w science fiction często spotykamy historie, w których AI stanowi zagrożenie dla ludzkości. Zwykle opowiadają one o jakimś buncie AI, gdy sztuczna inteligencja postanawia wystąpić przeciwko ludziom. Sugeruje to, że AI ma jakieś emocje lub potrafi podejmować decyzje nieprzewidziane przez jej twórców.

Rzeczywiste zagrożenia są bardziej przyziemne. Wiele modeli omawianych w tym kursie wykorzystuje obliczenia numeryczne do uczenia się wzorców, podczas gdy inne systemy AI stosują reguły symboliczne. Każdy z tych rodzajów może wyrządzić szkody wskutek niewłaściwego użycia, błędów lub decyzji projektowych, nawet jeśli nikt nie zamierza nikomu zaszkodzić.

## Zasady odpowiedzialnej AI

Aby uniknąć przypadkowego lub celowego niewłaściwego wykorzystania AI, firma Microsoft określa ważne [zasady odpowiedzialnej AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Jest ich sześć:

* **Sprawiedliwość**: Systemy AI powinny traktować wszystkich ludzi sprawiedliwie. Model rekrutacyjny wytrenowany na podstawie wcześniejszych decyzji rekrutacyjnych może powielać wcześniejszą dyskryminację. Sprawdzaj dane treningowe oraz wyniki dla różnych grup ludzi i angażuj osoby, których dotyczą. Samo zrównoważenie danych nie sprawia, że system jest sprawiedliwy.
* **Niezawodność i bezpieczeństwo**: Systemy AI powinny działać niezawodnie i bezpiecznie. Modele popełniają błędy i mogą zachowywać się inaczej w przypadku danych odmiennych od tych, na których je testowano. Testuj model w środowisku, w którym będzie używany. Zastanów się, jak może zawieść, i dodaj zabezpieczenia odpowiednie do możliwych szkód. Wynik modelu nie zawsze odpowiada prawdopodobieństwu: model, który deklaruje „90% pewności”, może mieć rację rzadziej niż w 90% przypadków.
* **Prywatność i bezpieczeństwo**: Systemy AI powinny być bezpieczne i szanować prywatność. Model może zapamiętać fragmenty danych treningowych i później je ujawnić. Gromadź tylko te wrażliwe dane, których potrzebujesz, kontroluj, kto ma do nich dostęp, i oceniaj ryzyko na każdym etapie działania systemu. Wytrenowanie modelu na danych nie sprawia, że stają się one prywatne.
* **Inkluzywność**: Systemy AI powinny wzmacniać pozycję wszystkich ludzi i angażować ich bez względu na pochodzenie. Podczas projektowania i testowania systemu uwzględniaj osoby o różnych potrzebach i pochodzeniu, w tym osoby z niepełnosprawnościami. Sprawdź, czy system jest dostępny i dobrze działa w przypadku grup rzadko reprezentowanych w danych.
* **Przejrzystość**: Systemy AI powinny być zrozumiałe. Informuj ludzi, kiedy używana jest AI, do czego służy i jakie ma ograniczenia. Model interpretowalny to taki, którego decyzje ludzie potrafią wyjaśnić. To pomocne, ale samo w sobie nie dowodzi, że system jest bezpieczny lub sprawiedliwy.
* **Odpowiedzialność**: Ludzie powinni ponosić odpowiedzialność za systemy AI. Ustal, które osoby i organizacje odpowiadają za decyzje, monitorowanie i naprawianie problemów. Nadzór człowieka działa tylko wtedy, gdy osoby te mają uprawnienia do zakwestionowania lub skorygowania wyniku. Samo dodanie człowieka do procesu nie wystarczy.

## Narzędzia do tworzenia odpowiedzialnej AI

Firma Microsoft opracowała [zestaw narzędzi odpowiedzialnej AI](https://github.com/microsoft/responsible-ai-toolbox) , który zawiera następujące narzędzia:

* Panel interpretowalności (InterpretML)
* Panel sprawiedliwości (FairLearn)
* Panel analizy błędów
* Panel odpowiedzialnej AI, który obejmuje

   - EconML — narzędzie do analizy przyczynowej, koncentrujące się na pytaniach typu „co by było, gdyby”
   - DiCE — narzędzie do analizy kontrfaktycznej, które pozwala sprawdzić, które cechy należy zmienić, aby wpłynąć na decyzję modelu

Więcej informacji o etyce AI znajdziesz w [tej lekcji](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) w programie nauczania uczenia maszynowego, która zawiera zadania.

## Powtórka i samodzielna nauka

Ukończ ten [moduł Learn](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) , aby dowiedzieć się więcej o odpowiedzialnej AI.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->