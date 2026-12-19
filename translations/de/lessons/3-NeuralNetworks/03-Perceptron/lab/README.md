# Mehrklassenklassifizierung mit Perzeptrons

Laboraufgabe aus dem [Curriculum „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

Verwende den in dieser Lektion entwickelten Code zur binären Klassifizierung handgeschriebener MNIST-Ziffern, um einen Mehrklassenklassifikator zu erstellen, der jede Ziffer erkennen kann. Berechne die Klassifizierungsgenauigkeit auf dem Trainings- und Testdatensatz und gib die Konfusionsmatrix aus.

## Hinweise

1. Erstelle für jede Ziffer einen Datensatz für einen binären Klassifikator: „diese Ziffer gegenüber allen anderen Ziffern“
1. Trainiere 10 verschiedene Perzeptrons für die binäre Klassifizierung (eines für jede Ziffer)
1. Definiere eine Funktion, die eine Eingabeziffer klassifiziert

> **Hinweis**: Wenn wir die Gewichte aller 10 Perzeptrons zu einer Matrix zusammenfassen, sollten wir alle 10 Perzeptrons mit einer einzigen Matrixmultiplikation auf die Eingabeziffern anwenden können. Die wahrscheinlichste Ziffer lässt sich dann finden, indem man einfach die `argmax` Operation auf die Ausgabe anwendet.

## Notebook starten

Beginne das Labor, indem du [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->