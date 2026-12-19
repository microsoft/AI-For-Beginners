# Multimodale netwerken

Na het succes van transformermodellen voor NLP-taken zijn vergelijkbare architecturen toegepast op computervisie. Multimodale modellen combineren verschillende soorten gegevens, zoals afbeeldingen en tekst. In deze les maak je kennis met CLIP, dat afbeeldingen aan tekst koppelt, en vervolgens met generators die afbeeldingen op basis van tekst maken: DALL·E (een uitgefaseerd model, hier alleen als historisch voorbeeld) en de gehoste tekst-naar-afbeeldingmodellen die ervoor in de plaats kwamen.

## Contrastieve taal- en afbeeldingsvoortraining (CLIP)

Het belangrijkste idee achter CLIP is dat het tekstprompts met een afbeelding kan vergelijken en kan bepalen hoe goed de afbeelding bij de prompt past.

![CLIP gebruikt aparte afbeeldings- en tekstencoders om representaties van bij elkaar horende paren te vergelijken](../../../../../translated_images/nl/clip-arch.b3dbf20b4e8ed8be.webp)

> *Afbeelding uit [de blogpost van OpenAI over CLIP](https://openai.com/index/clip/)*

Het model wordt getraind met afbeeldingen die van internet zijn gehaald en hun bijschriften. Voor elke batch nemen we N paren van (afbeelding en tekst), en zetten we die om in vectorrepresentaties I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Vervolgens worden die representaties aan elkaar gekoppeld. De verliesfunctie is zo gedefinieerd dat de cosinusovereenkomst tussen vectoren van één paar wordt gemaximaliseerd (bijv. I<sub>i</sub> en T<sub>i</sub>), en de cosinusovereenkomst tussen alle andere paren wordt geminimaliseerd. Daarom wordt deze aanpak **contrastief**.

Het CLIP-model en de bibliotheek zijn beschikbaar in [de GitHub-repository van OpenAI](https://github.com/openai/CLIP). De aanpak wordt beschreven in [de blogpost van OpenAI over CLIP](https://openai.com/index/clip/), en uitgebreider in het artikel [Leerbare visuele modellen trainen met supervisie op basis van natuurlijke taal](https://arxiv.org/pdf/2103.00020.pdf).

Nadat dit model vooraf is getraind, kunnen we afbeeldingen en tekstprompts invoeren om overeenkomstsscores te verkrijgen. Door softmax op de scores toe te passen, krijgen we relatieve waarden voor de opgegeven kandidaten, geen gekalibreerde waarschijnlijkheden dat een beschrijving klopt. De scores en voorspellingen hangen af van de gekozen prompts en alternatieven. CLIP kan voor verschillende taken worden gebruikt:

**Afbeeldingsclassificatie**

Stel dat we afbeeldingen willen classificeren als bijvoorbeeld katten, honden of mensen. In dat geval kunnen we het model een afbeelding en een reeks tekstprompts geven: "*een afbeelding van een kat*", "*een afbeelding van een hond*", "*een afbeelding van een mens*". Kies de prompt met de hoogste overeenkomstsscore, maar houd er rekening mee dat de juiste beschrijving mogelijk niet bij de opties staat.

![Hetzelfde CLIP-diagram: elke afbeelding wordt vergeleken met elke tekstprompt in een raster; voor de classificatie wordt de hoogste score in de rij van één afbeelding gekozen](../../../../../translated_images/nl/clip-class.3af42ef0b2b19369.webp)

> *Afbeelding uit [de blogpost van OpenAI over CLIP](https://openai.com/index/clip/)*

**Afbeeldingen zoeken op basis van tekst**

We kunnen het ook andersom doen. Als we een verzameling afbeeldingen hebben, kunnen we die verzameling samen met een tekstprompt aan het model geven. Zo krijgen we de afbeelding die het meest overeenkomt met de prompt.

## ✍️ Voorbeeld: [CLIP gebruiken voor afbeeldingsclassificatie en afbeeldingen zoeken](Clip.ipynb)

Open het [Clip.ipynb](Clip.ipynb) notebook om CLIP in actie te zien.

## Afbeeldingen genereren met VQGAN+CLIP

CLIP kan ook worden gebruikt voor **afbeeldingen genereren** op basis van een tekstprompt. Daarvoor hebben we een **generatormodel** nodig dat afbeeldingen kan genereren op basis van een vectorinvoer. Een van zulke modellen heet [VQGAN](https://compvis.github.io/taming-transformers/) (Vector-kwantiserende GAN).

De VQGAN-aanpak combineert een convolutionele afbeeldingsencoder en -decoder met een aangeleerd **codeboek**, een verzameling herbruikbare afbeeldingsonderdelen. Tijdens het trainen helpt een op patches gebaseerde **discriminator** de decoder om realistische details te produceren. De discriminator is een netwerk dat beoordeelt of elke afbeeldingspatch er realistisch uitziet. Vervolgens leert een autoregressieve transformer reeksen codeboekvermeldingen te voorspellen; zo genereert het oorspronkelijke werk nieuwe afbeeldingen. Een afzonderlijke CLIP-gestuurde optimalisatie kan de decoder gebruiken zonder voorbeelden van die transformer te genereren.

Lees meer over VQGAN op de website van [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Noch VQGAN, noch een conventionele GAN garandeert voor elke invoer een samenhangende afbeelding. CLIP-begeleiding biedt een manier om de generatie in de richting van een tekstbeschrijving te sturen, maar garandeert niet dat het resultaat ermee overeenkomt.

![Een generator maakt een afbeelding die CLIP vergelijkt met een tekstprompt; die vergelijking stuurt de optimalisatie](../../../../../translated_images/nl/vqgan.5027fe05051dfa31.webp)

Om een afbeelding te genereren die bij een tekstprompt past, beginnen we met een willekeurige coderingsvector die door VQGAN wordt gevoerd om een afbeelding te maken. Vervolgens wordt CLIP gebruikt om een verliesfunctie te berekenen die aangeeft hoe goed de afbeelding bij de tekstprompt past. Het doel is om dit verlies te minimaliseren door de parameters van de invoervector met backpropagation aan te passen.

Een bibliotheek die VQGAN+CLIP implementeerde, was [Pixray](https://github.com/pixray/pixray). De hoofdbranch is sinds 2022 niet meer gewijzigd; beschouw deze daarom als een historisch voorbeeld en niet als een hulpmiddel om mee aan de slag te gaan.

![Afbeelding gemaakt met Pixray](../../../../../translated_images/nl/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Afbeelding gemaakt met Pixray](../../../../../translated_images/nl/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Afbeelding gemaakt met Pixray](../../../../../translated_images/nl/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Afbeelding gegenereerd met de prompt *een aquarelportret van dichtbij van een jonge mannelijke literatuurdocent met een boek* | Afbeelding gegenereerd met de prompt *een olieverfportret van dichtbij van een jonge vrouwelijke docent informatica met een computer* | Afbeelding gegenereerd met de prompt *een olieverfportret van dichtbij van een oudere mannelijke wiskundedocent voor een schoolbord*

> Afbeeldingen uit de verzameling **Artificial Teachers** van [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (uitgefaseerd) en wat ervoor in de plaats kwam

DALL·E was OpenAI's eerste breed bekende familie van tekst-naar-afbeeldingmodellen. Het is **uitgefaseerd**, dus je kunt het tegenwoordig niet meer uitvoeren. Toch is het de moeite waard om er als historisch voorbeeld meer over te weten, omdat de twee versies twee verschillende ideeën gebruikten.

* **DALL·E 1** ([de aankondiging](https://openai.com/index/dall-e/)) was een versie van GPT-3 met 12 miljard parameters. Het verwerkte tekst en afbeelding als één stroom tokens, zodat het een tekstprompt kon aanvullen met tokens van een afbeelding.
* **DALL·E 2** ([de aankondiging](https://openai.com/index/dall-e-2/)) gebruikte een **diffusiemodel** dat werd gestuurd door CLIP-afbeeldingsembeddings in plaats van één stroom tokens. Een diffusiemodel begint met willekeurige ruis en verwijdert die stap voor stap. Zie de [onderzoeksbeschrijving van de auteurs](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Opens [pagina over uitgefaseerde producten](https://developers.openai.com/api/docs/deprecations) (geraadpleegd op 2026-12-11) vermeldt `dall-e-2` en `dall-e-3` met een afsluitdatum van 12 mei 2026 en verwijst naar de handleiding voor het genereren van afbeeldingen als vervanging. De pagina van Microsoft Learn met de [modellen die rechtstreeks via Azure worden verkocht](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (geraadpleegd op 2026-12-11) vermeldt geen DALL·E-modellen meer. We konden niet bevestigen wanneer DALL·E 1 niet langer beschikbaar was.

### Huidige tekst-naar-afbeeldingmodellen

In Microsoft Foundry komen tekst-naar-afbeeldingmodellen tegenwoordig voornamelijk uit twee families: de **gpt-image** modellen van OpenAI en de **MAI-Image** modellen van Microsoft. De Learn-pagina hierboven vermeldt de gpt-image-modellen, en het optionele [practicum met MAI-afbeeldingsmodellen](../../4-ComputerVision/X1-MAIVision/README.md) gebruikt de MAI-Image-API.

Hoe verschillen ze van de benaderingen uit 2021 en 2022? Diffusie, het idee achter DALL·E 2, vormt tegenwoordig een gebruikelijke basis voor afbeeldingsgenerators. Microsoft beschrijft MAI-Image 2.7 als gebaseerd op diffusie in de [modelkaart](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (de PDF die we hebben geraadpleegd, is gedateerd op november 2026). We konden geen vergelijkbare architectuurbeschrijving voor de gpt-image-modellen vinden en doen daarom geen uitspraak over hun architectuur. Twee praktische verschillen zijn eenvoudiger vast te stellen: huidige modellen kunnen ook **bewerken** een afbeelding die je aanlevert, en je roept ze aan als gehoste service met je eigen implementatie, in plaats van het model zelf uit te voeren.

Modelnamen en datums veranderen snel, dus deze tabel is een momentopname en geen aanbeveling. Controleer het [uitfaseringsschema voor Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) voordat je een model gebruikt.

**Afbeeldingsmodellen per december 2026** (Microsoft Learn, geraadpleegd op 2026-12-11)

| Model | Fase | Uitfaseringsdatum |
|---|---|---|
| gpt-image-1 | Preview | 2026-10-28 (al uitgefaseerd) |
| gpt-image-1-mini | Algemeen beschikbaar | 2027-04-07 |
| gpt-image-1.5 | Algemeen beschikbaar | 2027-06-16 |
| gpt-image-2 | Algemeen beschikbaar | 2027-10-21 |
| gpt-image-2.5-flare | Algemeen beschikbaar | 2027-09-09 |
| gpt-image-2.5-sunburst | Algemeen beschikbaar | 2027-09-09 |
| MAI-Image-2.6 en 2.6-Flash | Algemeen beschikbaar volgens het uitfaseringsschema, Preview op de modellenpagina | 2027-05-01 |
| MAI-Image-2.7 en 2.7-Flash | Preview | niet vermeld |

De datums voor de eigen API van OpenAI kunnen afwijken van de Azure-datums. Zo vermeldt de uitfaseringspagina van OpenAI `gpt-image-2` met een afsluitdatum van 10 februari 2027, eerder dan de Azure-datum hierboven. Controleer altijd het platform dat je gaat gebruiken. We konden ook niet bevestigen of elk model beschikbaar is voor nieuwe gebruikers of registratie vereist; op de [pagina over beperkte toegang](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) staat dat registratie alleen nodig is voor modellen die als beperkt toegankelijk zijn gemarkeerd.

### Tekst-naar-video

Modellen kunnen ook korte video's genereren op basis van tekst. Sora van OpenAI is het bekendste voorbeeld. In het [helpartikel van OpenAI](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (geraadpleegd op 2026-12-11) staat dat de Sora-website en -app op 26 april 2026 zijn stopgezet en de Sora-API op 24 september 2026. Op dezelfde uitfaseringspagina staat `sora-2` zonder directe vervanging. Toch omschreef de modellenpagina van Microsoft Learn het op dezelfde dag nog als `sora-2` ‘in preview’, en konden we de afsluitdatum voor Azure niet verifiëren. Omdat de bronnen elkaar tegenspreken, gebruikt of beveelt deze les geen videomodel aan.

## Afbeeldingen uit 2023

Deze drie afbeeldingen zijn in juni 2023 gemaakt met DALL·E 2, dat inmiddels is uitgefaseerd. Ze laten zien waartoe afbeeldingsgenerators toen in staat waren; gebruik een huidig model als je het experiment wilt herhalen.

![Een aquarelportret van dichtbij van een jonge mannelijke literatuurdocent met een boek](../../../../../translated_images/nl/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Een olieverfportret van dichtbij van een jonge vrouwelijke docent informatica met een computer](../../../../../translated_images/nl/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Een olieverfportret van een oudere mannelijke wiskundedocent voor een schoolbord](../../../../../translated_images/nl/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
juni 2023, DALL·E 2 (uitgefaseerd). Prompt: *een aquarelportret van dichtbij van een jonge mannelijke literatuurdocent met een boek* | juni 2023, DALL·E 2 (uitgefaseerd). Prompt: *een olieverfportret van dichtbij van een jonge vrouwelijke docent informatica met een computer* | juni 2023, DALL·E 2 (uitgefaseerd). Prompt: *een olieverfportret van dichtbij van een oudere mannelijke wiskundedocent voor een schoolbord*

Gegenereerde afbeeldingen kunnen vooroordelen uit trainingsgegevens weerspiegelen of mensen en details verkeerd weergeven. Beoordeel resultaten met het beoogde gebruik in gedachten, vertel mensen wanneer een afbeelding door AI is gegenereerd en beschouw gegenereerde inhoud niet als bewijs.

## Een gehost tekst-naar-afbeeldingmodel uitproberen

Als je afbeeldingen wilt genereren en bewerken met een actueel gehost model, bekijk dan het optionele [practicum met MAI-afbeeldingsmodellen](../../4-ComputerVision/X1-MAIVision/README.md). Je hebt een Azure-account nodig, betaalt per afbeelding en het is op 2026-12-11 live getest met één model.

## Referenties

* VQGAN-artikel: [Transformers temmen voor synthese van afbeeldingen met hoge resolutie](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-artikel: [Leerbare visuele modellen trainen met supervisie op basis van natuurlijke taal](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->