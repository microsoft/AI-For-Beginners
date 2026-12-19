# Neuroninių tinklų karkasai

Kaip jau sužinojome, norint veiksmingai mokyti neuroninius tinklus, reikia atlikti du dalykus:

* Atlikti operacijas su tenzoriais, pavyzdžiui, juos dauginti, sudėti ir apskaičiuoti tokias funkcijas kaip sigmoidė ar softmaksas
* Apskaičiuoti visų reiškinių gradientus, kad būtų galima optimizuoti gradientinio nusileidimo metodu

## [Prieš paskaitą skirtas testas](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Nors `numpy` biblioteka gali atlikti pirmąją dalį, mums reikia mechanizmo gradientams apskaičiuoti. Mūsų [karkase](../04-OwnFramework/OwnFramework.ipynb) kurį sukūrėme ankstesniame skyriuje, visas išvestinių funkcijas turėjome rankiniu būdu užprogramuoti metode `backward` kuris atlieka atgalinį sklidimą. Idealiu atveju karkasas turėtų suteikti galimybę apskaičiuoti gradientus pagal *bet kurį reiškinį* kurį galime apibrėžti.

Dar vienas svarbus dalykas – galimybė skaičiuoti naudojant GPU ar kitus specializuotus skaičiavimo įrenginius, pavyzdžiui, [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Giliųjų neuroninių tinklų mokymui reikia *daug* skaičiavimų, todėl labai svarbu turėti galimybę juos lygiagretinti GPU.

> ✅ **Lygiagretinti** skaičiavimą reiškia vienu metu atlikti nepriklausomas jo dalis, pavyzdžiui, naudojant daug GPU skaičiavimo blokų arba kelis įrenginius.

Du plačiai naudojami neuroninių tinklų karkasai yra [TensorFlow](https://www.tensorflow.org/) ir [PyTorch](https://pytorch.org/). Abu karkasai suteikia tenzorių operacijų ir automatinio diferencijavimo galimybes. [Keras](https://keras.io/keras_3/) siūlo aukštesnio lygio modelių kūrimo ir mokymo API; Keras 3 kaip vidinę sistemą gali naudoti TensorFlow, PyTorch arba JAX. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) siūlo PyTorch skirtus aukštesnio lygio mokymo įrankius.

Žemo lygio API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Aukšto lygio API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 taip pat gali veikti su PyTorch arba JAX, todėl lentelėje parodyta įprasta, bet ne vienintelė jų sąsaja.

**Žemo lygio API** abiejuose karkasuose leidžia kurti vadinamuosius **skaičiavimo grafus**. Šis grafas apibrėžia, kaip apskaičiuoti išvestį (paprastai nuostolio funkciją) pagal nurodytus įvesties parametrus; jei GPU yra, skaičiavimus galima atlikti jame. Yra funkcijų, kurios diferencijuoja šį skaičiavimo grafą ir apskaičiuoja gradientus, kuriuos vėliau galima naudoti modelio parametrams optimizuoti.

**Aukšto lygio API** palengvina neuroninių tinklų kūrimą ir mokymą. Paprastą modelį gali sudaryti sluoksnių seka, o sudėtingesni modeliai gali turėti šakų arba bendrų sluoksnių. Keras teikia `fit` metodą; kitos bibliotekos mokymo sąsajas gali organizuoti kitaip.

Naudojant aukšto lygio API, įprastus neuroninius tinklus galima labai greitai sukurti nesigilinant į daugybę detalių. Kita vertus, žemo lygio API suteikia daug daugiau mokymo proceso valdymo galimybių, todėl jos plačiai naudojamos moksliniuose tyrimuose, kai kuriamos naujos neuroninių tinklų architektūros.

Taip pat svarbu suprasti, kad abi API galima naudoti kartu: pavyzdžiui, savo tinklo sluoksnių architektūrą galima sukurti naudojant žemo lygio API, o tada panaudoti ją didesniame tinkle, sukurtame ir išmokytame naudojant aukšto lygio API. Arba tinklą galima apibrėžti naudojant aukšto lygio API kaip sluoksnių seką, o optimizavimui pasitelkti savo žemo lygio mokymo ciklą. Abi API remiasi tomis pačiomis pagrindinėmis sąvokomis ir yra sukurtos taip, kad gerai veiktų kartu.

## Mokymasis

Šiame kurse didžiąją dalį medžiagos pateikiame ir PyTorch, ir TensorFlow naudotojams. Galite pasirinkti jums tinkamesnį karkasą ir peržiūrėti tik atitinkamus užrašinių failus. Jei nežinote, kurį karkasą pasirinkti, internete paskaitykite diskusijų apie **PyTorch ir TensorFlow palyginimą**. Taip pat galite susipažinti su abiem karkasais ir geriau juos suprasti.

Kur įmanoma, paprastumo dėlei naudosime aukšto lygio API. Tačiau manome, kad svarbu suprasti, kaip neuroniniai tinklai veikia nuo pat pagrindų, todėl pradžioje dirbsime su žemo lygio API ir tenzoriais. Vis dėlto, jei norite greitai pradėti ir nenorite skirti daug laiko šioms detalėms mokytis, galite jas praleisti ir iškart pereiti prie užrašinių failų, kuriuose naudojama aukšto lygio API.

## ✍️ Pratimai: karkasai

Toliau mokykitės naudodami šiuos užrašinių failus:

Žemo lygio API | [TensorFlow+Keras užrašinė](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Aukšto lygio API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Įvaldę karkasus, aptarkime iš naujo persimokymo sąvoką.

# Persimokymas

Persimokymas yra itin svarbi mašininio mokymosi sąvoka, todėl labai svarbu ją gerai suprasti!

Panagrinėkime šią 5 taškų aproksimavimo užduotį, kai taškai yra (pavaizduoti `x` toliau pateiktuose grafikuose):

![tiesinis](../../../../../translated_images/lt/overfit1.f24b71c6f652e59e.webp) | ![persimokęs](../../../../../translated_images/lt/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Tiesinis modelis, 2 parametrai** | **Netiesinis modelis, 7 parametrai**
Mokymo paklaida = 5,3 | Mokymo paklaida = 0
Patikros paklaida = 5,1 | Patikros paklaida = 20

* Kairėje matome gerą aproksimaciją tiesia linija. Kadangi parametrų skaičius tinkamas, modelis teisingai užfiksuoja taškų pasiskirstymo dėsningumą.
* Dešinėje modelis yra pernelyg galingas. Kadangi turime tik 5 taškus, o modelis turi 7 parametrus, jis gali prisitaikyti taip, kad eitų per visus taškus ir mokymo paklaida būtų 0. Tačiau dėl to modelis nesupranta tikrojo duomenų dėsningumo, todėl patikros paklaida yra labai didelė.

Labai svarbu rasti tinkamą pusiausvyrą tarp modelio sudėtingumo (parametrų skaičiaus) ir mokymo pavyzdžių skaičiaus.

## Kodėl įvyksta persimokymas

  * Nepakanka mokymo duomenų
  * Pernelyg galingas modelis
  * Per daug triukšmo įvesties duomenyse

## Kaip aptikti persimokymą

Kaip matyti iš pirmiau pateikto grafiko, persimokymą galima aptikti pagal labai mažą mokymo paklaidą ir didelę patikros paklaidą. Paprastai mokymo metu tiek mokymo, tiek patikros paklaidos iš pradžių mažėja, o vėliau patikros paklaida gali nustoti mažėti ir pradėti didėti. Tai reiškia, kad modelis persimoko, ir rodo, kad tikriausiai reikėtų tuo metu nutraukti mokymą (arba bent jau išsaugoti modelio momentinę kopiją).

![persimokymas](../../../../../translated_images/lt/Overfitting.408ad91cd90b4371.webp)

## Kaip išvengti persimokymo

Pastebėję persimokymą, galite imtis vieno iš šių veiksmų:

 * Padidinti mokymo duomenų kiekį
 * Sumažinti modelio sudėtingumą
 * Taikyti kokį nors [reguliarizavimo metodą](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), pavyzdžiui, [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), kurį aptarsime vėliau.

## Persimokymas ir poslinkio bei dispersijos kompromisas

Persimokymas iš tiesų yra bendresnės statistikos problemos, vadinamos [poslinkio ir dispersijos kompromisu](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff), atvejis. Panagrinėję galimus mūsų modelio paklaidos šaltinius, galime išskirti du paklaidų tipus:

* **Poslinkio paklaidos** atsiranda tada, kai algoritmas nesugeba tinkamai užfiksuoti ryšio tarp mokymo duomenų. Taip gali nutikti dėl to, kad mūsų modelis nėra pakankamai galingas (**nepakankamas pritaikymas**).
* **Dispersijos paklaidos**, atsiranda tada, kai modelis aproksimuoja įvesties duomenų triukšmą, o ne prasmingą ryšį (**persimokymas**).

Poslinkio ir dispersijos požiūriu didelės dispersijos modelis prisitaiko prie mokymo duomenų triukšmo, todėl mokymo paklaida gali toliau mažėti, o patikros paklaida pradėti didėti. **Ankstyvasis stabdymas** reiškia mokymo nutraukimą, kai patikros paklaida nustoja mažėti. Reguliarizavimas yra dar vienas būdas sumažinti persimokymą. Nė vienas iš šių metodų negarantuoja, kad modelis gerai apibendrins duomenis.

## Išvados

Šioje pamokoje sužinojote apie dviejų populiariausių dirbtinio intelekto karkasų – TensorFlow ir PyTorch – skirtingų API skirtumus. Taip pat susipažinote su labai svarbia tema – persimokymu.

## 🚀 Iššūkis

Pridedamų užrašinių failų pabaigoje rasite užduotis; atlikite jas ir pereikite visus failus.

## [Po paskaitos skirtas testas](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Apžvalga ir savarankiškas mokymasis

Pasidomėkite šiomis temomis:

- TensorFlow
- PyTorch
- Persimokymas

Užduokite sau šiuos klausimus:

- Kuo skiriasi TensorFlow ir PyTorch?
- Kuo skiriasi persimokymas ir nepakankamas pritaikymas?

## [Užduotis](lab/README.md)

Šiame praktiniame darbe reikia išspręsti dvi klasifikavimo užduotis, naudojant vieno arba kelių sluoksnių visiškai sujungtus tinklus su PyTorch arba TensorFlow.

* [Instrukcijos](lab/README.md)
* [Užrašinė](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->