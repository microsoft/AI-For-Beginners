# Verarbeitung natürlicher Sprache

![Zusammenfassung von NLP-Aufgaben in einer Skizze](../../../../translated_images/de/ai-nlp.b22dcb8ca4707cea.webp)

In diesem Abschnitt konzentrieren wir uns darauf, neuronale Netze für Aufgaben im Bereich der **Verarbeitung natürlicher Sprache (NLP)**. Es gibt viele NLP-Probleme, die Computer lösen können sollen:

* **Textklassifikation** ist ein typisches Klassifikationsproblem für Textsequenzen. Beispiele sind die Klassifizierung von E-Mail-Nachrichten als Spam oder kein Spam sowie die Einordnung von Artikeln in Kategorien wie Sport, Wirtschaft oder Politik. Auch bei der Entwicklung von Chatbots müssen wir oft verstehen, was ein Nutzer sagen wollte – in diesem Fall geht es um die **Intent-Klassifikation**. Bei der Intent-Klassifikation müssen wir oft mit vielen Kategorien umgehen.
* **Sentimentanalyse** ermittelt die Stimmung eines Textes. Dabei kann es sich um eine Klassifikationsaufgabe handeln (zum Beispiel positiv oder negativ) oder um eine Regressionsaufgabe (bei der ein kontinuierlicher Wert vorhergesagt wird). Bei der **aspektbasierten Sentimentanalyse** (ABSA), ordnen wir verschiedenen Aspekten eine Stimmung zu, zum Beispiel: *In diesem Restaurant hat mir die Küche gefallen, aber das Ambiente war schrecklich*.
* **Erkennung benannter Entitäten** (NER) bezeichnet die Aufgabe, bestimmte Entitäten aus einem Text zu extrahieren. Zum Beispiel möchten wir in der Wendung *Ich muss morgen nach Paris fliegen* verstehen, dass das Wort *morgen* für ein DATUM steht und *Paris* ein ORT ist.  
* **Schlüsselwortextraktion** ähnelt der Erkennung benannter Entitäten, aber dabei müssen wir automatisch Wörter extrahieren, die für die Bedeutung des Satzes wichtig sind, ohne vorheriges Training für bestimmte Entitätstypen.
* **Text-Clustering** kann nützlich sein, wenn wir ähnliche Sätze gruppieren möchten, zum Beispiel ähnliche Anfragen in technischen Supportgesprächen.
* **Fragebeantwortung** bezeichnet die Fähigkeit eines Modells, eine konkrete Frage zu beantworten. Das Modell erhält als Eingabe eine Textpassage und eine Frage und muss eine Stelle im Text angeben, an der die Antwort auf die Frage enthalten ist (oder manchmal den Antworttext generieren).
* **Textgenerierung** ist die Fähigkeit eines Modells, neuen Text zu erzeugen. Sie lässt sich als Klassifikationsaufgabe betrachten, bei der der nächste Buchstabe vorhergesagt wird/oder das nächste Wort auf Grundlage eines *Texteingabe*. Fortgeschrittene Textgenerierungsmodelle, sogenannte Large Language Models (die GPT-Familie ist ein Beispiel dafür, siehe [Lektion 20](./20-LangModels/README.md)), können mithilfe einer Technik namens auch andere NLP-Aufgaben wie Klassifikation lösen [Prompt-Programmierung](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) oder [Prompt Engineering](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Textzusammenfassung** ist eine Technik, mit der ein Computer einen langen Text „liest“ und in wenigen Sätzen zusammenfasst.
* **Maschinelle Übersetzung** lässt sich als Kombination aus dem Textverständnis in einer Sprache und der Textgenerierung in einer anderen Sprache betrachten.

Ursprünglich wurden die meisten NLP-Aufgaben mit traditionellen Methoden wie Grammatiken gelöst. Bei der maschinellen Übersetzung wurden beispielsweise Parser verwendet, um den Ausgangssatz in einen Syntaxbaum umzuwandeln. Anschließend wurden übergeordnete semantische Strukturen extrahiert, um die Bedeutung des Satzes darzustellen. Auf Grundlage dieser Bedeutung und der Grammatik der Zielsprache wurde dann das Ergebnis generiert. Heutzutage lassen sich viele NLP-Aufgaben mit neuronalen Netzen effektiver lösen.

> Viele klassische NLP-Methoden sind in [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) einer Python-Bibliothek, implementiert. Außerdem gibt es ein hervorragendes [NLTK-Buch](https://www.nltk.org/book/) online, das erläutert, wie sich verschiedene NLP-Aufgaben mit NLTK lösen lassen.

In unserem Kurs konzentrieren wir uns hauptsächlich auf den Einsatz neuronaler Netze für NLP und verwenden NLTK bei Bedarf.

Wir haben bereits gelernt, wie neuronale Netze für tabellarische Daten und Bilder eingesetzt werden. Der wichtigste Unterschied zwischen diesen Datentypen und Text besteht darin, dass Text eine Sequenz variabler Länge ist, während die Eingabegröße bei Bildern im Voraus bekannt ist. Faltungsnetzwerke können zwar Muster aus Eingabedaten extrahieren, doch sind Muster in Text komplexer. Beispielsweise kann eine Verneinung beliebig viele Wörter vom Subjekt getrennt sein (z. B. *Ich mag keine Orangen*, gegenüber *Ich mag diese großen, bunten, leckeren Orangen nicht*), und das sollte trotzdem als ein einziges Muster interpretiert werden. Für den Umgang mit Sprache müssen wir daher neue Arten neuronaler Netze einführen, zum Beispiel *rekurrente Netzwerke* und *Transformer*.

## Bibliotheken installieren

Die PyTorch-Anforderungen (`requirements-pytorch.txt`) und die TensorFlow-Anforderungen (`requirements-tf.txt`) wurden für die aktuellen Notebooks aktualisiert. Insbesondere gilt:

* Die PyTorch-Notebooks verwenden nicht mehr `torchtext`, dessen [Entwicklung eingestellt wurde](https://docs.pytorch.org/text/stable/). Daten und Vokabulare werden mit dem kleinen Hilfsprogramm im jeweiligen Unterrichtsordner erstellt, und die GloVe-Vektoren im Embeddings-Notebook stammen aus `nlpdata.py` dem Hilfsprogramm in jedem Unterrichtsordner; die GloVe-Vektoren im Embeddings-Notebook stammen aus `gensim.downloader`.
* Die TensorFlow-Notebooks verwenden Keras 3 mit den in [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4)festgelegten Versionen. Die Datei enthält keinen Eintrag für Hugging Face Transformers: [Transformers v5 entfernt das TensorFlow-Backend](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), daher erstellt das TensorFlow-Transformer-Notebook seinen eigenen Transformer-Block und verwendet keine Hugging-Face-BERT-Modelle zur Feinabstimmung; verwende dafür das PyTorch-Notebook.
* `tensorflow_text` hat keine Windows-Wheels und wird daher nur unter Linux und macOS installiert. Keines der TensorFlow-Notebooks benötigt es.
* `tensorflow-datasets` importiert `importlib_resources` es, führt es aber nur für Python-Versionen unter 3.9 auf. Deshalb ist es sowohl in dieser Datei als auch in den Kursanforderungen enthalten. Außerdem ist PyArrow auf Version 25.0.0 festgelegt, damit es mit der NumPy-1.26-Umgebung des Kurses kompatibel bleibt. Die Stammdatei requirements verwendet jetzt dieselbe TensorFlow-2.21-Versionfamilie; bei älteren TensorFlow-2.17-Umgebungen kann es zu einem protobuf-Konflikt kommen (siehe [troubleshoot.md](../../troubleshoot.md)).
* Das TensorFlow-Notebook zur Erkennung benannter Entitäten benötigt die `ner_dataset.csv` Datei von [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), die du in den Notebook-Ordner herunterladen musst.

Verwende eine isolierte Umgebung und prüfe die Abhängigkeiten für das Notebook, das du auswählst. Für die beiden Frameworks gelten unterschiedliche Anforderungen.

**VOLLSTÄNDIG AUSGEFÜHRT:** Die aktuellen TensorFlow-Anforderungen wurden zusammen mit den Kurs- und Binder-Anforderungen in einem Linux-Docker-Container mit Python 3.11.18 und 3.12.16, NumPy 1.26.4 und SciPy 1.13.1 installiert. Vom Stammverzeichnis des Repositorys aus `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` wurden alle acht Offline-Prüfungen erfolgreich durchgeführt, einschließlich Datenaufbereitung, Tokenisierung, Training und Modellspeicherung.

**SMOKE-TEST AUSGEFÜHRT:** Frühere Versionen dieser Anforderungen wurden unter Python 3.13 installiert. Dabei liefen die sechs TensorFlow-Datasets-Notebooks und sieben PyTorch-Notebooks jeweils bis einschließlich ihrer ersten sechs Codezellen.

**NICHT AUSGEFÜHRT:** Die NLP-Notebooks wurden mit dem aktualisierten Stack nicht vollständig erneut ausgeführt. Einige laden Datensätze oder vortrainierte Modelle herunter (das Embeddings-Notebook lädt etwa 1,7 GB herunter), wofür möglicherweise viel Speicherplatz und Netzwerkzugriff erforderlich sind.

> Du kannst NLP mit TensorFlow auf [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Hinweise zum PyTorch-Hilfscode

Die PyTorch-Hilfsfunktionen reservieren im Vokabular des Datensatzes den Index 0 für Padding und den Index 1 für unbekannte Wörter. Wenn du ein externes Vokabular ohne `<unk>`verwendest, gib einen `unk` Index für `encode` an und stelle sicher, dass das Modell über eine entsprechende Embedding-Zeile verfügt. Der angegebene Epochenverlust ist der nach Stichproben gewichtete Durchschnitt der skalaren Batch-Verluste; Verluste mit Summenreduktion werden durch die Anzahl der Beispiele geteilt.

## GPU-Warnung

In diesem Abschnitt werden wir einige Beispiele mit recht großen Modellen trainieren.
* **Einen Computer mit GPU verwenden**: Es empfiehlt sich, deine Notebooks auf einem Computer mit GPU auszuführen, um bei der Arbeit mit großen Modellen die Wartezeiten zu verkürzen.
* **Begrenzter GPU-Speicher**: Bei der Ausführung auf einer GPU kann es passieren, dass der GPU-Speicher ausgeht, insbesondere beim Training großer Modelle.
* **GPU-Speicherverbrauch**: Der GPU-Speicherverbrauch während des Trainings hängt von verschiedenen Faktoren ab, darunter die Minibatch-Größe.
* **Minibatch-Größe verringern**: Wenn du Probleme mit dem GPU-Speicher hast, kannst du als mögliche Lösung die Minibatch-Größe in deinem Code verringern.
* **Freigabe von GPU-Speicher durch TensorFlow**: Ältere TensorFlow-Versionen geben GPU-Speicher möglicherweise nicht richtig frei, wenn innerhalb eines Python-Kernels mehrere Modelle trainiert werden. Um die GPU-Speichernutzung effektiv zu verwalten, kannst du TensorFlow so konfigurieren, dass GPU-Speicher nur bei Bedarf zugewiesen wird.
* **Code einfügen**: Damit TensorFlow GPU-Speicher nur bei Bedarf reserviert, füge den folgenden Code in deine Notebooks ein:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Wenn du NLP aus der Perspektive des klassischen maschinellen Lernens kennenlernen möchtest, besuche [diese Unterrichtsreihe](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## In diesem Abschnitt
In diesem Abschnitt lernen wir Folgendes:

* [Text als Tensoren darstellen](13-TextRep/README.md)
* [Wort-Embeddings](14-Embeddings/README.md)
* [Sprachmodellierung](15-LanguageModeling/README.md)
* [Rekurrente neuronale Netze](16-RNN/README.md)
* [Generative Netzwerke](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [Erkennung benannter Entitäten](19-NER/README.md)
* [Vortrainierte Large Language Models](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->