# Trikovi za treniranje dubokih neuronskih mreža

Kako neuronske mreže postaju sve dublje, njihovo treniranje postaje sve zahtjevnije. Jedan od glavnih problema je takozvani [nestajanje gradijenata](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ili [eksplodiranje gradijenata](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ovaj članak](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobar je uvod u te probleme.

Kako bi treniranje dubokih mreža bilo učinkovitije, možemo primijeniti nekoliko tehnika.

## Održavanje vrijednosti unutar razumnog raspona

Kako bi numerički izračuni bili stabilniji, želimo osigurati da su sve vrijednosti u našoj neuronskoj mreži u razumnom rasponu, obično [-1..1] ili [0..1]. To nije vrlo strog zahtjev, ali priroda izračuna s pomičnim zarezom takva je da se vrijednostima različitih redova veličine ne može istodobno precizno računati. Primjerice, ako zbrojimo 10<sup>-10</sup> i 10<sup>10</sup>, vjerojatno ćemo dobiti 10<sup>10</sup>, jer bi se manja vrijednost „pretvorila” u isti red veličine kao veća pa bi se izgubio mantisni dio.

Većina aktivacijskih funkcija ima nelinearnosti oko vrijednosti [-1..1], pa ima smisla skalirati sve ulazne podatke na raspon [-1..1] ili [0..1] .

## Početna inicijalizacija težina

U idealnom slučaju želimo da vrijednosti ostanu u istom rasponu i nakon prolaska kroz slojeve mreže. Zato je važno inicijalizirati težine tako da se očuva raspodjela vrijednosti.

Normalna distribucija **N(0,1)** nije dobra ideja jer ako imamo *n* ulaza, standardna devijacija izlaza bila bi *&radic;n*, pa će vrijednosti vjerojatno izaći iz raspona [0..1] .

Često se primjenjuju sljedeće inicijalizacije:

 * Jednolika distribucija -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** jamči da će za ulaze sa srednjom vrijednošću nula i standardnom devijacijom 1 ista srednja vrijednost/i standardna devijacija ostati
 * **N(0,&radic;2/(n_in+n_out))** -- takozvana **Xavierova inicijalizacija** (`glorot`), koja pomaže održati signale u rasponu tijekom prolaza unaprijed i unatrag

## Normalizacija po mini-serijama

Čak i uz pravilnu inicijalizaciju težina, one tijekom treniranja mogu postati proizvoljno velike ili male te izbaciti signale iz odgovarajućeg raspona. Signale možemo vratiti u raspon primjenom jedne od **tehnika normalizacije** . Iako ih ima nekoliko (Weight normalization, Layer Normalization), najčešće se primjenjuje Batch Normalization.

Ideja **normalizacije po mini-serijama** jest uzeti u obzir sve vrijednosti unutar mini-serije i normalizirati ih (odnosno oduzeti srednju vrijednost i podijeliti sa standardnom devijacijom) izračunanima na temelju tih vrijednosti. To se izvodi slojem mreže koji normalizira vrijednosti nakon primjene težina, ali prije aktivacijske funkcije. Zbog toga vjerojatno možemo postići veću konačnu točnost i brže treniranje.

Ovdje su [izvorni rad](https://arxiv.org/pdf/1502.03167.pdf) o normalizaciji po mini-serijama, [objašnjenje na Wikipediji](https://en.wikipedia.org/wiki/Batch_normalization)i [dobar uvodni članak na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (te članak [na ruskom](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** zanimljiva je tehnika kojom se tijekom treniranja uklanja određeni postotak nasumično odabranih neurona. Primjenjuje se i kao sloj s jednim parametrom (postotkom neurona koje treba ukloniti, obično 10–50 %), a tijekom treniranja nasumične elemente ulaznog vektora postavlja na nulu prije nego što ga proslijedi sljedećem sloju.

Iako se to može činiti neobičnom idejom, učinak postupka dropout na treniranje klasifikatora znamenki MNIST-a možete vidjeti u [`Dropout.ipynb`](Dropout.ipynb) bilježnici. Time se treniranje ubrzava i postiže veća točnost uz manji broj epoha treniranja.

Taj se učinak može objasniti na nekoliko načina:

 * Može se smatrati nasumičnim čimbenikom koji uzdrmava model i izvlači optimizaciju iz lokalnog minimuma
 * Može se smatrati *implicitnim usrednjavanjem modela*, jer možemo reći da tijekom postupka dropout treniramo pomalo drukčiji model

> *Neki kažu da će osoba koja pokušava nešto naučiti dok je pijana to sljedećeg jutra bolje zapamtiti nego trijezna osoba jer se mozak s nekim neispravnim neuronima bolje prilagođava kako bi shvatio značenje. Nismo sami provjerili je li to istina ili nije*

## Sprječavanje prenaučenosti

Jedan od vrlo važnih aspekata dubokog učenja jest mogućnost sprječavanja [prenaučenosti](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Iako bi moglo biti primamljivo upotrijebiti vrlo moćan model neuronske mreže, uvijek bismo trebali uskladiti broj parametara modela s brojem uzoraka za treniranje.

> Provjerite razumijete li pojam [prenaučenosti](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) koji smo ranije uveli!

Postoji nekoliko načina za sprječavanje prenaučenosti:

 * Rano zaustavljanje -- neprestano pratite pogrešku na validacijskom skupu i zaustavite treniranje kad se pogreška na validacijskom skupu počne povećavati.
 * Eksplicitno smanjenje težina / Regularizacija -- dodavanje dodatne kazne funkciji gubitka za velike apsolutne vrijednosti težina, čime se modelu onemogućuje postizanje vrlo nestabilnih rezultata
 * Usrednjavanje modela -- treniranje nekoliko modela i zatim izračunavanje prosjeka rezultata. Time se smanjuje varijanca.
 * Dropout (Implicitno usrednjavanje modela)

## Optimizatori / Algoritmi treniranja

Još jedan važan aspekt treniranja jest odabrati dobar algoritam treniranja. Iako je klasični **gradijentni spust** razuman izbor, ponekad može biti prespor ili uzrokovati druge probleme.

U dubokom učenju primjenjujemo **stohastički gradijentni spust** (SGD), odnosno gradijentni spust primijenjen na mini-serije nasumično odabrane iz skupa za treniranje. Težine se prilagođavaju prema ovoj formuli:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Zamah

Kod **SGD-a sa zamahom**, zadržavamo dio gradijenta iz prethodnih koraka. To je slično kretanju s inercijom: ako nas nešto udari u drugom smjeru, putanja se ne mijenja odmah, nego zadržava dio prvotnog kretanja. Ovdje uvodimo još jedan vektor v koji predstavlja *brzinu*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Ovdje parametar &gamma; označava u kojoj mjeri uzimamo inerciju u obzir: &gamma;=0 odgovara klasičnom SGD-u; &gamma;=1 predstavlja čistu jednadžbu gibanja.

### Adam, Adagrad itd.

Budući da u svakom sloju signale množimo nekom matricom W<sub>i</sub>, ovisno o ||W<sub>i</sub>||, gradijent se može smanjivati i približiti nuli ili neograničeno rasti. To je srž problema eksplodirajućih/i nestajućih gradijenata.

Jedno od rješenja tog problema jest u jednadžbi upotrijebiti samo smjer gradijenta, a zanemariti njegovu apsolutnu vrijednost, tj.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), gdje je ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ovaj se algoritam naziva **Adagrad**. Drugi algoritmi koji primjenjuju istu ideju: **RMSProp**, **Adam**

> **Adam** smatra se vrlo učinkovitim algoritmom za brojne primjene, pa ako niste sigurni koji odabrati, upotrijebite Adam.

### Ograničavanje gradijenta

Ograničavanje gradijenta nadogradnja je prethodne ideje. Kad je ||&nabla;&lagran;|| &le; &theta;, pri optimizaciji težina primjenjujemo izvorni gradijent, a kad je ||&nabla;&lagran;|| > &theta; – gradijent dijelimo njegovom normom. Ovdje je &theta; parametar; u većini slučajeva možemo uzeti &theta;=1 ili &theta;=10.

### Smanjivanje stope učenja

Uspjeh treniranja često ovisi o parametru stope učenja &eta;. Logično je pretpostaviti da veće vrijednosti parametra &eta; dovode do bržeg treniranja, što obično želimo na početku treniranja, dok nam manje vrijednosti parametra &eta; omogućuju fino podešavanje mreže. Stoga u većini slučajeva želimo smanjivati vrijednost parametra &eta; tijekom treniranja.

To se može postići množenjem parametra &eta; nekim brojem (npr. 0.98) nakon svake epohe treniranja ili primjenom složenijeg **rasporeda stope učenja**.

## Različite arhitekture mreža

Odabir odgovarajuće arhitekture mreže za vaš problem može biti zahtjevan. Obično bismo odabrali arhitekturu za koju se pokazalo da dobro funkcionira za naš konkretni zadatak (ili sličan zadatak). Evo [dobrog pregleda](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) arhitektura neuronskih mreža za računalni vid.

> Važno je odabrati arhitekturu koja će biti dovoljno moćna za broj uzoraka za treniranje kojima raspolažemo. Odabir premoćnog modela može dovesti do [prenaučenosti](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Još je jedan dobar pristup odabrati arhitekturu koja se automatski prilagođava potrebnoj složenosti. U određenoj mjeri, **arhitektura ResNet** i arhitektura **Inception** prilagođavaju se same. [Više o arhitekturama za računalni vid](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->