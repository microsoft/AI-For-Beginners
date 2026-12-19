# Generative Adversarial Networks

Im vorherigen Abschnitt haben wir **generative Modelle**: kennengelernt – Modelle, die neue Bilder erzeugen können, die denen im Trainingsdatensatz ähneln. VAE war ein gutes Beispiel für ein generatives Modell.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Wenn wir jedoch versuchen, mit VAE etwas wirklich Aussagekräftiges zu erzeugen, etwa ein Gemälde in angemessener Auflösung, stellen wir fest, dass das Training nicht gut konvergiert. Für diesen Anwendungsfall sollten wir eine andere Architektur kennenlernen, die speziell auf generative Modelle ausgerichtet ist: **Generative Adversarial Networks**, oder kurz GANs.

Die Grundidee eines GAN besteht darin, zwei neuronale Netze gegeneinander zu trainieren:

<img src="../../../../../translated_images/de/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Ein wenig Fachsprache:
> * **Generator** ist ein Netzwerk, das einen zufälligen Vektor entgegennimmt und daraus ein Bild erzeugt
> * **Diskriminator** ist ein Netzwerk, das ein Bild entgegennimmt und entscheiden soll, ob es sich um ein echtes Bild handelt (aus dem Trainingsdatensatz)oder ob es von einem Generator erzeugt wurde. Im Wesentlichen handelt es sich um einen Bildklassifikator.

### Diskriminator

Die Architektur des Diskriminators unterscheidet sich nicht von der eines gewöhnlichen Bildklassifikationsnetzwerks. Im einfachsten Fall kann es sich um einen vollständig verbundenen Klassifikator handeln, wahrscheinlicher ist jedoch ein [Faltungsnetzwerk](../07-ConvNets/README.md).

> ✅ Ein GAN, das auf Faltungsnetzwerken basiert, wird als [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Ein CNN-Diskriminator besteht aus den folgenden Schichten: mehreren Faltungen und Poolings (mit abnehmender räumlicher Größe) sowie einer oder mehreren vollständig verbundenen Schichten, um einen „Merkmalsvektor“ zu erhalten, und einem abschließenden binären Klassifikator.

> ✅ Ein „Pooling“ ist in diesem Zusammenhang ein Verfahren, das die Größe des Bildes reduziert. „Pooling-Schichten verringern die Dimensionen der Daten, indem sie die Ausgaben von Neuronenclustern in einer Schicht zu einem einzelnen Neuron in der nächsten Schicht zusammenfassen.“ – [Quelle](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Ein Generator ist etwas kniffliger. Man kann ihn sich als umgekehrten Diskriminator vorstellen. Ausgehend von einem latenten Vektor (anstelle eines Merkmalsvektors)verfügt er über eine vollständig verbundene Schicht, die ihn in die benötigte Größe umwandelt/und Form, gefolgt von Deconvolutions und Hochskalierung. Das ähnelt dem *Decoder-* Teil eines [Autoencoders](../09-Autoencoders/README.md).

> ✅ Da die Faltungsschicht als linearer Filter implementiert ist, der das Bild durchläuft, ähnelt eine Deconvolution im Wesentlichen einer Faltung und kann mit derselben Schichtenlogik implementiert werden.

<img src="../../../../../translated_images/de/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

### Das GAN trainieren

GANs werden als **gegnerisch** bezeichnet, weil ein ständiger Wettstreit zwischen Generator und Diskriminator stattfindet. Während dieses Wettstreits verbessern sich sowohl Generator als auch Diskriminator, sodass das Netzwerk lernt, immer bessere Bilder zu erzeugen.

Das Training erfolgt in zwei Phasen:

* **Den Diskriminator trainieren**. Diese Aufgabe ist recht einfach: Wir erzeugen mit dem Generator einen Stapel Bilder und kennzeichnen sie mit 0 für ein gefälschtes Bild. Außerdem nehmen wir einen Stapel Bilder aus dem Eingabedatensatz (mit dem Label 1 für ein echtes Bild). So erhalten wir einen *Diskriminatorverlust*, und führen die Rückpropagation durch.
* **Den Generator trainieren**. Das ist etwas kniffliger, da wir die erwartete Ausgabe des Generators nicht direkt kennen. Wir nehmen das gesamte GAN-Netzwerk, das aus einem Generator gefolgt von einem Diskriminator besteht, geben ihm einige zufällige Vektoren und erwarten als Ergebnis den Wert 1 (entsprechend echten Bildern). Anschließend frieren wir die Parameter des Diskriminators ein (da wir ihn in diesem Schritt nicht trainieren wollen)und führen die Rückpropagation durch.

Während dieses Vorgangs sinken weder der Generator- noch der Diskriminatorverlust deutlich. Im Idealfall sollten sie schwanken, was einer Leistungsverbesserung beider Netzwerke entspricht.

## ✍️ Übungen: GANs

* [GAN-Notebook in TensorFlow/Keras](GANTF.ipynb)
* [GAN-Notebook in PyTorch](GANPyTorch.ipynb)

### Probleme beim GAN-Training

GANs sind bekanntermaßen besonders schwierig zu trainieren. Hier sind einige Probleme:

* **Modenkollaps**. Der Generator erzeugt nur eine geringe Vielfalt an Bildern, die den Diskriminator täuschen können, anstatt die Vielfalt der Trainingsdaten abzubilden.
* **Empfindlichkeit gegenüber Hyperparametern**. Oft stellt man fest, dass ein GAN überhaupt nicht konvergiert und dann eine plötzliche Senkung der Lernrate zur Konvergenz führt.
* Ein **Gleichgewicht** zwischen Generator und Diskriminator aufrechtzuerhalten. In vielen Fällen kann der Diskriminatorverlust relativ schnell auf null sinken, sodass der Generator nicht weiter trainiert werden kann. Um dem entgegenzuwirken, können wir versuchen, unterschiedliche Lernraten für Generator und Diskriminator festzulegen oder das Training des Diskriminators zu überspringen, wenn der Verlust bereits sehr niedrig ist.
* Training mit **hoher Auflösung**. Wie bei Autoencodern tritt dieses Problem auf, weil die Rekonstruktion zu vieler Schichten eines Faltungsnetzwerks zu Artefakten führt. Dieses Problem wird üblicherweise durch sogenanntes **progressives Wachstum**, gelöst: Zunächst werden einige Schichten mit Bildern niedriger Auflösung trainiert, dann werden weitere Schichten „freigeschaltet“ oder hinzugefügt. Eine andere Lösung besteht darin, zusätzliche Verbindungen zwischen den Schichten hinzuzufügen und mehrere Auflösungen gleichzeitig zu trainieren – siehe dazu diesen Artikel: [Paper zu Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) für weitere Details.

## Style Transfer

GANs eignen sich hervorragend zur Erzeugung künstlerischer Bilder. Eine weitere interessante Technik ist der sogenannte **Style Transfer**, Dabei wird ein **Inhaltsbild**, genommen und in einem anderen Stil neu gezeichnet, indem Filter aus einem **Stilbild**. 

angewendet werden. Das funktioniert folgendermaßen:
* Wir beginnen mit einem zufälligen Rauschbild (oder mit einem Inhaltsbild; zum besseren Verständnis ist es jedoch einfacher, mit zufälligem Rauschen zu beginnen)
* Unser Ziel ist es, ein Bild zu erzeugen, das sowohl dem Inhaltsbild als auch dem Stilbild ähnelt. Dies wird anhand zweier Verlustfunktionen bestimmt:
   - **Inhaltsverlust** wird anhand der Merkmale berechnet, die das CNN in bestimmten Schichten aus dem aktuellen Bild und dem Inhaltsbild extrahiert
   - **Stilverlust** wird auf raffinierte Weise mithilfe von Gram-Matrizen zwischen dem aktuellen Bild und dem Stilbild berechnet (weitere Details im [Beispiel-Notebook](StyleTransfer.ipynb))
* Um das Bild zu glätten und Rauschen zu entfernen, führen wir außerdem den **Variationsverlust**, ein, der den durchschnittlichen Abstand zwischen benachbarten Pixeln berechnet
* Die zentrale Optimierungsschleife passt das aktuelle Bild mithilfe des Gradientenabstiegs an (oder eines anderen Optimierungsalgorithmus) um den Gesamtverlust zu minimieren, der eine gewichtete Summe aller drei Verluste ist. 

## ✍️ Beispiel: [Style Transfer](StyleTransfer.ipynb)

## Ein moderner Ansatz: gehostete Bildmodelle

Heutzutage basieren viele Bildgeneratoren und Bildbearbeitungsprogramme auf Diffusionsmodellen statt auf GANs. Ein Diffusionsmodell beginnt mit zufälligem Rauschen und entfernt es schrittweise, geleitet von einer Textanweisung. Wenn du ein gehostetes Modell dieser Art ausprobieren möchtest, zeigt das optionale [MAI-Labor für Bildmodelle](../X1-MAIVision/README.md) wie sich Bilder erzeugen und bearbeiten lassen. Dafür ist ein Azure-Konto erforderlich, pro Bild fallen Kosten an, und das Modell wurde am 11.12.2026 live getestet. Es ersetzt diese Lektion nicht: Hier lernst du, wie ein Generator und ein Diskriminator gegeneinander trainiert werden.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Zusammenfassung

In dieser Lektion hast du GANs und deren Training kennengelernt. Außerdem hast du die besonderen Herausforderungen kennengelernt, mit denen diese Art neuronaler Netze konfrontiert sein kann, sowie einige Strategien, um sie zu bewältigen.

## 🚀 Herausforderung

Bearbeite das [Style-Transfer-Notebook](StyleTransfer.ipynb) mit deinen eigenen Bildern.

## Wiederholung und Selbststudium

Weitere Informationen zu GANs findest du in diesen Ressourcen:

* Marco Pasini, [10 Lektionen, die ich beim einjährigen Training von GANs gelernt habe](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), eine *de facto* GAN-Architektur, die du dir ansehen solltest
* [Generative Kunst mit GANs in Azure ML erstellen](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Aufgabe

Sieh dir eines der beiden zu dieser Lektion gehörenden Notebooks noch einmal an und trainiere das GAN mit deinen eigenen Bildern. Was kannst du erschaffen?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->