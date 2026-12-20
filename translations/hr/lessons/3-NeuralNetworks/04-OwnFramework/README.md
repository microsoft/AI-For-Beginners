# Uvod u neuronske mreže. Višeslojni perceptron

U prethodnom odjeljku naučili ste o najjednostavnijem modelu neuronske mreže – jednoslojnom perceptronu, linearnom modelu klasifikacije u dvije klase.

U ovom ćemo odjeljku proširiti taj model u fleksibilniji okvir koji nam omogućuje:

* provoditi **višeklasnu klasifikaciju** uz klasifikaciju u dvije klase
* rješavati **regresijske probleme** uz klasifikaciju
* razdvajati klase koje nisu linearno separabilne

Razvit ćemo i vlastiti modularni okvir u Pythonu koji će nam omogućiti izradu različitih arhitektura neuronskih mreža.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizacija strojnog učenja

Započnimo formalizacijom problema strojnog učenja. Pretpostavimo da imamo skup podataka za treniranje **X** s oznakama **Y**, i da trebamo izraditi model *f* koji će davati što točnija predviđanja. Kvaliteta predviđanja mjeri se pomoću **funkcije gubitka** &lagran;. Često se upotrebljavaju sljedeće funkcije gubitka:

* Za regresijski problem, kada trebamo predvidjeti broj, možemo upotrijebiti **apsolutnu pogrešku** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ili **kvadratnu pogrešku** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Za klasifikaciju možemo mjeriti **pogrešku 0-1**, udio netočnih predviđanja. Kod obične klasifikacije s jednom oznakom, ona je jednaka 1 minus točnost. Za treniranje metodom gradijentnog spusta umjesto nje obično se upotrebljava diferencijabilna funkcija gubitka, kao što je **logistički gubitak** .

Kod jednoslojnog perceptrona funkcija *f* bila je definirana kao linearna funkcija *f(x)=wx+b* (pri čemu *w* označava matricu težina, *x* vektor ulaznih značajki, a *b* vektor pomaka). U različitim arhitekturama neuronskih mreža ova funkcija može imati složeniji oblik.

> U slučaju klasifikacije često je poželjno da mreža kao izlaz daje vjerojatnosti pripadnosti odgovarajućim klasama. Za pretvaranje proizvoljnih brojeva u vjerojatnosti (npr. za normalizaciju izlaza), često upotrebljavamo funkciju **softmax** ; tada funkcija &sigma;, a funkcija *f* postaje *f(x)=&sigma;(wx+b)*

U gornjoj definiciji funkcije *f* , *w* i *b* nazivaju se **parametrima** &theta;=⟨*w,b*⟩. Zadani skup podataka ⟨**X**,**Y**⟩, omogućuje nam izračun ukupne pogreške na cijelom skupu podataka kao funkcije parametara &theta;.

> ✅ **Cilj treniranja neuronske mreže jest smanjiti pogrešku mijenjanjem parametara &theta;**

## Optimizacija gradijentnim spustom

Poznata metoda optimizacije funkcija naziva se **gradijentni spust**. Ideja je da možemo izračunati derivaciju (koja se u višedimenzionalnom slučaju naziva **gradijent**) funkcije gubitka u odnosu na parametre te mijenjati parametre tako da se pogreška smanjuje. To možemo formalizirati na sljedeći način:

* Inicijalizirajte parametre nekim nasumičnim vrijednostima w<sup>(0)</sup>, b<sup>(0)</sup>
* Mnogo puta ponovite sljedeći korak:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Tijekom treniranja optimizacijske korake trebalo bi izračunavati uzimajući u obzir cijeli skup podataka (imajte na umu da se gubitak računa kao zbroj preko svih uzoraka za treniranje). Međutim, u praksi uzimamo manje dijelove skupa podataka koji se nazivaju **mini-serijama**, i računamo gradijente na temelju podskupa podataka. Budući da se podskup svaki put odabire nasumično, ta se metoda naziva **stohastički gradijentni spust** (SGD).

## Višeslojni perceptroni i propagacija unatrag

Kao što smo vidjeli, jednoslojna mreža može klasificirati linearno separabilne klase. Da bismo izgradili bogatiji model, možemo kombinirati nekoliko slojeva mreže. Matematički to znači da bi funkcija *f* imala složeniji oblik i računala bi se u nekoliko koraka:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Ovdje je &alpha; funkcija **nelinearna aktivacijska funkcija**, &sigma; funkcija softmax, a parametri su &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritam gradijentnog spusta ostao bi isti, ali izračun gradijenata bio bi složeniji. Primjenom pravila deriviranja složene funkcije možemo izračunati derivacije na sljedeći način:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravilo deriviranja složene funkcije upotrebljava se za izračun derivacija funkcije gubitka u odnosu na parametre.

Primijetite da je krajnji lijevi dio svih tih izraza jednak, pa derivacije možemo učinkovito izračunavati počevši od funkcije gubitka i krećući se „unatrag” kroz računski graf. Taj se izračun gradijenta naziva **propagacija unatrag**, ili „backprop”; zatim optimizator, kao što je gradijentni spust, upotrebljava gradijente za ažuriranje parametara.

<img alt="compute graph" src="../../../../../translated_images/hr/ComputeGraphGrad.4626252c0de03507.webp"/>

> Slika: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Propagaciju unatrag detaljnije ćemo obraditi u primjeru u našoj bilježnici.  

## Zaključak

U ovoj smo lekciji izradili vlastitu biblioteku neuronskih mreža i upotrijebili je za jednostavan dvodimenzionalni klasifikacijski zadatak.

## 🚀 Izazov

U priloženoj ćete bilježnici implementirati vlastiti okvir za izradu i treniranje višeslojnih perceptrona. Moći ćete detaljno vidjeti kako rade moderne neuronske mreže.

Prijeđite na [OwnFramework](OwnFramework.ipynb) bilježnicu i prođite kroz njezin sadržaj.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Pregled i samostalno učenje

Propagacija unatrag čest je algoritam koji se upotrebljava u UI-ju i strojnom učenju te ga vrijedi proučiti [detaljnije](https://wikipedia.org/wiki/Backpropagation)

## [Zadatak](lab/README.md)

U ovoj laboratorijskoj vježbi trebate upotrijebiti okvir koji ste izradili u ovoj lekciji za rješavanje klasifikacije rukom pisanih znamenki MNIST.

* [Upute](lab/README.md)
* [Bilježnica](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->