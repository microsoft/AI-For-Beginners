# Uvod v nevronske mreže. Večplastni perceptron

V prejšnjem razdelku ste spoznali najpreprostejši model nevronske mreže – enoplastni perceptron, linearni model za klasifikacijo v dva razreda.

V tem razdelku bomo ta model razširili v prilagodljivejši okvir, ki nam bo omogočal:

* izvajati **večrazredno klasifikacijo** poleg klasifikacije v dva razreda
* reševati **regresijske probleme** poleg klasifikacije
* ločevati razrede, ki niso linearno ločljivi

Razvili bomo tudi lasten modularni okvir v Pythonu, ki nam bo omogočal sestavljanje različnih arhitektur nevronskih mrež.

## [Preverjanje znanja pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizacija strojnega učenja

Začnimo s formalizacijo problema strojnega učenja. Predpostavimo, da imamo učni nabor podatkov **X** z oznakami **Y**, in moramo zgraditi model *f* ki bo zagotavljal čim natančnejše napovedi. Kakovost napovedi merimo s funkcijo **izgube** &lagran;. Pogosto se uporabljajo naslednje funkcije izgube:

* Pri regresijskem problemu, ko moramo napovedati število, lahko uporabimo **absolutno napako** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ali **kvadratno napako** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pri klasifikaciji lahko merimo **izgubo 0-1**, kot delež napačnih napovedi. Pri običajni klasifikaciji z eno oznako je ta enak 1 minus natančnost. Za učenje z gradientnim spustom se namesto tega običajno uporablja odvedljiva funkcija izgube, kot je **logistična izguba** .

Pri enoplastnem perceptronu je bila funkcija *f* določena kot linearna funkcija *f(x)=wx+b* (kjer je *w* matrika uteži, *x* vektor vhodnih značilk, *b* pa vektor pristranskosti). Pri različnih arhitekturah nevronskih mrež je lahko ta funkcija kompleksnejša.

> Pri klasifikaciji je pogosto zaželeno, da so izhodne vrednosti mreže verjetnosti pripadajočih razredov. Za pretvorbo poljubnih števil v verjetnosti (npr. za normalizacijo izhoda)pogosto uporabimo funkcijo **softmax** , funkcija &sigma;pa *f* postane *f(x)=&sigma;(wx+b)*

V zgornji definiciji funkcije *f* , *w* in *b* imenujemo **parametra** &theta;=⟨*w,b*⟩. Glede na podatkovni nabor ⟨**X**,**Y**⟩, lahko izračunamo skupno napako na celotnem naboru podatkov kot funkcijo parametrov &theta;.

> ✅ **Cilj učenja nevronske mreže je zmanjšati napako s spreminjanjem parametrov &theta;**

## Optimizacija z gradientnim spustom

Obstaja dobro znana metoda optimizacije funkcij, imenovana **gradientni spust**. Ideja je, da lahko izračunamo odvod (v večrazsežnem primeru imenovan **gradient**) funkcije izgube glede na parametre in spreminjamo parametre tako, da se napaka zmanjšuje. To lahko formaliziramo takole:

* Parametre inicializirajte z naključnimi vrednostmi w<sup>(0)</sup>, b<sup>(0)</sup>
* Naslednji korak večkrat ponovite:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Med učenjem naj bi se koraki optimizacije izračunavali z upoštevanjem celotnega podatkovnega nabora (spomnimo se, da se izguba izračuna kot vsota po vseh učnih vzorcih). V praksi pa uporabimo manjše dele podatkovnega nabora, imenovane **mini paketi**, , in izračunamo gradiente na podlagi podmnožice podatkov. Ker je podmnožica vsakič izbrana naključno, se ta metoda imenuje **stohastični gradientni spust** ((SGD).).

## Večplastni perceptroni in povratno širjenje

Kot smo videli zgoraj, lahko enoplastna mreža klasificira linearno ločljive razrede. Za izgradnjo kompleksnejšega modela lahko združimo več plasti mreže. Matematično to pomeni, da bi bila funkcija *f* kompleksnejše oblike in bi se izračunala v več korakih:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Pri tem je &alpha; nelinearna **aktivacijska funkcija**, &sigma; funkcija softmax, parametri pa &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritem gradientnega spusta ostane enak, vendar je izračun gradientov zahtevnejši. Z uporabo pravila verižnega odvajanja lahko odvode izračunamo takole:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravilo verižnega odvajanja se uporablja za izračun odvodov funkcije izgube glede na parametre.

Upoštevajte, da je skrajno levi del vseh teh izrazov enak, zato lahko učinkovito izračunamo odvode tako, da začnemo pri funkciji izgube in se pomikamo »nazaj« po računskem grafu. Ta izračun gradientov se imenuje **povratno širjenje**, oziroma »backprop«; nato optimizator, kot je gradientni spust, uporabi gradiente za posodobitev parametrov.

<img alt="compute graph" src="../../../../../translated_images/sl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Slika: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Povratno širjenje bomo podrobneje obravnavali v primeru v našem zvezku.  

## Zaključek

V tej lekciji smo izdelali lastno knjižnico za nevronske mreže in jo uporabili pri preprosti dvodimenzionalni klasifikacijski nalogi.

## 🚀 Izziv

V priloženem zvezku boste implementirali lasten okvir za sestavljanje in učenje večplastnih perceptronov. Podrobno boste lahko videli, kako delujejo sodobne nevronske mreže.

Nadaljujte do [OwnFramework](OwnFramework.ipynb) zvezka in ga predelajte.

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Ponovitev in samostojno učenje

Povratno širjenje je pogost algoritem, ki se uporablja na področjih umetne inteligence in strojnega učenja; vredno ga je preučiti [podrobneje](https://wikipedia.org/wiki/Backpropagation)

## [Naloga](lab/README.md)

V tej laboratorijski vaji uporabite okvir, ki ste ga izdelali v tej lekciji, za klasifikacijo ročno napisanih števk iz nabora MNIST.

* [Navodila](lab/README.md)
* [Zvezek](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->