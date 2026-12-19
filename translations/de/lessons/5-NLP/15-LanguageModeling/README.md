# Sprachmodellierung

Semantische Einbettungen wie Word2Vec und GloVe sind tatsächlich ein erster Schritt hin zur **Sprachmodellierung** – dem Erstellen von Modellen, die irgendwie *verstehen* (oder *repräsentieren*) die Beschaffenheit der Sprache.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Die Grundidee der Sprachmodellierung besteht darin, die Modelle auf nicht gekennzeichneten Datensätzen auf unbeaufsichtigte Weise zu trainieren. Das ist wichtig, weil uns riesige Mengen an nicht gekennzeichnetem Text zur Verfügung stehen, während die Menge an gekennzeichnetem Text immer durch den Aufwand begrenzt wäre, den wir für die Kennzeichnung betreiben können. Meist können wir Sprachmodelle erstellen, die **fehlende Wörter vorhersagen** im Text, da sich ein zufälliges Wort im Text leicht maskieren und als Trainingsbeispiel verwenden lässt.

## Einbettungen trainieren

In unseren vorherigen Beispielen haben wir vortrainierte semantische Einbettungen verwendet, aber es ist interessant zu sehen, wie diese Einbettungen trainiert werden können. Dafür gibt es mehrere mögliche Ansätze:

* **N-Gramm** Sprachmodellierung, bei der wir ein Token vorhersagen, indem wir die N vorherigen Tokens betrachten (N-Gramm)
* **Continuous Bag-of-Words** (CBoW), bei der wir das mittlere Token vorhersagen $W_0$ in einer Token-Sequenz $W_{-N}$, ..., $W_N$.
* **Skip-Gram**, wobei wir eine Menge benachbarter Tokens vorhersagen {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} ausgehend vom mittleren Token $W_0$.

![Bild aus einem Artikel über die Umwandlung von Wörtern in Vektoren](../../../../../translated_images/de/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Bild aus [diesem Artikel](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Beispiel-Notebooks: CBoW-Modell trainieren

Setzen Sie Ihr Lernen in den folgenden Notebooks fort:

* [CBoW Word2Vec mit TensorFlow trainieren](CBoW-TF.ipynb)
* [CBoW Word2Vec mit PyTorch trainieren](CBoW-PyTorch.ipynb)

## Word2Vec und FastText mit Gensim trainieren

Nachdem Sie selbst eine Trainingsschleife geschrieben haben, probieren Sie eine Bibliothek aus, die Ihnen diese Arbeit abnimmt. [Word2Vec und FastText mit Gensim trainieren](Embeddings-Gensim.ipynb), ursprünglich beigesteuert von @pravin-python, trainiert CBoW-, Skip-Gram- und FastText-Einbettungen mit AG News. Das Notebook untersucht ähnliche Wörter, visualisiert die Vektoren, speichert und lädt sie erneut und vergleicht eingefrorene und feinabgestimmte Einbettungen in einem Nachrichtenklassifikator.

Verwenden Sie Python 3.11 oder 3.12 mit Gensim 4.4.0. Installieren Sie die [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) dieses Notebooks in einer separaten Umgebung; die Datei verwendet NumPy 1.26.4 und SciPy 1.17.1 zusammen. Vollständige CPU-Läufe unter Linux Docker dauerten am 2026-12-12 mit Python 3.11.18 143 Sekunden und mit Python 3.12.16 151 Sekunden, bei einer Begrenzung auf vier CPUs und den Standardeinstellungen für Daten und Training. Dies sind Messwerte, keine Zeitvorgaben; auf anderen Rechnern kann es länger dauern. Das Notebook erläutert, wie es mit Artikeln umgeht, die keine bekannten Wörter enthalten.

## Fazit

In der vorherigen Lektion haben wir gesehen, dass Worteinbettungen wie Zauberei funktionieren! Jetzt wissen wir, dass das Trainieren von Worteinbettungen keine besonders komplexe Aufgabe ist und dass wir bei Bedarf eigene Worteinbettungen für domänenspezifische Texte trainieren können sollten. 

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Wiederholung und Selbststudium

* [Offizielles PyTorch-Tutorial zur Sprachmodellierung](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Offizielles TensorFlow-Tutorial zum Trainieren eines Word2Vec-Modells](https://www.TensorFlow.org/tutorials/text/word2vec).
* Sehen Sie sich die [Gensim-Word2Vec-Dokumentation](https://radimrehurek.com/gensim/models/word2vec.html) zu den Trainingsparametern der Bibliothek an.

## 🚀 [Aufgabe: Skip-Gram-Modell trainieren](lab/README.md)

Im Labor fordern wir Sie heraus, den Code aus dieser Lektion so zu ändern, dass Sie statt CBoW ein Skip-Gram-Modell trainieren. [Weitere Informationen finden Sie hier](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->