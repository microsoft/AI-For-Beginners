# Daugiaklasė klasifikacija naudojant perceptroną

Laboratorinis darbas pagal [„Dirbtinis intelektas pradedantiesiems“ mokymo programą](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Naudodami šioje pamokoje sukurtą kodą, skirtą MNIST ranka rašytų skaitmenų dvejetainei klasifikacijai, sukurkite daugiaklasį klasifikatorių, kuris gebėtų atpažinti bet kurį skaitmenį. Apskaičiuokite klasifikavimo tikslumą mokymo ir testavimo duomenų rinkiniuose ir išveskite klaidų matricą.

## Patarimai

1. Kiekvienam skaitmeniui sukurkite duomenų rinkinį dvejetainiam klasifikatoriui: „šis skaitmuo ir visi kiti skaitmenys“
1. Išmokykite 10 skirtingų perceptronų dvejetainei klasifikacijai (po vieną kiekvienam skaitmeniui)
1. Apibrėžkite funkciją, kuri klasifikuos įvesties skaitmenį

> **Patarimas**: Jei visų 10 perceptronų svorius sujungsime į vieną matricą, visus 10 perceptronų galėsime pritaikyti įvesties skaitmenims atlikę vieną matricų daugybą. Labiausiai tikėtiną skaitmenį galima rasti tiesiog pritaikius `argmax` operaciją išvesties reikšmėms.

## Užrašinės paleidimas

Laboratorinį darbą pradėkite atidarę [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->