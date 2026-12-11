# Įvadas į neuroninius tinklus. Daugiasluoksnis perceptronas

Ankstesniame skyriuje susipažinote su paprasčiausiu neuroninio tinklo modeliu – vieno sluoksnio perceptronu, tiesiniu dviejų klasių klasifikavimo modeliu.

Šiame skyriuje išplėsime šį modelį į lankstesnę sistemą, kuri leis mums:

* atlikti **daugiaklasę klasifikaciją** papildant dviejų klasių klasifikavimą
* spręsti **regresijos uždavinius** papildant klasifikavimą
* atskirti klases, kurios nėra tiesiškai atskiriamos

Taip pat sukursime savo modulinę Python sistemą, kuri leis kurti įvairias neuroninių tinklų architektūras.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Mašininio mokymosi formalizavimas

Pradėkime formalizuodami mašininio mokymosi uždavinį. Tarkime, turime mokymo duomenų rinkinį **X** su žymomis **Y**, ir turime sukurti modelį *f* kuris pateiktų kuo tikslesnes prognozes. Prognozių kokybė matuojama naudojant **nuostolio funkciją** &lagran;. Dažnai naudojamos šios nuostolio funkcijos:

* Regresijos uždavinyje, kai reikia prognozuoti skaičių, galime naudoti **absoliučiąją paklaidą** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|arba **kvadratinę paklaidą** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Klasifikavimui naudojame **0–1 nuostolį** (kuris iš esmės sutampa su modelio **tikslumu** rodikliu)arba **logistiniu nuostoliu**.

Vieno sluoksnio perceptone funkcija *f* buvo apibrėžta kaip tiesinė funkcija *f(x)=wx+b* (čia *w* yra svorių matrica, *x* yra įvesties požymių vektorius, o *b* yra poslinkių vektorius). Skirtingose neuroninių tinklų architektūrose ši funkcija gali būti sudėtingesnės formos.

> Klasifikavimo atveju dažnai norima, kad tinklo išvestis būtų atitinkamų klasių tikimybės. Norėdami savavališkus skaičius paversti tikimybėmis (pavyzdžiui, išvesties reikšmėms normalizuoti), dažnai naudojame **softmax** funkciją &sigma;, o funkcija *f* tampa *f(x)=&sigma;(wx+b)*

Apibrėžtyje funkcijai *f* pateiktoje pirmiau, *w* ir *b* vadinami **parametrais** &theta;=⟨*w,b*⟩. Turint duomenų rinkinį ⟨**X**,**Y**⟩, galime apskaičiuoti bendrą viso duomenų rinkinio paklaidą kaip parametrų funkciją &theta;.

> ✅ **Neuroninio tinklo mokymo tikslas – keičiant parametrus sumažinti paklaidą &theta;**

## Optimizavimas gradiento nusileidimo metodu

Yra gerai žinomas funkcijų optimizavimo metodas, vadinamas **gradiento nusileidimu**. Jo idėja – apskaičiuoti išvestinę (daugiamatėje situacijoje vadinamą **gradientu**) nuostolio funkcijos atžvilgiu pagal parametrus ir keisti parametrus taip, kad paklaida mažėtų. Tai galima formalizuoti taip:

* Inicializuokite parametrus atsitiktinėmis reikšmėmis w<sup>(0)</sup>, b<sup>(0)</sup>
* Daug kartų kartokite šį veiksmą:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Mokymo metu optimizavimo žingsniai turėtų būti apskaičiuojami atsižvelgiant į visą duomenų rinkinį (prisiminkite, kad nuostolis apskaičiuojamas sudedant visų mokymo pavyzdžių nuostolius). Tačiau praktikoje imame nedideles duomenų rinkinio dalis, vadinamas **mini paketais**, ir gradientus apskaičiuojame pagal duomenų poaibį. Kadangi kiekvieną kartą poaibis pasirenkamas atsitiktinai, šis metodas vadinamas **stochastiniu gradiento nusileidimu** (SGD).

## Daugiasluoksniai perceptronai ir atgalinis sklidimas

Kaip matėme pirmiau, vieno sluoksnio tinklas gali klasifikuoti tiesiškai atskiriamas klases. Norėdami sukurti turtingesnį modelį, galime sujungti kelis tinklo sluoksnius. Matematiškai tai reiškia, kad funkcija *f* bus sudėtingesnės formos ir apskaičiuojama keliais žingsniais:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Čia &alpha; yra **netiesinė aktyvacijos funkcija**, &sigma; yra softmax funkcija, o parametrai yra &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradiento nusileidimo algoritmas išliktų toks pats, tačiau gradientus apskaičiuoti būtų sudėtingiau. Taikydami išvestinių grandinės taisyklę, galime apskaičiuoti išvestines:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Išvestinių grandinės taisyklė naudojama nuostolio funkcijos išvestinėms parametrų atžvilgiu apskaičiuoti.

Atkreipkite dėmesį, kad visų šių išraiškų kairioji dalis yra vienoda, todėl galime efektyviai apskaičiuoti išvestines pradėdami nuo nuostolio funkcijos ir judėdami atgal skaičiavimo grafu. Todėl daugiasluoksnio perceptrono mokymo metodas vadinamas **atgaliniu sklidimu**, arba „backprop“.

<img alt="compute graph" src="../../../../../translated_images/lt/ComputeGraphGrad.4626252c0de03507.webp"/>

> Vaizdo autorius [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Atgalinį sklidimą daug išsamiau aptarsime užrašinės pavyzdyje.  

## Išvados

Šioje pamokoje sukūrėme savo neuroninių tinklų biblioteką ir panaudojome ją paprastam dvimačiam klasifikavimo uždaviniui spręsti.

## 🚀 Iššūkis

Pridedamoje užrašinėje įgyvendinsite savo sistemą, skirtą daugiasluoksniams perceptronams kurti ir mokyti. Galėsite išsamiai pamatyti, kaip veikia šiuolaikiniai neuroniniai tinklai.

Pereikite prie [OwnFramework](OwnFramework.ipynb) užrašinės ir atlikite joje pateiktas užduotis.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Apžvalga ir savarankiškas mokymasis

Atgalinis sklidimas yra dažnas DI ir mašininio mokymosi algoritmas, kurį verta išnagrinėti [išsamiau](https://wikipedia.org/wiki/Backpropagation)

## [Užduotis](lab/README.md)

Šioje laboratorinėje užduotyje turite panaudoti šioje pamokoje sukurtą sistemą MNIST ranka rašytų skaitmenų klasifikavimo uždaviniui spręsti.

* [Instrukcijos](lab/README.md)
* [Užrašinė](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->