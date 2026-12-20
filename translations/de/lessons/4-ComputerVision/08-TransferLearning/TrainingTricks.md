# Tricks für das Training von Deep Learning-Modellen

Je tiefer neuronale Netze werden, desto anspruchsvoller wird ihr Training. Ein großes Problem sind die sogenannten [verschwindenden Gradienten](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) oder [explodierenden Gradienten](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dieser Beitrag](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) gibt eine gute Einführung in diese Probleme.

Um tiefe Netze effizienter zu trainieren, gibt es einige Techniken, die sich einsetzen lassen.

## Werte in einem angemessenen Bereich halten

Um numerische Berechnungen stabiler zu machen, sollten wir sicherstellen, dass alle Werte innerhalb unseres neuronalen Netzes in einem angemessenen Größenbereich liegen, typischerweise [-1..1] oder [0..1]. Dies ist keine besonders strenge Anforderung, aber bei Gleitkommaberechnungen lassen sich Werte unterschiedlicher Größenordnungen nicht präzise gemeinsam verarbeiten. Wenn wir zum Beispiel 10<sup>-10</sup> und 10<sup>10</sup>addieren, erhalten wir wahrscheinlich 10<sup>10</sup>, da der kleinere Wert in dieselbe Größenordnung wie der größere „umgewandelt“ wird und dadurch die Mantisse verloren geht.

Die meisten Aktivierungsfunktionen weisen Nichtlinearitäten im Bereich [-1..1]auf, daher ist es sinnvoll, alle Eingabedaten auf den Bereich [-1..1] oder [0..1] zu skalieren.

## Initialisierung der Anfangsgewichte

Idealerweise sollen die Werte nach dem Durchlaufen der Netzwerkschichten im gleichen Bereich liegen. Daher ist es wichtig, die Gewichte so zu initialisieren, dass die Verteilung der Werte erhalten bleibt.

Normalverteilung **N(0,1)** ist keine gute Idee, denn wenn wir *n* Eingaben haben, beträgt die Standardabweichung der Ausgabe *&radic;n*, und die Werte verlassen wahrscheinlich den [0..1] Bereich.

Häufig werden die folgenden Initialisierungen verwendet:

 * Gleichverteilung -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** gewährleistet, dass bei Eingaben mit Mittelwert 0 und Standardabweichung 1 derselbe Mittelwert und dieselbe/Standardabweichung erhalten bleiben
 * **N(0,&radic;2/(n_in+n_out))** -- die sogenannte **Xavier-Initialisierung** (`glorot`), die dazu beiträgt, die Signale sowohl bei der Vorwärts- als auch bei der Rückwärtspropagierung im richtigen Bereich zu halten

## Batch-Normalisierung

Selbst bei einer geeigneten Gewichtsinitialisierung können die Gewichte während des Trainings beliebig groß oder klein werden und die Signale dadurch aus dem richtigen Bereich bringen. Wir können die Signale mithilfe einer der **Normalisierung** stechniken wieder in den richtigen Bereich bringen. Es gibt mehrere davon (Gewichtsnormierung, Schichtnormalisierung), am häufigsten wird jedoch die Batch-Normalisierung verwendet.

Die Idee der **Batch-Normalisierung** besteht darin, alle Werte innerhalb des Minibatches zu berücksichtigen und eine Normalisierung vorzunehmen (d. h. den Mittelwert abzuziehen und durch die Standardabweichung zu teilen) auf Grundlage dieser Werte. Sie wird als Netzwerkschicht implementiert, die diese Normalisierung nach Anwendung der Gewichte, aber vor der Aktivierungsfunktion durchführt. Dadurch sind eine höhere endgültige Genauigkeit und ein schnelleres Training zu erwarten.

Hier sind die [Originalarbeit](https://arxiv.org/pdf/1502.03167.pdf) zur Batch-Normalisierung, die [Erklärung auf Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)und [ein guter einführender Blogbeitrag](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (sowie der [auf Russisch](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** ist eine interessante Technik, bei der während des Trainings ein bestimmter Prozentsatz zufällig ausgewählter Neuronen entfernt wird. Sie wird ebenfalls als Schicht mit einem Parameter implementiert: dem (Anteil der zu entfernenden Neuronen, typischerweise 10–50 %). Während des Trainings setzt sie zufällige Elemente des Eingabevektors auf null, bevor dieser an die nächste Schicht weitergegeben wird.

Auch wenn das vielleicht seltsam klingt, können Sie die Wirkung von Dropout beim Training eines MNIST-Ziffernklassifikators in diesem [`Dropout.ipynb`](Dropout.ipynb) Notebook sehen. Es beschleunigt das Training und ermöglicht eine höhere Genauigkeit mit weniger Trainingsepochen.

Dieser Effekt lässt sich auf verschiedene Weise erklären:

 * Man kann es als zufälligen Störfaktor für das Modell betrachten, der die Optimierung aus lokalen Minima herausführt
 * Man kann es als *implizite Modellmittelung*, betrachten, denn während des Dropouts trainieren wir gewissermaßen leicht unterschiedliche Modelle

> *Manche sagen, dass sich ein betrunkener Mensch am nächsten Morgen besser an etwas erinnert, das er gelernt hat, als ein nüchterner, weil ein Gehirn mit einigen gestörten Neuronen sich besser anpasst, um die Bedeutung zu erfassen. Wir haben nie selbst überprüft, ob das stimmt oder nicht*

## Überanpassung verhindern

Einer der sehr wichtigen Aspekte des Deep Learning ist die Fähigkeit, [Überanpassung](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)zu verhindern. Auch wenn es verlockend sein mag, ein sehr leistungsfähiges neuronales Netzwerkmodell zu verwenden, sollten wir die Anzahl der Modellparameter stets an die Anzahl der Trainingsbeispiele anpassen.

> Vergewissern Sie sich, dass Sie das Konzept der [Überanpassung](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) verstehen, das wir zuvor eingeführt haben!

Es gibt mehrere Möglichkeiten, Überanpassung zu verhindern:

 * Frühes Beenden -- den Fehler auf dem Validierungssatz kontinuierlich überwachen und das Training beenden, sobald der Validierungsfehler steigt.
 * Expliziter Gewichtszerfall / Regularisierung -- der Verlustfunktion eine zusätzliche Strafe für hohe Absolutwerte der Gewichte hinzufügen, damit das Modell keine sehr instabilen Ergebnisse liefert
 * Modellmittelung -- mehrere Modelle trainieren und anschließend die Ergebnisse mitteln. Dadurch lässt sich die Varianz verringern.
 * Dropout (Implizite Modellmittelung)

## Optimierer / Trainingsalgorithmen

Ein weiterer wichtiger Aspekt des Trainings ist die Wahl eines guten Trainingsalgorithmus. Der klassische **Gradientenabstieg** ist zwar eine vernünftige Wahl, kann aber manchmal zu langsam sein oder andere Probleme verursachen.

Im Deep Learning verwenden wir den **stochastischen Gradientenabstieg** (SGD), bei dem der Gradientenabstieg auf zufällig aus dem Trainingssatz ausgewählte Minibatches angewendet wird. Die Gewichte werden anhand folgender Formel angepasst:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Impuls

Beim **Momentum-SGD**, behalten wir einen Teil des Gradienten aus vorherigen Schritten bei. Das ähnelt einer Bewegung mit Trägheit: Wir erhalten einen Stoß in eine andere Richtung, aber unsere Bahn ändert sich nicht sofort, sondern behält einen Teil der ursprünglichen Bewegung bei. Hier führen wir einen weiteren Vektor v ein, der die *Geschwindigkeit*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Hier gibt der Parameter &gamma; an, wie stark wir die Trägheit berücksichtigen: &gamma;=0 entspricht dem klassischen SGD; &gamma;=1 ist eine reine Bewegungsgleichung.

### Adam, Adagrad usw.

Da wir in jeder Schicht die Signale mit einer Matrix W<sub>i</sub>multiplizieren, kann der Gradient je nach ||W<sub>i</sub>||entweder abnehmen und sich 0 annähern oder unbegrenzt ansteigen. Darin besteht das Problem der explodierenden und/verschwindenden Gradienten.

Eine Lösung für dieses Problem besteht darin, in der Gleichung nur die Richtung des Gradienten zu verwenden und seinen absoluten Wert zu ignorieren, also

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), wobei ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Dieser Algorithmus heißt **Adagrad**. Weitere Algorithmen, die dieselbe Idee verwenden, sind: **RMSProp**, **Adam**

> **Adam** gilt für viele Anwendungen als sehr effizienter Algorithmus. Wenn Sie also nicht sicher sind, welchen Sie verwenden sollen, nehmen Sie Adam.

### Gradientenbeschneidung

Gradientenbeschneidung ist eine Erweiterung der obigen Idee. Wenn ||&nabla;&lagran;|| &le; &theta;, verwenden wir den ursprünglichen Gradienten bei der Gewichtsoptimierung; wenn ||&nabla;&lagran;|| > &theta; teilen wir den Gradienten durch seine Norm. Dabei ist &theta; ein Parameter; in den meisten Fällen können wir &theta;=1 oder &theta;=10.

### Absenkung der Lernrate

Der Trainingserfolg hängt oft vom Parameter der Lernrate &eta;ab. Es liegt nahe anzunehmen, dass größere Werte von &eta; zu schnellerem Training führen, was wir normalerweise zu Beginn des Trainings möchten, während kleinere Werte von &eta; uns eine Feinabstimmung des Netzwerks ermöglichen. Daher möchten wir in den meisten Fällen &eta; im Laufe des Trainings verringern.

Dies lässt sich erreichen, indem man &eta; mit einer Zahl multipliziert (z. B. 0,98) nach jeder Trainingsepoche oder durch Verwendung eines komplexeren **Lernratenplans**.

## Verschiedene Netzwerkarchitekturen

Die passende Netzwerkarchitektur für Ihr Problem auszuwählen, kann schwierig sein. Normalerweise würden wir eine Architektur wählen, die sich für unsere spezifische Aufgabe (oder eine ähnliche)bewährt hat. Hier ist ein [guter Überblick](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) über Netzwerkarchitekturen für Computer Vision.

> Es ist wichtig, eine Architektur auszuwählen, die für die Anzahl unserer Trainingsbeispiele leistungsfähig genug ist. Die Wahl eines zu leistungsfähigen Modells kann zu [Überanpassung](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

führen. Eine weitere gute Möglichkeit besteht darin, eine Architektur zu verwenden, die sich automatisch an die erforderliche Komplexität anpasst. Bis zu einem gewissen Grad sind die **ResNet-** Architektur und **Inception-** Architekturen selbstanpassend. [Weitere Informationen zu Architekturen für Computer Vision](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->