# Segmentierung

Zuvor haben wir die Objekterkennung kennengelernt, mit der wir Objekte im Bild lokalisieren können, indem wir ihre *Begrenzungsrahmen*. vorhersagen. Bei manchen Aufgaben benötigen wir jedoch nicht nur Begrenzungsrahmen, sondern auch eine präzisere Objektlokalisierung. Diese Aufgabe wird  **Segmentierung**.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentierung lässt sich als **Pixelklassifizierung**, wobei wir für **jeden** Pixel des Bildes seine Klasse vorhersagen müssen (*Hintergrund* eine der Klassen ist). Es gibt zwei Hauptalgorithmen für die Segmentierung:

* **Semantische Segmentierung** gibt nur die Pixelklasse an und unterscheidet nicht zwischen verschiedenen Objekten derselben Klasse
* **Instanzsegmentierung** teilt Klassen in verschiedene Instanzen auf.

Bei der Instanzsegmentierung sind diese Schafe unterschiedliche Objekte, bei der semantischen Segmentierung werden jedoch alle Schafe durch eine einzige Klasse dargestellt.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/de/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Bild aus [diesem Blogbeitrag](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Es gibt verschiedene neuronale Architekturen für die Segmentierung, aber sie haben alle dieselbe Struktur. In gewisser Weise ähnelt sie dem Autoencoder, den du zuvor kennengelernt hast. Doch statt das ursprüngliche Bild zu dekonstruieren, ist es unser Ziel, eine **Maske**. zu dekonstruieren. Ein Segmentierungsnetzwerk besteht also aus den folgenden Teilen:

* **Encoder** extrahiert Merkmale aus dem Eingabebild
* **Decoder** wandelt diese Merkmale in das **Maskenbild**, mit derselben Größe und einer Kanalanzahl entsprechend der Anzahl der Klassen um.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/de/segm.92442f2cb42ff4fa.webp" width="80%">

> Bild aus [dieser Veröffentlichung](https://arxiv.org/pdf/2001.05566.pdf)

Besonders erwähnenswert ist die Verlustfunktion, die für die Segmentierung verwendet wird. Bei klassischen Autoencodern müssen wir die Ähnlichkeit zwischen zwei Bildern messen. Dafür können wir den mittleren quadratischen Fehler (MSE) verwenden. Bei der Segmentierung repräsentiert jedes Pixel im Zielmaskenbild die Klassennummer, kodiert (als One-Hot-Vektor entlang der dritten Dimension). Daher müssen wir für die Klassifizierung spezifische Verlustfunktionen verwenden – den über alle Pixel gemittelten Kreuzentropieverlust. Ist die Maske binär, wird der **binäre Kreuzentropieverlust** (BCE) verwendet.

> ✅ One-Hot-Encoding ist eine Möglichkeit, eine Klassenbezeichnung in einen Vektor zu kodieren, dessen Länge der Anzahl der Klassen entspricht. Wirf einen Blick auf [diesen Artikel](https://datagy.io/sklearn-one-hot-encode/) zu dieser Technik.

## Segmentierung in der medizinischen Bildgebung

In dieser Lektion sehen wir die Segmentierung in Aktion, indem wir ein Netzwerk darauf trainieren, menschliche Nävi zu erkennen (auch Muttermale genannt) auf medizinischen Bildern. Die Bildquelle ist die dermoskopische Bilddatenbank PH², die in [der Arbeit von Mendonça und Kollegen aus dem Jahr 2013](https://doi.org/10.1109/EMBC.2013.6610779)beschrieben wird. Der Link zum vorherigen Archiv ist nicht verfügbar, und ein aktueller autorisierter Download sowie die Nutzungsbedingungen wurden nicht überprüft. Lies vor dem Fortfahren den Hinweis zur Einrichtung des Datensatzes in einem der beiden Notebooks. Dieser Datensatz enthält 200 Bilder aus drei Klassen: typischer Nävus, atypischer Nävus und Melanom. Alle Bilder enthalten außerdem eine entsprechende **Maske** die den Nävus umreißt.

> ✅ Diese Technik eignet sich besonders gut für diese Art der medizinischen Bildgebung. Welche anderen praktischen Anwendungen könntest du dir vorstellen?

<img alt="navi" src="../../../../../translated_images/de/navi.2f20b727910110ea.webp"/>

> Bild aus der PH<sup>2</sup> Datenbank

Wir trainieren ein Modell, das beliebige Nävi vom Hintergrund segmentiert.

## ✍️ Übungen: Semantische Segmentierung

Öffne die folgenden Notebooks, um mehr über verschiedene Architekturen für die semantische Segmentierung zu erfahren, ihre Anwendung zu üben und sie in Aktion zu sehen.

* [Semantische Segmentierung mit PyTorch](SemanticSegmentationPytorch.ipynb)
* [Semantische Segmentierung mit TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Fazit

Segmentierung ist eine sehr leistungsfähige Technik zur Bildklassifizierung, die über Begrenzungsrahmen hinausgeht und eine Klassifizierung auf Pixelebene ermöglicht. Sie wird unter anderem in der medizinischen Bildgebung eingesetzt.

## 🚀 Herausforderung

Die Segmentierung des Körpers ist eine der gängigen Aufgaben, die wir mit Bildern von Menschen durchführen können. Zu den weiteren wichtigen Aufgaben gehören **Skeletterkennung** und **Posenerkennung**. Probiere die [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) -Bibliothek aus, um zu sehen, wie die Posenerkennung eingesetzt werden kann.

## Rückblick und Selbststudium

Dieser [Wikipedia-Artikel](https://wikipedia.org/wiki/Image_segmentation) bietet einen guten Überblick über die verschiedenen Anwendungen dieser Technik. Informiere dich selbst über die Teilgebiete Instanzsegmentierung und panoptische Segmentierung in diesem Forschungsbereich.

## [Aufgabe](lab/README.md)

Versuche in diesem Praktikum, die **Segmentierung des menschlichen Körpers** mit dem [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) von Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->