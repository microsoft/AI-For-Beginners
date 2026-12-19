# Süvaõppe treeningu nipid

Närvivõrkude süvenedes muutub nende treenimine üha keerulisemaks. Üks peamisi probleeme on nn [kaduvad gradiendid](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) või [plahvatavad gradiendid](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [See postitus](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) annab neist probleemidest hea ülevaate.

Süvavõrkude treenimise tõhustamiseks saab kasutada mitut tehnikat.

## Väärtuste hoidmine mõistlikus vahemikus

Arvutuste arvuliseks stabiliseerimiseks tahame tagada, et kõik närvivõrgu väärtused jääksid mõistlikku suurusjärku, tavaliselt vahemikku [-1..1] või [0..1]. See ei ole kuigi range nõue, kuid ujukomaarvutuste olemuse tõttu ei saa eri suurusjärkudes väärtusi koos täpselt töödelda. Näiteks kui liidame 10<sup>-10</sup> ja 10<sup>10</sup>, saame tõenäoliselt 10<sup>10</sup>, sest väiksem väärtus teisendatakse suuremaga samasse suurusjärku ning nii läheb mantiss kaotsi.

Enamiku aktivatsioonifunktsioonide mittelineaarsus esineb väärtuste [-1..1]ümbruses, mistõttu on mõistlik skaleerida kõik sisendandmed vahemikku [-1..1] või [0..1] .

## Kaalude algväärtustamine

Ideaalis tahame, et väärtused jääksid pärast võrgukihtide läbimist samasse vahemikku. Seetõttu on oluline algväärtustada kaalud nii, et väärtuste jaotus säiliks.

Normaaljaotus **N(0,1)** ei ole hea mõte, sest kui meil on *n* sisendit, oleks väljundi standardhälve *&radic;n*, ning väärtused hüppaksid tõenäoliselt välja vahemikust [0..1] .

Sageli kasutatakse järgmisi algväärtustamismeetodeid:

 * Ühtlane jaotus -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** tagab, et nullkeskmise ja standardhälbega 1 sisendite korral jääb samaks keskmine/ja standardhälve
 * **N(0,&radic;2/(n_in+n_out))** -- nn **Xavieri algväärtustamine** (`glorot`), mis aitab hoida signaale vahemikus nii päri- kui ka tagasilevimise ajal

## Partiinormaliseerimine

Isegi sobiva kaalude algväärtustamise korral võivad kaalud treeningu ajal suvaliselt suureks või väikeseks muutuda ning viia signaalid sobivast vahemikust välja. Signaalid saab sobivasse vahemikku tagasi tuua ühe **normaliseerimistehnika** abil. Neid on mitu (kaalude normaliseerimine, kihtide normaliseerimine), kuid kõige sagedamini kasutatakse partiide normaliseerimist.

Partiinormaliseerimise **mõte** on võtta arvesse kõik minipartii väärtused ja normaliseerida need (ehk lahutada keskmine ja jagada standardhälbega) nende väärtuste põhjal. Seda rakendatakse võrgukihina, mis normaliseerib väärtused pärast kaalude rakendamist, kuid enne aktivatsioonifunktsiooni. Selle tulemusel saavutame tõenäoliselt suurema lõpptäpsuse ja kiirema treeningu.

Siin on [algne artikkel](https://arxiv.org/pdf/1502.03167.pdf) partiinormaliseerimise kohta, [Wikipedia selgitus](https://en.wikipedia.org/wiki/Batch_normalization)ja [hea sissejuhatav blogipostitus](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ning üks [vene keeles](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** on huvitav tehnika, mille puhul eemaldatakse treeningu ajal juhuslikult teatud protsent neuroneid. Ka seda rakendatakse kihina, millel on üks parameeter (— eemaldatavate neuronite protsent, tavaliselt 10–50%), ning treeningu ajal seab see juhuslikud sisendvektori elemendid nulliks, enne kui edastab vektori järgmisele kihile.

Kuigi see võib tunduda kummalise mõttena, saab dropout’i mõju MNIST-i numbriklassifikaatori treeningule näha [`Dropout.ipynb`](Dropout.ipynb) märkmikus. See kiirendab treeningut ja võimaldab saavutada suurema täpsuse väiksema arvu treeninguepohhidega.

Seda mõju saab selgitada mitmel viisil:

 * Seda võib käsitleda juhusliku häiriva tegurina, mis aitab mudelil lokaalsest miinimumist välja pääseda
 * Seda võib käsitleda *kaudse mudelite keskmistamisena*, , sest võib öelda, et dropout’i ajal treenime veidi erinevat mudelit

> *Mõned ütlevad, et kui purjus inimene püüab midagi õppida, jääb see talle järgmisel hommikul paremini meelde kui kainele inimesele, sest mõne tõrkuva neuroniga aju püüab tähendusest paremini aru saamiseks kohaneda. Me pole ise kontrollinud, kas see on tõsi või mitte*

## Ülesobitamise vältimine

Süvaõppe üks väga olulisi aspekte on oskus vältida [ülesobitamist](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Kuigi väga võimsa närvivõrgumudeli kasutamine võib ahvatleda, peaksime mudeli parameetrite arvu alati tasakaalustama treeningnäidete arvuga.

> Veendu, et mõistad varem tutvustatud [ülesobitamise](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) mõistet!

Ülesobitamist saab vältida mitmel viisil:

 * Varajane peatamine -- jälgi pidevalt viga valideerimiskogumis ja peata treening, kui valideerimisviga hakkab suurenema.
 * Kaalude eksplitsiitne kahandamine / Regulaarimine -- suure kaalude absoluutväärtuse eest lisatakse kadufunktsioonile täiendav karistus, mis takistab mudelil väga ebastabiilseid tulemusi andmast
 * Mudelite keskmistamine -- treenitakse mitu mudelit ja seejärel võetakse tulemuste keskmine. See aitab vähendada dispersiooni.
 * Dropout (Kaudne mudelite keskmistamine)

## Optimeerijad / Treeningualgoritmid

Treeningu teine oluline aspekt on hea treeningualgoritmi valimine. Kuigi klassikaline **gradientlaskumine** on mõistlik valik, võib see mõnikord olla liiga aeglane või põhjustada muid probleeme.

Süvaõppes kasutame **stohhastilist gradientlaskumist** ((SGD)), mis on minipartiidele rakendatav gradientlaskumine, kus minipartiid valitakse treeningkogumist juhuslikult. Kaalusid kohandatakse järgmise valemiga:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Inerts

Inertsi kasutava **SGD**, puhul säilitame osa eelmiste sammude gradiendist. See sarnaneb liikumisega, millel on inerts: kui liigume kuhugi ja saame löögi teises suunas, ei muutu meie trajektoor kohe, vaid säilitab osa algsest liikumisest. Siin võtame kasutusele veel ühe vektori v, mis tähistab *kiirust*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Siin näitab parameeter &gamma; kuivõrd võtame inertsi arvesse: &gamma;=0 vastab klassikalisele SGD-le; &gamma;=1 on puhas liikumisvõrrand.

### Adam, Adagrad jne

Kuna igas kihis korrutame signaalid maatriksiga W<sub>i</sub>, siis olenevalt maatriksist ||W<sub>i</sub>||võib gradient kas kahaneda ja nullile läheneda või piiramatult suureneda. See on plahvatavate/ja kaduvate gradientide probleemi olemus.

Üks selle probleemi lahendusi on kasutada võrrandis ainult gradiendi suunda ja jätta absoluutväärtus arvestamata, st

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kus ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Seda algoritmi nimetatakse **Adagradiks**. Sama ideed kasutavad ka teised algoritmid: **RMSProp**, **Adam**

> **Adamit** peetakse paljudes rakendustes väga tõhusaks algoritmiks, nii et kui sa pole kindel, millist kasutada, kasuta Adamit.

### Gradiendi piiramine

Gradiendi piiramine on eeltoodud idee laiendus. Kui ||&nabla;&lagran;|| &le; &theta;, kasutame kaalude optimeerimisel algset gradienti, ja kui ||&nabla;&lagran;|| > &theta; — jagame gradiendi selle normiga. Siin on &theta; parameeter; enamasti võime võtta &theta;=1 või &theta;=10.

### Õpisammu kahandamine

Treeningu edukus sõltub sageli õpisammu parameetrist &eta;. Loogiline on eeldada, et suuremad väärtused &eta; kiirendavad treeningut, mida me tavaliselt treeningu alguses tahame, ning väiksemad väärtused &eta; võimaldavad võrku peenhäälestada. Seega tahame enamikul juhtudel &eta; treeningu jooksul vähendada.

Seda saab teha, korrutades &eta; väärtuse mingi arvuga (nt 0,98) pärast iga treeninguepohhi või kasutades keerukamat **õpisammu ajakava**.

## Erinevad võrguarhitektuurid

Probleemile sobiva võrguarhitektuuri valimine võib olla keeruline. Tavaliselt valime arhitektuuri, mille toimivus on meie konkreetse ülesande puhul tõestatud (või sarnase ülesande puhul). Siin on [hea ülevaade](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) arvutinägemise närvivõrkude arhitektuuridest.

> Oluline on valida arhitektuur, mis on meie treeningnäidete arvu jaoks piisavalt võimekas. Liiga võimsa mudeli valimine võib põhjustada [ülesobitamist](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Teine hea võimalus oleks kasutada arhitektuuri, mis kohandub automaatselt ülesande keerukusega. Mingil määral **ResNeti** arhitektuur ja **Inception** kohanduvad ise. [Lisateavet arvutinägemise arhitektuuride kohta](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->