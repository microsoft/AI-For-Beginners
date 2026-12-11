# Einführung in neuronale Netze

![Zusammenfassung der Inhalte zu neuronalen Netzen in einer Skizze](../../../../translated_images/de/ai-neuralnetworks.1c687ae40bc86e83.webp)

Wie wir in der Einführung besprochen haben, besteht eine Möglichkeit, Intelligenz zu erreichen, darin, ein **Computermodell** oder ein **künstliches Gehirn**. Seit der Mitte des 20. Jahrhunderts haben Forschende verschiedene mathematische Modelle ausprobiert, bis sich dieser Ansatz in den letzten Jahren als äußerst erfolgreich erwiesen hat. Solche mathematischen Modelle des Gehirns werden **neuronale Netze**.

> Manchmal werden neuronale Netze auch *künstliche neuronale Netze*, oder ANNs genannt, um deutlich zu machen, dass wir von Modellen und nicht von echten Netzwerken aus Neuronen sprechen.

## Maschinelles Lernen

Neuronale Netze sind Teil eines größeren Fachgebiets namens **maschinelles Lernen**, dessen Ziel es ist, Daten zum Trainieren von Computermodellen zu verwenden, die Probleme lösen können. Maschinelles Lernen macht einen großen Teil der künstlichen Intelligenz aus. Klassisches maschinelles Lernen behandeln wir in diesem Lehrplan jedoch nicht.

> Besuche unseren separaten Lehrplan **[Maschinelles Lernen für Anfänger](http://github.com/microsoft/ml-for-beginners)** , um mehr über klassisches maschinelles Lernen zu erfahren.

Beim maschinellen Lernen gehen wir davon aus, dass uns ein Datensatz mit Beispielen **X**, und den entsprechenden Ausgabewerten **Y**. Beispiele sind häufig N-dimensionale Vektoren, die aus **Merkmalen**, bestehen, und die Ausgaben werden **Labels**.

genannt. Wir betrachten die beiden häufigsten Probleme des maschinellen Lernens:

* **Klassifikation**, , bei der ein Eingabeobjekt einer oder mehreren Klassen zugeordnet werden muss.
* **Regression**, , bei der für jede Eingabeprobe ein numerischer Wert vorhergesagt werden muss.

> Wenn wir Eingaben und Ausgaben als Tensoren darstellen, ist der Eingabedatensatz eine Matrix der Größe M&times;N, wobei M die Anzahl der Beispiele und N die Anzahl der Merkmale ist. Die Ausgabelabels Y bilden einen Vektor der Größe M.

In diesem Lehrplan konzentrieren wir uns ausschließlich auf Modelle neuronaler Netze.

## Ein Neuronenmodell

Aus der Biologie wissen wir, dass unser Gehirn aus Nervenzellen (Neuronen)besteht, von denen jede mehrere „Eingänge“ (Dendriten) und einen einzelnen „Ausgang“ (Axon)hat. Sowohl Dendriten als auch Axone können elektrische Signale leiten. Die Verbindungen zwischen ihnen – Synapsen genannt – können unterschiedlich stark leitfähig sein; diese Leitfähigkeit wird durch Neurotransmitter reguliert.

![Neuronenmodell](../../../../translated_images/de/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Neuronenmodell](../../../../translated_images/de/artneuron.1a5daa88d20ebe6f.webp)
----|----
Echtes Neuron *([Bild](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) aus Wikipedia)* | Künstliches Neuron *(Bild vom Autor)*

Das einfachste mathematische Modell eines Neurons umfasst also mehrere Eingaben X<sub>1</sub>, ..., X<sub>N</sub> und eine Ausgabe Y sowie eine Reihe von Gewichten W<sub>1</sub>, ..., W<sub>N</sub>. Eine Ausgabe wird wie folgt berechnet:

<img src="../../../../translated_images/de/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

wobei f eine nichtlineare **Aktivierungsfunktion**.

> Frühe Neuronenmodelle wurden in der klassischen Arbeit [Ein logischer Kalkül der denervösen Aktivität immanenten Ideen](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) von Warren McCullock und Walter Pitts aus dem Jahr 1943 beschrieben. Donald Hebb schlug in seinem Buch „[Die Organisation des Verhaltens: Eine neuropsychologische Theorie](https://books.google.com/books?id=VNetYrB8EBoC)“ vor, wie diese Netzwerke trainiert werden können.

## In diesem Abschnitt

In diesem Abschnitt lernen wir Folgendes kennen:
* [Perzeptron](03-Perceptron/README.md), eines der frühesten Modelle neuronaler Netze zur Klassifikation in zwei Klassen
* [Mehrschichtige Netze](04-OwnFramework/README.md) mit einem dazugehörigen Notebook [wie wir unser eigenes Framework erstellen](04-OwnFramework/OwnFramework.ipynb)
* [Frameworks für neuronale Netze](05-Frameworks/README.md), mit den folgenden Notebooks: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) und [Keras/TensorFlow](05-Frameworks/IntroKerasTF.ipynb)
* [Überanpassung](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->