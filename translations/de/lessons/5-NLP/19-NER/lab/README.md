# NER

Laboraufgabe aus dem [Lehrplan „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

In diesem Praktikum müssen Sie ein Modell zur Erkennung medizinischer benannter Entitäten trainieren.

## Der Datensatz

Zum Trainieren eines NER-Modells benötigen wir einen korrekt mit medizinischen Entitäten annotierten Datensatz. [Der BC5CDR-Datensatz](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) enthält annotierte Krankheits- und Chemikalienentitäten aus mehr als 1500 Artikeln. Sie können den Datensatz herunterladen, nachdem Sie sich auf der Website registriert haben.

Der BC5CDR-Datensatz sieht folgendermaßen aus:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

In diesem Datensatz stehen in den ersten beiden Zeilen der Titel und das Abstract eines Artikels. Danach folgen einzelne Entitäten mit ihren Anfangs- und Endpositionen innerhalb des Titel- und Abstractblocks. Zusätzlich zum Entitätstyp erhalten Sie die Ontologie-ID dieser Entität innerhalb einer medizinischen Ontologie.

Sie müssen etwas Python-Code schreiben, um diese Daten in eine BIO-Kodierung umzuwandeln.

## Das Netzwerk

Ein erster Versuch zur Erkennung benannter Entitäten lässt sich mit einem LSTM-Netzwerk durchführen, wie in unserem Beispiel aus der Lektion. Bei NLP-Aufgaben jedoch erzielen [Transformer-Architekturen](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))und insbesondere [BERT-Sprachmodelle](https://en.wikipedia.org/wiki/BERT_(language_model)) deutlich bessere Ergebnisse. Vortrainierte BERT-Modelle verstehen die allgemeine Struktur einer Sprache und lassen sich mit relativ kleinen Datensätzen und geringem Rechenaufwand für bestimmte Aufgaben feinabstimmen.

Da wir NER in einem medizinischen Anwendungsfall einsetzen möchten, bietet sich ein BERT-Modell an, das mit medizinischen Texten trainiert wurde. Microsoft Research hat ein vortrainiertes Modell namens [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (früher *PubMedBERT*; siehe die [Veröffentlichung](https://arxiv.org/abs/2007.15779)). Es wurde von Grund auf mit Abstracts aus dem [PubMed](https://pubmed.ncbi.nlm.nih.gov/) Repository vortrainiert.

Der *de facto* Standard für das Training von Transformer-Modellen ist die [Transformers-Bibliothek von Hugging Face](https://huggingface.co/) . Sie enthält auch ein Repository mit von der Community gepflegten vortrainierten Modellen, darunter BiomedBERT. Um dieses Modell zu laden und zu verwenden, benötigen wir nur ein paar Codezeilen:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Damit erhalten wir das `model` selbst, das für die Token-Klassifizierungsaufgabe mit `classes` Klassen sowie dem `tokenizer` Objekt erstellt wurde, das den Eingabetext in Tokens aufteilen kann. Sie müssen den Datensatz unter Berücksichtigung der BiomedBERT-Tokenisierung in das BIO-Format umwandeln. Sie können [diesen Python-Codeabschnitt](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) als Inspiration verwenden.

## Fazit

Diese Aufgabe kommt der tatsächlichen Aufgabe sehr nahe, vor der Sie wahrscheinlich stehen werden, wenn Sie tiefere Einblicke in große Mengen natürlichsprachlicher Texte gewinnen möchten. In unserem Fall können wir unser trainiertes Modell auf den [Datensatz mit COVID-bezogenen Artikeln](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) anwenden und sehen, welche Erkenntnisse wir gewinnen können. [Dieser Blogbeitrag](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) und [dieser Artikel](https://www.mdpi.com/2504-2289/6/1/4) beschreiben, welche Forschung sich mithilfe von NER mit diesem Korpus von Artikeln durchführen lässt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->