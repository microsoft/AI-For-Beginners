# Multiklasseclassificatie met perceptron

Labopdracht uit het [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Opdracht

Gebruik de code die we in deze les hebben ontwikkeld voor de binaire classificatie van handgeschreven MNIST-cijfers om een multiklasseclassificator te maken die elk cijfer kan herkennen. Bereken de classificatienauwkeurigheid op de trainings- en testdataset en druk de verwarringsmatrix af.

## Aanwijzingen

1. Maak voor elk cijfer een dataset voor een binaire classifier van ‘dit cijfer versus alle andere cijfers’
1. Train 10 verschillende perceptrons voor binaire classificatie (één voor elk cijfer)
1. Definieer een functie die een ingevoerd cijfer classificeert

> **Tip**: Als we de gewichten van alle 10 perceptrons combineren in één matrix, kunnen we alle 10 perceptrons op de ingevoerde cijfers toepassen met één matrixvermenigvuldiging. Het meest waarschijnlijke cijfer kan dan worden gevonden door simpelweg de `argmax` bewerking op de uitvoer toe te passen.

## Notebook starten

Start het lab door [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->