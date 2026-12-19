# Klassifisering av kjæledyransikter

Laboratorieoppgave fra [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Oppgave

Tenk deg at du skal utvikle en applikasjon for en dyrebarnehage som katalogiserer alle kjæledyrene. En flott funksjon i en slik applikasjon ville være å automatisk finne rasen ut fra et fotografi. Dette kan gjøres på en god måte ved hjelp av nevrale nettverk.

Du må trene et konvolusjonelt nevralt nettverk til å klassifisere ulike raser av katter og hunder ved hjelp av **Pet Faces** datasettet.

## Datasettet

Vi skal bruke [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), som inneholder bilder av 37 ulike hunde- og katteraser.

![Datasettet vi skal jobbe med](../../../../../../translated_images/no/data.50b2a9d5484bdbf0.webp)

Bruk denne kodebiten for å laste ned datasettet:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Merk:** Bildene i Oxford-IIIT Pet Dataset er organisert etter filnavn (f.eks. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notatboken inneholder kode som organiserer disse bildene i rasespesifikke underkataloger for å gjøre klassifiseringen enklere.

## Starte notatboken

Start laboratorieoppgaven ved å åpne [PetFaces.ipynb](PetFaces.ipynb)

## Oppsummering

Du har løst et relativt komplekst problem med bildeklassifisering fra grunnen av! Det var ganske mange klasser, og likevel klarte du å oppnå rimelig god nøyaktighet! Det er også fornuftig å måle topp-k-nøyaktighet, fordi det er lett å forveksle noen av klassene som ikke er tydelig forskjellige, selv for mennesker.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->