# Úvod do počítačového vidění

[Počítačové vidění](https://wikipedia.org/wiki/Computer_vision) je obor, jehož cílem je umožnit počítačům získat pokročilé porozumění digitálním obrázkům. Jde o poměrně širokou definici, protože *porozumění* může znamenat mnoho různých věcí, například nalezení objektu na obrázku (**detekce objektů**), porozumění tomu, co se děje (**detekce událostí**), popis obrázku textem nebo rekonstrukci scény ve 3D. Existují také speciální úlohy týkající se lidských podobizen: odhad věku a emocí, detekce a identifikace obličejů a odhad 3D pózy, abychom jmenovali alespoň některé.

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Jednou z nejjednodušších úloh počítačového vidění je **klasifikace obrázků**.

Počítačové vidění se často považuje za odvětví umělé inteligence. V současnosti se většina úloh počítačového vidění řeší pomocí neuronových sítí. Více se dozvíme o speciálním typu neuronových sítí používaných pro počítačové vidění, [konvoluční neuronové sítě](../07-ConvNets/README.md), v této části.

Než však obrázek předáte neuronové síti, často má smysl použít některé algoritmické techniky k jeho vylepšení.

Pro zpracování obrázků je k dispozici několik knihoven v jazyce Python:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** lze použít ke čtení/a zápisu různých obrazových formátů. Podporuje také ffmpeg, užitečný nástroj pro převod snímků videa na obrázky.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (známá také jako PIL) je o něco výkonnější a podporuje také některé úpravy obrázků, například morfování, úpravy palety a další.
* **[OpenCV](https://opencv.org/)** je výkonná knihovna pro zpracování obrázků napsaná v jazyce C++, která se stala *neoficiálním* standardem pro zpracování obrázků. Má pohodlné rozhraní pro Python.
* **[dlib](http://dlib.net/)** je knihovna v jazyce C++, která implementuje mnoho algoritmů strojového učení včetně některých algoritmů počítačového vidění. Má také rozhraní pro Python a lze ji použít pro náročné úlohy, jako je detekce obličejů a obličejových bodů.

## OpenCV

[OpenCV](https://opencv.org/) je považováno za *neoficiální* standard pro zpracování obrázků. Obsahuje mnoho užitečných algoritmů implementovaných v jazyce C++. OpenCV můžete volat také z Pythonu.

Dobrým místem, kde se naučit pracovat s OpenCV, je [tento kurz Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). V našem učebním plánu se nechceme učit OpenCV, ale ukázat vám několik příkladů jeho využití a způsob, jakým jej lze použít.

### Načítání obrázků

Obrázky lze v Pythonu pohodlně reprezentovat pomocí polí NumPy. Například obrázky ve stupních šedi o velikosti 320 × 200 pixelů by se ukládaly do pole o rozměrech 200 × 320 a barevné obrázky stejných rozměrů by měly tvar 200 × 320 × 3 (pro 3 barevné kanály). K načtení obrázku můžete použít následující kód:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

OpenCV tradičně používá kódování BGR (modrá-zelená-červená) pro barevné obrázky, zatímco ostatní nástroje Pythonu používají tradičnější kódování RGB (červená-zelená-modrá). Aby obrázek vypadal správně, je třeba jej převést do barevného prostoru RGB, a to buď prohozením rozměrů v poli NumPy, nebo zavoláním funkce OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Stejnou `cvtColor` funkci lze použít k provedení dalších převodů barevných prostorů, například k převedení obrázku na stupně šedi nebo do barevného prostoru HSV (odstín-sytost-hodnota) .

OpenCV můžete také použít k načítání snímků videa jeden po druhém – příklad najdete ve cvičení [sešit OpenCV](OpenCV.ipynb).

### Zpracování obrázků

Než předáte obrázek neuronové síti, můžete chtít provést několik kroků předzpracování. OpenCV toho umí mnoho, například:

* **Změna velikosti** obrázku pomocí `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Rozmazání** obrázku pomocí `im = cv2.medianBlur(im,3)` nebo `im = cv2.GaussianBlur(im, (3,3), 0)`
* Změnu **jasu a kontrastu** obrázku lze provést úpravami pole NumPy, jak je popsáno [v této poznámce na Stack Overflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Pomocí [prahování](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) volání `cv2.threshold`/`cv2.adaptiveThreshold` funkcí, což je často vhodnější než upravování jasu nebo kontrastu.
* Použití různých [transformací](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) na obrázek:
    - **[Afinní transformace](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** mohou být užitečné, pokud potřebujete obrázek otočit, změnit jeho velikost a zkosit a znáte zdrojové a cílové umístění tří bodů na obrázku. Afinní transformace zachovávají rovnoběžnost přímek.
    - **[Perspektivní transformace](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** mohou být užitečné, pokud znáte zdrojové a cílové umístění 4 bodů na obrázku. Například když vyfotíte obdélníkový dokument fotoaparátem smartphonu z určitého úhlu a chcete z něj vytvořit obdélníkový obrázek samotného dokumentu.
* Porozumění pohybu uvnitř obrázku pomocí **[optického toku](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Příklady použití počítačového vidění

V našem [sešitu OpenCV](OpenCV.ipynb)uvádíme několik příkladů úloh, které lze řešit pomocí počítačového vidění:

* **Předzpracování fotografie knihy v Braillově písmu**. Ukážeme si, jak pomocí prahování, detekce příznaků, perspektivní transformace a úprav v NumPy oddělit jednotlivé symboly Braillova písma a připravit je ke klasifikaci neuronovou sítí.

![Obrázek Braillova písma](../../../../../translated_images/cs/braille.341962ff76b1bd70.webp) | ![Předzpracovaný obrázek Braillova písma](../../../../../translated_images/cs/braille-result.46530fea020b03c7.webp) | ![Symboly Braillova písma](../../../../../translated_images/cs/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Obrázek ze souboru [OpenCV.ipynb](OpenCV.ipynb)

* **Detekce pohybu ve videu pomocí rozdílu mezi snímky**. Pokud je kamera nehybná, snímky z jejího záznamu by si měly být velmi podobné. Protože jsou snímky reprezentovány jako pole, prostým odečtením polí dvou po sobě jdoucích snímků získáme rozdíl hodnot pixelů. Ten by měl být u statických snímků malý a při výrazném pohybu v obrázku se zvětšit.

![Obrázek snímků videa a rozdílů mezi snímky](../../../../../translated_images/cs/frame-difference.706f805491a0883c.webp)

> Obrázek ze souboru [OpenCV.ipynb](OpenCV.ipynb)

* **Detekce pohybu pomocí optického toku**. [Optický tok](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) nám umožňuje porozumět tomu, jak se jednotlivé pixely ve videozáznamu pohybují. Existují dva typy optického toku:

   - **Hustý optický tok** vypočítává vektorové pole, které pro každý pixel ukazuje, kam se pohybuje
   - **Řídký optický tok** je založen na výběru některých charakteristických příznaků v obrázku (např. hran)a sledování jejich trajektorie od snímku ke snímku.

![Obrázek optického toku](../../../../../translated_images/cs/optical.1f4a94464579a83a.webp)

> Obrázek ze souboru [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Ukázkové sešity: OpenCV [vyzkoušejte OpenCV v praxi](OpenCV.ipynb)

Proveďme několik experimentů s OpenCV a prozkoumejme [sešit OpenCV](OpenCV.ipynb)

## Závěr

Někdy lze poměrně složité úlohy, jako je detekce pohybu nebo detekce konečků prstů, řešit výhradně pomocí počítačového vidění. Proto je velmi užitečné znát základní techniky počítačového vidění a vědět, co dokážou knihovny jako OpenCV.

## 🚀 Výzva

Podívejte se na [toto video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) z pořadu AI Show a seznamte se s projektem Cortic Tigers a s tím, jak jeho tvůrci vytvořili řešení založené na blocích, které pomocí robota zpřístupňuje úlohy počítačového vidění. Prozkoumejte další podobné projekty, které pomáhají začínajícím zájemcům vstoupit do tohoto oboru.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Opakování a samostudium

Přečtěte si více o optickém toku [v tomto skvělém tutoriálu](https://learnopencv.com/optical-flow-in-opencv/).

## [Zadání](lab/README.md)

V tomto cvičení pořídíte video s jednoduchými gesty a vaším cílem bude pomocí optického toku rozpoznat pohyby nahoru/dolů/doleva/doprava.

<img src="../../../../../translated_images/cs/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->