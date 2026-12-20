# Generatiivsed võistlevad võrgud

Eelmises jaotises õppisime tundma **generatiivseid mudeleid**: ehk mudeleid, mis suudavad luua uusi pilte, mis sarnanevad treeningandmestikus olevatega. VAE oli hea näide generatiivsest mudelist.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Kui aga proovime VAE abil luua midagi tõeliselt tähendusrikast, näiteks mõistliku eraldusvõimega maali, näeme, et treening ei koondu hästi. Selle kasutusjuhtumi jaoks tuleks meil õppida tundma teist, spetsiaalselt generatiivsete mudelite jaoks mõeldud arhitektuuri – **generatiivseid võistlevaid võrke**, ehk GAN-e.

GAN-i põhiidee on kasutada kahte närvivõrku, mida treenitakse teineteise vastu võistlema:

<img src="../../../../../translated_images/et/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Väike sõnavaravihje:
> * **Generaator** on võrk, mis võtab sisendiks juhusliku vektori ja loob selle põhjal pildi
> * **Diskriminaator** on võrk, mis võtab sisendiks pildi ja peab otsustama, kas see on päris pilt (treeningandmestikust)või on selle loonud generaator. Sisuliselt on see pildiklassifikaator.

### Diskriminaator

Diskriminaatori arhitektuur ei erine tavalisest pildiklassifikatsioonivõrgust. Lihtsaimal juhul võib see olla täielikult ühendatud klassifikaator, kuid tõenäolisemalt kasutatakse [konvolutsioonvõrku](../07-ConvNets/README.md).

> ✅ Konvolutsioonvõrkudel põhinevat GAN-i nimetatakse [DCGAN-iks](https://arxiv.org/pdf/1511.06434.pdf)

CNN-diskriminaator koosneb järgmistest kihtidest: mitu konvolutsiooni- ja koondamiskihti (väheneva ruumilise suurusega) ning üks või mitu täielikult ühendatud kihti „tunnusvektori” saamiseks ja lõpuks binaarne klassifikaator.

> ✅ „Koondamine” tähendab siin tehnikat, mis vähendab pildi suurust. „Koondamiskihid vähendavad andmete mõõtmeid, ühendades ühe kihi neuronikogumite väljundid järgmise kihi üheks neuroniks.” – [allikas](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generaator

Generaator on pisut keerukam. Seda võib käsitleda ümberpööratud diskriminaatorina. Alustades latentvektorist (tunnusvektori asemel), kasutab see täielikult ühendatud kihti, et teisendada see vajalikku suurusse/ja kujusse, millele järgnevad dekonvolutsioonid ja suurendamine. See sarnaneb *dekoodri* osaga [automaatkodeerijast](../09-Autoencoders/README.md).

> ✅ Kuna konvolutsioonikiht on realiseeritud lineaarfiltrina, mis liigub üle pildi, sarnaneb dekonvolutsioon sisuliselt konvolutsiooniga ning seda saab rakendada sama kihi loogika abil.

<img src="../../../../../translated_images/et/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

### GAN-i treenimine

GAN-e nimetatakse **võistlevateks** sest generaatori ja diskriminaatori vahel käib pidev võistlus. Selle käigus paranevad nii generaator kui ka diskriminaator ning võrk õpib looma järjest paremaid pilte.

Treenimine toimub kahes etapis:

* **Diskriminaatori treenimine**. See ülesanne on üsna lihtne: genereerime generaatoriga pildipaki ja märgendame need 0-ga, mis tähistab võltspilti, ning võtame sisendandmestikust pildipaki (märgendiga 1, mis tähistab päris pilti). Saame *diskriminaatori kao*, ja teeme tagasiarvutuse.
* **Generaatori treenimine**. See on pisut keerukam, sest me ei tea generaatori oodatavat väljundit otse. Võtame kogu GAN-võrgu, mis koosneb generaatorist ja sellele järgnevast diskriminaatorist, anname sellele sisendiks mõned juhuslikud vektorid ning eeldame, et tulemuseks on 1 (mis vastab pärispiltidele). Seejärel külmutame diskriminaatori parameetrid (sest me ei taha seda selles etapis treenida)ja teeme tagasiarvutuse.

Selle protsessi käigus ei vähene märkimisväärselt ei generaatori ega diskriminaatori kadu. Ideaaljuhul peaksid need võnkuma, mis näitab, et mõlema võrgu jõudlus paraneb.

## ✍️ Harjutused: GAN-id

* [GAN-i märkmik TensorFlow's/Keras](GANTF.ipynb)
* [GAN-i märkmik PyTorchis](GANPyTorch.ipynb)

### GAN-i treenimise probleemid

GAN-e on teadaolevalt eriti keeruline treenida. Siin on mõned probleemid:

* **Režiimi kollaps**. Generaator toodab kitsa valiku pilte, mis suudavad diskriminaatorit petta, selle asemel et kajastada treeningandmete mitmekesisust.
* **Hüperparameetrite tundlikkus**. Sageli võib näha, et GAN ei koondu üldse, kuni õppemäära järsk vähendamine viib lõpuks koondumiseni.
* Generaatori ja diskriminaatori vahelise **tasakaalu** hoidmine. Paljudel juhtudel võib diskriminaatori kadu üsna kiiresti nullini langeda, mistõttu generaator ei saa enam edasi treenida. Selle vältimiseks võime proovida määrata generaatorile ja diskriminaatorile erinevad õppemäärad või jätta diskriminaatori treenimise vahele, kui kadu on juba liiga väike.
* Kõrge **eraldusvõimega**. treenimine. Nagu automaatkodeerijate puhul, põhjustab seda probleemi liiga paljude konvolutsioonivõrgu kihtide rekonstrueerimine, mis tekitab artefakte. Tavaliselt lahendatakse see nn **progressiivse kasvatamisega**, kus esmalt treenitakse mõnda kihti madala eraldusvõimega piltidel ning seejärel „avatakse” või lisatakse kihte. Teine lahendus on lisada kihtide vahele täiendavaid ühendusi ja treenida korraga mitut eraldusvõimet – täpsemalt vaata seda [Multi-Scale Gradient GANs artiklit](https://arxiv.org/abs/1903.06048) .

## Stiiliülekanne

GAN-id on suurepärane viis kunstiliste piltide loomiseks. Veel üks huvitav tehnika on nn **stiiliülekanne**, , mille käigus võetakse üks **sisupilt**, ja joonistatakse see ümber teises stiilis, rakendades filtreid **stiilipildilt**. 

See toimib järgmiselt:
* Alustame juhusliku müraga pildist (või sisupildist, kuid põhimõtte mõistmiseks on lihtsam alustada juhuslikust mürast)
* Meie eesmärk on luua pilt, mis sarnaneks nii sisupildi kui ka stiilipildiga. Seda määravad kaks kaofunktsiooni:
   - **Sisukadu** arvutatakse CNN-i kihtide põhjal eraldatud tunnuste järgi, võrreldes praegust pilti sisupildiga
   - **Stiilikadu** arvutatakse nutikal viisil, kasutades Grammi maatrikseid, võrreldes praegust pilti stiilipildiga (lisateavet leiad [näidismärkmikust](StyleTransfer.ipynb))
* Pildi silumiseks ja müra eemaldamiseks lisame ka **variatsioonikao**, mis arvutab naaberpikslite vahelise keskmise kauguse
* Peamine optimeerimistsükkel kohandab praegust pilti gradiendi languse abil (või mõne muu optimeerimisalgoritmiga) et minimeerida kogukadu, mis on kõigi kolme kao kaalutud summa. 

## ✍️ Näide: [stiiliülekanne](StyleTransfer.ipynb)

## Tänapäevane suund: majutatud pildimudelid

Tänapäeval põhinevad paljud pildigeneraatorid ja -redaktorid GAN-ide asemel difusioonimudelitel. Difusioonimudel alustab juhuslikust mürast ja eemaldab seda järk-järgult tekstilise viiba juhendamisel. Kui soovid proovida sellist majutatud mudelit, siis valikuline [MAI pildimudelite labor](../X1-MAIVision/README.md) näitab, kuidas pilte luua ja redigeerida. Selle kasutamiseks on vaja Azure'i kontot, iga pilt maksab ning seda katsetati 2026-12-11 otse ühe mudeliga. See ei asenda seda õppetundi: siin saad teada, kuidas generaator ja diskriminaator teineteise vastu võisteldes treenivad.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Kokkuvõte

Selles õppetunnis õppisid tundma GAN-e ja nende treenimist. Samuti said teada, milliste eriliste probleemidega seda tüüpi närvivõrk võib kokku puutuda ning millised strateegiad aitavad neid ületada.

## 🚀 Väljakutse

Läbi [stiiliülekande märkmik](StyleTransfer.ipynb) oma piltidega.

## Kordamine ja iseseisev õpe

Lisateavet GAN-ide kohta leiad järgmistest materjalidest:

* Marco Pasini, [10 õppetundi, mille õppisin GAN-e ühe aasta jooksul treenides](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), tegelik *de facto* GAN-arhitektuur, mida tasub kaaluda
* [Generatiivse kunsti loomine GAN-ide abil Azure ML-is](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Ülesanne

Vaata uuesti läbi üks kahest selle õppetunniga seotud märkmikust ja treeni GAN-i oma piltidel uuesti. Mida suudad luua?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->