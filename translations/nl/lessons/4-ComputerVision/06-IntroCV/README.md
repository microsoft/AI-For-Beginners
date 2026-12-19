# Inleiding tot computervisie

[Computervisie](https://wikipedia.org/wiki/Computer_vision) is een vakgebied dat computers in staat wil stellen digitale afbeeldingen op hoog niveau te begrijpen. Dit is een vrij brede definitie, omdat *begrijpen* veel verschillende dingen kan betekenen, zoals het vinden van een object op een afbeelding (**objectdetectie**), begrijpen wat er gebeurt (**gebeurtenisdetectie**), een afbeelding in tekst beschrijven of een scène in 3D reconstrueren. Er zijn ook speciale taken die betrekking hebben op afbeeldingen van mensen: leeftijd en emoties schatten, gezichten detecteren en identificeren, en de 3D-pose schatten, om er maar een paar te noemen.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Een van de eenvoudigste taken van computervisie is **beeldclassificatie**.

Computervisie wordt vaak beschouwd als een onderdeel van AI. Tegenwoordig worden de meeste computervisietaken opgelost met neurale netwerken. We leren meer over het speciale type neurale netwerken dat voor computervisie wordt gebruikt, [convolutionele neurale netwerken](../07-ConvNets/README.md), verderop in dit onderdeel.

Voordat je de afbeelding aan een neuraal netwerk aanbiedt, is het in veel gevallen echter zinvol om algoritmische technieken te gebruiken om de afbeelding te verbeteren.

Er zijn verschillende Python-bibliotheken beschikbaar voor beeldverwerking:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** kan worden gebruikt voor het lezen en/schrijven van verschillende afbeeldingsindelingen. Het ondersteunt ook ffmpeg, een handig hulpmiddel om videoframes om te zetten in afbeeldingen.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (ook bekend als PIL) is iets krachtiger en ondersteunt ook beeldbewerking, zoals morphing, aanpassingen van het kleurenpalet en meer.
* **[OpenCV](https://opencv.org/)** is een krachtige, in C++ geschreven bibliotheek voor beeldverwerking, die de *de facto* standaard voor beeldverwerking is geworden. De bibliotheek heeft een handige Python-interface.
* **[dlib](http://dlib.net/)** is een C++-bibliotheek die veel machinelearningalgoritmen implementeert, waaronder enkele algoritmen voor computervisie. De bibliotheek heeft ook een Python-interface en kan worden gebruikt voor uitdagende taken zoals gezichts- en gezichtskenmerkdetectie.

## OpenCV

[OpenCV](https://opencv.org/) wordt beschouwd als de *de facto* standaard voor beeldverwerking. De bibliotheek bevat veel nuttige algoritmen die in C++ zijn geïmplementeerd. Je kunt OpenCV ook vanuit Python aanroepen.

Een goede plek om OpenCV te leren is [deze cursus over Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). In ons lesprogramma willen we OpenCV niet leren, maar je enkele voorbeelden laten zien van wanneer en hoe je het kunt gebruiken.

### Afbeeldingen laden

Afbeeldingen kunnen in Python handig worden weergegeven als NumPy-arrays. Grijswaardenafbeeldingen met een formaat van 320 x 200 pixels worden bijvoorbeeld opgeslagen in een array van 200 x 320, en kleurenafbeeldingen met dezelfde afmetingen hebben de vorm 200 x 320 x 3 (voor 3 kleurkanalen). Gebruik de volgende code om een afbeelding te laden:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Traditioneel gebruikt OpenCV BGR (Blauw-Groen-Rood) codering voor kleurenafbeeldingen, terwijl de andere Python-hulpmiddelen de meer gebruikelijke RGB- (Rood-Groen-Blauw)codering gebruiken. Om de afbeelding correct weer te geven, moet je deze omzetten naar de RGB-kleurruimte. Dat kan door de dimensies in de NumPy-array om te wisselen of door een OpenCV-functie aan te roepen:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Dezelfde `cvtColor` functie kan worden gebruikt voor andere omzettingen van kleurruimten, zoals het omzetten van een afbeelding naar grijswaarden of naar de HSV- (Tint-Verzadiging-Waarde) kleurruimte.

Je kunt OpenCV ook gebruiken om videobeelden frame voor frame te laden. Een voorbeeld vind je in de oefening [OpenCV-notebook](OpenCV.ipynb).

### Beeldverwerking

Voordat je een afbeelding aan een neuraal netwerk aanbiedt, wil je mogelijk enkele voorbewerkingsstappen uitvoeren. OpenCV kan veel dingen doen, waaronder:

* **Formaat wijzigen** van de afbeelding met `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Vervagen** van de afbeelding met `im = cv2.medianBlur(im,3)` of `im = cv2.GaussianBlur(im, (3,3), 0)`
* De **helderheid en het contrast** van de afbeelding aanpassen kan met bewerkingen op de NumPy-array, zoals beschreven [in deze Stack Overflow-notitie](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Drempelwaarden [instellen](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) door de `cv2.threshold`/`cv2.adaptiveThreshold` functies aan te roepen. Dit heeft vaak de voorkeur boven het aanpassen van de helderheid of het contrast.
* Verschillende [transformaties](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) op de afbeelding toepassen:
    - **[Affiene transformaties](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** kunnen nuttig zijn als je de afbeelding wilt roteren, van formaat wilt wijzigen en scheeftrekken, en de bron- en doelposities van drie punten in de afbeelding kent. Affiene transformaties houden parallelle lijnen parallel.
    - **[Perspectieftransformaties](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** kunnen nuttig zijn wanneer je de bron- en doelposities van 4 punten in de afbeelding kent. Stel bijvoorbeeld dat je met een smartphonecamera vanuit een bepaalde hoek een rechthoekig document fotografeert en vervolgens een rechthoekige afbeelding van het document zelf wilt maken.
* Beweging in de afbeelding begrijpen met behulp van **[optische stroming](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Voorbeelden van computervisie

In onze [OpenCV-notebook](OpenCV.ipynb)geven we enkele voorbeelden van taken waarvoor computervisie kan worden gebruikt:

* **Een foto van een brailleboek voorbewerken**. We laten zien hoe we drempelwaarden, kenmerkdetectie, perspectieftransformaties en NumPy-bewerkingen kunnen gebruiken om afzonderlijke braillesymbolen te scheiden, zodat ze daarna door een neuraal netwerk kunnen worden geclassificeerd.

![Brailleafbeelding](../../../../../translated_images/nl/braille.341962ff76b1bd70.webp) | ![Voorbewerkte brailleafbeelding](../../../../../translated_images/nl/braille-result.46530fea020b03c7.webp) | ![Braillesymbolen](../../../../../translated_images/nl/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Afbeelding uit [OpenCV.ipynb](OpenCV.ipynb)

* **Beweging in video detecteren met behulp van frameverschillen**. Als de camera vaststaat, zouden de frames van de camerabeelden sterk op elkaar moeten lijken. Omdat frames worden weergegeven als arrays, krijgen we de pixelverschillen door de arrays van twee opeenvolgende frames van elkaar af te trekken. Die verschillen zouden klein moeten zijn bij statische frames en groter worden zodra er aanzienlijke beweging in de afbeelding plaatsvindt.

![Afbeelding van videoframes en frameverschillen](../../../../../translated_images/nl/frame-difference.706f805491a0883c.webp)

> Afbeelding uit [OpenCV.ipynb](OpenCV.ipynb)

* **Beweging detecteren met behulp van optische stroming**. [Optische stroming](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) laat ons begrijpen hoe afzonderlijke pixels zich verplaatsen tussen videoframes. Er zijn twee soorten optische stroming:

   - **Dichte optische stroming** berekent het vectorveld dat voor elke pixel aangeeft waarheen die beweegt
   - **Schaarse optische stroming** is gebaseerd op het selecteren van enkele opvallende kenmerken in de afbeelding (bijvoorbeeld randen), en het volgen van hun traject van frame tot frame.

![Afbeelding van optische stroming](../../../../../translated_images/nl/optical.1f4a94464579a83a.webp)

> Afbeelding uit [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Voorbeeldnotebooks: OpenCV [probeer OpenCV in actie](OpenCV.ipynb)

Laten we experimenteren met OpenCV door de [OpenCV-notebook](OpenCV.ipynb)

## Conclusie

Soms kunnen relatief complexe taken, zoals bewegingsdetectie of vingertopdetectie, volledig met computervisie worden opgelost. Daarom is het erg nuttig om de basistechnieken van computervisie te kennen en te weten wat bibliotheken zoals OpenCV kunnen doen.

## 🚀 Uitdaging

Bekijk [deze video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) van de AI Show om meer te leren over het project Cortic Tigers en hoe ze een op blokken gebaseerde oplossing hebben gebouwd om computervisietaken via een robot toegankelijker te maken. Doe onderzoek naar andere soortgelijke projecten die nieuwe leerlingen helpen hun weg in dit vakgebied te vinden.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Herhaling en zelfstudie

Lees meer over optische stroming [in deze uitstekende tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Opdracht](lab/README.md)

In dit practicum maak je een video met eenvoudige gebaren. Je doel is om de bewegingen omhoog,/omlaag/naar links/naar rechts

<img src="../../../../../translated_images/nl/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->