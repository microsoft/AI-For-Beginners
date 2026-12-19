# Skip-Gram-Modell trainieren

Laboraufgabe aus dem [Lehrplan „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

In diesem Praktikum fordern wir dich heraus, ein Word2Vec-Modell mit der Skip-Gram-Technik zu trainieren. Trainiere ein Netzwerk mit Embeddings, um benachbarte Wörter in einem $N$Tokens breiten Skip-Gram-Fenster vorherzusagen. Du kannst den [Code aus dieser Lektion](../CBoW-TF.ipynb)verwenden und ihn leicht abwandeln.

## Der Datensatz

Du kannst jedes beliebige Buch verwenden. Viele kostenlose Texte findest du auf [Project Gutenberg](https://www.gutenberg.org/), zum Beispiel findest du hier einen direkten Link zu [Alice im Wunderland](https://www.gutenberg.org/files/11/11-0.txt)) von Lewis Carroll. Oder du kannst Shakespeares Stücke verwenden, die du mit dem folgenden Code abrufen kannst:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Erkunde!

Wenn du Zeit hast und tiefer in das Thema einsteigen möchtest, versuche, einige Dinge zu untersuchen:

* Wie wirkt sich die Größe der Embeddings auf die Ergebnisse aus?
* Wie wirken sich unterschiedliche Textstile auf das Ergebnis aus?
* Wähle mehrere sehr unterschiedliche Arten von Wörtern und ihre Synonyme aus, ermittle ihre Vektordarstellungen, wende PCA an, um die Dimensionen auf 2 zu reduzieren, und stelle sie in einem 2D-Raum dar. Erkennst du Muster?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->