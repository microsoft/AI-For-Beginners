# Generativne suparničke mreže

U prethodnom smo odjeljku naučili o **generativnim modelima**: modelima koji mogu generirati nove slike slične onima u skupu podataka za treniranje. VAE je bio dobar primjer generativnog modela.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Međutim, ako pomoću VAE-a pokušamo generirati nešto doista smisleno, poput slike razlučivosti primjerene za slikanje, vidjet ćemo da se treniranje ne konvergira dobro. Za ovaj slučaj primjene trebamo naučiti o drugoj arhitekturi posebno namijenjenoj generativnim modelima — **generativnim suparničkim mrežama**, ili GAN-ovima.

Glavna je ideja GAN-a imati dvije neuronske mreže koje se treniraju jedna protiv druge:

<img src="../../../../../translated_images/hr/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Slika autora [Dmitryja Soshnikova](http://soshnikov.com)

> ✅ Malo terminologije:
> * **Generator** mreža je koja uzima nasumični vektor i kao rezultat stvara sliku
> * **Diskriminator** mreža je koja uzima sliku i treba odrediti je li riječ o stvarnoj slici (iz skupa podataka za treniranje), ili ju je generirao generator. To je u biti klasifikator slika.

### Diskriminator

Arhitektura diskriminatora ne razlikuje se od obične mreže za klasifikaciju slika. U najjednostavnijem slučaju to može biti potpuno povezani klasifikator, no vjerojatnije je da će to biti [konvolucijska mreža](../07-ConvNets/README.md).

> ✅ GAN koji se temelji na konvolucijskim mrežama naziva se [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Diskriminator CNN-a sastoji se od sljedećih slojeva: nekoliko konvolucija i sažimanja (uz smanjivanje prostorne veličine) te jednog ili više potpuno povezanih slojeva za dobivanje „vektora značajki” i završnog binarnog klasifikatora.

> ✅ „Sažimanje” je u ovom kontekstu tehnika kojom se smanjuje veličina slike. „Slojevi sažimanja smanjuju dimenzije podataka objedinjavanjem izlaza skupina neurona u jednom sloju u jedan neuron u sljedećem sloju.” – [izvor](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Generator je malo složeniji. Možete ga smatrati obrnutim diskriminatorom. Polazeći od latentnog vektora (umjesto vektora značajki), sadrži potpuno povezani sloj koji ga pretvara u potrebnu veličinu/i oblik, nakon čega slijede dekonvolucije i povećavanje razlučivosti. To je slično *dekoderskom* dijelu [autokodera](../09-Autoencoders/README.md).

> ✅ Budući da je konvolucijski sloj implementiran kao linearni filtar koji prolazi kroz sliku, dekonvolucija je u biti slična konvoluciji i može se implementirati istom logikom sloja.

<img src="../../../../../translated_images/hr/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Slika autora [Dmitryja Soshnikova](http://soshnikov.com)

### Treniranje GAN-a

GAN-ovi se nazivaju **suparničkima** jer između generatora i diskriminatora postoji stalno nadmetanje. Tijekom tog nadmetanja poboljšavaju se i generator i diskriminator, pa mreža uči stvarati sve bolje slike.

Treniranje se odvija u dvije faze:

* **Treniranje diskriminatora**. Ovaj je zadatak prilično jednostavan: generatorom stvaramo skup slika i označujemo ih nulom, koja predstavlja lažnu sliku, a zatim uzimamo skup slika iz ulaznog skupa podataka (s oznakom 1, odnosno stvarnu sliku). Dobivamo određeni *gubitak diskriminatora*, i provodimo povratno širenje pogreške.
* **Treniranje generatora**. Ovo je malo složenije jer ne znamo izravno očekivani izlaz generatora. Uzimamo cijelu GAN mrežu, koja se sastoji od generatora iza kojeg slijedi diskriminator, prosljeđujemo joj neke nasumične vektore i očekujemo rezultat 1 (koji odgovara stvarnim slikama). Zatim zamrzavamo parametre diskriminatora (jer ga u ovom koraku ne želimo trenirati)i provodimo povratno širenje pogreške.

Tijekom tog procesa gubici generatora i diskriminatora ne smanjuju se značajno. U idealnom slučaju trebali bi oscilirati, što bi odgovaralo poboljšavanju učinkovitosti obiju mreža.

## ✍️ Vježbe: GAN-ovi

* [Bilježnica za GAN u TensorFlowu/Keras](GANTF.ipynb)
* [Bilježnica za GAN u PyTorchu](GANPyTorch.ipynb)

### Problemi pri treniranju GAN-a

Poznato je da je GAN-ove posebno teško trenirati. Evo nekoliko problema:

* **Kolaps načina rada**. Generator stvara uzak raspon slika koje mogu zavarati diskriminator, umjesto da obuhvati raznolikost podataka za treniranje.
* **Osjetljivost na hiperparametre**. Često možete primijetiti da GAN uopće ne konvergira, a zatim se stopa učenja naglo smanji, što dovede do konvergencije.
* Održavanje **ravnoteže** između generatora i diskriminatora. U mnogim slučajevima gubitak diskriminatora može relativno brzo pasti na nulu, zbog čega generator više ne može napredovati u treniranju. Da bismo to prevladali, možemo pokušati postaviti različite stope učenja za generator i diskriminator ili preskočiti treniranje diskriminatora ako je gubitak već prenizak.
* Treniranje slika **visoke razlučivosti**. Kao i kod autokodera, ovaj problem nastaje jer rekonstrukcija kroz previše slojeva konvolucijske mreže dovodi do artefakata. Taj se problem obično rješava takozvanim **postupnim proširivanjem**, pri kojem se najprije trenira nekoliko slojeva na slikama niske razlučivosti, a zatim se slojevi „odblokiraju” ili dodaju. Drugo je rješenje dodavanje dodatnih veza između slojeva i istodobno treniranje na nekoliko razlučivosti – pojedinosti potražite u radu [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) .

## Prijenos stila

GAN-ovi su odličan način za generiranje umjetničkih slika. Druga je zanimljiva tehnika takozvani **prijenos stila**, koji uzima jednu **sliku sadržaja**, i ponovno je iscrtava u drukčijem stilu, primjenjujući filtre sa **slike stila**. 

Postupak funkcionira ovako:
* Počinjemo sa slikom nasumičnog šuma (ili sa slikom sadržaja, ali radi lakšeg razumijevanja jednostavnije je početi s nasumičnim šumom)
* Cilj nam je stvoriti sliku koja bi bila slična i slici sadržaja i slici stila. To bi određivale dvije funkcije gubitka:
   - **Gubitak sadržaja** računa se na temelju značajki koje CNN izdvaja iz trenutačne slike i slike sadržaja u određenim slojevima
   - **Gubitak stila** računa se između trenutačne slike i slike stila na domišljat način pomoću Gramovih matrica (više pojedinosti potražite u [primjeru bilježnice](StyleTransfer.ipynb))
* Kako bismo sliku učinili glađom i uklonili šum, uvodimo i **gubitak varijacije**, koji računa prosječnu udaljenost između susjednih piksela
* Glavna optimizacijska petlja prilagođava trenutačnu sliku metodom gradijentnog spusta (ili nekim drugim optimizacijskim algoritmom) kako bi se minimizirao ukupni gubitak, koji je ponderirani zbroj sva tri gubitka. 

## ✍️ Primjer: [Prijenos stila](StyleTransfer.ipynb)

## Suvremeni pristup: modeli za generiranje slika dostupni putem usluge

Danas se mnogi alati za generiranje i uređivanje slika temelje na difuzijskim modelima umjesto na GAN-ovima. Difuzijski model počinje od nasumičnog šuma i uklanja ga korak po korak, vodeći se tekstualnim upitom. Ako želite isprobati takav model dostupan putem usluge, neobavezni laboratorij [MAI image models](../X1-MAIVision/README.md) pokazuje kako generirati i uređivati slike. Za njega je potreban Azure račun, naplaćuje se svaka slika, a testiran je uživo na jednom modelu 2026-12-11. Ne zamjenjuje ovu lekciju: ovdje učite kako se generator i diskriminator treniraju jedan protiv drugoga.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Zaključak

U ovoj ste lekciji naučili o GAN-ovima i kako ih trenirati. Naučili ste i o posebnim izazovima s kojima se ova vrsta neuronske mreže može suočiti te o nekim strategijama za njihovo prevladavanje.

## 🚀 Izazov

Prođite kroz [bilježnicu za prijenos stila](StyleTransfer.ipynb) koristeći vlastite slike.

## Ponavljanje i samostalno učenje

Za referencu, više o GAN-ovima pročitajte u ovim izvorima:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), arhitektura GAN-a koja se *de facto* smatra relevantnom
* [Creating Generative Art using GANs on Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Zadatak

Ponovno pregledajte jednu od dviju bilježnica povezanih s ovom lekcijom i ponovno trenirajte GAN na vlastitim slikama. Što možete stvoriti?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->