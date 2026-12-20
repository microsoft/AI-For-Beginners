# Tuntud CNN-arhitektuurid

### VGG-16

VGG-16 on võrk, mis saavutas 2014. aastal ImageNeti top-5 klassifitseerimises 92,7% täpsuse. Selle kihtide struktuur on järgmine:

![ImageNeti kihid](../../../../../translated_images/et/vgg-16-arch1.d901a5583b3a51ba.webp)

Nagu näete, järgib VGG traditsioonilist püramiidarhitektuuri, mis koosneb järjestikustest konvolutsiooni- ja koonduskihtidest.

![ImageNeti püramiid](../../../../../translated_images/et/vgg-16-arch.64ff2137f50dd49f.webp)

> Pilt pärineb [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet on Microsoft Researchi 2015. aastal välja pakutud mudelite perekond. ResNeti peamine idee on kasutada **jääkplokke**:

<img src="../../../../../translated_images/et/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Pilt pärineb [sellest artiklist](https://arxiv.org/pdf/1512.03385.pdf)

Identiteetset otseühendust kasutatakse selleks, et meie kiht ennustaks **erinevust** eelmise kihi tulemuse ja jääkploki väljundi vahel – sellest ka nimi *jääk*. Neid plokke on palju lihtsam treenida ning paljusid selliseid plokke üksteise otsa ladudes saab luua väga sügavaid võrke (levinumad variandid on ResNet-50, ResNet-101 ja ResNet-152, kus number näitab kihtide arvu).

Seda võrku võib vaadelda ka nii, et see suudab kohandada oma keerukust andmestikule. Võrgu treenimise alguses on kaalude väärtused väikesed ja suurem osa signaalist liigub läbi identiteetsete otseühenduskihtide. Treeningu edenedes ja kaalude suurenedes kasvab võrgu parameetrite tähtsus ning võrk kohandub vajaliku esitusvõimega, et treeningpilte õigesti klassifitseerida.

### Google Inception

Google Inceptioni arhitektuur viib selle idee sammu võrra edasi ja kujundab iga võrgukihi mitme erineva raja kombinatsioonina:

<img src="../../../../../translated_images/et/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Pilt pärineb [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Siin tuleb rõhutada 1x1 konvolutsioonide rolli, sest esmapilgul ei tundu need mõistlikud. Miks peaksime pilti 1x1 filtriga töötlema? Kuid tuleb meeles pidada, et konvolutsioonifiltrid töötlevad ka mitut sügavuskanalit (algselt RGB-värve, järgnevates kihtides aga eri filtrite kanaleid)ning 1x1 konvolutsiooni kasutatakse nende sisendkanalite omavaheliseks segamiseks erinevate treenitavate kaalude abil. Seda võib vaadelda ka alladiskreetimisena (koondamise) abil kanalite mõõtmes.

Siin on [hea blogipostitus](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) sel teemal ja [algne artikkel](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet on väiksema mahuga mudelite perekond, mis sobib mobiilseadmetele. Kasutage neid siis, kui ressursse napib ja olete valmis loobuma väikesest osast täpsusest. Nende peamine idee on niinimetatud **sügavusepõhine eraldatav konvolutsioon**, mis võimaldab konvolutsioonifiltreid esitada ruumiliste konvolutsioonide ja sügavuskanaleid läbiva 1x1 konvolutsiooni kombinatsioonina. See vähendab märkimisväärselt parameetrite arvu, muutes võrgu väiksemaks ja hõlpsamini treenitavaks ka väiksema andmehulgaga.

Siin on [hea blogipostitus MobileNeti kohta](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Kokkuvõte

Selles õppetükis õppisite arvutinägemise närvivõrkude peamist ideed – konvolutsioonvõrke. Tegelikkuses kasutatavad arhitektuurid, millel põhinevad piltide klassifitseerimise, objektide tuvastamise ja isegi piltide genereerimise võrgud, kasutavad kõik CNN-e, kuid neil on lihtsalt rohkem kihte ja mõned täiendavad treeningvõtted.

## 🚀 Väljakutse

Kaasasolevate märkmike lõpus on juhised, kuidas saavutada suuremat täpsust. Katsetage, kas teil õnnestub täpsust parandada.

## [Loengu järeltest](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Kordamine ja iseseisev õpe

Kuigi CNN-e kasutatakse kõige sagedamini arvutinägemise ülesannetes, sobivad need üldiselt hästi fikseeritud suurusega mustrite eraldamiseks. Näiteks helide puhul võime soovida CNN-ide abil otsida helisignaalist kindlaid mustreid – sel juhul oleksid filtrid ühemõõtmelised (ja seda CNN-i nimetataks 1D-CNN-iks). Mõnikord kasutatakse mitmemõõtmelises ruumis tunnuste eraldamiseks ka 3D-CNN-e, näiteks videos toimuvate kindlate sündmuste tuvastamiseks – CNN suudab tabada tunnuste muutumise mustreid ajas. Korrake õpitut ja uurige iseseisvalt teisi ülesandeid, mille jaoks CNN-e kasutada saab.

## [Kodutöö](lab/README.md)

Selles praktikumis tuleb teil klassifitseerida eri kassi- ja koeratõuge. Need pildid on MNISTi andmestiku omadest keerukamad ja suurema mõõtmega ning klasse on rohkem kui 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->