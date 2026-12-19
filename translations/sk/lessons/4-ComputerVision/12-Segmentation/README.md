# Segmentácia

O detekcii objektov, ktorá nám umožňuje lokalizovať objekty na obrázku predikciou ich *ohraničujúcich rámčekov*. Už sme sa naučili, že pri niektorých úlohách nepotrebujeme iba ohraničujúce rámčeky, ale aj presnejšiu lokalizáciu objektov. Táto úloha sa nazýva  **segmentácia**.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentáciu možno chápať ako **klasifikáciu pixelov**, zatiaľ čo pri **každom** pixeli obrázka musíme predikovať jeho triedu (*pozadie* ktoré je jednou z tried). Existujú dva hlavné algoritmy segmentácie:

* **Sémantická segmentácia** určuje iba triedu pixelu a nerozlišuje medzi rôznymi objektmi tej istej triedy
* **Inštančná segmentácia** rozdeľuje triedy na jednotlivé inštancie.

Pri inštančnej segmentácii sú tieto ovce rôznymi objektmi, no pri sémantickej segmentácii sú všetky ovce zastúpené jednou triedou.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/sk/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Obrázok z [tohto blogového príspevku](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Existujú rôzne neurónové architektúry na segmentáciu, ale všetky majú rovnakú štruktúru. V istom zmysle sa podobajú autokóderu, o ktorom ste sa už učili, no naším cieľom nie je rozložiť pôvodný obrázok, ale vytvoriť **masku**. Sieť na segmentáciu teda pozostáva z týchto častí:

* **Kóder** extrahuje príznaky zo vstupného obrázka
* **Dekóder** transformuje tieto príznaky na **obrázok masky**, s rovnakou veľkosťou a počtom kanálov zodpovedajúcim počtu tried.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/sk/segm.92442f2cb42ff4fa.webp" width="80%">

> Obrázok z [tejto publikácie](https://arxiv.org/pdf/2001.05566.pdf)

Osobitne by sme mali spomenúť stratovú funkciu používanú pri segmentácii. Pri klasických autokóderoch potrebujeme merať podobnosť medzi dvoma obrázkami a môžeme na to použiť strednú kvadratickú chybu (MSE) . Pri segmentácii každý pixel cieľového obrázka masky predstavuje číslo triedy (zakódované one-hot pozdĺž tretej dimenzie), preto musíme použiť stratové funkcie určené na klasifikáciu – krížovú entropiu spriemerovanú cez všetky pixely. Ak je maska binárna, používa sa **binárna krížová entropia** (BCE) .

> ✅ One-hot kódovanie je spôsob, ako zakódovať označenie triedy do vektora, ktorého dĺžka sa rovná počtu tried. Pozrite si [tento článok](https://datagy.io/sklearn-one-hot-encode/) o tejto technike.

## Segmentácia v medicínskom zobrazovaní

V tejto lekcii si ukážeme segmentáciu v praxi tak, že natrénujeme sieť na rozpoznávanie ľudských névov (známych aj ako materské znamienka) na medicínskych snímkach. Zdrojom obrázkov je dermoskopická databáza snímok PH², opísaná v práci [Mendonçu a kol. z roku 2013](https://doi.org/10.1109/EMBC.2013.6610779). Odkaz na predchádzajúci archív už nie je dostupný a aktuálne autorizované stiahnutie ani jeho podmienky neboli overené. Pred pokračovaním si pozrite poznámku k nastaveniu dátovej množiny v jednom z notebookov. Táto dátová množina obsahuje 200 obrázkov troch tried: typický névus, atypický névus a melanóm. Ku všetkým obrázkom patrí aj zodpovedajúca **maska** ktorá ohraničuje névus.

> ✅ Táto technika je obzvlášť vhodná pre tento typ medicínskeho zobrazovania, no aké ďalšie praktické využitia by ste si vedeli predstaviť?

<img alt="navi" src="../../../../../translated_images/sk/navi.2f20b727910110ea.webp"/>

> Obrázok z databázy PH<sup>2</sup> Databáza

Natrénujeme model na segmentáciu ľubovoľného névu od jeho pozadia.

## ✍️ Cvičenia: sémantická segmentácia

Otvorte nižšie uvedené notebooky a spoznajte rôzne architektúry sémantickej segmentácie, precvičte si prácu s nimi a pozrite sa, ako fungujú v praxi.

* [Sémantická segmentácia v PyTorch](SemanticSegmentationPytorch.ipynb)
* [Sémantická segmentácia v TensorFlow](SemanticSegmentationTF.ipynb)

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Zhrnutie

Segmentácia je veľmi účinná technika klasifikácie obrázkov, ktorá ide ďalej než ohraničujúce rámčeky a umožňuje klasifikáciu na úrovni pixelov. Používa sa okrem iného v medicínskom zobrazovaní.

## 🚀 Výzva

Segmentácia tela je len jednou z bežných úloh, ktoré môžeme vykonávať na obrázkoch ľudí. Medzi ďalšie dôležité úlohy patria **detekcia kostry** a **detekcia pózy**. Vyskúšajte [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) knižnicu a zistite, ako možno využiť detekciu pózy.

## Opakovanie a samoštúdium

Tento [článok na Wikipédii](https://wikipedia.org/wiki/Image_segmentation) ponúka dobrý prehľad rôznych využití tejto techniky. Samostatne sa dozviete viac o podoblastiach inštančnej segmentácie a panoramatickej segmentácie v tejto oblasti výskumu.

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení vyskúšajte **segmentáciu ľudského tela** pomocou [dátovej množiny Segmentation Full Body MADS](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) z Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->