# Valgfritt: Generering og redigering av bilder med en MAI-bildemodell

> **Status: testet direkte på én modell, med begrensninger.** Den 2026-12-11 ble `generate` og `edit` operasjoner, pålogging med Microsoft Entra ID, størrelseskontroller, bildebudsjettet og feilmeldingene for feil distribusjonsnavn og for mange forespørsler (429) kjørt mot en privat testdistribusjon av én MAI-bildemodell. Pålogging med API-nøkkel, innholdsfilterfeil, viderekoblinger, JPEG- og flerbilde-redigering samt størrelser over 1 048 576 piksler ble **ikke** testet direkte (bare noen av dem ble testet mot en lokal falsk server). Testmodellen tas ut av bruk 2027-05-01, så den oppfyller ikke kursets seksmånedersregel. Denne labben angir ingen standardmodell og anbefaler ingen modell. Se [Før du begynner](#before-you-start).

Dette er en **valgfri** skybasert lab. Resten av leksjonene om bildeanalyse kjøres på din egen datamaskin. Denne bruker en modell som ligger i skyen, så den krever en Azure-konto og en distribuert modell, og det koster penger for hvert bilde.

## Dette lærer du

- Hvordan du ber en bildemodell om å **generere** et bilde fra tekst.
- Hvordan du ber den om å **redigere** et bilde du gir den.
- Hvordan du holder en lab liten og rimelig med et innebygd bildebudsjett.
- Hvordan du bruker genererte bilder på en ansvarlig måte.

## Hva MAI-bildemodeller kan og ikke kan gjøre

MAI-bildemodeller tar inn **tekst og bilder, og produserer et bilde**. De lager og redigerer bilder.

De **ser ikke** på et bilde og forteller deg hva det inneholder. Så langt Microsoft Learn-sidene vi sjekket 2026-12-11 viser, utfører ingen MAI-modell bildeklassifisering, objektdeteksjon eller segmentering. Derfor forblir leksjonene om klassifisering, deteksjon og segmentering i denne delen som de er. Poenget med disse leksjonene er å lære hvordan disse modellene fungerer.

## Før du begynner

### Sjekk modellens livssyklus først

Tilgjengeligheten til modeller endres raskt. Den **2026-12-11** fant vi dette:

| Modellfamilie | Dette sa Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Forhåndsversjon, **tatt ut av bruk 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Oppført som GA på [planen for utfasing](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) med utfasing **2027-05-01**. Siden for [modeller](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) kaller dem forhåndsversjoner. Learn motsier seg selv her. |
| MAI-Image-2.7, 2.7-Flash | Forhåndsversjon. Ingen oppføring i planen for utfasing ennå. |

Dermed var **ingen MAI-bildemodell både generelt tilgjengelig og trygt langt unna utfasing** da denne leksjonen ble skrevet. Åpne planen for utfasing, velg en modell som fortsatt er tilgjengelig, og bruk distribusjonsnavnet der denne leksjonen sier `<your-deployment-name>`. Planen er fasiten, ikke denne tabellen.

### Kostnader

Hvert bilde koster penger. Vi kunne ikke lese gjeldende pris fordi (Azure-prissiden laster inn tallene med skript). Sjekk [Azure-prissiden](https://azure.microsoft.com/pricing/) før du begynner. Et eksempel fra Microsoft oppga $0,05 per bilde for MAI-Image-2.5, som er tatt ut av bruk, så ikke stol på den prisen.

Notatboken bruker **5 bilder** og stopper ved **10**. Endre bare budsjettet hvis du forstår kostnadene.

### Begrensninger på forespørsler

Nye kontoer kan ha lave grenser. Learn oppgir nivå 1 til 6 forespørsler per minutt for 2.6-modeller og 2 per minutt for 2.5-modeller, og nivå 0 (gratis) til 0. Hvis du får en «for mange forespørsler»-feil (HTTP 429, kode `RateLimitReached`), vent så lenge som tjenesten angir i `retry-after-ms` headeren (meldingen viser tiden i sekunder) og prøv igjen. En distribusjon med svært liten kapasitet returnerer ofte denne feilen, selv for enkeltforespørsler sendt rett etter hverandre. Koden prøver ikke på nytt for deg, med vilje, så du aldri betaler for et skjult nytt forsøk. En 429-feil produserte ikke noe bilde, så den teller ikke med i bildebudsjettet.

To andre ting ble sett i den direkte testen: feil distribusjonsnavn gir HTTP 404 med kode `DeploymentNotFound`, og en redigering returnerer en PNG-fil der størrelsen ikke alltid er den samme som for inndatabildet (et inndatabilde på 768 x 768 kom tilbake som 1024 x 1024), så les størrelsen på resultatet i stedet for å gå ut fra at den er den samme.

### Dette trenger du

- Et Azure-abonnement og en Microsoft Foundry-ressurs.
- En distribuert MAI-bildemodell. Distribuering krever en rolle som Cognitive Services Contributor.
- Tillatelse til å kalle modellen. Vi fant ikke ut hvilken dataplattformrolle Entra ID trenger, så spør ressurseieren.
- Python 3 (frakoblede tester ble kjørt på 3.13).

## Oppsett

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Angi disse miljøvariablene. Notatboken leser dem og skriver dem aldri ut.

| Variabel | Betydning |
|---|---|
| `MAI_ENDPOINT` | Ressursadressen din, for eksempel `https://<resource>.services.ai.azure.com` (uten bane på slutten) |
| `MAI_IMAGE_DEPLOYMENT` | Navnet du ga distribusjonen. Det finnes ingen standardverdi. |
| `MAI_API_KEY` | Valgfritt. Hvis dette ikke er angitt, logger koden på med Microsoft Entra ID i stedet. |

**Foretrekk Entra ID.** Det bruker din egen pålogging (for eksempel etter `az login`) og det finnes ingen hemmelighet som kan lekke. Bruk en nøkkel bare hvis du må, oppbevar den i en miljøvariabel, og lim den aldri inn i en notatbok eller legg den inn i et commit.

## Kjør labben

Åpne [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) og kjør cellene én etter én. Den vil:

1. Koble til og kontrollere innstillingene dine før noe sendes.
2. Generere et bilde av et krus.
3. Redigere bildet.
4. Tegne en grov skisse med Pillow og gjøre den om til et bilde.
5. Sammenligne en vag ledetekst med en konkret.
6. Vise hvor mye av budsjettet som gjenstår.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) er en liten klient du kan lese gjennom. Den kontrollerer bildestørrelser **før** sending: hver side må være minst 768 piksler, og som standard kan det være høyst 1 048 576 piksler totalt (den strengeste dokumenterte grensen, så den fungerer overalt). Noen modeller tillater mer; modellkortet for MAI Image 2.7 oppgir 4 194 304. Du kan sende større `Limits` hvis modellen din tillater det.

Slik kjører du de frakoblede testene (Azure er ikke nødvendig):

```bash
python -m unittest discover -s tests -v
```

## Bruk bilder på en ansvarlig måte

Bildemodeller kan fortsatt lage skadelige eller urettferdige bilder, selv med Microsofts sikkerhetsfiltre. Learn angir vold, seksuelt innhold, offentlige personer og varemerker som risikoområder.

- **Ikke** generer eller rediger bilder av virkelige personer uten samtykke fra dem, eller for å etterligne noen.
- **Ikke** rediger bilder av barn. Fotorealistiske redigeringer av mindreårige er blokkert som standard.
- **Ikke** bruk sensitive personopplysninger som ledetekster eller inndatabilder.
- Genererte personer kan gjenspeile skjevheter i treningsdataene. Se på hele settet, ikke bare ett bilde.
- **Opplys om at det er AI-generert** når du deler et bilde. Vi fant ingen beskrivelse av innebygde metadata for proveniens eller vannmerking i artikkelen vi leste, så ikke gå ut fra at filen opplyser om dette selv.

Hvis en forespørsel blokkeres av et filter, utløser koden `MAIContentFilterError`. Det faktiske feilformatet er ikke dokumentert, så koden oppdager det ved å se på meldingen. Betrakt dette som et kvalifisert gjetning.

## Videre lesning

- [Distribuer og bruk MAI-bildemodeller i Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Plan for utfasing av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI-eksempler](https://github.com/microsoft-foundry/microsoft-ai-samples) (se etter mappene `mai-image` -)
- Relaterte leksjoner: [GAN-er](../10-GANs/README.md) og [multimodale nettverk](../../X-Extras/X1-MultiModal/README.md)

## Oppgave

Gjør [oppgaven](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->