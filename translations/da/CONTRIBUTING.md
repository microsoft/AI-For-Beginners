# Bidrag til AI for begyndere

Tak, fordi du hjælper nye elever. Du kan forbedre en lektion, rette en notebook, reparere et link eller gøre en forklaring tydeligere. Denne vejledning forklarer, hvordan du foreslår en ændring, og hvad bedømmere ser efter. AI-kodeagenter bør også følge [AGENTS.md](./AGENTS.md).

## Før du går i gang

**Bidragyderlicensaftale (CLA).** De fleste bidrag kræver en CLA, der angiver, at du har ret til at give os rettighederne til at bruge dit bidrag, og at du faktisk giver os disse rettigheder. Du kan få flere oplysninger på <https://cla.opensource.microsoft.com>. Når du opretter en pull request, kontrollerer en bot, om du skal underskrive, og fortæller dig, hvad du skal gøre. Du underskriver én gang for alle repositories, der bruger Microsoft CLA.

**Adfærdskodeks.** Dette projekt følger [Microsofts adfærdskodeks for open source](./CODE_OF_CONDUCT.md). Send spørgsmål eller bekymringer til [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Spørgsmål og hjælp.** Se [SUPPORT.md](./SUPPORT.md). Rapportér en sikkerhedssårbarhed privat, som beskrevet i [SECURITY.md](./SECURITY.md) . Opret ikke en offentlig sag om den.

## Oversættelser genereres automatisk

> **Rediger ikke oversatte filer.** Alle oversættelser udføres automatisk af [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) ud fra den engelske kilde. Manuelle ændringer af oversættelser accepteres ikke, og oversætteren overskriver dem.

- Tilføj, rediger, omdøb eller slet ikke noget i `translations/`, `translated_images/` eller en anden mappe med navnet `translations`.
- Ret en fejl, der forekommer på alle sprog, ved at rette den engelske fil i dette repository. Oversættelserne opdateres automatisk.
- Hvis du vil rapportere et problem på ét sprog, f.eks. forkert ordvalg, ødelagt formatering eller ikke-oversat tekst, eller bede om et nyt sprog, skal du oprette en sag i [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- En pull request, der ændrer oversatte filer, lukkes med en henvisning til dette afsnit.

Flere oplysninger findes i [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Hvad du kan bidrage med

Gode bidrag:

- Ret stavefejl, grammatikfejl og ødelagte eller flyttede links.
- Reparer kode, der ikke længere kører, fordi et bibliotek er ændret, en model er udfaset, eller et datasæt er flyttet.
- Forklar et begreb tydeligere, eller tilføj alternativ tekst, beskrivende linktekst og billedtekster.
- Tag fat på et emne fra listen »Looking for Contributions« i [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Opret en sag, og vent på svar fra en vedligeholder, før du går i gang med en ny lektion eller et nyt projekt, en ny afhængighed eller et nyt værktøj, en ændring af webstedet, buildprocessen eller CI eller en omskrivning, der spænder over flere lektioner.

## Retningslinjer

### Hold det småt, og forklar hvorfor

Foretag én logisk ændring pr. pull request. Beskriv, hvad der er ændret, og hvorfor (»linket gav 404«, »notebooken virkede ikke med den aktuelle Keras-version«). Bedømmerne læser først beskrivelsen. Link til den relaterede sag.

### Sørg for, at koden kan køres

Kør alle notebooks eller scripts, du ændrer, fra start til slut i et rent miljø, og angiv i pull requesten, hvad du har kørt. Brug Python 3.11 eller 3.12 (se [troubleshoot.md](./troubleshoot.md)). Mærk hver kontrol `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` eller `NOT RUN`, angiv kommandoen og miljøet, og fremstil ikke en hurtig kontrol som en fuld kørsel. [AGENTS.md](./AGENTS.md) definerer mærkaterne, og [etc/notebook-tests](./etc/notebook-tests/README.md) kan køre en notebook og gemme dokumentationen.

### Brug aktuelle, understøttede modeller

Ingen model, som en eksempelopgave, øvelse eller workshop beder en elev om at bruge, må være forældet, udfaset, ældre eller i forhåndsvisning. Ideelt set skal der være mindst seks måneders offentlig tilgængelighed tilbage.

Hvis du finder en forældet model, skal du erstatte den. Kør derefter alle kodeeksempler og øvelser, der brugte den, igen, og opdater teksten, outputtet, skærmbillederne og quizspørgsmålene, der nævner den. Kør [model preflight](./etc/model-preflight/README.md) og indsæt resultatet i pull requesten. Historiske omtaler, såsom »GPT-3 blev lanceret i 2020«, beholder deres oprindelige navne. De fulde regler findes i [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Fastlås og synkroniser afhængigheder

Fastlås pakker til præcise versioner i de offentlige registre (PyPI og npm). Sørg for, at `requirements.txt` og `.devcontainer/requirements.txt` er identiske. Binder har sin egen `binder/requirements.txt`. Forklar enhver ny afhængighed i pull requesten, og indsend aldrig legitimationsoplysninger eller private URL'er til pakkekilder.

### Quizzer

Rediger den engelske quizkilde, `etc/quiz-src/questions-en.txt`. Rediger ikke den genererede JSON i `etc/quiz-app/src/assets/translations/`. Skriv i pull requesten, at quizkilden er ændret, så en vedligeholder kan generere JSON-filen igen. Før du ændrer quizappen, skal du køre `npm run lint` i `etc/quiz-app`.

### Links, billeder og tilgængelighed

Brug relative links i repositoryet og beskrivende linktekst. Kontrollér, at alle links, du tilføjer eller beholder, stadig virker. Giv hvert billede alternativ tekst, der beskriver, hvad det viser.

### Ingen hemmeligheder eller personoplysninger

Indsend ikke nøgler, tokens, endpoints, personoplysninger eller private URL'er til pakkekilder, og kontrollér også, at notebook-output ikke indeholder dem.

## Tjekliste til pull request

Den [pull request-skabelon](./.github/PULL_REQUEST_TEMPLATE.md) indeholder den samme liste.

- [ ] Én logisk ændring, og beskrivelsen forklarer hvorfor.
- [ ] Kun engelske filer. Ingen ændringer under `translations/`, `translated_images/` eller en anden mappe med navnet `translations`.
- [ ] Jeg kørte alle notebooks eller scripts, jeg ændrede, og jeg angiver, hvad der blev og ikke blev kørt.
- [ ] Alle modeller i ændrede eksempler er aktuelle. Hvis jeg har erstattet en model, har jeg kørt alt, der brugte den, igen og vedhæftet resultatet fra preflight-kontrollen.
- [ ] Links virker, og billeder har alternativ tekst.
- [ ] Afhængigheder er fastlåst, og de to requirements-filer stemmer overens.
- [ ] Ingen hemmeligheder, endpoints eller personoplysninger.
- [ ] Jeg tilføjede en linje i [changelog.md](./changelog.md) hvis eleverne vil bemærke ændringen.

## Redaktionelt omfang og tredjepartsprodukter

Dette kursus underviser i idéer, ikke produkter. En lektion nævner et værktøj, bibliotek, en model eller tjeneste, når det hjælper eleverne med at forstå et begreb eller gennemføre en øvelse, og linker til den officielle dokumentation. Pull requests, der promoverer et produkt, en tjeneste, et kursus, et nyhedsbrev eller et personligt projekt, som lektionen ikke har brug for, falder uden for omfanget, medmindre en vedligeholder først har godkendt dem i en sag. Tilføj ikke affiliate- eller sporingslinks.

## Gennemgang og automatiserede kontroller

En vedligeholder gennemgår hver pull request. Automatiserede kontroller omfatter CodeQL, en sikkerhedsscanning af notebooks samt sikkerheds- og browsertests af quizappen. Dependabot foreslår opdateringer af afhængigheder. Ændringer under `.github/`, og i `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` og `CODE_OF_CONDUCT.md`, kræver altid gennemgang af en vedligeholder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->