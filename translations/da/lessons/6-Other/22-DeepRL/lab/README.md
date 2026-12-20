# Træn Mountain Car til at slippe væk

Laboratorieopgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Opgave

Dit mål er at træne en RL-agent til at styre [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) i Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/da/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Miljøet

Mountain Car består af en bil, der sidder fast i en dal. Målet er at nå flaget på bakken til højre. Handlingerne er at accelerere mod venstre, accelerere mod højre eller undlade at accelerere. Observationerne er position og hastighed. Hvert trin giver en belønning på -1; en episode afsluttes, når målet nås, eller afkortes, når tidsgrænsen nås.

## Startnotebook

Start laboratorieopgaven ved at åbne [MountainCar.ipynb](MountainCar.ipynb)

## Hvad du skal gøre

Tilpas CartPole-koden fra lektionen til Mountain Car. Gymnasium giver alle miljøer den samme grænseflade, men din algoritme skal stadig passe til hvert miljøs observationer, handlinger, belønninger og afslutningsbetingelser. Mountain Car har to observationer (position og hastighed) og tre handlinger, og belønningerne adskiller sig fra CartPoles.

Når du er færdig, skal du teste din trænede politik i mange separate episoder og sammenligne den med den tilfældige baseline fra notebooken. Notér dine seeds og indstillinger, så andre kan gentage din kørsel.

## Vigtig pointe

Gymnasium giver alle miljøer den samme grænseflade, så det er ofte ligetil at prøve en RL-algoritme på et nyt miljø. Du skal stadig kontrollere, at algoritmen passer til miljøets observationer, handlinger og belønninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->