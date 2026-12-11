# Įvadas į neuroninius tinklus

![Įvado į neuroninius tinklus turinio santrauka piešinėlyje](../../../../translated_images/lt/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kaip aptarėme įžangoje, vienas iš būdų pasiekti intelektą – išmokyti **kompiuterinį modelį** arba **dirbtines smegenis**. Nuo XX a. vidurio mokslininkai išbandė įvairius matematinius modelius, kol pastaraisiais metais ši kryptis pasirodė esanti itin sėkminga. Tokie matematiniai smegenų modeliai vadinami **neuroniniais tinklais**.

> Kartais neuroniniai tinklai vadinami *dirbtiniais neuroniniais tinklais*, ANN, taip pabrėžiant, kad kalbame apie modelius, o ne tikrus neuronų tinklus.

## Mašininis mokymasis

Neuroniniai tinklai yra didesnės srities, vadinamos **mašininiu mokymusi**, dalis. Šios srities tikslas – naudojant duomenis išmokyti kompiuterinius modelius spręsti problemas. Mašininis mokymasis sudaro didelę dirbtinio intelekto dalį, tačiau šioje mokymo programoje klasikinio mašininio mokymosi neaptarsime.

> Apsilankykite mūsų atskiroje **[Mašininio mokymosi pradedantiesiems](http://github.com/microsoft/ml-for-beginners)** mokymo programoje, kad sužinotumėte daugiau apie klasikinį mašininį mokymąsi.

Mašininiame mokymesi darome prielaidą, kad turime tam tikrą pavyzdžių duomenų rinkinį **X**, ir atitinkamas išvesties reikšmes **Y**. Pavyzdžiai dažnai yra N matmenų vektoriai, sudaryti iš **požymių**, o išvestys vadinamos **žymomis**.

Aptarsime dvi dažniausiai pasitaikančias mašininio mokymosi problemas:

* **Klasifikavimas**, kai įvesties objektą reikia priskirti vienai iš dviejų ar daugiau klasių.
* **Regresija**, kai kiekvienam įvesties pavyzdžiui reikia numatyti skaitinę reikšmę.

> Įvestis ir išvestis vaizduojant tensoriais, įvesties duomenų rinkinys yra M&times;×N dydžio matrica, kur M yra pavyzdžių skaičius, o N – požymių skaičius. Išvesties žymos Y yra M dydžio vektorius.

Šioje mokymo programoje dėmesį skirsime tik neuroninių tinklų modeliams.

## Neurono modelis

Iš biologijos žinome, kad mūsų smegenis sudaro nervinės ląstelės (neuronai), kurių kiekviena turi kelias „įvestis“ (dendritus) ir vieną „išvestį“ (aksoną). Ir dendritais, ir aksonais gali sklisti elektriniai signalai, o jų jungčių, vadinamų sinapsėmis, laidumas gali būti įvairus ir yra reguliuojamas neuromediatorių.

![Neurono modelis](../../../../translated_images/lt/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Neurono modelis](../../../../translated_images/lt/artneuron.1a5daa88d20ebe6f.webp)
----|----
Tikras neuronas *([Paveikslėlis](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) iš Vikipedijos)* | Dirbtinis neuronas *(Autoriaus paveikslėlis)*

Taigi, paprasčiausiame matematiniame neurono modelyje yra kelios įvestys X<sub>1</sub>, ..., X<sub>N</sub> ir išvestis Y bei svorių seka W<sub>1</sub>, ..., W<sub>N</sub>. Išvestis apskaičiuojama taip:

<img src="../../../../translated_images/lt/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kur f yra tam tikra netiesinė **aktyvacijos funkcija**.

> Ankstyvieji neuronų modeliai aprašyti klasikiniame straipsnyje [Loginis nervų veikloje glūdinčių idėjų skaičiavimas](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) 1943 m. parašytame Warreno McCullocko ir Walterio Pittso straipsnyje. Donaldas Hebbas savo knygoje „[Elgesio organizacija: neuropsichologinė teorija](https://books.google.com/books?id=VNetYrB8EBoC)“ pasiūlė, kaip galima mokyti šiuos tinklus.

## Šiame skyriuje

Šiame skyriuje sužinosime apie:
* [Perceptroną](03-Perceptron/README.md), vieną iš ankstyviausių neuroninių tinklų modelių, skirtų dviejų klasių klasifikavimui
* [Daugiasluoksnius tinklus](04-OwnFramework/README.md) su susieta užrašine [kaip sukurti savo karkasą](04-OwnFramework/OwnFramework.ipynb)
* [Neuroninių tinklų karkasus](05-Frameworks/README.md), su šiomis užrašinėmis: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ir [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Persimokymas](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->