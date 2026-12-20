# Vortrainierte große Sprachmodelle

Bei all unseren bisherigen Aufgaben haben wir ein neuronales Netzwerk trainiert, mithilfe eines gekennzeichneten Datensatzes eine bestimmte Aufgabe auszuführen. Bei großen Transformer-Modellen wie BERT verwenden wir Sprachmodellierung in selbstüberwachter Weise, um ein Sprachmodell zu erstellen, das anschließend durch weiteres domänenspezifisches Training auf eine bestimmte nachgelagerte Aufgabe spezialisiert wird. Es hat sich jedoch gezeigt, dass große Sprachmodelle auch viele Aufgaben OHNE domänenspezifisches Training lösen können. Eine Modellfamilie, die dazu in der Lage ist, wird **GPT**: Generative Pre-Trained Transformer.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Textgenerierung und Perplexität

Die Idee, dass ein neuronales Netzwerk allgemeine Aufgaben ohne nachgelagertes Training ausführen kann, wird in der Arbeit [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) vorgestellt. Die zentrale Idee ist, dass sich viele andere Aufgaben mithilfe von **Textgenerierung**, modellieren lassen, denn Text zu verstehen bedeutet im Wesentlichen, ihn auch erzeugen zu können. Da das Modell anhand einer riesigen Textmenge trainiert wird, die menschliches Wissen umfasst, verfügt es auch über Wissen zu einer Vielzahl von Themen.

> Text zu verstehen und erzeugen zu können bedeutet auch, etwas über die Welt um uns herum zu wissen. Menschen lernen ebenfalls zu einem großen Teil durch Lesen, und das GPT-Netzwerk ähnelt ihnen in dieser Hinsicht.

Textgenerierungsnetzwerke funktionieren, indem sie die Wahrscheinlichkeit des nächsten Wortes vorhersagen: $$P(w_N)$$ Die unbedingte Wahrscheinlichkeit des nächsten Wortes entspricht jedoch der Häufigkeit dieses Wortes im Textkorpus. GPT kann uns die **bedingte Wahrscheinlichkeit** des nächsten Wortes angeben, wenn die vorhergehenden Wörter gegeben sind: $$P(w_N | w_{n-1}, ..., w_0)$$

> Mehr über Wahrscheinlichkeiten erfährst du in unserem Lehrplan [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Die Qualität eines Sprachgenerierungsmodells lässt sich anhand der **Perplexität**. bewerten. Sie ist eine intrinsische Metrik, mit der wir die Modellqualität ohne aufgabenspezifischen Datensatz messen können. Sie beruht auf dem Begriff der *Wahrscheinlichkeit eines Satzes* – das Modell weist einem Satz, der wahrscheinlich echt ist, eine hohe Wahrscheinlichkeit zu ((d. h., das Modell ist davon nicht **verwirrt** ))und Sätzen, die weniger sinnvoll sind, eine niedrige Wahrscheinlichkeit (z. B. *Kann es das tun, was?*). Wenn wir unserem Modell Sätze aus einem echten Textkorpus geben, erwarten wir, dass sie eine hohe Wahrscheinlichkeit und eine niedrige **Perplexität**. Mathematisch wird sie als normierte inverse Wahrscheinlichkeit des Testdatensatzes definiert:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Mit [Write With Transformer, einer Hugging-Face-Demo für ältere GPT-2-Modelle](https://transformer.huggingface.co/doc/gpt2-large)**. kannst du mit der Textgenerierung experimentieren. Es handelt sich um eine ältere Demo, daher kann sie manchmal langsam oder nicht verfügbar sein. In diesem Editor beginnst du, deinen Text zu schreiben, und drückst dann die Taste **[TAB]** ; daraufhin werden dir verschiedene Vervollständigungsvorschläge angezeigt. Sind sie zu kurz oder bist du nicht zufrieden damit, drücke [TAB] erneut. Dann erhältst du weitere Vorschläge, darunter auch längere Textpassagen.

## GPT ist eine Modellfamilie

GPT ist kein einzelnes Modell, sondern eine Sammlung von Modellen, die von [OpenAI](https://openai.com). 

entwickelt und trainiert wurden. Hier sind drei historische Beispiele. Sie zeigen, wie die Modellfamilie gewachsen ist, und sind keine Empfehlungen für ein heute zu verwendendes Modell:

| [GPT-2](https://openai.com/index/better-language-models/) (angekündigt 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (beschrieben 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (vorgestellt 2023) |
| -- | -- | -- |
| Ein großes, Transformer-basiertes Sprachmodell mit 1,5 Milliarden Parametern, trainiert anhand eines Datensatzes mit 8 Millionen Webseiten. | Ein autoregressives Sprachmodell (es sagt jedes nächste Wort anhand der vorhergehenden Wörter voraus) mit 175 Milliarden Parametern. | Ein multimodales Modell, das Bild- und Texteingaben akzeptiert und Textausgaben erzeugt. Der technische Bericht nennt die Modellgröße nicht. |

Die Angaben stammen aus der verlinkten Ankündigung, dem Paper und dem Bericht. Da der Bericht zu GPT-4 keine Modellgröße nennt, solltest du Angaben zur Parameterzahl von GPT-4 als nicht verifiziert betrachten.

## Ein Modell lokal ausführen oder einen gehosteten Dienst aufrufen

Es gibt zwei Möglichkeiten, mit einem Sprachmodell zu arbeiten:

* **Lokales Modell**: Das Modell läuft auf deinem eigenen Computer. Das [Beispiel-Notebook](GPT-PyTorch.ipynb) in dieser Lektion verfolgt diesen Ansatz: Es lädt [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), ein kleines offenes Modell, (mit 362 Millionen Parametern und Apache-2.0-Lizenz,) das darauf trainiert wurde, das nächste Wort eines Textes vorherzusagen, und führt es mit der Hugging-Face- `transformers` Bibliothek aus. Das ursprüngliche GPT von OpenAI („GPT-1“, 2018) ist der historische Ausgangspunkt, aber zu klein, um den Eingabeaufforderungen des Notebooks zu folgen. Du benötigst kein Azure-Konto, kein Abonnement und keinen API-Schlüssel.
* **Gehostetes Modell**: Ein Clouddienst führt das Modell für dich aus. In Microsoft Foundry erstellst du eine *Bereitstellung* (einen benannten Modellendpunkt,) in deinem eigenen Azure-Abonnement und rufst sie über ihren Namen auf. Dieser Weg ist optional, erfordert ein Azure-Abonnement und kann Kosten verursachen. Der Dienst nimmt Modelle nach einem [veröffentlichten Zeitplan für die Einstellung](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)außer Betrieb. Daher ist ein Modell, über das du in einem Paper oder einem älteren Tutorial gelesen hast, möglicherweise nicht mehr verfügbar. Prüfe, welches Modell und welche Version deine Bereitstellung verwendet und wann sie eingestellt werden.

Optionale Ergänzungen: Führe mit [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)ein kleines Modell auf deinem Computer aus oder teste mit [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompt Engineering

Da GPT mit riesigen Datenmengen trainiert wurde, um Sprache und Code zu verstehen, erzeugt es als Reaktion auf Eingaben Ausgaben (Eingabeaufforderungen). Eingabeaufforderungen sind Eingaben oder Abfragen an GPT, mit denen man den Modellen Aufgaben vorgibt, die sie anschließend ausführen sollen. Um ein gewünschtes Ergebnis zu erzielen, braucht man eine möglichst wirkungsvolle Eingabeaufforderung. Dazu wählt man passende Wörter, Formate, Formulierungen oder sogar Symbole aus. Dieser Ansatz heißt [Prompt Engineering](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Diese Dokumentation](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) enthält weitere Informationen zum Prompt Engineering.

## ✍️ Beispiel-Notebook: [Mit einem GPT-ähnlichen Modell experimentieren](GPT-PyTorch.ipynb)

Setze dein Lernen mit den folgenden Notebooks fort:

* [Text mit einem kleinen GPT-ähnlichen Modell und Hugging Face Transformers generieren](GPT-PyTorch.ipynb)

## Fazit

Neue allgemeine, vortrainierte Sprachmodelle bilden nicht nur die Sprachstruktur ab, sondern enthalten auch riesige Mengen natürlicher Sprache. Daher lassen sie sich effektiv für bestimmte NLP-Aufgaben in Zero-Shot- oder Few-Shot-Szenarien einsetzen.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->