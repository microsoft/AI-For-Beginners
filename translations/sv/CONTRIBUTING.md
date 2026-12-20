# Bidra till AI for Beginners

Tack för att du hjälper nya elever. Du kan förbättra en lektion, åtgärda en notebook, reparera en länk eller göra en förklaring tydligare. Den här guiden beskriver hur du föreslår en ändring och vad granskare tittar efter. AI-kodningsagenter bör också följa [AGENTS.md](./AGENTS.md).

## Innan du börjar

**Licensavtal för bidragsgivare (CLA).** De flesta bidrag kräver ett CLA som intygar att du har rätt att ge oss, och faktiskt ger oss, rättigheterna att använda ditt bidrag. Mer information finns på <https://cla.opensource.microsoft.com>. När du öppnar en pull request kontrollerar en bot om du behöver skriva under och talar om vad du ska göra. Du skriver under en gång för alla repositorier som använder Microsoft CLA.

**Uppförandekod.** Det här projektet följer [Microsofts uppförandekod för öppen källkod](./CODE_OF_CONDUCT.md). Skicka frågor eller synpunkter till [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Frågor och hjälp.** Se [SUPPORT.md](./SUPPORT.md). Rapportera en säkerhetsbrist privat, enligt beskrivningen i [SECURITY.md](./SECURITY.md) . Skapa inte ett offentligt ärende om den.

## Översättningar genereras automatiskt

> **Redigera inte översatta filer.** Alla översättningar skapas automatiskt av [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) utifrån den engelska källtexten. Manuella ändringar av översättningar godtas inte, och översättaren skriver över dem.

- Lägg inte till, redigera, byt namn på eller ta bort något i `translations/`, `translated_images/` eller någon annan mapp som heter `translations`.
- Åtgärda misstag som förekommer på alla språk genom att ändra den engelska filen i det här repositoriet. Översättningarna uppdateras automatiskt.
- Om du vill rapportera ett problem på ett språk, till exempel felaktiga formuleringar, trasig formatering eller oöversatt text, eller be om ett nytt språk, öppnar du ett ärende i [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- En pull request som ändrar översatta filer stängs med en hänvisning till det här avsnittet.

Mer information finns i [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Vad du kan bidra med

Bra bidrag:

- Åtgärda stavfel, grammatik och trasiga eller flyttade länkar.
- Åtgärda kod som inte längre körs på grund av ändringar i ett bibliotek, en utfasad modell eller en flyttad datauppsättning.
- Förklara ett begrepp tydligare eller lägg till alternativ text, beskrivande länktext och bildtexter.
- Ta dig an ett ämne från listan ”Looking for Contributions” i [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Öppna ett ärende och invänta svar från en underhållsansvarig innan du börjar på en ny lektion eller ett nytt projekt, lägger till ett nytt beroende eller verktyg, ändrar webbplatsen, bygget eller CI, eller skriver om flera lektioner.

## Riktlinjer

### Håll ändringen liten och förklara varför

Gör en logisk ändring per pull request. Beskriv vad som ändrades och varför (”länken gav 404”, ”notebooken fungerade inte med den aktuella versionen av Keras”). Granskarna läser beskrivningen först. Länka till det ärende som ändringen gäller.

### Se till att koden körs

Kör varje notebook eller skript som du ändrar från början till slut i en ren miljö, och ange i pull requesten vad du körde. Använd Python 3.11 eller 3.12 (se [troubleshoot.md](./troubleshoot.md)). Märk varje kontroll `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` eller `NOT RUN`, ange kommandot och miljön och beskriv inte en snabbkontroll som en fullständig körning. [AGENTS.md](./AGENTS.md) definierar etiketterna, och [etc/notebook-tests](./etc/notebook-tests/README.md) kan köra en notebook och spara dokumentationen.

### Använd aktuella modeller som stöds

Alla modeller som en exempeluppgift, övning eller laboration ber eleverna att använda får inte vara föråldrade, avvecklade, äldre eller i förhandsversion. Helst ska modellen ha minst sex månaders publicerad tillgänglighet kvar.

Byt ut en modell om du upptäcker att den är föråldrad. Kör sedan om och åtgärda alla kodexempel och övningar som använde den, och uppdatera text, utdata, skärmbilder och quizfrågor som nämner den. Kör [model preflight](./etc/model-preflight/README.md) och klistra in resultatet i pull requesten. Historiska omnämnanden, till exempel ”GPT-3 kom 2020”, behåller sina ursprungliga namn. De fullständiga reglerna finns i [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Lås och synkronisera beroenden

Lås paket till exakta versioner i de offentliga registren (PyPI och npm). Se till att `requirements.txt` och `.devcontainer/requirements.txt` är identiska. Binder har en egen `binder/requirements.txt`. Förklara eventuella nya beroenden i pull requesten och checka aldrig in inloggningsuppgifter eller privata URL:er till paketkällor.

### Quiz

Redigera den engelska quizkällan, `etc/quiz-src/questions-en.txt`. Redigera inte den genererade JSON-filen i `etc/quiz-app/src/assets/translations/`. Ange i pull requesten att quizkällan ändrats, så att en underhållsansvarig kan generera om JSON-filen. Kör `npm run lint` i `etc/quiz-app`.

### innan du ändrar quizappen.

Länkar, bilder och tillgänglighet

### Använd relativa länkar inom repositoriet och beskrivande länktext. Kontrollera att alla länkar som du lägger till eller behåller fortfarande fungerar. Lägg till alternativ text till varje bild som beskriver vad den visar.

Inga hemligheter eller personuppgifter

## Checklista för pull requests

Mallen för [pull requests](./.github/PULL_REQUEST_TEMPLATE.md) innehåller samma lista.

- [ ] En logisk ändring, och beskrivningen förklarar varför.
- [ ] Endast engelska filer. Inga ändringar i `translations/`, `translated_images/` eller någon annan mapp som heter `translations`.
- [ ] Jag körde varje notebook eller skript som jag ändrade och anger vad som kördes och vad som inte kördes.
- [ ] Alla modeller i ändrade exempel är aktuella. Om jag bytte ut en modell körde jag om allt som använde den och bifogade resultatet från preflight-kontrollen.
- [ ] Länkarna fungerar och bilderna har alternativ text.
- [ ] Beroenden är låsta och de två requirements-filerna överensstämmer.
- [ ] Inga hemligheter, slutpunkter eller personuppgifter.
- [ ] Jag lade till en rad i [changelog.md](./changelog.md) om eleverna kommer att märka ändringen.

## Redaktionell omfattning och produkter från tredje part

Den här kursen lär ut idéer, inte produkter. En lektion nämner ett verktyg, bibliotek, en modell eller tjänst när det hjälper eleverna att förstå ett begrepp eller slutföra en övning, och länkar till den officiella dokumentationen. Pull requests som marknadsför en produkt, tjänst, kurs, ett nyhetsbrev eller ett personligt projekt som inte behövs för lektionen ligger utanför omfattningen, såvida inte en underhållsansvarig först har godkänt dem i ett ärende. Lägg inte till affiliatelänkar eller spårningslänkar.

## Granskning och automatiserade kontroller

En underhållsansvarig granskar varje pull request. Automatiserade kontroller omfattar CodeQL, en säkerhetsskanning av notebook-filerna samt säkerhets- och webbläsartester för quizappen. Dependabot föreslår uppdateringar av beroenden. Ändringar i `.github/`, och i `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` och `CODE_OF_CONDUCT.md`, måste alltid granskas av en underhållsansvarig.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->