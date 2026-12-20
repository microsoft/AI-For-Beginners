# Vodnik za učenje

Ta vodnik vam pomaga načrtovati učenje v okviru tečaja AI za začetnike. Pokaže vam, kje začeti, kaj početi pri vsaki lekciji, koliko časa si vzeti in kako vedeti, da ste pripravljeni na naslednjo stopnjo. Ne nadomešča lekcij. Strani posameznih lekcij in zvezki ostajajo primarni vir informacij.

Preverjanje povezav: povezave v tem vodniku so bile preverjene 11. decembra 2026.

Sorodne strani: [README tečaja](./README.md), [vodnik za odpravljanje težav](./troubleshoot.md)in [vodnik za nastavitev](./lessons/0-course-setup/setup.md).

## Kazalo

- [Izberite svojo pot](#choose-your-path)
- [Preden začnete](#before-you-begin)
- [Učna pot](#learning-path)
- [Nasveti za učenje](#study-tips)
- [Nadaljujte z učenjem](#keep-learning)
- [Pogoste težave](#common-problems)

## Izberite svojo pot

Izberite vrstico, ki vas najbolje opiše. Svojo pot lahko kadar koli spremenite.

| Če ste ... | Začnite tukaj | Nato |
| -- | -- | -- |
| novi v svetu umetne inteligence | [Lekcija 1](./lessons/1-Intro/README.md), nato sledite [učni poti](#learning-path) po vrsti | Predelajte po eno lekcijo naenkrat. Rešite kvize in pri vsaki lekciji predelajte en zvezek. |
| imate malo časa | spodnji [hitri učni načrt](#fast-track) spodaj | Pozneje se vrnite k lekcijam, ki ste jih izpustili. |
| že dobro obvladate strojno učenje | [Strojno učenje že poznate?](#already-know-ml) spodaj | Na hitro preglejte lekcije, ki jih poznate. Ustavite se pri zvezkih, ki so vam novi. |
| nimate grafične kartice ali računa v oblaku | [Brez grafične kartice in računa v oblaku](#no-gpu-no-cloud-account) spodaj | Začnite lokalno. Za začetek ne potrebujete računa. |
| se odločate med TensorFlow in PyTorch | [TensorFlow ali PyTorch?](#tensorflow-or-pytorch) spodaj | Izberite enega in se ga držite. |
| vas zanimajo gostovani jezikovni modeli | [Lokalni ali gostovani modeli](#local-or-hosted-ai-models) spodaj | Najprej predelajte temeljne lekcije. Gostovani modeli niso obvezni. |

### Novi v svetu umetne inteligence

1. Preberite razdelek [Preden začnete](#before-you-begin) v tem vodniku.
2. Neobvezno ogrevanje: [primeri za začetnike](./examples/README.md) so kratki samostojni programi. Na tej strani preverite, katero različico Pythona zahtevajo. Zvezki tečaja potrebujejo Python 3.11 ali 3.12.
3. Sledite [učni poti](#learning-path) od 1. lekcije naprej. Tečaj je načrtovan za 12 tednov, približno dve lekciji na teden, vendar lahko napredujete počasneje.

### Hitri učni načrt

To zaporedje ohranja rdečo nit skozi tečaj: osnove nevronskih mrež, računalniški vid, besedilo, jezikovni modeli in etika. Izpušča simbolno lekcijo, lekcijo o izdelavi lastnega ogrodja in poznejše lekcije o računalniškem vidu.

| Vrstni red | Lekcija | Zakaj je vključena v hitri učni načrt |
| -- | -- | -- |
| 1 | [Lekcija 1: Uvod v umetno inteligenco in njena zgodovina](./lessons/1-Intro/README.md) | Predstavi besedišče, potrebno za vse ostalo. |
| 2 | [Lekcija 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Vaš prvi model, ki se uči. |
| 3 | [Lekcija 5: Uvod v ogrodja in preprileganje](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Predstavi izbrano ogrodje in preprileganje. |
| 4 | [Lekcija 7: Konvolucijske nevronske mreže](./lessons/4-ComputerVision/07-ConvNets/README.md) | Osrednja zamisel sodobnih modelov za slike. |
| 5 | [Lekcija 8: Prednaučene mreže in prenos učenja](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Večina projektov se začne s ponovno uporabo obstoječih modelov. |
| 6 | [Lekcija 13: Predstavitev besedila](./lessons/5-NLP/13-TextRep/README.md) | Kako se besedilo pretvori v števila. |
| 7 | [Lekcija 14: Vektorske vložitve](./lessons/5-NLP/14-Embeddings/README.md) | Besede kot vektorji. |
| 8 | [Lekcija 16: Rekurentne nevronske mreže](./lessons/5-NLP/16-RNN/README.md) | Modeli za zaporedja. |
| 9 | [Lekcija 18: Transformerji](./lessons/5-NLP/18-Transformers/README.md) | Arhitektura, ki poganja današnje jezikovne modele. |
| 10 | [Lekcija 20: Prednaučeni veliki jezikovni modeli](./lessons/5-NLP/20-LangModels/README.md) | Uporaba prednaučenega jezikovnega modela. |
| 11 | [Lekcija 24: Etika umetne inteligence in odgovorna UI](./lessons/7-Ethics/README.md) | Te lekcije ne izpustite. |

Ocenjeni čas za celotno zaporedje: približno 12 do 21 ur, brez laboratorijskih vaj. Ocene so pojasnjene v razdelku [Preden začnete](#before-you-begin).

### Strojno učenje že poznate?

Tečaj lahko začnete sredi vsebine. Lekcije temeljijo na zamislih iz razdelka III (nevronske mreže), zato najprej na hitro preglejte lekcije od 3 do 5. Lekcija 5 predstavi zvezke za ogrodja, zato lahko hitro osvojite slog TensorFlow ali PyTorch, ki se uporablja v tečaju.

| Vaš cilj | Začnite pri | Opombe |
| -- | -- | -- |
| Računalniški vid | [Lekcija 7: Konvolucijske nevronske mreže](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lekcija 6 obravnava obdelavo slik z OpenCV. Predelajte jo, če OpenCV še niste uporabljali. |
| Obdelava naravnega jezika | [Lekcija 13: Predstavitev besedila](./lessons/5-NLP/13-TextRep/README.md) | Najprej preberite [README razdelka NLP](./lessons/5-NLP/README.md) . V njem so navedene posebnosti knjižnic. |
| Jezikovni modeli | [Lekcija 18: Transformerji](./lessons/5-NLP/18-Transformers/README.md), nato [Lekcija 20](./lessons/5-NLP/20-LangModels/README.md) | Lekciji 14 in 16 sta koristna podlaga. |
| Učenje z okrepitvijo, genetski algoritmi ali agenti | [Razdelek VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Te lekcije so večinoma neodvisne od drugih. |

### Brez grafične kartice in računa v oblaku

Celoten tečaj lahko opravite na svojem računalniku. Stran [Kako zagnati kodo](./lessons/0-course-setup/how-to-run.md) pojasnjuje, da lahko tečaj opravite brez računa Azure, naročnine ali ključa API za model.

- Začnite z zgodnjimi lekcijami. Uporabljajo majhne primere.
- Poznejše lekcije o računalniškem vidu in NLP učijo večje modele. V besedilu lekcije piše, da nekaterih opravil »ni mogoče zlahka rešiti s procesorjem« (Lekcija 8), README razdelka NLP pa za velike modele priporoča grafično kartico. Če je učenje počasno, uporabite manjšo možnost (glejte [Nasveti za učenje](#study-tips)) ali preberite shranjeni izpis zvezka, namesto da ga znova zaženete.
- TensorFlow 2.11 in novejše različice v sistemu Windows brez dodatnih orodij ne podpirajo grafičnih kartic CUDA. Stran z navodili za zagon predlaga WSL2, Linux ali uporabo procesorja.
- Binder omejuje dostop do nekaterih spletnih mest, zato lahko zvezki, ki prenašajo nabore podatkov ali modele, tam odpovejo.
- Na voljo so brezplačne možnosti uporabe grafične kartice, kot je Google Colab, vendar jih za začetek ne potrebujete.

### TensorFlow ali PyTorch?

Večina lekcij ponuja različici zvezka za obe ogrodji. V lekciji 5 piše, da lahko izberete želeno ogrodje in predelate samo ustrezne zvezke. Vseeno vsaj eno različico v celoti preberite, saj zvezki vsebujejo tudi teorijo.

| Lekcija | Kaj je na voljo |
| -- | -- |
| 2, 3, 4, 6, 21 | Ni ločenih različic za PyTorch in TensorFlow. Ti zvezki ne uvažajo nobenega od teh ogrodij. |
| 5 | PyTorch, TensorFlow s Keras (nizkonivojski), in Keras (visokonivojski). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Zvezek za PyTorch in zvezek za TensorFlow. |
| 8 | Prenos učenja s PyTorch in TensorFlow. Zvezek »Adversarial Cat« je na voljo samo za TensorFlow. |
| 11 | Dva zvezka, ki učita različne stvari. Zvezek za TensorFlow obravnava naiven pristop s ploščicami in regresijo omejevalnih okvirjev v Keras. Zvezek za PyTorch sestavi IoU, nemaksimalno dušenje in povprečno natančnost ter zažene prednaučeni detektor. Preberite oba. |
| 19 | Samo TensorFlow. |
| 20 | Samo PyTorch. |
| 23, 24 | Brez ogrodja. Lekcija 23 uporablja NetLogo. Lekcija 24 je namenjena branju. |

Pred namestitvijo česar koli preverite stran lekcije. Lekcije NLP imajo na primer eno datoteko z zahtevami za zvezke PyTorch in drugo za zvezke TensorFlow, zvezek TensorFlow za prepoznavanje poimenovanih entitet pa potrebuje nabor podatkov, ki ga morate najprej prenesti s Kaggle.

### Lokalni ali gostovani modeli umetne inteligence

To ustreza razdelku »Izberite svojo pot« v [README tečaja](./README.md).

| | Lokalna pot (začnite tukaj) | Gostovana pot (neobvezno) |
| -- | -- | -- |
| Kje se model izvaja | V vašem računalniku | V vašem projektu Microsoft Foundry |
| Kaj potrebujete | Brez računa Azure, naročnine ali ključa API | Naročnino Azure in prijavo z Microsoft Entra ID |
| Stroški | Vašo strojno opremo | Uporaba je lahko plačljiva |
| Kdo upravlja model | Vi | Storitev. Modele umakne iz uporabe po objavljenem urniku. |

Za temeljne lekcije gostovana pot ni potrebna. Primer zvezka v lekciji 20 zažene model lokalno. Lekcije o gostovanih modelih niso obvezne: [laboratorijska vaja z slikovnim modelom MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) potrebuje račun Azure, vsaka slika je plačljiva, vaja pa ni bila preizkušena z delujočo storitvijo. Če preizkusite gostovani model, najprej preverite [urnik umika iz uporabe](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) in si oglejte lekcijo za informacije o trenutno uporabljenem modelu.

## Preden začnete

### Kaj morate vedeti

- **Osnove Pythona.** Znati morate brati kratke skripte: spremenljivke, zanke, funkcije in sezname. Ni vam treba biti strokovnjak.
- **Matematika na srednješolski ravni.** Za začetek zadostujejo povprečja, osnovna verjetnost in pojem grafa. Lekcije sproti razložijo preostalo, tudi gradientni spust.
- **Radovednost.** Spreminjali boste kodo in opazovali, kaj se zgodi.

Tečaj ne poučuje zahtevnejše matematike. README za to priporoča učbenik.

### Nastavite računalnik

1. Preberite [Uvod v ta učni načrt](./lessons/0-course-setup/setup.md).
2. Upoštevajte navodila v razdelku [Kako zagnati kodo](./lessons/0-course-setup/how-to-run.md). Lokalna pot uporablja miniconda in okolje z imenom `ai4beg`.
3. Uporabite Python 3.11 ali 3.12. V [vodniku za odpravljanje težav](./troubleshoot.md) piše, da določenih različic Keras, TensorFlow in Gensim ni mogoče namestiti v starejših ali novejših izdajah Pythona.
4. Kot svetujejo navodila za zagon, nezdružljive odvisnosti lekcij namestite v ločena okolja.

Če za zdaj ne želite ničesar namestiti, lahko lekcije berete na GitHubu in si ogledate shranjene izpise v zvezkih.

### Pomen ravni v tem vodniku

Lekcije niso označene z ravnmi. Ta vodnik uporablja tri oznake kot pomoč pri načrtovanju:

| Oznaka | Pomen |
| -- | -- |
| Začetna | Večinoma branje in manjše spremembe kode. Deluje hitro na prenosniku. |
| Srednja | Učili boste model ali delali z večjim naborom podatkov. Računajte na čakanje. |
| Napredna | Dodatne knjižnice, veliki prenosi ali grafična kartica so zelo koristni. |

### O časovnih ocenah

Vsi časi v tem vodniku so ocene za načrtovanje, ne obljube. Gre za razpone, ki temeljijo na količini branja in številu zvezkov v lekciji. Ocene predvidevajo:

- Branje strani lekcije in reševanje kvizov: 20 do 40 minut.
- Predelavo enega zvezka: 45 do 90 minut.
- Laboratorijske vaje: dodajte 1 do 3 ure.

V ocene niso vključeni nastavitev, prenosi naborov podatkov in modelov ter dolgotrajno učenje. Porabljeni čas je odvisen od vaše strojne opreme.

### Kvizi

Vsaka lekcija ima kviz pred predavanjem in kviz po njem. Nista zelo pomembna za ocenjevanje. Prvi kviz vas pripravi na temo, drugi pa vam jo pomaga ohraniti v spominu. Vsi kvizi so v [spletni aplikaciji za kvize](https://ff-quizzes.netlify.app/), vsaka lekcija pa vsebuje povezavo do svojega kviza. Aplikacijo za kvize lahko zaženete tudi lokalno iz `etc/quiz-app` mape, kot pojasnjuje [README tečaja](./README.md#quizzes) .

### Kaj je lahko plačljivo

- Za temeljni tečaj na svojem računalniku ne potrebujete plačljivih storitev.
- Uporaba gostovanih modelov ni obvezna in se lahko obračuna v okviru vaše naročnine Azure. Laboratorijska vaja s slikovnim modelom MAI se zaračuna za vsako sliko.
- Uporaba grafičnih kartic v oblaku (na primer navideznih računalnikov Azure) je lahko prav tako plačljiva. Preverite cene in po koncu zaustavite računalnik.

## Učna pot

Pot sledi razdelkom tečaja. V vsaki tabeli so pod »Naredite to« navedene dejavnosti iz mape lekcije. Dejavnosti z oznako **Neobvezno** ali **Dodatno** lahko izpustite.

Pri vsaki lekciji se dobro obnesejo [koraki za samostojno učenje](./lessons/0-course-setup/setup.md) :

1. Opravite kviz pred lekcijo.
2. Preberite stran z lekcijo.
3. Zaženite zvezek in v njem poskusite izziv.
4. Opravite kviz po lekciji.
5. Opravite laboratorijsko vajo ali nalogo, če je na voljo.

### 1. stopnja: Osnove (Lekciji 1 in 2)

**Cilj:** Razumeti, kaj je UI, kako se je razvijala in kako simbolna UI predstavlja znanje.

**Predpogoji:** Za branje 1. lekcije ni potrebna nobena nastavitev. 2. lekcija vsebuje zvezke, zato najprej opravite [nastavitev](#set-up-your-computer) .

| Vrstni red | Lekcija | Dejavnost | Ogrodja | Predvideni čas |
| -- | -- | -- | -- | -- |
| 1 | [Uvod v UI in njena zgodovina](./lessons/1-Intro/README.md) | Kvizi, branje, izziv. Naloga (neobvezna): [Game Jam](./lessons/1-Intro/assignment.md), kratek esej. | Brez | 20 do 40 min, poleg tega približno 1 h za esej |
| 2 | [Predstavitev znanja in ekspertni sistemi](./lessons/2-Symbolic/README.md) | Kvizi, branje. Zvezki: [Živali](./lessons/2-Symbolic/Animals.ipynb) (ekspertni sistem), [Družinska ontologija](./lessons/2-Symbolic/FamilyOntology.ipynb), [Konceptni graf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Naloga (neobvezna): [Izdelava ontologije](./lessons/2-Symbolic/assignment.md). | Brez | 2 do 4 h za vse tri zvezke |

**Preverjanje znanja.** Nadaljujte, ko boste znali:

- Pojasniti razliko med šibko in močno UI ter opisati Turingov test.
- Razlikovati med pristopom od zgoraj navzdol in pristopom od spodaj navzgor k UI.
- Pojasniti razliko med sklepanjem naprej in nazaj v ekspertnem sistemu.
- Opisati, kaj je ontologija, in navesti preprost primer.

### 2. stopnja: Nevronske mreže (Lekcije od 3 do 5)

**Cilj:** Ročno izdelati nevronsko mrežo in nato spoznati, kako jo ogrodja poenostavijo. Naučiti se prepoznati preprileganje.

**Predpogoji:** Python in Jupyter morata delovati v vašem računalniku. Zdaj izberite TensorFlow ali PyTorch.

| Vrstni red | Lekcija | Dejavnost | Ogrodja | Predvideni čas |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kvizi, branje, [zvezek Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorijska vaja: [večrazredno razvrščanje](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | En zvezek | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 4 | [Večplastni perceptron in izdelava lastnega ogrodja](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kvizi, branje, [zvezek OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorijska vaja: [MNIST z lastnim ogrodjem](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | En zvezek | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 5 | [Uvod v ogrodja in preprileganje](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kvizi, branje. Eden od: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow s Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), ali [Keras (visokonivojski)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorijska vaja: [razvrščanje s PyTorch ali TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 do 3 h, laboratorijska vaja +1 do 3 h |

Pregled [razdelka](./lessons/3-NeuralNetworks/README.md) predstavi model nevrona. Če želite hitreje napredovati, je v 5. lekciji navedeno, da lahko preskočite nizkonivojske zvezke in preidete neposredno na visokonivojskega.

**Preverjanje znanja.** Nadaljujte, ko boste znali:

- Opisati umetni nevron kot vhodne podatke, uteži in aktivacijsko funkcijo.
- S svojimi besedami pojasniti, kaj počneta gradientni spust in povratno širjenje.
- Učiti model na slikah števk MNIST in navesti njegovo natančnost.
- Povedati, kako zaznati preprileganje, in navesti en način za njegovo zmanjšanje.

### 3. stopnja: Računalniški vid (Lekcije od 6 do 12 in dodatne vsebine)

**Cilj:** Delo s slikami: njihova obdelava, razvrščanje, ustvarjanje, iskanje predmetov na njih in označevanje slikovnih pik.

**Predpogoji:** Dobro obvladati preverjanje znanja 2. stopnje. Več zvezkov tukaj prenese zbirke podatkov ali vnaprej naučene modele.

| Vrstni red | Lekcija | Dejavnost | Ogrodja | Predvideni čas |
| -- | -- | -- | -- | -- |
| 6 | [Uvod v računalniški vid. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Zvezek OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorijska vaja: [zaznavanje gibanja z optičnim tokom](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 7 | [Konvolucijske nevronske mreže](./lessons/4-ComputerVision/07-ConvNets/README.md) | En zvezek: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) ali [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Branje: [arhitekture CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorijska vaja: [obrazi hišnih ljubljenčkov](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 8 | [Vnaprej naučene mreže in prenosno učenje](./lessons/4-ComputerVision/08-TransferLearning/README.md) | En zvezek: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) ali [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Branje: [triki pri učenju](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Dodatno: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorijska vaja: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 do 3 h, laboratorijska vaja +1 do 3 h |
| 9 | [Avtoenkoderji in VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | En zvezek: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) ali [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Naloga je opravilo na koncu zvezka TensorFlow. | PyTorch, TensorFlow | 1 do 2 h |
| 10 | [Generativne nasprotniške mreže in prenos sloga](./lessons/4-ComputerVision/10-GANs/README.md) | En zvezek: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) ali [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Neobvezno: [prenos sloga](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 do 3 h |
| 11 | [Zaznavanje predmetov](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Oba zvezka obravnavata različne vsebine: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) in [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorijska vaja: [zaznavanje glav](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h na zvezek, laboratorijska vaja +1 do 3 h |
| 12 | [Semantična segmentacija. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | En zvezek: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) ali [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorijska vaja: [segmentacija telesa](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), za katero je treba ročno prenesti zbirko podatkov s Kaggle. | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| Neobvezno | [Ustvarjanje in urejanje slik z modelom slik MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Zvezek MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Gostovan, zahteva račun Azure in vsaka slika je plačljiva; ni sproti preverjen. Trenutni model si oglejte v lekciji. | Gostovani model | 1 do 2 h, poleg tega nastavitev Azure |
| Dodatno | [Večmodalne mreže, CLIP in VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Zvezek CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Glejte lekcijo | 1 do 2 h |

Opombe za to stopnjo:

- V 15. lekciji je na voljo tudi [učenje Word2Vec in FastText z Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Naučite svoje vektorje in jih primerjajte v klasifikatorju novic. Uporabite njegove [ločene zahteve](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) s Pythonom 3.11 ali 3.12.
- V [datoteki README za 9. lekcijo](./lessons/4-ComputerVision/09-Autoencoders/README.md) piše, da razdelek VAE v zvezku TensorFlow uporablja stare API-je, ki jih Keras 3 ne podpira, in napotuje na primer za Keras.
- V [datoteki README za 11. lekcijo](./lessons/4-ComputerVision/11-ObjectDetection/README.md) so članki o YOLO označeni kot zgodovinski. Preberite jih zaradi idej.
- Laboratorijska vaja MAI ustvarja in ureja slike. Ne razvršča jih in ne zaznava predmetov, zato ne nadomešča lekcij od 7 do 12.

**Preverjanje znanja.** Nadaljujte, ko boste znali:

- Naložiti sliko z OpenCV in uporabiti preprost filter ali operacijo.
- Pojasniti, kaj počnejo filtri konvolucijske mreže in kaj je piramidna arhitektura.
- Opisati prenosno učenje in uporabiti vnaprej naučeno mrežo kot ekstraktor značilk.
- Pojasniti, kako se generator in diskriminator učita drug proti drugemu.
- Opredeliti IoU in nemaksimalno dušenje ter povedati, kaj segmentacija doda zaznavanju.

### 4. stopnja: Obdelava naravnega jezika (Lekcije od 13 do 20)

**Cilj:** Pretvoriti besedilo v števila, spoznati vdelave besed in nato preiti od ponavljajočih se mrež do transformatorjev in jezikovnih modelov.

**Predpogoji:** Pred nameščanjem česar koli preberite [datoteko README razdelka NLP](./lessons/5-NLP/README.md) . Pojasnjuje posebnosti knjižnic in nasvete za pomnilnik GPU. Navaja, da so datoteke z zahtevami za lekcije zastarele in jih ne smete namestiti nespremenjenih.

| Vrstni red | Lekcija | Dejavnost | Ogrodja | Predvideni čas |
| -- | -- | -- | -- | -- |
| 13 | [Predstavitev besedila. BoW in TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | En zvezek: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) ali [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Naloga: [zvezki](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 14 | [Vdelave. Word2Vec in GloVe](./lessons/5-NLP/14-Embeddings/README.md) | En zvezek: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) ali [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Naloga: [zvezki](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 15 | [Jezikovno modeliranje](./lessons/5-NLP/15-LanguageModeling/README.md) | En zvezek CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) ali [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorijska vaja: [učenje modela skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 16 | [Ponavljajoče se nevronske mreže](./lessons/5-NLP/16-RNN/README.md) | En zvezek: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) ali [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Naloga: [zvezki](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 17 | [Generativne ponavljajoče se mreže](./lessons/5-NLP/17-GenerativeNetworks/README.md) | En zvezek: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) ali [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorijska vaja: [ustvarjanje besedila na ravni besed](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 18 | [Transformatorji in BERT](./lessons/5-NLP/18-Transformers/README.md) | En zvezek: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) ali [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Naloga: [glejte lekcijo](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 19 | [Prepoznavanje poimenovanih entitet](./lessons/5-NLP/19-NER/README.md) | [zvezek NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorijska vaja: [medicinske entitete](./lessons/5-NLP/19-NER/lab/README.md), za kar morate prenesti zbirko podatkov po registraciji. | Samo TensorFlow | 1 do 2 h, laboratorijska vaja +1 do 3 h |
| 20 | [Vnaprej naučeni veliki jezikovni modeli](./lessons/5-NLP/20-LangModels/README.md) | [zvezek GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Model se izvaja lokalno. Gostovana možnost v lekciji je neobvezna. | Samo PyTorch | 1 do 2 h |

Opombe za to stopnjo:

- V 20. lekciji je več modelov predstavljenih kot zgodovina. Prikazujejo razvoj področja. Za aktualni gostovani model si oglejte lekcijo in urnik ukinitve, na katerega se povezava v njej nanaša.
- README za razdelek NLP priporoča uporabo grafičnega procesorja (GPU) pri velikih modelih in podaja nasvete za težave s pomnilnikom GPU.

**Preverjanje znanja.** Pripravljen/-a si za nadaljevanje, ko znaš:

- Stavek pretvoriti v vrečo besed ali vektor TF-IDF in pojasniti, zakaj TF-IDF zmanjša težo pogostih besed.
- Pojasniti, kaj je besedna vdelava, in uporabljati vnaprej naučene vdelave.
- Opisati, kako si rekurzivna celica in celica LSTM zapomnita predhodne besede.
- Na splošno pojasniti mehanizem samopozornosti in povedati, kako se BERT razlikuje od rekurentne mreže.
- Povedati, kaj meri perplexity, ter pojasniti razliko med lokalnim in gostovanim modelom.

### 5. faza: Druge tehnike (Lekcije 21–23)

**Cilj:** Spoznati pristope zunaj glavnega toka nevronskih mrež: evolucijo, učenje z nagrajevanjem in skupine agentov.

**Predznanje:** Lekciji 21 in 23 zahtevata le malo znanja iz prejšnjih faz. Lekcija 22 temelji na lekcijah o nevronskih mrežah.

| Vrstni red | Lekcija | Kaj narediti | Ogrodja | Predvideni čas |
| -- | -- | -- | -- | -- |
| 21 | [Genetski algoritmi](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Beležnica o genetskih algoritmih](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Naloga: [Diofantska enačba](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Ena beležnica | 1 do 2 uri |
| 22 | [Globoko učenje z okrepitvijo](./lessons/6-Other/22-DeepRL/README.md) | Ena beležnica CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) ali [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratorijska vaja: [nauči model za Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 do 3 ure, vaja dodatno 1 do 3 ure |
| 23 | [Večagentni sistemi](./lessons/6-Other/23-MultiagentSystems/README.md) | Branje in modeli NetLogo. Naloga: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Brez | 1 do 2 uri |

Lekcija 22 uporablja Gymnasium. Ko preizkusiš beležnico z učenjem na podlagi gradienta politike ali akter-kritik, jo primerjaj z [globokimi Q-mrežami v PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), ki se naučijo vrednosti posameznega dejanja. Za 400 učnih epizod nameni dodaten čas. Za prikaz okolja na zaslonu so potrebne dodatne knjižnice in zaslon. Rezultati enega zagona z določeno začetno vrednostjo ne dokazujejo zanesljivosti pri več zagonih.

**Preverjanje znanja.** Pripravljen/-a si za nadaljevanje, ko znaš:

- Opisati korake genetskega algoritma: populacijo, selekcijo, križanje in mutacijo.
- S svojimi besedami pojasniti, kaj sta politika in nagrada pri učenju z okrepitvijo.
- Zagnati okolje Gymnasium ter opisati, kaj agent zaznava in kaj počne.
- Opisati, kaj simulira model NetLogo in kakšne so njegove omejitve.

### 6. faza: Etika (Lekcija 24)

**Cilj:** Spoznati načela odgovorne umetne inteligence in razumeti, zakaj so pomembna za to, kar ustvarjaš.

**Predznanje:** Besedilo lekcije pravi, da si na tej točki skoraj končal/-a tečaj, zato je najbolje, da jo opraviš kot zadnjo. Če želiš, jo lahko prebereš tudi prej.

| Vrstni red | Lekcija | Kaj narediti | Ogrodja | Predvideni čas |
| -- | -- | -- | -- | -- |
| 24 | [Etika umetne inteligence in odgovorna umetna inteligenca](./lessons/7-Ethics/README.md) | Kvizi, branje in povezana učna pot Microsoft Learn za samostojno učenje. | Brez | 20 do 40 minut |

**Preverjanje znanja.** Tečaj lahko zaključiš, ko znaš:

- Našteti šest načel odgovorne umetne inteligence iz lekcije in za vsako navesti primer.
- Pojasniti, zakaj samo uravnoteženje podatkov ne zagotavlja pravičnosti.
- Našteti dve orodji iz zbirke orodij Responsible AI Toolbox.

## Nasveti za učenje

1. **Znova zaženi in izvedi vse celice.** Preden zaupaš rezultatom beležnice, znova zaženi jedro in od začetka izvedi vsako celico. Stran z navodili za zagon to priporoča, saj stari izhodi ne pokažejo, ali trenutna koda deluje.
2. **Naenkrat spremeni le eno stvar.** V številnih beležnicah so izzivi, pri katerih moraš prilagoditi kodo. Spremeni eno nastavitev, zaženi kodo in zapiši, kaj se je spremenilo.
3. **Vodi dnevnik učenja.** Po vsaki lekciji zapiši tri vrstice: kaj si se naučil/-a, kaj ti ni bilo jasno in kaj želiš preizkusiti naslednje.
4. **Reši kvize.** Prvi kviz ti pove, na kaj moraš biti pozoren/-na. Drugi pokaže, kaj si si zapomnil/-a.
5. **Izberi eno ogrodje.** V lekcijah piše, da lahko slediš enemu ogrodju. Preklapljanje med njimi oteži primerjave.
6. **Če je učenje počasno, uporabi manjšo možnost.** Vodič za odpravljanje težav predlaga uporabo vzorčnih podatkov, README za NLP pa ob pomanjkanju pomnilnika priporoča manjšo velikost minibatcha. Če ne moreš čakati, si oglej shranjene izhode v beležnici.
7. **Pred zagonom preberi.** Pred zagonom preglej kodo in ne nalagaj beležnic ali datotek modelov iz virov, ki jim ne zaupaš.
8. **Okolja naj bodo ločena.** Če lekcija zahteva drugo različico knjižnice, ustvari novo okolje. V okolju za tečaj ne nadgrajuj vseh knjižnic.

## Nadaljuj z učenjem

### Microsoft Learn

README tečaja vsebuje povezave do teh modulov in zbirk:

- [Zbirka Microsoft Learn za ta tečaj](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Uvod v računalniški vid s TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Uvod v obdelavo naravnega jezika s TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Uveljavljanje načel in praks odgovorne umetne inteligence](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Uvod v aplikacije umetne inteligence in agente v Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Razvoj aplikacij generativne umetne inteligence v Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Drugi učni načrti

README tečaja navaja povezane tečaje iste ekipe. To so dobri naslednji koraki:

| Če se želiš naučiti ... | Preizkusi |
| -- | -- |
| Klasično strojno učenje | [ML za začetnike](https://aka.ms/ml-beginners) |
| Delo s podatki | [Podatkovna znanost za začetnike](https://aka.ms/datascience-beginners) |
| Aplikacije generativne umetne inteligence | [Generativna umetna inteligenca za začetnike](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenti | [Agenti umetne inteligence za začetnike](https://github.com/microsoft/ai-agents-for-beginners) |
| Protokol konteksta modela | [MCP za začetnike](https://github.com/microsoft/mcp-for-beginners) |

Celoten seznam si oglej v razdelku »Drugi učni načrti« v [README-ju tečaja](./README.md) .

### Skupnost

- Pridruži se [strežniku Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) in spoznaj druge udeležence.
- Vprašanja o izdelkih zastavi na [forumu za razvijalce Microsoft Foundry](https://aka.ms/foundry/forum).
- Pridruži se [razpravam o tečaju](https://github.com/microsoft/AI-For-Beginners/discussions) ali [odpri prijavo težave](https://github.com/microsoft/AI-For-Beginners/issues) , če opaziš napako.

## Pogoste težave

Ti vnosi so navedeni v [vodiču za odpravljanje težav](./troubleshoot.md). Tam začni in sledi navodilom.

| Če opaziš ... | Preberi |
| -- | -- |
| `ModuleNotFoundError` napake pri uvozu ali napačno različico Pythona | Težave z okoljem Python (vnos 2) |
| `jupyter: command not found` | Jupyter ni nameščen (vnos 3) |
| neskladja različic ali opozorila o nezdružljivih paketih | Neskladja različic odvisnosti (vnos 4) |
| manjkajočo konfiguracijo ali `KeyError` za nastavitev | Spremenljivke okolja niso nastavljene (vnos 5) |
| beležnico, ki se noče odpreti | Beležnice ni mogoče odpreti ali zagnati (vnos 6) |
| sesutje ali ponovni zagon jedra oziroma pomanjkanje pomnilnika | Sesutje ali zamrznitev jedra (vnos 7) |
| počasne beležnice | Beležnice delujejo počasi (vnos 8) |
| neuspešno kloniranje | Repozitorija ni mogoče pravilno klonirati (vnos 1) |

Še vedno ne najdeš rešitve? Najprej poišči med [obstoječimi prijavami težav](https://github.com/microsoft/AI-For-Beginners/issues) , nato odpri novo prijavo ter navedi ime lekcije in celotno sporočilo o napaki.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->