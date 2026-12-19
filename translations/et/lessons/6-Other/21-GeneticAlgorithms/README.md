# Geneetilised algoritmid

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Geneetilised algoritmid** (GA) põhinevad **evolutsioonilisel lähenemisel** tehisintellektile, mille puhul kandidaatlahenduste populatsioon areneb, otsides head lahendust. Geneetilised algoritmid ei taga optimaalset tulemust. Meetodi pakkus 1975. aastal välja [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Geneetilised algoritmid põhinevad järgmistel ideedel:

* Probleemi kehtivaid lahendusi saab esitada **geenidena**
* **Ristamine** võimaldab ühendada kaks lahendust, et saada uus kehtiv lahendus
* **Valikut** kasutatakse paremate lahenduste valimiseks mingi **sobivusfunktsiooni**
* **Mutatsioone** kasutatakse optimeerimise häirimiseks, et vältida paikset miinimumi

Geneetilise algoritmi rakendamiseks on vaja järgmist:

 * Leida viis, kuidas kodeerida probleemi lahendusi **geenide abil** g&in;&Gamma;
 * Geenide hulgal &Gamma; tuleb määratleda **sobivusfunktsioon** fit: &Gamma;&rightarrow;**R**. Funktsiooni väiksemad väärtused vastavad parematele lahendustele.
 * Määrata **ristamise** mehhanism kahe geeni ühendamiseks, et saada uus kehtiv lahendus; ristamine: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Määrata **mutatsiooni** mehhanism mutate: &Gamma;&rightarrow;&Gamma;.

Paljudel juhtudel on ristamine ja mutatsioon üsna lihtsad algoritmid, mis töötlevad geene arvjadade või bitivektoritena.

Geneetilise algoritmi konkreetne teostus võib juhtumiti erineda, kuid üldine struktuur on järgmine:

1. Vali algne populatsioon G&subset;&Gamma;
2. Vali juhuslikult üks toimingutest, mis selles etapis sooritatakse: ristamine või mutatsioon
3. **Ristamine**:
  * Vali juhuslikult kaks geeni g<sub>1</sub>, g<sub>2</sub> &in; G-st
  * Arvuta ristamine g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Kui fit(g)<fit(g<sub>1</sub>) või fit(g)<fit(g<sub>2</sub>) - asenda populatsioonis vastav geen geeniga g.
4. **Mutatsioon** - vali juhuslik geen g&in;G-st ja asenda see mutatsiooniga mutate(g)
5. Korda alates 2. sammust, kuni fit väärtus on piisavalt väike või sammude arvu piir on saavutatud.

## Tüüpilised ülesanded

Geneetiliste algoritmidega lahendatakse tavaliselt järgmisi ülesandeid:

1. Ajakavade optimeerimine
1. Optimaalne pakkimine
1. Optimaalne lõikamine
1. Täieliku otsingu kiirendamine

## ✍️ Harjutused: geneetilised algoritmid

Jätka õppimist järgmistes märkmikes:

Mine [sellesse märkmikku](Genetic.ipynb) et näha kahte näidet geneetiliste algoritmide kasutamisest:

1. Aarde õiglane jagamine
1. 8 kuninganna probleem

## Kokkuvõte

Geneetilisi algoritme kasutatakse paljude probleemide, sealhulgas logistika- ja otsinguprobleemide lahendamiseks. See valdkond on inspireeritud uuringutest, mis ühendasid psühholoogia ja arvutiteaduse teemasid. 

## 🚀 Väljakutse

„Geneetilisi algoritme on lihtne rakendada, kuid nende käitumist on raske mõista.” [allikas](https://wikipedia.org/wiki/Genetic_algorithm) Uuri, kuidas on rakendatud geneetilist algoritmi näiteks Sudoku lahendamiseks, ning selgita selle toimimist visandi või vooskeemi abil.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Kordamine ja iseseisev õpe

Vaata [seda suurepärast videot](https://www.youtube.com/watch?v=qv6UVOQ0F44) sellest, kuidas arvuti saab õppida Super Marios mängima geneetiliste algoritmidega treenitud närvivõrkude abil. Järgmises osas õpime lähemalt, kuidas arvuti saab selliseid mänge mängima õppida [järgmises osas](../22-DeepRL/README.md).

## [Ülesanne: diofantiline võrrand](Diophantine.ipynb)

Sinu eesmärk on lahendada nn **diofantiline võrrand** – võrrand, mille juured on täisarvud. Vaatleme näiteks võrrandit a+2b+3c+4d=30. Pead leidma seda võrrandit rahuldavad täisarvulised juured.

*See ülesanne on inspireeritud [sellest postitusest](https://habr.com/post/128704/).*

Vihjed:

1. Võid eeldada, et juured kuuluvad vahemikku [0;30]
1. Geenina võid kasutada juurte väärtuste loendit

Kasuta [Diophantine.ipynb](Diophantine.ipynb) lähtekohana.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->