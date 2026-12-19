# Įvadas į kompiuterinę regą

[Kompiuterinė rega](https://wikipedia.org/wiki/Computer_vision) yra sritis, kurios tikslas – suteikti kompiuteriams galimybę aukštu lygiu suprasti skaitmeninius vaizdus. Tai gana platus apibrėžimas, nes *supratimas* gali reikšti daug skirtingų dalykų, įskaitant objekto radimą paveikslėlyje (**objektų aptikimas**), supratimas, kas vyksta (**įvykių aptikimas**), paveikslėlio aprašymas tekstu arba scenos atkūrimas 3D formatu. Taip pat yra specialių užduočių, susijusių su žmonių atvaizdais: amžiaus ir emocijų įvertinimas, veidų aptikimas ir atpažinimas bei 3D pozos įvertinimas – tai tik keletas pavyzdžių.

## [Pasitikrinkite žinias prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Viena paprasčiausių kompiuterinės regos užduočių yra **vaizdų klasifikavimas**.

Kompiuterinė rega dažnai laikoma dirbtinio intelekto šaka. Šiais laikais dauguma kompiuterinės regos užduočių sprendžiamos naudojant neuroninius tinklus. Daugiau sužinosime apie specialų neuroninių tinklų tipą, naudojamą kompiuterinei regai, – [konvoliucinius neuroninius tinklus](../07-ConvNets/README.md), šiame skyriuje.

Tačiau prieš perduodant vaizdą neuroniniam tinklui, daugeliu atvejų verta pasitelkti algoritminius metodus vaizdui pagerinti.

Yra keletas vaizdų apdorojimo bibliotekų, skirtų Python:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** galima naudoti įvairių formatų vaizdams skaityti/ir rašyti. Ji taip pat palaiko ffmpeg – naudingą įrankį vaizdo įrašo kadrams paversti vaizdais.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (dar žinoma kaip PIL) yra šiek tiek galingesnė ir palaiko kai kurias vaizdų manipuliavimo funkcijas, pavyzdžiui, morfavimą, spalvų paletės koregavimą ir kt.
* **[OpenCV](https://opencv.org/)** yra galinga vaizdų apdorojimo biblioteka, parašyta C++, tapusi *faktiškai* vaizdų apdorojimo standartu. Ji turi patogią Python sąsają.
* **[dlib](http://dlib.net/)** yra C++ biblioteka, kurioje įgyvendinta daug mašininio mokymosi algoritmų, įskaitant kai kuriuos kompiuterinės regos algoritmus. Ji taip pat turi Python sąsają ir gali būti naudojama sudėtingoms užduotims, pavyzdžiui, veidams ir veido orientyrams aptikti.

## OpenCV

[OpenCV](https://opencv.org/) laikoma *faktiniu* vaizdų apdorojimo standartu. Joje yra daug naudingų C++ įgyvendintų algoritmų. OpenCV galima iškviesti ir iš Python.

Puiki vieta mokytis OpenCV yra [šis „Learn OpenCV“ kursas](https://learnopencv.com/getting-started-with-opencv/). Mūsų mokymo programos tikslas nėra išmokyti OpenCV, bet parodyti keletą pavyzdžių, kaip ir kada ją galima naudoti.

### Vaizdų įkėlimas

Python vaizdus patogu vaizduoti NumPy masyvais. Pavyzdžiui, 320x200 pikselių pilkų atspalvių vaizdas būtų saugomas 200x320 masyve, o tokio paties dydžio spalvoto vaizdo forma būtų 200x320x3 (spalvų kanalams). Vaizdą įkelti galima naudojant šį kodą:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradiciškai OpenCV naudoja BGR (Mėlyna-Žalia-Raudona) spalvotų vaizdų kodavimą, o kituose Python įrankiuose naudojamas įprastesnis RGB (Raudona-Žalia-Mėlyna)formatas. Kad vaizdas atrodytų tinkamai, reikia jį konvertuoti į RGB spalvų erdvę: galima sukeisti NumPy masyvo matmenis arba iškviesti OpenCV funkciją:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Ta pačia `cvtColor` funkcija galima atlikti ir kitas spalvų erdvės transformacijas, pavyzdžiui, konvertuoti vaizdą į pilkų atspalvių arba HSV (Atspalvis-Sodrumas-Šviesis) spalvų erdvę.

OpenCV taip pat galima naudoti vaizdo įrašui įkelti kadras po kadro – pavyzdys pateiktas užduotyje [OpenCV užrašinė](OpenCV.ipynb).

### Vaizdų apdorojimas

Prieš perduodant vaizdą neuroniniam tinklui, gali prireikti atlikti kelis paruošiamojo apdorojimo veiksmus. OpenCV leidžia atlikti daug veiksmų, įskaitant:

* **Dydžio keitimą** vaizdo naudojant `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Suliejimą** vaizdo naudojant `im = cv2.medianBlur(im,3)` arba `im = cv2.GaussianBlur(im, (3,3), 0)`
* Vaizdo **šviesumą ir kontrastą** galima pakeisti manipuliuojant NumPy masyvu, kaip aprašyta [šiame „Stackoverflow“ įraše](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Pritaikant [slenkstinį apdorojimą](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) iškviečiant `cv2.threshold`/`cv2.adaptiveThreshold` funkcijas, o tai dažnai yra geriau nei keisti šviesumą ar kontrastą.
* Taikant įvairias [transformacijas](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) vaizdui:
    - **[Afiniosios transformacijos](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** gali būti naudingos, jei reikia pasukti, pakeisti vaizdo dydį ir jį iškreipti, o paveikslėlyje žinomos trijų taškų pradinės ir galutinės padėtys. Afiniosios transformacijos išsaugo lygiagretumą: lygiagrečios tiesės lieka lygiagrečios.
    - **[Perspektyvos transformacijos](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** gali būti naudingos, kai žinomos keturių taškų pradinės ir galutinės padėtys paveikslėlyje. Pavyzdžiui, jei išmaniojo telefono kamera fotografuojate stačiakampį dokumentą kampu ir norite gauti stačiakampį paties dokumento vaizdą.
* Judesio vaizde supratimas naudojant **[optinį srautą](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Kompiuterinės regos taikymo pavyzdžiai

Mūsų [OpenCV užrašinėje](OpenCV.ipynb)pateikiame keletą pavyzdžių, kaip kompiuterinę regą galima taikyti konkrečioms užduotims atlikti:

* **Brailio rašto knygos nuotraukos paruošiamasis apdorojimas**. Parodome, kaip slenkstinį apdorojimą, požymių aptikimą, perspektyvos transformaciją ir NumPy manipuliacijas galima panaudoti atskiriems Brailio rašto simboliams išskirti, kad neuroninis tinklas galėtų juos toliau klasifikuoti.

![Brailio rašto vaizdas](../../../../../translated_images/lt/braille.341962ff76b1bd70.webp) | ![Iš anksto apdorotas Brailio rašto vaizdas](../../../../../translated_images/lt/braille-result.46530fea020b03c7.webp) | ![Brailio rašto simboliai](../../../../../translated_images/lt/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Vaizdas iš [OpenCV.ipynb](OpenCV.ipynb)

* **Judesio vaizdo įraše aptikimas pagal kadrų skirtumus**. Jei kamera nejuda, jos vaizdo srauto kadrai turėtų būti gana panašūs. Kadangi kadrai vaizduojami kaip masyvai, atėmę dviejų gretimų kadrų masyvus gausime pikselių skirtumą. Statiškuose kadruose jis turėtų būti mažas, o vaizdui pastebimai judant – didesnis.

![Vaizdo įrašo kadrų ir jų skirtumų vaizdas](../../../../../translated_images/lt/frame-difference.706f805491a0883c.webp)

> Vaizdas iš [OpenCV.ipynb](OpenCV.ipynb)

* **Judesio aptikimas naudojant optinį srautą**. [Optinis srautas](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) leidžia suprasti, kaip juda atskiri vaizdo įrašo kadrų pikseliai. Yra du optinio srauto tipai:

   - **Tankusis optinis srautas** apskaičiuoja vektorių lauką, kuris kiekvienam pikseliui nurodo, kur jis juda
   - **Retasis optinis srautas** grindžiamas išskirtinių vaizdo požymių, (pvz., briaunų,)paėmimu ir jų trajektorijų sudarymu iš kadro į kadrą.

![Optinio srauto vaizdas](../../../../../translated_images/lt/optical.1f4a94464579a83a.webp)

> Vaizdas iš [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Pavyzdinės užrašinės: OpenCV [išbandykite OpenCV praktiškai](OpenCV.ipynb)

Atlikime keletą eksperimentų su OpenCV ir panagrinėkime [OpenCV užrašinę](OpenCV.ipynb)

## Išvados

Kartais gana sudėtingas užduotis, pavyzdžiui, judesio ar piršto galiuko aptikimą, galima atlikti vien kompiuterinės regos priemonėmis. Todėl labai naudinga išmanyti pagrindinius kompiuterinės regos metodus ir žinoti, ką gali tokios bibliotekos kaip OpenCV.

## 🚀 Iššūkis

Peržiūrėkite [šį vaizdo įrašą](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) iš laidos „AI Show“, kad sužinotumėte apie „Cortik Tigers“ projektą ir kaip jo kūrėjai, naudodami robotą, sukūrė blokais grindžiamą sprendimą, leidžiantį visiems lengviau naudoti kompiuterinės regos užduotis. Pasidomėkite kitais panašiais projektais, padedančiais naujiems besimokantiesiems įsitraukti į šią sritį.

## [Pasitikrinkite žinias po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Apžvalga ir savarankiškas mokymasis

Skaitykite daugiau apie optinį srautą [šioje puikioje pamokoje](https://learnopencv.com/optical-flow-in-opencv/).

## [Užduotis](lab/README.md)

Šiame laboratoriniame darbe paimsite vaizdo įrašą su paprastais gestais, o jūsų tikslas – optiniu srautu išskirti judesius aukštyn/žemyn/kairėn/dešinėn

<img src="../../../../../translated_images/lt/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->