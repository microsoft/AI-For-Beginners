# Einführung in neuronale Netze. Mehrschichtiges Perzeptron

Im vorherigen Abschnitt hast du das einfachste Modell eines neuronalen Netzes kennengelernt – das einschichtige Perzeptron, ein lineares Modell zur Klassifizierung in zwei Klassen.

In diesem Abschnitt erweitern wir dieses Modell zu einem flexibleren Framework, mit dem wir Folgendes erreichen können:

* durchführen **Mehrklassenklassifizierung** zusätzlich zur Klassifizierung in zwei Klassen
* lösen **Regressionsprobleme** zusätzlich zur Klassifizierung
* Klassen trennen, die nicht linear separierbar sind

Außerdem entwickeln wir unser eigenes modulares Framework in Python, mit dem wir verschiedene Architekturen neuronaler Netze erstellen können.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisierung des maschinellen Lernens

Beginnen wir mit der Formalisierung des Problems des maschinellen Lernens. Angenommen, wir haben einen Trainingsdatensatz **X** mit den Labels **Y**, und müssen ein Modell erstellen *f* das möglichst genaue Vorhersagen trifft. Die Qualität der Vorhersagen wird anhand der **Verlustfunktion** &lagran;. Häufig werden die folgenden Verlustfunktionen verwendet:

* Für ein Regressionsproblem, bei dem wir eine Zahl vorhersagen müssen, können wir den **absoluten Fehler** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|oder den **quadrierten Fehler** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Für die Klassifizierung verwenden wir den **0-1-Verlust** (der im Wesentlichen dasselbe ist wie die **Genauigkeit** des Modells)oder den **logistischen Verlust**.

Beim einschichtigen Perzeptron war die Funktion *f* als lineare Funktion definiert *f(x)=wx+b* (Dabei *w* die Gewichtsmatrix ist, *x* der Vektor der Eingabemerkmale ist und *b* der Biasvektor ist). Bei verschiedenen Architekturen neuronaler Netze kann diese Funktion eine komplexere Form annehmen.

> Bei Klassifizierungsaufgaben ist es oft wünschenswert, Wahrscheinlichkeiten für die jeweiligen Klassen als Netzwerkausgabe zu erhalten. Um beliebige Zahlen in Wahrscheinlichkeiten umzuwandeln (z. B. um die Ausgabe zu normalisieren)verwenden wir häufig die **Softmax-** Funktion &sigma;, und die Funktion *f* wird zu *f(x)=&sigma;(wx+b)*

In der Definition von *f* oben *w* und *b* werden **Parameter** &theta;=⟨*w,b*⟩. Mit dem Datensatz ⟨**X**,**Y**⟩, können wir den Gesamtfehler über den gesamten Datensatz als Funktion der Parameter berechnen &theta;.

> ✅ **Ziel des Trainings eines neuronalen Netzes ist es, den Fehler durch Variieren der Parameter zu minimieren &theta;**

## Optimierung mit Gradientenabstieg

Es gibt ein bekanntes Verfahren zur Funktionsoptimierung namens **Gradientenabstieg**. Die Idee besteht darin, dass wir eine Ableitung berechnen können (die im mehrdimensionalen Fall als **Gradient**) der Verlustfunktion bezüglich der Parameter bezeichnet wird, und die Parameter so variieren, dass der Fehler abnimmt. Das lässt sich wie folgt formalisieren:

* Initialisiere die Parameter mit einigen zufälligen Werten w<sup>(0)</sup>, b<sup>(0)</sup>
* Wiederhole den folgenden Schritt viele Male:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Während des Trainings sollten die Optimierungsschritte unter Berücksichtigung des gesamten Datensatzes berechnet werden ((beachte, dass der Verlust als Summe über alle Trainingsbeispiele berechnet wird)). In der Praxis verwenden wir jedoch kleine Teile des Datensatzes, die **Minibatches**, genannt werden, und berechnen die Gradienten anhand einer Teilmenge der Daten. Da die Teilmenge jedes Mal zufällig ausgewählt wird, nennt man dieses Verfahren **stochastischen Gradientenabstieg** (SGD).

## Mehrschichtige Perzeptrons und Backpropagation

Wie wir oben gesehen haben, kann ein einschichtiges Netzwerk linear separierbare Klassen klassifizieren. Um ein leistungsfähigeres Modell zu erstellen, können wir mehrere Netzwerkschichten kombinieren. Mathematisch bedeutet das, dass die Funktion *f* eine komplexere Form hätte und in mehreren Schritten berechnet würde:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Dabei &alpha; ist **eine nichtlineare Aktivierungsfunktion**, &sigma; ist eine Softmax-Funktion, und die Parameter &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Der Gradientenabstiegsalgorithmus bliebe derselbe, aber die Berechnung der Gradienten wäre schwieriger. Mithilfe der Kettenregel können wir die Ableitungen wie folgt berechnen:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Die Kettenregel wird verwendet, um die Ableitungen der Verlustfunktion bezüglich der Parameter zu berechnen.

Beachte, dass der jeweils ganz linke Teil all dieser Ausdrücke gleich ist. Daher können wir die Ableitungen effizient ausgehend von der Verlustfunktion und rückwärts durch den Berechnungsgraphen berechnen. Deshalb wird das Verfahren zum Trainieren eines mehrschichtigen Perzeptrons **Backpropagation**, oder „Backprop“ genannt.

<img alt="compute graph" src="../../../../../translated_images/de/ComputeGraphGrad.4626252c0de03507.webp"/>

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Wir behandeln Backprop in unserem Notebook-Beispiel ausführlicher.  

## Fazit

In dieser Lektion haben wir unsere eigene Bibliothek für neuronale Netze erstellt und sie für eine einfache zweidimensionale Klassifizierungsaufgabe verwendet.

## 🚀 Herausforderung

Im begleitenden Notebook implementierst du dein eigenes Framework zum Erstellen und Trainieren mehrschichtiger Perzeptrons. Du kannst im Detail sehen, wie moderne neuronale Netze funktionieren.

Weiter zum [OwnFramework](OwnFramework.ipynb) Notebook und arbeite es durch.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Wiederholung und Selbststudium

Backpropagation ist ein gängiger Algorithmus in KI und ML, dessen genauere Untersuchung sich lohnt [genauer](https://wikipedia.org/wiki/Backpropagation)

## [Aufgabe](lab/README.md)

In diesem Lab sollst du das Framework, das du in dieser Lektion erstellt hast, verwenden, um die Klassifizierung handgeschriebener MNIST-Ziffern zu lösen.

* [Anleitung](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->