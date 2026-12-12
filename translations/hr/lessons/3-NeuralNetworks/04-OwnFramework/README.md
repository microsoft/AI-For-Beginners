# Uvod u neuronske mreže. Višeslojni perceptron

U prethodnom odjeljku naučili ste o najjednostavnijem modelu neuronske mreže – jednoslojnom perceptronu, linearnom modelu za klasifikaciju u dvije klase.

U ovom ćemo odjeljku proširiti taj model u fleksibilniji okvir koji će nam omogućiti da:

* provodimo **klasifikaciju u više klasa** uz klasifikaciju u dvije klase
* rješavamo **regresijske probleme** uz klasifikaciju
* razdvajamo klase koje nisu linearno separabilne

Razvit ćemo i vlastiti modularni okvir u Pythonu koji će nam omogućiti izradu različitih arhitektura neuronskih mreža.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizacija strojnog učenja

Započnimo formalizacijom problema strojnog učenja. Pretpostavimo da imamo skup podataka za treniranje **X** s oznakama **Y**, i da trebamo izraditi model *f* koji će davati što točnija predviđanja. Kvaliteta predviđanja mjeri se pomoću **funkcije gubitka** &lagran;. Često se upotrebljavaju sljedeće funkcije gubitka:

* Za regresijski problem, u kojem trebamo predvidjeti broj, možemo upotrijebiti **apsolutnu pogrešku** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ili **kvadratnu pogrešku** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Za klasifikaciju upotrebljavamo **gubitak 0-1** (koji je u biti jednak **točnosti** modela), ili **logistički gubitak**.

Za jednoslojni perceptron funkcija *f* definirana je kao linearna funkcija *f(x)=wx+b* (ovdje *w* je matrica težina, *x* je vektor ulaznih značajki, a *b* je vektor pomaka). Za različite arhitekture neuronskih mreža ova funkcija može imati složeniji oblik.

> U slučaju klasifikacije često je poželjno da izlaz mreže predstavlja vjerojatnosti pripadnosti odgovarajućim klasama. Da bismo proizvoljne brojeve pretvorili u vjerojatnosti (npr. za normalizaciju izlaza), često upotrebljavamo funkciju **softmax** funkciju &sigma;, a funkcija *f* postaje *f(x)=&sigma;(wx+b)*

U definiciji funkcije *f* iznad, *w* i *b* nazivaju se **parametrima** &theta;=⟨*w,b*⟩. S obzirom na skup podataka ⟨**X**,**Y**⟩, možemo izračunati ukupnu pogrešku na cijelom skupu podataka kao funkciju parametara &theta;.

> ✅ **Cilj treniranja neuronske mreže jest minimizirati pogrešku mijenjanjem parametara &theta;**

## Optimizacija gradijentnim spustom

Postoji poznata metoda optimizacije funkcija koja se naziva **gradijentni spust**. Ideja je da možemo izračunati derivaciju (koja se u višedimenzionalnom slučaju naziva **gradijent**) funkcije gubitka u odnosu na parametre te mijenjati parametre tako da se pogreška smanjuje. To možemo formalizirati na sljedeći način:

* Inicijalizirajte parametre nekim nasumičnim vrijednostima w<sup>(0)</sup>, b<sup>(0)</sup>
* Mnogo puta ponovite sljedeći korak:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Tijekom treniranja optimizacijski se koraci trebaju izračunavati uzimajući u obzir cijeli skup podataka (imajte na umu da se gubitak izračunava kao zbroj po svim uzorcima za treniranje). Međutim, u stvarnosti uzimamo manje dijelove skupa podataka koji se nazivaju **mini-serije**, i računamo gradijente na temelju podskupa podataka. Budući da se podskup svaki put odabire nasumično, ta se metoda naziva **stohastički gradijentni spust** (SGD).

## Višeslojni perceptroni i povratno prostiranje

Kao što smo vidjeli iznad, jednoslojna mreža može klasificirati linearno separabilne klase. Da bismo izgradili složeniji model, možemo kombinirati nekoliko slojeva mreže. Matematički to znači da bi funkcija *f* imala složeniji oblik i računala bi se u nekoliko koraka:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Ovdje &alpha; je **nelinearna aktivacijska funkcija**, &sigma; je funkcija softmax, a parametri su &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritam gradijentnog spusta ostaje isti, no izračun gradijenata postaje složeniji. Primjenom pravila deriviranja složene funkcije možemo izračunati derivacije na sljedeći način:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravilo deriviranja složene funkcije upotrebljava se za izračun derivacija funkcije gubitka u odnosu na parametre.

Imajte na umu da je krajnji lijevi dio svih tih izraza jednak pa možemo učinkovito računati derivacije počevši od funkcije gubitka i krećući se „unatrag” kroz računalni graf. Zato se metoda treniranja višeslojnog perceptrona naziva **povratno prostiranje**, ili „backprop”.

<img alt="compute graph" src="../../../../../translated_images/hr/ComputeGraphGrad.4626252c0de03507.webp"/>

> Autor slike: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Povratno prostiranje detaljnije ćemo obraditi u primjeru u našoj bilježnici.  

## Zaključak

U ovoj smo lekciji izradili vlastitu biblioteku neuronske mreže i upotrijebili je za jednostavan dvodimenzionalni klasifikacijski zadatak.

## 🚀 Izazov

U priloženoj bilježnici implementirat ćete vlastiti okvir za izradu i treniranje višeslojnih perceptrona. Moći ćete detaljno vidjeti kako funkcioniraju moderne neuronske mreže.

Prijeđite na [OwnFramework](OwnFramework.ipynb) bilježnicu i prođite kroz nju.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Ponavljanje i samostalno učenje

Povratno prostiranje čest je algoritam koji se upotrebljava u AI-ju i strojnom učenju te ga vrijedi proučiti [detaljnije](https://wikipedia.org/wiki/Backpropagation)

## [Zadatak](lab/README.md)

U ovoj vježbi trebate upotrijebiti okvir koji ste izradili u ovoj lekciji za klasifikaciju rukom pisanih znamenki iz skupa MNIST.

* [Upute](lab/README.md)
* [Bilježnica](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->