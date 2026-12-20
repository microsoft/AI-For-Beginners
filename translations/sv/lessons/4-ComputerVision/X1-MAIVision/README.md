# Valfritt: Generera och redigera bilder med en MAI-bildmodell

> **Status: testat i drift på en modell, med begränsningar.** Den 2026-12-11 kördes `generate` och `edit` operationerna, inloggningen med Microsoft Entra ID, storlekskontrollerna, bildbudgeten och felmeddelandena för ett felaktigt distributionsnamn och för för många förfrågningar (429) mot en privat testdistribution av en MAI-bildmodell. Inloggning med API-nyckel, innehållsfilterfel, omdirigeringar, JPEG- och redigeringar av flera bilder samt storlekar över 1,048,576 pixlar testades **inte** i drift (bara några testades mot en lokal fejkserver). Testmodellen tas ur bruk 2027-05-01, så den uppfyller inte kursens sexmånadersregel. Den här laborationen anger ingen standardmodell och rekommenderar ingen modell. Se [Innan du börjar](#before-you-start).

Det här är en **valfri** molnbaserad laboration. De övriga lektionerna om datorseende körs på din egen dator. Den här anropar en modell i molnet, så du behöver ett Azure-konto och en distribuerad modell, och det kostar pengar per bild.

## Det här får du lära dig

- Hur du ber en bildmodell att **generera** en bild utifrån text.
- Hur du ber den att **redigera** en bild som du tillhandahåller.
- Hur du håller en laboration liten och billig med en inbyggd bildbudget.
- Hur du använder genererade bilder på ett ansvarsfullt sätt.

## Vad MAI-bildmodeller kan och inte kan göra

MAI-bildmodeller tar emot **text och bilder och skapar en bild**. De skapar och redigerar bilder.

De **tittar inte** på en bild och berättar vad den föreställer. Enligt de Microsoft Learn-sidor vi kontrollerade den 2026-12-11 har ingen MAI-modell bildklassificering, objektdetektering eller segmentering. Därför förblir lektionerna om klassificering, detektering och segmentering i det här avsnittet som de är. Syftet med de lektionerna är att lära sig hur modellerna fungerar.

## Innan du börjar

### Kontrollera modellens livscykel först

Modellernas tillgänglighet ändras snabbt. Den **2026-12-11** hittade vi följande:

| Modellfamilj | Vad Microsoft Learn angav |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Förhandsversion, **togs ur bruk 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Anges som allmänt tillgänglig på [schemat för avveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) med avveckling den **2027-05-01**. Sidan med [modeller](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) kallar dem förhandsversioner. Learn säger emot sig självt här. |
| MAI-Image-2.7, 2.7-Flash | Förhandsversion. Ingen rad finns ännu i schemat för avveckling. |

Alltså var **ingen MAI-bildmodell både allmänt tillgänglig och tillräckligt långt från avveckling** när lektionen skrevs. Öppna schemat för avveckling, välj en modell som fortfarande är tillgänglig och använd dess distributionsnamn där den här lektionen säger `<your-deployment-name>`. Schemat är den auktoritativa källan, inte den här tabellen.

### Kostnad

Varje bild kostar pengar. Vi kunde inte läsa det aktuella priset (Azure-prissidan hämtar sina siffror med skript). Kontrollera [Azure-prissidan](https://azure.microsoft.com/pricing/) innan du börjar. Ett exempel från Microsoft angav $0.05 per bild för MAI-Image-2.5, som har tagits ur bruk, så utgå inte från det.

Anteckningsboken använder **5 bilder** och stannar vid **10**. Ändra bara budgeten om du förstår kostnaden.

### Hastighetsbegränsningar

Nya konton kan ha låga gränser. Enligt Learn tillåter nivå 1 sex förfrågningar per minut för 2.6-modeller och två per minut för 2.5-modeller, medan nivå 0 (gratis) tillåter noll. Om du får ett felmeddelande om ”för många förfrågningar” (HTTP 429, kod `RateLimitReached`), vänta den tid som tjänsten anger i `retry-after-ms` huvudet (meddelandet visar tiden i sekunder) och försök igen. En distribution med mycket liten kapacitet returnerar ofta det här felet, även vid enstaka förfrågningar direkt efter varandra. Koden gör avsiktligt inga nya försök åt dig, så du betalar aldrig för ett dolt nytt försök. Ett 429-fel skapade ingen bild och räknas därför inte mot din bildbudget.

Två andra saker som upptäcktes i testet i drift: ett felaktigt distributionsnamn ger HTTP 404 med koden `DeploymentNotFound`, och en redigering returnerar en PNG vars storlek inte alltid är densamma som indatafilens (en indatafil på 768 x 768 kom tillbaka som 1024 x 1024), så läs av resultatets storlek i stället för att anta den.

### Det här behöver du

- En Azure-prenumeration och en Microsoft Foundry-resurs.
- En distribuerad MAI-bildmodell. Distribution kräver en roll som Cognitive Services Contributor.
- Behörighet att anropa modellen. Vi kunde inte hitta vilken dataplansroll Entra ID kräver, så fråga resursägaren.
- Python 3 (offline-testerna kördes med 3.13).

## Konfiguration

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Ange dessa miljövariabler. Anteckningsboken läser dem och skriver aldrig ut dem.

| Variabel | Betydelse |
|---|---|
| `MAI_ENDPOINT` | Resursens adress, till exempel `https://<resource>.services.ai.azure.com` (ingen sökväg i slutet) |
| `MAI_IMAGE_DEPLOYMENT` | Namnet du gav distributionen. Det finns inget standardnamn. |
| `MAI_API_KEY` | Valfritt. Om den inte anges loggar koden i stället in med Microsoft Entra ID. |

**Föredra Entra ID.** Det använder din egen inloggning (till exempel efter `az login`) och då finns ingen hemlighet att läcka. Använd bara en nyckel om du måste, förvara den i en miljövariabel och klistra aldrig in den i en anteckningsbok eller checka in den.

## Kör laborationen

Öppna [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) och kör cellerna en i taget. Den kommer att:

1. Ansluta och kontrollera dina inställningar innan något skickas.
2. Generera en bild av en mugg.
3. Redigera den bilden.
4. Rita en grov skiss med Pillow och omvandla den till en bild.
5. Jämföra en vag prompt med en specifik.
6. Visa hur mycket av budgeten som återstår.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) är en liten klient som du kan läsa. Den kontrollerar bildstorlekar **innan** den skickas: varje sida måste vara minst 768 pixlar och den sammanlagda storleken får som standard vara högst 1,048,576 pixlar (den striktaste dokumenterade gränsen, så den fungerar överallt). Vissa modeller tillåter större bilder; modellkortet för MAI Image 2.7 anger 4,194,304. Du kan ange större `Limits` om din modell tillåter det.

Så här kör du offline-testerna (inget Azure behövs):

```bash
python -m unittest discover -s tests -v
```

## Använd bilder på ett ansvarsfullt sätt

Bildmodeller kan fortfarande skapa skadliga eller orättvisa bilder, även med Microsofts säkerhetsfilter. Learn nämner våld, sexuellt innehåll, offentliga personer och varumärken som riskområden.

- **Skapa inte** eller redigera bilder av verkliga personer utan deras samtycke, eller i syfte att imitera någon.
- **Redigera inte** bilder på barn. Fotorealistiska redigeringar av minderåriga blockeras som standard.
- **Använd inte** känsliga personuppgifter som promptar eller indatafiler.
- Genererade personer kan återspegla snedvridningar i träningsdata. Granska hela uppsättningen, inte bara en bild.
- **Ange att den är AI-genererad** när du delar en bild. Vi hittade ingen beskrivning av inbyggd proveniens eller vattenstämpelmetadata i artikeln vi läste, så utgå inte från att själva filen anger det.

Om en begäran blockeras av ett filter utlöser koden `MAIContentFilterError`. Det verkliga fel formatet är inte dokumenterat, så koden upptäcker det genom att granska meddelandet. Se det som en kvalificerad gissning.

## Vidare läsning

- [Distribuera och använda MAI-bildmodeller i Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Schema för avveckling av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI-exempel](https://github.com/microsoft-foundry/microsoft-ai-samples) (leta efter `mai-image` mapparna)
- Relaterade lektioner: [GANs](../10-GANs/README.md) och [Multimodala nätverk](../../X-Extras/X1-MultiModal/README.md)

## Uppgift

Gör [uppgiften](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->