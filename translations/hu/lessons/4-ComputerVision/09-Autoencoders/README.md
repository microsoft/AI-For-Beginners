# Autoenkóderek

A CNN-ek betanításakor az egyik probléma, hogy sok címkézett adatra van szükségünk. Képosztályozás esetén a képeket különböző osztályokba kell sorolnunk, ami manuális munkát igényel.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Azonban előfordulhat, hogy nyers (címkézetlen) adatokat szeretnénk használni a CNN-ek jellemzőkinyerőinek betanításához; ezt **önfelügyelt tanulásnak**. A címkék helyett a betanító képeket használjuk a hálózat bemeneteként és kimeneteként is. Az **autoenkóder** alapötlete, hogy van egy **kódoló hálózatunk** amely a bemeneti képet egy **látens térbe** (alakítja, amely általában egy kisebb méretű vektor), majd a **dekódoló hálózat**, feladata az eredeti kép rekonstruálása.

> ✅ Az [autoenkóder](https://wikipedia.org/wiki/Autoencoder) „a címkézetlen adatok hatékony kódolásának megtanulására használt mesterséges neurális hálózatok egy típusa.”

Mivel az autoenkódert arra tanítjuk, hogy a pontos rekonstrukció érdekében az eredeti kép információiból a lehető legtöbbet ragadja meg, a hálózat megpróbálja megtalálni a bemeneti képek legjobb **beágyazását** a jelentésük megragadásához.

![Autoenkóder diagramja](../../../../../translated_images/hu/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> A kép forrása: [Keras blog](https://blog.keras.io/building-autoencoders-in-keras.html)

## Az autoenkóderek felhasználási területei

Bár az eredeti képek rekonstruálása önmagában nem tűnik hasznosnak, az autoenkóderek néhány esetben különösen hasznosak:

* **A képek dimenziószámának csökkentése vizualizációhoz** vagy **képi beágyazások tanításához**. Az autoenkóderek általában jobb eredményt adnak, mint a PCA, mert figyelembe veszik a képek térbeli jellegét és a hierarchikus jellemzőket.
* **Zajcsökkentés**, vagyis a zaj eltávolítása a képből. Mivel a zaj sok haszontalan információt hordoz, az autoenkóder nem tudja mindet egy viszonylag kis látens térbe illeszteni, ezért csak a kép fontos részét ragadja meg. Zajszűrők tanításakor eredeti képekkel kezdünk, és mesterségesen zajossá tett képeket használunk az autoenkóder bemeneteként.
* **Szuperfelbontás**, a képfelbontás növelése. Nagy felbontású képekkel kezdünk, és az autoenkóder bemeneteként kisebb felbontású képet használunk.
* **Generatív modellek**. Az autoenkóder betanítása után a dekódolórész véletlenszerű látens vektorokból kiindulva új objektumok létrehozására használható.

## Variációs autoenkóderek (VAE)

A hagyományos autoenkóderek valahogyan csökkentik a bemeneti adatok dimenziószámát, és meghatározzák a bemeneti képek fontos jellemzőit. A látens vektoroknak azonban gyakran nincs sok értelmük. Más szóval, ha példaként az MNIST-adatkészletet vesszük, nem könnyű megállapítani, hogy mely számjegyek felelnek meg a különböző látens vektoroknak, mert a közeli látens vektorok nem feltétlenül ugyanazoknak a számjegyeknek felelnek meg.

Másfelől a *generatív* modellek betanításához hasznos, ha valamennyire értjük a látens teret. Ez az elképzelés vezet el a **variációs autoenkóderhez** ((VAE).).

A VAE olyan autoenkóder, amely megtanulja megjósolni a látens paraméterek *statisztikai eloszlását* — az úgynevezett **látens eloszlást**. Például azt szeretnénk, hogy a látens vektorok normális eloszlást kövessenek egy z<sub>átlaggal</sub> és egy z<sub>szórással</sub> ((az átlag és a szórás is egy d dimenziójú vektor).)A VAE kódolója megtanulja megjósolni ezeket a paramétereket, majd a dekóder egy véletlenszerű vektort vesz ebből az eloszlásból az objektum rekonstruálásához.

Összefoglalva:

 * A bemeneti vektorból megjósoljuk `z_mean` és `z_log_sigma` (a szórás helyett annak logaritmusát jósoljuk meg)
 * Mintát veszünk egy vektorból `sample` az N eloszlásból(z<sub>átlag</sub>,exp(z<sub>log\_szórás</sub>))
 * A dekóder az eredeti képet próbálja dekódolni, ennek felhasználásával: `sample` bemeneti vektorként

 <img src="../../../../../translated_images/hu/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> A kép forrása: [ez a blogbejegyzés](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) Írta: Isaak Dykeman

A variációs autoenkóderek összetett veszteségfüggvényt használnak, amely két részből áll:

* **Rekonstrukciós veszteség** az a veszteségfüggvény, amely megmutatja, mennyire hasonlít a rekonstruált kép a célképre (lehet például a négyzetes középhiba (MSE)). Ugyanaz a veszteségfüggvény, mint a hagyományos autoenkódereknél.
* **KL-veszteség**, amely biztosítja, hogy a látens változók eloszlása közel maradjon a normális eloszláshoz. Alapja a [Kullback–Leibler-divergencia](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) , egy mérőszám, amellyel megbecsülhető két statisztikai eloszlás hasonlósága.

A VAE-k egyik fontos előnye, hogy viszonylag könnyen generálhatunk velük új képeket, mivel tudjuk, melyik eloszlásból kell mintát vennünk a látens vektorokhoz. Ha például egy 2D-s látens vektorral rendelkező VAE-t tanítunk az MNIST-adatkészleten, a látens vektor összetevőinek változtatásával különböző számjegyeket kaphatunk:

<img alt="vaemnist" src="../../../../../translated_images/hu/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> A kép készítője: [Dmitry Soshnikov](http://soshnikov.com)

Figyeljük meg, hogyan olvadnak össze a képek, amikor a látens paramétertér különböző részeiből veszünk látens vektorokat. Ezt a teret 2D-ben is megjeleníthetjük:

<img alt="vaemnist cluster" src="../../../../../translated_images/hu/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> A kép készítője: [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Gyakorlatok: Autoenkóderek

Az autoenkóderekről ezekben a kapcsolódó jegyzetfüzetekben tudhatsz meg többet:

* [Autoenkóderek TensorFlow-ban](AutoencodersTF.ipynb)
* [Autoenkóderek PyTorchban](AutoEncodersPyTorch.ipynb)

A TensorFlow-jegyzetfüzet VAE-része elavult, gráfmódú API-kat használ, ezért nem kompatibilis a Keras 3-mal. Korszerű megvalósításért használd a következőt: [Keras VAE-példa](https://keras.io/examples/generative/vae/).

## Az autoenkóderek tulajdonságai

* **Adatspecifikusak** – csak olyan típusú képeken működnek jól, amilyenekkel betanították őket. Ha például egy szuperfelbontó hálózatot virágokon tanítunk, portrékon nem fog jól működni. Ennek oka, hogy a hálózat a betanító adatkészletből megtanult jellemzők finom részleteit felhasználva hozhat létre nagyobb felbontású képeket.
* **Veszteségesek** – a rekonstruált kép nem azonos az eredeti képpel. A veszteség jellegét a *veszteségfüggvény* határozza meg, amelyet a betanítás során használnak.
* Működnek **címkézetlen adatokon**

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Összefoglalás

Ebben a leckében megismerkedtél az AI-kutatók számára elérhető különböző autoenkódertípusokkal. Megtanultad, hogyan építsd fel és hogyan használd őket képek rekonstruálására. A VAE-ről is tanultál, és arról, hogyan használható új képek generálására.

## 🚀 Kihívás

Ebben a leckében az autoenkóderek képekhez való használatáról tanultál. Zenéhez is használhatók azonban! Nézd meg a Magenta projekt [MusicVAE](https://magenta.tensorflow.org/music-vae) projektjét, amely autoenkóderekkel tanulja meg a zene rekonstruálását. Végezz néhány [kísérletet](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) ezzel a könyvtárral, hogy megtudd, mit tudsz létrehozni.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Áttekintés és önálló tanulás

További tájékozódásként olvass az autoenkóderekről ezekben az anyagokban:

* [Autoenkóderek készítése Kerasban](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogbejegyzés a NeuroHive-on](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [A variációs autoenkóderek magyarázata](https://kvfrans.com/variational-autoencoders-explained/)
* [Feltételes variációs autoenkóderek](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Feladat

A [TensorFlow-t használó jegyzetfüzet végén](AutoencodersTF.ipynb)találsz egy „feladat” nevű részt – ezt használd a beadandódhoz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->