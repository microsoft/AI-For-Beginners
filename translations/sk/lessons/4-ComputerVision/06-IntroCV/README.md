# Úvod do počítačového videnia

[Počítačové videnie](https://wikipedia.org/wiki/Computer_vision) je disciplína, ktorej cieľom je umožniť počítačom získať pokročilé porozumenie digitálnym obrázkom. Je to pomerne široká definícia, pretože *porozumenie* môže znamenať veľa rôznych vecí vrátane nájdenia objektu na obrázku (**detekcia objektov**), pochopenia toho, čo sa deje (**detekcia udalostí**), opisu obrázka textom alebo rekonštrukcie scény v 3D. Existujú aj špeciálne úlohy súvisiace s obrázkami ľudí: odhad veku a emócií, detekcia a identifikácia tvárí a odhad 3D pózy, aby sme vymenovali aspoň niektoré.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Jednou z najjednoduchších úloh počítačového videnia je **klasifikácia obrázkov**.

Počítačové videnie sa často považuje za odvetvie umelej inteligencie. V súčasnosti sa väčšina úloh počítačového videnia rieši pomocou neurónových sietí. Viac sa dozvieme o špeciálnom type neurónových sietí používaných pri počítačovom videní, ktorými sú [konvolučné neurónové siete](../07-ConvNets/README.md), v tejto časti.

Predtým, ako obrázok odošlete do neurónovej siete, má však v mnohých prípadoch zmysel použiť niektoré algoritmické techniky na jeho vylepšenie.

Na spracovanie obrázkov je k dispozícii niekoľko knižníc pre Python:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** možno použiť na čítanie/a zapisovanie rôznych formátov obrázkov. Podporuje aj ffmpeg, užitočný nástroj na prevod videosnímok na obrázky.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (známa aj ako PIL) je o niečo výkonnejšia a podporuje aj úpravy obrázkov, napríklad deformovanie, úpravy palety a ďalšie.
* **[OpenCV](https://opencv.org/)** je výkonná knižnica na spracovanie obrázkov napísaná v jazyku C++, ktorá sa stala *de facto* štandardom na spracovanie obrázkov. Má pohodlné rozhranie pre Python.
* **[dlib](http://dlib.net/)** je knižnica v jazyku C++, ktorá implementuje mnoho algoritmov strojového učenia vrátane niektorých algoritmov počítačového videnia. Má aj rozhranie pre Python a možno ju použiť na náročné úlohy, ako je detekcia tvárí a ich orientačných bodov.

## OpenCV

[OpenCV](https://opencv.org/) sa považuje za *de facto* štandard na spracovanie obrázkov. Obsahuje množstvo užitočných algoritmov implementovaných v jazyku C++. OpenCV môžete používať aj z Pythonu.

Dobrým miestom, kde sa naučiť pracovať s OpenCV, je [tento kurz Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). V našom učebnom programe nie je cieľom naučiť sa OpenCV, ale ukázať vám niekoľko príkladov jeho využitia a spôsob, ako ho použiť.

### Načítanie obrázkov

Obrázky možno v Pythone pohodlne reprezentovať ako polia NumPy. Napríklad obrázky v odtieňoch sivej s rozmermi 320 × 200 pixelov by sa uložili do poľa s rozmermi 200 × 320 a farebné obrázky s rovnakými rozmermi by mali tvar 200 × 320 × 3 (pre 3 farebné kanály). Na načítanie obrázka môžete použiť nasledujúci kód:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

OpenCV tradične používa kódovanie BGR (modrá-zelená-červená) pre farebné obrázky, zatiaľ čo ostatné nástroje pre Python používajú tradičnejšie kódovanie RGB (červená-zelená-modrá). Aby obrázok vyzeral správne, treba ho previesť do farebného priestoru RGB, a to buď zmenou poradia rozmerov v poli NumPy, alebo zavolaním funkcie OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Rovnakú `cvtColor` funkciu možno použiť aj na ďalšie prevody medzi farebnými priestormi, napríklad na prevod obrázka do odtieňov sivej alebo do farebného priestoru HSV (odtieň-sýtosť-hodnota) .

OpenCV môžete použiť aj na načítanie videosnímok po jednej – príklad nájdete v cvičení [Poznámkový blok OpenCV](OpenCV.ipynb).

### Spracovanie obrázkov

Pred odovzdaním obrázka do neurónovej siete možno budete chcieť vykonať niekoľko krokov predspracovania. OpenCV toho dokáže veľa vrátane:

* **Zmena veľkosti** obrázka pomocou `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Rozmazanie** obrázka pomocou `im = cv2.medianBlur(im,3)` alebo `im = cv2.GaussianBlur(im, (3,3), 0)`
* Zmena **jasu a kontrastu** obrázka sa dá vykonať úpravou polí NumPy, ako je opísané [v tomto príspevku na Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Použitie [prahovania](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) zavolaním funkcií `cv2.threshold`/`cv2.adaptiveThreshold` , čo je často vhodnejšie než upravovať jas alebo kontrast.
* Použitie rôznych [transformácií](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) na obrázok:
    - **[Afinné transformácie](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** môžu byť užitočné, keď potrebujete na obrázku spojiť otočenie, zmenu veľkosti a skosenie a poznáte zdrojové a cieľové polohy troch bodov na obrázku. Afinné transformácie zachovávajú rovnobežnosť priamok.
    - **[Perspektívne transformácie](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** môžu byť užitočné, keď poznáte zdrojové a cieľové polohy 4 bodov na obrázku. Napríklad keď odfotíte obdĺžnikový dokument fotoaparátom smartfónu z určitého uhla a chcete vytvoriť obdĺžnikový obrázok samotného dokumentu.
* Pochopenie pohybu vnútri obrázka pomocou **[optického toku](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Príklady použitia počítačového videnia

V našom [Poznámkovom bloku OpenCV](OpenCV.ipynb)uvádzame niekoľko príkladov úloh, pri ktorých možno použiť počítačové videnie:

* **Predspracovanie fotografie knihy v Braillovom písme**. Zameriame sa na to, ako pomocou prahovania, detekcie príznakov, perspektívnej transformácie a úprav polí NumPy oddeliť jednotlivé symboly Braillovho písma na následnú klasifikáciu neurónovou sieťou.

![Obrázok v Braillovom písme](../../../../../translated_images/sk/braille.341962ff76b1bd70.webp) | ![Predspracovaný obrázok v Braillovom písme](../../../../../translated_images/sk/braille-result.46530fea020b03c7.webp) | ![Symboly Braillovho písma](../../../../../translated_images/sk/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Obrázok z [OpenCV.ipynb](OpenCV.ipynb)

* **Detekcia pohybu vo videu pomocou rozdielu medzi snímkami**. Ak je kamera nehybná, jednotlivé snímky z jej záznamu by si mali byť veľmi podobné. Keďže snímky sú reprezentované ako polia, odčítaním polí dvoch po sebe nasledujúcich snímok získame rozdiel hodnôt pixelov, ktorý by mal byť pri statických snímkach malý a pri výraznom pohybe v obrázku sa zväčší.

![Obrázok videosnímok a rozdielov medzi snímkami](../../../../../translated_images/sk/frame-difference.706f805491a0883c.webp)

> Obrázok z [OpenCV.ipynb](OpenCV.ipynb)

* **Detekcia pohybu pomocou optického toku**. [Optický tok](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) nám umožňuje pochopiť, ako sa pohybujú jednotlivé pixely vo videosnímkach. Existujú dva typy optického toku:

   - **Hustý optický tok** vypočíta vektorové pole, ktoré pre každý pixel znázorňuje, kam sa pohybuje
   - **Riedky optický tok** je založený na výbere niekoľkých výrazných príznakov v obrázku (napr. hrán)a sledovaní ich trajektórie od snímky k snímke.

![Obrázok optického toku](../../../../../translated_images/sk/optical.1f4a94464579a83a.webp)

> Obrázok z [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Ukážkové poznámkové bloky: OpenCV [vyskúšať OpenCV v praxi](OpenCV.ipynb)

Urobme niekoľko experimentov s OpenCV a preskúmajme [Poznámkový blok OpenCV](OpenCV.ipynb)

## Záver

Niekedy možno pomerne zložité úlohy, ako je detekcia pohybu alebo detekcia končekov prstov, vyriešiť výhradne pomocou počítačového videnia. Preto je veľmi užitočné poznať základné techniky počítačového videnia a vedieť, čo dokážu knižnice ako OpenCV.

## 🚀 Výzva

Pozrite si [toto video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) z relácie AI Show, aby ste sa dozvedeli o projekte Cortic Tigers a o tom, ako vytvorili riešenie založené na blokoch, ktoré pomocou robota sprístupňuje úlohy počítačového videnia širšiemu okruhu ľudí. Preskúmajte aj ďalšie podobné projekty, ktoré pomáhajú novým záujemcom začať sa venovať tejto oblasti.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Opakovanie a samostatné štúdium

Prečítajte si viac o optickom toku [v tomto skvelom návode](https://learnopencv.com/optical-flow-in-opencv/).

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení použijete video s jednoduchými gestami a vaším cieľom bude pomocou optického toku rozpoznať pohyby nahor,/nadol/doľava/doprava

<img src="../../../../../translated_images/sk/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->