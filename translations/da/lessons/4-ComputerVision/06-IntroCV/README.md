# Introduktion til computervision

[Computervision](https://wikipedia.org/wiki/Computer_vision) er en disciplin, hvis mål er at gøre det muligt for computere at opnå en højniveauforståelse af digitale billeder. Dette er en ret bred definition, fordi *forståelse* kan betyde mange forskellige ting, herunder at finde et objekt på et billede (**objektgenkendelse**), at forstå, hvad der sker (**hændelsesgenkendelse**), at beskrive et billede med tekst eller at rekonstruere en scene i 3D. Der findes også særlige opgaver relateret til billeder af mennesker: alders- og følelsesestimering, ansigtsgenkendelse og -identifikation samt estimering af 3D-positur, for blot at nævne nogle få.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/11)

En af de enkleste opgaver inden for computervision er **billedklassifikation**.

Computervision betragtes ofte som en gren af AI. I dag løses de fleste opgaver inden for computervision ved hjælp af neurale netværk. Vi lærer mere om den særlige type neurale netværk, der bruges til computervision, [konvolutionelle neurale netværk](../07-ConvNets/README.md), i løbet af dette afsnit.

Inden du sender billedet til et neuralt netværk, giver det dog i mange tilfælde mening at bruge nogle algoritmiske teknikker til at forbedre billedet.

Der findes flere Python-biblioteker til billedbehandling:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** kan bruges til at læse/og skrive forskellige billedformater. Det understøtter også ffmpeg, et nyttigt værktøj til at konvertere videobilleder til billeder.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (også kendt som PIL) er lidt mere avanceret og understøtter også billedmanipulation, såsom morphing, justering af palet og meget mere.
* **[OpenCV](https://opencv.org/)** er et effektivt billedbehandlingsbibliotek skrevet i C++, som er blevet *de facto* standarden for billedbehandling. Det har en praktisk Python-grænseflade.
* **[dlib](http://dlib.net/)** er et C++-bibliotek, der implementerer mange maskinlæringsalgoritmer, herunder nogle af algoritmerne inden for computervision. Det har også en Python-grænseflade og kan bruges til krævende opgaver såsom ansigtsgenkendelse og registrering af ansigtslandmærker.

## OpenCV

[OpenCV](https://opencv.org/) betragtes som *de facto* standarden for billedbehandling. Det indeholder mange nyttige algoritmer, der er implementeret i C++. Du kan også kalde OpenCV fra Python.

Et godt sted at lære OpenCV er [dette Learn OpenCV-kursus](https://learnopencv.com/getting-started-with-opencv/). I vores pensum er målet ikke at lære OpenCV, men at vise dig nogle eksempler på, hvornår og hvordan det kan bruges.

### Indlæsning af billeder

Billeder i Python kan nemt repræsenteres af NumPy-arrays. For eksempel gemmes gråtonebilleder med størrelsen 320x200 pixels i et array på 200x320, og farvebilleder med samme dimensioner har formen 200x320x3 (for 3 farvekanaler). For at indlæse et billede kan du bruge følgende kode:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Traditionelt bruger OpenCV BGR (Blå-Grøn-Rød) kodning til farvebilleder, mens de øvrige Python-værktøjer bruger den mere traditionelle RGB (Rød-Grøn-Blå). For at billedet skal se rigtigt ud, skal du konvertere det til RGB-farverummet, enten ved at bytte om på dimensionerne i NumPy-arrayet eller ved at kalde en OpenCV-funktion:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Den samme `cvtColor` funktion kan bruges til at udføre andre farverumskonverteringer, såsom at konvertere et billede til gråtone eller til HSV- (Farvetone-Mætning-Værdi) farverummet.

Du kan også bruge OpenCV til at indlæse video billede for billede – et eksempel findes i øvelsen [OpenCV Notebook](OpenCV.ipynb).

### Billedbehandling

Før du sender et billede til et neuralt netværk, vil du måske anvende flere forbehandlingstrin. OpenCV kan udføre mange ting, herunder:

* **Ændring af størrelse** på billedet ved hjælp af `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Sløring** af billedet ved hjælp af `im = cv2.medianBlur(im,3)` eller `im = cv2.GaussianBlur(im, (3,3), 0)`
* Ændring af **lysstyrke og kontrast** på billedet kan udføres ved at manipulere NumPy-arrays, som beskrevet [i denne Stackoverflow-note](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Brug af [tærskelværdi](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) ved at kalde `cv2.threshold`/`cv2.adaptiveThreshold` funktioner, hvilket ofte er at foretrække frem for at justere lysstyrke eller kontrast.
* Anvendelse af forskellige [transformationer](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) på billedet:
    - **[Affine transformationer](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** kan være nyttige, hvis du skal kombinere rotation, størrelsesændring og skævvridning af billedet, og du kender kilde- og destinationspositionerne for tre punkter i billedet. Affine transformationer bevarer parallelle linjer som parallelle.
    - **[Perspektivtransformationer](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** kan være nyttige, når du kender kilde- og destinationspositionerne for 4 punkter i billedet. Hvis du for eksempel tager et billede af et rektangulært dokument med et smartphonekamera fra en vinkel og vil skabe et rektangulært billede af selve dokumentet.
* Forståelse af bevægelser i billedet ved hjælp af **[optisk flow](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Eksempler på brug af computervision

I vores [OpenCV Notebook](OpenCV.ipynb)giver vi nogle eksempler på, hvordan computervision kan bruges til at udføre bestemte opgaver:

* **Forbehandling af et fotografi af en punktskriftbog**. Vi fokuserer på, hvordan vi kan bruge tærskelværdier, funktionsdetektion, perspektivtransformation og NumPy-manipulationer til at adskille de enkelte punktskriftsymboler, så et neuralt netværk efterfølgende kan klassificere dem.

![Billede af punktskrift](../../../../../translated_images/da/braille.341962ff76b1bd70.webp) | ![Forbehandlet billede af punktskrift](../../../../../translated_images/da/braille-result.46530fea020b03c7.webp) | ![Punktskriftsymboler](../../../../../translated_images/da/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Billede fra [OpenCV.ipynb](OpenCV.ipynb)

* **Registrering af bevægelse i video ved hjælp af frame-differens**. Hvis kameraet står stille, bør billederne fra kamerafeedet ligne hinanden ret meget. Da billeder repræsenteres som arrays, får vi pixelafvigelsen ved blot at trække to efterfølgende arrays fra hinanden. Den bør være lille for statiske billeder og blive større, når der er betydelig bevægelse i billedet.

![Billede af videobilleder og framedifferenser](../../../../../translated_images/da/frame-difference.706f805491a0883c.webp)

> Billede fra [OpenCV.ipynb](OpenCV.ipynb)

* **Registrering af bevægelse ved hjælp af optisk flow**. [Optisk flow](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) gør det muligt for os at forstå, hvordan de enkelte pixels i videobilleder bevæger sig. Der findes to typer optisk flow:

   - **Tæt optisk flow** beregner det vektorfelt, der for hver pixel viser, hvor den bevæger sig hen
   - **Sparsomt optisk flow** baseres på at udvælge nogle karakteristiske træk i billedet (f.eks. kanter), og beregne deres bane fra billede til billede.

![Billede af optisk flow](../../../../../translated_images/da/optical.1f4a94464579a83a.webp)

> Billede fra [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Eksempelnotebooks: OpenCV [prøv OpenCV i praksis](OpenCV.ipynb)

Lad os lave nogle eksperimenter med OpenCV ved at udforske [OpenCV Notebook](OpenCV.ipynb)

## Konklusion

Nogle gange kan relativt komplekse opgaver såsom bevægelsesregistrering eller registrering af fingerspidser løses udelukkende med computervision. Derfor er det meget nyttigt at kende de grundlæggende teknikker inden for computervision, og hvad biblioteker som OpenCV kan gøre.

## 🚀 Udfordring

Se [denne video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) fra AI Show for at lære om projektet Cortic Tigers, og hvordan de byggede en blokbaseret løsning til at demokratisere computervisionsopgaver ved hjælp af en robot. Undersøg andre lignende projekter, der hjælper nye elever med at komme ind på området.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Gennemgang og selvstudium

Læs mere om optisk flow [i denne fremragende vejledning](https://learnopencv.com/optical-flow-in-opencv/).

## [Opgave](lab/README.md)

I denne øvelse skal du bruge en video med enkle bevægelser, og dit mål er at udtrække bevægelserne op/ned/til venstre/til højre ved hjælp af optisk flow.

<img src="../../../../../translated_images/da/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->