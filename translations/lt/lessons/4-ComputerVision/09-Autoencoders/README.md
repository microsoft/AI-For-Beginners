# Autokodavimo įrenginiai

Mokant CNN, viena iš problemų yra ta, kad mums reikia daug pažymėtų duomenų. Klasifikuojant vaizdus, juos reikia suskirstyti į skirtingas klases, o tai reikalauja rankinio darbo.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Tačiau galbūt norėsime mokymui naudoti neapdorotus (nepažymėtus) duomenis CNN požymių išskyrikliams mokyti. Tai vadinama **savivaldžiuoju mokymusi**. Vietoj žymų mokymo vaizdus naudosime ir kaip tinklo įvestį, ir kaip išvestį. Pagrindinė **autokodavimo įrenginio** idėja yra ta, kad turėsime **koduotuvo tinklą** kuris įvesties vaizdą paverčia tam tikra **latentine erdve** (paprastai tai tiesiog mažesnio matmens vektorius), o tada **dekoderio tinklas**, siekia atkurti pradinį vaizdą.

> ✅ [Autokodavimo įrenginys](https://wikipedia.org/wiki/Autoencoder) yra „dirbtinio neuroninio tinklo tipas, naudojamas išmokti efektyviai koduoti nepažymėtus duomenis“.

Kadangi autokodavimo įrenginį mokome užfiksuoti kuo daugiau pradinio vaizdo informacijos, kad jį būtų galima tiksliai atkurti, tinklas bando rasti geriausią **įterptinį atvaizdavimą** įvesties vaizdams, kad užfiksuotų jų prasmę.

![Autokodavimo įrenginio schema](../../../../../translated_images/lt/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Vaizdas iš [„Keras“ tinklaraščio](https://blog.keras.io/building-autoencoders-in-keras.html)

## Autokodavimo įrenginių naudojimo atvejai

Nors pradinių vaizdų atkūrimas pats savaime neatrodo naudingas, yra keletas atvejų, kai autokodavimo įrenginiai ypač praverčia:

* **Vaizdų matmens mažinimas, kad juos būtų galima vizualizuoti** arba **vaizdų įterptinių atvaizdavimų mokymas**. Paprastai autokodavimo įrenginiai duoda geresnių rezultatų nei PCA, nes atsižvelgia į vaizdų erdvinę struktūrą ir hierarchinius požymius.
* **Triukšmo šalinimas**, t. y. triukšmo pašalinimas iš vaizdo. Kadangi triukšme yra daug nenaudingos informacijos, autokodavimo įrenginys negali jos visos sutalpinti į palyginti mažą latentinę erdvę, todėl užfiksuoja tik svarbią vaizdo dalį. Mokydami triukšmo šalinimo modelius, pradedame nuo pradinių vaizdų ir autokodavimo įrenginiui kaip įvestį naudojame vaizdus su dirbtinai pridėtu triukšmu.
* **Raiškos didinimas**, vaizdo raiškos didinimas. Pradedame nuo didelės raiškos vaizdų, o autokodavimo įrenginiui kaip įvestį pateikiame mažesnės raiškos vaizdą.
* **Generatyvieji modeliai**. Išmokius autokodavimo įrenginį, dekoderio dalį galima naudoti naujiems objektams kurti, pradedant nuo atsitiktinių latentinių vektorių.

## Variaciniai autokodavimo įrenginiai (VAE)

Tradiciniai autokodavimo įrenginiai vienaip ar kitaip sumažina įvesties duomenų matmenį, išskirdami svarbius įvesties vaizdų požymius. Tačiau latentiniai vektoriai dažnai neturi aiškios prasmės. Kitaip tariant, paėmus MNIST duomenų rinkinį kaip pavyzdį, nustatyti, kurie skaitmenys atitinka skirtingus latentinius vektorius, nėra paprasta, nes artimi latentiniai vektoriai nebūtinai atitinka tuos pačius skaitmenis.

Kita vertus, norint mokyti *generatyviuosius* modelius, geriau suprasti latentinę erdvę. Ši idėja veda prie **variacinio autokodavimo įrenginio** (VAE).

VAE yra autokodavimo įrenginys, kuris išmoksta nuspėti latentinių parametrų *statistinį skirstinį* vadinamąjį **latentinį skirstinį**. Pavyzdžiui, galime norėti, kad latentiniai vektoriai būtų pasiskirstę pagal normalųjį skirstinį, kurio vidurkis z<sub>vidurkis</sub> ir standartinis nuokrypis z<sub>sigma</sub> (ir vidurkis, ir standartinis nuokrypis yra tam tikro matmens d vektoriai). VAE koduotuvas išmoksta nuspėti šiuos parametrus, o tada dekoderis paima atsitiktinį vektorių iš šio skirstinio ir atkuria objektą.

Apibendrinant:

 * Iš įvesties vektoriaus nuspėjame `z_mean` ir `z_log_sigma` (užuot tiesiogiai nuspėję standartinį nuokrypį, nuspėjame jo logaritmą)
 * Imame vektorių `sample` iš skirstinio N(z<sub>vidurkis</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekoderis bando iškoduoti pradinį vaizdą, naudodamas `sample` kaip įvesties vektorių

 <img src="../../../../../translated_images/lt/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Vaizdas iš [šio tinklaraščio įrašo](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) autorius Isaakas Dykemanas

Variacinių autokodavimo įrenginių nuostolių funkcija yra sudėtinga ir susideda iš dviejų dalių:

* **Atkūrimo nuostolis** yra nuostolių funkcija, parodanti, kiek atkurtas vaizdas panašus į tikslinį (tai gali būti vidutinė kvadratinė paklaida, arba MSE). Tai ta pati nuostolių funkcija kaip ir įprastuose autokodavimo įrenginiuose.
* **KL nuostolis**, užtikrina, kad latentinių kintamųjų skirstiniai išliktų artimi normaliajam skirstiniui. Jis pagrįstas sąvoka [Kullbacko ir Leiblerio divergencija](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) – matu, leidžiančiu įvertinti, kiek panašūs du statistiniai skirstiniai.

Vienas svarbus VAE pranašumas yra tas, kad jie leidžia gana lengvai generuoti naujus vaizdus, nes žinome, iš kurio skirstinio imti latentinius vektorius. Pavyzdžiui, jei išmokysime VAE su 2D latentiniu vektoriumi naudodami MNIST, galėsime keisti latentinio vektoriaus komponentes ir gauti skirtingus skaitmenis:

<img alt="vaemnist" src="../../../../../translated_images/lt/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Vaizdas: [Dmitrijus Sošnikovas](http://soshnikov.com)

Atkreipkite dėmesį, kaip vaizdai susilieja vienas su kitu, kai latentinius vektorius imame iš skirtingų latentinių parametrų erdvės sričių. Šią erdvę taip pat galime vizualizuoti 2D formatu:

<img alt="vaemnist cluster" src="../../../../../translated_images/lt/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Vaizdas: [Dmitrijus Sošnikovas](http://soshnikov.com)

## ✍️ Užduotys: autokodavimo įrenginiai

Daugiau apie autokodavimo įrenginius sužinosite šiose atitinkamose užrašų knygelėse:

* [Autokodavimo įrenginiai su TensorFlow](AutoencodersTF.ipynb)
* [Autokodavimo įrenginiai su PyTorch](AutoEncodersPyTorch.ipynb)

„TensorFlow“ užrašų knygelės VAE skyriuje naudojamos pasenusios grafų režimo API, kurios nesuderinamos su Keras 3. Dabartinį įgyvendinimą rasite čia: [Keras VAE pavyzdys](https://keras.io/examples/generative/vae/).

## Autokodavimo įrenginių savybės

* **Priklauso nuo duomenų** – jie gerai veikia tik su tokio tipo vaizdais, su kuriais buvo mokyti. Pavyzdžiui, jei raiškos didinimo tinklą mokysime naudodami gėles, jis neveiks gerai su portretais. Taip yra todėl, kad tinklas gali sukurti didesnės raiškos vaizdą, pasitelkdamas iš mokymo duomenų rinkinio išmoktų požymių smulkias detales.
* **Nuostolingi** – atkurtas vaizdas nėra toks pat kaip pradinis. Nuostolių pobūdį apibrėžia mokymo metu naudota *nuostolių funkcija* naudojama mokymo metu
* Veikia su **nepažymėtais duomenimis**

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Išvados

Šioje pamokoje susipažinote su įvairiais dirbtinio intelekto specialistams prieinamais autokodavimo įrenginių tipais. Išmokote juos kurti ir naudoti vaizdams atkurti. Taip pat susipažinote su VAE ir sužinojote, kaip jį naudoti naujiems vaizdams generuoti.

## 🚀 Iššūkis

Šioje pamokoje sužinojote, kaip naudoti autokodavimo įrenginius vaizdams apdoroti. Tačiau juos galima naudoti ir muzikai! Peržiūrėkite „Magenta“ projekto [MusicVAE](https://magenta.tensorflow.org/music-vae) projektą, kuriame autokodavimo įrenginiais mokomasi atkurti muziką. Atlikite keletą [eksperimentų](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) su šia biblioteka ir sužinokite, ką galite sukurti.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Apžvalga ir savarankiškas mokymasis

Daugiau informacijos apie autokodavimo įrenginius rasite šiuose šaltiniuose:

* [Autokodavimo įrenginių kūrimas naudojant Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Tinklaraščio įrašas svetainėje „NeuroHive“](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variaciniai autokodavimo įrenginiai – paaiškinimas](https://kvfrans.com/variational-autoencoders-explained/)
* [Sąlyginiai variaciniai autokodavimo įrenginiai](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Užduotis

Pabaigoje [šios užrašų knygelės, kurioje naudojama TensorFlow](AutoencodersTF.ipynb)rasite „užduotį“ – atlikite ją kaip namų darbą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->