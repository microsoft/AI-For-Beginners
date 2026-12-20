# Konvolutsioonilised närvivõrgud

Oleme varem näinud, et närvivõrgud saavad piltidega hästi hakkama ning isegi ühekihiline pertseptron suudab MNIST-i andmestiku käsitsi kirjutatud numbreid üsna täpselt ära tunda. MNIST-i andmestik on aga väga eriline: kõik numbrid asuvad pildi keskel, mis muudab ülesande lihtsamaks.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Päriselus tahame objekte pildil ära tunda nende täpsest asukohast sõltumata. Masinnägemine erineb tavalisest klassifitseerimisest, sest kui püüame pildilt kindlat objekti leida, skannime pilti, otsides konkreetseid **mustreid** ja nende kombinatsioone. Näiteks kassi otsides võime esmalt otsida horisontaalseid jooni, millest võivad moodustuda vurrud, ning seejärel võib teatud vurrude kombinatsioon meile öelda, et pildil on tõepoolest kass. Olulised on mustrite suhteline asukoht ja olemasolu, mitte nende täpne asukoht pildil.

Mustrite eraldamiseks kasutame mõistet **konvolutsioonifiltrid**. Nagu teate, kujutatakse pilti 2D-maatriksina või värvisügavusega 3D-tensorina. Filtri rakendamine tähendab, et võtame suhteliselt väikese **filtrituuma** maatriksi ning arvutame algse pildi iga piksli jaoks kaalutud keskmise naaberpunktidega. Seda võib ette kujutada nii, et väike aken liigub üle kogu pildi ja arvutab kõikide pikslite kaalutud keskmise filtrituuma maatriksi kaalude alusel.

![Vertikaalsete servade filter](../../../../../translated_images/et/filter-vert.b7148390ca0bc356.webp) | ![Horisontaalsete servade filter](../../../../../translated_images/et/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Pildi autor Dmitry Soshnikov

Näiteks kui rakendame MNIST-i numbritele 3 × 3 vertikaalsete ja horisontaalsete servade filtreid, saame esile tuua (nt suured väärtused) seal, kus algses pildis on vertikaalsed ja horisontaalsed servad. Seega saab nende kahe filtri abil servi „otsida“. Samamoodi saame kujundada erinevaid filtreid, et otsida muid madala taseme mustreid:

<img src="../../../../../translated_images/et/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Pilt: [Leung-Maliku filtripank](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Kuigi saame filtrid käsitsi kujundada, et teatud mustreid eraldada, võime kujundada võrgu ka nii, et see õpib mustrid automaatselt ära. See on üks CNN-i peamisi ideid.

## CNN-i põhiideed

CNN-ide töö põhineb järgmistel olulistel ideedel:

* Konvolutsioonifiltrid suudavad mustreid eraldada
* Saame kujundada võrgu nii, et filtreid õpitakse automaatselt
* Saame sama lähenemisviisi kasutada mustrite leidmiseks kõrgtaseme tunnustes, mitte ainult algses pildis. Seega toimub CNN-is tunnuste eraldamine tunnuste hierarhia alusel: alustatakse madala taseme pikslikombinatsioonidest ja liigutakse pildi osade kõrgema taseme kombinatsioonideni.

![Hierarhiline tunnuste eraldamine](../../../../../translated_images/et/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Pilt: [Hislop-Lynchi artiklist](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), mis põhineb [nende uurimistööl](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Harjutused: konvolutsioonilised närvivõrgud

Jätkame konvolutsiooniliste närvivõrkude töö ja õpitavate filtrite loomise uurimist, läbides vastavad märkmikud:

* [Konvolutsioonilised närvivõrgud – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolutsioonilised närvivõrgud – TensorFlow](ConvNetsTF.ipynb)

## Püramiidarhitektuur

Enamik pilditöötluses kasutatavaid CNN-e järgib nn püramiidarhitektuuri. Esimeses algsetele piltidele rakendatavas konvolutsioonikihis on tavaliselt suhteliselt vähe filtreid (8-16), mis vastavad erinevatele pikslikombinatsioonidele, näiteks horisontaalsetele/vertikaalsetele joonejupikombinatsioonidele. Järgmisel tasemel vähendame võrgu ruumilist mõõdet ja suurendame filtrite arvu, mis võimaldab lihtsate tunnuste rohkem võimalikke kombinatsioone. Iga kihiga lõpliku klassifikaatori poole liikudes pildi ruumilised mõõtmed vähenevad ja filtrite arv suureneb.

Vaatame näiteks VGG-16 arhitektuuri. See võrk saavutas 2014. aastal ImageNeti top-5 klassifitseerimisel 92,7% täpsuse:

![ImageNeti kihid](../../../../../translated_images/et/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNeti püramiid](../../../../../translated_images/et/vgg-16-arch.64ff2137f50dd49f.webp)

> Pilt: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Tuntuimad CNN-arhitektuurid

[Jätka tutvumist tuntuimate CNN-arhitektuuridega](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->