# Einführung in Computer Vision

[Computer Vision](https://wikipedia.org/wiki/Computer_vision) ist eine Disziplin, deren Ziel es ist, Computern ein umfassendes Verständnis digitaler Bilder zu ermöglichen. Das ist eine recht weit gefasste Definition, denn *Verständnis* kann vieles bedeuten, etwa ein Objekt auf einem Bild zu finden (**Objekterkennung**), zu verstehen, was gerade geschieht (**Ereigniserkennung**), ein Bild in Text zu beschreiben oder eine Szene in 3D zu rekonstruieren. Es gibt außerdem spezielle Aufgaben im Zusammenhang mit Bildern von Menschen: Alter und Emotionen schätzen, Gesichter erkennen und identifizieren sowie die 3D-Pose schätzen, um nur einige zu nennen.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Eine der einfachsten Aufgaben der Computer Vision ist die **Bildklassifizierung**.

Computer Vision wird oft als Teilgebiet der KI betrachtet. Heutzutage werden die meisten Aufgaben der Computer Vision mithilfe neuronaler Netze gelöst. In diesem Abschnitt erfahren wir mehr über den speziellen Typ neuronaler Netze, der für Computer Vision verwendet wird: [konvolutionale neuronale Netze](../07-ConvNets/README.md).

Bevor du das Bild jedoch an ein neuronales Netz übergibst, ist es in vielen Fällen sinnvoll, das Bild mithilfe einiger algorithmischer Verfahren zu verbessern.

Für die Bildverarbeitung stehen mehrere Python-Bibliotheken zur Verfügung:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** kann zum Lesen/und Schreiben verschiedener Bildformate verwendet werden. Es unterstützt außerdem ffmpeg, ein nützliches Tool zum Umwandeln von Videoframes in Bilder.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (auch bekannt als PIL) ist etwas leistungsfähiger und unterstützt außerdem Bildbearbeitung, etwa Morphing, Palettenanpassungen und vieles mehr.
* **[OpenCV](https://opencv.org/)** ist eine leistungsstarke, in C++ geschriebene Bildverarbeitungsbibliothek, die zum *De-facto* Standard für die Bildverarbeitung geworden ist. Sie bietet eine praktische Python-Schnittstelle.
* **[dlib](http://dlib.net/)** ist eine C++-Bibliothek, die zahlreiche Algorithmen des maschinellen Lernens implementiert, darunter auch einige Algorithmen der Computer Vision. Sie verfügt ebenfalls über eine Python-Schnittstelle und kann für anspruchsvolle Aufgaben wie die Erkennung von Gesichtern und Gesichtsmerkmalen verwendet werden.

## OpenCV

[OpenCV](https://opencv.org/) gilt als *De-facto* Standard für die Bildverarbeitung. Es enthält zahlreiche nützliche Algorithmen, die in C++ implementiert sind. Du kannst OpenCV auch aus Python heraus aufrufen.

Ein guter Einstieg in OpenCV ist [dieser Learn-OpenCV-Kurs](https://learnopencv.com/getting-started-with-opencv/). In unserem Lehrplan wollen wir OpenCV nicht erlernen, sondern dir anhand einiger Beispiele zeigen, wann und wie es eingesetzt werden kann.

### Bilder laden

Bilder lassen sich in Python bequem durch NumPy-Arrays darstellen. Graustufenbilder mit einer Größe von 320x200 Pixeln würden beispielsweise in einem Array der Form 200x320 gespeichert, während Farbbilder derselben Größe die Form 200x320x3 hätten (für 3 Farbkanäle). Um ein Bild zu laden, kannst du den folgenden Code verwenden:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Traditionell verwendet OpenCV für Farbbilder die BGR (Blau-Grün-Rot) -Kodierung, während die übrigen Python-Tools das geläufigere RGB (Rot-Grün-Blau)verwenden. Damit das Bild korrekt aussieht, musst du es in den RGB-Farbraum umwandeln, entweder indem du die Dimensionen im NumPy-Array vertauschst oder eine OpenCV-Funktion aufrufst:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Dieselbe `cvtColor` Funktion kann auch für andere Farbraumtransformationen verwendet werden, etwa um ein Bild in Graustufen oder in den HSV-Farbraum (Farbton-Sättigung-Wert) umzuwandeln.

Du kannst OpenCV auch verwenden, um ein Video Frame für Frame zu laden – ein Beispiel findest du in der Übung [OpenCV-Notebook](OpenCV.ipynb).

### Bildverarbeitung

Bevor du ein Bild in ein neuronales Netz einspeist, möchtest du vielleicht einige Vorverarbeitungsschritte anwenden. OpenCV kann viele Dinge erledigen, darunter:

* **Größenänderung** des Bildes mithilfe von `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Weichzeichnen** des Bildes mithilfe von `im = cv2.medianBlur(im,3)` oder `im = cv2.GaussianBlur(im, (3,3), 0)`
* Das Ändern der **Helligkeit und des Kontrasts** des Bildes lässt sich durch Manipulationen des NumPy-Arrays erreichen, wie [in diesem Stackoverflow-Beitrag beschrieben](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Verwendung von [Schwellwertverfahren](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) durch Aufrufen von `cv2.threshold`/`cv2.adaptiveThreshold` Funktionen, was häufig dem Anpassen von Helligkeit oder Kontrast vorzuziehen ist.
* Anwenden verschiedener [Transformationen](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) auf das Bild:
    - **[Affine Transformationen](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** können nützlich sein, wenn du Drehung, Größenänderung und Scherung des Bildes kombinieren musst und die Ausgangs- und Zielpositionen von drei Punkten im Bild kennst. Affine Transformationen erhalten parallele Linien parallel.
    - **[Perspektivische Transformationen](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** können nützlich sein, wenn du die Ausgangs- und Zielpositionen von vier Punkten im Bild kennst. Wenn du beispielsweise mit einer Smartphone-Kamera aus einem bestimmten Winkel ein rechteckiges Dokument fotografierst und daraus ein rechteckiges Bild des Dokuments erstellen möchtest.
* Bewegungen innerhalb des Bildes verstehen mithilfe von **[optischem Fluss](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Beispiele für den Einsatz von Computer Vision

In unserem [OpenCV-Notebook](OpenCV.ipynb)zeigen wir einige Beispiele dafür, wie Computer Vision für bestimmte Aufgaben eingesetzt werden kann:

* **Vorverarbeitung eines Fotos eines Braille-Buchs**. Wir zeigen, wie sich mithilfe von Schwellwertverfahren, Merkmalsdetektion, perspektivischer Transformation und NumPy-Manipulationen einzelne Braille-Zeichen zur anschließenden Klassifizierung durch ein neuronales Netz voneinander trennen lassen.

![Braille-Bild](../../../../../translated_images/de/braille.341962ff76b1bd70.webp) | ![Vorverarbeitetes Braille-Bild](../../../../../translated_images/de/braille-result.46530fea020b03c7.webp) | ![Braille-Zeichen](../../../../../translated_images/de/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Bild aus [OpenCV.ipynb](OpenCV.ipynb)

* **Bewegungserkennung in Videos mithilfe von Frame-Differenzen**. Wenn die Kamera feststeht, sollten die von ihr aufgenommenen Frames einander ziemlich ähnlich sein. Da Frames als Arrays dargestellt werden, erhalten wir durch Subtrahieren der Arrays zweier aufeinanderfolgender Frames die Pixel-Differenz. Diese sollte bei statischen Frames gering sein und größer werden, sobald sich im Bild deutlich etwas bewegt.

![Bild mit Videoframes und Frame-Differenzen](../../../../../translated_images/de/frame-difference.706f805491a0883c.webp)

> Bild aus [OpenCV.ipynb](OpenCV.ipynb)

* **Bewegungserkennung mithilfe des optischen Flusses**. [Optischer Fluss](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) hilft uns zu verstehen, wie sich einzelne Pixel in Videoframes bewegen. Es gibt zwei Arten des optischen Flusses:

   - **Dichter optischer Fluss** berechnet das Vektorfeld, das für jedes Pixel angibt, wohin es sich bewegt
   - **Sparsamer optischer Fluss** basiert darauf, bestimmte charakteristische Merkmale im Bild auszuwählen (z. B. Kanten)und ihre Bewegungsbahn von Frame zu Frame zu verfolgen.

![Bild des optischen Flusses](../../../../../translated_images/de/optical.1f4a94464579a83a.webp)

> Bild aus [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Beispiel-Notebooks: OpenCV [OpenCV in Aktion ausprobieren](OpenCV.ipynb)

Lass uns mit OpenCV experimentieren und das [OpenCV-Notebook](OpenCV.ipynb)

## Fazit

Manchmal lassen sich relativ komplexe Aufgaben wie Bewegungserkennung oder die Erkennung von Fingerspitzen allein mit Computer Vision lösen. Daher ist es sehr hilfreich, die grundlegenden Verfahren der Computer Vision und die Möglichkeiten von Bibliotheken wie OpenCV zu kennen.

## 🚀 Herausforderung

Sieh dir [dieses Video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) aus der AI Show an, um mehr über das Cortic-Tigers-Projekt und darüber zu erfahren, wie dort eine blockbasierte Lösung entwickelt wurde, um Aufgaben der Computer Vision mithilfe eines Roboters für alle zugänglich zu machen. Recherchiere weitere ähnliche Projekte, die neuen Lernenden den Einstieg in dieses Gebiet erleichtern.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Wiederholung und Selbststudium

Lies mehr über optischen Fluss [in diesem hervorragenden Tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Aufgabe](lab/README.md)

In diesem Labor nimmst du ein Video mit einfachen Gesten auf. Dein Ziel ist es, mithilfe des optischen Flusses die Bewegungen nach oben/nach unten/nach links/nach rechts

<img src="../../../../../translated_images/de/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->