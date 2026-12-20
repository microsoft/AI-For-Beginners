# Konvolucijske neuronske mreže

Već smo vidjeli da se neuronske mreže prilično dobro nose sa slikama te da čak i jednoslojni perceptron može s razumnom točnošću prepoznavati rukom pisane znamenke iz skupa podataka MNIST. Međutim, skup podataka MNIST vrlo je poseban: sve su znamenke smještene u središte slike, što zadatak čini jednostavnijim.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/13)

U stvarnom životu želimo moći prepoznati objekte na slici bez obzira na njihov točan položaj. Računalni se vid razlikuje od opće klasifikacije jer, kada pokušavamo pronaći određeni objekt na slici, pretražujemo je tražeći određene **uzorke** i njihove kombinacije. Primjerice, kada tražimo mačku, najprije možemo tražiti vodoravne linije koje bi mogle tvoriti brkove, a zatim nam određena kombinacija brkova može reći da se zapravo radi o slici mačke. Važni su relativni položaj i prisutnost određenih uzoraka, a ne njihov točan položaj na slici.

Za izdvajanje uzoraka poslužit ćemo se pojmom **konvolucijskih filtara**. Kao što znate, slika je predstavljena 2D matricom ili 3D tenzorom s dubinom boje. Primjena filtra znači da uzmemo relativno malu **matricu jezgre filtra** i za svaki piksel izvorne slike izračunamo ponderirani prosjek sa susjednim točkama. To možemo zamisliti kao mali prozor koji klizi preko cijele slike i izračunava prosjek svih piksela prema težinama u matrici jezgre filtra.

![Filtar okomitih rubova](../../../../../translated_images/hr/filter-vert.b7148390ca0bc356.webp) | ![Filtar vodoravnih rubova](../../../../../translated_images/hr/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Slika Dmitrija Soshnikova

Na primjer, ako na znamenke iz skupa MNIST primijenimo filtre za okomite i vodoravne rubove veličine 3 × 3, možemo dobiti istaknuta područja ((npr. visoke vrijednosti)) na mjestima gdje se u izvornoj slici nalaze okomiti i vodoravni rubovi. Stoga se ta dva filtra mogu upotrijebiti za „traženje” rubova. Slično tome, možemo osmisliti različite filtre za traženje drugih uzoraka niske razine:

<img src="../../../../../translated_images/hr/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Slika iz [skupa filtara Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Međutim, iako možemo ručno osmisliti filtre za izdvajanje nekih uzoraka, mrežu možemo oblikovati i tako da automatski nauči uzorke. To je jedna od glavnih ideja na kojima se temelje CNN-ovi.

## Glavne ideje na kojima se temelje CNN-ovi

Rad CNN-ova temelji se na sljedećim važnim idejama:

* Konvolucijski filtri mogu izdvajati uzorke
* Mrežu možemo oblikovati tako da se filtri automatski treniraju
* Isti pristup možemo upotrijebiti za pronalaženje uzoraka u značajkama visoke razine, a ne samo na izvornoj slici. CNN-ovi zato izdvajaju značajke na hijerarhijski način, počevši od kombinacija piksela niske razine pa sve do kombinacija dijelova slike više razine.

![Hijerarhijsko izdvajanje značajki](../../../../../translated_images/hr/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Slika iz [rada Hislopa-Lyncha](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), na temelju [njihova istraživanja](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Vježbe: konvolucijske neuronske mreže

Nastavimo istraživati kako funkcioniraju konvolucijske neuronske mreže i kako postići da se filtri mogu trenirati, radeći na odgovarajućim bilježnicama:

* [Konvolucijske neuronske mreže – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolucijske neuronske mreže – TensorFlow](ConvNetsTF.ipynb)

## Piramidalna arhitektura

Većina CNN-ova koji se upotrebljavaju za obradu slika slijedi takozvanu piramidalnu arhitekturu. Prvi konvolucijski sloj primijenjen na izvorne slike obično ima relativno malen broj filtara (8-16), koji odgovaraju različitim kombinacijama piksela, kao što su vodoravne/okomite linije poteza. Na sljedećoj razini smanjujemo prostornu dimenziju mreže i povećavamo broj filtara, što odgovara većem broju mogućih kombinacija jednostavnih značajki. Sa svakim slojem, kako se približavamo završnom klasifikatoru, prostorne dimenzije slike se smanjuju, a broj filtara raste.

Kao primjer pogledajmo arhitekturu mreže VGG-16, koja je 2014. postigla točnost od 92,7 % pri klasifikaciji na skupu ImageNet, među pet najboljih rezultata:

![Slojevi mreže ImageNet](../../../../../translated_images/hr/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramida mreže ImageNet](../../../../../translated_images/hr/vgg-16-arch.64ff2137f50dd49f.webp)

> Slika iz [Researchgatea](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Najpoznatije arhitekture CNN-ova

[Nastavite proučavati najpoznatije arhitekture CNN-ova](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->