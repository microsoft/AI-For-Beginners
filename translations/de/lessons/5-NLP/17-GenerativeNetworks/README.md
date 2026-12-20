# Generative Netzwerke

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurrente neuronale Netze (RNNs) und ihre Varianten mit Gating-Zellen wie Long-Short-Term-Memory-Zellen (LSTMs) und Gated Recurrent Units (GRUs) stellten einen Mechanismus für die Sprachmodellierung bereit, da sie die Wortreihenfolge erlernen und Vorhersagen für das nächste Wort in einer Sequenz liefern können. Dadurch können wir RNNs für **generative Aufgaben**, wie gewöhnliche Textgenerierung, maschinelle Übersetzung und sogar Bildbeschriftung verwenden.

> ✅ Denk an all die Male, bei denen dir generative Aufgaben wie die Textergänzung beim Tippen geholfen haben. Recherchiere zu deinen Lieblingsanwendungen und finde heraus, ob sie RNNs verwenden.

In der im vorherigen Abschnitt besprochenen RNN-Architektur erzeugte jede RNN-Einheit den nächsten verborgenen Zustand als Ausgabe. Wir können jedoch jeder rekurrenten Einheit auch eine weitere Ausgabe hinzufügen, wodurch wir eine **Sequenz** (die der ursprünglichen Sequenz in ihrer Länge entspricht). Außerdem können wir RNN-Einheiten verwenden, die bei jedem Schritt keine Eingabe entgegennehmen, sondern lediglich einen initialen Zustandsvektor erhalten und anschließend eine Sequenz von Ausgaben erzeugen.

Dies ermöglicht verschiedene neuronale Architekturen, die in der folgenden Abbildung dargestellt sind:

![Abbildung mit gängigen Mustern rekurrenter neuronaler Netze.](../../../../../translated_images/de/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Abbildung aus dem Blogbeitrag [Die erstaunliche Wirksamkeit rekurrenter neuronaler Netze](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) von [Andrej Karpaty](http://karpathy.github.io/)

* **One-to-one** ist ein herkömmliches neuronales Netz mit einer Eingabe und einer Ausgabe
* **One-to-many** ist eine generative Architektur, die einen Eingabewert entgegennimmt und eine Sequenz von Ausgabewerten erzeugt. Wenn wir beispielsweise ein Netzwerk zur **Bildbeschriftung** trainieren möchten, das eine textuelle Beschreibung eines Bildes erzeugt, können wir ein Bild als Eingabe verwenden, es durch ein CNN leiten, um seinen verborgenen Zustand zu erhalten, und anschließend eine rekurrente Kette Caption-Wort für Caption-Wort erzeugen lassen
* **Many-to-one** entspricht den im vorherigen Abschnitt beschriebenen RNN-Architekturen, etwa der Textklassifizierung
* **Many-to-many**, oder **Sequence-to-Sequence** entspricht Aufgaben wie der **maschinellen Übersetzung**, bei der zunächst das erste RNN alle Informationen aus der Eingabesequenz im verborgenen Zustand sammelt und eine weitere RNN-Kette diesen Zustand in die Ausgabesequenz entfaltet.

In diesem Abschnitt konzentrieren wir uns auf einfache generative Modelle, mit denen wir Text erzeugen können. Der Einfachheit halber verwenden wir eine zeichenbasierte Tokenisierung.

Wir trainieren dieses RNN darauf, Text Schritt für Schritt zu generieren. Bei jedem Schritt nehmen wir eine Zeichenfolge der Länge `nchars`, und bitten das Netzwerk, für jedes Eingabezeichen das nächste Ausgabezeichen zu erzeugen:

![Abbildung mit einem Beispiel für die RNN-Generierung des Wortes „HELLO“.](../../../../../translated_images/de/rnn-generate.56c54afb52f9781d.webp)

Beim Generieren von Text (während der Inferenz), beginnen wir mit einem **Prompt**, der durch RNN-Zellen geleitet wird, um seinen Zwischenzustand zu erzeugen. Von diesem Zustand aus beginnt dann die Generierung. Wir erzeugen jeweils ein Zeichen und übergeben den Zustand sowie das generierte Zeichen an eine weitere RNN-Zelle, um das nächste Zeichen zu erzeugen, bis wir genügend Zeichen generiert haben.

<img src="../../../../../translated_images/de/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Abbildung vom Autor

## ✍️ Übungen: Generative Netzwerke

Setze dein Lernen in den folgenden Notebooks fort:

* [Generative Netzwerke mit PyTorch](GenerativePyTorch.ipynb)
* [Generative Netzwerke mit TensorFlow](GenerativeTF.ipynb)

## Weiche Textgenerierung und Temperatur

Die Ausgabe jeder RNN-Zelle ist eine Wahrscheinlichkeitsverteilung über Zeichen. Wenn wir für das nächste Zeichen im generierten Text immer das Zeichen mit der höchsten Wahrscheinlichkeit auswählen, kann sich der Text oft immer wieder in denselben Zeichenfolgen wiederholen, wie in diesem Beispiel:

```
today of the second the company and a second the company ...
```

Betrachten wir jedoch die Wahrscheinlichkeitsverteilung für das nächste Zeichen, ist der Unterschied zwischen einigen der höchsten Wahrscheinlichkeiten möglicherweise nicht sehr groß, z. B. kann ein Zeichen eine Wahrscheinlichkeit von 0,2 haben und ein anderes von 0,19 usw. Wenn wir beispielsweise nach dem nächsten Zeichen in der Sequenz '*play*', suchen, kann das nächste Zeichen ebenso gut ein Leerzeichen oder **e** (sein, wie im Wort *player*).

Daraus folgt, dass es nicht immer „fair“ ist, das Zeichen mit der höheren Wahrscheinlichkeit auszuwählen, denn auch die Wahl des zweithäufigsten Zeichens kann zu einem sinnvollen Text führen. Sinnvoller ist es, **Zeichen** aus der vom Netzwerkausgang vorgegebenen Wahrscheinlichkeitsverteilung zufällig auszuwählen. Wir können auch einen Parameter verwenden, die **Temperatur**, die die Wahrscheinlichkeitsverteilung abflacht, wenn wir mehr Zufälligkeit hinzufügen möchten, oder sie steiler macht, wenn wir uns stärker an die Zeichen mit der höchsten Wahrscheinlichkeit halten möchten.

Sieh dir in den oben verlinkten Notebooks an, wie diese weiche Textgenerierung umgesetzt wird.

## Fazit

Auch wenn die Textgenerierung an sich nützlich sein kann, liegt der große Vorteil darin, mithilfe von RNNs Text aus einem anfänglichen Merkmalsvektor zu generieren. Beispielsweise wird die Textgenerierung als Teil der maschinellen Übersetzung eingesetzt (Sequence-to-Sequence; in diesem Fall stammt der Zustandsvektor vom *Encoder* und wird zur Erzeugung oder Dekodierung der *übersetzten* Nachricht), oder zur Generierung einer textuellen Beschreibung eines Bildes (wobei der Merkmalsvektor aus einem CNN-Extraktor stammt).

## 🚀 Herausforderung

Absolviere einige Microsoft-Learn-Lektionen zu diesem Thema

* Textgenerierung mit [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Wiederholung und Selbststudium

Hier findest du einige Artikel, mit denen du dein Wissen erweitern kannst

* Verschiedene Ansätze zur Textgenerierung mit Markov-Ketten, LSTM und GPT-2: [Blogbeitrag](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Beispiel zur Textgenerierung in der [Keras-Dokumentation](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Aufgabe](lab/README.md)

Wir haben gesehen, wie sich Text zeichenweise generieren lässt. Im Praktikum untersuchst du die Textgenerierung auf Wortebene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->