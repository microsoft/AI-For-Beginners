# Multimodale nettverk

Etter suksessen med transformermodeller for å løse NLP-oppgaver har lignende arkitekturer blitt brukt innen datasyn. Multimodale modeller kombinerer ulike typer data, for eksempel bilder og tekst. Denne leksjonen introduserer CLIP, som kobler bilder til tekst, og deretter generatorene som lager bilder fra tekst: DALL·E (en utgått modell som beholdes av historiske grunner) og de vertsbaserte tekst-til-bilde-modellene som erstattet den.

## Kontrastiv forhåndstrening av språk og bilder (CLIP)

Hovedideen med CLIP er å kunne sammenligne tekstbeskrivelser med et bilde og avgjøre hvor godt bildet samsvarer med beskrivelsen.

![CLIP bruker separate bilde- og tekstkodere til å sammenligne parvise representasjoner](../../../../../translated_images/no/clip-arch.b3dbf20b4e8ed8be.webp)

> *Bilde fra [OpenAIs CLIP-blogginnlegg](https://openai.com/index/clip/)*

Modellen trenes på bilder hentet fra Internett og bildetekstene deres. For hver batch tar vi N par av (bilde, tekst), og konverterer dem til vektorrepresentasjoner I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Disse representasjonene kobles deretter sammen. Tapsfunksjonen defineres slik at cosinuslikheten maksimeres mellom vektorer som svarer til ett par (f.eks. I<sub>i</sub> og T<sub>i</sub>), og cosinuslikheten minimeres mellom alle de andre parene. Derfor kalles denne tilnærmingen **kontrastiv**.

CLIP-modellen og biblioteket er tilgjengelige fra [OpenAIs GitHub-repositorium](https://github.com/openai/CLIP). Tilnærmingen beskrives i [OpenAIs CLIP-blogginnlegg](https://openai.com/index/clip/), og mer detaljert i artikkelen [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Når modellen er forhåndstrent, kan vi gi den bilder og tekstbeskrivelser for å få likhetsskårer. Bruk av softmax på skårene gir relative verdier for kandidatene som er oppgitt, ikke kalibrerte sannsynligheter for at en beskrivelse er sann. Skårene og prediksjonene avhenger av beskrivelsene og alternativene som velges. CLIP kan brukes til flere oppgaver:

**Bildeklassifisering**

Anta at vi skal klassifisere bilder som for eksempel katter, hunder og mennesker. I dette tilfellet kan vi gi modellen et bilde og en rekke tekstbeskrivelser: "*et bilde av en katt*", "*et bilde av en hund*", "*et bilde av et menneske*". Velg beskrivelsen med høyest likhetsskår, men husk at den riktige beskrivelsen kanskje ikke finnes blant alternativene.

![Det samme CLIP-diagrammet: hvert bilde skåres mot hver tekstbeskrivelse i et rutenett; klassifiseringen velger den høyeste skåren i raden for ett bilde](../../../../../translated_images/no/clip-class.3af42ef0b2b19369.webp)

> *Bilde fra [OpenAIs CLIP-blogginnlegg](https://openai.com/index/clip/)*

**Tekstbasert bildesøk**

Vi kan også gjøre det motsatte. Hvis vi har en samling bilder, kan vi sende denne samlingen til modellen sammen med en tekstbeskrivelse – da får vi bildet som ligner mest på den angitte beskrivelsen.

## ✍️ Eksempel: [Bruke CLIP til bildeklassifisering og bildesøk](Clip.ipynb)

Åpne [Clip.ipynb](Clip.ipynb) notatboken for å se CLIP i bruk.

## Bildegenerering med VQGAN+CLIP

CLIP kan også brukes til **bildegenerering** fra en tekstbeskrivelse. For å gjøre dette trenger vi en **generatormodell** som kan generere bilder basert på en vektorinndata. En slik modell kalles [VQGAN](https://compvis.github.io/taming-transformers/) (vektorkvantisert GAN).

VQGAN-tilnærmingen kombinerer en konvolusjonell bildeenkoder og -dekoder med en innlært **kodebok,**, en samling gjenbrukbare bildedeler. Under opplæringen hjelper en patchbasert **diskriminator** dekoderen med å lage realistiske detaljer. Diskriminatoren er et nettverk som vurderer om hver bildepatch ser ekte ut. En autoregressiv transformermodell lærer deretter å forutsi sekvenser av kodebokoppføringer, som er metoden det opprinnelige arbeidet bruker til å generere nye bilder. En separat CLIP-veiledet optimalisering kan bruke dekoderen uten å trekke utvalg fra transformermodellen.

Les mer om VQGAN på nettstedet [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Verken VQGAN eller en konvensjonell GAN garanterer et sammenhengende bilde for alle inndata. CLIP-veiledning gjør det mulig å styre genereringen mot en tekstbeskrivelse, men garanterer ikke at resultatet samsvarer med den.

![En generator lager et bilde som CLIP sammenligner med en tekstbeskrivelse; sammenligningen styrer optimaliseringen](../../../../../translated_images/no/vqgan.5027fe05051dfa31.webp)

For å generere et bilde som samsvarer med en tekstbeskrivelse, starter vi med en tilfeldig vektor for koding som sendes gjennom VQGAN for å lage et bilde. Deretter brukes CLIP til å beregne en tapsfunksjon som viser hvor godt bildet samsvarer med tekstbeskrivelsen. Målet er så å minimere dette tapet ved å bruke tilbakepropagering til å justere parameterne i inndatavektoren.

Et bibliotek som implementerte VQGAN+CLIP, var [Pixray](https://github.com/pixray/pixray). Hovedgrenen har ikke blitt endret siden 2022, så betrakt det som et historisk eksempel snarere enn et verktøy å begynne med.

![Bilde laget av Pixray](../../../../../translated_images/no/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Bilde laget av Pixray](../../../../../translated_images/no/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Bilde laget av Pixray](../../../../../translated_images/no/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Bilde generert fra beskrivelsen *et nærbilde i akvarell av en ung mannlig litteraturlærer med en bok* | Bilde generert fra beskrivelsen *et nærbilde i oljemaling av en ung kvinnelig informatikk­lærer med en datamaskin* | Bilde generert fra beskrivelsen *et nærbilde i oljemaling av en eldre mannlig matematikklærer foran en tavle*

> Bilder fra samlingen **Artificial Teachers** av [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (utgått) og hva som erstattet det

DALL·E var OpenAIs første allment kjente familie av tekst-til-bilde-modeller. Den er **utgått**, så du kan ikke kjøre den i dag. Den er likevel verdt å kjenne til av historiske grunner, fordi de to versjonene brukte to ulike ideer.

* **DALL·E 1** ([kunngjøringen](https://openai.com/index/dall-e/)) var en versjon av GPT-3 med 12 milliarder parametere. Den leste teksten og bildet som én tokenstrøm, slik at den kunne fortsette en tekstbeskrivelse med tokenene til et bilde.
* **DALL·E 2** ([kunngjøringen](https://openai.com/index/dall-e-2/)) brukte en **diffusjonsmodell** veiledet av CLIP-bildeembeddinger i stedet for én tokenstrøm. En diffusjonsmodell starter med tilfeldig støy og fjerner den trinn for trinn. Se [forfatternes forskningsbeskrivelse](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAIs [side om avvikling](https://developers.openai.com/api/docs/deprecations) (lest 2026-12-11) oppgir `dall-e-2` og `dall-e-3` med avviklingsdato 12. mai 2026, og viser til veiledningen deres for bildegenerering som erstatning. Microsoft Learns [liste over modeller som selges direkte via Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (lest 2026-12-11) oppfører ikke lenger noen DALL·E-modeller. Vi kunne ikke bekrefte når DALL·E 1 sluttet å være tilgjengelig.

### Dagens tekst-til-bilde-modeller

I Microsoft Foundry kommer tekst-til-bilde-modeller nå hovedsakelig fra to familier: OpenAIs **gpt-image** modeller og Microsofts **MAI-Image** modeller. Learn-siden ovenfor oppfører gpt-image-modellene, og den valgfrie [laben for MAI-bildemodeller](../../4-ComputerVision/X1-MAIVision/README.md) bruker MAI-Image-API-et.

Hvordan skiller de seg fra tilnærmingene fra 2021 og 2022? Diffusjon, ideen bak DALL·E 2, er nå et vanlig grunnlag for bildegeneratorer, og Microsoft beskriver MAI-Image 2.7 som diffusjonsbasert i sitt [modellkort](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF-en vi leste, er datert november 2026). Vi fant ingen tilsvarende arkitekturbeskrivelse for gpt-image-modellene, så vi kommer ikke med noen påstand om dette. To praktiske forskjeller er enklere å kontrollere: Dagens modeller kan også **redigere** et bilde du laster opp, og du bruker dem som en vertsbasert tjeneste med din egen distribusjon i stedet for å kjøre en modell selv.

Modellnavn og datoer endres raskt, så denne tabellen er et øyeblikksbilde, ikke en anbefaling. Sjekk [planen for avvikling av Foundry-modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) før du bruker en modell.

**Bildemodeller per desember 2026** (Microsoft Learn, lest 2026-12-11)

| Modell | Status | Avviklingsdato |
|---|---|---|
| gpt-image-1 | Forhåndsversjon | 2026-10-28 (allerede utgått) |
| gpt-image-1-mini | Generelt tilgjengelig | 2027-04-07 |
| gpt-image-1.5 | Generelt tilgjengelig | 2027-06-16 |
| gpt-image-2 | Generelt tilgjengelig | 2027-10-21 |
| gpt-image-2.5-flare | Generelt tilgjengelig | 2027-09-09 |
| gpt-image-2.5-sunburst | Generelt tilgjengelig | 2027-09-09 |
| MAI-Image-2.6 og 2.6-Flash | Generelt tilgjengelig i avviklingsplanen, forhåndsversjon på modellsiden | 2027-05-01 |
| MAI-Image-2.7 og 2.7-Flash | Forhåndsversjon | ikke oppført |

Datoene for OpenAIs eget API kan avvike fra Azure-datoene. OpenAIs side om avvikling oppgir for eksempel `gpt-image-2` med avviklingsdato 10. februar 2027, tidligere enn Azure-datoen ovenfor. Sjekk alltid plattformen du skal bruke. Vi kunne heller ikke bekrefte om alle modellene er åpne for nye brukere eller krever registrering; Microsofts [side om begrenset tilgang](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) oppgir at registrering bare kreves for modeller som er merket med begrenset tilgang.

### Tekst til video

Modeller kan også generere korte videoer fra tekst. OpenAIs Sora er den mest kjente. OpenAIs [hjelpeartikkel](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (lest 2026-12-11) oppgir at Sora-opplevelsene på nettet og i appen ble avviklet 26. april 2026, og at Sora-API-et ble avviklet 24. september 2026. Den samme siden om avvikling oppfører `sora-2` uten noen direkte erstatning. Likevel beskrev Microsoft Learns modellsiden fortsatt `sora-2` som «i forhåndsversjon» samme dag, og vi kunne ikke bekrefte avviklingsdatoen for Azure. Fordi kildene er uenige, bruker eller anbefaler ikke denne leksjonen noen videomodell.

## Bilder fra 2023

Disse tre bildene ble laget i juni 2023 med DALL·E 2, som nå er utgått. De viser hva bildegeneratorer kunne gjøre den gangen; bruk en aktuell modell hvis du vil gjenta forsøket.

![Et nærbilde i akvarell av en ung mannlig litteraturlærer som holder en bok](../../../../../translated_images/no/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Et nærbilde i oljemaling av en ung kvinnelig informatikk­lærer med en datamaskin](../../../../../translated_images/no/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Et oljemaleri av en eldre mannlig matematikklærer som står foran en tavle](../../../../../translated_images/no/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juni 2023, DALL·E 2 (utgått). Beskrivelse: *et nærbilde i akvarell av en ung mannlig litteraturlærer med en bok* | Juni 2023, DALL·E 2 (utgått). Beskrivelse: *et nærbilde i oljemaling av en ung kvinnelig informatikk­lærer med en datamaskin* | Juni 2023, DALL·E 2 (utgått). Beskrivelse: *et nærbilde i oljemaling av en eldre mannlig matematikklærer foran en tavle*

Genererte bilder kan gjenspeile skjevheter i treningsdataene eller gi et feilaktig bilde av mennesker og detaljer. Vurder resultatene ut fra den tiltenkte bruken, fortell folk når et bilde er AI-generert, og ikke behandle generert innhold som bevis.

## Prøve en vertsbasert tekst-til-bilde-modell

Hvis du vil generere og redigere bilder med en aktuell vertsbasert modell, kan du se den valgfrie [laben for MAI-bildemodeller](../../4-ComputerVision/X1-MAIVision/README.md). Den krever en Azure-konto, koster penger per bilde og ble testet direkte på én modell 2026-12-11.

## Referanser

* VQGAN-artikkel: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-artikkel: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->