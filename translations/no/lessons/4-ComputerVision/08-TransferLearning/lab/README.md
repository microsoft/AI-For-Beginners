# Klassifisering av Oxford Pets med overføringslæring

Laboratorieoppgave fra [AI for Beginners-pensumet](https://github.com/microsoft/ai-for-beginners).

## Oppgave

Tenk deg at du skal utvikle en app for et dyrepensjonat som katalogiserer alle kjæledyrene. En av de nyttigste funksjonene i en slik app ville være å automatisk finne rasen ut fra et fotografi. I denne oppgaven skal vi bruke overføringslæring til å klassifisere bilder av ekte kjæledyr fra [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) datasettet for kjæledyr.

## Datasettet

Vi skal bruke det opprinnelige [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) datasettet for kjæledyr, som inneholder 37 forskjellige raser av hunder og katter.

Bruk dette kodeutdraget for å laste ned datasettet:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Starte notatboken

Start laboratorieoppgaven ved å åpne [OxfordPets.ipynb](OxfordPets.ipynb)

## Oppsummering

Overføringslæring og forhåndstrente nettverk gjør det relativt enkelt å løse problemer med klassifisering av bilder fra den virkelige verden. Forhåndstrente nettverk fungerer imidlertid godt på bilder av lignende typer, og hvis vi begynner å klassifisere svært forskjellige bilder (f.eks. medisinske bilder), er det sannsynlig at vi får mye dårligere resultater.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->