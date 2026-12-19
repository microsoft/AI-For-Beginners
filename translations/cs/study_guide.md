# Studijní průvodce

Tento průvodce vám pomůže naplánovat si studium kurzu AI pro začátečníky. Ukazuje, kde začít, co dělat v jednotlivých lekcích, kolik času si vyhradit a jak poznat, že jste připraveni na další etapu. Nenahrazuje samotné lekce. Rozhodující jsou stránky jednotlivých lekcí a jejich notebooky.

Kontrola odkazů: odkazy v tomto průvodci byly zkontrolovány 11. prosince 2026.

Související stránky: [README kurzu](./README.md), [průvodce řešením problémů](./troubleshoot.md)a [průvodce nastavením](./lessons/0-course-setup/setup.md).

## Obsah

- [Vyberte si svou cestu](#choose-your-path)
- [Než začnete](#before-you-begin)
- [Studijní cesta](#learning-path)
- [Tipy ke studiu](#study-tips)
- [Pokračujte ve studiu](#keep-learning)
- [Časté problémy](#common-problems)

## Vyberte si svou cestu

Vyberte řádek, který vás nejlépe vystihuje. Cestu můžete kdykoli změnit.

| Pokud jste... | Začněte zde | Potom |
| -- | -- | -- |
| V AI začínáte | [Lekce 1](./lessons/1-Intro/README.md), potom postupujte podle [studijní cesty](#learning-path) v uvedeném pořadí | Věnujte se vždy jedné lekci. Vypracujte kvízy a jeden notebook ke každé lekci. |
| Máte málo času | Níže uvedený [zrychlený postup](#fast-track) je níže | Později se vraťte k lekcím, které jste přeskočili. |
| Už se v oblasti strojového učení dobře orientujete | [Už znáte strojové učení?](#already-know-ml) níže | Projděte zběžně lekce, které znáte. Zastavte se u notebooků s novým obsahem. |
| Nemáte GPU ani cloudový účet | [Bez GPU a cloudového účtu](#no-gpu-no-cloud-account) níže | Začněte lokálně. K zahájení nepotřebujete účet. |
| Rozhodujete se mezi TensorFlow a PyTorch | [TensorFlow, nebo PyTorch?](#tensorflow-or-pytorch) níže | Vyberte si jednu možnost a držte se jí. |
| Zajímají vás hostované jazykové modely | [Lokální, nebo hostované modely](#local-or-hosted-ai-models) níže | Nejprve dokončete základní lekce. Hostované modely jsou volitelné. |

### V AI začínáte

1. Přečtěte si část tohoto průvodce [Než začnete](#before-you-begin) .
2. Volitelné rozehřátí: [příklady pro začátečníky](./examples/README.md) jsou krátké samostatné programy. Na této stránce si ověřte požadovanou verzi Pythonu. Notebooky kurzu vyžadují Python 3.11 nebo 3.12.
3. Postupujte podle [studijní cesty](#learning-path) od lekce 1. Kurz je naplánován na 12 týdnů, přibližně dvě lekce týdně, ale můžete postupovat pomaleji.

### Zrychlený postup

Tato posloupnost se drží jedné linie napříč kurzem: základy neuronových sítí, počítačové vidění, text, jazykové modely a etika. Vynechává symbolickou lekci, lekci o tvorbě vlastního frameworku a pozdější lekce o počítačovém vidění.

| Pořadí | Lekce | Proč je součástí zrychleného postupu |
| -- | -- | -- |
| 1 | [Lekce 1: Úvod do AI a její historie](./lessons/1-Intro/README.md) | Poskytne slovní zásobu potřebnou ke všemu ostatnímu. |
| 2 | [Lekce 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Váš první model, který se učí. |
| 3 | [Lekce 5: Úvod do frameworků a přeučení](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Představí vámi vybraný framework a přeučení. |
| 4 | [Lekce 7: Konvoluční neuronové sítě](./lessons/4-ComputerVision/07-ConvNets/README.md) | Základní myšlenka moderních obrazových modelů. |
| 5 | [Lekce 8: Předtrénované sítě a transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Většina projektů začíná opětovným využitím existujících modelů. |
| 6 | [Lekce 13: Reprezentace textu](./lessons/5-NLP/13-TextRep/README.md) | Jak se text převádí na čísla. |
| 7 | [Lekce 14: Vnoření](./lessons/5-NLP/14-Embeddings/README.md) | Slova jako vektory. |
| 8 | [Lekce 16: Rekurentní neuronové sítě](./lessons/5-NLP/16-RNN/README.md) | Modely pro posloupnosti. |
| 9 | [Lekce 18: Transformery](./lessons/5-NLP/18-Transformers/README.md) | Architektura současných jazykových modelů. |
| 10 | [Lekce 20: Předtrénované velké jazykové modely](./lessons/5-NLP/20-LangModels/README.md) | Použití předtrénovaného jazykového modelu. |
| 11 | [Lekce 24: Etika AI a odpovědná AI](./lessons/7-Ethics/README.md) | Tuto lekci nevynechávejte. |

Odhadovaný čas na celou posloupnost: přibližně 12 až 21 hodin bez laboratoří. Odhady jsou vysvětleny v části [Než začnete](#before-you-begin).

### Už znáte strojové učení?

Do kurzu můžete vstoupit i uprostřed. Lekce vycházejí z myšlenek v oddílu III (neuronové sítě), proto si nejprve zběžně projděte lekce 3 až 5. Lekce 5 představuje notebooky frameworků, takže se rychle seznámíte se stylem kurzu pro TensorFlow nebo PyTorch.

| Váš cíl | Začněte lekcí | Poznámky |
| -- | -- | -- |
| Počítačové vidění | [Lekce 7: Konvoluční neuronové sítě](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lekce 6 se věnuje zpracování obrazu pomocí OpenCV. Projděte si ji, pokud jste OpenCV dosud nepoužívali. |
| Zpracování přirozeného jazyka | [Lekce 13: Reprezentace textu](./lessons/5-NLP/13-TextRep/README.md) | Nejprve si přečtěte [README oddílu NLP](./lessons/5-NLP/README.md) . Upozorňuje na úskalí knihoven. |
| Jazykové modely | [Lekce 18: Transformery](./lessons/5-NLP/18-Transformers/README.md), potom [lekce 20](./lessons/5-NLP/20-LangModels/README.md) | Lekce 14 a 16 vám poskytnou užitečné základy. |
| Posilované učení, genetické algoritmy nebo agenti | [Oddíl VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Tyto lekce jsou z velké části nezávislé na ostatních. |

### Bez GPU a cloudového účtu

Celý kurz můžete absolvovat na vlastním počítači. Stránka [Jak spustit kód](./lessons/0-course-setup/how-to-run.md) uvádí, že ji můžete využít bez účtu Azure, předplatného nebo klíče API modelu.

- Začněte úvodními lekcemi. Pracují s malými příklady.
- Pozdější lekce o počítačovém vidění a NLP trénují větší modely. Text lekce uvádí, že některé úlohy „nelze snadno vyřešit na CPU“ (lekce 8), a README oddílu NLP doporučuje pro velké modely GPU. Pokud trénování trvá dlouho, použijte menší variantu (viz [Tipy ke studiu](#study-tips)) nebo si místo opětovného spuštění přečtěte uložený výstup notebooku.
- V nativním systému Windows TensorFlow 2.11 a novější nepodporuje GPU CUDA. Stránka s pokyny ke spuštění doporučuje WSL2, Linux nebo běh na CPU.
- Binder omezuje některý přístup na web, takže se notebooky, které stahují datové sady nebo modely, nemusí podařit spustit.
- Existují bezplatné možnosti využití GPU, například Google Colab, ale k zahájení je nepotřebujete.

### TensorFlow, nebo PyTorch?

Většina lekcí nabízí obě verze notebooku. Lekce 5 uvádí, že si můžete zvolit preferovaný framework a projít pouze odpovídající notebooky. Alespoň jednu verzi si ale přečtěte celou, protože notebooky obsahují i teorii.

| Lekce | Co je k dispozici |
| -- | -- |
| 2, 3, 4, 6, 21 | Bez rozdělení na PyTorch a TensorFlow. Tyto notebooky neimportují ani jeden z těchto frameworků. |
| 5 | PyTorch, TensorFlow s Keras (nízkoúrovňové)a Keras (vysokoúrovňové). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Notebook pro PyTorch a notebook pro TensorFlow. |
| 8 | Transfer learning v PyTorch a TensorFlow. Notebook „Adversarial Cat“ je pouze pro TensorFlow. |
| 11 | Dva notebooky, z nichž každý učí něco jiného. Notebook pro TensorFlow se věnuje naivnímu přístupu s dlaždicemi a regresi ohraničujících rámečků v Keras. Notebook pro PyTorch vytváří IoU, potlačení nemaximálních hodnot a průměrnou přesnost a spouští předtrénovaný detektor. Projděte si oba. |
| 19 | Pouze TensorFlow. |
| 20 | Pouze PyTorch. |
| 23, 24 | Bez frameworku. Lekce 23 používá NetLogo. Lekce 24 obsahuje text ke čtení. |

Než cokoli nainstalujete, zkontrolujte stránku lekce. Například lekce NLP mají jeden soubor požadavků pro notebooky PyTorch a druhý pro notebooky TensorFlow; notebook TensorFlow pro rozpoznávání pojmenovaných entit navíc vyžaduje datovou sadu, kterou si nejprve stáhnete z Kaggle.

### Lokální, nebo hostované modely AI

Tato část odpovídá oddílu „Vyberte si svou cestu“ v [README kurzu](./README.md).

| | Lokální cesta (začněte zde) | Hostovaná cesta (volitelné) |
| -- | -- | -- |
| Kde model běží | Na vašem počítači | Ve vašem vlastním projektu Microsoft Foundry |
| Co potřebujete | Bez účtu Azure, předplatného nebo klíče API | Předplatné Azure a přihlášení pomocí Microsoft Entra ID |
| Náklady | Váš vlastní hardware | Používání může být zpoplatněno |
| Kdo spravuje model | Vy | Služba. Modely vyřazuje podle zveřejněného harmonogramu. |

Základní lekce nevyžadují hostovanou variantu. Ukázkový notebook lekce 20 spouští model lokálně. Lekce o hostovaných modelech jsou volitelné: [laboratoř s obrazovým modelem MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) vyžaduje účet Azure, účtuje se za každý obrázek a nebyla testována proti aktivní službě. Pokud vyzkoušíte hostovaný model, nejprve zkontrolujte [harmonogram vyřazování](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) a podívejte se do lekce, jaký model je aktuální.

## Než začnete

### Co byste měli znát

- **Základy Pythonu.** Měli byste umět číst krátké skripty: proměnné, cykly, funkce a seznamy. Nemusíte být odborníkem.
- **Matematika na středoškolské úrovni.** K zahájení stačí průměry, jednoduchá pravděpodobnost a představa o grafu. Zbytek, včetně gradientního sestupu, lekce postupně vysvětlí.
- **Zvídavost.** Budete upravovat kód a sledovat, co se stane.

Kurz neučí pokročilou matematiku. README k tomu doporučuje učebnici.

### Nastavte si počítač

1. Přečtěte si [Začínáme s těmito výukovými materiály](./lessons/0-course-setup/setup.md).
2. Postupujte podle pokynů na stránce [Jak spustit kód](./lessons/0-course-setup/how-to-run.md). Lokální postup používá miniconda a prostředí pojmenované `ai4beg`.
3. Používejte Python 3.11 nebo 3.12. Průvodce [řešením problémů](./troubleshoot.md) uvádí, že připnuté verze Keras, TensorFlow a Gensim nelze nainstalovat do starších ani novějších verzí Pythonu.
4. Nezlučitelné závislosti jednotlivých lekcí ponechte v oddělených prostředích, jak doporučuje stránka s pokyny ke spuštění.

Pokud zatím nechcete nic instalovat, můžete si lekce přečíst na GitHubu a prohlédnout si uložené výstupy v noteboocích.

### Co v tomto průvodci znamenají úrovně

Lekce samy sebe úrovněmi neoznačují. Tento průvodce používá tři štítky jako pomůcku při plánování:

| Štítek | Význam |
| -- | -- |
| Začátečník | Převážně čtení a drobné úpravy kódu. Spuštění je rychlé i na notebooku. |
| Středně pokročilý | Trénujete model nebo pracujete s větší datovou sadou. Počítejte s čekáním. |
| Pokročilý | Velmi pomohou další knihovny, rozsáhlá stahování nebo GPU. |

### O odhadech času

Všechny časové údaje v tomto průvodci jsou odhady pro plánování, nikoli záruky. Jde o rozmezí odvozená od množství četby a počtu notebooků v lekci. Předpokládají:

- Přečtení stránky lekce a vypracování kvízů: 20 až 40 minut.
- Prostudování jednoho notebooku: 45 až 90 minut.
- Laboratoře: přidejte 1 až 3 hodiny.

Nezahrnují nastavení, stahování datových sad a modelů ani dlouhé trénování. Potřebný čas závisí na vašem hardwaru.

### Kvízy

Každá lekce obsahuje kvíz před přednáškou a po ní. Nejsou příliš náročné. První kvíz vás připraví na téma a druhý vám je pomůže zapamatovat. Všechny kvízy jsou v [online aplikaci kvízů](https://ff-quizzes.netlify.app/), na kterou odkazuje každá lekce. Aplikaci kvízů můžete spustit také lokálně ze složky `etc/quiz-app` , jak vysvětluje [README kurzu](./README.md#quizzes) .

### Za co se může platit

- Základní kurz na vlastním počítači nevyžaduje žádnou placenou službu.
- Použití hostovaných modelů je volitelné a může být účtováno k vašemu předplatnému Azure. Laboratoř s obrazovým modelem MAI se účtuje za každý obrázek.
- Cloudové počítače s GPU (například virtuální počítače Azure) mohou být také zpoplatněny. Zkontrolujte ceny a po dokončení počítač zastavte.

## Studijní cesta

Cesta kopíruje oddíly kurzu. V každé tabulce položka „Udělejte toto“ uvádí aktivity ze složky lekce. Položky označené jako **Volitelné** nebo **Navíc** lze přeskočit.

U každé lekce se osvědčuje postup uvedený v části [kroky pro samostudium](./lessons/0-course-setup/setup.md) :

1. Vyplňte kvíz před lekcí.
2. Přečtěte si stránku lekce.
3. Spusťte notebook a vyzkoušejte v něm úlohu.
4. Vyplňte kvíz po lekci.
5. Vypracujte laboratorní úlohu nebo zadání, pokud nějaké je.

### Fáze 1: Základy (Lekce 1 a 2)

**Cíl:** Pochopit, co je AI, jak se vyvíjela a jak symbolická AI reprezentuje znalosti.

**Předpoklady:** Ke čtení lekce 1 není potřeba nic nastavovat. Lekce 2 obsahuje notebooky, proto nejprve dokončete [nastavení](#set-up-your-computer) .

| Pořadí | Lekce | Co dělat | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 1 | [Úvod a historie AI](./lessons/1-Intro/README.md) | Kvízy, čtení, úloha. Zadání (nepovinné): [Game Jam](./lessons/1-Intro/assignment.md), krátká esej. | Žádné | 20 až 40 min, plus asi 1 h na esej |
| 2 | [Reprezentace znalostí a expertní systémy](./lessons/2-Symbolic/README.md) | Kvízy, čtení. Notebooky: [Zvířata](./lessons/2-Symbolic/Animals.ipynb) (expertní systém), [Rodinná ontologie](./lessons/2-Symbolic/FamilyOntology.ipynb), [Konceptový graf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Zadání (nepovinné): [Vytvořte ontologii](./lessons/2-Symbolic/assignment.md). | Žádné | 2 až 4 h na všechny tři notebooky |

**Kontrolní bod.** Můžete pokračovat, když dokážete:

- Vysvětlit rozdíl mezi slabou a silnou AI a popsat Turingův test.
- Rozlišit přístup shora dolů od přístupu zdola nahoru v AI.
- Vysvětlit rozdíl mezi dopředným a zpětným odvozováním v expertním systému.
- Popsat, co je ontologie, a uvést jednoduchý příklad.

### Fáze 2: Neuronové sítě (Lekce 3 až 5)

**Cíl:** Ručně vytvořit neuronovou síť a poté zjistit, jak to frameworky usnadňují. Naučit se rozpoznat přeučení.

**Předpoklady:** Na počítači máte funkční Python a Jupyter. Nyní si vyberte TensorFlow nebo PyTorch.

| Pořadí | Lekce | Co dělat | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kvízy, čtení, [notebook s perceptronem](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorní úloha: [klasifikace více tříd](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Jeden notebook | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 4 | [Vícevrstvý perceptron a vytvoření vlastního frameworku](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kvízy, čtení, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorní úloha: [MNIST s vlastním frameworkem](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Jeden notebook | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 5 | [Úvod do frameworků a přeučení](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kvízy, čtení. Jeden z frameworků: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow s Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), nebo [Keras (vyšší úrovně)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorní úloha: [klasifikace v PyTorch nebo TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 až 3 h, laboratorní úloha +1 až 3 h |

Přehled [části](./lessons/3-NeuralNetworks/README.md) představuje model neuronu. Pokud chcete postupovat rychle, lekce 5 uvádí, že můžete přeskočit nízkoúrovňové notebooky a přejít rovnou k notebooku vyšší úrovně.

**Kontrolní bod.** Můžete pokračovat, když dokážete:

- Popsat umělý neuron jako vstupy, váhy a aktivační funkci.
- Vlastními slovy vysvětlit, co dělá gradientní sestup a zpětná propagace.
- Natrénovat model na číslicích MNIST a uvést jeho přesnost.
- Říct, jak lze odhalit přeučení, a uvést jeden způsob, jak ho omezit.

### Fáze 3: Počítačové vidění (Lekce 6 až 12 a doplňkové materiály)

**Cíl:** Pracovat s obrázky: zpracovávat je, klasifikovat, generovat, vyhledávat v nich objekty a označovat jejich pixely.

**Předpoklady:** Zvládnutý kontrolní bod fáze 2. Několik zdejších notebooků stahuje datové sady nebo předtrénované modely.

| Pořadí | Lekce | Co dělat | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 6 | [Úvod do počítačového vidění. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorní úloha: [detekce pohybu pomocí optického toku](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 7 | [Konvoluční neuronové sítě](./lessons/4-ComputerVision/07-ConvNets/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) nebo [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Čtení: [architektury CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorní úloha: [obličeje domácích mazlíčků](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 8 | [Předtrénované sítě a transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) nebo [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Čtení: [triky při trénování](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Navíc: [protivník kočka](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorní úloha: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 až 3 h, laboratorní úloha +1 až 3 h |
| 9 | [Autoenkodéry a VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) nebo [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Zadáním je úloha na konci notebooku TensorFlow. | PyTorch, TensorFlow | 1 až 2 h |
| 10 | [Generativní adversariální sítě a přenos stylu](./lessons/4-ComputerVision/10-GANs/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) nebo [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Nepovinné: [přenos stylu](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 až 3 h |
| 11 | [Detekce objektů](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Oba notebooky učí různé věci: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) a [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorní úloha: [detekce hlav](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 až 2 h na notebook, laboratorní úloha +1 až 3 h |
| 12 | [Sémantická segmentace. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Jeden notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) nebo [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorní úloha: [segmentace těla](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), která vyžaduje ruční stažení datové sady z Kaggle. | PyTorch, TensorFlow | 1 až 2 h, laboratorní úloha +1 až 3 h |
| Nepovinné | [Generování a úprava obrázků pomocí obrazového modelu MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hostováno, vyžaduje účet Azure, každý obrázek je zpoplatněn, nebylo ověřeno za běhu. Aktuální model najdete v lekci. | Hostovaný model | 1 až 2 h plus nastavení Azure |
| Doplněk | [Multimodální sítě, CLIP a VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Viz lekce | 1 až 2 h |

Poznámky k této fázi:

- Lekce 15 nabízí také [trénování Word2Vec a FastText pomocí Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Natrénujete vlastní vektory a porovnáte je v klasifikátoru zpráv. Použijte její [samostatné požadavky](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) s Pythonem 3.11 nebo 3.12.
- Soubor [README lekce 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) uvádí, že část VAE v notebooku TensorFlow používá zastaralá rozhraní API, která Keras 3 nepodporuje, a odkazuje místo toho na příklad pro Keras.
- Soubor [README lekce 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) označuje články o YOLO jako historické. Přečtěte si je kvůli představeným myšlenkám.
- Laboratorní úloha MAI vytváří a upravuje obrázky. Neklasifikuje ani nedetekuje, a proto nenahrazuje lekce 7 až 12.

**Kontrolní bod.** Můžete pokračovat, když dokážete:

- Načíst obrázek pomocí OpenCV a použít jednoduchý filtr nebo operaci.
- Vysvětlit, co dělají filtry konvoluční sítě a co je pyramidová architektura.
- Popsat transfer learning a použít předtrénovanou síť jako extraktor příznaků.
- Vysvětlit, jak proti sobě trénují generátor a diskriminátor.
- Definovat IoU a potlačení nemaximálních hodnot a říct, co segmentace přidává k detekci.

### Fáze 4: Zpracování přirozeného jazyka (Lekce 13 až 20)

**Cíl:** Převést text na čísla, naučit se vkládání slov a poté přejít od rekurentních sítí k transformerům a jazykovým modelům.

**Předpoklady:** Přečtěte si [soubor README části NLP](./lessons/5-NLP/README.md) ještě před instalací čehokoli. Vysvětluje upozornění týkající se knihoven a tipy pro paměť GPU. Uvádí, že soubory s požadavky pro lekce jsou zastaralé a neměly by se instalovat beze změn.

| Pořadí | Lekce | Co dělat | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 13 | [Reprezentace textu. BoW a TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) nebo [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Zadání: [notebooky](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 až 2 h |
| 14 | [Vektory slov. Word2Vec a GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) nebo [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Zadání: [notebooky](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 až 2 h |
| 15 | [Jazykové modelování](./lessons/5-NLP/15-LanguageModeling/README.md) | Jeden notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) nebo [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorní úloha: [natrénovat model skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 16 | [Rekurentní neuronové sítě](./lessons/5-NLP/16-RNN/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) nebo [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Zadání: [notebooky](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 až 2 h |
| 17 | [Generativní rekurentní sítě](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) nebo [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorní úloha: [generování textu na úrovni slov](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 18 | [Transformery a BERT](./lessons/5-NLP/18-Transformers/README.md) | Jeden notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) nebo [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Zadání: [viz lekce](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 až 2 h |
| 19 | [Rozpoznávání pojmenovaných entit](./lessons/5-NLP/19-NER/README.md) | [notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorní úloha: [lékařské entity](./lessons/5-NLP/19-NER/lab/README.md), která vyžaduje datovou sadu, kterou si stáhnete po registraci. | Pouze TensorFlow | 1 až 2 h, laboratorní úloha +1 až 3 h |
| 20 | [Předtrénované velké jazykové modely](./lessons/5-NLP/20-LangModels/README.md) | [notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Spouští model lokálně. Hostovaná možnost popsaná v lekci je nepovinná. | Pouze PyTorch | 1 až 2 h |

Poznámky k této fázi:

- Lekce 20 uvádí několik modelů jako historické. Ukazují, jak se obor vyvíjel. Aktuální hostovaný model najdete v lekci a v harmonogramu ukončení podpory, na který odkazuje.
- README sekce NLP doporučuje pro velké modely GPU a obsahuje tipy pro řešení problémů s pamětí GPU.

**Kontrolní bod.** Můžete pokračovat, když dokážete:

- Převést větu na vektor bag-of-words nebo TF-IDF a vysvětlit, proč TF-IDF snižuje váhu běžných slov.
- Vysvětlit, co je slovní embedding, a použít předtrénované embeddingy.
- Popsat, jak si rekurentní buňka a LSTM pamatují dřívější slova.
- Obecně vysvětlit self-attention a říct, jak se BERT liší od rekurentní sítě.
- Říct, co měří perplexita a jaký je rozdíl mezi lokálním a hostovaným modelem.

### Fáze 5: Další techniky (Lekce 21 až 23)

**Cíl:** Seznámit se s přístupy mimo hlavní proud neuronových sítí: evolucí, učením pomocí odměn a skupinami agentů.

**Vstupní znalosti:** Lekce 21 a 23 vyžadují jen málo znalostí z předchozích fází. Lekce 22 navazuje na lekce o neuronových sítích.

| Pořadí | Lekce | Co dělat | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 21 | [Genetické algoritmy](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook s genetickickým algoritmem](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Zadání: [diofantická rovnice](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Jeden notebook | 1 až 2 h |
| 22 | [Hluboké posilované učení](./lessons/6-Other/22-DeepRL/README.md) | Jeden notebook CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) nebo [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratoř: [natrénovat Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 až 3 h, laboratoř navíc 1 až 3 h |
| 23 | [Multiagentní systémy](./lessons/6-Other/23-MultiagentSystems/README.md) | Četba a modely NetLogo. Zadání: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Žádné | 1 až 2 h |

Lekce 22 používá Gymnasium. Po vyzkoušení notebooku s gradientem politiky nebo actor-critic porovnejte tento přístup s [Deep Q-Networks v PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), které se učí hodnotu každé akce. Vyhraďte si více času na 400 trénovacích epizod. Zobrazení prostředí na obrazovce vyžaduje další knihovny a displej. Výsledky jednoho běhu s nastaveným seedem nepotvrzují spolehlivost napříč běhy.

**Kontrolní bod.** Můžete pokračovat, když dokážete:

- Popsat kroky genetického algoritmu: populaci, výběr, křížení a mutaci.
- Vlastními slovy vysvětlit, co v posilovaném učení znamenají politika a odměna.
- Spustit prostředí Gymnasium a popsat, co agent pozoruje a co dělá.
- Popsat, co model NetLogo simuluje a jaké má limity.

### Fáze 6: Etika (Lekce 24)

**Cíl:** Seznámit se se zásadami odpovědné AI a s tím, proč jsou důležité pro to, co vytváříte.

**Vstupní znalosti:** Text lekce uvádí, že v tomto bodě už máte kurz téměř dokončený, proto je nejlepší nechat si ji jako poslední. Pokud chcete, můžete si ji přečíst dříve.

| Pořadí | Lekce | Co dělat | Frameworky | Odhadovaný čas |
| -- | -- | -- | -- | -- |
| 24 | [Etika AI a odpovědná AI](./lessons/7-Ethics/README.md) | Kvízy, četba a odkazovaná studijní cesta Microsoft Learn pro samostudium. | Žádné | 20 až 40 min |

**Kontrolní bod.** Kurz můžete dokončit, když dokážete:

- Vyjmenovat šest zásad odpovědné AI uvedených v lekci a ke každé uvést příklad.
- Vysvětlit, proč samotné vyvážení dat nezaručuje spravedlnost.
- Vyjmenovat dva nástroje z Responsible AI Toolbox.

## Tipy ke studiu

1. **Restartovat a spustit vše.** Než notebooku začnete důvěřovat, restartujte jádro a spusťte všechny buňky od začátku. Stránka s pokyny ke spuštění to doporučuje, protože staré výstupy neukazují, zda aktuální kód funguje.
2. **Měňte vždy jen jednu věc.** Mnoho notebooků obsahuje úlohy, které vás vybízejí k úpravě kódu. Změňte jedno nastavení, spusťte kód a poznamenejte si, co se změnilo.
3. **Veďte si studijní deník.** Po každé lekci napište tři řádky: co jste se naučili, co vám nebylo jasné a co chcete zkusit dál.
4. **Vypracujte kvízy.** První kvíz vám napoví, na co se zaměřit. Druhý ukáže, co vám utkvělo v paměti.
5. **Vyberte si jeden framework.** Lekce uvádějí, že můžete postupovat podle jednoho frameworku. Přecházení mezi nimi uprostřed kurzu ztěžuje porovnávání.
6. **Když je trénování pomalé, použijte menší variantu.** Průvodce řešením problémů doporučuje použít ukázková data a README NLP doporučuje při nedostatku paměti zmenšit velikost minibatch. Pokud nemůžete čekat, přečtěte si uložené výstupy v notebooku.
7. **Než kód spustíte, přečtěte si ho.** Než kód spustíte, zkontrolujte ho a nenačítejte notebooky ani soubory modelů z nedůvěryhodných zdrojů.
8. **Oddělujte prostředí.** Pokud lekce vyžaduje jinou verzi knihovny, vytvořte nové prostředí. Neupgradujte vše v prostředí kurzu.

## Pokračujte v učení

### Microsoft Learn

README kurzu odkazuje na tyto moduly a kolekce:

- [Kolekce Microsoft Learn pro tento kurz](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Úvod do počítačového vidění s TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Úvod do zpracování přirozeného jazyka s TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Osvojte si zásady a postupy odpovědné AI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Začněte s aplikacemi a agenty AI v Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Vyvíjejte aplikace generativní AI v Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Další studijní plány

README kurzu uvádí související kurzy od stejného týmu. Jsou to dobré další kroky:

| Pokud se chcete naučit… | Zkuste |
| -- | -- |
| Klasické strojové učení | [ML pro začátečníky](https://aka.ms/ml-beginners) |
| Práce s daty | [Datová věda pro začátečníky](https://aka.ms/datascience-beginners) |
| Aplikace generativní AI | [Generativní AI pro začátečníky](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenti | [Agenti AI pro začátečníky](https://github.com/microsoft/ai-agents-for-beginners) |
| Protokol Model Context Protocol | [MCP pro začátečníky](https://github.com/microsoft/mcp-for-beginners) |

Úplný seznam najdete v části „Other Curricula“ v [README kurzu](./README.md) .

### Komunita

- Připojte se k [serveru Microsoft Foundry na Discordu](https://discord.gg/nTYy5BXMWG) a setkejte se s dalšími studenty.
- Dotazy k produktům pokládejte na [fóru Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Připojte se k [diskusím o kurzu](https://github.com/microsoft/AI-For-Beginners/discussions) nebo [nahlaste problém](https://github.com/microsoft/AI-For-Beginners/issues) pokud najdete chybu.

## Časté problémy

Tyto položky jsou uvedené v [průvodci řešením problémů](./troubleshoot.md). Postup najdete tam.

| Pokud se setkáte s… | Přečtěte si |
| -- | -- |
| `ModuleNotFoundError` chybami při importu nebo nesprávnou verzí Pythonu | Problémy s prostředím Pythonu (položku 2) |
| `jupyter: command not found` | Jupyter není nainstalovaný (položku 3) |
| konflikty verzí nebo upozornění na nekompatibilní balíčky | Konflikty verzí závislostí (položku 4) |
| chybějící konfigurací nebo `KeyError` nastavením | Nejsou nastavené proměnné prostředí (položku 5) |
| notebookem, který se neotevře | Notebook nelze otevřít nebo spustit (položku 6) |
| pádem nebo restartováním jádra či nedostatkem paměti | Pád nebo zamrznutí jádra (položku 7) |
| pomalými notebooky | Pomalý běh notebooků (položku 8) |
| selháním klonování | Úložiště nelze správně naklonovat (položku 1) |

Stále si nevíte rady? Nejprve vyhledejte [existující problémy](https://github.com/microsoft/AI-For-Beginners/issues) a teprve potom založte nový problém s názvem lekce a úplným zněním chybové zprávy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->