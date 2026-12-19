# Úvod do neurónových sietí: viacvrstvový perceptrón

V predchádzajúcej časti ste sa oboznámili s najjednoduchším modelom neurónovej siete – jednovrstvovým perceptrónom, lineárnym modelom klasifikácie do dvoch tried.

V tejto časti rozšírime tento model na flexibilnejší rámec, ktorý nám umožní:

* vykonávať **klasifikáciu do viacerých tried** okrem klasifikácie do dvoch tried
* riešiť **regresné problémy** okrem klasifikačných problémov
* oddeľovať triedy, ktoré nie sú lineárne separovateľné

Vytvoríme tiež vlastný modulárny rámec v Pythone, ktorý nám umožní vytvárať rôzne architektúry neurónových sietí.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizácia strojového učenia

Začnime formalizáciou problému strojového učenia. Predpokladajme, že máme trénovaciu množinu údajov **X** s označeniami **Y**, a potrebujeme vytvoriť model *f* ktorý bude vytvárať čo najpresnejšie predikcie. Kvalita predikcií sa meria pomocou **stratovej funkcie** &lagran;. Často sa používajú tieto stratové funkcie:

* Pri regresnom probléme, keď potrebujeme predpovedať číslo, môžeme použiť **absolútnu chybu** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|alebo **kvadratickú chybu** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pri klasifikácii môžeme merať **stratu 0-1**, podiel nesprávnych predikcií. Pri bežnej klasifikácii s jedným označením triedy sa rovná jednej mínus presnosť. Na trénovanie pomocou gradientného zostupu sa namiesto nej bežne používa diferencovateľná strata, napríklad **logistická strata** .

V prípade jednovrstvového perceptrónu bola funkcia *f* definovaná ako lineárna funkcia *f(x)=wx+b* (kde *w* je matica váh, *x* je vektor vstupných príznakov a *b* je vektor posunu). V rôznych architektúrach neurónových sietí môže mať táto funkcia zložitejší tvar.

> Pri klasifikácii je často žiaduce, aby sieť ako výstup poskytovala pravdepodobnosti príslušných tried. Na prevod ľubovoľných čísel na pravdepodobnosti (napr. na normalizáciu výstupu)často používame **softmax** funkciu &sigma;, pričom funkcia *f* sa zmení na *f(x)=&sigma;(wx+b)*

V definícii funkcie *f* uvedenej vyššie *w* a *b* sa nazývajú **parametre** &theta;=⟨*w,b*⟩. Vzhľadom na množinu údajov ⟨**X**,**Y**⟩, môžeme vypočítať celkovú chybu na celej množine údajov ako funkciu parametrov &theta;.

> ✅ **Cieľom trénovania neurónovej siete je minimalizovať chybu zmenou parametrov &theta;**

## Optimalizácia pomocou gradientného zostupu

Existuje známa metóda optimalizácie funkcií, ktorá sa nazýva **gradientný zostup**. Myšlienka spočíva v tom, že môžeme vypočítať deriváciu (v prípade viacerých rozmerov nazývanú **gradient**) stratovej funkcie vzhľadom na parametre a meniť parametre tak, aby sa chyba zmenšovala. Možno to formalizovať takto:

* Inicializujte parametre náhodnými hodnotami w<sup>(0)</sup>, b<sup>(0)</sup>
* Nasledujúci krok mnohokrát zopakujte:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Počas trénovania by sa optimalizačné kroky mali počítať s ohľadom na celú množinu údajov (nezabudnite, že strata sa počíta ako súčet cez všetky trénovacie vzorky). V praxi však používame malé časti množiny údajov, ktoré sa nazývajú **minidávky**, a gradienty počítame na základe podmnožiny údajov. Keďže sa podmnožina zakaždým vyberá náhodne, takáto metóda sa nazýva **stochastický gradientný zostup** (SGD).

## Viacvrstvové perceptróny a spätné šírenie

Jednovrstvová sieť, ako sme videli vyššie, dokáže klasifikovať lineárne separovateľné triedy. Na vytvorenie bohatšieho modelu môžeme skombinovať niekoľko vrstiev siete. Matematicky to znamená, že funkcia *f* bude mať zložitejší tvar a bude sa počítať v niekoľkých krokoch:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tu, &alpha; je **nelineárna aktivačná funkcia**, &sigma; je funkcia softmax a parametre &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmus gradientného zostupu zostane rovnaký, ale výpočet gradientov bude náročnejší. Pomocou pravidla pre derivovanie zloženej funkcie môžeme vypočítať derivácie takto:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravidlo pre derivovanie zloženej funkcie sa používa na výpočet derivácií stratovej funkcie vzhľadom na parametre.

Všimnite si, že najľavejšia časť všetkých týchto výrazov je rovnaká, takže derivácie môžeme efektívne počítať od stratovej funkcie a postupovať „spätne“ cez výpočtový graf. Tento výpočet gradientu sa nazýva **spätné šírenie**, alebo „backprop“; optimalizátor, napríklad gradientný zostup, potom použije gradienty na aktualizáciu parametrov.

<img alt="compute graph" src="../../../../../translated_images/sk/ComputeGraphGrad.4626252c0de03507.webp"/>

> Obrázok od autora [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Spätnému šíreniu sa budeme podrobnejšie venovať v príklade v našom zápisníku.  

## Záver

V tejto lekcii sme vytvorili vlastnú knižnicu neurónových sietí a použili sme ju na jednoduchú dvojrozmernú klasifikačnú úlohu.

## 🚀 Výzva

V sprievodnom zápisníku implementujete vlastný rámec na vytváranie a trénovanie viacvrstvových perceptrónov. Budete si môcť podrobne pozrieť, ako fungujú moderné neurónové siete.

Prejdite na [OwnFramework](OwnFramework.ipynb) zápisník a postupujte podľa jeho pokynov.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Opakovanie a samoštúdium

Spätné šírenie je bežný algoritmus používaný v AI a ML, ktorý sa oplatí študovať [podrobnejšie](https://wikipedia.org/wiki/Backpropagation)

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení máte použiť rámec, ktorý ste vytvorili v tejto lekcii, na klasifikáciu ručne písaných číslic MNIST.

* [Pokyny](lab/README.md)
* [Zápisník](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->