# Mountain Car trainen om te ontsnappen

Practicumopdracht van [het AI for Beginners-curriculum](https://github.com/microsoft/ai-for-beginners).

## Opdracht

Je doel is een RL-agent te trainen die [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) bestuurt in Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/nl/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## De omgeving

Mountain Car bestaat uit een auto die vastzit in een vallei. Het doel is de vlag op de rechterheuvel te bereiken. De acties zijn naar links versnellen, naar rechts versnellen of niet versnellen. De observaties zijn positie en snelheid. Elke stap levert een beloning van -1 op; een episode eindigt wanneer het doel is bereikt of wordt afgebroken zodra de tijdslimiet is verstreken.

## Startnotebook

Begin het practicum door [MountainCar.ipynb](MountainCar.ipynb)

## Wat je moet doen

Pas de CartPole-code uit de les aan voor Mountain Car. Gymnasium geeft elke omgeving dezelfde interface, maar je algoritme moet nog steeds geschikt zijn voor de observaties, acties, beloningen en eindvoorwaarden van elke omgeving. Mountain Car heeft twee observaties (positie en snelheid) en drie acties, en de beloningen verschillen van die van CartPole.

Test na afloop je getrainde beleid in veel afzonderlijke episodes en vergelijk het met de willekeurige baseline uit het notebook. Noteer je seeds en instellingen, zodat anderen je uitvoering kunnen herhalen.

## Belangrijkste inzicht

Gymnasium geeft elke omgeving dezelfde interface, waardoor het vaak eenvoudig is om een RL-algoritme op een nieuwe omgeving uit te proberen. Je moet nog steeds controleren of het algoritme geschikt is voor de observaties, acties en beloningen van de omgeving.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->