# Panimula sa Computer Vision

[Computer Vision](https://wikipedia.org/wiki/Computer_vision) ay isang disiplina na naglalayong bigyang-kakayahan ang mga computer na magkaroon ng mataas na antas ng pag-unawa sa mga digital na larawan. Malawak ang depinisyong ito, dahil *ang pag-unawa* ay maaaring mangahulugan ng maraming bagay, kabilang ang paghahanap ng isang bagay sa larawan (**pagtukoy ng bagay**), pag-unawa sa nangyayari (**pagtukoy ng pangyayari**), paglalarawan ng larawan sa pamamagitan ng teksto, o muling pagbuo ng isang eksena sa 3D. Mayroon ding mga natatanging gawaing may kaugnayan sa mga larawan ng tao: pagtatantiya ng edad at emosyon, pagtukoy at pagkilala ng mukha, at pagtatantiya ng pose sa 3D, ilan lamang ang mga ito.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Isa sa pinakasimpleng gawain ng computer vision ay ang **pag-uuri ng larawan**.

Madalas ituring na sangay ng AI ang computer vision. Sa kasalukuyan, karamihan sa mga gawain ng computer vision ay nilulutas gamit ang mga neural network. Higit pa nating matututuhan ang tungkol sa natatanging uri ng mga neural network na ginagamit para sa computer vision, ang [mga convolutional neural network](../07-ConvNets/README.md), sa buong seksiyong ito.

Gayunman, bago ipasok ang larawan sa isang neural network, makabubuting gumamit muna ng ilang pamamaraang algoritmiko upang pagandahin ang larawan.

May ilang Python library na magagamit para sa pagproseso ng larawan:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** ay maaaring gamitin sa pagbasa at/pagsulat ng iba’t ibang format ng larawan. Sinusuportahan din nito ang ffmpeg, isang kapaki-pakinabang na tool para gawing mga larawan ang mga video frame.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (na kilala rin bilang PIL) ay mas makapangyarihan nang kaunti, at sumusuporta rin sa ilang paraan ng pagmamanipula ng larawan gaya ng morphing, pagsasaayos ng palette, at iba pa.
* **[OpenCV](https://opencv.org/)** ay isang makapangyarihang library para sa pagproseso ng larawan na isinulat sa C++, at naging *de facto* pamantayan ito sa pagproseso ng larawan. Mayroon itong maginhawang interface para sa Python.
* **[dlib](http://dlib.net/)** ay isang library na nakasulat sa C++ na nagpapatupad ng maraming algorithm sa machine learning, kabilang ang ilang algorithm ng Computer Vision. Mayroon din itong interface para sa Python, at magagamit ito sa mahihirap na gawain gaya ng pagtukoy ng mukha at mga palatandaan sa mukha.

## OpenCV

[OpenCV](https://opencv.org/) ay itinuturing na *de facto* pamantayan sa pagproseso ng larawan. Naglalaman ito ng maraming kapaki-pakinabang na algorithm na ipinatupad sa C++. Maaari mo ring tawagin ang OpenCV mula sa Python.

Magandang lugar para matutuhan ang OpenCV ang [kursong ito tungkol sa Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). Sa aming kurikulum, hindi layunin nating matutuhan ang OpenCV, kundi ipakita sa iyo ang ilang halimbawa kung saan ito magagamit at kung paano.

### Paglo-load ng mga Larawan

Maginhawang katawanin ang mga larawan sa Python gamit ang mga array ng NumPy. Halimbawa, ang mga grayscale na larawang may sukat na 320x200 pixel ay ise-save sa isang array na 200x320, samantalang ang mga larawang may kulay na kapareho ang sukat ay magkakaroon ng hugis na 200x320x3 (para sa 3 channel ng kulay). Para mag-load ng larawan, maaari mong gamitin ang sumusunod na code:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Ayon sa nakasanayan, ginagamit ng OpenCV ang BGR (Asul-Berde-Pula) na encoding para sa mga larawang may kulay, samantalang ang iba pang tool ng Python ay gumagamit ng mas nakasanayang RGB (Pula-Berde-Asul). Para maging tama ang hitsura ng larawan, kailangan mo itong i-convert sa RGB color space, sa pamamagitan man ng pagpapalit ng mga dimensiyon sa NumPy array o pagtawag sa isang function ng OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Ang kaparehong `cvtColor` function ay magagamit para magsagawa ng iba pang pagbabago ng color space, gaya ng pag-convert ng larawan sa grayscale o sa HSV (Hue-Saturation-Value) color space.

Maaari mo ring gamitin ang OpenCV para mag-load ng video kada frame—may halimbawa nito sa pagsasanay na [OpenCV Notebook](OpenCV.ipynb).

### Pagproseso ng Larawan

Bago ipasok ang isang larawan sa neural network, maaaring gusto mong magsagawa ng ilang hakbang sa paunang pagproseso. Maraming magagawa ang OpenCV, kabilang ang:

* **Pagbabago ng laki** ng larawan gamit ang `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Paglalabo** ng larawan gamit ang `im = cv2.medianBlur(im,3)` o `im = cv2.GaussianBlur(im, (3,3), 0)`
* Pagbabago sa **liwanag at contrast** ng larawan gamit ang mga manipulasyon sa NumPy array, gaya ng inilalarawan [sa talang ito sa Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Paggamit ng [thresholding](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) sa pamamagitan ng pagtawag sa mga `cv2.threshold`/`cv2.adaptiveThreshold` function, na kadalasang mas mainam kaysa sa pagsasaayos ng liwanag o contrast.
* Paglalapat ng iba’t ibang [pagbabago](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) sa larawan:
    - **[Mga affine transformation](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** ay kapaki-pakinabang kung kailangan mong pagsamahin ang pag-ikot, pagbabago ng laki at pag-skew ng larawan, at alam mo ang lokasyon ng pinagmulan at patutunguhan ng tatlong punto sa larawan. Pinananatili ng mga affine transformation na magkaparalelo ang mga linyang magkaparalelo.
    - **[Mga perspective transformation](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** ay kapaki-pakinabang kapag alam mo ang lokasyon ng pinagmulan at patutunguhan ng 4 na punto sa larawan. Halimbawa, kung kukuha ka ng larawan ng parihabang dokumento gamit ang kamera ng smartphone mula sa isang anggulo, at gusto mong gawing parihabang larawan ang mismong dokumento.
* Pag-unawa sa paggalaw sa loob ng larawan gamit ang **[optical flow](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Mga Halimbawa ng Paggamit ng Computer Vision

Sa aming [OpenCV Notebook](OpenCV.ipynb), nagbibigay kami ng ilang halimbawa kung paano magagamit ang computer vision para magsagawa ng mga partikular na gawain:

* **Paunang pagproseso ng litrato ng aklat na Braille**. Nakatuon tayo sa paggamit ng thresholding, pagtukoy ng mga feature, perspective transformation at mga manipulasyon sa NumPy upang paghiwa-hiwalayin ang mga simbolo ng Braille para sa karagdagang pag-uuri gamit ang neural network.

![Larawan ng Braille](../../../../../translated_images/tl/braille.341962ff76b1bd70.webp) | ![Naunang naprosesong larawan ng Braille](../../../../../translated_images/tl/braille-result.46530fea020b03c7.webp) | ![Mga simbolo ng Braille](../../../../../translated_images/tl/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Larawan mula sa [OpenCV.ipynb](OpenCV.ipynb)

* **Pagtukoy ng galaw sa video gamit ang pagkakaiba ng mga frame**. Kung nakapirmi ang kamera, dapat magkahawig ang mga frame mula sa kuha nito. Dahil kinakatawan ang mga frame bilang mga array, makukuha natin ang pagkakaiba ng mga pixel sa pamamagitan lamang ng pagbabawas sa mga array ng dalawang magkasunod na frame. Dapat maliit ang pagkakaiba sa mga hindi gumagalaw na frame, at mas lalaki ito kapag may malaking galaw sa larawan.

![Larawan ng mga video frame at pagkakaiba ng mga frame](../../../../../translated_images/tl/frame-difference.706f805491a0883c.webp)

> Larawan mula sa [OpenCV.ipynb](OpenCV.ipynb)

* **Pagtukoy ng galaw gamit ang Optical Flow**. [Optical flow](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) ay nagbibigay-daan sa atin na maunawaan kung paano gumagalaw ang mga indibidwal na pixel sa mga video frame. May dalawang uri ng optical flow:

   - **Dense Optical Flow** kinukuwenta ang vector field na nagpapakita kung saan gumagalaw ang bawat pixel
   - **Sparse Optical Flow** ay nakabatay sa pagpili ng ilang natatanging feature sa larawan (hal., mga gilid), at pagsubaybay sa galaw ng mga ito mula sa isang frame patungo sa kasunod.

![Larawan ng Optical Flow](../../../../../translated_images/tl/optical.1f4a94464579a83a.webp)

> Larawan mula sa [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Mga Halimbawang Notebook: OpenCV [subukan ang OpenCV sa aktuwal](OpenCV.ipynb)

Magsagawa tayo ng ilang eksperimento sa OpenCV sa pamamagitan ng paggalugad sa [OpenCV Notebook](OpenCV.ipynb)

## Konklusyon

Kung minsan, malulutas lamang sa computer vision ang mga gawaing medyo masalimuot, gaya ng pagtukoy ng galaw o pagtukoy ng mga dulo ng daliri. Kaya lubhang kapaki-pakinabang na malaman ang mga pangunahing pamamaraan ng computer vision at ang mga kayang gawin ng mga library tulad ng OpenCV.

## 🚀 Hamon

Panoorin [ang video na ito](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) mula sa AI show para matutuhan ang tungkol sa proyektong Cortic Tigers at kung paano sila gumawa ng solusyong gumagamit ng mga bloke upang gawing mas madaling magamit ng lahat ang mga gawain sa computer vision sa pamamagitan ng robot. Magsaliksik tungkol sa iba pang proyektong tulad nito na tumutulong sa mga bagong mag-aaral na makapasok sa larangang ito.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Pagbabalik-aral at Sariling Pag-aaral

Magbasa pa tungkol sa optical flow [sa mahusay na tutorial na ito](https://learnopencv.com/optical-flow-in-opencv/).

## [Takdang-aralin](lab/README.md)

Sa laboratoryong ito, kukuha ka ng video na nagpapakita ng mga simpleng kilos, at layunin mong kunin ang mga galaw na pataas/pababa/pakaliwa/pakanan gamit ang optical flow.

<img src="../../../../../translated_images/tl/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->