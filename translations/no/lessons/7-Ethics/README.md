# Etisk og ansvarlig KI

Du har nesten fullført dette kurset, og jeg håper at du nå tydelig ser at KI bygger på en rekke formelle matematiske metoder som gjør det mulig for oss å finne sammenhenger i data og trene modeller til å gjenskape enkelte aspekter ved menneskelig atferd. På dette tidspunktet i historien ser vi på KI som et svært kraftig verktøy for å hente ut mønstre fra data og bruke disse mønstrene til å løse nye problemer.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

I science fiction ser vi imidlertid ofte historier der KI utgjør en fare for menneskeheten. Vanligvis dreier disse historiene seg om en eller annen form for KI-opprør, der KI bestemmer seg for å konfrontere mennesker. Dette antyder at KI har en form for følelser eller kan ta beslutninger som utviklerne ikke har forutsett.

De reelle risikoene er mer hverdagslige. Mange modeller i dette kurset bruker numeriske beregninger for å lære mønstre, mens andre KI-systemer bruker symbolske regler. Begge typer kan forårsake skade gjennom misbruk eller på grunn av feil og designvalg, selv når ingen har til hensikt å skade noen.

## Prinsipper for ansvarlig KI

For å unngå utilsiktet eller bevisst misbruk av KI beskriver Microsoft de viktige [prinsippene for ansvarlig KI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). De seks prinsippene er:

* **Rettferdighet**: KI-systemer bør behandle alle mennesker rettferdig. En ansettelsesmodell som er trent på tidligere ansettelsesbeslutninger, kan gjenta tidligere diskriminering. Kontroller treningsdataene og resultatene for ulike grupper, og involver menneskene som blir berørt. Det gjør ikke et system rettferdig å balansere dataene alene.
* **Pålitelighet og sikkerhet**: KI-systemer bør fungere pålitelig og sikkert. Modeller gjør feil, og de kan oppføre seg annerledes med data som skiller seg fra dataene de ble testet på. Test modellen i den sammenhengen den skal brukes i. Tenk over hvordan den kan svikte, og legg til sikkerhetstiltak som står i forhold til den mulige skaden. En modells skår er ikke alltid en reell sannsynlighet: En modell som sier «90 % sikker», kan ha rett sjeldnere enn 90 % av gangene.
* **Personvern og sikkerhet**: KI-systemer bør være sikre og respektere personvernet. En modell kan memorere deler av treningsdataene og avsløre dem senere. Samle bare inn sensitive data du trenger, kontroller hvem som har tilgang til dem, og vurder risikoen gjennom hele systemets levetid. Det at en modell trenes på data, gjør ikke dataene private.
* **Inkludering**: KI-systemer bør gjøre alle i stand til å delta og involvere alle mennesker, uavhengig av bakgrunn. Involver mennesker med ulike behov og ulik bakgrunn, inkludert personer med funksjonsnedsettelser, når du utformer og tester et system. Kontroller at det er tilgjengelig, og at det fungerer godt for grupper som sjelden forekommer i dataene.
* **Åpenhet**: KI-systemer bør være forståelige. Fortell folk når KI brukes, hva den brukes til, og hvilke begrensninger den har. En tolkbar modell er en modell der folk kan forklare beslutningene. Det er nyttig, men viser ikke i seg selv at et system er sikkert eller rettferdig.
* **Ansvarlighet**: Mennesker bør holdes ansvarlige for KI-systemer. Bestem hvilke personer og organisasjoner som har ansvar for beslutninger, overvåking og retting av problemer. Menneskelig tilsyn fungerer bare når de ansvarlige har myndighet til å utfordre eller korrigere et resultat. Det er ikke nok å legge til en person i arbeidsflyten.

## Verktøy for ansvarlig KI

Microsoft har utviklet [verktøykassen for ansvarlig KI](https://github.com/microsoft/responsible-ai-toolbox) som inneholder en rekke verktøy:

* Instrumentbord for tolkbarhet (InterpretML)
* Instrumentbord for rettferdighet (FairLearn)
* Instrumentbord for feilanalyse
* Instrumentbord for ansvarlig KI, som inkluderer

   - EconML – verktøy for kausalanalyse, med fokus på hypotetiske spørsmål
   - DiCE – verktøy for kontrafaktisk analyse, som lar deg se hvilke funksjoner som må endres for å påvirke modellens beslutning

Hvis du vil vite mer om KI-etikk, kan du gå til [denne leksjonen](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) i læreplanen for maskinlæring, som inkluderer oppgaver.

## Gjennomgang og selvstudium

Ta denne [Learn-modulen](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) for å lære mer om ansvarlig KI.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->