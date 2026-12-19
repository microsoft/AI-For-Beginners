# Segmentierung des menschlichen Körpers

Laboraufgabe aus dem [Lehrplan „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

In der Videoproduktion müssen wir beispielsweise bei Wettervorhersagen häufig ein menschliches Bild aus der Kamera ausschneiden und über anderem Filmmaterial platzieren. Dies geschieht typischerweise mithilfe von **Chroma-Key-** Techniken, bei denen eine Person vor einem einheitlich gefärbten Hintergrund gefilmt wird, der anschließend entfernt wird. In diesem Praktikum trainieren wir ein neuronales Netzwerkmodell, um die Silhouette einer Person auszuschneiden.

## Der Datensatz

Wir verwenden den Datensatz [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) von Kaggle. Laden Sie den Datensatz manuell von Kaggle herunter.

## Notebook starten

Beginnen Sie das Praktikum, indem Sie [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Erkenntnisse

Die Segmentierung von Personen ist nur eine der häufigen Aufgaben, die wir mit Bildern von Menschen ausführen können. Zu den weiteren wichtigen Aufgaben gehören **Skelett-Erkennung** und **Posenerkennung**. Sehen Sie sich die [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) Bibliothek an, um zu sehen, wie diese Aufgaben implementiert werden können.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->