# Multimodala nätverk

Efter framgångarna med transformermodeller för att lösa NLP-uppgifter har liknande arkitekturer tillämpats på datorseende. Multimodala modeller kombinerar olika typer av data, till exempel bilder och text. I den här lektionen introduceras CLIP, som matchar bilder med text, och därefter generatorerna som skapar bilder från text: DALL·E (en utgången modell, som finns kvar som historik) och de molnbaserade text-till-bild-modeller som ersatte den.

## Kontrastiv språk–bild-förträning (CLIP)

Grundidén med CLIP är att kunna jämföra textprompter med en bild och avgöra hur väl bilden motsvarar prompten.

![CLIP använder separata bild- och textkodare för att jämföra parade representationer](../../../../../translated_images/sv/clip-arch.b3dbf20b4e8ed8be.webp)

> *Bild från [OpenAI:s blogginlägg om CLIP](https://openai.com/index/clip/)*

Modellen tränas på bilder från internet och deras bildtexter. För varje batch tar vi N par av (bild, text), och omvandlar dem till vektorrepresentationer I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Dessa representationer matchas sedan med varandra. Förlustfunktionen definieras så att cosinuslikheten mellan vektorer som hör till ett par maximeras (t.ex. I<sub>i</sub> och T<sub>i</sub>), och cosinuslikheten mellan alla andra par minimeras. Därför kallas den här metoden **kontrastiv**.

CLIP-modellen och biblioteket finns tillgängliga i [OpenAI:s GitHub-arkiv](https://github.com/openai/CLIP). Metoden beskrivs i [OpenAI:s blogginlägg om CLIP](https://openai.com/index/clip/), och mer ingående i artikeln [Att lära överförbara visuella modeller från naturlig språkhandledning](https://arxiv.org/pdf/2103.00020.pdf).

När modellen har förtränats kan vi mata in bilder och textprompter för att få likhetspoäng. Om vi tillämpar softmax på poängen får vi relativa värden för de angivna alternativen, inte kalibrerade sannolikheter för att en beskrivning är sann. Poängen och förutsägelserna beror på vilka prompter och alternativ som väljs. CLIP kan användas för flera uppgifter:

**Bildklassificering**

Anta att vi behöver klassificera bilder som föreställer till exempel katter, hundar eller människor. I det här fallet kan vi ge modellen en bild och en serie textprompter: "*en bild av en katt*", "*en bild av en hund*", "*en bild av en människa*". Välj prompten med högst likhetspoäng, men kom ihåg att den korrekta beskrivningen kanske inte finns bland alternativen.

![Samma CLIP-diagram: varje bild poängsätts mot varje textprompt i ett rutnät; klassificeringen väljer den högsta poängen i en bilds rad](../../../../../translated_images/sv/clip-class.3af42ef0b2b19369.webp)

> *Bild från [OpenAI:s blogginlägg om CLIP](https://openai.com/index/clip/)*

**Bildsökning med text**

Vi kan också göra tvärtom. Om vi har en samling bilder kan vi mata in samlingen och en textprompt i modellen – då får vi den bild som mest liknar prompten.

## ✍️ Exempel: [Använda CLIP för bildklassificering och bildsökning](Clip.ipynb)

Öppna [Clip.ipynb](Clip.ipynb) -anteckningsboken för att se CLIP i praktiken.

## Bildgenerering med VQGAN+CLIP

CLIP kan också användas för **bildgenerering** från en textprompt. För att göra det behöver vi en **generatormodell** som kan generera bilder utifrån en vektorinmatning. En sådan modell kallas [VQGAN](https://compvis.github.io/taming-transformers/) (Vector-Quantized GAN).

VQGAN-metoden kombinerar en konvolutionell bildkodare och avkodare med en inlärd **kodbok**, en samling återanvändbara bilddelar. Under träningen hjälper en patchbaserad **diskriminator** avkodaren att skapa realistiska detaljer. Diskriminatorn är ett nätverk som bedömer om varje bildpatch ser verklig ut. En autoregressiv transformer lär sig sedan att förutsäga sekvenser av kodboksindex, vilket är så originalarbetet genererar nya bilder. En separat CLIP-styrd optimering kan använda avkodaren utan att sampla från den transformern.

Läs mer om VQGAN på webbplatsen [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Varken VQGAN eller en konventionell GAN garanterar en sammanhängande bild för varje indata. CLIP-vägledning gör det möjligt att styra genereringen mot en textbeskrivning, men garanterar inte att resultatet motsvarar den.

![En generator skapar en bild som CLIP jämför med en textprompt; jämförelsen vägleder optimeringen](../../../../../translated_images/sv/vqgan.5027fe05051dfa31.webp)

För att generera en bild som motsvarar en textprompt börjar vi med en slumpmässig kodningsvektor som skickas genom VQGAN för att skapa en bild. CLIP används sedan för att ta fram en förlustfunktion som visar hur väl bilden motsvarar textprompten. Målet är då att minimera denna förlust genom att använda bakåtpropagering för att justera parametrarna i indatavektorn.

Ett bibliotek som implementerade VQGAN+CLIP var [Pixray](https://github.com/pixray/pixray). Dess huvudgren har inte ändrats sedan 2022, så betrakta det som ett historiskt exempel snarare än ett verktyg att börja med.

![Bild skapad med Pixray](../../../../../translated_images/sv/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Bild skapad med Pixray](../../../../../translated_images/sv/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Bild skapad med Pixray](../../../../../translated_images/sv/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Bild genererad från prompten *ett närbildsporträtt i akvarell av en ung manlig litteraturlärare med en bok* | Bild genererad från prompten *ett närbildsporträtt i olja av en ung kvinnlig datavetenskapslärare med en dator* | Bild genererad från prompten *ett närbildsporträtt i olja av en äldre manlig matematiklärare framför en svart tavla*

> Bilder från samlingen **Artificial Teachers** av [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (utgången) och vad som ersatte den

DALL·E var OpenAI:s första välkända familj av text-till-bild-modeller. Den är **utgången**, så du kan inte köra den i dag. Det är ändå värt att känna till den historiskt, eftersom de två versionerna använde två olika idéer.

* **DALL·E 1** ([tillkännagivandet](https://openai.com/index/dall-e/)) var en version av GPT-3 med 12 miljarder parametrar. Den läste texten och bilden som en enda ström av token, så den kunde fortsätta en textprompt med bildens token.
* **DALL·E 2** ([tillkännagivandet](https://openai.com/index/dall-e-2/)) använde en **diffusionsmodell** som styrdes av CLIP-bildinbäddningar i stället för en enda tokenström. En diffusionsmodell börjar med slumpmässigt brus och tar bort det steg för steg. Se [författarnas forskningsbeskrivning](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI:s [sida om utfasning](https://developers.openai.com/api/docs/deprecations) (läst 2026-12-11) listar `dall-e-2` och `dall-e-3` med ett avstängningsdatum den 12 maj 2026 och hänvisar till sin guide för bildgenerering som ersättning. Microsoft Learns [lista över modeller som säljs direkt via Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (läst 2026-12-11) listar inte längre någon DALL·E-modell. Vi kunde inte bekräfta när DALL·E 1 slutade vara tillgänglig.

### Dagens text-till-bild-modeller

I Microsoft Foundry kommer text-till-bild-modeller numera främst från två familjer: OpenAI:s **gpt-image** -modeller och Microsofts **MAI-Image** -modeller. Learn-sidan ovan listar gpt-image-modellerna, och den valfria [labbövningen med MAI-bildmodeller](../../4-ComputerVision/X1-MAIVision/README.md) använder MAI-Image API.

Hur skiljer de sig från metoderna från 2021 och 2022? Diffusion, idén bakom DALL·E 2, är numera en vanlig grund för bildgeneratorer, och Microsoft beskriver MAI-Image 2.7 som diffusionsbaserad i sitt [modellkort](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF-filen vi läste är daterad november 2026). Vi kunde inte hitta någon jämförbar arkitekturbeskrivning för gpt-image-modellerna, så vi gör inga sådana påståenden. Två praktiska skillnader är lättare att kontrollera: aktuella modeller kan också **redigera** en bild som du tillhandahåller, och du anropar dem som en värdtjänst med en egen distribution i stället för att köra en modell själv.

Modellnamn och datum ändras snabbt, så den här tabellen är en ögonblicksbild, inte en rekommendation. Kontrollera [Foundrys schema för modellutfasning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) innan du använder någon modell.

**Bildmodeller per december 2026** (Microsoft Learn, läst 2026-12-11)

| Modell | Status | Utfasningsdatum |
|---|---|---|
| gpt-image-1 | Förhandsversion | 2026-10-28 (redan utgången) |
| gpt-image-1-mini | Allmänt tillgänglig | 2027-04-07 |
| gpt-image-1.5 | Allmänt tillgänglig | 2027-06-16 |
| gpt-image-2 | Allmänt tillgänglig | 2027-10-21 |
| gpt-image-2.5-flare | Allmänt tillgänglig | 2027-09-09 |
| gpt-image-2.5-sunburst | Allmänt tillgänglig | 2027-09-09 |
| MAI-Image-2.6 och 2.6-Flash | Allmänt tillgänglig i utfasningsschemat, förhandsversion på modellsidan | 2027-05-01 |
| MAI-Image-2.7 och 2.7-Flash | Förhandsversion | inte listad |

Datumen för OpenAI:s eget API kan skilja sig från Azure-datumen. OpenAI:s sida om utfasning listar till exempel `gpt-image-2` med ett avstängningsdatum den 10 februari 2027, tidigare än Azure-datumet ovan. Kontrollera alltid plattformen du ska använda. Vi kunde inte heller bekräfta om alla modeller är öppna för nya användare eller kräver registrering. Microsofts [sida om begränsad åtkomst](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) säger att registrering endast krävs för modeller som är markerade som begränsad åtkomst.

### Text-till-video

Modeller kan också generera korta videor från text. OpenAI:s Sora är den mest kända. OpenAI:s [hjälpartikel](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (läst 2026-12-11) säger att Soras webb- och appupplevelser lades ned den 26 april 2026 och att Sora API lades ned den 24 september 2026. Samma sida om utfasning listar `sora-2` utan någon direkt ersättare. Ändå beskrev Microsoft Learns modellsida fortfarande `sora-2` som "i förhandsversion" samma dag, och vi kunde inte verifiera dess avstängningsdatum på Azure. Eftersom källorna inte stämmer överens använder eller rekommenderar den här lektionen ingen videomodell.

## Bilder från 2023

De här tre bilderna skapades i juni 2023 med DALL·E 2, som nu har utgått. De visar vad bildgeneratorer kunde göra då; använd en aktuell modell om du vill upprepa experimentet.

![Ett närbildsporträtt i akvarell av en ung manlig litteraturlärare som håller i en bok](../../../../../translated_images/sv/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Ett närbildsporträtt i olja av en ung kvinnlig datavetenskapslärare med en dator](../../../../../translated_images/sv/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Ett oljeporträtt av en äldre manlig matematiklärare som står framför en svart tavla](../../../../../translated_images/sv/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juni 2023, DALL·E 2 (utgången). Prompt: *ett närbildsporträtt i akvarell av en ung manlig litteraturlärare med en bok* | Juni 2023, DALL·E 2 (utgången). Prompt: *ett närbildsporträtt i olja av en ung kvinnlig datavetenskapslärare med en dator* | Juni 2023, DALL·E 2 (utgången). Prompt: *ett närbildsporträtt i olja av en äldre manlig matematiklärare framför en svart tavla*

Genererade bilder kan återspegla skevheter i träningsdata eller ge en felaktig bild av människor och detaljer. Bedöm resultaten utifrån den avsedda användningen, berätta för andra när en bild har genererats av AI och behandla inte genererat innehåll som bevis.

## Prova en molnbaserad text-till-bild-modell

Om du vill generera och redigera bilder med en aktuell molnbaserad modell kan du läsa den valfria [labbövningen med MAI-bildmodeller](../../4-ComputerVision/X1-MAIVision/README.md). Den kräver ett Azure-konto, kostar pengar per bild och testades live på en modell 2026-12-11.

## Referenser

* VQGAN-artikel: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-artikel: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->