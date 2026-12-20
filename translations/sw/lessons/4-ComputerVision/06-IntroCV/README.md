# Utangulizi wa Maono ya Kompyuta

[Maono ya Kompyuta](https://wikipedia.org/wiki/Computer_vision) ni taaluma inayolenga kuwezesha kompyuta kupata uelewa wa kiwango cha juu wa picha za kidijitali. Huu ni ufafanuzi mpana sana, kwa sababu *uelewa* unaweza kumaanisha mambo mengi tofauti, ikiwa ni pamoja na kutafuta kitu kwenye picha (**utambuzi wa vitu**), kuelewa kinachoendelea (**utambuzi wa matukio**), kueleza picha kwa maandishi, au kuunda upya mandhari katika 3D. Pia kuna kazi maalum zinazohusiana na picha za binadamu: kukadiria umri na hisia, kutambua na kubaini utambulisho wa nyuso, na kukadiria mkao wa 3D, kutaja chache tu.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Mojawapo ya kazi rahisi zaidi za maono ya kompyuta ni **uainishaji wa picha**.

Maono ya kompyuta mara nyingi huchukuliwa kuwa tawi la AI. Siku hizi, kazi nyingi za maono ya kompyuta hutatuliwa kwa kutumia mitandao ya neva. Tutaeleza zaidi kuhusu aina maalum ya mitandao ya neva inayotumika kwa maono ya kompyuta, [mitandao ya neva ya konvolusheni](../07-ConvNets/README.md), katika sehemu hii.

Hata hivyo, kabla ya kupitisha picha kwenye mtandao wa neva, mara nyingi ni jambo la busara kutumia mbinu za algoriti ili kuboresha picha.

Kuna maktaba kadhaa za Python zinazopatikana kwa uchakataji wa picha:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** inaweza kutumika kusoma/na kuandika miundo mbalimbali ya picha. Pia inasaidia ffmpeg, zana muhimu ya kubadilisha fremu za video kuwa picha.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (inayojulikana pia kama PIL) ina uwezo zaidi kwa kiasi, na pia inasaidia baadhi ya shughuli za urekebishaji wa picha kama vile kubadilisha umbo, kurekebisha paleti, na mengineyo.
* **[OpenCV](https://opencv.org/)** ni maktaba yenye uwezo mkubwa ya uchakataji wa picha iliyoandikwa katika C++, ambayo imekuwa *kiwango kinachotumika kwa kawaida* cha uchakataji wa picha. Ina kiolesura rahisi cha Python.
* **[dlib](http://dlib.net/)** ni maktaba ya C++ inayotekeleza algoriti nyingi za ujifunzaji wa mashine, zikiwemo baadhi ya algoriti za Maono ya Kompyuta. Pia ina kiolesura cha Python, na inaweza kutumika kwa kazi ngumu kama vile kutambua nyuso na alama za uso.

## OpenCV

[OpenCV](https://opencv.org/) huchukuliwa kuwa *kiwango kinachotumika kwa kawaida* cha uchakataji wa picha. Ina algoriti nyingi muhimu zilizotekelezwa katika C++. Unaweza pia kutumia OpenCV kutoka Python.

Mahali pazuri pa kujifunza OpenCV ni [kozi hii ya Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). Katika mtaala wetu, lengo letu si kujifunza OpenCV, bali kukuonyesha baadhi ya mifano ya wakati na jinsi inavyoweza kutumika.

### Kupakia Picha

Picha katika Python zinaweza kuwakilishwa kwa urahisi na safu za NumPy. Kwa mfano, picha za rangi ya kijivu zenye ukubwa wa pikseli 320x200 huhifadhiwa katika safu ya 200x320, na picha za rangi zenye vipimo hivyo hivyo huwa na umbo la 200x320x3 (kwa chaneli 3 za rangi). Ili kupakia picha, unaweza kutumia msimbo ufuatao:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Kwa kawaida, OpenCV hutumia BGR (Bluu-Kijani-Nyekundu) kusimba picha za rangi, ilhali zana nyingine za Python hutumia RGB ya kawaida zaidi (Nyekundu-Kijani-Bluu). Ili picha ionekane vizuri, unahitaji kuibadilisha kuwa nafasi ya rangi ya RGB, ama kwa kubadilisha vipimo katika safu ya NumPy, au kwa kuita kitendakazi cha OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Kitendakazi hicho hicho `cvtColor` kinaweza kutumika kufanya mabadiliko mengine ya nafasi ya rangi, kama vile kubadilisha picha kuwa rangi ya kijivu au nafasi ya rangi ya HSV (Hue-Saturation-Value) .

Unaweza pia kutumia OpenCV kupakia fremu za video moja baada ya nyingine — mfano umetolewa katika zoezi la [OpenCV Notebook](OpenCV.ipynb).

### Uchakataji wa Picha

Kabla ya kuingiza picha kwenye mtandao wa neva, unaweza kutaka kutumia hatua kadhaa za uchakataji wa awali. OpenCV inaweza kufanya mambo mengi, ikiwa ni pamoja na:

* **Kubadilisha ukubwa** wa picha kwa kutumia `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Kutia ukungu** kwenye picha kwa kutumia `im = cv2.medianBlur(im,3)` au `im = cv2.GaussianBlur(im, (3,3), 0)`
* Kubadilisha **mwangaza na utofautishaji** wa picha kunaweza kufanywa kwa kurekebisha safu ya NumPy, kama ilivyoelezwa [katika dokezo hili la Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Kutumia [uwekaji wa kizingiti](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) kwa kuita `cv2.threshold`/`cv2.adaptiveThreshold` vitendakazi, jambo ambalo mara nyingi hupendelewa kuliko kurekebisha mwangaza au utofautishaji.
* Kutumia [mabadiliko](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) mbalimbali kwenye picha:
    - **[Mabadiliko ya afini](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** yanaweza kuwa muhimu ikiwa unahitaji kuzungusha, kubadilisha ukubwa na kupinda picha, na unajua nafasi za chanzo na lengwa za nukta tatu kwenye picha. Mabadiliko ya afini hudumisha mistari sambamba kuwa sambamba.
    - **[Mabadiliko ya mtazamo](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** yanaweza kuwa muhimu unapojua nafasi za chanzo na lengwa za nukta 4 kwenye picha. Kwa mfano, ukipiga picha ya hati ya mstatili kwa kamera ya simu kutoka pembe fulani, na unataka kutengeneza picha ya mstatili ya hati yenyewe.
* Kuelewa mwendo ndani ya picha kwa kutumia **[mtiririko wa macho](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Mifano ya matumizi ya Maono ya Kompyuta

Katika [OpenCV Notebook](OpenCV.ipynb)yetu, tunatoa mifano ya jinsi maono ya kompyuta yanavyoweza kutumiwa kutekeleza kazi mahususi:

* **Kuchakata awali picha ya kitabu cha Braille**. Tunazingatia jinsi tunavyoweza kutumia uwekaji wa kizingiti, utambuzi wa vipengele, mabadiliko ya mtazamo na marekebisho ya NumPy ili kutenganisha alama za Braille moja moja kwa ajili ya uainishaji zaidi na mtandao wa neva.

![Picha ya Braille](../../../../../translated_images/sw/braille.341962ff76b1bd70.webp) | ![Picha ya Braille Baada ya Kuchakatwa Awali](../../../../../translated_images/sw/braille-result.46530fea020b03c7.webp) | ![Alama za Braille](../../../../../translated_images/sw/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Picha kutoka [OpenCV.ipynb](OpenCV.ipynb)

* **Kutambua mwendo katika video kwa kutumia tofauti za fremu**. Ikiwa kamera imetulia, fremu kutoka kwenye mlisho wa kamera zinapaswa kufanana kwa kiasi kikubwa. Kwa kuwa fremu huwakilishwa kama safu, tukitoa tu safu za fremu mbili zinazofuatana tutapata tofauti ya pikseli, ambayo inapaswa kuwa ndogo kwa fremu zisizo na mwendo, na kuongezeka pindi kunapokuwa na mwendo mkubwa kwenye picha.

![Picha ya fremu za video na tofauti za fremu](../../../../../translated_images/sw/frame-difference.706f805491a0883c.webp)

> Picha kutoka [OpenCV.ipynb](OpenCV.ipynb)

* **Kutambua mwendo kwa kutumia Mtiririko wa Macho**. [Mtiririko wa macho](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) hutuwezesha kuelewa jinsi pikseli mahususi katika fremu za video zinavyosogea. Kuna aina mbili za mtiririko wa macho:

   - **Mtiririko Mnene wa Macho** hukokotoa uga wa vekta unaoonyesha mahali ambapo kila pikseli inasogea
   - **Mtiririko Adimu wa Macho** hutegemea kuchukua baadhi ya vipengele bainifu kwenye picha (kwa mfano, kingo), na kufuatilia mwendo wake kutoka fremu moja hadi nyingine.

![Picha ya Mtiririko wa Macho](../../../../../translated_images/sw/optical.1f4a94464579a83a.webp)

> Picha kutoka [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Daftari za Mifano: OpenCV [Jaribu OpenCV kwa Vitendo](OpenCV.ipynb)

Tufanye majaribio kwa OpenCV kwa kuchunguza [OpenCV Notebook](OpenCV.ipynb)

## Hitimisho

Wakati mwingine, kazi changamano kiasi kama vile kutambua mwendo au ncha za vidole zinaweza kutatuliwa kwa kutumia maono ya kompyuta pekee. Kwa hiyo, ni muhimu sana kujua mbinu za msingi za maono ya kompyuta na uwezo wa maktaba kama OpenCV.

## 🚀 Changamoto

Tazama [video hii](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) kutoka kwenye kipindi cha AI ili ujifunze kuhusu mradi wa Cortic Tigers na jinsi walivyojenga suluhisho linalotumia vizuizi ili kuwezesha watu wengi kutumia kazi za maono ya kompyuta kupitia roboti. Fanya utafiti kuhusu miradi mingine kama hii inayowasaidia wanafunzi wapya kuanza kujifunza katika eneo hili.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Marudio na Kujisomea

Soma zaidi kuhusu mtiririko wa macho [katika mafunzo haya bora](https://learnopencv.com/optical-flow-in-opencv/).

## [Zoezi](lab/README.md)

Katika maabara hii, utachukua video yenye ishara rahisi, na lengo lako litakuwa kutoa miondoko ya kwenda/chini/kushoto/kulia kwa kutumia mtiririko wa macho.

<img src="../../../../../translated_images/sw/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->