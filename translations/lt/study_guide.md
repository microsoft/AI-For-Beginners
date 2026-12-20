# Mokymosi vadovas

Šis vadovas padės jums suplanuoti mokymąsi AI for Beginners kurse. Jame nurodoma, nuo ko pradėti, ką veikti kiekvienoje pamokoje, kiek laiko tam skirti ir kaip suprasti, kad jau galite pereiti į kitą etapą. Jis nepakeičia pamokų. Kiekvienos pamokos puslapis ir užrašinė lieka pagrindiniu informacijos šaltiniu.

Nuorodos patikrintos: šiame vadove pateiktos nuorodos patikrintos 2026 m. gruodžio 11 d.

Susiję puslapiai: [kurso README](./README.md), [trikčių šalinimo vadovas](./troubleshoot.md)ir [sąrankos vadovas](./lessons/0-course-setup/setup.md).

## Turinys

- [Pasirinkite mokymosi kelią](#choose-your-path)
- [Prieš pradedant](#before-you-begin)
- [Mokymosi kelias](#learning-path)
- [Mokymosi patarimai](#study-tips)
- [Mokykitės toliau](#keep-learning)
- [Dažnos problemos](#common-problems)

## Pasirinkite mokymosi kelią

Pasirinkite eilutę, kuri geriausiai jus apibūdina. Mokymosi kelią galite bet kada pakeisti.

| Jei jūs... | Pradėkite čia | Tada |
| -- | -- | -- |
| Dar tik pradedate mokytis AI | [1 pamoka](./lessons/1-Intro/README.md), tada laikykitės [mokymosi kelio](#learning-path) nurodyta tvarka | Mokykitės po vieną pamoką. Atlikite viktorinas ir po vieną užrašinę kiekvienai pamokai. |
| Turite mažai laiko | Toliau pateiktas [pagreitintas kelias](#fast-track) žemiau | Praleistas pamokas išnagrinėkite vėliau. |
| Jau gerai išmanote mašininį mokymąsi | [Jau išmanote ML?](#already-know-ml) žemiau | Peržvelkite žinomas pamokas. Sustokite ir atlikite dar nežinomas užrašines. |
| Neturite GPU ar debesijos paskyros | [Neturite GPU ar debesijos paskyros](#no-gpu-no-cloud-account) žemiau | Pradėkite dirbti vietoje. Norint pradėti, paskyros nereikia. |
| Renkantis TensorFlow ar PyTorch | [TensorFlow ar PyTorch?](#tensorflow-or-pytorch) žemiau | Pasirinkite vieną ir jo laikykitės. |
| Domina nuomojami kalbos modeliai | [Vietiniai ar nuomojami modeliai](#local-or-hosted-ai-models) žemiau | Pirmiausia užbaikite pagrindines pamokas. Nuomojami modeliai yra pasirenkami. |

### Dar tik pradedate mokytis AI

1. Perskaitykite šio vadovo skyrių „ [Prieš pradedant](#before-you-begin) “.
2. Pasirenkamas įvadinis pratimas: [pradedantiesiems pritaikyti pavyzdžiai](./examples/README.md) – tai trumpos, savarankiškos programos. Tame puslapyje patikrinkite, kurios Python versijos reikia. Kurso užrašinėms reikia Python 3.11 arba 3.12.
3. Laikykitės [mokymosi kelio](#learning-path) nuo 1 pamokos. Kursas suplanuotas 12 savaičių, maždaug po dvi pamokas per savaitę, tačiau galite mokytis lėčiau.

### Pagreitintas kelias

Ši seka padeda nuosekliai pereiti kursą: neuroninių tinklų pagrindai, vaizdai, tekstas, kalbos modeliai ir etika. Ji praleidžia simbolinio AI pamoką, nuosavo karkaso pamoką ir vėlesnes vaizdų apdorojimo pamokas.

| Eilės tvarka | Pamoka | Kodėl ji įtraukta į pagreitintą kelią |
| -- | -- | -- |
| 1 | [1 pamoka: įvadas į AI ir jo istorija](./lessons/1-Intro/README.md) | Suteikia pagrindines sąvokas, reikalingas visoms kitoms temoms. |
| 2 | [3 pamoka: perceptronas](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Jūsų pirmasis išmokomas modelis. |
| 3 | [5 pamoka: įvadas į karkasus ir persimokymas](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Pristatomas pasirinktas karkasas ir persimokymas. |
| 4 | [7 pamoka: konvoliuciniai neuroniniai tinklai](./lessons/4-ComputerVision/07-ConvNets/README.md) | Pagrindinė šiuolaikinių vaizdų modelių idėja. |
| 5 | [8 pamoka: iš anksto apmokyti tinklai ir perkėlimo mokymasis](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Dauguma projektų pradedami panaudojant jau sukurtus modelius. |
| 6 | [13 pamoka: teksto reprezentavimas](./lessons/5-NLP/13-TextRep/README.md) | Kaip tekstas paverčiamas skaičiais. |
| 7 | [14 pamoka: įterpiniai](./lessons/5-NLP/14-Embeddings/README.md) | Žodžiai kaip vektoriai. |
| 8 | [16 pamoka: pasikartojantys neuroniniai tinklai](./lessons/5-NLP/16-RNN/README.md) | Sekų modeliai. |
| 9 | [18 pamoka: transformatoriai](./lessons/5-NLP/18-Transformers/README.md) | Šiuolaikinių kalbos modelių architektūra. |
| 10 | [20 pamoka: iš anksto apmokyti didieji kalbos modeliai](./lessons/5-NLP/20-LangModels/README.md) | Iš anksto apmokyto kalbos modelio naudojimas. |
| 11 | [24 pamoka: AI etika ir atsakingas AI](./lessons/7-Ethics/README.md) | Šios pamokos nepraleiskite. |

Visos sekos planuojama trukmė: apie 12–21 valanda, neįskaitant praktinių užsiėmimų. Įverčiai paaiškinti skyriuje [Prieš pradedant](#before-you-begin).

### Jau išmanote ML?

Kursą galite pradėti nuo vidurio. Pamokos remiasi III skyriaus idėjomis (neuroniniai tinklai), todėl pirmiausia peržvelkite 3–5 pamokas. 5 pamokoje pristatomos karkasų užrašinės, tad greitai perprasite kurse naudojamą TensorFlow arba PyTorch stilių.

| Jūsų tikslas | Pradėkite nuo | Pastabos |
| -- | -- | -- |
| Kompiuterinė rega | [7 pamoka: konvoliuciniai neuroniniai tinklai](./lessons/4-ComputerVision/07-ConvNets/README.md) | 6 pamokoje aptariamas vaizdų apdorojimas naudojant OpenCV. Atlikite ją, jei dar nesate naudoję OpenCV. |
| Natūralios kalbos apdorojimas | [13 pamoka: teksto reprezentavimas](./lessons/5-NLP/13-TextRep/README.md) | Pirmiausia perskaitykite [NLP skyriaus README](./lessons/5-NLP/README.md) . Jame išvardyti bibliotekų apribojimai. |
| Kalbos modeliai | [18 pamoka: transformatoriai](./lessons/5-NLP/18-Transformers/README.md), tada [20 pamoka](./lessons/5-NLP/20-LangModels/README.md) | 14 ir 16 pamokose pateikiamos naudingos įvadinės žinios. |
| Pastiprinamasis mokymasis, genetiniai algoritmai arba agentai | [VI skyrius](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Šios pamokos iš esmės nepriklauso nuo kitų. |

### Neturite GPU ar debesijos paskyros

Visą kursą galite išklausyti savo kompiuteryje. Puslapyje [Kaip paleisti kodą](./lessons/0-course-setup/how-to-run.md) nurodoma, kad galite mokytis neturėdami Azure paskyros, prenumeratos ar modelio API rakto.

- Pradėkite nuo ankstesnių pamokų. Jose naudojami nedideli pavyzdžiai.
- Vėlesnėse kompiuterinės regos ir NLP pamokose apmokomi didesni modeliai. Pamokų tekste nurodoma, kad kai kurių užduočių „neįmanoma lengvai išspręsti naudojant CPU“ (8 pamoka), o NLP skyriaus README dideliems modeliams rekomenduoja GPU. Jei mokymas vyksta lėtai, rinkitės mažesnį variantą (žr. [mokymosi patarimus](#study-tips)) arba skaitykite užrašinėje išsaugotus rezultatus, užuot ją paleidę iš naujo.
- Windows aplinkoje TensorFlow 2.11 ir naujesnės versijos nepalaiko CUDA GPU. Puslapyje „Kaip paleisti kodą“ siūloma naudoti WSL2, Linux arba CPU.
- Binder riboja kai kurias žiniatinklio prieigas, todėl užrašinės, kuriose atsisiunčiami duomenų rinkiniai ar modeliai, gali neveikti.
- Yra nemokamų GPU parinkčių, pavyzdžiui, Google Colab, tačiau norint pradėti jų nereikia.

### TensorFlow ar PyTorch?

Daugumoje pamokų pateikiamos abiejų karkasų užrašinių versijos. 5 pamokoje nurodoma, kad galite pasirinkti norimą karkasą ir nagrinėti tik atitinkamas užrašines. Vis dėlto bent vieną versiją perskaitykite visą, nes užrašinėse taip pat pateikiama teorija.

| Pamoka | Kas pateikiama |
| -- | -- |
| 2, 3, 4, 6, 21 | Nėra atskiros PyTorch ar TensorFlow versijos. Šiose užrašinėse neimportuojamas nė vienas iš šių karkasų. |
| 5 | PyTorch, TensorFlow su Keras (žemo lygio), o Keras – (aukšto lygio). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | PyTorch ir TensorFlow užrašinės. |
| 8 | Perkėlimo mokymasis naudojant PyTorch ir TensorFlow. Užrašinė „Adversarial Cat“ pateikta tik TensorFlow versija. |
| 11 | Dvi skirtingus dalykus mokančios užrašinės. TensorFlow užrašinėje aptariamas paprastas plytelių metodas ir ribojančiųjų langelių regresija naudojant Keras. PyTorch užrašinėje kuriami IoU, nemaksimalus slopinimas ir vidutinis tikslumas, taip pat paleidžiamas iš anksto apmokytas detektorius. Perskaitykite abi. |
| 19 | Tik TensorFlow. |
| 20 | Tik PyTorch. |
| 23, 24 | Nenaudojamas karkasas. 23 pamokoje naudojama NetLogo. 24 pamoka skirta skaitymui. |

Prieš ką nors diegdami, patikrinkite pamokos puslapį. Pavyzdžiui, NLP pamokoms yra atskiri PyTorch ir TensorFlow užrašinių reikalavimų failai, o TensorFlow pavadintų esybių atpažinimo užrašinei pirmiausia reikia atsisiųsti duomenų rinkinį iš Kaggle.

### Vietiniai ar nuomojami AI modeliai

Tai atitinka skiltį „Pasirinkite savo kelią“ dokumente [kurso README](./README.md).

| | Vietinis kelias (pradėkite čia) | Nuomojamas kelias (pasirenkamas) |
| -- | -- | -- |
| Kur vykdomas modelis | Jūsų kompiuteryje | Jūsų Microsoft Foundry projekte |
| Ko jums reikia | Nereikia Azure paskyros, prenumeratos ar API rakto | Azure prenumeratos ir prisijungimo naudojant Microsoft Entra ID |
| Kaina | Jūsų aparatinė įranga | Naudojimas gali kainuoti |
| Kas tvarko modelį | Jūs | Paslauga. Modeliai išjungiami pagal paskelbtą tvarkaraštį. |

Pagrindinėms pamokoms nuomojamo kelio nereikia. 20 pamokos pavyzdinė užrašinė modelį paleidžia vietoje. Pamokos apie nuomojamus modelius yra pasirenkamos: [MAI vaizdų modelio laboratorinis darbas](./lessons/4-ComputerVision/X1-MAIVision/README.md) reikia Azure paskyros, už kiekvieną vaizdą mokama, be to, darbas nebuvo išbandytas su veikiančia paslauga. Jei bandysite nuomojamą modelį, pirmiausia patikrinkite [modelių išjungimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ir pamokoje sužinokite, kuris modelis naudojamas šiuo metu.

## Prieš pradedant

### Ką reikia žinoti

- **Python pagrindai.** Turėtumėte gebėti skaityti trumpus scenarijus: kintamuosius, ciklus, funkcijas ir sąrašus. Ekspertu būti nereikia.
- **Mokyklinė matematika.** Pradžiai pakanka vidurkių, paprastos tikimybės ir grafiko sąvokos. Pamokose visa kita, įskaitant gradiento nusileidimą, paaiškinama eigoje.
- **Smalsumas.** Keisite kodą ir stebėsite, kas nutiks.

Kurste nemokoma sudėtingos matematikos. README šaltiniuose pateikiama nuoroda į vadovėlį.

### Paruoškite kompiuterį

1. Perskaitykite [Darbo su šia mokymo programa pradžia](./lessons/0-course-setup/setup.md).
2. Vadovaukitės nurodymais puslapyje [Kaip paleisti kodą](./lessons/0-course-setup/how-to-run.md). Vietiniam keliui naudojama miniconda ir aplinka, pavadinta `ai4beg`.
3. Naudokite Python 3.11 arba 3.12. [Trikčių šalinimo vadove](./troubleshoot.md) nurodoma, kad nurodytos Keras, TensorFlow ir Gensim versijos neįdiegiamos naudojant senesnes arba naujesnes Python versijas.
4. Kaip patariama puslapyje „Kaip paleisti kodą“, nesuderinamas pamokų priklausomybes laikykite atskirose aplinkose.

Jei kol kas nenorite nieko diegti, galite skaityti pamokas GitHub ir peržiūrėti užrašinėse išsaugotus rezultatus.

### Ką šiame vadove reiškia lygiai

Pamokose lygiai nenurodomi. Šiame vadove naudojamos trys žymos, padedančios planuoti mokymąsi:

| Žyma | Reikšmė |
| -- | -- |
| Pradedančiųjų | Daugiausia skaitymas ir nedideli kodo pakeitimai. Greitai veikia nešiojamajame kompiuteryje. |
| Vidutinio lygio | Apmokysite modelį arba dirbsite su didesniu duomenų rinkiniu. Tikėtina, teks palaukti. |
| Pažengusiųjų | Papildomos bibliotekos, dideli atsisiuntimai arba GPU labai praverčia. |

### Apie laiko įverčius

Visi šiame vadove pateikti laikai yra planavimo įverčiai, o ne garantijos. Tai intervalai, pagrįsti skaitymo apimtimi ir pamokos užrašinių skaičiumi. Daroma prielaida, kad:

- Pamokos puslapio skaitymas ir viktorinų atlikimas užtrunka 20–40 minučių.
- Darbas su viena užrašine užtrunka 45–90 minučių.
- Laboratoriniams darbams skirkite papildomai 1–3 valandas.

Į šiuos įverčius neįtrauktas sąrankos laikas, duomenų rinkinių ir modelių atsisiuntimas bei ilgas modelių mokymas. Trukmė priklauso nuo jūsų aparatinės įrangos.

### Viktorinos

Kiekvienoje pamokoje yra viktorina prieš paskaitą ir po jos. Jos skirtos mokymuisi, o ne vertinimui. Pirmoji viktorina paruošia nagrinėjamai temai, o antroji padeda ją įsiminti. Visos viktorinos pateiktos [internetinėje viktorinų programėlėje](https://ff-quizzes.netlify.app/), o kiekvienoje pamokoje pateikiama nuoroda į atitinkamą viktoriną. Viktorinos programėlę taip pat galite paleisti vietoje iš `etc/quiz-app` aplanko, kaip paaiškinta [kurso README](./README.md#quizzes) .

### Kas gali kainuoti

- Pagrindiniam kursui, kurį vykdote savo kompiuteryje, nereikia mokamų paslaugų.
- Nuomojamų modelių naudojimas yra pasirenkamas ir gali būti apmokestintas jūsų Azure prenumeratoje. MAI vaizdų laboratoriniame darbe mokama už kiekvieną vaizdą.
- Debesijos GPU virtualiosios mašinos (pavyzdžiui, Azure virtualiosios mašinos) taip pat gali būti apmokestinamos. Patikrinkite kainas ir baigę darbą išjunkite virtualiąją mašiną.

## Mokymosi kelias

Šis kelias atitinka kurso skyrius. Kiekvienoje lentelėje skiltyje „Atlikite“ išvardytos veiklos iš pamokos aplanko. Pažymėtus kaip **Pasirenkama** arba **Papildoma** elementus galima praleisti.

Kiekvienai pamokai tinka skiltyje [savarankiško mokymosi žingsniai](./lessons/0-course-setup/setup.md) aprašyta eiga:

1. Atlikite paskaitos pradžios testą.
2. Perskaitykite pamokos puslapį.
3. Paleiskite užrašinę ir išbandykite joje pateiktą iššūkį.
4. Atlikite paskaitos pabaigos testą.
5. Atlikite laboratorinį darbą arba užduotį, jei tokia yra.

### 1 etapas: pagrindai (1 ir 2 pamokos)

**Tikslas:** Suprasti, kas yra DI, kaip jis vystėsi ir kaip simbolinis DI vaizduoja žinias.

**Prieš pradedant:** Norint skaityti 1 pamoką, nieko įdiegti nereikia. 2 pamokoje yra užrašinių, todėl pirmiausia užbaikite [sąranką](#set-up-your-computer) .

| Eilė | Pamoka | Veikla | Karkasai | Numatoma trukmė |
| -- | -- | -- | -- | -- |
| 1 | [Įvadas į DI ir jo istoriją](./lessons/1-Intro/README.md) | Testai, skaitymas, iššūkis. Užduotis (neprivaloma): [Žaidimų kūrimo renginys](./lessons/1-Intro/assignment.md), trumpas rašinys. | Nėra | 20–40 min., rašiniui dar apie 1 val. |
| 2 | [Žinių vaizdavimas ir ekspertinės sistemos](./lessons/2-Symbolic/README.md) | Testai, skaitymas. Užrašinės: [Gyvūnai](./lessons/2-Symbolic/Animals.ipynb) (ekspertinė sistema), [Šeimos ontologija](./lessons/2-Symbolic/FamilyOntology.ipynb), [Sąvokų grafas](./lessons/2-Symbolic/MSConceptGraph.ipynb). Užduotis (neprivaloma): [Sukurti ontologiją](./lessons/2-Symbolic/assignment.md). | Nėra | 2–4 val. visoms trims užrašinėms |

**Tarpinis patikrinimas.** Galite tęsti, kai gebate:

- Paaiškinti skirtumą tarp silpnojo ir stipriojo DI bei apibūdinti Turingo testą.
- Atskirti DI metodus „iš viršaus į apačią“ ir „iš apačios į viršų“.
- Paaiškinti skirtumą tarp tiesioginio ir atvirkštinio išvedimo ekspertinėje sistemoje.
- Apibūdinti, kas yra ontologija, ir pateikti nedidelį pavyzdį.

### 2 etapas: neuroniniai tinklai (3–5 pamokos)

**Tikslas:** Sukurti neuroninį tinklą rankiniu būdu, tada pamatyti, kaip karkasai palengvina šį darbą. Išmokti atpažinti persimokymą.

**Prieš pradedant:** Kompiuteryje veikia Python ir Jupyter. Dabar pasirinkite TensorFlow arba PyTorch.

| Eilė | Pamoka | Veikla | Karkasai | Numatoma trukmė |
| -- | -- | -- | -- | -- |
| 3 | [Perceptronas](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Testai, skaitymas, [perceptrono užrašinė](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorinis darbas: [daugiaklasė klasifikacija](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Viena užrašinė | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 4 | [Daugiasluoksnis perceptronas ir savo karkaso kūrimas](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Testai, skaitymas, [OwnFramework užrašinė](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorinis darbas: [MNIST naudojant savo karkasą](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Viena užrašinė | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 5 | [Įvadas į karkasus ir persimokymas](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Testai, skaitymas. Viena iš parinkčių: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow su Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), arba [Keras (aukšto lygio)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorinis darbas: [klasifikavimas naudojant PyTorch arba TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5–3 val., laboratoriniam darbui dar 1–3 val. |

Šios [skyriaus apžvalgos](./lessons/3-NeuralNetworks/README.md) pristato neurono modelį. Jei norite judėti greičiau, 5 pamokoje rašoma, kad galite praleisti žemo lygio užrašines ir iškart pereiti prie aukšto lygio užrašinės.

**Tarpinis patikrinimas.** Galite tęsti, kai gebate:

- Apibūdinti dirbtinį neuroną kaip įvestis, svorius ir aktyvacijos funkciją.
- Savais žodžiais paaiškinti, ką daro gradiento nusileidimas ir atgalinis sklidimas.
- Išmokyti modelį atpažinti MNIST skaitmenis ir nurodyti jo tikslumą.
- Pasakyti, kaip galima aptikti persimokymą, ir įvardyti vieną būdą jam sumažinti.

### 3 etapas: kompiuterinė rega (6–12 pamokos ir papildoma medžiaga)

**Tikslas:** Dirbti su vaizdais: juos apdoroti, klasifikuoti, generuoti, juose aptikti objektus ir pažymėti pikselius.

**Prieš pradedant:** Gerai įsisavinti 2 etapo tarpinio patikrinimo medžiagą. Kelios šio etapo užrašinės atsisiunčia duomenų rinkinius arba iš anksto parengtus modelius.

| Eilė | Pamoka | Veikla | Karkasai | Numatoma trukmė |
| -- | -- | -- | -- | -- |
| 6 | [Įvadas į kompiuterinę regą. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV užrašinė](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorinis darbas: [aptikti judesį naudojant optinį srautą](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 7 | [Konvoliuciniai neuroniniai tinklai](./lessons/4-ComputerVision/07-ConvNets/README.md) | Viena užrašinė: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) arba [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Skaitymas: [CNN architektūros](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorinis darbas: [augintinių veidai](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 8 | [Iš anksto parengti tinklai ir perkėlimo mokymasis](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Viena užrašinė: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) arba [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Skaitymas: [Mokymo gudrybės](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Papildomai: [Priešiškas katinas](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorinis darbas: [Oxford augintiniai](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5–3 val., laboratoriniam darbui dar 1–3 val. |
| 9 | [Autokoderiai ir VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Viena užrašinė: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) arba [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Užduotis – užduotis TensorFlow užrašinės pabaigoje. | PyTorch, TensorFlow | 1–2 val. |
| 10 | [Generatyviniai priešiški tinklai ir stiliaus perkėlimas](./lessons/4-ComputerVision/10-GANs/README.md) | Viena užrašinė: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) arba [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Neprivalomai: [Stiliaus perkėlimas](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5–3 val. |
| 11 | [Objektų aptikimas](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Abi užrašinės moko skirtingų dalykų: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) ir [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorinis darbas: [galvos aptikimas](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1–2 val. kiekvienai užrašinei, laboratoriniam darbui dar 1–3 val. |
| 12 | [Semantinė segmentacija. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Viena užrašinė: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) arba [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorinis darbas: [kūno segmentacija](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), kuriai reikia rankiniu būdu atsisiųsti duomenų rinkinį iš Kaggle. | PyTorch, TensorFlow | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| Neprivaloma | [Generuoti ir redaguoti vaizdus naudojant MAI vaizdų modelį](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI užrašinė](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Priglobta; reikalinga Azure paskyra, už kiekvieną vaizdą mokama, tiesiogiai nepatikrinta. Naujausią modelį rasite pamokoje. | Priglobtas modelis | 1–2 val. ir laikas Azure sąrankai |
| Papildomai | [Multimodaliniai tinklai, CLIP ir VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP užrašinė](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Žr. pamoką | 1–2 val. |

Pastabos apie šį etapą:

- 15 pamokoje taip pat siūloma [mokyti Word2Vec ir FastText naudojant Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Joje mokomi savi vektoriai ir lyginami jų rezultatai naujienų klasifikatoriuje. Naudokite atskirą [priklausomybių sąrašą](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) su Python 3.11 arba 3.12.
- 9 pamokos [README faile](./lessons/4-ComputerVision/09-Autoencoders/README.md) nurodoma, kad TensorFlow užrašinės VAE dalyje naudojamos senos API, kurių Keras 3 nepalaiko, ir pateikiamas Keras pavyzdys.
- 11 pamokos [README faile](./lessons/4-ComputerVision/11-ObjectDetection/README.md) YOLO straipsniai pažymėti kaip istoriniai. Skaitykite juos norėdami susipažinti su idėjomis.
- MAI laboratoriniame darbe kuriami ir redaguojami vaizdai. Jame vaizdai neklasifikuojami ir objektai neaptinkami, todėl jis nepakeičia 7–12 pamokų.

**Tarpinis patikrinimas.** Galite tęsti, kai gebate:

- Įkelti vaizdą naudodami OpenCV ir pritaikyti paprastą filtrą arba operaciją.
- Paaiškinti, ką daro konvoliucinio tinklo filtrai ir kas yra piramidės architektūra.
- Apibūdinti perkėlimo mokymąsi ir naudoti iš anksto parengtą tinklą požymiams išskirti.
- Paaiškinti, kaip generatorius ir diskriminatorius mokomi veikdami vienas prieš kitą.
- Apibrėžti IoU ir nemaksimumo slopinimą bei pasakyti, ką segmentacija suteikia, palyginti su aptikimu.

### 4 etapas: natūraliosios kalbos apdorojimas (13–20 pamokos)

**Tikslas:** Paversti tekstą skaičiais, išmokti žodžių įterpinių, o tada pereiti nuo pasikartojančiųjų tinklų prie transformerių ir kalbos modelių.

**Prieš pradedant:** Prieš ką nors diegdami, perskaitykite [NLP skyriaus README failą](./lessons/5-NLP/README.md) . Jame paaiškinami su bibliotekomis susiję apribojimai ir patarimai dėl GPU atminties. Nurodoma, kad pamokų reikalavimų failai yra pasenę ir jų nereikėtų diegti nepakeistų.

| Eilė | Pamoka | Veikla | Karkasai | Numatoma trukmė |
| -- | -- | -- | -- | -- |
| 13 | [Teksto reprezentacija. BoW ir TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Viena užrašinė: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) arba [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Užduotis: [užrašinės](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1–2 val. |
| 14 | [Įterpiniai. Word2Vec ir GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Viena užrašinė: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) arba [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Užduotis: [užrašinės](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1–2 val. |
| 15 | [Kalbos modeliavimas](./lessons/5-NLP/15-LanguageModeling/README.md) | Viena CBoW užrašinė: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) arba [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorinis darbas: [išmokyti skip-gram modelį](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 16 | [Pasikartojantieji neuroniniai tinklai](./lessons/5-NLP/16-RNN/README.md) | Viena užrašinė: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) arba [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Užduotis: [užrašinės](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1–2 val. |
| 17 | [Generatyviniai pasikartojantieji tinklai](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Viena užrašinė: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) arba [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorinis darbas: [teksto generavimas žodžių lygmeniu](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 18 | [Transformeriai ir BERT](./lessons/5-NLP/18-Transformers/README.md) | Viena užrašinė: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) arba [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Užduotis: [žr. pamoką](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1–2 val. |
| 19 | [Pavadintųjų esybių atpažinimas](./lessons/5-NLP/19-NER/README.md) | [NER užrašinė](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorinis darbas: [medicininės esybės](./lessons/5-NLP/19-NER/lab/README.md), kuriai reikia užsiregistravus atsisiųsti duomenų rinkinį. | Tik TensorFlow | 1–2 val., laboratoriniam darbui dar 1–3 val. |
| 20 | [Iš anksto parengti didieji kalbos modeliai](./lessons/5-NLP/20-LangModels/README.md) | [GPT užrašinė](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Modelis paleidžiamas vietoje. Pamokoje aprašytas priglobtas variantas yra neprivalomas. | Tik PyTorch | 1–2 val. |

Pastabos apie šį etapą:

- 20 pamokoje keli modeliai pristatomi kaip istorija. Jie parodo, kaip vystėsi ši sritis. Apie šiuo metu prieinamą priglobtą modelį skaitykite pamokoje ir jos nuorodoje pateiktame modelių nutraukimo tvarkaraštyje.
- NLP skyriaus README rekomenduoja naudoti GPU dideliems modeliams ir pateikia patarimų, kaip spręsti GPU atminties problemas.

**Kontrolinis etapas.** Galite pereiti toliau, kai gebate:

- Paversti sakinį žodžių maišo arba TF-IDF vektoriumi ir paaiškinti, kodėl TF-IDF sumažina dažnų žodžių svorį.
- Paaiškinti, kas yra žodžio įterpinys, ir naudoti iš anksto paruoštus įterpinius.
- Apibūdinti, kaip pasikartojančioji ląstelė ir LSTM įsimena ankstesnius žodžius.
- Bendrai paaiškinti savidėmesį ir nusakyti, kuo BERT skiriasi nuo pasikartojančiojo tinklo.
- Paaiškinti, ką matuoja perpleksija ir kuo skiriasi vietinis bei prieglobos modelis.

### 5 etapas: kiti metodai (21–23 pamokos)

**Tikslas:** Susipažinti su pagrindinėms neuroninių tinklų kryptims nepriskiriamais metodais: evoliucija, mokymusi iš atlygio ir agentų grupėmis.

**Pradinės žinios:** 21 ir 23 pamokoms reikia nedaug ankstesnių etapų žinių. 22 pamoka remiasi neuroninių tinklų pamokomis.

| Eilė | Pamoka | Užduotis | Sistemos | Numatoma trukmė |
| -- | -- | -- | -- | -- |
| 21 | [Genetiniai algoritmai](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetinių algoritmų užrašinė](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Užduotis: [Diofantinė lygtis](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Viena užrašinė | 1–2 val. |
| 22 | [Gilusis mokymasis su pastiprinimu](./lessons/6-Other/22-DeepRL/README.md) | Viena CartPole užrašinė: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) arba [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Praktinis darbas: [išmokyti Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 val., praktinis darbas – dar 1–3 val. |
| 23 | [Daugelio agentų sistemos](./lessons/6-Other/23-MultiagentSystems/README.md) | Skaitymas ir NetLogo modeliai. Užduotis: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Nėra | 1–2 val. |

22 pamokoje naudojama Gymnasium. Išbandę politikos gradiento arba aktoriaus-kritiko užrašinę, palyginkite ją su [Deep Q-Networks in PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), kuria išmokstama kiekvieno veiksmo vertė. Skirkite papildomo laiko 400 mokymo epizodų. Aplinkai atvaizduoti ekrane reikia papildomų bibliotekų ir ekrano. Vieno paleidimo su fiksuota pradine reikšme rezultatai neįrodo, kad metodas patikimai veikia ir kituose paleidimuose.

**Kontrolinis etapas.** Galite pereiti toliau, kai gebate:

- Apibūdinti genetinio algoritmo etapus: populiaciją, atranką, kryžminimą ir mutaciją.
- Savais žodžiais paaiškinti, kas yra politika ir atlygis mokymosi su pastiprinimu kontekste.
- Paleisti Gymnasium aplinką ir apibūdinti, ką agentas stebi bei daro.
- Apibūdinti, ką simuliuoja NetLogo modelis ir kokie jo apribojimai.

### 6 etapas: etika (24 pamoka)

**Tikslas:** Išmokti atsakingo dirbtinio intelekto principų ir suprasti, kodėl jie svarbūs kuriant sistemas.

**Pradinės žinios:** Pamokos tekste rašoma, kad šiuo metu kursas jau beveik baigtas, todėl šią pamoką geriausia palikti paskutinę. Jei norite, ją galite perskaityti ir anksčiau.

| Eilė | Pamoka | Užduotis | Sistemos | Numatoma trukmė |
| -- | -- | -- | -- | -- |
| 24 | [Dirbtinio intelekto etika ir atsakingas DI](./lessons/7-Ethics/README.md) | Testai, skaitymo medžiaga ir susieta Microsoft Learn savarankiško mokymosi seka. | Nėra | 20–40 min. |

**Kontrolinis etapas.** Galite baigti kursą, kai gebate:

- Įvardyti šešis pamokoje nurodytus atsakingo DI principus ir pateikti kiekvieno pavyzdį.
- Paaiškinti, kodėl vien duomenų balansavimas neužtikrina teisingumo.
- Įvardyti du Responsible AI Toolbox įrankius.

## Mokymosi patarimai

1. **Paleiskite iš naujo ir vykdykite visas ląsteles.** Prieš pasitikėdami užrašine iš naujo paleiskite branduolį ir vykdykite visas ląsteles nuo pradžių. Kaip paleisti puslapyje tai rekomenduojama, nes senos išvestys neparodo, ar dabartinis kodas veikia.
2. **Vienu metu keiskite tik vieną dalyką.** Daugelyje užrašinių pateikiamos užduotys, kuriose prašoma pakoreguoti kodą. Pakeiskite vieną nustatymą, paleiskite kodą ir užsirašykite, kas pasikeitė.
3. **Veskite mokymosi dienoraštį.** Po kiekvienos pamokos parašykite tris eilutes: ką išmokote, kas liko neaišku ir ką norite išbandyti toliau.
4. **Atlikite testus.** Pirmasis testas nurodo, į ką atkreipti dėmesį. Antrasis parodo, ką įsiminėte.
5. **Pasirinkite vieną sistemą.** Pamokose rašoma, kad galite pasirinkti vieną sistemą. Keičiant ją įpusėjus kursui sunku atlikti palyginimus.
6. **Kai mokymas trunka per ilgai, rinkitės mažesnį variantą.** Trikčių šalinimo vadove siūloma naudoti pavyzdinius duomenis, o NLP README rekomenduoja sumažinti mini paketų dydį, kai pritrūksta atminties. Jei negalite laukti, peržiūrėkite išsaugotas užrašinės išvestis.
7. **Perskaitykite prieš paleisdami.** Prieš paleisdami peržiūrėkite kodą ir neįkelkite užrašinių ar modelių failų iš šaltinių, kuriais nepasitikite.
8. **Atskirkite aplinkas.** Jei pamokai reikia kitos bibliotekos versijos, sukurkite naują aplinką. Naujinkite ne visas bibliotekas kurso aplinkoje.

## Mokykitės toliau

### Microsoft Learn

Kurso README pateikiamos nuorodos į šiuos modulius ir rinkinius:

- [Microsoft Learn šio kurso rinkinys](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Įvadas į kompiuterinę regą su TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Įvadas į natūralios kalbos apdorojimą su TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Vadovaukitės atsakingo DI principais ir praktika](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Pradėkite kurti DI programas ir agentus Azure platformoje](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Kurkite generatyvinio DI programas Microsoft Foundry aplinkoje](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Kitos mokymo programos

Kurso README pateikiami susiję tos pačios komandos kursai. Tai puikūs tolesni žingsniai:

| Jei norite išmokti... | Išbandykite |
| -- | -- |
| Tradicinį mašininį mokymąsi | [ML for Beginners](https://aka.ms/ml-beginners) |
| Dirbti su duomenimis | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generatyvinio DI programas | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentus | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Modelio konteksto protokolą | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Visą sąrašą rasite kurso README skiltyje [„Kitos mokymo programos“](./README.md) .

### Bendruomenė

- Prisijunkite prie [Microsoft Foundry Discord serverio](https://discord.gg/nTYy5BXMWG) ir susipažinkite su kitais besimokančiaisiais.
- Klausimus apie produktus užduokite [Microsoft Foundry kūrėjų forume](https://aka.ms/foundry/forum).
- Prisijunkite prie [kurso diskusijų](https://github.com/microsoft/AI-For-Beginners/discussions) arba [praneškite apie problemą](https://github.com/microsoft/AI-For-Beginners/issues) , jei pastebėjote klaidą.

## Dažnos problemos

Šie įrašai pateikiami [trikčių šalinimo vadove](./troubleshoot.md). Pirmiausia peržiūrėkite ten nurodytus veiksmus.

| Jei matote... | Skaitykite |
| -- | -- |
| `ModuleNotFoundError` arba matote importavimo klaidų ar naudojama netinkama Python versija | Python aplinkos problemos (2 punktą) |
| `jupyter: command not found` | Jupyter neįdiegtas (3 punktą) |
| Versijų konfliktai arba įspėjimai apie nesuderinamus paketus | Priklausomybių versijų konfliktai (4 punktą) |
| Trūksta konfigūracijos arba `KeyError` nustatymo reikšmės | Aplinkos kintamieji nenustatyti (5 punktą) |
| Nepavyksta atidaryti užrašinės | Nepavyksta atidaryti arba paleisti užrašinės (6 punktą) |
| Branduolys užstringa arba paleidžiamas iš naujo, arba pritrūksta atminties | Branduolys sugenda arba užstringa (7 punktą) |
| Lėtai veikiančios užrašinės | Užrašinės veikia lėtai (8 punktą) |
| Nepavyksta klonuoti | Nepavyksta tinkamai klonuoti saugyklos (1 punktą) |

Vis dar nepavyksta? Pirmiausia peržiūrėkite [esamus pranešimus apie problemas](https://github.com/microsoft/AI-For-Beginners/issues) , o tada sukurkite naują problemos pranešimą, nurodydami pamokos pavadinimą ir visą klaidos pranešimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->