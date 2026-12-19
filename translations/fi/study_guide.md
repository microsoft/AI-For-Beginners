# Opiskeluopas

Tämä opas auttaa sinua suunnittelemaan opintosi AI for Beginners -kurssilla. Se kertoo, mistä aloittaa, mitä kullakin oppitunnilla tehdään, kuinka paljon aikaa kannattaa varata ja mistä tiedät olevasi valmis seuraavaan vaiheeseen. Opas ei korvaa oppitunteja. Kunkin oppitunnin sivu ja muistikirja ovat ensisijainen tietolähde.

Linkit tarkistettu: tämän oppaan linkit tarkistettiin 11. joulukuuta 2026.

Aiheeseen liittyvät sivut: [kurssin README](./README.md), [vianmääritysopas](./troubleshoot.md)ja [asennusopas](./lessons/0-course-setup/setup.md).

## Sisällys

- [Valitse oma polkusi](#choose-your-path)
- [Ennen aloittamista](#before-you-begin)
- [Opintopolku](#learning-path)
- [Opiskeluvinkkejä](#study-tips)
- [Jatka oppimista](#keep-learning)
- [Yleisiä ongelmia](#common-problems)

## Valitse oma polkusi

Valitse rivi, joka kuvaa tilannettasi parhaiten. Voit vaihtaa polkua milloin tahansa.

| Jos olet... | Aloita tästä | Sen jälkeen |
| -- | -- | -- |
| uusi tekoälyn parissa | [Oppitunti 1](./lessons/1-Intro/README.md), ja seuraa sitten [Opintopolkua](#learning-path) järjestyksessä | Tee yksi oppitunti kerrallaan. Tee tietovisat ja yksi muistikirja oppituntia kohden. |
| Aikaa on vähän | Alla oleva [pikapolku](#fast-track) voi auttaa | Palaa myöhemmin väliin jääneisiin oppitunteihin. |
| koneoppiminen on jo tuttua | [Tunnetko jo koneoppimisen?](#already-know-ml) alla | Silmäile tutut oppitunnit. Pysähdy tekemään sinulle uusia muistikirjoja. |
| sinulla ei ole grafiikkasuoritinta eikä pilvitiliä | [Ei grafiikkasuoritinta eikä pilvitiliä](#no-gpu-no-cloud-account) alla | Aloita paikallisesti. Et tarvitse tiliä aloittaaksesi. |
| pohdit TensorFlow'n ja PyTorchin välillä | [TensorFlow vai PyTorch?](#tensorflow-or-pytorch) alla | Valitse toinen ja pysy siinä. |
| olet kiinnostunut isännöidyistä kielimalleista | [Paikalliset vai isännöidyt mallit](#local-or-hosted-ai-models) alla | Suorita ensin ydintunnit. Isännöidyt mallit ovat valinnaisia. |

### Uusi tekoälyn parissa

1. Lue tämän oppaan osio [Ennen aloittamista](#before-you-begin) .
2. Valinnainen lämmittely: [aloittelijaystävälliset esimerkit](./examples/README.md) ovat lyhyitä, itsenäisiä ohjelmia. Tarkista kyseiseltä sivulta, mitä Python-versiota niissä edellytetään. Kurssin muistikirjat tarvitsevat Python 3.11:n tai 3.12:n.
3. Seuraa [opintopolkua](#learning-path) Oppitunnista 1 alkaen. Kurssi on suunniteltu 12 viikolle, noin kahden oppitunnin viikkotahdilla, mutta voit edetä hitaammin.

### Pikapolku

Tämä järjestys kulkee läpi kurssin yhtenäisenä kokonaisuutena: neuroverkkojen perusteet, konenäkö, teksti, kielimallit ja etiikka. Se ohittaa symbolisen oppitunnin, oman kehyksen oppitunnin ja myöhemmät konenäön oppitunnit.

| Järjestys | Oppitunti | Miksi se kuuluu pikapolkuun |
| -- | -- | -- |
| 1 | [Oppitunti 1: Tekoälyn esittely ja historia](./lessons/1-Intro/README.md) | Tarjoaa sanaston kaikkeen muuhun. |
| 2 | [Oppitunti 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Ensimmäinen opetettava mallisi. |
| 3 | [Oppitunti 5: Johdatus kehyksiin ja ylisovittamiseen](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Esittelee valitsemasi kehyksen ja ylisovittamisen. |
| 4 | [Oppitunti 7: Konvoluutioneuroverkot](./lessons/4-ComputerVision/07-ConvNets/README.md) | Nykyaikaisten kuvamallien keskeinen idea. |
| 5 | [Oppitunti 8: Esikoulutetut verkot ja siirto-oppiminen](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Useimmat projektit alkavat olemassa olevien mallien uudelleenkäytöstä. |
| 6 | [Oppitunti 13: Tekstin esittäminen](./lessons/5-NLP/13-TextRep/README.md) | Miten tekstistä tulee numeroita. |
| 7 | [Oppitunti 14: Upotukset](./lessons/5-NLP/14-Embeddings/README.md) | Sanat vektoreina. |
| 8 | [Oppitunti 16: Rekurrentit neuroverkot](./lessons/5-NLP/16-RNN/README.md) | Sekvenssien käsittelyyn tarkoitetut mallit. |
| 9 | [Oppitunti 18: Transformer-mallit](./lessons/5-NLP/18-Transformers/README.md) | Nykyisten kielimallien taustalla oleva arkkitehtuuri. |
| 10 | [Oppitunti 20: Esikoulutetut suuret kielimallit](./lessons/5-NLP/20-LangModels/README.md) | Esikoulutetun kielimallin käyttäminen. |
| 11 | [Oppitunti 24: Tekoälyn etiikka ja vastuullinen tekoäly](./lessons/7-Ethics/README.md) | Älä jätä tätä väliin. |

Koko kokonaisuuden suunnitteluarvio: noin 12–21 tuntia ilman harjoitustöitä. Arvioiden perusteet selitetään osiossa [Ennen aloittamista](#before-you-begin).

### Tunnetko jo koneoppimisen?

Voit hypätä kurssin keskivaiheille. Oppitunnit rakentuvat osion III ideoiden varaan (neuroverkot), joten silmäile ensin oppitunnit 3–5. Oppitunti 5 esittelee kehysten muistikirjat, joten pääset nopeasti mukaan kurssin TensorFlow- tai PyTorch-tyyliin.

| Tavoitteesi | Aloituskohta | Huomioita |
| -- | -- | -- |
| Konenäkö | [Oppitunti 7: Konvoluutioneuroverkot](./lessons/4-ComputerVision/07-ConvNets/README.md) | Oppitunnissa 6 käsitellään OpenCV-kuvankäsittelyä. Tee se, jos et ole käyttänyt OpenCV:tä. |
| Luonnollisen kielen käsittely | [Oppitunti 13: Tekstin esittäminen](./lessons/5-NLP/13-TextRep/README.md) | Lue ensin [NLP-osion README](./lessons/5-NLP/README.md) . Siinä kerrotaan kirjastojen huomioitavista rajoituksista. |
| Kielimallit | [Oppitunti 18: Transformer-mallit](./lessons/5-NLP/18-Transformers/README.md), sitten [Oppitunti 20](./lessons/5-NLP/20-LangModels/README.md) | Oppitunnit 14 ja 16 tarjoavat hyödyllistä taustatietoa. |
| Vahvistusoppiminen, geneettiset algoritmit tai agentit | [Osio VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Nämä oppitunnit ovat suurelta osin riippumattomia muista. |

### Ei grafiikkasuoritinta eikä pilvitiliä

Voit käydä koko kurssin omalla tietokoneellasi. Sivulla [Koodin suorittaminen](./lessons/0-course-setup/how-to-run.md) kerrotaan, että voit seurata ohjeita ilman Azure-tiliä, tilausta tai mallin API-avainta.

- Aloita varhaisista oppitunneista. Niissä käytetään pieniä esimerkkejä.
- Myöhempien konenäön ja NLP:n oppituntien mallit ovat suurempia. Oppitunnin tekstissä todetaan, että joitakin tehtäviä "ei voi helposti ratkaista suorittimella" (Oppitunti 8), ja NLP-osion README suosittelee grafiikkasuoritinta suurille malleille. Jos opetus on hidasta, käytä pienempää vaihtoehtoa (katso [Opiskeluvinkit](#study-tips)) tai lue muistikirjaan tallennettu tuloste sen sijaan, että suorittaisit sen uudelleen.
- Windowsissa natiivisti käytettäessä TensorFlow 2.11 ja uudemmat versiot eivät tue CUDA-grafiikkasuorittimia. Koodin suorittamista käsittelevä sivu suosittelee WSL2:ta, Linuxia tai suorittimella suorittamista.
- Binder rajoittaa joitakin verkkoyhteyksiä, joten muistikirjat, jotka lataavat tietojoukkoja tai malleja, eivät välttämättä toimi siellä.
- Maksuttomia grafiikkasuoritinvaihtoehtoja on saatavilla, kuten Google Colab, mutta et tarvitse niitä aloittaaksesi.

### TensorFlow vai PyTorch?

Useimmista oppitunneista on saatavilla muistikirjat molemmille. Oppitunnissa 5 sanotaan, että voit valita haluamasi kehyksen ja käydä läpi vain sitä vastaavat muistikirjat. Lue kuitenkin vähintään yksi versio kokonaan, sillä muistikirjat sisältävät myös teoriaa.

| Oppitunti | Saatavilla olevat versiot |
| -- | -- |
| 2, 3, 4, 6, 21 | Ei PyTorch- tai TensorFlow-jakoa. Näissä muistikirjoissa ei tuoda kumpaakaan kehystä. |
| 5 | PyTorch, TensorFlow Kerasilla (matalan tason)ja Keras (korkean tason). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Yksi PyTorch-muistikirja ja yksi TensorFlow-muistikirja. |
| 8 | PyTorch- ja TensorFlow-siirto-oppiminen. "Adversarial Cat" -muistikirja on saatavilla vain TensorFlow'lle. |
| 11 | Kaksi eri asioita opettavaa muistikirjaa. TensorFlow-versiossa käsitellään naiivia ruudukkolähestymistapaa ja rajauslaatikkoregressiota Kerasissa. PyTorch-versiossa toteutetaan IoU, ei-maksimaalinen vaimennus ja Average Precision sekä käytetään esikoulutettua tunnistinta. Lue molemmat. |
| 19 | Vain TensorFlow. |
| 20 | Vain PyTorch. |
| 23, 24 | Ei kehystä. Oppitunnissa 23 käytetään NetLogoa. Oppitunti 24 on luettavaa. |

Tarkista oppitunnin sivu ennen minkään asentamista. Esimerkiksi NLP-oppitunneilla on erilliset requirements-tiedostot PyTorch- ja TensorFlow-muistikirjoille, ja TensorFlow'n nimettyjen entiteettien tunnistamisen muistikirjaa varten on ensin ladattava tietojoukko Kagglesta.

### Paikalliset vai isännöidyt tekoälymallit

Tämä vastaa osion "Valitse reittisi" sisältöä sivulla [kurssin README](./README.md).

| | Paikallinen reitti (aloita tästä) | Isännöity reitti (valinnainen) |
| -- | -- | -- |
| Missä malli suoritetaan | Tietokoneellasi | Omassa Microsoft Foundry -projektissasi |
| Mitä tarvitset | Ei Azure-tiliä, tilausta eikä API-avainta | Azure-tilaus ja kirjautuminen Microsoft Entra ID:llä |
| Kustannukset | Oma laitteistosi | Käyttö voi olla maksullista |
| Kuka hallinnoi mallia | Sinä | Palvelu. Se poistaa malleja käytöstä julkaistun aikataulun mukaisesti. |

Ydintunnit eivät edellytä isännöityä reittiä. Oppitunnin 20 esimerkkimuistikirja suorittaa mallin paikallisesti. Isännöityjä malleja käsittelevät oppitunnit ovat valinnaisia: [MAI-kuvamallin harjoitus](./lessons/4-ComputerVision/X1-MAIVision/README.md) edellyttää Azure-tiliä, on maksullinen kuvaa kohden, eikä sitä ole testattu käytössä olevaa palvelua vasten. Jos kokeilet isännöityä mallia, tarkista ensin [käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ja katso oppitunnista, mikä malli on tällä hetkellä käytössä.

## Ennen aloittamista

### Mitä sinun on hyvä tietää

- **Pythonin perusteet.** Sinun pitäisi osata lukea lyhyitä skriptejä: muuttujia, silmukoita, funktioita ja listoja. Sinun ei tarvitse olla asiantuntija.
- **Koulumatematiikka.** Keskiarvot, yksinkertainen todennäköisyyslaskenta ja graafin käsite riittävät alkuun. Oppitunnit selittävät edetessään loputkin, myös gradienttilaskeutumisen.
- **Uteliaisuus.** Muutat koodia ja katsot, mitä tapahtuu.

Kurssilla ei opeteta syvällistä matematiikkaa. README suosittelee siihen oppikirjaa.

### Tietokoneen käyttöönotto

1. Lue [Opetussuunnitelman aloittaminen](./lessons/0-course-setup/setup.md).
2. Seuraa ohjeita sivulla [Koodin suorittaminen](./lessons/0-course-setup/how-to-run.md). Paikallisessa reitissä käytetään minicondaa ja ympäristöä nimeltä `ai4beg`.
3. Käytä Python 3.11:tä tai 3.12:ta. [Vianmääritysoppaassa](./troubleshoot.md) kerrotaan, etteivät Kerasin, TensorFlow'n ja Gensimin lukitut versiot asennu vanhoihin tai uudempiin Python-versioihin.
4. Pidä keskenään yhteensopimattomien oppituntien riippuvuudet erillisissä ympäristöissä, kuten koodin suorittamista käsittelevällä sivulla neuvotaan.

Jos et halua vielä asentaa mitään, voit lukea oppitunnit GitHubissa ja tarkastella muistikirjoihin tallennettuja tuloksia.

### Mitä oppaan tasot tarkoittavat

Oppitunneissa ei ilmoiteta tasoja. Tässä oppaassa käytetään kolmea tasomerkintää opiskelun suunnittelun apuna:

| Merkintä | Merkitys |
| -- | -- |
| Aloittelija | Enimmäkseen lukemista ja pieniä koodimuutoksia. Suoritus on nopeaa kannettavalla tietokoneella. |
| Keskitaso | Opetat mallia tai käsittelet suurempaa tietojoukkoa. Varaudu odotteluun. |
| Edistynyt | Lisäkirjastoista ja suurista latauksista on hyötyä, ja grafiikkasuoritin auttaa paljon. |

### Aika-arvioista

Kaikki tämän oppaan ajat ovat suunnitteluarvioita, eivät lupauksia. Ne ovat vaihteluvälejä, jotka perustuvat luettavan aineiston määrään ja oppitunnin muistikirjojen lukumäärään. Arvioissa oletetaan, että:

- Oppitunnin sivun lukemiseen ja tietovisojen tekemiseen kuluu 20–40 minuuttia.
- Yhden muistikirjan läpikäymiseen kuluu 45–90 minuuttia.
- Harjoitustöihin kuluu lisäksi 1–3 tuntia.

Arvioihin eivät sisälly käyttöönotto, tietojoukkojen ja mallien lataaminen eivätkä pitkät opetusajot. Käyttämäsi aika riippuu laitteistostasi.

### Tietovisat

Jokaisella oppitunnilla on ennen luentoa tehtävä tietovisa ja sen jälkeinen tietovisa. Niissä ei tavoitella korkeita panoksia. Ensimmäinen tietovisa valmistaa sinua aiheeseen ja toinen auttaa muistamaan sen. Kaikki tietovisat ovat [verkkotietovisapalvelussa](https://ff-quizzes.netlify.app/), ja kullakin oppitunnilla on linkki omaan tietovisaansa. Voit myös suorittaa tietovisapalvelun paikallisesti kansiosta `etc/quiz-app` , kuten [kurssin README](./README.md#quizzes) neuvoo.

### Mistä voi aiheutua kustannuksia

- Ydinkurssin voi käydä omalla tietokoneella ilman maksullisia palveluja.
- Isännöityjen mallien reitit ovat valinnaisia, ja niistä voi tulla veloituksia Azure-tilauksellesi. MAI-kuvaharjoitus on maksullinen kuvaa kohden.
- Pilven grafiikkasuoritinkoneista (kuten Azure-virtuaalikoneista) voi myös tulla veloituksia. Tarkista hinnat ja sammuta kone, kun olet valmis.

## Opintopolku

Opintopolku seuraa kurssin osioita. Kunkin taulukon "Tee tämä" -sarakkeessa luetellaan oppitunnin kansiossa olevat tehtävät. Merkinnällä **Valinnainen** tai **Lisätehtävä** merkityt tehtävät voi ohittaa.

Jokaisen oppitunnin kohdalla [itseopiskelun vaiheet](./lessons/0-course-setup/setup.md) toimivat hyvin:

1. Tee luentoa edeltävä tietovisa.
2. Lue oppitunnin sivu.
3. Suorita muistikirja ja kokeile siinä olevaa haastetta.
4. Tee luennon jälkeinen tietovisa.
5. Tee harjoitus tai tehtävä, jos sellainen on.

### Vaihe 1: perusteet (Oppitunnit 1 ja 2)

**Tavoite:** Ymmärrä, mitä tekoäly on, miten se on kehittynyt ja miten symbolinen tekoäly esittää tietoa.

**Aloitusvaatimukset:** Oppitunnin 1 lukemiseen ei tarvita asennuksia. Oppitunnin 2 muistikirjoissa on koodia, joten tee ensin [asennukset](#set-up-your-computer) .

| Järjestys | Oppitunti | Tee tämä | Kehykset | Arvioitu aika |
| -- | -- | -- | -- | -- |
| 1 | [Tekoälyn esittely ja historia](./lessons/1-Intro/README.md) | Tietovisat, lukemista, haaste. Tehtävä (valinnainen): [Game Jam](./lessons/1-Intro/assignment.md), lyhyt essee. | Ei mitään | 20–40 min, lisäksi noin 1 h esseeseen |
| 2 | [Tiedon esittäminen ja asiantuntijajärjestelmät](./lessons/2-Symbolic/README.md) | Tietovisat, lukemista. Muistikirjat: [Eläimet](./lessons/2-Symbolic/Animals.ipynb) (asiantuntijajärjestelmä), [Perheontologia](./lessons/2-Symbolic/FamilyOntology.ipynb), [Käsitegraafi](./lessons/2-Symbolic/MSConceptGraph.ipynb). Tehtävä (valinnainen): [Rakenna ontologia](./lessons/2-Symbolic/assignment.md). | Ei mitään | 2–4 h kaikkiin kolmeen muistikirjaan |

**Välietappi.** Voit siirtyä eteenpäin, kun osaat:

- Selittää heikon ja vahvan tekoälyn eron sekä kuvata Turingin testin.
- Erottaa ylhäältä alas- ja alhaalta ylös -lähestymistavat tekoälyyn.
- Selittää asiantuntijajärjestelmän eteenpäin suuntautuvan ja taaksepäin suuntautuvan päättelyn eron.
- Kuvailla, mikä ontologia on, ja antaa siitä pienen esimerkin.

### Vaihe 2: neuroverkot (Oppitunnit 3–5)

**Tavoite:** Rakenna neuroverkko käsin ja katso sitten, miten kehykset helpottavat työtä. Opettele tunnistamaan ylisovittaminen.

**Aloitusvaatimukset:** Pythonin ja Jupyterin on toimittava tietokoneellasi. Valitse nyt TensorFlow tai PyTorch.

| Järjestys | Oppitunti | Tee tämä | Kehykset | Arvioitu aika |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Tietovisat, lukemista, [Perceptron-muistikirja](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Harjoitus: [moniluokkainen luokittelu](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Yksi muistikirja | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 4 | [Monikerroksinen perceptron ja oman kehyksen luominen](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Tietovisat, lukemista, [OwnFramework-muistikirja](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Harjoitus: [MNIST omalla kehyksellä](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Yksi muistikirja | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 5 | [Johdatus kehyksiin ja ylisovittamiseen](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Tietovisat, lukemista. Valitse yksi: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow ja Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), tai [Keras (korkean tason)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Harjoitus: [luokittelu PyTorchilla tai TensorFlow’lla](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5–3 h, harjoitukseen lisäksi 1–3 h |

Osion [yleiskatsauksessa](./lessons/3-NeuralNetworks/README.md) esitellään neuronin malli. Jos haluat edetä nopeasti, oppitunnissa 5 sanotaan, että voit ohittaa matalan tason muistikirjat ja siirtyä suoraan korkean tason muistikirjaan.

**Välietappi.** Voit siirtyä eteenpäin, kun osaat:

- Kuvailla keinotekoisen neuronin syötteiden, painojen ja aktivointifunktion avulla.
- Selittää omin sanoin, mitä gradienttilaskeutuminen ja virheen takaisinvienti tekevät.
- Opettaa mallin MNIST-numeroilla ja ilmoittaa sen tarkkuuden.
- Kertoa, miten ylisovittamisen voi havaita, ja nimetä yhden tavan vähentää sitä.

### Vaihe 3: konenäkö (Oppitunnit 6–12 sekä lisämateriaalia)

**Tavoite:** Käsittele kuvia: prosessoi ja luokittele niitä, luo niitä, etsi niistä kohteita ja merkitse niiden pikseleitä.

**Aloitusvaatimukset:** Vaiheen 2 välietapin asioiden tulee olla hallussa. Useat tämän vaiheen muistikirjat lataavat tietojoukkoja tai esikoulutettuja malleja.

| Järjestys | Oppitunti | Tee tämä | Kehykset | Arvioitu aika |
| -- | -- | -- | -- | -- |
| 6 | [Johdatus konenäköön. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV-muistikirja](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Harjoitus: [liikkeen tunnistaminen optisella virtauksella](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 7 | [Konvoluutioneuroverkot](./lessons/4-ComputerVision/07-ConvNets/README.md) | Yksi muistikirja: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) tai [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lukemista: [CNN-arkkitehtuurit](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Harjoitus: [lemmikkien kasvot](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 8 | [Esikoulutetut verkot ja siirto-oppiminen](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Yksi muistikirja: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) tai [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lukemista: [Koulutusvinkkejä](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Lisämateriaalia: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Harjoitus: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5–3 h, harjoitukseen lisäksi 1–3 h |
| 9 | [Autoenkooderit ja VAE:t](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Yksi muistikirja: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) tai [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Tehtävä on TensorFlow-muistikirjan lopussa oleva tehtävä. | PyTorch, TensorFlow | 1–2 h |
| 10 | [Generatiiviset kilpailevat verkot ja tyylinsiirto](./lessons/4-ComputerVision/10-GANs/README.md) | Yksi muistikirja: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) tai [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Valinnainen: [Tyylinsiirto](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5–3 h |
| 11 | [Kohteiden tunnistus](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Molemmat muistikirjat opettavat eri asioita: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) ja [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Harjoitus: [päiden tunnistus](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1–2 h muistikirjaa kohti, harjoitukseen lisäksi 1–3 h |
| 12 | [Semanttinen segmentointi. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Yksi muistikirja: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) tai [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Harjoitus: [kehon segmentointi](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), johon tarvitaan Kagglesta manuaalisesti ladattava tietojoukko. | PyTorch, TensorFlow | 1–2 h, harjoitukseen lisäksi 1–3 h |
| Valinnainen | [Luo ja muokkaa kuvia MAI-kuvamallilla](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI-muistikirja](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Palvelussa isännöity, vaatii Azure-tilin, maksaa kuvan mukaan eikä sitä ole validoitu reaaliajassa. Katso oppitunnista käytössä oleva malli. | Palvelussa isännöity malli | 1–2 h sekä Azuren käyttöönotto |
| Lisämateriaalia | [Multimodaaliset verkot, CLIP ja VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP-muistikirja](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Katso oppitunti | 1–2 h |

Tämän vaiheen huomioita:

- Oppitunnissa 15 tarjotaan myös [Word2Vecin ja FastTextin kouluttamista Gensimillä](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Siinä koulutetaan omat vektorit ja vertaillaan niitä uutisluokittimessa. Käytä sen [erillisiä riippuvuuksia](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) Python 3.11:n tai 3.12:n kanssa.
- Oppitunnin 9 [README-tiedostossa](./lessons/4-ComputerVision/09-Autoencoders/README.md) kerrotaan, että TensorFlow-muistikirjan VAE-osiossa käytetään vanhoja rajapintoja, joita Keras 3 ei tue, ja siinä viitataan sen sijaan Keras-esimerkkiin.
- Oppitunnin 11 [README-tiedostossa](./lessons/4-ComputerVision/11-ObjectDetection/README.md) YOLO-artikkelit on merkitty historiallisiksi. Lue ne saadaksesi käsityksen ideoista.
- MAI-harjoituksessa luodaan ja muokataan kuvia. Sillä ei luokitella eikä tunnisteta kohteita, joten se ei korvaa oppitunteja 7–12.

**Välietappi.** Voit siirtyä eteenpäin, kun osaat:

- Ladata kuvan OpenCV:llä ja käyttää siihen yksinkertaista suodatinta tai toimintoa.
- Selittää, mitä konvoluutioneuroverkon suodattimet tekevät ja mikä pyramidimainen arkkitehtuuri on.
- Kuvailla siirto-oppimista ja käyttää esikoulutettua verkkoa piirteiden poimijana.
- Selittää, miten generaattori ja erottelija koulutetaan kilpailemaan keskenään.
- Määritellä IoU:n ja ei-maksimaalisen vaimennuksen sekä kertoa, mitä segmentointi lisää kohteiden tunnistamiseen.

### Vaihe 4: luonnollisen kielen käsittely (Oppitunnit 13–20)

**Tavoite:** Muunna teksti numeroiksi, opi sana upotuksia ja siirry sitten rekurrenteista verkoista transformereihin ja kielimalleihin.

**Aloitusvaatimukset:** Lue [NLP-osion README-tiedosto](./lessons/5-NLP/README.md) ennen minkään asentamista. Siinä kerrotaan kirjastojen huomioitavista seikoista ja näytönohjaimen muistin käyttöön liittyvistä vinkeistä. Tiedoston mukaan oppituntien vaatimusluettelot ovat vanhentuneita, eikä niitä pidä asentaa sellaisenaan.

| Järjestys | Oppitunti | Tee tämä | Kehykset | Arvioitu aika |
| -- | -- | -- | -- | -- |
| 13 | [Tekstin esittäminen. BoW ja TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Yksi muistikirja: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) tai [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Tehtävä: [muistikirjat](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 14 | [Upotukset. Word2Vec ja GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Yksi muistikirja: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) tai [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Tehtävä: [muistikirjat](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 15 | [Kielimallinnus](./lessons/5-NLP/15-LanguageModeling/README.md) | Yksi CBoW-muistikirja: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) tai [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Harjoitus: [kouluta skip-gram-malli](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 16 | [Rekurrentit neuroverkot](./lessons/5-NLP/16-RNN/README.md) | Yksi muistikirja: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) tai [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Tehtävä: [muistikirjat](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 17 | [Generatiiviset rekurrentit verkot](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Yksi muistikirja: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) tai [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Harjoitus: [sanatason tekstin generointi](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 18 | [Transformerit ja BERT](./lessons/5-NLP/18-Transformers/README.md) | Yksi muistikirja: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) tai [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Tehtävä: [katso oppitunti](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 19 | [Nimettyjen entiteettien tunnistus](./lessons/5-NLP/19-NER/README.md) | [NER-muistikirja](./lessons/5-NLP/19-NER/NER-TF.ipynb). Harjoitus: [lääketieteelliset entiteetit](./lessons/5-NLP/19-NER/lab/README.md), johon tarvitaan rekisteröitymisen jälkeen ladattava tietojoukko. | Vain TensorFlow | 1–2 h, harjoitukseen lisäksi 1–3 h |
| 20 | [Esikoulutetut suuret kielimallit](./lessons/5-NLP/20-LangModels/README.md) | [GPT-muistikirja](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Malli suoritetaan paikallisesti. Oppitunnissa esitelty isännöity vaihtoehto on valinnainen. | Vain PyTorch | 1–2 h |

Tämän vaiheen huomioita:

- Oppitunnissa 20 useat mallit mainitaan historiallisina. Ne havainnollistavat alan kehitystä. Katso oppitunnista ja siinä linkitetystä käytöstä poistamisen aikataulusta tiedot nykyisestä isännöidystä mallista.
- NLP-osion README suosittelee näytönohjainta suurille malleille ja antaa vinkkejä näytönohjaimen muistiin liittyviin ongelmiin.

**Välietappi.** Olet valmis jatkamaan, kun osaat:

- Muuttaa lauseen bag-of-words- tai TF-IDF-vektoriksi ja kertoa, miksi TF-IDF pienentää yleisten sanojen painoa.
- Selittää, mitä sana-upotus tarkoittaa, ja käyttää valmiiksi koulutettuja upotuksia.
- Kuvailla, miten rekurrentti solu ja LSTM muistavat aiempia sanoja.
- Selittää yleisellä tasolla, mitä itsehuomio on, ja kertoa, miten BERT eroaa rekurrentista verkosta.
- Kertoa, mitä perplexity mittaa ja miten paikallinen malli eroaa isännöidystä mallista.

### Vaihe 5: Muita tekniikoita (Oppitunnit 21–23)

**Tavoite:** Tutustu neuroverkkojen valtavirran ulkopuolisiin lähestymistapoihin: evoluutioon, palkkio-oppimiseen ja agenttiryhmiin.

**Lähtötaso:** Oppitunnit 21 ja 23 edellyttävät vain vähän aiempien vaiheiden tietoja. Oppitunti 22 rakentuu neuroverkkoja käsittelevien oppituntien varaan.

| Järjestys | Oppitunti | Tehtävä | Kehykset | Arvioitu aika |
| -- | -- | -- | -- | -- |
| 21 | [Geneettiset algoritmit](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Geneettisiä algoritmeja käsittelevä muistikirja](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Tehtävä: [Diofantoksen yhtälö](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Yksi muistikirja | 1–2 h |
| 22 | [Syvävahvistusoppiminen](./lessons/6-Other/22-DeepRL/README.md) | Yksi CartPole-muistikirja: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) tai [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Harjoitus: [kouluta Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 h, harjoitus lisäksi 1–3 h |
| 23 | [Moniagenttijärjestelmät](./lessons/6-Other/23-MultiagentSystems/README.md) | Lukemista ja NetLogo-malleja. Tehtävä: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Ei mitään | 1–2 h |

Oppitunnilla 22 käytetään Gymnasiumia. Kun olet kokeillut policy gradient- tai actor-critic-muistikirjaa, vertaa sitä seuraavaan: [PyTorchin Deep Q-Networks](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), joka oppii kunkin toiminnon arvon. Varaa lisäaikaa sen 400 koulutusjaksolle. Ympäristön piirtäminen näytölle edellyttää lisäkirjastoja ja näyttöä. Yhden siemenarvon avulla saadut tulokset eivät osoita luotettavuutta eri ajojen välillä.

**Välietappi.** Olet valmis jatkamaan, kun osaat:

- Kuvailla geneettisen algoritmin vaiheet: populaatio, valinta, risteytys ja mutaatio.
- Selittää omin sanoin, mitä politiikka ja palkkio tarkoittavat vahvistusoppimisessa.
- Suorittaa Gymnasium-ympäristön ja kuvailla, mitä agentti havaitsee ja tekee.
- Kuvailla, mitä NetLogo-malli simuloi ja mitkä ovat sen rajoitukset.

### Vaihe 6: Etiikka (Oppitunti 24)

**Tavoite:** Tutustu vastuullisen tekoälyn periaatteisiin ja siihen, miksi niillä on merkitystä rakentamiesi asioiden kannalta.

**Lähtötaso:** Oppitunnin tekstissä sanotaan, että kurssi on tässä vaiheessa lähes suoritettu, joten oppitunti sopii parhaiten viimeiseksi. Voit lukea sen aiemminkin, jos haluat.

| Järjestys | Oppitunti | Tehtävä | Kehykset | Arvioitu aika |
| -- | -- | -- | -- | -- |
| 24 | [Tekoälyn etiikka ja vastuullinen tekoäly](./lessons/7-Ethics/README.md) | Tietovisoja, lukemista ja itseopiskeluun tarkoitettu linkitetty Microsoft Learn -oppimispolku. | Ei mitään | 20–40 min |

**Välietappi.** Olet valmis päättämään kurssin, kun osaat:

- Nimetä oppitunnissa mainitut vastuullisen tekoälyn kuusi periaatetta ja antaa kustakin esimerkin.
- Selittää, miksi pelkkä datan tasapainottaminen ei takaa oikeudenmukaisuutta.
- Nimetä kaksi työkalua Responsible AI Toolboxista.

## Opiskeluvinkkejä

1. **Käynnistä uudelleen ja suorita kaikki.** Ennen kuin luotat muistikirjaan, käynnistä ydin uudelleen ja suorita kaikki solut alusta alkaen. Käyttöohje suosittelee tätä, koska vanhat tulosteet eivät osoita, toimiiko nykyinen koodi.
2. **Muuta yhtä asiaa kerrallaan.** Monissa muistikirjoissa on haasteita, joissa pyydetään muokkaamaan koodia. Muuta yhtä asetusta, suorita koodi ja kirjoita muistiin, mikä muuttui.
3. **Pidä oppimispäiväkirjaa.** Kirjoita jokaisen oppitunnin jälkeen kolme riviä: mitä opit, mikä jäi epäselväksi ja mitä haluat kokeilla seuraavaksi.
4. **Tee tietovisat.** Ensimmäinen tietovisa kertoo, mihin kannattaa kiinnittää huomiota. Toinen näyttää, mitä jäi mieleen.
5. **Valitse yksi kehys.** Oppitunneilla sanotaan, että voit käyttää yhtä kehystä. Vaihtaminen kesken kurssin vaikeuttaa vertailua.
6. **Käytä pienempää vaihtoehtoa, jos koulutus on hidasta.** Vianmääritysopas ehdottaa esimerkkidatan käyttöä, ja NLP-README suosittelee pienempää minierän kokoa, jos muisti loppuu. Jos et voi odottaa, tutustu muistikirjaan tallennettuihin tulosteisiin.
7. **Lue ennen suorittamista.** Tarkista koodi ennen sen suorittamista äläkä lataa muistikirjoja tai mallitiedostoja lähteistä, joihin et luota.
8. **Pidä ympäristöt erillään.** Jos oppitunti tarvitsee kirjastosta eri version, luo uusi ympäristö. Älä päivitä kaikkea kurssin ympäristössä.

## Jatka oppimista

### Microsoft Learn

Kurssin README sisältää linkit näihin moduuleihin ja kokoelmiin:

- [Tämän kurssin Microsoft Learn -kokoelma](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Tietokonenäön perusteet TensorFlow'lla](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Luonnollisen kielen käsittelyn perusteet TensorFlow'lla](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Ota käyttöön vastuullisen tekoälyn periaatteet ja käytännöt](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Aloita tekoälysovellusten ja agenttien käyttö Azuressa](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Kehitä generatiivisen tekoälyn sovelluksia Microsoft Foundryssa](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Muut opetussuunnitelmat

Kurssin README listaa saman tiimin aiheeseen liittyviä kursseja. Nämä ovat hyviä seuraavia askeleita:

| Jos haluat oppia... | Kokeile |
| -- | -- |
| Perinteistä koneoppimista | [ML for Beginners](https://aka.ms/ml-beginners) |
| Datan käsittelyä | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generatiivisen tekoälyn sovelluksia | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentteja | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol -protokollaa | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Katso koko luettelo oppaan osiosta ”Other Curricula” [kurssin README-tiedostosta](./README.md) .

### Yhteisö

- Liity [Microsoft Foundry Discord -palvelimelle](https://discord.gg/nTYy5BXMWG) tapaamaan muita oppijoita.
- Esitä tuotteita koskevia kysymyksiä [Microsoft Foundryn kehittäjäfoorumilla](https://aka.ms/foundry/forum).
- Liity [kurssin keskusteluihin](https://github.com/microsoft/AI-For-Beginners/discussions) tai [ilmoita ongelmasta](https://github.com/microsoft/AI-For-Beginners/issues) , jos huomaat virheen.

## Yleisiä ongelmia

Nämä kohdat löytyvät [vianmääritysoppaasta](./troubleshoot.md). Aloita sieltä ja seuraa ohjeita.

| Jos näet... | Lue |
| -- | -- |
| `ModuleNotFoundError` tuontivirheitä tai virheilmoituksia tai käytössä on väärä Python-versio | Python-ympäristön ongelmat (kohta 2) |
| `jupyter: command not found` | Jupyteria ei ole asennettu (kohta 3) |
| versioristiriitoja tai varoituksia yhteensopimattomista paketeista | Riippuvuuksien versioristiriidat (kohta 4) |
| puuttuvan määrityksen tai `KeyError` asetuksen arvoa | Ympäristömuuttujia ei ole määritetty (kohta 5) |
| muistikirjaa, joka ei avaudu | Muistikirja ei avaudu tai suoritu (kohta 6) |
| ytimen kaatumisen tai uudelleenkäynnistyksen tai muistin loppumisen | Ydin kaatuu tai jumiutuu (kohta 7) |
| hitaita muistikirjoja | Muistikirjat toimivat hitaasti (kohta 8) |
| kloonaus epäonnistuu | Tietovaraston kloonaus ei onnistu (kohta 1) |

Etkö vieläkään pääse eteenpäin? Etsi ensin [aiemmin ilmoitetuista ongelmista](https://github.com/microsoft/AI-For-Beginners/issues) ja ilmoita sitten uudesta ongelmasta lisäämällä oppitunnin nimi ja koko virheilmoitus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->