# Įvadas į neuroninius tinklus

![Įvado į neuroninius tinklus turinio santrauka piešinyje](../../../../translated_images/lt/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kaip aptarėme įžangoje, vienas iš būdų pasiekti intelektą – išmokyti **kompiuterinį modelį** arba **dirbtines smegenis**. Nuo XX a. vidurio mokslininkai išbandė įvairius matematinius modelius, kol pastaraisiais metais ši kryptis pasirodė esanti itin sėkminga. Tokie matematiniai smegenų modeliai vadinami **neuroniniais tinklais**.

> Kartais neuroniniai tinklai vadinami *dirbtiniais neuroniniais tinklais*, ANN, kad būtų aišku, jog kalbame apie modelius, o ne tikrus neuronų tinklus.

## Mašininis mokymasis

Neuroniniai tinklai yra didesnės srities, vadinamos **mašininiu mokymusi**, dalis. Šios srities tikslas – naudojant duomenis mokyti kompiuterinius modelius spręsti problemas. Mašininis mokymasis sudaro didelę dirbtinio intelekto dalį, tačiau šiame mokymo kurse klasikinio mašininio mokymosi nenagrinėsime.

> Apsilankykite atskirame mūsų mokymo kurse **[Mašininis mokymasis pradedantiesiems](http://github.com/microsoft/ml-for-beginners)** ir sužinokite daugiau apie klasikinį mašininį mokymąsi.

Mašininiame mokymesi darome prielaidą, kad turime pavyzdžių duomenų rinkinį **X**, ir atitinkamas išvesties reikšmes **Y**. Pavyzdžiai dažnai yra N dimensijų vektoriai, sudaryti iš **požymių**, o išvestys vadinamos **žymomis**.

Aptarsime dvi dažniausias mašininio mokymosi problemas:

* **Klasifikavimas**, kai įvesties objektą reikia priskirti vienai iš dviejų ar daugiau klasių.
* **Regresija**, kai kiekvienam įvesties pavyzdžiui reikia nuspėti skaitinę reikšmę.

> Įvestis ir išvestis vaizduojant tensoriais, įvesties duomenų rinkinys yra M&times;× N dydžio matrica, kur M yra pavyzdžių skaičius, o N – požymių skaičius. Išvesties žymos Y yra M dydžio vektorius.

Šiame mokymo kurse daugiausia dėmesio skirsime neuroninių tinklų modeliams.

## Neurono modelis

Iš biologijos žinome, kad mūsų smegenys sudarytos iš nervinių ląstelių (neuronų), kurių kiekviena turi kelias „įvestis“ – (dendritus) – ir vieną „išvestį“ – (aksoną). Ir dendritai, ir aksonai gali perduoti elektrinius signalus, o jų jungtys, vadinamos sinapsėmis, gali pasižymėti skirtingu laidumu, kurį reguliuoja neuromediatoriai.

![Neurono modelis](../../../../translated_images/lt/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Neurono modelis](../../../../translated_images/lt/artneuron.1a5daa88d20ebe6f.webp)
----|----
Tikras neuronas *([Vaizdas](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) iš Vikipedijos)* | Dirbtinis neuronas *(Autoriaus vaizdas)*

Taigi, paprasčiausiame matematiniame neurono modelyje yra kelios įvestys X<sub>1</sub>, ..., X<sub>N</sub> ir išvestis Y, taip pat svorių seka W<sub>1</sub>, ..., W<sub>N</sub>. Išvestis apskaičiuojama taip:

<img src="../../../../translated_images/lt/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kur f yra tam tikra netiesinė **aktyvavimo funkcija**.

> Ankstyvieji neurono modeliai buvo aprašyti klasikiniame straipsnyje [Loginis nervinės veiklos idėjų skaičiavimas](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) kurį 1943 m. parašė Warren McCullock ir Walter Pitts. Donald Hebb savo knygoje „[Elgesio organizacija: neuropsichologinė teorija](https://books.google.com/books?id=VNetYrB8EBoC)“ pasiūlė būdą, kaip šiuos tinklus galima mokyti.

## Šiame skyriuje

Šiame skyriuje sužinosime apie:
* [Perceptroną](03-Perceptron/README.md), vieną iš pirmųjų neuroninių tinklų modelių, skirtų dviejų klasių klasifikavimui
* [Daugiasluoksnius tinklus](04-OwnFramework/README.md) su jiems skirtu užrašų knygelės pavyzdžiu [kaip sukurti savo sistemą](04-OwnFramework/OwnFramework.ipynb)
* [Neuroninių tinklų sistemas](05-Frameworks/README.md), su šiais užrašų knygelių pavyzdžiais: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ir [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Persimokymas](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->