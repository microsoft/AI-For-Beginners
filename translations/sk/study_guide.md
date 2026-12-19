# Študijný sprievodca

Tento sprievodca vám pomôže naplánovať si postup v kurze AI for Beginners. Ukazuje, kde začať, čo robiť v každej lekcii, koľko času si vyhradiť a ako zistiť, že ste pripravení na ďalšiu fázu. Nenahrádza samotné lekcie. Rozhodujúce sú stránky jednotlivých lekcií a zápisníky.

Kontrola odkazov: odkazy v tomto sprievodcovi boli skontrolované 11. decembra 2026.

Súvisiace stránky: [README kurzu](./README.md), [sprievodca riešením problémov](./troubleshoot.md)a [sprievodca nastavením](./lessons/0-course-setup/setup.md).

## Obsah

- [Vyberte si svoju cestu](#choose-your-path)
- [Skôr než začnete](#before-you-begin)
- [Študijná cesta](#learning-path)
- [Tipy na štúdium](#study-tips)
- [Pokračujte v učení](#keep-learning)
- [Bežné problémy](#common-problems)

## Vyberte si svoju cestu

Vyberte riadok, ktorý vás najlepšie vystihuje. Cestu môžete kedykoľvek zmeniť.

| Ak ste... | Začnite tu | Potom |
| -- | -- | -- |
| v AI nováčikom | [Lekcia 1](./lessons/1-Intro/README.md), potom postupujte podľa [študijnej cesty](#learning-path) v uvedenom poradí | Preberajte jednu lekciu naraz. Vypracujte kvízy a jeden zápisník ku každej lekcii. |
| nemáte veľa času | Nižšie uvedená [zrýchlená cesta](#fast-track) nižšie | Vráťte sa neskôr k vynechaným lekciám. |
| už sa vyznáte v strojovom učení | [Už poznáte ML?](#already-know-ml) nižšie | Prebehnite lekcie, ktoré poznáte. Zastavte sa pri zápisníkoch, ktoré sú pre vás nové. |
| nemáte GPU ani cloudový účet | [Bez GPU a cloudového účtu](#no-gpu-no-cloud-account) nižšie | Začnite lokálne. Na začiatok nepotrebujete účet. |
| vyberáte si medzi TensorFlow a PyTorch | [TensorFlow alebo PyTorch?](#tensorflow-or-pytorch) nižšie | Vyberte si jeden a držte sa ho. |
| zaujímajú vás hostované jazykové modely | [Lokálne alebo hostované modely](#local-or-hosted-ai-models) nižšie | Najprv dokončite základné lekcie. Hostované modely sú voliteľné. |

### Nováčik v AI

1. Prečítajte si časť tohto sprievodcu [Skôr než začnete](#before-you-begin) .
2. Voliteľná prípravná aktivita: [príklady vhodné pre začiatočníkov](./examples/README.md) sú krátke samostatné programy. Na tej stránke si overte, ktorú verziu Pythonu vyžadujú. Zápisníky kurzu potrebujú Python 3.11 alebo 3.12.
3. Postupujte podľa [študijnej cesty](#learning-path) od lekcie 1. Kurz je naplánovaný na 12 týždňov, približne dve lekcie týždenne, no môžete postupovať pomalšie.

### Zrýchlená cesta

Táto postupnosť zachováva jednu líniu naprieč kurzom: základy neurónových sietí, počítačové videnie, text, jazykové modely a etiku. Vynecháva symbolickú lekciu, lekciu o vlastnom frameworku a neskoršie lekcie o počítačovom videní.

| Poradie | Lekcia | Prečo je súčasťou zrýchlenej cesty |
| -- | -- | -- |
| 1 | [Lekcia 1: Úvod do AI a jej história](./lessons/1-Intro/README.md) | Poskytuje slovnú zásobu potrebnú na všetko ostatné. |
| 2 | [Lekcia 3: Perceptrón](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Váš prvý model, ktorý sa dá trénovať. |
| 3 | [Lekcia 5: Úvod do frameworkov a preučenie](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Predstavuje vybraný framework a preučenie. |
| 4 | [Lekcia 7: Konvolučné neurónové siete](./lessons/4-ComputerVision/07-ConvNets/README.md) | Základná myšlienka moderných obrazových modelov. |
| 5 | [Lekcia 8: Predtrénované siete a prenosové učenie](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Väčšina projektov sa začína opätovným použitím existujúcich modelov. |
| 6 | [Lekcia 13: Reprezentácia textu](./lessons/5-NLP/13-TextRep/README.md) | Ako sa text mení na čísla. |
| 7 | [Lekcia 14: Vektory slov](./lessons/5-NLP/14-Embeddings/README.md) | Slová ako vektory. |
| 8 | [Lekcia 16: Rekurentné neurónové siete](./lessons/5-NLP/16-RNN/README.md) | Modely pre sekvencie. |
| 9 | [Lekcia 18: Transformery](./lessons/5-NLP/18-Transformers/README.md) | Architektúra súčasných jazykových modelov. |
| 10 | [Lekcia 20: Predtrénované veľké jazykové modely](./lessons/5-NLP/20-LangModels/README.md) | Používanie predtrénovaného jazykového modelu. |
| 11 | [Lekcia 24: Etika AI a zodpovedná AI](./lessons/7-Ethics/README.md) | Túto lekciu nevynechávajte. |

Odhadovaný čas na celú postupnosť: približne 12 až 21 hodín bez laboratórnych cvičení. Odhady sú vysvetlené v časti [Skôr než začnete](#before-you-begin).

### Už poznáte ML?

Do kurzu môžete vstúpiť aj uprostred. Lekcie nadväzujú na myšlienky v časti III (neurónové siete), preto si najprv prebehnite lekcie 3 až 5. Lekcia 5 predstavuje zápisníky frameworkov, takže rýchlo pochopíte štýl kurzu pre TensorFlow alebo PyTorch.

| Váš cieľ | Začnite od | Poznámky |
| -- | -- | -- |
| Počítačové videnie | [Lekcia 7: Konvolučné neurónové siete](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lekcia 6 sa zaoberá spracovaním obrázkov pomocou OpenCV. Absolvujte ju, ak ste OpenCV ešte nepoužívali. |
| Spracovanie prirodzeného jazyka | [Lekcia 13: Reprezentácia textu](./lessons/5-NLP/13-TextRep/README.md) | Najprv si prečítajte [README sekcie NLP](./lessons/5-NLP/README.md) . Uvádza upozornenia týkajúce sa knižníc. |
| Jazykové modely | [Lekcia 18: Transformery](./lessons/5-NLP/18-Transformers/README.md), potom [lekciu 20](./lessons/5-NLP/20-LangModels/README.md) | Lekcie 14 a 16 poskytujú užitočné základy. |
| Posilňovacie učenie, genetické algoritmy alebo agenti | [Sekcia VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Tieto lekcie sú z veľkej časti nezávislé od ostatných. |

### Bez GPU a cloudového účtu

Celý kurz môžete absolvovať na vlastnom počítači. Stránka [Ako spúšťať kód](./lessons/0-course-setup/how-to-run.md) uvádza, že kurz môžete absolvovať aj bez účtu Azure, predplatného či kľúča API modelu.

- Začnite úvodnými lekciami. Používajú malé príklady.
- V neskorších lekciách o počítačovom videní a NLP sa trénujú väčšie modely. Text lekcie uvádza, že niektoré úlohy „sa nedajú jednoducho vyriešiť na CPU“ (lekcia 8), a súbor README sekcie NLP odporúča GPU pre veľké modely. Ak je trénovanie pomalé, použite menšiu možnosť (pozrite si [tipy na štúdium](#study-tips)) alebo si prečítajte uložený výstup zápisníka namiesto jeho opätovného spúšťania.
- V natívnom prostredí Windows TensorFlow 2.11 a novšie verzie nepodporujú GPU CUDA. Stránka s pokynmi na spúšťanie odporúča WSL2, Linux alebo spúšťanie na CPU.
- Binder obmedzuje niektoré webové prístupy, takže zápisníky, ktoré sťahujú súbory údajov alebo modely, tam môžu zlyhať.
- K dispozícii sú bezplatné možnosti GPU, napríklad Google Colab, no na začiatok ich nepotrebujete.

### TensorFlow alebo PyTorch?

Väčšina lekcií ponúka obe verzie zápisníka. Lekcia 5 uvádza, že si môžete vybrať preferovaný framework a prejsť iba zodpovedajúce zápisníky. Aspoň jednu verziu si však prečítajte celú, pretože zápisníky obsahujú aj teóriu.

| Lekcia | Čo je k dispozícii |
| -- | -- |
| 2, 3, 4, 6, 21 | Bez rozdelenia na PyTorch a TensorFlow. Tieto zápisníky neimportujú ani jeden z týchto frameworkov. |
| 5 | PyTorch, TensorFlow s Keras (nízkoúrovňové)a Keras (vysokoúrovňové). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Zápisník pre PyTorch a zápisník pre TensorFlow. |
| 8 | Prenosové učenie v PyTorch a TensorFlow. Zápisník „Adversarial Cat“ je iba pre TensorFlow. |
| 11 | Dva zápisníky, ktoré učia odlišné veci. Zápisník pre TensorFlow sa venuje naivnému prístupu s dlaždicami a regresii ohraničujúcich rámčekov v Keras. Zápisník pre PyTorch vytvára IoU, potlačenie ne-maximálnych hodnôt a priemernú presnosť a spúšťa predtrénovaný detektor. Prečítajte si oba. |
| 19 | Iba TensorFlow. |
| 20 | Iba PyTorch. |
| 23, 24 | Bez frameworku. V lekcii 23 sa používa NetLogo. Lekcia 24 je určená na čítanie. |

Pred inštaláciou čohokoľvek si pozrite stránku lekcie. Napríklad lekcie NLP majú jeden súbor požiadaviek pre zápisníky PyTorch a iný pre zápisníky TensorFlow. Zápisník na rozpoznávanie pomenovaných entít v TensorFlow navyše vyžaduje súbor údajov, ktorý si najprv stiahnete z Kaggle.

### Lokálne alebo hostované modely AI

Táto tabuľka zodpovedá časti „Vyberte si svoju cestu“ v [README kurzu](./README.md).

| | Lokálna cesta (začnite tu) | Hostovaná cesta (voliteľné) |
| -- | -- | -- |
| Kde model beží | Vo vašom počítači | Vo vašom vlastnom projekte Microsoft Foundry |
| Čo potrebujete | Bez účtu Azure, predplatného či kľúča API | Predplatné Azure a prihlásenie pomocou Microsoft Entra ID |
| Náklady | Váš vlastný hardvér | Používanie môže byť spoplatnené |
| Kto spravuje model | Vy | Služba. Modely vyraďuje podľa zverejneného harmonogramu. |

Základné lekcie nevyžadujú hostovanú cestu. Ukážkový zápisník v lekcii 20 spúšťa model lokálne. Lekcie o hostovaných modeloch sú voliteľné: [laboratórne cvičenie s obrazovým modelom MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) vyžaduje účet Azure, každý obrázok je spoplatnený a nebolo otestované s aktívnou službou. Ak vyskúšate hostovaný model, najprv si pozrite [harmonogram vyraďovania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) a v lekcii overte, ktorý model sa aktuálne používa.

## Skôr než začnete

### Čo potrebujete vedieť

- **Základy Pythonu.** Mali by ste vedieť čítať krátke skripty: premenné, cykly, funkcie a zoznamy. Nemusíte byť odborník.
- **Matematika na úrovni školy.** Na začiatok stačia priemery, jednoduchá pravdepodobnosť a predstava o grafe. Zvyšok vrátane gradientového zostupu vysvetľujú lekcie priebežne.
- **Zvedavosť.** Budete meniť kód a sledovať, čo sa stane.

Kurz neučí pokročilú matematiku. README na tento účel odporúča učebnicu.

### Nastavte si počítač

1. Prečítajte si [Začíname s týmto učebným plánom](./lessons/0-course-setup/setup.md).
2. Postupujte podľa pokynov v časti [Ako spúšťať kód](./lessons/0-course-setup/how-to-run.md). Lokálna cesta používa miniconda a prostredie s názvom `ai4beg`.
3. Používajte Python 3.11 alebo 3.12. V [sprievodcovi riešením problémov](./troubleshoot.md) sa uvádza, že pripnuté verzie Keras, TensorFlow a Gensim sa nedajú nainštalovať v starších ani novších vydaniach Pythonu.
4. Nekompatibilné závislosti jednotlivých lekcií ponechajte v oddelených prostrediach, ako odporúča stránka s pokynmi na spúšťanie.

Ak zatiaľ nechcete nič inštalovať, môžete si lekcie prečítať na GitHube a pozrieť si uložené výstupy v zápisníkoch.

### Čo v tomto sprievodcovi znamenajú úrovne

Lekcie si úrovne samy neoznačujú. Tento sprievodca používa tri označenia ako pomôcku pri plánovaní:

| Označenie | Význam |
| -- | -- |
| Začiatočnícka | Prevažne čítanie a drobné úpravy kódu. Spúšťa sa rýchlo aj na notebooku. |
| Stredne pokročilá | Trénujete model alebo pracujete s väčším súborom údajov. Počítajte s čakaním. |
| Pokročilá | Veľmi pomôžu ďalšie knižnice, rozsiahle sťahovanie alebo GPU. |

### O časových odhadoch

Všetky časy v tomto sprievodcovi sú odhady na plánovanie, nie záruky. Ide o rozsahy vychádzajúce z množstva čítania a počtu zápisníkov v lekcii. Predpokladajú:

- Prečítanie stránky lekcie a vypracovanie kvízov: 20 až 40 minút.
- Práca s jedným zápisníkom: 45 až 90 minút.
- Laboratórne cvičenia: pripočítajte 1 až 3 hodiny.

Nezahŕňajú nastavenie, sťahovanie súborov údajov a modelov ani dlhé trénovanie. Čas závisí od vášho hardvéru.

### Kvízy

Každá lekcia má kvíz pred prednáškou a po nej. Nie sú náročné. Prvý kvíz vás pripraví na tému a druhý vám ju pomôže zapamätať. Všetky kvízy sú v [online aplikácii na kvízy](https://ff-quizzes.netlify.app/), pričom každá lekcia odkazuje na svoj kvíz. Aplikáciu na kvízy môžete spustiť aj lokálne z `etc/quiz-app` priečinka, ako vysvetľuje [README kurzu](./README.md#quizzes) .

### Čo môže byť spoplatnené

- Základný kurz na vlastnom počítači nevyžaduje platenú službu.
- Používanie hostovaných modelov je voliteľné a môže sa účtovať na vaše predplatné Azure. Laboratórne cvičenie s obrázkami MAI je spoplatnené za každý obrázok.
- Cloudové GPU počítače (napríklad virtuálne počítače Azure) môžu byť tiež spoplatnené. Skontrolujte ceny a po skončení počítač vypnite.

## Študijná cesta

Cesta sleduje sekcie kurzu. V každej tabuľke sú v časti „Urobte toto“ uvedené aktivity z priečinka lekcie. Položky označené ako **Voliteľné** alebo **Navyše** môžete vynechať.

Pri každej lekcii sa osvedčil postup uvedený v časti [kroky samoštúdia](./lessons/0-course-setup/setup.md) :

1. Vyplňte kvíz pred prednáškou.
2. Prečítajte si stránku lekcie.
3. Spustite notebook a vyskúšajte si v ňom výzvu.
4. Vyplňte kvíz po prednáške.
5. Urobte laboratórnu úlohu alebo zadanie, ak je k dispozícii.

### Fáza 1: Základy (Lekcie 1 a 2)

**Cieľ:** Pochopiť, čo je AI, ako sa vyvíjala a ako symbolická AI reprezentuje znalosti.

**Vstupné požiadavky:** Na čítanie lekcie 1 nie je potrebné nič nastavovať. Lekcia 2 obsahuje notebooky, preto najskôr dokončite [nastavenie](#set-up-your-computer) .

| Poradie | Lekcia | Čo urobiť | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 1 | [Úvod a história AI](./lessons/1-Intro/README.md) | Kvízy, čítanie, výzva. Zadanie (nepovinné): [Game Jam](./lessons/1-Intro/assignment.md), krátka esej. | Žiadne | 20 až 40 minút, plus približne 1 hodina na esej |
| 2 | [Reprezentácia znalostí a expertné systémy](./lessons/2-Symbolic/README.md) | Kvízy, čítanie. Notebooky: [Zvieratá](./lessons/2-Symbolic/Animals.ipynb) (expertný systém), [Rodinná ontológia](./lessons/2-Symbolic/FamilyOntology.ipynb), [Koncepčný graf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Zadanie (nepovinné): [Vytvorte ontológiu](./lessons/2-Symbolic/assignment.md). | Žiadne | 2 až 4 hodiny na všetky tri notebooky |

**Kontrolný bod.** Môžete pokračovať, keď dokážete:

- Vysvetliť rozdiel medzi slabou a silnou AI a opísať Turingov test.
- Rozlíšiť prístup zhora nadol od prístupu zdola nahor v AI.
- Vysvetliť rozdiel medzi dopredným a spätným odvodzovaním v expertnom systéme.
- Opísať, čo je ontológia, a uviesť jednoduchý príklad.

### Fáza 2: Neurónové siete (Lekcie 3 až 5)

**Cieľ:** Vytvoriť neurónovú sieť vlastnými rukami a potom zistiť, ako to uľahčujú frameworky. Naučiť sa rozpoznávať preučenie.

**Vstupné požiadavky:** Python a Jupyter musia fungovať na vašom počítači. Teraz si vyberte TensorFlow alebo PyTorch.

| Poradie | Lekcia | Čo urobiť | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 3 | [Perceptrón](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kvízy, čítanie, [notebook s perceptrónom](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratórna úloha: [klasifikácia do viacerých tried](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Jeden notebook | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 4 | [Viacvrstvový perceptrón a vytvorenie vlastného frameworku](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kvízy, čítanie, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratórna úloha: [MNIST s vlastným frameworkom](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Jeden notebook | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 5 | [Úvod do frameworkov a preučenie](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kvízy, čítanie. Jedna z možností: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow s Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)alebo [Keras (vyššej úrovne)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratórna úloha: [klasifikácia pomocou PyTorch alebo TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 až 3 hodiny, laboratórna úloha +1 až 3 hodiny |

Prehľad [tejto časti](./lessons/3-NeuralNetworks/README.md) predstavuje model neurónu. Ak chcete postupovať rýchlo, v lekcii 5 sa uvádza, že môžete vynechať nízkoúrovňové notebooky a prejsť priamo k notebooku vyššej úrovne.

**Kontrolný bod.** Môžete pokračovať, keď dokážete:

- Opísať umelý neurón ako vstupy, váhy a aktivačnú funkciu.
- Vlastnými slovami vysvetliť, čo robí gradientný zostup a spätné šírenie chyby.
- Natrénovať model na čísliciach MNIST a uviesť jeho presnosť.
- Povedať, ako zistiť preučenie, a pomenovať jeden spôsob, ako ho obmedziť.

### Fáza 3: Počítačové videnie (Lekcie 6 až 12 a doplnkové materiály)

**Cieľ:** Pracovať s obrázkami: spracúvať ich, klasifikovať, generovať, vyhľadávať v nich objekty a označovať pixely.

**Vstupné požiadavky:** Zvládať kontrolný bod fázy 2. Viaceré notebooky tu sťahujú množiny údajov alebo predtrénované modely.

| Poradie | Lekcia | Čo urobiť | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 6 | [Úvod do počítačového videnia. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratórna úloha: [detekcia pohybu pomocou optického toku](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 7 | [Konvolučné neurónové siete](./lessons/4-ComputerVision/07-ConvNets/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) alebo [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Čítanie: [Architektúry CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratórna úloha: [tváre domácich zvierat](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 8 | [Predtrénované siete a transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) alebo [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Čítanie: [Triky pri trénovaní](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Doplnková úloha: [Protivná mačka](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratórna úloha: [domáce zvieratá z Oxfordu](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 až 3 hodiny, laboratórna úloha +1 až 3 hodiny |
| 9 | [Autoenkódery a VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) alebo [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Zadanie je úloha na konci notebooku TensorFlow. | PyTorch, TensorFlow | 1 až 2 hodiny |
| 10 | [Generatívne adversariálne siete a prenos štýlu](./lessons/4-ComputerVision/10-GANs/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) alebo [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Nepovinné: [Prenos štýlu](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 až 3 hodiny |
| 11 | [Detekcia objektov](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Oba notebooky učia rôzne veci: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) a [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratórna úloha: [detekcia hlavy](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 až 2 hodiny na notebook, laboratórna úloha +1 až 3 hodiny |
| 12 | [Sémantická segmentácia. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) alebo [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratórna úloha: [segmentácia tela](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), ktorá vyžaduje manuálne stiahnutie množiny údajov z Kaggle. | PyTorch, TensorFlow | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| Nepovinné | [Generovanie a úprava obrázkov pomocou obrazového modelu MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hosťované, vyžaduje účet Azure, za každý obrázok sa platí a nebolo overené v reálnom čase. Aktuálny model nájdete v lekcii. | Hosťovaný model | 1 až 2 hodiny plus nastavenie Azure |
| Doplnkové | [Multimodálne siete, CLIP a VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Pozrite si lekciu | 1 až 2 hodiny |

Poznámky k tejto fáze:

- Lekcia 15 ponúka aj [trénovanie Word2Vec a FastText pomocou Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Trénuje vlastné vektory a porovnáva ich v klasifikátore správ. Použite jeho [samostatné požiadavky](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) s Pythonom 3.11 alebo 3.12.
- V súbore [README k lekcii 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) sa uvádza, že časť VAE v notebooku TensorFlow používa staršie API, ktoré Keras 3 nepodporuje, a odkazuje na príklad pre Keras.
- Súbor [README k lekcii 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) označuje články o YOLO za historické. Prečítajte si ich kvôli myšlienkam.
- Laboratórna úloha MAI vytvára a upravuje obrázky. Neklasifikuje ich ani nedeteguje, takže nenahrádza lekcie 7 až 12.

**Kontrolný bod.** Môžete pokračovať, keď dokážete:

- Načítať obrázok pomocou OpenCV a použiť jednoduchý filter alebo operáciu.
- Vysvetliť, čo robia filtre konvolučnej siete a čo je pyramídová architektúra.
- Opísať transfer learning a použiť predtrénovanú sieť ako extraktor príznakov.
- Vysvetliť, ako sa generátor a diskriminátor trénujú proti sebe.
- Definovať IoU a potlačenie nemaximálnych hodnôt a povedať, čo segmentácia pridáva k detekcii.

### Fáza 4: Spracovanie prirodzeného jazyka (Lekcie 13 až 20)

**Cieľ:** Previesť text na čísla, naučiť sa vkladania slov a potom prejsť od rekurentných sietí k transformátorom a jazykovým modelom.

**Vstupné požiadavky:** Prečítajte si [súbor README k časti NLP](./lessons/5-NLP/README.md) pred inštaláciou čohokoľvek. Vysvetľuje upozornenia týkajúce sa knižníc a tipy na pamäť GPU. Uvádza, že súbory požiadaviek lekcií sú zastarané a nemali by sa inštalovať bez úprav.

| Poradie | Lekcia | Čo urobiť | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 13 | [Reprezentácia textu. BoW a TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) alebo [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Zadanie: [notebooky](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 až 2 hodiny |
| 14 | [Vkladania. Word2Vec a GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) alebo [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Zadanie: [notebooky](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 až 2 hodiny |
| 15 | [Jazykové modelovanie](./lessons/5-NLP/15-LanguageModeling/README.md) | Jeden notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) alebo [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratórna úloha: [natrénovať model skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 16 | [Rekurentné neurónové siete](./lessons/5-NLP/16-RNN/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) alebo [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Zadanie: [notebooky](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 až 2 hodiny |
| 17 | [Generatívne rekurentné siete](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) alebo [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratórna úloha: [generovanie textu na úrovni slov](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 18 | [Transformátory a BERT](./lessons/5-NLP/18-Transformers/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) alebo [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Zadanie: [pozrite si lekciu](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 až 2 hodiny |
| 19 | [Rozpoznávanie pomenovaných entít](./lessons/5-NLP/19-NER/README.md) | [Notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratórna úloha: [medicínske entity](./lessons/5-NLP/19-NER/lab/README.md), ktorá vyžaduje množinu údajov, ktorú si stiahnete po registrácii. | Iba TensorFlow | 1 až 2 hodiny, laboratórna úloha +1 až 3 hodiny |
| 20 | [Predtrénované veľké jazykové modely](./lessons/5-NLP/20-LangModels/README.md) | [Notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Spúšťa model lokálne. Hosťovaná možnosť v lekcii je nepovinná. | Iba PyTorch | 1 až 2 hodiny |

Poznámky k tejto fáze:

- V lekcii 20 sa niekoľko modelov uvádza ako súčasť histórie. Ukazujú, ako sa táto oblasť vyvíjala. Informácie o aktuálnom hosťovanom modeli nájdete v lekcii a v pláne ukončovania podpory, na ktorý odkazuje.
- README sekcie NLP odporúča pri veľkých modeloch používať GPU a uvádza tipy na riešenie problémov s pamäťou GPU.

**Kontrolný bod.** Môžete pokračovať, keď dokážete:

- Previesť vetu na vektor typu bag-of-words alebo TF-IDF a vysvetliť, prečo TF-IDF znižuje váhu bežných slov.
- Vysvetliť, čo je slovná reprezentácia (embedding), a použiť predtrénované reprezentácie.
- Opísať, ako si rekurentná bunka a LSTM pamätajú predchádzajúce slová.
- Vysvetliť na všeobecnej úrovni mechanizmus self-attention a povedať, ako sa BERT líši od rekurentnej siete.
- Povedať, čo meria perplexita a aký je rozdiel medzi lokálnym a hostovaným modelom.

### Fáza 5: Ďalšie techniky (Lekcie 21 až 23)

**Cieľ:** Preskúmať prístupy mimo hlavného prúdu neurónových sietí: evolúciu, učenie pomocou odmien a skupiny agentov.

**Vstupné znalosti:** Lekcie 21 a 23 vyžadujú len málo znalostí z predchádzajúcich fáz. Lekcia 22 nadväzuje na lekcie o neurónových sieťach.

| Poradie | Lekcia | Čo robiť | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 21 | [Genetické algoritmy](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook o genetických algoritmoch](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Zadanie: [diofantická rovnica](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Jeden notebook | 1 až 2 h |
| 22 | [Hlboké posilňované učenie](./lessons/6-Other/22-DeepRL/README.md) | Jeden notebook CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) alebo [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratórna úloha: [trénovanie Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 až 3 h, laboratórna úloha ďalšiu 1 až 3 h |
| 23 | [Multiagentové systémy](./lessons/6-Other/23-MultiagentSystems/README.md) | Čítanie a modely v NetLogo. Zadanie: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Žiadne | 1 až 2 h |

Lekcia 22 používa Gymnasium. Po vyskúšaní notebooku s gradientom politiky alebo actor-critic porovnajte tento prístup s [hlbokými Q-sieťami v PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), ktoré sa učia hodnotu každej akcie. Vyhraďte si viac času na 400 tréningových epizód. Zobrazenie prostredia na obrazovke vyžaduje ďalšie knižnice a displej. Výsledky jedného spustenia s nastaveným seed nedokazujú spoľahlivosť naprieč viacerými spusteniami.

**Kontrolný bod.** Môžete pokračovať, keď dokážete:

- Opísať kroky genetického algoritmu: populáciu, výber, kríženie a mutáciu.
- Vlastnými slovami vysvetliť, čo znamená politika a odmena v posilňovanom učení.
- Spustiť prostredie Gymnasium a opísať, čo agent pozoruje a robí.
- Opísať, čo model v NetLogo simuluje a aké sú jeho obmedzenia.

### Fáza 6: Etika (Lekcia 24)

**Cieľ:** Naučiť sa princípy zodpovednej AI a pochopiť, prečo sú dôležité pri tvorbe vlastných riešení.

**Vstupné znalosti:** Text lekcie uvádza, že v tejto chvíli ste už takmer dokončili kurz, preto je najvhodnejšie absolvovať ju ako poslednú. Ak chcete, môžete si ju prečítať aj skôr.

| Poradie | Lekcia | Čo robiť | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 24 | [Etika AI a zodpovedná AI](./lessons/7-Ethics/README.md) | Kvízy, čítanie a prepojená vzdelávacia cesta Microsoft Learn určená na samoštúdium. | Žiadne | 20 až 40 min |

**Kontrolný bod.** Kurz môžete dokončiť, keď dokážete:

- Vymenovať šesť princípov zodpovednej AI uvedených v lekcii a ku každému uviesť príklad.
- Vysvetliť, prečo samotné vyváženie údajov nezaručuje spravodlivosť.
- Vymenovať dva nástroje z Responsible AI Toolbox.

## Tipy na štúdium

1. **Reštartujte a spustite všetko.** Skôr než notebooku začnete dôverovať, reštartujte jadro a spustite všetky bunky od začiatku. Stránka s pokynmi na spustenie to odporúča, pretože staré výstupy neukazujú, či aktuálny kód funguje.
2. **Meňte vždy iba jednu vec.** Mnohé notebooky obsahujú úlohy, v ktorých máte upraviť kód. Zmeňte jedno nastavenie, spustite ho a zapíšte si, čo sa zmenilo.
3. **Veďte si študijný denník.** Po každej lekcii napíšte tri riadky: čo ste sa naučili, čomu ste nerozumeli a čo chcete vyskúšať ďalej.
4. **Vypracujte kvízy.** Prvý kvíz vám napovie, na čo sa zamerať. Druhý ukáže, čo ste si zapamätali.
5. **Vyberte si jeden framework.** Lekcie uvádzajú, že môžete postupovať s jedným frameworkom. Zmena uprostred kurzu sťažuje porovnávanie.
6. **Ak je trénovanie pomalé, použite menšiu možnosť.** Príručka na riešenie problémov odporúča použiť vzorové údaje a README k NLP odporúča pri nedostatku pamäte zmenšiť veľkosť minibatchu. Ak nemôžete čakať, prezrite si uložené výstupy v notebooku.
7. **Pred spustením si kód prečítajte.** Pred spustením si kód prezrite a nenačítavajte notebooky ani súbory modelov z nedôveryhodných zdrojov.
8. **Oddeľte prostredia.** Ak lekcia vyžaduje inú verziu knižnice, vytvorte nové prostredie. Neinovujte všetko v prostredí kurzu.

## Pokračujte v učení

### Microsoft Learn

README kurzu odkazuje na tieto moduly a kolekcie:

- [Kolekcia Microsoft Learn pre tento kurz](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Úvod do počítačového videnia s TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Úvod do spracovania prirodzeného jazyka s TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Uplatňovanie princípov a postupov zodpovednej AI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Začíname s aplikáciami a agentmi AI v Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Vývoj aplikácií generatívnej AI v Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Ďalšie učebné plány

README kurzu uvádza súvisiace kurzy od rovnakého tímu. Sú vhodné ako ďalšie kroky:

| Ak sa chcete naučiť... | Skúste |
| -- | -- |
| Klasické strojové učenie | [Strojové učenie pre začiatočníkov](https://aka.ms/ml-beginners) |
| Prácu s údajmi | [Dátová veda pre začiatočníkov](https://aka.ms/datascience-beginners) |
| Aplikácie generatívnej AI | [Generatívnu AI pre začiatočníkov](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentov | [AI agentov pre začiatočníkov](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP pre začiatočníkov](https://github.com/microsoft/mcp-for-beginners) |

Úplný zoznam nájdete v časti „Ďalšie učebné plány“ v [README kurzu](./README.md) .

### Komunita

- Pripojte sa k [serveru Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) a stretnite ďalších študentov.
- Otázky o produktoch môžete klásť na [fóre vývojárov Microsoft Foundry](https://aka.ms/foundry/forum).
- Zapojte sa do [diskusií o kurze](https://github.com/microsoft/AI-For-Beginners/discussions) alebo [nahláste problém](https://github.com/microsoft/AI-For-Beginners/issues) , ak nájdete chybu.

## Bežné problémy

Tieto položky sú uvedené v [príručke na riešenie problémov](./troubleshoot.md). Postupujte podľa pokynov v nej.

| Ak sa stretnete s... | Prečítajte si |
| -- | -- |
| `ModuleNotFoundError` chybami alebo chybami pri importe, prípadne nesprávnou verziou Pythonu | Problémy s prostredím Python (položku 2) |
| `jupyter: command not found` | Jupyter nie je nainštalovaný (položku 3) |
| konfliktmi verzií alebo upozorneniami na nekompatibilné balíky | Konflikty verzií závislostí (položku 4) |
| chýbajúcim nastavením alebo `KeyError` nastavením pre určitú položku | Premenné prostredia nie sú nastavené (položku 5) |
| notebookom, ktorý sa nedá otvoriť | Notebook sa nedá otvoriť alebo spustiť (položku 6) |
| zlyhávaním alebo reštartovaním jadra či nedostatkom pamäte | Zlyhávanie alebo zamŕzanie jadra (položku 7) |
| pomalými notebookmi | Pomalé spúšťanie notebookov (položku 8) |
| neúspešným klonovaním | Nesprávne klonovanie úložiska (položku 1) |

Stále ste uviazli? Najprv vyhľadajte v [existujúcich hláseniach](https://github.com/microsoft/AI-For-Beginners/issues) a až potom vytvorte nové hlásenie s názvom lekcie a úplným znením chybovej správy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->