# Iš anksto apmokyti tinklai ir perkėlimo mokymasis

CNN modelių apmokymas gali užtrukti labai ilgai, be to, šiai užduočiai reikia daug duomenų. Tačiau didžioji dalis laiko skiriama geriausiems žemo lygio filtrams, kuriuos tinklas gali naudoti vaizdų šablonams išskirti, išmokti. Kyla natūralus klausimas – ar galime panaudoti viename duomenų rinkinyje apmokytą neuroninį tinklą ir pritaikyti jį kitiems vaizdams klasifikuoti, neatlikdami viso apmokymo proceso?

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Šis metodas vadinamas **perkėlimo mokymusi**, nes dalį žinių perkeliame iš vieno neuroninio tinklo modelio į kitą. Taikydami perkėlimo mokymąsi paprastai pradedame nuo iš anksto apmokyto modelio, kuris buvo apmokytas naudojant didelį vaizdų duomenų rinkinį, pavyzdžiui, **ImageNet**. Šie modeliai jau geba gerai išskirti įvairius požymius iš bendrinių vaizdų, o daugeliu atvejų, vien iš tų išskirtų požymių sukūrus klasifikatorių, galima pasiekti gerų rezultatų.

> ✅ Perkėlimo mokymosi sąvoka vartojama ir kitose akademinėse srityse, pavyzdžiui, švietime. Ji reiškia procesą, kai vienos srities žinios pritaikomos kitoje.

## Iš anksto apmokyti modeliai kaip požymių išskyrimo priemonės

Ankstesniame skyriuje aptarti konvoliuciniai tinklai turėjo daug sluoksnių, kurių kiekvienas turėtų iš vaizdo išskirti tam tikrus požymius, pradedant žemo lygio pikselių deriniais, (pavyzdžiui, horizontalia/vertikalia linija arba brūkšniu), ir baigiant aukštesnio lygio požymių deriniais, atitinkančiais tokius dalykus kaip akis ar liepsna. Jei CNN apmokysime naudodami pakankamai didelį bendrinių ir įvairių vaizdų duomenų rinkinį, tinklas turėtų išmokti išskirti šiuos bendrus požymius.

Tiek Keras, tiek PyTorch turi funkcijų, leidžiančių lengvai įkelti iš anksto apmokytų kai kurių įprastų architektūrų neuroninių tinklų svorius. Dauguma jų buvo apmokyti naudojant ImageNet vaizdus. Dažniausiai naudojami modeliai aprašyti ankstesnės pamokos puslapyje [CNN architektūros](../07-ConvNets/CNN_Architectures.md) . Visų pirma, galite apsvarstyti galimybę naudoti vieną iš šių modelių:

* **VGG-16/VGG-19** yra palyginti paprasti modeliai, kurie vis tiek pasižymi geru tikslumu, todėl jie yra tinkamas pirmasis pasirinkimas norint išbandyti, kaip veikia perkėlimo mokymasis. Tačiau jie dideli (VGG-16 svoriai užima apie 500 MB), todėl realiuose projektuose dažnai pasieksite didesnį tikslumą, palyginti su modelio dydžiu, jei pasirinksite naujesnius modelius, pavyzdžiui, ResNet.
* **ResNet** yra modelių šeima, kurią 2015 m. pasiūlė „Microsoft Research“. Šie modeliai turi daugiau sluoksnių nei VGG, tačiau paprastai yra tikslesni ir jiems reikia mažiau parametrų.
* **MobileNet** yra mažesnio dydžio modelių šeima, tinkama mobiliesiems įrenginiams. Naudokite šiuos modelius, jei turite ribotus išteklius ir galite paaukoti šiek tiek tikslumo.

Štai VGG-16 tinklo iš katės nuotraukos išskirti požymiai:

![VGG-16 išskirti požymiai](../../../../../translated_images/lt/features.6291f9c7ba3a0b95.webp)

## Kačių ir šunų duomenų rinkinys

Šiame pavyzdyje naudosime [kačių ir šunų](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste)duomenų rinkinį, kuris labai artimas realaus pasaulio vaizdų klasifikavimo scenarijui.

## ✍️ Užduotis: perkėlimo mokymasis

Pažiūrėkime, kaip perkėlimo mokymasis veikia atitinkamuose užrašų sąsiuviniuose:

* [Perkėlimo mokymasis – PyTorch](TransferLearningPyTorch.ipynb)
* [Perkėlimo mokymasis – TensorFlow](TransferLearningTF.ipynb)

## Priešiškos katės vizualizavimas

Iš anksto apmokyto neuroninio tinklo „ *smegenyse*, “ yra įvairių šablonų, tarp jų – **idealios katės** (taip pat idealaus šuns, zebro ir kt.). Būtų įdomu kaip nors **vizualizuoti šį vaizdą**. Tačiau tai nėra paprasta, nes šablonai pasklidę po visus tinklo svorius ir yra sudėlioti hierarchiškai.

Vienas iš būdų – pradėti nuo atsitiktinio vaizdo ir tada pabandyti naudoti **gradiento nusileidimo optimizavimo** metodą vaizdui koreguoti taip, kad tinklas imtų manyti, jog tai katė. 

![Vaizdo optimizavimo ciklas](../../../../../translated_images/lt/ideal-cat-loop.999fbb8ff306e044.webp)

Tačiau taip gausime kažką, kas labai primena atsitiktinį triukšmą. Taip yra todėl, kad *yra daug būdų priversti tinklą manyti, jog įvesties vaizdas yra katė*, įskaitant ir tokius, kurie vizualiai neturi prasmės. Nors šiuose vaizduose yra daug katei būdingų šablonų, nėra nieko, kas užtikrintų, kad jie būtų vizualiai išskirtiniai.

Norėdami pagerinti rezultatą, į nuostolių funkciją galime įtraukti dar vieną dėmenį, vadinamą **variacijos nuostoliu**. Tai metrika, rodanti, kiek panašūs yra gretimi vaizdo pikseliai. Mažinant variacijos nuostolį vaizdas tampa glotnesnis ir pašalinamas triukšmas, todėl atsiskleidžia vizualiai patrauklesni šablonai. Štai tokių „idealių“ vaizdų, kurie su didele tikimybe klasifikuojami kaip katė ir zebras, pavyzdys:

![Ideali katė](../../../../../translated_images/lt/ideal-cat.203dd4597643d6b0.webp) | ![Idealus zebras](../../../../../translated_images/lt/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideali katė* | *Idealus zebras*

Panašų metodą galima taikyti vadinamiesiems **priešiškiems išpuoliams** prieš neuroninį tinklą. Tarkime, norime apgauti neuroninį tinklą ir priversti jį šunį palaikyti kate. Paimę šuns vaizdą, kurį tinklas atpažįsta kaip šunį, galime jį šiek tiek pakeisti naudodami gradiento nusileidimo optimizavimą, kol tinklas pradės jį klasifikuoti kaip katę:

![Šuns nuotrauka](../../../../../translated_images/lt/original-dog.8f68a67d2fe0911f.webp) | ![Šuns nuotrauka, klasifikuota kaip katė](../../../../../translated_images/lt/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Originali šuns nuotrauka* | *Šuns nuotrauka, klasifikuota kaip katė*

Aukščiau pateiktiems rezultatams atkurti skirtą kodą rasite šiame užrašų sąsiuvinyje:

* [Ideali ir priešiška katė – TensorFlow](AdversarialCat_TF.ipynb)
## Išvados

Taikydami perkėlimo mokymąsi galite greitai sukurti klasifikatorių pasirinktų objektų klasifikavimo užduočiai ir pasiekti didelį tikslumą. Matote, kad sudėtingesnėms užduotims, kurias dabar sprendžiame, reikia daugiau skaičiavimo galios, todėl jų negalima lengvai išspręsti CPU. Kitame modulyje išbandysime lengvesnę realizaciją ir apmokysime tą patį modelį naudodami mažiau skaičiavimo išteklių, o tikslumas bus tik šiek tiek mažesnis.

## 🚀 Iššūkis

Pridedamuose užrašų sąsiuviniuose apačioje rasite pastabų apie tai, kad perkėlimo mokymasis geriausiai veikia, kai apmokymo duomenys yra kiek panašūs į (naują gyvūno rūšį, galbūt). Atlikite keletą bandymų su visiškai naujų tipų vaizdais ir patikrinkite, kaip gerai ar prastai veikia jūsų perkėlimo mokymosi modeliai.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Kartojimas ir savarankiškas mokymasis

Perskaitykite [TrainingTricks.md](TrainingTricks.md) ir pagilinkite žinias apie kitus modelių apmokymo būdus.

## [Užduotis](lab/README.md)

Šioje praktinėje užduotyje naudosime realų [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) naminių gyvūnų duomenų rinkinį, kuriame yra 37 kačių ir šunų veislės, ir sukursime perkėlimo mokymusi pagrįstą klasifikatorių.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->