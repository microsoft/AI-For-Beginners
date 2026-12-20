# Mountain Car für die Flucht trainieren

Laboraufgabe aus dem [Lehrplan „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

Dein Ziel ist es, einen RL-Agenten zu trainieren, der [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) in Gymnasium steuert.

<img alt="Mountain Car" src="../../../../../../translated_images/de/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Die Umgebung

Mountain Car besteht aus einem Auto, das in einem Tal gefangen ist. Ziel ist es, die Flagge am rechten Hügel zu erreichen. Die Aktionen sind, nach links zu beschleunigen, nach rechts zu beschleunigen oder nicht zu beschleunigen. Die Beobachtungen sind Position und Geschwindigkeit. Jeder Schritt bringt eine Belohnung von -1; eine Episode endet beim Erreichen des Ziels oder wird beim Zeitlimit abgebrochen.

## Notebook für den Einstieg

Beginne das Labor, indem du [MountainCar.ipynb](MountainCar.ipynb)

## Aufgaben

Passe den CartPole-Code aus der Lektion an Mountain Car an. Gymnasium bietet für alle Umgebungen dieselbe Schnittstelle, aber dein Algorithmus muss weiterhin zu den Beobachtungen, Aktionen, Belohnungen und Endbedingungen der jeweiligen Umgebung passen. Mountain Car hat zwei Beobachtungen ((Position und Geschwindigkeit)) sowie drei Aktionen, und seine Belohnungen unterscheiden sich von denen von CartPole.

Wenn du fertig bist, teste deine trainierte Policy in vielen separaten Episoden und vergleiche sie mit der zufälligen Baseline aus dem Notebook. Notiere deine Seeds und Einstellungen, damit andere deinen Lauf wiederholen können.

## Fazit

Gymnasium bietet für alle Umgebungen dieselbe Schnittstelle, sodass es oft unkompliziert ist, einen RL-Algorithmus in einer neuen Umgebung auszuprobieren. Du musst trotzdem prüfen, ob der Algorithmus zu den Beobachtungen, Aktionen und Belohnungen der Umgebung passt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->