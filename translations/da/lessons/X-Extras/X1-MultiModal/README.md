# Multimodale netværk

Efter transformersuccesen med at løse NLP-opgaver er lignende arkitekturer blevet anvendt til computersyn. Multimodale modeller kombinerer forskellige slags data, f.eks. billeder og tekst. Denne lektion introducerer CLIP, der matcher billeder med tekst, og derefter generatorerne, der skaber billeder ud fra tekst: DALL·E (en udgået model, der kun er bevaret af historiske årsager) og de hostede tekst-til-billede-modeller, der har erstattet den.

## Kontrastiv fortræning af sprog og billeder (CLIP)

Hovedidéen med CLIP er at kunne sammenligne tekstprompter med et billede og afgøre, hvor godt billedet svarer til prompten.

![CLIP bruger separate billed- og tekstkodere til at sammenligne parrede repræsentationer](../../../../../translated_images/da/clip-arch.b3dbf20b4e8ed8be.webp)

> *Billede fra [OpenAIs blogindlæg om CLIP](https://openai.com/index/clip/)*

Modellen trænes på billeder fra internettet og deres billedtekster. For hvert batch tager vi N par af (billede, tekst), og konverterer dem til vektorrepræsentationer I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Derefter matches repræsentationerne med hinanden. Tabsfunktionen defineres, så cosinusligheden mellem vektorer, der svarer til ét par, maksimeres (f.eks. I<sub>i</sub> og T<sub>i</sub>), mens cosinusligheden mellem alle andre par minimeres. Derfor kaldes denne tilgang **kontrastiv**.

CLIP-modellen og -biblioteket er tilgængelige fra [OpenAIs GitHub-repositorium](https://github.com/openai/CLIP). Tilgangen beskrives i [OpenAIs blogindlæg om CLIP](https://openai.com/index/clip/), og mere detaljeret i artiklen [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Når modellen er fortrænet, kan vi give den billeder og tekstprompter for at få lighedsscorer. Hvis man anvender softmax på scorerne, får man relative værdier for de angivne kandidater, ikke kalibrerede sandsynligheder for, at en beskrivelse er sand. Scorerne og forudsigelserne afhænger af de valgte prompter og alternativer. CLIP kan bruges til flere opgaver:

**Billedklassifikation**

Antag, at vi skal klassificere billeder som f.eks. katte, hunde og mennesker. I dette tilfælde kan vi give modellen et billede og en række tekstprompter: "*et billede af en kat*", "*et billede af en hund*", "*et billede af et menneske*". Vælg prompten med den højeste lighedsscore, men husk, at den korrekte beskrivelse måske ikke er blandt valgmulighederne.

![Det samme CLIP-diagram: hvert billede scores i forhold til hver tekstprompt i et gitter; klassifikationen vælger den højeste score i rækken for det pågældende billede](../../../../../translated_images/da/clip-class.3af42ef0b2b19369.webp)

> *Billede fra [OpenAIs blogindlæg om CLIP](https://openai.com/index/clip/)*

**Tekstbaseret billedsøgning**

Vi kan også gøre det omvendte. Hvis vi har en samling billeder, kan vi give modellen samlingen og en tekstprompt – så får vi det billede, der ligner den givne prompt mest.

## ✍️ Eksempel: [Brug af CLIP til billedklassifikation og billedsøgning](Clip.ipynb)

Åbn notesbogen [Clip.ipynb](Clip.ipynb) for at se CLIP i aktion.

## Billedgenerering med VQGAN+CLIP

CLIP kan også bruges til **billedgenerering** ud fra en tekstprompt. For at gøre dette skal vi bruge en **generatormodel** der kan generere billeder ud fra en vektor som input. En af disse modeller hedder [VQGAN](https://compvis.github.io/taming-transformers/) (vektorkvantiseret GAN).

VQGAN-tilgangen kombinerer en konvolutionel billedkoder og -dekoder med en indlært **kodebog**, en samling genanvendelige billeddele. Under træningen hjælper en patchbaseret **diskriminator** dekoderen med at skabe realistiske detaljer. Diskriminatoren er et netværk, der vurderer, om hver patch i et billede ser ægte ud. En autoregressiv transformer lærer derefter at forudsige sekvenser af kodebogsposter, hvilket er måden, det oprindelige arbejde genererer nye billeder på. En separat CLIP-styret optimering kan bruge dekoderen uden at trække stikprøver fra den transformer.

Læs mere om VQGAN på webstedet [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Hverken en VQGAN eller en konventionel GAN garanterer et sammenhængende billede for hvert input. CLIP-vejledning gør det muligt at styre genereringen hen imod en tekstbeskrivelse, men garanterer ikke, at resultatet svarer til den.

![En generator producerer et billede, som CLIP sammenligner med en tekstprompt; sammenligningen styrer optimeringen](../../../../../translated_images/da/vqgan.5027fe05051dfa31.webp)

For at generere et billede, der svarer til en tekstprompt, starter vi med en tilfældig kodningsvektor, som sendes gennem VQGAN for at producere et billede. Derefter bruges CLIP til at beregne en tabsfunktion, der viser, hvor godt billedet svarer til tekstprompten. Målet er så at minimere dette tab ved hjælp af backpropagation til at justere inputvektorens parametre.

Et bibliotek, der implementerede VQGAN+CLIP, var [Pixray](https://github.com/pixray/pixray). Dets hovedgren er ikke blevet ændret siden 2022, så betragt det som et historisk eksempel snarere end et værktøj, du bør begynde med.

![Billede skabt med Pixray](../../../../../translated_images/da/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Billede skabt med Pixray](../../../../../translated_images/da/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Billede skabt med Pixray](../../../../../translated_images/da/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Billede genereret ud fra prompten *et akvarelportræt i nærbillede af en ung mandlig litteraturlærer med en bog* | Billede genereret ud fra prompten *et oliemaleri i nærbillede af en ung kvindelig datalogilærer med en computer* | Billede genereret ud fra prompten *et oliemaleri i nærbillede af en ældre mandlig matematiklærer foran en tavle*

> Billeder fra samlingen **Artificial Teachers** af [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (udgået) og hvad der har erstattet det

DALL·E var OpenAIs første bredt kendte tekst-til-billede-familie. Den er **udgået**, så du kan ikke køre den i dag. Det er stadig værd at kende den af historiske årsager, fordi de to versioner brugte to forskellige idéer.

* **DALL·E 1** ([annonceringen](https://openai.com/index/dall-e/)) var en version af GPT-3 med 12 milliarder parametre. Den læste teksten og billedet som én strøm af tokens, så den kunne fortsætte en tekstprompt med tokens for et billede.
* **DALL·E 2** ([annonceringen](https://openai.com/index/dall-e-2/)) brugte en **diffusionsmodel** styret af CLIP-billedindlejringer i stedet for én tokenstrøm. En diffusionsmodel starter med tilfældig støj og fjerner den trin for trin. Se [forfatternes forskningsbeskrivelse](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAIs [side om udfasning](https://developers.openai.com/api/docs/deprecations) (set den 2026-12-11) angiver `dall-e-2` og `dall-e-3` med en nedlukningsdato den 12. maj 2026 og henviser til deres vejledning om billedgenerering som erstatning. Microsoft Learns [liste over modeller, der sælges direkte af Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (set den 2026-12-11) angiver ikke længere nogen DALL·E-model. Vi kunne ikke bekræfte, hvornår DALL·E 1 ophørte med at være tilgængelig.

### Nutidens tekst-til-billede-modeller

I Microsoft Foundry kommer tekst-til-billede-modeller nu hovedsageligt fra to familier: OpenAIs **gpt-image** modeller og Microsofts **MAI-Image** modeller. Learn-siden ovenfor viser gpt-image-modellerne, og det valgfrie [laboratorium med MAI-billedmodeller](../../4-ComputerVision/X1-MAIVision/README.md) bruger MAI-Image API'et.

Hvordan adskiller de sig fra tilgange fra 2021 og 2022? Diffusion, idéen bag DALL·E 2, er nu et almindeligt grundlag for billedgeneratorer, og Microsoft beskriver MAI-Image 2.7 som diffusionsbaseret i sit [modelkort](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (den PDF, vi læste, er dateret november 2026). Vi kunne ikke finde en tilsvarende arkitekturbeskrivelse for gpt-image-modellerne, så vi fremsætter ingen påstand om deres arkitektur. To praktiske forskelle er nemmere at kontrollere: De nuværende modeller kan også **redigere** et billede, du angiver, og du bruger dem som en hostet tjeneste med din egen udrulning i stedet for selv at køre en model.

Modelnavne og datoer ændrer sig hurtigt, så denne tabel er et øjebliksbillede, ikke en anbefaling. Tjek [Foundrys tidsplan for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) før du bruger en model.

**Billedmodeller pr. december 2026** (Microsoft Learn, set den 2026-12-11)

| Model | Fase | Udfasningsdato |
|---|---|---|
| gpt-image-1 | Forhåndsvisning | 2026-10-28 (allerede udfaset) |
| gpt-image-1-mini | Generelt tilgængelig | 2027-04-07 |
| gpt-image-1.5 | Generelt tilgængelig | 2027-06-16 |
| gpt-image-2 | Generelt tilgængelig | 2027-10-21 |
| gpt-image-2.5-flare | Generelt tilgængelig | 2027-09-09 |
| gpt-image-2.5-sunburst | Generelt tilgængelig | 2027-09-09 |
| MAI-Image-2.6 og 2.6-Flash | Generelt tilgængelig ifølge udfasningsplanen, forhåndsvisning på modelsiden | 2027-05-01 |
| MAI-Image-2.7 og 2.7-Flash | Forhåndsvisning | ikke angivet |

Datoerne for OpenAIs egen API kan afvige fra Azure-datoerne. For eksempel angiver OpenAIs side om udfasning `gpt-image-2` med en nedlukningsdato den 10. februar 2027, tidligere end Azure-datoen ovenfor. Tjek altid den platform, du vil bruge. Vi kunne heller ikke bekræfte, om alle modeller er åbne for nye brugere eller kræver tilmelding; Microsofts [side om begrænset adgang](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) oplyser, at tilmelding kun er nødvendig for modeller, der er markeret med begrænset adgang.

### Tekst-til-video

Modeller kan også generere korte videoer ud fra tekst. OpenAIs Sora er den bedst kendte. OpenAIs [hjælpeartikel](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (set den 2026-12-11) oplyser, at Sora på web og i app blev indstillet den 26. april 2026, og at Sora API blev indstillet den 24. september 2026. Den samme side om udfasning angiver `sora-2` uden en direkte erstatning. Microsoft Learns modelsiden beskrev dog stadig `sora-2` som »i forhåndsvisning« samme dag, og vi kunne ikke bekræfte datoen for nedlukning på Azure. Da kilderne er uenige, bruger eller anbefaler denne lektion ikke en videomodel.

## Billeder fra 2023

Disse tre billeder blev lavet i juni 2023 med DALL·E 2, som nu er udgået. De viser, hvad billedgeneratorer kunne gøre dengang; brug en aktuel model, hvis du vil gentage eksperimentet.

![Et akvarelportræt i nærbillede af en ung mandlig litteraturlærer, der holder en bog](../../../../../translated_images/da/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Et oliemaleri i nærbillede af en ung kvindelig datalogilærer med en computer](../../../../../translated_images/da/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Et oliemaleri af en ældre mandlig matematiklærer, der står foran en tavle](../../../../../translated_images/da/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juni 2023, DALL·E 2 (udgået). Prompt: *et akvarelportræt i nærbillede af en ung mandlig litteraturlærer med en bog* | Juni 2023, DALL·E 2 (udgået). Prompt: *et oliemaleri i nærbillede af en ung kvindelig datalogilærer med en computer* | Juni 2023, DALL·E 2 (udgået). Prompt: *et oliemaleri i nærbillede af en ældre mandlig matematiklærer foran en tavle*

Genererede billeder kan afspejle skævheder i træningsdata eller gengive personer og detaljer forkert. Vurder resultaterne i forhold til den tilsigtede brug, fortæl folk, når et billede er AI-genereret, og betragt ikke genereret indhold som dokumentation.

## Afprøvning af en hostet tekst-til-billede-model

Hvis du vil generere og redigere billeder med en aktuel hostet model, kan du se det valgfrie [laboratorium med MAI-billedmodeller](../../4-ComputerVision/X1-MAIVision/README.md). Det kræver en Azure-konto, koster penge pr. billede og blev afprøvet live på én model den 2026-12-11.

## Referencer

* VQGAN-artiklen: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-artiklen: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->