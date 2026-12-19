# Introduksjon til datasyn

[Datasyn](https://wikipedia.org/wiki/Computer_vision) er et fagområde som har som mål å gjøre det mulig for datamaskiner å oppnå en avansert forståelse av digitale bilder. Dette er en ganske bred definisjon, fordi *forståelse* kan bety mange ulike ting, blant annet å finne et objekt i et bilde (**objektdeteksjon**)å forstå hva som skjer (**hendelsesdeteksjon**)å beskrive et bilde med tekst eller å rekonstruere en scene i 3D. Det finnes også spesielle oppgaver knyttet til bilder av mennesker: estimering av alder og følelser, ansiktsdeteksjon og identifisering samt estimering av 3D-positur, for å nevne noen.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/11)

En av de enkleste oppgavene innen datasyn er **bildeklassifisering**.

Datasyn regnes ofte som en gren av KI. I dag løses de fleste oppgaver innen datasyn ved hjelp av nevrale nettverk. Vi skal lære mer om den spesielle typen nevrale nettverk som brukes til datasyn, [konvolusjonelle nevrale nettverk](../07-ConvNets/README.md)i løpet av denne delen.

Før du sender bildet inn i et nevralt nettverk, kan det imidlertid i mange tilfeller være lurt å bruke noen algoritmiske teknikker for å forbedre bildet.

Det finnes flere Python-biblioteker for bildebehandling:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** kan brukes til å lese/og skrive ulike bildeformater. Det støtter også ffmpeg, et nyttig verktøy for å konvertere videorammer til bilder.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (også kjent som PIL) er litt kraftigere og støtter også noe bilderedigering, som morphing, palettjusteringer og mer.
* **[OpenCV](https://opencv.org/)** er et kraftig bildebibliotek skrevet i C++, som har blitt *de facto* standarden for bildebehandling. Det har et praktisk Python-grensesnitt.
* **[dlib](http://dlib.net/)** er et C++-bibliotek som implementerer mange maskinlæringsalgoritmer, inkludert noen av algoritmene innen datasyn. Det har også et Python-grensesnitt og kan brukes til krevende oppgaver som ansikts- og ansiktspunktsdeteksjon.

## OpenCV

[OpenCV](https://opencv.org/) regnes som *de facto* standarden for bildebehandling. Det inneholder mange nyttige algoritmer implementert i C++. Du kan også bruke OpenCV fra Python.

Et godt sted å lære OpenCV er [dette Learn OpenCV-kurset](https://learnopencv.com/getting-started-with-opencv/). I læreplanen vår er målet ikke å lære OpenCV, men å vise deg noen eksempler på når og hvordan det kan brukes.

### Laste inn bilder

Bilder i Python kan enkelt representeres som NumPy-arrays. Gråtonebilder med størrelsen 320 x 200 piksler lagres for eksempel i en array på 200 x 320, mens fargebilder med samme dimensjoner har formen 200 x 320 x 3 (for 3 fargekanaler). For å laste inn et bilde kan du bruke følgende kode:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradisjonelt bruker OpenCV BGR (blå-grønn-rød) -koding for fargebilder, mens resten av Python-verktøyene bruker den mer tradisjonelle RGB- (rød-grønn-blå)-kodingen. For at bildet skal se riktig ut, må du konvertere det til RGB-fargerommet, enten ved å bytte om dimensjoner i NumPy-arrayen eller ved å kalle en OpenCV-funksjon:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Den samme `cvtColor` funksjonen kan brukes til andre fargeromtransformasjoner, for eksempel til å konvertere et bilde til gråtoner eller til HSV- (fargetone-metning-verdi) -fargerommet.

Du kan også bruke OpenCV til å laste inn videorammer én etter én – et eksempel finner du i øvelsen [OpenCV-notatbok](OpenCV.ipynb).

### Bildebehandling

Før du gir et bilde til et nevralt nettverk, kan det være lurt å utføre flere forhåndsbehandlingstrinn. OpenCV kan gjøre mange ting, blant annet:

* **Endre størrelse** på bildet ved hjelp av `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Gjøre bildet uskarpt** ved hjelp av `im = cv2.medianBlur(im,3)` eller `im = cv2.GaussianBlur(im, (3,3), 0)`
* Endre **lysstyrke og kontrast** i bildet kan gjøres ved å manipulere NumPy-arrayen, som beskrevet [i dette Stackoverflow-innlegget](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Bruke [terskelverdier](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) ved å kalle `cv2.threshold`/`cv2.adaptiveThreshold` funksjoner, noe som ofte er å foretrekke fremfor å justere lysstyrke eller kontrast.
* Bruke ulike [transformasjoner](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) på bildet:
    - **[Affine transformasjoner](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** kan være nyttige hvis du må kombinere rotasjon, skalering og skjevstilling av bildet, og du kjenner kilde- og målposisjonene til tre punkter i bildet. Affine transformasjoner holder parallelle linjer parallelle.
    - **[Perspektivtransformasjoner](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** kan være nyttige når du kjenner kilde- og målposisjonene til fire punkter i bildet. Hvis du for eksempel tar et bilde av et rektangulært dokument med et smarttelefonkamera fra en vinkel, og vil lage et rektangulært bilde av selve dokumentet.
* Forstå bevegelse i bildet ved hjelp av **[optisk flyt](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Eksempler på bruk av datasyn

I vår [OpenCV-notatbok](OpenCV.ipynb)viser vi noen eksempler på hvordan datasyn kan brukes til å utføre bestemte oppgaver:

* **Forhåndsbehandling av et fotografi av en punktskriftbok**. Vi ser på hvordan vi kan bruke terskelverdier, funksjonsdeteksjon, perspektivtransformasjon og NumPy-manipuleringer for å skille ut individuelle punktskriftsymboler, slik at et nevralt nettverk kan klassifisere dem videre.

![Punktskriftsbilde](../../../../../translated_images/no/braille.341962ff76b1bd70.webp) | ![Forhåndsbehandlet punktskriftsbilde](../../../../../translated_images/no/braille-result.46530fea020b03c7.webp) | ![Punktskriftsymboler](../../../../../translated_images/no/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Bilde fra [OpenCV.ipynb](OpenCV.ipynb)

* **Registrere bevegelse i video ved hjelp av rammedifferanse**. Hvis kameraet står fast, bør rammene fra kamerafeeden være nokså like hverandre. Siden rammene representeres som arrayer, kan vi trekke arrayene for to påfølgende rammer fra hverandre for å finne pikselforskjellen. Den bør være liten for stillestående rammer og bli større når det er betydelig bevegelse i bildet.

![Bilde av videorammer og rammedifferanser](../../../../../translated_images/no/frame-difference.706f805491a0883c.webp)

> Bilde fra [OpenCV.ipynb](OpenCV.ipynb)

* **Registrere bevegelse ved hjelp av optisk flyt**. [Optisk flyt](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) gjør det mulig for oss å forstå hvordan individuelle piksler beveger seg mellom videorammer. Det finnes to typer optisk flyt:

   - **Tett optisk flyt** beregner vektorfeltet som viser hvor hver piksel beveger seg
   - **Sparsom optisk flyt** bygger på at man velger ut noen særegne trekk i bildet (f.eks. kanter)og sporer bevegelsesbanen deres fra ramme til ramme.

![Bilde av optisk flyt](../../../../../translated_images/no/optical.1f4a94464579a83a.webp)

> Bilde fra [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Eksempelnotatbøker: OpenCV [prøv OpenCV i praksis](OpenCV.ipynb)

La oss gjøre noen eksperimenter med OpenCV ved å utforske [OpenCV-notatboken](OpenCV.ipynb)

## Konklusjon

Noen ganger kan forholdsvis komplekse oppgaver som bevegelsesdeteksjon eller fingertuppdeteksjon løses utelukkende ved hjelp av datasyn. Derfor er det svært nyttig å kjenne til de grunnleggende teknikkene innen datasyn og hva biblioteker som OpenCV kan gjøre.

## 🚀 Utfordring

Se [denne videoen](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) fra AI Show for å lære om Cortic Tigers-prosjektet og hvordan de laget en blokkbasert løsning for å gjøre datasynoppgaver tilgjengelige for flere ved hjelp av en robot. Undersøk andre lignende prosjekter som hjelper nye elever med å komme i gang med fagfeltet.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Repetisjon og selvstudium

Les mer om optisk flyt [i denne flotte veiledningen](https://learnopencv.com/optical-flow-in-opencv/).

## [Oppgave](lab/README.md)

I denne labøvelsen skal du ta opp en video med enkle bevegelser. Målet er å hente ut bevegelsene opp/ned/venstre/høyre

<img src="../../../../../translated_images/no/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->