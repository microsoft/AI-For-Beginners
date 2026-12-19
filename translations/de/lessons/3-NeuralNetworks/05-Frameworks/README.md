# Frameworks für neuronale Netze

Wie wir bereits gelernt haben, müssen wir zwei Dinge tun, um neuronale Netze effizient trainieren zu können:

* Mit Tensoren arbeiten, z. B. sie multiplizieren und addieren sowie Funktionen wie Sigmoid oder Softmax berechnen
* Die Gradienten aller Ausdrücke berechnen, um eine Optimierung mittels Gradientenabstieg durchzuführen

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Während die `numpy` Bibliothek den ersten Teil übernehmen kann, benötigen wir einen Mechanismus zur Berechnung von Gradienten. In [unserem Framework](../04-OwnFramework/OwnFramework.ipynb) das wir im vorherigen Abschnitt entwickelt haben, mussten wir alle Ableitungsfunktionen manuell in der `backward` Methode programmieren, die die Backpropagation durchführt. Idealerweise sollte uns ein Framework ermöglichen, die Gradienten *jedes Ausdrucks* zu berechnen, den wir definieren können.

Ein weiterer wichtiger Punkt ist die Möglichkeit, Berechnungen auf einer GPU oder anderen spezialisierten Recheneinheiten wie einer [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)durchzuführen. Das Training tiefer neuronaler Netze erfordert *viele* Berechnungen. Diese auf GPUs parallelisieren zu können, ist sehr wichtig.

> ✅ Eine **Berechnung zu parallelisieren** bedeutet, unabhängige Teile gleichzeitig auszuführen, zum Beispiel auf vielen Verarbeitungseinheiten innerhalb einer GPU oder auf mehreren Geräten.

Zwei weit verbreitete Frameworks für neuronale Netze sind [TensorFlow](https://www.tensorflow.org/) und [PyTorch](https://pytorch.org/). Beide bieten Tensoroperationen und automatische Differenzierung. [Keras](https://keras.io/keras_3/) bietet APIs auf höherer Ebene zum Erstellen und Trainieren von Modellen; Keras 3 kann TensorFlow, PyTorch oder JAX als Backend verwenden. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) bietet Tools zum Trainieren von PyTorch-Modellen auf höherer Ebene.

API auf niedriger Ebene | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API auf hoher Ebene| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 kann auch mit PyTorch oder JAX ausgeführt werden. Die Tabelle zeigt daher die übliche Kombination, nicht die einzig mögliche.

**APIs auf niedriger Ebene** ermöglichen es dir in beiden Frameworks, sogenannte **Berechnungsgraphen**. Dieser Graph legt fest, wie die Ausgabe berechnet wird (normalerweise die Verlustfunktion) mit den gegebenen Eingabeparametern. Er kann zur Berechnung an die GPU übergeben werden, sofern eine verfügbar ist. Es gibt Funktionen, die diesen Berechnungsgraphen differenzieren und Gradienten berechnen. Diese können anschließend zur Optimierung der Modellparameter verwendet werden.

**APIs auf hoher Ebene** erleichtern das Erstellen und Trainieren neuronaler Netze. Ein einfaches Modell kann aus einer Abfolge von Schichten bestehen, während komplexere Modelle Verzweigungen oder gemeinsam genutzte Schichten haben können. Keras stellt eine `fit` Methode bereit; andere Bibliotheken können ihre Trainingsschnittstellen anders organisieren.

Mit der API auf hoher Ebene kannst du typische neuronale Netze sehr schnell erstellen, ohne dich um viele Details kümmern zu müssen. Gleichzeitig bietet die API auf niedriger Ebene wesentlich mehr Kontrolle über den Trainingsprozess und wird daher häufig in der Forschung eingesetzt, wenn man mit neuen Architekturen neuronaler Netze arbeitet.

Es ist außerdem wichtig zu verstehen, dass du beide APIs gemeinsam verwenden kannst. Du kannst zum Beispiel deine eigene Architektur für Netzwerkschichten mithilfe der API auf niedriger Ebene entwickeln und sie dann innerhalb eines größeren Netzwerks verwenden, das mit der API auf hoher Ebene erstellt und trainiert wurde. Oder du kannst ein Netzwerk mithilfe der API auf hoher Ebene als Abfolge von Schichten definieren und dann deine eigene Trainingsschleife auf niedriger Ebene zur Optimierung verwenden. Beide APIs nutzen dieselben grundlegenden Konzepte und sind so konzipiert, dass sie gut zusammenarbeiten.

## Lernen

In diesem Kurs stellen wir die meisten Inhalte sowohl für PyTorch als auch für TensorFlow bereit. Du kannst dein bevorzugtes Framework auswählen und nur die dazugehörigen Notebooks bearbeiten. Wenn du dir nicht sicher bist, welches Framework du wählen sollst, lies im Internet einige Diskussionen zu **PyTorch im Vergleich zu TensorFlow**. Du kannst dir auch beide Frameworks ansehen, um ein besseres Verständnis zu bekommen.

Wo immer möglich, verwenden wir der Einfachheit halber APIs auf hoher Ebene. Wir halten es jedoch für wichtig, von Grund auf zu verstehen, wie neuronale Netze funktionieren. Deshalb beginnen wir zunächst mit APIs auf niedriger Ebene und Tensoren. Wenn du aber schnell loslegen und nicht viel Zeit darauf verwenden möchtest, diese Details zu lernen, kannst du diese Abschnitte überspringen und direkt zu den Notebooks mit APIs auf hoher Ebene übergehen.

## ✍️ Übungen: Frameworks

Setze dein Lernen mit den folgenden Notebooks fort:

API auf niedriger Ebene | [TensorFlow+Keras-Notebook](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API auf hoher Ebene| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Nachdem wir uns mit den Frameworks vertraut gemacht haben, wollen wir den Begriff Overfitting noch einmal zusammenfassen.

# Overfitting

Overfitting ist ein äußerst wichtiges Konzept im maschinellen Lernen, und es ist sehr wichtig, es richtig zu verstehen!

Betrachte die folgende Aufgabe: Fünf Punkte annähern (dargestellt durch `x` in den folgenden Diagrammen):

![linear](../../../../../translated_images/de/overfit1.f24b71c6f652e59e.webp) | ![überangepasst](../../../../../translated_images/de/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineares Modell, 2 Parameter** | **Nichtlineares Modell, 7 Parameter**
Trainingsfehler = 5,3 | Trainingsfehler = 0
Validierungsfehler = 5,1 | Validierungsfehler = 20

* Links sehen wir eine gute Annäherung durch eine Gerade. Da die Anzahl der Parameter angemessen ist, erfasst das Modell die Verteilung der Punkte richtig.
* Rechts ist das Modell zu leistungsfähig. Da wir nur 5 Punkte haben und das Modell 7 Parameter besitzt, kann es sich so anpassen, dass es durch alle Punkte verläuft und der Trainingsfehler dadurch 0 beträgt. Das hindert das Modell jedoch daran, das richtige Muster in den Daten zu erkennen, weshalb der Validierungsfehler sehr hoch ist.

Es ist sehr wichtig, ein ausgewogenes Verhältnis zwischen der Komplexität des Modells (Anzahl der Parameter) und der Anzahl der Trainingsbeispiele zu finden.

## Ursachen für Overfitting

  * Nicht genügend Trainingsdaten
  * Zu leistungsfähiges Modell
  * Zu viel Rauschen in den Eingabedaten

## Overfitting erkennen

Wie du im obigen Diagramm sehen kannst, lässt sich Overfitting an einem sehr niedrigen Trainingsfehler und einem hohen Validierungsfehler erkennen. Normalerweise sinken während des Trainings zunächst sowohl der Trainings- als auch der Validierungsfehler. Irgendwann sinkt der Validierungsfehler möglicherweise nicht mehr weiter und beginnt wieder anzusteigen. Das ist ein Anzeichen für Overfitting und ein Hinweis darauf, dass wir das Training wahrscheinlich an diesem Punkt beenden sollten (oder zumindest einen Schnappschuss des Modells erstellen sollten).

![Overfitting](../../../../../translated_images/de/Overfitting.408ad91cd90b4371.webp)

## Overfitting verhindern

Wenn du feststellst, dass Overfitting auftritt, kannst du eine der folgenden Maßnahmen ergreifen:

 * Die Menge der Trainingsdaten erhöhen
 * Die Komplexität des Modells verringern
 * Eine [Regularisierungstechnik](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)verwenden, zum Beispiel [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), das wir später behandeln werden.

## Overfitting und Bias-Varianz-Abwägung

Overfitting ist eigentlich ein Sonderfall eines allgemeineren Problems in der Statistik, das als [Bias-Varianz-Abwägung](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)bezeichnet wird. Betrachten wir die möglichen Fehlerquellen in unserem Modell, erkennen wir zwei Fehlertypen:

* **Bias-Fehler** entstehen, wenn unser Algorithmus den Zusammenhang zwischen den Trainingsdaten nicht richtig erfassen kann. Das kann daran liegen, dass unser Modell nicht leistungsfähig genug ist (**Underfitting**).
* **Varianzfehler**, entstehen, wenn das Modell das Rauschen in den Eingabedaten statt eines sinnvollen Zusammenhangs nachbildet (**Overfitting**).

Im Sinne der Bias-Varianz-Abwägung passt ein Modell mit hoher Varianz das Rauschen in den Trainingsdaten an. Daher kann der Trainingsfehler weiter sinken, während der Validierungsfehler zu steigen beginnt. **Early Stopping** bedeutet, das Training zu beenden, wenn sich der Validierungsfehler nicht mehr verbessert. Regularisierung ist eine weitere Möglichkeit, Overfitting zu verringern. Keine dieser Methoden garantiert, dass ein Modell gut generalisiert.

## Zusammenfassung

In dieser Lektion hast du die Unterschiede zwischen den verschiedenen APIs der beiden beliebtesten KI-Frameworks, TensorFlow und PyTorch, kennengelernt. Außerdem hast du ein sehr wichtiges Thema behandelt: Overfitting.

## 🚀 Herausforderung

In den zugehörigen Notebooks findest du am Ende „Aufgaben“. Bearbeite die Notebooks und löse die Aufgaben.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Wiederholung und Selbststudium

Recherchiere zu den folgenden Themen:

- TensorFlow
- PyTorch
- Overfitting

Stelle dir die folgenden Fragen:

- Was ist der Unterschied zwischen TensorFlow und PyTorch?
- Was ist der Unterschied zwischen Overfitting und Underfitting?

## [Aufgabe](lab/README.md)

In diesem Praktikum sollst du zwei Klassifikationsprobleme mithilfe von vollständig verbundenen Netzwerken mit einer oder mehreren Schichten in PyTorch oder TensorFlow lösen.

* [Anleitung](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->