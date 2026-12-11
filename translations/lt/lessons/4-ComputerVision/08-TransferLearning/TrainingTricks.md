# Giluminio mokymosi treniravimo gudrybės

Neuroniniams tinklams gilėjant, jų mokymo procesas tampa vis sudėtingesnis. Viena didelė problema yra vadinamieji [nykstantys gradientai](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) arba [sprogstantys gradientai](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Šiame įraše](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) gerai pristatomos šios problemos.

Kad giluminių tinklų mokymas būtų efektyvesnis, galima taikyti keletą metodų.

## Išlaikyti reikšmes tinkamame intervale

Kad skaitiniai skaičiavimai būtų stabilesni, norime užtikrinti, kad visos neuroninio tinklo reikšmės būtų tinkamo dydžio, paprastai [-1..1] arba [0..1]. Tai nėra labai griežtas reikalavimas, tačiau slankiojo kablelio skaičiavimai pasižymi tuo, kad skirtingo dydžio reikšmių negalima tiksliai apdoroti kartu. Pavyzdžiui, sudėję 10<sup>-10</sup> ir 10<sup>10</sup>, greičiausiai gausime 10<sup>10</sup>, nes mažesnė reikšmė bus „paversta“ į tokios pat eilės reikšmę kaip didesnioji, todėl bus prarasta mantisė.

Daugumos aktyvacijos funkcijų netiesiškumo sritys yra apie [-1..1], todėl prasminga visus įvesties duomenis pakeisti taip, kad jie patektų į intervalą [-1..1] arba [0..1] .

## Pradinis svorių parinkimas

Idealiu atveju norime, kad reikšmės išliktų tame pačiame diapazone pereidamos per tinklo sluoksnius. Todėl svarbu parinkti pradinius svorius taip, kad būtų išsaugotas reikšmių pasiskirstymas.

Normalusis skirstinys **N(0,1)** nėra gera mintis, nes jei turime *n* įvesčių, išvesties standartinis nuokrypis būtų *&radic;n*, , o reikšmės greičiausiai išeitų už [0..1] intervalo.

Dažnai naudojami šie pradinio svorių parinkimo būdai:

 * Tolygusis skirstinys -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** užtikrina, kad įvestims, kurių vidurkis lygus 0, o standartinis nuokrypis lygus 1, toks pat vidurkis/ir standartinis nuokrypis išliktų
 * **N(0,&radic;2/(n_in+n_out))** -- vadinamasis **Xavier inicializavimas** (`glorot`), kuris padeda išlaikyti signalus tinkamame diapazone tiek sklindant pirmyn, tiek atgal

## Paketų normalizavimas

Net ir tinkamai parinkus pradinius svorius, mokymo metu jie gali tapti labai dideli arba maži, todėl signalai išeina iš tinkamo diapazono. Juos galima grąžinti į tinkamą diapazoną taikant vieną iš **normalizavimo** metodų. Jų yra keletas (svorių normalizavimas, sluoksnių normalizavimas), tačiau dažniausiai naudojamas paketų normalizavimas.

Paketų normalizavimo **idėja** yra atsižvelgti į visas mažojo paketo reikšmes ir atlikti normalizavimą (t. y. atimti vidurkį ir padalyti iš standartinio nuokrypio) pagal šias reikšmes. Jis įgyvendinamas kaip tinklo sluoksnis, kuris normalizuoja reikšmes pritaikius svorius, bet prieš aktyvacijos funkciją. Todėl tikėtina, kad pasieksime didesnį galutinį tikslumą ir mokymas vyks greičiau.

Štai [originalus straipsnis](https://arxiv.org/pdf/1502.03167.pdf) apie paketų normalizavimą, [paaiškinimas Vikipedijoje](https://en.wikipedia.org/wiki/Batch_normalization), taip pat [geras pradedantiesiems skirtas tinklaraščio įrašas](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ir jo versija [rusų kalba](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** yra įdomus metodas, kai mokymo metu atsitiktinai pašalinama tam tikra dalis neuronų. Jis taip pat įgyvendinamas kaip sluoksnis su vienu parametru (pašalinamų neuronų procentine dalimi, paprastai 10–50 %), o mokymo metu atsitiktiniai įvesties vektoriaus elementai nustatomi į nulį prieš perduodant jį kitam sluoksniui.

Nors tai gali skambėti keistai, MNIST skaitmenų klasifikatoriaus mokymo metu Dropout poveikį galite pamatyti [`Dropout.ipynb`](Dropout.ipynb) užrašinėje. Jis paspartina mokymą ir leidžia pasiekti didesnį tikslumą per mažiau mokymo epochų.

Šį poveikį galima paaiškinti keliais būdais:

 * Tai galima laikyti atsitiktiniu modelio sukrėtimu, padedančiu optimizavimo procesui ištrūkti iš vietinio minimumo
 * Tai galima laikyti *netiesioginiu modelių vidurkinimu*, nes galima sakyti, kad taikydami Dropout mokome šiek tiek kitokį modelį

> *Kai kurie žmonės sako, kad girtas žmogus geriau prisimins tai, ko bandė išmokti, kitą rytą nei blaivus žmogus, nes smegenys, kurių dalis neuronų veikia netinkamai, geriau prisitaiko ir suvokia prasmę. Patys netikrinome, ar tai tiesa.*

## Persimokymo prevencija

Vienas iš labai svarbių giluminio mokymosi aspektų yra gebėjimas išvengti [persimokymo](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Nors gali kilti pagunda naudoti labai galingą neuroninio tinklo modelį, visada reikėtų suderinti modelio parametrų skaičių su mokymo pavyzdžių skaičiumi.

> Įsitikinkite, kad suprantate anksčiau aptartą [persimokymo](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) sąvoką!

Yra keletas būdų išvengti persimokymo:

 * Ankstyvas sustabdymas -- nuolat stebėti paklaidas validavimo aibėje ir sustabdyti mokymą, kai validavimo paklaida pradeda didėti.
 * Aiškus svorių mažinimas / Reguliarizavimas -- prie nuostolio funkcijos pridėti papildomą baudą už dideles absoliučiąsias svorių reikšmes; taip modeliui neleidžiama pateikti labai nestabilių rezultatų
 * Modelių vidurkinimas -- išmokyti kelis modelius ir tada apskaičiuoti jų rezultatų vidurkį. Tai padeda sumažinti dispersiją.
 * Dropout (Netiesioginis modelių vidurkinimas)

## Optimizatoriai / Mokymo algoritmai

Kitas svarbus mokymo aspektas – pasirinkti gerą mokymo algoritmą. Nors klasikinis **gradientinis nusileidimas** yra tinkamas pasirinkimas, kartais jis gali būti per lėtas arba sukelti kitų problemų.

Giluminiame mokyme naudojame **stochastinį gradientinį nusileidimą** (SGD), t. y. gradientinį nusileidimą, taikomą atsitiktinai iš mokymo aibės parinktiems mažiesiems paketams. Svoriai koreguojami pagal šią formulę:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Inercija

Taikant **SGD su impulsu**, išsaugoma dalis ankstesnių žingsnių gradiento. Tai panašu į judėjimą turint inerciją: jei gauname smūgį kita kryptimi, mūsų trajektorija nepasikeičia iš karto, bet išlaiko dalį pradinio judėjimo. Čia įvedame kitą vektorių v, kuris žymi *greitį*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Šis parametras &gamma; nurodo, kiek atsižvelgiame į inerciją: &gamma;=0 atitinka klasikinį SGD; &gamma;=1 reiškia gryną judėjimo lygtį.

### Adam, Adagrad ir kt.

Kadangi kiekviename sluoksnyje signalus dauginame iš matricos W<sub>i</sub>, priklausomai nuo ||W<sub>i</sub>||, gradientas gali arba mažėti ir artėti prie 0, arba neribotai didėti. Tai yra sprogstančių/ir nykstančių gradientų problemos esmė.

Vienas iš šios problemos sprendimų – lygtyje naudoti tik gradiento kryptį ir nepaisyti jo absoliučiosios reikšmės, t. y.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kur ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Šis algoritmas vadinamas **Adagrad**. Kiti algoritmai, kuriuose taikoma ta pati idėja: **RMSProp**, **Adam**

> **Adam** laikomas labai efektyviu algoritmu daugeliui užduočių, todėl, jei nežinote, kurį pasirinkti, rinkitės Adam.

### Gradiento ribojimas

Gradiento ribojimas yra pirmiau aprašytos idėjos išplėtimas. Kai ||&nabla;&lagran;|| &le; &theta;, optimizuodami svorius naudojame pradinį gradientą, o kai ||&nabla;&lagran;|| > &theta; -- gradientą dalijame iš jo normos. Čia &theta; yra parametras; daugeliu atvejų galime pasirinkti &theta;=1 arba &theta;=10.

### Mokymosi spartos mažinimas

Mokymo sėkmė dažnai priklauso nuo mokymosi spartos parametro &eta;. Logiška manyti, kad didesnės &eta; reikšmės leidžia mokyti greičiau, o to paprastai norime mokymo pradžioje; mažesnės &eta; reikšmės leidžia tikslinti tinklą. Todėl daugeliu atvejų mokymo metu norime mažinti &eta; .

Tai galima padaryti padauginus &eta; iš kokio nors skaičiaus (pvz., 0.98) po kiekvienos mokymo epochos arba naudojant sudėtingesnį **mokymosi spartos tvarkaraštį**.

## Skirtingos tinklų architektūros

Pasirinkti tinkamą tinklo architektūrą savo užduočiai gali būti sudėtinga. Paprastai renkamės architektūrą, kuri jau pasiteisino sprendžiant konkrečią užduotį (arba panašią užduotį). Štai [gera apžvalga](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) apie neuroninių tinklų, skirtų kompiuterinei regai, architektūras.

> Svarbu pasirinkti tokią architektūrą, kuri būtų pakankamai galinga mūsų turimam mokymo pavyzdžių skaičiui. Pasirinkus pernelyg galingą modelį galima sukelti [persimokymą](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Kitas geras būdas – naudoti architektūrą, kuri automatiškai prisitaiko prie reikiamo sudėtingumo. Tam tikru mastu, **ResNet** architektūra ir **Inception** prisitaiko pačios. [Daugiau apie kompiuterinės regos architektūras](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->