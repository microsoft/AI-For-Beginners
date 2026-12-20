# Segmentacija

Pred tem smo spoznali zaznavanje predmetov, ki nam omogoča, da v sliki določimo položaj predmetov s predvidevanjem njihovih *omejitvenih okvirjev*. Vendar pri nekaterih nalogah ne potrebujemo le omejitvenih okvirjev, temveč tudi natančnejšo lokalizacijo predmetov. Ta naloga se imenuje  **segmentacija**.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentacijo lahko razumemo kot **klasifikacijo slikovnih pik**, medtem ko moramo za **vsako** slikovno piko napovedati njen razred (*ozadje* je eden od razredov). Obstajata dva glavna algoritma segmentacije:

* **Semantična segmentacija** določi le razred slikovne pike in ne razlikuje med različnimi predmeti istega razreda
* **Segmentacija primerkov** razdeli razrede na različne primerke.

Pri segmentaciji primerkov so te ovce različni predmeti, pri semantični segmentaciji pa so vse ovce predstavljene z enim razredom.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/sl/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Slika iz [te objave na blogu](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Za segmentacijo obstajajo različne nevronske arhitekture, vendar imajo vse enako zgradbo. Nekoliko spominja na avtokodirnik, o katerem ste se učili že prej, le da namesto razčlenjevanja izvirne slike želimo razčleniti **masko**. Segmentacijska mreža ima torej naslednje dele:

* **Kodirnik** iz vhodne slike pridobiva značilke
* **Dekodirnik** te značilke pretvori v **masko slike**, enake velikosti in s številom kanalov, ki ustreza številu razredov.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/sl/segm.92442f2cb42ff4fa.webp" width="80%">

> Slika iz [te publikacije](https://arxiv.org/pdf/2001.05566.pdf)

Posebej velja omeniti funkcijo izgube, ki se uporablja pri segmentaciji. Pri uporabi klasičnih avtokodirnikov moramo izmeriti podobnost med dvema slikama, za kar lahko uporabimo povprečno kvadratno napako (MSE) . Pri segmentaciji vsaka slikovna pika v ciljni maski predstavlja številko razreda, (kodirano z enolično predstavitvijo po tretji dimenziji), zato moramo uporabiti funkcije izgube, značilne za klasifikacijo – izgubo s križno entropijo, izračunano kot povprečje po vseh slikovnih pikah. Če je maska binarna, uporabimo **binarno izgubo s križno entropijo** (BCE) .

> ✅ Kodiranje z enolično predstavitvijo je način kodiranja oznake razreda v vektor, katerega dolžina je enaka številu razredov. Oglejte si [ta članek](https://datagy.io/sklearn-one-hot-encode/) o tej tehniki.

## Segmentacija za medicinsko slikanje

V tej lekciji si bomo ogledali segmentacijo v praksi, tako da bomo mrežo naučili prepoznavati človeške nevuse (znane tudi kot znamenja) na medicinskih slikah. Vir slik je dermoskopska zbirka slik PH², opisana v članku [Mendonçe in sodelavcev iz leta 2013](https://doi.org/10.1109/EMBC.2013.6610779). Povezava do prejšnjega arhiva ni več na voljo, trenutno pa nismo preverili pooblaščenega prenosa in pogojev uporabe. Pred nadaljevanjem si oglejte opombo o pripravi nabora podatkov v enem od zvezkov. Ta nabor podatkov vsebuje 200 slik treh razredov: tipični nevus, atipični nevus in melanom. Vse slike vsebujejo tudi ustrezno **masko** ki označuje obris nevusa.

> ✅ Ta tehnika je še posebej primerna za tovrstno medicinsko slikanje, toda katere druge uporabe v resničnem svetu si lahko zamislite?

<img alt="navi" src="../../../../../translated_images/sl/navi.2f20b727910110ea.webp"/>

> Slika iz zbirke PH<sup>2</sup> Database

Model bomo naučili segmentirati poljuben nevus od njegovega ozadja.

## ✍️ Vaje: semantična segmentacija

Odprite spodnje zvezke, da spoznate različne arhitekture za semantično segmentacijo, vadite njihovo uporabo in si ogledate, kako delujejo.

* [Semantična segmentacija s Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantična segmentacija s TensorFlow](SemanticSegmentationTF.ipynb)

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Zaključek

Segmentacija je zelo zmogljiva tehnika klasifikacije slik, ki presega omejitvene okvirje in omogoča klasifikacijo na ravni slikovnih pik. Uporablja se med drugim tudi pri medicinskem slikanju.

## 🚀 Izziv

Segmentacija telesa je ena od pogostih nalog, ki jih lahko izvajamo na slikah ljudi. Med drugimi pomembnimi nalogami sta **zaznavanje okostja** in **zaznavanje poze**. Preizkusite [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) in si oglejte, kako lahko knjižnico uporabite za zaznavanje poze.

## Ponovitev in samostojno učenje

Ta [članek na Wikipediji](https://wikipedia.org/wiki/Image_segmentation) ponuja dober pregled različnih uporab te tehnike. Samostojno se naučite več o podpodročjih segmentacije primerkov in panoptične segmentacije na tem raziskovalnem področju.

## [Naloga](lab/README.md)

V tej laboratorijski vaji preizkusite **segmentacijo človeškega telesa** z uporabo nabora podatkov [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) s platforme Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->