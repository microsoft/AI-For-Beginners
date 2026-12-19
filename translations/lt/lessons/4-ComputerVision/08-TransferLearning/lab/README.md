# Oksfordo augintinių klasifikavimas naudojant perkėlimo mokymąsi

Laboratorinis darbas iš [Dirbtinio intelekto pradedantiesiems mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Įsivaizduokite, kad reikia sukurti programą augintinių dienos priežiūros centrui, kurioje būtų galima kataloguoti visus augintinius. Viena iš puikių tokios programos funkcijų būtų automatiškai nustatyti veislę iš nuotraukos. Atlikdami šią užduotį, naudosime perkėlimo mokymąsi, kad klasifikuotume tikras augintinių nuotraukas iš [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) augintinių duomenų rinkinio.

## Duomenų rinkinys

Naudosime originalų [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) augintinių duomenų rinkinį, kuriame yra 37 skirtingos šunų ir kačių veislės.

Norėdami atsisiųsti duomenų rinkinį, naudokite šį kodo fragmentą:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Užrašinės pradžia

Laboratorinį darbą pradėkite atidarę [OxfordPets.ipynb](OxfordPets.ipynb)

## Išvados

Perkėlimo mokymasis ir iš anksto apmokyti tinklai leidžia gana lengvai spręsti realaus pasaulio vaizdų klasifikavimo uždavinius. Tačiau iš anksto apmokyti tinklai gerai veikia su panašaus tipo vaizdais, o jei pradėsime klasifikuoti labai skirtingus vaizdus (pvz., medicininius vaizdus), tikėtina, gausime daug prastesnius rezultatus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->