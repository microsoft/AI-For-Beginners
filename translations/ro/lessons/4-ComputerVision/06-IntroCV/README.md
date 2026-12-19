# Introducere în viziunea computerizată

[Viziunea computerizată](https://wikipedia.org/wiki/Computer_vision) este un domeniu al cărui scop este să le permită calculatoarelor să dobândească o înțelegere de nivel înalt a imaginilor digitale. Aceasta este o definiție destul de largă, deoarece *înțelegere* poate însemna multe lucruri diferite, inclusiv detectarea unui obiect într-o imagine (**detectarea obiectelor**), înțelegerea a ceea ce se întâmplă (**detectarea evenimentelor**), descrierea unei imagini în text sau reconstruirea unei scene în 3D. Există și sarcini speciale legate de imaginile cu oameni: estimarea vârstei și a emoțiilor, detectarea și identificarea fețelor și estimarea poziției 3D, ca să numim doar câteva.

## [Test înainte de curs](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Una dintre cele mai simple sarcini ale viziunii computerizate este **clasificarea imaginilor**.

Viziunea computerizată este adesea considerată o ramură a inteligenței artificiale. În prezent, majoritatea sarcinilor de viziune computerizată sunt rezolvate cu ajutorul rețelelor neuronale. Pe parcursul acestei secțiuni, vom afla mai multe despre tipul special de rețele neuronale folosite în viziunea computerizată, [rețelele neuronale convoluționale](../07-ConvNets/README.md).

Totuși, înainte de a introduce imaginea într-o rețea neuronală, în multe cazuri este util să aplicăm câteva tehnici algoritmice pentru a o îmbunătăți.

Există mai multe biblioteci Python pentru procesarea imaginilor:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** poate fi folosită pentru citirea/scrierea diferitelor formate de imagine. Acceptă și ffmpeg, un instrument util pentru conversia cadrelor video în imagini.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (cunoscută și sub numele de PIL) este ceva mai puternică și acceptă, de asemenea, unele operații de manipulare a imaginilor, cum ar fi deformarea, ajustarea paletei și altele.
* **[OpenCV](https://opencv.org/)** este o bibliotecă puternică de procesare a imaginilor, scrisă în C++, care a devenit *de facto* standardul de procesare a imaginilor. Are o interfață Python convenabilă.
* **[dlib](http://dlib.net/)** este o bibliotecă C++ care implementează mulți algoritmi de învățare automată, inclusiv unii algoritmi de viziune computerizată. Are și o interfață Python și poate fi folosită pentru sarcini dificile, precum detectarea fețelor și a reperelor faciale.

## OpenCV

[OpenCV](https://opencv.org/) este considerat *de facto* standardul de procesare a imaginilor. Include mulți algoritmi utili, implementați în C++. Poți apela OpenCV și din Python.

Un loc bun pentru a învăța OpenCV este [acest curs Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). În programa noastră, scopul nu este să învățăm OpenCV, ci să vă prezentăm câteva exemple de utilizare și modul în care poate fi folosit.

### Încărcarea imaginilor

Imaginile în Python pot fi reprezentate convenabil prin tablouri NumPy. De exemplu, imaginile în tonuri de gri cu dimensiunea de 320x200 de pixeli ar fi stocate într-un tablou de 200x320, iar imaginile color de aceeași dimensiune ar avea forma 200x320x3 (pentru 3 canale de culoare). Pentru a încărca o imagine, poți folosi următorul cod:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

În mod tradițional, OpenCV folosește codificarea BGR (Albastru-Verde-Roșu) pentru imaginile color, în timp ce celelalte instrumente Python folosesc codificarea RGB, mai tradițională (Roșu-Verde-Albastru). Pentru ca imaginea să arate corect, trebuie să o convertești în spațiul de culoare RGB, fie schimbând dimensiunile în tabloul NumPy, fie apelând o funcție OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Aceeași `cvtColor` funcție poate fi folosită pentru a efectua și alte transformări ale spațiului de culoare, cum ar fi conversia unei imagini în tonuri de gri sau în spațiul de culoare HSV (Nuanță-Saturație-Valoare) .

Poți folosi OpenCV și pentru a încărca un videoclip cadru cu cadru — un exemplu este prezentat în exercițiul [Caiet OpenCV](OpenCV.ipynb).

### Procesarea imaginilor

Înainte de a introduce o imagine într-o rețea neuronală, poate dorești să aplici câțiva pași de preprocesare. OpenCV poate face multe lucruri, inclusiv:

* **Redimensionarea** imaginii folosind `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Estomparea** imaginii folosind `im = cv2.medianBlur(im,3)` sau `im = cv2.GaussianBlur(im, (3,3), 0)`
* Modificarea **luminozității și contrastului** imaginii se poate face prin manipularea tablourilor NumPy, după cum este descrisă [în această notă de pe Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Aplicarea [pragurilor](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) prin apelarea `cv2.threshold`/`cv2.adaptiveThreshold` funcțiilor, metodă adesea preferabilă ajustării luminozității sau contrastului.
* Aplicarea diferitelor [transformări](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) asupra imaginii:
    - **[Transformările afine](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** pot fi utile dacă trebuie să combini rotația, redimensionarea și înclinarea imaginii și cunoști pozițiile sursă și destinație ale trei puncte din imagine. Transformările afine păstrează paralele dreptele paralele.
    - **[Transformările de perspectivă](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** pot fi utile când cunoști pozițiile sursă și destinație ale 4 puncte din imagine. De exemplu, dacă fotografiezi un document dreptunghiular cu camera unui smartphone, dintr-un anumit unghi, și vrei să obții o imagine dreptunghiulară a documentului propriu-zis.
* Înțelegerea mișcării din imagine folosind **[fluxul optic](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Exemple de utilizare a viziunii computerizate

În [Caietul nostru OpenCV](OpenCV.ipynb), oferim câteva exemple de situații în care viziunea computerizată poate fi folosită pentru a îndeplini sarcini specifice:

* **Preprocesarea unei fotografii a unei cărți în Braille**. Ne concentrăm asupra modului în care putem folosi pragurile, detectarea caracteristicilor, transformarea de perspectivă și manipulările NumPy pentru a separa simbolurile Braille individuale, în vederea clasificării lor ulterioare de către o rețea neuronală.

![Imagine Braille](../../../../../translated_images/ro/braille.341962ff76b1bd70.webp) | ![Imagine Braille preprocesată](../../../../../translated_images/ro/braille-result.46530fea020b03c7.webp) | ![Simboluri Braille](../../../../../translated_images/ro/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Imagine din [OpenCV.ipynb](OpenCV.ipynb)

* **Detectarea mișcării într-un videoclip prin diferența dintre cadre**. Dacă aparatul foto este fix, cadrele captate ar trebui să fie destul de asemănătoare între ele. Deoarece cadrele sunt reprezentate ca tablouri, scăzând pur și simplu tablourile corespunzătoare a două cadre consecutive, obținem diferența dintre pixeli, care ar trebui să fie mică în cadrele statice și să crească atunci când există o mișcare semnificativă în imagine.

![Imagine cu cadre video și diferențele dintre cadre](../../../../../translated_images/ro/frame-difference.706f805491a0883c.webp)

> Imagine din [OpenCV.ipynb](OpenCV.ipynb)

* **Detectarea mișcării folosind fluxul optic**. [Fluxul optic](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) ne permite să înțelegem cum se deplasează pixelii individuali în cadrele video. Există două tipuri de flux optic:

   - **Fluxul optic dens** calculează câmpul vectorial care indică direcția de deplasare pentru fiecare pixel
   - **Fluxul optic rar** se bazează pe selectarea unor caracteristici distinctive din imagine (de exemplu, muchii), și pe trasarea traiectoriei acestora de la un cadru la altul.

![Imagine cu flux optic](../../../../../translated_images/ro/optical.1f4a94464579a83a.webp)

> Imagine din [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Caiete cu exemple: OpenCV [încearcă OpenCV în acțiune](OpenCV.ipynb)

Să facem câteva experimente cu OpenCV explorând [Caietul OpenCV](OpenCV.ipynb)

## Concluzie

Uneori, sarcini relativ complexe, precum detectarea mișcării sau a vârfurilor degetelor, pot fi rezolvate exclusiv prin viziune computerizată. Prin urmare, este foarte util să cunoști tehnicile de bază ale viziunii computerizate și ce pot face biblioteci precum OpenCV.

## 🚀 Provocare

Urmăriți [acest videoclip](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) din emisiunea AI Show pentru a afla despre proiectul Cortic Tigers și despre cum au creat o soluție bazată pe blocuri, cu ajutorul căreia sarcinile de viziune computerizată pot fi democratizate prin intermediul unui robot. Documentați-vă și despre alte proiecte similare care îi ajută pe cei care învață să se inițieze în acest domeniu.

## [Test de după curs](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Recapitulare și studiu individual

Citiți mai multe despre fluxul optic [în acest tutorial excelent](https://learnopencv.com/optical-flow-in-opencv/).

## [Temă](lab/README.md)

În acest laborator, veți folosi un videoclip cu gesturi simple, iar scopul este să extrageți mișcările în sus/în jos/spre stânga/spre dreapta folosind fluxul optic.

<img src="../../../../../translated_images/ro/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->