# Uvod u računalni vid

[Računalni vid](https://wikipedia.org/wiki/Computer_vision) je disciplina čiji je cilj omogućiti računalima da steknu visokorazinsko razumijevanje digitalnih slika. To je prilično široka definicija jer *razumijevanje* može značiti mnogo različitih stvari, uključujući pronalaženje objekta na slici (**detekcija objekata**), razumijevanje onoga što se događa (**detekcija događaja**), opisivanje slike tekstom ili rekonstrukciju scene u 3D-u. Postoje i posebni zadaci povezani sa slikama ljudi: procjena dobi i emocija, detekcija i identifikacija lica te procjena 3D poze, da navedemo samo neke.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Jedan od najjednostavnijih zadataka računalnog vida jest **klasifikacija slika**.

Računalni vid često se smatra granom umjetne inteligencije. Danas se većina zadataka računalnog vida rješava neuronskim mrežama. Više ćemo naučiti o posebnoj vrsti neuronskih mreža koje se upotrebljavaju za računalni vid, odnosno o [konvolucijskim neuronskim mrežama](../07-ConvNets/README.md), tijekom ovog odjeljka.

Međutim, prije nego što sliku proslijedite neuronskoj mreži, u mnogim slučajevima ima smisla poboljšati je algoritamskim tehnikama.

Dostupno je nekoliko Pythonovih biblioteka za obradu slika:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** može se upotrijebiti za čitanje/i zapisivanje različitih formata slika. Podržava i ffmpeg, koristan alat za pretvaranje videokadrova u slike.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (poznat i kao PIL) nešto je moćniji, a podržava i neke postupke obrade slika, poput morfiranja, prilagodbe palete i drugih.
* **[OpenCV](https://opencv.org/)** moćna je biblioteka za obradu slika napisana u C++-u, koja je postala *de facto* standard za obradu slika. Ima praktično sučelje za Python.
* **[dlib](http://dlib.net/)** biblioteka je za C++ koja implementira mnoge algoritme strojnog učenja, uključujući neke algoritme računalnog vida. Ima i sučelje za Python te se može upotrijebiti za zahtjevne zadatke kao što su detekcija lica i ključnih točaka lica.

## OpenCV

[OpenCV](https://opencv.org/) smatra se *de facto* standardom za obradu slika. Sadrži mnogo korisnih algoritama implementiranih u C++-u. OpenCV možete pozivati i iz Pythona.

Dobro mjesto za učenje OpenCV-a jest [ovaj tečaj Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). U našem kurikulumu cilj nam nije naučiti OpenCV, nego vam pokazati nekoliko primjera njegove primjene i kako ga upotrijebiti.

### Učitavanje slika

Slike se u Pythonu mogu praktično prikazati nizovima NumPy. Primjerice, slike u sivim tonovima veličine 320 × 200 piksela pohranjuju se u niz dimenzija 200 × 320, a slike u boji istih dimenzija imale bi oblik 200 × 320 × 3 (za 3 kanala boja). Za učitavanje slike možete upotrijebiti sljedeći kod:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradicionalno OpenCV za slike u boji upotrebljava kodiranje BGR (plavo-zeleno-crveno) , dok se u ostalim Pythonovim alatima upotrebljava uobičajenije kodiranje RGB (crveno-zeleno-plavo). Da bi slika izgledala ispravno, trebate je pretvoriti u prostor boja RGB, bilo zamjenom dimenzija u nizu NumPy ili pozivanjem funkcije OpenCV-a:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Ista `cvtColor` funkcija može se upotrijebiti i za druge transformacije prostora boja, primjerice za pretvaranje slike u sive tonove ili u HSV (nijansa-zasićenost-vrijednost) prostor boja.

OpenCV možete upotrijebiti i za učitavanje videozapisa kadar po kadar — primjer je prikazan u vježbi [bilježnica OpenCV](OpenCV.ipynb).

### Obrada slika

Prije nego što proslijedite sliku neuronskoj mreži, možda ćete htjeti primijeniti nekoliko koraka predobrade. OpenCV može mnogo toga, uključujući:

* **Promjenu veličine** slike pomoću `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Zamućivanje** slike pomoću `im = cv2.medianBlur(im,3)` ili `im = cv2.GaussianBlur(im, (3,3), 0)`
* Promjenu **svjetline i kontrasta** slike moguće je obaviti manipulacijom nizovima NumPy, kako je opisano [u ovoj bilješci na Stack Overflowu](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Primjenu [pragovanja](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) pozivanjem funkcija `cv2.threshold`/`cv2.adaptiveThreshold` , što je često bolje od prilagodbe svjetline ili kontrasta.
* Primjenu različitih [transformacija](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) na sliku:
    - **[Afine transformacije](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** mogu biti korisne ako sliku trebate zakrenuti, promijeniti joj veličinu i iskositi, a poznajete izvorne i odredišne položaje triju točaka na slici. Afine transformacije čuvaju paralelnost pravaca.
    - **[Perspektivne transformacije](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** mogu biti korisne kada poznajete izvorne i odredišne položaje četiriju točaka na slici. Primjerice, ako pametnim telefonom fotografirate pravokutni dokument iz određenog kuta i želite dobiti pravokutnu sliku samog dokumenta.
* Razumijevanje kretanja unutar slike pomoću **[optičkog toka](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Primjeri primjene računalnog vida

U našoj [bilježnici OpenCV](OpenCV.ipynb), prikazujemo primjere zadataka za koje se može upotrijebiti računalni vid:

* **Predobrada fotografije knjige na Brailleovu pismu**. Pokazujemo kako možemo upotrijebiti pragovanje, detekciju značajki, perspektivnu transformaciju i manipulacije nizovima NumPy da bismo izdvojili pojedinačne simbole Brailleova pisma za daljnju klasifikaciju neuronskom mrežom.

![Slika Brailleova pisma](../../../../../translated_images/hr/braille.341962ff76b1bd70.webp) | ![Predobrađena slika Brailleova pisma](../../../../../translated_images/hr/braille-result.46530fea020b03c7.webp) | ![Simboli Brailleova pisma](../../../../../translated_images/hr/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Slika iz [OpenCV.ipynb](OpenCV.ipynb)

* **Detekcija gibanja u videozapisu pomoću razlike između kadrova**. Ako je kamera nepomična, kadrovi iz njezina videosignala trebali bi biti prilično slični. Budući da su kadrovi prikazani kao nizovi, oduzimanjem nizova dvaju uzastopnih kadrova dobivamo razliku piksela, koja bi trebala biti mala u statičnim kadrovima, a povećati se kada se na slici pojavi znatno gibanje.

![Slika videokadrova i razlika između kadrova](../../../../../translated_images/hr/frame-difference.706f805491a0883c.webp)

> Slika iz [OpenCV.ipynb](OpenCV.ipynb)

* **Detekcija gibanja pomoću optičkog toka**. [Optički tok](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) omogućuje nam da razumijemo kako se pojedinačni pikseli pomiču u videokadrovima. Postoje dvije vrste optičkog toka:

   - **Gusti optički tok** izračunava vektorsko polje koje za svaki piksel prikazuje kamo se pomiče
   - **Rijedak optički tok** temelji se na odabiru nekih karakterističnih značajki na slici (npr. rubova)te praćenju njihove putanje od kadra do kadra.

![Slika optičkog toka](../../../../../translated_images/hr/optical.1f4a94464579a83a.webp)

> Slika iz [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Primjeri bilježnica: OpenCV [Isprobajte OpenCV na djelu](OpenCV.ipynb)

Izvedimo nekoliko pokusa s OpenCV-om istražujući [bilježnicu OpenCV](OpenCV.ipynb)

## Zaključak

Ponekad se relativno složeni zadaci, poput detekcije kretanja ili vrha prsta, mogu riješiti isključivo računalnim vidom. Stoga je vrlo korisno poznavati osnovne tehnike računalnog vida i mogućnosti biblioteka poput OpenCV-a.

## 🚀 Izazov

Pogledajte [ovaj videozapis](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) iz emisije AI Show da biste saznali više o projektu Cortic Tigers i o tome kako su izradili rješenje temeljeno na blokovima koje uz pomoć robota čini zadatke računalnog vida dostupnima svima. Istražite i druge slične projekte koji pomažu novim polaznicima da se uključe u to područje.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Ponavljanje i samostalno učenje

Pročitajte više o optičkom toku [u ovom izvrsnom vodiču](https://learnopencv.com/optical-flow-in-opencv/).

## [Zadatak](lab/README.md)

U ovoj ćete vježbi snimiti videozapis s jednostavnim gestama, a cilj vam je izdvojiti pokrete prema gore/prema dolje/ulijevo/udesno

<img src="../../../../../translated_images/hr/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->