# Autokodeerijad

CNN-ide treenimisel on üks probleem see, et vajame palju märgendatud andmeid. Piltide klassifitseerimisel peame pildid eri klassidesse jaotama, mis nõuab käsitsi tööd.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Siiski võime soovida kasutada töötlemata (märgendamata) andmeid CNN-i tunnuste eraldajate treenimiseks. Seda nimetatakse **eneseseirega õppimiseks**. Siltide asemel kasutame treeningpilte nii võrgu sisendi kui ka väljundina. Põhiidee, millel põhineb **autokodeerija** seisneb selles, et meil on **kodeerija võrk** mis teisendab sisendpildi mingiks **latentseks ruumiks** (tavaliselt on see lihtsalt väiksema mõõtmega vektor), millele järgneb **dekooderi võrk**, mille eesmärk on algne pilt rekonstrueerida.

> ✅ [autokodeerija](https://wikipedia.org/wiki/Autoencoder) on „tehisnärvivõrgu tüüp, mida kasutatakse märgendamata andmete tõhusate kodeeringute õppimiseks.”

Kuna treenime autokodeerijat, et see talletaks algsest pildist võimalikult palju teavet ja suudaks selle täpselt rekonstrueerida, püüab võrk leida sisendpiltide parima **vektorrepresentatsiooni** piltide tähenduse tabamiseks.

![Autokodeerija diagramm](../../../../../translated_images/et/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Pilt allikast [Keras blogi](https://blog.keras.io/building-autoencoders-in-keras.html)

## Autokodeerijate kasutusvaldkonnad

Kuigi algsete piltide rekonstrueerimine ei pruugi iseenesest kasulik tunduda, on mitu valdkonda, kus autokodeerijad on eriti kasulikud:

* **Piltide mõõtmete vähendamine visualiseerimiseks** või **piltide vektorrepresentatsioonide õppimiseks**. Tavaliselt annavad autokodeerijad PCA-st paremaid tulemusi, sest võtavad arvesse piltide ruumilist olemust ja hierarhilisi tunnuseid.
* **Müra eemaldamine**, st pildilt müra eemaldamine. Kuna müra sisaldab palju kasutut teavet, ei suuda autokodeerija seda kõike suhteliselt väikesesse latentsesse ruumi mahutada ning talletab seetõttu ainult pildi olulise osa. Müra eemaldaja treenimiseks alustame algsetest piltidest ja kasutame autokodeerija sisendina kunstlikult müraga täiendatud pilte.
* **Ülieraldusvõime**, pildi eraldusvõime suurendamine. Alustame suure eraldusvõimega piltidest ja kasutame autokodeerija sisendina väiksema eraldusvõimega pilti.
* **Generatiivsed mudelid**. Kui oleme autokodeerija treeninud, saab dekooderi osa kasutada uute objektide loomiseks juhuslikest latentsetest vektoritest lähtudes.

## Variatsioonilised autokodeerijad (VAE)

Traditsioonilised autokodeerijad vähendavad mingil viisil sisendandmete mõõtmeid, selgitades välja sisendpiltide olulised tunnused. Latentsed vektorid ei pruugi aga sageli kuigi mõistlikud olla. Teisisõnu, kui võtta näiteks MNIST-i andmestik, pole lihtne aru saada, millised numbrid vastavad eri latentsetele vektoritele, sest lähestikku asuvad latentsed vektorid ei pruugi vastata samadele numbritele.

Seevastu generatiivsete *generatiivsete* mudelite treenimiseks on parem latentset ruumi mõista. See idee viib meid **variatsioonilise autokodeerijani** (VAE).

VAE on autokodeerija, mis õpib ennustama latentsete parameetrite *statistilist jaotust* ehk niinimetatud **latentset jaotust**. Näiteks võime soovida, et latentsed vektorid oleksid normaaljaotusega, mille keskväärtus on z<sub>keskväärtus</sub> ja standardhälve z<sub>sigma</sub> (nii keskväärtus kui ka standardhälve on d-mõõtmelised vektorid). VAE kodeerija õpib neid parameetreid ennustama ning seejärel võtab dekooder sellest jaotusest juhusliku vektori, et objekt rekonstrueerida.

Kokkuvõtteks:

 * Sisendvektori põhjal ennustame `z_mean` ja `z_log_sigma` (selle asemel et ennustada standardhälvet ennast, ennustame selle logaritmi)
 * Valime vektori `sample` jaotusest N(z<sub>keskväärtus</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekooder püüab algse pildi dekodeerida, kasutades `sample` sisendvektorina

 <img src="../../../../../translated_images/et/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Pilt allikast [sellest blogipostitusest](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) autor Isaak Dykeman

Variatsiooniliste autokodeerijate kadufunktsioon koosneb kahest osast:

* **Rekonstruktsioonikadu** on kadufunktsioon, mis näitab, kui sarnane on rekonstrueeritud pilt sihtpildiga (selleks võib olla keskmine ruutviga ehk MSE). See on sama kadufunktsioon, mida kasutatakse tavalistes autokodeerijates.
* **KL-kadu**, mis tagab, et latentsete muutujate jaotused püsiksid normaaljaotuse lähedal. See põhineb mõistel [Kullbacki-Leibleri divergents](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — mõõdikul, millega hinnatakse kahe statistilise jaotuse sarnasust.

VAE-de üks oluline eelis on see, et nende abil saab suhteliselt hõlpsalt uusi pilte luua, kuna teame, millisest jaotusest latentseid vektoreid võtta. Näiteks kui treenime MNIST-il kahemõõtmelise latentse vektoriga VAE, saame seejärel muuta latentse vektori komponente, et saada erinevaid numbreid:

<img alt="vaemnist" src="../../../../../translated_images/et/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

Pane tähele, kuidas pildid sulanduvad üksteiseks, kui võtame latentse parameetrite ruumi eri osadest latentseid vektoreid. Saame seda ruumi ka kahemõõtmeliselt visualiseerida:

<img alt="vaemnist cluster" src="../../../../../translated_images/et/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Harjutused: autokodeerijad

Tutvu autokodeerijatega lähemalt järgmistes märkmikes:

* [Autokodeerijad TensorFlow's](AutoencodersTF.ipynb)
* [Autokodeerijad PyTorchis](AutoEncodersPyTorch.ipynb)

TensorFlow märkmiku VAE-osas kasutatakse pärandatud graafirežiimi API-sid, mis ei ühildu Keras 3-ga. Uuemaks teostuseks kasuta [Kerase VAE näidet](https://keras.io/examples/generative/vae/).

## Autokodeerijate omadused

* **Andmepõhised** — need töötavad hästi ainult seda tüüpi piltidega, mille peal neid treeniti. Näiteks kui treenime lillepiltidel ülieraldusvõrgu, ei tööta see portreedel hästi. Seda seetõttu, et võrk saab pildi eraldusvõimet suurendada, võttes peened detailid treeningandmestikust õpitud tunnustest.
* **Kadudega** — rekonstrueeritud pilt ei ole algse pildiga identne. Kao olemuse määrab treeningu ajal kasutatav *kadufunktsioon* kasutatud
* Töötavad **märgendamata andmetega**

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Kokkuvõte

Selles õppetunnis õppisid tundma tehisintellekti uurijatele saadaolevaid eri tüüpi autokodeerijaid. Õppisid neid looma ja piltide rekonstrueerimiseks kasutama. Samuti õppisid tundma VAE-d ja seda, kuidas selle abil uusi pilte luua.

## 🚀 Väljakutse

Selles õppetunnis õppisid autokodeerijaid piltidega kasutama. Neid saab kasutada ka muusika jaoks! Tutvu Magenta projekti [MusicVAE](https://magenta.tensorflow.org/music-vae) projektiga, mis kasutab autokodeerijaid muusika rekonstrueerimise õppimiseks. Tee mõned [katsed](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) selle teegiga ja vaata, mida saad luua.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Kordamine ja iseseisev õpe

Lisateavet autokodeerijate kohta leiad järgmistest materjalidest:

* [Autokodeerijate loomine Kerasis](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogipostitus NeuroHive'is](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variatsioonilised autokodeerijad selgitatuna](https://kvfrans.com/variational-autoencoders-explained/)
* [Tingimuslikud variatsioonilised autokodeerijad](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Ülesanne

Jaotise lõpus [selles TensorFlow märkmikus](AutoencodersTF.ipynb)leiad ülesande — kasuta seda oma kodutööna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->