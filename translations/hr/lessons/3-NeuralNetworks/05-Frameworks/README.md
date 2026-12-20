# Okviri neuronskih mreža

Kao što smo već naučili, da bismo mogli učinkovito trenirati neuronske mreže, moramo učiniti dvije stvari:

* Izvoditi operacije nad tenzorima, npr. množenje, zbrajanje i izračunavanje nekih funkcija kao što su sigmoid ili softmax
* Izračunati gradijente svih izraza kako bismo mogli provesti optimizaciju gradijentnim spustom

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Dok `numpy` biblioteka može obaviti prvi dio, potreban nam je mehanizam za izračun gradijenata. U [našem okviru](../04-OwnFramework/OwnFramework.ipynb) koji smo razvili u prethodnom odjeljku morali smo ručno programirati sve funkcije derivacija unutar `backward` metode, koja provodi povratno prostiranje. U idealnom slučaju, okvir bi nam trebao omogućiti izračun gradijenata *bilo kojeg izraza* koji možemo definirati.

Još jedna važna stvar jest mogućnost izvođenja izračuna na GPU-u ili drugim specijaliziranim računalnim jedinicama, kao što je [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Treniranje dubokih neuronskih mreža zahtijeva *mnogo* izračuna, a mogućnost paralelizacije tih izračuna na GPU-ovima vrlo je važna.

> ✅ **Paralelizirati** izračun znači istodobno izvoditi neovisne dijelove, primjerice na mnogim procesorskim jedinicama unutar GPU-a ili na više uređaja.

Dva široko korištena okvira neuronskih mreža su [TensorFlow](https://www.tensorflow.org/) i [PyTorch](https://pytorch.org/). Oba nude operacije nad tenzorima i automatsku diferencijaciju. [Keras](https://keras.io/keras_3/) nudi API-je više razine za izradu modela i treniranje; Keras 3 može koristiti TensorFlow, PyTorch ili JAX kao pozadinski okvir. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) nudi alate više razine za treniranje u PyTorchu.

API niže razine | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API više razine| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 može raditi i s PyTorchom ili JAX-om, pa ova tablica prikazuje uobičajeno povezivanje, a ne jedinu mogućnost.

**API-ji niže razine** u oba okvira omogućuju izradu takozvanih **računalnih grafova**. Taj graf definira kako izračunati izlaz (obično funkciju gubitka) za zadane ulazne parametre, a izračun se može obaviti na GPU-u ako je dostupan. Postoje funkcije za diferenciranje tog računalnog grafa i izračun gradijenata, koji se zatim mogu upotrijebiti za optimizaciju parametara modela.

**API-ji više razine** olakšavaju izradu i treniranje neuronskih mreža. Jednostavan model može biti niz slojeva, dok složeniji modeli mogu imati grane ili zajedničke slojeve. Keras nudi `fit` metodu; druge biblioteke mogu organizirati svoja sučelja za treniranje na drukčiji način.

API više razine omogućuje vam vrlo brzu izradu uobičajenih neuronskih mreža, bez brige o mnoštvu pojedinosti. Istodobno, API niže razine pruža mnogo veću kontrolu nad postupkom treniranja pa se često koristi u istraživanjima, kada radite s novim arhitekturama neuronskih mreža.

Važno je i razumjeti da možete istodobno koristiti oba API-ja. Primjerice, možete razviti vlastitu arhitekturu slojeva mreže pomoću API-ja niže razine, a zatim je upotrijebiti u većoj mreži izrađenoj i treniranoj API-jem više razine. Ili možete definirati mrežu pomoću API-ja više razine kao niz slojeva, a zatim provesti optimizaciju vlastitom petljom treniranja niže razine. Oba API-ja koriste iste temeljne koncepte i osmišljena su tako da dobro surađuju.

## Učenje

U ovom tečaju većinu sadržaja nudimo i za PyTorch i za TensorFlow. Možete odabrati željeni okvir i proći samo odgovarajuće bilježnice. Ako niste sigurni koji okvir odabrati, pročitajte rasprave na internetu o temi **PyTorch naspram TensorFlowa**. Možete pogledati i oba okvira kako biste ih bolje razumjeli.

Gdje god je moguće, radi jednostavnosti koristit ćemo API-je više razine. Međutim, vjerujemo da je važno razumjeti kako neuronske mreže funkcioniraju od samih osnova, stoga ćemo na početku raditi s API-jem niže razine i tenzorima. Ako pak želite brzo početi i ne želite trošiti mnogo vremena na učenje tih pojedinosti, možete ih preskočiti i prijeći izravno na bilježnice s API-jima više razine.

## ✍️ Vježbe: okviri

Nastavite učiti u sljedećim bilježnicama:

API niže razine | [Bilježnica za TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API više razine| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Nakon što usvojite okvire, ponovimo pojam prenaučenosti.

# Prenaučenost

Prenaučenost je iznimno važan pojam u strojnom učenju i vrlo je važno dobro ga razumjeti!

Razmotrimo sljedeći problem aproksimacije 5 točaka (prikazanih pomoću `x` na grafovima u nastavku):

![linearni](../../../../../translated_images/hr/overfit1.f24b71c6f652e59e.webp) | ![prenaučeni](../../../../../translated_images/hr/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Linearni model, 2 parametra** | **Nelinearni model, 7 parametara**
Pogreška na skupu za treniranje = 5,3 | Pogreška na skupu za treniranje = 0
Pogreška na validacijskom skupu = 5,1 | Pogreška na validacijskom skupu = 20

* Lijevo vidimo dobru aproksimaciju ravnom crtom. Budući da je broj parametara primjeren, model ispravno zahvaća obrazac raspodjele točaka.
* Desno je model previše moćan. Budući da imamo samo 5 točaka, a model 7 parametara, može se prilagoditi tako da prolazi kroz sve točke i pogrešku na skupu za treniranje svede na 0. Međutim, to modelu onemogućuje da razumije ispravan obrazac u podacima, pa je pogreška na validacijskom skupu vrlo velika.

Vrlo je važno pronaći pravu ravnotežu između složenosti modela (broja parametara) i broja primjera za treniranje.

## Zašto dolazi do prenaučenosti

  * Nedovoljno podataka za treniranje
  * Previše moćan model
  * Previše šuma u ulaznim podacima

## Kako prepoznati prenaučenost

Kao što možete vidjeti na gornjem grafu, prenaučenost se može prepoznati po vrlo maloj pogrešci na skupu za treniranje i velikoj pogrešci na validacijskom skupu. Tijekom treniranja obično ćemo vidjeti da se obje pogreške počinju smanjivati, a zatim u nekom trenutku pogreška na validacijskom skupu može prestati opadati i početi rasti. To je znak prenaučenosti i pokazatelj da bismo vjerojatno trebali zaustaviti treniranje u tom trenutku (ili barem spremiti snimku stanja modela).

![prenaučenost](../../../../../translated_images/hr/Overfitting.408ad91cd90b4371.webp)

## Kako spriječiti prenaučenost

Ako primijetite da dolazi do prenaučenosti, možete učiniti nešto od sljedećeg:

 * Povećati količinu podataka za treniranje
 * Smanjiti složenost modela
 * Primijeniti neku [tehniku regularizacije](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), kao što je [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), o kojem ćemo govoriti kasnije.

## Prenaučenost i kompromis pristranosti i varijance

Prenaučenost je zapravo poseban slučaj općenitijeg problema u statistici koji se naziva [kompromis pristranosti i varijance](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Ako razmotrimo moguće izvore pogreške u našem modelu, možemo uočiti dvije vrste pogrešaka:

* **Pogreške pristranosti** nastaju jer naš algoritam ne može ispravno obuhvatiti odnos između podataka za treniranje. Do njih može doći zato što naš model nije dovoljno moćan (**nedovoljno naučen**).
* **Pogreške varijance**, nastaju kada model aproksimira šum u ulaznim podacima umjesto smislenog odnosa (**prenaučen**).

U terminima pristranosti i varijance, model s velikom varijancom prilagođava se šumu u podacima za treniranje, pa se pogreška na skupu za treniranje može nastaviti smanjivati dok pogreška na validacijskom skupu počinje rasti. **Rano zaustavljanje** znači završiti treniranje kada se pogreška na validacijskom skupu prestane smanjivati. Regularizacija je još jedan način smanjenja prenaučenosti. Nijedna od tih metoda ne jamči da će se model dobro generalizirati.

## Zaključak

U ovoj ste lekciji naučili o razlikama između različitih API-ja dvaju najpopularnijih okvira za umjetnu inteligenciju, TensorFlowa i PyTorcha. Osim toga, naučili ste o vrlo važnoj temi: prenaučenosti.

## 🚀 Izazov

U priloženim bilježnicama na dnu ćete pronaći „zadatke”; prođite kroz bilježnice i riješite ih.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Ponavljanje i samostalno učenje

Istražite sljedeće teme:

- TensorFlow
- PyTorch
- Prenaučenost

Postavite si sljedeća pitanja:

- Koja je razlika između TensorFlowa i PyTorcha?
- Koja je razlika između prenaučenosti i nedovoljnog naučenog modela?

## [Zadatak](lab/README.md)

U ovoj vježbi trebate riješiti dva klasifikacijska problema pomoću potpuno povezanih mreža s jednim i više slojeva, koristeći PyTorch ili TensorFlow.

* [Upute](lab/README.md)
* [Bilježnica](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->