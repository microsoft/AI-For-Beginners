# Text als Tensoren darstellen

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Textklassifikation

Im ersten Teil dieses Abschnitts konzentrieren wir uns auf die **Aufgabe der Textklassifikation** . Wir verwenden den [AG-News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) -Datensatz, der Nachrichtenartikel wie den folgenden enthält:

* Kategorie: Wissenschaft/Technik
* Titel: Unternehmen aus Kentucky erhält Förderung zur Erforschung von Peptiden (AP)
* Text: AP – Ein von einem Chemieforscher an der University of Louisville gegründetes Unternehmen erhielt eine Förderung zur Entwicklung …

Unser Ziel ist es, den Nachrichtenartikel anhand seines Textes einer der Kategorien zuzuordnen.

## Text darstellen

Wenn wir Aufgaben der Verarbeitung natürlicher Sprache (NLP) mit neuronalen Netzen lösen möchten, benötigen wir eine Möglichkeit, Text als Tensoren darzustellen. Computer stellen Textzeichen bereits als Zahlen dar, die mithilfe von Kodierungen wie ASCII oder UTF-8 Schriftarten auf dem Bildschirm zugeordnet werden.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/de/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Bildquelle](https://www.seobility.net/en/wiki/ASCII)

Als Menschen verstehen wir, wofür jeder Buchstabe **steht**, und wie alle Zeichen zusammen die Wörter eines Satzes bilden. Computer verstehen dies jedoch nicht von selbst, und ein neuronales Netz muss die Bedeutung während des Trainings erlernen.

Daher können wir bei der Darstellung von Text verschiedene Ansätze verwenden:

* **Zeichenbasierte Darstellung**, bei der wir Text darstellen, indem wir jedes Zeichen als Zahl behandeln. Angenommen, wir haben *C* verschiedene Zeichen in unserem Textkorpus, dann würde das Wort *Hallo* als 5×*C* Tensor dargestellt. Jeder Buchstabe entspräche dabei einer Tensor-Spalte in einer One-Hot-Kodierung.
* **Wortbasierte Darstellung**, bei der wir ein **Vokabular** aller Wörter in unserem Text erstellen und die Wörter anschließend mithilfe einer One-Hot-Kodierung darstellen. Dieser Ansatz ist in gewisser Weise besser, da einzelne Buchstaben für sich genommen keine große Bedeutung haben. Indem wir also höherstufige semantische Konzepte – Wörter – verwenden, vereinfachen wir die Aufgabe für das neuronale Netz. Aufgrund der Größe des Wörterbuchs müssen wir uns jedoch mit hochdimensionalen dünn besetzten Tensoren befassen.

Unabhängig von der Darstellungsweise müssen wir den Text zunächst in eine Folge von **Token**, umwandeln, wobei ein Token entweder ein Zeichen, ein Wort oder manchmal sogar ein Teil eines Wortes ist. Anschließend wandeln wir das Token in eine Zahl um, typischerweise mithilfe eines **Vokabulars**, und diese Zahl kann dann mithilfe einer One-Hot-Kodierung in ein neuronales Netz eingespeist werden.

## N-Gramme

In natürlicher Sprache lässt sich die genaue Bedeutung von Wörtern nur im Kontext bestimmen. Zum Beispiel unterscheiden sich die Bedeutungen von *neuronales Netz* und *Fischernetz* vollständig. Eine Möglichkeit, dies zu berücksichtigen, besteht darin, unser Modell auf Wortpaaren aufzubauen und Wortpaare als separate Vokabular-Token zu behandeln. Auf diese Weise wird der Satz *Ich gehe gern angeln* durch die folgende Tokenfolge dargestellt: *Ich gehe*, *gehe gern*, *gern angeln*, *angeln*. Das Problem bei diesem Ansatz ist, dass die Größe des Wörterbuchs erheblich zunimmt und Kombinationen wie *gern angeln* und *gern einkaufen* durch unterschiedliche Token dargestellt werden, die trotz des gleichen Verbs keine semantische Ähnlichkeit aufweisen.  

In manchen Fällen können wir auch Trigramme – Kombinationen aus drei Wörtern – verwenden. Daher wird dieser Ansatz häufig als **N-Gramm-Verfahren**. bezeichnet. Außerdem ist es sinnvoll, N-Gramme mit einer zeichenbasierten Darstellung zu verwenden; in diesem Fall entsprechen die N-Gramme ungefähr verschiedenen Silben.

## Bag-of-Words und TF/IDF

Bei Aufgaben wie der Textklassifikation müssen wir Text als Vektor fester Größe darstellen können, den wir als Eingabe für einen abschließenden dichten Klassifikator verwenden. Eine der einfachsten Möglichkeiten hierfür besteht darin, alle einzelnen Wortdarstellungen zu kombinieren, zum Beispiel durch Addition. Addieren wir die One-Hot-Kodierungen der einzelnen Wörter, erhalten wir einen Häufigkeitsvektor, der angibt, wie oft jedes Wort im Text vorkommt. Diese Textdarstellung wird **Bag-of-Words-Verfahren** (BoW).

<img src="../../../../../translated_images/de/bow.3811869cff59368d.webp" width="90%"/>

> Bild vom Autor

Eine BoW-Darstellung gibt im Wesentlichen wieder, welche Wörter wie oft im Text vorkommen. Das kann tatsächlich ein guter Hinweis darauf sein, worum es in einem Text geht. Ein Nachrichtenartikel über Politik enthält beispielsweise wahrscheinlich Wörter wie *Präsident* und *Land*, während eine wissenschaftliche Veröffentlichung Begriffe wie *Collider*, *entdeckt*, usw. enthalten könnte. Wort Häufigkeiten können also in vielen Fällen ein guter Hinweis auf den Inhalt eines Textes sein.

Das Problem bei BoW ist, dass bestimmte häufige Wörter wie *und*, *ist*, usw. in den meisten Texten vorkommen und die höchsten Häufigkeiten aufweisen, wodurch die wirklich wichtigen Wörter in den Hintergrund treten. Wir können die Bedeutung dieser Wörter verringern, indem wir berücksichtigen, wie häufig Wörter in der gesamten Dokumentensammlung vorkommen. Dies ist die Grundidee des TF/IDF-Verfahrens, das in den zu dieser Lektion gehörenden Notebooks ausführlicher behandelt wird.

Allerdings kann keiner dieser Ansätze die **Semantik** von Text vollständig berücksichtigen. Dafür benötigen wir leistungsfähigere neuronale Netzwerkmodelle, die wir später in diesem Abschnitt besprechen.

## ✍️ Übungen: Textdarstellung

Setze dein Lernen in den folgenden Notebooks fort:

* [Textdarstellung mit PyTorch](TextRepresentationPyTorch.ipynb)
* [Textdarstellung mit TensorFlow](TextRepresentationTF.ipynb)

## Fazit

Bisher haben wir Techniken untersucht, mit denen sich die Häufigkeit verschiedener Wörter gewichten lässt. Sie können jedoch weder Bedeutung noch Reihenfolge darstellen. Wie der berühmte Linguist J. R. Firth 1935 sagte: „Die vollständige Bedeutung eines Wortes ist immer kontextabhängig, und keine Untersuchung der Bedeutung außerhalb des Kontexts kann ernst genommen werden.“ Im weiteren Verlauf des Kurses lernen wir, wie sich mithilfe von Sprachmodellierung Kontextinformationen aus Text erfassen lassen.

## 🚀 Herausforderung

Probiere weitere Übungen mit Bag-of-Words und verschiedenen Datenmodellen aus. Inspiration findest du vielleicht bei diesem [Wettbewerb auf Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Wiederholung und Selbststudium

Übe deine Fähigkeiten mit Text-Embeddings und Bag-of-Words-Techniken auf [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Aufgabe: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->