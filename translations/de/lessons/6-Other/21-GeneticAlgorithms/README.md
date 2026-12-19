# Genetische Algorithmen

## [Vorbereitungsquiz](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetische Algorithmen** (GA) basieren auf einem **evolutionären Ansatz** für KI, bei dem sich eine Population von Lösungskandidaten auf der Suche nach einer guten Lösung weiterentwickelt. Genetische Algorithmen garantieren kein optimales Ergebnis. Die Methode wurde 1975 vorgeschlagen von [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetische Algorithmen beruhen auf den folgenden Ideen:

* Gültige Lösungen des Problems können als **Gene**
* **Crossover** ermöglicht es uns, zwei Lösungen zu einer neuen gültigen Lösung zu kombinieren
* **Selektion** dient dazu, mithilfe einer bestimmten **Fitnessfunktion**
* **Mutationen** werden eingeführt, um die Optimierung zu destabilisieren und uns aus lokalen Minima herauszuholen

Wenn du einen genetischen Algorithmus implementieren möchtest, benötigst du Folgendes:

 * Eine Methode, um unsere Problemlösungen mithilfe von **Genen** g&in;&Gamma;
 * Auf der Menge der Gene &Gamma; müssen wir eine **Fitnessfunktion** fit: &Gamma;&rightarrow;**R**. Kleinere Funktionswerte entsprechen besseren Lösungen.
 * Um einen **Crossover** -Mechanismus zum Kombinieren zweier Gene zu einem neuen gültigen Gen zu definieren, crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Um einen **Mutations** mechanismus zu definieren, mutate: &Gamma;&rightarrow;&Gamma;.

In vielen Fällen sind Crossover und Mutation recht einfache Algorithmen, die Gene als numerische Folgen oder Bitvektoren bearbeiten.

Die konkrete Implementierung eines genetischen Algorithmus kann von Fall zu Fall variieren, aber die Gesamtstruktur sieht folgendermaßen aus:

1. Wähle eine Anfangspopulation G&subset;&Gamma;
2. Wähle zufällig eine der Operationen aus, die in diesem Schritt ausgeführt werden: Crossover oder Mutation
3. **Crossover**:
  * Wähle zufällig zwei Gene g<sub>1</sub>, g<sub>2</sub> &in; G
  * Berechne das Crossover g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Falls fit(g)<fit(g<sub>1</sub>) oder fit(g)<fit(g<sub>2</sub>) – ersetze das entsprechende Gen in der Population durch g.
4. **Mutation** – wähle ein zufälliges Gen g&in;G aus und ersetze es durch mutate(g)
5. Wiederhole ab Schritt 2, bis fit einen ausreichend kleinen Wert erreicht oder die maximale Anzahl von Schritten erreicht ist.

## Typische Aufgaben

Zu den Aufgaben, die typischerweise mit genetischen Algorithmen gelöst werden, gehören:

1. Zeitplanoptimierung
1. Optimale Verpackung
1. Optimales Zuschneiden
1. Beschleunigung der erschöpfenden Suche

## ✍️ Übungen: Genetische Algorithmen

Setze dein Lernen in den folgenden Notebooks fort:

Gehe zu [diesem Notebook](Genetic.ipynb) und sieh dir zwei Beispiele für den Einsatz genetischer Algorithmen an:

1. Gerechte Aufteilung eines Schatzes
1. Acht-Damen-Problem

## Fazit

Genetische Algorithmen werden zur Lösung vieler Probleme eingesetzt, darunter Logistik- und Suchprobleme. Das Gebiet ist von Forschung inspiriert, die Themen aus Psychologie und Informatik zusammengeführt hat. 

## 🚀 Herausforderung

„Genetische Algorithmen sind einfach zu implementieren, aber ihr Verhalten ist schwer zu verstehen.“ [Quelle](https://wikipedia.org/wiki/Genetic_algorithm) Recherchiere eine Implementierung eines genetischen Algorithmus, etwa zur Lösung eines Sudoku-Rätsels, und erkläre, wie sie funktioniert, in Form einer Skizze oder eines Ablaufdiagramms.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Wiederholung und Selbststudium

Sieh dir [dieses großartige Video](https://www.youtube.com/watch?v=qv6UVOQ0F44) darüber an, wie ein Computer mithilfe neuronaler Netze, die mit genetischen Algorithmen trainiert wurden, Super Mario spielen lernen kann. Mehr darüber, wie Computer solche Spiele spielen lernen, erfahren wir [im nächsten Abschnitt](../22-DeepRL/README.md).

## [Aufgabe: Diophantische Gleichung](Diophantine.ipynb)

Dein Ziel ist es, eine sogenannte **diophantische Gleichung** zu lösen – eine Gleichung mit ganzzahligen Wurzeln. Betrachte zum Beispiel die Gleichung a+2b+3c+4d=30. Du musst die ganzzahligen Wurzeln finden, die diese Gleichung erfüllen.

*Diese Aufgabe ist inspiriert von [diesem Beitrag](https://habr.com/post/128704/).*

Hinweise:

1. Du kannst die Wurzeln im Intervall [0;30]
1. Als Gen kannst du eine Liste der Wurzelwerte verwenden

Verwende [Diophantine.ipynb](Diophantine.ipynb) als Ausgangspunkt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->