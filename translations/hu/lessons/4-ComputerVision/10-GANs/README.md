# Generatív ellenséges hálózatok

Az előző részben megismertük a **generatív modelleket**: olyan modelleket, amelyek a tanító adathalmazban szereplőkhöz hasonló új képeket tudnak létrehozni. A VAE jó példa egy generatív modellre.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Ha azonban valami igazán tartalmasat, például egy megfelelő felbontású festményt próbálunk létrehozni VAE-val, azt látjuk, hogy a tanítás nem konvergál megfelelően. Ehhez a felhasználási esethez egy másik, kifejezetten generatív modellekhez tervezett architektúrát kell megismernünk: a **Generatív ellenséges hálózatok**, vagyis a GAN-ok.

A GAN alapötlete, hogy két neurális hálózatot tanítunk egymással versengve:

<img src="../../../../../translated_images/hu/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> A kép forrása: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Egy kis szókincs:
> * **Generátor** olyan hálózat, amely egy véletlenszerű vektorból kiindulva képet állít elő
> * **Diszkriminátor** olyan hálózat, amely bemenetként kap egy képet, és meg kell állapítania, hogy valódi-e (a tanító adathalmazból), vagy a generátor hozta létre. Lényegében egy képosztályozó.

### Diszkriminátor

A diszkriminátor architektúrája nem különbözik egy hagyományos képklasszifikációs hálózatétól. A legegyszerűbb esetben lehet teljesen összekapcsolt osztályozó, de nagy valószínűséggel [konvolúciós hálózat](../07-ConvNets/README.md).

> ✅ A konvolúciós hálózatokon alapuló GAN neve [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

A CNN-diszkriminátor a következő rétegekből áll: több konvolúciós és poolingrétegből (csökkenő térbeli mérettel) valamint egy vagy több teljesen összekapcsolt rétegből, amelyek előállítják a „jellemzővektort”, és egy végső bináris osztályozóból.

> ✅ A „pooling” ebben az összefüggésben egy olyan technika, amely csökkenti a kép méretét. „A poolingrétegek úgy csökkentik az adatok dimenzióit, hogy az egyik réteg neuronklasztereinek kimeneteit a következő réteg egyetlen neuronjában egyesítik.” – [forrás](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generátor

A generátor kissé bonyolultabb. Úgy tekinthetünk rá, mint egy fordított diszkriminátorra. Egy látens vektorból kiindulva (jellemzővektor helyett)egy teljesen összekapcsolt réteggel alakítja a kívánt méretűre és/alakúra, majd dekonvolúciókat és felskálázást alkalmaz. Ez hasonló az *dekóder* részéhez az [autoenkódernek](../09-Autoencoders/README.md).

> ✅ Mivel a konvolúciós réteg a képen végighaladó lineáris szűrőként működik, a dekonvolúció lényegében hasonló a konvolúcióhoz, és ugyanazzal a réteglogikával valósítható meg.

<img src="../../../../../translated_images/hu/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> A kép forrása: [Dmitry Soshnikov](http://soshnikov.com)

### A GAN tanítása

A GAN-okat **adverzáriusnak** nevezzük, mert a generátor és a diszkriminátor folyamatos versengésben áll egymással. A versengés során mindkettő fejlődik, így a hálózat egyre jobb képek előállítására tanul meg.

A tanítás két szakaszban zajlik:

* **A diszkriminátor tanítása**. Ez a feladat meglehetősen egyszerű: a generátorral képek egy kötegét állítjuk elő, és 0-val címkézzük őket, ami a hamis képet jelöli; majd a bemeneti adathalmazból is veszünk egy köteg képet (1-es címkével, ami valódi képet jelöl). Ebből kiszámítjuk a *diszkriminátor veszteségét*, és visszaterjesztést végzünk.
* **A generátor tanítása**. Ez kissé bonyolultabb, mert nem ismerjük közvetlenül a generátor elvárt kimenetét. Fogjuk a teljes GAN-hálózatot, amelyben a generátort a diszkriminátor követi, véletlenszerű vektorokkal tápláljuk, és azt várjuk, hogy az eredmény 1 legyen (ami valódi képeknek felel meg). Ezután rögzítjük a diszkriminátor paramétereit ((ebben a lépésben nem akarjuk tanítani)), és visszaterjesztést végzünk.

A folyamat során sem a generátor, sem a diszkriminátor vesztesége nem csökken jelentősen. Ideális esetben a veszteségeknek oszcillálniuk kellene, ami azt jelzi, hogy mindkét hálózat teljesítménye javul.

## ✍️ Gyakorlatok: GAN-ok

* [GAN-jegyzetfüzet TensorFlow-ban/Keras](GANTF.ipynb)
* [GAN-jegyzetfüzet PyTorchban](GANPyTorch.ipynb)

### Problémák a GAN-ok tanításával

A GAN-okat köztudottan különösen nehéz tanítani. Íme néhány probléma:

* **Módösszeomlás**. A generátor a tanítóadatok sokféleségének megragadása helyett csak szűk választékban állít elő olyan képeket, amelyek megtévesztik a diszkriminátort.
* **Érzékenység a hiperparaméterekre**. Gyakran előfordul, hogy a GAN egyáltalán nem konvergál, majd a tanulási ráta hirtelen csökkentése konvergenciához vezet.
* A **egyensúly** fenntartása a generátor és a diszkriminátor között. Sok esetben a diszkriminátor vesztesége viszonylag gyorsan nullára csökkenhet, így a generátor nem tud tovább tanulni. Ennek elkerülésére eltérő tanulási rátát állíthatunk be a generátornak és a diszkriminátornak, vagy kihagyhatjuk a diszkriminátor tanítását, ha a vesztesége már elég alacsony.
* Nagy **felbontású képek**. tanítása. Az autoenkódereknél tapasztaltakhoz hasonlóan ezt a problémát az okozza, hogy a konvolúciós hálózat túl sok rétegének rekonstruálása képhibákhoz vezet. Ezt a problémát általában az úgynevezett **progresszív növekedéssel**, oldják meg: először néhány réteget tanítanak alacsony felbontású képeken, majd további rétegeket „aktiválnak” vagy adnak hozzá. Másik megoldásként további kapcsolatokat adhatunk a rétegek közé, és egyszerre több felbontást is taníthatunk – erről lásd a [Multi-Scale Gradient GANs című tanulmányt](https://arxiv.org/abs/1903.06048) a részletekért.

## Stílustranszfer

A GAN-ok remek eszközt jelentenek művészi képek létrehozására. Egy másik érdekes technika az úgynevezett **stílustranszfer**, amely egy **tartalomképet**, egy másik stílusban rajzol újra, a **stíluskép**. 

szűrőinek alkalmazásával. Működése a következő:
* Egy véletlenszerű zajképpel kezdünk (vagy egy tartalomképpel, de a működés megértéséhez egyszerűbb véletlenszerű zajból kiindulni)
* A célunk egy olyan kép létrehozása, amely mind a tartalomképhez, mind a stílusképhez hasonlít. Ezt két veszteségfüggvény határozza meg:
   - **Tartalomveszteség** amelyet az aktuális képből és a tartalomképből bizonyos rétegekben a CNN által kinyert jellemzők alapján számítunk ki
   - **Stílusveszteség** amelyet az aktuális kép és a stíluskép között, Gram-mátrixokat ügyesen felhasználva számítunk ki (további részletekért lásd a [példajegyzetfüzetet](StyleTransfer.ipynb))
* A kép simításához és a zaj eltávolításához bevezetünk egy **variációs veszteséget**, amely a szomszédos pixelek közötti átlagos távolságot számítja ki
* A fő optimalizálási ciklus gradiens szerinti ereszkedéssel módosítja az aktuális képet (vagy más optimalizáló algoritmussal) a teljes veszteség minimalizálása érdekében; ez a három veszteség súlyozott összege. 

## ✍️ Példa: [Stílustranszfer](StyleTransfer.ipynb)

## Korszerű megközelítés: hosztolt képgeneráló modellek

Ma sok képgenerátort és képszerkesztőt GAN-ok helyett diffúziós modellekre építenek. A diffúziós modell véletlenszerű zajból indul ki, majd szöveges utasítás alapján lépésről lépésre eltávolítja azt. Ha ki szeretnél próbálni egy ilyen hosztolt modellt, a választható [MAI image models lab](../X1-MAIVision/README.md) bemutatja, hogyan lehet képeket létrehozni és szerkeszteni. Azure-fiókra van szükség hozzá, képenként pénzbe kerül, és 2026-12-11-én élőben tesztelték egy modellen. Ez nem helyettesíti ezt a leckét: itt azt tanulod meg, hogyan tanul egymással versengve a generátor és a diszkriminátor.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Összefoglalás

Ebben a leckében megismerted a GAN-okat és a tanításuk módját. Megtanultad azt is, milyen különleges kihívásokkal szembesülhetnek ezek a neurális hálózatok, és milyen stratégiákkal lehet leküzdeni őket.

## 🚀 Kihívás

Futtasd végig a [Stílustranszfer-jegyzetfüzetet](StyleTransfer.ipynb) a saját képeiddel.

## Áttekintés és önálló tanulás

A GAN-okról további információkat az alábbi forrásokban találsz:

* Marco Pasini, [10 lecke, amelyet egy évnyi GAN-tanítás során tanultam](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), egy *de facto* megfontolandó GAN-architektúra
* [Generatív művészet létrehozása GAN-okkal az Azure ML-en](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Feladat

Vedd elő újra az ehhez a leckéhez tartozó két jegyzetfüzet egyikét, és tanítsd újra a GAN-t a saját képeiddel. Mit tudsz létrehozni?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->