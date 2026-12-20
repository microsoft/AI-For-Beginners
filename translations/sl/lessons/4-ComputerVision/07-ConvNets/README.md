# Konvolucijske nevronske mreže

Kot smo že videli, se nevronske mreže precej dobro obnesejo pri obravnavi slik, celo enoslojni perceptron pa lahko z razumno natančnostjo prepoznava ročno napisane števke iz nabora podatkov MNIST. Vendar je nabor podatkov MNIST zelo poseben, saj so vse števke na sredini slike, kar poenostavi nalogo.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/13)

V resničnem življenju želimo prepoznavati predmete na sliki ne glede na njihov natančen položaj. Računalniški vid se razlikuje od splošne klasifikacije, saj pri iskanju določenega predmeta na sliki pregledujemo sliko in iščemo specifične **vzorce** in njihove kombinacije. Ko na primer iščemo mačko, najprej morda iščemo vodoravne črte, ki lahko tvorijo brke, nato pa nam določena kombinacija brkov pove, da gre za sliko mačke. Pomembna sta relativni položaj in prisotnost določenih vzorcev, ne pa njihov natančen položaj na sliki.

Za izluščenje vzorcev bomo uporabili pojem **konvolucijskih filtrov**. Kot veste, je slika predstavljena z 2D-matriko oziroma 3D-tenzorjem z barvno globino. Uporaba filtra pomeni, da vzamemo razmeroma majhno matriko **jedra filtra** in za vsako slikovno piko v izvirni sliki izračunamo uteženo povprečje s sosednjimi točkami. To si lahko predstavljamo kot majhno okno, ki drsi čez celotno sliko in povpreči vse slikovne pike glede na uteži v matriki jedra filtra.

![Filter za navpične robove](../../../../../translated_images/sl/filter-vert.b7148390ca0bc356.webp) | ![Filter za vodoravne robove](../../../../../translated_images/sl/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Slika: Dmitry Soshnikov

Če na primer za števke iz nabora MNIST uporabimo filtre 3x3 za navpične in vodoravne robove, lahko dobimo poudarke (npr. visoke vrednosti) na mestih, kjer so v izvirni sliki navpični in vodoravni robovi. Ta dva filtra lahko torej uporabimo za »iskanje« robov. Podobno lahko zasnujemo različne filtre za iskanje drugih nizkonivojskih vzorcev:

<img src="../../../../../translated_images/sl/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Slika iz [banke filtrov Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Čeprav lahko filtre zasnujemo tako, da ročno izluščijo določene vzorce, lahko omrežje zasnujemo tudi tako, da se vzorcev nauči samodejno. To je ena od glavnih zamisli v ozadju CNN.

## Glavne zamisli v ozadju CNN

Delovanje CNN-jev temelji na naslednjih pomembnih zamislih:

* Konvolucijski filtri lahko izluščijo vzorce
* Omrežje lahko zasnujemo tako, da se filtri učijo samodejno
* Enak pristop lahko uporabimo za iskanje vzorcev v visokoravenskih značilkah, ne le v izvirni sliki. Izluščanje značilk v CNN-jih tako poteka hierarhično: začne se pri nizkonivojskih kombinacijah slikovnih pik in sega vse do višjenivojskih kombinacij delov slike.

![Hierarhično izluščanje značilk](../../../../../translated_images/sl/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Slika iz [članka Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), ki temelji na [njihovih raziskavah](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Vaje: konvolucijske nevronske mreže

Nadaljujmo z raziskovanjem delovanja konvolucijskih nevronskih mrež in načina, kako lahko dosežemo učljive filtre, tako da predelamo ustrezne zvezke:

* [Konvolucijske nevronske mreže – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolucijske nevronske mreže – TensorFlow](ConvNetsTF.ipynb)

## Piramidna arhitektura

Večina CNN-jev, ki se uporabljajo za obdelavo slik, uporablja tako imenovano piramidno arhitekturo. Prva konvolucijska plast, uporabljena na izvirnih slikah, ima običajno razmeroma majhno število filtrov (8-16), ki ustrezajo različnim kombinacijam slikovnih pik, na primer vodoravnim/in navpičnim črtam potez. Na naslednji ravni zmanjšamo prostorsko razsežnost omrežja in povečamo število filtrov, kar omogoča več možnih kombinacij preprostih značilk. Z vsako plastjo, ko se približujemo končnemu klasifikatorju, se prostorske razsežnosti slike zmanjšujejo, število filtrov pa povečuje.

Za primer si oglejmo arhitekturo omrežja VGG-16, ki je leta 2014 v klasifikaciji ImageNet doseglo 92,7-odstotno natančnost med petimi najboljšimi rezultati:

![Plasti ImageNet](../../../../../translated_images/sl/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramida ImageNet](../../../../../translated_images/sl/vgg-16-arch.64ff2137f50dd49f.webp)

> Slika iz [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Najbolj znane arhitekture CNN

[Nadaljujte s preučevanjem najbolj znanih arhitektur CNN](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->