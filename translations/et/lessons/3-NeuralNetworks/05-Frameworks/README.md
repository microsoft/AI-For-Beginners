# Närvivõrkude raamistikud

Nagu juba õppisime, peame närvivõrkude tõhusaks treenimiseks tegema kahte asja:

* Tegema tensoritega arvutusi, näiteks neid korrutama ja liitma ning arvutama funktsioonide, nagu sigmoid või softmax, väärtusi
* Arvutama kõigi avaldiste gradiendid, et saaksime kasutada gradiendi laskumise optimeerimist

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Kuigi `numpy` teek suudab teha esimese osa, vajame gradientide arvutamiseks mingit mehhanismi. Meie [raamistikus](../04-OwnFramework/OwnFramework.ipynb) , mille töötasime välja eelmises jaotises, pidime kõik tuletisfunktsioonid käsitsi programmeerima meetodisse, mis teeb tagasilevi. Ideaalis peaks raamistik võimaldama arvutada gradienti `backward` meetodis, mis teeb tagasilevi. Ideaalis peaks raamistik võimaldama arvutada gradienti *mis tahes avaldisest* , mida saame määratleda.

Teine oluline asi on võimalus teha arvutusi GPU-l või mõnel muul spetsiaalsel arvutusseadmel, näiteks [TPU-l](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Sügavate närvivõrkude treenimine nõuab *palju* arvutusi ning nende paralleelimine GPU-del on väga oluline.

> ✅ **Paralleelima** arvutust tähendab sõltumatute osade üheaegset arvutamist, näiteks GPU paljudes töötlusüksustes või mitmes seadmes.

Kaks laialt kasutatavat närvivõrkude raamistikku on [TensorFlow](https://www.tensorflow.org/) ja [PyTorch](https://pytorch.org/). Mõlemad pakuvad tensoriteheteid ja automaatset diferentseerimist. [Keras](https://keras.io/keras_3/) pakub kõrgema taseme mudeleid koostavaid ja treenivaid API-sid; Keras 3 saab kasutada taustana TensorFlow'd, PyTorchi või JAX-i. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) pakub PyTorchi jaoks kõrgema taseme treeningutööriistu.

Madala taseme API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Kõrge taseme API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 saab töötada ka PyTorchi või JAX-iga, seega näitab see tabel tavapärast kombinatsiooni, mitte ainsat võimalikku varianti.

**Mõlema raamistiku madala taseme API-d** võimaldavad luua niinimetatud **arvutusgraafe**. See graaf määrab, kuidas arvutada väljundit (tavaliselt kadufunktsiooni) antud sisendparameetrite korral; arvutuse saab teha GPU-l, kui see on saadaval. Arvutusgraafi diferentseerimiseks ja gradientide arvutamiseks on olemas funktsioonid, mida saab seejärel kasutada mudeli parameetrite optimeerimiseks.

**Kõrge taseme API-d** muudavad närvivõrkude loomise ja treenimise lihtsamaks. Lihtne mudel võib koosneda kihtide jadast, keerukamatel mudelitel võivad aga olla harud või jagatud kihid. Keras pakub `fit` meetodit; teised teegid võivad treeninguliidese korraldada teisiti.

Kõrge taseme API võimaldab kiiresti luua tavapäraseid närvivõrke, muretsemata paljude üksikasjade pärast. Samal ajal annab madala taseme API treeninguprotsessi üle palju suurema kontrolli ning seetõttu kasutatakse seda teadustöös sageli, kui tegeletakse uute närvivõrkude arhitektuuridega.

Oluline on ka mõista, et mõlemat API-t saab kasutada koos. Näiteks saab madala taseme API abil luua oma võrgukihi arhitektuuri ja kasutada seda seejärel suuremas võrgus, mis on loodud ning treenitud kõrge taseme API-ga. Või saab kõrge taseme API abil määratleda võrgu kihtide jadana ning seejärel kasutada optimeerimiseks enda madala taseme treeningutsüklit. Mõlemad API-d põhinevad samadel põhimõistetel ja on loodud nii, et need töötaksid hästi koos.

## Õppimine

Sellel kursusel pakume suurema osa õppematerjalist nii PyTorchi kui ka TensorFlow jaoks. Võid valida endale sobiva raamistiku ja läbida ainult vastavad märkmikud. Kui sa pole kindel, millist raamistikku valida, loe internetist arutelusid teemal **PyTorch või TensorFlow**. Parema ülevaate saamiseks võid tutvuda ka mõlema raamistikuga.

Võimaluse korral kasutame lihtsuse huvides kõrge taseme API-sid. Peame siiski oluliseks mõista, kuidas närvivõrgud algusest peale töötavad, seega alustame madala taseme API ja tensoritega. Kui aga soovid kiiresti alustada ega taha nende üksikasjade õppimisele palju aega kulutada, võid need vahele jätta ja minna otse kõrge taseme API märkmike juurde.

## ✍️ Harjutused: raamistikud

Jätka õppimist järgmistes märkmikes:

Madala taseme API | [TensorFlow+Keras märkmik](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Kõrge taseme API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Kui oled raamistikud selgeks saanud, meenutame üleõppimise mõistet.

# Üleõppimine

Üleõppimine on masinõppes äärmiselt oluline mõiste ja selle õige mõistmine on väga tähtis!

Vaatleme järgmist ülesannet, kus tuleb lähendada 5 punkti, mis on (tähistatud sümboliga `x` allolevatel graafikutel):

![lineaarne](../../../../../translated_images/et/overfit1.f24b71c6f652e59e.webp) | ![üleõppinud](../../../../../translated_images/et/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineaarne mudel, 2 parameetrit** | **Mittelineaarne mudel, 7 parameetrit**
Treeninguviga = 5,3 | Treeninguviga = 0
Valideerimisviga = 5,1 | Valideerimisviga = 20

* Vasakul näeme head sirgjoonelist lähendust. Kuna parameetreid on piisavalt, tabab mudel punktide jaotuse aluseks oleva mustri.
* Paremal on mudel liiga võimas. Kuna meil on ainult 5 punkti ja mudelil 7 parameetrit, saab see kohanduda nii, et läbib kõik punktid, mistõttu treeninguviga on 0. See aga takistab mudelil andmete aluseks olevat õiget mustrit mõistmast ja seetõttu on valideerimisviga väga suur.

Väga oluline on leida õige tasakaal mudeli keerukuse (parameetrite arvu) ja treeningunäidete arvu vahel.

## Miks tekib üleõppimine

  * Treenimisandmeid pole piisavalt
  * Liiga võimas mudel
  * Sisendandmetes on liiga palju müra

## Kuidas üleõppimist tuvastada

Nagu ülaltoodud graafikult näha, saab üleõppimise tuvastada väga väikese treeninguvea ja suure valideerimisvea põhjal. Tavaliselt hakkavad treeningu ajal nii treeningu- kui ka valideerimisviga vähenema, kuid mingil hetkel võib valideerimisviga vähenemise asemel tõusma hakata. See viitab üleõppimisele ja annab märku, et treenimine tuleks ilmselt selles etapis lõpetada (või vähemalt mudelist koopia teha).

![üleõppimine](../../../../../translated_images/et/Overfitting.408ad91cd90b4371.webp)

## Kuidas üleõppimist ennetada

Kui märkad, et tekib üleõppimine, võid teha üht järgmistest:

 * Suurenda treeninguandmete hulka
 * Vähenda mudeli keerukust
 * Kasuta mõnda [regulariseerimismeetodit](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), näiteks [Dropouti](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), mida käsitleme hiljem.

## Üleõppimine ja nihke-variatiivsuse kompromiss

Üleõppimine on tegelikult statistikas tuntud üldisema probleemi üks juhtum, mida nimetatakse [nihke-variatiivsuse kompromissiks](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Kui vaatleme oma mudeli võimalikke veaallikaid, näeme kaht liiki vigu:

* **Nihkevead** tekivad siis, kui meie algoritm ei suuda treeninguandmete vahelisi seoseid õigesti tabada. Selle põhjuseks võib olla see, et meie mudel pole piisavalt võimas (**alafitist**).
* **Variatsioonivead**, tekivad siis, kui mudel lähendab sisendandmete müra tähendusliku seose asemel (**üleõppimiseks**).

Nihke ja variatiivsuse mõistes sobitub suure variatiivsusega mudel treeningandmete müraga: treeninguviga võib aina väheneda, samal ajal kui valideerimisviga hakkab suurenema. **Varajane peatamine** tähendab treeningu lõpetamist, kui valideerimisviga enam ei parane. Üleõppimist saab vähendada ka regulariseerimisega. Kumbki meetod ei taga, et mudel üldistaks hästi.

## Kokkuvõte

Selles õppetunnis õppisid tundma kahe populaarseima tehisintellekti raamistiku, TensorFlow ja PyTorchi, eri API-de erinevusi. Lisaks õppisid tundma väga olulist teemat: üleõppimist.

## 🚀 Väljakutse

Kaasasolevate märkmike lõpus leiad ülesanded; tööta märkmikud läbi ja lahenda ülesanded.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Kordamine ja iseseisev õppimine

Uuri järgmisi teemasid:

- TensorFlow
- PyTorch
- Üleõppimine

Esita endale järgmised küsimused:

- Mis vahe on TensorFlow'l ja PyTorchil?
- Mis vahe on üleõppimisel ja alafitimisel?

## [Ülesanne](lab/README.md)

Selles praktikumis tuleb lahendada kaks klassifitseerimisülesannet, kasutades ühe- ja mitmekihilisi täisühendusega võrke PyTorchi või TensorFlow abil.

* [Juhised](lab/README.md)
* [Märkmik](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->