# Giliojo mokymosi mokymo gudrybės

Gilėjant neuroniniams tinklams, jų mokymo procesas tampa vis sudėtingesnis. Viena pagrindinių problemų vadinama [nykstančiais gradientais](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) arba [sprogstančiais gradientais](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Šiame įraše](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) gerai pristatomos šios problemos.

Kad giliuosius tinklus būtų galima mokyti efektyviau, galima pasitelkti kelis metodus.

## Palaikykite reikšmes tinkamame intervale

Kad skaitiniai skaičiavimai būtų stabilesni, norime užtikrinti, kad visos reikšmės neuroniniame tinkle būtų tinkamo mastelio, paprastai [-1..1] arba [0..1]. Tai nėra labai griežtas reikalavimas, tačiau slankiojo kablelio skaičiavimų ypatybė tokia, kad skirtingo dydžio reikšmių negalima tiksliai apdoroti kartu. Pavyzdžiui, sudėję 10<sup>-10</sup> ir 10<sup>10</sup>, tikriausiai gausime 10<sup>10</sup>, nes mažesnė reikšmė būtų „paversta“ į tokį patį dydžio eilės lygį kaip didesnioji, todėl būtų prarasta mantisė.

Dauguma aktyvavimo funkcijų turi netiesiškumų ties [-1..1], todėl prasminga visus įvesties duomenis normalizuoti iki [-1..1] arba [0..1] intervalo.

## Pradinių svorių parinkimas

Idealiu atveju, perėjus per tinklo sluoksnius, reikšmės turėtų išlikti tame pačiame intervale. Todėl svarbu inicializuoti svorius taip, kad būtų išsaugotas reikšmių pasiskirstymas.

Normalusis skirstinys **N(0,1)** nėra gera mintis, nes jei turime *n* įvesčių, išvesties standartinis nuokrypis bus *&radic;n*, ir reikšmės gali išeiti už [0..1] intervalo.

Dažnai naudojami šie inicializavimo būdai:

 * Tolygusis skirstinys -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** užtikrina, kad įvesčių vidurkiui esant nuliui, o standartiniam nuokrypiui – 1, toks pats vidurkis/ir standartinis nuokrypis išliks
 * **N(0,&radic;2/(n_in+n_out))** -- vadinamasis **Xavier inicializavimas** (`glorot`), padedantis išlaikyti signalus reikiamame intervale tiek sklidimo pirmyn, tiek atgal metu

## Paketinė normalizacija

Net ir tinkamai inicializavus svorius, mokymo metu jie gali tapti labai dideli arba maži ir išvesti signalus iš tinkamo intervalo. Signalus galime grąžinti į reikiamą intervalą naudodami vieną iš **normalizavimo** metodų. Jų yra keletas (svorių normalizavimas, sluoksnių normalizavimas), tačiau dažniausiai naudojama paketine normalizacija.

Idėja **paketinės normalizacijos** – atsižvelgti į visas mini paketo reikšmes ir jas normalizuoti (t. y. atimti vidurkį ir padalyti iš standartinio nuokrypio) remiantis tomis reikšmėmis. Ji įgyvendinama kaip tinklo sluoksnis, kuris normalizuoja reikšmes pritaikius svorius, bet prieš aktyvavimo funkciją. Dėl to galima tikėtis didesnio galutinio tikslumo ir greitesnio mokymo.

Štai [originalus straipsnis](https://arxiv.org/pdf/1502.03167.pdf) apie paketinę normalizaciją, [paaiškinimas Vikipedijoje](https://en.wikipedia.org/wiki/Batch_normalization)ir [geras įvadinis tinklaraščio įrašas](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (bei jo versija [rusų kalba](https://habrahabr.ru/post/309302/)).

## Neuronų atsitiktinis išjungimas

**Neuronų atsitiktinis išjungimas** yra įdomus metodas, kai mokymo metu atsitiktinai pašalinama tam tikra dalis neuronų. Jis taip pat įgyvendinamas kaip sluoksnis su vienu parametru (pašalinamų neuronų procentine dalimi, paprastai 10–50 %), o mokymo metu atsitiktiniai įvesties vektoriaus elementai paverčiami nuliais prieš perduodant jį kitam sluoksniui.

Nors tai gali skambėti keistai, galite pamatyti, kaip neuronų atsitiktinis išjungimas veikia MNIST skaitmenų klasifikatoriaus mokymą, šiame [`Dropout.ipynb`](Dropout.ipynb) užrašų knygelėje. Jis pagreitina mokymą ir leidžia pasiekti didesnį tikslumą per mažiau mokymo epochų.

Šį poveikį galima paaiškinti keliais būdais:

 * Tai galima laikyti atsitiktiniu modelio sukrėtimu, padedančiu optimizavimui ištrūkti iš lokalaus minimumo
 * Tai galima laikyti *netiesioginiu modelių vidurkinimu*, nes galima sakyti, kad neuronų atsitiktinio išjungimo metu mokome šiek tiek skirtingą modelį

> *Kai kurie sako, kad išgėręs žmogus geriau įsimena tai, ko mokosi, nes kitą rytą, palyginti su blaiviu žmogumi, smegenys su sutrikusiai veikiančiais neuronais geriau prisitaiko suvokti prasmę. Niekada patys netikrinome, ar tai tiesa*

## Apsauga nuo persimokymo

Vienas iš labai svarbių giliojo mokymosi aspektų – gebėjimas išvengti [persimokymo](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Nors gali kilti pagunda naudoti labai galingą neuroninio tinklo modelį, visada turėtume suderinti modelio parametrų skaičių su mokymo pavyzdžių skaičiumi.

> Įsitikinkite, kad suprantate anksčiau pristatytą [persimokymo](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) sąvoką!

Yra keli būdai, kaip išvengti persimokymo:

 * Ankstyvasis stabdymas – nuolat stebima klaida validavimo aibėje ir mokymas stabdomas, kai validavimo klaida pradeda didėti.
 * Aiškus svorių mažinimas / Reguliarizavimas – prie nuostolio funkcijos pridedama papildoma bauda už dideles absoliučiąsias svorių reikšmes, taip neleidžiant modeliui pateikti labai nestabilių rezultatų
 * Modelių vidurkinimas – išmokomi keli modeliai, o tada apskaičiuojamas jų rezultatų vidurkis. Tai padeda sumažinti dispersiją.
 * Neuronų atsitiktinis išjungimas (Netiesioginis modelių vidurkinimas)

## Optimizatoriai / Mokymo algoritmai

Kitas svarbus mokymo aspektas – pasirinkti tinkamą mokymo algoritmą. Nors klasikinis **gradiento nusileidimas** yra pagrįstas pasirinkimas, kartais jis gali būti per lėtas arba sukelti kitų problemų.

Giliajame mokymesi naudojame **stochastinį gradiento nusileidimą** (SGD), t. y. gradiento nusileidimą, taikomą atsitiktinai iš mokymo aibės parinktiems mini paketams. Svoriai koreguojami pagal šią formulę:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Inercija

Taikant **inercinį SGD**, , išsaugoma dalis ankstesnių žingsnių gradiento. Tai panašu į judėjimą iš inercijos: jei judėdami gauname smūgį kita kryptimi, mūsų trajektorija nepasikeičia iš karto, o išsaugo dalį pradinio judėjimo. Čia įvedame kitą vektorių v, kuris žymi *greitį*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Čia parametras &gamma; nusako, kiek atsižvelgiame į inerciją: &gamma;=0 atitinka klasikinį SGD; &gamma;=1 yra grynoji judėjimo lygtis.

### Adam, Adagrad ir kt.

Kadangi kiekviename sluoksnyje signalus dauginame iš tam tikros matricos W<sub>i</sub>, priklausomai nuo ||W<sub>i</sub>||, gradientas gali sumažėti ir priartėti prie 0 arba neribotai didėti. Tai ir yra sprogstančių/arba nykstančių gradientų problemos esmė.

Vienas iš šios problemos sprendimų – lygtyje naudoti tik gradiento kryptį ir neatsižvelgti į jo absoliučiąją reikšmę, t. y.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kur ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Šis algoritmas vadinamas **Adagrad**. Kiti algoritmai, naudojantys tą pačią idėją: **RMSProp**, **Adam**

> **Adam** laikomas labai efektyviu algoritmu daugelyje taikymo sričių, todėl jei nežinote, kurį pasirinkti, rinkitės Adam.

### Gradiento ribojimas

Gradiento ribojimas yra pirmiau aprašytos idėjos išplėtimas. Kai ||&nabla;&lagran;|| &le; &theta;, optimizuodami svorius naudojame pradinį gradientą, o kai ||&nabla;&lagran;|| > &theta; – gradientą padalijame iš jo normos. Čia &theta; yra parametras; dažniausiai galime pasirinkti &theta;=1 arba &theta;=10.

### Mokymosi spartos mažinimas

Mokymo sėkmė dažnai priklauso nuo mokymosi spartos parametro &eta;. Logiška manyti, kad didesnės &eta; reikšmės leidžia mokyti greičiau, o to paprastai norime mokymo pradžioje, o mažesnė &eta; reikšmė leidžia tiksliai suderinti tinklą. Todėl daugeliu atvejų norime mokymo metu mažinti &eta; reikšmę.

Tai galima padaryti padauginant &eta; iš tam tikro skaičiaus (pvz., 0,98) po kiekvienos mokymo epochos arba taikant sudėtingesnį **mokymosi spartos keitimo tvarkaraštį**.

## Skirtingos tinklo architektūros

Parinkti tinkamą tinklo architektūrą konkrečiai užduočiai gali būti keblu. Paprastai pasirenkame architektūrą, kuri jau pasiteisino sprendžiant konkrečią užduotį (arba panašią užduotį). Štai [gera apžvalga](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) apie kompiuterinės regos neuroninių tinklų architektūras.

> Svarbu pasirinkti architektūrą, kuri būtų pakankamai galinga turimam mokymo pavyzdžių skaičiui. Pasirinkus pernelyg galingą modelį gali kilti [persimokymas](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Kitas geras būdas – naudoti architektūrą, kuri automatiškai prisitaiko prie reikiamo sudėtingumo. Tam tikru mastu **ResNet** architektūra ir **Inception** prisitaiko pačios. [Daugiau apie kompiuterinės regos architektūras](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->