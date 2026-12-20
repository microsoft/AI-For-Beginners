# Översättningar

Alla översättningar av AI for Beginners görs automatiskt av [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) från den engelska källan. Människor översätter inte lektionerna för hand i det här repositoryt.

## Gör inga manuella ändringar

Skapa, redigera, byt namn på, flytta eller ta inte bort filer på följande platser:

- `translations/` och `translated_images/` i repositoryts rot.
- Alla andra mappar som heter `translations`, inklusive `etc/quiz-app/src/assets/translations/`. Den mappen innehåller också de genererade quizdatafilerna för engelska.
- Alla filer vars namn innehåller en språkkod, till exempel `README.ja.md`.

Översättaren genererar om dessa filer från den engelska källan, så en manuell ändring skrivs över och språken glider isär. En pull request som ändrar dem stängs med en hänvisning till den här sidan.

## Gör så här i stället

| Du hittade | Gör så här |
|---|---|
| Ett misstag i en engelsk lektion, anteckningsbok, uppgift eller quizfråga | Korrigera den engelska källan i en pull request här. Översättningarna följer automatiskt. Se [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Felaktig eller onaturlig formulering, trasig formatering eller oöversatt text på ett språk | Öppna ett ärende i [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) och använd **formuläret för översättningsfeedback** . |
| En begäran om ett nytt språk | Öppna ett ärende i Azure/co-op-translator och använd **formuläret för begäran om språkstöd** . De [språk som stöds](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) listas där. |
| Ett quiz i quizappen ser felaktigt eller inaktuellt ut | Redigera den engelska källan `etc/quiz-src/questions-en.txt` och nämn det i pull requesten, så att en underhållsansvarig kan generera om quizdatafilerna. |

## Ladda ned kursen utan översättningarna

Översättningarna utgör merparten av filerna i det här repositoryt. Om du vill klona det utan dem använder du sparse checkout enligt avsnittet "Stöd för flera språk" i [README](../README.md).

Tack för att du hjälper alla elever, på alla språk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->