# Predhodno naučena omrežja in prenosno učenje

Učenje konvolucijskih nevronskih mrež (CNN) lahko traja zelo dolgo, poleg tega pa zahteva veliko podatkov. Velik del časa se porabi za učenje najboljših nizkonivojskih filtrov, ki jih omrežje lahko uporabi za pridobivanje vzorcev iz slik. Pojavi se naravno vprašanje: ali lahko uporabimo nevronsko omrežje, naučeno na enem naboru podatkov, in ga prilagodimo za razvrščanje drugih slik, ne da bi morali izvesti celoten učni postopek?

## [Preizkus pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Ta pristop imenujemo **prenosno učenje**, ker prenesemo nekaj znanja iz enega modela nevronske mreže v drugega. Pri prenosnem učenju običajno začnemo s predhodno naučenim modelom, ki je bil naučen na velikem naboru slik, kot je **ImageNet**. Ti modeli že dobro pridobivajo različne značilke iz splošnih slik, v številnih primerih pa lahko dobre rezultate dosežemo že tako, da na vrh pridobljenih značilk dodamo klasifikator.

> ✅ Izraz prenosno učenje srečamo tudi na drugih akademskih področjih, na primer v izobraževanju. Nanaša se na proces prenosa znanja z enega področja na drugo.

## Predhodno naučeni modeli kot ekstraktorji značilk

Konvolucijska omrežja, o katerih smo govorili v prejšnjem razdelku, so vsebovala več plasti, od katerih naj bi vsaka iz slike pridobila določene značilke, od nizkonivojskih kombinacij slikovnih pik (kot je vodoravna/navpična črta ali poteza), do višjenivojskih kombinacij značilk, ki ustrezajo stvarem, kot sta oko ali plamen. Če CNN naučimo na dovolj velikem naboru splošnih in raznolikih slik, bi se moralo omrežje naučiti pridobivati te skupne značilke.

Keras in PyTorch vsebujeta funkcije za preprosto nalaganje predhodno naučenih uteži nevronskih mrež za nekatere pogoste arhitekture, ki so bile večinoma naučene na slikah iz zbirke ImageNet. Najpogosteje uporabljene so opisane na strani [Arhitekture CNN](../07-ConvNets/CNN_Architectures.md) iz prejšnje lekcije. Zlasti lahko razmislite o uporabi enega od naslednjih modelov:

* **VGG-16/VGG-19** sta razmeroma preprosta modela, ki še vedno dosegata dobro natančnost, zato sta dobra izbira za prvi preizkus delovanja prenosnega učenja. Sta pa velika (uteži VGG-16 zavzamejo približno 500 MB), zato boste pri resničnih projektih pogosto dosegli boljšo natančnost glede na velikost z novejšimi modeli, kot je ResNet.
* **ResNet** je družina modelov, ki jo je Microsoft Research predstavil leta 2015. Ti modeli imajo več plasti kot VGG, vendar so običajno natančnejši in potrebujejo manj parametrov.
* **MobileNet** je družina modelov z manjšo velikostjo, primernih za mobilne naprave. Uporabite jih, če vam primanjkuje virov in se lahko odpoveste malce natančnosti.

Tukaj so prikazane značilke, ki jih je omrežje VGG-16 pridobilo iz mačje slike:

![Značilke, pridobljene z omrežjem VGG-16](../../../../../translated_images/sl/features.6291f9c7ba3a0b95.webp)

## Nabor podatkov Cats vs. Dogs

V tem primeru bomo uporabili nabor podatkov [Cats and Dogs](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), ki je zelo podoben resničnemu primeru razvrščanja slik.

## ✍️ Vaja: prenosno učenje

Oglejmo si prenosno učenje v praksi v ustreznih zvezkih:

* [Prenosno učenje – PyTorch](TransferLearningPyTorch.ipynb)
* [Prenosno učenje – TensorFlow](TransferLearningTF.ipynb)

## Vizualizacija nasprotniške mačke

Predhodno naučena nevronska mreža vsebuje različne vzorce v svojih *možganih*, , vključno s pojmi **idealne mačke** (pa tudi idealnega psa, idealne zebre itd.). Zanimivo bi bilo nekako **vizualizirati to sliko**. Vendar to ni preprosto, saj so vzorci razpršeni po utežeh celotnega omrežja in urejeni v hierarhično strukturo.

Eden od pristopov je, da začnemo z naključno sliko in nato uporabimo tehniko **optimizacije z gradientnim spustom** za prilagajanje slike tako, da omrežje začne misliti, da gre za mačko. 

![Zanka optimizacije slike](../../../../../translated_images/sl/ideal-cat-loop.999fbb8ff306e044.webp)

Če to storimo, pa dobimo nekaj, kar je zelo podobno naključnemu šumu. To je zato, ker *obstaja veliko načinov, kako doseči, da omrežje vhodno sliko prepozna kot mačko*, vključno z načini, ki vizualno nimajo smisla. Čeprav te slike vsebujejo veliko vzorcev, značilnih za mačko, nič ne zagotavlja, da bodo vizualno prepoznavne.

Rezultat lahko izboljšamo tako, da funkciji izgube dodamo še en člen, imenovan **izguba zaradi variacije**. To je mera, ki kaže, kako podobne so sosednje slikovne pike. Zmanjševanje izgube zaradi variacije zgladi sliko in odstrani šum, s čimer razkrije vizualno privlačnejše vzorce. Tukaj je primer takih »idealnih« slik, ki sta z veliko verjetnostjo razvrščeni kot mačka oziroma zebra:

![Idealna mačka](../../../../../translated_images/sl/ideal-cat.203dd4597643d6b0.webp) | ![Idealna zebra](../../../../../translated_images/sl/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Idealna mačka* | *Idealna zebra*

Podoben pristop lahko uporabimo za izvedbo tako imenovanih **nasprotniških napadov** na nevronsko mrežo. Recimo, da želimo nevronsko mrežo pretentati, da bi psa prepoznala kot mačko. Vzamemo sliko psa, ki jo omrežje prepozna kot psa, in jo nato nekoliko spremenimo z optimizacijo z gradientnim spustom, dokler je omrežje ne začne razvrščati kot mačko:

![Slika psa](../../../../../translated_images/sl/original-dog.8f68a67d2fe0911f.webp) | ![Slika psa, razvrščenega kot mačka](../../../../../translated_images/sl/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Izvirna slika psa* | *Slika psa, razvrščenega kot mačka*

Kodo za ponovitev zgornjih rezultatov najdete v naslednjem zvezku:

* [Idealna in nasprotniška mačka – TensorFlow](AdversarialCat_TF.ipynb)
## Zaključek

S prenosnim učenjem lahko hitro sestavite klasifikator za nalogo razvrščanja poljubnih predmetov in dosežete visoko natančnost. Vidite lahko, da zahtevnejše naloge, ki jih rešujemo zdaj, zahtevajo večjo računsko moč in jih ni mogoče preprosto rešiti na procesorju. V naslednji enoti bomo uporabili lažjo izvedbo za učenje istega modela z manj računskimi viri, pri čemer bo natančnost le nekoliko nižja.

## 🚀 Izziv

V priloženih zvezkih so na dnu opombe o tem, kako prenos znanja najbolje deluje z nekoliko podobnimi učnimi podatki (nove vrste živali, morda). Preizkusite modele za prenos znanja s povsem novimi vrstami slik in preverite, kako dobro ali slabo delujejo.

## [Preizkus po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ponovitev in samostojno učenje

Preberite [TrainingTricks.md](TrainingTricks.md) in poglobite svoje znanje o nekaterih drugih načinih učenja modelov.

## [Naloga](lab/README.md)

V tej laboratorijski vaji bomo uporabili resnični nabor podatkov [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets z 37 pasmami mačk in psov ter zgradili klasifikator s prenosnim učenjem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->