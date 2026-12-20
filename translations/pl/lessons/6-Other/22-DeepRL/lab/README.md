# Trenowanie Mountain Car, aby wydostał się z doliny

Zadanie laboratoryjne z programu nauczania [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Twoim celem jest wytrenowanie agenta RL do sterowania [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) w Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/pl/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Środowisko

Mountain Car to samochód uwięziony w dolinie. Celem jest dotarcie do flagi na prawym zboczu. Dostępne działania to przyspieszanie w lewo, przyspieszanie w prawo lub brak przyspieszania. Obserwacje obejmują położenie i prędkość. Za każdy krok przyznawana jest nagroda -1; epizod kończy się po osiągnięciu celu lub zostaje przerwany po upływie limitu czasu.

## Notatnik startowy

Rozpocznij laboratorium, otwierając [MountainCar.ipynb](MountainCar.ipynb)

## Co należy zrobić

Dostosuj kod CartPole z lekcji do środowiska Mountain Car. Gymnasium udostępnia wszystkim środowiskom ten sam interfejs, ale algorytm nadal musi być dopasowany do obserwacji, działań, nagród i warunków zakończenia danego środowiska. Mountain Car ma dwie obserwacje (położenie i prędkość) oraz trzy akcje, a jego nagrody różnią się od nagród w CartPole.

Po zakończeniu przetestuj wytrenowaną politykę w wielu osobnych epizodach i porównaj ją z losowym punktem odniesienia z notatnika. Zapisz użyte ziarna i ustawienia, aby inni mogli powtórzyć ten przebieg.

## Najważniejsze wnioski

Gymnasium udostępnia wszystkim środowiskom ten sam interfejs, więc wypróbowanie algorytmu RL w nowym środowisku jest często proste. Nadal musisz sprawdzić, czy algorytm pasuje do obserwacji, działań i nagród w danym środowisku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->