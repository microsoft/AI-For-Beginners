# Valgfrit: Generering og redigering af billeder med en MAI-billedmodel

> **Status: testet live på én model, med begrænsninger.** Den `generate` og `edit` operationerne, Microsoft Entra ID-logon, størrelseskontrollerne, billedbudgettet og fejlmeddelelserne for et forkert deploymentnavn og for for mange anmodninger (429) kørt mod en privat testdeployment af én MAI-billedmodel. Logon med API-nøgle, indholdsfilterfejl, omdirigeringer, JPEG- og redigeringer med flere billeder samt størrelser over 1.048.576 pixels blev **ikke** kørt live (kun nogle blev testet mod en lokal falsk server). Den testmodel udfases den 2027-05-01, så den opfylder ikke kursets seksmånedersregel; dette lab angiver ingen standardmodel og anbefaler ikke nogen. Se [Før du begynder](#before-you-start).

Dette er et **valgfrit** hostet lab. Resten af vision-lektionerne køres på din egen computer. Dette lab kalder en model, der ligger i skyen, så det kræver en Azure-konto og en implementeret model og koster penge pr. billede.

## Hvad du lærer

- Hvordan du beder en billedmodel om at **generere** et billede ud fra tekst.
- Hvordan du beder den om at **redigere** et billede, du giver den.
- Hvordan du holder et lab lille og billigt med et indbygget billedbudget.
- Hvordan du bruger genererede billeder ansvarligt.

## Hvad MAI-billedmodeller kan og ikke kan

MAI-billedmodeller tager **tekst og billeder ind og producerer et billede ud**. De opretter og redigerer billeder.

De **ikke** ser på et billede og fortæller dig, hvad der er på det. Ifølge de Microsoft Learn-sider, vi gennemgik den 2026-12-11, udfører ingen MAI-model billedklassifikation, objektdetektion eller segmentering. Derfor forbliver lektionerne om klassifikation, detektion og segmentering i dette afsnit, som de er. Formålet med disse lektioner er at lære, hvordan modellerne fungerer.

## Før du begynder

### Tjek først modellens livscyklus

Den **2026-12-11** fandt vi følgende:

| Modelserie | Hvad Microsoft Learn oplyste |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Forhåndsversion, **udfaset 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Angivet som GA på [udfasningsplanen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) med udfasning den **2027-05-01**. Siden med [modeller](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) kalder dem forhåndsversion. Learn er altså selvmodsigende her. |
| MAI-Image-2.7, 2.7-Flash | Forhåndsversion. Endnu ingen række på udfasningsplanen. |

Derfor var **ingen MAI-billedmodel både generelt tilgængelig og sikkert langt fra udfasning** da denne lektion blev skrevet. Åbn udfasningsplanen, vælg en model, der stadig er tilgængelig, og brug dens deploymentnavn, hvor denne lektion angiver `<your-deployment-name>`. Planen er den autoritative kilde, ikke denne tabel.

### Omkostninger

Hvert billede koster penge. Vi kunne ikke aflæse den aktuelle pris (Azure-prissiden indlæser sine tal med scripts). Tjek [Azure-prissiden](https://azure.microsoft.com/pricing/) før du begynder. Et Microsoft-eksempel angav $0,05 pr. billede for MAI-Image-2.5, som er udfaset, så stol ikke på det.

Notesbogen bruger **5 billeder** og stopper ved **10**. Ændr kun budgettet, hvis du forstår omkostningerne.

### Hastighedsbegrænsninger

Nye konti kan ramme lave grænser. Learn angiver niveau 1 til 6 anmodninger pr. minut for 2.6-modeller og 2 pr. minut for 2.5-modeller, og niveau 0 (gratis) til 0. Hvis du får en fejl om "for mange anmodninger" (HTTP 429, kode `RateLimitReached`), skal du vente det tidsrum, som tjenesten angiver i `retry-after-ms` headeren (meddelelsen viser det i sekunder) og prøve igen. En deployment med meget lille kapacitet returnerer ofte denne fejl, selv for to enkeltstående anmodninger efter hinanden. Koden prøver ikke igen for dig, med vilje, så du aldrig betaler for et skjult nyt forsøg. En 429-fejl producerede intet billede, så den tæller ikke med i dit billedbudget.

To andre ting, der blev observeret i live-testen: Et forkert deploymentnavn giver HTTP 404 med koden `DeploymentNotFound`, og en redigering returnerer en PNG, hvis størrelse ikke altid er den samme som inputtets (et input på 768 x 768 kom tilbage som 1024 x 1024), så aflæs størrelsen på resultatet i stedet for at antage den.

### Det skal du bruge

- Et Azure-abonnement og en Microsoft Foundry-ressource.
- En implementeret MAI-billedmodel. Implementering kræver en rolle såsom Cognitive Services Contributor.
- Tilladelse til at kalde modellen. Vi kunne ikke finde ud af, hvilken data-plane-rolle Entra ID kræver, så spørg ressourceejeren.
- Python 3 (offlinetestene blev kørt på 3.13).

## Konfiguration

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Angiv disse miljøvariabler. Notesbogen læser dem og udskriver dem aldrig.

| Variabel | Betydning |
|---|---|
| `MAI_ENDPOINT` | Din ressourceadresse, f.eks. `https://<resource>.services.ai.azure.com` (ingen sti til sidst) |
| `MAI_IMAGE_DEPLOYMENT` | Navnet, du gav din deployment. Der er ingen standard. |
| `MAI_API_KEY` | Valgfrit. Hvis den ikke er angivet, logger koden på med Microsoft Entra ID i stedet. |

**Foretræk Entra ID.** Det bruger dit eget logon (for eksempel efter `az login`) og der er ingen hemmelighed, der kan lækkes. Brug kun en nøgle, hvis du er nødt til det, opbevar den i en miljøvariabel, og indsæt den aldrig i en notesbog eller commit den.

## Kør labbet

Åbn [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) og kør den celle for celle. Den vil:

1. Oprette forbindelse og kontrollere dine indstillinger, før noget sendes.
2. Generere et billede af et krus.
3. Redigere billedet.
4. Tegne en grov skitse med Pillow og lave den om til et billede.
5. Sammenligne en vag prompt med en specifik.
6. Vise, hvor meget af dit budget der er tilbage.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) er en lille klient, du kan læse. Den kontrollerer billedstørrelser **før** afsendelse: hver side mindst 768 pixels og højst 1.048.576 pixels i alt som standard (den strengeste dokumenterede grænse, så det fungerer overalt). Nogle modeller tillader mere; modelkortet for MAI Image 2.7 angiver 4.194.304. Du kan angive større `Limits` hvis din model tillader det.

Sådan kører du offlinetestene (Azure er ikke nødvendig):

```bash
python -m unittest discover -s tests -v
```

## Brug billeder ansvarligt

Billedmodeller kan stadig fremstille skadelige eller urimelige billeder, selv med Microsofts sikkerhedsfiltre. Learn nævner vold, seksuelt indhold, offentlige personer og varemærker som risikoområder.

- **Lad være med at** generere eller redigere billeder af virkelige personer uden deres samtykke eller for at efterligne nogen.
- **Lad være med at** redigere fotos af børn. Fotorealistiske redigeringer af mindreårige blokeres som standard.
- **Lad være med at** bruge følsomme personoplysninger som prompts eller inputbilleder.
- Genererede personer kan afspejle skævheder i træningsdataene. Se på hele sættet, ikke kun ét billede.
- **Oplys, at det er AI-genereret** når du deler et billede. Vi fandt ingen beskrivelse af indbygget proveniens- eller vandmærkemetadata i den artikel, vi læste, så antag ikke, at filen selv oplyser det.

Hvis en anmodning blokeres af et filter, udløser koden `MAIContentFilterError`. Det faktiske fejlformat er ikke dokumenteret, så koden registrerer det ved at undersøge meddelelsen. Betragt det som et kvalificeret gæt.

## Yderligere læsning

- [Implementer og brug MAI-billedmodeller i Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Plan for modeludfasning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI-eksempler](https://github.com/microsoft-foundry/microsoft-ai-samples) (se efter `mai-image` mapperne)
- Relaterede lektioner: [GAN'er](../10-GANs/README.md) og [multimodale netværk](../../X-Extras/X1-MultiModal/README.md)

## Opgave

Lav [opgaven](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->