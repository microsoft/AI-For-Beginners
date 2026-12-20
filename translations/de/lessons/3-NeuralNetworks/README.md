# Einführung in neuronale Netze

![Zusammenfassung der Inhalte zu neuronalen Netzen für Einsteiger als Kritzelei](../../../../translated_images/de/ai-neuralnetworks.1c687ae40bc86e83.webp)

Wie wir in der Einführung besprochen haben, besteht eine Möglichkeit, Intelligenz zu erreichen, darin, ein **Computermodell** oder ein **künstliches Gehirn**. Seit der Mitte des 20. Jahrhunderts haben Forschende verschiedene mathematische Modelle ausprobiert, bis sich dieser Ansatz in den letzten Jahren als äußerst erfolgreich erwiesen hat. Solche mathematischen Modelle des Gehirns werden **neuronale Netze genannt**.

> Manchmal werden neuronale Netze *Künstliche neuronale Netze*, ANNs genannt, um darauf hinzuweisen, dass es sich um Modelle und nicht um echte Netzwerke von Neuronen handelt.

## Maschinelles Lernen

Neuronale Netze sind Teil eines größeren Fachgebiets namens **Maschinelles Lernen**, dessen Ziel es ist, Daten zum Trainieren von Computermodellen zu verwenden, die Probleme lösen können. Maschinelles Lernen macht einen großen Teil der künstlichen Intelligenz aus. Klassisches maschinelles Lernen behandeln wir jedoch nicht in diesem Lehrplan.

> Besuche unseren separaten Lehrplan **[Maschinelles Lernen für Einsteiger](http://github.com/microsoft/ml-for-beginners)** um mehr über klassisches maschinelles Lernen zu erfahren.

Beim maschinellen Lernen gehen wir davon aus, dass uns ein Datensatz mit Beispielen **X**, und den entsprechenden Ausgabewerten **Y**. vorliegt. Beispiele sind häufig N-dimensionale Vektoren, die aus **Merkmalen**, bestehen, und die Ausgaben werden **Labels**.

Wir betrachten die beiden häufigsten Probleme des maschinellen Lernens:

* **Klassifikation**, bei der ein Eingabeobjekt einer von zwei oder mehr Klassen zugeordnet werden muss.
* **Regression**, bei der für jede Eingabeprobe ein numerischer Wert vorhergesagt werden muss.

> Wenn Eingaben und Ausgaben als Tensoren dargestellt werden, ist der Eingabedatensatz eine Matrix der Größe M&times;N, wobei M die Anzahl der Beispiele und N die Anzahl der Merkmale ist. Die Ausgabelabels Y sind ein Vektor der Größe M.

In diesem Lehrplan konzentrieren wir uns ausschließlich auf neuronale Netze.

## Ein Neuronenmodell

Aus der Biologie wissen wir, dass unser Gehirn aus Nervenzellen besteht (Neuronen), die jeweils mehrere „Eingänge“ besitzen (Dendriten) und einen einzelnen „Ausgang“ (Axon). Sowohl Dendriten als auch Axone können elektrische Signale leiten, und die Verbindungen zwischen ihnen – Synapsen genannt – können unterschiedliche Leitfähigkeiten aufweisen, die durch Neurotransmitter reguliert werden.

![Modell eines Neurons](../../../../translated_images/de/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modell eines Neurons](../../../../translated_images/de/artneuron.1a5daa88d20ebe6f.webp)
----|----
Echtes Neuron *([Bild](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) aus Wikipedia)* | Künstliches Neuron *(Bild vom Autor)*

Das einfachste mathematische Modell eines Neurons enthält also mehrere Eingaben X<sub>1</sub>, ..., X<sub>N</sub> und eine Ausgabe Y sowie eine Reihe von Gewichten W<sub>1</sub>, ..., W<sub>N</sub>. Eine Ausgabe wird wie folgt berechnet:

<img src="../../../../translated_images/de/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

wobei f eine nichtlineare **Aktivierungsfunktion**.

> Frühe Neuronenmodelle wurden in der klassischen Arbeit [Ein logischer Kalkül der den Nervenzellen innewohnenden Ideen](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) von Warren McCullock und Walter Pitts im Jahr 1943 beschrieben. Donald Hebb schlug in seinem Buch „[Die Organisation des Verhaltens: Eine neuropsychologische Theorie](https://books.google.com/books?id=VNetYrB8EBoC)“ vor, wie diese Netze trainiert werden können.

## In diesem Abschnitt

In diesem Abschnitt lernen wir Folgendes kennen:
* [Perzeptron](03-Perceptron/README.md), eines der ersten neuronalen Netzmodelle zur Klassifikation in zwei Klassen
* [Mehrschichtige Netze](04-OwnFramework/README.md) mit einem dazugehörigen Notebook [wie wir unser eigenes Framework erstellen](04-OwnFramework/OwnFramework.ipynb)
* [Frameworks für neuronale Netze](05-Frameworks/README.md), mit diesen Notebooks: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) und [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Überanpassung](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->