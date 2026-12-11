# Verarbeitung natürlicher Sprache

![Zusammenfassung von NLP-Aufgaben in einer Skizze](../../../../translated_images/de/ai-nlp.b22dcb8ca4707cea.webp)

In diesem Abschnitt konzentrieren wir uns darauf, neuronale Netze für Aufgaben im Zusammenhang mit **Verarbeitung natürlicher Sprache (NLP)**. zu verwenden. Es gibt viele NLP-Probleme, die Computer lösen können sollen:

* **Textklassifizierung** ist ein typisches Klassifizierungsproblem für Textsequenzen. Beispiele sind die Klassifizierung von E-Mail-Nachrichten als Spam oder Nicht-Spam sowie die Kategorisierung von Artikeln in Sport, Wirtschaft, Politik usw. Auch bei der Entwicklung von Chatbots müssen wir oft verstehen, was ein Benutzer sagen wollte – in diesem Fall befassen wir uns mit der **Intent-Klassifizierung**. Oft müssen wir bei der Intent-Klassifizierung mit vielen Kategorien umgehen.
* **Sentimentanalyse** ist ein typisches Regressionsproblem, bei dem wir eine Zahl zuordnen müssen, die (für ein Sentiment) steht, das angibt, wie positiv/oder negativ die Bedeutung eines Satzes ist. Eine fortgeschrittenere Variante der Sentimentanalyse ist die **aspektbasierte Sentimentanalyse** (ABSA), bei der wir das Sentiment nicht dem gesamten Satz, sondern verschiedenen Teilen davon zuordnen, (den Aspekten,)z. B. *„In diesem Restaurant hat mir die Küche gefallen, aber das Ambiente war schrecklich“*.
* **Erkennung benannter Entitäten** (NER) bezeichnet das Problem, bestimmte Entitäten aus Text zu extrahieren. Zum Beispiel müssen wir möglicherweise verstehen, dass im Satz *„Ich muss morgen nach Paris fliegen“* das Wort *„morgen“* für DATE steht und *„Paris“* ein LOCATION ist.  
* **Schlüsselwortextraktion** ähnelt NER, aber wir müssen automatisch Wörter extrahieren, die für die Bedeutung des Satzes wichtig sind, ohne vorher für bestimmte Entitätstypen trainiert worden zu sein.
* **Text-Clustering** kann nützlich sein, wenn wir ähnliche Sätze gruppieren möchten, zum Beispiel ähnliche Anfragen in Gesprächen mit dem technischen Support.
* **Fragebeantwortung** bezeichnet die Fähigkeit eines Modells, eine bestimmte Frage zu beantworten. Das Modell erhält eine Textpassage und eine Frage als Eingaben und muss eine Stelle im Text angeben, an der die Antwort auf die Frage enthalten ist (oder manchmal den Antworttext generieren).
* **Textgenerierung** ist die Fähigkeit eines Modells, neuen Text zu generieren. Sie kann als Klassifizierungsaufgabe betrachtet werden, bei der der nächste Buchstabe vorhergesagt wird/oder das nächste Wort auf Grundlage eines bestimmten *Text-Prompts*. Fortgeschrittene Textgenerierungsmodelle wie GPT-3 können mithilfe einer Technik namens [Prompt-Programmierung](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) oder [Prompt-Engineering](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Textzusammenfassung** ist eine Technik, bei der ein Computer langen Text „liest“ und ihn in wenigen Sätzen zusammenfasst.
* **Maschinelle Übersetzung** kann als Kombination aus Textverständnis in einer Sprache und Textgenerierung in einer anderen betrachtet werden.

Anfangs wurden die meisten NLP-Aufgaben mit traditionellen Methoden wie Grammatiken gelöst. Bei der maschinellen Übersetzung wurden beispielsweise Parser verwendet, um den ursprünglichen Satz in einen Syntaxbaum umzuwandeln. Anschließend wurden übergeordnete semantische Strukturen extrahiert, um die Bedeutung des Satzes darzustellen. Auf Grundlage dieser Bedeutung und der Grammatik der Zielsprache wurde dann das Ergebnis generiert. Heutzutage lassen sich viele NLP-Aufgaben mit neuronalen Netzen effektiver lösen.

> Viele klassische NLP-Methoden werden mit [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) implementiert. Für diese Python-Bibliothek gibt es ein großartiges [NLTK-Buch](https://www.nltk.org/book/) online, das behandelt, wie verschiedene NLP-Aufgaben mit NLTK gelöst werden können.

In unserem Kurs konzentrieren wir uns hauptsächlich darauf, neuronale Netze für NLP zu verwenden, und verwenden NLTK, wo nötig.

Wir haben bereits gelernt, wie neuronale Netze für tabellarische Daten und Bilder eingesetzt werden. Der Hauptunterschied zwischen diesen Datentypen und Text besteht darin, dass Text eine Sequenz variabler Länge ist, während die Eingabegröße bei Bildern im Voraus bekannt ist. Während Faltungsnetzwerke Muster aus Eingabedaten extrahieren können, sind Muster in Text komplexer. Beispielsweise kann eine Verneinung beliebig viele Wörter vom Subjekt entfernt stehen (z. B. *„Ich mag keine Orangen“*, im Gegensatz zu *„Ich mag diese großen, bunten, leckeren Orangen nicht“*), was dennoch als ein einziges Muster interpretiert werden sollte. Um Sprache zu verarbeiten, müssen wir daher neue Typen neuronaler Netze einführen, etwa *rekurrente Netze* und *Transformer.*.

## Bibliotheken installieren

Wenn Sie für diesen Kurs eine lokale Python-Installation verwenden, müssen Sie möglicherweise alle erforderlichen Bibliotheken für NLP mit den folgenden Befehlen installieren:

**Für PyTorch**
```bash
pip install -r requirements-pytorch.txt
```
**Für TensorFlow**
```bash
pip install -r requirements-tf.txt
```

> Sie können NLP mit TensorFlow ausprobieren auf [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## GPU-Warnung

In diesem Abschnitt trainieren wir in einigen Beispielen recht große Modelle.
* **Computer mit GPU verwenden**: Es empfiehlt sich, Ihre Notebooks auf einem Computer mit GPU auszuführen, um bei der Arbeit mit großen Modellen Wartezeiten zu verkürzen.
* **GPU-Speicherbeschränkungen**: Die Ausführung auf einer GPU kann dazu führen, dass der GPU-Speicher ausgeht, insbesondere beim Training großer Modelle.
* **GPU-Speicherverbrauch**: Die während des Trainings verbrauchte GPU-Speichermenge hängt von verschiedenen Faktoren ab, unter anderem von der Minibatch-Größe.
* **Minibatch-Größe minimieren**: Wenn GPU-Speicherprobleme auftreten, sollten Sie als mögliche Lösung die Minibatch-Größe in Ihrem Code verringern.
* **Freigabe von GPU-Speicher durch TensorFlow**: Ältere TensorFlow-Versionen geben den GPU-Speicher möglicherweise nicht korrekt frei, wenn mehrere Modelle innerhalb eines Python-Kernels trainiert werden. Um die GPU-Speichernutzung effektiv zu verwalten, können Sie TensorFlow so konfigurieren, dass GPU-Speicher nur bei Bedarf zugewiesen wird.
* **Code einfügen**: Damit TensorFlow die GPU-Speicherzuweisung nur bei Bedarf erhöht, fügen Sie den folgenden Code in Ihre Notebooks ein:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Wenn Sie NLP aus der Perspektive des klassischen ML kennenlernen möchten, besuchen Sie [diese Reihe von Lektionen](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## In diesem Abschnitt
In diesem Abschnitt lernen wir Folgendes:

* [Text als Tensoren darstellen](13-TextRep/README.md)
* [Worteinbettungen](14-Embeddings/README.md)
* [Sprachmodellierung](15-LanguageModeling/README.md)
* [Rekurrente neuronale Netze](16-RNN/README.md)
* [Generative Netze](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->