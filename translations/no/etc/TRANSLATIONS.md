# Oversettelser

Alle oversettelsene av AI for Beginners fullføres automatisk av [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) fra den engelske kilden. Folk oversetter ikke leksjonene manuelt i dette repositoriet.

## Ikke gjør manuelle endringer

Ikke opprett, rediger, gi nytt navn til, flytt eller slett filer på disse stedene:

- `translations/` og `translated_images/` i roten av repositoriet.
- En hvilken som helst annen mappe som heter `translations`, inkludert `etc/quiz-app/src/assets/translations/`. Den mappen inneholder også de genererte quizdataene for engelsk.
- Alle filer med et språkkode i navnet, for eksempel `README.ja.md`.

Oversetteren genererer disse filene på nytt fra den engelske kilden, så en manuell endring blir overskrevet, og språkene vil avvike fra hverandre. En pull-forespørsel som endrer dem, blir lukket med en henvisning til denne siden.

## Hva du kan gjøre i stedet

| Du fant | Hva du kan gjøre |
|---|---|
| En feil i en engelskspråklig leksjon, notatbok, oppgave eller quizoppgave | Rett den engelske kilden i en pull-forespørsel her. Oversettelsene oppdateres automatisk. Se [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Feil eller unaturlig formulering, ødelagt formatering eller tekst som ikke er oversatt til ett språk | Opprett en sak i [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) og bruk **tilbakemeldingsskjemaet for oversettelser** . |
| En forespørsel om et nytt språk | Opprett en sak i Azure/co-op-translator og bruk **skjemaet for forespørsel om språkstøtte** skjemaet. De [støttede språkene](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) er oppført der. |
| En quiz i quizappen ser feil ut eller er utdatert | Rediger den engelske kilden `etc/quiz-src/questions-en.txt` og nevn det i pull-forespørselen, slik at en vedlikeholder kan generere quizdataene på nytt. |

## Last ned kurset uten oversettelsene

Oversettelsene utgjør de fleste filene i dette repositoriet. Hvis du vil klone det uten dem, bruker du sparse checkout i delen «Multi-Language Support» i [README](../README.md).

Takk for at du hjelper alle elever, på alle språk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->