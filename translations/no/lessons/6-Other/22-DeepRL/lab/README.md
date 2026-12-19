# Tren Mountain Car til å unnslippe

Laboratorieoppgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Oppgave

Målet ditt er å trene en RL-agent til å styre [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) i Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/no/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Miljøet

Mountain Car består av en bil som er fanget i en dal. Målet er å nå flagget på den høyre åsen. Handlingene er å akselerere mot venstre, akselerere mot høyre eller ikke akselerere. Observasjonene er posisjon og hastighet. Hvert steg gir en belønning på -1. En episode avsluttes når målet nås, eller avkortes når tidsgrensen nås.

## Startnotatbok

Start laboratorieoppgaven ved å åpne [MountainCar.ipynb](MountainCar.ipynb)

## Hva du skal gjøre

Tilpass CartPole-koden fra leksjonen til Mountain Car. Gymnasium gir alle miljøer det samme grensesnittet, men algoritmen din må fortsatt passe til miljøets observasjoner, handlinger, belønninger og avslutningsbetingelser. Mountain Car har to observasjoner (posisjon og hastighet) og tre handlinger, og belønningene er annerledes enn i CartPole.

Når du er ferdig, tester du den trente policyen din på mange separate episoder og sammenligner den med den tilfeldige referansepolicyen fra notatboken. Noter frøene og innstillingene dine, slik at andre kan gjenta kjøringen din.

## Oppsummering

Gymnasium gir alle miljøer det samme grensesnittet, så det er ofte enkelt å prøve en RL-algoritme på et nytt miljø. Du må fortsatt kontrollere at algoritmen passer til miljøets observasjoner, handlinger og belønninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->