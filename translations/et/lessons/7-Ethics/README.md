# Eetiline ja vastutustundlik tehisintellekt

Oled selle kursuse peaaegu lõpetanud ja ma loodan, et nüüdseks on sulle selge, et tehisintellekt põhineb mitmel formaalsel matemaatilisel meetodil, mis võimaldavad meil leida andmetest seoseid ja treenida mudeleid inimkäitumise mõne aspekti jäljendamiseks. Praegusel ajal peame tehisintellekti väga võimsaks tööriistaks, mille abil andmetest mustreid leida ja neid mustreid uute probleemide lahendamiseks rakendada.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Ulmekirjanduses näeme aga sageli lugusid, kus tehisintellekt kujutab endast ohtu inimkonnale. Tavaliselt keskenduvad need lood mingisugusele tehisintellekti mässule, kus tehisintellekt otsustab inimestele vastu astuda. See eeldab, et tehisintellektil on mingisugused emotsioonid või et ta suudab teha otsuseid, mida tema arendajad ette ei näinud.

Tegelikud riskid on argisemad. Paljud selle kursuse mudelid kasutavad mustrite õppimiseks arvutusi arvandmetega, samas kui teised tehisintellektisüsteemid kasutavad sümbolreegleid. Mõlemad võivad kahju tekitada väärkasutuse, vigade või disainivalikute tõttu ka siis, kui keegi ei kavatse kahju teha.

## Vastutustundliku tehisintellekti põhimõtted

Tehisintellekti juhusliku või tahtliku väärkasutuse vältimiseks sõnastab Microsoft olulised [vastutustundliku tehisintellekti põhimõtted](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Neid põhimõtteid on kuus:

* **Õiglus**: Tehisintellektisüsteemid peaksid kohtlema kõiki inimesi õiglaselt. Varasemate värbamisotsuste põhjal treenitud värbamismudel võib korrata varasemat diskrimineerimist. Kontrolli treeningandmeid ja tulemusi eri inimrühmade puhul ning kaasa inimesed, keda see mõjutab. Ainuüksi andmete tasakaalustamine ei muuda süsteemi õiglaseks.
* **Töökindlus ja ohutus**: Tehisintellektisüsteemid peaksid toimima töökindlalt ja ohutult. Mudelid teevad vigu ning nende käitumine võib olla teistsugune andmetel, mis erinevad neist, mille põhjal neid testiti. Testi mudelit keskkonnas, kus seda kasutama hakatakse. Mõtle, kuidas see võib tõrkuda, ja lisa võimalikule kahjule vastavad kaitsemeetmed. Mudeli skoor ei näita alati tegelikku tõenäosust: mudel, mis ütleb „90% kindel“, võib osutuda õigeks harvem kui 90% juhtudest.
* **Privaatsus ja turvalisus**: Tehisintellektisüsteemid peaksid olema turvalised ja austama privaatsust. Mudel võib osa treeningandmetest meelde jätta ja need hiljem avaldada. Kogu ainult neid tundlikke andmeid, mida vajad, piira juurdepääsu neile ja hinda riske süsteemi kogu eluea vältel. Andmete kasutamine mudeli treenimiseks ei muuda neid andmeid privaatseks.
* **Kaasatus**: Tehisintellektisüsteemid peaksid andma kõigile jõudu juurde ja kaasama kõiki, olenemata nende taustast. Kaasa süsteemi kavandamisse ja testimisse erinevate vajaduste ja taustaga inimesi, sealhulgas puuetega inimesi. Kontrolli, et süsteem oleks ligipääsetav ja toimiks hästi ka rühmade puhul, keda andmetes esineb harva.
* **Läbipaistvus**: Tehisintellektisüsteemid peaksid olema arusaadavad. Anna inimestele teada, millal tehisintellekti kasutatakse, milleks seda kasutatakse ja millised on selle piirangud. Tõlgendatav mudel on selline, mille otsuseid inimesed suudavad selgitada. See aitab, kuid ei tõenda iseenesest, et süsteem on ohutu või õiglane.
* **Vastutus**: Inimesed peaksid vastutama tehisintellektisüsteemide eest. Määra, millised inimesed ja organisatsioonid vastutavad otsuste, seire ja probleemide lahendamise eest. Inimese järelevalve toimib ainult siis, kui neil inimestel on õigus tulemust vaidlustada või parandada. Inimese lisamisest töövoogu üksi ei piisa.

## Vastutustundliku tehisintellekti tööriistad

Microsoft on välja töötanud [Vastutustundliku tehisintellekti tööriistakasti](https://github.com/microsoft/responsible-ai-toolbox) , mis sisaldab järgmisi tööriistu:

* Tõlgendatavuse juhtpaneel (InterpretML)
* Õigluse juhtpaneel (FairLearn)
* Vigade analüüsi juhtpaneel
* Vastutustundliku tehisintellekti juhtpaneel, mis sisaldab

   - EconML – põhjusliku analüüsi tööriist, mis keskendub „mis siis, kui“ küsimustele
   - DiCE – kontrafaktuaalse analüüsi tööriist, mille abil saad teada, milliseid tunnuseid tuleb mudeli otsuse mõjutamiseks muuta

Lisateavet tehisintellekti eetika kohta leiad, kui külastad [seda õppetundi](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) masinõppe õppekavas, mis sisaldab ülesandeid.

## Kokkuvõte ja iseseisev õppimine

Läbi see [õppemoodul](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) et saada rohkem teada vastutustundliku tehisintellekti kohta.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->