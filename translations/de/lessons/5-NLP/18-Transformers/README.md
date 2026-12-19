# Aufmerksamkeitsmechanismen und Transformer

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Eines der wichtigsten Probleme im NLP-Bereich ist **maschinelle Übersetzung**, eine grundlegende Aufgabe, auf der Tools wie Google Translate basieren. In diesem Abschnitt konzentrieren wir uns auf maschinelle Übersetzung oder allgemeiner auf jede *Sequenz-zu-Sequenz-* Aufgabe (die auch **Satztransduktion**).

Bei RNNs wird Sequenz-zu-Sequenz mit zwei rekurrenten Netzwerken implementiert, wobei ein Netzwerk, der **Encoder**, eine Eingabesequenz zu einem verborgenen Zustand zusammenfasst, während ein anderes Netzwerk, der **Decoder**, diesen verborgenen Zustand zu einem übersetzten Ergebnis entfaltet. Dieser Ansatz bringt einige Probleme mit sich:

* Der letzte Zustand des Encoder-Netzwerks kann sich nur schwer an den Anfang eines Satzes erinnern, was bei langen Sätzen zu einer schlechten Modellqualität führt
* Alle Wörter einer Sequenz haben denselben Einfluss auf das Ergebnis. In Wirklichkeit haben jedoch bestimmte Wörter in der Eingabesequenz oft einen größeren Einfluss auf die sequenziellen Ausgaben als andere.

**Aufmerksamkeitsmechanismen** ermöglichen es, den kontextuellen Einfluss jedes Eingabevektors auf jede Ausgabevorhersage des RNN zu gewichten. Dazu werden direkte Verbindungen zwischen den Zwischenzuständen des Eingabe-RNN und des Ausgabe-RNN hergestellt. Auf diese Weise berücksichtigen wir bei der Erzeugung des Ausgabesymbols y<sub>t</sub>alle verborgenen Eingabezustände h<sub>i</sub>mit unterschiedlichen Gewichtungskoeffizienten &alpha;<sub>t,i</sub>.

![Abbildung eines Encoder-/Decoder-Modells mit einer additiven Aufmerksamkeitskomponente](../../../../../translated_images/de/encoder-decoder-attention.7a726296894fb567.webp)

> Das Encoder-Decoder-Modell mit additivem Aufmerksamkeitsmechanismus aus [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), zitiert aus [diesem Blogbeitrag](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Die Aufmerksamkeitsmatrix {&alpha;<sub>i,j</sub>} würde darstellen, in welchem Maße bestimmte Eingabewörter zur Erzeugung eines bestimmten Wortes in der Ausgabesequenz beitragen. Unten ist ein Beispiel für eine solche Matrix zu sehen:

![Abbildung eines beispielhaften Alignments von RNNsearch-50, entnommen aus Bahdanau – arviz.org](../../../../../translated_images/de/bahdanau-fig3.09ba2d37f202a6af.webp)

> Abbildung aus [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Abb. 3)

Aufmerksamkeitsmechanismen sind für einen Großteil des aktuellen oder nahezu aktuellen Stands der Technik im NLP verantwortlich. Die zusätzliche Aufmerksamkeit erhöht jedoch die Anzahl der Modellparameter erheblich, was bei RNNs zu Skalierungsproblemen führte. Eine wesentliche Einschränkung bei der Skalierung von RNNs besteht darin, dass sich das Training aufgrund der rekurrenten Natur der Modelle nur schwer stapeln und parallelisieren lässt. In einem RNN muss jedes Element einer Sequenz der Reihe nach verarbeitet werden, sodass es nicht ohne Weiteres parallelisiert werden kann.

![Ein Encoder liest chinesische Schriftzeichen, während ein Decoder die englische Formulierung „Knowledge is power“ erzeugt.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Abbildung aus [Googles Blog](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Die Kombination aus der Einführung von Aufmerksamkeitsmechanismen und dieser Einschränkung führte zur Entwicklung der Transformer-Modelle, die wir heute kennen und verwenden, von BERT (2018) bis hin zur GPT-Familie großer Sprachmodelle.

## Transformer-Modelle

Eine der Hauptideen hinter Transformern besteht darin, die sequenzielle Natur von RNNs zu vermeiden und ein Modell zu schaffen, das während des Trainings parallelisiert werden kann. Dies wird durch die Umsetzung zweier Ideen erreicht:

* Positionskodierung
* Verwendung eines Selbstaufmerksamkeitsmechanismus zur Erfassung von Mustern anstelle von RNNs (oder CNNs) (deshalb heißt die Arbeit, in der Transformer vorgestellt werden, *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Positionskodierung/Einbettung

Die Idee der Positionskodierung funktioniert folgendermaßen. 
1. Bei der Verwendung von RNNs wird die relative Position der Tokens durch die Anzahl der Schritte dargestellt und muss daher nicht explizit angegeben werden. 
2. Sobald wir jedoch zu Attention wechseln, müssen wir die relativen Positionen der Tokens innerhalb einer Sequenz kennen. 
3. Für die Positionskodierung ergänzen wir unsere Token-Sequenz um eine Sequenz von Positionen der Tokens innerhalb der Sequenz (d. h. eine Zahlenfolge 0, 1, 2, ...; die Abbildung unten beginnt bei 1 zu zählen, was genauso funktioniert).
4. Anschließend kombinieren wir die Tokenposition mit einem Token-Einbettungsvektor. Um die Position, die eine (Ganzzahl) ist, in einen Vektor umzuwandeln, können wir verschiedene Ansätze verwenden:

* Trainierbare Einbettung, ähnlich der Token-Einbettung. Diesen Ansatz betrachten wir hier. Wir wenden Einbettungsschichten sowohl auf die Tokens als auch auf ihre Positionen an. Dadurch entstehen Einbettungsvektoren gleicher Dimensionen, die wir anschließend addieren.
* Feste Positionskodierungsfunktion, wie im Originalartikel vorgeschlagen.

<img src="../../../../../translated_images/de/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Abbildung des Autors

Das Ergebnis der Positions-Einbettung kodiert sowohl das ursprüngliche Token als auch seine Position innerhalb einer Sequenz.

### Multi-Head-Selbstaufmerksamkeit

Als Nächstes müssen wir Muster innerhalb unserer Sequenz erfassen. Dazu verwenden Transformer einen **Selbstaufmerksamkeits-** mechanismus, der im Wesentlichen Attention auf dieselbe Sequenz als Ein- und Ausgabe anwendet. Durch Selbstaufmerksamkeit können wir den **Kontext** innerhalb des Satzes berücksichtigen und erkennen, welche Wörter miteinander in Beziehung stehen. So können wir beispielsweise erkennen, auf welche Wörter sich Koreferenzen beziehen, etwa *es*, und außerdem den Kontext berücksichtigen:

![In „The animal didn't cross the street because it was too tired“ ist die Aufmerksamkeit von „it“ am stärksten auf „animal“ gerichtet. Wenn „tired“ durch „wide“ ersetzt wird, ist sie am stärksten auf „street“ gerichtet.](../../../../../translated_images/de/CoreferenceResolution.861924d6d384a7d6.webp)

> Abbildung aus dem [Google Blog](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

In Transformern verwenden wir **Multi-Head Attention** um dem Netzwerk die Fähigkeit zu geben, verschiedene Arten von Abhängigkeiten zu erfassen, z. B. Beziehungen zwischen Wörtern mit langer und kurzer Reichweite, Koreferenzen und anderes.

[Das TensorFlow-Notebook](TransformersTF.ipynb) enthält weitere Einzelheiten zur Implementierung von Transformer-Schichten.

### Encoder-Decoder-Attention

In Transformern wird Attention an zwei Stellen verwendet:

* Zur Erfassung von Mustern im Eingabetext mithilfe von Selbstaufmerksamkeit
* Zur Durchführung der Sequenzübersetzung – dies ist die Attention-Schicht zwischen Encoder und Decoder.

Die Encoder-Decoder-Attention ähnelt stark dem zu Beginn dieses Abschnitts beschriebenen Aufmerksamkeitsmechanismus in RNNs. Diese animierte Abbildung veranschaulicht die Rolle der Encoder-Decoder-Attention.

![Animiertes GIF, das zeigt, wie die Auswertungen in Transformer-Modellen durchgeführt werden.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Da jede Eingabeposition unabhängig jeder Ausgabeposition zugeordnet wird, können Transformer besser parallelisieren als RNNs. Dadurch werden wesentlich größere und ausdrucksstärkere Sprachmodelle möglich. Jeder Attention-Head kann darauf trainiert werden, unterschiedliche Beziehungen zwischen Wörtern zu lernen, wodurch sich nachgelagerte Aufgaben der natürlichen Sprachverarbeitung verbessern.

## BERT

**BERT** (Bidirektionale Encoder-Repräsentationen aus Transformern) ist ein sehr großes, mehrschichtiges Transformer-Netzwerk mit 12 Schichten für *BERT-base*, und 24 für *BERT-large*. Das Modell wird zunächst mit einem großen Textkorpus vortrainiert (Wikipedia + Bücher) unter Verwendung von unüberwachtem Training (bei dem maskierte Wörter in einem Satz vorhergesagt werden). Beim Vortraining nimmt das Modell ein umfassendes Sprachverständnis auf, das anschließend mithilfe von Fine-Tuning auf andere Datensätze übertragen werden kann. Dieser Prozess wird als **Transferlernen**.

![BERT erhält einen Satz mit einem maskierten Wort und sagt anhand der Ausgabe an der maskierten Position das Wort voraus.](../../../../../translated_images/de/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Bild [Quelle](http://jalammar.github.io/illustrated-bert/)

## ✍️ Übungen: Transformer

Setze dein Lernen in den folgenden Notebooks fort:

* [Transformer in PyTorch](TransformersPyTorch.ipynb)
* [Transformer in TensorFlow](TransformersTF.ipynb)

## Fazit

In dieser Lektion hast du Transformer und Aufmerksamkeitsmechanismen kennengelernt – unverzichtbare Werkzeuge im NLP-Werkzeugkasten. Es gibt viele Varianten von Transformer-Architekturen, darunter BERT, DistilBERT, BigBird, GPT und weitere, die feinabgestimmt werden können. Das [HuggingFace-Paket](https://github.com/huggingface/) bietet ein Repository zum Trainieren vieler dieser Architekturen mit PyTorch. Transformers v5 unterstützt TensorFlow nicht mehr, daher [implementiert das TensorFlow-Notebook](TransformersTF.ipynb) einen Transformer-Block mit Keras und verwendet keine Hugging-Face-Modelle.

## 🚀 Herausforderung

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Wiederholung und Selbststudium

* [Blogbeitrag](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), der die klassische Arbeit [Attention is all you need](https://arxiv.org/abs/1706.03762) über Transformer erläutert.
* [Eine Reihe von Blogbeiträgen](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) zu Transformern, in denen die Architektur ausführlich erklärt wird.

## [Aufgabe](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->