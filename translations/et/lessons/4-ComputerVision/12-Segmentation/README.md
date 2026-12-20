# Segmenteerimine

Oleme varem õppinud objektituvastuse kohta, mis võimaldab meil pildil objekte lokaliseerida, ennustades nende *piirdekarpe*. Mõne ülesande puhul ei piisa aga ainult piirdekarpidest, vaid vajame objektide täpsemat lokaliseerimist. Seda ülesannet nimetatakse  **segmenteerimiseks**.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmenteerimist võib käsitleda kui **pikslite klassifitseerimist**, samas kui **iga** pildi piksli jaoks tuleb ennustada selle klass (*taust* on üks võimalikest klassidest). Peamisi segmenteerimisalgoritme on kaks:

* **Semantiline segmenteerimine** näitab ainult piksli klassi ega erista sama klassi eri objekte
* **Objektipõhine segmenteerimine** jagab klassid eri objektideks.

Näiteks on need lambad objektipõhise segmenteerimise korral erinevad objektid, semantilise segmenteerimise puhul esitatakse kõik lambad aga ühe klassina.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/et/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Pilt pärineb [sellest blogipostitusest](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Segmenteerimiseks on erinevaid närvivõrguarhitektuure, kuid neil kõigil on sama struktuur. Mõnes mõttes sarnaneb see varem õpitud autokodeerijaga, kuid algse pildi lahtivõtmise asemel on meie eesmärk teisendada **mask**. Seega koosneb segmenteerimisvõrk järgmistest osadest:

* **Kodeerija** eraldab sisendpildist tunnused
* **Dekooder** teisendab need tunnused **maskipildiks**, mille suurus on sama ning kanalite arv vastab klasside arvule.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/et/segm.92442f2cb42ff4fa.webp" width="80%">

> Pilt pärineb [sellest publikatsioonist](https://arxiv.org/pdf/2001.05566.pdf)

Eraldi tuleb mainida segmenteerimisel kasutatavat kadufunktsiooni. Klassikaliste autokodeerijate puhul peame mõõtma kahe pildi sarnasust ja selleks saame kasutada keskmist ruutviga (MSE) . Segmenteerimisel tähistab sihtmaski iga piksel klassi numbrit, mis on kodeeritud (ühekuumkodeeringuga kolmandas mõõtmes), seega tuleb kasutada klassifitseerimiseks mõeldud kadufunktsioone – ristentroopiakadu, mida arvutatakse kõigi pikslite keskmisena. Binaarse maski korral kasutatakse **binaarset ristentroopiakadu** (BCE) .

> ✅ One-hot-kodeering on viis klassisildi kodeerimiseks vektorina, mille pikkus võrdub klasside arvuga. Vaadake [seda artiklit](https://datagy.io/sklearn-one-hot-encode/) selle tehnika kohta.

## Segmenteerimine meditsiinilises pildinduses

Selles õppetunnis näeme segmenteerimist praktikas, treenides võrku inimese neevuste tuvastamiseks (ehk sünnimärkide) meditsiinilistel piltidel. Pildi allikas on PH² dermoskoopiliste piltide andmebaas, mida kirjeldatakse [Mendonça ja kolleegide 2013. aasta artiklis](https://doi.org/10.1109/EMBC.2013.6610779). Eelmine arhiivilink ei ole enam saadaval ning kehtiva volitatud allalaadimise ja selle tingimuste kohta pole teavet kontrollitud. Enne jätkamist vaadake mõlema märkmiku andmestiku seadistamise märkust. Andmestik sisaldab 200 pilti kolmest klassist: tüüpiline neevus, atüüpiline neevus ja melanoom. Kõigil piltidel on ka vastav **mask** mis piiritleb neevuse.

> ✅ See tehnika sobib seda tüüpi meditsiinilise pildinduse jaoks eriti hästi, aga milliseid muid praktilisi rakendusi oskate ette kujutada?

<img alt="navi" src="../../../../../translated_images/et/navi.2f20b727910110ea.webp"/>

> Pilt pärineb PH<sup>2</sup> andmebaasist

Treenime mudeli eraldama mis tahes neevuse taustast.

## ✍️ Harjutused: semantiline segmenteerimine

Avage allolevad märkmikud, et tutvuda erinevate semantilise segmenteerimise arhitektuuridega, harjutada nende kasutamist ja näha neid praktikas.

* [Semantiline segmenteerimine Pytorchiga](SemanticSegmentationPytorch.ipynb)
* [Semantiline segmenteerimine TensorFlow’ga](SemanticSegmentationTF.ipynb)

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Kokkuvõte

Segmenteerimine on väga võimas piltide klassifitseerimise tehnika, mis läheb piirdekarpidest kaugemale ja võimaldab klassifitseerida piksleid. Seda kasutatakse muu hulgas meditsiinilises pildinduses.

## 🚀 Väljakutse

Keha segmenteerimine on üks tavapäraseid ülesandeid, mida saab teha inimestest tehtud piltidega. Teiste oluliste ülesannete hulka kuuluvad **skeleti tuvastamine** ja **poosi tuvastamine**. Proovige [OpenPose’i](https://github.com/CMU-Perceptual-Computing-Lab/openpose) teeki, et näha, kuidas poosi tuvastamist saab kasutada.

## Kordamine ja iseseisev õppimine

See [Wikipedia artikkel](https://wikipedia.org/wiki/Image_segmentation) annab hea ülevaate selle tehnika eri rakendustest. Uurige iseseisvalt selle valdkonna objektipõhise segmenteerimise ja panoptilise segmenteerimise alamvaldkondi.

## [Ülesanne](lab/README.md)

Selles praktikumis proovige **inimkeha segmenteerimist** kasutades [Segmentation Full Body MADS Dataseti](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) Kaggle’ist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->