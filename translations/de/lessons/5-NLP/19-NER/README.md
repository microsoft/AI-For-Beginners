# Erkennung benannter Entitäten

Bisher haben wir uns hauptsächlich auf eine NLP-Aufgabe konzentriert – die Klassifikation. Es gibt jedoch auch andere NLP-Aufgaben, die sich mit neuronalen Netzen lösen lassen. Eine davon ist die **[Erkennung benannter Entitäten](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), bei der bestimmte Entitäten in Texten erkannt werden, etwa Orte, Personennamen, Zeiträume, chemische Formeln und so weiter.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Beispiel für die Verwendung von NER

Angenommen, Sie möchten einen Chatbot in natürlicher Sprache entwickeln, ähnlich einem Sprachassistenten wie Amazon Alexa. Intelligente Chatbots funktionieren so, dass sie *verstehen* möchten, was der Benutzer will, indem sie den Eingabesatz einer Textklassifikation unterziehen. Das Ergebnis dieser Klassifikation ist die sogenannte **Intention**, , die bestimmt, was ein Chatbot tun soll.

<img alt="Bot NER" src="../../../../../translated_images/de/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Bild vom Autor

Ein Benutzer kann jedoch als Teil seiner Formulierung einige Parameter angeben. Wenn sie beispielsweise nach dem Wetter fragt, kann sie einen Ort oder ein Datum nennen. Ein Bot sollte diese Entitäten verstehen und die entsprechenden Parameterfelder ausfüllen können, bevor er die Aktion ausführt. Genau hier kommt NER ins Spiel.

> ✅ Ein weiteres Beispiel wäre die [Analyse medizinischer Fachartikel](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Zu den wichtigsten Dingen, nach denen wir suchen müssen, gehören bestimmte medizinische Begriffe wie Krankheiten und medizinische Substanzen. Eine kleine Zahl von Krankheiten lässt sich vermutlich durch eine Teilstringsuche extrahieren; komplexere Entitäten wie chemische Verbindungen und Medikamentennamen erfordern jedoch einen komplexeren Ansatz.

## NER als Tokenklassifikation

NER-Modelle sind im Wesentlichen **Tokenklassifikationsmodelle**, , denn für jedes Eingabetoken müssen wir entscheiden, ob es zu einer Entität gehört und, falls ja, zu welcher Entitätsklasse.

Betrachten wir den folgenden Titel eines Fachartikels:

**Trikuspidalklappeninsuffizienz** und **Lithiumcarbonat** **toxizität** bei einem Neugeborenen.

Die Entitäten sind hier:

* Trikuspidalklappeninsuffizienz ist eine Krankheit (`DIS`)
* Lithiumcarbonat ist eine chemische Substanz (`CHEM`)
* Toxizität ist ebenfalls eine Krankheit (`DIS`)

Beachten Sie, dass sich eine Entität über mehrere Tokens erstrecken kann. Außerdem müssen wir, wie in diesem Fall, zwischen zwei aufeinanderfolgenden Entitäten unterscheiden. Daher werden üblicherweise zwei Klassen für jede Entität verwendet – eine kennzeichnet das erste Token der Entität (oft wird das `B-` Präfix verwendet, um den **B**eginn zu kennzeichnen), und eine andere kennzeichnet die Fortsetzung einer Entität (`I-`mit **I**für ein inneres Token). Außerdem verwenden wir `O` als Klasse für alle **a**nderen Tokens. Diese Token-Markierung wird als [BIO-Tagging](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (oder IOB-Tagging)bezeichnet. Mit Tags versehen sieht unser Titel dann so aus:

Token | Tag
------|-----
Trikuspidal | B-DIS
klappe | I-DIS
insuffizienz | I-DIS
und | O
Lithium | B-CHEM
carbonat | I-CHEM
toxizität | B-DIS
bei | O
einem | O
Neu | O
geborenen | O
. | O

### BIO-Tags lesen und schreiben

Das `B-` Präfix ermöglicht es uns, zwei Entitäten desselben Typs zu unterscheiden, die direkt nebeneinanderstehen, denn ein neues `B-` Tag beginnt immer eine neue Entität. Sehen wir uns ein allgemeines Beispiel mit Personen- (`PER`)Organisations- (`ORG`) und Orts (`LOC`) entitäten an:

Token | Tag | Kommentar
------|-----|--------
Angela | B-PER | Hier beginnt eine neue Personenentität
Merkel | I-PER | … und wird fortgesetzt
besuchte | O | gehört zu keiner Entität
die | O |
Vereinten | B-ORG | Hier beginnt eine neue Organisationsentität
Nationen | I-ORG | … und wird fortgesetzt
in | O |
New | B-LOC | Hier beginnt eine neue Ortsentität
York | I-LOC | … und wird fortgesetzt
. | O |

Die Rückumwandlung von Tags in Entitäten ist eine einfache Schleife: Bei jedem `B-X`eine neue Entität beginnen und bei jedem `I-X` desselben Typs erweitern; bei `O` (oder bei der nächsten Entität schließen). Ein Modell kann ein verwaistes `I-X`ausgeben: ein Inside-Tag ohne eine vorhergehende Entität dieses Typs. Wie bei `seqeval`wird es bei der Standardauswertung als Beginn einer neuen Entität behandelt, auch wenn sich der Entitätstyp ändert:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Wenn man dies auf die obige Tabelle anwendet, erhält man `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Für `["met", "Angela", "Merkel", "."]` mit den Tags `O I-PER I-PER O`gibt der Decoder `[("PER", "Angela Merkel")]`zurück. Gegenüber den Gold-Tags `O B-PER I-PER O`, `seqeval` ergibt sich F1 = 1.0: Die zurückgegebene Entität und die bewertete Entität stimmen überein. Wenn `I-ORG` folgt `I-PER`, beginnt damit eine Organisation, statt die Person zu erweitern.

Das oben beschriebene Schema wird manchmal IOB2 genannt. Man kann auch auf *IOB1* (stoßen, bei dem `B-` nur verwendet wird, um zwei benachbarte Entitäten desselben Typs zu trennen,) sowie auf *BIOES* (, das `E-` für das **E**nde einer Entität und `S-` für **S**Ein-Token-Entitäten)hinzufügt. Die Grundideen sind dieselben; achten Sie nur darauf, beim Training und bei der Auswertung durchgehend dasselbe Schema zu verwenden.

Da wir eine Eins-zu-eins-Zuordnung zwischen Tokens und Klassen herstellen müssen, können wir ein rechts abgebildetes **Many-to-Many-** Neuronales Netzmodell trainieren:

![Abbildung mit gängigen rekurrenten neuronalen Netzwerkarchitekturen.](../../../../../translated_images/de/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Bild aus [diesem Blogbeitrag](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) von [Andrej Karpathy](http://karpathy.github.io/). NER-Tokenklassifikationsmodelle entsprechen der ganz rechten Netzwerkarchitektur in dieser Abbildung.*

## NER-Modelle trainieren

Da ein NER-Modell im Wesentlichen ein Tokenklassifikationsmodell ist, können wir dafür bereits bekannte RNNs verwenden. In diesem Fall gibt jeder Block des rekurrenten Netzwerks eine Tag-ID zurück. Das [TensorFlow-Notebook](NER-TF.ipynb) zeigt, wie man ein LSTM für die Tokenklassifikation trainiert.

### Einen vortrainierten Transformer feinabstimmen

LSTMs sind ein guter Ausgangspunkt, aber in der Praxis werden die meisten modernen NER-Systeme mit einem vortrainierten Transformer wie [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (feinabgestimmt (siehe die [vorherigen Lektionen](../18-Transformers/README.md))). Das vortrainierte Modell „kennt“ bereits viel über die Sprache, sodass ein relativ kleiner annotierter Datensatz und ein moderater Trainingsaufwand ausreichen. Das Vorgehen lautet:

1. Nehmen Sie ein vortrainiertes Modell und setzen Sie eine kleine Klassifikationsschicht auf **jeden** Ausgabevektor eines Tokens (in der [Hugging-Face-Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) Bibliothek; diese heißt `AutoModelForTokenClassification`). Die Anzahl der Ausgabeklassen beträgt `2 * (number of entity types) + 1`: eine `B-` und eine `I-` Klasse für jeden Entitätstyp, dazu `O`.
2. Wandeln Sie Ihren Datensatz in Wörter mit BIO-Tags um und tokenisieren Sie ihn mit dem Tokenizer des vortrainierten Modells (mehr dazu im nächsten Abschnitt).
3. Trainieren Sie mit dem üblichen Kreuzentropieverlust, der für jedes Token berechnet wird, und verwenden Sie eine kleine Lernrate (etwa `2e-5` bis `5e-5`) über einige Epochen.
4. Bewerten Sie das Modell anhand von Metriken auf Entitätsebene (siehe unten) auf einem zurückgehaltenen Datensatz und wenden Sie es auf Ihre eigenen Sätze an.

### Subword-Tokens und Label-Ausrichtung

Dabei gibt es eine praktische Schwierigkeit. Transformer-Modelle verarbeiten keine vollständigen Wörter, sondern **Subword-Tokens**: . Ein seltenes Wort wird in mehrere Teile zerlegt, und spezielle Tokens wie `[CLS]` und `[SEP]` werden dem Satz hinzugefügt. Dadurch stimmt die Anzahl der Tokens nicht mehr mit der Anzahl der Tags auf Wortebene überein! . Zum Beispiel zerlegt ein allgemeiner BERT-Tokenizer das Wort `Tricuspid` in `Tri`, `##cus` und `##pid` (das `##` Präfix kennzeichnet die Fortsetzung eines Wortes), daher müssen wir entscheiden, was mit dem einzelnen Tag geschehen soll, `B-DIS` der zu diesem Wort gehört.

Der Tokenizer hilft uns dabei: Er kann angeben, von welchem ursprünglichen Wort jedes Token stammt (`word_ids()` in Hugging Face Tokenizers). Die gängigste Strategie ist:

* Das Label des Wortes dem **ersten** Subword-Token zuweisen;
* allen anderen Tokens den speziellen Wert `-100` zuweisen ((spezielle Tokens und Fortsetzungsstücke)). Dies ist der Wert, den der Kreuzentropieverlust von PyTorch standardmäßig ignoriert. Diese Positionen tragen daher nicht zum Trainingsverlust bei und werden bei der Auswertung übersprungen.

Token | Wort | Für das Training verwendetes Label
------|------|------------------------
[CLS] | *(speziell)* | -100
Tri | Trikuspidalklappeninsuffizienz | B-DIS
##cus | Trikuspidalklappeninsuffizienz | -100
##pid | Trikuspidalklappeninsuffizienz | -100
Klappe | Klappe | I-DIS
[SEP] | *(speziell)* | -100

Eine weitere Möglichkeit besteht darin, alle Wortteile zu labeln und `B-DIS` in `I-DIS` für die Fortsetzungsteile zu ändern. Unabhängig davon, wofür Sie sich entscheiden: Bei der Vorhersage lesen Sie das Tag des ersten Subwords als Tag des gesamten Wortes. Das [Beispiel-Notebook](NER-PyTorch.ipynb) zeigt, wie sich diese Ausrichtung in der Praxis umsetzen lässt.

## NER-Modelle bewerten

Wie erkennen wir, ob ein NER-Modell gut ist? Als Erstes könnten wir die **Token-Genauigkeit**: messen, also den Prozentsatz der Tokens mit dem korrekten Tag. Leider ist diese Zahl sehr irreführend, da in den meisten Texten die überwiegende Mehrheit der Tokens `O` (im gängigen CoNLL-2003-Datensatz sind es mehr als 80 %)ist. Ein „Modell“, das immer `O` ausgibt, hätte eine hohe Genauigkeit, ohne auch nur eine einzige Entität zu finden!

Wirklich wichtig ist für uns, ob wir vollständige **Entitäten**. gefunden haben. Bei der **Bewertung auf Entitätsebene** zählt eine vorhergesagte Entität nur dann als korrekt, wenn sowohl ihre Grenzen *als auch* ihr Typ genau mit einer tatsächlichen (Gold-) Entität übereinstimmen. Dann können wir Folgendes zählen:

* **Richtig-positive Fälle (TP)**: vorhergesagte Entitäten, die genau mit einer Gold-Entität übereinstimmen;
* **Falsch-positive Fälle (FP)**: vorhergesagte Entitäten, die mit keiner Gold-Entität übereinstimmen;
* **Falsch-negative Fälle (FN)**: Gold-Entitäten, die das Modell übersehen hat.

Daraus berechnen wir **Präzision** = TP / (TP + FP) (wie viele der gefundenen Entitäten korrekt sind), **Recall** = TP / (TP + FN) (wie viele der tatsächlichen Entitäten gefunden wurden)und **F1**, , das harmonische Mittel aus Präzision und Recall: 2 × * Präzision × * Recall / (Präzision + Recall).

Sehen wir uns an, wie das bei einem kurzen Satz funktioniert:

Token | Barack | Obama | wurde | geboren | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Gold | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Vorhergesagt | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Das Modell klassifiziert 7 von 9 Tokens richtig (78 % Token-Genauigkeit). Die Gold-Entitäten sind `Barack Obama` (PER), `Honolulu` (LOC) und `Hawaii` (LOC). Das Modell hat `Obama` (PER), `Honolulu` und `Hawaii`gefunden. Nur die letzten beiden stimmen exakt überein, also TP = 2, FP = 1 (`Obama`, falsche Grenzen), FN = 1 (`Barack Obama`), und Präzision = Recall = F1 = 2/3 ≈ 0,67. Eine leicht falsche Grenze zählt als vollständiger Fehlschlag. Deshalb sind Werte auf Entitätsebene in der Regel niedriger als die Token-Genauigkeit – und deutlich aussagekräftiger.

Sie müssen dies nicht selbst implementieren: Die [`seqeval`](https://github.com/chakki-works/seqeval) Bibliothek berechnet Präzision, Recall und F1 auf Entitätsebene aus Listen von BIO-Tags, sowohl für jeden Entitätstyp einzeln als auch insgesamt:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Bei mehreren Entitätstypen können Sie die Werte der einzelnen Typen auf verschiedene Arten mitteln (*Beim Mikro-* Mittelwert werden alle Entitäten zusammengezählt; beim *Makro-* Mittelwert werden alle Typen gleich gewichtet). Welche Variante würden Sie wählen, wenn ein seltener Entitätstyp für Ihre Anwendung besonders wichtig ist?

## ✍️ Beispiel-Notebooks: NER

Setzen Sie Ihr Lernen mit den folgenden Notebooks fort:

* [NER mit TensorFlow](NER-TF.ipynb)
* [NER mit PyTorch und Transformers](NER-PyTorch.ipynb) – Feinabstimmung eines kleinen vortrainierten Transformers (DistilBERT) auf einer Teilmenge von CoNLL-2003

Verwende für das PyTorch-Notebook Python 3.11 oder 3.12 in einer separaten Umgebung, getrennt von den TensorFlow-Lektionen. Erstelle in diesem Ordner eine Umgebung mit `python -m venv .venv` (Überprüfe `python --version` zuerst). Installiere die Pakete für die Lektion mit dem Befehl für dein Betriebssystem:

| Betriebssystem | Installationsbefehl |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS oder Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Öffne das Notebook in VS Code oder deiner vorhandenen Jupyter-Installation und wähle den Kernel dieser `.venv` Umgebung aus. Lege das Arbeitsverzeichnis des Notebooks in diesem Ordner für die Lektion fest. Die erste Notebook-Zelle führt außerdem `%pip install -r requirements.txt`aus; es gibt keine versteckten, nicht festgelegten Installationen. Für das erstmalige Herunterladen der Pakete, des Datensatzes und der Modelle ist Internetzugang erforderlich. Das Standarde Experiment verwendet 2.000 Trainingssätze für 3 Epochen sowie jeweils 500 Sätze für Validierung und Test.

In dieser Lektion werden NumPy 2 und PyArrow gemeinsam festgelegt, da die aktuellen PyArrow-Wheels NumPy 2 benötigen. Installiere diesen Paketstapel nicht in der Gensim-Umgebung des Kurses, für die NumPy 1 erforderlich ist.

**VOLLSTÄNDIG AUSGEFÜHRT, 2026-12-12:** Alle 17 Codezellen wurden mit den Standardeinstellungen in Linux Docker auf einer CPU ausgeführt, mit Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 und PyArrow 26.0.1. Das Notebook benötigte 630.29 Sekunden (etwa 10,5 Minuten), mit zwei Berechnungsthreads und einer Beschränkung des Containers auf vier CPUs. Die Präzision der Entitäten bei der Validierung/der Recall/und der F1-Wert lagen bei 0.860/0.868/0.864; der F1-Wert der Entitäten im Test betrug 0.829. Die Token-Genauigkeit bei der Validierung lag bei 97,7 %, gegenüber 83,6 % bei der stets erfolgenden Vorhersage von `O`. Dies sind die Ergebnisse eines einzelnen Durchlaufs mit festgelegtem Seed, keine garantierten Werte oder ein Hardware-Benchmark. Im Beispiel mit dem benutzerdefinierten Satz wurde `Eiffel Tower` fälschlicherweise als Organisation klassifiziert.

Führe die Regressionstests für den Decoder vom Stammverzeichnis des Repositorys aus mit `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **VOLLSTÄNDIG AUSGEFÜHRT:** Alle vier Tests wurden in derselben Umgebung bestanden. Dabei wurden sowohl der Ausschnitt aus dieser Lektion als auch das Notebook überprüft mit `seqeval`. Um das vollständige Notebook mit einer ausgeführten Kopie und einem JSON-Bericht erneut auszuführen, verwende den [Notebook-Harness](../../../etc/notebook-tests/README.md); dessen Abhängigkeiten für die Ausführung sind von den Anforderungen dieser Lektion getrennt. Das Training unter nativem Windows, macOS und auf einer GPU wurde **NICHT AUSGEFÜHRT**: Diese Prüfung erfolgte ausschließlich auf einer Linux-Docker-CPU. Das TensorFlow-Notebook und die optionalen Challenge-Varianten wurden nicht geändert oder erneut ausgeführt.

**Prüfung des Modells mit offenen Gewichten, 2026-12-12.** Modell und Tokenizer werden beide geladen `distilbert/distilbert-base-cased` bei Revision `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, unter Verwendung von Safetensors-Gewichten. Die [vom Herausgeber festgelegte Modellkarte](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) und die [aktuelle Transformers-Dokumentation](https://huggingface.co/docs/transformers/model_doc/distilbert) beschreiben die Unterstützung der Token-Klassifizierung. Der Herausgeber nennt keine Termine für Veraltung oder Einstellung. Angaben zum Lebenszyklus und zur Verfügbarkeit in sechs Monaten sind daher **NICHT VERIFIZIERT**. Dies ist eine lokale Übung und keine Freigabe für den Lebenszyklus eines gehosteten Modells. Auch der Datensatz ist auf eine Revision festgelegt `3a0c0677d3177b6122fceed3239dda7a5de6a514`; lies seine [Datensatzkarte und Lizenz](https://huggingface.co/datasets/tomaarsen/conll2003) durch, bevor du ihn anderweitig verwendest.

> **Der Datensatz.** `NER-TF.ipynb` wird anhand des Kaggle-Datensatzes [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)trainiert. Die Datei `ner_dataset.csv` ist nicht in diesem Repository enthalten: Lade sie von Kaggle herunter und lege sie vor der Ausführung neben das Notebook.

## Fazit

Ein NER-Modell ist ein **Token-Klassifizierungsmodell**, Das bedeutet, dass es für die Token-Klassifizierung verwendet werden kann. Dies ist eine sehr häufige NLP-Aufgabe, mit der bestimmte Entitäten in Texten erkannt werden können, darunter Orte, Namen, Datumsangaben und mehr.

## 🚀 Herausforderung

Bearbeite die unten verlinkte Aufgabe, um ein Modell zur Erkennung benannter Entitäten für medizinische Begriffe zu trainieren, und probiere es anschließend mit einem anderen Datensatz aus.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Wiederholung und Selbststudium

Lies den Blogbeitrag [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) und arbeite den Abschnitt „Further Reading“ in diesem Artikel durch, um dein Wissen zu vertiefen.

## [Aufgabe](lab/README.md)

In der Aufgabe zu dieser Lektion musst du ein Modell zur Erkennung medizinischer Entitäten trainieren. Du kannst mit dem Training eines LSTM-Modells beginnen, wie in dieser Lektion beschrieben, und anschließend das BERT-Transformermodell verwenden. Lies [die Anweisungen](lab/README.md) für alle Details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->