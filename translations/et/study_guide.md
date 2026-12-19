# Õppimisjuhend

See juhend aitab teil kavandada AI for Beginners kursuse läbimist. Siit saate teada, kust alustada, mida igas õppetükis teha, kui palju aega varuda ja kuidas aru saada, et olete järgmiseks etapiks valmis. Juhend ei asenda õppetükke. Kõige täpsem teave on alati õppetükkide lehtedel ja märkmikes.

Linkide kontroll: selle juhendi linke kontrolliti 11. detsembril 2026.

Seotud lehed: [kursuse README](./README.md), [tõrkeotsingu juhend](./troubleshoot.md)ja [seadistusjuhend](./lessons/0-course-setup/setup.md).

## Sisukord

- [Valige oma õpitee](#choose-your-path)
- [Enne alustamist](#before-you-begin)
- [Õpitee](#learning-path)
- [Õppimisnõuanded](#study-tips)
- [Jätkake õppimist](#keep-learning)
- [Levinud probleemid](#common-problems)

## Valige oma õpitee

Valige rida, mis teid kõige paremini kirjeldab. Võite õpiteed igal ajal muuta.

| Kui olete... | Alustage siit | Seejärel |
| -- | -- | -- |
| Tehisintellektiga alles alustaja | [1. õppetükk](./lessons/1-Intro/README.md), seejärel läbige [õpitee](#learning-path) järjekorras | Tehke korraga üks õppetükk. Lahendage viktoriinid ja läbige iga õppetüki kohta üks märkmik. |
| Ajapuuduses | Allpool olev [kiirtee](#fast-track) sobib alustamiseks | Tulge vahele jäetud õppetükkide juurde hiljem tagasi. |
| Masinõppega juba tuttav | [Kas tunnete masinõpet?](#already-know-ml) allpool | Sirvige tuttavaid õppetükke. Võtke aega märkmike jaoks, mis on teile uued. |
| Ilma GPU või pilvekontota | [Ilma GPU ja pilvekontota](#no-gpu-no-cloud-account) allpool | Alustage oma arvutis. Alustamiseks pole kontot vaja. |
| Valimas TensorFlow ja PyTorchi vahel | [TensorFlow või PyTorch?](#tensorflow-or-pytorch) allpool | Valige üks ja jääge selle juurde. |
| Huvitatud hostitud keelemudelitest | [Kohalikud või hostitud mudelid](#local-or-hosted-ai-models) allpool | Läbige kõigepealt põhiõppetükid. Hostitud mudelid on valikulised. |

### Tehisintellektiga alustajale

1. Lugege selle juhendi jaotist [Enne alustamist](#before-you-begin) läbi.
2. Valikuline soojendus: [algajasõbralikud näited](./examples/README.md) on lühikesed eraldiseisvad programmid. Kontrollige sellelt lehelt, millist Pythoni versiooni need vajavad. Kursuse märkmikud vajavad Python 3.11 või 3.12 versiooni.
3. Järgige [õpiteed](#learning-path) alates 1. õppetükist. Kursus on kavandatud 12 nädalale, umbes kaks õppetükki nädalas, kuid võite liikuda ka aeglasemalt.

### Kiirtee

See järjestus järgib kogu kursuse vältel üht teemat: närvivõrkude alused, arvutinägemine, tekst, keelemudelid ja eetika. Vahele jäävad sümboolse tehisintellekti õppetükk, oma raamistiku loomise õppetükk ja hilisemad arvutinägemise õppetükid.

| Järjekord | Õppetükk | Miks see on kiirteel |
| -- | -- | -- |
| 1 | [1. õppetükk: tehisintellekti sissejuhatus ja ajalugu](./lessons/1-Intro/README.md) | Annab kõige muu jaoks vajaliku sõnavara. |
| 2 | [3. õppetükk: pertseptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Teie esimene treenitav mudel. |
| 3 | [5. õppetükk: raamistike ja üleõppimise sissejuhatus](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Tutvustab valitud raamistikku ja üleõppimist. |
| 4 | [7. õppetükk: konvolutsioonilised närvivõrgud](./lessons/4-ComputerVision/07-ConvNets/README.md) | Tänapäevaste pildimudelite põhiidee. |
| 5 | [8. õppetükk: eeltreenitud võrgud ja siirdeõpe](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Enamik projekte algab olemasolevate mudelite taaskasutamisest. |
| 6 | [13. õppetükk: teksti esitus](./lessons/5-NLP/13-TextRep/README.md) | Kuidas tekstist saavad arvud. |
| 7 | [14. õppetükk: põimingud](./lessons/5-NLP/14-Embeddings/README.md) | Sõnad vektoritena. |
| 8 | [16. õppetükk: rekurrentsed närvivõrgud](./lessons/5-NLP/16-RNN/README.md) | Mudelid jadade jaoks. |
| 9 | [18. õppetükk: transformerid](./lessons/5-NLP/18-Transformers/README.md) | Praeguste keelemudelite aluseks olev arhitektuur. |
| 10 | [20. õppetükk: eeltreenitud suured keelemudelid](./lessons/5-NLP/20-LangModels/README.md) | Eeltreenitud keelemudeli kasutamine. |
| 11 | [24. õppetükk: tehisintellekti eetika ja vastutustundlik tehisintellekt](./lessons/7-Ethics/README.md) | Ärge jätke seda vahele. |

Kogu järjestuse ajakulu hinnang on ilma laboritöödeta umbes 12–21 tundi. Hinnanguid selgitatakse jaotises [Enne alustamist](#before-you-begin).

### Kas tunnete masinõpet?

Võite alustada ka kursuse keskelt. Õppetükid põhinevad III jaotise ideedel (närvivõrgud), seega sirvige kõigepealt 3.–5. õppetükki. 5. õppetükk tutvustab raamistike märkmikke, nii et saate kiiresti selgeks kursusel kasutatava TensorFlow või PyTorchi stiili.

| Teie eesmärk | Alustage siit | Märkused |
| -- | -- | -- |
| Arvutinägemine | [7. õppetükk: konvolutsioonilised närvivõrgud](./lessons/4-ComputerVision/07-ConvNets/README.md) | 6. õppetükk käsitleb OpenCV-ga pilditöötlust. Läbige see, kui te pole OpenCV-d kasutanud. |
| Loomuliku keele töötlemine | [13. õppetükk: teksti esitus](./lessons/5-NLP/13-TextRep/README.md) | Lugege kõigepealt [NLP jaotise README](./lessons/5-NLP/README.md) läbi. Seal on loetletud teegidega seotud ettevaatuskohad. |
| Keelemudelid | [18. õppetükk: transformerid](./lessons/5-NLP/18-Transformers/README.md), seejärel [20. õppetükk](./lessons/5-NLP/20-LangModels/README.md) | 14. ja 16. õppetükk annavad kasulikku taustateavet. |
| Sarrusõpe, geneetilised algoritmid või agendid | [VI jaotis](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Need õppetükid on teistest suuresti sõltumatud. |

### Ilma GPU ja pilvekontota

Võite kogu kursuse läbida oma arvutis. Lehel [Kuidas koodi käivitada](./lessons/0-course-setup/how-to-run.md) on kirjas, et kursust saab läbida Azure'i konto, tellimuse või mudeli API-võtmeta.

- Alustage esimestest õppetükkidest. Need kasutavad väikeseid näiteid.
- Hilisemates arvutinägemise ja NLP õppetükkides treenitakse suuremaid mudeleid. Õppetüki tekstis öeldakse, et mõningaid ülesandeid „ei saa CPU-ga hõlpsasti lahendada“ (8. õppetükk), ning NLP jaotise README soovitab suurte mudelite jaoks GPU-d. Kui treenimine on aeglane, kasutage väiksemat varianti (vt [Õppimisnõuanded](#study-tips)) või vaadake uuesti käivitamise asemel märkmiku salvestatud väljundit.
- Otse Windowsis ei toeta TensorFlow 2.11 ja uuemad versioonid CUDA GPU-sid. Koodi käivitamise juhend soovitab kasutada WSL2, Linuxit või CPU-d.
- Binder piirab mõningast veebijuurdepääsu, mistõttu andmestikke või mudeleid alla laadivad märkmikud ei pruugi seal töötada.
- On olemas tasuta GPU kasutamise võimalusi, näiteks Google Colab, kuid alustamiseks pole neid vaja.

### TensorFlow või PyTorch?

Enamik õppetükke pakub märkmikust mõlemat versiooni. 5. õppetüki järgi võite valida eelistatud raamistiku ja läbida ainult sellele vastavad märkmikud. Lugege kindlasti vähemalt üks versioon tervikuna läbi, sest märkmikud sisaldavad ka teooriat.

| Õppetükk | Olemasolevad variandid |
| -- | -- |
| 2, 3, 4, 6, 21 | PyTorchi ja TensorFlow vahel jaotust ei ole. Need märkmikud ei impordi kumbagi raamistikku. |
| 5 | PyTorch, TensorFlow koos Kerasega (madal tase)ja Keras (kõrge tase). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | PyTorchi märkmik ja TensorFlow märkmik. |
| 8 | PyTorchi ja TensorFlow siirdeõpe. Märkmik „Adversarial Cat“ on ainult TensorFlow jaoks. |
| 11 | Kaks märkmikku, mis õpetavad eri asju. TensorFlow märkmik käsitleb lihtsat paanipõhist lähenemist ja piirikastide regressiooni Kerases. PyTorchi märkmikus luuakse IoU, mittemaksimumide mahasurumine ja keskmine täpsus ning käivitatakse eeltreenitud detektor. Lugege mõlemat. |
| 19 | Ainult TensorFlow. |
| 20 | Ainult PyTorch. |
| 23, 24 | Raamistikku pole. 23. õppetükk kasutab NetLogot. 24. õppetükk on lugemismaterjal. |

Enne millegi paigaldamist vaadake õppetüki lehte. Näiteks NLP õppetükkidel on PyTorchi märkmike jaoks üks sõltuvusfail ja TensorFlow märkmike jaoks teine ning TensorFlow nimega üksuste tuvastamise märkmik vajab andmestikku, mis tuleb enne Kaggle'ist alla laadida.

### Kohalikud või hostitud tehisintellektimudelid

See vastab jaotisele „Valige oma tee“ lehel [kursuse README](./README.md).

| | Kohalik tee (alustage siit) | Hostitud tee (valikuline) |
| -- | -- | -- |
| Kus mudel töötab | Teie arvutis | Teie enda Microsoft Foundry projektis |
| Mida vajate | Azure'i kontot, tellimust ega API-võtit pole vaja | Azure'i tellimus ja Microsoft Entra ID-ga sisselogimine |
| Kulu | Teie enda riistvara | Kasutamine võib olla tasuline |
| Kes mudelit haldab | Teie | Teenus. See lõpetab mudelite kasutuse avaldatud ajakava järgi. |

Põhiõppetükkide jaoks pole hostitud teed vaja. 20. õppetüki näitemärkmik käivitab mudeli kohalikult. Hostitud mudelite õppetükid on valikulised: [MAI pildimudeli laboritöö](./lessons/4-ComputerVision/X1-MAIVision/README.md) vajab Azure'i kontot, on iga pildi kohta tasuline ja seda ei ole tegeliku teenusega testitud. Kui proovite hostitud mudelit, kontrollige kõigepealt [kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ja vaadake õppetükist, milline mudel on praegu kasutusel.

## Enne alustamist

### Mida peate teadma

- **Pythoni põhialused.** Peaksite oskama lugeda lühikesi skripte: muutujad, tsüklid, funktsioonid ja loendid. Ekspert ei pea olema.
- **Koolitaseme matemaatika.** Alustamiseks piisab keskmiste, lihtsa tõenäosuse ja graafiku mõiste tundmisest. Õppetükid selgitavad ülejäänut jooksvalt, sealhulgas gradientlaskumist.
- **Uudishimu.** Muudate koodi ja vaatate, mis juhtub.

Kursus ei õpeta põhjalikku matemaatikat. README viitab selleks ühele õpikule.

### Seadistage oma arvuti

1. Lugege [Kursusega alustamise juhendit](./lessons/0-course-setup/setup.md).
2. Järgige juhendit [Kuidas koodi käivitada](./lessons/0-course-setup/how-to-run.md). Kohalik tee kasutab minicondat ja keskkonda nimega `ai4beg`.
3. Kasutage Python 3.11 või 3.12 versiooni. [Tõrkeotsingu juhendis](./troubleshoot.md) on öeldud, et Kerase, TensorFlow ja Gensimi kindlaksmääratud versioonid ei paigaldu Pythoni vanematele ega uuematele versioonidele.
4. Hoidke omavahel ühildumatud õppetükkide sõltuvused eraldi keskkondades, nagu koodi käivitamise juhend soovitab.

Kui te ei soovi veel midagi paigaldada, võite lugeda õppetükke GitHubis ja vaadata märkmike salvestatud väljundeid.

### Mida tasemed selles juhendis tähendavad

Õppetükkidel endil tasememärgiseid ei ole. See juhend kasutab planeerimise hõlbustamiseks kolme märgist:

| Märgis | Tähendus |
| -- | -- |
| Algaja | Peamiselt lugemine ja väikesed koodimuudatused. Töötab sülearvutis kiiresti. |
| Kesktase | Treenite mudelit või töötate suurema andmestikuga. Arvestage ooteajaga. |
| Edasijõudnu | Vaja võib minna lisateeke ja suuri allalaadimisi või on GPU-st palju abi. |

### Ajakulu hinnangutest

Kõik selle juhendi ajad on planeerimiseks mõeldud hinnangud, mitte lubadused. Need on vahemikud, mis põhinevad õppetüki lugemismaterjali ja märkmike hulgal. Eeldused on järgmised:

- Õppetüki lehe lugemine ja viktoriinide lahendamine: 20–40 minutit.
- Ühe märkmiku läbimine: 45–90 minutit.
- Laboritööd: lisage 1–3 tundi.

Need ei hõlma seadistamist, andmestike ja mudelite allalaadimist ega pikki treenimisi. Tegelik aeg sõltub teie riistvarast.

### Viktoriinid

Igal õppetükil on loengueelne ja -järgne viktoriin. Need ei ole kõrge panusega testid. Esimene viktoriin valmistab teid teemaks ette ja teine aitab seda meelde jätta. Kõik viktoriinid on [veebipõhises viktoriinirakenduses](https://ff-quizzes.netlify.app/), ning iga õppetükk sisaldab linki oma viktoriinidele. Võite rakendust ka kohalikult käivitada kaustast `etc/quiz-app` , nagu [kursuse README](./README.md#quizzes) selgitab.

### Mis võib olla tasuline

- Põhikursuse läbimine oma arvutis ei vaja tasulist teenust.
- Hostitud mudelite kasutamine on valikuline ja võib lisada kulusid teie Azure'i tellimusele. MAI pildimudeli laboritöö on iga pildi kohta tasuline.
- Ka pilves töötavad GPU-ga masinad (näiteks Azure'i virtuaalmasinad) võivad olla tasulised. Kontrollige hindu ja peatage masin, kui olete lõpetanud.

## Õpitee

Õpitee järgib kursuse jaotisi. Igas tabelis on veerus „Tehke seda“ loetletud õppetüki kaustas olevad tegevused. Üksused, mille märgis on **Valikuline** või **Lisa** võib vahele jätta.

Iga õppetüki puhul toimib hästi [iseseisva õppimise sammudes](./lessons/0-course-setup/setup.md) kirjeldatud tööviis:

1. Tee loengueelne test&#46;
2. Loe õppetunni lehte&#46;
3. Käivita märkmik ja proovi selles olevat ülesannet&#46;
4. Tee loengujärgne test&#46;
5. Tee laboritöö või ülesanne, kui see on olemas&#46;

### 1&#46; etapp&#58; alused (1&#46; ja 2&#46; õppetund)

**Eesmärk:** Mõista, mis on tehisintellekt, kuidas see arenes ja kuidas sümboolne tehisintellekt teadmisi esitab&#46;

**Alustamine:** 1&#46; õppetunni lugemiseks pole seadistamist vaja&#46; 2&#46; õppetunnis on märkmikud, seega lõpeta [seadistamine](#set-up-your-computer) esmalt&#46;

| Järjekord | Õppetund | Tegevused | Raamistikud | Eeldatav aeg |
| -- | -- | -- | -- | -- |
| 1 | [Tehisintellekti sissejuhatus ja ajalugu](./lessons/1-Intro/README.md) | Testid, lugemine, ülesanne (valikuline): [Game Jam](./lessons/1-Intro/assignment.md), lühike essee&#46; | Puuduvad | 20–40 minutit, lisaks umbes 1 tund essee jaoks |
| 2 | [Teadmiste esitamine ja ekspertsüsteemid](./lessons/2-Symbolic/README.md) | Testid, lugemine&#46; Märkmikud&#58; [Loomad](./lessons/2-Symbolic/Animals.ipynb) (ekspertsüsteem), [Perekonna ontoloogia](./lessons/2-Symbolic/FamilyOntology.ipynb), [Mõistegraaf](./lessons/2-Symbolic/MSConceptGraph.ipynb)&#46; Ülesanne (valikuline): [Loo ontoloogia](./lessons/2-Symbolic/assignment.md). | Puuduvad | Kõigi kolme märkmiku jaoks 2–4 tundi |

**Vahekokkuvõte.** Võid edasi liikuda, kui oskad&#58;

- Selgitada nõrga ja tugeva tehisintellekti erinevust ning kirjeldada Turingi testi&#46;
- Eristada tehisintellekti ülalt alla ja alt üles lähenemist&#46;
- Selgitada ekspertsüsteemi päri&#45; ja tagurpidi järeldamise erinevust&#46;
- Kirjeldada, mis on ontoloogia, ja tuua väike näide&#46;

### 2&#46; etapp&#58; närvivõrgud (3&#46;–5&#46; õppetund)

**Eesmärk:** Koostada närvivõrk käsitsi ja seejärel näha, kuidas raamistikud seda lihtsustavad&#46; Õppida üleõppimist märkama&#46;

**Alustamine:** Python ja Jupyter peavad arvutis töötama&#46; Vali nüüd TensorFlow või PyTorch&#46;

| Järjekord | Õppetund | Tegevused | Raamistikud | Eeldatav aeg |
| -- | -- | -- | -- | -- |
| 3 | [Pertseptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Testid, lugemine, [Pertseptroni märkmik](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)&#46; Laboritöö&#58; [mitmeklassiline klassifitseerimine](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Üks märkmik | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 4 | [Mitmekihiline pertseptron ja oma raamistiku loomine](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Testid, lugemine, [OwnFrameworki märkmik](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)&#46; Laboritöö&#58; [MNIST oma raamistikuga](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Üks märkmik | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 5 | [Raamistike sissejuhatus ja üleõppimine](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Testid, lugemine&#46; Üks järgmistest&#58; [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow koos Kerasega](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)või [Keras (kõrgtaseme)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)&#46; Laboritöö&#58; [klassifitseerimine PyTorchi või TensorFlow’ga](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5–3 tundi, laboritöö lisaks 1–3 tundi |

Jaotise [ülevaade](./lessons/3-NeuralNetworks/README.md) tutvustab neuroni mudelit&#46; Kui soovid kiiresti edasi liikuda, ütleb 5&#46; õppetund, et võid madala taseme märkmikud vahele jätta ja minna otse kõrgtaseme märkmiku juurde&#46;

**Vahekokkuvõte.** Võid edasi liikuda, kui oskad&#58;

- Kirjeldada tehisneuronit sisendite, kaalude ja aktivatsioonifunktsiooni kaudu&#46;
- Selgitada oma sõnadega, mida teevad gradientlaskumine ja tagasilevi&#46;
- Treeningutada mudelit MNISTi numbritel ja esitada selle täpsus&#46;
- Öelda, kuidas üleõppimist tuvastada, ning nimetada üks viis selle vähendamiseks&#46;

### 3&#46; etapp&#58; arvutinägemine (6&#46;–12&#46; õppetund ja lisamaterjalid)

**Eesmärk:** Töötada piltidega&#58; neid töödelda, klassifitseerida ja luua, neilt objekte leida ning piksleid märgendada&#46;

**Alustamine:** 2&#46; etapi vahekokkuvõtte teemad peaksid olema selged&#46; Mitmes siinsetest märkmikest laaditakse alla andmestikke või eeltreenitud mudeleid&#46;

| Järjekord | Õppetund | Tegevused | Raamistikud | Eeldatav aeg |
| -- | -- | -- | -- | -- |
| 6 | [Arvutinägemise sissejuhatus&#46; OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV märkmik](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)&#46; Laboritöö&#58; [liikumise tuvastamine optilise voo abil](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 7 | [Konvolutsioonilised närvivõrgud](./lessons/4-ComputerVision/07-ConvNets/README.md) | Üks märkmik&#58; [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) või [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)&#46; Lugemine&#58; [CNN&#45;arhitektuurid](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)&#46; Laboritöö&#58; [lemmikloomade näod](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 8 | [Eeltreenitud võrgud ja ülekandeõpe](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Üks märkmik&#58; [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) või [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)&#46; Lugemine&#58; [Treeningunipid](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)&#46; Lisamaterjal&#58; [Võistlev kass](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)&#46; Laboritöö&#58; [Oxfordi lemmikloomad](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5–3 tundi, laboritöö lisaks 1–3 tundi |
| 9 | [Automaatkodeerijad ja VAE&#45;d](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Üks märkmik&#58; [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) või [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)&#46; Ülesanne on TensorFlow märkmiku lõpus olev ülesanne&#46; | PyTorch, TensorFlow | 1–2 tundi |
| 10 | [Generatiivsed võistlevad võrgud ja stiiliülekanne](./lessons/4-ComputerVision/10-GANs/README.md) | Üks märkmik&#58; [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) või [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)&#46; Valikuline&#58; [Stiiliülekanne](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5–3 tundi |
| 11 | [Objektituvastus](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Mõlemad märkmikud õpetavad eri asju&#58; [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) ja [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)&#46; Laboritöö&#58; [peade tuvastamine](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1–2 tundi märkmiku kohta, laboritöö lisaks 1–3 tundi |
| 12 | [Semantiline segmenteerimine&#46; U&#45;Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Üks märkmik&#58; [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) või [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)&#46; Laboritöö&#58; [keha segmenteerimine](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), mille jaoks tuleb Kaggle’ist käsitsi andmestik alla laadida&#46; | PyTorch, TensorFlow | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| Valikuline | [Loo ja muuda pilte MAI pildimudeliga](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI märkmik](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)&#46; Majutatud teenus, vajab Azure’i kontot, iga pildi eest tuleb maksta, reaalajas valideerimata&#46; Vaata õppetunnist, milline mudel on praegu kasutusel&#46; | Majutatud mudel | 1–2 tundi, lisaks Azure’i seadistamine |
| Lisamaterjal | [Multimodaalsed võrgud, CLIP ja VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIPi märkmik](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Vaata õppetundi | 1–2 tundi |

Märkused selle etapi kohta&#58;

- 15&#46; õppetund pakub ka võimalust [treenida Word2Veci ja FastTexti Gensimiga](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)&#46; Seal treenitakse oma vektorid ja võrreldakse neid uudiste klassifitseerijas&#46; Kasuta selle [eraldi nõudeid](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) koos Python 3&#46;11 või 3&#46;12&#45;ga&#46;
- 9&#46; õppetunni [README&#45;failis](./lessons/4-ComputerVision/09-Autoencoders/README.md) öeldakse, et TensorFlow märkmiku VAE&#45;osa kasutab pärand&#45;API&#45;sid, mida Keras 3 ei toeta, ning viidatakse selle asemel Kerase näitele&#46;
- 11&#46; õppetunni [README&#45;failis](./lessons/4-ComputerVision/11-ObjectDetection/README.md) märgitakse YOLO artiklid ajalooliseks&#46; Loe neid ideede saamiseks&#46;
- MAI laboritöös luuakse ja muudetakse pilte&#46; See ei klassifitseeri ega tuvasta, seega ei asenda see 7&#46;–12&#46; õppetundi&#46;

**Vahekokkuvõte.** Võid edasi liikuda, kui oskad&#58;

- Laadida OpenCV abil pildi ja rakendada sellele lihtsa filtri või toimingu&#46;
- Selgitada, mida konvolutsioonivõrgu filtrid teevad ja mis on püramiidarhitektuur&#46;
- Kirjeldada ülekandeõpet ja kasutada eeltreenitud võrku tunnuste eraldajana&#46;
- Selgitada, kuidas generaator ja diskriminaator teineteisega võisteldes treenivad&#46;
- Määratleda IoU ja mittemaksimaalse mahasurumise ning öelda, mida segmenteerimine tuvastusele lisab&#46;

### 4&#46; etapp&#58; loomuliku keele töötlus (13&#46;–20&#46; õppetund)

**Eesmärk:** Teisendada tekst arvudeks, õppida sõnavektorite põimimisi ja liikuda seejärel rekurrentsetelt võrkudelt transformerite ning keelemudelite juurde&#46;

**Alustamine:** Loe enne millegi installimist [NLP jaotise README&#45;faili](./lessons/5-NLP/README.md) &#46; Seal selgitatakse teekide piiranguid ja GPU&#45;mälu kasutamise näpunäiteid&#46; Samuti öeldakse, et õppetundide nõudefailid on aegunud ja neid ei tohiks muutmata kujul installida&#46;

| Järjekord | Õppetund | Tegevused | Raamistikud | Eeldatav aeg |
| -- | -- | -- | -- | -- |
| 13 | [Teksti esitus&#46; BoW ja TF&#45;IDF](./lessons/5-NLP/13-TextRep/README.md) | Üks märkmik&#58; [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) või [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)&#46; Ülesanne&#58; [märkmikud](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1–2 tundi |
| 14 | [Sõnavektorite põimimised&#46; Word2Vec ja GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Üks märkmik&#58; [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) või [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)&#46; Ülesanne&#58; [märkmikud](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1–2 tundi |
| 15 | [Keele modelleerimine](./lessons/5-NLP/15-LanguageModeling/README.md) | Üks CBoW märkmik&#58; [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) või [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)&#46; Laboritöö&#58; [treeni skip&#45;gram&#45;mudel](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 16 | [Rekurrentsed närvivõrgud](./lessons/5-NLP/16-RNN/README.md) | Üks märkmik&#58; [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) või [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)&#46; Ülesanne&#58; [märkmikud](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1–2 tundi |
| 17 | [Generatiivsed rekurrentsed võrgud](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Üks märkmik&#58; [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) või [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)&#46; Laboritöö&#58; [teksti genereerimine sõnatasemel](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 18 | [Transformerid ja BERT](./lessons/5-NLP/18-Transformers/README.md) | Üks märkmik&#58; [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) või [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)&#46; Ülesanne&#58; [vaata õppetundi](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1–2 tundi |
| 19 | [Nimega olemite tuvastamine](./lessons/5-NLP/19-NER/README.md) | [NER&#45;i märkmik](./lessons/5-NLP/19-NER/NER-TF.ipynb)&#46; Laboritöö&#58; [meditsiiniliste olemite tuvastamine](./lessons/5-NLP/19-NER/lab/README.md), mille jaoks tuleb pärast registreerumist andmestik alla laadida&#46; | Ainult TensorFlow | 1–2 tundi, laboritöö lisaks 1–3 tundi |
| 20 | [Eeltreenitud suured keelemudelid](./lessons/5-NLP/20-LangModels/README.md) | [GPT märkmik](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)&#46; Mudel töötab kohalikus arvutis&#46; Õppetunnis kirjeldatud majutatud teenuse kasutamine on valikuline&#46; | Ainult PyTorch | 1–2 tundi |

Märkused selle etapi kohta&#58;

- 20&#46; õppetunnis nimetatakse mitut mudelit ajaloolisteks&#46; Need näitavad valdkonna arengut&#46; Praegu kasutatava majutatud mudeli kohta vaata õppetundi ja seal lingitud kasutuselt kõrvaldamise ajakava&#46;
- NLP-jaotise README soovitab suurte mudelite jaoks GPU-d ja annab nõuandeid GPU-mäluprobleemide lahendamiseks.

**Kontrollpunkt.** Oled valmis edasi liikuma, kui oskad:

- Teisendada lause kott-sõnade või TF-IDF-vektoriks ning selgitada, miks TF-IDF vähendab levinud sõnade kaalu.
- Selgitada, mis on sõnaembedding, ja kasutada eeltreenitud embeddingeid.
- Kirjeldada, kuidas korduv rakk ja LSTM jätavad varasemad sõnad meelde.
- Selgitada üldjoontes, mis on enesetähelepanu, ning öelda, mille poolest BERT erineb korduvvõrgust.
- Öelda, mida perplexity mõõdab ja mille poolest erinevad kohalik ning majutatud mudel.

### 5. etapp: muud tehnikad (Õppetunnid 21–23)

**Eesmärk:** Tutvuda lähenemisviisidega, mis jäävad närvivõrkude peavoolust väljapoole: evolutsioon, tasupõhine õpe ja agentide rühmad.

**Eelteadmised:** Õppetunnid 21 ja 23 nõuavad varasematest etappidest vähe teadmisi. Õppetund 22 tugineb närvivõrkude õppetundidele.

| Järjekord | Õppetund | Tegevus | Raamistikud | Eeldatav aeg |
| -- | -- | -- | -- | -- |
| 21 | [Geneetilised algoritmid](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Geneetika märkmik](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Ülesanne: [diofantiline võrrand](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Üks märkmik | 1–2 h |
| 22 | [Sügav tugevdatud õpe](./lessons/6-Other/22-DeepRL/README.md) | Üks CartPole'i märkmik: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) või [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Labor: [treeni Mountain Cari](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 h, labor lisaks 1–3 h |
| 23 | [Mitmeagendilised süsteemid](./lessons/6-Other/23-MultiagentSystems/README.md) | Lugemine ja NetLogo mudelid. Ülesanne: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Puuduvad | 1–2 h |

Õppetund 22 kasutab Gymnasiumi. Pärast poliitikagradientide või actor-critic-märkmiku proovimist võrdle seda meetodiga [Deep Q-Networks PyTorchi jaoks](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), mis õpib iga tegevuse väärtuse. Arvesta selle 400 treeningepisoodi jaoks lisaaega. Keskkonna ekraanile joonistamiseks on vaja lisateeke ja kuvarit. Ühe algväärtustatud käivituse tulemused ei tõesta tulemuste usaldusväärsust eri käivitustel.

**Kontrollpunkt.** Oled valmis edasi liikuma, kui oskad:

- Kirjeldada geneetilise algoritmi etappe: populatsioon, valik, ristamine ja mutatsioon.
- Selgitada oma sõnadega, mis on tugevdatud õppes poliitika ja tasu.
- Käivitada Gymnasiumi keskkonna ning kirjeldada, mida agent vaatleb ja teeb.
- Kirjeldada, mida NetLogo mudel simuleerib ja millised on selle piirangud.

### 6. etapp: eetika (Õppetund 24)

**Eesmärk:** Õppida vastutustundliku tehisintellekti põhimõtteid ja mõista, miks need on olulised sinu loodava puhul.

**Eelteadmised:** Õppetunni tekst ütleb, et oled selles etapis kursuse peaaegu lõpetanud, seega sobib see kõige paremini viimaseks õppetunniks. Soovi korral võid seda lugeda ka varem.

| Järjekord | Õppetund | Tegevus | Raamistikud | Eeldatav aeg |
| -- | -- | -- | -- | -- |
| 24 | [Tehisintellekti eetika ja vastutustundlik tehisintellekt](./lessons/7-Ethics/README.md) | Viktoriinid, lugemine ja iseseisvaks õppimiseks mõeldud lingitud Microsoft Learn'i õpitee. | Puuduvad | 20–40 min |

**Kontrollpunkt.** Oled valmis kursuse lõpetama, kui oskad:

- Nimetada õppetunnis käsitletud kuus vastutustundliku tehisintellekti põhimõtet ja tuua igaühe kohta näite.
- Selgitada, miks üksnes andmete tasakaalustamine ei taga õiglust.
- Nimetada kaks tööriista Responsible AI Toolboxist.

## Õppimisnõuanded

1. **Taaskäivita ja käivita kõik.** Enne kui märkmikku usaldad, taaskäivita kernel ja käivita kõik lahtrid algusest peale. Juhend lehel „how-to-run” soovitab seda, sest vanad väljundid ei näita, kas praegune kood töötab.
2. **Muuda korraga üht asja.** Paljudes märkmikes leidub ülesandeid, kus palutakse koodi muuta. Muuda üht sätet, käivita see ja pane kirja, mis muutus.
3. **Pea õpipäevikut.** Kirjuta pärast iga õppetundi kolm rida: mida õppisid, mis jäi segaseks ja mida soovid järgmisena proovida.
4. **Tee viktoriinid.** Esimene viktoriin ütleb, millele tähelepanu pöörata. Teine näitab, mis meelde jäi.
5. **Vali üks raamistik.** Õppetundides öeldakse, et võid järgida üht raamistikku. Keset teekonda raamistikku vahetades on võrdlemine keeruline.
6. **Kui treenimine on aeglane, kasuta väiksemat valikut.** Tõrkeotsingu juhend soovitab kasutada näidisandmeid ja NLP README väiksemat minipartii suurust, kui mälu saab otsa. Kui sa ei saa oodata, vaata märkmikku salvestatud väljundeid.
7. **Loe enne käivitamist.** Vaata kood enne käivitamist üle ning ära laadi märkmikke ega mudelifailide allikaid, mida sa ei usalda.
8. **Hoia keskkonnad lahus.** Kui õppetund vajab teistsugust teegi versiooni, loo uus keskkond. Ära uuenda kõike kursuse keskkonnas.

## Jätka õppimist

### Microsoft Learn

Kursuse README sisaldab linke järgmistele moodulitele ja kogudele:

- [Selle kursuse Microsoft Learn'i kogu](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Arvutinägemise sissejuhatus TensorFlow abil](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Loomuliku keele töötlemise sissejuhatus TensorFlow abil](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Võta omaks vastutustundliku tehisintellekti põhimõtted ja tavad](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Alusta Azure'i tehisintellektirakenduste ja agentidega](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Arenda generatiivse tehisintellekti rakendusi Microsoft Foundrys](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Muud õppekavad

Kursuse README loetleb sama meeskonna seotud kursused. Need sobivad hästi järgmiseks sammuks:

| Kui soovid õppida... | proovi |
| -- | -- |
| klassikalist masinõpet | [ML for Beginners](https://aka.ms/ml-beginners) |
| andmetega töötamist | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| generatiivse tehisintellekti rakendusi | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| agente | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocoli | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Vaata jaotist „Other Curricula” [kursuse README-st](./README.md) täieliku loendi nägemiseks.

### Kogukond

- Liitu [Microsoft Foundry Discordi serveriga](https://discord.gg/nTYy5BXMWG) ja kohtu teiste õppijatega.
- Esita tootega seotud küsimusi [Microsoft Foundry arendajate foorumis](https://aka.ms/foundry/forum).
- Liitu [kursuse aruteludega](https://github.com/microsoft/AI-For-Beginners/discussions) või [teata probleemist](https://github.com/microsoft/AI-For-Beginners/issues) kui leiad vea.

## Levinud probleemid

Need kirjed on olemas [tõrkeotsingu juhendis](./troubleshoot.md). Alusta sealt juhistega.

| Kui näed... | loe |
| -- | -- |
| `ModuleNotFoundError` või imporditõrkeid või kasutusel on vale Pythoni versioon | Pythoni keskkonna probleemid (kirje 2) |
| `jupyter: command not found` | Jupyter pole installitud (kirje 3) |
| versioonikonflikte või hoiatusi ühildumatute pakettide kohta | sõltuvuste versioonikonfliktid (kirje 4) |
| puuduvat konfiguratsiooni või `KeyError` seadistuse jaoks | keskkonnamuutujad pole määratud (kirje 5) |
| märkmikku, mis ei avane | märkmik ei avane või ei käivitu (kirje 6) |
| kernel jookseb kokku või taaskäivitub või mälu saab otsa | kerneli kokkujooksmine või hangumine (kirje 7) |
| aeglaseid märkmikke | märkmikud töötavad aeglaselt (kirje 8) |
| kloonimine ebaõnnestub | hoidlat ei õnnestu korralikult kloonida (kirje 1) |

Ikka hädas? Otsi esmalt [olemasolevatest probleemidest](https://github.com/microsoft/AI-For-Beginners/issues) ja seejärel ava uus probleemiteade, lisades õppetunni nime ja täieliku veateate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->