# Flerklasseklassifisering med perceptron

Laboratorieoppgave fra [Læreplanen AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Oppgave

Bruk koden vi har utviklet i denne leksjonen for binær klassifisering av håndskrevne MNIST-sifre, og lag en flerklasseklassifikator som kan gjenkjenne alle sifrene. Beregn klassifiseringsnøyaktigheten på trenings- og testdatasettet, og skriv ut forvekslingsmatrisen.

## Tips

1. For hvert siffer lager du et datasett for en binær klassifikator av typen «dette sifferet kontra alle de andre sifrene»
1. Tren 10 forskjellige perceptroner for binær klassifisering (én for hvert siffer)
1. Definer en funksjon som klassifiserer et inndatasiffer

> **Tips**: Hvis vi kombinerer vektene til alle de 10 perceptronene i én matrise, bør vi kunne bruke alle de 10 perceptronene på inndatasifrene med én matrisemultiplikasjon. Det mest sannsynlige sifferet kan da finnes ved ganske enkelt å bruke `argmax` operasjonen på utdataene.

## Starte notatboken

Start laboratorieoppgaven ved å åpne [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->