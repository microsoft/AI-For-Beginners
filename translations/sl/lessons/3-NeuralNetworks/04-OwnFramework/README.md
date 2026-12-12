# Uvod v nevronske mreže. Večplastni perceptron

V prejšnjem razdelku ste spoznali najpreprostejši model nevronske mreže – enoslojni perceptron, linearni model za klasifikacijo v dva razreda.

V tem razdelku bomo ta model razširili v prilagodljivejši okvir, ki nam omogoča:

* izvajati **večrazredno klasifikacijo** poleg klasifikacije v dva razreda
* reševati **regresijske probleme** poleg klasifikacije
* ločevati razrede, ki jih ni mogoče linearno ločiti

Razvili bomo tudi lasten modularni okvir v Pythonu, ki nam bo omogočal sestavljanje različnih arhitektur nevronskih mrež.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizacija strojnega učenja

Začnimo s formalizacijo problema strojnega učenja. Predpostavimo, da imamo učni nabor podatkov **X** z oznakami **Y**, in moramo zgraditi model *f* ki bo podajal čim natančnejše napovedi. Kakovost napovedi merimo s **funkcijo izgube** &lagran;. Pogosto se uporabljajo naslednje funkcije izgube:

* Pri regresijskem problemu, ko moramo napovedati število, lahko uporabimo **absolutno napako** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ali **kvadratno napako** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pri klasifikaciji uporabljamo **izgubo 0-1** (ki je v bistvu enaka **točnosti** modela), ali **logistično izgubo**.

Pri enoslojnem perceptronu je funkcija *f* določena kot linearna funkcija *f(x)=wx+b* (kjer *w* je matrika uteži, *x* je vektor vhodnih značilk in *b* je vektor odmika). Pri različnih arhitekturah nevronskih mrež je lahko ta funkcija kompleksnejša.

> V primeru klasifikacije je pogosto zaželeno, da je izhod omrežja verjetnost posameznih razredov. Za pretvorbo poljubnih števil v verjetnosti (npr. za normalizacijo izhoda)pogosto uporabimo **softmax** funkcijo &sigma;, funkcija *f* pa postane *f(x)=&sigma;(wx+b)*

V definiciji funkcije *f* zgoraj *w* in *b* imenujemo **parametra** &theta;=⟨*w,b*⟩. Glede na nabor podatkov ⟨**X**,**Y**⟩, lahko izračunamo skupno napako na celotnem naboru kot funkcijo parametrov &theta;.

> ✅ **Cilj učenja nevronske mreže je zmanjšati napako s spreminjanjem parametrov &theta;**

## Optimizacija z gradientnim spustom

Obstaja dobro znana metoda optimizacije funkcij, imenovana **gradientni spust**. Ideja je, da lahko izračunamo odvod (v večdimenzionalnem primeru imenovan **gradient**) funkcije izgube glede na parametre in spreminjamo parametre tako, da se napaka zmanjšuje. To lahko formaliziramo takole:

* Inicializirajte parametre z naključnimi vrednostmi w<sup>(0)</sup>, b<sup>(0)</sup>
* Večkrat ponovite naslednji korak:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Med učenjem naj bi optimizacijske korake izračunavali ob upoštevanju celotnega nabora podatkov ((ne pozabite, da se izguba izračuna kot vsota vseh učnih primerov)). V praksi pa uporabimo manjše dele nabora podatkov, imenovane **mini pakete**, in izračunavamo gradiente na podlagi podmnožice podatkov. Ker je podmnožica vsakič izbrana naključno, se ta metoda imenuje **stohastični gradientni spust** (SGD).

## Večplastni perceptroni in povratno širjenje

Enoslojna mreža, kot smo videli zgoraj, lahko razvršča linearno ločljive razrede. Za izdelavo bogatejšega modela lahko združimo več plasti mreže. Matematično to pomeni, da ima funkcija *f* kompleksnejšo obliko in se izračuna v več korakih:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tukaj &alpha; je **nelinearna aktivacijska funkcija**, &sigma; je funkcija softmax, parametri &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritem gradientnega spusta ostane enak, vendar je izračun gradientov zahtevnejši. Z uporabo pravila za odvajanje sestavljenih funkcij lahko izračunamo odvode:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravilo za odvajanje sestavljenih funkcij se uporablja za izračun odvodov funkcije izgube glede na parametre.

Upoštevajte, da je skrajno levi del vseh teh izrazov enak, zato lahko odvode učinkovito izračunavamo od funkcije izgube in se pomikamo »nazaj« po računskem grafu. Zato se metoda učenja večplastnega perceptrona imenuje **povratno širjenje**, ali »backprop«.

<img alt="compute graph" src="../../../../../translated_images/sl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Avtor slike: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Povratno širjenje bomo podrobneje obravnavali v primeru v našem zvezku.  

## Zaključek

V tej lekciji smo izdelali lastno knjižnico nevronskih mrež in jo uporabili za preprosto dvodimenzionalno klasifikacijsko nalogo.

## 🚀 Izziv

V priloženem zvezku boste implementirali lasten okvir za gradnjo in učenje večplastnih perceptronov. Podrobno boste lahko videli, kako delujejo sodobne nevronske mreže.

Nadaljujte do [OwnFramework](OwnFramework.ipynb) zvezka in ga predelajte.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Pregled in samostojni študij

Povratno širjenje je pogost algoritem, ki se uporablja v UI in strojnem učenju; vredno ga je preučiti [podrobneje](https://wikipedia.org/wiki/Backpropagation)

## [Naloga](lab/README.md)

V tej laboratorijski vaji morate uporabiti okvir, ki ste ga sestavili v tej lekciji, za klasifikacijo ročno napisanih števk MNIST.

* [Navodila](lab/README.md)
* [Zvezek](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->