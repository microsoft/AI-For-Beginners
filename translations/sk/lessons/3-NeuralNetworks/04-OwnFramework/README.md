# Úvod do neurónových sietí. Viacvrstvový perceptrón

V predchádzajúcej časti ste sa dozvedeli o najjednoduchšom modeli neurónovej siete – jednovrstvovom perceptróne, lineárnom modeli klasifikácie do dvoch tried.

V tejto časti tento model rozšírime na flexibilnejší rámec, ktorý nám umožní:

* vykonávať **viac triednu klasifikáciu** okrem klasifikácie do dvoch tried
* riešiť **regresné problémy** okrem klasifikácie
* oddeľovať triedy, ktoré nie sú lineárne separovateľné

Vytvoríme aj vlastný modulárny rámec v Pythone, ktorý nám umožní zostavovať rôzne architektúry neurónových sietí.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizácia strojového učenia

Začnime formalizáciou problému strojového učenia. Predpokladajme, že máme tréningový súbor údajov **X** s označeniami **Y**, a potrebujeme vytvoriť model *f* ktorý bude robiť čo najpresnejšie predpovede. Kvalita predpovedí sa meria pomocou **stratovej funkcie** &lagran;. Často sa používajú tieto stratové funkcie:

* Pri regresii, keď potrebujeme predpovedať číslo, môžeme použiť **absolútnu chybu** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|alebo **kvadratickú chybu** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pri klasifikácii používame **stratu 0-1** (ktorá je v podstate to isté ako **presnosť** modelu)alebo **logistickú stratu**.

V prípade jednovrstvového perceptrónu bola funkcia *f* definovaná ako lineárna funkcia *f(x)=wx+b* (kde *w* je matica váh, *x* je vektor vstupných príznakov a *b* je vektor posunov). V rôznych architektúrach neurónových sietí môže mať táto funkcia zložitejší tvar.

> Pri klasifikácii je často žiaduce, aby sieť na výstupe poskytovala pravdepodobnosti zodpovedajúcich tried. Na prevod ľubovoľných čísel na pravdepodobnosti (napríklad na normalizáciu výstupu)často používame funkciu **softmax** a funkcia &sigma;, pričom funkcia *f* nadobudne tvar *f(x)=&sigma;(wx+b)*

V definícii funkcie *f* uvedenej vyššie *w* a *b* sa nazývajú **parametre** &theta;=⟨*w,b*⟩. Pre daný súbor údajov ⟨**X**,**Y**⟩, môžeme vypočítať celkovú chybu na celom súbore údajov ako funkciu parametrov &theta;.

> ✅ **Cieľom trénovania neurónovej siete je minimalizovať chybu zmenou parametrov &theta;**

## Optimalizácia zostupom po gradiente

Existuje známa metóda optimalizácie funkcií s názvom **zostup po gradiente**. Ide o to, že môžeme vypočítať deriváciu (ktorá sa v prípade viacerých rozmerov nazýva **gradient**) stratovej funkcie vzhľadom na parametre a meniť parametre tak, aby sa chyba zmenšovala. Možno to formalizovať takto:

* Inicializujte parametre náhodnými hodnotami w<sup>(0)</sup>, b<sup>(0)</sup>
* Mnohokrát zopakujte nasledujúci krok:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Počas trénovania sa optimalizačné kroky majú počítať s ohľadom na celý súbor údajov ((nezabudnite, že strata sa počíta ako súčet cez všetky tréningové vzorky)). V praxi však používame malé časti súboru údajov, ktoré sa nazývajú **minidávky**, a gradienty počítame na základe podmnožiny údajov. Keďže sa podmnožina zakaždým vyberá náhodne, táto metóda sa nazýva **stochastický zostup po gradiente** (SGD).

## Viacvrstvové perceptróny a spätné šírenie chyby

Jednovrstvová sieť, ako sme videli vyššie, dokáže klasifikovať lineárne separovateľné triedy. Ak chceme vytvoriť bohatší model, môžeme skombinovať niekoľko vrstiev siete. Matematicky to znamená, že funkcia *f* bude mať zložitejší tvar a bude sa počítať v niekoľkých krokoch:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tu, &alpha; je **nelineárna aktivačná funkcia**, &sigma; je softmaxová funkcia a parametre &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmus zostupu po gradiente zostane rovnaký, ale výpočet gradientov bude náročnejší. Pomocou pravidla derivovania zloženej funkcie môžeme vypočítať derivácie takto:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravidlo derivovania zloženej funkcie sa používa na výpočet derivácií stratovej funkcie vzhľadom na parametre.

Všimnite si, že najľavejšia časť všetkých týchto výrazov je rovnaká, takže derivácie môžeme efektívne počítať od stratovej funkcie a postupovať „dozadu“ cez výpočtový graf. Preto sa metóda trénovania viacvrstvového perceptrónu nazýva **spätné šírenie chyby**, alebo „backprop“.

<img alt="compute graph" src="../../../../../translated_images/sk/ComputeGraphGrad.4626252c0de03507.webp"/>

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

> ✅ Spätnému šíreniu chyby sa budeme podrobnejšie venovať v príklade v našom notebooku.  

## Záver

V tejto lekcii sme vytvorili vlastnú knižnicu neurónových sietí a použili ju na jednoduchú dvojrozmernú klasifikačnú úlohu.

## 🚀 Výzva

V sprievodnom notebooku implementujete vlastný rámec na vytváranie a trénovanie viacvrstvových perceptrónov. Budete môcť podrobne vidieť, ako fungujú moderné neurónové siete.

Prejdite do [OwnFramework](OwnFramework.ipynb) notebooku a prepracujte sa ním.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Opakovanie a samoštúdium

Spätné šírenie chyby je bežný algoritmus používaný v AI a ML, ktorý sa oplatí študovať [podrobnejšie](https://wikipedia.org/wiki/Backpropagation)

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení máte použiť rámec, ktorý ste vytvorili v tejto lekcii, na klasifikáciu ručne písaných číslic MNIST.

* [Pokyny](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->