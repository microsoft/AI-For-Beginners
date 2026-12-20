# Introduktion till datorseende

[Datorseende](https://wikipedia.org/wiki/Computer_vision) är ett ämnesområde vars mål är att göra det möjligt för datorer att få en övergripande förståelse av digitala bilder. Det här är en ganska bred definition, eftersom *förståelse* kan betyda många olika saker, däribland att hitta ett objekt i en bild (**objektdetektering**), förstå vad som händer (**händelsedetektering**), beskriva en bild i text eller återskapa en scen i 3D. Det finns också särskilda uppgifter som rör bilder av människor: ålders- och känsloidentifiering, ansiktsdetektering och identifiering samt uppskattning av 3D-position, för att nämna några.

## [Förberedande quiz](https://ff-quizzes.netlify.app/en/ai/quiz/11)

En av de enklaste uppgifterna inom datorseende är **bildklassificering**.

Datorseende betraktas ofta som en gren av AI. Numera löses de flesta uppgifter inom datorseende med hjälp av neurala nätverk. Vi kommer att lära oss mer om den särskilda typ av neurala nätverk som används för datorseende, [konvolutionella neurala nätverk](../07-ConvNets/README.md), i det här avsnittet.

Innan du skickar bilden till ett neuralt nätverk är det dock i många fall klokt att använda vissa algoritmiska tekniker för att förbättra bilden.

Det finns flera Python-bibliotek för bildbehandling:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** kan användas för att läsa/och skriva olika bildformat. Det stöder även ffmpeg, ett användbart verktyg för att konvertera videobildrutor till bilder.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (även känt som PIL) är lite kraftfullare och stöder även viss bildmanipulering, till exempel morphing, palettjusteringar med mera.
* **[OpenCV](https://opencv.org/)** är ett kraftfullt bildbehandlingsbibliotek skrivet i C++, som har blivit *de facto* standard för bildbehandling. Det har ett smidigt Python-gränssnitt.
* **[dlib](http://dlib.net/)** är ett C++-bibliotek som implementerar många maskininlärningsalgoritmer, däribland vissa algoritmer för datorseende. Det har också ett Python-gränssnitt och kan användas för krävande uppgifter som ansikts- och ansiktslandmärkesdetektering.

## OpenCV

[OpenCV](https://opencv.org/) anses vara den *de facto* standardlösningen för bildbehandling. Det innehåller många användbara algoritmer som implementerats i C++. Du kan även anropa OpenCV från Python.

Ett bra ställe att lära sig OpenCV är [den här Learn OpenCV-kursen](https://learnopencv.com/getting-started-with-opencv/). I vår läroplan är målet inte att lära sig OpenCV, utan att visa några exempel på när det kan användas och hur.

### Läsa in bilder

Bilder i Python kan enkelt representeras som NumPy-arrayer. Gråskalebilder med storleken 320x200 pixlar lagras till exempel i en array med storleken 200x320, och färgbilder med samma mått får formen 200x320x3 (för 3 färgkanaler). Använd följande kod för att läsa in en bild:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Traditionellt använder OpenCV BGR (blå-grön-röd) kodning för färgbilder, medan övriga Python-verktyg använder den mer traditionella RGB- (röd-grön-blå)kodningen. För att bilden ska se rätt ut måste du konvertera den till RGB-färgrymden, antingen genom att byta plats på dimensionerna i NumPy-arrayen eller genom att anropa en OpenCV-funktion:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Samma `cvtColor` funktion kan användas för att utföra andra färgrymdstransformationer, till exempel att konvertera en bild till gråskala eller till HSV- (nyans-mättnad-värde) färgrymden.

Du kan också använda OpenCV för att läsa in en videobildruta i taget – ett exempel finns i övningen [OpenCV Notebook](OpenCV.ipynb).

### Bildbehandling

Innan du matar in en bild i ett neuralt nätverk kanske du vill tillämpa flera förbehandlingssteg. OpenCV kan göra många saker, bland annat:

* **Ändra storlek på** bilden med `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Göra bilden suddig** med `im = cv2.medianBlur(im,3)` eller `im = cv2.GaussianBlur(im, (3,3), 0)`
* Ändra **ljusstyrka och kontrast** på bilden kan göras genom att manipulera NumPy-arrayer, enligt beskrivningen [i den här Stack Overflow-anteckningen](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Använda [tröskelvärdesbildning](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) genom att anropa `cv2.threshold`/`cv2.adaptiveThreshold` funktioner, vilket ofta är att föredra framför att justera ljusstyrkan eller kontrasten.
* Tillämpa olika [transformationer](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) på bilden:
    - **[Affina transformationer](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** kan vara användbara om du behöver kombinera rotation, storleksändring och skevning av bilden och känner till käll- och målpositionerna för tre punkter i bilden. Affina transformationer bevarar parallella linjer.
    - **[Perspektivtransformationer](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** kan vara användbara när du känner till käll- och målpositionerna för fyra punkter i bilden. Om du till exempel fotograferar ett rektangulärt dokument med en smartphonekamera från en viss vinkel och vill skapa en rektangulär bild av själva dokumentet.
* Förstå rörelser i bilden med hjälp av **[optiskt flöde](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Exempel på användning av datorseende

I vår [OpenCV Notebook](OpenCV.ipynb)ger vi några exempel på uppgifter som datorseende kan användas till:

* **Förbehandling av ett fotografi av en punktskriftsbok**. Vi fokuserar på hur tröskelvärdesbildning, egenskapsdetektering, perspektivtransformation och NumPy-manipuleringar kan användas för att separera enskilda punktskriftssymboler, så att de kan klassificeras vidare av ett neuralt nätverk.

![Punktskriftsbild](../../../../../translated_images/sv/braille.341962ff76b1bd70.webp) | ![Förbehandlad punktskriftsbild](../../../../../translated_images/sv/braille-result.46530fea020b03c7.webp) | ![Punktskriftssymboler](../../../../../translated_images/sv/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Bild från [OpenCV.ipynb](OpenCV.ipynb)

* **Rörelsedetektering i video med hjälp av bildrutskillnader**. Om kameran står stilla bör bildrutorna från kameran vara ganska lika varandra. Eftersom bildrutorna representeras som arrayer får vi fram pixelskillnaden genom att helt enkelt subtrahera arrayerna för två på varandra följande bildrutor. Skillnaden bör vara liten för stillastående bildrutor och öka när det förekommer betydande rörelser i bilden.

![Bild av videobildrutor och skillnader mellan bildrutor](../../../../../translated_images/sv/frame-difference.706f805491a0883c.webp)

> Bild från [OpenCV.ipynb](OpenCV.ipynb)

* **Rörelsedetektering med optiskt flöde**. [Optiskt flöde](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) gör det möjligt att förstå hur enskilda pixlar rör sig mellan videobildrutor. Det finns två typer av optiskt flöde:

   - **Tätt optiskt flöde** beräknar det vektorfält som visar i vilken riktning varje pixel rör sig
   - **Glest optiskt flöde** bygger på att man väljer ut några särskiljande egenskaper i bilden (t.ex. kanter)och följer deras bana från bildruta till bildruta.

![Bild av optiskt flöde](../../../../../translated_images/sv/optical.1f4a94464579a83a.webp)

> Bild från [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Exempelanteckningsböcker: OpenCV [prova OpenCV i praktiken](OpenCV.ipynb)

Låt oss experimentera med OpenCV genom att utforska [OpenCV Notebook](OpenCV.ipynb)

## Sammanfattning

Ibland kan relativt komplexa uppgifter, som rörelsedetektering eller fingertoppsdetektering, lösas enbart med datorseende. Därför är det mycket användbart att känna till grundläggande tekniker inom datorseende och vad bibliotek som OpenCV kan göra.

## 🚀 Utmaning

Titta på [den här videon](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) från AI Show för att lära dig mer om projektet Cortic Tigers och hur de byggde en blockbaserad lösning för att göra datorseendeuppgifter tillgängliga för fler med hjälp av en robot. Ta reda på mer om andra liknande projekt som hjälper nya elever att komma in i området.

## [Avslutande quiz](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Repetition och självstudier

Läs mer om optiskt flöde [i den här utmärkta handledningen](https://learnopencv.com/optical-flow-in-opencv/).

## [Uppgift](lab/README.md)

I den här laborationen får du en video med enkla gester. Målet är att extrahera rörelserna uppåt,/nedåt,/åt vänster/och åt höger med hjälp av optiskt flöde.

<img src="../../../../../translated_images/sv/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->