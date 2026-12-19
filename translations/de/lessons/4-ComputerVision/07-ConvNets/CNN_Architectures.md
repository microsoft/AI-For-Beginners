# Bekannte CNN-Architekturen

### VGG-16

VGG-16 ist ein Netzwerk, das 2014 bei der ImageNet-Top-5-Klassifikation eine Genauigkeit von 92,7 % erreichte. Es hat folgende Schichtstruktur:

![ImageNet-Schichten](../../../../../translated_images/de/vgg-16-arch1.d901a5583b3a51ba.webp)

Wie Sie sehen, folgt VGG einer traditionellen Pyramidenarchitektur, die aus einer Abfolge von Faltungs- und Pooling-Schichten besteht.

![ImageNet-Pyramide](../../../../../translated_images/de/vgg-16-arch.64ff2137f50dd49f.webp)

> Bild von [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet ist eine Modellfamilie, die 2015 von Microsoft Research vorgestellt wurde. Die Hauptidee von ResNet besteht darin, **Residualblöcke**:

<img src="../../../../../translated_images/de/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Bild von [dieser Arbeit](https://arxiv.org/pdf/1512.03385.pdf)

Die Begründung für die Verwendung einer Identitäts-Weiterleitung besteht darin, dass unsere Schicht **die Differenz** zwischen dem Ergebnis einer vorherigen Schicht und der Ausgabe des Residualblocks vorhersagt – daher der Name *Residual*. Diese Blöcke sind viel einfacher zu trainieren, und durch das Stapeln vieler solcher Blöcke lassen sich sehr tiefe Netzwerke erstellen (die häufigsten Varianten sind ResNet-50, ResNet-101 und ResNet-152, wobei die Zahl der Anzahl der Schichten entspricht).

Man kann sich dieses Netzwerk auch so vorstellen, dass es seine Komplexität an den Datensatz anpassen kann. Zu Beginn des Trainings sind die Gewichtswerte klein, und der größte Teil des Signals fließt durch Identitätsschichten, die die Eingabe unverändert weiterleiten. Im Verlauf des Trainings werden die Gewichte größer, die Bedeutung der Netzwerkparameter nimmt zu und das Netzwerk passt sich an, um die erforderliche Ausdrucksstärke zu erreichen und die Trainingsbilder korrekt zu klassifizieren.

### Google Inception

Die Google-Inception-Architektur führt diese Idee noch einen Schritt weiter und baut jede Netzwerkschicht als Kombination mehrerer unterschiedlicher Pfade auf:

<img src="../../../../../translated_images/de/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Bild von [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Hier müssen wir die Rolle von 1x1-Faltungen betonen, denn zunächst erscheinen sie nicht sinnvoll. Warum sollten wir das Bild mit einem 1x1-Filter durchlaufen? Allerdings muss man bedenken, dass Faltungsfilter auch mit mehreren Tiefenkanälen arbeiten (ursprünglich – RGB-Farben, in nachfolgenden Schichten – Kanäle für verschiedene Filter), und die 1x1-Faltung wird verwendet, um diese Eingangskanäle mithilfe verschiedener trainierbarer Gewichte miteinander zu mischen. Sie kann auch als Downsampling betrachtet werden (Pooling) entlang der Kanaldimension.

Hier ist [ein guter Blogbeitrag](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) zu diesem Thema sowie [die Originalarbeit](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet ist eine Modellfamilie mit reduzierter Größe, die sich für Mobilgeräte eignet. Verwenden Sie sie, wenn Ihre Ressourcen knapp sind und Sie eine geringfügig geringere Genauigkeit in Kauf nehmen können. Die Hauptidee dahinter ist die sogenannte **tiefenweise separierbare Faltung**, die es ermöglicht, Faltungsfilter als Zusammensetzung von räumlichen Faltungen und 1x1-Faltungen über Tiefenkanäle darzustellen. Dadurch wird die Anzahl der Parameter erheblich verringert, wodurch das Netzwerk kleiner wird und sich auch mit weniger Daten leichter trainieren lässt.

Hier ist [ein guter Blogbeitrag zu MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Fazit

In dieser Einheit haben Sie das Hauptkonzept kennengelernt, das neuronalen Netzen für Computer Vision zugrunde liegt – Faltungsnetze. Reale Architekturen, die Bildklassifikation, Objekterkennung und sogar Bildgenerierungsnetzwerke ermöglichen, basieren alle auf CNNs, nur mit mehr Schichten und einigen zusätzlichen Trainingskniffen.

## 🚀 Herausforderung

In den begleitenden Notebooks finden Sie unten Hinweise dazu, wie Sie eine höhere Genauigkeit erzielen können. Experimentieren Sie, um herauszufinden, ob Sie eine höhere Genauigkeit erreichen können.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Wiederholung und Selbststudium

Obwohl CNNs am häufigsten für Computer-Vision-Aufgaben eingesetzt werden, eignen sie sich generell gut zum Extrahieren von Mustern fester Größe. Wenn wir beispielsweise mit Tönen arbeiten, können wir CNNs auch verwenden, um nach bestimmten Mustern im Audiosignal zu suchen – in diesem Fall wären die Filter eindimensional (und dieses CNN würde als 1D-CNN bezeichnet). Außerdem werden manchmal 3D-CNNs verwendet, um Merkmale in mehrdimensionalen Räumen zu extrahieren, etwa bestimmte Ereignisse in Videos – CNNs können bestimmte Muster erfassen, wie sich Merkmale im Laufe der Zeit verändern. Wiederholen Sie den Stoff und beschäftigen Sie sich im Selbststudium mit weiteren Aufgaben, die sich mit CNNs bearbeiten lassen.

## [Aufgabe](lab/README.md)

In diesem Praktikum sollen Sie verschiedene Katzen- und Hunderassen klassifizieren. Diese Bilder sind komplexer als der MNIST-Datensatz, haben eine höhere Auflösung und es gibt mehr als 10 Klassen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->