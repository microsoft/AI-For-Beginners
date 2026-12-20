# Autoenkoderi

Pri treniranju CNN-ova jedan je od problema to što nam treba mnogo označenih podataka. U slučaju klasifikacije slika, slike moramo razvrstati u različite klase, što zahtijeva ručni rad.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Međutim, možda bismo za treniranje ekstraktora značajki CNN-a željeli koristiti neobrađene (neoznačene) podatke, što se naziva **samonadziranim učenjem**. Umjesto oznaka, koristit ćemo slike za treniranje kao ulaz i izlaz mreže. Glavna je ideja **autoenkodera** da imamo **mrežu kodera** koja pretvara ulaznu sliku u neki **latentni prostor** (obično je to samo vektor manje dimenzije), a zatim **mreža dekodera**, čiji je cilj rekonstruirati izvornu sliku.

> ✅ Jedan [autoenkoder](https://wikipedia.org/wiki/Autoencoder) je „vrsta umjetne neuronske mreže koja se koristi za učenje učinkovitih kodiranja neoznačenih podataka.”

Budući da autoenkoder treniramo tako da obuhvati što više informacija iz izvorne slike radi njezine točne rekonstrukcije, mreža pokušava pronaći najbolju **ugradnju** ulaznih slika kako bi obuhvatila njihovo značenje.

![Dijagram autoenkodera](../../../../../translated_images/hr/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Slika preuzeta s [Kerasova bloga](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scenariji za upotrebu autoenkodera

Iako se rekonstrukcija izvornih slika sama po sebi ne čini korisnom, postoji nekoliko scenarija u kojima su autoenkoderi osobito korisni:

* **Smanjenje dimenzionalnosti slika radi vizualizacije** ili **treniranja ugradnji slika**. Autoenkoderi obično daju bolje rezultate od PCA-a jer uzimaju u obzir prostornu prirodu slika i hijerarhijske značajke.
* **Uklanjanje šuma**, odnosno uklanjanje šuma sa slike. Budući da šum sadrži mnogo beskorisnih informacija, autoenkoder ga ne može u cijelosti prikazati u relativno malom latentnom prostoru te zato obuhvaća samo važne dijelove slike. Pri treniranju modela za uklanjanje šuma počinjemo s izvornim slikama, a kao ulaz autoenkodera koristimo slike kojima je umjetno dodan šum.
* **Povećanje razlučivosti**, odnosno povećanje razlučivosti slike. Počinjemo sa slikama visoke razlučivosti, a kao ulaz autoenkodera koristimo sliku niže razlučivosti.
* **Generativni modeli**. Nakon treniranja autoenkodera, dio dekodera može se koristiti za stvaranje novih objekata počevši od nasumičnih latentnih vektora.

## Varijacijski autoenkoderi (VAE)

Tradicionalni autoenkoderi na neki način smanjuju dimenzionalnost ulaznih podataka i određuju važne značajke ulaznih slika. Međutim, latentni vektori često nemaju mnogo smisla. Drugim riječima, uzmemo li kao primjer skup podataka MNIST, nije lako utvrditi koje znamenke odgovaraju različitim latentnim vektorima jer bliski latentni vektori ne moraju nužno odgovarati istim znamenkama.

S druge strane, za treniranje *generativnih* modela bolje je razumjeti latentni prostor. Ta nas ideja vodi do **varijacijskog autoenkodera** (VAE-a).

VAE je autoenkoder koji uči predviđati *statističku distribuciju* latentnih parametara, takozvanu **latentnu distribuciju**. Na primjer, možda želimo da latentni vektori imaju normalnu distribuciju sa srednjom vrijednošću z<sub>mean</sub> i standardnom devijacijom z<sub>sigma</sub> (pri čemu su srednja vrijednost i standardna devijacija vektori neke dimenzije d). Koder u VAE-u uči predviđati te parametre, a zatim dekoder uzima nasumični vektor iz te distribucije kako bi rekonstruirao objekt.

Ukratko:

 * Iz ulaznog vektora predviđamo `z_mean` i `z_log_sigma` (umjesto da predviđamo samu standardnu devijaciju, predviđamo njezin logaritam)
 * Uzorčimo vektor `sample` iz distribucije N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekoder pokušava dekodirati izvornu sliku koristeći `sample` kao ulazni vektor

 <img src="../../../../../translated_images/hr/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Slika preuzeta iz [ovog bloga](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) autora Isaaka Dykemana

Varijacijski autoenkoderi koriste složenu funkciju gubitka koja se sastoji od dva dijela:

* **Gubitak rekonstrukcije** funkcija je gubitka koja pokazuje koliko je rekonstruirana slika slična ciljnoj (može biti srednja kvadratna pogreška (Mean Squared Error, MSE)). To je ista funkcija gubitka kao i kod običnih autoenkodera.
* **KL gubitak**, koji osigurava da distribucije latentnih varijabli ostanu bliske normalnoj distribuciji. Temelji se na pojmu [Kullback-Leiblerove divergencije](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — mjere za procjenu sličnosti dviju statističkih distribucija.

Jedna je važna prednost VAE-ova to što nam omogućuju relativno jednostavno generiranje novih slika jer znamo iz koje distribucije uzorkovati latentne vektore. Na primjer, ako treniramo VAE s 2D latentnim vektorom na skupu podataka MNIST, možemo mijenjati komponente latentnog vektora kako bismo dobili različite znamenke:

<img alt="vaemnist" src="../../../../../translated_images/hr/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Slika autora [Dmitrija Soshnikova](http://soshnikov.com)

Uočite kako se slike stapaju jedna s drugom dok uzimamo latentne vektore iz različitih dijelova prostora latentnih parametara. Taj prostor možemo i vizualizirati u 2D-u:

<img alt="vaemnist cluster" src="../../../../../translated_images/hr/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Slika autora [Dmitrija Soshnikova](http://soshnikov.com)

## ✍️ Vježbe: autoenkoderi

Saznajte više o autoenkoderima u ovim pripadajućim bilježnicama:

* [Autoenkoderi u TensorFlowu](AutoencodersTF.ipynb)
* [Autoenkoderi u PyTorchu](AutoEncodersPyTorch.ipynb)

Odjeljak o VAE-u u bilježnici za TensorFlow koristi zastarjele API-je grafičkog načina rada i nije kompatibilan s Kerasom 3. Za aktualnu implementaciju upotrijebite [primjer VAE-a za Keras](https://keras.io/examples/generative/vae/).

## Svojstva autoenkodera

* **Specifični za podatke** — dobro funkcioniraju samo s vrstom slika na kojoj su trenirani. Na primjer, ako mrežu za povećanje razlučivosti treniramo na slikama cvijeća, neće dobro raditi na portretima. Razlog je to što mreža može povećati razlučivost slike koristeći fine detalje iz značajki naučenih na skupu podataka za treniranje.
* **S gubitkom informacija** — rekonstruirana slika nije jednaka izvornoj slici. Priroda gubitka određena je *funkcijom gubitka* korištenom tijekom treniranja
* Rade s **neoznačenim podacima**

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Zaključak

U ovoj ste lekciji saznali o raznim vrstama autoenkodera dostupnih stručnjacima za umjetnu inteligenciju. Naučili ste kako ih izraditi i koristiti za rekonstrukciju slika. Saznali ste i o VAE-u te kako ga koristiti za generiranje novih slika.

## 🚀 Izazov

U ovoj ste lekciji naučili o upotrebi autoenkodera za slike. No mogu se koristiti i za glazbu! Pogledajte projekt Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) koji koristi autoenkodere za učenje rekonstrukcije glazbe. Provedite nekoliko [eksperimenata](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) s ovom bibliotekom da biste vidjeli što možete stvoriti.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ponavljanje i samostalno učenje

Za referencu, pročitajte više o autoenkoderima u ovim izvorima:

* [Izrada autoenkodera u Kerasu](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Objava na blogu NeuroHivea](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Objašnjenje varijacijskih autoenkodera](https://kvfrans.com/variational-autoencoders-explained/)
* [Uvjetni varijacijski autoenkoderi](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Zadatak

Na kraju [ove bilježnice s TensorFlowom](AutoencodersTF.ipynb)pronaći ćete „zadatak” — iskoristite ga kao svoj zadatak.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->