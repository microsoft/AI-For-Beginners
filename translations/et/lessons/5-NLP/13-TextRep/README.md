# Teksti esitamine tensoritena

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Teksti klassifitseerimine

Selle jaotise esimeses osas keskendume **teksti klassifitseerimise** ülesandele. Kasutame [AG Newsi](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) andmestikku, mis sisaldab näiteks järgmisi uudisartikleid:

* Kategooria: teadus/tehnoloogia
* Pealkiri: Kentucky ettevõte saab stipendiumi peptiidide uurimiseks (AP)
* Sisu: AP – Louisville'i ülikooli keemiateadlase asutatud ettevõte sai stipendiumi, et arendada...

Meie eesmärk on klassifitseerida uudis ühte kategooriatest selle teksti põhjal.

## Teksti esitamine

Kui tahame lahendada loomuliku keele töötlemise (NLP) ülesandeid närvivõrkudega, vajame viisi, kuidas esitada teksti tensoritena. Arvutid esitavad tekstimärke juba arvudena, mis seostuvad ekraanil kuvatavate fontidega, kasutades kodeeringuid, näiteks ASCII või UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/et/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Pildi allikas](https://www.seobility.net/en/wiki/ASCII)

Inimestena mõistame, mida iga täht **tähistab**, ja kuidas kõik märgid ühinevad lause sõnadeks. Arvutitel endil sellist arusaama aga pole ning närvivõrk peab tähenduse treeningu käigus õppima.

Seetõttu saame teksti esitamisel kasutada erinevaid lähenemisviise:

* **Märgitaseme esitus**, kus esitame teksti, käsitledes iga märki arvuna. Kui meie tekstikorpuses on *C* erinevat märki, esitatakse sõna *Hello* tensorina mõõtmetega 5 ×*C* . Iga täht vastab one-hot-kodeeringus ühele tensoriveerule.
* **Sõnataseme esitus**, kus loome kõigi tekstis esinevate sõnade **sõnavara** ja esitame seejärel sõnu one-hot-kodeeringu abil. See lähenemine on mõnevõrra parem, sest üksikul tähel pole iseenesest kuigi palju tähendust ning kõrgema taseme semantiliste mõistete ehk sõnade kasutamine lihtsustab närvivõrgu ülesannet. Suure sõnastiku tõttu peame aga tegelema suuremõõtmeliste hõredate tensoritega.

Esitusviisist olenemata peame teksti esmalt teisendama **tokenite jadaks**, ; token võib olla märk, sõna või mõnikord isegi sõnaosa. Seejärel teisendame tokeni arvuks, kasutades tavaliselt **sõnavara**, ning selle arvu saab one-hot-kodeeringu abil närvivõrku sisestada.

## N-grammid

Loomulikus keeles saab sõnade täpse tähenduse kindlaks teha ainult konteksti põhjal. Näiteks on väljendite *närvivõrk* ja *kalavõrk* tähendused täiesti erinevad. Üks viis sellega arvestada on luua mudel sõnapaaride põhjal ja käsitleda sõnapaare eraldi sõnavaratokenitena. Nii esitatakse lause *Mulle meeldib kalal käia* järgmise tokenijadana: *Mulle meeldib*, *meeldib kalal*, *kalal käia*, *käia kalal*. Selle lähenemisviisi probleem on see, et sõnastik kasvab märkimisväärselt ning sellised kombinatsioonid nagu *kalal käia* ja *poodides käia* esitatakse erinevate tokenitena, millel puudub semantiline sarnasus, kuigi verb on sama.  

Mõnel juhul võime kasutada ka trigramme ehk kolmest sõnast koosnevaid kombinatsioone. Seega nimetatakse seda lähenemisviisi sageli **n-grammideks**. Samuti on mõistlik kasutada n-gramme märgitasemel esitusega; sel juhul vastavad n-grammid ligikaudu erinevatele silpidele.

## Sõnakott ja TF/IDF

Teksti klassifitseerimise taoliste ülesannete lahendamisel peame suutma esitada teksti kindla suurusega vektorina, mida kasutame sisendina lõplikule tihedale klassifikaatorile. Üks lihtsamaid viise selleks on ühendada kõik üksikute sõnade esitused, näiteks need kokku liita. Kui liidame kokku iga sõna one-hot-kodeeringud, saame sagedusvektori, mis näitab, mitu korda iga sõna tekstis esineb. Sellist teksti esitust nimetatakse **sõnakotiks** ((BoW).).

<img src="../../../../../translated_images/et/bow.3811869cff59368d.webp" width="90%"/>

> Pildi autor

Sõnakott näitab sisuliselt, millised sõnad tekstis esinevad ja kui sageli, ning see võib tõepoolest anda hea vihje teksti sisu kohta. Näiteks sisaldab poliitikauudis tõenäoliselt selliseid sõnu nagu *president* ja *riik*, samas kui teadusartiklis võib esineda näiteks sõna *põrgataja*, *avastatud*, ja nii edasi. Seega võivad sõnade sagedused paljudel juhtudel olla hea teksti sisu näitaja.

Sõnakoti probleem on see, et teatud levinud sõnad, näiteks *ja*, *on*, ja nii edasi, esinevad enamikus tekstides ning nende sagedus on suurim, varjutades tegelikult olulised sõnad. Nende sõnade tähtsust saab vähendada, võttes arvesse sõnade esinemissagedust kogu dokumendikogus. See on TF-/IDF-lähenemise põhiidee; seda käsitletakse üksikasjalikumalt selle õppetunniga kaasas olevates märkmikes.

Ükski neist lähenemisviisidest ei suuda aga teksti **semantikat** täielikult arvesse võtta. Selleks vajame võimekamaid närvivõrgu mudeleid, mida käsitleme hiljem selles jaotises.

## ✍️ Harjutused: teksti esitamine

Jätka õppimist järgmistes märkmikes:

* [Teksti esitamine PyTorchiga](TextRepresentationPyTorch.ipynb)
* [Teksti esitamine TensorFlow'ga](TextRepresentationTF.ipynb)

## Kokkuvõte

Oleme seni uurinud tehnikaid, mis annavad eri sõnadele sageduse põhjal kaalu. Need ei suuda aga esitada tähendust ega sõnade järjekorda. Nagu ütles kuulus keeleteadlane J. R. Firth 1935. aastal: „Sõna täielik tähendus sõltub alati kontekstist ning ühtki kontekstivälist tähenduse uurimist ei saa tõsiselt võtta.“ Hiljem õpime kursusel, kuidas keelemudelite abil tekstist kontekstiteavet kätte saada.

## 🚀 Väljakutse

Proovi veel harjutusi, kasutades sõnakoti meetodit ja erinevaid andmemudeleid. Inspiratsiooni võid saada sellest [Kaggle'i võistlusest](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Kordamine ja iseseisev õpe

Harjuta tekstimanuste ja sõnakoti tehnikate kasutamist saidil [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Ülesanne: märkmikud](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->