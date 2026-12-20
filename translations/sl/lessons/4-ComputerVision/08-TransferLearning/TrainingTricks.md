# Triki pri učenju globokih nevronskih mrež

Ko postajajo nevronske mreže globlje, postaja njihovo učenje vse zahtevnejše. Ena večjih težav je tako imenovani [izginjajoči gradienti](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ali [eksplodirajoči gradienti](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ta objava](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobro predstavi te težave.

Za učinkovitejše učenje globokih mrež lahko uporabimo nekaj tehnik.

## Ohranjanje vrednosti v razumnem intervalu

Za stabilnejše numerične izračune želimo zagotoviti, da so vse vrednosti v naši nevronski mreži v razumnem območju, običajno [-1..1] ali [0..1]. To ni zelo stroga zahteva, vendar je narava izračunov s plavajočo vejico takšna, da vrednosti različnih velikostnih redov ne morejo biti natančno obravnavane skupaj. Če na primer seštejemo 10<sup>-10</sup> in 10<sup>10</sup>, bomo verjetno dobili 10<sup>10</sup>, saj bi se manjša vrednost »pretvorila« v isti velikostni red kot večja, zato bi se izgubila mantisa.

Večina aktivacijskih funkcij ima nelinearnosti okoli [-1..1], zato je smiselno vse vhodne podatke skalirati na [-1..1] ali [0..1] interval.

## Inicializacija začetnih uteži

V idealnem primeru želimo, da so vrednosti po prehodu skozi plasti mreže še vedno v istem območju. Zato je pomembno uteži inicializirati tako, da se porazdelitev vrednosti ohrani.

Normalna porazdelitev **N(0,1)** ni dobra zamisel, saj bi bil ob *n* vhodih standardni odklon izhoda enak *&radic;n*, in bi vrednosti verjetno segle izven [0..1] intervala.

Pogosto se uporabljajo naslednje inicializacije:

 * Enakomerna porazdelitev -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** zagotavlja, da pri vhodih s srednjo vrednostjo 0 in standardnim odklonom 1 ostane enaka srednja vrednost/in standardni odklon
 * **N(0,&radic;2/(n_in+n_out))** -- tako imenovana **Xavierjeva inicializacija** (`glorot`), ki pomaga ohranjati signale v območju med širjenjem naprej in nazaj

## Normalizacija paketov

Tudi ob pravilni inicializaciji uteži lahko med učenjem postanejo poljubno velike ali majhne in signale potisnejo iz ustreznega območja. Signale lahko vrnemo v ustrezno območje z uporabo ene od **normalizacijskih** tehnik. Čeprav jih je več ((normalizacija uteži, normalizacija plasti)), se najpogosteje uporablja normalizacija paketov.

Zamisel **normalizacije paketov** je upoštevati vse vrednosti v mini paketu in jih normalizirati (tj. odšteti povprečje in deliti s standardnim odklonom) na podlagi teh vrednosti. Izvedena je kot plast v mreži, ki normalizacijo opravi po uporabi uteži, vendar pred aktivacijsko funkcijo. Posledično lahko pričakujemo višjo končno natančnost in hitrejše učenje.

Tukaj sta [izvirni članek](https://arxiv.org/pdf/1502.03167.pdf) o normalizaciji paketov in [razlaga na Wikipediji](https://en.wikipedia.org/wiki/Batch_normalization), pa tudi [dober uvodni zapis na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (in zapis [v ruščini.](https://habrahabr.ru/post/309302/)).

## Osip

**Osip** je zanimiva tehnika, pri kateri med učenjem odstranimo določen odstotek naključnih nevronov. Izvedena je tudi kot plast z enim parametrom (odstotek nevronov, ki jih odstranimo, običajno 10%-50%), med učenjem pa naključne elemente vhodnega vektorja nastavi na nič, preden ga posreduje naslednji plasti.

Čeprav se to morda zdi nenavadna zamisel, si lahko učinek osipa pri učenju klasifikatorja ročno napisanih števk MNIST ogledate v [`Dropout.ipynb`](Dropout.ipynb) zvezku. Pospeši učenje in nam omogoča, da z manj učnimi epohami dosežemo večjo natančnost.

Ta učinek je mogoče pojasniti na več načinov:

 * Lahko ga razumemo kot naključni dejavnik, ki pretrese model in optimizacijo premakne iz lokalnega minimuma.
 * Lahko ga razumemo kot *implicitno povprečenje modelov*, saj lahko rečemo, da med osipom učimo nekoliko drugačen model

> *Nekateri pravijo, da si bo pijana oseba, ki se skuša nečesa naučiti, to naslednje jutro zapomnila bolje kot trezna oseba, saj se možgani z nekaj nepravilno delujočimi nevroni bolje prilagodijo in dojamejo pomen. Sami nismo preverili, ali je to res ali ne*

## Preprečevanje preprileganja

Eden zelo pomembnih vidikov globokega učenja je zmožnost preprečevanja [preprileganja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Čeprav bi bilo morda vabljivo uporabiti zelo zmogljiv model nevronske mreže, moramo vedno uravnotežiti število parametrov modela s številom učnih vzorcev.

> Poskrbite, da razumete pojem [preprileganja](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) , ki smo ga predstavili prej!

Preprileganje lahko preprečimo na več načinov:

 * Zgodnja ustavitev -- neprekinjeno spremljanje napake na validacijskem naboru in ustavitev učenja, ko se validacijska napaka začne povečevati.
 * Eksplicitno upadanje uteži / Regularizacija -- dodajanje dodatne kazni funkciji izgube za velike absolutne vrednosti uteži, kar preprečuje, da bi model dajal zelo nestabilne rezultate
 * Povprečenje modelov -- učenje več modelov in nato izračun povprečja njihovih rezultatov. To pomaga zmanjšati varianco.
 * Osip (Implicitno povprečenje modelov)

## Optimizatorji / Algoritmi učenja

Drug pomemben vidik učenja je izbira dobrega algoritma za učenje. Čeprav je klasični **gradientni spust** razumna izbira, je lahko včasih prepočasen ali povzroči druge težave.

Pri globokem učenju uporabljamo **stohastični gradientni spust** (SGD), torej gradientni spust, uporabljen na mini paketih, naključno izbranih iz učnega nabora. Uteži se prilagajajo po tej formuli:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Zagon

Pri **SGD z zagonom**, ohranjamo del gradienta iz prejšnjih korakov. Podobno je gibanju z vztrajnostjo: ko se gibljemo v določeno smer in nas nekaj potisne v drugo smer, se naša trajektorija ne spremeni takoj, temveč ohrani del prvotnega gibanja. Tukaj uvedemo še en vektor v, ki predstavlja *hitrost*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Parameter &gamma; označuje, v kolikšni meri upoštevamo vztrajnost: &gamma;=0 ustreza klasičnemu SGD; &gamma;=1 je enačba čistega gibanja.

### Adam, Adagrad itd.

Ker v vsaki plasti signale množimo z neko matriko W<sub>i</sub>, je gradient glede na ||W<sub>i</sub>||lahko pojemajoč in blizu 0 ali pa neomejeno narašča. To je bistvo problema eksplodirajočih/ali izginjajočih gradientov.

Ena od rešitev tega problema je, da v enačbi uporabimo samo smer gradienta in zanemarimo njegovo absolutno vrednost, tj.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kjer ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ta algoritem se imenuje **Adagrad**. Drugi algoritmi, ki uporabljajo isto zamisel: **RMSProp**, **Adam**

> **Adam** velja za zelo učinkovit algoritem za številne uporabe, zato, če niste prepričani, katerega uporabiti, uporabite Adam.

### Obrezovanje gradienta

Obrezovanje gradienta je razširitev zgornje zamisli. Ko velja ||&nabla;&lagran;|| &le; &theta;, pri optimizaciji uteži upoštevamo izvirni gradient, ko pa velja ||&nabla;&lagran;|| > &theta; – gradient delimo z njegovo normo. Tukaj &theta; je parameter; v večini primerov lahko izberemo &theta;=1 ali &theta;=10.

### Upadanje hitrosti učenja

Uspeh učenja je pogosto odvisen od parametra hitrosti učenja &eta;. Logično je predpostaviti, da večje vrednosti &eta; omogočijo hitrejše učenje, kar si običajno želimo na začetku učenja, manjša vrednost &eta; pa nam omogoča natančno prilagoditev mreže. Zato želimo v večini primerov med učenjem zmanjševati &eta; .

To lahko storimo tako, da množimo &eta; z neko vrednostjo (npr. 0.98) po vsaki učni epohi ali uporabimo bolj zapleten **razpored hitrosti učenja**.

## Različne arhitekture omrežij

Izbira ustrezne arhitekture omrežja za vaš problem je lahko zapletena. Običajno izberemo arhitekturo, za katero se je izkazalo, da deluje pri naši konkretni nalogi (ali podobni nalogi). Tukaj je [dober pregled](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) arhitektur nevronskih mrež za računalniški vid.

> Pomembno je izbrati arhitekturo, ki bo dovolj zmogljiva glede na število učnih vzorcev. Izbira preveč zmogljivega modela lahko povzroči [preprileganje](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Drug dober pristop bi bil uporaba arhitekture, ki se samodejno prilagaja zahtevani kompleksnosti. Do neke mere se **arhitektura ResNet** in arhitektura **Inception** prilagajata sami. [Več o arhitekturah računalniškega vida](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->