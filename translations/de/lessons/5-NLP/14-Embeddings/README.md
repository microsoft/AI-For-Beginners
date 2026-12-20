# Einbettungen

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Beim Trainieren von Klassifikatoren auf Grundlage von BoW oder TF/IDF arbeiteten wir mit hochdimensionalen Bag-of-Words-Vektoren der Länge `vocab_size`, und wir wandelten Vektoren mit niedrigdimensionaler Positionsrepräsentation explizit in eine dünn besetzte One-Hot-Repräsentation um. Diese One-Hot-Repräsentation ist jedoch nicht speichereffizient. Außerdem wird jedes Wort unabhängig von den anderen behandelt, d. h. One-Hot-codierte Vektoren drücken keine semantischen Ähnlichkeiten zwischen Wörtern aus.

Die Idee des **Einbettens** besteht darin, Wörter durch niedrigdimensionale, dichte Vektoren darzustellen, die auf gewisse Weise die semantische Bedeutung eines Wortes widerspiegeln. Wir werden später besprechen, wie sich aussagekräftige Worteinbettungen erstellen lassen. Betrachten wir Einbettungen vorerst einfach als Möglichkeit, die Dimensionalität eines Wortvektors zu verringern.

Die Einbettungsschicht nimmt also ein Wort als Eingabe und erzeugt einen Ausgabevektor mit festgelegter `embedding_size`. In gewisser Hinsicht ähnelt sie sehr einer `Linear` Schicht, kann jedoch statt eines One-Hot-codierten Vektors eine Wortnummer als Eingabe entgegennehmen. Dadurch müssen wir keine großen One-Hot-codierten Vektoren erstellen.

Indem wir eine Einbettungsschicht als erste Schicht in unserem Klassifikatornetzwerk verwenden, können wir von einem Bag-of-Words-Modell zu einem **Embedding-Bag** -Modell wechseln. Dabei wandeln wir zuerst jedes Wort in unserem Text in die entsprechende Einbettung um und berechnen anschließend eine Aggregatfunktion über alle diese Einbettungen, zum Beispiel `sum`, `average` oder `max`.  

![Abbildung eines Einbettungsklassifikators für fünf Sequenzwörter.](../../../../../translated_images/de/embedding-classifier-example.b77f021a7ee67eee.webp)

> Abbildung vom Autor

## ✍️ Übungen: Einbettungen

Setze dein Lernen in den folgenden Notebooks fort:
* [Einbettungen mit PyTorch](EmbeddingsPyTorch.ipynb)
* [Einbettungen mit TensorFlow](EmbeddingsTF.ipynb)

## Semantische Einbettungen: Word2Vec

Die Einbettungsschicht lernte zwar, Wörter auf Vektordarstellungen abzubilden, doch diese Darstellungen hatten nicht unbedingt eine große semantische Bedeutung. Es wäre wünschenswert, eine Vektordarstellung zu lernen, bei der ähnliche Wörter oder Synonyme Vektoren entsprechen, die hinsichtlich eines Vektorabstands nahe beieinanderliegen (z. B. des euklidischen Abstands).

Dazu müssen wir unser Einbettungsmodell auf eine bestimmte Weise mit einer großen Textsammlung vortrainieren. Eine Methode zum Trainieren semantischer Einbettungen heißt [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Sie basiert auf zwei Hauptarchitekturen, mit denen verteilte Wortrepräsentationen erzeugt werden:

 - **Continuous Bag-of-Words** (CBoW) – Bei dieser Architektur trainieren wir das Modell darauf, ein Wort anhand seines umgebenden Kontexts vorherzusagen. Für das N-Gramm $(W_{-2},W_{-1},W_0,W_1,W_2)$, besteht das Ziel des Modells darin, $W_0$ aus $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-Gram** kehrt die CBoW-Aufgabe um: Dabei werden mithilfe des aktuellen Wortes die Wörter in seinem umgebenden Kontext vorhergesagt.

CBoW ist schneller, während Skip-Gram langsamer ist, aber seltene Wörter besser repräsentiert.

![Abbildung der CBoW- und Skip-Gram-Algorithmen zur Umwandlung von Wörtern in Vektoren.](../../../../../translated_images/de/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Abbildung aus [diesem Artikel](https://arxiv.org/pdf/1301.3781.pdf)

Vortrainierte Word2Vec-Einbettungen (sowie andere ähnliche Modelle wie GloVe) können in neuronalen Netzwerken ebenfalls anstelle einer Einbettungsschicht verwendet werden. Allerdings müssen wir uns mit Vokabularen befassen, da sich das zum Vortrainieren von Word2Vec/GloVe verwendete Vokabular wahrscheinlich von dem Vokabular in unserem Textkorpus unterscheidet. In den oben genannten Notebooks erfährst du, wie sich dieses Problem lösen lässt.

## Kontextuelle Einbettungen

Eine wesentliche Einschränkung herkömmlicher vortrainierter Einbettungsrepräsentationen wie Word2Vec ist das Problem der Bedeutungsdisambiguierung. Vortrainierte Einbettungen können zwar einen Teil der Bedeutung von Wörtern im Kontext erfassen, doch wird jede mögliche Bedeutung eines Wortes in derselben Einbettung codiert. Das kann in nachgelagerten Modellen zu Problemen führen, da viele Wörter – etwa „play“ – abhängig vom Kontext unterschiedliche Bedeutungen haben.

So hat das Wort „play“ in den folgenden beiden Sätzen beispielsweise recht unterschiedliche Bedeutungen:

- Ich war bei einem **Theaterstück** im Theater.
- John möchte mit seinen Freunden **spielen** .

Die oben beschriebenen vortrainierten Einbettungen stellen beide Bedeutungen des Wortes „play“ in derselben Einbettung dar. Um diese Einschränkung zu überwinden, müssen wir Einbettungen auf Grundlage des **Sprachmodells**, erstellen, das mit einem großen Textkorpus trainiert wurde und *weiß* , wie sich Wörter in unterschiedlichen Kontexten miteinander verbinden lassen. Kontextuelle Einbettungen zu besprechen, würde den Rahmen dieses Tutorials sprengen. Wir werden später im Kurs bei der Behandlung von Sprachmodellen darauf zurückkommen.

## Fazit

In dieser Lektion hast du erfahren, wie sich Einbettungsschichten in TensorFlow und PyTorch erstellen und verwenden lassen, um die semantische Bedeutung von Wörtern besser abzubilden.

## 🚀 Herausforderung

Word2Vec wurde für einige interessante Anwendungen eingesetzt, darunter das Erzeugen von Songtexten und Gedichten. Sieh dir [diesen Artikel](https://www.politetype.com/blog/word2vec-color-poems) an, in dem der Autor erklärt, wie er mithilfe von Word2Vec Gedichte erzeugt hat. Sieh dir auch [dieses Video von Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) an, um eine andere Erklärung dieser Technik kennenzulernen. Versuche anschließend, diese Techniken auf deinen eigenen Textkorpus anzuwenden, vielleicht einen von Kaggle.

## Optionaler Zusatz: Einbettungen auf dem eigenen Computer vergleichen

Wenn du ein modernes Einbettungsmodell mit einem einfachen Bag-of-Words-Modell vergleichen möchtest, probiere das optionale [Einbettungen mit einem lokalen Modell vergleichen](../../X-Extras/X4-Embeddings/README.md) Labor aus. Es führt ein kleines Modell mit Foundry Local auf deinem eigenen Computer aus, benötigt weder ein Konto noch einen Schlüssel und lädt etwa 495 MB herunter – allerdings nur, wenn du zustimmst. Nichts anderes im Kurs hängt davon ab.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Wiederholung und Selbststudium

Lies diesen Artikel über Word2Vec: [Effiziente Schätzung von Wortrepräsentationen im Vektorraum](https://arxiv.org/pdf/1301.3781.pdf)

## [Aufgabe: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->