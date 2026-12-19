# Faltungsneuronale Netze

Wie wir bereits gesehen haben, eignen sich neuronale Netze sehr gut für die Verarbeitung von Bildern. Selbst ein einschichtiges Perzeptron kann handgeschriebene Ziffern aus dem MNIST-Datensatz mit angemessener Genauigkeit erkennen. Der MNIST-Datensatz ist jedoch etwas ganz Besonderes: Alle Ziffern befinden sich mittig im Bild, was die Aufgabe vereinfacht.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Im wirklichen Leben möchten wir Objekte auf einem Bild unabhängig von ihrer genauen Position im Bild erkennen können. Computer Vision unterscheidet sich von einer allgemeinen Klassifizierung, denn wenn wir ein bestimmtes Objekt im Bild finden möchten, durchsuchen wir das Bild nach bestimmten **Mustern** und ihren Kombinationen. Wenn wir beispielsweise nach einer Katze suchen, achten wir zunächst vielleicht auf horizontale Linien, die Schnurrhaare bilden können. Eine bestimmte Kombination von Schnurrhaaren kann uns dann verraten, dass es sich tatsächlich um das Bild einer Katze handelt. Die relative Position und das Vorhandensein bestimmter Muster sind wichtig, nicht ihre genaue Position im Bild.

Um Muster zu extrahieren, verwenden wir den Begriff **Faltungsfilter**. Wie Sie wissen, wird ein Bild durch eine 2D-Matrix oder einen 3D-Tensor mit Farbtiefe dargestellt. Einen Filter anzuwenden bedeutet, dass wir eine relativ kleine **Filterkern-** Matrix verwenden und für jedes Pixel im Originalbild den gewichteten Mittelwert mit benachbarten Punkten berechnen. Man kann sich das wie ein kleines Fenster vorstellen, das über das ganze Bild gleitet und alle Pixel entsprechend den Gewichtungen in der Filterkernmatrix mittelt.

![Filter für vertikale Kanten](../../../../../translated_images/de/filter-vert.b7148390ca0bc356.webp) | ![Filter für horizontale Kanten](../../../../../translated_images/de/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Bild von Dmitry Soshnikov

Wenn wir beispielsweise 3×3-Filter für vertikale und horizontale Kanten auf die MNIST-Ziffern anwenden, erhalten wir Hervorhebungen (z. B. hohe Werte) an den Stellen, an denen sich in unserem Originalbild vertikale und horizontale Kanten befinden. Diese beiden Filter können also verwendet werden, um nach Kanten zu „suchen“. Ebenso können wir verschiedene Filter entwerfen, um nach anderen einfachen Mustern zu suchen:

<img src="../../../../../translated_images/de/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Bild aus [Leung-Malik-Filterbank](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Wir können die Filter jedoch nicht nur manuell so entwerfen, dass sie bestimmte Muster extrahieren, sondern auch das Netzwerk so gestalten, dass es die Muster automatisch lernt. Das ist eine der wichtigsten Ideen hinter CNNs.

## Grundlegende Ideen hinter CNNs

Die Funktionsweise von CNNs beruht auf den folgenden wichtigen Ideen:

* Faltungsfilter können Muster extrahieren
* Wir können das Netzwerk so gestalten, dass die Filter automatisch trainiert werden
* Mit demselben Ansatz können wir Muster in höherstufigen Merkmalen finden, nicht nur im Originalbild. Die Merkmalsextraktion von CNNs basiert somit auf einer Hierarchie von Merkmalen: Sie reicht von einfachen Pixelkombinationen bis hin zu höherstufigen Kombinationen von Bildteilen.

![Hierarchische Merkmalsextraktion](../../../../../translated_images/de/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Bild aus [einer Arbeit von Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), basierend auf [ihrer Forschung](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Übungen: Faltungsneuronale Netze

Sehen wir uns weiter an, wie Faltungsneuronale Netze funktionieren und wie wir Filter trainierbar machen können, indem wir die entsprechenden Notebooks durcharbeiten:

* [Faltungsneuronale Netze – PyTorch](ConvNetsPyTorch.ipynb)
* [Faltungsneuronale Netze – TensorFlow](ConvNetsTF.ipynb)

## Pyramidenarchitektur

Die meisten CNNs, die für die Bildverarbeitung verwendet werden, folgen einer sogenannten Pyramidenarchitektur. Die erste Faltungsschicht, die auf die Originalbilder angewendet wird, verfügt typischerweise über eine relativ geringe Anzahl von Filtern (8–16) (8-16), die unterschiedlichen Pixelkombinationen entsprechen, etwa horizontalen/und vertikalen Linien von Strichen. Auf der nächsten Ebene verringern wir die räumliche Dimension des Netzwerks und erhöhen die Anzahl der Filter, was mehr mögliche Kombinationen einfacher Merkmale ermöglicht. Mit jeder Schicht nehmen die räumlichen Dimensionen des Bildes ab und die Anzahl der Filter zu, während wir uns dem abschließenden Klassifikator nähern.

Sehen wir uns als Beispiel die Architektur von VGG-16 an, einem Netzwerk, das 2014 bei der Top-5-Klassifizierung auf ImageNet eine Genauigkeit von 92,7 % erreichte:

![ImageNet-Schichten](../../../../../translated_images/de/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet-Pyramide](../../../../../translated_images/de/vgg-16-arch.64ff2137f50dd49f.webp)

> Bild aus [ResearchGate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Bekannteste CNN-Architekturen

[Setzen Sie sich mit den bekanntesten CNN-Architekturen weiter auseinander](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->