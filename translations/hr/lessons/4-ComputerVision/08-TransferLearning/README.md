# Unaprijed trenirane mreže i transferno učenje

Treniranje CNN-ova može trajati dugo i zahtijeva mnogo podataka. Međutim, velik dio vremena troši se na učenje najboljih filtara niske razine koje mreža može koristiti za izdvajanje uzoraka iz slika. Nameće se prirodno pitanje: možemo li koristiti neuronsku mrežu treniranu na jednom skupu podataka i prilagoditi je za klasifikaciju drugih slika bez potrebe za potpunim postupkom treniranja?

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Ovaj se pristup naziva **transferno učenje**, jer prenosimo dio znanja iz jednog modela neuronske mreže u drugi. Pri transfernom učenju obično krećemo od unaprijed treniranog modela, koji je treniran na velikom skupu podataka sa slikama, kao što je **ImageNet**. Takvi modeli već mogu dobro izdvajati različita obilježja iz općenitih slika, a u mnogim slučajevima izgradnja klasifikatora na temelju izdvojenih obilježja može dati dobre rezultate.

> ✅ Transferno učenje pojam je koji se pojavljuje i u drugim akademskim područjima, kao što je obrazovanje. Odnosi se na postupak preuzimanja znanja iz jedne domene i njegove primjene u drugoj.

## Unaprijed trenirani modeli kao ekstraktori značajki

Konvolucijske mreže o kojima smo govorili u prethodnom odjeljku sadržavale su niz slojeva, od kojih bi svaki trebao izdvajati određena obilježja iz slike, počevši od kombinacija piksela niske razine, (kao što su vodoravne/i okomite linije ili potezi), pa sve do kombinacija obilježja više razine koje odgovaraju stvarima poput oka ili plamena. Ako treniramo CNN na dovoljno velikom skupu raznovrsnih općenitih slika, mreža bi trebala naučiti izdvajati ta zajednička obilježja.

I Keras i PyTorch sadrže funkcije za jednostavno učitavanje unaprijed treniranih težina neuronske mreže za neke uobičajene arhitekture, od kojih je većina trenirana na slikama iz skupa ImageNet. Najčešće korištene opisane su na stranici [Arhitekture CNN-ova](../07-ConvNets/CNN_Architectures.md) iz prethodne lekcije. Konkretno, možda biste trebali razmotriti upotrebu jednog od sljedećih modela:

* **VGG-16/VGG-19** razmjerno su jednostavni modeli koji i dalje postižu dobru točnost, pa su dobar prvi izbor za isprobavanje transfernog učenja. Ipak, veliki su (težine modela VGG-16 zauzimaju oko 500 MB), pa ćete u stvarnim projektima često dobiti bolju točnost s obzirom na veličinu ako upotrijebite novije modele poput ResNeta.
* **ResNet** obitelj je modela koju je 2015. predložio Microsoft Research. Imaju više slojeva od modela VGG, ali obično su točniji i zahtijevaju manje parametara.
* **MobileNet** obitelj je modela smanjene veličine, prikladnih za mobilne uređaje. Koristite ih ako imate ograničene resurse i možete žrtvovati malo točnosti.

Evo primjera obilježja koja je mreža VGG-16 izdvojila iz slike mačke:

![Obilježja izdvojena mrežom VGG-16](../../../../../translated_images/hr/features.6291f9c7ba3a0b95.webp)

## Skup podataka o mačkama i psima

U ovom ćemo primjeru upotrijebiti skup podataka [Mačke i psi](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), koji je vrlo blizak scenariju klasifikacije slika iz stvarnog života.

## ✍️ Vježba: transferno učenje

Pogledajmo transferno učenje na djelu u odgovarajućim bilježnicama:

* [Transferno učenje – PyTorch](TransferLearningPyTorch.ipynb)
* [Transferno učenje – TensorFlow](TransferLearningTF.ipynb)

## Vizualizacija adversarne mačke

Unaprijed trenirana neuronska mreža u svojem *mozgu*, sadrži različite uzorke, uključujući predodžbu o **idealnoj mački** (kao i o idealnom psu, idealnoj zebri itd.). Bilo bi zanimljivo nekako **vizualizirati ovu sliku**. Međutim, to nije jednostavno jer su uzorci raspršeni po težinama cijele mreže, a uz to su organizirani u hijerarhijsku strukturu.

Jedan je pristup započeti sa slučajnom slikom, a zatim pokušati upotrijebiti tehniku **optimizacije gradijentnim spustom** kako bismo prilagodili sliku tako da mreža počne misliti da je riječ o mački. 

![Petlja optimizacije slike](../../../../../translated_images/hr/ideal-cat-loop.999fbb8ff306e044.webp)

Međutim, ako to učinimo, dobit ćemo nešto vrlo slično nasumičnom šumu. To je zato što *postoji mnogo načina da navedemo mrežu da pomisli kako je ulazna slika mačka*, uključujući i neke koji vizualno nemaju smisla. Iako te slike sadrže mnogo uzoraka tipičnih za mačku, ništa ne jamči da će se vizualno jasno prepoznavati.

Kako bismo poboljšali rezultat, funkciji gubitka možemo dodati još jedan član koji se naziva **gubitak varijacije**. To je mjera koja pokazuje koliko su susjedni pikseli slike slični. Minimiziranje gubitka varijacije zaglađuje sliku i uklanja šum, čime se otkrivaju vizualno privlačniji uzorci. Evo primjera takvih „idealnih” slika koje se s velikom vjerojatnošću klasificiraju kao mačka i zebra:

![Idealna mačka](../../../../../translated_images/hr/ideal-cat.203dd4597643d6b0.webp) | ![Idealna zebra](../../../../../translated_images/hr/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Idealna mačka* | *Idealna zebra*

Sličan se pristup može upotrijebiti za izvođenje takozvanih **adverznih napada** na neuronsku mrežu. Pretpostavimo da želimo prevariti neuronsku mrežu i učiniti da pas izgleda kao mačka. Ako uzmemo sliku psa koju mreža prepoznaje kao psa, možemo je zatim malo prilagoditi optimizacijom gradijentnim spustom, sve dok je mreža ne počne klasificirati kao mačku:

![Slika psa](../../../../../translated_images/hr/original-dog.8f68a67d2fe0911f.webp) | ![Slika psa klasificiranog kao mačka](../../../../../translated_images/hr/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Izvorna slika psa* | *Slika psa klasificiranog kao mačka*

Kod za ponavljanje prethodnih rezultata nalazi se u sljedećoj bilježnici:

* [Idealna i adversarna mačka – TensorFlow](AdversarialCat_TF.ipynb)
## Zaključak

Primjenom transfernog učenja možete brzo sastaviti klasifikator za zadatak klasifikacije prilagođenih objekata i postići visoku točnost. Vidite da složeniji zadaci koje sada rješavamo zahtijevaju veću računalnu snagu i ne mogu se lako riješiti na CPU-u. U sljedećoj ćemo cjelini pokušati upotrijebiti lakšu implementaciju za treniranje istog modela uz manje računalnih resursa, uz tek neznatno nižu točnost.

## 🚀 Izazov

U priloženim bilježnicama na dnu se nalaze napomene o tome kako transferno učenje najbolje funkcionira s donekle sličnim podacima za treniranje (primjerice, s novom vrstom životinje). Eksperimentirajte sa slikama potpuno novih vrsta kako biste vidjeli koliko dobro ili loše funkcioniraju vaši modeli za transferno učenje.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ponavljanje i samostalno učenje

Pročitajte datoteku [TrainingTricks.md](TrainingTricks.md) kako biste produbili svoje znanje o nekim drugim načinima treniranja modela.

## [Zadatak](lab/README.md)

U ovoj ćemo vježbi upotrijebiti stvarni skup podataka [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) s kućnim ljubimcima, koji sadrži 37 pasmina mačaka i pasa, te izraditi klasifikator koji primjenjuje transferno učenje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->