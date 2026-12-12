# Triki pri učenju globokih nevronskih mrež

Ko postajajo nevronske mreže globlje, postaja njihovo učenje vse zahtevnejše. Ena glavnih težav je tako imenovani [izginjajoči gradienti](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ali [eksplodirajoči gradienti](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ta objava](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobro predstavi ti težavi.

Za učinkovitejše učenje globokih mrež lahko uporabimo nekaj tehnik.

## Ohranjanje vrednosti v razumnem intervalu

Za stabilnejše numerične izračune moramo zagotoviti, da so vse vrednosti znotraj nevronske mreže v razumnem območju, običajno [-1..1] ali [0..1]. Zahteva ni zelo stroga, vendar je zaradi narave izračunov s plavajočo vejico vrednosti različnih velikosti nemogoče natančno obravnavati skupaj. Če na primer seštejemo 10<sup>-10</sup> in 10<sup>10</sup>, bomo verjetno dobili 10<sup>10</sup>, saj bi se manjša vrednost »pretvorila« v isti velikostni red kot večja, zato bi se izgubile pomembne števke.

Večina aktivacijskih funkcij je nelinearnih okoli vrednosti [-1..1], zato je smiselno vse vhodne podatke skalirati na interval [-1..1] ali [0..1] .

## Začetna inicializacija uteži

V idealnem primeru želimo, da vrednosti po prehodu skozi plasti mreže ostanejo v istem območju. Zato je pomembno uteži inicializirati tako, da se porazdelitev vrednosti ohrani.

Normalna porazdelitev **N(0,1)** ni dobra izbira, saj bi bila pri *n* vhodih standardni odklon izhoda enak *&radic;n*, in bi vrednosti verjetno ušle iz [0..1] intervala.

Pogosto se uporabljajo naslednje inicializacije:

 * Enakomerna porazdelitev -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** zagotavlja, da pri vhodih s srednjo vrednostjo 0 in standardnim odklonom 1 ostaneta enaki srednja vrednost in/standardni odklon
 * **N(0,&radic;2/(n_in+n_out))** -- tako imenovana **Xavierjeva inicializacija** (`glorot`), ki pomaga ohranjati signale v ustreznem območju pri širjenju naprej in nazaj

## Normalizacija po paketih

Tudi ob pravilni inicializaciji uteži lahko med učenjem postanejo poljubno velike ali majhne, zaradi česar signali uidejo iz ustreznega območja. Signale lahko vrnemo v ustrezno območje z uporabo ene od tehnik **normalizacije** . Obstaja jih več, na primer (normalizacija uteži in normalizacija plasti), najpogosteje pa se uporablja normalizacija po paketih.

Ideja **normalizacije po paketih** je upoštevati vse vrednosti v mini paketu in jih normalizirati (torej odšteti srednjo vrednost in deliti s standardnim odklonom) na podlagi teh vrednosti. Izvedena je kot plast mreže, ki normalizacijo izvede po uporabi uteži, vendar pred aktivacijsko funkcijo. Tako lahko dosežemo večjo končno natančnost in hitrejše učenje.

Tukaj sta [izvirni članek](https://arxiv.org/pdf/1502.03167.pdf) o normalizaciji po paketih in [razlaga na Wikipediji](https://en.wikipedia.org/wiki/Batch_normalization), pa tudi [dobra uvodna objava na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ter tista [v ruščini](https://habrahabr.ru/post/309302/)).

## Osipanje

**Osipanje** je zanimiva tehnika, pri kateri se med učenjem naključno odstrani določen odstotek nevronov. Izvedena je tudi kot plast z enim parametrom: (odstotkom nevronov, ki jih odstranimo, običajno 10–50 %), med učenjem pa naključne elemente vhodnega vektorja nastavi na nič, preden ga posreduje naslednji plasti.

Čeprav se to morda zdi nenavadno, si lahko učinek osipanja pri učenju klasifikatorja za števke MNIST ogledate v [`Dropout.ipynb`](Dropout.ipynb) beležnici. Pospeši učenje in nam omogoča doseči večjo natančnost z manj učnimi epohami.

Ta učinek je mogoče pojasniti na več načinov:

 * Lahko ga razumemo kot naključni sunek za model, ki optimizacijo premakne iz lokalnega minimuma
 * Lahko ga razumemo kot *implicitno povprečenje modelov*, saj lahko rečemo, da med osipanjem učimo nekoliko drugačen model

> *Nekateri pravijo, da si bo opita oseba naslednje jutro nekaj bolje zapomnila kot trezna, ker se možgani z nekaj nedelujočimi nevroni bolje prilagodijo, da bi dojeli pomen. Nikoli nismo preverili, ali to drži ali ne.*

## Preprečevanje preprileganja

Eden zelo pomembnih vidikov globokega učenja je preprečevanje [preprileganja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Čeprav je uporaba zelo zmogljivega modela nevronske mreže morda mamljiva, moramo vedno uravnotežiti število parametrov modela s številom učnih primerov.

> Prepričajte se, da razumete pojem [preprileganja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) ki smo ga predstavili prej!

Preprileganje lahko preprečimo na več načinov:

 * Zgodnja ustavitev -- neprekinjeno spremljanje napake na validacijskem naboru in ustavitev učenja, ko se validacijska napaka začne povečevati.
 * Eksplicitno zmanjševanje uteži / Regularizacija -- dodajanje dodatne kazni funkciji izgube za velike absolutne vrednosti uteži, kar modelu preprečuje doseganje zelo nestabilnih rezultatov
 * Povprečenje modelov -- učenje več modelov in nato povprečenje rezultatov. To pomaga zmanjšati varianco.
 * Osipanje (Implicitno povprečenje modelov)

## Optimizatorji / učni algoritmi

Drug pomemben vidik učenja je izbira dobrega učnega algoritma. Čeprav je klasični **spust po gradientu** razumna izbira, je lahko včasih prepočasen ali povzroči druge težave.

Pri globokem učenju uporabljamo **stohastični spust po gradientu** (SGD), to je spust po gradientu, ki se izvaja na mini paketih, naključno izbranih iz učnega nabora. Uteži se prilagajajo po tej formuli:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Gibalna količina

Pri **SGD z gibalno količino**, ohranimo del gradienta iz prejšnjih korakov. To je podobno gibanju z vztrajnostjo: če se premikamo v določeno smer in prejmemo sunek v drugo smer, se naša trajektorija ne spremeni takoj, temveč ohrani del prvotnega gibanja. Tukaj uvedemo še en vektor v, ki predstavlja *hitrost*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Parameter &gamma; označuje, v kolikšni meri upoštevamo vztrajnost: &gamma;=0 ustreza klasičnemu SGD; &gamma;=1 je enačba čistega gibanja.

### Adam, Adagrad itd.

Ker v vsaki plasti signale množimo z neko matriko W<sub>i</sub>, je glede na ||W<sub>i</sub>||gradient lahko oslabi in se približa 0 ali pa neomejeno narašča. To je bistvo problema eksplodirajočih/in izginjajočih gradientov.

Ena od rešitev te težave je, da v enačbi uporabimo samo smer gradienta in zanemarimo njegovo absolutno vrednost, tj.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kjer je ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ta algoritem se imenuje **Adagrad**. Druga algoritma, ki uporabljata isto zamisel: **RMSProp**, **Adam**

> **Adam** velja za zelo učinkovit algoritem za številne uporabe, zato, če niste prepričani, katerega izbrati, uporabite Adam.

### Omejevanje gradienta

Omejevanje gradienta je nadgradnja zgornje zamisli. Ko je vrednost ||&nabla;&lagran;|| &le; &theta;, pri optimizaciji uteži upoštevamo izvirni gradient, ko pa ||&nabla;&lagran;|| > &theta; – gradient delimo z njegovo normo. Tukaj je &theta; parameter; v večini primerov lahko izberemo &theta;=1 ali &theta;=10.

### Zmanjševanje hitrosti učenja

Uspeh učenja je pogosto odvisen od parametra hitrosti učenja &eta;. Smiselno je predpostaviti, da večje vrednosti &eta; omogočajo hitrejše učenje, kar si običajno želimo na začetku učenja, medtem ko nam manjša vrednost &eta; omogoča natančno prilagajanje mreže. Zato v večini primerov želimo vrednost &eta; med učenjem zmanjševati.

To lahko dosežemo tako, da &eta; pomnožimo z nekim številom (npr. 0,98) po vsaki učni epohi ali uporabimo bolj zapleten **razpored hitrosti učenja**.

## Različne arhitekture mrež

Izbira ustrezne arhitekture mreže za vaš problem je lahko zahtevna. Običajno bi izbrali arhitekturo, ki se je izkazala za uspešno pri naši konkretni nalogi (ali podobni nalogi). Tukaj je [dober pregled](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) arhitektur nevronskih mrež za računalniški vid.

> Pomembno je izbrati arhitekturo, ki bo dovolj zmogljiva glede na število učnih primerov. Izbira preveč zmogljivega modela lahko povzroči [preprileganje](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Druga dobra možnost je uporaba arhitekture, ki se samodejno prilagaja zahtevani kompleksnosti. Do neke mere se **arhitektura ResNet** in **Inception** prilagajata sami. [Več o arhitekturah za računalniški vid](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->