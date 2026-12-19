# Autoencoder

Beim Training von CNNs besteht eines der Probleme darin, dass wir viele gelabelte Daten benötigen. Bei der Bildklassifizierung müssen wir Bilder verschiedenen Klassen zuordnen, was manuelle Arbeit erfordert.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Allerdings möchten wir möglicherweise rohe (unbeschriftete) Daten zum Training von CNN-Feature-Extractors verwenden. Das bezeichnet man als **selbstüberwachtes Lernen**. Anstelle von Labels verwenden wir Trainingsbilder sowohl als Netzwerkeingabe als auch als Netzwerkausgabe. Die Grundidee eines **Autoencoders** besteht darin, dass wir ein **Encodernetzwerk** haben, das das Eingabebild in einen **latenten Raum** (umwandelt, der normalerweise einfach ein Vektor kleinerer Größe ist). Darauf folgt das **Decodernetzwerk**, mit dem Ziel, das ursprüngliche Bild zu rekonstruieren.

> ✅ Ein [Autoencoder](https://wikipedia.org/wiki/Autoencoder) ist „eine Art künstliches neuronales Netzwerk, das zum Erlernen effizienter Kodierungen unbeschrifteter Daten verwendet wird.“

Da wir einen Autoencoder darauf trainieren, möglichst viele Informationen aus dem Originalbild für eine genaue Rekonstruktion zu erfassen, versucht das Netzwerk, die beste **Einbettung** der Eingabebilder zu finden, um ihre Bedeutung zu erfassen.

![Autoencoder-Diagramm](../../../../../translated_images/de/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Bild aus [dem Keras-Blog](https://blog.keras.io/building-autoencoders-in-keras.html)

## Anwendungsfälle für Autoencoder

Die Rekonstruktion von Originalbildern scheint zwar an sich nicht nützlich zu sein, es gibt jedoch einige Anwendungsfälle, in denen Autoencoder besonders hilfreich sind:

* **Verringerung der Bilddimension für Visualisierungen** oder **das Trainieren von Bildeinbettungen**. Autoencoder liefern in der Regel bessere Ergebnisse als PCA, da sie die räumliche Natur von Bildern und hierarchische Merkmale berücksichtigen.
* **Entrauschen**, d. h. das Entfernen von Rauschen aus dem Bild. Da Rauschen viele nutzlose Informationen enthält, kann der Autoencoder nicht alles davon in den relativ kleinen latenten Raum einpassen und erfasst daher nur den wichtigen Teil des Bildes. Beim Training von Entrauschern verwenden wir zunächst Originalbilder und geben dem Autoencoder Bilder mit künstlich hinzugefügtem Rauschen als Eingabe.
* **Superauflösung**, Erhöhung der Bildauflösung. Wir beginnen mit hochauflösenden Bildern und verwenden das Bild mit niedrigerer Auflösung als Eingabe für den Autoencoder.
* **Generative Modelle**. Sobald wir den Autoencoder trainiert haben, kann der Decoderteil verwendet werden, um ausgehend von zufälligen latenten Vektoren neue Objekte zu erstellen.

## Variational Autoencoder (VAE)

Herkömmliche Autoencoder reduzieren die Dimension der Eingabedaten auf irgendeine Weise und ermitteln dabei die wichtigen Merkmale der Eingabebilder. Latente Vektoren ergeben jedoch oft nicht viel Sinn. Am Beispiel des MNIST-Datensatzes ist es mit anderen Worten nicht einfach herauszufinden, welche Ziffern verschiedenen latenten Vektoren entsprechen, da nahe beieinanderliegende latente Vektoren nicht unbedingt denselben Ziffern entsprechen.

Andererseits ist es für das Training *generativer* Modelle besser, ein gewisses Verständnis des latenten Raums zu haben. Diese Idee führt uns zum **variationalen Autoencoder** (VAE).

Der VAE ist ein Autoencoder, der lernt, eine *statistische Verteilung* der latenten Parameter vorherzusagen, die sogenannte **latente Verteilung**. Beispielsweise möchten wir vielleicht, dass die latenten Vektoren normalverteilt sind und einen Mittelwert z<sub>mean</sub> sowie eine Standardabweichung z<sub>sigma</sub> (haben, wobei Mittelwert und Standardabweichung Vektoren mit einer bestimmten Dimension d sind). Der Encoder eines VAE lernt, diese Parameter vorherzusagen. Anschließend entnimmt der Decoder dieser Verteilung einen zufälligen Vektor, um das Objekt zu rekonstruieren.

Zusammenfassend:

 * Aus dem Eingabevektor sagen wir `z_mean` und `z_log_sigma` (anstatt die Standardabweichung selbst vorherzusagen, sagen wir ihren Logarithmus voraus)
 * Wir ziehen einen Vektor `sample` aus der Verteilung N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Der Decoder versucht, das ursprüngliche Bild zu decodieren, wobei er `sample` als Eingabevektor verwendet

 <img src="../../../../../translated_images/de/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Bild aus [diesem Blogbeitrag](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) von Isaak Dykeman

Variationale Autoencoder verwenden eine komplexe Verlustfunktion, die aus zwei Teilen besteht:

* **Rekonstruktionsverlust** ist die Verlustfunktion, die angibt, wie ähnlich ein rekonstruiertes Bild dem Zielbild ist (Dabei kann es sich um den mittleren quadratischen Fehler (Mean Squared Error, MSE) handeln). Es ist dieselbe Verlustfunktion wie bei herkömmlichen Autoencodern.
* **KL-Verlust**, der dafür sorgt, dass die Verteilungen der latenten Variablen nahe an einer Normalverteilung bleiben. Er basiert auf dem Begriff der [Kullback-Leibler-Divergenz](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) – einer Metrik zur Schätzung, wie ähnlich zwei statistische Verteilungen sind.

Ein wichtiger Vorteil von VAEs besteht darin, dass wir relativ einfach neue Bilder erzeugen können, da wir wissen, aus welcher Verteilung wir latente Vektoren ziehen müssen. Trainieren wir beispielsweise einen VAE mit einem 2D-latenten Vektor auf MNIST, können wir anschließend die Komponenten des latenten Vektors variieren, um verschiedene Ziffern zu erhalten:

<img alt="vaemnist" src="../../../../../translated_images/de/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

Beobachte, wie die Bilder ineinander übergehen, wenn wir latente Vektoren aus verschiedenen Bereichen des latenten Parameterraums erhalten. Wir können diesen Raum auch in 2D visualisieren:

<img alt="vaemnist cluster" src="../../../../../translated_images/de/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Übungen: Autoencoder

In den folgenden passenden Notebooks erfährst du mehr über Autoencoder:

* [Autoencoder in TensorFlow](AutoencodersTF.ipynb)
* [Autoencoder in PyTorch](AutoEncodersPyTorch.ipynb)

Der VAE-Abschnitt des TensorFlow-Notebooks verwendet veraltete APIs für den Graph-Modus und ist nicht mit Keras 3 kompatibel. Eine aktuelle Implementierung findest du im [Keras-VAE-Beispiel](https://keras.io/examples/generative/vae/).

## Eigenschaften von Autoencodern

* **Datenspezifisch** – sie funktionieren nur gut mit den Bildtypen, mit denen sie trainiert wurden. Trainieren wir beispielsweise ein Superauflösungsnetzwerk mit Blumen, funktioniert es bei Porträts nicht gut. Das liegt daran, dass das Netzwerk eine höhere Bildauflösung erzeugen kann, indem es feine Details aus Merkmalen übernimmt, die es anhand des Trainingsdatensatzes gelernt hat.
* **Verlustbehaftet** – das rekonstruierte Bild ist nicht identisch mit dem Originalbild. Die Art des Verlusts wird durch die *Verlustfunktion* bestimmt, die während des Trainings verwendet wird
* Funktioniert mit **unbeschrifteten Daten**

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Fazit

In dieser Lektion hast du die verschiedenen Arten von Autoencodern kennengelernt, die Wissenschaftlerinnen und Wissenschaftlern im Bereich KI zur Verfügung stehen. Du hast gelernt, wie man sie erstellt und zur Rekonstruktion von Bildern verwendet. Außerdem hast du den VAE und seine Verwendung zur Erzeugung neuer Bilder kennengelernt.

## 🚀 Herausforderung

In dieser Lektion hast du gelernt, Autoencoder für Bilder zu verwenden. Sie lassen sich aber auch für Musik einsetzen! Sieh dir das Projekt Magenta an: [MusicVAE](https://magenta.tensorflow.org/music-vae) – ein Projekt, das Autoencoder zum Erlernen der Rekonstruktion von Musik verwendet. Mache einige [Experimente](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) mit dieser Bibliothek, um herauszufinden, was du damit erstellen kannst.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Wiederholung und Selbststudium

Weitere Informationen zu Autoencodern findest du in den folgenden Ressourcen:

* [Autoencoder in Keras erstellen](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogbeitrag auf NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variationale Autoencoder erklärt](https://kvfrans.com/variational-autoencoders-explained/)
* [Konditionale variationale Autoencoder](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Aufgabe

Am Ende von [diesem Notebook mit TensorFlow](AutoencodersTF.ipynb)findest du eine „Aufgabe“ – bearbeite sie als deine Aufgabe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->