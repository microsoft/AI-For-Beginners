# Vodič za učenje

Ovaj vodič pomaže vam isplanirati prolazak kroz tečaj Umjetna inteligencija za početnike. Pokazuje odakle početi, što raditi u svakoj lekciji, koliko vremena planirati i kako znati da ste spremni za sljedeću fazu. Ne zamjenjuje lekcije. Stranica svake lekcije i bilježnica ostaju mjerodavan izvor informacija.

Provjera poveznica: poveznice u ovom vodiču provjerene su 11. prosinca 2026.

Povezane stranice: [README tečaja](./README.md), [vodič za otklanjanje poteškoća](./troubleshoot.md)i [vodič za postavljanje](./lessons/0-course-setup/setup.md).

## Sadržaj

- [Odaberite svoj put](#choose-your-path)
- [Prije početka](#before-you-begin)
- [Put učenja](#learning-path)
- [Savjeti za učenje](#study-tips)
- [Nastavite učiti](#keep-learning)
- [Česti problemi](#common-problems)

## Odaberite svoj put

Odaberite redak koji vam najviše odgovara. Put možete promijeniti u bilo kojem trenutku.

| Ako ste... | Počnite ovdje | Zatim |
| -- | -- | -- |
| Početnik u području umjetne inteligencije | [Lekciju 1](./lessons/1-Intro/README.md), a zatim slijedite [Put učenja](#learning-path) redoslijedom | Obradite jednu lekciju odjednom. Riješite kvizove i prođite jednu bilježnicu po lekciji. |
| Imate malo vremena | U nastavku je [ubrzani plan](#fast-track) za učenje | Kasnije se vratite lekcijama koje ste preskočili. |
| Već se dobro snalazite u strojnom učenju | [Već poznajete strojno učenje?](#already-know-ml) u nastavku | Pregledajte lekcije koje poznajete. Zadržite se na bilježnicama koje su vam nove. |
| Nemate GPU ni račun u oblaku | [Nema GPU-a ni računa u oblaku](#no-gpu-no-cloud-account) u nastavku | Počnite lokalno. Za početak vam ne treba račun. |
| Birate između TensorFlowa i PyTorcha | [TensorFlow ili PyTorch?](#tensorflow-or-pytorch) u nastavku | Odaberite jedno i držite ga se. |
| Zanimaju vas hostani jezični modeli | [Lokalni ili hostani modeli](#local-or-hosted-ai-models) u nastavku | Najprije dovršite temeljne lekcije. Hostani modeli nisu obavezni. |

### Početnik u području umjetne inteligencije

1. Pročitajte odjeljak [Prije početka](#before-you-begin) u ovom vodiču.
2. Neobavezno zagrijavanje: [primjeri prilagođeni početnicima](./examples/README.md) kratki su samostalni programi. Na toj stranici provjerite koja se verzija Pythona traži. Za bilježnice tečaja potreban je Python 3.11 ili 3.12.
3. Slijedite [Put učenja](#learning-path) počevši od 1. lekcije. Tečaj je osmišljen za 12 tjedana, s otprilike dvije lekcije tjedno, no možete ići sporije.

### Ubrzani plan

Ovaj slijed održava nit koja se proteže kroz cijeli tečaj: osnove neuronskih mreža, računalni vid, tekst, jezični modeli i etika. Preskače simboličku lekciju, lekciju o izradi vlastitog okvira i kasnije lekcije o računalnom vidu.

| Redoslijed | Lekcija | Zašto je uključena u ubrzani plan |
| -- | -- | -- |
| 1 | [Lekcija 1: Uvod i povijest umjetne inteligencije](./lessons/1-Intro/README.md) | Pruža pojmovni okvir za sve ostalo. |
| 2 | [Lekcija 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Vaš prvi model koji se može učiti. |
| 3 | [Lekcija 5: Uvod u okvire i prenaučenost](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Predstavlja okvir po vašem izboru i prenaučenost. |
| 4 | [Lekcija 7: Konvolucijske neuronske mreže](./lessons/4-ComputerVision/07-ConvNets/README.md) | Osnovna ideja modernih modela za slike. |
| 5 | [Lekcija 8: Unaprijed trenirane mreže i prijenos učenja](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Većina projekata počinje ponovnom upotrebom postojećih modela. |
| 6 | [Lekcija 13: Prikaz teksta](./lessons/5-NLP/13-TextRep/README.md) | Kako se tekst pretvara u brojeve. |
| 7 | [Lekcija 14: Ugradnje](./lessons/5-NLP/14-Embeddings/README.md) | Riječi kao vektori. |
| 8 | [Lekcija 16: Ponavljajuće neuronske mreže](./lessons/5-NLP/16-RNN/README.md) | Modeli za nizove. |
| 9 | [Lekcija 18: Transformeri](./lessons/5-NLP/18-Transformers/README.md) | Arhitektura na kojoj se temelje današnji jezični modeli. |
| 10 | [Lekcija 20: Unaprijed trenirani veliki jezični modeli](./lessons/5-NLP/20-LangModels/README.md) | Upotreba unaprijed treniranog jezičnog modela. |
| 11 | [Lekcija 24: Etika umjetne inteligencije i odgovorna umjetna inteligencija](./lessons/7-Ethics/README.md) | Nemojte je preskočiti. |

Procjena vremena za cijeli slijed: otprilike 12 do 21 sat, bez laboratorijskih vježbi. Procjene su objašnjene u odjeljku [Prije početka](#before-you-begin).

### Već poznajete strojno učenje?

Tečaju se možete priključiti i na sredini. Lekcije se nadovezuju na ideje iz odjeljka III (neuronske mreže), stoga najprije ukratko pregledajte lekcije 3 do 5. U 5. lekciji prikazane su bilježnice za rad s okvirima, pa ćete brzo usvojiti stil TensorFlowa ili PyTorcha koji se koristi u tečaju.

| Vaš cilj | Počnite od | Napomene |
| -- | -- | -- |
| Računalni vid | [Lekcija 7: Konvolucijske neuronske mreže](./lessons/4-ComputerVision/07-ConvNets/README.md) | U 6. lekciji obrađuje se obrada slika u OpenCV-u. Prođite je ako dosad niste koristili OpenCV. |
| Obrada prirodnog jezika | [Lekcija 13: Prikaz teksta](./lessons/5-NLP/13-TextRep/README.md) | Najprije pročitajte [README odjeljka za obradu prirodnog jezika](./lessons/5-NLP/README.md) . U njemu su navedene napomene o bibliotekama. |
| Jezični modeli | [Lekcija 18: Transformeri](./lessons/5-NLP/18-Transformers/README.md), a zatim [20. lekcija](./lessons/5-NLP/20-LangModels/README.md) | Lekcije 14 i 16 pružaju korisnu osnovu. |
| Učenje potkrepljivanjem, genetski algoritmi ili agenti | [Odjeljak VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Te su lekcije uglavnom neovisne o ostalima. |

### Nema GPU-a ni računa u oblaku

Cijeli tečaj možete pohađati na vlastitom računalu. Na stranici [Kako pokrenuti kod](./lessons/0-course-setup/how-to-run.md) navedeno je da ga možete pratiti bez računa za Azure, pretplate ili ključa API-ja modela.

- Počnite s ranim lekcijama. U njima se koriste mali primjeri.
- U kasnijim lekcijama o računalnom vidu i obradi prirodnog jezika treniraju se veći modeli. U tekstu lekcije navedeno je da se neki zadaci „ne mogu lako riješiti na CPU-u“ (8. lekcija), a README odjeljka za obradu prirodnog jezika preporučuje GPU za velike modele. Ako je treniranje sporo, upotrijebite manju mogućnost (pogledajte [Savjete za učenje](#study-tips)) ili pročitajte spremljeni izlaz bilježnice umjesto da je ponovno pokrećete.
- TensorFlow 2.11 i novije verzije na izvornom sustavu Windows ne podržavaju CUDA GPU-ove. Stranica s uputama za pokretanje predlaže WSL2, Linux ili izvođenje na CPU-u.
- Binder blokira dio web-pristupa pa bilježnice koje preuzimaju skupove podataka ili modele ondje možda neće raditi.
- Dostupne su besplatne mogućnosti GPU-a, primjerice Google Colab, no za početak vam nisu potrebne.

### TensorFlow ili PyTorch?

Za većinu lekcija dostupne su obje verzije bilježnice. U 5. lekciji navedeno je da možete odabrati željeni okvir i proći samo bilježnice koje se odnose na njega. Ipak, pročitajte barem jednu verziju u cijelosti jer bilježnice sadrže i teoriju.

| Lekcija | Dostupni materijali |
| -- | -- |
| 2, 3, 4, 6, 21 | Nema odvojenih verzija za PyTorch i TensorFlow. Te bilježnice ne uvoze nijedan od tih okvira. |
| 5 | PyTorch, TensorFlow s Kerasom (niže razine)te Keras (više razine). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Jedna bilježnica za PyTorch i jedna za TensorFlow. |
| 8 | Prijenos učenja u PyTorchu i TensorFlowu. Bilježnica „Adversarial Cat“ dostupna je samo za TensorFlow. |
| 11 | Dvije bilježnice koje podučavaju različite stvari. U bilježnici za TensorFlow obrađuju se naivni pristup s pločicama i regresija graničnih okvira u Kerasu. U bilježnici za PyTorch izrađuju se IoU, nemaksimalno potiskivanje i Average Precision te se pokreće unaprijed trenirani detektor. Pročitajte obje. |
| 19 | Samo TensorFlow. |
| 20 | Samo PyTorch. |
| 23, 24 | Bez okvira. U 23. lekciji koristi se NetLogo. U 24. lekciji čita se tekst. |

Prije instaliranja bilo čega provjerite stranicu lekcije. Primjerice, lekcije o obradi prirodnog jezika imaju jednu datoteku requirements za bilježnice za PyTorch, a drugu za bilježnice za TensorFlow. Osim toga, bilježnica za prepoznavanje imenovanih entiteta u TensorFlowu zahtijeva skup podataka koji najprije preuzimate s Kagglea.

### Lokalni ili hostani modeli umjetne inteligencije

Ovo odgovara odjeljku „Odaberite svoj put“ u [README-u tečaja](./README.md).

| | Lokalni put (počnite ovdje) | Hostani put (neobavezno) |
| -- | -- | -- |
| Gdje se model pokreće | Na vašem računalu | U vašem projektu Microsoft Foundry |
| Što vam je potrebno | Nije potreban račun za Azure, pretplata ni ključ API-ja | Pretplata na Azure i prijava putem Microsoft Entra ID-a |
| Trošak | Vaša vlastita oprema | Korištenje se može naplaćivati |
| Tko upravlja modelom | Vi | Usluga. Modele povlači prema objavljenom rasporedu. |

Za temeljne lekcije nije potreban hostani put. Primjer bilježnice iz 20. lekcije pokreće model lokalno. Lekcije o hostanim modelima nisu obavezne: [laboratorijska vježba s modelom slike MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) zahtijeva račun za Azure, naplaćuje se po slici i nije testirana s aktivnom uslugom. Ako isprobate hostani model, najprije provjerite [raspored povlačenja modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) te u lekciji potražite trenutačni model.

## Prije početka

### Što trebate znati

- **Osnove Pythona.** Trebali biste moći čitati kratke skripte: varijable, petlje, funkcije i popise. Ne morate biti stručnjak.
- **Matematika na razini škole.** Za početak su dovoljni prosjeci, jednostavna vjerojatnost i pojam grafa. Lekcije postupno objašnjavaju ostalo, uključujući gradijentni spust.
- **Znatiželja.** Mijenjat ćete kod i promatrati što će se dogoditi.

Tečaj ne podučava naprednu matematiku. U README-u se preporučuje udžbenik za tu temu.

### Postavite računalo

1. Pročitajte [Početak rada s ovim kurikulumom](./lessons/0-course-setup/setup.md).
2. Slijedite upute na stranici [Kako pokrenuti kod](./lessons/0-course-setup/how-to-run.md). Za lokalni put koriste se miniconda i okruženje nazvano `ai4beg`.
3. Koristite Python 3.11 ili 3.12. U [vodiču za otklanjanje poteškoća](./troubleshoot.md) navedeno je da se određene verzije Kerasa, TensorFlowa i Gensima ne mogu instalirati u starijim ili novijim izdanjima Pythona.
4. Nekompatibilne ovisnosti lekcija držite u zasebnim okruženjima, kako se savjetuje na stranici s uputama za pokretanje.

Ako zasad ne želite ništa instalirati, lekcije možete čitati na GitHubu i pregledati spremljene izlaze u bilježnicama.

### Što znače razine u ovom vodiču

U lekcijama nisu navedene razine. Ovaj vodič koristi tri oznake kao pomoć pri planiranju:

| Oznaka | Značenje |
| -- | -- |
| Početna | Uglavnom čitanje i manje izmjene koda. Brzo se pokreće na prijenosnom računalu. |
| Srednja | Trenirate model ili radite s većim skupom podataka. Računajte na čekanje. |
| Napredna | Dodatne biblioteke i velika preuzimanja; GPU je vrlo koristan. |

### O vremenskim procjenama

Sva vremena u ovom vodiču okvirne su procjene za planiranje, a ne obećanja. Riječ je o rasponima koji ovise o količini čitanja i broju bilježnica u lekciji. Procjene se temelje na sljedećem:

- Čitanje stranice lekcije i rješavanje kvizova: 20 do 40 minuta.
- Prolazak kroz jednu bilježnicu: 45 do 90 minuta.
- Laboratorijske vježbe: dodajte 1 do 3 sata.

U procjene nisu uključeni postavljanje, preuzimanje skupova podataka i modela ni duga izvođenja treniranja. Potrebno vrijeme ovisi o vašoj opremi.

### Kvizovi

Svaka lekcija ima kviz prije predavanja i kviz nakon predavanja. Nisu visokorizični. Prvi kviz priprema vas za temu, a drugi pomaže da je zapamtite. Svi su kvizovi u [internetskoj aplikaciji za kvizove](https://ff-quizzes.netlify.app/), a svaka lekcija vodi na vlastiti kviz. Aplikaciju za kvizove možete pokrenuti i lokalno iz `etc/quiz-app` mape, kako objašnjava [README tečaja](./README.md#quizzes) .

### Što se može naplaćivati

- Za temeljni tečaj na vlastitom računalu nije potrebna nijedna plaćena usluga.
- Hostani modeli nisu obavezni i njihova upotreba može se naplatiti s vaše pretplate na Azure. Laboratorijska vježba s modelom slike MAI naplaćuje se po slici.
- Korištenje GPU računala u oblaku (na primjer, virtualnih računala Azure) također se može naplaćivati. Provjerite cijene i zaustavite računalo kad završite.

## Put učenja

Put slijedi odjeljke tečaja. U svakom retku tablice u stupcu „Učinite ovo“ navedene su aktivnosti iz mape lekcije. Stavke označene kao **Neobavezno** ili **Dodatno** možete preskočiti.

Za svaku lekciju dobro je slijediti postupak iz odjeljka [koraci za samostalno učenje](./lessons/0-course-setup/setup.md) :

1. Riješite kviz prije predavanja.
2. Pročitajte stranicu lekcije.
3. Pokrenite bilježnicu i isprobajte izazov u njoj.
4. Riješite kviz nakon predavanja.
5. Napravite laboratorijsku vježbu ili zadatak, ako postoji.

### Faza 1: Osnove (Lekcije 1 i 2)

**Cilj:** Razumjeti što je umjetna inteligencija, kako se razvijala i kako simbolička umjetna inteligencija prikazuje znanje.

**Preduvjeti:** Za čitanje 1. lekcije nije potrebna nikakva priprema. 2. lekcija sadrži bilježnice, stoga prvo dovršite [pripremu](#set-up-your-computer) .

| Redoslijed | Lekcija | Što napraviti | Okviri | Procijenjeno vrijeme |
| -- | -- | -- | -- | -- |
| 1 | [Uvod i povijest umjetne inteligencije](./lessons/1-Intro/README.md) | Kvizovi, čitanje, izazov. Zadatak (neobavezan): [Game Jam](./lessons/1-Intro/assignment.md), kratak esej. | Nema | 20 do 40 min, uz otprilike 1 h za esej |
| 2 | [Reprezentacija znanja i ekspertni sustavi](./lessons/2-Symbolic/README.md) | Kvizovi, čitanje. Bilježnice: [Životinje](./lessons/2-Symbolic/Animals.ipynb) (ekspertni sustav), [Obiteljska ontologija](./lessons/2-Symbolic/FamilyOntology.ipynb), [Graf koncepta](./lessons/2-Symbolic/MSConceptGraph.ipynb). Zadatak (neobavezan): [Izradite ontologiju](./lessons/2-Symbolic/assignment.md). | Nema | 2 do 4 h za sve tri bilježnice |

**Kontrolna točka.** Spremni ste nastaviti kada možete:

- Objasniti razliku između slabe i jake umjetne inteligencije te opisati Turingov test.
- Razlikovati pristup odozgo prema dolje od pristupa odozdo prema gore u umjetnoj inteligenciji.
- Objasniti razliku između unaprijednog i unatragnog zaključivanja u ekspertnom sustavu.
- Opisati što je ontologija i navesti jednostavan primjer.

### Faza 2: Neuronske mreže (Lekcije 3 do 5)

**Cilj:** Ručno izraditi neuronsku mrežu, a zatim vidjeti kako okviri olakšavaju taj zadatak. Naučiti prepoznati prenaučenost.

**Preduvjeti:** Python i Jupyter instalirani su i rade na vašem računalu. Sada odaberite TensorFlow ili PyTorch.

| Redoslijed | Lekcija | Što napraviti | Okviri | Procijenjeno vrijeme |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kvizovi, čitanje, [bilježnica Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorijska vježba: [višeklasna klasifikacija](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Jedna bilježnica | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 4 | [Višeslojni perceptron i izrada vlastitog okvira](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kvizovi, čitanje, [bilježnica OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorijska vježba: [MNIST s vlastitim okvirom](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Jedna bilježnica | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 5 | [Uvod u okvire i prenaučenost](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kvizovi, čitanje. Jedan od ovih okvira: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow s Kerasom](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), ili [Keras (visoka razina)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorijska vježba: [klasifikacija s PyTorchom ili TensorFlowom](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 do 3 h, laboratorijska vježba +1 do 3 h |

Pregled [odjeljka](./lessons/3-NeuralNetworks/README.md) uvodi model neurona. Ako želite brzo napredovati, u 5. lekciji piše da možete preskočiti bilježnice niske razine i prijeći izravno na onu visoke razine.

**Kontrolna točka.** Spremni ste nastaviti kada možete:

- Opisati umjetni neuron kao ulaze, težine i aktivacijsku funkciju.
- Objasniti vlastitim riječima što rade gradijentni spust i povratno širenje pogreške.
- Trenirati model na znamenkama iz skupa MNIST i navesti njegovu točnost.
- Reći kako otkriti prenaučenost i navesti jedan način njezina smanjenja.

### Faza 3: Računalni vid (Lekcije 6 do 12, uz dodatne sadržaje)

**Cilj:** Raditi sa slikama: obrađivati ih, klasificirati, generirati, pronalaziti objekte u njima i označavati njihove piksele.

**Preduvjeti:** Dobro poznajete sadržaj kontrolne točke 2. faze. Nekoliko bilježnica ovdje preuzima skupove podataka ili unaprijed istrenirane modele.

| Redoslijed | Lekcija | Što napraviti | Okviri | Procijenjeno vrijeme |
| -- | -- | -- | -- | -- |
| 6 | [Uvod u računalni vid. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Bilježnica OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorijska vježba: [otkrivanje kretanja optičkim tokom](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 7 | [Konvolucijske neuronske mreže](./lessons/4-ComputerVision/07-ConvNets/README.md) | Jedna bilježnica: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) ili [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Čitanje: [arhitekture CNN-a](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorijska vježba: [lica kućnih ljubimaca](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 8 | [Unaprijed istrenirane mreže i prijenosno učenje](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Jedna bilježnica: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) ili [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Čitanje: [Trikovi pri treniranju](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Dodatno: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorijska vježba: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 do 3 h, laboratorijska vježba +1 do 3 h |
| 9 | [Autokoderi i VAE-ovi](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Jedna bilježnica: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) ili [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Zadatak je vježba na kraju bilježnice za TensorFlow. | PyTorch, TensorFlow | 1 do 2 h |
| 10 | [Generativne suparničke mreže i prijenos stila](./lessons/4-ComputerVision/10-GANs/README.md) | Jedna bilježnica: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) ili [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Neobavezno: [Prijenos stila](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 do 3 h |
| 11 | [Otkrivanje objekata](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Obje bilježnice podučavaju različitim stvarima: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) i [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorijska vježba: [otkrivanje glave](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h po bilježnici, laboratorijska vježba +1 do 3 h |
| 12 | [Semantička segmentacija. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Jedna bilježnica: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) ili [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorijska vježba: [segmentacija tijela](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), za koju je potrebno ručno preuzeti skup podataka s Kagglea. | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| Neobavezno | [Generiranje i uređivanje slika pomoću modela za slike MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Bilježnica MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Smještena je na poslužitelju, zahtijeva Azure račun, naplaćuje se po slici i nije provjerena uživo. Aktualni model potražite u lekciji. | Model smješten na poslužitelju | 1 do 2 h, uz pripremu Azurea |
| Dodatno | [Multimodalne mreže, CLIP i VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Bilježnica CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Pogledajte lekciju | 1 do 2 h |

Napomene za ovu fazu:

- U 15. lekciji nudi se i [treniranje modela Word2Vec i FastText pomoću Gensima](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Treniraju se vlastiti vektori i uspoređuju u klasifikatoru vijesti. Koristite njegove [zasebne zahtjeve](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) s Pythonom 3.11 ili 3.12.
- U datoteci [README 9. lekcije](./lessons/4-ComputerVision/09-Autoencoders/README.md) piše da se u odjeljku VAE bilježnice za TensorFlow koriste zastarjeli API-ji koje Keras 3 ne podržava te se upućuje na primjer za Keras.
- U datoteci [README 11. lekcije](./lessons/4-ComputerVision/11-ObjectDetection/README.md) članci o YOLO-u označeni su kao povijesni. Pročitajte ih kako biste se upoznali s idejama.
- U laboratorijskoj vježbi MAI slike se generiraju i uređuju. Ona ne klasificira niti otkriva objekte, pa ne zamjenjuje lekcije od 7. do 12.

**Kontrolna točka.** Spremni ste nastaviti kada možete:

- Učitati sliku pomoću OpenCV-a i primijeniti jednostavan filtar ili postupak.
- Objasniti što rade filtri konvolucijske mreže i što je piramidna arhitektura.
- Opisati prijenosno učenje i koristiti unaprijed istreniranu mrežu kao ekstraktor značajki.
- Objasniti kako se generator i diskriminator međusobno nadmeću tijekom treniranja.
- Definirati IoU i nemaksimalno potiskivanje te reći što segmentacija dodaje otkrivanju objekata.

### Faza 4: Obrada prirodnog jezika (Lekcije 13 do 20)

**Cilj:** Pretvoriti tekst u brojeve, naučiti ugradnje riječi, a zatim prijeći s rekurentnih mreža na transformatore i jezične modele.

**Preduvjeti:** Pročitajte [datoteku README odjeljka NLP](./lessons/5-NLP/README.md) prije instaliranja bilo čega. U njoj se objašnjavaju upozorenja vezana uz biblioteke i savjeti o memoriji GPU-a. U njoj piše da su datoteke zahtjeva za lekcije zastarjele i da ih ne treba instalirati bez izmjena.

| Redoslijed | Lekcija | Što napraviti | Okviri | Procijenjeno vrijeme |
| -- | -- | -- | -- | -- |
| 13 | [Prikaz teksta. BoW i TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Jedna bilježnica: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) ili [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Zadatak: [bilježnice](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 14 | [Ugradnje. Word2Vec i GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Jedna bilježnica: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) ili [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Zadatak: [bilježnice](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 15 | [Jezično modeliranje](./lessons/5-NLP/15-LanguageModeling/README.md) | Jedna bilježnica CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) ili [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorijska vježba: [treniranje modela skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 16 | [Rekurentne neuronske mreže](./lessons/5-NLP/16-RNN/README.md) | Jedna bilježnica: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) ili [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Zadatak: [bilježnice](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 17 | [Generativne rekurentne mreže](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Jedna bilježnica: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) ili [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorijska vježba: [generiranje teksta na razini riječi](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 18 | [Transformatori i BERT](./lessons/5-NLP/18-Transformers/README.md) | Jedna bilježnica: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) ili [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Zadatak: [pogledajte lekciju](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 do 2 h |
| 19 | [Prepoznavanje imenovanih entiteta](./lessons/5-NLP/19-NER/README.md) | [Bilježnica NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorijska vježba: [medicinski entiteti](./lessons/5-NLP/19-NER/lab/README.md), za što je potreban skup podataka koji preuzimate nakon registracije. | Samo TensorFlow | 1 do 2 h, laboratorijska vježba +1 do 3 h |
| 20 | [Unaprijed istrenirani veliki jezični modeli](./lessons/5-NLP/20-LangModels/README.md) | [Bilježnica GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Model se pokreće lokalno. Korištenje poslužiteljske opcije iz lekcije nije obavezno. | Samo PyTorch | 1 do 2 h |

Napomene za ovu fazu:

- U 20. lekciji nekoliko je modela navedeno kao povijest. Oni pokazuju kako se područje razvijalo. Informacije o aktualnom modelu na poslužitelju potražite u lekciji i povezanom rasporedu povlačenja iz upotrebe.
- README odjeljka NLP preporučuje GPU za velike modele i daje savjete za probleme s GPU memorijom.

**Provjera znanja.** Spremni ste nastaviti kada možete:

- Pretvoriti rečenicu u vektor vrećice riječi ili TF-IDF vektor i objasniti zašto TF-IDF smanjuje težinu čestih riječi.
- Objasniti što je ugrađivanje riječi i koristiti unaprijed uvježbana ugrađivanja.
- Opisati kako rekurentna ćelija i LSTM pamte prethodne riječi.
- Ukratko objasniti samopažnju i reći po čemu se BERT razlikuje od rekurentne mreže.
- Reći što mjeri perplexity i koja je razlika između lokalnog i hostanog modela.

### Faza 5: Ostale tehnike (Lekcije 21 do 23)

**Cilj:** Upoznati pristupe izvan glavne struje neuronskih mreža: evoluciju, učenje potkrepljivanjem i skupine agenata.

**Preduvjeti:** Za lekcije 21 i 23 potrebno je vrlo malo znanja iz prethodnih faza. Lekcija 22 nadovezuje se na lekcije o neuronskim mrežama.

| Redoslijed | Lekcija | Što učiniti | Okviri | Procijenjeno vrijeme |
| -- | -- | -- | -- | -- |
| 21 | [Genetski algoritmi](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Bilježnica o genetici](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Zadatak: [diofantska jednadžba](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Jedna bilježnica | 1 do 2 h |
| 22 | [Duboko učenje potkrepljivanjem](./lessons/6-Other/22-DeepRL/README.md) | Jedna bilježnica za CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) ili [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Vježba: [uvježbati Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 do 3 h, vježba dodatnih 1 do 3 h |
| 23 | [Višeagentni sustavi](./lessons/6-Other/23-MultiagentSystems/README.md) | Čitanje i modeli u NetLogu. Zadatak: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Nema | 1 do 2 h |

Lekcija 22 koristi Gymnasium. Nakon isprobavanja bilježnice s gradijentom politike ili akter-kritičarom, usporedite je s [dubokim Q-mrežama u PyTorchu](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), koje uče vrijednost svake radnje. Odvojite dodatno vrijeme za njezinih 400 epizoda treniranja. Crtanje okruženja na zaslonu zahtijeva dodatne biblioteke i zaslon. Rezultati jednog pokretanja s fiksnom početnom vrijednošću ne dokazuju pouzdanost u više pokretanja.

**Provjera znanja.** Spremni ste nastaviti kada možete:

- Opisati korake genetskog algoritma: populaciju, odabir, križanje i mutaciju.
- Svojim riječima objasniti što su politika i nagrada u učenju potkrepljivanjem.
- Pokrenuti okruženje Gymnasium i opisati što agent opaža i radi.
- Opisati što model u NetLogu simulira i koja su njegova ograničenja.

### Faza 6: Etika (Lekcija 24)

**Cilj:** Naučiti načela odgovorne umjetne inteligencije i zašto su važna za ono što izrađujete.

**Preduvjeti:** Tekst lekcije kaže da ste u ovom trenutku gotovo završili tečaj, pa je najbolje obraditi je kao posljednju lekciju. Ako želite, možete je pročitati i ranije.

| Redoslijed | Lekcija | Što učiniti | Okviri | Procijenjeno vrijeme |
| -- | -- | -- | -- | -- |
| 24 | [Etika umjetne inteligencije i odgovorna umjetna inteligencija](./lessons/7-Ethics/README.md) | Kvizovi, čitanje i povezana staza Microsoft Learn za samostalno učenje. | Nema | 20 do 40 min |

**Provjera znanja.** Spremni ste završiti tečaj kada možete:

- Navesti šest načela odgovorne umjetne inteligencije iz lekcije i dati primjer za svako od njih.
- Objasniti zašto samo uravnoteživanje podataka ne jamči pravednost.
- Navesti dva alata iz alata Responsible AI Toolbox.

## Savjeti za učenje

1. **Ponovno pokrenite i izvršite sve ćelije.** Prije nego što se pouzdate u bilježnicu, ponovno pokrenite jezgru i izvršite svaku ćeliju od početka. Stranica s uputama za pokretanje to preporučuje jer stari rezultati ne pokazuju radi li trenutačni kod.
2. **Mijenjajte jednu stvar odjednom.** Mnoge bilježnice sadrže izazove u kojima trebate prilagoditi kod. Promijenite jednu postavku, pokrenite ga i zabilježite što se promijenilo.
3. **Vodite dnevnik učenja.** Nakon svake lekcije napišite tri retka: što ste naučili, što vas je zbunilo i što želite sljedeće isprobati.
4. **Riješite kvizove.** Prvi kviz govori na što trebate obratiti pozornost. Drugi pokazuje što vam je ostalo u pamćenju.
5. **Odaberite jedan okvir.** U lekcijama piše da možete slijediti jedan okvir. Prebacivanje usred tečaja otežava usporedbe.
6. **Koristite manju mogućnost ako je treniranje sporo.** Vodič za otklanjanje poteškoća predlaže korištenje oglednih podataka, a README za NLP predlaže manju veličinu minibatcha kad ponestane memorije. Ako ne možete čekati, pročitajte spremljene rezultate u bilježnici.
7. **Pročitajte prije pokretanja.** Pregledajte kod prije pokretanja i nemojte učitavati bilježnice ni datoteke modela iz izvora kojima ne vjerujete.
8. **Držite okruženja odvojenima.** Ako je za lekciju potrebna drugačija verzija biblioteke, stvorite novo okruženje. Nemojte nadograđivati sve u okruženju tečaja.

## Nastavite učiti

### Microsoft Learn

README tečaja povezuje na ove module i zbirke:

- [Zbirka Microsoft Learn za ovaj tečaj](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Uvod u računalni vid uz TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Uvod u obradu prirodnog jezika uz TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Prihvatite načela i prakse odgovorne umjetne inteligencije](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Započnite s aplikacijama i agentima umjetne inteligencije na servisu Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Razvijajte generativne aplikacije umjetne inteligencije u Microsoft Foundryju](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Ostali kurikulumi

README tečaja navodi povezane tečajeve istog tima. Ovo su dobri sljedeći koraci:

| Ako želite učiti o... | Isprobajte |
| -- | -- |
| Klasičnom strojnom učenju | [ML for Beginners](https://aka.ms/ml-beginners) |
| Radu s podacima | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generativnim aplikacijama umjetne inteligencije | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentima | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Protokolu konteksta modela | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Pogledajte odjeljak „Ostali kurikulumi” u [README-u tečaja](./README.md) za cijeli popis.

### Zajednica

- Pridružite se [poslužitelju Microsoft Foundry na Discordu](https://discord.gg/nTYy5BXMWG) kako biste upoznali druge polaznike.
- Pitanja o proizvodima postavljajte na [forumu za razvojne inženjere Microsoft Foundry](https://aka.ms/foundry/forum).
- Pridružite se [raspravama o tečaju](https://github.com/microsoft/AI-For-Beginners/discussions) ili [prijavite problem](https://github.com/microsoft/AI-For-Beginners/issues) ako uočite pogrešku.

## Uobičajeni problemi

Ovi su unosi navedeni u [vodiču za otklanjanje poteškoća](./troubleshoot.md). Ondje najprije potražite korake.

| Ako naiđete na... | Pročitajte |
| -- | -- |
| `ModuleNotFoundError` pogreške ili pogreške pri uvozu, odnosno pogrešnu verziju Pythona | Problemi s okruženjem Pythona (stavku 2) |
| `jupyter: command not found` | Jupyter nije instaliran (stavku 3) |
| sukobe verzija ili upozorenja o nekompatibilnim paketima | Sukobi verzija ovisnosti (stavku 4) |
| konfiguraciju koja nedostaje ili `KeyError` za neku postavku | Varijable okruženja nisu postavljene (stavku 5) |
| bilježnicu koja se ne može otvoriti | Bilježnica se ne može otvoriti ili pokrenuti (stavku 6) |
| jezgra se ruši ili ponovno pokreće, odnosno ponestaje vam memorije | Rušenje ili zamrzavanje jezgre (stavku 7) |
| spore bilježnice | Bilježnice rade sporo (stavku 8) |
| neuspjelo kloniranje | Spremište se ne može pravilno klonirati (stavku 1) |

Još uvijek imate poteškoća? Najprije pretražite [postojeće probleme](https://github.com/microsoft/AI-For-Beginners/issues) pa otvorite novi problem s nazivom lekcije i cijelom porukom o pogrešci.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->