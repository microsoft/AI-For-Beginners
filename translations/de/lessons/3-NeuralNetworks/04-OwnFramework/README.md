# Einführung in neuronale Netze. Mehrschichtiges Perzeptron

Im vorherigen Abschnitt haben Sie das einfachste neuronale Netzwerkmodell kennengelernt – das einschichtige Perzeptron, ein lineares Klassifikationsmodell für zwei Klassen.

In diesem Abschnitt erweitern wir dieses Modell zu einem flexibleren Rahmen, mit dem wir Folgendes können:

* durchführen **Mehrklassenklassifikation** zusätzlich zur Klassifikation in zwei Klassen
* lösen **Regressionsprobleme** zusätzlich zur Klassifikation
* Klassen trennen, die nicht linear separierbar sind

Außerdem entwickeln wir unser eigenes modulares Framework in Python, mit dem wir verschiedene neuronale Netzwerkarchitekturen erstellen können.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisierung des maschinellen Lernens

Beginnen wir mit der Formalisierung des Problems des maschinellen Lernens. Angenommen, wir haben einen Trainingsdatensatz **X** mit Labels **Y**, und müssen ein Modell *f* erstellen, das möglichst genaue Vorhersagen trifft. Die Qualität der Vorhersagen wird anhand der **Verlustfunktion** &lagran;gemessen. Häufig werden die folgenden Verlustfunktionen verwendet:

* Bei einem Regressionsproblem, bei dem eine Zahl vorhergesagt werden soll, können wir den **absoluten Fehler** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, oder den **quadrierten Fehler** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Bei der Klassifikation können wir den **0-1-Verlust**, messen, also den Anteil der falschen Vorhersagen. Bei einer gewöhnlichen Klassifikation mit genau einer Klasse pro Beispiel entspricht er 1 minus der Genauigkeit. Für das Training mit Gradientenabstieg wird häufig stattdessen eine differenzierbare Verlustfunktion wie **logistischer Verlust** verwendet.

Beim einschichtigen Perzeptron wurde die Funktion *f* als lineare Funktion definiert *f(x)=wx+b* (dabei *w* die Gewichtsmatrix ist, *x* der Vektor der Eingabemerkmale und *b* der Bias-Vektor ist). Bei anderen neuronalen Netzwerkarchitekturen kann diese Funktion eine komplexere Form annehmen.

> Bei Klassifikationsproblemen ist es oft wünschenswert, dass das Netzwerk Wahrscheinlichkeiten für die jeweiligen Klassen ausgibt. Um beliebige Zahlen in Wahrscheinlichkeiten umzuwandeln (z. B. um die Ausgabe zu normalisieren), verwenden wir häufig die **Softmax-** Funktion &sigma;, und die Funktion *f* wird zu *f(x)=&sigma;(wx+b)*

In der Definition von *f* oben *w* und *b* werden als **Parameter** &theta;=⟨*w,b*⟩. Für den Datensatz ⟨**X**,**Y**⟩, können wir den Gesamtfehler für den gesamten Datensatz als Funktion der Parameter berechnen &theta;.

> ✅ **Ziel des Trainings neuronaler Netze ist es, den Fehler durch Variieren der Parameter zu minimieren &theta;**

## Optimierung mit Gradientenabstieg

Es gibt ein bekanntes Verfahren zur Funktionsoptimierung namens **Gradientenabstieg**. Die Idee ist, dass wir eine Ableitung berechnen können (die im mehrdimensionalen Fall als **Gradient**) bezeichnet wird, und zwar die Ableitung der Verlustfunktion nach den Parametern. Anschließend variieren wir die Parameter so, dass der Fehler abnimmt. Dies lässt sich wie folgt formalisieren:

* Initialisiere die Parameter mit einigen zufälligen Werten für w<sup>(0)</sup>, b<sup>(0)</sup>
* Wiederhole den folgenden Schritt viele Male:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Während des Trainings sollten die Optimierungsschritte unter Berücksichtigung des gesamten Datensatzes berechnet werden (beachten Sie, dass der Verlust als Summe über alle Trainingsbeispiele berechnet wird). In der Praxis verwenden wir jedoch kleine Teilmengen des Datensatzes, sogenannte **Minibatches**, und berechnen die Gradienten anhand einer Teilmenge der Daten. Da jedes Mal zufällig eine Teilmenge ausgewählt wird, nennt man dieses Verfahren **stochastischen Gradientenabstieg** (SGD).

## Mehrschichtige Perzeptrons und Backpropagation

Wie wir oben gesehen haben, kann ein einschichtiges Netzwerk linear separierbare Klassen klassifizieren. Für ein leistungsfähigeres Modell können wir mehrere Netzwerkschichten kombinieren. Mathematisch bedeutet das, dass die Funktion *f* eine komplexere Form hätte und in mehreren Schritten berechnet würde:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Dabei &alpha; ist eine **nichtlineare Aktivierungsfunktion**, &sigma; ist eine Softmax-Funktion und die Parameter &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Der Gradientenabstiegsalgorithmus bleibt derselbe, aber die Berechnung der Gradienten wird schwieriger. Mithilfe der Kettenregel können wir die Ableitungen wie folgt berechnen:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Die Kettenregel wird verwendet, um die Ableitungen der Verlustfunktion nach den Parametern zu berechnen.

Beachten Sie, dass der ganz linke Teil all dieser Ausdrücke derselbe ist. Daher können wir die Ableitungen effizient berechnen, indem wir bei der Verlustfunktion beginnen und im Berechnungsgraphen rückwärts vorgehen. Diese Gradientenberechnung wird als **Backpropagation**, oder „Backprop“ bezeichnet; ein Optimierer wie der Gradientenabstieg verwendet anschließend die Gradienten, um die Parameter zu aktualisieren.

<img alt="compute graph" src="../../../../../translated_images/de/ComputeGraphGrad.4626252c0de03507.webp"/>

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

> ✅ In unserem Notebook-Beispiel behandeln wir Backpropagation ausführlicher.  

## Fazit

In dieser Lektion haben wir unsere eigene Bibliothek für neuronale Netze erstellt und sie für eine einfache zweidimensionale Klassifikationsaufgabe verwendet.

## 🚀 Herausforderung

Im zugehörigen Notebook implementieren Sie Ihr eigenes Framework zum Erstellen und Trainieren mehrschichtiger Perzeptrons. Dabei können Sie genau sehen, wie moderne neuronale Netze funktionieren.

Fahren Sie mit dem [OwnFramework](OwnFramework.ipynb) -Notebook fort und bearbeiten Sie die Aufgaben darin.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Wiederholung und Selbststudium

Backpropagation ist ein verbreiteter Algorithmus in KI und maschinellem Lernen und eine nähere Beschäftigung damit lohnt sich [ausführlicher](https://wikipedia.org/wiki/Backpropagation)

## [Aufgabe](lab/README.md)

In diesem Praktikum sollen Sie das Framework, das Sie in dieser Lektion erstellt haben, zur Klassifikation handgeschriebener Ziffern aus dem MNIST-Datensatz verwenden.

* [Anleitung](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->