# Tõlked

Kõik AI for Beginnersi tõlked tehakse automaatselt [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) abil ingliskeelse lähteteksti põhjal. Selles hoidlas ei tõlgi inimesed õppetunde käsitsi.

## Palun ärge tehke käsitsi muudatusi

Ärge looge, muutke, nimetage ümber, teisaldage ega kustutage faile järgmistes asukohtades:

- `translations/` ja `translated_images/` hoidla juurkaustas.
- Ükskõik milline muu kaust nimega `translations`, sealhulgas `etc/quiz-app/src/assets/translations/`. Selles kaustas asuvad ka ingliskeelse versiooni loodud viktoriiniandmed.
- Iga fail, mille nimes on keelekood, näiteks `README.ja.md`.

Tõlkija loob need failid ingliskeelse lähteteksti põhjal uuesti, seega kirjutatakse käsitsi tehtud muudatused üle ja keeled lähevad lahku. Neid muutvad pull request’id suletakse ning vastuseks viidatakse sellele lehele.

## Mida selle asemel teha

| Leidsid | Mida teha |
|---|---|
| Vea ingliskeelses õppetunnis, märkmikus, ülesandes või viktoriiniküsimuses | Paranda ingliskeelset lähteteksti siin pull request’is. Tõlked uuenevad automaatselt. Vaata [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Ühes keeles vale või ebaloomulik sõnastus, vigane vorming või tõlkimata tekst | Loo issue projektis [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) ja kasuta **Tõlke tagasiside** vormi. |
| Uue keele lisamise taotlus | Ava issue Azure’is/co-op-translator ja kasuta **Keele toe taotlus** vormi. Seal on loetletud [toetatud keeled](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) . |
| Viktoriinirakenduses olev viktoriin paistab vale või aegunud | Muuda ingliskeelset lähteteksti `etc/quiz-src/questions-en.txt` ja maini seda pull request’is, et hooldaja saaks viktoriiniandmed uuesti luua. |

## Laadi kursus alla ilma tõlgeteta

Tõlked hõlmavad enamikku selle hoidla failidest. Nende tõlgeteta kloonimiseks kasuta jaotises „Mitmekeelne tugi” kirjeldatud sparse checkout’i juhiseid failist [README](../README.md).

Täname, et aitate kõiki õppijaid igas keeles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->