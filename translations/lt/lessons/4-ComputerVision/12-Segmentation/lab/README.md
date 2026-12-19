# Žmogaus kūno segmentavimas

Laboratorinė užduotis iš [AI for Beginners mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Kuriant vaizdo įrašus, pavyzdžiui, orų prognozes, dažnai reikia iškirpti žmogaus atvaizdą iš kameros vaizdo ir uždėti jį ant kitos filmuotos medžiagos. Paprastai tai atliekama naudojant **chromatinio rakto** technikas, kai žmogus filmuojamas vienspalvio fono fone, o šis fonas vėliau pašalinamas. Šiame laboratoriniame darbe mokysime neuroninio tinklo modelį iškirpti žmogaus siluetą.

## Duomenų rinkinys

Naudosime [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) iš Kaggle. Atsisiųskite duomenų rinkinį iš Kaggle rankiniu būdu.

## Užrašinės paleidimas

Pradėkite laboratorinį darbą atidarę [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Išvada

Kūno segmentavimas yra tik viena iš dažnų užduočių, kurias galime atlikti su žmonių atvaizdais. Kitos svarbios užduotys yra **skeleto aptikimas** ir **pozos aptikimas**. Peržiūrėkite [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) biblioteką ir sužinokite, kaip šias užduotis galima įgyvendinti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->