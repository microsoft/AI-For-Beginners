# Embeddingud

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Klassifikaatorite treenimisel BoW-i või TF/IDF-i põhjal töötasime suuremõõtmeliste kotisõnevektoritega, mille pikkus oli `vocab_size`, ning teisendasime madalamõõtmelised positsioonilised esitusvektorid selgesõnaliselt hõredateks one-hot-esitusteks. See one-hot-esitus pole aga mälukasutuse poolest tõhus. Lisaks käsitletakse iga sõna teistest sõltumatult, st one-hot-kodeeritud vektorid ei väljenda sõnade semantilist sarnasust.

Mõte **embedding'ust** on esitada sõnu madalamõõtmeliste tihedate vektoritena, mis peegeldavad mingil määral sõna semantilist tähendust. Hiljem arutame, kuidas luua tähenduslikke sõnaembedding'eid, kuid praegu mõelgem embedding'utest kui viisist sõnavektori mõõtmete arvu vähendada.

Seega võtaks embedding-kiht sisendiks sõna ja väljastaks kindla suurusega `embedding_size`. Mõnes mõttes sarnaneb see väga `Linear` kihiga, kuid one-hot-kodeeritud vektori asemel saab sellele sisendiks anda sõna järjenumbri, nii et meil pole vaja luua suuri one-hot-kodeeritud vektoreid.

Kui kasutame klassifikaatorvõrgu esimese kihina embedding-kihti, saame kotisõnemudelilt üle minna **embedding bag'i** mudelile, kus teisendame kõigepealt oma teksti iga sõna vastavaks embedding'uks ja arvutame seejärel kõigi nende embedding'ute põhjal mingi koondfunktsiooni, näiteks `sum`, `average` või `max`.  

![Pilt, millel on kujutatud viie järjestikuse sõna embedding-klassifikaator.](../../../../../translated_images/et/embedding-classifier-example.b77f021a7ee67eee.webp)

> Pilt autori tehtud

## ✍️ Harjutused: embeddingud

Jätka õppimist järgmistes märkmikes:
* [Embeddingud PyTorchiga](EmbeddingsPyTorch.ipynb)
* [Embeddingud TensorFlowga](EmbeddingsTF.ipynb)

## Semantilised embeddingud: Word2Vec

Embedding-kiht õppis küll sõnu vektoriteks teisendama, kuid see esitus ei pruukinud tingimata kanda erilist semantilist tähendust. Oleks hea õppida selline vektoriesitus, et sarnased sõnad või sünonüümid vastaksid vektoritele, mis on mingi vektorkauguse järgi üksteisele lähedal (nt Eukleidese kauguse järgi).

Selleks peame oma embedding-mudeli teatud viisil suurel tekstikogul eeltreenima. Üks semantiliste embedding'ute treenimise viis kannab nime [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). See põhineb kahel põhiarhitektuuril, mille abil luuakse sõnade hajutatud esitus:

 - **Pidev kotisõnamudel** (CBoW) — selle arhitektuuri puhul treenime mudelit ümbritseva konteksti põhjal sõna ennustama. N-grammi $(W_{-2},W_{-1},W_0,W_1,W_2)$korral on mudeli eesmärk ennustada $W_0$ vektori $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** pöörab CBoW-i ülesande vastupidiseks: see ennustab praeguse sõna põhjal selle ümbritseva konteksti sõnu.

CBoW on kiirem, samas kui skip-gram on aeglasem, kuid esitab harva esinevaid sõnu paremini.

![Pilt, millel on kujutatud CBoW- ja Skip-Gram-algoritme sõnade vektoriteks teisendamiseks.](../../../../../translated_images/et/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Pilt allikast [see artikkel](https://arxiv.org/pdf/1301.3781.pdf)

Word2Veci eeltreenitud embedding'eid ((samuti teisi sarnaseid mudeleid, nagu GloVe)) saab närvivõrkudes kasutada ka embedding-kihi asemel. Peame aga arvestama sõnavaradega, sest Word2Veci eeltreenimiseks kasutatud sõnavara/GloVe'i sõnavara erineb tõenäoliselt meie tekstikorpuse sõnavarast. Vaata ülaltoodud märkmikke, et näha, kuidas seda probleemi lahendada.

## Kontekstuaalsed embeddingud

Traditsiooniliste eeltreenitud embedding-esituste, näiteks Word2Veci, üks oluline piirang on sõnatähenduste eristamise probleem. Eeltreenitud embeddingud suudavad küll osa sõnade kontekstitähendusest tabada, kuid sõna kõik võimalikud tähendused kodeeritakse samasse embedding'usse. See võib tekitada probleeme järgnevates mudelites, sest paljudel sõnadel, näiteks sõnal „play“, on olenevalt kasutuskontekstist erinev tähendus.

Näiteks on sõna „play“ tähendus järgmises kahes lauses üsna erinev:

- Käisin teatris **etendust** .
- John tahab **mängida** oma sõpradega.

Ülaltoodud eeltreenitud embeddingud esitavad sõna „play“ mõlemat tähendust sama embedding'uga. Selle piirangu ületamiseks peame looma embeddingud, mis põhinevad **keelemudelil**, , mida treenitakse suurel tekstikorpusel ja mis *teab* , kuidas sõnu eri kontekstides kokku panna. Kontekstuaalsete embedding'ute käsitlemine jääb selle õpetuse raamest välja, kuid pöördume nende juurde hiljem kursusel keelemudelitest rääkides tagasi.

## Kokkuvõte

Selles õppetunnis õppisid looma ja kasutama embedding-kihte TensorFlow's ja PyTorchis, et kajastada paremini sõnade semantilisi tähendusi.

## 🚀 Väljakutse

Word2Veci on kasutatud mitmes huvitavas rakenduses, sealhulgas laulusõnade ja luuletuste loomisel. Vaata [seda artiklit](https://www.politetype.com/blog/word2vec-color-poems) , kus kirjeldatakse, kuidas autor kasutas Word2Veci luuletuste loomiseks. Vaata ka [seda Dan Shiffmanni videot](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) teistsuguse selgituse saamiseks selle tehnika kohta. Seejärel proovi neid võtteid rakendada oma tekstikorpusele, mille võid näiteks Kagglist hankida.

## Valikuline lisamaterjal: embedding'ute võrdlemine oma arvutis

Kui soovid võrrelda tänapäevast embedding-mudelit lihtsa kotisõnamudeliga, proovi valikulist harjutust [Embedding'ute võrdlemine kohaliku mudeliga](../../X-Extras/X4-Embeddings/README.md) . See käitab sinu arvutis Foundry Localiga väikest mudelit, ei vaja kontot ega võtit ning laadib alla umbes 495 MB andmeid ainult sinu nõusolekul. Ükski teine kursuse osa sellest ei sõltu.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Kordamine ja iseseisev õppimine

Loe läbi see Word2Veci käsitlev artikkel: [Sõnaesituste tõhus hindamine vektorruumis](https://arxiv.org/pdf/1301.3781.pdf)

## [Ülesanne: märkmikud](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->