# Vortrainierte Netzwerke und Transferlernen

Das Training von CNNs kann viel Zeit in Anspruch nehmen, und für diese Aufgabe werden viele Daten benötigt. Ein großer Teil der Zeit wird jedoch dafür verwendet, die besten Low-Level-Filter zu erlernen, mit denen ein Netzwerk Muster aus Bildern extrahieren kann. Da stellt sich natürlich die Frage: Können wir ein auf einem Datensatz trainiertes neuronales Netzwerk verwenden und es anpassen, um andere Bilder zu klassifizieren, ohne den gesamten Trainingsprozess zu durchlaufen?

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Dieser Ansatz wird **Transferlernen**, genannt, weil wir Wissen von einem neuronalen Netzwerkmodell auf ein anderes übertragen. Beim Transferlernen beginnen wir typischerweise mit einem vortrainierten Modell, das auf einem großen Bilddatensatz wie **ImageNet**. trainiert wurde. Diese Modelle können bereits verschiedene Merkmale aus allgemeinen Bildern gut extrahieren, und in vielen Fällen lassen sich gute Ergebnisse erzielen, indem man einfach einen Klassifikator auf Grundlage dieser extrahierten Merkmale erstellt.

> ✅ Transferlernen ist ein Begriff, der auch in anderen akademischen Bereichen wie der Bildung vorkommt. Er bezeichnet den Prozess, Wissen aus einem Bereich zu übernehmen und auf einen anderen anzuwenden.

## Vortrainierte Modelle als Merkmalsextraktoren

Die Faltungsnetzwerke, über die wir im vorherigen Abschnitt gesprochen haben, enthielten mehrere Schichten, von denen jede bestimmte Merkmale aus dem Bild extrahieren soll, angefangen bei einfachen Pixelkombinationen auf niedriger Ebene (wie horizontalen/vertikalen Linien oder Strichen)bis hin zu höherstufigen Merkmalskombinationen, die Dingen wie einem Auge oder einer Flamme entsprechen. Wenn wir ein CNN mit einem ausreichend großen Datensatz allgemeiner und vielfältiger Bilder trainieren, sollte das Netzwerk lernen, diese gemeinsamen Merkmale zu extrahieren.

Sowohl Keras als auch PyTorch enthalten Funktionen, mit denen sich vortrainierte Gewichte neuronaler Netzwerke für einige gängige Architekturen einfach laden lassen. Die meisten davon wurden mit Bildern aus ImageNet trainiert. Die am häufigsten verwendeten werden auf der [Seite zu CNN-Architekturen](../07-ConvNets/CNN_Architectures.md) aus der vorherigen Lektion beschrieben. Insbesondere können Sie eines der folgenden Modelle in Betracht ziehen:

* **VGG-16/VGG-19** sind relativ einfache Modelle, die dennoch eine gute Genauigkeit erreichen und sich daher gut eignen, um zu sehen, wie Transferlernen funktioniert. Sie sind allerdings groß (die Gewichte von VGG-16 sind etwa 500 MB groß), daher erzielen Sie bei realen Projekten mit neueren Modellen wie ResNet oft eine bessere Genauigkeit bei gleicher Modellgröße.
* **ResNet** ist eine von Microsoft Research 2015 vorgestellte Modellfamilie. Diese Modelle haben mehr Schichten als VGG, sind aber gewöhnlich genauer und benötigen weniger Parameter.
* **MobileNet** ist eine Modellfamilie mit geringerem Umfang, die sich für Mobilgeräte eignet. Verwenden Sie diese Modelle, wenn Ihre Ressourcen begrenzt sind und Sie dafür eine geringfügig niedrigere Genauigkeit in Kauf nehmen können.

Hier sind beispielhafte Merkmale zu sehen, die das VGG-16-Netzwerk aus einem Katzenbild extrahiert hat:

![Von VGG-16 extrahierte Merkmale](../../../../../translated_images/de/features.6291f9c7ba3a0b95.webp)

## Datensatz „Katzen vs. Hunde“

In diesem Beispiel verwenden wir einen Datensatz mit [Katzen und Hunden](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), der einem realen Bildklassifizierungsszenario sehr nahekommt.

## ✍️ Übung: Transferlernen

Sehen wir uns Transferlernen in den entsprechenden Notebooks in Aktion an:

* [Transferlernen – PyTorch](TransferLearningPyTorch.ipynb)
* [Transferlernen – TensorFlow](TransferLearningTF.ipynb)

## Visualisierung einer adversariellen Katze

Ein vortrainiertes neuronales Netzwerk enthält verschiedene Muster in seinem *„Gehirn“*, darunter Vorstellungen von einer **idealen Katze** (sowie einem idealen Hund, einem idealen Zebra usw.). Es wäre interessant, irgendwie **dieses Bild zu visualisieren**. Das ist jedoch nicht einfach, da die Muster über alle Netzwerkgewichte verteilt und zudem hierarchisch organisiert sind.

Ein möglicher Ansatz ist, mit einem zufälligen Bild zu beginnen und dann die Technik der **Gradientenabstiegsoptimierung** zu verwenden, um das Bild so anzupassen, dass das Netzwerk es für eine Katze hält. 

![Optimierungsschleife für das Bild](../../../../../translated_images/de/ideal-cat-loop.999fbb8ff306e044.webp)

Wenn wir das jedoch tun, erhalten wir etwas, das stark an zufälliges Rauschen erinnert. Das liegt daran, dass *es viele Möglichkeiten gibt, das Netzwerk dazu zu bringen, die Eingabe als Katze zu erkennen,*, darunter auch einige visuell unsinnige. Obwohl diese Bilder viele für Katzen typische Muster enthalten, gibt es nichts, was sie visuell unverwechselbar macht.

Um das Ergebnis zu verbessern, können wir der Verlustfunktion einen weiteren Term hinzufügen, der als **Variationsverlust**. bezeichnet wird. Dabei handelt es sich um eine Metrik, die angibt, wie ähnlich benachbarte Pixel im Bild sind. Durch die Minimierung des Variationsverlusts wird das Bild geglättet und Rauschen entfernt – dadurch werden visuell ansprechendere Muster sichtbar. Hier ist ein Beispiel für solche „idealen“ Bilder, die mit hoher Wahrscheinlichkeit als Katze beziehungsweise Zebra klassifiziert werden:

![Ideale Katze](../../../../../translated_images/de/ideal-cat.203dd4597643d6b0.webp) | ![Ideales Zebra](../../../../../translated_images/de/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideale Katze* | *Ideales Zebra*

Ein ähnlicher Ansatz lässt sich für sogenannte **adversarielle Angriffe** auf ein neuronales Netzwerk verwenden. Angenommen, wir möchten ein neuronales Netzwerk täuschen und einen Hund wie eine Katze aussehen lassen. Wenn wir das Bild eines Hundes nehmen, das vom Netzwerk als Hund erkannt wird, können wir es mithilfe der Gradientenabstiegsoptimierung ein wenig verändern, bis das Netzwerk beginnt, es als Katze zu klassifizieren:

![Bild eines Hundes](../../../../../translated_images/de/original-dog.8f68a67d2fe0911f.webp) | ![Bild eines Hundes, das als Katze klassifiziert wird](../../../../../translated_images/de/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Originalbild eines Hundes* | *Bild eines Hundes, das als Katze klassifiziert wird*

Den Code zur Reproduktion der obigen Ergebnisse finden Sie im folgenden Notebook:

* [Ideale und adversarielle Katze – TensorFlow](AdversarialCat_TF.ipynb)
## Fazit

Mit Transferlernen können Sie schnell einen Klassifikator für eine benutzerdefinierte Objektklassifizierungsaufgabe erstellen und eine hohe Genauigkeit erreichen. Sie sehen, dass komplexere Aufgaben, die wir jetzt lösen, mehr Rechenleistung erfordern und sich nicht ohne Weiteres auf der CPU lösen lassen. In der nächsten Einheit versuchen wir, mit einer schlankeren Implementierung dasselbe Modell mit weniger Rechenressourcen zu trainieren, was nur zu einer geringfügig niedrigeren Genauigkeit führt.

## 🚀 Herausforderung

In den zugehörigen Notebooks finden Sie am Ende Hinweise dazu, wie gut Transferlernen mit einigermaßen ähnlichen Trainingsdaten funktioniert (– etwa bei einer neuen Tierart). Experimentieren Sie mit völlig neuen Bildtypen, um zu sehen, wie gut oder schlecht Ihre Transferlernmodelle funktionieren.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Wiederholung und Selbststudium

Lesen Sie [TrainingTricks.md](TrainingTricks.md) durch, um Ihr Wissen über weitere Möglichkeiten zum Trainieren Ihrer Modelle zu vertiefen.

## [Aufgabe](lab/README.md)

In diesem Praktikum verwenden wir den realen [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) Haustierdatensatz mit 37 Katzen- und Hunderassen und erstellen einen Transferlern-Klassifikator.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->