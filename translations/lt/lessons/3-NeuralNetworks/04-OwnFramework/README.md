# Įvadas į neuroninius tinklus. Daugiasluoksnis perceptronas

Ankstesniame skyriuje susipažinote su paprasčiausiu neuroninio tinklo modeliu – vieno sluoksnio perceptronu, tiesiniu dviejų klasių klasifikavimo modeliu.

Šiame skyriuje išplėsime šį modelį ir sukursime lankstesnę sistemą, kuri leis mums:

* atlikti **daugiaklasę klasifikaciją** papildomai prie dviejų klasių klasifikavimo
* spręsti **regresijos uždavinius** papildomai prie klasifikavimo
* atskirti klases, kurios nėra tiesiškai atskiriamos

Taip pat sukursime savo modulinę sistemą „Python“, kuri leis konstruoti įvairias neuroninių tinklų architektūras.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Mašininio mokymosi formalizavimas

Pradėkime nuo mašininio mokymosi uždavinio formalizavimo. Tarkime, kad turime mokymo duomenų rinkinį **X** su žymomis **Y**, ir turime sukurti modelį *f* kuris tiksliausiai prognozuotų. Prognozių kokybė matuojama pagal **nuostolio funkciją** &lagran;. Dažnai naudojamos šios nuostolio funkcijos:

* Regresijos uždavinyje, kai reikia prognozuoti skaičių, galime naudoti **absoliučiąją paklaidą** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, arba **kvadratinę paklaidą** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Klasifikavimo atveju galime apskaičiuoti **0–1 nuostolį**, – neteisingų prognozių dalį. Įprastoje vienos žymos klasifikacijoje ji lygi vienetui minus tikslumas. Mokymui naudojant gradientinį nusileidimą dažniausiai pasirenkamas diferencijuojamas nuostolis, pavyzdžiui, **logistinis nuostolis** .

Vieno sluoksnio perceptrone funkcija *f* buvo apibrėžta kaip tiesinė funkcija *f(x)=wx+b* (čia *w* yra svorių matrica, *x* yra įvesties požymių vektorius, o *b* yra poslinkių vektorius). Skirtingose neuroninių tinklų architektūrose ši funkcija gali būti daug sudėtingesnė.

> Klasifikavimo atveju dažnai norima, kad tinklo išvestis būtų atitinkamų klasių tikimybės. Norėdami savavališkus skaičius paversti tikimybėmis (pvz., normalizuoti išvestį), dažnai naudojame **softmax** funkciją &sigma;, o funkcija *f* tampa *f(x)=&sigma;(wx+b)*

Apibrėžtyje *f* aukščiau *w* ir *b* vadinami **parametrais** &theta;=⟨*w,b*⟩. Turėdami duomenų rinkinį ⟨**X**,**Y**⟩, galime apskaičiuoti bendrą viso duomenų rinkinio paklaidą kaip parametrų funkciją &theta;.

> ✅ **Neuroninio tinklo mokymo tikslas – keičiant parametrus sumažinti paklaidą &theta;**

## Optimizavimas gradientinio nusileidimo metodu

Gerai žinomas funkcijų optimizavimo metodas vadinamas **gradientiniu nusileidimu**. Jo esmė – apskaičiuoti išvestinę (daugiamatėje situacijoje vadinamą **gradientu**) nuostolio funkcijos atžvilgiu pagal parametrus ir keisti parametrus taip, kad paklaida mažėtų. Tai galima formalizuoti taip:

* Inicializuokite parametrus atsitiktinėmis reikšmėmis w<sup>(0)</sup>, b<sup>(0)</sup>
* Daug kartų pakartokite šį veiksmą:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Mokymo metu optimizavimo žingsniai turėtų būti apskaičiuojami atsižvelgiant į visą duomenų rinkinį (atminkite, kad nuostolis apskaičiuojamas kaip visų mokymo pavyzdžių suma). Tačiau praktikoje imame mažas duomenų rinkinio dalis, vadinamas **mini paketais**, ir gradientus apskaičiuojame pagal duomenų poaibį. Kadangi poaibis kiekvieną kartą parenkamas atsitiktinai, šis metodas vadinamas **stochastiniu gradientiniu nusileidimu** (SGD).

## Daugiasluoksniai perceptronai ir atgalinis sklidimas

Kaip matėme anksčiau, vieno sluoksnio tinklas gali klasifikuoti tiesiškai atskiriamas klases. Norėdami sukurti išraiškingesnį modelį, galime sujungti kelis tinklo sluoksnius. Matematiškai tai reikštų, kad funkcija *f* įgytų sudėtingesnę formą ir būtų apskaičiuojama keliais etapais:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Čia, &alpha; yra **netiesinė aktyvacijos funkcija**, &sigma; yra softmax funkcija, o parametrai &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientinio nusileidimo algoritmas liktų toks pats, tačiau gradientus apskaičiuoti būtų sunkiau. Taikydami išvestinių grandinės taisyklę, galime apskaičiuoti išvestines:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Išvestinių grandinės taisyklė naudojama nuostolio funkcijos išvestinėms parametrų atžvilgiu apskaičiuoti.

Atkreipkite dėmesį, kad visų šių išraiškų kairioji dalis yra vienoda, todėl išvestines galime efektyviai apskaičiuoti pradėdami nuo nuostolio funkcijos ir eidami skaičiavimo grafu „atgal“. Toks gradiento skaičiavimas vadinamas **atgaliniu sklidimu**, arba „backprop“; tada optimizatorius, pavyzdžiui, gradientinis nusileidimas, naudoja gradientus parametrams atnaujinti.

<img alt="compute graph" src="../../../../../translated_images/lt/ComputeGraphGrad.4626252c0de03507.webp"/>

> Paveikslėlio autorius: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Atgalinį sklidimą išsamiau nagrinėsime užrašinės pavyzdyje.  

## Išvada

Šioje pamokoje sukūrėme savo neuroninių tinklų biblioteką ir panaudojome ją paprastam dvimačiam klasifikavimo uždaviniui spręsti.

## 🚀 Iššūkis

Pridėtoje užrašinėje įgyvendinsite savo sistemą, skirtą daugiasluoksniams perceptronams kurti ir mokyti. Išsamiai pamatysite, kaip veikia šiuolaikiniai neuroniniai tinklai.

Pereikite prie [OwnFramework](OwnFramework.ipynb) užrašinės ir atlikite joje pateiktas užduotis.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Apžvalga ir savarankiškas mokymasis

Atgalinis sklidimas – dažnas dirbtinio intelekto ir mašininio mokymosi algoritmas, kurį verta išnagrinėti [išsamiau](https://wikipedia.org/wiki/Backpropagation)

## [Užduotis](lab/README.md)

Šiame laboratoriniame darbe naudokite šioje pamokoje sukurtą sistemą MNIST ranka rašytų skaitmenų klasifikavimo uždaviniui spręsti.

* [Instrukcijos](lab/README.md)
* [Užrašinė](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->