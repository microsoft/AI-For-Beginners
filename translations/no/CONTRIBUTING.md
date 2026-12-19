# Bidra til AI for nybegynnere

Takk for at du hjelper nye lærende. Du kan forbedre en leksjon, rette en notatbok, reparere en lenke eller gjøre en forklaring tydeligere. Denne veiledningen forklarer hvordan du foreslår en endring, og hva fagfellene ser etter. AI-kodeagenter bør også følge [AGENTS.md](./AGENTS.md).

## Før du begynner

**Bidragsyterlisensavtale (CLA).** De fleste bidrag krever en CLA som sier at du har rett til å gi oss, og faktisk gir oss, rettighetene til å bruke bidraget ditt. Du finner mer informasjon på <https://cla.opensource.microsoft.com>. Når du åpner en pull-forespørsel, sjekker en bot om du må signere, og forteller deg hva du skal gjøre. Du signerer én gang for alle repositoriene som bruker Microsoft CLA.

**Retningslinjer for god oppførsel.** Dette prosjektet følger [Microsofts retningslinjer for god oppførsel i åpen kildekode](./CODE_OF_CONDUCT.md). Send spørsmål eller bekymringer til [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Spørsmål og hjelp.** Se [SUPPORT.md](./SUPPORT.md). Rapporter et sikkerhetsproblem privat, slik [SECURITY.md](./SECURITY.md) beskriver. Ikke opprett en offentlig sak om det.

## Oversettelser genereres automatisk

> **Ikke rediger oversatte filer.** Alle oversettelser fullføres automatisk av [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) fra den engelske kilden. Manuelle endringer i oversettelser godtas ikke, og oversetteren overskriver dem.

- Ikke legg til, rediger, gi nytt navn til eller slett noe i `translations/`, `translated_images/` eller i andre mapper som heter `translations`.
- Hvis du vil rette en feil som forekommer på alle språk, retter du den engelske filen i dette repositoriet. Oversettelsene oppdateres automatisk.
- Hvis du vil rapportere et problem på ett språk, for eksempel feil ordlyd, ødelagt formatering eller tekst som ikke er oversatt, eller be om et nytt språk, oppretter du en sak i [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- En pull-forespørsel som endrer oversatte filer, blir lukket med en henvisning til denne delen.

Du finner mer informasjon i [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Hva du kan bidra med

Gode bidrag:

- Rett skrivefeil, grammatikkfeil og ødelagte eller flyttede lenker.
- Reparer kode som ikke lenger kjører fordi et bibliotek er endret, en modell er avviklet eller et datasett er flyttet.
- Forklar et konsept tydeligere, eller legg til alternativ tekst, beskrivende lenketekst og bildetekster.
- Ta for deg et emne fra listen «Looking for Contributions» i [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Opprett en sak og vent på svar fra en vedlikeholder før du begynner på en ny leksjon eller et nytt prosjekt, en ny avhengighet eller et nytt verktøy, en endring av nettstedet, byggingen eller CI, eller en omskriving som omfatter flere leksjoner.

## Retningslinjer

### Hold det lite og forklar hvorfor

Gjør én logisk endring per pull-forespørsel. Si hva som er endret og hvorfor («lenken ga 404», «notatboken feilet med gjeldende Keras»). Fagfellene leser beskrivelsen først. Lenke til saken som endringen gjelder.

### Sørg for at koden kjører

Kjør hver notatbok eller hvert skript du endrer fra start til slutt i et rent miljø, og oppgi i pull-forespørselen hva du kjørte. Bruk Python 3.11 eller 3.12 (se [troubleshoot.md](./troubleshoot.md)). Merk hver kontroll `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` eller `NOT RUN`, oppgi kommandoen og miljøet, og ikke framstill en rask test som en fullstendig kjøring. [AGENTS.md](./AGENTS.md) definerer etikettene, og [etc/notebook-tests](./etc/notebook-tests/README.md) kan kjøre en notatbok og lagre dokumentasjonen.

### Bruk oppdaterte, støttede modeller

Ingen modell som en eksempeloppgave, øvelse eller lab ber en lærende om å bruke, skal være utdatert, avviklet, eldre eller under forhåndsvisning. Ideelt sett skal det gjenstå minst seks måneder av den publiserte tilgjengelighetsperioden.

Hvis du finner en utdatert modell, erstatter du den. Kjør deretter på nytt og rett alle kodeeksempler og øvelser som brukte den, og oppdater tekst, resultater, skjermbilder og quizspørsmål som omtaler den. Kjør [model preflight](./etc/model-preflight/README.md) og lim inn resultatet i pull-forespørselen. Omtaler av historisk art, som «GPT-3 dukket opp i 2020», beholder de opprinnelige navnene. De fullstendige reglene står i [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Lås og synkroniser avhengigheter

Lås pakker til nøyaktige versjoner i de offentlige pakkeregistrene (PyPI og npm). Hold `requirements.txt` og `.devcontainer/requirements.txt` identiske. Binder har sin egen `binder/requirements.txt`. Forklar alle nye avhengigheter i pull-forespørselen, og legg aldri inn legitimasjon eller private URL-er til pakkekilder.

### Quizzer

Rediger den engelske quizkilden, `etc/quiz-src/questions-en.txt`. Ikke rediger den genererte JSON-filen i `etc/quiz-app/src/assets/translations/`. Si i pull-forespørselen at quizkilden er endret, slik at en vedlikeholder kan generere JSON-filen på nytt. Før du endrer quizappen, kjører du `npm run lint` i `etc/quiz-app`.

### Lenker, bilder og tilgjengelighet

Bruk relative lenker i repositoriet og beskrivende lenketekst. Kontroller at alle lenker du legger til eller beholder, fortsatt fungerer. Gi hvert bilde alternativ tekst som beskriver hva det viser.

### Ingen hemmeligheter eller personopplysninger

Ikke legg inn nøkler, token, endepunkter, personopplysninger eller private URL-er til pakkekilder, og kontroller også at utdata fra notatbøker ikke inneholder dette.

## Sjekkliste for pull-forespørsler

Den [malen for pull-forespørsler](./.github/PULL_REQUEST_TEMPLATE.md) har den samme listen.

- [ ] Én logisk endring, og beskrivelsen forklarer hvorfor.
- [ ] Bare engelske filer. Ingen endringer under `translations/`, `translated_images/` eller i andre mapper som heter `translations`.
- [ ] Jeg kjørte alle notatbøkene eller skriptene jeg endret, og oppgir hva som ble kjørt og hva som ikke ble kjørt.
- [ ] Alle modellene i endrede eksempler er oppdaterte. Der jeg erstattet en modell, kjørte jeg på nytt alt som brukte den, og la ved resultatet fra preflight-kontrollen.
- [ ] Lenkene fungerer, og bildene har alternativ tekst.
- [ ] Avhengighetene er låst, og de to kravfilene samsvarer.
- [ ] Ingen hemmeligheter, endepunkter eller personopplysninger.
- [ ] Jeg la til en linje i [changelog.md](./changelog.md) hvis lærende vil merke endringen.

## Redaksjonelt omfang og tredjepartsprodukter

Dette kurset lærer bort ideer, ikke produkter. En leksjon nevner et verktøy, bibliotek, en modell eller tjeneste når det hjelper lærende med å forstå et konsept eller fullføre en øvelse, og lenker til den offisielle dokumentasjonen. Pull-forespørsler som fremmer et produkt, en tjeneste, et kurs, et nyhetsbrev eller et personlig prosjekt som leksjonen ikke trenger, faller utenfor omfanget, med mindre en vedlikeholder har godkjent dem i en sak på forhånd. Ikke legg til affiliatelenker eller sporingslenker.

## Gjennomgang og automatiserte kontroller

En vedlikeholder gjennomgår hver pull-forespørsel. Automatiserte kontroller omfatter CodeQL, en sikkerhetsskanning av notatbøkene og sikkerhets- og nettlesertester for quizappen. Dependabot foreslår oppdateringer av avhengigheter. Endringer under `.github/`, og i `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` og `CODE_OF_CONDUCT.md`, må alltid gjennomgås av en vedlikeholder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->