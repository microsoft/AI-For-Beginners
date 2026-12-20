# Ogrodja nevronskih mrež

Kot smo že spoznali, moramo za učinkovito učenje nevronskih mrež narediti dve stvari:

* Izvajati operacije nad tenzorji, npr. množenje in seštevanje ter izračun nekaterih funkcij, kot sta sigmoidna funkcija ali softmax
* Izračunati odvode vseh izrazov, da lahko izvedemo optimizacijo z gradientnim spustom

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Čeprav lahko `numpy` knjižnica opravi prvi del, potrebujemo mehanizem za izračun odvodov. V [našem ogrodju](../04-OwnFramework/OwnFramework.ipynb) ki smo ga razvili v prejšnjem razdelku, smo morali vse funkcije odvodov ročno sprogramirati v metodi `backward` ki izvaja povratno širjenje. V idealnem primeru bi nam ogrodje moralo omogočati izračun odvodov *poljubnega izraza* ki ga lahko definiramo.

Pomembno je tudi, da lahko izračune izvajamo na grafičnem procesorju (GPU) ali drugih specializiranih računalniških enotah, kot je [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Učenje globokih nevronskih mrež zahteva *veliko* izračunov, zato je zelo pomembno, da jih lahko izvajamo vzporedno na grafičnih procesorjih.

> ✅ **paralelizirati** izračun pomeni hkratno izvajanje neodvisnih delov, na primer na številnih procesnih enotah v grafičnem procesorju ali v več napravah.

Dve pogosto uporabljeni ogrodji za nevronske mreže sta [TensorFlow](https://www.tensorflow.org/) in [PyTorch](https://pytorch.org/). Obe omogočata operacije nad tenzorji in samodejno odvajanje. [Keras](https://keras.io/keras_3/) ponuja API-je višje ravni za gradnjo in učenje modelov; Keras 3 lahko za svoje zaledje uporablja TensorFlow, PyTorch ali JAX. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) ponuja orodja višje ravni za učenje v PyTorchu.

API nižje ravni | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API višje ravni| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 lahko deluje tudi s PyTorchom ali JAX-om, zato tabela prikazuje običajno kombinacijo, ne pa edine možnosti.

**API-ji nižje ravni** v obeh ogrodjih omogočajo gradnjo tako imenovanih **računskih grafov**. Ta graf določa, kako izračunati izhod (običajno funkcijo izgube) za podane vhodne parametre; če je na voljo grafični procesor, lahko izračun izvedemo na njem. Obstajajo funkcije za odvajanje tega računskega grafa in izračun gradientov, ki jih lahko nato uporabimo za optimizacijo parametrov modela.

**API-ji višje ravni** poenostavijo gradnjo in učenje nevronskih mrež. Preprost model je lahko zaporedje plasti, kompleksnejši modeli pa imajo lahko razvejane strukture ali skupne plasti. Keras ponuja `fit` metodo; druge knjižnice lahko svoje vmesnike za učenje zasnujejo drugače.

API višje ravni omogoča zelo hitro gradnjo običajnih nevronskih mrež, ne da bi se morali ukvarjati s številnimi podrobnostmi. API nižje ravni pa omogoča veliko več nadzora nad postopkom učenja, zato se pogosto uporablja v raziskavah, ko se ukvarjamo z novimi arhitekturami nevronskih mrež.

Pomembno je tudi razumeti, da lahko oba API-ja uporabljamo skupaj. Svoj arhitekturni načrt plasti nevronske mreže lahko na primer razvijete z API-jem nižje ravni, nato pa ga uporabite v večji mreži, zgrajeni in naučeni z API-jem višje ravni. Lahko pa mrežo definirate z API-jem višje ravni kot zaporedje plasti, nato pa za optimizacijo uporabite lastno zanko učenja nižje ravni. Oba API-ja uporabljata enake osnovne koncepte in sta zasnovana tako, da dobro sodelujeta.

## Učenje

V tem tečaju je večina vsebine na voljo tako za PyTorch kot za TensorFlow. Izberete lahko želeno ogrodje in predelate le ustrezne zvezke. Če niste prepričani, katero ogrodje izbrati, preberite spletne razprave o primerjavi **PyTorcha in TensorFlowa**. Za boljše razumevanje si lahko ogledate tudi obe ogrodji.

Kjer je mogoče, bomo zaradi preprostosti uporabljali API-je višje ravni. Vendar menimo, da je pomembno razumeti delovanje nevronskih mrež od temeljev, zato bomo na začetku delali z API-jem nižje ravni in tenzorji. Če pa želite hitro začeti in se ne želite veliko časa učiti teh podrobnosti, lahko te vsebine preskočite in se lotite zvezkov z API-jem višje ravni.

## ✍️ Vaje: ogrodja

Nadaljujte učenje v naslednjih zvezkih:

API nižje ravni | [Zvezek TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API višje ravni| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Ko boste osvojili ogrodja, ponovimo pojem preprileganja.

# Preprileganje

Preprileganje je izjemno pomemben pojem v strojnem učenju, zato je zelo pomembno, da ga dobro razumemo!

Oglejmo si naslednji problem: aproksimacijo 5 točk (ki jih predstavljajo `x` na spodnjih grafih):

![linearni model](../../../../../translated_images/sl/overfit1.f24b71c6f652e59e.webp) | ![preprileganje](../../../../../translated_images/sl/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Linearni model, 2 parametra** | **Nelinearni model, 7 parametrov**
Napaka na učni množici = 5,3 | Napaka na učni množici = 0
Napaka na validacijski množici = 5,1 | Napaka na validacijski množici = 20

* Na levi vidimo dobro aproksimacijo z ravno črto. Ker je število parametrov ustrezno, model pravilno zajame osnovno razporeditev točk.
* Na desni je model preveč zmogljiv. Ker imamo le 5 točk, model pa 7 parametrov, se lahko prilagodi tako, da poteka skozi vse točke, zato je napaka na učni množici enaka 0. Vendar to modelu prepreči, da bi prepoznal pravi vzorec v podatkih, zato je napaka na validacijski množici zelo velika.

Zelo pomembno je najti pravo ravnovesje med kompleksnostjo modela (številom parametrov) in številom učnih primerov.

## Zakaj pride do preprileganja

  * Premalo učnih podatkov
  * Preveč zmogljiv model
  * Preveč šuma v vhodnih podatkih

## Kako zaznati preprileganje

Kot lahko vidite na zgornjem grafu, preprileganje zaznamo po zelo majhni napaki na učni množici in veliki napaki na validacijski množici. Med učenjem se obe napaki običajno najprej začneta zmanjševati, nato pa se lahko na neki točki napaka na validacijski množici neha zmanjševati in začne naraščati. To je znak preprileganja in pokazatelj, da bi morali učenje verjetno takrat ustaviti (ali pa vsaj shraniti posnetek stanja modela).

![preprileganje](../../../../../translated_images/sl/Overfitting.408ad91cd90b4371.webp)

## Kako preprečiti preprileganje

Če opazite preprileganje, lahko storite eno od naslednjega:

 * Povečajte količino učnih podatkov
 * Zmanjšajte kompleksnost modela
 * Uporabite kakšno [tehniko regularizacije](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), kot je [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), o katerem bomo govorili pozneje.

## Preprileganje in kompromis med pristranskostjo ter varianco

Preprileganje je pravzaprav primer splošnejšega problema v statistiki, imenovanega [kompromis med pristranskostjo in varianco](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Če upoštevamo možne vire napake v našem modelu, lahko prepoznamo dve vrsti napak:

* **Napake zaradi pristranskosti** nastanejo, ker naš algoritem ne zmore pravilno zajeti povezave med učnimi podatki. Do njih lahko pride, če naš model ni dovolj zmogljiv (**nezadostno prileganje**).
* **Napake zaradi variance**, nastanejo, ko model aproksimira šum v vhodnih podatkih namesto smiselne povezave (**preprileganje**).

V okviru pristranskosti in variance model z veliko varianco prilagodi šumu v učnih podatkih, zato se lahko napaka na učni množici še naprej zmanjšuje, medtem ko napaka na validacijski množici začne naraščati. **Zgodnja ustavitev** pomeni, da učenje končamo, ko se napaka na validacijski množici neha izboljševati. Preprileganje lahko zmanjšamo tudi z regularizacijo. Nobena od teh metod ne zagotavlja, da bo model dobro posploševal.

## Zaključek

V tej lekciji ste spoznali razlike med različnimi API-ji dveh najbolj priljubljenih ogrodij za umetno inteligenco, TensorFlow in PyTorch. Poleg tega ste se naučili o zelo pomembni temi: preprileganju.

## 🚀 Izziv

V priloženih zvezkih boste na koncu našli »naloge«; predelajte zvezke in jih rešite.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Ponovitev in samostojno učenje

Raziščite naslednje teme:

- TensorFlow
- PyTorch
- Preprileganje

Zastavite si naslednja vprašanja:

- Kakšna je razlika med TensorFlowom in PyTorchom?
- Kakšna je razlika med preprileganjem in nezadostnim prileganjem?

## [Naloga](lab/README.md)

V tej laboratorijski vaji morate rešiti dva klasifikacijska problema z uporabo popolnoma povezanih mrež z eno ali več plastmi ter PyTorcha ali TensorFlowa.

* [Navodila](lab/README.md)
* [Zvezek](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->