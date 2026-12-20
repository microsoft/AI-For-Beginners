# Avtoenkoderji

Pri učenju konvolucijskih nevronskih mrež (CNN) je ena od težav, da potrebujemo veliko označenih podatkov. Pri klasifikaciji slik moramo slike razvrstiti v različne razrede, kar zahteva ročno delo.

## [Preizkus pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Vendar bi morda za učenje ekstraktorjev značilk CNN želeli uporabiti surove (neoznačene) podatke, kar imenujemo **samonadzorovano učenje**. Namesto oznak bomo učne slike uporabili kot vhod in izhod omrežja. Glavna zamisel **avtoenkoderja** je, da imamo **omrežje kodirnika** ki vhodno sliko pretvori v nek **latentni prostor** (običajno je to le vektor manjše velikosti), nato pa **omrežje dekodirnika**, katerega cilj je rekonstruirati izvirno sliko.

> ✅ [avtoenkoder](https://wikipedia.org/wiki/Autoencoder) je »vrsta umetne nevronske mreže, ki se uporablja za učenje učinkovitih kodiranj neoznačenih podatkov«.

Ker avtoenkoder učimo tako, da zajame čim več informacij izvirne slike za čim natančnejšo rekonstrukcijo, omrežje poskuša najti najboljšo **vdelavo** vhodnih slik, ki zajame njihov pomen.

![Diagram avtoenkoderja](../../../../../translated_images/sl/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Slika iz [Kerasovega spletnega dnevnika](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scenariji uporabe avtoenkoderjev

Čeprav se rekonstrukcija izvirnih slik sama po sebi ne zdi uporabna, obstaja nekaj scenarijev, v katerih so avtoenkoderji posebej uporabni:

* **Zmanjšanje dimenzionalnosti slik za vizualizacijo** ali **učenje vdelav slik**. Avtoenkoderji običajno dajo boljše rezultate kot PCA, saj upoštevajo prostorsko naravo slik in hierarhične značilke.
* **Odstranjevanje šuma**, tj. odstranjevanje šuma s slike. Ker šum vsebuje veliko neuporabnih informacij, ga avtoenkoder ne more v celoti predstaviti v razmeroma majhnem latentnem prostoru, zato zajame le pomembne dele slike. Pri učenju modelov za odstranjevanje šuma začnemo z izvirnimi slikami, kot vhod v avtoenkoder pa uporabimo slike z umetno dodanim šumom.
* **Superločljivost**, povečanje ločljivosti slike. Začnemo s slikami visoke ločljivosti, za vhod v avtoenkoder pa uporabimo sliko z nižjo ločljivostjo.
* **Generativni modeli**. Ko avtoenkoder naučimo, lahko njegov dekodirni del uporabimo za ustvarjanje novih objektov na podlagi naključnih latentnih vektorjev.

## Variacijski avtoenkoderji (VAE)

Tradicionalni avtoenkoderji na nek način zmanjšajo dimenzionalnost vhodnih podatkov in določijo pomembne značilnosti vhodnih slik. Vendar latentni vektorji pogosto nimajo jasnega pomena. Z drugimi besedami, če za primer vzamemo zbirko podatkov MNIST, ni preprosto ugotoviti, katere števke ustrezajo različnim latentnim vektorjem, saj bližnji latentni vektorji ne ustrezajo nujno istim števkam.

Po drugi strani pa je za učenje *generativnih* modelov bolje, da latentni prostor nekoliko razumemo. Ta zamisel nas pripelje do **variacijskega avtoenkoderja** (VAE).

VAE je avtoenkoder, ki se nauči napovedovati *statistično porazdelitev* latentnih parametrov, tako imenovano **latentno porazdelitev**. Latentni vektorji so lahko na primer normalno porazdeljeni s srednjo vrednostjo z<sub>srednja vrednost</sub> in standardnim odklonom z<sub>sigma</sub> (pri čemer sta srednja vrednost in standardni odklon vektorja neke dimenzionalnosti d). Kodirnik v VAE se nauči napovedovati te parametre, nato pa dekodirnik iz te porazdelitve vzame naključni vektor in rekonstruira objekt.

Povzemimo:

 * Iz vhodnega vektorja napovemo `z_mean` in `z_log_sigma` (namesto napovedovanja samega standardnega odklona napovemo njegov logaritem)
 * Vzamemo vzorec vektorja `sample` iz porazdelitve N(z<sub>srednja vrednost</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekodirnik poskuša dekodirati izvirno sliko z uporabo `sample` kot vhodnega vektorja

 <img src="../../../../../translated_images/sl/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Slika iz [te objave v spletnem dnevniku](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) avtorja Isaaka Dykemana

Variacijski avtoenkoderji uporabljajo kompleksno funkcijo izgube, ki je sestavljena iz dveh delov:

* **Izguba rekonstrukcije** je funkcija izgube, ki kaže, kako blizu je rekonstruirana slika ciljni (lahko je to povprečna kvadratna napaka oziroma MSE). Gre za isto funkcijo izgube kot pri običajnih avtoenkoderjih.
* **Izguba KL**, ki zagotavlja, da porazdelitve latentnih spremenljivk ostanejo blizu normalni porazdelitvi. Temelji na pojmu [divergence Kullback–Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — metriki za ocenjevanje podobnosti dveh statističnih porazdelitev.

Pomembna prednost VAE je, da omogočajo razmeroma preprosto ustvarjanje novih slik, saj vemo, iz katere porazdelitve vzorčiti latentne vektorje. Če na primer učimo VAE z 2D latentnim vektorjem na zbirki MNIST, lahko nato spreminjamo komponente latentnega vektorja in tako dobimo različne števke:

<img alt="vaemnist" src="../../../../../translated_images/sl/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Slika: [Dmitry Soshnikov](http://soshnikov.com)

Opazujte, kako se slike zlivajo druga v drugo, ko začnemo latentne vektorje jemati iz različnih delov prostora latentnih parametrov. Ta prostor lahko tudi vizualiziramo v 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/sl/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Slika: [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Vaje: avtoenkoderji

Več o avtoenkoderjih lahko izveste v teh ustreznih zvezkih:

* [Avtoenkoderji v TensorFlow](AutoencodersTF.ipynb)
* [Avtoenkoderji v PyTorch](AutoEncodersPyTorch.ipynb)

Razdelek o VAE v zvezku za TensorFlow uporablja zastarele API-je za način grafa in ni združljiv s Keras 3. Za aktualno izvedbo uporabite [primer VAE za Keras](https://keras.io/examples/generative/vae/).

## Lastnosti avtoenkoderjev

* **Specifični za podatke** — dobro delujejo le z vrsto slik, na kateri so bili naučeni. Če na primer omrežje za superločljivost učimo na slikah rož, na portretih ne bo delovalo dobro. Omrežje namreč lahko ustvari sliko z višjo ločljivostjo tako, da uporabi drobne podrobnosti iz značilk, naučenih na učni zbirki podatkov.
* **Z izgubami** — rekonstruirana slika ni enaka izvirni. Naravo izgube določa *funkcija izgube* uporabljena med učenjem
* Delujejo na **neoznačenih podatkih**

## [Preizkus po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Zaključek

V tej lekciji ste spoznali različne vrste avtoenkoderjev, ki so na voljo raziskovalcem umetne inteligence. Naučili ste se, kako jih zgraditi in uporabiti za rekonstrukcijo slik. Spoznali ste tudi VAE in njegovo uporabo za ustvarjanje novih slik.

## 🚀 Izziv

V tej lekciji ste spoznali uporabo avtoenkoderjev za slike. Uporabiti pa jih je mogoče tudi za glasbo! Oglejte si projekt Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) ki uporablja avtoenkoderje za učenje rekonstrukcije glasbe. Izvedite nekaj [poskusov](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) s to knjižnico in preverite, kaj lahko ustvarite.

## [Preizkus po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ponovitev in samostojno učenje

Za več informacij o avtoenkoderjih preberite naslednje vire:

* [Izdelava avtoenkoderjev v Kerasu](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Objava v spletnem dnevniku NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Pojasnilo variacijskih avtoenkoderjev](https://kvfrans.com/variational-autoencoders-explained/)
* [Pogojni variacijski avtoenkoderji](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Naloga

Na koncu [tega zvezka za TensorFlow](AutoencodersTF.ipynb)boste našli »nalogo« — uporabite jo kot svojo domačo nalogo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->