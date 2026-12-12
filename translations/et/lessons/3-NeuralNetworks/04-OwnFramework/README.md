# Sissejuhatus närvivõrkudesse. Mitmekihiline perceptron

Eelmises osas tutvusid kõige lihtsama närvivõrgu mudeliga – ühekihilise perceptroniga, mis on lineaarne kahe klassi klassifitseerimise mudel.

Selles osas laiendame seda mudelit paindlikumaks raamistikuks, mis võimaldab meil:

* teostada **mitme klassi klassifitseerimist** lisaks kahe klassi klassifitseerimisele
* lahendada **regressiooniülesandeid** lisaks klassifitseerimisele
* eraldada klasse, mis pole lineaarselt eraldatavad

Arendame ka Pythonis oma modulaarse raamistiku, mis võimaldab meil koostada erinevaid närvivõrgu arhitektuure.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Masinõppe formaliseerimine

Alustame masinõppe probleemi formaliseerimisest. Oletame, et meil on treeningandmestik **X** koos siltidega **Y**, ja meil tuleb koostada mudel *f* mis teeb võimalikult täpseid ennustusi. Ennustuste kvaliteeti mõõdetakse **kaofunktsiooniga** &lagran;. Sageli kasutatakse järgmisi kaofunktsioone:

* Regressiooniülesande puhul, kui tuleb ennustada arvu, saame kasutada **absoluutviga** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|või **ruutviga** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Klassifitseerimisel kasutame **0-1 kadu** (mis on sisuliselt sama mis mudeli **täpsus** näitaja)või **logistiline kadu**.

Ühekihilise perceptroni puhul määratleti funktsioon *f* lineaarse funktsioonina *f(x)=wx+b* (kus *w* on kaalumaatriks, *x* on sisendtunnuste vektor ja *b* on vabaliikme vektor). Erinevate närvivõrgu arhitektuuride puhul võib see funktsioon olla keerukama kujuga.

> Klassifitseerimisel soovitakse sageli, et võrgu väljundiks oleksid vastavate klasside tõenäosused. Suvaliste arvude teisendamiseks tõenäosusteks (nt väljundi normaliseerimiseks)kasutame sageli **softmaxi** funktsiooni &sigma;ning funktsioon *f* muutub kujule *f(x)=&sigma;(wx+b)*

Funktsiooni *f* ülaltoodud definitsioonis *w* ja *b* nimetatakse **parameetriteks** &theta;=⟨*w,b*⟩. Antud andmestiku ⟨**X**,**Y**⟩, põhjal saame arvutada kogu andmestiku vea parameetrite funktsioonina &theta;.

> ✅ **Närvivõrgu treenimise eesmärk on vähendada viga parameetreid muutes &theta;**

## Gradiendilanguse optimeerimine

On olemas tuntud funktsiooni optimeerimise meetod, mida nimetatakse **gradiendilanguseks**. Mõte seisneb selles, et saame arvutada tuletise (mitmemõõtmelisel juhul nimetatakse seda **gradiendiks**) kaofunktsiooni suhtes parameetrite järgi ning muuta parameetreid nii, et viga väheneks. Seda saab formaliseerida järgmiselt:

* Initsialiseeri parameetrid suvaliste juhuslike väärtustega w<sup>(0)</sup>, b<sup>(0)</sup>
* Korda järgmist sammu mitu korda:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Treenimise ajal tuleks optimeerimissammud arvutada kogu andmestiku põhjal (pea meeles, et kadu arvutatakse kõigi treeningnäidete summana). Praktikas kasutame aga väikeseid andmestiku osasid, mida nimetatakse **minipakkideks**, ning arvutame gradiendid andmete alamhulga põhjal. Kuna alamhulk valitakse iga kord juhuslikult, nimetatakse seda meetodit **stohhastiliseks gradiendilanguseks** (SGD).

## Mitmekihilised perceptronid ja tagasi levitamine

Nagu eespool nägime, suudab ühekihiline võrk klassifitseerida lineaarselt eraldatavaid klasse. Rikkalikuma mudeli loomiseks saame ühendada mitu võrgukihti. Matemaatiliselt tähendab see, et funktsioon *f* on keerukama kujuga ja arvutatakse mitmes etapis:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Siin &alpha; on **mittelineaarne aktiveerimisfunktsioon**, &sigma; on softmax-funktsioon ning parameetrid &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradiendilanguse algoritm jääb samaks, kuid gradientide arvutamine muutub keerulisemaks. Ahelreegli abil saame tuletised arvutada järgmiselt:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ahelreeglit kasutatakse kaofunktsiooni tuletiste arvutamiseks parameetrite suhtes.

Pane tähele, et kõigi nende avaldiste vasakpoolne osa on sama, seega saame tuletised tõhusalt arvutada, alustades kaofunktsioonist ja liikudes arvutusgraafis „tagurpidi“. Seetõttu nimetatakse mitmekihilise perceptroni treenimise meetodit **tagasilevitamiseks**, või „backpropiks“.

<img alt="compute graph" src="../../../../../translated_images/et/ComputeGraphGrad.4626252c0de03507.webp"/>

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Käsitleme backpropi palju põhjalikumalt oma märkmiku näites.  

## Kokkuvõte

Selles õppetükis koostasime oma närvivõrgu teegi ja kasutasime seda lihtsa kahemõõtmelise klassifitseerimisülesande lahendamiseks.

## 🚀 Väljakutse

Kaasasolevas märkmikus rakendad oma raamistiku mitmekihiliste perceptronite koostamiseks ja treenimiseks. Saad üksikasjalikult näha, kuidas tänapäevased närvivõrgud töötavad.

Jätka [OwnFramework](OwnFramework.ipynb) märkmikuga ja tööta see läbi.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Kordamine ja iseseisev õppimine

Tagasilevitamine on tehisintellektis ja masinõppes levinud algoritm, mida tasub põhjalikumalt [uurida](https://wikipedia.org/wiki/Backpropagation)

## [Ülesanne](lab/README.md)

Selles laboritöös tuleb kasutada selles õppetükis koostatud raamistikku käsitsi kirjutatud numbrite klassifitseerimiseks MNIST-andmestikus.

* [Juhised](lab/README.md)
* [Märkmik](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->