# Einführung in neuronale Netze: Perzeptron

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Einer der ersten Versuche, etwas Ähnliches wie ein modernes neuronales Netz zu implementieren, wurde 1957 von Frank Rosenblatt am Cornell Aeronautical Laboratory unternommen. Es handelte sich um eine Hardware-Implementierung namens „Mark-1“, die primitive geometrische Figuren wie Dreiecke, Quadrate und Kreise erkennen sollte.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/de/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/de/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Bilder [von Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Ein Eingabebild wurde durch ein Fotodiodenfeld mit 20 × 20 Zellen dargestellt. Das neuronale Netz hatte daher 400 Eingaben und eine binäre Ausgabe. Ein einfaches Netzwerk enthielt ein Neuron, auch als **Schwellwert-Logikeinheit**. bezeichnet. Die Gewichte des neuronalen Netzes wirkten wie Potentiometer, die während der Trainingsphase manuell eingestellt werden mussten.

> ✅ Ein Potentiometer ist ein Gerät, mit dem der Benutzer den Widerstand eines Stromkreises einstellen kann.

> Die New York Times schrieb damals über das Perzeptron: *den Embryo eines elektronischen Computers, der [the Navy] hoffentlich gehen, sprechen, sehen, schreiben, sich selbst reproduzieren und sich seiner Existenz bewusst sein können wird.*

## Perzeptron-Modell

Nehmen wir an, unser Modell hat N Merkmale. In diesem Fall wäre der Eingabevektor ein Vektor der Größe N. Ein Perzeptron ist ein **binäres Klassifikations** modell, d. h. es kann zwischen zwei Klassen von Eingabedaten unterscheiden. Wir nehmen an, dass die Ausgabe unseres Perzeptrons für jeden Eingabevektor x je nach Klasse entweder +1 oder -1 ist. Die Ausgabe wird mit folgender Formel berechnet:

y(x) = f(w<sup>T</sup>x)

wobei f eine Schwellwert-Aktivierungsfunktion ist

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/de/activation-func.b4924007c7ce7764.webp"/>

## Training des Perzeptrons

Um ein Perzeptron zu trainieren, müssen wir einen Gewichtsvektor w finden, der möglichst viele Werte korrekt klassifiziert, d. h. das kleinste **Fehler**. Dieser Fehler E ist durch das **Perzeptron-Kriterium** wie folgt definiert:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

wobei:

* die Summe über diejenigen Trainingsdatenpunkte i gebildet wird, die falsch klassifiziert werden
* x<sub>i</sub> sind die Eingabedaten und t<sub>i</sub> ist für negative bzw. positive Beispiele entweder -1 oder +1.

Dieses Kriterium wird als Funktion der Gewichte w betrachtet und muss minimiert werden. Häufig wird dazu eine Methode namens **Gradientenabstieg** verwendet. Dabei beginnen wir mit einigen Anfangsgewichten w<sup>(0)</sup>, und aktualisieren dann in jedem Schritt die Gewichte gemäß der Formel:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Hier ist &eta; die sogenannte **Lernrate**, und &nabla;E(w) bezeichnet den **Gradienten** von E. Nachdem wir den Gradienten berechnet haben, erhalten wir

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Der Algorithmus in Python sieht folgendermaßen aus:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Fazit

In dieser Lektion hast du das Perzeptron kennengelernt, ein Modell zur binären Klassifikation, und erfahren, wie man es mithilfe eines Gewichtsvektors trainiert.

## 🚀 Herausforderung

Wenn du versuchen möchtest, dein eigenes Perzeptron zu erstellen, probiere die [Referenz zum Komponententyp „Two-Class Averaged Perceptron“](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) im [Azure ML-Designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Wiederholung und Selbststudium

Um zu sehen, wie wir das Perzeptron sowohl für ein einfaches als auch für reale Probleme einsetzen können, und um weiterzulernen, gehe zum [Perzeptron](Perceptron.ipynb) -Notebook.

Hier ist ein interessanter [Artikel über Perzeptrons](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) ebenfalls.

## [Aufgabe](lab/README.md)

In dieser Lektion haben wir ein Perzeptron für eine binäre Klassifikationsaufgabe implementiert und damit zwei handgeschriebene Ziffern unterschieden. In diesem Praktikum sollst du das Problem der Ziffernklassifikation vollständig lösen, d. h. bestimmen, welche Ziffer am wahrscheinlichsten einem gegebenen Bild entspricht.

* [Anleitung](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->