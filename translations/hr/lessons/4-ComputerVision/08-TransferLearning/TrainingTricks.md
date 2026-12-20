# Trikovi za treniranje dubokih neuronskih mreža

Kako neuronske mreže postaju dublje, njihovo treniranje postaje sve zahtjevnije. Jedan od glavnih problema naziva se [nestajući gradijenti](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ili [eksplodirajući gradijenti](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ovaj članak](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobar je uvod u te probleme.

Za učinkovitije treniranje dubokih mreža možemo primijeniti nekoliko tehnika.

## Održavanje vrijednosti u razumnom rasponu

Kako bi numerički izračuni bili stabilniji, želimo osigurati da su sve vrijednosti unutar neuronske mreže u razumnom rasponu, obično [-1..1] ili [0..1]. To nije vrlo strog uvjet, ali priroda izračuna s pomičnim zarezom takva je da se vrijednostima različitih redova veličine ne može precizno računati zajedno. Primjerice, ako zbrojimo 10<sup>-10</sup> i 10<sup>10</sup>, vjerojatno ćemo dobiti 10<sup>10</sup>, jer bi se manja vrijednost „pretvorila” u isti red veličine kao veća pa bi se izgubile znamenke mantise.

Većina aktivacijskih funkcija ima nelinearnosti oko vrijednosti [-1..1], pa ima smisla skalirati sve ulazne podatke na raspon [-1..1] ili [0..1] .

## Početna inicijalizacija težina

U idealnom slučaju želimo da vrijednosti ostanu u istom rasponu nakon prolaska kroz slojeve mreže. Stoga je važno inicijalizirati težine tako da se očuva distribucija vrijednosti.

Normalna distribucija **N(0,1)** nije dobra ideja jer, ako imamo *n* ulaza, standardna devijacija izlaza iznosila bi *&radic;n*, pa bi vrijednosti vjerojatno izašle iz raspona [0..1] .

Često se upotrebljavaju sljedeće inicijalizacije:

 * Uniformna distribucija -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** jamči da će za ulaze sa srednjom vrijednošću 0 i standardnom devijacijom 1 ostati ista srednja vrijednost/i standardna devijacija
 * **N(0,&radic;2/(n_in+n_out))** -- takozvana **Xavierova inicijalizacija** (`glorot`), koja pomaže zadržati signale unutar raspona tijekom propagacije unaprijed i unatrag

## Normalizacija u batchu

Čak i uz pravilnu inicijalizaciju težina, one mogu postati proizvoljno velike ili male tijekom treniranja i izvesti signale iz odgovarajućeg raspona. Signale možemo vratiti u taj raspon primjenom jedne od tehnika **normalizacije** . Postoji nekoliko takvih tehnika (normalizacija težina, normalizacija sloja), no najčešće se upotrebljava normalizacija u batchu.

Ideja **normalizacije u batchu** jest uzeti u obzir sve vrijednosti unutar mini-batcha i normalizirati ih (odnosno oduzeti srednju vrijednost i podijeliti standardnom devijacijom) na temelju tih vrijednosti. Implementirana je kao sloj mreže koji provodi normalizaciju nakon primjene težina, a prije aktivacijske funkcije. Zbog toga možemo očekivati veću konačnu točnost i brže treniranje.

Ovdje su [izvorni rad](https://arxiv.org/pdf/1502.03167.pdf) o normalizaciji u batchu, [objašnjenje na Wikipediji](https://en.wikipedia.org/wiki/Batch_normalization)i [dobar uvodni članak na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (te onaj [na ruskom](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** zanimljiva je tehnika koja tijekom treniranja uklanja određeni postotak nasumično odabranih neurona. Implementira se i kao sloj s jednim parametrom (postotkom neurona koje treba ukloniti, obično 10–50 %), a tijekom treniranja postavlja nasumične elemente ulaznog vektora na nulu prije nego što ga proslijedi sljedećem sloju.

Iako se to može činiti neobičnom idejom, učinak dropouta na treniranje klasifikatora znamenki MNIST možete vidjeti u [`Dropout.ipynb`](Dropout.ipynb) bilježnici. Ubrzava treniranje i omogućuje postizanje veće točnosti uz manji broj epoha treniranja.

Taj se učinak može objasniti na nekoliko načina:

 * Može se smatrati čimbenikom nasumičnog uznemiravanja modela, koji optimizaciju izvlači iz lokalnog minimuma
 * Može se smatrati *implicitnim usrednjavanjem modela*, jer možemo reći da tijekom dropouta treniramo malo drukčiji model

> *Neki kažu da će pijana osoba, kada pokuša nešto naučiti, to sljedećeg jutra bolje zapamtiti od trijezne osobe jer se mozak s nekim neispravnim neuronima bolje prilagođava kako bi shvatio značenje. Nismo sami provjerili je li to istina ili nije*

## Sprječavanje preprilagođavanja

Jedan od vrlo važnih aspekata dubokog učenja jest mogućnost sprječavanja [preprilagođavanja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Iako je primamljivo upotrijebiti vrlo moćan model neuronske mreže, broj parametara modela uvijek trebamo uskladiti s brojem uzoraka za treniranje.

> Provjerite razumijete li pojam [preprilagođavanja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) koji smo ranije predstavili!

Postoji nekoliko načina za sprječavanje preprilagođavanja:

 * Rano zaustavljanje -- neprekidno pratite pogrešku na validacijskom skupu i zaustavite treniranje kada ona počne rasti.
 * Eksplicitno smanjenje težina / Regularizacija -- dodavanje dodatne kazne funkciji gubitka za velike apsolutne vrijednosti težina, čime se sprječava da model daje vrlo nestabilne rezultate
 * Usrednjavanje modela -- treniranje nekoliko modela, a zatim usrednjavanje rezultata. Time se smanjuje varijanca.
 * Dropout (Implicitno usrednjavanje modela)

## Optimizatori / Algoritmi treniranja

Još jedan važan aspekt treniranja jest odabrati dobar algoritam za treniranje. Iako je klasični **gradijentni spust** razuman izbor, ponekad može biti prespor ili uzrokovati druge probleme.

U dubokom učenju upotrebljavamo **stohastički gradijentni spust** (SGD), odnosno gradijentni spust primijenjen na mini-batchove nasumično odabrane iz skupa za treniranje. Težine se prilagođavaju prema ovoj formuli:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Zamah

U **SGD-u sa zamahom**, zadržavamo dio gradijenta iz prethodnih koraka. To je slično kretanju po inerciji: ako nas nešto pogodi u drugom smjeru, naša se putanja ne mijenja odmah, nego zadržava dio prvotnog kretanja. Ovdje uvodimo još jedan vektor v koji predstavlja *brzinu*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Ovdje parametar &gamma; označava koliko uzimamo u obzir inerciju: &gamma;=0 odgovara klasičnom SGD-u; &gamma;=1 predstavlja jednadžbu čistog gibanja.

### Adam, Adagrad itd.

Budući da u svakom sloju signale množimo nekom matricom W<sub>i</sub>, ovisno o ||W<sub>i</sub>||, gradijent se može smanjivati i približavati nuli ili neograničeno rasti. To je bit problema eksplodirajućih/i nestajućih gradijenata.

Jedno je od rješenja tog problema u jednadžbi upotrebljavati samo smjer gradijenta, a zanemariti njegovu apsolutnu vrijednost, tj.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), pri čemu je ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ovaj se algoritam naziva **Adagrad**. Ostali algoritmi koji primjenjuju istu ideju: **RMSProp**, **Adam**

> **Adam** smatra se vrlo učinkovitim algoritmom za mnoge primjene, pa ako niste sigurni koji odabrati, upotrijebite Adam.

### Ograničavanje gradijenta

Ograničavanje gradijenta proširenje je prethodne ideje. Kada je ||&nabla;&lagran;|| &le; &theta;, u optimizaciji težina uzimamo izvorni gradijent, a kada je ||&nabla;&lagran;|| > &theta; – gradijent dijelimo njegovom normom. Ovdje je &theta; parametar; u većini slučajeva možemo uzeti vrijednost &theta;=1 ili &theta;=10.

### Smanjivanje stope učenja

Uspjeh treniranja često ovisi o parametru stope učenja &eta;. Logično je pretpostaviti da veće vrijednosti parametra &eta; omogućuju brže treniranje, što obično želimo na početku treniranja, dok nam manja vrijednost parametra &eta; omogućuje fino podešavanje mreže. Stoga u većini slučajeva želimo smanjivati vrijednost parametra &eta; tijekom treniranja.

To se može postići množenjem vrijednosti parametra &eta; nekim brojem (npr. 0,98) nakon svake epohe treniranja ili upotrebom složenijeg **rasporeda stope učenja**.

## Različite arhitekture mreža

Odabir odgovarajuće arhitekture mreže za vaš problem može biti zahtjevan. Obično bismo odabrali arhitekturu koja se pokazala uspješnom za naš konkretan zadatak (ili sličan zadatak). Ovdje je [dobar pregled](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) arhitektura neuronskih mreža za računalni vid.

> Važno je odabrati arhitekturu koja je dovoljno moćna za broj uzoraka za treniranje kojima raspolažemo. Odabir premoćnog modela može dovesti do [preprilagođavanja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Još je jedan dobar pristup upotrijebiti arhitekturu koja se automatski prilagođava potrebnoj složenosti. U određenoj mjeri, **ResNet** arhitektura i **Inception** prilagođavaju se same. [Više o arhitekturama za računalni vid](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->