# Pasikartojantys neuroniniai tinklai

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Ankstesniuose skyriuose naudojome turtingas semantines tekstų reprezentacijas ir paprastą tiesinį klasifikatorių virš įterpinių. Ši architektūra apibendrina sakinio žodžių reikšmę, tačiau neatsižvelgia į **tvarką** nes įterpinių apibendrinimo operacija pašalino šią informaciją iš pradinio teksto. Kadangi šie modeliai negali modeliuoti žodžių tvarkos, jie negali spręsti sudėtingesnių ar dviprasmiškų užduočių, pavyzdžiui, generuoti tekstą ar atsakyti į klausimus.

Norėdami perteikti tekstų sekos reikšmę, turime naudoti kitą neuroninio tinklo architektūrą, vadinamą **pasikartojančiu neuroniniu tinklu**, arba RNN. RNN sakinio simbolius po vieną perduodame tinklui, o tinklas sukuria tam tikrą **būseną**, kurią kartu su kitu simboliu vėl perduodame tinklui.

![RNN](../../../../../translated_images/lt/rnn.27f5c29c53d727b5.webp)

> Paveikslėlio autorius

Turint įvesties žetonų seką X<sub>0</sub>,...,X<sub>n</sub>, RNN sukuria neuroninio tinklo blokų seką ir moko ją nuo galo iki galo, taikydamas atgalinį sklidimą. Kiekvienas tinklo blokas priima porą (X<sub>i</sub>,S<sub>i</sub>) kaip įvestį ir pateikia S<sub>i+1</sub> kaip rezultatą. Galutinė būsena S<sub>n</sub> arba (išvestis Y<sub>n</sub>) perduodama tiesiniam klasifikatoriui, kuris pateikia rezultatą. Visi tinklo blokai turi tuos pačius svorius ir mokomi nuo galo iki galo vienu atgalinio sklidimo etapu.

Kadangi būsenų vektoriai S<sub>0</sub>,...,S<sub>n</sub> perduodami per tinklą, jis gali išmokti nuoseklias priklausomybes tarp žodžių. Pavyzdžiui, kai žodis *ne* pasirodo kur nors sekoje, tinklas gali išmokti paneigti tam tikrus būsenos vektoriaus elementus ir taip išreikšti neiginį.

> ✅ Kadangi visų RNN blokų svoriai paveikslėlyje aukščiau yra bendri, tą pačią schemą galima pavaizduoti kaip vieną bloką (dešinėje) su pasikartojančio grįžtamojo ryšio kilpa, kuri tinklo išvesties būseną grąžina į įvestį.

## RNN ląstelės sandara

Pažiūrėkime, kaip organizuota paprasta RNN ląstelė. Ji priima ankstesnę būseną S<sub>i-1</sub> ir dabartinį simbolį X<sub>i</sub> kaip įvestis ir turi pateikti išvesties būseną S<sub>i</sub> (o kartais mus domina ir kita išvestis Y<sub>i</sub>, kaip generatyvinių tinklų atveju).

Paprastos RNN ląstelės viduje yra dvi svorių matricos: viena transformuoja įvesties simbolį (pavadinkime ją W), o kita transformuoja įvesties būseną (H). Šiuo atveju tinklo išvestis apskaičiuojama taip &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), kur &sigma; yra aktyvavimo funkcija, o b – papildomas poslinkis.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/lt/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Paveikslėlio autorius

Daugeliu atvejų įvesties žetonai prieš perduodant juos RNN paduodami per įterpinių sluoksnį, kad sumažėtų dimensijų skaičius. Šiuo atveju, jei įvesties vektorių dimensija yra *emb_size*, o būsenos vektoriaus dimensija yra *hid_size* – W dydis yra *emb_size*&times;*hid_size*, , o H dydis yra *hid_size*&times;*hid_size*.

## Ilgalaikė trumpalaikė atmintis (LSTM)

Viena pagrindinių klasikinių RNN problemų yra vadinamoji **nykstančių gradientų** problema. Kadangi RNN mokomi nuo galo iki galo vienu atgalinio sklidimo etapu, jiems sunku perduoti paklaidą į pirmuosius tinklo sluoksnius, todėl tinklas negali išmokti ryšių tarp toli vienas nuo kito esančių žetonų. Vienas iš būdų išvengti šios problemos – įvesti **aiškų būsenos valdymą** naudojant vadinamuosius **vartus**. Yra dvi gerai žinomos tokio tipo architektūros: **Ilgalaikė trumpalaikė atmintis** (LSTM) ir **Vartais valdomas perdavimo vienetas** (GRU).

![Paveikslėlyje parodytas ilgalaikės trumpalaikės atminties ląstelės pavyzdys](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Paveikslėlio šaltinis nenurodytas

LSTM tinklas organizuotas panašiai kaip RNN, tačiau iš sluoksnio į sluoksnį perduodamos dvi būsenos: tikroji būsena C ir paslėptasis vektorius H. Kiekviename vienete paslėptasis vektorius H<sub>i</sub> sujungiamas su įvestimi X<sub>i</sub>, ir jie valdo, kas nutinka būsenai C, naudodami **vartus**. Kiekvieni vartai yra neuroninis tinklas su sigmoidine aktyvavimo funkcija (, kurios išvesties reikšmės patenka į intervalą [0,1]), ir kurią galima laikyti bitų kauke, kai ji dauginama iš būsenos vektoriaus. Yra šie vartai (iš kairės į dešinę paveikslėlyje aukščiau):

* Užmiršimo **vartai** priima paslėptąjį vektorių ir nustato, kuriuos vektoriaus C komponentus reikia pamiršti, o kuriuos perduoti toliau.
* Įvesties **vartai** paima dalį informacijos iš įvesties ir paslėptųjų vektorių ir įterpia ją į būseną.
* Išvesties **vartai** transformuoja būseną tiesiniu sluoksniu su *tanh* aktyvavimo funkcija, tada pasirenka kai kuriuos jos komponentus, naudodami paslėptąjį vektorių H<sub>i</sub> ir sukuria naują būseną C<sub>i+1</sub>.

Būsenos C komponentus galima laikyti vėliavėlėmis, kurias galima įjungti ir išjungti. Pavyzdžiui, kai sekoje sutinkame vardą *Alice* , galime numanyti, kad jis reiškia moteriškosios lyties veikėją, ir būsenoje įjungti vėliavėlę, rodančią, kad sakinyje yra moteriškosios giminės daiktavardis. Vėliau aptikę frazes *ir Tomas*, įjungsime vėliavėlę, rodančią, kad turime daugiskaitos daiktavardį. Taigi manipuliuodami būsena galime, tikėtina, sekti sakinio dalių gramatines savybes.

> ✅ Puikus šaltinis, padedantis suprasti LSTM veikimo vidų, yra šis puikus straipsnis [LSTM tinklų supratimas](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) parašytas Christopherio Olah.

## Dvikrypčiai ir daugiasluoksniai RNN

Aptarėme pasikartojančius tinklus, veikiančius viena kryptimi – nuo sekos pradžios iki pabaigos. Tai atrodo natūralu, nes primena skaitymo ir kalbos klausymosi būdą. Tačiau kadangi daugeliu praktinių atvejų turime atsitiktinę prieigą prie įvesties sekos, gali būti prasminga pasikartojančius skaičiavimus vykdyti abiem kryptimis. Tokie tinklai vadinami **dvikrypčiais** RNN. Dirbant su dvikrypčiu tinklu, reikia dviejų paslėptosios būsenos vektorių – po vieną kiekvienai krypčiai.

Pasikartojantis tinklas – vienkryptis ar dvikryptis – sekoje aptinka tam tikrus šablonus ir gali juos išsaugoti būsenos vektoriuje arba perduoti į išvestį. Kaip ir konvoliuciniuose tinkluose, ant pirmojo pasikartojančio sluoksnio galime uždėti kitą pasikartojantį sluoksnį, kad aptiktume aukštesnio lygmens šablonus ir kurtume juos iš pirmojo sluoksnio išskirtų žemo lygmens šablonų. Taip prieiname prie sąvokos **daugiasluoksnis RNN** , kurį sudaro du ar daugiau pasikartojančių tinklų; ankstesnio sluoksnio išvestis perduodama kitam sluoksniui kaip įvestis.

![Daugiasluoksnio ilgalaikės trumpalaikės atminties RNN iliustracija](../../../../../translated_images/lt/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Paveikslėlis iš [šio puikaus įrašo](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) Fernando López*

## ✍️ Pratimai: įterpiniai

Tęskite mokymąsi šiuose užrašų sąsiuviniuose:

* [RNN su PyTorch](RNNPyTorch.ipynb)
* [RNN su TensorFlow](RNNTF.ipynb)

## Išvada

Šiame skyriuje matėme, kad RNN galima naudoti sekų klasifikavimui, tačiau iš tikrųjų jie gali atlikti daug daugiau užduočių, pavyzdžiui, generuoti tekstą, versti mašininiu būdu ir kt. Šias užduotis aptarsime kitame skyriuje.

## 🚀 Iššūkis

Perskaitykite literatūrą apie LSTM ir apsvarstykite jų taikymo būdus:

- [Tinklelinė ilgalaikė trumpalaikė atmintis](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Parodyk, atkreipk dėmesį ir papasakok: neuroninių tinklų generuojamų vaizdų antraščių
generavimas, taikant regimąjį dėmesį](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Apžvalga ir savarankiškas mokymasis

- [LSTM tinklų supratimas](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopherio Olah

## [Užduotis: užrašų sąsiuviniai](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->