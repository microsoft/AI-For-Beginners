# Judesio aptikimas naudojant optinį srautą

Laboratorinis darbas pagal [„AI for Beginners“ mokymo programą](https://aka.ms/ai-beginners).

## Užduotis

Peržiūrėkite [šį vaizdo įrašą](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), kuriame žmogaus delnas juda į kairę/į dešinę/aukštyn/žemyn nejudančiame fone.

<img src="../../../../../../translated_images/lt/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

**Jūsų tikslas** būtų gebėti naudoti optinį srautą ir nustatyti, kuriose vaizdo įrašo dalyse vyksta judesiai aukštyn/žemyn/į kairę/į dešinę.

**Papildomas tikslas** būtų iš tikrųjų sekti delno/ir pirštų judesius pagal odos atspalvį, kaip aprašyta [šiame tinklaraščio įraše](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) arba [čia.](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## Pradinis bloknotas

Pradėkite laboratorinį darbą atidarę [MovementDetection.ipynb](MovementDetection.ipynb)

## Pagrindinė mintis

Kartais gana sudėtingas užduotis, pavyzdžiui, judesio ar pirštų galiukų aptikimą, galima išspręsti vien kompiuterine rega. Todėl labai naudinga žinoti, ką gali tokios bibliotekos kaip OpenCV.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->