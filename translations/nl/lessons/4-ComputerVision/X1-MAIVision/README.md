# Optioneel: afbeeldingen genereren en bewerken met een MAI-afbeeldingsmodel

> **Status: live getest met één model, met beperkingen.** Op 2026-12-11 zijn de `generate` en `edit` bewerkingen, aanmelding met Microsoft Entra ID, groottecontroles, het afbeeldingsbudget en de foutmeldingen voor een onjuiste implementatienaam en voor te veel aanvragen (429) uitgevoerd op een privétestimplementatie van één MAI-afbeeldingsmodel. Aanmelding met een API-sleutel, fouten van inhoudsfilters, omleidingen, JPEG- en bewerkingen met meerdere afbeeldingen, en formaten van meer dan 1.048.576 pixels zijn **niet** live uitgevoerd (slechts enkele zijn getest met een lokale neps server). [Voordat je begint](#before-you-start).

Dit is een **optioneel** gehost lab. De overige lessen over vision voer je uit op je eigen computer. Dit lab gebruikt een model in de cloud, dus je hebt een Azure-account en een geïmplementeerd model nodig, en je betaalt per afbeelding.

## Wat je leert

- Hoe je een afbeeldingsmodel vraagt om een afbeelding te **genereren** op basis van tekst.
- Hoe je het vraagt een afbeelding die je aanlevert te **bewerken** .
- Hoe je een lab klein en goedkoop houdt met een ingebouwd afbeeldingsbudget.
- Hoe je gegenereerde afbeeldingen verantwoord gebruikt.

## Wat MAI-afbeeldingsmodellen wel en niet kunnen

MAI-afbeeldingsmodellen nemen **tekst en afbeeldingen als invoer en produceren een afbeelding als uitvoer**. Ze maken en bewerken afbeeldingen.

Ze **niet** naar een afbeelding kijken en vertellen wat erop staat. Voor zover blijkt uit de Microsoft Learn-pagina's die we op 2026-12-11 hebben gecontroleerd, kan geen enkel MAI-model afbeeldingen classificeren, objecten detecteren of segmenteren. Daarom blijven de lessen over classificatie, detectie en segmentatie in dit onderdeel ongewijzigd. Het doel van die lessen is te leren hoe die modellen werken.

## Voordat je begint

### Controleer eerst de levenscyclus van het model

De beschikbaarheid van modellen verandert snel. Op **2026-12-11** vonden we het volgende:

| Modelreeks | Wat Microsoft Learn aangaf |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Preview, **buiten gebruik gesteld op 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Vermeld als algemeen beschikbaar op de [buitengebruikstellingsplanning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) met buitengebruikstelling op **2027-05-01**. De [modellenpagina](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) noemt ze Preview. Learn spreekt zichzelf hier tegen. |
| MAI-Image-2.7, 2.7-Flash | Preview. Nog niet opgenomen in de buitengebruikstellingsplanning. |

Er was dus **geen MAI-afbeeldingsmodel dat zowel algemeen beschikbaar was als nog lang genoeg beschikbaar zou blijven** toen deze les werd geschreven. Open de buitengebruikstellingsplanning, kies een model dat nog beschikbaar is en gebruik de implementatienaam ervan waar deze les `<your-deployment-name>`zegt. De planning is de gezaghebbende bron, niet deze tabel.

### Kosten

Elke afbeelding kost geld. We konden de actuele prijs niet achterhalen (de Azure-prijspagina laadt de prijzen met scripts). Controleer de [Azure-prijspagina](https://azure.microsoft.com/pricing/) voordat je begint. In een voorbeeld van Microsoft stond $0.05 per afbeelding voor MAI-Image-2.5, dat buiten gebruik is gesteld, dus vertrouw hier niet op.

Het notebook gebruikt **5 afbeeldingen** en stopt bij **10**. Wijzig het budget alleen als je de kosten begrijpt.

### Snelheidslimieten

Nieuwe accounts kunnen tegen lage limieten aanlopen. Learn vermeldt voor tier 1 6 aanvragen per minuut voor 2.6-modellen en 2 per minuut voor 2.5-modellen, en voor tier 0 (gratis) 0. Krijg je een foutmelding over "te veel aanvragen" (HTTP 429, code `RateLimitReached`), wacht dan de tijd af die de service in de `retry-after-ms` header (het bericht geeft dit weer in seconden) en probeer het opnieuw. Een implementatie met een zeer kleine capaciteit geeft deze fout vaak, zelfs bij twee afzonderlijke aanvragen direct na elkaar. De code probeert het bewust niet opnieuw, zodat je nooit betaalt voor een verborgen nieuwe poging. Een 429 levert geen afbeelding op en telt dus niet mee voor je afbeeldingsbudget.

Twee andere zaken die tijdens de live test naar voren kwamen: een onjuiste implementatienaam geeft HTTP 404 met code `DeploymentNotFound`, en een bewerking levert een PNG op waarvan het formaat niet altijd overeenkomt met dat van de invoer (een invoerafbeelding van 768 x 768 kwam terug als 1024 x 1024), dus lees het formaat van het resultaat af in plaats van ervan uit te gaan.

### Wat je nodig hebt

- Een Azure-abonnement en een Microsoft Foundry-resource.
- Een geïmplementeerd MAI-afbeeldingsmodel. Voor de implementatie is een rol nodig, zoals Cognitive Services Contributor.
- Toestemming om het model aan te roepen. We konden niet achterhalen welke data-plane-rol Entra ID nodig heeft, dus vraag het de eigenaar van de resource.
- Python 3 (de offlinetests zijn uitgevoerd met 3.13).

## Instellen

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Stel deze omgevingsvariabelen in. Het notebook leest ze en geeft ze nooit weer.

| Variabele | Betekenis |
|---|---|
| `MAI_ENDPOINT` | Het adres van je resource, bijvoorbeeld `https://<resource>.services.ai.azure.com` (geen pad aan het einde) |
| `MAI_IMAGE_DEPLOYMENT` | De naam die je aan je implementatie hebt gegeven. Er is geen standaardnaam. |
| `MAI_API_KEY` | Optioneel. Als dit niet is ingesteld, meldt de code je aan met Microsoft Entra ID. |

**Gebruik bij voorkeur Entra ID.** Hiermee gebruik je je eigen aanmelding (bijvoorbeeld na `az login`) en hoef je geen geheim te lekken. Gebruik alleen een sleutel als dat nodig is, bewaar die in een omgevingsvariabele en plak die nooit in een notebook of commit die nooit.

## Het lab uitvoeren

Open [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) en voer de cellen een voor een uit. Het notebook zal:

1. Verbinding maken en je instellingen controleren voordat er iets wordt verzonden.
2. Een afbeelding van een mok genereren.
3. Die afbeelding bewerken.
4. Met Pillow een ruwe schets tekenen en die omzetten in een afbeelding.
5. Een vage prompt met een specifieke prompt vergelijken.
6. Tonen hoeveel van je budget er nog over is.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) is een kleine client die je kunt lezen. Deze controleert de afbeeldingsformaten **voordat** er iets wordt verzonden: elke zijde is minstens 768 pixels en het totaal is standaard maximaal 1.048.576 pixels (de strengste gedocumenteerde limiet, zodat het overal werkt). Sommige modellen staan grotere formaten toe; de modelkaart van MAI Image 2.7 vermeldt 4.194.304. Je kunt grotere `Limits` doorgeven als je model dat toestaat.

De offlinetests uitvoeren (zonder Azure):

```bash
python -m unittest discover -s tests -v
```

## Afbeeldingen verantwoord gebruiken

Afbeeldingsmodellen kunnen nog steeds schadelijke of oneerlijke afbeeldingen opleveren, zelfs met de veiligheidsfilters van Microsoft. Learn noemt geweld, seksuele inhoud, publieke figuren en handelsmerken als risicogebieden.

- **Genereer** geen afbeeldingen van echte mensen en bewerk die ook niet zonder hun toestemming of om iemand na te doen.
- **Bewerk** geen foto's van kinderen. Fotorealistische bewerkingen van minderjarigen worden standaard geblokkeerd.
- **Gebruik** geen gevoelige persoonsgegevens als prompts of invoerafbeeldingen.
- Gegenereerde mensen kunnen vooroordelen uit de trainingsgegevens weerspiegelen. Bekijk de hele reeks, niet slechts één afbeelding.
- **Vermeld dat de afbeelding door AI is gegenereerd** wanneer je een afbeelding deelt. In het artikel dat we hebben gelezen, vonden we geen beschrijving van ingebouwde herkomstinformatie of watermerkm gegevens; ga er dus niet van uit dat het bestand dit zelf vermeldt.

Als een aanvraag door een filter wordt geblokkeerd, geeft de code `MAIContentFilterError`terug. De werkelijke foutindeling is niet gedocumenteerd, dus de code herkent dit aan de hand van het bericht. Beschouw dat als een beste inschatting.

## Verder lezen

- [MAI-afbeeldingsmodellen implementeren en gebruiken in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Buitengebruikstellingsplanning voor modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI-voorbeelden](https://github.com/microsoft-foundry/microsoft-ai-samples) (zoek naar de `mai-image` mappen)
- Gerelateerde lessen: [GAN's](../10-GANs/README.md) en [multimodale netwerken](../../X-Extras/X1-MultiModal/README.md)

## Opdracht

Maak de [opdracht](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->