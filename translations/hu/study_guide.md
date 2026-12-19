# Tanulási útmutató

Ez az útmutató segít megtervezni, hogyan haladj végig az AI for Beginners kurzuson. Megmutatja, hol érdemes kezdened, mit kell tenned az egyes leckékben, mennyi időt tervezz rájuk, és honnan tudhatod, hogy készen állsz a következő szakaszra. Nem helyettesíti a leckéket. Az egyes leckék oldalai és jegyzetfüzetei maradnak a mérvadó források.

A hivatkozások ellenőrzése: az útmutatóban szereplő hivatkozásokat 2026. december 11-én ellenőriztük.

Kapcsolódó oldalak: a(z) [kurzus README-fájlja](./README.md), a [hibaelhárítási útmutató](./troubleshoot.md)és a [beállítási útmutató](./lessons/0-course-setup/setup.md).

## Tartalom

- [Válaszd ki az utadat](#choose-your-path)
- [Mielőtt belevágsz](#before-you-begin)
- [Tanulási út](#learning-path)
- [Tanulási tippek](#study-tips)
- [Tanulj tovább](#keep-learning)
- [Gyakori problémák](#common-problems)

## Válaszd ki az utadat

Válaszd azt a sort, amelyik a leginkább illik rád. Bármikor válthatsz utat.

| Ha te... | Kezdd itt | Majd |
| -- | -- | -- |
| most ismerkedsz a mesterséges intelligenciával | [1. lecke](./lessons/1-Intro/README.md), majd kövesd a [Tanulási út](#learning-path) sorrendjét | Egyszerre egy leckével haladj. Töltsd ki a kvízeket, és dolgozz fel leckénként egy jegyzetfüzetet. |
| kevés az időd | az alábbi [gyorsított útvonalat](#fast-track) kövesd | Később térj vissza a kihagyott leckékhez. |
| már otthonosan mozogsz a gépi tanulásban | [Már ismered az ML-t?](#already-know-ml) lásd alább | Fusd át az általad már ismert leckéket. Állj meg azoknál a jegyzetfüzeteknél, amelyek újak számodra. |
| nincs GPU-d vagy felhőfiókod | [Nincs GPU-d, nincs felhőfiókod](#no-gpu-no-cloud-account) lásd alább | Kezdd helyben. A kezdéshez nincs szükséged fiókra. |
| a TensorFlow és a PyTorch között választasz | [TensorFlow vagy PyTorch?](#tensorflow-or-pytorch) lásd alább | Válassz egyet, és maradj annál. |
| érdekelnek a hosztolt nyelvi modellek | [Helyi vagy hosztolt modellek](#local-or-hosted-ai-models) lásd alább | Először végezd el az alapleckéket. A hosztolt modellek használata nem kötelező. |

### Most ismerkedsz a mesterséges intelligenciával

1. Olvasd el az útmutató [Mielőtt belevágsz](#before-you-begin) című részét.
2. Opcionális ráhangolódás: a [kezdőbarát példák](./examples/README.md) rövid, önálló programok. Az oldalon ellenőrizd, melyik Python-verzióra van szükség. A kurzus jegyzetfüzeteihez Python 3.11 vagy 3.12 kell.
3. Kövesd a [Tanulási út](#learning-path) útvonalát az 1. leckétől kezdve. A kurzus 12 hétre, hetente körülbelül két leckével van tervezve, de lassabban is haladhatsz.

### Gyorsított útvonal

Ez a sorrend egyetlen szálra fűzi fel a kurzust: a neurális hálózatok alapjai, a képfeldolgozás, a szöveg, a nyelvi modellek és az etika. Kihagyja a szimbolikus leckét, a saját keretrendszerről szóló leckét és a későbbi képfeldolgozási leckéket.

| Sorrend | Lecke | Miért szerepel a gyorsított útvonalon? |
| -- | -- | -- |
| 1 | [1. lecke: Bevezetés a mesterséges intelligenciába és annak történetébe](./lessons/1-Intro/README.md) | Megadja a többi témához szükséges szókincset. |
| 2 | [3. lecke: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Az első tanítható modelled. |
| 3 | [5. lecke: Bevezetés a keretrendszerekbe és a túlillesztésbe](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Bemutatja az általad választott keretrendszert és a túlillesztést. |
| 4 | [7. lecke: Konvolúciós neurális hálózatok](./lessons/4-ComputerVision/07-ConvNets/README.md) | A modern képfeldolgozó modellek alapötlete. |
| 5 | [8. lecke: Előtanított hálózatok és transzfertanulás](./lessons/4-ComputerVision/08-TransferLearning/README.md) | A legtöbb projekt meglévő modellek újrafelhasználásával indul. |
| 6 | [13. lecke: Szövegreprezentáció](./lessons/5-NLP/13-TextRep/README.md) | Hogyan lesz a szövegből szám. |
| 7 | [14. lecke: Beágyazások](./lessons/5-NLP/14-Embeddings/README.md) | A szavak vektorokként. |
| 8 | [16. lecke: Rekurrens neurális hálózatok](./lessons/5-NLP/16-RNN/README.md) | Sorozatokhoz használható modellek. |
| 9 | [18. lecke: Transzformerek](./lessons/5-NLP/18-Transformers/README.md) | A mai nyelvi modellek alapjául szolgáló architektúra. |
| 10 | [20. lecke: Előtanított nagy nyelvi modellek](./lessons/5-NLP/20-LangModels/README.md) | Egy előtanított nyelvi modell használata. |
| 11 | [24. lecke: MI-etika és felelős MI](./lessons/7-Ethics/README.md) | Ezt semmiképp se hagyd ki. |

A teljes útvonal becsült időigénye: körülbelül 12–21 óra, laborfeladatok nélkül. A becslések magyarázata a [Mielőtt belevágsz](#before-you-begin).

### Már ismered az ML-t?

A kurzus közepén is bekapcsolódhatsz. A leckék a III. szakaszban szereplő ötletekre épülnek: (neurális hálózatok), ezért először fuss át a 3–5. leckén. Az 5. lecke bemutatja a keretrendszerekhez tartozó jegyzetfüzeteket, így gyorsan megismerheted a kurzus TensorFlow- vagy PyTorch-stílusát.

| Célod | Kezdés itt: | Megjegyzések |
| -- | -- | -- |
| Számítógépes látás | [7. lecke: Konvolúciós neurális hálózatok](./lessons/4-ComputerVision/07-ConvNets/README.md) | A 6. lecke az OpenCV képfeldolgozását tárgyalja. Végezd el, ha még nem használtad az OpenCV-t. |
| Természetesnyelv-feldolgozás | [13. lecke: Szövegreprezentáció](./lessons/5-NLP/13-TextRep/README.md) | Először olvasd el az [NLP-szakasz README-fájlját](./lessons/5-NLP/README.md) ; ez felsorolja a könyvtárakkal kapcsolatos tudnivalókat. |
| Nyelvi modellek | [18. lecke: Transzformerek](./lessons/5-NLP/18-Transformers/README.md), majd a [20. lecke](./lessons/5-NLP/20-LangModels/README.md) | A 14. és a 16. lecke hasznos háttértudást nyújt. |
| Megerősítéses tanulás, genetikus algoritmusok vagy ágensek | [VI. szakasz](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Ezek a leckék nagyrészt függetlenek a többitől. |

### Nincs GPU-d, nincs felhőfiókod

Az egész kurzust elvégezheted a saját számítógépeden. A [A kód futtatása](./lessons/0-course-setup/how-to-run.md) oldal szerint Azure-fiók, előfizetés vagy modell-API-kulcs nélkül is követheted a kurzust.

- Kezdd a korai leckékkel. Ezek kis példákat használnak.
- A későbbi képfeldolgozási és NLP-leckék nagyobb modelleket tanítanak be. A leírás szerint egyes feladatok „CPU-n nem oldhatók meg könnyen” (8. lecke), az NLP-szakasz README-fájlja pedig GPU-t javasol a nagy modellekhez. Ha a tanítás lassú, válassz kisebb lehetőséget (lásd a [Tanulási tippek](#study-tips)) részt, vagy futtatás helyett olvasd el a jegyzetfüzet mentett kimenetét.
- Natív Windows rendszeren a TensorFlow 2.11-es és későbbi verziói nem támogatják a CUDA-s GPU-kat. „A kód futtatása” oldal a WSL2-t, a Linuxot vagy a CPU használatát javasolja.
- A Binder korlátoz bizonyos webes hozzáféréseket, ezért az adatállományokat vagy modelleket letöltő jegyzetfüzetek ott hibára futhatnak.
- Vannak ingyenes GPU-lehetőségek, például a Google Colab, de a kezdéshez nincs rájuk szükséged.

### TensorFlow vagy PyTorch?

A legtöbb leckéhez mindkét változatban van jegyzetfüzet. Az 5. lecke szerint kiválaszthatod az általad előnyben részesített keretrendszert, és csak a hozzá tartozó jegyzetfüzeteket kell végigvenned. Legalább az egyik változatot azonban olvasd el teljes egészében, mert a jegyzetfüzetek elméleti anyagot is tartalmaznak.

| Lecke | Mi található benne? |
| -- | -- |
| 2, 3, 4, 6, 21 | Nincs külön PyTorch- és TensorFlow-változat. Ezek a jegyzetfüzetek egyiket sem importálják. |
| 5 | PyTorch, TensorFlow Keras használatával (alacsony szintű)és Keras (magas szintű). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Egy PyTorch-jegyzetfüzet és egy TensorFlow-jegyzetfüzet. |
| 8 | PyTorch és TensorFlow transzfertanuláshoz. Az „Adversarial Cat” jegyzetfüzet csak TensorFlow-val használható. |
| 11 | Két jegyzetfüzet, amelyek különböző dolgokat tanítanak. A TensorFlow-változat egy naiv csempézési megközelítést és a Keras határolódoboz-regresszióját mutatja be. A PyTorch-változat IoU-t, nem maximális elnyomást és átlagos precizitást valósít meg, valamint egy előtanított detektort futtat. Olvasd el mindkettőt. |
| 19 | Csak TensorFlow. |
| 20 | Csak PyTorch. |
| 23, 24 | Nincs keretrendszer. A 23. lecke NetLogo-t használ. A 24. lecke olvasmány. |

Mielőtt bármit telepítesz, ellenőrizd a lecke oldalát. Az NLP-leckékhez például külön követelményfájl tartozik a PyTorch-jegyzetfüzetekhez és a TensorFlow-jegyzetfüzetekhez, a TensorFlow-alapú elnevezett entitásfelismerési jegyzetfüzet pedig olyan adatkészletet igényel, amelyet előbb le kell töltened a Kaggle-ről.

### Helyi vagy hosztolt MI-modellek

Ez megfelel a(z) [kurzus README-fájlja](./README.md).

| | „Válaszd ki az útvonalad” részében foglaltaknak. (helyi útvonal) | kezdj itt (hosztolt útvonal) |
| -- | -- | -- |
| nem kötelező | Hol fut a modell? | A számítógépeden |
| A saját Microsoft Foundry-projektedben | Mire van szükséged? | Nincs szükség Azure-fiókra, előfizetésre vagy API-kulcsra |
| Azure-előfizetésre és Microsoft Entra ID-bejelentkezésre van szükség | Költség | A saját hardvered |
| A használat pénzbe kerülhet | Ki kezeli a modellt? | Te |

A szolgáltatás. A modelleket közzétett ütemezés szerint vonja ki a forgalomból. [Az alapleckékhez nincs szükség a hosztolt útvonalra. A 20. lecke példajegyzetfüzete helyben futtat egy modellt. A hosztolt modellekről szóló leckék nem kötelezők:](./lessons/4-ComputerVision/X1-MAIVision/README.md) a MAI képgeneráló modell laborfeladata [Azure-fiókot igényel, képenként pénzbe kerül, és éles szolgáltatáson nem tesztelték. Ha hosztolt modellt próbálsz ki, először ellenőrizd a](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kivonási ütemezést

## és nézd meg a leckében, melyik modell aktuális.

### Mielőtt belevágsz

- **Amit tudnod kell.** Python-alapok
- **Legyél képes rövid szkriptek olvasására: változók, ciklusok, függvények, listák. Nem kell szakértőnek lenned..** Középiskolai matematika
- **Az átlag, az egyszerű valószínűségszámítás és a grafikon fogalma elegendő a kezdéshez. A leckék menet közben a többit is elmagyarázzák, a gradienscsökkentést is beleértve..** Kíváncsiság

Módosítani fogod a kódot, és megnézed, mi történik.

### A kurzus nem tanít mély matematikát. A README tankönyvet ajánl ehhez.

1. Állítsd be a számítógépedet [Olvasd el az „Első lépések a tananyaggal” című részt](./lessons/0-course-setup/setup.md).
2. Kövesd a(z) [A kód futtatása](./lessons/0-course-setup/how-to-run.md)útmutatót. A helyi útvonal a minicondát és egy nevű környezetet használ `ai4beg`.
3. Használj Python 3.11-et vagy 3.12-t. A [hibaelhárítási útmutató](./troubleshoot.md) szerint a rögzített Keras-, TensorFlow- és Gensim-verziók nem telepíthetők régebbi vagy újabb Python-kiadásokra.
4. Az egymással nem kompatibilis leckefüggőségeket külön környezetekben tartsd, ahogyan „A kód futtatása” oldal is javasolja.

Ha egyelőre nem szeretnél semmit telepíteni, elolvashatod a leckéket a GitHubon, és megnézheted a jegyzetfüzetekben mentett kimeneteket.

### Mit jelentenek az útmutatóban használt nehézségi szintek?

A leckék nem jelölik meg saját nehézségi szintjüket. Ez az útmutató három kategóriát használ a tervezés megkönnyítésére:

| Kategória | Jelentés |
| -- | -- |
| Kezdő | Többnyire olvasás és kisebb kódmódosítások. Gyorsan fut laptopon. |
| Középhaladó | Modellt tanítasz be, vagy nagyobb adatkészlettel dolgozol. Számíts várakozásra. |
| Haladó | Sokat segíthetnek a kiegészítő könyvtárak, a nagyméretű letöltések vagy egy GPU. |

### Az időbecslésekről

Az útmutatóban szereplő időtartamok tervezési becslések, nem ígéretek. A lecke olvasnivalóinak és jegyzetfüzeteinek mennyiségén alapuló tartományok. A becslések a következőket feltételezik:

- Egy lecke oldalának elolvasása és a kvízek kitöltése: 20–40 perc.
- Egy jegyzetfüzet feldolgozása: 45–90 perc.
- Laborfeladatok: további 1–3 óra.

Nem tartalmazzák a beállítást, az adatkészletek és modellek letöltését, illetve a hosszú tanítási futásokat. Az időigény a hardveredtől függ.

### Kvízek

Minden leckéhez tartozik egy előadás előtti és egy előadás utáni kvíz. Ezeknek nincs nagy tétjük. Az első kvíz felkészít a témára, a második pedig segít megjegyezni a tanultakat. Az összes kvíz az [online kvízalkalmazásban](https://ff-quizzes.netlify.app/)található, és minden lecke a saját kvízére hivatkozik. A kvízalkalmazást helyben is futtathatod a `etc/quiz-app` mappából, ahogyan azt a [kurzus README-fájlja](./README.md#quizzes) ismerteti.

### Mi kerülhet pénzbe?

- A saját számítógépeden végzett alapkurzushoz nincs szükség fizetős szolgáltatásra.
- A hosztolt modelleket használó útvonalak nem kötelezők, és terhelhetik az Azure-előfizetésedet. A MAI-képlabor képenként pénzbe kerül.
- A felhőbeli GPU-gépek (például az Azure virtuális gépei) szintén pénzbe kerülhetnek. Ellenőrizd az árakat, és állítsd le a gépet, amikor végeztél.

## Tanulási út

Az útvonal a kurzus szakaszait követi. Minden táblázatban a „Ezt végezd el” oszlop a leckemappában szereplő tevékenységeket sorolja fel. A(z) **Opcionális** vagy **Extra** jelölésű elemek kihagyhatók.

Minden leckénél jól beválik az alábbi [önálló tanulási lépések](./lessons/0-course-setup/setup.md) rutinja:

1. Töltsd ki az előadás előtti kvízt.
2. Olvasd el a lecke oldalát.
3. Futtass egy notebookot, és próbáld ki benne a kihívást.
4. Töltsd ki az előadás utáni kvízt.
5. Végezd el a labort vagy a feladatot, ha van ilyen.

### 1. szakasz: Alapok (1. és 2. lecke)

**Cél:** Értsd meg, mi a mesterséges intelligencia, hogyan fejlődött, és hogyan jelenítik meg a szimbolikus MI-rendszerek a tudást.

**Előfeltétel:** Az 1. lecke elolvasásához nincs szükség beállításra. A 2. leckében notebookok vannak, ezért előbb végezd el a [beállítást](#set-up-your-computer) .

| Sorrend | Lecke | Teendő | Keretrendszerek | Becsült idő |
| -- | -- | -- | -- | -- |
| 1 | [Bevezetés a mesterséges intelligenciába és annak történetébe](./lessons/1-Intro/README.md) | Kvízek, olvasnivaló, kihívás. Feladat (nem kötelező): [Game Jam](./lessons/1-Intro/assignment.md), egy rövid esszé. | Nincs | 20–40 perc, az esszére további kb. 1 óra |
| 2 | [Tudásreprezentáció és szakértői rendszerek](./lessons/2-Symbolic/README.md) | Kvízek, olvasnivaló. Notebookok: [Állatok](./lessons/2-Symbolic/Animals.ipynb) (szakértői rendszer), [Családi ontológia](./lessons/2-Symbolic/FamilyOntology.ipynb), [Fogalmi gráf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Feladat (nem kötelező): [Ontológia létrehozása](./lessons/2-Symbolic/assignment.md). | Nincs | 2–4 óra mindhárom notebookra |

**Ellenőrzőpont.** Akkor lépj tovább, ha képes vagy:

- Elmagyarázni a gyenge és az erős MI közötti különbséget, és bemutatni a Turing-tesztet.
- Megkülönböztetni a MI felülről lefelé és alulról felfelé irányuló megközelítését.
- Elmagyarázni a szakértői rendszerben alkalmazott előre- és visszakövetkeztetés közötti különbséget.
- Leírni, mi az ontológia, és mondani rá egy egyszerű példát.

### 2. szakasz: Neurális hálózatok (3–5. lecke)

**Cél:** Építs fel kézzel egy neurális hálózatot, majd nézd meg, hogyan könnyítik meg ezt a keretrendszerek. Tanuld meg felismerni a túlillesztést.

**Előfeltétel:** A Python és a Jupyter működjön a számítógépeden. Most válassz a TensorFlow és a PyTorch közül.

| Sorrend | Lecke | Teendő | Keretrendszerek | Becsült idő |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kvízek, olvasnivaló, [Perceptron notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Labor: [többosztályos osztályozás](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Egy notebook | 1–2 óra, a labor további 1–3 óra |
| 4 | [Többrétegű perceptron és saját keretrendszer létrehozása](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kvízek, olvasnivaló, [OwnFramework notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Labor: [MNIST a saját keretrendszereddel](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Egy notebook | 1–2 óra, a labor további 1–3 óra |
| 5 | [Bevezetés a keretrendszerekbe és a túlillesztésbe](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kvízek, olvasnivaló. Az alábbiak egyike: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow Keras használatával](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), vagy [Keras (magas szintű)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Labor: [osztályozás PyTorch vagy TensorFlow használatával](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5–3 óra, a labor további 1–3 óra |

A [szakasz áttekintése](./lessons/3-NeuralNetworks/README.md) bemutatja a neuron modelljét. Ha gyorsabban szeretnél haladni, az 5. lecke szerint kihagyhatod az alacsony szintű notebookokat, és rögtön a magas szintűvel kezdhetsz.

**Ellenőrzőpont.** Akkor lépj tovább, ha képes vagy:

- Leírni a mesterséges neuront bemenetek, súlyok és egy aktivációs függvény segítségével.
- Saját szavaiddal elmagyarázni, mit csinál a gradienscsökkenés és a visszaterjesztés.
- Modellt tanítani az MNIST számjegyein, és megadni a pontosságát.
- Elmondani, hogyan lehet felismerni a túlillesztést, és megnevezni egy módszert a csökkentésére.

### 3. szakasz: Számítógépes látás (6–12. lecke, valamint kiegészítő anyagok)

**Cél:** Dolgozz képekkel: dolgozd fel, osztályozd és generáld őket, keress rajtuk objektumokat, és címkézd fel a képpontokat.

**Előfeltétel:** Magabiztosan teljesítsd a 2. szakasz ellenőrzőpontját. Az itt található notebookok közül több adatkészleteket vagy előtanított modelleket tölt le.

| Sorrend | Lecke | Teendő | Keretrendszerek | Becsült idő |
| -- | -- | -- | -- | -- |
| 6 | [Bevezetés a számítógépes látásba. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Labor: [mozgás észlelése optikai áramlással](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1–2 óra, a labor további 1–3 óra |
| 7 | [Konvolúciós neurális hálózatok](./lessons/4-ComputerVision/07-ConvNets/README.md) | Egy notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) vagy [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Olvasnivaló: [CNN-architektúrák](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Labor: [háziállatok arca](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1–2 óra, a labor további 1–3 óra |
| 8 | [Előtanított hálózatok és transzfertanulás](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Egy notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) vagy [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Olvasnivaló: [Tanítási trükkök](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Kiegészítő: [Ellenséges macska](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Labor: [Oxfordi háziállatok](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5–3 óra, a labor további 1–3 óra |
| 9 | [Autoenkóderek és VAE-k](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Egy notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) vagy [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). A feladat a TensorFlow-notebook végén található feladat. | PyTorch, TensorFlow | 1–2 óra |
| 10 | [Generatív ellenséges hálózatok és stílustranszfer](./lessons/4-ComputerVision/10-GANs/README.md) | Egy notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) vagy [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Nem kötelező: [Stílustranszfer](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5–3 óra |
| 11 | [Objektumfelismerés](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | A két notebook különböző dolgokat tanít: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) és [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Labor: [fejfelismerés](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1–2 óra notebookonként, a labor további 1–3 óra |
| 12 | [Szemantikus szegmentálás. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Egy notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) vagy [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Labor: [testszeletelés](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), ehhez manuálisan kell letölteni egy adatkészletet a Kaggle-ről. | PyTorch, TensorFlow | 1–2 óra, a labor további 1–3 óra |
| Nem kötelező | [Képek generálása és szerkesztése egy MAI képgeneráló modellel](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Tárhelyszolgáltatón fut, Azure-fiók szükséges hozzá, képenként díjköteles, és nincs élőben ellenőrizve. Az aktuális modellt lásd a leckében. | Tárhelyszolgáltatón futó modell | 1–2 óra, plusz az Azure beállítása |
| Kiegészítő | [Multimodális hálózatok, CLIP és VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Lásd a leckét | 1–2 óra |

Megjegyzések ehhez a szakaszhoz:

- A 15. lecke a következőt is bemutatja: [Word2Vec és FastText tanítása Gensimmel](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Saját vektorokat tanít, majd összehasonlítja őket egy hírosztályozóban. Használd a hozzá tartozó [külön követelményfájlokat](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) Python 3.11 vagy 3.12 használatával.
- A [9. lecke README-fájlja](./lessons/4-ComputerVision/09-Autoencoders/README.md) szerint a TensorFlow-notebook VAE-része olyan régi API-kat használ, amelyeket a Keras 3 nem támogat, és ehelyett egy Keras-példát javasol.
- A [11. lecke README-fájlja](./lessons/4-ComputerVision/11-ObjectDetection/README.md) a YOLO-cikkeket történeti anyagként jelöli. Az alapötletek megismeréséhez olvasd el őket.
- A MAI labor képeket hoz létre és szerkeszt. Nem végez osztályozást vagy felismerést, ezért nem helyettesíti a 7–12. leckét.

**Ellenőrzőpont.** Akkor lépj tovább, ha képes vagy:

- Képet betölteni az OpenCV-vel, és egyszerű szűrőt vagy műveletet alkalmazni rá.
- Elmagyarázni, mit csinálnak a konvolúciós hálózat szűrői, és mi a piramisarchitektúra.
- Leírni a transzfertanulást, és egy előtanított hálózatot jellemzőkinyerőként használni.
- Elmagyarázni, hogyan tanul egymással szemben a generátor és a diszkriminátor.
- Meghatározni az IoU-t és a nem maximális elnyomást, valamint elmondani, mivel egészíti ki a szegmentálás az objektumfelismerést.

### 4. szakasz: Természetesnyelv-feldolgozás (13–20. lecke)

**Cél:** Alakítsd a szöveget számokká, tanulj szóbeágyazásokat, majd lépj tovább a rekurrens hálózatoktól a transzformerekig és a nyelvi modellekig.

**Előfeltétel:** Olvasd el a [NLP-szakasz README-fájl](./lessons/5-NLP/README.md) tartalmát, mielőtt bármit telepítenél. Ismerteti a könyvtárakkal kapcsolatos tudnivalókat és a GPU-memóriára vonatkozó tippeket. Azt írja, hogy a leckék követelményfájljai elavultak, ezért ne telepítsd őket változtatás nélkül.

| Sorrend | Lecke | Teendő | Keretrendszerek | Becsült idő |
| -- | -- | -- | -- | -- |
| 13 | [Szövegreprezentáció. BoW és TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Egy notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) vagy [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Feladat: [notebookok](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1–2 óra |
| 14 | [Beágyazások. Word2Vec és GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Egy notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) vagy [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Feladat: [notebookok](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1–2 óra |
| 15 | [Nyelvmodellezés](./lessons/5-NLP/15-LanguageModeling/README.md) | Egy CBoW-notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) vagy [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Labor: [skip-gram modell tanítása](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1–2 óra, a labor további 1–3 óra |
| 16 | [Rekurrens neurális hálózatok](./lessons/5-NLP/16-RNN/README.md) | Egy notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) vagy [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Feladat: [notebookok](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1–2 óra |
| 17 | [Generatív rekurrens hálózatok](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Egy notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) vagy [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Labor: [szöveggenerálás szó szintjén](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1–2 óra, a labor további 1–3 óra |
| 18 | [Transzformerek és BERT](./lessons/5-NLP/18-Transformers/README.md) | Egy notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) vagy [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Feladat: [lásd a leckét](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1–2 óra |
| 19 | [Név szerinti entitások felismerése](./lessons/5-NLP/19-NER/README.md) | [NER notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Labor: [orvosi entitások](./lessons/5-NLP/19-NER/lab/README.md), ehhez regisztráció után kell letöltened egy adatkészletet. | Csak TensorFlow | 1–2 óra, a labor további 1–3 óra |
| 20 | [Előtanított nagy nyelvi modellek](./lessons/5-NLP/20-LangModels/README.md) | [GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Helyben futtat egy modellt. A leckében ismertetett, tárhelyszolgáltatón futó megoldás nem kötelező. | Csak PyTorch | 1–2 óra |

Megjegyzések ehhez a szakaszhoz:

- A 20. lecke több modellt is történeti példaként említ. Ezek bemutatják a terület fejlődését. Egy jelenleg elérhető, tárhelyszolgáltatón futó modellért lásd a leckét és az abban hivatkozott kivezetési ütemtervet.
- Az NLP-rész README-fájlja nagy modellekhez GPU-t javasol, és tippeket ad a GPU-memóriaproblémák megoldásához.

**Ellenőrzőpont.** Akkor állsz készen a továbblépésre, ha képes vagy:

- Egy mondatból zsákmodell- vagy TF-IDF-vektort készíteni, és elmagyarázni, miért csökkenti a TF-IDF a gyakori szavak súlyát.
- Elmagyarázni, mi az a szóbeágyazás, és előre betanított beágyazásokat használni.
- Bemutatni, hogyan őrzi meg a korábbi szavakra vonatkozó információt egy rekurrens cella, illetve egy LSTM.
- Magas szinten elmagyarázni az önfigyelmet, és megmondani, miben különbözik a BERT egy rekurrens hálózattól.
- Elmondani, mit mér a perplexitás, és mi a különbség egy helyi és egy hosztolt modell között.

### 5. szakasz: Egyéb technikák (21–23. lecke)

**Cél:** Ismerj meg a neurális hálózatok fő irányzatán kívüli megközelítéseket: evolúciót, jutalomalapú tanulást és ügynökcsoportokat.

**Előfeltétel:** A 21. és a 23. leckéhez alig van szükség a korábbi szakaszok ismeretére. A 22. lecke a neurális hálózatokról szóló leckékre épül.

| Sorrend | Lecke | Feladat | Keretek | Becsült idő |
| -- | -- | -- | -- | -- |
| 21 | [Genetikus algoritmusok](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetikus algoritmusos notebook](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Feladat: [Diofantoszi egyenlet](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Egy notebook | 1–2 óra |
| 22 | [Mély megerősítéses tanulás](./lessons/6-Other/22-DeepRL/README.md) | Egy CartPole-notebook: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) vagy [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Labor: [taníts be egy Mountain Cart](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 óra, a laborral együtt +1–3 óra |
| 23 | [Többügynökös rendszerek](./lessons/6-Other/23-MultiagentSystems/README.md) | Olvasnivaló és NetLogo-modellek. Feladat: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Nincs | 1–2 óra |

A 22. lecke a Gymnasiumot használja. Miután kipróbáltál egy policy gradient- vagy actor–critic-notebookot, hasonlítsd össze a [PyTorch-beli Deep Q-hálózatokkal](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), amelyek megtanulják az egyes műveletek értékét. Szánj további időt a 400 tanítási epizódra. A környezet képernyőn való megjelenítéséhez további könyvtárakra és egy kijelzőre van szükség. Egyetlen, rögzített véletlenmaggal végzett futás eredménye nem bizonyítja, hogy a módszer több futás során is megbízható.

**Ellenőrzőpont.** Akkor állsz készen a továbblépésre, ha képes vagy:

- Leírni a genetikus algoritmus lépéseit: populáció, szelekció, keresztezés és mutáció.
- Saját szavaiddal elmagyarázni, mi a policy és a jutalom a megerősítéses tanulásban.
- Futtatni egy Gymnasium-környezetet, és leírni, mit figyel meg és mit tesz az ügynök.
- Leírni, mit szimulál egy NetLogo-modell, és mik a korlátai.

### 6. szakasz: Etika (24. lecke)

**Cél:** Ismerd meg a felelős MI alapelveit, és azt, miért fontosak az általad készített megoldások szempontjából.

**Előfeltétel:** A lecke szövege szerint ekkorra már majdnem befejezted a kurzust, ezért ez a lecke utolsóként működik a legjobban. Ha szeretnéd, korábban is elolvashatod.

| Sorrend | Lecke | Feladat | Keretek | Becsült idő |
| -- | -- | -- | -- | -- |
| 24 | [MI-etika és felelős MI](./lessons/7-Ethics/README.md) | Kvízek, olvasnivaló és a kapcsolódó Microsoft Learn-tanulási útvonal önálló tanuláshoz. | Nincs | 20–40 perc |

**Ellenőrzőpont.** Akkor állsz készen a kurzus befejezésére, ha képes vagy:

- Megnevezni a leckében bemutatott felelős MI hat alapelvét, és mindegyikre példát mondani.
- Elmagyarázni, miért nem garantálja önmagában az adatok kiegyensúlyozása a méltányosságot.
- Megnevezni a Responsible AI Toolbox két eszközét.

## Tanulási tippek

1. **Indítsd újra, és futtasd az összes cellát.** Mielőtt megbízol egy notebookban, indítsd újra a kernelt, és futtasd le az összes cellát az elejétől. A futtatási útmutató ezt javasolja, mert a korábbi kimenetek nem mutatják meg, hogy a jelenlegi kód működik-e.
2. **Egyszerre csak egy dolgot változtass meg.** Sok notebookban vannak olyan feladatok, amelyek a kód módosítására kérnek. Változtass meg egy beállítást, futtasd le, és jegyezd fel, mi változott.
3. **Vezess tanulási naplót.** Minden lecke után írj három sort: mit tanultál, mi okozott nehézséget, és mit szeretnél legközelebb kipróbálni.
4. **Töltsd ki a kvízeket.** Az első kvíz megmutatja, mire érdemes figyelned. A másodikból kiderül, mi maradt meg.
5. **Válassz egy keretrendszert.** A leckék szerint egyetlen keretrendszert is követhetsz. Ha menet közben váltasz, nehéz lesz összehasonlítani az eredményeket.
6. **Használj kisebb beállítást, ha a tanítás lassú.** A hibaelhárítási útmutató mintadatok használatát javasolja, az NLP README-fájlja pedig kisebb minibatch-méretet ajánl, ha elfogy a memória. Ha nem tudsz várni, nézd meg a notebookban mentett kimeneteket.
7. **Olvasd el, mielőtt futtatod.** Futtatás előtt nézd át a kódot, és ne tölts be olyan forrásból notebookokat vagy modellfájlokat, amelyekben nem bízol.
8. **Tartsd külön a környezeteket.** Ha egy leckéhez más könyvtárverzióra van szükség, hozz létre új környezetet. Ne frissíts mindent a kurzus környezetében.

## Tanulj tovább

### Microsoft Learn

A kurzus README-fájlja az alábbi modulokra és gyűjteményekre mutat:

- [A kurzushoz tartozó Microsoft Learn-gyűjtemény](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Bevezetés a számítógépes látásba TensorFlow használatával](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Bevezetés a természetesnyelv-feldolgozásba TensorFlow használatával](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [A felelős MI alapelveinek és gyakorlatainak alkalmazása](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Ismerkedés az MI-alkalmazásokkal és -ügynökökkel az Azure-ban](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Generatív MI-alkalmazások fejlesztése a Microsoft Foundryban](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Egyéb tantervek

A kurzus README-fájlja ugyanattól a csapattól származó kapcsolódó kurzusokat sorol fel. Ezek jó következő lépések lehetnek:

| Ha ezt szeretnéd megtanulni… | Próbáld ki |
| -- | -- |
| Klasszikus gépi tanulás | [ML kezdőknek](https://aka.ms/ml-beginners) |
| Adatok kezelése | [Adattudomány kezdőknek](https://aka.ms/datascience-beginners) |
| Generatív MI-alkalmazások | [Generatív MI kezdőknek](https://github.com/microsoft/generative-ai-for-beginners) |
| Ügynökök | [MI-ügynökök kezdőknek](https://github.com/microsoft/ai-agents-for-beginners) |
| A Model Context Protocol | [MCP kezdőknek](https://github.com/microsoft/mcp-for-beginners) |

A teljes listáért nézd meg az „Egyéb tantervek” című részt a [kurzus README-fájlja](./README.md) dokumentumban.

### Közösség

- Csatlakozz a [Microsoft Foundry Discord-szerverhez](https://discord.gg/nTYy5BXMWG) és ismerkedj meg más tanulókkal.
- Termékekkel kapcsolatos kérdéseidet tedd fel a [Microsoft Foundry fejlesztői fórumon](https://aka.ms/foundry/forum).
- Csatlakozz a [kurzushoz kapcsolódó beszélgetésekhez](https://github.com/microsoft/AI-For-Beginners/discussions) vagy [jelezz egy problémát](https://github.com/microsoft/AI-For-Beginners/issues) , ha hibát találsz.

## Gyakori problémák

Ezek a bejegyzések a [hibaelhárítási útmutatóban](./troubleshoot.md)találhatók. A teendőkért először ott nézz körül.

| Ha ezt látod… | Olvasd el |
| -- | -- |
| `ModuleNotFoundError` vagy importálási hibák, illetve nem megfelelő Python-verzió | Python-környezeti problémák (2. tétel) |
| `jupyter: command not found` | A Jupyter nincs telepítve (3. tétel) |
| Verzióütközések vagy inkompatibilis csomagokra vonatkozó figyelmeztetések | Függőségek verzióütközései (4. tétel) |
| Hiányzó konfiguráció vagy `KeyError` egy beállításhoz | Nincsenek beállítva a környezeti változók (5. tétel) |
| Nem nyílik meg egy notebook | A notebook nem nyílik meg vagy nem fut (6. tétel) |
| A kernel összeomlik vagy újraindul, illetve elfogy a memória | A kernel összeomlik vagy lefagy (7. tétel) |
| Lassú notebookok | Lassan futó notebookok (8. tétel) |
| A klónozás nem sikerül | A tárház klónozása nem működik megfelelően (1. tétel) |

Még mindig elakadtál? Először keress a [meglévő problémák között](https://github.com/microsoft/AI-For-Beginners/issues) , majd nyiss új problémát a lecke nevével és a teljes hibaüzenettel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->