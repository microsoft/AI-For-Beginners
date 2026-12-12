# Süvaõppe treenimise nipid

Närvivõrkude süvenedes muutub nende treenimine üha keerulisemaks. Üks peamisi probleeme on niinimetatud [kaduvad gradiendid](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) või [plahvatavad gradiendid](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [See postitus](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) annab neist probleemidest hea ülevaate.

Süvanärvivõrkude tõhusamaks treenimiseks saab kasutada mitut tehnikat.

## Väärtuste hoidmine mõistlikus vahemikus

Arvutuste stabiilsemaks muutmiseks tahame veenduda, et kõik meie närvivõrgu väärtused jäävad mõistlikku suurusjärku, tavaliselt vahemikku [-1..1] või [0..1]. See pole kuigi range nõue, kuid ujukomaarvutuste olemus on selline, et erineva suurusjärguga väärtusi ei saa omavahel täpselt töödelda. Näiteks kui liidame 10<sup>-10</sup> ja 10<sup>10</sup>, saame tõenäoliselt 10<sup>10</sup>, sest väiksem väärtus „teisendatakse“ suuremaga samasse suurusjärku ning seetõttu läheb mantiss kaotsi.

Enamiku aktivatsioonifunktsioonide mittelineaarsus jääb vahemikku [-1..1], seega on mõistlik skaleerida kõik sisendandmed vahemikku [-1..1] või [0..1] .

## Kaalude algväärtustamine

Ideaalis tahame, et väärtused jääksid pärast närvivõrgu kihtide läbimist samasse vahemikku. Seetõttu on tähtis algväärtustada kaalud nii, et väärtuste jaotus säiliks.

Normaaljaotus **N(0,1)** pole hea mõte, sest kui meil on *n* sisendit, oleks väljundi standardhälve *&radic;n*, ja väärtused võivad väljuda [0..1] vahemikust.

Sageli kasutatakse järgmisi algväärtustusi:

 * Ühtlane jaotus -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** tagab, et nullkeskmise ja ühikulise standardhälbega sisendite korral jäävad samaks nii keskmine/kui ka standardhälve
 * **N(0,&radic;2/(n_in+n_out))** -- niinimetatud **Xavieri algväärtustus** (`glorot`), mis aitab hoida signaalid vahemikus nii päri- kui ka tagasilevimise ajal

## Partiinormaliseerimine

Isegi korraliku kaalude algväärtustuse korral võivad kaalud treenimise käigus suvaliselt suureks või väikeseks muutuda ning viia signaalid sobivast vahemikust välja. Saame signaalid tagasi sobivasse vahemikku tuua ühe **normaliseerimistehnika** abil. Neid on mitu (kaalude normaliseerimine, kihtide normaliseerimine), kuid kõige sagedamini kasutatakse parti normaliseerimist.

Partiinormaliseerimise **idee** on võtta arvesse kõik väärtused minipartiis ja normaliseerida need (ehk lahutada nende väärtustest keskmine ning jagada standardhälbega) nende väärtuste põhjal. See rakendatakse võrgukihina, mis normaliseerib väärtused pärast kaalude rakendamist, kuid enne aktivatsioonifunktsiooni. Selle tulemusena saavutame tõenäoliselt suurema lõpptäpsuse ja kiirema treenimise.

Siin on [algne artikkel](https://arxiv.org/pdf/1502.03167.pdf) partiinormaliseerimise kohta, [Wikipedia selgitus](https://en.wikipedia.org/wiki/Batch_normalization)ning [hea sissejuhatav blogipostitus](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ja see [vene keeles](https://habrahabr.ru/post/309302/)).

## Väljalangetus

**Väljalangetus** on huvitav tehnika, mille korral eemaldatakse treenimise ajal juhuslikult valitud neuronid teatud protsendi ulatuses. Seda rakendatakse samuti kihina, millel on üks parameeter (eemaldatavate neuronite protsent, tavaliselt 10–50%), ning treenimise ajal seab see juhuslikud sisendvektori elemendid nulliks, enne kui vektor järgmisele kihile edasi antakse.

Ehkki see võib tunduda kummalise ideena, näed väljalangetuse mõju MNISTi numbriklassifikaatori treenimisele selles [`Dropout.ipynb`](Dropout.ipynb) märkmikus. See kiirendab treenimist ja võimaldab saavutada suurema täpsuse vähema arvu treeningepohhidega.

Seda mõju saab selgitada mitmel viisil:

 * Seda võib käsitleda mudeli juhusliku vapustusena, mis aitab optimeerimisel lokaalsest miinimumist välja pääseda
 * Seda võib käsitleda kui *kaudset mudelite keskmistamist*, , sest väljalangetuse ajal treenime justkui veidi erinevat mudelit

> *Mõned arvavad, et kui purjus inimene püüab midagi õppida, mäletab ta seda järgmisel hommikul paremini kui kaine inimene, sest mõne mittetoimiva neuroniga aju püüab tähendusest paremini aru saamiseks kohaneda. Me pole ise kontrollinud, kas see vastab tõele*

## Ülesobitamise vältimine

Süvaõppe üks väga tähtis aspekt on oskus vältida [ülesobitamist](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Ehkki võib tekkida kiusatus kasutada väga võimsat närvivõrgumudelit, peaksime mudeli parameetrite arvu alati tasakaalustama treeningnäidete arvuga.

> Veendu, et mõistad [ülesobitamise](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) mõistet, mida eespool tutvustasime!

Ülesobitamist saab vältida mitmel viisil:

 * Varajane peatamine -- jälgi pidevalt viga valideerimiskogumis ja peata treenimine, kui valideerimisviga hakkab suurenema.
 * Kaalude otsene kahandamine / Reguleerimine -- suure kaalude absoluutväärtuse eest lisatakse kadufunktsioonile täiendav karistus, mis takistab mudelil väga ebastabiilseid tulemusi andmast
 * Mudelite keskmistamine -- treenitakse mitu mudelit ja seejärel leitakse nende tulemuste keskmine. See aitab vähendada hajuvust.
 * Väljalangetus (Kaudne mudelite keskmistamine)

## Optimeerijad / treeningalgoritmid

Treeningu teine tähtis aspekt on hea treeningalgoritmi valimine. Kuigi klassikaline **gradientlaskumine** on mõistlik valik, võib see mõnikord olla liiga aeglane või põhjustada muid probleeme.

Süvaõppes kasutame **stohhastilist gradientlaskumist** (SGD), mis on gradientlaskumine, mida rakendatakse treeningkogumist juhuslikult valitud minipartiidele. Kaalusid uuendatakse järgmise valemi järgi:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Inerts

Inertsiga **SGD-s**, säilitame osa eelmiste sammude gradiendist. See sarnaneb liikumisele inertsiga: kui liigume kuhugi ja meid tõugatakse teises suunas, ei muutu meie trajektoor kohe, vaid säilitab osa esialgsest liikumisest. Siin võtame kasutusele veel ühe vektori v, mis tähistab *kiirust*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Siin tähistab parameeter &gamma; seda, kui palju arvestame inertsiga: &gamma;=0 vastab klassikalisele SGD-le; &gamma;=1 vastab puhtale liikumisvõrrandile.

### Adam, Adagrad jne

Kuna igas kihis korrutame signaalid mingi maatriksiga W<sub>i</sub>, siis olenevalt väärtusest ||W<sub>i</sub>||võib gradient kahaneda ja läheneda nullile või piiramatult suureneda. See on plahvatavate/ja kaduvate gradientide probleemi olemus.

Üks lahendus sellele probleemile on kasutada võrrandis ainult gradiendi suunda ja eirata selle absoluutväärtust, st

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kus ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Seda algoritmi nimetatakse **Adagradiks**. Sama ideed kasutavad ka järgmised algoritmid: **RMSProp**, **Adam**

> **Adam** peetakse paljudes rakendustes väga tõhusaks algoritmiks, nii et kui sa pole kindel, millist neist kasutada, vali Adam.

### Gradiendi kärpimine

Gradiendi kärpimine on eespool kirjeldatud idee edasiarendus. Kui ||&nabla;&lagran;|| &le; &theta;, kasutame kaalude optimeerimisel algset gradienti, ja kui ||&nabla;&lagran;|| > &theta; — jagame gradiendi selle normiga. Siin on &theta; parameeter; enamasti võime valida &theta;=1 või &theta;=10.

### Õppimiskiiruse vähendamine

Treeningu edukus sõltub sageli õppimiskiiruse parameetrist &eta;. On loogiline eeldada, et suuremad &eta; väärtused kiirendavad treenimist, mida tavaliselt treeningu alguses soovime, ning väiksem &eta; väärtus võimaldab meil võrku peenhäälestada. Seetõttu tahame enamikul juhtudel treenimise käigus &eta; vähendada.

Seda saab teha, korrutades &eta; parameetri mingi arvuga (nt 0,98) pärast iga treeningepohhi või kasutades keerukamat **õppimiskiiruse ajakava**.

## Erinevad võrguarhitektuurid

Probleemile sobiva võrguarhitektuuri valimine võib olla keeruline. Tavaliselt valiksime arhitektuuri, mis on osutunud meie konkreetse ülesande puhul toimivaks (või sarnase ülesande puhul). Siin on [hea ülevaade](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) arvutinägemises kasutatavatest närvivõrkude arhitektuuridest.

> Oluline on valida arhitektuur, mis on meie treeningnäidete arvu jaoks piisavalt võimekas. Liiga võimsa mudeli valimine võib põhjustada [ülesobitamist](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Teine hea võimalus on kasutada arhitektuuri, mis kohandub automaatselt vajaliku keerukusega. Teatud määral **ResNeti** arhitektuur ja **Inception** kohanduvad ise. [Lisateavet arvutinägemise arhitektuuride kohta](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->