# Augintinių veidų klasifikavimas

Praktinė užduotis iš [Dirbtinio intelekto pradedantiesiems mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Įsivaizduokite, kad reikia sukurti programą gyvūnų darželiui, kurioje būtų kataloguojami visi augintiniai. Viena puiki tokios programos funkcija būtų automatiškai nustatyti veislę iš nuotraukos. Tai galima sėkmingai atlikti naudojant neuroninius tinklus.

Turite išmokyti konvoliucinį neuroninį tinklą klasifikuoti skirtingų veislių kates ir šunis, naudodami **Pet Faces** duomenų rinkinį.

## Duomenų rinkinys

Naudosime [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), kuriame yra 37 skirtingų veislių šunų ir kačių vaizdai.

![Duomenų rinkinys, su kuriuo dirbsime](../../../../../../translated_images/lt/data.50b2a9d5484bdbf0.webp)

Norėdami atsisiųsti duomenų rinkinį, naudokite šį kodo fragmentą:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Pastaba:** Oxford-IIIT Pet Dataset vaizdai išdėstyti pagal failų pavadinimus (pvz., `Abyssinian_1.jpg`, `Bengal_2.jpg`). Užrašinėje pateiktas kodas šiuos vaizdus suskirsto į atskirus kiekvienos veislės poaplankius, kad juos būtų lengviau klasifikuoti.

## Darbo pradžia užrašinėje

Pradėkite laboratorinį darbą atidarę [PetFaces.ipynb](PetFaces.ipynb)

## Apibendrinimas

Jūs nuo nulio išsprendėte gana sudėtingą vaizdų klasifikavimo užduotį! Klasių buvo gana daug, tačiau vis tiek pavyko pasiekti gana gerą tikslumą! Taip pat verta matuoti tikslumą pagal k geriausių rezultatų, nes kai kurias klases, kurios net žmonėms atrodo labai panašios, lengva supainioti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->