# Segmentering av menneskekroppen

Laboppgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Oppgave

I videoproduksjon, for eksempel i værmeldinger, må vi ofte klippe ut et menneske fra kamerabildet og plassere det oppå et annet opptak. Dette gjøres vanligvis ved hjelp av **chroma key** -teknikker, der en person filmes foran en ensfarget bakgrunn som deretter fjernes. I denne laben skal vi trene en modell av et nevralt nettverk til å klippe ut menneskesilhuetten.

## Datasettet

Vi skal bruke [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) fra Kaggle. Last ned datasettet manuelt fra Kaggle.

## Starte notatboken

Start laben ved å åpne [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Oppsummering

Segmentering av kroppen er bare én av de vanlige oppgavene vi kan utføre med bilder av mennesker. Andre viktige oppgaver omfatter **skjelettdeteksjon** og **posisjonsdeteksjon**. Se nærmere på [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) -biblioteket for å se hvordan disse oppgavene kan implementeres.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->