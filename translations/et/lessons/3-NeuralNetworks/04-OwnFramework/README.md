# Sissejuhatus närvivõrkudesse. Mitmekihiline perceptron

Eelmises jaotises õppisite tundma lihtsaimat närvivõrgumudelit – ühekihilist perceptroni, lineaarset kahe klassi klassifitseerimise mudelit.

Selles jaotises laiendame seda mudelit paindlikumaks raamistikuks, mis võimaldab meil:

* teha **mitme klassi klassifitseerimist** lisaks kahe klassi klassifitseerimisele
* lahendada **regressioonülesandeid** lisaks klassifitseerimisele
* eraldada klasse, mis pole lineaarselt eraldatavad

Arendame ka oma modulaarse raamistiku Pythonis, mis võimaldab meil luua erinevaid närvivõrguarhitektuure.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Masinõppe formaliseerimine

Alustame masinõppe probleemi formaliseerimisest. Oletame, et meil on treeningandmestik **X** siltidega **Y**, ja meil tuleb luua mudel *f* mis teeb võimalikult täpseid ennustusi. Ennustuste kvaliteeti mõõdetakse **kadufunktsiooniga** &lagran;. Sageli kasutatakse järgmisi kadufunktsioone:

* Regressioonülesande korral, kui peame ennustama arvu, võime kasutada **absoluutviga** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, või **ruutviga** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Klassifitseerimisel saame mõõta **0-1 kadu**, valede ennustuste osakaalu. Tavalise ühe sildiga klassifitseerimise korral võrdub see ühega, millest on lahutatud täpsus. Gradientlaskumisega treenimiseks kasutatakse tavaliselt selle asemel diferentseeruvat kadu, näiteks **logistilist kadu** .

Ühekihilise perceptroni korral määratleti funktsioon *f* lineaarse funktsioonina *f(x)=wx+b* (kus *w* on kaalumaatriks, *x* on sisendtunnuste vektor ja *b* on vabaliikmete vektor). Erinevate närvivõrguarhitektuuride korral võib see funktsioon olla keerukama kujuga.

> Klassifitseerimise korral on sageli soovitav, et võrgu väljundiks oleksid vastavate klasside tõenäosused. Suvaliste arvude tõenäosusteks teisendamiseks ((nt väljundi normaliseerimiseks))kasutame sageli **softmax** funktsiooni &sigma;ning funktsioon *f* muutub kujule *f(x)=&sigma;(wx+b)*

Ülaltoodud *f* määratluses *w* ja *b* nimetatakse **parameetriteks** &theta;=⟨*w,b*⟩. Andmestiku ⟨**X**,**Y**⟩, korral saame arvutada kogu andmestiku üldise vea parameetrite funktsioonina &theta;.

> ✅ **Närvivõrgu treenimise eesmärk on minimeerida viga parameetreid muutes &theta;**

## Gradientlaskumisega optimeerimine

Tuntud funktsiooni optimeerimise meetodit nimetatakse **gradientlaskumiseks**. Mõte seisneb selles, et saame arvutada tuletise (mitmemõõtmelisel juhul nimetatakse seda **gradiendiks**) kadufunktsioonist parameetrite suhtes ning muuta parameetreid nii, et viga väheneks. Selle saab sõnastada järgmiselt:

* Initsialiseeri parameetrid juhuslike väärtustega w<sup>(0)</sup>, b<sup>(0)</sup>
* Korda järgmist sammu mitu korda:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Treenimise ajal tuleks optimeerimissammud arvutada kogu andmestikku arvestades ((pea meeles, et kadu arvutatakse kõigi treeningnäidete summana)). Praktikas võtame aga andmestikust väikseid osasid, mida nimetatakse **minipartiideks**, ja arvutame gradiendid andmete alamhulga põhjal. Kuna alamhulk valitakse iga kord juhuslikult, nimetatakse seda meetodit **stohhastiliseks gradientlaskumiseks** ((SGD)).

## Mitmekihilised perceptronid ja tagasilevitus

Ühekihiline võrk, nagu eespool nägime, suudab klassifitseerida lineaarselt eraldatavaid klasse. Rikkalikuma mudeli loomiseks võime ühendada mitu võrgukihti. Matemaatiliselt tähendab see, et funktsioon *f* on keerukama kujuga ja seda arvutatakse mitmes etapis:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Siin, &alpha; on **mittelineaarne aktivatsioonifunktsioon**, &sigma; on softmax-funktsioon ning parameetrid &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientlaskumise algoritm jääb samaks, kuid gradientide arvutamine on keerulisem. Tuletise ahelreeglit kasutades saame tuletised arvutada järgmiselt:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kadufunktsiooni tuletiste arvutamiseks parameetrite suhtes kasutatakse ahelreeglit.

Pange tähele, et kõigi nende avaldiste vasakpoolne osa on sama, nii et saame tuletisi tõhusalt arvutada, alustades kadufunktsioonist ja liikudes arvutusgraafis „tagurpidi”. Sellist gradientide arvutamist nimetatakse **tagasilevituseks**, või „tagasileviks”; optimeerija, näiteks gradientlaskumine, kasutab seejärel gradiente parameetrite uuendamiseks.

<img alt="compute graph" src="../../../../../translated_images/et/ComputeGraphGrad.4626252c0de03507.webp"/>

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Käsitleme tagasilevitust oma märkmiku näites palju üksikasjalikumalt.  

## Kokkuvõte

Selles õppetunnis lõime oma närvivõrguteegi ja kasutasime seda lihtsa kahemõõtmelise klassifitseerimisülesande lahendamiseks.

## 🚀 Väljakutse

Kaasasolevas märkmikus rakendate oma raamistiku mitmekihiliste perceptronite loomiseks ja treenimiseks. Näete üksikasjalikult, kuidas tänapäevased närvivõrgud töötavad.

Jätkake [OwnFramework](OwnFramework.ipynb) märkmikuga ja töötage see läbi.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Kordamine ja iseseisev õppimine

Tagasilevitus on tehisintellektis ja masinõppes kasutatav levinud algoritm, mida tasub uurida [põhjalikumalt](https://wikipedia.org/wiki/Backpropagation)

## [Ülesanne](lab/README.md)

Selles laboris peate kasutama selles õppetunnis loodud raamistikku MNIST-i käsitsi kirjutatud numbrite klassifitseerimiseks.

* [Juhised](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->